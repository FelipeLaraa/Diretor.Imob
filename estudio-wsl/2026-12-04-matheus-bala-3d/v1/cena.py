"""Bala dentro de tubo curvo - recriacao 3D em Blender (bpy). Teste de capacidade.
Uso: blender -b --python cena.py -- build            (so constroi e salva .blend)
     blender -b --python cena.py -- still T [T..]    (renders de teste nos tempos T em s)
     blender -b --python cena.py -- render A B       (frames A..B inclusive, 0-based)
Env: Q=draft|final  ENG=CYCLES|EEVEE|WB
"""
import bpy, bmesh, sys, math, os, random
from mathutils import Vector, Matrix, Euler, Quaternion

J = '/home/felipe/Downloads/editonny/2026-12-04-matheus-bala-3d'
FPS = 30
DUR = 20.3
NF = int(round(DUR * FPS))  # 609
random.seed(4)

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else ['build']
MODE = argv[0]

# ------------------------------------------------------------------ helpers
def smooth(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def lerp(a, b, t): return a + (b - a) * t
def lerpv(a, b, t): return Vector(a).lerp(Vector(b), t)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.fps = FPS
sc.frame_start = 0; sc.frame_end = NF - 1

def mat(name, color, metal=0.0, rough=0.5, **kw):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*color, 1)
    b.inputs['Metallic'].default_value = metal
    b.inputs['Roughness'].default_value = rough
    for k, v in kw.items():
        if k in b.inputs: b.inputs[k].default_value = v
    return m

def add_obj(name, bm_or_mesh, material=None, smooth_shade=True, parent=None):
    if isinstance(bm_or_mesh, bmesh.types.BMesh):
        me = bpy.data.meshes.new(name); bm_or_mesh.to_mesh(me); bm_or_mesh.free()
    else: me = bm_or_mesh
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o)
    if material: o.data.materials.append(material)
    if smooth_shade:
        for p in o.data.polygons: p.use_smooth = True
    if parent: o.parent = parent
    return o

def bevel(o, w=0.002, seg=3, sub=0):
    m = o.modifiers.new('bev', 'BEVEL'); m.width = w; m.segments = seg; m.limit_method = 'ANGLE'
    if sub:
        s = o.modifiers.new('sub', 'SUBSURF'); s.levels = sub; s.render_levels = sub

def box(name, size, loc, material, parent=None, bw=0.002, sub=0, rot=(0, 0, 0)):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=size, verts=bm.verts)
    o = add_obj(name, bm, material, True, parent); o.location = loc; o.rotation_euler = rot
    bevel(o, bw, 3, sub); return o

def cyl(name, r, h, loc, material, parent=None, rot=(0, 0, 0), seg=32, bw=0.0008):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r, depth=h)
    o = add_obj(name, bm, material, True, parent); o.location = loc; o.rotation_euler = rot
    if bw: bevel(o, bw, 2)
    return o

def sph(name, r, loc, material, parent=None, scale=(1, 1, 1), sub=2):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=16, radius=r)
    o = add_obj(name, bm, material, True, parent); o.location = loc; o.scale = scale; return o

# ------------------------------------------------------------------ materials
def grid_material(name, axes, scale=0.5, width=0.014, fade=9.0, base=(0.02, 0.16, 0.85), line=(0.55, 0.8, 1.0), line_e=1.5, base_e=0.9):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    tc = nt.nodes.new('ShaderNodeTexCoord')
    sep = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sep.inputs[0])
    def line_mask(ax):
        d = nt.nodes.new('ShaderNodeMath'); d.operation = 'DIVIDE'; d.inputs[1].default_value = scale
        nt.links.new(sep.outputs[ax], d.inputs[0])
        f = nt.nodes.new('ShaderNodeMath'); f.operation = 'FRACT'; nt.links.new(d.outputs[0], f.inputs[0])
        inv = nt.nodes.new('ShaderNodeMath'); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1.0; nt.links.new(f.outputs[0], inv.inputs[1])
        mn = nt.nodes.new('ShaderNodeMath'); mn.operation = 'MINIMUM'; nt.links.new(f.outputs[0], mn.inputs[0]); nt.links.new(inv.outputs[0], mn.inputs[1])
        mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value = 0.0; mr.inputs[2].default_value = width / scale
        mr.inputs[3].default_value = 1.0; mr.inputs[4].default_value = 0.0; nt.links.new(mn.outputs[0], mr.inputs[0])
        return mr.outputs[0]
    ms = [line_mask(a) for a in axes]
    mx = nt.nodes.new('ShaderNodeMath'); mx.operation = 'MAXIMUM'
    nt.links.new(ms[0], mx.inputs[0]); nt.links.new(ms[1], mx.inputs[1])
    # fade com a distancia
    ln = nt.nodes.new('ShaderNodeVectorMath'); ln.operation = 'LENGTH'; nt.links.new(tc.outputs['Object'], ln.inputs[0])
    fd = nt.nodes.new('ShaderNodeMapRange'); fd.inputs[1].default_value = 3.0; fd.inputs[2].default_value = fade
    fd.inputs[3].default_value = 1.0; fd.inputs[4].default_value = 0.0; nt.links.new(ln.outputs['Value'], fd.inputs[0])
    mul = nt.nodes.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'
    nt.links.new(mx.outputs[0], mul.inputs[0]); nt.links.new(fd.outputs[0], mul.inputs[1])
    cr = nt.nodes.new('ShaderNodeMix'); cr.data_type = 'RGBA'
    cr.inputs[6].default_value = (*base, 1); cr.inputs[7].default_value = (*line, 1)
    nt.links.new(mul.outputs[0], cr.inputs[0])
    st = nt.nodes.new('ShaderNodeMath'); st.operation = 'MULTIPLY_ADD'
    st.inputs[1].default_value = line_e - base_e; st.inputs[2].default_value = base_e; nt.links.new(mul.outputs[0], st.inputs[0])
    em = nt.nodes.new('ShaderNodeEmission'); nt.links.new(cr.outputs[2], em.inputs[0]); nt.links.new(st.outputs[0], em.inputs[1])
    nt.links.new(em.outputs[0], out.inputs[0])
    return m

