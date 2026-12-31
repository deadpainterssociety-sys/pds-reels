import cv2,numpy as np,glob,re,os,json,sys
sys.path[:0]=['/tmp/an','/home/claude/pds-reels/pipeline']; from sh2 import load
from srgb import open_rgb
SRC={}
for s in 'cd':
    for f in glob.glob(f'/home/claude/pds-reels/stories/lab-animals-{s}/src/*.*'): SRC[os.path.basename(f).split('.')[0]]=f
d,L=load('a'); T=L["cat:Miniatures from Der naturen bloeme - KB KA 16"]
fol=lambda i: re.search(r'(\d{3}[rv])',T[i]).group(1)
def img(k): return cv2.cvtColor(np.array(open_rgb(SRC[k])),cv2.COLOR_RGB2BGR)
if __name__=='__main__':
    S=cv2.SIFT_create(5000); R={}
    for k in sorted(SRC):
        if k[0]!='a': continue
        i=int(k[1:]); a=img(k); p=img('p'+fol(i)); fa=900/a.shape[1]; ga=cv2.resize(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY),None,fx=fa,fy=fa,interpolation=cv2.INTER_AREA); gp=cv2.cvtColor(p,cv2.COLOR_BGR2GRAY)
        ka,da=S.detectAndCompute(ga,None); kb,db=S.detectAndCompute(gp,None); m=[x for x,y in cv2.BFMatcher().knnMatch(da,db,k=2) if x.distance<.72*y.distance]
        M,inl=cv2.estimateAffinePartial2D(np.float32([ka[x.queryIdx].pt for x in m]),np.float32([kb[x.trainIdx].pt for x in m]),ransacReprojThreshold=2.5)
        A=M.copy(); A[:,:2]*=fa; sc=float(np.hypot(A[0,0],A[1,0])); R[k]=dict(M=A.tolist(),page='p'+fol(i),inl=int(inl.sum()),n=len(m),scale=sc,wh=[a.shape[1],a.shape[0]],pwh=[p.shape[1],p.shape[0]])
        print(k,T[i][5:30],a.shape[1],a.shape[0],'page',p.shape[1],p.shape[0],'scale %.3f'%sc,'inliers',int(inl.sum()),len(m),flush=True)
    json.dump(R,open('/tmp/an/reg.json','w'))
