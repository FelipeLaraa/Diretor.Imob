"""Bala em tubo curvo - v2 (Blender bpy, Cycles). Parte A: base, materiais, builders.
Uso: blender -b --python cena2.py -- still P[,P..]  | render A B | build
Env: RX RY SAMPLES (padrao 810x1440, 48)
"""
import bpy, bmesh, sys, math, os, random, time
from mathutils import Vector, Matrix, Euler, Quaternion

J = '/home/felipe/Downloads/editonny/2026-12-04-matheus-bala-3d'
FPS = 30
DUR = 20.3
NF = int(round(DUR * FPS))  # 609
def V(*a):
    return Vector(a[0] if len(a) == 1 else a)
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else ['build']
MODE = argv[0]

def smooth(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def lerp(a, b, t): return a + (b - a) * t
def lerpv(a, b, t): return V(a).lerp(V(b), t)
def clamp01(x): return max(0.0, min(1.0, x))
def ease(x): return smooth(x)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.fps = FPS
sc.frame_start = 0; sc.frame_end = NF - 1

# ---------------------------------------------------------------- helpers de malha
def new_mat(name):
    m = bpy.data.materials.new(name); m.use_nodes = True
    return m

def principled(name, color, metal=0.0, rough=0.5, **kw):
    m = new_mat(name)
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*color, 1)
    b.inputs['Metallic'].default_value = metal
    b.inputs['Roughness'].default_value = rough
    for k, v in kw.items():
        if k in b.inputs:
            inp = b.inputs[k]
            if isinstance(v, tuple) and inp.type == 'RGBA': v = (*v, 1.0)
            inp.default_value = v
    return m

def emission_mat(name, color, strength):
    m = new_mat(name); nt = m.node_tree; nt.nodes.clear()
    o = nt.nodes.new('ShaderNodeOutputMaterial'); e = nt.nodes.new('ShaderNodeEmission')
    e.inputs[0].default_value = (*color, 1); e.inputs[1].default_value = strength
    nt.links.new(e.outputs[0], o.inputs[0]); return m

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

def bevel(o, w=0.0008, seg=3, sub=0):
    m = o.modifiers.new('bev', 'BEVEL'); m.width = w; m.segments = seg; m.limit_method = 'ANGLE'
    if sub:
        s = o.modifiers.new('sub', 'SUBSURF'); s.levels = sub; s.render_levels = sub

def box(name, size, loc, material, parent=None, bw=0.0008, sub=0, rot=(0, 0, 0)):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=size, verts=bm.verts)
    o = add_obj(name, bm, material, True, parent); o.location = loc; o.rotation_euler = rot
    if bw: bevel(o, bw, 3, sub)
    return o

def cyl_between(name, a, b, r0, r1, material, parent=None, seg=20, caps=True):
    a = V(a); b = V(b); d = b - a; L = d.length
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=caps, segments=seg, radius1=r0, radius2=r1, depth=L)
    o = add_obj(name, bm, material, True, parent)
    o.location = (a + b) / 2; o.rotation_mode = 'QUATERNION'
    o.rotation_quaternion = V((0, 0, 1)).rotation_difference(d.normalized())
    return o

def sph(name, r, loc, material, parent=None, scale=(1, 1, 1), seg=24):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=max(8, seg // 2), radius=r)
    o = add_obj(name, bm, material, True, parent); o.location = loc; o.scale = scale; return o

def capsule_chain(name, pts, rads, material, parent=None):
    objs = []
    for i in range(len(pts) - 1):
        objs.append(cyl_between(f'{name}_c{i}', pts[i], pts[i + 1], rads[i], rads[i + 1], material, parent, seg=16, caps=False))
    for i, p in enumerate(pts):
        objs.append(sph(f'{name}_j{i}', rads[i], p, material, parent, seg=16))
    return objs

# ---------------------------------------------------------------- materiais
def grid_material(name, scale=0.5, width=0.012, fade=40.0, base=(0.004, 0.03, 0.30), line=(0.30, 0.62, 1.0),
                  line_e=3.0, base_rough=0.06, ripple=0.0, use_xz=False, base_emit=0.0, haze=None):
    m = new_mat(name); nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    tc = nt.nodes.new('ShaderNodeTexCoord')
    sep = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sep.inputs[0])
    def lm(ax):
        d = nt.nodes.new('ShaderNodeMath'); d.operation = 'DIVIDE'; d.inputs[1].default_value = scale
        nt.links.new(sep.outputs[ax], d.inputs[0])
        f = nt.nodes.new('ShaderNodeMath'); f.operation = 'FRACT'; nt.links.new(d.outputs[0], f.inputs[0])
        inv = nt.nodes.new('ShaderNodeMath'); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1.0
        nt.links.new(f.outputs[0], inv.inputs[1])
        mn = nt.nodes.new('ShaderNodeMath'); mn.operation = 'MINIMUM'
        nt.links.new(f.outputs[0], mn.inputs[0]); nt.links.new(inv.outputs[0], mn.inputs[1])
        mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value = 0.0; mr.inputs[2].default_value = width / scale
        mr.inputs[3].default_value = 1.0; mr.inputs[4].default_value = 0.0
        nt.links.new(mn.outputs[0], mr.inputs[0]); mr.clamp = True
        return mr.outputs[0]
    ms = [lm(a) for a in (('X', 'Z') if use_xz else ('X', 'Y'))]
    mx = nt.nodes.new('ShaderNodeMath'); mx.operation = 'MAXIMUM'
    nt.links.new(ms[0], mx.inputs[0]); nt.links.new(ms[1], mx.inputs[1])
    ln = nt.nodes.new('ShaderNodeVectorMath'); ln.operation = 'LENGTH'; nt.links.new(tc.outputs['Object'], ln.inputs[0])
    fd = nt.nodes.new('ShaderNodeMapRange'); fd.inputs[1].default_value = 4.0; fd.inputs[2].default_value = fade
    fd.inputs[3].default_value = 1.0; fd.inputs[4].default_value = 0.0; nt.links.new(ln.outputs['Value'], fd.inputs[0])
    mul = nt.nodes.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'
    nt.links.new(mx.outputs[0], mul.inputs[0]); nt.links.new(fd.outputs[0], mul.inputs[1])
    # grade controlavel (Value 'grid_on')
    gv = nt.nodes.new('ShaderNodeValue'); gv.name = 'grid_on'; gv.outputs[0].default_value = 1.0
    mg = nt.nodes.new('ShaderNodeMath'); mg.operation = 'MULTIPLY'
    nt.links.new(mul.outputs[0], mg.inputs[0]); nt.links.new(gv.outputs[0], mg.inputs[1])
    pb = nt.nodes.new('ShaderNodeBsdfPrincipled')
    pb.inputs['Base Color'].default_value = (*base, 1); pb.inputs['Roughness'].default_value = base_rough
    pb.inputs['Metallic'].default_value = 0.0
    pb.inputs['Emission Color'].default_value = (*base, 1); pb.inputs['Emission Strength'].default_value = base_emit
    if ripple > 0:
        nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 7.0
        nt.links.new(tc.outputs['Object'], nz.inputs[0])
        bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = ripple; bp.inputs['Distance'].default_value = 0.02
        nt.links.new(nz.outputs[0], bp.inputs['Height']); nt.links.new(bp.outputs[0], pb.inputs['Normal'])
    em = nt.nodes.new('ShaderNodeEmission'); em.inputs[0].default_value = (*line, 1)
    es = nt.nodes.new('ShaderNodeMath'); es.operation = 'MULTIPLY'; es.inputs[1].default_value = line_e
    nt.links.new(mg.outputs[0], es.inputs[0]); nt.links.new(es.outputs[0], em.inputs[1])
    ad = nt.nodes.new('ShaderNodeAddShader')
    nt.links.new(pb.outputs[0], ad.inputs[0]); nt.links.new(em.outputs[0], ad.inputs[1])
    if haze:
        hz = nt.nodes.new('ShaderNodeEmission'); hz.inputs[0].default_value = (0.003, 0.05, 0.50, 1); hz.inputs[1].default_value = 1.0
        hf = nt.nodes.new('ShaderNodeMapRange'); hf.inputs[1].default_value = haze[0]; hf.inputs[2].default_value = haze[1]
        hf.inputs[3].default_value = 0.0; hf.inputs[4].default_value = 1.0; hf.clamp = True
        nt.links.new(ln.outputs['Value'], hf.inputs[0])
        mh = nt.nodes.new('ShaderNodeMixShader'); nt.links.new(hf.outputs[0], mh.inputs[0])
        nt.links.new(ad.outputs[0], mh.inputs[1]); nt.links.new(hz.outputs[0], mh.inputs[2])
        nt.links.new(mh.outputs[0], out.inputs[0])
    else:
        nt.links.new(ad.outputs[0], out.inputs[0])
    return m

def set_grid_on(m, v):
    m.node_tree.nodes['grid_on'].outputs[0].default_value = v

# cobre da bala
M_COPPER = principled('copper', (0.50, 0.14, 0.03), 1.0, 0.20, **{'Coat Weight': 0.12, 'Coat Roughness': 0.04,
                      'Emission Color': (1.0, 0.35, 0.08), 'Emission Strength': 0.35})
M_GUN = principled('gun', (0.018, 0.018, 0.021), 0.85, 0.34, **{'Coat Weight': 0.15, 'Coat Roughness': 0.2})
M_GUN_DK = principled('gun_dk', (0.004, 0.004, 0.005), 0.5, 0.6)
M_PANEL = principled('panel', (0.05, 0.028, 0.02), 0.0, 0.45, **{'Coat Weight': 0.3})
M_SKIN = principled('skin', (0.62, 0.36, 0.26), 0.0, 0.5, **{'Subsurface Weight': 0.25, 'Subsurface Radius': (0.9, 0.35, 0.2), 'Coat Weight': 0.08})
M_NAIL = principled('nail', (0.75, 0.55, 0.5), 0.0, 0.25)
M_SLEEVE = principled('sleeve', (0.30, 0.31, 0.34), 0.0, 0.85, **{'Sheen Weight': 0.5})
M_HAIR = principled('hair', (0.10, 0.055, 0.03), 0.0, 0.38, **{'Coat Weight': 0.2, 'Anisotropic': 0.3})
M_EYE = principled('eyew', (0.85, 0.85, 0.82), 0.0, 0.2)
M_IRIS = principled('iris', (0.06, 0.035, 0.02), 0.0, 0.15)
M_DARK = principled('dark', (0.01, 0.005, 0.005), 0.0, 0.5)
M_BLOOD = principled('stain', (0.08, 0.004, 0.004), 0.0, 0.35)
M_FLASH = emission_mat('flash', (1.0, 0.72, 0.35), 60.0)
M_FLASH_IN = emission_mat('flash_in', (1.0, 0.95, 0.8), 160.0)
M_SPARK = emission_mat('spark', (1.0, 0.55, 0.16), 120.0)

