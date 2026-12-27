"""Camera Techniques. Local, editable studies. Run with Blender in a fresh background process."""
import argparse, sys
from pathlib import Path
import bpy
import math
from math import pi, sin, cos, radians, atan2, exp, sqrt
from mathutils import Vector, Matrix

NAMES = [
    "Direct Follow",
    "Damping",
    "Dead Zone",
    "Look-Ahead",
    "Vertical Framing",
    "Camera Bounds",
    "Room Transitions",
    "Point of Interest",
    "Camera Rails",
    "Orbit & Recenter",
    "Shoulder Switch",
    "Target Framing",
    "Camera Collision",
    "Occlusion Handling",
    "Silhouette Reveal",
    "Obstacle Fading",
    "State Blending",
    "Lock-On Framing",
    "Speed-Based FOV",
    "Landing Spring",
    "Directional Shake",
    "Auto-Scrolling",
    "One-Way Scrolling",
    "Platform Snapping",
    "Manual Peek",
    "Aim-Driven Framing",
    "Gravity Alignment",
    "Swing Arc Framing",
    "Anticipation Pullback",
    "Control Frame Preservation",
    "Pitch-Based Distance",
    "Best Shot Selection",
    "Aim Stabilization",
    "Target Reacquisition",
    "Navigation Assist",
    "Dynamic Split Screen"
]
CAPTIONS = [
    "Watch the floor marks. The pilot stays centered.",
    "The pilot brakes first. The camera catches up.",
    "The frame moves only at the edges of the box.",
    "Room opens ahead of each change of direction.",
    "Small hops keep the ground still. Tall jumps lift the view.",
    "The view stops at the flags. The pilot keeps going.",
    "Cross the gate to reveal the next room.",
    "The beacon draws the view away from the pilot.",
    "Follow the curved track past the gates.",
    "Look around the pilot, pause, then return.",
    "Swap sides to see around the barricade.",
    "The view widens as the two cubes move apart.",
    "The boom retracts when the rear wall closes in.",
    "The camera rises to see past the barrier.",
    "The hidden part of the pilot stays outlined.",
    "The barrier fades while it blocks the pilot.",
    "Watch distance and angle change with the task.",
    "The enemy holds center as the pilot circles.",
    "The lens widens as the floor marks speed up.",
    "Watch the horizon dip and recover at contact.",
    "Each hit kicks the frame along a different axis.",
    "The world scrolls even while the pilot waits.",
    "Backtracking leaves the camera at its furthest point.",
    "Camera height changes only after each landing.",
    "Look down over the edge while standing still.",
    "Aim away from the direction of travel.",
    "The new gravity turns the horizon under the pilot.",
    "Camera pitch follows the swing through the trough.",
    "Close in during the charge. Pull away at launch.",
    "Hold forward across the cut. The route stays straight.",
    "Looking down pulls the camera out for more context.",
    "A blocked view hands off to a clearer angle.",
    "The scenery shakes. The reticle stays on target.",
    "When the first enemy drops, the next one takes focus.",
    "A navigation request turns the view toward the beacon.",
    "Separate the views, then reunite them on approach."
]

# Shared artwork from the Dash Mechanics and Speed in Motion Blender studies.
INK='101D26'
DARK='203643'
PAPER='F7FAF1'
ACC='CEFA35'
MUTED='577079'
LINE='B0C4BA'
RED='E45630'
REDLIGHT='F98B53'
RUST='B24731'
BLUSH='F8D8BA'
GOLD='EA9D17'
AMBER='B67206'
BLUE='14696C'
PALE='C0E2DA'
TEAL='178482'
WHITE='FFFFEE'
W=2.24
FPS=50
FRAME=300
db=bpy.data
cache={}
shapes={}

def select_ids(raw):
    ids=list(range(1,37)) if raw=='all' else list(map(int,raw.split(',')))
    if not ids or len(set(ids))!=len(ids) or not all(1<=i<=36 for i in ids):
        raise ValueError('Choose unique IDs between 01 and 36')
    return ids

def material(hexcode):
    if hexcode not in cache:
        m=db.materials.new('MAT_'+hexcode)
        def srgb(b):
            v=int(b,16)/255
            return v/12.92 if v<=.04045 else ((v+.055)/1.055)**2.4
        m.diffuse_color=tuple(srgb(hexcode[i:i+2]) for i in (0,2,4))+(1,)
        cache[hexcode]=m
    return cache[hexcode]


def group(title):
    c=db.collections.new('COL_'+title)
    scene.collection.children.link(c)
    return c


def obj(label, data=None, parent=None, loc=(0,0,0)):
    o=db.objects.new(tag+'_'+label,data)
    col.objects.link(o)
    o.parent=parent
    o.location=loc
    if data is None:
        o.empty_display_size=.13
    return o


def mesh(label,verts,faces,colors,par,loc):
    key=tuple(verts),tuple(faces),tuple(colors)
    if key not in shapes:
        m=db.meshes.new('SM_'+label)
        m.from_pydata(verts,[],faces)
        palette=list(dict.fromkeys(colors))
        for shade in palette:
            m.materials.append(material(shade))
        if len(palette)>1:
            for p,c in zip(m.polygons,colors):
                p.material_index=palette.index(c)
        m.update()
        shapes[key]=m
    return obj(label,shapes[key],par,loc)


def slab(label,par,x,y,z,w,h,c,depth=0,edge=None,corner=0):
    a,b=w/2,h/2
    d=min(corner,a*.99,b*.99)
    pts=[(-a+d,-b),(a-d,-b),(a,-b+d),(a,b-d),(a-d,b),(-a+d,b),(-a,b-d),(-a,-b+d)] if d else [(-a,-b),(a,-b),(a,b),(-a,b)]
    n=len(pts)
    verts=[(i,j,0) for i,j in pts]
    faces=[tuple(range(n))]
    colors=[c]
    if depth:
        verts += [(i,j,-depth) for i,j in pts]
        faces += [tuple(reversed(range(n,2*n)))]
        colors += [edge or c]
        for k in range(n):
            j=(k+1)%n
            faces.append((k,n+k,n+j,j))
            colors.append(edge or c)
    return mesh(label,verts,faces,colors,par,(x,y,z))


def disc(label,par,x,y,z,r,c,inner=0,angle=2*pi,start=0,count=56):
    full=abs(angle-2*pi)<1e-6
    n=count if full else count+1
    pts=[(cos(start+angle*i/count),sin(start+angle*i/count)) for i in range(n)]
    verts=[(a*r,b*r,0) for a,b in pts]
    if inner:
        verts+=[(a*inner,b*inner,0) for a,b in pts]
        faces=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(count)]
    else:
        if not full: verts.append((0,0,0))
        faces=[tuple(range(len(verts)))]
    return mesh(label,verts,faces,[c],par,(x,y,z))


def edge(label,par,a,b,w,c,z=.02):
    dx,dy=b[0]-a[0],b[1]-a[1]
    o=slab(label,par,(b[0]+a[0])/2,(b[1]+a[1])/2,z,math.hypot(dx,dy),w,c)
    o.rotation_euler.z=atan2(dy,dx)
    return o


