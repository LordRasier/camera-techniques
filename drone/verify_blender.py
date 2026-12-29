"""Validate the saved 60 Hz rigs, mount handoff and loop from a fresh process."""
import bpy
from mathutils import Vector
from math import isclose
from pathlib import Path
import json
reference=json.loads((Path(__file__).with_name('player.json')).read_text('utf8'))

assert bpy.app.background and bpy.data.filepath
assert len(bpy.data.scenes) == 2
for scene in bpy.data.scenes:
    ident = scene.name[:2]
    assert ident in ('37','38')
    bpy.context.window.scene = scene
    assert (scene.frame_start,scene.frame_end,scene.render.fps) == (1,900,60)
    actor = next(o for o in scene.objects if o.name.startswith('01 ·'))
    body = next(o for o in scene.objects if o.name.startswith('02 ·'))
    art = next(o for o in scene.objects if o.name.startswith('03 ·'))
    assert art.name.startswith('03 · PlayerArt') and art.parent == body
    assert len(art.children)==len(reference['parts'])==13
    for part in reference['parts']:
        mesh = scene.objects[part['name']+' / '+ident].data
        coords = [coord for v in mesh.vertices for coord in v.co]
        assert len(coords)==len(part['xyz'])
        assert all(abs(x-y)<.000006 for x,y in zip(coords,part['xyz'])),part['name']
        colors = [int(mesh.materials[face.material_index].name.split()[-1],16) for face in mesh.polygons]
        assert colors==part['colors'],part['name']
    craft = next(o for o in scene.objects if o.name.startswith('04 ·'))
    camera = scene.camera
    def at(n):
        scene.frame_set(n)
        bpy.context.view_layer.update()
        return camera.matrix_world.translation.copy()
    first = at(1)
    assert (first - Vector((-.87,-10.41,1.2))).length < .001
    assert (at(901)-first).length < .0001
    near = at(151)
    if ident == '37':
        assert abs(near.z-.737)<.001 and actor.hide_render
        assert isclose(camera.data.angle_y,1.22173,abs_tol=.0001)
    else:
        assert near.z > 1.6 and not actor.hide_render
    at(221)
    assert body.scale.y < .8
    for n in [455,480,520,540]:
        top=at(n)
        assert top.z > 15 and (top-craft.matrix_world.translation).length < .0001
        assert craft.hide_render and not actor.hide_render
    assert at(722).z < 3 and not actor.hide_render
    at(1)
    print('PASS',scene.name,len(scene.objects),'objects, eyes, landing, drone, return, loop')
