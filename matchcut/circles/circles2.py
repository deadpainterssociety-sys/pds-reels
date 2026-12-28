import cv2, numpy as np, json, os, subprocess, sys, math
sys.path.insert(0,'/tmp/mc'); from mc import *; from fit import FILES
F=json.load(open('/tmp/mc/f2.json')); F.update(json.load(open('/tmp/mc/f1.json'))); F3=json.load(open('/tmp/mc/f3.json'))
F3['claesz'].update(a=F3['claesz']['a']*.962,b=F3['claesz']['b']*.962,x=F3['claesz']['x']-.0006,y=F3['claesz']['y']+.004)
for k in ('claesz','kliun_1','geometer_1','hildegard_1','knot_1','sowerc_1','leger_1','bleriot_1','concentric_1@b','hilanderas_1','moonpine_2','incircle_1','several_1','senecio_1','dore_2'): F[k]=F3[k]
F.update(json.load(open('/tmp/mc/f4.json')))
def man(x,y,r,e=1,t=0): return dict(x=x,y=y,a=r*(2/(1+e)),b=r*(2*e/(1+e)),t=t,sc=1)
OV=json.load(open('/tmp/mc/over.json')) if os.path.exists('/tmp/mc/over.json') else {}
for k,v in OV.items(): F[k]=man(*v)
CX,CY,R0,Z=540,800,430,1.12
# crop box (what is painting, not wall, paper or frame), how the picture goes on past its edge, brightness lift
BOX={'sinai_2':(.03,.012,.985,.985),'zodiac_1':(.012,.006,.988,.994),'wedge_1':(.028,.03,.972,.955),'kleesun_1':(.012,.018,.988,.985),'moonpine_2':(.012,.012,.988,.988),'eclipse_1':(.072,.082,.93,.905),'concentric_1@b':(.012,.018,.988,.985),
 'redonvision_1':(.262,.248,.735,.718),'cretiluna_2':(.004,.004,.985,.996),'koson_2':(.055,.075,.925,.985),'koson_3':(.06,.08,.935,.97),'whistler_1':(.05,.035,.96,.97),'leger_1':(.085,.07,.925,.935),'giovanni_1':(.005,.008,.995,.99),'hildegard_1':(.02,.035,.99,.965),
 'malevich_3':(.4245,.2255,.5625,.473),'ascent_1':(.012,.006,.988,.994),'olive_2':(.004,.006,.996,.994),'jahangir_1':(.02,.015,.98,.985),'melencolia':(.02,.01,.98,.99),'cotan_1':(.05,.004,.996,.996),'geometer_1':(.004,.004,.996,.985),'dore_2':(.01,.01,.99,.99),'knot_1':(.03,.03,.97,.97)}