def type_mesh(label,par,x,y,body,height,tint,font,maxw=0,center=False):
    # Use the same letter metrics as the first two boards. Bake just the titles.
    curve=db.curves.new('Lettering','FONT')
    curve.font=font
    curve.body=body
    curve.space_character=1.02 if font==mono else 1.1
    curve.resolution_u=6
    tmp=obj('Lettering',curve)
    dg=bpy.context.evaluated_depsgraph_get()
    data=db.meshes.new_from_object(tmp.evaluated_get(dg))
    db.objects.remove(tmp,do_unlink=True)
    db.curves.remove(curve)
    xs=[v.co.x for v in data.vertices]
    ys=[v.co.y for v in data.vertices]
    k=height/(max(ys)-min(ys))
    if maxw:
        k=min(k,maxw/(max(xs)-min(xs)))
    dx=(max(xs)+min(xs))*.5 if center else min(xs)
    dy=(max(ys)+min(ys))*.5
    for v in data.vertices:
        v.co=Vector(((v.co.x-dx)*k,(v.co.y-dy)*k,0))
    data.materials.append(material(tint))
    data.update()
    o=obj(label,data,par,(x,y,.08))
    o['text']=body
    return o


def text(par,x,y,body,size,color=INK,bold=False,maxw=0,align='LEFT'):
    return type_mesh('Label',par,x,y,body,size*.75,color,heavy,maxw,align=='CENTER')


class Shapes:
    def __init__(self):self.v=[];self.f=[];self.c=[]
    def poly(self,h,y,points):
        start=len(self.v)
        self.v.extend((x,y,z) for x,z in points)
        self.f.append(tuple(range(start,len(self.v))));self.c.append(h)
    def rect(self,h,y,x,z,w,t):
        self.poly(h,y,[(x,z),(x+w,z),(x+w,z+t),(x,z+t)])
    def disk(self,h,y,x,z,rx,rz=None,n=48):
        self.poly(h,y,[(x+cos(2*pi*i/n)*rx,z+sin(2*pi*i/n)*(rz or rx)) for i in range(n)])
    def stripe(self,h,y,x,z,w,t,slant):
        self.poly(h,y,[(x,z),(x+w,z),(x+w+slant,z+t),(x+slant,z+t)])
    def flat(self,name,par=None,loc=(0,0,0)):
        return mesh(name,self.v,self.f,self.c,par,loc)


def rounded(w,h,rad,n=6):
    return [(x+rad*cos(a+i*pi/2/n),z+rad*sin(a+i*pi/2/n)) for x,z,a in
        [(w/2-rad,h/2-rad,0),(-w/2+rad,h/2-rad,pi/2),(-w/2+rad,-h/2+rad,pi),(w/2-rad,-h/2+rad,1.5*pi)] for i in range(n+1)]
def block(name,parent,w,h,d,rad,bevel,x,y,z,colors):
    rings=[(w-bevel*2,h-bevel*2,max(.01,rad-bevel),-d*.5),
           (w,h,rad,-d*.5+bevel),(w,h,rad,d*.5-bevel),
           (w-bevel*2,h-bevel*2,max(.01,rad-bevel),d*.5)]
    vs=[(xx,yy,zz) for ww,hh,rr,yy in rings for xx,zz in rounded(ww,hh,rr)]
    n=len(vs)//4;fs=[tuple(range(n)),tuple(reversed(range(3*n,4*n)))];ci=[0,0]
    for j in range(3):
        for i in range(n):
            a=j*n+i;b=j*n+(i+1)%n
            fs.append((a,a+n,b+n,b))
            light=vs[a][2]/h+vs[b][2]/h-.4*(vs[a][0]+vs[b][0])/w
            ci.append((1 if light>.57 else 2 if light>0 else 3) if j!=1 else (1 if vs[a][2]>.49*h else 3))
    return mesh(name,vs,fs,[colors[i] for i in ci],parent,(x,y,z))


def mix(c1,c2,p):
    return ''.join('%02x'%round(int(c1[i:i+2],16)*(1-p)+int(c2[i:i+2],16)*p) for i in (0,2,4))
def arc(name,parent,span,rise,stroke,depth=-1.098):
    """Tapered luminous stroke on the visor, authored in the local XZ plane."""
    shape=Shapes()
    for j in range(18):
        def edge_at(k,side):
            u=k/9-1
            return (u*span*.5,(1-u*u)*rise+side*stroke*(.55-.21*u*u))
        shape.poly(ACC,depth,[edge_at(j,-1),edge_at(j+1,-1),edge_at(j+1,1),edge_at(j,1)])
    return shape.flat(name,parent)


def performance(t,partner=False):
    """Return vertical strain, bank and gaze. Keep the teaching path on Player."""
    wave=sin(t*pi/3)
    idle=sin(2*pi*t/1.5)
    glance=gate(t,.32,1.62,.27)-gate(t,2.57,4.49,.28)
    rise=.029*idle
    lean=.044*glance
    gaze=.088*glance
    up=.035*sin(t*pi)
    if num in (1,2,3,4,22,23,36):
        if num<=4:
            drive=gate(t,.10,1.44,.27)-gate(t,2.21,3.15,.23)-gate(t,3.66,4.9,.26)
        elif num==22:
            drive=gate(t,.76,2.13,.25)+gate(t,3.36,4.7,.19)-gate(t,4.9,5.69,.21)
        elif num==23:
            drive=gate(t,0,1.60,.23)-gate(t,1.62,2.81,.19)+gate(t,2.8,4.31,.21)-gate(t,4.32,5.66,.26)
        else:
            drive=(1 if partner else -1)*(gate(t,.15,1.83,.36)-gate(t,3.61,5.36,.28))
        lean=.112*drive
        rise+=.054*abs(drive)*sin(t*4*pi)
        gaze=.119*drive
    elif num in (5,24):
        for launch,land,direction in LEAPS:
            drive=gate(t,launch-.19,land-.14,.155)
            lean+=.108*direction*drive
            gaze+=.094*direction*drive
            up+=.058*gate(t,launch-.15,launch+.14,.16)-.061*gate(t,land-.27,land,.12)
            rise+=(-.155*gate(t,launch-.225,launch-.08,.105)
                   +.171*gate(t,launch-.04,launch+.095,.094)
                   +.084*gate(t,land-.245,land-.093,.082)
                   -.072*gate(t,land-.035,land+.057,.083))
    elif num in (6,7):
        lean=.125*wave
        gaze=.122*sin((t+.23)*pi/3)
        rise+=.045*wave*sin(4*pi*t)
    elif num in (8,25):
        look=gate(t,1.39,4,.49)
        gaze=.126*look
        up=(.089 if num==8 else -.085)*look
        lean=.167*look
    elif num==9:
        bend=cos(2*pi*gate(t,.1,3.12,2.72))
        lean=.095*bend
        gaze=.106*bend
    elif num==10:
        gaze=.122*(gate(t,.18,2.29,1.06)-gate(t,3.31,4.56,.71))
        lean=gaze*.79
    elif num in (11,34):
        switch=gate(t,1.04 if num==11 else 1.89,3.79 if num==11 else 4.54,.42)
        gaze=(1 if num==11 else -1)*.123*(1-2*switch)
        lean=.64*gaze
    elif num in (14,15,16,32):
        gaze=.12*(gate(t,0,1.4,.43)-gate(t,2.9,4.7,.6)+gate(t,5.3,5.78,.21))
        lean=.77*gaze
    elif num==12:
        gaze=.11-.093*gate(t,.21,4.01,1.42)
        lean=-.118*gate(t,.24,1.64,.48)+.089*gate(t,3.7,5.26,.52)
    elif num in (13,31):
        up=.082*gate(t,.43,3.54,1.61)
    elif num==18:
        gaze=-.097+.043*cos(t*pi)
        lean=-.091+.04*idle
    elif num==19:
        rise+=.072*sin(t*pi/3)**2
    elif num==20:
        p=t%3
        rise+=.136*gate(p,.43,.57,.113)-.057*gate(p,.23,.36,.103)+.093*gate(p,1.37,1.516,.081)
        up=.082*(gate(p,.18,.80,.18)-gate(p,1.08,1.55,.15))
        lean=.062*wave
    elif num==21:
        p=t%3
        sign=1 if t<3 else -1
        gaze=.125*sign*gate(p,.19,1.58,.22)
        up=.073*gate(t,3.13,4.11,.25)
        lean=sign*(.061*gate(p,.5,1.23,.15)-.184*gate(p,1.365,1.49,.081)+.055*gate(p,1.58,1.76,.15))
        rise-=.079*gate(p,1.34,1.46,.10)
    elif num==26:
        gaze=.137*sin(t*2*pi/3)
        up=.066*cos(t*2*pi/3)
        lean=gaze*.66
    elif num==27:
        lean=0
    elif num==28:
        # Bank in toward the pivot. The weight stretches the hull at the bottom.
        lean=.233*cos(t*pi/3)+.071*wave
        rise=-.092*cos(2*t*pi/3)+.022*sin(4*t*pi/3)
        gaze=.102*sin((t+.39)*pi/3)
        up=.052*cos(2*t*pi/3)
    elif num==29:
        rise+=.192*gate(t,2.053,2.229,.139)
        lean+=.075*gate(t,.6,1.94,.33)
    elif num==30:
        gaze=.107*(2*gate(t,1.93,4.34,.28)-1)
        lean=gaze*.52
    elif num==35:
        gaze=.115*gate(t,.74,4.34,.55)
        lean=gaze
    return rise,lean,max(-.133,min(.133,gaze)),max(-.08,min(.082,up))


