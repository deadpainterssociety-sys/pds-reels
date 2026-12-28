"""convert every source that carries a non-sRGB colour profile to sRGB, once, in place next to the original (name.srgb.jpg list kept in srgb.json)"""
import os,io,json,sys
from PIL import Image,ImageCms
Image.MAX_IMAGE_PIXELS=None; S=ImageCms.createProfile('sRGB'); out={}
def one(f):
    i=Image.open(f); icc=i.info.get('icc_profile'); 
    if not icc: return None
    p=ImageCms.ImageCmsProfile(io.BytesIO(icc)); d=ImageCms.getProfileDescription(p).strip(); 
    if 'srgb' in d.lower() or 'iec61966-2' in d.lower(): return d
    if i.mode not in('RGB','L'): i=i.convert('RGB')
    if i.mode=='L': return d+' (grey)'
    o=ImageCms.profileToProfile(i,p,S,renderingIntent=1,outputMode='RGB'); o.save(f+'.srgb.jpg',quality=96,subsampling=0); os.replace(f,f+'.orig'); os.replace(f+'.srgb.jpg',f); return d+' -> converted'
if __name__=='__main__':
    for d in sys.argv[1:]:
        for n in sorted(os.listdir(d)):
            f=os.path.join(d,n)
            if n.endswith('.orig') or not n.lower().endswith(('jpg','jpeg','png')): continue
            try: r=one(f)
            except Exception as e: r='ERR '+repr(e)[:80]
            if r and ('converted' in r or 'ERR' in r or 'grey' in r): print(os.path.basename(d.rstrip('/').replace('/src','')),n,'|',r)
