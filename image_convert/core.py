from pathlib import Path
from dataclasses import dataclass
from PIL import Image, ImageOps
import re, io, os, tempfile
from concurrent.futures import ThreadPoolExecutor

FORMATS={'webp':'WEBP','jpg':'JPEG','png':'PNG','bmp':'BMP','tiff':'TIFF'}
EXTS={'.jpg','.jpeg','.png','.webp','.bmp','.tif','.tiff'}
def natural(p): return [int(x) if x.isdigit() else x.casefold() for x in re.split(r'(\d+)',str(p))]
def collect(paths):
    return sorted({f.resolve() for p in map(Path,paths) for f in (p.iterdir() if p.is_dir() else [p]) if f.is_file() and f.suffix.lower() in EXTS},key=natural)
@dataclass(frozen=True)
class Options:
    format:str='webp'; width:int=0; height:int=0; mode:str='fit'; quality:int=85; max_kb:int=0; prefix:str=''; workers:int=4
    def validate(self):
        if self.format not in FORMATS or self.mode not in ('fit','crop','stretch','pad'): raise ValueError('Invalid format or mode')
        if not (1<=self.quality<=100 and 1<=self.workers<=16 and 0<=self.width<=20000 and 0<=self.height<=20000 and self.max_kb>=0): raise ValueError('Invalid numeric settings')
        if self.prefix and not re.fullmatch(r'[\w-]+',self.prefix): raise ValueError('Prefix must contain letters, numbers, underscores or hyphens')
        if self.mode!='fit' and not (self.width and self.height): raise ValueError('This mode requires width and height')

def transform(im,o):
    im=ImageOps.exif_transpose(im).convert('RGBA'); w,h=im.size
    if o.width or o.height:
        size=(o.width or max(1,round(w*o.height/h)),o.height or max(1,round(h*o.width/w)))
        if size[0]*size[1]>100_000_000: raise ValueError('Output exceeds 100 megapixels')
        if o.mode=='crop': im=ImageOps.fit(im,size,Image.Resampling.LANCZOS)
        elif o.mode=='stretch': im=im.resize(size,Image.Resampling.LANCZOS)
        elif o.mode=='pad': im=ImageOps.pad(im,size,Image.Resampling.LANCZOS,color=(0,0,0,0))
        else: im=ImageOps.contain(im,size,Image.Resampling.LANCZOS)
    if o.format in ('jpg','bmp'):
        bg=Image.new('RGB',im.size,'white'); bg.paste(im,mask=im.getchannel('A')); im=bg
    return im

def encode(im,o):
    qualities=range(o.quality,0,-5) if o.max_kb and o.format in ('jpg','webp') else [o.quality]
    for q in dict.fromkeys([*qualities, *([1] if o.max_kb and o.format in ('jpg','webp') else [])]):
        b=io.BytesIO(); kw={'quality':q} if o.format in ('jpg','webp') else ({'optimize':True} if o.format=='png' else {})
        im.save(b,format=FORMATS[o.format],**kw); data=b.getvalue()
        if not o.max_kb or len(data)<=o.max_kb*1024: return data
    raise ValueError('Cannot meet size limit; reduce dimensions or change format')

def batch(paths,out,o,progress=lambda r:None):
    o.validate(); files=collect(paths); out=Path(out).resolve(); out.mkdir(parents=True,exist_ok=True)
    if not files: raise ValueError('No supported images found')
    reserved=set(files); jobs=[]
    for i,p in enumerate(files,1):
        stem=f'{o.prefix}-{i:03d}' if o.prefix else p.stem; target=out/f'{stem}.{o.format}'; n=1
        while target.exists() or target in reserved:
            target=out/f'{stem}-{n}.{o.format}'; n+=1
        reserved.add(target); jobs.append((p,target))
    def run(job):
        p,t=job; tmp=None
        try:
            with Image.open(p) as im: data=encode(transform(im,o),o)
            before=p.stat().st_size
            with tempfile.NamedTemporaryFile(dir=out,delete=False) as f: tmp=f.name; f.write(data)
            os.link(tmp,t) # atomic, never overwrite
            return dict(source=str(p),output=str(t),before=before,after=len(data),error='')
        except Exception as e: return dict(source=str(p),output='',before=0,after=0,error=str(e))
        finally:
            if tmp: os.unlink(tmp)
    with ThreadPoolExecutor(max_workers=o.workers) as pool:
        results=[]
        for r in pool.map(run,jobs): results.append(r); progress(r)
    return results