LEAPS=[(.79,1.58,1),(1.91,2.69,1),(3.24,4.05,-1),(4.39,5.22,-1)]


def expression(t,partner):
    """Time the lids and eyebrows to the action, including holds for 25 fps."""
    wink=smile=joy=0
    lift=.34+.16*sin(pi*t)
    focus=0
    blink=gate(t,.79,.894,.072) if partner else gate(t,1.83,1.934,.072)
    if num in (5,24):
        blink=0
        for launch,land,_ in LEAPS:
            lift+=.46*gate(t,launch-.103,launch+.29,.175)
            focus+=.65*gate(t,launch-.27,launch-.12,.10)
            blink+=gate(t,land-.033,land+.067,.074)
    elif num==10:
        blink=gate(t,.36,.47,.074)
    elif num==20:
        p=t%3
        lift+=.52*gate(p,.41,1.11,.19)
        blink=gate(p,1.574,1.69,.079)
        focus=gate(p,.11,.37,.113)
    elif num==21:
        p=t%3
        blink=gate(p,1.321,1.51,.074)
        focus=gate(p,.64,1.55,.21)
    elif num==28:
        lift=.57+.43*cos(t*pi/3)**2
        joy=1-gate(t,.28,5.44,.28)
        smile=.86+.14*cos(t*pi/3)**2
        blink=gate(t,1.36,1.48,.074)
        wink=gate(t,2.67,3.12,.115)
    elif num==29:
        focus=gate(t,.72,2,.42)
        lift+=.53*gate(t,2.04,2.43,.16)
    elif num in (11,12,17,18,33,34):
        focus=.84*gate(t,.57,4.52,.46)
        blink=gate(t,2.62,2.75,.073)
    elif num in (14,15,16,32):
        blink=gate(t,.38,.5,.074)
        lift+=.44*gate(t,.59,1.81,.34)
    # Let the pilot wink on a held pose or just after a successful action.
    cues={1:5.39,2:5.39,3:5.39,4:5.39,5:5.48,6:2.77,8:3.21,10:3.17,
          13:2.89,19:2.77,20:5.16,22:2.77,24:5.48,25:4.72,26:2.94,
          29:3.69,31:4.83,35:3.42,36:2.52 if partner else 3.13}
    if num in cues:
        at=cues[num]
        wink=gate(t,at,at+.239,.092)
        smile=gate(t,at-.137,at+.27,.143)
    return blink,wink,smile,joy,lift,focus


def animate_visor(body):
    partner='Partner' in body.name
    prefix='Partner' if partner else 'Player'
    eyes=[]
    for suffix in ('L','R'):
        optic=Shapes()
        optic.poly('A5CD1F',-1.085,[(x,z-.021) for x,z in rounded(.318,.349,.066)])
        optic.poly(ACC,-1.091,rounded(.318,.34,.066))
        optic.rect('E6FF84',-1.098,-.10,.098,.20,.036)
        eye=optic.flat(prefix+'Eye_'+suffix,body)
        brow=arc(prefix+'Brow_'+suffix,body,.439,.074,.087)
        lid=arc(prefix+'Lid_'+suffix,body,.395,.119,.111,-1.101)
        eyes.append((eye,brow,lid))
    mouth=arc(prefix+'Smile',body,.378,-.103,.098)
    # Key the features directly, making them editable without a script or drivers.
    for f in range(1,302,4):
        t=(f-1)/FPS
        strain,bank,dx,dz=performance(t,partner)
        blink,wink,smile,joy,lift,focus=expression(t,partner)
        for i,(eye,brow,lid) in enumerate(eyes):
            sign=2*i-1
            w=wink if i==int(partner) else 0
            shut=max(blink,w,joy)
            x=.043+sign*.373+dx
            z=1.16+dz*(1-.46*smile)+.049*smile
            put(eye,(x,0,z),f)
            size(eye,(1-.13*shut,1,(1-shut)*(1-.235*focus+.069*lift)),f)
            put(lid,(x,0,z-.049),f)
            size(lid,(shut,1,shut),f)
            put(brow,(x-.013*sign,0,1.414+.146*lift+.52*dz-.042*focus+.047*wink*(i-.5)),f)
            size(brow,(1,1,.72+.47*lift+.12*smile),f)
            rot(brow,(0,-sign*(.32*focus-.19*smile)+.034*bank,0),f)
        put(mouth,(.043+dx,0,.958+.22*dz),f)
        size(mouth,(smile,1,smile),f)


def bot(body,accent,hero=False):
    """Share the original bevels and visor. Shape separates the roles without hue."""
    shell=['172B37','3F5A65','263D4A','0B1720'] if hero else ['D6383C','FF6659','DF4243','831F34']
    glass=['091A24','0A1C27','10242E','39505A'] if hero else ['261122','601C2E','2B1524','FB8472']
    block('Pilot' if hero else 'Shell',body,W,W,1.92,.205,.092,0,0,W/2,shell)
    block('HeroGlass' if hero else 'Glass',body,1.79,1.01,.134,.165,.058,.04,-.997,1.23,glass)
    graphic=Shapes()
    graphic.poly('122732' if hero else '39192B',-1.073,
                 [(-.77,1.61),(-.67,1.665),(.15,1.665),(-.165,.802),(-.68,.802),(-.77,.875)])
    if hero:
        animate_visor(body)
        for i in range(3):
            graphic.stripe('58737A',-1,-.233+.142*i,.346,.084,.183,.085)
        graphic.rect('354D56',-1,-.845,1.94,1.69,.037)
    else:
        # Mirrored wedges stay readable when a panel is reduced to the board size.
        for sign in (-1,1):
            def eye(tint,depth,points):
                pts=[(.04+sign*x,z) for x,z in points]
                graphic.poly(tint,depth,pts if sign>0 else pts[::-1])
            eye('FF734A',-1.082,[(.08,1.225),(.66,1.52),(.64,1.15),(.56,1.017),(.16,.998),(.08,1.044)])
            eye('FFF3C8',-1.091,[(.085,1.22),(.65,1.50),(.626,1.19),(.55,1.095),(.18,1.06),(.085,1.10)])
            eye('FF563D',-1.101,[(.042,1.24),(.673,1.55),(.709,1.665),(.58,1.665),(.04,1.385)])
        graphic.poly('60162B',-1,[(-.35,.28),(-.18,.475),(.18,.475),(.35,.28),(.24,.28),(.133,.371),(-.133,.371),(-.24,.28)])
        graphic.rect('FF8D77',-1,-.845,1.94,1.69,.037)
    graphic.flat('HeroOptics' if hero else 'Optics',body)
    for j in range(3):
        mark=slab('HeroStripe' if hero else 'Top mark',body,-.44+j*.34,0,2.258,.185,.91,accent,.022,accent)
        mark.rotation_euler.z=-.31


