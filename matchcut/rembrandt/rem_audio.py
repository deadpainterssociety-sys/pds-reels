"""Beethoven 5, bars 1-21, tightened: both long notes shortened inside the held note, bars 9-14 left out (tonic to tonic); returns the map music time -> video time"""
import numpy as np, soundfile as sf, subprocess, json
SRC='/tmp/mc/lab-music3/src/music/m_beet5b.ogg'
subprocess.run(['ffmpeg','-v','error','-y','-i',SRC,'-t','19','-ar','48000','-ac','2','-c:a','pcm_f32le','/tmp/mc/work/b5.wav'],check=True); X,sr=sf.read('/tmp/mc/work/b5.wav'); mono=X.mean(1)
def best(a,b,span=.03,w=.10):
    """shift b by up to ±span s so that the two sides of a splice are in phase"""
    i=int(a*sr); n=int(w*sr); ref=mono[i-n//2:i+n//2]; c=[]
    for d in range(-int(span*sr),int(span*sr),4):
        j=int(b*sr)+d; s=mono[j-n//2:j+n//2]; c.append((float((ref*s).sum()/np.sqrt((ref**2).sum()*(s**2).sum()+1e-9)),d))
    r,d=max(c); return b+d/sr,r
SEG=[(.072,1.16,None)]; j,r1=best(1.16,2.34); SEG.append((j,2.785,.09)); SEG.append((2.785,3.74,0)); j,r2=best(3.74,5.46); SEG.append((j,5.985,.11)); SEG.append((5.985,7.835,0)); SEG.append((11.735,18.25,.016)); print('splice match',round(r1,2),round(r2,2))
out=np.zeros((0,2)); MAP=[]
for a,b,x in SEG:
    s=X[int(a*sr):int(b*sr)].copy()
    if x:   # crossfade centred on the splice: both sides are extended by x/2
        h=int(x*sr/2); s=X[int(a*sr)-h:int(b*sr)].copy(); pa,pb=PREV; tail=X[pb:pb+h].copy(); out=np.vstack([out,tail]); n=2*h; f=np.linspace(0,1,n)[:,None]; w=np.sin(f*np.pi/2)**2 if x>.05 else f
        out[-n:]=out[-n:]*(1-w)+s[:n]*w; t0=(len(out)-h)/sr; out=np.vstack([out,s[n:]]); MAP.append((a,b,t0))
    else: t0=len(out)/sr; out=np.vstack([out,s]); MAP.append((a,b,t0))
    PREV=(int(a*sr),int(b*sr))
V=lambda m: next(t0+(m-a) for a,b,t0 in MAP if a-1e-6<=m<b)
def rms(a,b): s=out[int(a*sr):int(b*sr)]; return 10*np.log10((s**2).mean()+1e-12)
k=[(0,V(2.70)),(V(2.80),V(5.7)),(V(6.03),V(7.8)),(V(11.8),V(13.0)),(V(13.1),V(14.3)),(V(14.36),V(15.0)),(V(15.02),V(15.6)),(V(15.73),V(16.4))]; print('levels',[round(rms(*x),1) for x in k])
TG=[-15.5,-15,-20,-19,-16.5,-12.5,-12.2,-12]; pts=[]
for (a,b),g in zip(k,TG): L=g-rms(a,b); pts+=[(a,L),(b,L)]
pts.append((len(out)/sr,pts[-1][1]+5)); tt=np.arange(len(out))/sr; gain=np.interp(tt,[p[0] for p in pts],[p[1] for p in pts]); y=out*10**(gain/20)[:,None]; print('gains',[round(p[1],1) for p in pts[::2]])
END=V(15.73)+3.05; n=int(END*sr); y=np.vstack([y,np.zeros((max(0,n-len(y)),2))])[:n]; t=np.arange(n)/sr; y*=(np.clip(t/.006,0,1)*np.clip((END-t)/.35,0,1))[:,None]
sf.write('/tmp/mc/work/rem_b.wav',y,sr,subtype='FLOAT'); subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/mc/work/rem_b.wav','-af','alimiter=limit=0.86:attack=2:release=70:level=false','-ar','48000','/tmp/mc/work/rem_mix.wav'],check=True)
json.dump(dict(map=MAP,end=END),open('/tmp/mc/work/rem_map.json','w')); print('length %.2f'%END, {m:round(V(m),2) for m in (.09,.68,2.83,3.36,6.04,6.53,7.2,11.77,14.39,15.0,15.73)})
