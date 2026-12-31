"""Saint-Saens, Fossils (Seattle Youth Symphony, cond. Vilem Sokol, CC BY-SA 2.0): 24 beats that join themselves, cut just before the strokes."""
import json,sys,subprocess; import numpy as np, soundfile as sf
from scipy.signal import butter,sosfiltfilt
REC=sys.argv[1]; B=np.load(sys.argv[2]); WORK=sys.argv[3]; x,sr=sf.read(REC); FPS=30; N=367
S=[(2.645,6.850),(10.885,10.885+N/FPS-4.205)]
m=x.mean(1); h=int(.005*sr); y=sosfiltfilt(butter(4,900,'hp',fs=sr,output='sos'),m); L=20*np.log10(np.sqrt(np.convolve(y**2,np.ones(h)/h,'same'))[::h]+1e-6); d=np.maximum(0,L[3:]-L[:-3])
for a in (6.80,18.86): print('level before the cut',a,L[int(a/.005):int(a/.005)+20].round(0).tolist())
def snap(t):
    k=np.arange(int((t-.055)/.005),int((t+.015)/.005)); j=k[np.argmax(d[k])]; return (j+1.5)*.005 if d[j]>7 else t-.028
# the beats of the edit, and the half beats between them, on the edit's own clock
b0=[b for b in B if 2.6<b<6.6]; b1=[b for b in B if 10.9<b<18.7]; assert len(b0)==8 and len(b1)==16
grid=[]
for bs,(s,_),o in ((b0,S[0],0),(b1,S[1],S[0][1]-S[0][0])):
    for q,b in enumerate(bs):
        grid+=[snap(b)-s+o,0]
grid=np.array(grid); grid[1::2]=(grid[::2]+np.r_[grid[2::2],N/FPS+grid[0]])/2; print('beats',grid[::2].round(3).tolist()); json.dump(dict(N=N,grid=grid.tolist()),open(WORK+'/grid.json','w'))
f=int(.007*sr); G=(5.5,0); out=[]; 
def seg(q): s,e=S[q]; a=int(s*sr); n=int(round(e*sr))-a; return x[a-f:a+n]*10**(G[q]/20)
P=[seg(0),seg(1)]; T=int(round(N/FPS*sr)); o=np.zeros((T,2)); r=np.sin(np.linspace(0,np.pi/2,f))[:,None]
pos=0
for q,p in enumerate(P):                         # each piece fades in over the last 7 ms of the piece before it (the first over the end of the last: the loop)
    n=len(p)-f; w=p.copy(); w[:f]*=r; w[-f:]*=r[::-1]; idx=(np.arange(len(p))+pos-f)%T; np.add.at(o,idx,w); pos+=n
print('length',pos/sr,T/sr); 
# even the slow swells out a little, on the loop's own circle
e=np.sqrt(np.convolve(np.r_[o,o,o].mean(1)**2,np.ones(int(.9*sr))/int(.9*sr),'same'))[T:2*T]; g=(np.median(e)/e)**.45; o*=np.clip(g,.7,1.6)[:,None]
sf.write(WORK+'/loop.wav',np.r_[o,o,o,o],sr,subtype='FLOAT')
j=json.loads(subprocess.run(['ffmpeg','-hide_banner','-i',WORK+'/loop.wav','-af','loudnorm=print_format=json','-f','null','-'],capture_output=True,text=True).stderr.split('[Parsed_loudnorm')[1].split(']',1)[1].strip()[:-0 or None].split('\n\n')[0][:].strip().split('}')[0]+'}')
o*=10**((-14.5-float(j['input_i']))/20); pk=np.abs(o).max(); print('loudness was',j['input_i'],'peak after',round(20*np.log10(pk),1),'dB')
c=10**(-1.2/20); t=.6*c; a=np.abs(o); o=np.where(a>t,np.sign(o)*(t+(c-t)*np.tanh((a-t)/(c-t))),o); sf.write(WORK+'/mix.wav',o,sr,subtype='PCM_16'); sf.write(WORK+'/mix2.wav',np.r_[o,o],sr,subtype='PCM_16')
