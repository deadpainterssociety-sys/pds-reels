import sys; sys.path.insert(0,'/tmp/mc'); import cv2,json,numpy as np, fit as T
c=json.load(open('/tmp/mc/work/cir_cut.json')); cap=cv2.VideoCapture('/tmp/mc/out/follow-the-circle.mp4'); fr=[]
while True:
    ok,f=cap.read()
    if not ok: break
    fr.append(f)
nc=c['cut'][-1]; dev=[]; cells=[]
for i,(n,k) in enumerate(zip(c['cut'],c['seq'])):
    z=1+.09*(n/nc)**1.6; R=430*z; im=fr[n]; L=cv2.GaussianBlur(cv2.cvtColor(im.astype(np.float32)/255,cv2.COLOR_BGR2LAB),(0,0),4)
    es=[T.edge(L,(540+dx,800+dy,R+dr,R+dr,0),7) for dx in(-20,0,20) for dy in(-20,0,20) for dr in(-20,0,20)]; cap_=np.percentile(np.concatenate(es),80); sc=lambda p:np.minimum(T.edge(L,p,7),cap_).mean()
    b=max(((sc((540+dx,800+dy,R+dr,R+dr,0)),dx,dy,dr) for dx in range(-24,25,4) for dy in range(-24,25,4) for dr in range(-24,25,4))); dev.append(((b[1]**2+b[2]**2)**.5,abs(b[3]),k,b[1:]))
    v=im.copy(); cv2.circle(v,(540,800),int(R),(0,255,0),2,cv2.LINE_AA); v=cv2.resize(v[240:1360],(260,270),interpolation=cv2.INTER_AREA); cv2.putText(v,f"{i+1} {k}",(4,13),0,.4,(0,255,255),1,cv2.LINE_AA); cells.append(v)
d=np.array([x[:2] for x in dev],float); print('centre: median %.0f px, 90%% within %.0f | radius: median %.0f px, 90%% within %.0f (circle radius 430-470 px)'%(np.median(d[:,0]),np.percentile(d[:,0],90),np.median(d[:,1]),np.percentile(d[:,1],90))); print([x[2:] for x in dev if x[0]>9 or x[1]>9])
cv2.imwrite('/tmp/mc/work/ringcheck.jpg',np.vstack([np.hstack(cells[i:i+10]) for i in range(0,50,10)]),[1,90])