def backdrop(parent):
    art=Shapes()
    L=10
    horizon=-.32
    for j in range(128):
        art.rect(mix('F6F7E6','B9E0E5',j/127),15,-L,horizon+(7.52-horizon)*j/128,2*L,(7.52-horizon)/128+.004)
    art.disk('FFFFEE',14,3.57,2.32,.665)
    for x,z,w in [(-4.9,2.55,1.4),(-1.2,2.27,1.2),(1.77,2.95,1.6)]:
        art.stripe('F8FFF4',13.8,x,z,w,.053,.16);art.stripe('F8FFF4',13.8,x+.27,z+.09,.58*w,.03,.12)
    lo=horizon
    scale=.58
    def ridge(clr,layer,pts):
        art.poly(clr,layer,[(a,lo+b*scale) for a,b in pts])
    ridge('A0C4C8',13,[(-L,0),(-L,1.2),(-5.55,1.73),(-4.91,1.56),(-3.08,3.15),(-1.04,1.85),(.48,2.24),(1.95,1.57),(3.1,1.94),(3.9,1.71),(5.13,2.4),(L,1.2),(L,0)])
    ridge('87AFB8',12.9,[(-3.08,3.15),(-2.68,2.27),(-2.9,2.42),(-2.41,1.55),(-.01,.59),(-1.04,1.85)])
    ridge('FAFCF1',12.8,[(-4.08,2.28),(-3.08,3.15),(-1.9,2.40),(-2.61,2.53),(-2.59,2.34),(-3.19,2.75),(-3.54,2.47),(-3.64,2.54)])
    ridge('F8FCF0',12.8,[(4.49,2.04),(5.13,2.4),(5.66,2.08),(5.21,2.19),(5.09,2.11)])
    ridge('729CA4',12.5,[(-L,0),(-L,1.36),(-4,.82),(-2.42,1.18),(-.4,1.49),(1.75,.91),(3.41,1.37),(4.72,1.05),(L,1.62),(L,0)])
    ridge('548391',12.4,[(-L,0),(-L,.45),(-3.6,.9),(-1.5,.65),(.75,.81),(2.9,.45),(4.2,.82),(L,.43),(L,0)])
    art.rect('B3D6D1',12.1,-L,-8.51,2*L,8.51+lo+.04)
    art.rect('E4F6EB',12,-L,lo,2*L,.049)
    for j in range(27):
        art.stripe('D9EBDF',11.8,-L+.1+(j*3.49)%(L*2-1.21),lo-.24-(j*1.18)%2.7,.44+.16*(j%5),.028,.1)
    art.flat('Alpine lake',parent).scale.y=.018


def shading(s):
    s.light='FLAT'
    s.color_type='MATERIAL'
    s.show_shadows=False
    s.show_specular_highlight=False
    s.show_object_outline=False
    s.show_cavity=False



def smooth(u):
    u=min(1,max(0,u))
    return u*u*(3-2*u)

def track(t,*poses):
    for (a,x),(b,y) in zip(poses,poses[1:]):
        if t<=b:return x+(y-x)*smooth((t-a)/(b-a))
    return poses[-1][1]

def gate(t,a,b,w=.25):
    return smooth((t-a)/w)*(1-smooth((t-b)/w))

def sample(o,path,value,f):
    setattr(o,path,value)
    o.keyframe_insert(data_path=path,frame=f)

def put(o,p,f):
    sample(o,'location',p,f)

def size(o,s,f):
    sample(o,'scale',(s,s,s) if isinstance(s,(int,float)) else s,f)

def rot(o,p,f):
    sample(o,'rotation_euler',p,f)

def actor(name='Player',enemy=False,sz=1):
    root=obj(name)
    pivot=obj(name+'Motion',None,root)
    model=obj(name+'Art',None,pivot)
    model.scale=(.55*sz,.573*sz,.55*sz)
    bot(model,'A61D2D' if enemy else ACC,not enemy)
    shadow=obj(name+'Shadow')
    for k,(r,c) in enumerate([(.9,'B1C5B9'),(.73,'779891')]):
        disc('Contact',shadow,0,0,.025+.006*k,r*sz,c).scale.y=.79
    return root,pivot,shadow

def pose(a,f,x=0,y=0,z=0,yaw=-.18,motion=0,ground=0):
    root,pivot,shadow=a
    put(root,(x,y,z),f)
    put(shadow,(x,y,ground),f)
    size(shadow,max(.34,1-(z-ground)*.17),f)
    rot(root,(0,0,yaw),f)
    if root.name.endswith(('_Player','_Partner')):
        strain,bank,_,_=performance((f-1)/FPS,root.name.endswith('_Partner'))
        motion+=strain
        if num!=27:
            rot(pivot,(0,bank,0),f)
            lift=0 if num==28 else (.55*W/2-.052)*(1-motion*.56)*abs(sin(bank))
            put(pivot,(0,0,lift),f)
    size(pivot,(1-motion*.56,1-motion*.4,1+motion),f)

def platform(x,y,z,w,h,paint='F6F7EB'):
    slab('Deck',None,x,y,z,w,h,paint,.43,DARK,.09)
    slab('Deck trim',None,x,y-h/2-.002,z-.065,w-.18,.016,'86AAA8',.095,'86AAA8')
    g=Shapes()
    for j in range(-int(w/2),int(w/2)+1):
        if abs(j)<w/2-.06:g.rect('C5D9D0',-.006,j,-h/2,.018,h)
    for j in range(-int(h/2),int(h/2)+1):
        if abs(j)<h/2-.06:g.rect('C5D9D0',-.007,-w/2,j,w,.018)
    for k in range(-int(w/4),int(w/4)+1):
        if abs(k*2)<w/2-.3:
            for j in range(3):g.stripe('608387',-.013,k*2-.23+j*.155,-h/2+.28,.085,.28,.12)
    g.flat('Deck grid',None,(x,y,z)).rotation_euler.x=-pi/2

def pillar(x,y,h=.86,w=.49,shade=TEAL,par=None,z=0):
    p=obj('Post',None,par,(x,y,z))
    slab('Foot',p,0,0,.14,w+.16,w+.16,DARK,.14,DARK,.06)
    slab('Marker',p,0,0,h,w,w,'DCEAE1',h-.13,'8EB0AF',.05)
    slab('Band',p,0,0,h-.09,w+.01,w+.01,shade,.2,shade,.05)
    slab('Light',p,0,0,h+.008,w*.68,w*.68,shade)
    return p

def badge(name,x,y,label,w=2.24,paint=BLUE):
    p=obj(name,None,hud,(x,y,.1))
    slab('Tag',p,0,0,0,w,.52,paint,corner=.06)
    type_mesh('Caption',p,0,0,label,.227,PAPER,mono,w-.18,True)
    return p

def beacon(x,y,z,color=GOLD):
    p=obj('Beacon',None,None,(x,y,z))
    for k,(r,c) in enumerate([(.53,INK),(.452,color),(.201,'FFF9D6')]):
        d=slab('Diamond',p,0,0,k*.014,1.41*r,1.41*r,c,corner=.04)
        d.rotation_euler.z=pi/4
    p.rotation_euler.x=pi/2
    return p

