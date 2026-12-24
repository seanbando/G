"""Local review cuts only. Requires ffmpeg and ffprobe in PATH."""
import csv, json, math, subprocess, sys, tempfile
from pathlib import Path
from functools import lru_cache

@lru_cache(None)
def probe(path):
    data = subprocess.check_output(['ffprobe','-v','error','-show_entries',
        'format=duration:stream=codec_type,codec_name,width,height,avg_frame_rate,time_base,sample_rate,channels,start_time',
        '-of','json',str(path)])
    return json.loads(data)

def media(path, kind):
    info = probe(path)
    if not any(s['codec_type']==kind for s in info['streams']):
        raise ValueError(f'Missing {kind} stream in {path}')
    return float(info['format']['duration'])

def plan(table):
    root=table.resolve().parent
    def local(name):
        p=(root/name).resolve()
        if root not in p.parents or not p.is_file():
            raise ValueError(f'Expected a file inside case folder: {name}')
        return p
    with table.open(encoding='utf-8-sig',newline='') as f:
        rows=csv.DictReader(f)
        if rows.fieldnames!='source start end vo offset art'.split():
            raise ValueError('Expected source,start,end,vo,offset,art')
        clock=0
        for i,r in enumerate(rows,2):
            src=local(r['source'])
            a,b=float(r['start']),float(r['end'])
            if not 0<=a<b<=media(src,'video') or b-a<0.1:
                raise ValueError(f'Invalid source range row {i}')
            dur=b-a
            sound=any(s['codec_type']=='audio' for s in probe(src)['streams'])
            args=['-ss',str(a),'-t',str(dur),'-i',str(src)]
            vf='[0:v:0]scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30'
            if r['art']:
                art=local(r['art'])
                if art.suffix.lower()!='.png':
                    raise ValueError('Use PNG artwork')
                args+=['-i',str(art)]
                vf+='[base];[1:v]scale=1280:720[art];[base][art]overlay=0:0'
            af=('[0:a:0]aresample=48000,apad' if sound else 'anullsrc=r=48000:cl=stereo')+f',atrim=duration={dur}'
            if r['vo']:
                voice=local(r['vo'])
                offset=float(r['offset'] or 0)
                if not 0<=offset<=dur-media(voice,'audio'):
                    raise ValueError(f'VO exceeds row {i}')
                args+=['-i',str(voice)]
                idx=2 if r['art'] else 1
                af+=f'[bed];[{idx}:a:0]adelay={round(offset*1000)}:all=1[n];[bed][n]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.90:latency=1'
            print(f'Row {i}: {clock:.3f} to {clock+dur:.3f} | {src.name}', '' if sound else 'SILENT SOURCE')
            clock+=dur
            yield args+['-filter_complex',vf+'[v];'+af+'[a]','-map','[v]','-map','[a]','-t',str(dur)]

def run(*args):
    subprocess.run(['ffmpeg','-nostdin','-v','error','-n',*args],check=True)

def main(mode,path,out=None):
    p=Path(path)
    if mode=='probe':
        if not p.is_dir(): raise ValueError('Expected media directory')
        print(json.dumps({str(x):probe(x.resolve()) for x in sorted(p.rglob('*')) if x.suffix.lower() in '.mp4 .mov .mkv .avi .m4v .mts .webm .wav .mp3 .m4a .mxf'.split()},indent=2))
        return
    shots=list(plan(p))
    if not shots: raise ValueError('No selections')
    if mode=='check': return
    if mode!='render' or not out: raise ValueError('Use probe DIR, check CSV or render CSV OUTPUT.mp4')
    dest=Path(out).resolve()
    if dest.exists() or dest.suffix.lower()!='.mp4': raise ValueError('Choose a new .mp4')
    dest.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory() as folder:
        index=Path(folder)/'list.txt'
        with index.open('w') as f:
            for i,shot in enumerate(shots):
                clip=Path(folder)/f'{i}.mkv'
                run(*shot,'-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-ar','48000','-ac','2','-c:a','pcm_s16le',str(clip))
                print(f'file {clip.name}',file=f)
        run('-f','concat','-safe','1','-i',str(index),'-c:v','copy','-c:a','aac','-movflags','+faststart',str(dest))
    print('Private review duration:',media(dest,'video'))

if __name__=='__main__':
    main(*sys.argv[1:])