M_STEEL = mat('steel', (0.40, 0.42, 0.46), 1.0, 0.24)
# aço escovado: ruido esticado como bump ao longo da superficie
def brushed(m):
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (1.0, 1.0, 1.0)
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 380; nz.inputs['Detail'].default_value = 6
    nt.links.new(tc.outputs['Object'], mp.inputs[0]); nt.links.new(mp.outputs[0], nz.inputs[0])
    mp.inputs['Scale'].default_value = (60.0, 1.0, 1.0)  # estica: riscos longos
    bm = nt.nodes.new('ShaderNodeBump'); bm.inputs['Strength'].default_value = 0.08; bm.inputs['Distance'].default_value = 0.002
    nt.links.new(nz.outputs[0], bm.inputs['Height']); nt.links.new(bm.outputs[0], b.inputs['Normal'])
    rr = nt.nodes.new('ShaderNodeMath'); rr.operation = 'MULTIPLY_ADD'; rr.inputs[1].default_value = 0.18; rr.inputs[2].default_value = 0.22
    nt.links.new(nz.outputs[0], rr.inputs[0]); nt.links.new(rr.outputs[0], b.inputs['Roughness'])
brushed(M_STEEL)
M_INNER = mat('steel_in', (0.05, 0.055, 0.065), 0.85, 0.42)
M_BRASS = mat('brass', (0.9, 0.38, 0.08), 0.85, 0.30)
M_BRASS2 = mat('brass_tip', (0.95, 0.55, 0.20), 1.0, 0.14)
M_GUN = mat('gun', (0.03, 0.03, 0.035), 0.9, 0.38)
M_GUNM = mat('gun_metal', (0.12, 0.12, 0.13), 1.0, 0.3)
M_SKIN = mat('skin', (0.78, 0.52, 0.40), 0.0, 0.55, **{'Subsurface Weight': 0.15})
M_SLEEVE = mat('sleeve', (0.42, 0.44, 0.50), 0.0, 0.8)
M_BODY = mat('mannequin', (0.62, 0.62, 0.64), 0.0, 0.55)
M_JOINT = mat('joint', (0.08, 0.08, 0.09), 0.3, 0.5)
# mannequin vestido: jeans (baixo), suéter cinza listrado (tronco), pele (cabeca e maos) via coords geradas do rest-pose (T-pose)
def dress(m):
    nt = m.node_tree; b = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Generated'], sp.inputs[0])
    def stepn(src, edge, inv=False):
        n = nt.nodes.new('ShaderNodeMath'); n.operation = 'GREATER_THAN' if not inv else 'LESS_THAN'
        nt.links.new(src, n.inputs[0]); n.inputs[1].default_value = edge; return n.outputs[0]
    z = sp.outputs['Z']; x = sp.outputs['X']
    ax = nt.nodes.new('ShaderNodeMath'); ax.operation = 'SUBTRACT'; nt.links.new(x, ax.inputs[0]); ax.inputs[1].default_value = 0.5
    ab = nt.nodes.new('ShaderNodeMath'); ab.operation = 'ABSOLUTE'; nt.links.new(ax.outputs[0], ab.inputs[0])
    head = stepn(z, 0.885); hands = stepn(ab.outputs[0], 0.335)
    torso = stepn(z, 0.50)
    stripe = nt.nodes.new('ShaderNodeMath'); stripe.operation = 'PINGPONG'
    zz = nt.nodes.new('ShaderNodeMath'); zz.operation = 'MULTIPLY'; nt.links.new(z, zz.inputs[0]); zz.inputs[1].default_value = 14
    nt.links.new(zz.outputs[0], stripe.inputs[0]); stripe.inputs[1].default_value = 1.0
    sc_ = nt.nodes.new('ShaderNodeMix'); sc_.data_type = 'RGBA'
    sc_.inputs[6].default_value = (0.38, 0.37, 0.36, 1); sc_.inputs[7].default_value = (0.62, 0.60, 0.56, 1)
    sg = stepn(stripe.outputs[0], 0.5); nt.links.new(sg, sc_.inputs[0])
    jeans = (0.05, 0.08, 0.17, 1); skin = (0.74, 0.50, 0.38, 1)
    m1 = nt.nodes.new('ShaderNodeMix'); m1.data_type = 'RGBA'; m1.inputs[6].default_value = jeans; nt.links.new(sc_.outputs[2], m1.inputs[7]); nt.links.new(torso, m1.inputs[0])
    m2 = nt.nodes.new('ShaderNodeMix'); m2.data_type = 'RGBA'; nt.links.new(m1.outputs[2], m2.inputs[6]); m2.inputs[7].default_value = skin; nt.links.new(hands, m2.inputs[0])
    m3 = nt.nodes.new('ShaderNodeMix'); m3.data_type = 'RGBA'; nt.links.new(m2.outputs[2], m3.inputs[6]); m3.inputs[7].default_value = skin; nt.links.new(head, m3.inputs[0])
    nt.links.new(m3.outputs[2], b.inputs['Base Color']); b.inputs['Roughness'].default_value = 0.65
dress(M_BODY)
M_FLASH = bpy.data.materials.new('flash'); M_FLASH.use_nodes = True
_n = M_FLASH.node_tree; _n.nodes.clear(); _o = _n.nodes.new('ShaderNodeOutputMaterial'); _e = _n.nodes.new('ShaderNodeEmission')
_e.inputs[0].default_value = (1.0, 0.8, 0.45, 1); _e.inputs[1].default_value = 60.0; _n.links.new(_e.outputs[0], _o.inputs[0])
M_SPARK = bpy.data.materials.new('spark'); M_SPARK.use_nodes = True
_n = M_SPARK.node_tree; _n.nodes.clear(); _o = _n.nodes.new('ShaderNodeOutputMaterial'); _e = _n.nodes.new('ShaderNodeEmission')
_e.inputs[0].default_value = (1.0, 0.65, 0.25, 1); _e.inputs[1].default_value = 40.0; _n.links.new(_e.outputs[0], _o.inputs[0])
M_BLOOD = mat('red', (0.55, 0.02, 0.02), 0.0, 0.3)