REFLECT={'sowerc_1','redvine_1','olive_2','gypsy_1','kleesun_1','comp8_2','whistler_1','folies_1','folies_2','vallotton_2','several_1','incircle_1','concentric_1@b','senecio_1','cezanne_2','snake_1','koson_2','koson_3','moonfried_1','wedge_1','cretigiove_2','cretiluna_2','munchsun_2','bleriot_1','leger_1','sinai_2'}
LIFT={'arnolfini':1.45,'claesz':1.4,'chardin_1':1.3,'astronomer':1.25,'campin_2':1.2,'manetb_1':1.25,'hilanderas_1':1.5,'cretiluna_2':1.1,'dore_2':1.25,'boullee_2':1.3,'cretigiove_2':1.1}
FADE={'ascent_1':(1.015,1.16)}   # outside the tunnel the picture is night anyway: it goes to black, small nude souls included
def prep(k,f=Z):
    e=F[k]; k0=k.split('@')[0]; img=cv2.imread(FILES[k0]); h,w=img.shape[:2]; ow,oh=int(W*f),int(H*f); c,s=math.cos(e['t']),math.sin(e['t']); Q=np.array([[c,-s],[s,c]]); S=Q@np.diag([R0*f/(e['a']*w),R0*f/(e['b']*w)])@Q.T; ctr=np.array([e['x']*w,e['y']*h]); up=np.sqrt(np.linalg.det(S)); q=1
    x0,y0,x1,y1=BOX.get(k,(0,0,1,1)); img=img[int(y0*h):int(y1*h),int(x0*w):int(x1*w)]; ctr=ctr-np.array([int(x0*w),int(y0*h)])
    if up<.7: q=up*1.4; img=cv2.resize(img,None,fx=q,fy=q,interpolation=cv2.INTER_AREA)
    if k in LIFT: img=cv2.LUT(img,np.clip(255*(np.arange(256)/255.0)**(1/LIFT[k]),0,255).astype(np.uint8))
    if up/f>2.2:
        m=1.25; bx=[int(max(0,ctr[0]-m*CX*f/up)),int(max(0,ctr[1]-m*CY*f/up)),int(min(img.shape[1],ctr[0]+m*(ow-CX*f)/up)),int(min(img.shape[0],ctr[1]+m*(oh-CY*f)/up))]; img=img.copy(); r_=img[bx[1]:bx[3],bx[0]:bx[2]]; img[bx[1]:bx[3],bx[0]:bx[2]]=cv2.fastNlMeansDenoisingColored(r_,None,1.6,7,5,15)
    T=np.array([CX*f,CY*f])-S@ctr; M=np.float32(np.hstack([S/q,T[:,None]])); out=cv2.warpAffine(img,M,(ow,oh),flags=cv2.INTER_LANCZOS4 if up/f>1.5 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT_101)
    if up/f>1.3: b=cv2.GaussianBlur(out,(0,0),1.1+up/f*.45); out=cv2.addWeighted(out,1.45,b,-.45,0)
    msk=cv2.warpAffine(np.full(img.shape[:2],255,np.uint8),M,(ow,oh),flags=cv2.INTER_NEAREST); miss=100*(msk==0).mean()
    if msk.min()==0:   # past its edge the painting goes on as a soft, darkening blur of its own colours: no black bars, nothing invented
        ys,xs=np.where(msk>0); X0,X1,Y0,Y1=xs.min(),xs.max(),ys.min(),ys.max(); sm=cv2.resize(out,None,fx=.125,fy=.125,interpolation=cv2.INTER_AREA); ms=(cv2.resize(msk,(sm.shape[1],sm.shape[0]),interpolation=cv2.INTER_AREA)>250)
        yy=np.clip(np.arange(sm.shape[0]),np.where(ms.any(1))[0].min()+2,np.where(ms.any(1))[0].max()-2); xx=np.clip(np.arange(sm.shape[1]),np.where(ms.any(0))[0].min()+2,np.where(ms.any(0))[0].max()-2)
        ext=cv2.GaussianBlur(sm[yy][:,xx],(0,0),9); ext=cv2.GaussianBlur(ext,(0,0),6); ext=cv2.resize(ext,(ow,oh),interpolation=cv2.INTER_CUBIC).astype(np.float32)
        d=cv2.distanceTransform((msk==0).astype(np.uint8),cv2.DIST_L2,5); ext*=(1-.72*np.clip(d/(420*f),0,1)**.8)[...,None]
        din=cv2.distanceTransform(cv2.copyMakeBorder((msk>0).astype(np.uint8),1,1,1,1,cv2.BORDER_CONSTANT,value=1),cv2.DIST_L2,5)[1:-1,1:-1]; wt=np.clip((din-3)/(46*f),0,1); wt=(wt*wt*(3-2*wt))[...,None]; out=(out*wt+ext*(1-wt)).astype(np.uint8)
    if k in FADE:
        yy,xx=np.ogrid[:oh,:ow]; rr=np.sqrt((xx-CX*f)**2+(yy-CY*f)**2)/(R0*f); a,b=FADE[k]; g=1-np.clip((rr-a)/(b-a),0,1); out=(out*(g*g*(3-2*g))[...,None]).astype(np.uint8)
    return out,up/f,miss
if __name__=='__main__':
    ks=sys.argv[2].split(',') if len(sys.argv)>2 and sys.argv[2] else [k for k in F]; ring=len(sys.argv)>3; cells=[]; V=vignette(top=200,bottom=620,ts=.5,bs=.45)
    for k in ks:
        o,up,miss=prep(k); fr=cv2.warpAffine(o,np.float32([[1/Z,0,0],[0,1/Z,0]]),(W,H),flags=cv2.INTER_AREA)*V; y=fr[...,::-1]@np.array([.2126,.7152,.0722]); v=cv2.resize(fr.astype(np.uint8),(216,384),interpolation=cv2.INTER_AREA)
        if ring: cv2.circle(v,(108,160),86,(0,255,0),1,cv2.LINE_AA)
        cv2.rectangle(v,(0,0),(216,15),(0,0,0),-1); cv2.putText(v,f'{k} x{up:.1f} {miss:.0f}% L{y.mean():.0f}',(2,11),0,.36,(0,255,255),1,cv2.LINE_AA); cells.append(v)
    c=11
    while len(cells)%c: cells.append(np.zeros((384,216,3),np.uint8))
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(cells[i:i+c]) for i in range(0,len(cells),c)]),[1,90]); print(len(ks))
