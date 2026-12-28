"""Hand a finished Short (a match cut made outside build.yml) to the `ready` workflow through a short-lived git branch.
Same idea as long_park.py: Claude's session can push to git but may not create releases.

usage: python automation/ready_short.py park <slug>    (local)  out/<slug>.mp4, cover.jpg, caption.txt -> branch ready-<slug>
       python automation/ready_short.py fetch <slug>   (CI)     branch -> stories/<slug>/out/, checked against ready.json
       python automation/ready_short.py drop <slug>    (CI)     delete the branch
"""
import hashlib, json, os, shutil, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def files(slug): return [f"{slug}.mp4", "cover.jpg", "caption.txt"]
def out(slug): return os.path.join(ROOT, "stories", slug, "out")
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
def git(*a, cwd=ROOT): subprocess.run(["git", *a], cwd=cwd, check=True)


def park(slug):
    url = subprocess.run(["git", "remote", "get-url", "origin"], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
    with tempfile.TemporaryDirectory(dir=os.path.join(ROOT, "..")) as tmp:
        for f in files(slug):
            if os.path.getsize(os.path.join(out(slug), f)) > 95e6: raise SystemExit(f"{f} is over 95 MB")
            shutil.copy(os.path.join(out(slug), f), tmp)
        json.dump({f: sha(os.path.join(tmp, f)) for f in files(slug)}, open(os.path.join(tmp, "ready.json"), "w"))
        git("init", "-q", "-b", f"ready-{slug}", cwd=tmp); git("add", "-A", cwd=tmp)
        git("-c", "user.name=Claude", "-c", "user.email=noreply@anthropic.com", "commit", "-qm", f"finished short {slug} (temporary)", cwd=tmp)
        git("-c", "http.postBuffer=100000000", "push", "-qf", url, f"ready-{slug}", cwd=tmp)
    print("parked", slug)


def fetch(slug):
    os.makedirs(out(slug), exist_ok=True); git("fetch", "-q", "--depth", "1", "origin", f"ready-{slug}")
    with tempfile.TemporaryDirectory() as tmp:
        arc = subprocess.run(["git", "archive", "FETCH_HEAD"], cwd=ROOT, check=True, capture_output=True).stdout
        subprocess.run(["tar", "-x", "-C", tmp], input=arc, check=True)
        want = json.load(open(os.path.join(tmp, "ready.json")))
        for f in files(slug):
            if sha(os.path.join(tmp, f)) != want[f]: raise SystemExit(f"{f} does not match its checksum")
            shutil.move(os.path.join(tmp, f), os.path.join(out(slug), f)); print("ok", f, want[f][:12])


def drop(slug): git("push", "-q", "origin", "--delete", f"ready-{slug}")


if __name__ == "__main__": {"park": park, "fetch": fetch, "drop": drop}[sys.argv[1]](sys.argv[2])
