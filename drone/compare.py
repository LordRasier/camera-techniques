"""Build the full comparison and a single synchronized README excerpt."""
from pathlib import Path
import os, subprocess, argparse

media = Path(__file__).resolve().parents[1] / 'media'
master = media / 'Camera-Overlook-Compare.mp4'
preview = media / 'overlook-preview.gif'
ffmpeg = ['ffmpeg', '-v','error','-y']
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--preview-only',action='store_true',help='Keep the existing comparison master')
args=parser.parse_args()
if not args.preview_only:
    subprocess.run(ffmpeg + [
        '-i',str(media/'clips/37-first-person.mp4'),
        '-i',str(media/'clips/38-dynamic-rig-transitions.mp4'),
        '-filter_complex','[0:v][1:v]hstack=inputs=2[v]','-map','[v]','-an',
        '-c:v','libx264','-threads','6','-crf','16','-preset','fast',
        '-pix_fmt','yuv420p','-movflags','+faststart',str(master)
    ],check=True)

fonts = [Path(os.environ.get('WINDIR','C:/Windows'))/'Fonts/arialbd.ttf',
         Path('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'),
         Path('/System/Library/Fonts/Supplemental/Arial Bold.ttf')]
font=next((p for p in fonts if p.exists()),None)
if not font:
    raise SystemExit('Set the local bold font path in compare.py before building the preview.')
# Crop the recorded caption bands. Use one compact header at README scale.
for width,fps in [(880,15),(832,14),(800,13),(768,12)]:
    caption=[]
    for x,number,name in [(0,37,'FIRST PERSON'),(width//2,38,'OVER THE SHOULDER')]:
        for text,offset,color in [(number,17,'cefa35'),(name,54,'f7faf1')]:
            caption.append(f"drawtext=fontfile='{font.name}':fontsize=17:text='{text}':fontcolor=0x{color}:x={x+offset}:y=12")
    filters=','.join([
        f'fps={fps}','crop=1920:632:0:44',f'scale={width}:-2:flags=lanczos',
        'pad=iw:ih+40:0:40:color=0x10212b',
        'drawbox=x=iw/2-2:y=0:w=4:h=ih:color=0x10212b:t=fill', *caption,
        'split[v][q];[q]palettegen=max_colors=200:stats_mode=full[p];[v][p]paletteuse=dither=none:diff_mode=rectangle'
    ])
    subprocess.run(ffmpeg+['-i',str(master),'-filter_complex','trim=duration=8.40,'+filters,
                           '-loop','0',str(preview)],check=True,cwd=font.parent)
    print(width,fps,preview.stat().st_size,flush=True)
    if preview.stat().st_size<9_900_000:
        break