def lines(par,x,y,w,h,c,dashed=False):
    for sign in (-1,1):
        for vert in [True,False]:
            length=h if vert else w
            count=round(length/.32) if dashed else 1
            for k in range(count):
                u=length*((k+.5)/count-.5)
                a=length/count*(.62 if dashed else 1)
                slab('Guide',par,x+(sign*w/2 if vert else u),y+(u if vert else sign*h/2),.06,.045 if vert else a,a if vert else .045,c)

def reticle(par,x,y,r,c):
    p=obj('Sight',None,par,(x,y,.114))
    for j in range(4):
        disc('Bracket',p,0,0,0,r,c,r-.065,pi*.32,pi*(.09+j*.5),12)
    disc('Sight dot',p,0,0,.004,.049,c)
    return p

def head():
    slab('Top rail',hud,0,3.96,0,12.05,1.10,INK)
    slab('Base rail',hud,0,-4.09,0,12.05,.85,INK)
    for j in range(3):
        edge('Series',hud,(-5.65+.142*j,3.775),(-5.48+.142*j,4.15),.083,ACC)
    type_mesh('Index',hud,-4.86,3.96,tag,.337,ACC,mono)
    type_mesh('Title',hud,-4.04,3.96,NAMES[num-1].upper(),.368,PAPER,heavy,9.65)
    type_mesh('Cue',hud,-5.6,-4.055,CAPTIONS[num-1],.281,PAPER,heavy,11.12)
    bar=obj('Time',None,hud,(-6,-4.445,.05))
    slab('Progress',bar,6,0,0,12,.072,ACC)
    size(bar,(.0001,1,1),1);size(bar,(1,1,1),301)

def view(f,eye,focus,roll=0,lens=32,skyshift=0):
    eye,focus=Vector(eye),Vector(focus)
    put(cam,eye,f);put(aim,focus,f)
    matrix=(focus-eye).to_track_quat('-Z','Y').to_matrix() @ Matrix.Rotation(roll,3,'Z')
    rot(cam,matrix.to_euler('XYZ',cam.rotation_euler),f)
    if cam.data.type=='PERSP':
        sample(cam.data,'lens',lens,f)
        size(hud,1.5*3/lens,f)
        size(sky,80*3/lens,f)
        put(sky,(skyshift*240/lens,(eye.z-focus.z-3.2)*.36*240/lens,-80),f)
    else:
        put(sky,(skyshift,0,-80),f)
    rot(sky,(-pi/2,0,-roll),f)

def sidecam(f,x,z=1.82,roll=0):
    view(f,(x,-28,z+9),(x,0,z),roll,skyshift=-.088*x)

