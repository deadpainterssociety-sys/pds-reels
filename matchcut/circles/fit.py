"""fit an ellipse to the real edge of each painted circle, starting from a rough guess (x, y as fractions; r as a fraction of the width)"""
import cv2,numpy as np,json,os,sys
from scipy.optimize import minimize
D=['lab-circ-a','lab-circ-b','lab-circ-c','lab-circ-d','lab-circ-e','lab-circ-f','lab-circles']
FILES={}
for d in D:
    p=f'/tmp/mc/{d}/src'
    if os.path.isdir(p):
        for f in sorted(os.listdir(p)):
            if f.lower().endswith(('jpg','jpeg','png')): FILES.setdefault(f.rsplit('.',1)[0],f'{p}/{f}')
R0=200; M=2.0; A=np.linspace(0,2*np.pi,240,endpoint=False)
def crop(k,g):
    i=cv2.imread(FILES[k]); h,w=i.shape[:2]; x,y,r=g[0]*w,g[1]*h,g[2]*w; s=R0/r; n=int(2*R0*M); T=np.float32([[s,0,n/2-x*s],[0,s,n/2-y*s]]); q=1
    if s<.7: q=max(s*1.4,1e-3); i=cv2.resize(i,None,fx=q,fy=q,interpolation=cv2.INTER_AREA)
    T2=T.copy(); T2[:,:2]/=q; return cv2.warpAffine(i,T2,(n,n),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE),T,(w,h)
def pts(p,k=1.0):
    cx,cy,a,b,t=p; c,s=np.cos(t),np.sin(t); X=k*a*np.cos(A); Y=k*b*np.sin(A); return cx+c*X-s*Y, cy+s*X+c*Y
def samp(L,x,y): return cv2.remap(L,x.astype(np.float32)[None],y.astype(np.float32)[None],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)[0]
def edge(L,p,w=4):
    m=(p[2]+p[3])/2; a=samp(L,*pts(p,1+w/m)); b=samp(L,*pts(p,1-w/m)); return np.sqrt(((a-b)**2).sum(1))
def score(L,p,cap): return np.minimum(edge(L,p),cap).mean()
def fit(k,g,ecc=True,span=.16,sig=3):
    im,T,(w,h)=crop(k,g); L=cv2.GaussianBlur(cv2.cvtColor(im.astype(np.float32)/255,cv2.COLOR_BGR2LAB),(0,0),sig); n=im.shape[0]; c=n/2
    es=[edge(L,(c+dx,c+dy,R0+dr,R0+dr,0)) for dx in(-20,0,20) for dy in(-20,0,20) for dr in(-20,0,20)]; cap=np.percentile(np.concatenate(es),80)
    best=max(((score(L,(c+dx,c+dy,R0+dr,R0+dr,0),cap),(c+dx,c+dy,R0+dr,R0+dr,0)) for dx in np.arange(-span,span+.01,.04)*R0 for dy in np.arange(-span,span+.01,.04)*R0 for dr in np.arange(-span,span+.01,.03)*R0),key=lambda v:v[0])
    f=lambda q:-score(L,(q[0],q[1],q[2],q[2],0),cap); r=minimize(f,best[1][:3],method='Nelder-Mead',options=dict(xatol=.05,fatol=1e-5,initial_simplex=[np.array(best[1][:3])+d for d in ([0,0,0],[5,0,0],[0,5,0],[0,0,5])])); P=(r.x[0],r.x[1],r.x[2],r.x[2],0.0); sc=-r.fun
    if ecc:
        f5=lambda q:-score(L,(q[0],q[1],q[2]*(1+q[3]),q[2]*(1-q[3]),q[4]),cap)+4*max(0,abs(q[3])-.07)*cap
        for t0 in (0,.8,1.57,2.35):
            r5=minimize(f5,[P[0],P[1],P[2],.02,t0],method='Nelder-Mead',options=dict(xatol=.01,fatol=1e-5,maxiter=900,initial_simplex=[np.array([P[0],P[1],P[2],.02,t0])+d for d in np.vstack([np.zeros(5),np.diag([4,4,4,.03,.5])])]))
            if -r5.fun>sc*1.02: q=r5.x; P=(q[0],q[1],q[2]*(1+q[3]),q[2]*(1-q[3]),q[4]); sc=-r5.fun
    s=T[0,0]; X=(P[0]-T[0,2])/s; Y=(P[1]-T[1,2])/s; return dict(x=X/w,y=Y/h,a=P[2]/s/w,b=P[3]/s/w,t=float(P[4]),sc=float(sc/cap)),im,P
def view(res,out,cols=7,cell=330):
    cells=[]
    for k,(d,im,P) in res.items():
        v=cv2.resize(im,(cell,cell),interpolation=cv2.INTER_AREA); f=cell/im.shape[0]; x,y=pts(P); pp=np.stack([x*f,y*f],1); 
        for j in range(0,240,6): cv2.line(v,tuple(int(z) for z in pp[j]),tuple(int(z) for z in pp[(j+3)%240]),(0,255,0),1,cv2.LINE_AA)
        cv2.rectangle(v,(0,0),(cell,17),(0,0,0),-1); cv2.putText(v,f"{k} {d['sc']:.2f} e{min(d['a'],d['b'])/max(d['a'],d['b']):.3f}",(3,13),0,.42,(0,255,255),1,cv2.LINE_AA); cells.append(v)
    while len(cells)%cols: cells.append(np.zeros((cell,cell,3),np.uint8))
    cv2.imwrite(out,np.vstack([np.hstack(cells[i:i+cols]) for i in range(0,len(cells),cols)]),[1,90])
if __name__=='__main__':
    G=json.load(open(sys.argv[1])); res={}
    for k,g in G.items():
        k0=k.split('@')[0]
        try: res[k]=fit(k0,g[:3],*(g[3:4] or [True]))
        except Exception as e: print(k,'FAILED',repr(e)[:100])
    json.dump({k:v[0] for k,v in res.items()},open(sys.argv[2],'w'),indent=0); view(res,sys.argv[3]); print({k:round(v[0]['sc'],2) for k,v in res.items()})
