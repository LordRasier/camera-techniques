"""Create the editable companion using Blender in an unsaved background session."""
from pathlib import Path
import bpy, json, sys, math

source, destination = map(Path, sys.argv[sys.argv.index('--')+1:])
if not bpy.app.background or bpy.data.filepath or destination.exists() or destination.suffix != '.blend':
    raise RuntimeError('Use a fresh background process and a new .blend output path.')
doc = json.loads(source.read_text(encoding='utf8'))
bpy.ops.wm.read_factory_settings(use_empty=True)
materials = {}
def channel(c):
    s=c/255
    return s/12.92 if s < .04045 else ((s+.055)/1.055)**2.4

def material(hexcode):
    if hexcode not in materials:
        mat=bpy.data.materials.new(f'Pigment {hexcode:06X}')
        mat.diffuse_color=(*(channel((hexcode>>j)&255) for j in (16,8,0)),1)
        materials[hexcode]=mat
    return materials[hexcode]

def make_mesh(item):
    if not item['mesh']:
        return None
    geom=item['mesh']
    points=geom['vertices']
    mesh=bpy.data.meshes.new(item['name'])
    verts=list(zip(points[::3],points[1::3],points[2::3]))
    mesh.from_pydata(verts,[],[(i,i+1,i+2) for i in range(0,len(verts),3)])
    slots={}
    for col in dict.fromkeys(geom['faces']):
        slots[col]=len(slots)
        mesh.materials.append(material(col))
    mesh.polygons.foreach_set('material_index',[slots[x] for x in geom['faces']])
    mesh.update()
    return mesh

def keys(owner,key,seq):
    def put(t,v):
        setattr(owner,key,v)
        if len(seq)>1:
            owner.keyframe_insert(data_path=key,frame=t)
    for t,value in seq:
        put(t,value)

meshes=[make_mesh(item) for item in doc['nodes']]
for id,tracks in doc['takes'].items():
    scene=bpy.context.scene if id=='37' else bpy.data.scenes.new('Overlook')
    scene.name=id+(' First Person' if id=='37' else ' Dynamic Rig Transitions')
    bpy.context.window.scene=scene
    scene.frame_start,scene.frame_end=1,900
    scene.render.fps=60
    scene.render.resolution_x,scene.render.resolution_y=1200,795
    scene.render.resolution_percentage=100
    scene.render.engine='BLENDER_WORKBENCH'
    scene.view_settings.view_transform='Standard'
    scene.world=bpy.data.worlds.new('Sky '+id)
    scene.world.color=(.31,.686,.832)
    sh=scene.display.shading
    sh.light='FLAT'
    sh.color_type='MATERIAL'
    sh.background_type='WORLD'
    root=bpy.data.objects.new('Overlook '+id,None)
    scene.collection.objects.link(root)
    root.rotation_euler.x=math.pi/2
    objects=[]
    for j,(item,track) in enumerate(zip(doc['nodes'],tracks)):
        data=meshes[j]
        if item['camera']:
            data=bpy.data.cameras.new('Lens '+id)
            data.sensor_fit='VERTICAL'
            data.sensor_height=24
            data.clip_start=.035
            data.clip_end=165
        ob=bpy.data.objects.new(item['name']+' / '+id,data)
        scene.collection.objects.link(ob)
        objects.append(ob)
        ob.parent=root if item['parent']==-1 else objects[item['parent']]
        ob.rotation_mode='QUATERNION'
        if data is None:
            ob.empty_display_size=.12
        if item['camera']:
            scene.camera=ob
        for key,seq in track.items():
            if key=='lens':
                keys(data,key,seq)
            elif key=='hidden':
                # Visibility on the whole branch, including child meshes.
                continue
            else:
                keys(ob,key,seq)
    for ob,track in zip(objects,tracks):
        if 'hidden' in track:
            for child in ob.children_recursive:
                if child.type=='MESH':
                    for key in ['hide_render','hide_viewport']:
                        keys(child,key,track['hidden'])
            keys(ob,'hide_render',track['hidden'])
    for label,frame in [('Turn',1),('Jump',190),('Touchdown',221),('Ascent',313),('Drone',459),('Return',546),('Relay',669),('Home',825)]:
        scene.timeline_markers.new(label,frame=frame)
    scene.frame_set(1)
    print('Created',scene.name,len(objects),'objects')
for screen in bpy.data.screens:
    for area in screen.areas:
        if area.type=='VIEW_3D':
            space=area.spaces.active
            space.overlay.show_overlays=False
            space.shading.type='SOLID'
            space.shading.light='FLAT'
            space.shading.color_type='MATERIAL'
            space.shading.background_type='WORLD'
            space.region_3d.view_perspective='CAMERA'
            space.region_3d.view_camera_zoom=6
bpy.data.texts.new('Overlook · Read me').write('Select scene 37 or 38. Press Space in camera view. Frames 1–900 at 60 fps. Frame 901 closes the loop. Edit 01 for travel, 02 for suspension, 03 for the original PlayerArt and its face controls, 04 and 05 for the aircraft, 06 for the view. WebGL masters use fog, lit surfaces and dissolving shells. Workbench uses baked colors and visibility keys.')
bpy.ops.wm.save_as_mainfile(filepath=str(destination.resolve()),compress=True)