def side():
    n=num
    level= (5,24)
    if n in level:
        for x,z in [(-4,0),(0,1.6),(4,3.2)]:
            platform(x,0,z,3.74,4.3)
            pillar(x-1.48,1.57,.78,.32,z=z)
    elif n==25:
        platform(-4,0,0,9,4.2);platform(2.8,0,-4.1,4.6,4.2)
        beacon(2.8,0,-2.9);pillar(4.45,1.35,z=-4.1)
    elif n==6:
        platform(0,0,0,21,5)
        for x in (-10,10):pillar(x,1.45,2,.64,GOLD)
    elif n==7:
        for j,x in enumerate((-6,6)):
            platform(x,0,0,11.94,5)
            for d in (-4,4):pillar(x+d,1.7,1.48,.48,[TEAL,GOLD][j])
            beacon(x,1.66,2.4,[TEAL,GOLD][j])
        for x in [-.34,.34]:pillar(x,1.7,3.6,.54,DARK)
        slab('Threshold',None,0,1.7,3.84,1.42,.68,ACC,.24,DARK)
    elif n==27:
        for x in range(-4,5,2):pillar(x,1.4,.81,.48)
        platform(0,0,0,10,4.4)
        slab('Cliff',None,5.22,0,9,.44,4.4,DARK,9,'F6F7EB')
        for z in range(1,9):
            slab('Seam',None,4.98,0,z,.04,4.4,'97B6B3',.034,'97B6B3')
        beacon(4.3,1.2,7.6)
    elif n==36:
        platform(0,0,0,40,5)
    else:
        platform(0,0,0,46,5)
        for j in range(-20,21,4):pillar(j,1.78,1+(j//4%2)*.48,.46,TEAL if j%8 else GOLD)
    if n==3:lines(hud,0,-1.05,5.52,2.75,BLUE,True)
    if n in (1,2,4,6,23):
        for y in (-2.91,.48):slab('Center tick',hud,0,y,.036,.047,.25,INK)
    if n==8:gem=beacon(4,0,2.32)
    if n==26:cursor=reticle(hud,0,0,.42,INK)
    if n in (22,23):mode=[badge('Travel',-4.42,2.86,s,2.47) for s in (('SCROLL','RESET') if n==22 else ('ADVANCE','HOLD','RESET'))]
    if n==36:
        mate=actor('Partner')
        for o in mate[1].children[0].children:
            if 'HeroStripe' in o.name:
                o.material_slots[0].link='OBJECT';o.material_slots[0].material=material('46DBFF')
        seam=obj('Seam',None,hud)
        slab('Divider',seam,0,-.1,.023,.077,7.22,INK)
        for j in (-1,1):
            badge('Team',4.99*j,2.87,'P1' if j<0 else 'P2',1.12,BLUE if j<0 else '216999')
        wings=[]
        for j in (-1,1):
            wing=obj('Viewport',None)
            for k in range(12):pillar(0,1.72,.7+k%3*.4,.47,TEAL if j<0 else GOLD,wing)
            wings.append(wing)
    damp=-5.
    for f in range(1,302,2):
        t=(f-1)/50
        x=track(t,(0,-5),(.26,-5),(1.76,4),(2.4,4),(3.36,.5),(3.85,.5),(5.15,-5),(6,-5))
        z=0; cx=x;cz=1.82;roll=0;ground=0; yaw=-.16;motion=0
        if n==2:
            damp+=(x-damp)*(1-exp(-.02*4.7))
            cx=damp*(1-smooth((t-5.45)/.55))-5*smooth((t-5.45)/.55)
        elif n==3:
            if f==1:window=x
            window=min(max(window,x-2.05),x+2.05)
            cx=window*(1-smooth((t-5.15)/.77))-5*smooth((t-5.15)/.77)
        elif n==4:cx+=2.13*(gate(t,.25,1.52,.37)-gate(t,2.4,3.28,.34)-gate(t,3.85,5,.34))
        elif n in level:
            x=-4
            for a,b,sgn in LEAPS:
                u=max(0,min(1,(t-a)/(b-a)))
                x+=sgn*4*smooth(u)
                z+=sgn*1.6*u+2.45*4*u*(1-u)
                ground+=sgn*1.6*smooth((u-.43)/.17)
                motion-=.11*gate(t,b-.02,b+.05,.092)
                if n==24:cz+=sgn*1.6*smooth((t-b)/.27)
            z+=.77*gate(t,.13,.36,.24)
            cx=x
            if n==5:cz+=max(0,z-1.48)
        elif n==6:
            x=-9.14*cos(t*pi/3);cx=max(-4.52,min(4.52,x))
        elif n==7:
            x=-5.9*cos(t*pi/3);cx=-6+12*gate(t,1.29,4.25,.46)
        elif n==8:
            x=-4+3.7*gate(t,.2,4.2,1.39);cx=x+2.05*gate(t,1.33,3.8,.85)
            size(gem,.92+.12*sin(t*2*pi),f)
        elif n==22:
            cx=track(t,(0,-7),(4.98,7),(5.92,-7))
            x=track(t,(0,-7),(.97,-7),(2.37,2.5),(3.56,2.5),(4.9,8),(5.92,-7))
            for j,p in enumerate(mode):size(p,int(j==(4.98<t<5.92)),f)
        elif n==23:
            x=track(t,(0,-5),(1.86,2),(3,-1.91),(4.56,5),(5.88,-5))
            cx=track(t,(0,-5),(1.86,2),(3.77,2),(4.56,5),(5.88,-5))
            if t<4.56:cx=max(x,cx if t<3 else 2)
            for j,p in enumerate(mode):size(p,int(j==(2 if 4.56<t<5.88 else 1 if cx>x+.025 else 0)),f)
        elif n==25:
            x=-3.56+3.32*gate(t,.15,4.66,1.14)
            peek=gate(t,1.56,3.73,.75);cx=x+2.72*peek;cz=1.82-3.49*peek
        elif n==26:
            x=-1.82*cos(t*pi/3)
            shift=3.22*sin(t*pi*2/3);cx=x+shift*.72
            put(cursor,(shift,1.1*cos(t*2*pi/3),.12),f)
        elif n==27:
            u=gate(t,1.47,3.93,.67);v=gate(t,0,4.7,1.3);r=gate(t,2.16,3.14,.78)
            x=-2+5.42*v+1.55*u;z=.68*u+4.62*r;cx=x-1.69*u;cz=z+1.82-1.82*u;roll=pi*.5*u
            yaw=0
        elif n==36:
            a=gate(t,.34,3.8,1.84);d=1.22+1.78*min(a*1.95,1)
            split=max(0,(a-1/1.95)/(1-1/1.95));cx=0;x=-d
            pose(mate,f,d,0,0,.19)
            size(seam,(smooth(split*6),1,1),f)
            for j,wing in zip((-1,1),wings):
                for k,p in enumerate(wing.children):
                    u=(k*1.85+.7-6*split)%22.2
                    put(p,(j*u,1.72,0),f); size(p,min(1,u*2),f)
        pose(hero,f,x,0,z,yaw,motion,ground)
        if n==27:
            rot(hero[1],(0,-roll,0),f)
            size(hero[2],1-u,f)
        sidecam(f,cx,cz,roll)

def labels(*words):
    return [badge('Mode',-4.28,2.85,w,2.7,BLUE if not i%2 else DARK) for i,w in enumerate(words)]

def switch(items,k,f):
    for j,p in enumerate(items):size(p,int(k==j),f)

def wall(fade=False):
    p=obj('Barrier')
    for z in (.085,3.09):slab('Edge',p,0,0,z,2.48,.34,DARK,.086,DARK)
    for x in (-1.2,1.2):slab('Frame',p,x,0,3.04,.083,.33,TEAL,3,TEAL)
    if fade:
        group=obj('Screen door',None,p)
        for j in range(48):
            slab('Slat',group,0,0,.086+(j+1)*2.92/48,2.34,.018,'6B9397',2.96/48,'678B8F')
    else:
        slab('Screen',p,0,0,3.01,2.34,.26,'85A7A4',2.94,'719799')
        for z in (.24,2.81):slab('Inlay',p,0,-.135,z,2.34,.02,'C2D9CC',.055,'C2D9CC')
        for j in range(3):
            o=slab('Stripe',p,-.89+.146*j,-.148,2.66,.078,.23,'D0E3D2')
            o.rotation_euler=(pi/2,.0,-.0)
    return p

def plan(n):
    p=obj('Plan',None,hud,(4.53,1.97,.092))
    slab('Inset',p,0,0,0,2.31,2.35,INK,corner=.14)
    if n==9:
        pts=[(.59*sin(k*pi/10),-.87+.087*k) for k in range(21)]
        for a,b in zip(pts,pts[1:]):edge('Path',p,a,b,.043,WHITE)
    elif n==13:
        edge('Arm',p,(0,-.92),(0,.75),.04,MUTED)
        slab('Pilot',p,0,.76,.04,.25,.25,ACC)
    elif n==18:
        disc('Orbit',p,0,0,.04,.83,MUTED,.8)
        disc('Foe',p,0,0,.05,.16,RED)
    token=disc('Position',p,0,0,.07,.126,ACC)
    line=slab('Wall position',p,0,-.96,.048,1.72,.098,GOLD) if n==13 else None
    return token,line

def course(n):
    if n in (9,19,29,30):
        platform(0,12,0,13,44)
        for j in range(-3,12):
            mid=2.25*sin((j*2/16)*2*pi) if n==9 else 0
            for side in (-1,1):
                x=mid+3.62*side
                pillar(x,j*2,1.02+j%3*.17,.45,TEAL if j%3 else GOLD)
                slab('Lane',None,x-side*.51,j*2,.017,.082,1.69,TEAL)
        if n==30:
            for j in range(-1,12):
                for side in (-1,1):edge('Course arrows',None,(side*.42,j*2-.33),(0,j*2),.088,TEAL)
    else:
        platform(0,0,0,15,16)
        for k in range(-3,4):
            for j in (-1,1):
                pillar(j*6.71,2*k,1.1,.54,GOLD if k%3==0 else TEAL)
                if abs(k)<3:pillar(2.38*k,j*7.39,.9,.48,TEAL)
        for s in [-1,1]:
            for k in (-4,-3,3,4):
                slab('Corner',None,s*5.91,k,.012,.17,.68,TEAL)
        if n in (10,12,18,31,34,35):
            for r in [3.78,4.08]:
                disc('Arena ring',None,0,0,.013,r,'85B4B0',r-.054)
            for j in range(12):
                a=j*pi/6
                edge('Tick',None,(3.8*cos(a),3.8*sin(a)),(4.08*cos(a),4.08*sin(a)),.082,TEAL)

def depth():
    n=num
    course(n)
    if n in (9,13,18):token,rail=plan(n)
    if n in (11,12,17,18,21,33,34):foe=actor('Enemy',True,.94)
    if n in (11,17,34):second=actor('Rival',True,.94)
    if n in (11,13,14,15,16,32):panel=wall(n==16)
    if n in (10,31,35):goal=beacon(4.25,4,1.95)
    if n==15:
        mask=obj('Occluded pilot')
        for j,(k,c) in enumerate([(1.07,ACC),(1,INK)]):
            slab('Silhouette',mask,0,0,j*.014,k,k*1.18,c,corner=.096)
        for j in (-1,1):slab('Eye',mask,.16*j,.04,.04,.133,.16,ACC,corner=.024)
        mask.rotation_euler.x=pi/2
    if n==16:bars=next(ch for ch in panel.children if 'Screen door' in ch.name)
    if n==17:modes=labels('EXPLORE','AIM','COMBAT','SPRINT')
    if n in (18,33,34):sight=reticle(hud,0,0,1 if n==18 else .81,INK)
    if n==21:
        ball=disc('Incoming',None,0,0,0,.205,RED)
        ball.rotation_euler.x=pi/2
        flash=obj('Impact')
        for j in range(9):
            a=j*2*pi/9
            edge('Spark',flash,(.55*cos(a),.55*sin(a)),(1.06*cos(a),1.06*sin(a)),.084,GOLD)
        flash.rotation_euler.x=pi/2
    if n==28:
        cable=obj('Pendulum',None,None,(0,0,6.65))
        slab('Cable',cable,0,0,0,.082,.082,DARK,5.31,DARK)
        pivot=beacon(0,0,6.65)
    if n==29:modes=labels('COAST','CHARGE','LAUNCH','RESET')
    if n==30:modes=labels('HOLD UP','KEEP UP','RETURN')
    if n==32:modes=labels('CAM A','CAM B')
    if n==33:modes=labels('BASELINE','STABILIZED')
    if n==34:modes=labels('TARGET 1','TARGET 2')
    if n==35:modes=labels('EXPLORE','NAVIGATE')
    if n==19:
        dial=obj('Speed',None,hud,(-5.55,2.91,.10))
        slab('Scale',dial,1.52,0,0,3.24,.45,INK,corner=.08)
        type_mesh('Caption',dial,.08,0,'FOV',.205,WHITE,mono)
        needle=obj('Field',None,dial,(.89,0,.05))
        slab('Field width',needle,1.0,0,0,2,.18,ACC)
    for f in range(1,302,2):
        t=(f-1)/50
        x=y=z=0;motion=0;yaw=-.19
        eye=(0,-9,3.84);look=(0,0,1.72);lens=31;roll=0;shift=0
        u=gate(t,.42,3.94,1.61)
        if n==9:
            a=gate(t,.1,3.12,2.72); y=16*a;x=2.25*sin(a*2*pi)
            eye=(x+2.65*cos(a*2*pi),y-8.35,4.51)
            look=(x,y+.43,1.62);shift=.75*cos(a*2*pi)
            put(token,(.59*sin(a*2*pi),-.87+1.74*a,.07),f)
        elif n==10:
            a=track(t,(0,0),(.4,0),(1.65,1.39),(2.23,1.39),(3.48,0),(4.2,-.75),(4.71,-.75),(5.82,0))
            eye=(8.3*sin(a),-8.3*cos(a),3.75);shift=-a*1.55
        elif n==11:
            a=1-2*gate(t,1.21,3.95,.69)
            eye=(a*3.02,-7.95,2.11);look=(0,2.15,.79)
            x=0;y=-2.15; yaw=.15*a
            put(panel,(0,1.34,0),f);size(panel,(.89,1,.69),f)
            pose(foe,f,-1.7,4.4,0,.12)
            pose(second,f,1.7,4.4,0,-.12)
        elif n==12:
            x=-.95-3.43*u;y=-.92+.58*sin(t*pi/3)
            pose(foe,f,-x,.93+1.8*sin(t*pi/3),0,.16)
            eye=(0,-5.88-5.3*u,3.11+1.68*u);look=(0,0,1.13)
            lens=30
        elif n==13:
            b=-10.51+5.96*u
            put(panel,(0,b,0),f);size(panel,(3.14,1,1.46),f)
            boom=min(9,-b-.58)
            eye=(0,-boom,1.26+.26*boom);look=(0,0,1.06)
            put(token,(0,.76-.154*boom,.07),f);put(rail,(0,.76+.154*b,.05),f)
        elif n in (14,15,16,32):
            p=track(t,(0,3.75),(.4,3.75),(2,0),(3.06,0),(4.52,-3.75),(5.87,3.75))
            if n==32:p=3.75*(1-gate(t,.47,3.74,1.45))
            put(panel,(p,-2.62,0),f)
            cover=max(0,min(1,(2.36-abs(p))/1.35))
            if n==14:
                k=smooth(cover)
                eye=(0,-9+4.95*k,3.84+6*k)
                look=(0,0,1.72-.74*k)
            if n==15:
                # Project only the overlap interval onto the front of the wall.
                left=max(-.5,p-1.17);right=min(.5,p+1.17)
                visibility=max(0,right-left)
                put(mask,((left+right)*.5,-2.82,1.61),f)
                size(mask,(visibility,1 if visibility else 0,1),f)
            if n==16:
                opacity=1-.993*smooth(cover)
                for s in bars.children:
                    size(s,(1,1,opacity),f)
            if n==32:
                a=int(1.03<t<4.63)
                switch(modes,a,f)
                eye=(-6.1*a,-9+3.88*a,3.84+2.16*a);shift=-1.18*a

        elif n==17:
            a=gate(t,.74,1.98,.52);b=gate(t,1.98,3.32,.52);c=gate(t,3.32,5.12,.52)
            switch(modes,1 if .74<t<=1.98 else 2 if 1.98<t<=3.32 else 3 if 3.32<t<=5.12 else 0,f)
            y=-1.35+2.26*c
            eye=(1.68*a,-9+2.32*a-1.32*b+y,3.85-1.35*a+3.64*b-1.18*c)
            look=(.52*a,0,1.48-.4*a-.64*b)
            lens=31+6*a-5*b-7*c
            pose(foe,f,.58,4.69,0,.1);pose(second,f,3-1.49*b,-.41+b,0,-.2)
        elif n==18:
            a=t*pi/3
            x=3.10*cos(a);y=3.10*sin(a)
            # Keep the pilot on the near arc and the foe centered.
            eye=(10*cos(a+.84),10*sin(a+.84),5.25)
            look=(0,0,.72); yaw=a+.84+pi/2
            pose(foe,f,0,0,0,yaw)
            put(token,(.82*cos(a),.82*sin(a),.07),f)
            shift=1.26*sin(a)
        elif n==19:
            phase=min(t,6-t)
            y=-1+15*(phase/3-sin(2*pi*phase/3)/(2*pi))
            speed=sin(pi*phase/3)**2
            eye=(0,y-8.42,3.21);look=(0,y+.28,1.56);lens=37-15*speed
            size(needle,(.22+.78*speed,1,1),f)
        elif n==20:
            phase=t%3
            q=min(1,max(0,(phase-.46)/1.15));z=4*2.68*q*(1-q)
            since=phase-1.61
            dx=-.68*exp(-4.5*since)*sin(13*since) if 0<since<1.24 else 0
            motion=.085*sin(q*pi)-.19*gate(phase,1.57,1.68,.09)-.11*gate(phase,.21,.36,.105)
            eye=(0,-9,3.84+dx);look=(0,0,1.72+dx)
        elif n==21:
            phase=t%3
            hit=phase-1.38
            q=max(0,min(1,(phase-.29)/1.09))
            sign=1 if t<3 else -1
            put(ball,(sign*(4.23-3.57*q),-.41,.77+(0 if t<3 else 2.01*(1-q))),f)
            size(ball,int(.29<phase<1.38),f)
            put(flash,(sign*.61,-.8,.81),f)
            size(flash,(1-.5*smooth(hit/.25)) if 0<hit<.21 else 0,f)
            kick=.56*exp(-5*hit)*sin(25*hit) if 0<hit<1.32 else 0
            dx=sign*kick;dz=0 if t<3 else .66*kick
            eye=(dx,-9,3.84+dz);look=(dx,0,1.72+dz)
            motion=-abs(kick)*.23
            pose(foe,f,sign*4.23,0,0,sign*-.2)
            size(foe[0],gate(phase,0,2.45,.44),f);size(foe[2],gate(phase,0,2.45,.44),f)
        elif n==28:
            a=-.97*cos(t*pi/3)
            x=5.34*sin(a);z=5.34*(1-cos(a))+.074
            eye=(x*.76,-10,4.14-1.67*sin(a)**2);look=(x*.88,0,z+1.91-.48*sin(a)**2)
            roll=-.083*sin(2*a);shift=-.84*sin(a)
        elif n==29:
            prep=gate(t,.54,2.04,1.24)*(1-smooth((t-2.04)/.42))
            burst=gate(t,2.05,2.54,.38)*(1-smooth((t-2.55)/1.41))
            y=track(t,(0,0),(2.05,0),(2.91,10),(4.24,10),(5.85,0))
            eye=(0,y-8.81+2.81*prep-3.36*burst,3.54-.91*prep)
            look=(0,y,1.54-.42*prep);motion=-.22*prep+.09*burst
            switch(modes,1 if .54<t<2.05 else 2 if 2.05<=t<3.83 else 3 if 4.24<t<5.85 else 0,f)
        elif n==30:
            y=track(t,(0,0),(4.4,12),(5.94,0))
            a=1 if 2.12<t<4.62 else 0
            eye=((2*a-1)*7.3,y+(2*a-1)*4.53,5.1);look=(0,y,1.21)
            shift=1.38*(1-2*a)
            switch(modes,0 if t<=2.12 or t>=5.94 else 1 if t<=4.4 else 2,f)
            yaw=-.26
        elif n==31:
            a=gate(t,.38,3.31,2.13)
            pitch=.19+a*.99;dist=6.3+a*5.3
            eye=(0,-dist*cos(pitch),1.26+dist*sin(pitch));look=(0,0,1.26)
            lens=34-5*a
        elif n==33:
            p=t%3; k=gate(p,.54,1.96,.46)
            j=.62*k*sin(p*16);h=.39*k*cos(p*13)
            x=-1.61;y=-1.1;eye=(j,-7.42,3.22+h)
            look=(0,3,.66) if t>=3 else (j,3,.66+h)
            switch(modes,int(t>=3),f)
            pose(foe,f,0,3,0,.17)
        elif n==34:
            a=gate(t,2.17,4.84,.57)
            y=-.8;x=-.38
            eye=(0,-8.16,3.91);look=(-2.45+4.9*a,2.59,.64)
            shift=.67-1.34*a
            pose(foe,f,-2.45,2.59,0,.16)
            collapse=1-gate(t,1.78,4.31,.38)
            size(foe[1],(1,1,max(.001,collapse)),f)
            pose(second,f,2.45,2.59,0,-.16)
            switch(modes,int(a>.5),f)
        elif n==35:
            k=gate(t,1,3.85,1.43)
            a=-1.38+2.197*k
            eye=(-7.67*sin(a),-7.67*cos(a),3.44);look=(1.73*k,1.63*k,1.32)
            yaw=-a;shift=1.33*cos(a+.95)
            switch(modes,int(1<t<4.2),f)
            rot(goal,(pi/2,0,-a),f)
            size(goal,1+.109*sin(2*pi*t),f)
        pose(hero,f,x,y,z,yaw,motion)
        if n==28:
            reach=Vector((0,0,W*.55*hero[1].scale.z))
            reach.rotate(hero[1].rotation_euler)
            reach.rotate(hero[0].rotation_euler)
            offset=hero[0].location+reach-cable.location
            # -Z follows the attachment. A minimal rotation avoids poles at the trough.
            rot(cable,Vector((0,0,-1)).rotation_difference(offset).to_euler(),f)
            size(cable,(1,1,offset.length/5.31),f)
        view(f,eye,look,roll,lens,shift)

def build(ids,output):
    global heavy,mono,scene,col,tag,num,hero,cam,aim,sky,hud
    bpy.ops.wm.read_factory_settings(use_empty=True)
    fallback=db.curves.new('Fallback','FONT')
    def face(filename):
        path=Path('C:/Windows/Fonts')/filename
        return db.fonts.load(str(path)) if path.is_file() else fallback.font
    heavy=face('arialbd.ttf')
    mono=face('consolab.ttf')
    first=bpy.context.scene
    guide=db.texts.new('Study guide')
    guide.write("CAMERA TECHNIQUES   /   Choose a scene and play in camera view.\n"
        "Each study runs for 6 seconds. Frame 301 holds the loop endpoint outside playback.\n"
        "Dark cube with lime eyes = player. Red cube = enemy. Gold diamond = destination.\n"
        "PlayerMotion controls body acting. Edit Eye, Lid, Brow and Smile keys under PlayerArt.\n"
        "The HUD, split layout and visibility cues are editable teaching graphics.\n"
        "01-21 inspired by Daniel Davis. See the skill for implementation and additional sources.\n\n")
    for k,num in enumerate(ids):
        tag=f'{num:02}'
        scene=first if k==0 else db.scenes.new('Study')
        bpy.context.window.scene=scene
        scene.name=tag+' | '+NAMES[num-1]
        r=scene.render
        r.engine='BLENDER_WORKBENCH'
        r.resolution_x,r.resolution_y,r.resolution_percentage=1280,960,100
        r.image_settings.file_format='PNG';r.image_settings.color_mode='RGB'
        r.fps=FPS;r.use_sequencer=False;r.filepath='//renders/'+tag+'_'
        scene.view_settings.view_transform='Standard'
        scene.display.render_aa='8';scene.display.viewport_aa='5'
        shading(scene.display.shading)
        scene.sync_mode='FRAME_DROP'
        scene.world=db.worlds.new('Alpine Ink')
        scene.world.color=material('CAE5DF').diffuse_color[:3]
        scene.frame_start=1;scene.frame_end=FRAME
        scene['Focus']=CAPTIONS[num-1]
        guide.write(scene.name+'  /  '+scene['Focus']+'\n')
        for i in range(6):scene.timeline_markers.new(str(i)+'s',frame=1+i*FPS)
        col=group('Cameras_'+tag)
        cam=obj('Rig',db.cameras.new('Lens '+tag))
        cam.name='CAM_'+scene.name
        cam.data.passepartout_alpha=1
        cam.data.clip_end=180
        cam.data.clip_start=.025
        cam.data.sensor_fit='HORIZONTAL';cam.data.sensor_width=36
        scene.camera=cam
        aim=obj('Target');aim.name='EMPTY_CamTarget_'+tag
        flat=num<=8 or num in (22,23,24,25,26,27,36)
        if flat:cam.data.type='ORTHO';cam.data.ortho_scale=12
        col=group(tag+'_Alpine')
        sky=obj('Sky',None,cam,(0,0,-80))
        backdrop(sky)
        col=group(tag+'_Overlay')
        hud=obj('HUD',None,cam,(0,0,-1.5))
        head()
        col=group(tag+'_Actors')
        hero=actor()
        col=group(tag+'_Course')
        if flat:side()
        else:depth()
        scene.frame_set(1)
        print('Built',scene.name,flush=True)
    db.curves.remove(fallback)
    for font in (heavy,mono):
        if font.filepath!='<builtin>':db.fonts.remove(font)
    for a in db.actions:
        a.name='AN_'+a.name
        for fc in a.layers[0].strips[0].channelbags[0].fcurves:
            keys=fc.keyframe_points
            enums=bpy.types.Keyframe.bl_rna.properties['interpolation'].enum_items
            cut=any(code in a.name for code in ('CAM_30','CAM_32','30_Sky','32_Sky','Mode','Travel'))
            for mode in ['CONSTANT','CONSTANT' if cut else 'LINEAR' if 'Time' in a.name else 'BEZIER']:
                keys.foreach_set('interpolation',[enums[mode].value]*len(keys))
            fc.update()
    for screen in db.screens:
        for area in screen.areas:
            if area.type=='VIEW_3D':
                space=area.spaces.active
                space.region_3d.view_perspective='CAMERA'
                space.region_3d.view_camera_zoom=-6
                space.overlay.show_overlays=False
                space.show_gizmo=False
                space.shading.type='SOLID';shading(space.shading)
    bpy.context.preferences.filepaths.save_version=0
    bpy.context.window.scene=first
    bpy.context.view_layer.update()
    bpy.ops.wm.save_as_mainfile(filepath=str(output),compress=True,relative_remap=False)

if __name__=='__main__':
    if not bpy.app.background or db.filepath or db.is_dirty:
        raise SystemExit('Run in a new background process with --factory-startup and no input project.')
    parser=argparse.ArgumentParser()
    parser.add_argument('--ids',default='all',type=select_ids)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args(sys.argv[sys.argv.index('--')+1:])
    target=args.output.resolve()
    if target.suffix.lower()!='.blend' or target.exists():
        raise FileExistsError('Choose an unused .blend output path')
    target.parent.mkdir(parents=True,exist_ok=True)
    build(args.ids,target)
