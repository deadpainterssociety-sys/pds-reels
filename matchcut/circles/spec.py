import librosa,numpy as np,cv2,subprocess,sys
def spec(f,a,b,out,pps=110):
    """spectrogram + loudness + onset strength of f between a and b seconds, with a time ruler (pps px per second)"""
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-t',str(b-a),'-i',f,'-ac','1','-ar','22050','/tmp/mc/work/sp.wav'],check=True)
    y,sr=librosa.load('/tmp/mc/work/sp.wav',sr=22050); hop=128; S=np.abs(librosa.stft(y,n_fft=2048,hop_length=hop)); M=librosa.amplitude_to_db(librosa.feature.melspectrogram(S=S**2,sr=sr,n_mels=160,fmax=8000)**.5,ref=np.max)
    W=int((b-a)*pps); im=cv2.applyColorMap(np.clip((M[::-1]+80)/80*255,0,255).astype(np.uint8),cv2.COLORMAP_MAGMA); im=cv2.resize(im,(W,420),interpolation=cv2.INTER_AREA)
    on=librosa.onset.onset_strength(y=y,sr=sr,hop_length=hop,fmax=6000); r=librosa.feature.rms(y=y,frame_length=1024,hop_length=hop)[0]
    g=np.full((200,W,3),20,np.uint8)
    for v,c in((on/on.max(),(90,220,255)),(r/r.max(),(120,255,120))):
        p=[(int(i*hop/sr*pps),int(195-185*x)) for i,x in enumerate(v)]; cv2.polylines(g,[np.array(p)],False,c,1,cv2.LINE_AA)
    rul=np.zeros((26,W,3),np.uint8)
    for k in range(int((b-a)*10)+1):
        x=int(k/10*pps); full=(k%10==0); cv2.line(im,(x,0),(x,420),(255,255,255) if full else (90,90,90),1); cv2.line(g,(x,0),(x,200),(120,120,120) if full else (50,50,50),1)
        if k%5==0: cv2.putText(rul,f'{a+k/10:.1f}',(x+2,18),0,.42,(255,255,255),1,cv2.LINE_AA)
    cv2.imwrite(out,np.vstack([im,rul,g]),[1,90]); pk=librosa.util.peak_pick(on/on.max(),pre_max=6,post_max=6,pre_avg=25,post_avg=25,delta=.06,wait=8); print('onsets',[round(a+p*hop/sr,3) for p in pk]); print('level per 0.25 s',np.round(20*np.log10(librosa.feature.rms(y=y,frame_length=5512,hop_length=5512)[0]+1e-6)).astype(int).tolist())
if __name__=='__main__': spec(sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4],float(sys.argv[5]) if len(sys.argv)>5 else 110)
