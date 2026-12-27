import dlib, cv2, numpy as np, os, json, glob
B='/usr/local/lib/python3.13/dist-packages/face_recognition_models/models/'
sp=dlib.shape_predictor(B+'shape_predictor_68_face_landmarks.dat'); hog=dlib.get_frontal_face_detector(); cnn=dlib.cnn_face_detection_model_v1(B+'mmod_human_face_detector.dat')
def lm(img):
    """landmarks of the main face: eyes' centre points and mouth, in image pixels"""
    H,W=img.shape[:2]; best=None
    for size in (900,600,1300):
        s=size/max(H,W); im=cv2.resize(img,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
        g=cv2.createCLAHE(3.0,(8,8)).apply(cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)); rgb=cv2.cvtColor(g,cv2.COLOR_GRAY2RGB)
        ds=[(d.confidence,d.rect,'cnn') for d in cnn(rgb,0)] or [(c,d,'hog') for d,c,_ in zip(*hog.run(rgb,1,-0.3))]
        if not ds: continue
        c,r,how=max(ds,key=lambda x:x[0]*1.0+ (x[1].width()/size))
        q=sp(rgb,r); P=np.array([[q.part(i).x,q.part(i).y] for i in range(68)],float)/s
        cand=(c,P,how)
        if best is None or c>best[0]: best=cand
        if how=='cnn' and c>0.8: break
    return best
if __name__=='__main__':
    out={}; cells=[]
    for f in sorted(glob.glob('/tmp/mc/lab-rembrandt/src/r*')):
        k=os.path.basename(f).split('.')[0][1:]; img=cv2.imread(f)
        if img is None: print(k,'unreadable'); continue
        s=2600/max(img.shape[:2]); 
        if s<1: img=cv2.resize(img,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
        cv2.imwrite(f'/tmp/mc/work/{k}.png',img); b=lm(img)
        if b is None: print(k,'NO FACE',img.shape); out[k]=None; v=img
        else:
            c,P,how=b; el=P[36:42].mean(0); er=P[42:48].mean(0); m=P[48:68].mean(0); out[k]=dict(l=el.tolist(),r=er.tolist(),m=m.tolist(),conf=float(c),wh=[img.shape[1],img.shape[0]])
            v=img.copy(); d=np.linalg.norm((el+er)/2-m); 
            for p in P[36:68]: cv2.circle(v,tuple(int(x) for x in p),max(2,int(d*.02)),(0,255,0),-1)
            cx,cy=(el+er)/2; a=int(d*1.9); x0,y0=max(0,int(cx-a)),max(0,int(cy-a*.9)); v=v[y0:y0+2*a,x0:x0+2*a]; print(k,how,round(float(c),2),'eye-mouth px',round(d))
        v=cv2.resize(v,(300,300)); cv2.putText(v,k,(8,28),0,.8,(0,255,255),2); cells.append(v)
    json.dump(out,open('/tmp/mc/work/rem_lm.json','w'),indent=0)
    while len(cells)%8: cells.append(np.zeros((300,300,3),np.uint8))
    cv2.imwrite('/tmp/mc/work/lm_sheet.jpg',np.vstack([np.hstack(cells[i:i+8]) for i in range(0,len(cells),8)]))
