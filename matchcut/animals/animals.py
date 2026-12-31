"""How medieval Europe painted animals: a looping eye match cut through one 14th-century encyclopedia (The Hague, KB, KA 16).
Every miniature is laid back on its own page (reg.json: miniature -> page, measured by SIFT), so the frame is full of manuscript, never black."""
import sys,os,json,glob,re; HERE=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HERE,HERE+'/..',HERE+'/../../pipeline']
import cv2,numpy as np; from mc import *; from srgb import open_rgb
SRC={os.path.basename(f).split('.')[0]:f for s in 'cd' for f in glob.glob(f'{HERE}/../../stories/lab-animals-{s}/src/*.*')}; R=json.load(open(HERE+'/reg.json')); CACHE='/tmp/an/st'
EX,EY=640,548
# key: words, eye (percent of the miniature's width; faces seen from the front: between the eyes), screen px per percent
A={293:('a cat.',63.8,22.9,17.6),416:('a snail.',58.6,18.3,17.6),315:('an oyster.',66.7,33.3,17),171:('a seal.',69.0,23.3,17),
 143:('an elephant.',66.5,21.1,16.4),427:('a turtle.',73.3,22.9,15.6),68:('a giraffe.',70.8,15.5,16.6),71:('a crayfish.',65.4,31.8,17),55:('an owl.',42.8,21.1,18),448:('a bat.',46.8,14.8,15.4),
 151:('a hippo.',75.6,19.2,16.4),375:('a frog.',67.7,24.0,17),70:('a firefly.',59.5,24.0,17.6),249:('a squid.',72.3,20.8,16.6),387:('a scorpion.',76.2,19.0,16.4),318:('a butterfly.',68.0,34.4,17.6),
 152:('a seahorse.',75.9,25.9,16.6),317:('a panther.',77.4,20.5,16.4),436:('a tiger.',63.6,21.1,17),64:('a chameleon.',81.1,20.4,16),246:('a grasshopper.',74.5,33.6,16.6),206:('a hyena.',70.6,25.0,17),236:('a lion.',67.9,14.8,17),28:('a spider.',39.8,30.0,18)}
