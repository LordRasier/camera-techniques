"""Inspect a saved Camera Techniques gallery from a fresh Blender background session."""
import bpy, sys, math
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector
from pathlib import Path
if not bpy.app.background or bpy.data.filepath or bpy.data.is_dirty:
    raise RuntimeError("Use an empty factory-startup background session")
if not __debug__:raise RuntimeError("Enable Python assertions")
p, selection=sys.argv[sys.argv.index('--')+1:]
assert Path(p).is_file(), 'The camera gallery was not built.'
bpy.ops.wm.open_mainfile(filepath=str(Path(p).resolve()))
names=["Direct Follow","Damping","Dead Zone","Look-Ahead","Vertical Framing","Camera Bounds","Room Transitions","Point of Interest","Camera Rails","Orbit & Recenter","Shoulder Switch","Target Framing","Camera Collision","Occlusion Handling","Silhouette Reveal","Obstacle Fading","State Blending","Lock-On Framing","Speed-Based FOV","Landing Spring","Directional Shake","Auto-Scrolling","One-Way Scrolling","Platform Snapping","Manual Peek","Aim-Driven Framing","Gravity Alignment","Swing Arc Framing","Anticipation Pullback","Control Frame Preservation","Pitch-Based Distance","Best Shot Selection","Aim Stabilization","Target Reacquisition","Navigation Assist","Dynamic Split Screen"]
ids=list(range(1,37)) if selection=='all' else list(map(int,selection.split(',')))
assert len(bpy.data.scenes)==len(ids)
assert bpy.context.scene.name.startswith(f'{ids[0]:02} |')
assert not [x for x in bpy.data.images if x.filepath and not x.packed_file]
def dist(a,b):return (a-b).length
def close(a,b,tol=.01):return dist(a,b)<tol
errors=[]
for i in ids:
    tag=f'{i:02}'
    s=bpy.data.scenes[tag+' | '+names[i-1]]
    bpy.context.window.scene=s
    assert (s.frame_start,s.frame_end,s.render.fps)==(1,300,50)
    assert s.camera and s['Focus'] and s.camera.type=='CAMERA'
    assert s.objects[tag+'_HeroOptics'] and s.objects[tag+'_Pilot']
    assert len([o for o in s.objects if 'HeroStripe' in o.name])>=3
    hero=s.objects[tag+'_Player']
    rig=s.objects[tag+'_PlayerMotion']
    expression=[]
    eyes=[s.objects[tag+'_PlayerEye_'+suffix] for suffix in ('L','R')]
    brows=[s.objects[tag+'_PlayerBrow_'+suffix] for suffix in ('L','R')]
    if i==28:
        smile=s.objects[tag+'_PlayerSmile']
        wire=s.objects[tag+'_Cable']
        art=s.objects[tag+'_PlayerArt']
    blockers=[]; margin=[];cams=[]; actors=[]; screen=[]; lenses=[]; directions=[]
    for f in range(1,302):
        s.frame_set(f)
        cam=s.camera
        loc=hero.matrix_world.translation
        expression.append((rig.scale.z,*(o.scale.z for o in eyes),*(o.location.z for o in brows),
                           eyes[0].location.x,rig.rotation_euler.y))
        if eyes[0].scale.z<.25 and eyes[1].scale.z>.8:
            face=s.objects[tag+'_PlayerArt'].matrix_world.to_quaternion()@Vector((0,-1,0))
            to_camera=(cam.matrix_world.translation-loc).normalized()
            assert face.dot(to_camera)>.5,(tag,f,'wink hidden by angle')
        if i==28:
            tip=wire.matrix_world@Vector((0,0,-5.31))
            roof=art.matrix_world@Vector((0,0,2.24))
            assert close(tip,roof,.035),(tag,f,'detached cable',dist(tip,roof))
            if f in (1,151,301):
                assert smile.scale.z>.9 and min(o.location.z for o in brows)>1.49
        xy=world_to_camera_view(s,cam,loc+Vector((0,0,.56)))
        assert xy.z>0 and all(math.isfinite(x) for x in xy)
        if i in (14,15,16,32):
            blockers.append(s.objects[tag+'_Barrier'].matrix_world.translation.copy())
        shell=s.objects[tag+'_Pilot']
        corners=[world_to_camera_view(s,cam,shell.matrix_world@Vector(v)) for v in shell.bound_box]
        margin.append(min(min(q.y-.093,.876-q.y,q.x,1-q.x) for q in corners))
        screen.append(xy.copy());cams.append(cam.matrix_world.translation.copy());actors.append(loc.copy())
        lenses.append(cam.data.lens);directions.append(cam.matrix_world.to_quaternion())
    print(tag,'minimum margin',round(min(margin),4),'at',margin.index(min(margin))+1,flush=True)
    assert max(abs(x-y) for x,y in zip(expression[0],expression[-1]))<.001,(tag,'expression seam')
    stretch,left,right,b1,b2,gaze,lean=zip(*expression)
    assert max(stretch)-min(stretch)>.04,(tag,'body movement')
    assert max(gaze)-min(gaze)>.04 and max(b1)-min(b1)>.04,(tag,'gaze')
    assert any(max(l,r)<.27 for l,r in zip(left,right)),(tag,'missing blink')
    if i in (5,20,24,29):
        assert min(stretch)<.9 and max(stretch)>1.10,(tag,'takeoff and recovery')
    if i==28:
        assert max(lean)-min(lean)>.28
        assert any(l<.25 and r>.8 for l,r in zip(left,right)),'missing wink'
    if i in (15,16):
        assert max(dist(v,blockers[0]) for v in blockers)>5
        assert max(dist(v,cams[0]) for v in cams)<.001
        marker=s.objects[tag+('_Occluded pilot' if i==15 else '_Slat')]
        s.frame_set(1);v0=marker.scale.copy();s.frame_set(131)
        assert dist(v0,marker.scale)>.5
    else:assert max(dist(v,cams[0]) for v in cams)>.015 or max(dist(v,actors[0]) for v in actors)>.04 or max(lenses)-min(lenses)>1 or max(abs(v.dot(directions[0])-1) for v in directions)>.0001,(tag,'static')
    assert close(cams[0],cams[-1]) and close(actors[0],actors[-1]),(tag,'open loop')
    if i==1:assert max(x.x for x in screen)-min(x.x for x in screen)<.003
    if i in (2,3,4,6,7,8,23,26):assert max(x.x for x in screen)-min(x.x for x in screen)>.07,(i,'no offset')
    if i==19:assert max(lenses)-min(lenses)>4
    if i==24:assert max(v.z for v in cams)-min(v.z for v in cams)>1
    if i==36:assert s.objects.get('36_Partner') and s.objects.get('36_Seam')
    def camera_span(axis):
        values=[p[axis] for p in cams]
        return max(values)-min(values)
    if i==2:assert abs(screen[90].x-.5)>abs(screen[116].x-.5)
    if i==3:assert abs(cams[0].x-cams[12].x)<.001
    if i==4:assert screen[46].x<.4 and screen[138].x>.6
    if i==5:assert camera_span(2)>2 and abs(cams[18].z-cams[0].z)<.01
    if i==6:assert camera_span(0)<10 and actors[150].x>8
    if i==7:assert camera_span(0)>11
    if i==8:assert cams[130].x-actors[130].x>1.8
    if i==9:assert camera_span(0)>5 and camera_span(1)>15
    if i==10:assert camera_span(0)>10 and close(cams[0],cams[174])
    if i==11:assert screen[0].x<.4 and screen[110].x>.6
    if i==12:assert camera_span(1)>5
    if i==13:assert cams[130].y-cams[0].y>4
    if i==14:assert camera_span(2)>5 and camera_span(1)>3
    if i==17:assert max(lenses)-min(lenses)>10
    if i==18:assert camera_span(0)>19 and camera_span(1)>19
    if i==20:assert max(v.z for v in actors)>2 and .2<camera_span(2)<1
    if i==21:assert cams[72].x*cams[222].x<0
    if i==22:assert close(actors[0],actors[42]) and not close(cams[0],cams[42])
    if i==23:assert close(cams[100],cams[149]) and actors[100].x>actors[149].x+2
    if i==24:assert close(Vector((0,0,cams[0].z)),Vector((0,0,cams[65].z)))
    if i==25:assert close(actors[82],actors[145]) and camera_span(2)>3
    if i==26:assert screen[35].x<.38 and screen[110].x>.62
    if i==27:assert abs(directions[0].dot(directions[150]))<.75
    if i==28:assert abs(actors[75].z-actors[0].z)>2 and camera_span(2)>1
    if i==29:assert (actors[128].y-cams[128].y)-(actors[99].y-cams[99].y)>5
    if i==30:assert dist(cams[106],cams[108])>10 and actors[108].y>actors[106].y
    if i==31:assert camera_span(2)>8
    if i==32:assert dist(cams[50],cams[52])>6 and close(cams[0],cams[245])
    if i==33:
        def target_error(f):
            s.frame_set(f)
            return (world_to_camera_view(s,s.camera,Vector((0,3,.66))).xy-Vector((.5,.5))).length
        assert max(target_error(k) for k in range(40,95,5))>.025
        assert max(target_error(k) for k in range(190,245,5))<.003
    if i==34:assert abs(directions[0].dot(directions[150]))<.98
    if i==35:assert abs(directions[0].dot(directions[150]))<.7
    if i==36:
        for frame,on in [(1,False),(145,True),(290,False)]:
            s.frame_set(frame)
            assert (s.objects['36_Seam'].scale.x>.5)==on
    bad=[k+1 for k,p in enumerate(screen) if not (.018<p.x<.982 and .018<p.y<.87)]
    print('SHOT',tag, 'offscreen',bad[:10], 'x',round(min(p.x for p in screen),2),round(max(p.x for p in screen),2))
    if bad or min(margin)<-.001:errors.append((i,bad,min(margin)))
assert not errors,errors
print('PASS',ids)
