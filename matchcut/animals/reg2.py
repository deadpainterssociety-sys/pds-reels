import sys; sys.path.insert(0,'/tmp/an'); from reg import *
KEEP=[293,416,171,143,427,55,375,236,70,249,206,68,71,349,315,152,318,448,387,28,151,317,436,64,246,131]
S=cv2.SIFT_create(20000,contrastThreshold=.02); R={}; P={}
for i in KEEP:
    k=f'a{i}'; a=img(k); pn='p'+fol(i)
    if pn not in P:
        p=img(pn); P[pn]=(p.shape,S.detectAndCompute(cv2.cvtColor(p,cv2.COLOR_BGR2GRAY),None))
    shp,(kb,db)=P[pn]; best=None; g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY)
    for w in (500,650,800):
        f=w/a.shape[1]; ga=cv2.GaussianBlur(cv2.resize(g,None,fx=f,fy=f,interpolation=cv2.INTER_AREA),(0,0),.6); ka,da=S.detectAndCompute(ga,None)
        m=[x for x,y in cv2.BFMatcher().knnMatch(da,db,k=2) if x.distance<.78*y.distance]
        src=np.float32([ka[x.queryIdx].pt for x in m])/f; dst=np.float32([kb[x.trainIdx].pt for x in m])
        # drop many-to-one matches, then robust similarity with a scale check
        u={}; 
        for q,x in enumerate(m): u.setdefault(x.trainIdx,[]).append(q)
        q=[v[0] for v in u.values() if len(v)==1]; src,dst=src[q],dst[q]; rng=np.random.default_rng(1); 
        for _ in range(6000):
            c=rng.choice(len(src),2,replace=False); v=src[c[1]]-src[c[0]]; t=dst[c[1]]-dst[c[0]]; n=np.hypot(*v)
            if n<200: continue
            z=complex(*t)/complex(*v); 
            if not .08<abs(z)<.36 or abs(np.angle(z))>.12: continue
            A=np.array([[z.real,-z.imag],[z.imag,z.real]]); o=dst[c[0]]-A@src[c[0]]; e=np.hypot(*(src@A.T+o-dst).T); inl=e<4; s=inl.sum()
            if best is None or s>best[0]: best=(int(s),src[inl],dst[inl],len(src))
    M,_=cv2.estimateAffinePartial2D(best[1],best[2],ransacReprojThreshold=4); e=np.hypot(*((best[1]@M[:,:2].T+M[:,2])-best[2]).T)
    sc=float(np.hypot(M[0,0],M[1,0])); R[str(i)]=dict(M=M.tolist(),page=pn,inl=best[0],scale=sc); print(i,T[i][5:28],pn,'scale %.3f'%sc,'inliers',best[0],'of',best[3],'err %.2f'%np.median(e),flush=True)
json.dump(R,open('/tmp/an/reg.json','w'))
