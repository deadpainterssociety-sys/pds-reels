import cv2, numpy as np, json, math, os, subprocess, sys
sys.path.insert(0,'/tmp/mc'); from mc import *
src=open('/tmp/mc/rembrandt.py').read(); src=src[:src.index("cut=[]; i=0")]; exec(src); LM=json.load(open('/tmp/mc/work/rem_lm2.json')); P0=P; P=lambda k:'/tmp/mc/lab-rem-h/src/beret_4.jpg' if k=='1634b' else P0(k)          # LM, P(), aligned(): eyes locked at (540,770), eye-mouth 296 px
R=json.load(open('/tmp/mc/work/rem_map.json')); T=lambda m: next(t0+(m-a) for a,b,t0 in R['map'] if a-1e-6<=m<b)
# (scan, years left = 1669 - the museum's date, attack of the note it lands on in the recording)
SEQ=[('1669c',0,.09),('1652',17,.29),('1628',41,.485),('1629d',41,.67),
 ('1629a',40,2.835),('1629c',40,3.00),('1630',39,3.18),('1632',37,3.355),
 ('1633a',36,6.04),('1634a',35,6.21),('1634b',35,6.37),('1635',34,6.545),('1640',29,6.87),('1642a',27,7.20),('1642b',27,7.53),
 ('1645',24,11.77),('1652',17,12.11),('1657',14,12.44),('1655',12,12.76),('1658',11,13.08),('1659a',10,13.40),('1659c',10,13.72),('1660a',9,13.885),('1661',8,14.05),
 ('1662',7,14.38),('1665',4,15.005),('1669c',0,15.725)]
LEAD=.018; total=R['end']; N=round(total*FPS); cut=[max(0,round((T(m)-LEAD)*FPS)) for _,_,m in SEQ]; ADJ={7:1,22:1,24:1,26:2}; cut=[c+ADJ.get(i,0) for i,c in enumerate(cut)]; cut[0]=0; print('cut lengths (frames)',np.diff(cut+[N]).tolist(),'%.2f s'%(N/FPS),len({k for k,_,_ in SEQ}),'portraits')
NS=len(SEQ); HIT={3:.075,7:.06,NS-3:.05,NS-2:.05,NS-1:.06}      # the long notes and the chords land with a small punch
def tone(im):
    """bring every face to about the same light, so the cut is seen in the face and not in the exposure"""
    z=Z; y0,y1,x0,x1=int(560*z),int(1130*z),int(330*z),int(750*z); f=cv2.cvtColor(im[y0:y1,x0:x1],cv2.COLOR_BGR2LAB)[...,0]; p=np.percentile(f,68)/255; g=np.clip(math.log(.60)/math.log(max(.05,min(.95,p))),.62,1.22); g=1+(g-1)*.8
    return cv2.LUT(im,np.clip(255*(np.arange(256)/255.0)**g,0,255).astype(np.uint8)),p,g
def aligned(k):
    """eyes on one point, eye-to-mouth distance the same; past the edge of a small panel the picture goes on as a soft blur of its own colours"""
    img=cv2.imread(P(k)); L=LM[k]; f=img.shape[1]/L['wh'][0]; h,w=img.shape[:2]
    if k=='1633a':
        g=(img.min(2)>200).astype(np.uint8); n,lab=cv2.connectedComponents(g)
        for c in {lab[0,0],lab[0,w-1],lab[h-1,0],lab[h-1,w-1]}-{0}: img[cv2.dilate((lab==c).astype(np.uint8),np.ones((15,15),np.uint8))>0]=(12,20,38)
    l,r,m=[np.array(L[x])*f for x in('l','r','m')]; e=(l+r)/2; roll=math.degrees(math.atan2(r[1]-l[1],r[0]-l[0])); rot=max(-6,min(6,roll))*0.8; s=D/np.linalg.norm(m-e)*Z*{'1628':1.10,'1655':1.06}.get(k,1); ow,oh=int(W*Z),int(H*Z)
    t=int(.012*w); img=img[t:h-t,t:w-t]; e=e-t
    if s<0.7: q=s*1.5; img=cv2.resize(img,None,fx=q,fy=q,interpolation=cv2.INTER_AREA); e=e*q; s=s/q
    M=cv2.getRotationMatrix2D(tuple(e),rot,s); M[0,2]+=EX*Z-e[0]; M[1,2]+=EY*Z-e[1]
    out=cv2.warpAffine(img,M,(ow,oh),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101); msk=cv2.warpAffine(np.full(img.shape[:2],255,np.uint8),M,(ow,oh),flags=cv2.INTER_NEAREST)
    if s>1.2: b=cv2.GaussianBlur(out,(0,0),1.6); out=cv2.addWeighted(out,1.45,b,-0.45,0)
    if msk.min()==0:
        sm=cv2.resize(out,None,fx=.125,fy=.125,interpolation=cv2.INTER_AREA); ms=cv2.resize(msk,(sm.shape[1],sm.shape[0]),interpolation=cv2.INTER_AREA)>250; ext=cv2.inpaint(sm,(~ms).astype(np.uint8),3,cv2.INPAINT_TELEA); ext=cv2.GaussianBlur(ext,(0,0),11); ext=cv2.resize(ext,(ow,oh),interpolation=cv2.INTER_CUBIC).astype(np.float32)
        d=cv2.distanceTransform((msk==0).astype(np.uint8),cv2.DIST_L2,5); ext*=(1-.6*np.clip(d/(420*Z),0,1)**.8)[...,None]; din=cv2.distanceTransform(cv2.copyMakeBorder((msk>0).astype(np.uint8),1,1,1,1,cv2.BORDER_CONSTANT,value=1),cv2.DIST_L2,5)[1:-1,1:-1]; wt=np.clip((din-3)/(70*Z),0,1); wt=(wt*wt*(3-2*wt))[...,None]; out=(out*wt+ext*(1-wt)).astype(np.uint8)
    return out
