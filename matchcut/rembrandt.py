import cv2, numpy as np, json, math, os, subprocess, sys
sys.path.insert(0,'/tmp/mc'); from mc import *
LM=json.load(open('/tmp/mc/work/rem_lm.json')); D=296; EX,EY=540,770; Z=1.12
src={}
for d in ('lab-rembrandt','lab-rembrandt2'):
    for f in os.listdir(f'/tmp/mc/{d}/src'):
        if f.startswith('r1'): src[(d,f.split('.')[0][1:])]=f'/tmp/mc/{d}/src/{f}'
P=lambda k: src.get(('lab-rembrandt2',{'1662':'1662_3'}.get(k,k))) if k in('1657','1659c','1662') else src[('lab-rembrandt',k)]
# (scan, his age that year, pulses on screen)
SEQ=[('1669c',None,3),('1628',None,2),('1629d',22,2),('1629a',23,1),('1629b',23,1),('1629c',23,1),('1630',24,1),('1632',26,1),('1633a',27,1),('1634a',28,1),('1634b',28,1),('1635',29,1),('1637',31,1),
('1640',34,1),('1642a',36,1),('1642b',36,1),('1645',39,1),('1652',46,1),('1655',51,1),('1657',51,1),('1658',52,1),('1659a',53,1),('1659c',53,1),('1660a',54,1),('1661',55,1),('1662',56,1),('1665',59,1),('1669b',63,2),('1669c',63,0)]
PULSE=[21.25,21.65,22.04,22.43,22.83,23.21,23.6,24.01,24.39,24.79,25.18,25.58,25.96,26.35,26.74,27.13,27.52,27.91,28.3,28.7,29.09,29.47,29.86,30.25,30.64,31.03,31.41,31.81,32.19,32.57,32.96,33.36,33.75,34.14,34.51,34.92]
PULSE=PULSE[2:]; A0=22.0; HOLD=3.0
def aligned(k):
    img=cv2.imread(P(k)); L=LM[k]; f=img.shape[1]/L['wh'][0]
    if k=='1633a':   # the oval panel sits on white: take the white corners to the picture's own dark brown
        g=(img.min(2)>200).astype(np.uint8); n,lab=cv2.connectedComponents(g); h,w=g.shape
        for c in {lab[0,0],lab[0,w-1],lab[h-1,0],lab[h-1,w-1]}-{0}:
            m=cv2.dilate((lab==c).astype(np.uint8),np.ones((15,15),np.uint8))>0; img[m]=(12,20,38)
    l,r,m=[np.array(L[x])*f for x in('l','r','m')]; e=(l+r)/2; roll=math.degrees(math.atan2(r[1]-l[1],r[0]-l[0])); rot=max(-6,min(6,roll))*0.8
    s=D/np.linalg.norm(m-e)*Z*{'1628':1.10,'1655':1.06}.get(k,1); ow,oh=int(W*Z),int(H*Z)
    if s<0.7: q=s*1.5; img=cv2.resize(img,None,fx=q,fy=q,interpolation=cv2.INTER_AREA); e=e*q; s=s/q
    M=cv2.getRotationMatrix2D(tuple(e),rot,s); M[0,2]+=EX*Z-e[0]; M[1,2]+=EY*Z-e[1]
    out=cv2.warpAffine(img,M,(ow,oh),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    msk=cv2.warpAffine(np.full(img.shape[:2],255,np.uint8),M,(ow,oh),flags=cv2.INTER_NEAREST)
    if msk.min()==0:
        dist=cv2.distanceTransform(cv2.copyMakeBorder((msk>0).astype(np.uint8),1,1,1,1,cv2.BORDER_CONSTANT,value=1),cv2.DIST_L2,5)[1:-1,1:-1]; w=np.clip((dist-6)/110,0,1)[...,None]; w=w*w*(3-2*w); out=(out*w).astype(np.uint8)
    if s>1.2: b=cv2.GaussianBlur(out,(0,0),1.6); out=cv2.addWeighted(out,1.45,b,-0.45,0)
    return out
cut=[]; i=0
for k,a,n in SEQ: cut.append(PULSE[i]-A0-0.015 if i else 0.0); i+=n
total=PULSE[-1]-A0+HOLD; print('duration %.2f'%total,'pictures',len(SEQ))
imgs={k:aligned(k) for k in {x[0] for x in SEQ}}; print('aligned',len(imgs))
V=vignette(); G='eb-garamond-latin-600-normal'
hook=text_layer([("Rembrandt painted",G,84,540,1310,0,1),("his own face",G,84,540,1402,0,1),("for 40 years.",G,84,540,1494,0,1)])
age={a:text_layer([("AGE",'jost-latin-500-normal',36,540,1322,13,.95),(str(a),G,200,540,1440,0,1)]) for a in {x[1] for x in SEQ if x[1]}}
end=text_layer([("He died that year.",G,84,540,1402,0,1)])
# music: Vivaldi's pulse, evened out a little so the start is audible, silence after the last chord
g=f"afade=t=in:d=0.02,volume='pow(10,(11-11*min(t/{PULSE[-1]-A0:.2f},1))/20)':eval=frame,afade=t=out:st={35.42-A0:.2f}:d=0.3,apad"
subprocess.run(['ffmpeg','-v','error','-y','-ss',str(A0),'-t',f'{35.75-A0:.2f}','-i','/tmp/mc/lab-music/src/music/m_winter1.ogg','-af',g,'-t',f'{total:.3f}','-ar','48000','-ac','2','/tmp/mc/work/rem_a.wav'],check=True)
m=subprocess.run(['ffmpeg','-hide_banner','-i','/tmp/mc/work/rem_a.wav','-af','loudnorm=I=-14:TP=-1:LRA=11:print_format=json','-f','null','-'],capture_output=True,text=True).stderr; j=json.loads(m[m.rindex('{'):])
subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/mc/work/rem_a.wav','-af',f"volume={min(-14-float(j['input_i']),24):.2f}dB,alimiter=limit=0.89:level=false",'-ar','48000','/tmp/mc/work/rem_mix.wav'],check=True); print('loudness in',j['input_i'],'peak',j['input_tp'])
out=sys.argv[1] if len(sys.argv)>1 else '/tmp/mc/out/rembrandt-grows-old.mp4'; os.makedirs(os.path.dirname(out),exist_ok=True)
N=round(total*FPS); hook_end=cut[1]; wr=writer(out,'/tmp/mc/work/rem_mix.wav',N/FPS)
for n in range(N):
    t=n/FPS; i=max(j for j in range(len(cut)) if t>=cut[j]-1e-6); k,a,_=SEQ[i]
    # the camera: drifts back while the line is read, then moves in on him for 40 years; the loop joins without a jump
    z=1.075-0.075*(t/hook_end) if t<hook_end else 1+0.075*((t-hook_end)/(total-hook_end))
    s=z/Z; M=np.float32([[s,0,EX-EX*Z*s],[0,s,EY-EY*Z*s]]); fr=cv2.warpAffine(imgs[k],M,(W,H),flags=cv2.INTER_AREA if s<.95 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)*V
    if i<=1: fr=put(fr,hook)
    elif i==len(SEQ)-1 and t-cut[i]>1.15: fr=put(fr,end,min(1,(t-cut[i]-1.15)/0.25))
    else: fr=put(fr,age[a])
    wr.stdin.write(np.clip(fr,0,255).astype(np.uint8).tobytes())
wr.stdin.close(); wr.wait(); print('->',out,round(os.path.getsize(out)/1e6,1),'MB')
json.dump(dict(cut=cut,total=total),open('/tmp/mc/work/rem_cut.json','w'))
