"""Generate web previews for studies 37 and 38 from their high-rate masters."""
from pathlib import Path
import subprocess

media = Path(__file__).resolve().parents[1] / 'media'
for name in ['38-dynamic-rig-transitions', '37-first-person']:
    start = '1.15' if name.startswith('37') else '3.65'
    for width in (480, 448, 416, 384):
        output = media / 'gallery' / (name+'.gif')
        vf = (f'fps=20,scale={width}:-1:flags=lanczos,split[v][q];'
              '[q]palettegen=max_colors=216:stats_mode=full[p];'
              '[v][p]paletteuse=dither=none:diff_mode=rectangle')
        subprocess.run(['ffmpeg', '-v','error','-y','-ss',start,'-t','7.65','-i',str(media/'clips'/(name+'.mp4')),
                        '-filter_complex',vf,'-loop','0',str(output)],check=True)
        print(output.name,width,output.stat().st_size,flush=True)
        if output.stat().st_size < 9600000:
            break
