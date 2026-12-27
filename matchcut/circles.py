import cv2, numpy as np, json, os, subprocess, sys
sys.path.insert(0,'/tmp/mc'); from mc import *
C=json.load(open('/tmp/mc/circ.json'))
C.update({"claesz":[0.178,0.496,0.144],"chardin_1":[0.673,0.72,0.097],"pearl":[0.6265,0.5505,0.0285],"shalott_1":[0.580,0.402,0.155],"sunflowers_1":[0.576,0.3546,0.060],"vitruve":[0.5,0.415,0.42],"parmib_1":[0.4948,0.5094,0.36]})
S='/tmp/mc/lab-circles/src/'; files={f.split('.')[0]:S+f for f in os.listdir(S) if not f.endswith('.json')}
CX,CY=540,800; D0=740; Z=1.12
SEQ=[('sunmonet',86.15),('munchsun_2',87.18),('starry',88.20),('moonfried_1',88.71),('giottob_2',89.21),('magnificat_1',89.70),('sins',90.25),('nightcafe_1',90.82),('pearl',91.41),('basket',91.90),('sunflowers_1',92.40),
('chardin_1',92.90),('claesz',93.41),('astronomer',93.76),('ambassadors',94.11),('arnolfini',94.46),('shalott_1',94.99),('parmib_1',95.53),('plate_1',95.82),('medusa_1',96.08),('cyclops_1',96.40),('balloon_1',96.75)]
A0=86.12; HOLD=3.55; LIFT={'arnolfini':1.45,'claesz':1.35,'chardin_1':1.25,'astronomer':1.2,'plate_1':1.1}
ROUND={'magnificat_1':.494,'medusa_1':.493,'plate_1':.494,'parmib_1':0.4159}
def prep(k):
    img=cv2.imread(files[k]); h,w=img.shape[:2]; x,y,r=C[k]; big=k=='balloon_1'
    if k in ROUND:   # round works photographed on white or grey: the wall goes black, the work stays whole
        yy,xx=np.ogrid[:h,:w]; d=np.sqrt((xx-x*w)**2+(yy-y*h)**2); img=(img*np.clip((ROUND[k]*w-d)/6,0,1)[...,None]).astype(np.uint8)
    if k=='giottob_2':   # the white outside the gable
        g=(img.min(2)>235).astype(np.uint8); n,lab=cv2.connectedComponents(g)
        for c in {lab[0,0],lab[0,w-1]}-{0}: img[cv2.dilate((lab==c).astype(np.uint8),np.ones((9,9),np.uint8))>0]=0
    d=(D0*(1.26 if big else 1))*Z*(2.6 if big else 1); s=d/(2*r*w); ow,oh=int(W*Z*(2.6 if big else 1)),int(H*Z*(2.6 if big else 1)); f=Z*(2.6 if big else 1); cx,cy=x*w,y*h; q=1
    if s<0.7: q=s*1.4; img=cv2.resize(img,None,fx=q,fy=q,interpolation=cv2.INTER_AREA)
    M=np.float32([[s/q,0,CX*f-cx*s],[0,s/q,CY*f-cy*s]])
    out=cv2.warpAffine(img,M,(ow,oh),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    if s>1.3: b=cv2.GaussianBlur(out,(0,0),1.2+s*.5); out=cv2.addWeighted(out,1.35,b,-0.35,0)
    if k in LIFT: out=np.clip(255*(out/255.0)**(1/LIFT[k]),0,255).astype(np.uint8)
    msk=cv2.warpAffine(np.full(img.shape[:2],255,np.uint8),M,(ow,oh),flags=cv2.INTER_NEAREST); miss=100*(msk==0).mean()
    if msk.min()==0 and k not in ROUND:
        dist=cv2.distanceTransform(cv2.copyMakeBorder((msk>0).astype(np.uint8),1,1,1,1,cv2.BORDER_CONSTANT,value=1),cv2.DIST_L2,5)[1:-1,1:-1]; wt=np.clip((dist-4)/(24 if k=='vitruve' else 130),0,1)[...,None]; wt=wt*wt*(3-2*wt); out=(out*wt).astype(np.uint8)
    print(k,'x%.2f'%(s/f),'uncovered %.0f%%'%miss); return out,f
im={k:prep(k) for k,_ in SEQ}
cut=[max(0,t-A0-0.02) for _,t in SEQ]; cut[0]=0.0; total=SEQ[-1][1]-A0+HOLD; N=round(total*FPS); print('duration %.2f'%total,len(SEQ),'works')
V=vignette(top=240,bottom=700,ts=.6,bs=.5); G='eb-garamond-latin-600-normal'
hook=text_layer([("Follow the circle.",G,100,540,1400,0,1)])
end=text_layer([("22 masterpieces.",G,80,540,1036,0,1),("How many did you know?",G,55,540,1120,0,1)])
tc=SEQ[-1][1]-A0
# the build-up is levelled into a steady rise (-27 -> -21 dB), then the choir comes in 8 dB above it at its natural dynamics
import soundfile as sf
subprocess.run(['ffmpeg','-v','error','-y','-ss',str(A0),'-t',f'{total:.3f}','-i','/tmp/mc/lab-music/src/music/m_zadok.oga','-ar','48000','-ac','2','/tmp/mc/work/cir_a.wav'],check=True)
x,sr=sf.read('/tmp/mc/work/cir_a.wav'); mo=(x**2).mean(1); win=int(sr*.9); env=10*np.log10(np.convolve(np.pad(mo,(win//2,win-win//2-1),mode='edge'),np.ones(win)/win,'valid')+1e-9)
c=int(tc*sr); env[:c]=10*np.log10(np.array([mo[max(0,min(i,c-win//2)-win//2):min(c,i+win//2)].mean() for i in range(0,c,480)]).repeat(480)[:c]+1e-9)
tt=np.arange(len(mo))/sr; tgt=-24+3*np.clip(tt/tc,0,1); gain=np.clip(tgt-env,-6,20); chg=-12.3-10*np.log10(mo[c+int(.15*sr):c+int(2.5*sr)].mean()); gain[c:]=chg
k=int(sr*.012); gain[:c]=np.convolve(np.pad(gain[:c],(sr//4,sr//4),mode='edge'),np.ones(sr//2)/(sr//2),'valid')[:c]; gain[c-k:c]=np.linspace(gain[c-k-1],chg,k); y=x*10**(gain/20)[:,None]; fade=np.clip((total-tt)/.85,0,1)*np.clip(tt/.03,0,1); y*=fade[:,None]
sf.write('/tmp/mc/work/cir_b.wav',y,sr,subtype='FLOAT'); subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/mc/work/cir_b.wav','-af','alimiter=limit=0.84:attack=3:release=80:level=false','-ar','48000','/tmp/mc/work/cir_mix.wav'],check=True)
out='/tmp/mc/out/follow-the-circle.mp4'; wr=writer(out,'/tmp/mc/work/cir_mix.wav',N/FPS)
for n in range(N):
    t=n/FPS; i=max(j for j in range(len(cut)) if t>=cut[j]-1e-6); k=SEQ[i][0]; img,f=im[k]
    if i<len(SEQ)-1: z=1+0.09*(t/tc)**1.5
    else: u=(t-cut[i])/(total-cut[i]); z=1.0+0.10*u+2.6*max(0,(u-.70)/.30)**3     # the eye holds you, then you fall into its dark half
    s=z/f; ay=CY if i<len(SEQ)-1 else 1095
    M=np.float32([[s,0,CX-CX*f*s],[0,s,ay-ay*f*s]]); fr=cv2.warpAffine(img,M,(W,H),flags=cv2.INTER_AREA if s<.9 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT).astype(np.float32)*V
    if i==0: fr=put(fr,hook)
    if i==len(SEQ)-1:
        a=t-cut[i]
        if a>0.55: fr=put(fr,end,min(1,(a-.55)/.25))
        fr*=1-max(0,(t-(total-.30))/.27)**1.0 if t>total-.30 else 1
    wr.stdin.write(np.clip(fr,0,255).astype(np.uint8).tobytes())
wr.stdin.close(); wr.wait(); print('->',out,round(os.path.getsize(out)/1e6,1),'MB'); json.dump(dict(cut=cut,total=total),open('/tmp/mc/work/cir_cut.json','w'))
import math
cells=[]
cap=cv2.VideoCapture(out)
for i,(k,_) in enumerate(SEQ):
    cap.set(cv2.CAP_PROP_POS_FRAMES,min(N-1,math.ceil(cut[i]*FPS)+(2 if i<len(SEQ)-1 else 45))); ok,fr=cap.read(); cells.append(cv2.resize(fr,(270,480),interpolation=cv2.INTER_AREA))
cells+=[np.zeros_like(cells[0])]*(-len(cells)%8)
cv2.imwrite('/tmp/mc/work/cir_frames.jpg',np.vstack([np.hstack(cells[i:i+8]) for i in range(0,len(cells),8)]),[1,90])