def smoke_tube_material(name, inner=False):
    """mix(fac=glass) entre aco escuro (opaco) e vidro fume. Value 'glass'."""
    m = new_mat(name); nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial')
    gv = nt.nodes.new('ShaderNodeValue'); gv.name = 'glass'; gv.outputs[0].default_value = 0.0
    # metal escuro
    mt = nt.nodes.new('ShaderNodeBsdfPrincipled'); mt.name = 'metal'
    mt.inputs['Base Color'].default_value = (0.045, 0.05, 0.06, 1) if not inner else (0.42, 0.45, 0.50, 1)
    mt.inputs['Metallic'].default_value = 1.0; mt.inputs['Roughness'].default_value = 0.20
    # vidro
    gl = nt.nodes.new('ShaderNodeBsdfGlass'); gl.inputs['Color'].default_value = (0.80, 0.83, 0.88, 1)
    gl.inputs['Roughness'].default_value = 0.03; gl.inputs['IOR'].default_value = 1.45
    # borda preta grossa (so fora)
    dk = nt.nodes.new('ShaderNodeBsdfPrincipled'); dk.inputs['Base Color'].default_value = (0.008, 0.008, 0.010, 1)
    dk.inputs['Metallic'].default_value = 0.6; dk.inputs['Roughness'].default_value = 0.16
    lw = nt.nodes.new('ShaderNodeLayerWeight'); lw.inputs['Blend'].default_value = 0.45
    cr = nt.nodes.new('ShaderNodeValToRGB')
    cr.color_ramp.elements[0].position = 0.55; cr.color_ramp.elements[0].color = (0, 0, 0, 1)
    cr.color_ramp.elements[1].position = 0.90; cr.color_ramp.elements[1].color = (0.92, 0.92, 0.92, 1)
    nt.links.new(lw.outputs['Facing'], cr.inputs[0])
    mix_gd = nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(cr.outputs[0], mix_gd.inputs[0]); nt.links.new(gl.outputs[0], mix_gd.inputs[1]); nt.links.new(dk.outputs[0], mix_gd.inputs[2])
    mix = nt.nodes.new('ShaderNodeMixShader')
    nt.links.new(gv.outputs[0], mix.inputs[0]); nt.links.new(mt.outputs[0], mix.inputs[1]); nt.links.new(mix_gd.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs[0])
    # riscos de arraste (UV esticada) no metal
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (900.0, 14.0, 1.0)
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.0; nz.inputs['Detail'].default_value = 8
    nt.links.new(tc.outputs['UV'], mp.inputs[0]); nt.links.new(mp.outputs[0], nz.inputs[0])
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.35; bp.inputs['Distance'].default_value = 0.0006
    nt.links.new(nz.outputs[0], bp.inputs['Height']); nt.links.new(bp.outputs[0], mt.inputs['Normal'])
    rr = nt.nodes.new('ShaderNodeMath'); rr.operation = 'MULTIPLY_ADD'; rr.inputs[1].default_value = 0.35; rr.inputs[2].default_value = 0.12
    nt.links.new(nz.outputs[0], rr.inputs[0]); nt.links.new(rr.outputs[0], mt.inputs['Roughness'])
    return m

def set_glass(m, v):
    m.node_tree.nodes['glass'].outputs[0].default_value = v

M_TUBE_OUT = smoke_tube_material('tube_out'); M_TUBE_IN = smoke_tube_material('tube_in', inner=True)

def liner_material():
    m = new_mat('liner'); nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (0.20, 0.23, 0.28, 1); b.inputs['Metallic'].default_value = 1.0
    b.inputs['Roughness'].default_value = 0.30
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (1100.0, 22.0, 1.0)
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.0; nz.inputs['Detail'].default_value = 10
    nt.links.new(tc.outputs['UV'], mp.inputs[0]); nt.links.new(mp.outputs[0], nz.inputs[0])
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.9; bp.inputs['Distance'].default_value = 0.0008
    nt.links.new(nz.outputs[0], bp.inputs['Height']); nt.links.new(bp.outputs[0], b.inputs['Normal'])
    rr = nt.nodes.new('ShaderNodeMath'); rr.operation = 'MULTIPLY_ADD'; rr.inputs[1].default_value = 0.5; rr.inputs[2].default_value = 0.10
    nt.links.new(nz.outputs[0], rr.inputs[0]); nt.links.new(rr.outputs[0], b.inputs['Roughness'])
    cc = nt.nodes.new('ShaderNodeValToRGB'); cc.color_ramp.elements[0].position = 0.40; cc.color_ramp.elements[0].color = (0, 0, 0, 1)
    cc.color_ramp.elements[1].position = 0.60; cc.color_ramp.elements[1].color = (1, 1, 1, 1)
    nt.links.new(nz.outputs[0], cc.inputs[0])
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'
    mx.inputs[6].default_value = (0.22, 0.25, 0.31, 1); mx.inputs[7].default_value = (0.80, 0.86, 0.95, 1)
    nt.links.new(cc.outputs[0], mx.inputs[0])
    lw2 = nt.nodes.new('ShaderNodeLayerWeight'); lw2.inputs['Blend'].default_value = 0.35
    cr2 = nt.nodes.new('ShaderNodeValToRGB'); cr2.color_ramp.elements[0].position = 0.25; cr2.color_ramp.elements[0].color = (0, 0, 0, 1)
    cr2.color_ramp.elements[1].position = 0.95; cr2.color_ramp.elements[1].color = (0.9, 0.9, 0.9, 1)
    nt.links.new(lw2.outputs['Facing'], cr2.inputs[0])
    mx2 = nt.nodes.new('ShaderNodeMix'); mx2.data_type = 'RGBA'; mx2.inputs[7].default_value = (0.008, 0.008, 0.01, 1)
    nt.links.new(cr2.outputs[0], mx2.inputs[0]); nt.links.new(mx.outputs[2], mx2.inputs[6])
    nt.links.new(mx2.outputs[2], b.inputs['Base Color'])
    return m
M_LINER = liner_material()

# ---------------------------------------------------------------- tubo (sweep com parede)
def catmull(pts, n):
    P = [pts[0] * 2 - pts[1]] + list(pts) + [pts[-1] * 2 - pts[-2]]
    segs = len(pts) - 1; out = []
    for i in range(n):
        u = i / (n - 1) * segs; k = min(int(u), segs - 1); t = u - k
        p0, p1, p2, p3 = P[k], P[k + 1], P[k + 2], P[k + 3]
        out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    return out

def frames_along(path, n0=None):
    n = len(path); T = []
    for i in range(n):
        a = path[max(0, i - 1)]; b = path[min(n - 1, i + 1)]
        T.append((b - a).normalized())
    up = V((0, 0, 1)) if abs(T[0].z) < 0.9 else V((1, 0, 0))
    N0 = n0 if n0 is not None else up
    N = [(N0 - N0.dot(T[0]) * T[0]).normalized()]
    for i in range(1, n):
        v = N[-1] - N[-1].dot(T[i]) * T[i]; N.append(v.normalized())
    B = [T[i].cross(N[i]) for i in range(n)]
    return T, N, B

def sweep_obj(name, path, T, N, B, radius, phi0, phi1, ncirc, inward, material, closed_full=False):
    bm = bmesh.new(); uvl = bm.loops.layers.uv.new('UV')
    n = len(path); rows = []; s = 0.0; ss = [0.0]
    for i in range(1, n): ss.append(ss[-1] + (path[i] - path[i - 1]).length)
    full = abs((phi1 - phi0) - 2 * math.pi) < 1e-6
    nc = ncirc if full else ncirc + 1
    for i in range(n):
        row = []
        for j in range(nc):
            ph = phi0 + (phi1 - phi0) * j / ncirc
            p = path[i] + radius * (math.cos(ph) * N[i] + math.sin(ph) * B[i])
            row.append(bm.verts.new(p))
        rows.append(row)
    ncols = ncirc if full else ncirc
    for i in range(n - 1):
        for j in range(ncols):
            j2 = (j + 1) % nc
            vs = [rows[i][j], rows[i][j2], rows[i + 1][j2], rows[i + 1][j]]
            if inward: vs = vs[::-1]
            try: f = bm.faces.new(vs)
            except ValueError: continue
            for l, (uj, ui) in zip(f.loops, [(j, i), (j + 1, i), (j + 1, i + 1), (j, i + 1)] if not inward else [(j, i + 1), (j + 1, i + 1), (j + 1, i), (j, i)]):
                l[uvl].uv = (uj / ncirc, ss[ui])
    o = add_obj(name, bm, material, True)
    return o

def annulus(name, c, T, N, B, ri, ro, ncirc, flip, material):
    bm = bmesh.new(); a = []; b = []
    for j in range(ncirc):
        ph = 2 * math.pi * j / ncirc
        d = math.cos(ph) * N + math.sin(ph) * B
        a.append(bm.verts.new(c + ri * d)); b.append(bm.verts.new(c + ro * d))
    for j in range(ncirc):
        j2 = (j + 1) % ncirc
        vs = [a[j], a[j2], b[j2], b[j]]
        if flip: vs = vs[::-1]
        bm.faces.new(vs)
    return add_obj(name, bm, material, True)

def make_tube(name, path, ro, ri, ncirc=40, n0=None, mat_out=None, mat_in=None, liner=None):
    T, N, B = frames_along(path, n0)
    objs = []
    objs.append(sweep_obj(name + '_out', path, T, N, B, ro, 0, 2 * math.pi, ncirc, False, mat_out or M_TUBE_OUT))
    objs.append(sweep_obj(name + '_in', path, T, N, B, ri, 0, 2 * math.pi, ncirc, True, mat_in or M_TUBE_IN))
    objs.append(annulus(name + '_rim0', path[0], T[0], N[0], B[0], ri, ro, ncirc, True, mat_out or M_TUBE_OUT))
    objs.append(annulus(name + '_rim1', path[-1], T[-1], N[-1], B[-1], ri, ro, ncirc, False, mat_out or M_TUBE_OUT))
    if liner is not None:
        objs.append(sweep_obj(name + '_liner', path, T, N, B, ri - 0.0003, liner[0], liner[1], ncirc, True, M_LINER))
    return objs, (T, N, B)