if __name__=='__main__':
    im={}
    for k in {x[0] for x in SEQ}: im[k],p,g=tone(aligned(k)); print(k,'face light %.2f gamma %.2f'%(p,g))
    V=vignette(top=200,bottom=900,ts=.55,bs=.72); G='eb-garamond-latin-600-normal'
    lab={1:text_layer([("year left to live",G,94,540,1488,0,1)])}; many=text_layer([("years left to live",G,94,540,1488,0,1)]); num={a:text_layer([(str(a),G,300,540,1284,0,1)]) for a in {x[1] for x in SEQ}}; big={a:text_layer([(str(a),G,344,540,1276,0,1)]) for a in (41,)}
    end=text_layer([("Rembrandt painted",G,102,540,1352,0,1),("every one himself.",G,102,540,1466,0,1)])
    rng=np.random.default_rng(3); GR=[cv2.GaussianBlur(rng.normal(0,1,(H+64,W+64)).astype(np.float32),(0,0),.8)*3.2 for _ in range(6)]
    out=sys.argv[1] if len(sys.argv)>1 else '/tmp/mc/out/rembrandt-grows-old.mp4'; wr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','/tmp/mc/work/rem_mix.wav','-t',f'{N/FPS:.3f}','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','medium','-crf','20','-c:a','aac','-b:a','256k','-movflags','+faststart',out],stdin=subprocess.PIPE)
    last=len(SEQ)-1; ZE=1.06
    for n in range(N):
        i=max(j for j in range(len(cut)) if n>=cut[j]); k,a,_=SEQ[i]; e=n-cut[i]; L=(cut+[N])[i+1]-cut[i]
        z=1.0+(.022*e/L if L>12 else 0)                                   # held faces come slowly closer
        if i==last: z=1+(ZE-1)*(e/L)
        if i==0: z=ZE                                                     # the first frame is the last one: the loop has no seam
        if i in HIT: z+=HIT[i]*max(0,1-e/5)**2.2
        s=z/Z; M=np.float32([[s,0,EX-EX*Z*s],[0,s,EY-EY*Z*s]]); fr=cv2.warpAffine(im[k],M,(W,H),flags=cv2.INTER_AREA if s<.95 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)*V
        te=e/FPS
        if i==last and te>1.05: fr=put(fr,end,min(1,(te-1.05)/.18))
        else:
            h=max(0,1-(te-.82)/.16) if i==last and te>.82 else 1
            fr=put(fr,lab.get(a,many),h); fr=put(fr,big[a] if (i==3 and e<3) else num[a],h)
        g=GR[n%6]; oy,ox=int(rng.integers(64)),int(rng.integers(64)); fr+=g[oy:oy+H,ox:ox+W,None]; wr.stdin.write(np.clip(fr,0,255).astype(np.uint8).tobytes())
    wr.stdin.close(); wr.wait(); json.dump(dict(cut=cut,N=N),open('/tmp/mc/work/rem_cut.json','w')); print('->',out,round(os.path.getsize(out)/1e6,1),'MB')
    cap=cv2.VideoCapture(out); F=[]
    while True:
        ok,f=cap.read()
        if not ok: break
        F.append(cv2.resize(f,(216,384),interpolation=cv2.INTER_AREA))
    cells=[]
    for q in [c+min(1,0) for c in cut]+[N-60,N-30,N-1]: v=F[min(q,len(F)-1)].copy(); cv2.putText(v,f'f{q}',(4,14),0,.42,(0,255,255),1,cv2.LINE_AA); cells.append(v)
    while len(cells)%11: cells.append(np.zeros_like(cells[0]))
    cv2.imwrite('/tmp/mc/work/rem2.jpg',np.vstack([np.hstack(cells[i:i+11]) for i in range(0,len(cells),11)]),[1,90]); print(len(F),'frames')