SEQ=[(293,2),(416,2),(315,2),(171,2)]+[(k,1) for k in (143,427,68,71,55,448,151,375)]+[(k,.5) for k in (70,249,387,318,152,317,436,64,246,206)]+[(293,3)]
rgb=lambda k: cv2.cvtColor(np.array(open_rgb(SRC[k])),cv2.COLOR_RGB2BGR)
Q=1.3                                              # stills are laid out this much larger than the frame
PAD=60; WIDE={293:300}                           # the cat is also seen from further away at the end
pad=lambda i: WIDE.get(i,PAD)
FOOT={293:61.0}                                    # where the cat's miniature hands over to the page: above the scribe's line, not through it
def still(i):
    """the page in the frame, the sharp miniature laid over it, the eye at EX,EY"""
    f=f'{CACHE}/{i}.png'
    if os.path.exists(f): return cv2.imread(f)
    r=R[str(i)]; a=rgb(f'a{i}'); a=a[:,::-1].copy() if r.get('flip') else a; p=rgb(r['page']); h,w=a.shape[:2]; _,ex,ey,u=A[i]; s=u/(w/100)*Q
    PD=pad(i); ow,oh=int((W+2*PD)*Q),int((H+2*PD)*Q); Ma=np.float64([[s,0,(EX+PD)*Q-ex*w/100*s],[0,s,(EY+PD)*Q-ey*w/100*s]])
    M3=np.vstack([np.float64(r['M']),[0,0,1]]); Mp=(np.vstack([Ma,[0,0,1]])@np.linalg.inv(M3))[:2]
    pg=cv2.warpAffine(p,Mp,(ow,oh),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0)); mp=cv2.warpAffine(np.full(p.shape[:2],255,np.uint8),Mp,(ow,oh),flags=cv2.INTER_NEAREST)
    if s<.7: aa=cv2.GaussianBlur(a,(0,0),.45/s) if s<.9 else a
    else: aa=a
    mi=cv2.warpAffine(aa,Ma,(ow,oh),flags=cv2.INTER_CUBIC); t=int(.022*w); m0=np.zeros((h,w),np.uint8); m0[t:min(h-t,int(FOOT.get(i,99)*w/100)),t:w-t]=255; mk=cv2.warpAffine(m0,Ma,(ow,oh),flags=cv2.INTER_NEAREST)
    # fine alignment of the page to the miniature (the page curves a little), then the page takes the miniature's light and colour
    g=lambda x: cv2.GaussianBlur(cv2.cvtColor(x,cv2.COLOR_BGR2GRAY),(0,0),3); W0=np.eye(3,dtype=np.float32)
    try:
        q=.5; a1=cv2.resize(g(mi),None,fx=q,fy=q); p1=cv2.resize(g(pg),None,fx=q,fy=q); cc,W0=cv2.findTransformECC(a1,p1,W0,cv2.MOTION_HOMOGRAPHY,(3,60,1e-5),cv2.resize(mk,None,fx=q,fy=q,interpolation=cv2.INTER_NEAREST),5); D=np.diag([1/q,1/q,1]); W0=D@W0@np.linalg.inv(D)
        c=np.float32([[[0,0]],[[ow,0]],[[ow,oh]],[[0,oh]]]); mv=np.abs(cv2.perspectiveTransform(c,W0.astype(np.float32))-c).max()
        if mv<90: pg=cv2.warpPerspective(p,np.linalg.inv(W0)@np.vstack([Mp,[0,0,1]]),(ow,oh),flags=cv2.INTER_CUBIC); mp=cv2.warpPerspective(np.full(p.shape[:2],255,np.uint8),np.linalg.inv(W0)@np.vstack([Mp,[0,0,1]]),(ow,oh),flags=cv2.INTER_NEAREST)
        print(i,'ecc %.3f move %.0f'%(cc,mv),'page x%.2f'%(s/r['scale']),end=' ')
    except cv2.error as e: print(i,'ecc failed',end=' ')
    # what is left (parchment is never flat) is taken out by a smooth local shift, measured inside the miniature and carried on past its edge
    q=.5; a1,p1=[cv2.resize(g(x),None,fx=q,fy=q,interpolation=cv2.INTER_AREA) for x in (mi,pg)]; wt=(cv2.erode(cv2.resize(mk,(a1.shape[1],a1.shape[0]),interpolation=cv2.INTER_NEAREST),np.ones((9,9),np.uint8))>0).astype(np.float32); p1=cv2.convertScaleAbs(p1,alpha=float(a1[wt>0].std()/max(1,p1[wt>0].std())),beta=0); p1=np.clip(p1.astype(np.float32)+a1[wt>0].mean()-p1[wt>0].mean(),0,255).astype(np.uint8)
    dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); fl=dis.calc(a1,p1,None); wt*=(np.hypot(fl[...,0],fl[...,1])<16); num=np.dstack([cv2.GaussianBlur(fl[...,c]*wt,(0,0),30) for c in (0,1)]); den=cv2.GaussianBlur(wt,(0,0),30); far=np.dstack([cv2.GaussianBlur(fl[...,c]*wt,(0,0),160) for c in (0,1)])/(cv2.GaussianBlur(wt,(0,0),160)+1e-6)[...,None]; k0=np.clip(den/.08,0,1)[...,None]; fs=(num/(den+1e-6)[...,None])*k0+far*(1-k0); fs=cv2.resize(fs,(ow,oh),interpolation=cv2.INTER_LINEAR)/q
    gx,gy=np.meshgrid(np.arange(ow,dtype=np.float32),np.arange(oh,dtype=np.float32)); pg=cv2.remap(pg,gx+fs[...,0],gy+fs[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); print('local shift up to %.0f'%np.hypot(fs[...,0],fs[...,1]).max(),end=' ')
    b=cv2.GaussianBlur(pg,(0,0),2.2); pg=cv2.addWeighted(pg,1.55,b,-.55,0)
    lm,lp=[cv2.cvtColor(x,cv2.COLOR_BGR2LAB).astype(np.float32) for x in (mi,pg)]; ring=(mk>0)&(cv2.erode(mk,np.ones((3,3),np.uint8),iterations=int(.05*w*s))==0)&(mp>0)&(lm[...,0]>150)&(lp[...,0]>150)   # the parchment around the frame
    if ring.sum()>5000: d=np.median(lm[ring],0)-np.median(lp[ring],0); lp[...,0]=np.clip(lp[...,0]*(1+d[0]/max(60,np.median(lp[ring][:,0]))),0,255); lp[...,1:]+=d[1:]; pg=cv2.cvtColor(np.clip(lp,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR); print('light',d.round(1),end=' ')
    print('page fills %.1f%%'%(100*(mp>0).mean()),flush=True)
    d=cv2.distanceTransform((mk>0).astype(np.uint8),cv2.DIST_L2,5); k=np.clip(d/(.03*w*s),0,1)[...,None]; k=k*k*(3-2*k); out=(mi*k+pg*(1-k)).astype(np.uint8)
    cv2.imwrite(f,out); return out
Z0=.74                                             # how far back the last look at the cat starts
if __name__=='__main__':
    out,mix,grid=sys.argv[1:4]; G=json.load(open(grid)); N=G['N']; beat=0; cut=[]
    for k,b in SEQ: cut.append(0 if beat==0 else int(np.floor(G['grid'][int(round(beat*2))]*FPS-.15))); beat+=b
    print('frames per shot',np.diff(cut+[N]).tolist()); im={i:still(i) for i in dict.fromkeys(k for k,_ in SEQ)}
    y=np.arange(H,dtype=np.float32)[:,None,None]; dark=lambda t: 1-t*np.float32([.845,.80,.765])[None,None,:]; sm=lambda a,b: (lambda t:t*t*(3-2*t))(np.clip((y-a)/(b-a),0,1)); V=dark(sm(1165,1400))*(1-.30*sm(150,0)); xx=np.abs(np.arange(W,dtype=np.float32)-W/2)/(W/2); V=V*(1-.16*np.clip((xx-.6)/.4,0,1)**2)[None,:,None]
    g='eb-garamond-latin-600-normal'; it='eb-garamond-latin-600-italic'; Y1,Y2=1348,1470; small=lambda t: (t,g,86,540,Y1,0,1); fit=lambda t,f=g: min(168,int(168*940/F(f,168).getlength(t)))
    TX={i:text_layer([small('This is'),(A[i][0],g,fit(A[i][0]),540,Y2,0,1)]) for i in im}; end=text_layer([small('And what is'),('this?',it,168,540,Y2,0,1)])
    rng=np.random.default_rng(5); GR=[cv2.GaussianBlur(rng.normal(0,1,(H+64,W+64)).astype(np.float32),(0,0),.8)*2.2 for _ in range(6)]; wr=writer(out,mix,N/FPS); last=len(SEQ)-1; r1=.022/FPS   # zoom speed of the first shot, per frame
    for n in range(N):
        i=max(j for j in range(len(cut)) if n>=cut[j]); k,b=SEQ[i]; e=n-cut[i]; Ln=(cut+[N])[i+1]-cut[i]; z=1+r1*e
        if i==last: t=e/Ln; v1=r1*Ln; z=Z0*(2*t**3-3*t*t+1)+(-2*t**3+3*t*t)+(t**3-t*t)*v1+(t**3-2*t*t+t)*.10      # comes back to the first frame's place at the first frame's speed: no seam
        elif i: z+=(.050 if b>=1 else .040)*max(0,1-e/5)**2.2                 # every stroke lands with a small push
        PD=pad(k); s=z/Q; M=np.float32([[s,0,EX-(EX+PD)*Q*s],[0,s,EY-(EY+PD)*Q*s]]); fr=cv2.warpAffine(im[k],M,(W,H),flags=cv2.INTER_AREA if s<.6 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)*V
        fr=put(fr,end if i==last else TX[k]); q=GR[n%6]; oy,ox=int(rng.integers(64)),int(rng.integers(64)); fr+=q[oy:oy+H,ox:ox+W,None]; wr.stdin.write(np.clip(fr,0,255).astype(np.uint8).tobytes())
    wr.stdin.close(); wr.wait(); json.dump(dict(cut=cut,N=N),open('/tmp/an/cut.json','w')); print('->',out,round(os.path.getsize(out)/1e6,1),'MB',N/FPS)