# ---------------------------------------------------------------- bala (macica, cobre, ponta ogival p/ +Z)
def make_bullet(name='bullet', r=0.0050, scale=1.0):
    bm = bmesh.new()
    prof = []
    L = 0.0125 * scale; rr = r * scale
    # (raio, z) de baixo p/ cima: base reta c/ chanfro, corpo, ogiva, ponta arredondada
    prof = [(0.0, 0.0), (rr * 0.86, 0.0), (rr * 0.97, rr * 0.10), (rr, rr * 0.28), (rr, L * 0.40)]
    n_og = 12
    for k in range(1, n_og + 1):
        u = k / n_og
        z = L * 0.40 + (L * 0.60) * u
        rad = rr * math.sqrt(max(0.0, 1 - u ** 1.7)) * (1 - 0.12 * u)
        prof.append((max(rad, 0.0005 if k < n_og else 0.0), z))
    pv = [bm.verts.new((p[0], 0, p[1])) for p in prof]
    es = [bm.edges.new((pv[i], pv[i + 1])) for i in range(len(pv) - 1)]
    bmesh.ops.spin(bm, geom=list(bm.verts) + es, cent=(0, 0, 0), axis=(0, 0, 1), angle=2 * math.pi, steps=40)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.00002)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    o = add_obj(name, bm, M_COPPER, True)
    # verniz: leve subdivisao para brilho suave
    return o
# ================================================================ Parte B: pistola 1911, mao, mundo, homem
def make_gun(name, with_hand=True, hand_scale=1.0):
    """Colt 1911 preta. Origem = boca do cano (x=0), cano p/ +X, topo p/ +Z. Lado visivel da camera: -Y (direita do atirador)."""
    root = bpy.data.objects.new(name, None); sc.collection.objects.link(root)
    P = root
    parts = []
    def B(nm, size, loc, m=M_GUN, bw=0.0010, rot=(0, 0, 0), sub=0, par=None):
        o = box(f'{name}_{nm}', size, loc, m, par or P, bw, sub, rot); parts.append(o); return o
    # ferrolho (slide): serrilha traseira, janela de ejecao
    B('slide', (0.186, 0.0256, 0.0305), (-0.105, 0, 0.0090), bw=0.0016)
    B('slide_top', (0.176, 0.0150, 0.0040), (-0.108, 0, 0.0262), bw=0.0012)    # rampa superior
    # serrilha traseira: 9 estrias nos dois lados
    for k in range(9):
        x = -0.198 + k * 0.0036
        for sgn in (-1, 1):
            B(f'ser{k}_{sgn}', (0.0011, 0.0003, 0.0210), (x, sgn * 0.0129, 0.0105), m=M_GUN_DK, bw=0)
    # janela de ejecao (lado -Y, visivel)
    B('eject', (0.052, 0.0008, 0.0140), (-0.100, -0.0128, 0.0155), m=M_GUN_DK, bw=0.0003)
    # inscricao: faixa mais clara no ferrolho (lado -Y) p/ leitura de relevo
    B('slide_line', (0.050, 0.0005, 0.0018), (-0.145, -0.0128, 0.0030), m=M_GUN_DK, bw=0)
    # bucha do cano + cano saindo
    cb = bpy.data.objects.new('x', None)
    o = cyl_between(f'{name}_bushing', V((-0.014, 0, 0)), V((0.0, 0, 0)), 0.0100, 0.0092, M_GUN, P, seg=28); parts.append(o)
    o = cyl_between(f'{name}_barrel', V((-0.020, 0, 0)), V((0.0006, 0, 0)), 0.0078, 0.0078, M_GUNM if 'M_GUNM' in globals() else M_GUN, P, seg=28)
    parts.append(o)
    mm = principled('muzzle', (0.002, 0.002, 0.003), 0.9, 0.5); o.data.materials.clear(); o.data.materials.append(mm)
    # armacao (frame) + trilho
    B('frame', (0.160, 0.0235, 0.0110), (-0.118, 0, -0.0145), bw=0.0014)
    B('dust', (0.040, 0.0235, 0.0090), (-0.032, 0, -0.0170), bw=0.0012)
    # guarda-mato (3 barras em arco) + gatilho
    B('tg_front', (0.0042, 0.0078, 0.0210), (-0.092, 0, -0.0345), bw=0.0014, rot=(0, math.radians(-14), 0))
    B('tg_bot', (0.0480, 0.0078, 0.0042), (-0.0715, 0, -0.0478), bw=0.0014)
    B('tg_back', (0.0042, 0.0078, 0.0230), (-0.0525, 0, -0.0360), bw=0.0014, rot=(0, math.radians(22), 0))
    B('trigger', (0.0045, 0.0050, 0.0200), (-0.0660, 0, -0.0315), m=principled('trig', (0.05, 0.05, 0.055), 1.0, 0.25), bw=0.0008, rot=(0, math.radians(-12), 0))
    # punho (angulo 17 graus), placas laterais, carregador
    pv = V((-0.082, 0, -0.0235)); ang = math.radians(17)
    gr = bpy.data.objects.new(f'{name}_gripr', None); sc.collection.objects.link(gr); gr.parent = P
    gr.location = pv; gr.rotation_euler = (0, ang, 0)
    def G(nm, size, loc, m=M_GUN, bw=0.0010): return B(nm, size, loc, m=m, bw=bw, par=gr)
    G('grip', (0.0460, 0.0250, 0.0980), (-0.0235, 0, -0.0490), bw=0.0016)
    for sgn in (-1, 1):
        G(f'panel{sgn}', (0.0400, 0.0030, 0.0860), (-0.0225, sgn * 0.0140, -0.0480), m=M_PANEL, bw=0.0010)
        # texturas de losango: grade de 4x6 pontinhos claros
        for a in range(5):
            for b in range(7):
                o = G(f'dia{sgn}_{a}_{b}', (0.0020, 0.0006, 0.0020), (-0.0225 + (a - 2) * 0.0072 + (0.0036 if b % 2 else 0), sgn * 0.0156, -0.0480 + (b - 3) * 0.0108), m=M_GUN_DK, bw=0)
    G('mag', (0.0420, 0.0235, 0.0090), (-0.0235, 0, -0.1015), m=M_GUN, bw=0.0010)
    G('magbase', (0.0450, 0.0250, 0.0050), (-0.0235, 0, -0.1085), m=principled('magb', (0.01, 0.01, 0.012), 0.7, 0.4), bw=0.0010)
    G('backstrap', (0.0060, 0.0210, 0.0900), (-0.0485, 0, -0.0440), m=M_GUN, bw=0.0020)
    # beavertail + cao (hammer) + miras
    B('beaver', (0.0200, 0.0210, 0.0090), (-0.2000, 0, -0.0010), bw=0.0020, rot=(0, math.radians(-12), 0))
    B('hammer', (0.0085, 0.0070, 0.0160), (-0.2020, 0, 0.0245), bw=0.0016, rot=(0, math.radians(28), 0))
    B('hammer_spur', (0.0100, 0.0070, 0.0030), (-0.2085, 0, 0.0300), bw=0.0010)
    B('rsight', (0.0090, 0.0200, 0.0060), (-0.1830, 0, 0.0300), bw=0.0010)
    B('rsight_notch', (0.0030, 0.0040, 0.0060), (-0.1830, 0, 0.0322), m=M_GUN_DK, bw=0)
    B('fsight', (0.0050, 0.0030, 0.0060), (-0.0250, 0, 0.0320), bw=0.0008)
    # detalhe prata: trava do ferrolho, trava de seguranca (lado +Y) e pino
    sil = principled('silver', (0.5, 0.5, 0.52), 1.0, 0.22)
    B('slidestop', (0.0200, 0.0030, 0.0070), (-0.1000, 0.0148, -0.0075), m=sil, bw=0.0006)
    B('safety', (0.0150, 0.0030, 0.0070), (-0.1700, 0.0148, 0.0020), m=sil, bw=0.0006)
    B('pin', (0.0030, 0.0270, 0.0030), (-0.0400, 0, -0.0100), m=sil, bw=0.0003)
    # ---- mao direita (visivel do lado -Y): dorso, dedos enrolando a frente do punho, indicador no gatilho
    hand = []
    if with_hand:
        s = hand_scale
        # dorso: placa no lado -Y do punho
        o = box(f'{name}_hback', (0.0560 * s, 0.0150, 0.0880 * s), (-0.0235 - 0.0170, -0.0245, -0.0450), M_SKIN, gr, 0.005, 2); hand.append(o)
        # musculo tenar/teia (entre polegar e indicador)
        o = sph(f'{name}_web', 0.0210 * s, (-0.0400, -0.0190, 0.0010), M_SKIN, gr, (1.0, 0.8, 0.8)); hand.append(o)
        # tres dedos enrolando a frente: media, anular, mindinho (espaco 0.0185)
        for k, z in enumerate((-0.0120, -0.0305, -0.0490)):
            r = 0.0082 * s
            pts = [V((-0.0150, -0.0290, z)), V((0.0130, -0.0305, z)), V((0.0330, -0.0170, z)), V((0.0320, 0.0050, z)), V((0.0160, 0.0140, z - 0.0010))]
            hand += capsule_chain(f'{name}_f{k}', pts, [r * 1.05, r, r * 0.95, r * 0.9, r * 0.82], M_SKIN, gr)
            o = sph(f'{name}_nail{k}', r * 0.72, (0.0125, 0.0160, z - 0.0010), M_NAIL, gr, (1.0, 0.5, 0.9), seg=12); hand.append(o)
        # indicador estendido sobre a armacao, ponta no gatilho (em coords da pistola, fora do punho)
        r = 0.0079 * s
        pts = [V((-0.1180, -0.0270, -0.0050)), V((-0.0980, -0.0255, -0.0170)), V((-0.0830, -0.0220, -0.0280)), V((-0.0680, -0.0160, -0.0315))]
        hand += capsule_chain(f'{name}_idx', pts, [r * 1.08, r, r * 0.92, r * 0.80], M_SKIN, P)
        o = sph(f'{name}_idxnail', r * 0.65, (-0.0720, -0.0210, -0.0290), M_NAIL, P, (1.0, 0.45, 0.8), seg=12); hand.append(o)
        # pulso + antebraco + manga cinza (sai para tras/baixo, em direcao a camera)
        w0 = V((-0.1500, -0.0270, -0.0500)); fdir = V((-0.80, -0.20, -0.58)).normalized()
        w1 = w0 + fdir * 0.07
        hand += [cyl_between(f'{name}_wrist', w0, w1, 0.0200 * s, 0.0235 * s, M_SKIN, P, seg=24)]
        hand += [cyl_between(f'{name}_wsph', w0, w0 + fdir * 0.001, 0.0230 * s, 0.0230 * s, M_SKIN, P, seg=24)]
        hand += [cyl_between(f'{name}_sleeve', w0 + fdir * 0.045, w0 + fdir * 0.55, 0.0300 * s, 0.0360 * s, M_SLEEVE, P, seg=28)]
        o = cyl_between(f'{name}_cuff', w0 + fdir * 0.040, w0 + fdir * 0.057, 0.0350 * s, 0.0350 * s, principled('cuff', (0.55, 0.56, 0.60), 0.0, 0.8), P, seg=28); hand.append(o)
    return root, parts, hand

