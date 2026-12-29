"""Extract or check the original PlayerArt in a background Blender process."""
from pathlib import Path
import bpy, json, sys
from mathutils import Matrix

folder = Path(__file__).resolve().parent
source = folder.parent / 'examples' / 'Camera-Techniques.blend'
assert bpy.app.background and Path(bpy.data.filepath).resolve() == source.resolve()
dest = folder / 'player.json'
def coords(v):
    return [round(value, 7) for value in (v.x, v.z, -v.y)]

def parts(art):
    result = []
    for child in sorted(art.children, key=lambda x:x.name):
        name = child.name.split('_',1)[1].split('.')[0]
        feature = name.startswith(('PlayerEye','PlayerSmile','PlayerLid','PlayerBrow'))
        if name == 'HeroStripe':
            name += str(sum(p['name'].startswith(name) for p in result)+1)
        # Keep facial pivots live. Bake only immutable child placements.
        local = Matrix.Identity(4) if feature else child.matrix_basis
        geo=child.data
        geo.calc_loop_triangles()
        xyz,colors=[],[]
        for tri in geo.loop_triangles:
            col=geo.materials[tri.material_index]
            colors.append(int(col.name.split('_')[1].split('.')[0],16))
            for idx in tri.vertices:
                xyz.extend(coords(local @ geo.vertices[idx].co))
        result.append(dict(name=name, xyz=xyz, colors=colors))
    return result

art = bpy.data.objects['28_PlayerArt']
data = dict(source=art.name,scale=[round(abs(k),6) for k in coords(art.scale)],parts=parts(art))
assert len(data['parts'])==13
for i in range(1,37):
    reference=bpy.data.objects[f'{i:02}_PlayerArt']
    assert parts(reference)==data['parts'],reference.name
    assert tuple(reference.scale)==tuple(art.scale),reference.name
if '--write' in sys.argv[sys.argv.index('--')+1:]:
    dest.write_text(json.dumps(data,separators=(',',':'))+'\n',encoding='utf8',newline='\n')
assert json.loads(dest.read_text(encoding='utf8'))==data
print('PASS identical PlayerArt across 36 source scenes',[(p['name'],len(p['colors'])) for p in data['parts']])
