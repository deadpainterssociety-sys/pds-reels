import sys,json,os,subprocess,math; sys.path.insert(0,'/tmp/mc'); from circles2 import *; import soundfile as sf
GEARS=[(4,['kliun_1','sunmonet','kleesun_1','sowerc_1']),(6,['redvine_1','munchsun_2','snake_1','gypsy_1','cretiluna_2','starry']),(8,['cretigiove_2','whistler_1','koson_3','koson_2','folies_1','nightcafe_1','manetb_1','claesz']),
 (12,['arnolfini','campin_2','utamaro_2','astronomer','ambassadors','melencolia','cezanne_2','sunflowers_1','giottob_1','sinai_2','rublev_1','grune_2']),(8,['zodiac_1','sins','geometer_1','giovanni_1','hildegard_1','moonpine_2','senecio_1','wedge_1']),
 (11,['bleriot_1','concentric_1@b','leger_1','knot_1','incircle_1','dore_2','redonvision_1','eclipse_1','several_1','comp8_2','malevich_3'])]
BAR=json.load(open('/tmp/mc/work/zbars.json')); LEAD=.016; A0=BAR[-1]-LEAD-319/FPS; HOLD=3.55
seq=[];
for (n,ks),a,b in zip(GEARS,BAR[:-1],BAR[1:]):
    assert n==len(ks),(n,len(ks)); seq+=[(k,a+(b-a)*i/n) for i,k in enumerate(ks)]
seq.append(('balloon_1',BAR[-1])); cut=[max(0,round((t-LEAD-A0)*FPS)) for _,t in seq]; cut[0]=0; NW=len(seq); nc=cut[-1]; N=nc+round(HOLD*FPS); total=N/FPS; tc=nc/FPS
print('works',NW,'cut lengths in frames',np.diff(cut).tolist(),'duration %.2f'%total,'choir frame',nc); assert min(np.diff(cut))>=3 and len({k for k,_ in seq})==NW
FM=2.6*Z; im={k:prep(k)[0] for k,_ in seq[:-1]}; eye=prep('balloon_1',FM)[0]
# music
subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{A0:.4f}','-t',f'{total:.3f}','-i','/tmp/mc/lab-music/src/music/m_zadok.oga','-ar','48000','-ac','2','/tmp/mc/work/cir_a.wav'],check=True)
x,sr=sf.read('/tmp/mc/work/cir_a.wav'); mo=(x**2).mean(1); win=int(sr*.9); c=int((BAR[-1]-A0-.012)*sr); env=10*np.log10(np.array([mo[max(0,min(i,c-win//2)-win//2):min(c,i+win//2)].mean() for i in range(0,c,480)]).repeat(480)[:c]+1e-9)
tt=np.arange(len(mo))/sr; gain=np.zeros(len(mo)); gain[:c]=np.clip(-23.5+4*(tt[:c]/tc)-env,-6,20); chg=-12.0-10*np.log10(mo[c+int(.15*sr):c+int(2.5*sr)].mean()); gain[:c]=np.convolve(np.pad(gain[:c],(sr//4,sr//4),mode='edge'),np.ones(sr//2)/(sr//2),'valid')[:c]; gain[c:]=chg; k=int(sr*.012); gain[c-k:c]=np.linspace(gain[c-k-1],chg,k)
y=x*10**(gain/20)[:,None]*(np.clip((total-tt)/.85,0,1)*np.clip(tt/.012,0,1))[:,None]; sf.write('/tmp/mc/work/cir_b.wav',y,sr,subtype='FLOAT'); subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/mc/work/cir_b.wav','-af','alimiter=limit=0.84:attack=3:release=80:level=false','-ar','48000','/tmp/mc/work/cir_mix.wav'],check=True)
V=vignette(top=200,bottom=620,ts=.5,bs=.40); _y,_x=np.ogrid[:H,:W]; _r=np.sqrt((_x-CX)**2+(_y-CY)**2)/R0; _t=np.clip((_r-1.12)/1.5,0,1); V=V*(1-.34*(_t*_t*(3-2*_t)))[...,None].astype(np.float32)   # the light sits on the circle in every picture
G='eb-garamond-latin-600-normal'
hook=text_layer([("Follow the circle.",G,112,540,1408,0,1)]); end=text_layer([(f"{NW} masterpieces.",G,96,540,1020,0,1),("How many did you know?",G,55,540,1112,0,1)])
rng=np.random.default_rng(7); GR=[cv2.GaussianBlur(rng.normal(0,1,(H+64,W+64)).astype(np.float32),(0,0),.8)*3.2 for _ in range(6)]
out=sys.argv[1] if len(sys.argv)>1 else '/tmp/mc/out/follow-the-circle.mp4'; wr=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i','/tmp/mc/work/cir_mix.wav','-t',f'{total:.3f}','-map','0:v','-map','1:a','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','medium','-crf','21','-c:a','aac','-b:a','256k','-movflags','+faststart',out],stdin=subprocess.PIPE)
Z1=1.09
for n in range(N):
    i=max(j for j in range(NW) if n>=cut[j]); u=n/nc
    if i<NW-1: z=1+(Z1-1)*u**1.6; s=z/Z; M=np.float32([[s,0,CX-CX*Z*s],[0,s,CY-CY*Z*s]]); src=im[seq[i][0]]
    else:   # same circle, same size on the cut; it swells a little, then you fall into its dark half
        v=(n-nc)/(N-nc); z=Z1*(1+.07*v+2.5*max(0,(v-.72)/.28)**3); z0=min(z,Z1*1.0504); s=z/FM; fy=CY+300*z0/Z1; cy=fy-(fy-CY)*(z/z0); M=np.float32([[s,0,CX-CX*FM*s],[0,s,cy-CY*FM*s]]); src=eye
    fr=cv2.warpAffine(src,M,(W,H),flags=cv2.INTER_AREA if s<.9 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)*V
    if n<cut[3]: fr=put(fr,hook)
    if i==NW-1:
        a=(n-nc)/FPS
        if a>.5: fr=put(fr,end,min(1,(a-.5)/.2))
    g=GR[n%6]; oy,ox=int(rng.integers(64)),int(rng.integers(64)); fr+=g[oy:oy+H,ox:ox+W,None]
    if n>N-10: fr*=max(0,(N-1-n)/9)
    wr.stdin.write(np.clip(fr,0,255).astype(np.uint8).tobytes())
wr.stdin.close(); wr.wait(); print('->',out,round(os.path.getsize(out)/1e6,1),'MB'); json.dump(dict(cut=cut,seq=[k for k,_ in seq],total=total,A0=A0),open('/tmp/mc/work/cir_cut.json','w'))
