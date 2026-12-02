"""Heartbeat (2 Dec 2026): GitHub's timer has been skipping our scheduled jobs (1 Dec: nothing fired for 11 hours;
2 Dec: no night stories and no morning build, so no reels for review). The Telegram listener now runs around the
clock and starts the next one every ~55 min; at each hand-over this script checks that every scheduled job has
started today when it should have, and starts the ones GitHub skipped.
usage: python3 automation/heartbeat.py [--dry]      (needs GH_TOKEN with actions: write, GITHUB_REPOSITORY)"""
import datetime, json, os, subprocess, sys

UTC = datetime.timezone.utc
REPO = os.environ.get("GITHUB_REPOSITORY", "deadpainterssociety-sys/pds-reels")
# workflow, UTC weekdays (Mon=0) or None for every day, the cron's UTC time, grace in minutes before we step in
# (same times as the workflows' own crons; a run created up to 45 min before the cron time counts as today's)
JOBS = [
    ("stories.yml", None, "01:17", 70),          # Shorts writer (night)
    ("build.yml", None, "06:41", 50),            # morning build -> reviews on Telegram (idempotent: renders only unbuilt reels)
    ("lab.yml", (0, 3), "09:17", 120),           # analysis brief, Mon + Thu
    ("long-after.yml", (0, 3, 5), "18:10", 40),  # after a long video goes public
    ("longform.yml", (2, 5, 6), "19:47", 90),    # long-video writer; a late duplicate timer is skipped (long_plan.recent_run)
]


def gh(*args):
    r = subprocess.run(["gh", "api", *args], capture_output=True, text=True, timeout=60)
    if r.returncode: raise RuntimeError(r.stderr.strip()[:300])
    return r.stdout


def runs_since(wf, since):
    out = json.loads(gh(f"repos/{REPO}/actions/workflows/{wf}/runs?per_page=10"))
    return [r for r in out.get("workflow_runs", [])
            if datetime.datetime.fromisoformat(r["created_at"].replace("Z", "+00:00")) >= since]


def main(dry=False):
    now = datetime.datetime.now(UTC)
    for wf, days, hm, grace in JOBS:
        if days is not None and now.weekday() not in days: continue
        h, m = map(int, hm.split(":")); due = now.replace(hour=h, minute=m, second=0, microsecond=0)
        if now < due + datetime.timedelta(minutes=grace): continue           # not late yet (GitHub's timer may still fire)
        try:
            if runs_since(wf, due - datetime.timedelta(minutes=45)): continue  # it ran (or runs) today
            if dry: print(f"{wf}: would start (due {hm}, nothing since)"); continue
            gh("-X", "POST", f"repos/{REPO}/actions/workflows/{wf}/dispatches", "-f", "ref=main")
            print(f"{wf}: GitHub's timer skipped the {hm} run today: started it now")
        except Exception as e:                                               # never break the listener chain
            print(f"{wf}: could not check/start ({e})")
    # stats every 3 hours
    try:
        if not runs_since("metrics.yml", now - datetime.timedelta(hours=4)):
            if not dry: gh("-X", "POST", f"repos/{REPO}/actions/workflows/metrics.yml/dispatches", "-f", "ref=main")
            print("metrics.yml: nothing for 4 h: " + ("would start" if dry else "started"))
    except Exception as e: print(f"metrics.yml: could not check/start ({e})")


if __name__ == "__main__":
    main("--dry" in sys.argv)