# ---------------------------------------------------------------- mundo + chao + luzes
world = bpy.data.worlds.new('W'); sc.world = world; world.use_nodes = True
wn = world.node_tree; wn.nodes.clear()
wo = wn.nodes.new('ShaderNodeOutputWorld'); wb = wn.nodes.new('ShaderNodeBackground')
tc_ = wn.nodes.new('ShaderNodeTexCoord'); sp_ = wn.nodes.new('ShaderNodeSeparateXYZ'); wn.links.new(tc_.outputs['Generated'], sp_.inputs[0])
ramp = wn.nodes.new('ShaderNodeValToRGB')
ramp.color_ramp.elements[0].position = 0.0; ramp.color_ramp.elements[0].color = (0.0006, 0.006, 0.07, 1)
ramp.color_ramp.elements[1].position = 1.0; ramp.color_ramp.elements[1].color = (0.0006, 0.008, 0.09, 1)
e_ = ramp.color_ramp.elements.new(0.50); e_.color = (0.003, 0.055, 0.58, 1)
e_ = ramp.color_ramp.elements.new(0.62); e_.color = (0.002, 0.040, 0.42, 1)
e_ = ramp.color_ramp.elements.new(0.80); e_.color = (0.001, 0.016, 0.20, 1)
mr_ = wn.nodes.new('ShaderNodeMapRange'); mr_.inputs[1].default_value = -1.0; mr_.inputs[2].default_value = 1.0
wn.links.new(sp_.outputs['Z'], mr_.inputs[0]); wn.links.new(mr_.outputs[0], ramp.inputs[0])
wn.links.new(ramp.outputs[0], wb.inputs[0]); wb.inputs[1].default_value = 1.0
wn.links.new(wb.outputs[0], wo.inputs[0])

M_FLOOR = grid_material('floor', scale=0.5, width=0.010, fade=60.0, ripple=0.0, base_rough=0.55, line_e=2.2, line=(0.28,0.55,0.95), base_emit=0.35, haze=(7.0, 38.0))
bm_ = bmesh.new(); bmesh.ops.create_grid(bm_, x_segments=1, y_segments=1, size=70.0)
FLOOR = add_obj('floor', bm_, M_FLOOR, False)
M_BG14 = grid_material('bg14', scale=0.050, width=0.0035, fade=4.0, line_e=2.2, base=(0.006, 0.05, 0.40), base_rough=0.25)
bm_ = bmesh.new(); bmesh.ops.create_grid(bm_, x_segments=1, y_segments=1, size=1.0)
BG14 = add_obj('bg14', bm_, M_BG14, False)

CAM_D = bpy.data.cameras.new('cam'); CAM_D.sensor_fit = 'HORIZONTAL'; CAM_D.sensor_width = 36.0
CAM_D.clip_start = 0.003; CAM_D.clip_end = 200.0
CAM = bpy.data.objects.new('cam', CAM_D); sc.collection.objects.link(CAM); sc.camera = CAM

def mk_area(name, size_x, size_y, color):
    L = bpy.data.lights.new(name, 'AREA'); L.shape = 'RECTANGLE'; L.size = size_x; L.size_y = size_y; L.color = color
    o = bpy.data.objects.new(name, L); sc.collection.objects.link(o); return o
LK = mk_area('key', 1.0, 0.45, (1.0, 0.93, 0.82))
LF = mk_area('fill', 1.2, 1.2, (0.55, 0.72, 1.0))
LR = mk_area('rim', 1.0, 0.35, (1.0, 1.0, 1.0))
LW = mk_area('warm', 0.6, 0.6, (1.0, 0.55, 0.22))
FLASH_L = bpy.data.lights.new('flashL', 'POINT'); FLASH_L.shadow_soft_size = 0.02; FLASH_L.color = (1.0, 0.65, 0.28)
FLASH_LO = bpy.data.objects.new('flashL', FLASH_L); sc.collection.objects.link(FLASH_LO)

def aim_obj(o, pos, target, roll=0.0):
    o.location = pos
    d = (V(target) - V(pos)).normalized()
    q = d.to_track_quat('-Z', 'Y')
    q = q @ Quaternion((0, 0, 1), roll)
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = q

def set_cam(pos, target, lens, roll=0.0, focus=None, fstop=None):
    aim_obj(CAM, V(pos), V(target), roll)
    CAM_D.lens = lens
    if fstop:
        CAM_D.dof.use_dof = True; CAM_D.dof.aperture_fstop = fstop
        CAM_D.dof.focus_distance = focus if focus else (V(target) - V(pos)).length
    else:
        CAM_D.dof.use_dof = False

def rig_lights(pos, target, s, key=1.0, fill=1.0, rim=1.0, warm=0.0):
    pos = V(pos); target = V(target)
    f = (target - pos).normalized(); r = f.cross(V((0, 0, 1)))
    if r.length < 1e-3: r = V((1, 0, 0))
    r.normalize(); u = r.cross(f).normalized()
    def put(o, off, en, size):
        p = target + r * off[0] * s + f * off[1] * s + u * off[2] * s
        aim_obj(o, p, target); o.data.energy = en * s * s
        o.data.size = size[0] * s; o.data.size_y = size[1] * s
    put(LK, (-0.9, -1.4, 1.1), 30 * key, (1.4, 0.5))
    put(LF, (1.3, -1.0, 0.2), 9 * fill, (1.6, 1.6))
    put(LR, (0.6, 1.2, 1.3), 22 * rim, (1.4, 0.4))
    put(LW, (-0.3, -1.2, -0.7), 12 * warm, (0.8, 0.8))
# ================================================================ Parte C: homem (Xbot vestido)
bpy.ops.import_scene.gltf(filepath=f'{J}/vendor/models/Xbot.glb')
ARM = bpy.data.objects['Armature']
if 'Icosphere' in bpy.data.objects: bpy.data.objects.remove(bpy.data.objects['Icosphere'], do_unlink=True)
ARM.animation_data_clear()
for a in list(bpy.data.actions): bpy.data.actions.remove(a)
MESHES = [o for o in ARM.children if o.type == 'MESH']
PB = ARM.pose.bones
for b in PB:
    b.rotation_mode = 'QUATERNION'
def reset_pose():
    for b in PB:
        b.rotation_quaternion = (1, 0, 0, 0); b.location = (0, 0, 0); b.scale = (1, 1, 1)
reset_pose(); bpy.context.view_layer.update()

