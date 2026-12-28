import cv2,numpy as np,os,sys
def sheet(files,out,cols=6,cell=(420,440),grid=True):
    cells=[]
    for f in files:
        i=cv2.imread(f); 
        if i is None: print('unreadable',f); continue
        h,w=i.shape[:2]; s=min(cell[0]/w,(cell[1]-20)/h); v=cv2.resize(i,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); c=np.zeros((cell[1],cell[0],3),np.uint8); c[:v.shape[0],:v.shape[1]]=v
        if grid:
            for g in range(1,10):
                x=int(v.shape[1]*g/10); y=int(v.shape[0]*g/10); t=2 if g==5 else 1; cv2.line(c,(x,0),(x,v.shape[0]),(255,255,255),t); cv2.line(c,(0,y),(v.shape[1],y),(255,255,255),t)
        cv2.putText(c,f'{os.path.basename(f).split(".")[0]} {w}x{h}',(4,cell[1]-5),0,.5,(0,255,255),1,cv2.LINE_AA); cells.append(c)
    while len(cells)%cols: cells.append(np.zeros((cell[1],cell[0],3),np.uint8))
    cv2.imwrite(out,np.vstack([np.hstack(cells[i:i+cols]) for i in range(0,len(cells),cols)]),[1,86])
if __name__=='__main__':
    d,out=sys.argv[1:3]; skip=set(sys.argv[3].split(',')) if len(sys.argv)>3 else set()
    fs=[f'{d}/{f}' for f in sorted(os.listdir(d)) if f.split('.')[0] not in skip and f.lower().endswith(('jpg','jpeg','png'))]; sheet(fs,out); print(len(fs))