# ------------------------------------------------------------------ mundo e chao
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
wn = w.node_tree
wn.nodes['Background'].inputs[0].default_value = (0.03, 0.17, 0.80, 1); wn.nodes['Background'].inputs[1].default_value = 1.1
# gradiente vertical suave no ceu
# gradiente na TELA (Window Y): topo azul claro, base escuro. Raios nao-camera veem versao mais escura (metal nao estoura)
tcw = wn.nodes.new('ShaderNodeTexCoord'); sw = wn.nodes.new('ShaderNodeSeparateXYZ'); wn.links.new(tcw.outputs['Window'], sw.inputs[0])
cr = wn.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].color = (0.01, 0.05, 0.42, 1); cr.color_ramp.elements[1].color = (0.06, 0.30, 1.0, 1)
cr.color_ramp.elements[0].position = 0.0; cr.color_ramp.elements[1].position = 1.0
wn.links.new(sw.outputs['Y'], cr.inputs[0])
lp = wn.nodes.new('ShaderNodeLightPath')
bg_cam = wn.nodes.new('ShaderNodeBackground'); bg_oth = wn.nodes.new('ShaderNodeBackground')
wn.links.new(cr.outputs[0], bg_cam.inputs[0]); bg_cam.inputs[1].default_value = 1.2
bg_oth.inputs[0].default_value = (0.03, 0.12, 0.55, 1); bg_oth.inputs[1].default_value = 0.55
mxs = wn.nodes.new('ShaderNodeMixShader'); wn.links.new(lp.outputs['Is Camera Ray'], mxs.inputs[0])
wn.links.new(bg_oth.outputs[0], mxs.inputs[1]); wn.links.new(bg_cam.outputs[0], mxs.inputs[2])
wn.links.new(mxs.outputs[0], wn.nodes['World Output'].inputs[0])

floor = add_obj('floor', bpy.data.meshes.new('floorm'), grid_material('grid_floor', ('X', 'Y')), False)
bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=40); bm.to_mesh(floor.data); bm.free()
floor2 = floor.copy(); floor2.data = floor.data; sc.collection.objects.link(floor2); floor2.location = (40, 0, 0)

# ------------------------------------------------------------------ geometria do anel
Zr = 1.68
R = 0.85
C = Vector((0.0, 0.85, Zr))
A0 = math.radians(300.0)     # inicio (boca da pistola)
A1 = math.radians(255.0 + 360.0)  # fim (boca do tubo que aponta p/ o atirador)
RO, RI = 0.024, 0.0195
BR = 0.0072                  # raio da bala (escala exagerada p/ leitura)

def ring_pos(a, off=Vector((0, 0, 0))):
    return Vector((C.x + R * math.cos(a), C.y + R * math.sin(a), C.z)) + off
def ring_tan(a): return Vector((-math.sin(a), math.cos(a), 0.0))
def ring_nrm(a): return Vector((math.cos(a), math.sin(a), 0.0))

