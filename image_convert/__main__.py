import argparse,csv,sys
from . import __version__
from .core import Options,batch,FORMATS

def configure_console_encoding():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="backslashreplace")

def main():
    configure_console_encoding()
    p=argparse.ArgumentParser(description='Offline image converter'); p.add_argument('paths',nargs='*'); p.add_argument('-o','--output'); p.add_argument('--format',choices=FORMATS,default='webp'); p.add_argument('--width',type=int,default=0); p.add_argument('--height',type=int,default=0); p.add_argument('--mode',choices=['fit','crop','stretch','pad'],default='fit'); p.add_argument('--quality',type=int,default=85); p.add_argument('--max-kb',type=int,default=0); p.add_argument('--prefix',default=''); p.add_argument('--workers',type=int,default=4); p.add_argument('--csv'); p.add_argument('--version',action='version',version=__version__); a=p.parse_args()
    if not a.paths:
        from .gui import launch
        return launch()
    if not a.output: p.error('--output required for CLI')
    try: results=batch(a.paths,a.output,Options(a.format,a.width,a.height,a.mode,a.quality,a.max_kb,a.prefix,a.workers),lambda r: print(r['source'], '->',r['error'] or r['output']))
    except (ValueError,OSError) as e: print(e,file=sys.stderr); return 2
    if a.csv:
        with open(a.csv,'x',newline='',encoding='utf-8') as f: w=csv.DictWriter(f,fieldnames=results[0].keys()); w.writeheader(); w.writerows(results)
    return int(any(r['error'] for r in results))
if __name__=='__main__': sys.exit(main())
