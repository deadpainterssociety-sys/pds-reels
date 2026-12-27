"""shared bits for the match-cut prototypes: text layers, writer, audio"""
import cv2, numpy as np, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
W,H,FPS=1080,1920,30
F=lambda n,s: ImageFont.truetype(f'/tmp/mc/fonts/{n}.ttf',s)
def text_layer(items):
    """items: (text, font, size, x-centre, baseline-ish y centre, tracking, alpha) -> premultiplied BGR + alpha"""
    im=Image.new('RGBA',(W,H),(0,0,0,0)); sh=Image.new('L',(W,H),0); d=ImageDraw.Draw(im); ds=ImageDraw.Draw(sh)
    for t,fn,sz,x,y,tr,al in items:
        f=F(fn,sz)
        if tr:
            w=sum(f.getlength(c)+tr for c in t)-tr; cx=x-w/2
            for c in t: d.text((cx,y),c,font=f,fill=(244,240,232,int(255*al)),anchor='lm'); ds.text((cx,y),c,font=f,fill=200,anchor='lm'); cx+=f.getlength(c)+tr
        else: d.text((x,y),t,font=f,fill=(244,240,232,int(255*al)),anchor='mm'); ds.text((x,y),t,font=f,fill=220,anchor='mm')
    s=np.asarray(sh.filter(ImageFilter.GaussianBlur(14)),np.float32)/255*0.75; s2=np.asarray(sh.filter(ImageFilter.GaussianBlur(3)),np.float32)/255*0.45; s=np.maximum(s,s2)
    a=np.asarray(im,np.float32); al=a[...,3:]/255; return a[...,:3][...,::-1]*al, al, s[...,None]
def put(fr,layer,k=1.0):
    c,a,s=layer; fr=fr*(1-s*k); return fr*(1-a*k)+c*k
def vignette(top=260,bottom=760,ts=0.75,bs=0.62):
    v=np.ones((H,W,1),np.float32); y=np.arange(H,dtype=np.float32)[:,None,None]
    v*=1-ts*np.clip(1-y/top,0,1)**1.6; v*=1-bs*np.clip((y-(H-bottom))/bottom,0,1)**1.3
    xx=np.abs(np.arange(W,dtype=np.float32)-W/2)/(W/2); v*=(1-0.22*np.clip((xx-.55)/.45,0,1)**2)[None,:,None]; return v
def writer(out,audio,dur):
    return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',audio,'-t',f'{dur:.3f}','-map','0:v','-map','1:a',
      '-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','medium','-crf','20','-c:a','aac','-b:a','256k','-ar','48000','-movflags','+faststart',out],stdin=subprocess.PIPE)
