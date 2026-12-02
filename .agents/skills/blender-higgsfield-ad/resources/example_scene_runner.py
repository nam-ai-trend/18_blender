import bpy, bmesh, math
from math import sin, cos, pi, radians

D = '/Users/gwn/blender/nam_ad/'
# ---------- 새 씬 (기존 씬은 건드리지 않음) ----------
if 'NAM_Ad' in bpy.data.scenes:
    old = bpy.data.scenes['NAM_Ad']
    for o in list(old.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    sc = old
else:
    sc = bpy.data.scenes.new('NAM_Ad')
col = sc.collection

def link(o):
    col.objects.link(o); return o

def mat(name, rgb, rough=0.5, metal=0.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    m.use_nodes = True
    b = next((n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)
    if b is None:  # 5.x: 노드가 비어있을 수 있음 -> 직접 생성 후 출력에 연결
        b = m.node_tree.nodes.new('ShaderNodeBsdfPrincipled')
        out = next((n for n in m.node_tree.nodes if n.type == 'OUTPUT_MATERIAL'), None) or m.node_tree.nodes.new('ShaderNodeOutputMaterial')
        m.node_tree.links.new(b.outputs['BSDF'], out.inputs['Surface'])
    b.inputs['Base Color'].default_value = (*rgb, 1)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    return m

def mesh_obj(name, bm, m, smooth=False):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    if smooth:
        for p in me.polygons: p.use_smooth = True
    me.materials.append(m)
    return link(bpy.data.objects.new(name, me))

def sphere(name, m, sc3, loc, parent=None):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=16, radius=1)
    o = mesh_obj(name, bm, m, True); o.scale = sc3; o.location = loc
    if parent: o.parent = parent
    return o

def cyl(name, m, r, length, loc, parent=None, r2=None):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=20, radius1=r, radius2=(r if r2 is None else r2), depth=length)
    o = mesh_obj(name, bm, m, True); o.location = loc
    if parent: o.parent = parent
    return o

def box(name, m, size, loc, parent=None):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    o = mesh_obj(name, bm, m); o.scale = size; o.location = loc
    if parent: o.parent = parent
    return o

def empty(name, loc=(0, 0, 0), parent=None):
    e = link(bpy.data.objects.new(name, None)); e.location = loc
    e.empty_display_size = 0.05
    if parent: e.parent = parent
    return e

# ---------- 머티리얼 ----------
M_skin = mat('skin', (0.82, 0.58, 0.45), 0.55)
M_top = mat('top', (0.95, 0.28, 0.22), 0.6)
M_legg = mat('legg', (0.04, 0.04, 0.06), 0.5)
M_shoe = mat('shoe', (0.95, 0.95, 0.95), 0.5)
M_hair = mat('hair', (0.06, 0.035, 0.03), 0.35)
M_dark = mat('dark', (0.02, 0.01, 0.01), 0.3)
M_mouth = mat('mouth', (0.45, 0.05, 0.07), 0.3)
M_teeth = mat('teeth', (1, 1, 1), 0.3)
M_grass = mat('grass', (0.22, 0.42, 0.12), 0.9)
M_track = mat('track', (0.72, 0.27, 0.16), 0.85)
M_line = mat('line', (0.95, 0.95, 0.95), 0.7)
M_trunk = mat('trunk', (0.28, 0.17, 0.09), 0.9)
M_leaf = mat('leaf', (0.12, 0.38, 0.1), 0.8)
M_cream = mat('tube_cream', (0.96, 0.92, 0.85), 0.35)
M_gold = mat('tube_gold', (0.85, 0.62, 0.25), 0.25, 1.0)

# ---------- 환경 ----------
box('Ground', M_grass, (260, 120, 0.1), (60, 0, -0.05))
box('Track', M_track, (260, 5.0, 0.02), (60, 0, 0.0))
for i in range(-2, 52):
    box('Dash%d' % i, M_line, (2.0, 0.1, 0.025), (i * 5, 1.25, 0.012))
    box('Dash2_%d' % i, M_line, (2.0, 0.1, 0.025), (i * 5 + 2.5, -1.25 - 2.0, 0.012))
box('EdgeA', M_line, (260, 0.12, 0.025), (60, 2.5, 0.012))
box('EdgeB', M_line, (260, 0.12, 0.025), (60, -2.5, 0.012))
import random
random.seed(4)
for i in range(-4, 30):
    for side in (1, -1):
        x = i * 3.7 + random.uniform(-1, 1)
        y = side * random.uniform(7, 14)
        h = random.uniform(3.5, 5.5)
        cyl('Trunk', M_trunk, 0.18, h * 0.5, (x, y, h * 0.25))
        sphere('Leaf', M_leaf, (1.5, 1.5, h * 0.35), (x, y, h * 0.7))
for i in range(-4, 14):  # 가까운 가로수(시차용)
    x = i * 6.0
    cyl('TrunkN', M_trunk, 0.14, 3.0, (x, -4.6, 1.5))
    sphere('LeafN', M_leaf, (1.1, 1.1, 1.3), (x, -4.6, 3.4))

# ---------- 캐릭터 ----------
Root = empty('Runner')
Hips = empty('Hips', (0, 0, 0.9), Root)
Chest = empty('Chest', (0, 0, 0.0), Hips)
sphere('Pelvis', M_legg, (0.11, 0.16, 0.11), (0, 0, 0.0), Hips)
sphere('Torso', M_top, (0.105, 0.165, 0.27), (0, 0, 0.26), Chest)
sphere('Waist', M_skin, (0.09, 0.135, 0.07), (0, 0, 0.06), Chest)
Neck = cyl('Neck', M_skin, 0.04, 0.1, (0, 0, 0.55), Chest)
Head = empty('Head', (0, 0, 0.66), Chest)
sphere('Skull', M_skin, (0.105, 0.095, 0.12), (0, 0, 0.0), Head)
sphere('HairCap', M_hair, (0.11, 0.1, 0.115), (-0.015, 0, 0.03), Head)
for s in (1, -1):
    sphere('Eye', M_dark, (0.012, 0.012, 0.016), (0.098, s * 0.04, 0.02), Head)
    sphere('Brow', M_dark, (0.012, 0.03, 0.006), (0.095, s * 0.04, 0.05), Head)
Mouth = sphere('Mouth', M_mouth, (0.012, 0.03, 0.004), (0.098, 0, -0.05), Head)
Teeth = sphere('Teeth', M_teeth, (0.01, 0.026, 0.003), (0.1, 0, -0.045), Head)
Pony = empty('Pony', (-0.1, 0, 0.04), Head)
sphere('PonyMesh', M_hair, (0.05, 0.05, 0.17), (-0.04, 0, -0.14), Pony)

J = {}
def leg(side, tag):
    y = 0.09 * side
    th = empty('Thigh' + tag, (0, y, 0.0), Hips)
    cyl('ThighM' + tag, M_legg, 0.065, 0.43, (0, 0, -0.215), th, 0.05)
    kn = empty('Knee' + tag, (0, 0, -0.43), th)
    sphere('KneeS' + tag, M_legg, (0.052,) * 3, (0, 0, 0), kn)
    cyl('ShinM' + tag, M_legg, 0.05, 0.42, (0, 0, -0.21), kn, 0.038)
    an = empty('Ankle' + tag, (0, 0, -0.42), kn)
    box('Shoe' + tag, M_shoe, (0.24, 0.085, 0.07), (0.05, 0, -0.01), an)
    J['thigh' + tag] = th; J['knee' + tag] = kn

def arm(side, tag):
    sh = empty('Shoulder' + tag, (0, 0.19 * side, 0.5), Chest)
    sphere('ShoulderS' + tag, M_top, (0.055,) * 3, (0, 0, 0), sh)
    cyl('UpperArm' + tag, M_skin, 0.04, 0.28, (0, 0, -0.14), sh, 0.034)
    el = empty('Elbow' + tag, (0, 0, -0.28), sh)
    sphere('ElbowS' + tag, M_skin, (0.036,) * 3, (0, 0, 0), el)
    cyl('Forearm' + tag, M_skin, 0.034, 0.26, (0, 0, -0.13), el, 0.028)
    hand = empty('Hand' + tag, (0, 0, -0.27), el)
    sphere('HandS' + tag, M_skin, (0.04, 0.03, 0.05), (0, 0, 0), hand)
    J['upper' + tag] = sh; J['fore' + tag] = el; J['hand' + tag] = hand

leg(1, 'L'); leg(-1, 'R'); arm(1, 'L'); arm(-1, 'R')

# ---------- NAM SUNCREEN 튜브 (오른손) ----------
TubeRig = empty('TubeRig', (0, 0, 0.0), J['handR'])
Tube = empty('TubeHolder', (0.05, 0, 0.07), TubeRig)
TW, TH = 0.098, 0.19
tm = mat('tube_label', (1, 1, 1), 0.35)
PB = next(n for n in tm.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
img = bpy.data.images.load(D + 'tube_front.png', check_existing=True)
tex = tm.node_tree.nodes.new('ShaderNodeTexImage'); tex.image = img
tm.node_tree.links.new(tex.outputs['Color'], PB.inputs['Base Color'])
# 본체(크림색 박스) + 라벨 평면
box('TubeBody', M_cream, (0.02, TW * 0.96, TH * 0.99), (0, 0, 0.0), Tube)
bm = bmesh.new()
v = [bm.verts.new(p) for p in [(0, -TW / 2, -TH / 2), (0, TW / 2, -TH / 2), (0, TW / 2, TH / 2), (0, -TW / 2, TH / 2)]]
f = bm.faces.new(v); uv = bm.loops.layers.uv.new('UVMap')
# 앞쪽(+X)을 보는 면에서 이미지가 좌->우 읽히도록: local -Y가 이미지 왼쪽
for l, (u, w) in zip(f.loops, [(0, 0), (1, 0), (1, 1), (0, 1)]):
    l[uv].uv = (u, w)
Label = mesh_obj('TubeLabel', bm, tm); Label.location = (0.0105, 0, 0); Label.parent = Tube
cyl('TubeCap', M_gold, 0.032, 0.04, (0, 0, -TH / 2 - 0.02), Tube)

# ---------- 애니메이션 ----------
F0, F1 = 1, 360
sc.frame_start, sc.frame_end = F0, F1
sc.render.fps = 24

def clamp(x, a=0, b=1): return max(a, min(b, x))
def ease(f, a, b):
    t = clamp((f - a) / (b - a)); return t * t * (3 - 2 * t)

V = 3.2 / 24
def runner_x(f):
    x = 0.0
    for k in range(1, int(f)):
        v = V if k < 100 else V * clamp((130 - k) / 30)
        x += v
    return x
XS = runner_x(131)

def key(o, path, f):
    o.keyframe_insert(path, frame=f)

for f in range(F0, F1 + 1, 2):
    s = clamp((132 - f) / 32) if f > 100 else 1.0
    ph = 2 * pi * f / 18
    # Root
    Root.location = (runner_x(f), 0, 0)
    Root.rotation_euler = (0, 0, radians(-90) * ease(f, 128, 152))
    key(Root, 'location', f); key(Root, 'rotation_euler', f)
    # Hips
    Hips.location = (0, 0, 0.9 + 0.04 * s + 0.035 * cos(2 * ph) * s + 0.003 * sin(f / 24 * 2 * pi * 0.25) * (1 - s))
    key(Hips, 'location', f)
    lean = radians(9) * s
    Chest.rotation_euler = (0, lean, 0); key(Chest, 'rotation_euler', f)
    # 다리
    A = radians(42) * s
    for tag, sg in (('L', 1), ('R', -1)):
        J['thigh' + tag].rotation_euler = (0, -sg * A * sin(ph), 0)
        phk = ph + (0 if sg == 1 else pi)
        J['knee' + tag].rotation_euler = (0, (radians(15) + radians(65) * max(0, cos(phk - 0.2))) * s, 0)
        key(J['thigh' + tag], 'rotation_euler', f); key(J['knee' + tag], 'rotation_euler', f)
    # 팔
    sway = radians(2) * sin(f / 24 * 2 * pi * 0.3)
    # 왼팔
    uL = s * radians(38) * sin(ph) + (1 - s) * (radians(4) + sway)
    fL = s * (radians(-85) - radians(8) * sin(ph)) + (1 - s) * (radians(-14) + sway)
    # 오른팔 (제품)
    e1 = ease(f, 134, 170); e2 = ease(f, 240, 290)
    uR_stand = radians(-45) * e1 + radians(-17) * e2
    fR_stand = radians(-92) * e1 + radians(6) * e2 + radians(3) * sin((f - 170) / 24 * 2 * pi * 0.4) * e1 * (1 - e2)
    uR = s * radians(-38) * sin(ph) + (1 - s) * uR_stand
    fR = s * (radians(-85) - radians(8) * sin(ph + pi)) + (1 - s) * fR_stand
    for tag, u, fo in (('L', uL, fL), ('R', uR, fR)):
        J['upper' + tag].rotation_euler = (0, u, 0); J['fore' + tag].rotation_euler = (0, fo, 0)
        key(J['upper' + tag], 'rotation_euler', f); key(J['fore' + tag], 'rotation_euler', f)
    # 튜브: 세계 기준 수직 유지 + 등장 스케일
    TubeRig.rotation_euler = (0, -(lean + uR + fR) + radians(-4), 0)
    sc_t = ease(f, 128, 138)
    TubeRig.scale = (sc_t,) * 3
    key(TubeRig, 'rotation_euler', f); key(TubeRig, 'scale', f)
    # 머리 / 포니테일
    Head.rotation_euler = (0, radians(5) * ease(f, 150, 200) * sin(f / 24 * 2 * pi * 0.3 + 1) - lean * 0.5, 0)
    key(Head, 'rotation_euler', f)
    Pony.rotation_euler = (0, radians(-20) * s + radians(25) * sin(ph + 1.2) * s + radians(2) * sin(f / 10), 0)
    key(Pony, 'rotation_euler', f)
    # 미소
    sm = ease(f, 250, 320)
    Mouth.scale = (0.012, 0.03 + 0.012 * sm, 0.004 + 0.012 * sm); key(Mouth, 'scale', f)
    Teeth.scale = (0.01, 0.026 + 0.012 * sm, 0.003 + 0.006 * sm); key(Teeth, 'scale', f)

# ---------- 카메라 ----------
cam_d = bpy.data.cameras.new('Cam_NAM'); cam_d.lens = 50
cam_d.dof.use_dof = False; cam_d.sensor_width = 36
Cam = link(bpy.data.objects.new('Cam_NAM', cam_d)); sc.camera = Cam
Look = empty('LookAt')
tc = Cam.constraints.new('TRACK_TO'); tc.target = Look; tc.track_axis = 'TRACK_NEGATIVE_Z'; tc.up_axis = 'UP_Y'
focus = empty('FocusPt'); cam_d.dof.focus_object = Focus = focus; cam_d.dof.aperture_fstop = 4.0

keys = []
for f in range(1, 131, 4):
    xr = runner_x(f)
    keys.append((f, (xr + 0.8, -5.5 + 1.0 * f / 130, 1.25 + 0.1 * f / 130), (xr, 0, 1.05)))
keys += [
    (150, (XS + 0.0, -4.3, 1.3), (XS, 0, 1.2)),
    (200, (XS + 0.0, -3.1, 1.4), (XS - 0.03, -0.1, 1.35)),
    (240, (XS - 0.02, -2.0, 1.45), (XS - 0.06, -0.2, 1.42)),
    (275, (XS - 0.08, -1.5, 1.52), (XS - 0.14, -0.38, 1.5)),
    (300, (XS - 0.1, -1.3, 1.55), (XS - 0.13, -0.38, 1.55)),
    (330, (XS - 0.06, -1.25, 1.58), (XS - 0.07, -0.05, 1.55)),
    (360, (XS - 0.03, -1.45, 1.6), (XS - 0.05, 0.0, 1.57)),
]
for f, p, t in keys:
    Cam.location = p; Look.location = t; Focus.location = t
    key(Cam, 'location', f); key(Look, 'location', f); key(Focus, 'location', f)

# ---------- 라이트 / 월드 / 렌더 ----------
sun_d = bpy.data.lights.new('Sun', 'SUN'); sun_d.energy = 2.4; sun_d.color = (1.0, 0.92, 0.78); sun_d.angle = radians(3)
Sun = link(bpy.data.objects.new('Sun', sun_d)); Sun.rotation_euler = (radians(55), radians(0), radians(-30))
fill_d = bpy.data.lights.new('Fill', 'AREA'); fill_d.energy = 40; fill_d.size = 4
Fill = link(bpy.data.objects.new('Fill', fill_d)); Fill.location = (XS - 1, -5, 3); Fill.rotation_euler = (radians(70), 0, radians(-10))
Fill.parent = None

w = bpy.data.worlds.get('NAM_World') or bpy.data.worlds.new('NAM_World')
w.use_nodes = True
bg = next((n for n in w.node_tree.nodes if n.type == 'BACKGROUND'), None)
if bg is None:
    bg = w.node_tree.nodes.new('ShaderNodeBackground')
    wo = next((n for n in w.node_tree.nodes if n.type == 'OUTPUT_WORLD'), None) or w.node_tree.nodes.new('ShaderNodeOutputWorld')
    w.node_tree.links.new(bg.outputs['Background'], wo.inputs['Surface'])
bg.inputs['Color'].default_value = (0.5, 0.7, 1.0, 1); bg.inputs['Strength'].default_value = 0.9
sc.world = w

r = sc.render
for eng in ('BLENDER_EEVEE', 'BLENDER_EEVEE_NEXT'):
    try:
        r.engine = eng; break
    except TypeError:
        pass
r.resolution_x, r.resolution_y, r.resolution_percentage = 1280, 720, 100
r.image_settings.file_format = 'PNG'
r.filepath = D + 'frames/f_'
sc.view_settings.view_transform = 'Standard'

bpy.ops.wm.save_as_mainfile(filepath=D + 'nam_scene.blend', copy=True)
print('DONE XS=', XS, 'blender=', bpy.app.binary_path, 'engine=', r.engine)
