"""Refresh the two Overlook entries in the self-contained comparison player."""
from pathlib import Path
from base64 import b64encode
import subprocess
import json

root = Path(__file__).resolve().parents[1]
dest = root / 'demo/index.html'
page = dest.read_text('utf8')
names = ['First Person', 'Dynamic Rig Transitions']
notes = [
 ['The eye rises with the jump. The horizon stays level as the pilot banks.',
  'Attach the view to a stable eye point. Blend the eye position, lens and heading into the airborne view.',
  'Eye height, landing impulse, pitch, FOV and shell clearance.',
  'Watch at 2–5 seconds. The hull fades before it intersects the lens. The horizon stays level through the pilot’s landing.'],
 ['The shoulder view transfers to a hovering drone, reveals the detour, then returns to the moving pilot.',
  'Evaluate both mounts on the same clock. Start a new blend from the currently rendered pose on interruption.',
  'Shoulder offset, height, aim, time to acquire the drone and return duration.',
  'Watch at 5–11 seconds. The fork stays visible on ascent. The relay lies left of the blocked span.']
]
def encoded(mime, data):
    return 'data:'+mime+';base64,'+b64encode(data).decode('ascii')

items=[]
for number, stamp in [(37,'3.12'), (38,'7.86')]:
    clip, = (root / 'media/clips').glob(str(number)+'-*.mp4')
    still = subprocess.check_output(['ffmpeg','-v','error','-ss',stamp,'-i',str(clip),
        '-vframes','1','-vf','scale=224:168','-f','image2pipe','-vcodec','mjpeg','-'])
    items.append([encoded('video/mp4',clip.read_bytes()),encoded('image/jpeg',still)])
for token, additions in [('const names=',names), ('notes=',notes), ('const clips=',items)]:
    i=page.index(token,page.index('const names='))+len(token)
    existing,size=json.JSONDecoder().raw_decode(page,i)
    assert len(existing) in [36,38]
    replacement=json.dumps(existing[:36]+additions,ensure_ascii=False,separators=(',',':'))
    page=page[:i]+replacement+page[size:]
dest.write_text(page,encoding='utf8',newline='\n')
