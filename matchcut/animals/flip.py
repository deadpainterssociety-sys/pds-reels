import sys; sys.path.insert(0,'/tmp/an'); from reg import *
R=json.load(open('/tmp/an/reg.json')); a=img('a427')[:,::-1].copy(); p=img('p127r'); S=cv2.SIFT_create(20000,contrastThreshold=.02)
kb,db=S.detectAndCompute(cv2.cvtColor(p,cv2.COLOR_BGR2GRAY),None); f=.24; ka,da=S.detectAndCompute(cv2.resize(cv2.cvtColor(a,cv2.COLOR_BGR2GRAY),None,fx=f,fy=f,interpolation=cv2.INTER_AREA),None)
m=[x for x,y in cv2.BFMatcher().knnMatch(da,db,k=2) if x.distance<.75*y.distance]
M,inl=cv2.estimateAffinePartial2D(np.float32([ka[x.queryIdx].pt for x in m])/f,np.float32([kb[x.trainIdx].pt for x in m]),ransacReprojThreshold=4)
print(inl.sum(),len(m),np.hypot(M[0,0],M[1,0]),a.shape); R['427']=dict(M=M.tolist(),page='p127r',inl=int(inl.sum()),scale=float(np.hypot(M[0,0],M[1,0])),flip=True); json.dump(R,open('/tmp/an/reg.json','w'))
cv2.imwrite('/tmp/an/w/turtle.jpg',a[:, 1200:][::2,::2])
