"""Shrinks photos uploaded from the panel so the site stays fast (runs only in the deploy build)."""
import os, sys
from PIL import Image, ImageOps
root=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'img','uploads')
MAX=2200
for dp,_,fs in os.walk(root):
    for f in fs:
        p=os.path.join(dp,f); ext=f.lower().rsplit('.',1)[-1]
        if ext not in ('jpg','jpeg','png','webp'): continue
        try:
            im=ImageOps.exif_transpose(Image.open(p))
            if max(im.size)>MAX: im.thumbnail((MAX,MAX),Image.LANCZOS)
            if ext in ('jpg','jpeg'):
                im.convert('RGB').save(p,'JPEG',quality=80,optimize=True,progressive=True)
            elif ext=='webp': im.save(p,'WEBP',quality=80)
            else: im.save(p,'PNG')
            print('optimised',f,im.size)
        except Exception as e: print('skip',f,e,file=sys.stderr)