def tube_mesh(name, a0, a1, off, cut=None, n_path=420, n_circ=48):
    """Tubo oco (casca externa + interna + aro). cut=(phi0,phi1) mantem so esse setor da secao."""
    bm = bmesh.new()
    full = cut is None
    phis = [(2 * math.pi * k / n_circ) for k in range(n_circ)] if full else \
           [cut[0] + (cut[1] - cut[0]) * k / (n_circ // 2) for k in range(n_circ // 2 + 1)]
    ncs = len(phis)
    def ring_of(a, rad):
        p = ring_pos(a, off); N = ring_nrm(a); B = Vector((0, 0, 1))
        return [p + rad * (N * math.cos(f) + B * math.sin(f)) for f in phis]
    out_rows, in_rows = [], []
    for i in range(n_path + 1):
        a = a0 + (a1 - a0) * i / n_path
        out_rows.append([bm.verts.new(v) for v in ring_of(a, RO)])
        in_rows.append([bm.verts.new(v) for v in ring_of(a, RI)])
    def quad(r0, r1, j, flip=False, mi=0):
        j2 = (j + 1) % ncs if full else j + 1
        if not full and j2 >= ncs: return
        vs = [r0[j], r0[j2], r1[j2], r1[j]]
        if flip: vs.reverse()
        try: bm.faces.new(vs).material_index = mi
        except ValueError: pass
    for i in range(n_path):
        for j in range(ncs if full else ncs - 1):
            quad(out_rows[i], out_rows[i + 1], j, False)
            quad(in_rows[i], in_rows[i + 1], j, True, 1)
    # aros nas pontas
    for rows_i in (0, n_path):
        for j in range(ncs if full else ncs - 1):
            j2 = (j + 1) % ncs if full else j + 1
            vs = [out_rows[rows_i][j], out_rows[rows_i][j2], in_rows[rows_i][j2], in_rows[rows_i][j]]
            if rows_i == 0: vs.reverse()
            try: bm.faces.new(vs)
            except ValueError: pass
    if not full:  # bordas do corte
        for j in (0, ncs - 1):
            for i in range(n_path):
                vs = [out_rows[i][j], out_rows[i + 1][j], in_rows[i + 1][j], in_rows[i][j]]
                if j == 0: vs.reverse()
                try: bm.faces.new(vs)
                except ValueError: pass
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o)
    for p in o.data.polygons: p.use_smooth = True
    return o

TUBE_START = A0 + math.radians(11.0)
tube = tube_mesh('tube', TUBE_START, A1, Vector((0, 0, 0)))
tube.data.materials.append(M_STEEL); tube.data.materials.append(M_INNER)
bevel_ok = True
# esqueleto de coordenadas p/ o noise esticado: objeto no origem OK

# tubo em corte (final): metade inferior, aberta pra cima; fica deslocado em x
OFF2 = Vector((40.0, 0, 0))
tubecut = tube_mesh('tubecut', math.radians(120.0), math.radians(300.0), OFF2, cut=(math.pi, 2 * math.pi), n_path=360, n_circ=48)
tubecut.data.materials.append(M_STEEL); tubecut.data.materials.append(M_INNER)
# interior fosco mais escuro (material 2 p/ faces internas nao e trivial) -> mantem steel, escurece via luz

# colar/boca: aro mais grosso na boca final
def collar(a, off, name):
    p = ring_pos(a, off); T = ring_tan(a)
    o = cyl(name, RO * 1.12, 0.03, p - T * 0.0, M_STEEL, rot=(0, 0, 0), seg=48, bw=0.0015)
    # alinhar eixo Z do cilindro com T
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(T)
    return o

# ------------------------------------------------------------------ bala
def bullet_obj(name):
    bm = bmesh.new()
    L = 0.024; prof = []
    # perfil ogiva (x ao longo do eixo; y raio)
    n = 14
    for i in range(n + 1):
        t = i / n
        x = -L * 0.5 + L * t
        if t < 0.55: r = BR
        else:
            u = (t - 0.55) / 0.45; r = BR * math.sqrt(max(0.0, 1 - u ** 1.7)) * 0.98 + 0.0001
        prof.append((x, r))
    ns = 32; rows = []
    for (x, r) in prof:
        rows.append([bm.verts.new((x, r * math.cos(2 * math.pi * k / ns), r * math.sin(2 * math.pi * k / ns))) for k in range(ns)])
    for i in range(len(rows) - 1):
        for k in range(ns):
            bm.faces.new([rows[i][k], rows[i][(k + 1) % ns], rows[i + 1][(k + 1) % ns], rows[i + 1][k]])
    bm.faces.new(rows[0][::-1])
    bm.faces.new(rows[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    o = add_obj(name, bm, M_BRASS, True)
    o.rotation_mode = 'QUATERNION'
    return o
bullet = bullet_obj('bullet')
bullet2 = bullet_obj('bullet_cut')   # bala do tubo em corte

# ------------------------------------------------------------------ pistola (1911) e mao
pist = bpy.data.objects.new('pistol', None); sc.collection.objects.link(pist); pist.empty_display_size = 0.05
# local: +X = boca do cano; origem = boca; corpo vai pra -X; +Z = topo
slide = box('slide', (0.205, 0.030, 0.036), (-0.1175, 0, 0.0), M_GUN, pist, bw=0.0045, sub=1)
slide.location.z = 0.012
box('slide_front', (0.010, 0.026, 0.030), (-0.003, 0, 0.011), M_GUNM, pist, bw=0.003)
box('frame', (0.150, 0.026, 0.020), (-0.105, 0, -0.016), M_GUNM, pist, bw=0.004, sub=1)
grip = box('grip', (0.045, 0.030, 0.105), (-0.185, 0, -0.065), M_GUN, pist, bw=0.006, sub=1, rot=(0, math.radians(-14), 0))
box('grip_plate', (0.038, 0.034, 0.085), (-0.186, 0, -0.063), M_GUNM, pist, bw=0.004, rot=(0, math.radians(-14), 0))
box('backstrap', (0.012, 0.028, 0.040), (-0.205, 0, -0.012), M_GUN, pist, bw=0.004)
box('hammer', (0.013, 0.006, 0.020), (-0.212, 0, 0.034), M_GUNM, pist, bw=0.002, rot=(0, math.radians(20), 0))
box('sight_f', (0.008, 0.004, 0.007), (-0.018, 0, 0.034), M_GUNM, pist, bw=0.0012)
box('sight_r', (0.010, 0.012, 0.007), (-0.185, 0, 0.034), M_GUNM, pist, bw=0.0012)
box('ejection', (0.050, 0.0305, 0.012), (-0.10, 0, 0.022), M_GUNM, pist, bw=0.0015)
# cano saindo da boca (encaixa no tubo)
cyl('barrel', 0.0105, 0.030, (0.012, 0, 0.011), M_GUNM, pist, rot=(0, math.pi / 2, 0), seg=32, bw=0.001)
cyl('bushing', 0.0135, 0.018, (-0.004, 0, 0.011), M_GUNM, pist, rot=(0, math.pi / 2, 0), seg=32, bw=0.001)
# guarda-mato
bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=24, radius1=1, radius2=1, depth=1)
tg = add_obj('trigger_guard', bm, M_GUN, True, pist); tg.scale = (0.030, 0.011, 0.026); tg.location = (-0.140, 0, -0.040)
tg.rotation_euler = (math.pi / 2, 0, 0); bevel(tg, 0.002, 2)
box('trigger', (0.006, 0.006, 0.020), (-0.150, 0, -0.032), M_GUNM, pist, bw=0.001, rot=(0, math.radians(-15), 0))
# mao: palma + dedos + polegar + antebraco
hand = bpy.data.objects.new('hand', None); sc.collection.objects.link(hand); hand.parent = pist; hand.empty_display_size = 0.05
palm = sph('palm', 0.040, (-0.187, 0, -0.058), M_SKIN, hand, scale=(0.75, 1.05, 1.5))
palm.rotation_euler = (0, math.radians(-14), 0)
for i in range(4):
    zc = -0.025 - i * 0.026
    f1 = sph(f'finger{i}', 0.0135, (-0.168 + 0.003 * i, 0.016 + 0.0, zc - 0.0), M_SKIN, hand, scale=(1.5, 1.0, 1.0))
    f1.location = (-0.170 + 0.0024 * i, 0.0, zc - 0.004)
    f1.scale = (1.3, 2.1, 0.95)
    f1.location.y = 0.0
thumb = sph('thumb', 0.012, (-0.205, 0.0, -0.018), M_SKIN, hand, scale=(2.0, 0.9, 1.0))
thumb.location = (-0.15, -0.020, -0.012); thumb.scale = (2.4, 0.95, 0.95)
idx = sph('index', 0.0115, (-0.145, 0.0, -0.034), M_SKIN, hand, scale=(2.0, 1.0, 0.95))
idx.location = (-0.141, 0.017, -0.022); idx.scale = (1.2, 2.0, 0.9)
fore = cyl('forearm', 0.034, 0.34, (-0.285, 0.0, -0.205), M_SKIN, hand, rot=(0, math.radians(-38), 0), seg=32, bw=0.0)
fore.rotation_euler = (0, math.radians(32), 0)
fore.location = (-0.285, 0.0, -0.26)
cuff = cyl('cuff', 0.039, 0.09, (-0.245, 0, -0.215), M_SLEEVE, hand, rot=(0, math.radians(32), 0), seg=32, bw=0.002)
sleeve = cyl('sleeve', 0.052, 0.5, (-0.40, 0, -0.39), M_SLEEVE, hand, rot=(0, math.radians(32), 0), seg=32, bw=0.003)
# subsurf nos organicos
for o in (palm, thumb, idx, fore) + tuple(c for c in hand.children if c.name.startswith('finger')):
    s = o.modifiers.new('sub', 'SUBSURF'); s.levels = 1; s.render_levels = 2

# posiciona o conjunto pistola na boca do anel
def place_gun(empty, a=A0, off=Vector((0, 0, 0))):
    p = ring_pos(a, off); T = ring_tan(a)
    empty.location = p - T * 0.004
    empty.rotation_euler = (0, 0, math.atan2(T.y, T.x))
place_gun(pist)

# segunda pistola (na mao do homem caido), copia linkada dos filhos de pist
def clone_hierarchy(src, dst_parent=None, name='c'):
    n = bpy.data.objects.new(name, None); sc.collection.objects.link(n); n.empty_display_size = 0.05
    n.parent = dst_parent
    for ch in src.children:
        if ch.name == 'hand' or ch.name.startswith('hand'): continue
        if ch.type == 'EMPTY':
            c = clone_hierarchy(ch, n, name + '_h'); c.location = ch.location; c.rotation_euler = ch.rotation_euler
        else:
            c = ch.copy(); c.data = ch.data; c.animation_data_clear(); sc.collection.objects.link(c); c.parent = n
            c.matrix_parent_inverse = ch.matrix_parent_inverse.copy()
            c.location = ch.location; c.rotation_euler = ch.rotation_euler; c.scale = ch.scale
    return n

# ------------------------------------------------------------------ homem (Xbot)
bpy.ops.import_scene.gltf(filepath=f'{J}/vendor/models/Xbot.glb')
arm = bpy.data.objects['Armature']
for nm in ('Icosphere',):
    if nm in bpy.data.objects: bpy.data.objects.remove(bpy.data.objects[nm], do_unlink=True)
for o in arm.children:
    if o.type == 'MESH':
        o.data.materials.clear()
        o.data.materials.append(M_BODY if o.name == 'Beta_Surface' else M_JOINT)
        for p in o.data.polygons: p.use_smooth = True
arm.animation_data.action = bpy.data.actions['idle']; sc.frame_set(1)
bpy.context.view_layer.update()

def pb(n): return arm.pose.bones['mixamorig:' + n]
def wp(b): return arm.matrix_world @ b.head

def aim(bone, child, target):
    """gira bone (em torno da sua cabeca) p/ child.head ir na direcao de target (espaco mundo, arm so escala)."""
    cur = (wp(child) - wp(bone)).normalized(); dst = (target - wp(bone)).normalized()
    q = cur.rotation_difference(dst)
    m = bone.matrix.copy(); loc = m.translation.copy()
    m3 = q.to_matrix() @ m.to_3x3()
    bone.matrix = Matrix.Translation(loc) @ m3.to_4x4()
    bpy.context.view_layer.update()

def reach(hand_target, pole=Vector((0, 0.3, -1))):
    """IK analitico 2 ossos braco direito (armature ainda no frame nativo: homem olhando -y)."""
    a_, f_, h_ = pb('RightArm'), pb('RightForeArm'), pb('RightHand')
    s = wp(a_); L1 = (wp(f_) - s).length; L2 = (wp(h_) - wp(f_)).length
    d = hand_target - s; dist = min(d.length, (L1 + L2) * 0.999); dn = d.normalized()
    x = (L1 ** 2 - L2 ** 2 + dist ** 2) / (2 * dist); hgt = math.sqrt(max(0, L1 ** 2 - x ** 2))
    pv = (pole - pole.dot(dn) * dn).normalized()
    elbow = s + dn * x + pv * hgt
    aim(a_, f_, elbow); aim(f_, h_, s + dn * dist)

# post: homem em pe, braco direito levantando a pistola ao lado do rosto (frame nativo: ele olha -y; gira 180 depois)
# alvo da mao em coords finais (homem olha +y) -> nativo = (-x,-y)
GUN_GRIP = pist.location + Vector((0, 0, 0))
hand_final = ring_pos(A0) - ring_tan(A0) * 0.19 + Vector((0, 0, -0.06))
reach(Vector((-hand_final.x, -hand_final.y, hand_final.z)), pole=Vector((0.2, 0.0, -1.0)))
# fixa a pose e solta a animacao
arm.animation_data.action = None
arm.rotation_mode = "XYZ"; arm.rotation_euler = (0, 0, math.pi)
arm.location = (0, 0, 0)
# posicao: cabeca (bone Head ~ z 1.59 + centro) perto de (0,0)
bpy.context.view_layer.update()

# ------------------------------------------------------------------ luzes
def light(kind, name, loc, energy, size=1.0, color=(1, 1, 1), target=None):
    ld = bpy.data.lights.new(name, kind); ld.energy = energy; ld.color = color
    if kind == 'AREA': ld.size = size
    o = bpy.data.objects.new(name, ld); sc.collection.objects.link(o); o.location = loc
    if target:
        t = o.constraints.new('TRACK_TO'); t.target = target; t.track_axis = 'TRACK_NEGATIVE_Z'; t.up_axis = 'UP_Y'
    return o
tgt0 = bpy.data.objects.new('lt', None); sc.collection.objects.link(tgt0); tgt0.location = (0, 0.3, 1.6)
key = light('AREA', 'key', (1.8, -1.6, 3.2), 190, 2.2, (1.0, 0.95, 0.9), tgt0)
fill = light('AREA', 'fill', (-2.5, -0.5, 1.6), 60, 2.5, (0.7, 0.8, 1.0), tgt0)
rim = light('AREA', 'rim', (-0.5, 2.8, 2.6), 120, 1.5, (0.8, 0.9, 1.0), tgt0)
# luzes do conjunto em corte
tgt2 = bpy.data.objects.new('lt2', None); sc.collection.objects.link(tgt2); tgt2.location = (40, 0.8, 1.6)
key2 = light('AREA', 'key2', (41.2, -0.4, 3.4), 90, 1.4, (1.0, 0.95, 0.9), tgt2)
fill2 = light('AREA', 'fill2', (38.5, 1.8, 2.4), 45, 1.8, (0.6, 0.75, 1.0), tgt2)
# clarao do tiro
flash_o = sph('flash', 0.010, (0, 0, 0), M_FLASH, None, scale=(1.6, 1, 1))
flash_l = light('POINT', 'flash_l', (0, 0, 0), 0, 0.1, (1.0, 0.7, 0.4))
flash_o.hide_render = True
flash_sp = []
for i in range(5):
    s_ = sph(f'fsp{i}', 0.012, (0, 0, 0), M_FLASH, flash_o, scale=(7.0, 0.2, 0.2))
    s_.rotation_euler = (math.radians(i * 36), 0, math.radians(random.uniform(-35, 35))); flash_sp.append(s_)

# ------------------------------------------------------------------ camera
cam_d = bpy.data.cameras.new('cam'); cam = bpy.data.objects.new('cam', cam_d); sc.collection.objects.link(cam); sc.camera = cam
tgt = bpy.data.objects.new('cam_tgt', None); sc.collection.objects.link(tgt)
cam_d.sensor_width = 36; cam_d.sensor_fit = 'HORIZONTAL'
cam_d.dof.use_dof = True; cam_d.dof.focus_object = tgt

# ------------------------------------------------------------------ roteiro de planos (tempo em s)
MOUTH = ring_pos(A1)
HEAD = Vector((0.0, 0.0, 1.68))
GM = ring_pos(A0)
OFF = OFF2
# plano: (t0, t1, cam0, tgt0, cam1, tgt1, lens, fstop)
SHOTS = []
def V(x, y, z): return Vector((x, y, z))
exec(open(f'{J}/shots.py').read())

def shot_at(t):
    for s in SHOTS:
        if s[0] <= t < s[1] or (s is SHOTS[-1] and t >= s[0]): return s
    return SHOTS[-1]

def cutstate(t):
    d = t - 14.0
    stop_t = 5.4
    trav = 0.34 * (1 - (1 - min(d, stop_t) / stop_t) ** 2.4)
    a2 = math.radians(140.0) + trav
    zoff = -(RI - BR) * 0.55
    lat = math.sqrt(max(0.0, (RI - BR) ** 2 - zoff ** 2)) - 0.0003
    w_ = smooth(d / 1.4)
    N = ring_nrm(a2)
    p = ring_pos(a2, OFF) + N * (lat * w_)
    p.z = C.z + zoff
    T = ring_tan(a2)
    T2 = (T + N * (-0.18 * w_ * math.exp(-d / 2.0))).normalized()
    return p, T2, N, a2

# ------------------------------------------------------------------ animacao por frame
def kf(o, path, *_):
    o.keyframe_insert(path, frame=f)

def bullet_state(t):
    """posicao/direcao da bala no anel (parte 1) e no tubo em corte (parte 2)."""
    # parte 1: tiro em t=0 e t=4.0; entre eles a bala espreita na boca do tubo
    # esconde fora desses trechos (so interessa p/ planos 0-7.5 e 13-14)
    return None

def put_bullet_on_ring(a, lateral=0.0, off=Vector((0, 0, 0)), b=bullet):
    p = ring_pos(a, off) + ring_nrm(a) * lateral; T = ring_tan(a)
    b.location = p
    b.rotation_quaternion = Vector((1, 0, 0)).rotation_difference(T)

man_bones_hidden = False
for f in range(NF):
    t = f / FPS
    s = shot_at(t)
    t0, t1, c0, g0, c1, g1, lens, fs = s[:8]
    u = smooth((t - t0) / max(1e-6, (t1 - t0)))
    if len(s) > 8 and s[8] == 'lin': u = (t - t0) / (t1 - t0)
    cam.location = lerpv(c0, c1, u); tgt.location = lerpv(g0, g1, u)
    up_v = Vector((0, 0, 1))
    if t >= 14.0:
        d_ = t - 14.0
        pB, TB, nB, _a = cutstate(t)
        hh = lerp(0.205, 0.105, smooth(d_ / 5.6)) if d_ < 5.6 else 0.105
        lag = lerp(0.0, 0.0, 0)
        cam.location = pB + Vector((0, 0, hh)) + TB * (-0.012) + nB * 0.0
        tgt.location = pB + TB * (-0.004)
        cam.location.z = max(cam.location.z, pB.z + hh)
        up_v = -TB.copy()
    cam_d.lens = lens; cam_d.dof.aperture_fstop = fs
    fwd = (tgt.location - cam.location).normalized()
    zc = -fwd; xc = up_v.cross(zc).normalized(); yc = zc.cross(xc)
    cam.rotation_mode = 'QUATERNION'
    cam.rotation_quaternion = Matrix(((xc.x, yc.x, zc.x), (xc.y, yc.y, zc.y), (xc.z, yc.z, zc.z))).to_quaternion()
    kf(cam, 'location'); kf(cam, 'rotation_quaternion'); kf(tgt, 'location'); kf(cam_d, 'lens'); kf(cam_d.dof, 'aperture_fstop')

    # --- visibilidade por plano
    in_ring = not (12.0 <= t < 13.0)
    tube.hide_render = tube.hide_viewport = not in_ring
    tube.keyframe_insert('hide_render', frame=f)
    man_on = (7.4 <= t < 13.0)
    for o in [arm] + list(arm.children):
        o.hide_render = not man_on; o.keyframe_insert('hide_render', frame=f)
    pist_on = (t < 7.5) or (13.0 <= t < 14.0) or (7.4 <= t < 12.0 and False)
    # pistola do anel tambem aparece nos planos do homem (7.5-11.5)
    pist_on = (t < 11.55) or (13.0 <= t < 14.0)
    for o in [pist] + list(pist.children) + list(hand.children):
        o.hide_render = not pist_on; o.keyframe_insert('hide_render', frame=f)
    cut_on = (t >= 14.0)
    for o in (tubecut, bullet2, tgt2):
        if o.type != 'EMPTY': o.hide_render = not cut_on; o.keyframe_insert('hide_render', frame=f)
    bullet_on = (t < 7.5) or (13.0 <= t < 14.0)
    bullet.hide_render = not bullet_on; bullet.keyframe_insert('hide_render', frame=f)

    # mao entra pela esquerda ~4 s no plano 1 (desliza) - hand e filha da pistola; deslocamos a pistola inteira
    off_g = Vector((0, 0, 0))
    place_gun(pist)
    if t < 4.0 - 0.0 and t < 7.0:
        pass
    # recuo no disparo (coice) em t=0 e t=4.0 e 13.3
    recoil = 0.0
    for tf in (0.0, 4.0, 13.2):
        d = t - tf
        if 0 <= d < 0.25: recoil = max(recoil, 0.035 * math.exp(-d * 14) * (1 - math.exp(-d * 90)))
    T0 = ring_tan(A0)
    pist.location = ring_pos(A0) - T0 * (0.004 + recoil)
    pist.rotation_euler = (0, math.radians(-recoil * 120), math.atan2(T0.y, T0.x))
    kf(pist, 'location'); kf(pist, 'rotation_euler')
    pist.keyframe_insert('location', frame=f); pist.keyframe_insert('rotation_euler', frame=f)
    # mao: sobe/entra pela esquerda no plano 1 entre 3.4 e 4.0 (comeca fora do quadro; deslocamento local em y)
    sl = 1.0 - smooth((t - 3.3) / 0.7) if t < 4.0 else 0.0
    if t < 3.3: sl = 1.0
    hand.location = (-0.55 * sl, 0.0, -0.3 * sl)
    kf(hand, 'location')

    # --- clarao
    fl = 0.0
    for tf in (0.0, 4.0, 13.2):
        d = t - tf
        if 0 <= d < 0.14: fl = max(fl, 1.0 - d / 0.14)
    for o_ in [flash_o] + flash_sp:
        o_.hide_render = fl <= 0; o_.keyframe_insert('hide_render', frame=f)
    floor.hide_render = (t < 7.0); floor.keyframe_insert('hide_render', frame=f)
    floor2.hide_render = (t < 14.0); floor2.keyframe_insert('hide_render', frame=f)
    muz = ring_pos(A0) + T0 * 0.03
    flash_o.location = muz; flash_o.rotation_euler = (0, 0, math.atan2(T0.y, T0.x)); flash_o.scale = (0.8 + 1.0 * fl, 0.6 + fl * 0.8, 0.6 + fl * 0.8)
    flash_l.location = muz; flash_l.data.energy = 600 * fl; flash_l.data.keyframe_insert('energy', frame=f)
    kf(flash_o, 'location'); kf(flash_o, 'rotation_euler'); kf(flash_o, 'scale')
    kf(flash_l, 'location')

    # --- bala: sai da pistola, cruza o vao e fica espiando/entrando devagar na boca de entrada do tubo
    t_fire = 13.2 if t >= 7.5 else (4.0 if t >= 4.0 else 0.0)
    d = t - t_fire
    ang0 = A0 + math.radians(0.5); ang_in = TUBE_START
    if d < 0.14:
        ang = lerp(ang0, ang_in, smooth(d / 0.14)) if d > 0 else ang0
    else:
        ang = ang_in + math.radians(0.9) + math.radians(1.1) * min(1.0, (d - 0.14) / 3.5)
    put_bullet_on_ring(ang)
    kf(bullet, 'location'); kf(bullet, 'rotation_quaternion')

    # --- bala no tubo em corte (14-20.3): chega raspando na parede lateral externa, desacelera e PARA
    if t >= 14.0:
        pB, TB, nB, _a = cutstate(t)
        bullet2.location = pB
        bullet2.rotation_quaternion = Vector((1, 0, 0)).rotation_difference(TB)
        kf(bullet2, 'location'); kf(bullet2, 'rotation_quaternion')
        key2.location = pB + Vector((0.10, -0.12, 0.34)); fill2.location = pB + Vector((-0.28, 0.20, 0.22))
        kf(key2, 'location'); kf(fill2, 'location')

# --- queda do homem (11.5 -> 12.0 deitando; plano 12-13 deitado)
FALL0, FALL1 = 11.45, 11.95
for f in range(NF):
    t = f / FPS
    if t < FALL0:
        a_ = 0.0
    elif t < FALL1:
        a_ = smooth((t - FALL0) / (FALL1 - FALL0)) ** 1.3 * math.radians(90)
    else:
        a_ = math.radians(90)
    # gira em torno dos pes (origem em 0,0,0): face-up quando rotation_euler.x=+90 (nativo gira 180 em z)
    arm.rotation_euler = Euler((a_ * -1.0, 0, math.pi), 'XYZ')
    arm.location = (0, 0, 0 if a_ < 1.4 else 0.12) if False else (0, 0, 0.12 * smooth(max(0, a_ - 1.0) / 0.57))
    arm.keyframe_insert('rotation_euler', frame=f); arm.keyframe_insert('location', frame=f)


# --- pistola na mao do homem caido (copia), posicionada pelo pose final deitado
sc.frame_set(int(12.5 * FPS)); bpy.context.view_layer.update()
_hd = arm.matrix_world @ pb('RightHand').head
_fa = arm.matrix_world @ pb('RightForeArm').head
_dir = (_hd - _fa).normalized()
_dir = (_dir + Vector((0.0, 0.25, 0.0))).normalized()
gun2 = clone_hierarchy(pist, None, 'gun2')
_z = Vector((0, 0, 1)); _x = _dir; _y = _z.cross(_x).normalized(); _z2 = _x.cross(_y)
_R = Matrix(((_x.x, _y.x, _z2.x), (_x.y, _y.y, _z2.y), (_x.z, _y.z, _z2.z)))
gun2.rotation_mode = 'QUATERNION'; gun2.rotation_quaternion = _R.to_quaternion()
gun2.location = _hd - _R @ Vector((-0.187, 0, -0.058)) + _dir * 0.0
for f in range(NF):
    t = f / FPS
    on = (11.9 <= t < 13.0)
    for o in [gun2] + list(gun2.children):
        o.hide_render = not on; o.keyframe_insert('hide_render', frame=f)
# --- sangue (particulas vermelhas) ao atingir a nuca ~11.4-11.9
random.seed(11)
blood = []
for i in range(26):
    r = random.uniform(0.006, 0.016)
    o = sph(f'blood{i}', r, (0, 0, -9), M_BLOOD, None)
    d = Vector((random.uniform(-0.6, 0.9), random.uniform(0.4, 1.0), random.uniform(0.15, 0.9))).normalized() * random.uniform(0.6, 1.6)
    blood.append((o, d))
BT0 = 11.40
for f in range(NF):
    t = f / FPS
    for o, d in blood:
        tt = t - BT0
        if 0 <= tt < 0.7:
            p = HEAD + Vector((-0.12, -0.02, -0.04)) + d * tt + Vector((0, 0, -4.0 * tt * tt))
            o.location = p; o.hide_render = False
        else:
            o.hide_render = True; o.location = (0, 0, -9)
        o.keyframe_insert('location', frame=f); o.keyframe_insert('hide_render', frame=f)

# --- faiscas na parede ao raspar (14.2 - 17)
sparks = []
for i in range(40):
    o = sph(f'sp{i}', 0.0009, (OFF.x, 0, -9), M_SPARK, None)
    sparks.append((o, random.uniform(0.0, 1.0), Vector((random.uniform(-0.4, 0.4), random.uniform(-0.2, 0.2), random.uniform(0.2, 1.0))), random.uniform(0.15, 0.5)))
for f in range(NF):
    t = f / FPS
    for k, (o, ph, vd, life) in enumerate(sparks):
        d = t - 14.0
        per = 0.22 + 0.1 * life
        age = (d + ph * per) % per
        tb = d - age
        if 0.15 < tb < 4.6 and age < 0.2:
            pB, TB, nB, _a = cutstate(14.0 + tb)
            sp_ = max(0.0, 1 - tb / 5.4) ** 1.4
            p0 = pB + nB * BR * 0.9
            vel = (-TB * (0.35 * sp_ + 0.05) + nB * vd.x * 0.05 + Vector((0, 0, 1)) * vd.z * 0.12 + TB.cross(Vector((0, 0, 1))) * vd.y * 0.1)
            p = p0 + vel * age + Vector((0, 0, -0.9 * age * age))
            o.location = p; o.hide_render = False
            o.scale = (1.0 - age / 0.25,) * 3
        else:
            o.hide_render = True
        o.keyframe_insert('location', frame=f); o.keyframe_insert('hide_render', frame=f); o.keyframe_insert('scale', frame=f)


# --- interpolacao: camera/visibilidade em degrau (cortes secos); o resto linear (motion blur correto)
def set_interp(idblock, constant_paths=()):
    ad = idblock.animation_data
    if not ad or not ad.action: return
    for fc in ad.action.fcurves:
        const = fc.data_path.startswith('hide_render') or any(fc.data_path.startswith(p) for p in constant_paths)
        for kp in fc.keyframe_points: kp.interpolation = 'CONSTANT' if const else 'LINEAR'
for ob in bpy.data.objects:
    cam_like = ob in (cam, tgt)
    set_interp(ob, ('location', 'rotation_quaternion') if cam_like else ())
for cd_ in bpy.data.cameras: set_interp(cd_, ('lens', 'dof'))
for ld_ in bpy.data.lights: set_interp(ld_, ())
# ------------------------------------------------------------------ render settings
ENG = os.environ.get('ENG', 'CYCLES')
Q = os.environ.get('Q', 'draft')
if ENG == 'CYCLES':
    sc.render.engine = 'CYCLES'
    cy = sc.cycles
    cy.device = 'GPU'
    prefs = bpy.context.preferences.addons['cycles'].preferences
    prefs.compute_device_type = 'CUDA'
    prefs.get_devices()
    for d in prefs.devices: d.use = (d.type == 'CUDA')
    cy.samples = int(os.environ.get('SAMPLES', 48 if Q == 'draft' else 96))
    cy.use_adaptive_sampling = True; cy.adaptive_threshold = 0.02
    cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'
    cy.max_bounces = 6; cy.glossy_bounces = 4; cy.transmission_bounces = 2; cy.diffuse_bounces = 2
    cy.sample_clamp_indirect = 8.0
    cy.tile_size = 2048 if hasattr(cy, 'tile_size') else 0
elif ENG == 'EEVEE':
    sc.render.engine = 'BLENDER_EEVEE_NEXT'
    sc.eevee.taa_render_samples = 48
else:
    sc.render.engine = 'BLENDER_WORKBENCH'
sc.render.use_motion_blur = os.environ.get('MB', '1') == '1'
if hasattr(sc.render, 'motion_blur_shutter'): sc.render.motion_blur_shutter = 0.35
RX = int(os.environ.get('RX', 1080)); RY = int(os.environ.get('RY', 1920))
sc.render.resolution_x = RX; sc.render.resolution_y = RY; sc.render.resolution_percentage = 100
sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGB'
sc.view_settings.view_transform = 'AgX' if 'AgX' in [x.identifier for x in bpy.types.ColorManagedViewSettings.bl_rna.properties['view_transform'].enum_items] else 'Filmic'
sc.view_settings.look = 'None'

# ------------------------------------------------------------------ modos
if MODE == 'build':
    bpy.ops.wm.save_as_mainfile(filepath=f'{J}/bala3d.blend')
    print('BUILD OK')
elif MODE == 'still':
    for tt in argv[1:]:
        f = int(round(float(tt) * FPS)); sc.frame_set(f)
        sc.render.filepath = f'{J}/frames_test/t_{float(tt):06.2f}.png'
        bpy.ops.render.render(write_still=True)
        print('STILL', tt)
elif MODE == 'render':
    a, b = int(argv[1]), int(argv[2])
    import time
    for f in range(a, b + 1):
        out = f'{J}/frames/f_{f:04d}.png'
        if os.path.exists(out): continue
        sc.frame_set(f); sc.render.filepath = out
        t0_ = time.time(); bpy.ops.render.render(write_still=True)
        print('FRAME', f, round(time.time() - t0_, 1), flush=True)
if MODE == 'list':
    import time
    for f in [int(x) for x in argv[1:]]:
        out = f'{J}/frames/f_{f:04d}.png'
        sc.frame_set(f); sc.render.filepath = out
        t0_ = time.time(); bpy.ops.render.render(write_still=True)
        print('FRAME', f, round(time.time() - t0_, 1), flush=True)