# ---- vestir: coords do objeto (cm, T-pose). suéter cinza c/ listras claras, jeans escuro, pele, sapato preto
def dress_material(name):
    m = new_mat(name); nt = m.node_tree; b = nt.nodes['Principled BSDF']
    tc = nt.nodes.new('ShaderNodeTexCoord'); sp = nt.nodes.new('ShaderNodeSeparateXYZ'); nt.links.new(tc.outputs['Object'], sp.inputs[0])
    def mth(op, a=None, b_=None, av=None, bv=None):
        n = nt.nodes.new('ShaderNodeMath'); n.operation = op
        if a is not None: nt.links.new(a, n.inputs[0])
        elif av is not None: n.inputs[0].default_value = av
        if b_ is not None: nt.links.new(b_, n.inputs[1])
        elif bv is not None: n.inputs[1].default_value = bv
        return n.outputs[0]
    X, Y, Z = sp.outputs['X'], sp.outputs['Y'], sp.outputs['Z']
    ax = mth('ABSOLUTE', X)
    gt = lambda s, e: mth('GREATER_THAN', s, bv=e)
    lt = lambda s, e: mth('LESS_THAN', s, bv=e)
    mul = lambda a, b_: mth('MULTIPLY', a, b_)
    # regioes
    hand = gt(ax, 70.0)
    head = mul(gt(Z, 148.0), lt(ax, 13.0))
    shoes = lt(Z, 8.5)
    lower = mul(lt(Z, 100.0), lt(ax, 30.0))
    arm_ = mul(gt(ax, 16.0), gt(Z, 118.0))
    # listras: arm usa |x|, tronco usa z (anel horizontal)
    coord = mth('ADD', mul(arm_, ax), mul(mth('SUBTRACT', None, arm_, av=1.0), Z))
    ph = mth('FRACT', mth('DIVIDE', coord, bv=34.0))
    stripe = mth('LESS_THAN', ph, bv=0.30)
    sw = nt.nodes.new('ShaderNodeMix'); sw.data_type = 'RGBA'
    sw.inputs[6].default_value = (0.115, 0.115, 0.12, 1); sw.inputs[7].default_value = (0.52, 0.52, 0.50, 1)
    nt.links.new(stripe, sw.inputs[0])
    # malha de tricô (ruido) escurece levemente
    nz = nt.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 420.0; nz.inputs['Detail'].default_value = 3
    nt.links.new(tc.outputs['Object'], nz.inputs[0])
    kn = nt.nodes.new('ShaderNodeMix'); kn.data_type = 'RGBA'; kn.inputs[0].default_value = 0.22
    nt.links.new(sw.outputs[2], kn.inputs[6]); kn.inputs[7].default_value = (0.02, 0.02, 0.022, 1)
    nt.links.new(nz.outputs[0], kn.inputs[0])
    jn = nt.nodes.new('ShaderNodeMix'); jn.data_type = 'RGBA'
    jn.inputs[6].default_value = (0.004, 0.010, 0.030, 1); jn.inputs[7].default_value = (0.008, 0.018, 0.05, 1)
    nz2 = nt.nodes.new('ShaderNodeTexNoise'); nz2.inputs['Scale'].default_value = 90.0
    nt.links.new(tc.outputs['Object'], nz2.inputs[0]); nt.links.new(nz2.outputs[0], jn.inputs[0])
    def sel(base, cond, color_out=None, color_val=None):
        n = nt.nodes.new('ShaderNodeMix'); n.data_type = 'RGBA'; nt.links.new(cond, n.inputs[0])
        nt.links.new(base, n.inputs[6])
        if color_out is not None: nt.links.new(color_out, n.inputs[7])
        else: n.inputs[7].default_value = color_val
        return n.outputs[2]
    c = sel(kn.outputs[2], lower, jn.outputs[2])
    c = sel(c, shoes, color_val=(0.012, 0.012, 0.014, 1))
    c = sel(c, hand, color_val=(0.60, 0.34, 0.24, 1))
    c = sel(c, head, color_val=(0.62, 0.36, 0.26, 1))
    nt.links.new(c, b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = 0.72
    b.inputs['Sheen Weight'].default_value = 0.35
    # rugosidade/bump de tecido
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = 0.25; bp.inputs['Distance'].default_value = 0.002
    nt.links.new(nz.outputs[0], bp.inputs['Height']); nt.links.new(bp.outputs[0], b.inputs['Normal'])
    return m
M_MAN = dress_material('man')
for o in MESHES:
    o.data.materials.clear(); o.data.materials.append(M_MAN)
    for p in o.data.polygons: p.use_smooth = True

# ---- medidas da cabeca (T-pose, m) p/ cabelo e rosto
SURF = [o for o in MESHES if o.name == 'Beta_Surface'][0]
_hv = [v.co / 100.0 for v in SURF.data.vertices if v.co.z > 158.0]
HX0, HX1 = min(c.x for c in _hv), max(c.x for c in _hv)
HY0, HY1 = min(c.y for c in _hv), max(c.y for c in _hv)   # Y0 = frente (-Y), Y1 = nuca
HZ0, HZ1 = min(c.z for c in _hv), max(c.z for c in _hv)
HC = V(((HX0 + HX1) / 2, (HY0 + HY1) / 2, (HZ0 + HZ1) / 2)); HR = V(((HX1 - HX0) / 2, (HY1 - HY0) / 2, (HZ1 - HZ0) / 2))
print('HEAD', HC, HR)

BONE_FOLLOW = []   # (obj, bone_name, rest_world_matrix)
def mw_of(o): return Matrix.LocRotScale(o.location, o.rotation_euler, o.scale)
def follow(o, bone, rest_world):
    BONE_FOLLOW.append([o, bone, ARM.matrix_world.inverted() @ rest_world])

# ---- cabelo (duplica a malha da cabeca: segue o rig) + rosto snapado na superficie por raycast
from mathutils.bvhtree import BVHTree
_rest_verts = [v.co / 100.0 for v in SURF.data.vertices]
_polys = [tuple(p.vertices) for p in SURF.data.polygons]
BVH = BVHTree.FromPolygons(_rest_verts, _polys)
FACE = []
def surf(x, z, y0=-0.6, d=(0, 1, 0)):
    h = BVH.ray_cast(V(x, y0, z), V(*d))
    return h[0] if h and h[0] is not None else V(x, -0.1, z)

hme = SURF.data.copy()
hair = bpy.data.objects.new('hair', hme); sc.collection.objects.link(hair)
hair.parent = ARM
for md in SURF.modifiers:
    if md.type == 'ARMATURE':
        n_ = hair.modifiers.new('Armature', 'ARMATURE'); n_.object = ARM
hair.vertex_groups.clear()
for g in SURF.vertex_groups: hair.vertex_groups.new(name=g.name)
for v in SURF.data.vertices:
    for gr in v.groups:
        hair.vertex_groups[gr.group].add([v.index], gr.weight, 'REPLACE')
hbm = bmesh.new(); hbm.from_mesh(hme)
hdel = []
for f in hbm.faces:
    c = f.calc_center_median() / 100.0
    front = c.y < HC.y - 0.030
    zline = 1.752 if front else (1.700 if c.y < HC.y + 0.03 else 1.640)
    if abs(c.x) > 0.060 and c.y < HC.y + 0.010 and c.z < 1.725: zline += 0.03     # costeletas ate acima da orelha
    if c.z < zline or c.z < 1.60: hdel.append(f)
bmesh.ops.delete(hbm, geom=hdel, context='FACES')
hbm.to_mesh(hme); hbm.free()
hair.data.materials.clear(); hair.data.materials.append(M_HAIR)
for p in hair.data.polygons: p.use_smooth = True
hd_ = hair.modifiers.new('hairdisp', 'SOLIDIFY'); hd_.thickness = 0.011; hd_.offset = 1.0
FACE.append(hair)

def face_part(nm, r, p, mat_, scale=(1, 1, 1), rot=(0, 0, 0)):
    o = sph(nm, r, p, mat_, None, scale, seg=18); o.rotation_euler = rot
    follow(o, 'mixamorig:Head', mw_of(o)); FACE.append(o); return o
EZ = 1.668
for sgn in (-1, 1):
    sp = surf(sgn * 0.031, EZ)
    face_part(f'eyew{sgn}', 0.0085, sp + V(0, -0.0006, 0), M_EYE, (1.0, 0.5, 0.7))
    face_part(f'iris{sgn}', 0.0058, sp + V(0, -0.0068, 0), M_IRIS, (1, 0.35, 1))
    bp_ = surf(sgn * 0.034, EZ + 0.026)
    face_part(f'brow{sgn}', 0.010, bp_ + V(0, -0.0, 0), M_HAIR, (1.8, 0.4, 0.3), (0, sgn * -0.12, 0))
    ep = surf(sgn * 0.20, 1.662, y0=0.0, d=(-sgn, 0, 0)) if False else None
    face_part(f'ear{sgn}', 0.030, V(sgn * (HX1 - 0.002), HC.y + 0.022, 1.658), M_SKIN, (0.40, 0.8, 1.35))
    ck = surf(sgn * 0.052, 1.638)
nb = surf(0.0, 1.655)
face_part('nose', 0.012, nb + V(0, -0.006, -0.002), M_SKIN, (0.62, 1.0, 1.4), (0.45, 0, 0))
nt_ = surf(0.0, 1.640)
face_part('nosetip', 0.0095, nt_ + V(0, -0.0075, -0.002), M_SKIN, (0.95, 0.95, 0.85))
for sgn in (-1, 1): face_part(f'nostril{sgn}', 0.0058, nt_ + V(sgn * 0.0085, -0.012, -0.010), M_SKIN, (0.9, 0.9, 0.9))
mp_ = surf(0.0, 1.612)
face_part('lips', 0.016, mp_ + V(0, -0.001, 0), principled('lip', (0.30, 0.13, 0.10), 0.0, 0.4), (1.5, 0.30, 0.38))
face_part('mouthline', 0.019, mp_ + V(0, -0.0035, 0.0006), M_DARK, (1.5, 0.18, 0.12))
ch = surf(0.0, 1.592)
face_part('chin', 0.020, ch + V(0, 0.0, 0.003), M_SKIN, (1.15, 0.85, 0.9))

# ---- poses (T-pose nativo: olha -Y). aim por direcao mundo nativa, raiz -> folha
def wp(b): return ARM.matrix_world @ b.head
def pbn(n): return PB['mixamorig:' + n]
def aim(bone, child, target_dir):
    cur = (wp(child) - wp(bone)).normalized(); dst = V(target_dir).normalized()
    q = cur.rotation_difference(dst)
    m = bone.matrix.copy(); loc = m.translation.copy()
    m3 = q.to_matrix() @ m.to_3x3()
    bone.matrix = Matrix.Translation(loc) @ m3.to_4x4()
    bpy.context.view_layer.update()

def chain(pairs, dirs):
    for (a, b), d in zip(pairs, dirs):
        aim(pbn(a), pbn(b), d)

def pose_standing(arm_target=None):
    reset_pose(); bpy.context.view_layer.update()
    # coluna reta, cabeca olhando -Y
    for a, b in (('Spine', 'Spine1'), ('Spine1', 'Spine2'), ('Spine2', 'Neck'), ('Neck', 'Head')):
        aim(pbn(a), pbn(b), (0, 0, 1))
    # braco esquerdo (+X nativo) pendurado, levemente p/ fora e frente
    aim(pbn('LeftArm'), pbn('LeftForeArm'), (0.12, -0.05, -1)); aim(pbn('LeftForeArm'), pbn('LeftHand'), (0.10, -0.12, -1))
    # pernas
    aim(pbn('LeftUpLeg'), pbn('LeftLeg'), (0.03, 0, -1)); aim(pbn('LeftLeg'), pbn('LeftFoot'), (0.0, 0, -1))
    aim(pbn('RightUpLeg'), pbn('RightLeg'), (-0.03, 0, -1)); aim(pbn('RightLeg'), pbn('RightFoot'), (0.0, 0, -1))
    if arm_target is not None: reach_right(arm_target)
    else:
        aim(pbn('RightArm'), pbn('RightForeArm'), (-0.12, -0.05, -1)); aim(pbn('RightForeArm'), pbn('RightHand'), (-0.10, -0.12, -1))
    curl_hands(arm_target is not None)

def reach_right(hand_target, pole=V((0.0, 0.5, -1.0))):
    a_, f_, h_ = pbn('RightArm'), pbn('RightForeArm'), pbn('RightHand')
    s = wp(a_); L1 = (wp(f_) - s).length; L2 = (wp(h_) - wp(f_)).length
    d = V(hand_target) - s; dist = min(d.length, (L1 + L2) * 0.999); dn = d.normalized()
    x = (L1 ** 2 - L2 ** 2 + dist ** 2) / (2 * dist); hgt = math.sqrt(max(0, L1 ** 2 - x ** 2))
    pv = (pole - pole.dot(dn) * dn).normalized()
    elbow = s + dn * x + pv * hgt
    aim(a_, f_, elbow - s); aim(f_, h_, s + dn * dist - elbow)

def curl_hands(right_grip):
    for side in ('Left', 'Right'):
        for fn in ('Index', 'Middle', 'Ring', 'Pinky'):
            for k, ang in ((1, 55), (2, 70), (3, 55)):
                b = PB[f'mixamorig:{side}Hand{fn}{k}']
                a = math.radians(ang if (side == 'Left' or right_grip) else ang * 0.5)
                b.rotation_quaternion = Quaternion((0, 0, 1), a if side == 'Left' else -a)
    bpy.context.view_layer.update()

def nlerp(a, b, t): return V(a).lerp(V(b), t).normalized()
def pose_fallen(tilt, kneel, arm_up):
    """tilt 0..1: 0 = em pe, 1 = deitado de costas (cabeca em +Y nativo)."""
    reset_pose(); bpy.context.view_layer.update()
    th = tilt * math.radians(90)
    ups = V((0, math.sin(th), math.cos(th)))
    aim(pbn('Spine'), pbn('Spine1'), ups); aim(pbn('Spine1'), pbn('Spine2'), nlerp((0, 0, 1), (0, 1, 0.05), tilt))
    aim(pbn('Spine2'), pbn('Neck'), nlerp((0, 0, 1), (0, 1, 0.12), tilt))
    aim(pbn('Neck'), pbn('Head'), nlerp((0, 0, 1), (0, 0.75, 0.66), min(1.0, tilt * 1.15)))
    k = kneel
    # perna esquerda (+X): quase estendida; direita (-X): joelho dobrado
    aim(pbn('LeftUpLeg'), pbn('LeftLeg'), nlerp((0.03, 0, -1), (0.14, -0.96, 0.18 + 0.2 * k), tilt))
    aim(pbn('LeftLeg'), pbn('LeftFoot'), nlerp((0.0, 0, -1), (0.14, -0.96, -0.10 + 0.1 * k), tilt))
    aim(pbn('RightUpLeg'), pbn('RightLeg'), nlerp((-0.03, 0, -1), (-0.14, -0.72, 0.55 + 0.3 * k), tilt))
    aim(pbn('RightLeg'), pbn('RightFoot'), nlerp((0.0, 0, -1), (-0.10, 0.30 + 0.2 * k, -0.90), tilt))
    aim(pbn('LeftArm'), pbn('LeftForeArm'), nlerp((0.12, -0.05, -1), (0.92, 0.15, -0.30), tilt)); aim(pbn('LeftForeArm'), pbn('LeftHand'), nlerp((0.10, -0.12, -1), (0.95, 0.20, -0.20), tilt))
    a = arm_up
    aim(pbn('RightArm'), pbn('RightForeArm'), nlerp((-0.12, -0.05, -1), (-0.30, 0.15, 0.94), a))
    aim(pbn('RightForeArm'), pbn('RightHand'), nlerp((-0.10, -0.12, -1), (-0.10, -0.05, 0.99), a))
    curl_hands(True)

def snap_to_floor():
    dg = bpy.context.evaluated_depsgraph_get()
    zmin = 1e9
    for o in MESHES:
        ev = o.evaluated_get(dg); me = ev.to_mesh()
        mw = ev.matrix_world
        for v in me.vertices:
            z = (mw @ v.co).z
            if z < zmin: zmin = z
        ev.to_mesh_clear()
    return zmin

def apply_follow():
    bpy.context.view_layer.update()
    for o, bone, rest_arm in BONE_FOLLOW:
        b = PB[bone]
        delta = b.matrix @ b.bone.matrix_local.inverted()      # delta no espaco da armature
        o.matrix_world = ARM.matrix_world @ delta @ rest_arm

# mancha escura no peito (segue Spine2)
STAIN = sph('stain', 0.075, (0, 0, 0), M_BLOOD, None, (1.0, 0.25, 1.15), seg=24)
_p = V((0.01, -0.105, 1.31))      # peito frente (nativo), logo acima do esterno
STAIN.location = _p; follow(STAIN, 'mixamorig:Spine2', mw_of(STAIN))
STAIN2 = sph('stain2', 0.035, (0, 0, 0), M_BLOOD, None, (1.0, 0.3, 1.3), seg=16)
STAIN2.location = _p + V(0.045, 0.0, -0.075); follow(STAIN2, 'mixamorig:Spine2', mw_of(STAIN2))
# ================================================================ Parte D: cenario, planos, render
ZR = 1.65
RC = V(0.135, 1.09, ZR); RR = 1.0
PHE = math.radians(-61); PHS = math.radians(241)
def ring_pt(ph): return RC + V(RR * math.cos(ph), RR * math.sin(ph), 0)
P_E = ring_pt(PHE); P_S = ring_pt(PHS)
T_E = V(-math.sin(PHE), math.cos(PHE), 0); T_S = V(-math.sin(PHS), math.cos(PHS), 0)
N_OUT = V(math.cos(PHE), math.sin(PHE), 0)
Zv = V(0, 0, 1)
def eb(a, b, c): return P_E + T_E * a + N_OUT * b + Zv * c

# tubo anel (maior parte da cena)
ring_path = [ring_pt(PHE + (PHS - PHE) * i / 520) for i in range(521)]
RING_OBJS, RING_FR = make_tube('ring', ring_path, 0.0225, 0.0185, ncirc=40)

# anel menor do set A (mesmo vao, escala 0.5 em torno do centro do vao)
RSC = 0.7
MG = ring_pt(math.radians(-90))
def sc_pt(p): return MG + (p - MG) * RSC
P_EA = sc_pt(P_E)
def ebA(a, b, c): return P_EA + T_E * a + N_OUT * b + Zv * c
ringA_path = [sc_pt(p) for p in ring_path]
RINGA_OBJS, _ = make_tube('ringA', ringA_path, 0.0275, 0.0225, ncirc=44)
# tubo do plano 14 (vertical, curva p/ a esquerda no topo; parede externa = direita)
R14 = 0.9; TH0, TH1 = -0.50, 0.60
def p14(th): return V(-R14 + R14 * math.cos(th), 0, R14 * math.sin(th))
path14 = [p14(TH0 + (TH1 - TH0) * i / 400) for i in range(401)]
TUBE14, FR14 = make_tube('t14', path14, 0.0225, 0.0185, ncirc=44, n0=V(0, -1, 0), liner=(math.pi / 2, 3 * math.pi / 2))
T14_OBJS = TUBE14
BG14.scale = (3.0, 3.0, 1.0); BG14.rotation_euler = (math.pi / 2, 0, 0); BG14.location = (-0.4, 0.16, 0.2)
bpy.data.materials['bg14'].node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value = 0.9

p6 = [V(0.95, 0.10, 1.70), V(0.95, -0.7, 1.71), V(0.93, -1.8, 1.72), V(0.9, -3.2, 1.73)]
TUBE6, _ = make_tube('t6', catmull(p6, 60), 0.0225, 0.0185, ncirc=32)
# bala principal (A) e bala 14
BULLET_A = make_bullet('bulletA', scale=1.35); BULLET_14 = make_bullet('bullet14', scale=1.55)
# pistolas
GUN_A, _, _ = make_gun('gunA', True)
GUN_M, _, _ = make_gun('gunM', False)
GUN_A12, _, _ = make_gun('gunB', True, 1.0)
# clarao
FLASH_OBJS = []
fl = sph('fl_core', 0.014, (0, 0, 0), M_FLASH_IN, None); FLASH_OBJS.append(fl)
for k, sc_ in enumerate(((5.0, 0.35, 0.35), (0.35, 5.0, 0.35), (0.35, 0.35, 5.0), (3.5, 3.5, 0.3))):
    o = sph(f'fl_sp{k}', 0.012, (0, 0, 0), M_FLASH, None, sc_, seg=12); FLASH_OBJS.append(o)
fl_halo = sph('fl_halo', 0.04, (0, 0, 0), emission_mat('halo', (1.0, 0.40, 0.10), 5.0), None); FLASH_OBJS.append(fl_halo)
# faiscas
SPARKS = []
random.seed(9)
for i in range(34):
    o = sph(f'sp{i}', 0.00045 + random.random() * 0.0006, (0, 0, -9), M_SPARK, None, seg=8)
    SPARKS.append((o, random.random(), V(random.uniform(-0.6, 0.5), random.uniform(-0.8, 0.8), random.uniform(-0.2, 1.0)), random.random()))

def tree(o): return [o] + list(o.children_recursive)
def vis(objs, f):
    for o in objs:
        o.hide_render = not f; o.hide_viewport = not f

def group_all():
    return {
        'ring': RING_OBJS, 'ringA': RINGA_OBJS, 'gunA': tree(GUN_A), 'gunM': tree(GUN_M), 'gunB': tree(GUN_A12),
        'bulA': [BULLET_A], 'bul14': [BULLET_14], 't14': T14_OBJS + [BG14], 't6': TUBE6, 'sparks': [s[0] for s in SPARKS],
        'man': MESHES + FACE + [STAIN, STAIN2], 'flash': FLASH_OBJS, 'floor': [FLOOR],
    }
GR = group_all()
def show(*names):
    for k, v in GR.items(): vis(v, k in names)

def place_gun(root, muzzle, fwd, roll=0.0, pitch=0.0):
    fwd = V(fwd).normalized()
    yaw = math.atan2(fwd.y, fwd.x)
    root.rotation_mode = 'XYZ'; root.rotation_euler = (roll, -pitch, yaw)
    root.location = muzzle

def place_flash(pos, fwd, k):
    k = max(k, 0.0)
    for o in FLASH_OBJS:
        o.location = V(pos); o.hide_render = (k < 0.02)
        o.scale = [s * (0.15 + k) for s in (1, 1, 1)] if o.name in ('fl_core', 'fl_halo') else o.scale
    FLASH_LO.location = V(pos)
    FLASH_L.energy = 900.0 * k * k + 1.0 if k > 0.02 else 0.0
    # espinhos: orientacao fixa, escala por k
    for o in FLASH_OBJS:
        if o.name.startswith('fl_sp'):
            o.scale = tuple(x * (0.2 + k) / 1.0 for x in [5.0, 0.35, 0.35][:3]) if False else o.scale
    for i, o in enumerate(FLASH_OBJS[1:5]):
        base = [(5.0, 0.35, 0.35), (0.35, 5.0, 0.35), (0.35, 0.35, 5.0), (3.5, 3.5, 0.3)][i]
        o.scale = tuple(b * (0.2 + k) for b in base)
        o.rotation_euler = (0, 0, math.atan2(V(fwd).y, V(fwd).x))

def flash_k(t, t0):
    d = t - t0
    if d < 0: return 0.0
    return math.exp(-d / 0.09) * (1.0 if d < 0.5 else 0.0)

# ---------------------------------------------------------------- homem: estado em pe (com arma) e caido
MAN_STATE = {}
def man_place(px=0.0, py=0.0, yaw=math.pi):
    ARM.rotation_mode = 'XYZ'; ARM.rotation_euler = (0, 0, yaw); ARM.location = (px, py, 0)

def man_standing_with_gun():
    if 'stand' in MAN_STATE: return
    ARM.rotation_euler = (0, 0, 0); ARM.location = (0, 0, 0); bpy.context.view_layer.update()
    # alvo (mundo final) = empunhadura da arma em P_M ; nativo = (-x,-y,z)
    muzzle = P_E - T_E * 0.09 + V(0, 0, 0.0)
    yawg = math.atan2(T_E.y, T_E.x)
    Rg = Matrix.Rotation(yawg, 3, 'Z')
    gripc = muzzle + Rg @ V(-0.105, 0.0, -0.065)
    dirh = V(0.45, 0.85, 0.15).normalized()
    wrist = gripc - dirh * 0.08
    for _ in range(2):
        pose_standing(V(-wrist.x, -wrist.y, wrist.z))
        hdir_native = (wp(pbn('RightHand')) - wp(pbn('RightForeArm'))).normalized()
        dirh = V(-hdir_native.x, -hdir_native.y, hdir_native.z)
        wrist = gripc - dirh * 0.08
    ARM.rotation_euler = (0, 0, math.pi); bpy.context.view_layer.update()
    # gun segue a mao direita: matriz de repouso = delta^-1 @ (arm^-1 @ gun_world)
    place_gun(GUN_M, muzzle, T_E); bpy.context.view_layer.update()
    b = PB['mixamorig:RightHand']
    delta = b.matrix @ b.bone.matrix_local.inverted()
    gw = GUN_M.matrix_world.copy()
    Mf = Matrix.LocRotScale(V(0, 0, 0), Euler((0, 0, math.pi)), ARM.scale)
    BONE_FOLLOW.append([GUN_M, 'mixamorig:RightHand', delta.inverted() @ Mf.inverted() @ gw])
    MAN_STATE['stand'] = True

def man_pose(kind, tilt=0.0, kneel=0.0, arm_up=0.0, px=0.0, py=0.0):
    if 'stand' not in MAN_STATE: man_standing_with_gun(); MAN_STATE['last'] = None
    if 'stand' not in MAN_STATE: man_standing_with_gun(); MAN_STATE['last'] = None
    if 'stand' not in MAN_STATE: man_standing_with_gun(); MAN_STATE['last'] = None
    if 'stand' not in MAN_STATE: man_standing_with_gun(); MAN_STATE['last'] = None
    if 'stand' not in MAN_STATE: man_standing_with_gun(); MAN_STATE['last'] = None
    if 'stand' not in MAN_STATE: man_standing_with_gun(); MAN_STATE['last'] = None
    if 'stand' not in MAN_STATE: man_standing_with_gun(); MAN_STATE['last'] = None
    key = (kind, round(tilt, 3), round(kneel, 3), round(arm_up, 3), px, py)
    if MAN_STATE.get('last') == key: return
    MAN_STATE['last'] = key
    ARM.rotation_euler = (0, 0, 0); ARM.location = (0, 0, 0); bpy.context.view_layer.update()
    if kind == 'stand':
        gripc = (P_E - T_E * 0.09) + Matrix.Rotation(math.atan2(T_E.y, T_E.x), 3, 'Z') @ V(-0.105, 0.0, -0.065)
        dirh = V(0.45, 0.85, 0.15).normalized(); wrist = gripc - dirh * 0.08
        for _ in range(2):
            pose_standing(V(-wrist.x, -wrist.y, wrist.z))
            hn = (wp(pbn('RightHand')) - wp(pbn('RightForeArm'))).normalized()
            dirh = V(-hn.x, -hn.y, hn.z); wrist = gripc - dirh * 0.08
        man_place(0, 0, math.pi)
    else:
        pose_fallen(tilt, kneel, arm_up)
        # cai de costas: cabeca em -Y nativo? (nativo ele olha -Y, costas +Y); gira p/ o mundo final
        man_place(px, py, math.pi)
    bpy.context.view_layer.update()
    zmin = snap_to_floor(); ARM.location.z -= zmin
    apply_follow()

# ---------------------------------------------------------------- planos (inicio, fim)
PLANS = [(1, 0.0, 0.4), (2, 0.4, 4.3), (3, 4.3, 4.7), (4, 4.7, 5.3), (5, 5.3, 7.0), (6, 7.0, 7.3), (7, 7.3, 8.4), (8, 8.4, 8.9),
         (9, 8.9, 10.85), (10, 10.85, 11.95), (11, 11.95, 13.0), (12, 13.0, 14.0), (13, 14.0, 14.3), (14, 14.3, 20.35)]
def plan_of(t):
    for p, a, b in PLANS:
        if a - 1e-6 <= t < b: return p, a, b
    return PLANS[-1]

def cam_shot(pos0, tgt0, pos1, tgt1, lens0, lens1, u, roll=0.0, fstop=None, focus=None, ez=None):
    e = ease(u) if ez is None else ez(u)
    pos = lerpv(pos0, pos1, e); tgt = lerpv(tgt0, tgt1, e)
    set_cam(pos, tgt, lerp(lens0, lens1, e), roll, focus, fstop)
    return pos, tgt

def set_world(floor_on=True, grid=1.0, glass=0.0, bright=1.0):
    set_grid_on(M_FLOOR, grid); set_glass(M_TUBE_OUT, glass); set_glass(M_TUBE_IN, glass)

SETA = [False]
def bullet_in_ring(s, t_off=0.0):
    """bala a 's' metros dentro do tubo a partir da boca E."""
    ph = PHE + s / (RR * (RSC if SETA[0] else 1.0))
    p = ring_pt(ph); p = sc_pt(p) if SETA[0] else p; T = V(-math.sin(ph), math.cos(ph), 0)
    BULLET_A.location = p; BULLET_A.rotation_mode = 'QUATERNION'
    BULLET_A.rotation_quaternion = V(0, 0, 1).rotation_difference(T)

# arrasta (s ao longo da bala em 14)
def v14(t):
    if t < 17.2: return 0.060
    if t < 19.2: return 0.060 * (1 - smooth((t - 17.2) / 2.0))
    return 0.0
S14 = {}
def s14_at(t):
    if 'tab' not in S14:
        tab = [0.0]; dt = 0.01; tt = 14.3
        while tt < 20.4 + dt:
            tab.append(tab[-1] + v14(tt) * dt); tt += dt
        S14['tab'] = tab
    tab = S14['tab']; x = (t - 14.3) / 0.01; i = max(0, min(int(x), len(tab) - 2)); f = x - i
    return lerp(tab[i], tab[i + 1], f)

def stage(t):
    p, a, b = plan_of(t); u = clamp01((t - a) / (b - a))
    show()   # esconde tudo
    LK.hide_render = False
    FLASH_L.energy = 0.0
    CAM_D.dof.use_dof = False
    if p in (1, 2, 3, 4, 5, 12, 13):
        SETA[0] = True
        show('ringA', 'bulA', 'floor', 'flash', 'gunA' if p != 12 else 'gunB')
        set_world(glass=1.0 if p == 13 else 0.0, grid=0.35 if p <= 5 else 0.8)
        gun = GUN_A if p != 12 else GUN_A12
        hand_on = p in (1, 3, 12)
        # esconde mao quando nao deve aparecer
        for o in tree(gun):
            if '_hback' in o.name or '_web' in o.name or '_f0' in o.name or '_f1' in o.name or '_f2' in o.name or '_nail' in o.name or '_idx' in o.name or '_wrist' in o.name or '_wsph' in o.name or '_sleeve' in o.name or '_cuff' in o.name:
                o.hide_render = not hand_on
        # bala dentro da boca
        bullet_in_ring(0.016 + 0.006 * u, 0)
        if p in (1, 3):
            gpos = ebA(-0.10, 0.0, -0.030 - 0.01 * u); place_gun(gun, gpos, T_E, 0.0, math.radians(2))
            f0 = flash_k(t, a)
            place_flash(gpos + T_E * 0.012, T_E, f0 * 0.5)
            pos, tg = cam_shot(ebA(-0.17, 0.19, 0.17), ebA(-0.02, -0.02, -0.075), ebA(-0.165, 0.19, 0.17), ebA(-0.015, -0.02, -0.075), 24, 24, u)
        elif p in (2, 4):
            gpos = ebA(-0.10, -0.02, 0.17); place_gun(gun, gpos, T_E, 0.0, math.radians(-3))
            place_flash(gpos, T_E, 0.0)
            pos, tg = cam_shot(ebA(-0.17, 0.19, 0.17), ebA(-0.02, -0.02, -0.075), ebA(-0.165, 0.19, 0.17), ebA(-0.015, -0.02, -0.075), 24, 24, u * (1 if p == 2 else 0.2))
        elif p == 5:
            gpos = ebA(-0.10, -0.02, 0.17); place_gun(gun, gpos, T_E, 0.0, math.radians(-3))
            place_flash(gpos, T_E, 0.0)
            pos, tg = cam_shot(ebA(-0.17, 0.19, 0.17), ebA(-0.02, -0.02, -0.075), ebA(-0.07, 0.085, 0.075), ebA(0.0, 0.0, -0.04), 24, 24, u, ez=lambda x: x * x * (3 - 2 * x))
        elif p == 12:
            gpos = ebA(-0.10, 0.0, -0.03); place_gun(gun, gpos, T_E, 0.0, math.radians(8))
            place_flash(gpos, T_E, 0.0)
            pos, tg = cam_shot(ebA(-0.24, 0.22, 0.12), ebA(-0.02, -0.03, -0.05), ebA(-0.23, 0.21, 0.12), ebA(-0.01, -0.03, -0.05), 26, 26, u, fstop=5.0, focus=0.36)
        else:  # 13: ponta do tubo de vidro fume, close angulado
            place_gun(gun, ebA(-9, 0, 0), T_E); place_flash(P_EA, T_E, 0.0); place_flash(P_EA, T_E, 0.0)
            pos, tg = cam_shot(ebA(-0.09, 0.07, 0.07), ebA(0.03, 0.0, 0.0), ebA(-0.085, 0.07, 0.065), ebA(0.03, 0.0, 0.0), 40, 40, u, roll=math.radians(18), fstop=3.2, focus=0.14)
        rig_lights(pos, tg, max(0.2, (V(tg) - V(pos)).length), 1.0, 1.0, 1.0, 0.3)
        return
    if p in (6, 7, 8, 9, 10, 11):
        SETA[0] = False
        show('ring', 'man', 'gunM', 'floor', 'flash', 'bulA')
        set_world(glass=0.0, grid=1.0)
        if p == 11:
            show('man', 'floor', 'gunM', 'flash')
            tilt = 0.62 + 0.38 * smooth(u * 2.0); kneel = 0.9 - 0.7 * smooth(u * 1.6); arm_up = 0.6 + 0.4 * smooth(u)
            man_pose('fall', tilt, kneel, arm_up, 0.0, 0.0)
            cc = V(0, -0.85, 0.30)
            ang = lerp(-0.2, 1.0, ease(u)) + math.pi / 2
            pos = cc + V(math.cos(ang) * 1.45, math.sin(ang) * 1.45, 1.35)
            pos, tg = cam_shot(pos, cc, pos, cc, 30, 30, 0.0, fstop=6.0, focus=2.0)
            rig_lights(pos, tg, 1.7, 1.0, 1.0, 0.25, 0.1)
            return
        man_pose('stand'); bullet_in_ring(0.030, 0)
        if p == 6:
            show('man', 'floor', 't6')
            pos, tg = cam_shot(V(-0.95, 0.06, 1.70), V(0.0, -0.16, 1.69), V(-0.90, 0.06, 1.70), V(0.0, -0.16, 1.69), 50, 50, u, fstop=4.0, focus=0.95)
            rig_lights(pos, tg, 0.9, 1.0, 1.0, 0.6)
        elif p == 7:
            pos, tg = cam_shot(V(-0.48, -0.62, 1.77), V(-0.14, 0.30, 1.69), V(-0.43, -0.56, 1.77), V(-0.13, 0.30, 1.69), 30, 30, u)
            rig_lights(pos, tg, 1.1, 1.0, 1.0, 1.0)
        elif p == 8:
            pos, tg = cam_shot(V(2.2, -1.4, 1.1), V(3.5, 2.5, 0.0), V(-0.2, 0.7, 2.45), V(-0.2, 0.7, 0.0), 28, 30, u, roll=lerp(0.0, -math.pi / 2, smooth(u)))
            rig_lights(pos, tg, 3.0, 1.0, 1.0, 1.0)
        elif p == 9:
            ctop = V(-0.20, 0.70, 2.45)
            pos, tg = cam_shot(ctop, V(-0.20, 0.70, 0.0), ctop + V(0, 0, -0.3), V(-0.20, 0.70, 0.0), 30, 30, u, roll=-math.pi / 2)
            f9 = flash_k(t, 10.5)
            place_flash(P_E - T_E * 0.09 + V(0, 0, 0.0), T_E, f9)
            rig_lights(pos, tg, 5.0, 1.0, 1.0, 1.0)
        elif p == 10:
            pos, tg = cam_shot(V(0.14, -0.95, 1.52), V(-0.05, 0.0, 1.42), V(0.10, -0.90, 1.52), V(-0.05, 0.0, 1.42), 30, 30, u)
            rig_lights(pos, tg, 1.6, 1.0, 1.0, 1.0)
        return
    # plano 14
    show('t14', 'bul14', 'sparks', 'floor')
    FLOOR.hide_render = True
    set_glass(M_TUBE_OUT, 1.0); set_glass(M_TUBE_IN, 1.0)
    sc_ = s14_at(t); sb = 0.30 + sc_ * 1.0
    thb = TH0 + (sb) / R14; pb_ = p14(thb)
    outw = V(math.cos(thb), 0, math.sin(thb)); Tb = V(-math.sin(thb), 0, math.cos(thb))
    bp = pb_ + outw * (0.0185 - 0.0078 - 0.0006)
    BULLET_14.location = bp; BULLET_14.rotation_mode = 'QUATERNION'
    BULLET_14.rotation_quaternion = V(0, 0, 1).rotation_difference(Tb)
    BULLET_14.location = bp - Tb * 0.0097        # centro do corpo
    uu = (t - 14.3) / 6.0
    dcam = lerp(0.098, 0.064, ease(uu))
    # camera segue a bala (mantem ela a ~32% do topo, perto da borda direita)
    ctr = pb_ + Tb * 0.013 - outw * 0.0
    cpos = V(ctr.x - outw.x * 0.001, -dcam, ctr.z - 0.0)
    ctgt = V(ctr.x, 0.0, ctr.z)
    set_cam(cpos, ctgt, 50, roll=math.radians(-4), fstop=3.2, focus=dcam)
    # faiscas 17.5 - 18.2 saindo do contato (atras da base), em coords locais tubo
    base = BULLET_14.location - Tb * 0.004 + outw * 0.0075
    for o, tj, vel, ph in [(s[0], s[1], s[2], s[3]) for s in SPARKS]:
        t0s = 17.5 + 0.7 * tj; age = t - t0s
        if 0 <= age < 0.45:
            pos_s = base + (outw * (vel.x * 0.5) + Tb * (-0.04 + vel.z * 0.06) + V(0, vel.y, 0) * 0.3) * 0.02 * age * 10
            pos_s = pos_s + V(0, 0, -0.012) * age * age
            o.location = pos_s; o.scale = [max(0.05, 1 - age / 0.45)] * 3; o.hide_render = False
        else: o.hide_render = True
    # luzes proprias do macro
    keyp = V(ctgt.x - 0.10, -0.20, ctgt.z + 0.12)
    rig_lights(cpos, ctgt, 0.12, 0.5, 0.6, 0.6, 0.6)

# ---------------------------------------------------------------- render
def setup_render():
    sc.render.engine = 'CYCLES'
    cy = sc.cycles; cy.device = 'GPU'
    prefs = bpy.context.preferences.addons['cycles'].preferences
    prefs.compute_device_type = 'CUDA'; prefs.get_devices()
    for d in prefs.devices: d.use = (d.type == 'CUDA')
    cy.samples = int(os.environ.get('SAMPLES', 48))
    cy.use_adaptive_sampling = True; cy.adaptive_threshold = 0.02
    cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'
    cy.max_bounces = 10; cy.glossy_bounces = 6; cy.transmission_bounces = 8; cy.transparent_max_bounces = 8
    cy.diffuse_bounces = 2; cy.sample_clamp_indirect = 6.0; cy.sample_clamp_direct = 40.0
    cy.caustics_reflective = False; cy.caustics_refractive = False
    sc.render.use_motion_blur = False
    sc.render.resolution_x = int(os.environ.get('RX', 810)); sc.render.resolution_y = int(os.environ.get('RY', 1440)); sc.render.resolution_percentage = 100
    sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGB'
    sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'; sc.view_settings.exposure = 0.0
setup_render()

KEYT = {1: 0.15, 2: 2.0, 3: 4.45, 4: 5.0, 5: 6.4, 6: 7.15, 7: 7.8, 8: 8.65, 9: 9.8, 10: 11.4, 11: 12.5, 12: 13.5, 13: 14.15, 14: 16.5}
if MODE == 'still':
    outd = os.environ.get('OUTD', f'{J}/stills'); os.makedirs(outd, exist_ok=True)
    for a_ in argv[1:]:
        camov = None
        if a_.startswith('c:'):
            parts_ = a_.split(':'); _, pl, cp, ct, ln = parts_[:5]; rl = float(parts_[5]) if len(parts_) > 5 else 0.0; tt = KEYT[int(pl)]; tag = 'dbg_' + pl + '_' + str(len(os.listdir(outd)))
            camov = (V(*[float(x) for x in cp.split(',')]), V(*[float(x) for x in ct.split(',')]), float(ln), rl)
        elif a_.startswith('t'):
            tt = float(a_[1:]); tag = a_
        else:
            tt = KEYT[int(a_)]; tag = f'p{int(a_):02d}'
        t0_ = time.time(); stage(tt)
        if camov: set_cam(camov[0], camov[1], camov[2], camov[3]); rig_lights(camov[0], camov[1], max(0.25, (camov[1] - camov[0]).length), 1, 1, 1, 0.3)
        sc.render.filepath = f'{outd}/{tag}.png'; bpy.ops.render.render(write_still=True)
        print('STILL', tag, tt, round(time.time() - t0_, 1), flush=True)
elif MODE == 'render':
    a_, b_ = int(argv[1]), int(argv[2]); outd = f'{J}/frames'; os.makedirs(outd, exist_ok=True)
    for f in range(a_, b_ + 1):
        out = f'{outd}/f_{f:04d}.png'
        if os.path.exists(out): continue
        t0_ = time.time()
        if plan_of(f / FPS)[0] == 8:
            for k_ in (0, 1, 2):
                stage((f + (k_ - 1) * 0.30) / FPS); sc.render.filepath = f'{outd}/s_{f:04d}_{k_}.png'; bpy.ops.render.render(write_still=True)
            import shutil
            open(out, 'wb').close()    # marcador; combinado depois por ffmpeg
        else:
            stage(f / FPS)
            sc.render.filepath = out; bpy.ops.render.render(write_still=True)
        print('FRAME', f, round(time.time() - t0_, 1), flush=True)
elif MODE == 'build':
    bpy.ops.wm.save_as_mainfile(filepath=f'{J}/bala3d.blend'); print('BUILD OK')
if MODE == 'dbgman':
    stage(11.4)
    print('GUNM', GUN_M.matrix_world.translation, 'ARM', ARM.location, ARM.rotation_euler, 'muzzle target', P_E - T_E * 0.09)
    print('RHAND', ARM.matrix_world @ PB['mixamorig:RightHand'].head, 'Rshoulder', ARM.matrix_world @ PB['mixamorig:RightArm'].head)
    print('P_E', P_E, 'P_S', P_S)
