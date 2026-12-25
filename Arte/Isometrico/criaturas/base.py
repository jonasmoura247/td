"""Formas simples + camera isometrica 2:1 + passes (id, local, luz) ja reduzidos para a grade de pixels."""
import bpy, math, os, sys
import numpy as np
from mathutils import Vector, Matrix
E = 2                                  # densidade: 2 = pixel com metade do tamanho
PPU = int(os.environ.get('PPU', 70)); K = 4 if PPU > 50 else 6                         # pixels por unidade; amostras por lado de cada pixel
MAT = {n: i + 1 for i, n in enumerate("pele peleesc couro pano malha aco fio osso olho boca madeira pedra pedraesc telha porta bandeira janela terra grama folha tronco rocha flor cogumelo cobre pelo cabelo vermelho pintura unha capim lobo lobo2 mino mino2 golem runa lava quitina quitina2 lona ferrugem gente zumbi ogro tigre tigreb rato formiga formiga2 palha azul roxo creme verde cinza preto loiro ruivo castanho branco verdecab pena asa cristal azulluz verdeluz larluz neve gelo areia cinzas carne pedrao".split())}
def limpar():
    bpy.ops.wm.read_factory_settings(use_empty=True)
QMAX = .03; J = {}; PECAS = []; PELE = []
def junta(nome, pivo, pai=None):
    o = bpy.data.objects.new(nome, None); bpy.context.collection.objects.link(o)
    o["piv"] = pivo; o.location = Vector(pivo) - (Vector(J[pai]["piv"]) if pai else Vector())
    if pai: o.parent = J[pai]
    J[nome] = o; return o
def marcar(me, cod, rest, por_canto=False):
    """grava em cada face o material/parte e em cada canto a posicao de repouso (a textura nao escorrega quando o corpo dobra)"""
    c = me.color_attributes.new("cor", "FLOAT_COLOR", "CORNER"); q = me.attributes.new("rest", "FLOAT_VECTOR", "CORNER"); n = len(me.loops)
    lt = np.empty(len(me.polygons), np.int64); me.polygons.foreach_get("loop_total", lt); a = np.zeros((n, 4), np.float32); a[:, 3] = 1; a[:, :2] = np.repeat(np.array(cod, np.float32).reshape(-1, 2), lt, 0); c.data.foreach_set("color", a.ravel())
    if por_canto: r = np.asarray(rest, np.float32)
    else: vi = np.empty(n, np.int64); me.loops.foreach_get("vertex_index", vi); r = np.array([tuple(v) for v in rest], np.float32)[vi]
    q.data.foreach_set("vector", r.ravel())
def refazer(vs, fs, voxel, suave):
    """funde volumes que se atravessam em uma superficie unica e alisa as emendas"""
    me = bpy.data.meshes.new("t"); me.from_pydata([tuple(v) for v in vs], [], fs); import bmesh
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new("t", me); bpy.context.collection.objects.link(o); m = o.modifiers.new("r", "REMESH"); m.mode = "VOXEL"; m.voxel_size = voxel
    if suave: s = o.modifiers.new("s", "SMOOTH"); s.factor = .5; s.iterations = suave
    ev = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); x = ev.to_mesh(); V = np.empty(len(x.vertices) * 3, np.float32); x.vertices.foreach_get("co", V); N = np.empty(len(V), np.float32); x.vertices.foreach_get("normal", N); F = [tuple(p.vertices) for p in x.polygons]
    ev.to_mesh_clear(); bpy.data.objects.remove(o); return V.reshape(-1, 3), F, N.reshape(-1, 3)
def relevo(V, N, amp, esc, s=0):
    from mathutils import noise
    return V + N * np.array([noise.fractal(Vector(v) * esc + Vector((s, s * 1.7, 3)), 1.0, 2.0, 3) for v in V.tolist()], np.float32)[:, None] * amp
GRUPOS = [("pele",), ("mino", "mino2"), ("lobo", "lobo2"), ("quitina", "quitina2"), ("tigre", "tigreb"), ("formiga", "formiga2")] + [(n,) for n in "gente zumbi ogro rato azul roxo creme verde cinza preto lona vermelho couro".split()]
def polir(voxel=.0125 if PPU > 50 else .016, suave=1):
    """as pecas organicas viram uma pele so, presa ao esqueleto por pesos suaves"""
    from mathutils.bvhtree import BVHTree
    pai = {n: next((k for k, o in J.items() if o is J[n].parent), None) for n in J}
    for g in GRUPOS:
        P = [p for p in PECAS if p[1] in g and p[4]]
        if not P: continue
        vs, fs, dono = [], [], []; por = {}
        for ob, mat, parte, jn, _ in P:
            pv = Vector(J[jn]["piv"]); b = len(vs); v = [x.co + pv for x in ob.data.vertices]; f = [tuple(q.vertices) for q in ob.data.polygons]; vs += v; fs += [tuple(i + b for i in q) for q in f]; dono += [(MAT[mat], parte)] * len(f)
            a = por.setdefault(jn, ([], [])); c = len(a[0]); a[0].extend(v); a[1].extend(tuple(i + c for i in q) for q in f); bpy.data.objects.remove(ob)
        V, F, N = refazer(vs, fs, voxel, suave); V = relevo(V, N, .004, 5); tudo = BVHTree.FromPolygons(vs, fs); jn = list(por); D = np.empty((len(V), len(jn)), np.float32)
        for j, n in enumerate(jn): t = BVHTree.FromPolygons(*por[n]); D[:, j] = [t.find_nearest(Vector(v))[3] for v in V.tolist()]
        perto = D.argmin(1); viz = np.array([[a == b or pai[a] == b or pai[b] == a for b in jn] for a in jn]); w = np.exp(-(D - D.min(1, keepdims=True)) / .035) * viz[perto]; w[w < .04] = 0; w /= w.sum(1, keepdims=True)
        me = bpy.data.meshes.new("pele"); me.from_pydata(V.tolist(), [], F); cod, rest = [], []; piv = np.array([tuple(J[n]["piv"]) for n in jn], np.float32)
        for q in F: c = sum((Vector(V[i]) for i in q), Vector()) / len(q); cod.append(dono[tudo.find_nearest(c)[2]]); p = piv[perto[q[0]]]; rest.extend(V[i] - p for i in q)
        for q in me.polygons: q.use_smooth = True
        marcar(me, cod, rest, True); o = bpy.data.objects.new("pele", me); bpy.context.collection.objects.link(o); PELE.append((me, jn, V, w, piv)); print("pele unica", g[0], len(V), "pontos")
def dobrar():
    bpy.context.view_layer.update()
    for me, jn, V, w, piv in PELE:
        S = np.zeros_like(V)
        for j, n in enumerate(jn): M = np.array(J[n].matrix_world, np.float32); S += w[:, j:j + 1] * ((V - piv[j]) @ M[:3, :3].T + M[:3, 3])
        me.vertices.foreach_set("co", S.ravel()); me.update()
def malha(verts, faces, mat, parte, pai=None, liso=True, quina=0):
    pv = Vector(J[pai]["piv"]) if pai else Vector()
    me = bpy.data.meshes.new("m"); me.from_pydata([tuple(Vector(v) - pv) for v in verts], [], faces)
    import bmesh
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    for f in me.polygons: f.use_smooth = liso
    ob = bpy.data.objects.new("o", me); bpy.context.collection.objects.link(ob)
    marcar(me, [(MAT[mat], parte)] * len(me.polygons), [v.co for v in me.vertices]); PECAS.append((ob, mat, parte, pai, liso))
    if quina: b = ob.modifiers.new('b', 'BEVEL'); b.width = quina; b.segments = 2; b.limit_method = 'NONE'
    if pai: ob.parent = J[pai]
    return ob
QUADRO = .58                      # 1 = bola; menor = caixa de cantos chanfrados
sp = lambda x, p: math.copysign(abs(x) ** p, x)
def elipse(c, r, mat, parte, pai=None, rot=None, n=24, m=14):
    p = QUADRO if max(r) > .05 else 1; r = [q * (.95 if p < 1 else 1) for q in r]
    R = Matrix.Rotation(math.radians(rot[1]), 3, rot[0]) if rot else Matrix.Identity(3); vs = []
    for i in range(m + 1):
        a = math.pi * i / m
        for j in range(n):
            b = 2 * math.pi * j / n
            vs.append(Vector(c) + R @ Vector((r[0] * sp(math.sin(a), p) * sp(math.cos(b), p), r[1] * sp(math.sin(a), p) * sp(math.sin(b), p), r[2] * sp(math.cos(a), p))))
    return malha(vs, [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(m) for j in range(n)], mat, parte, pai)
def torno(a, b, perfil, mat, parte, pai=None, n=20, esc=(1, 1), liso=True, giro=0):
    """perfil [(t 0..1, raio)] do ponto a ao b"""
    a, b = Vector(a), Vector(b); e = (b - a).normalized(); u = Vector((1, 0, 0)) if abs(e.x) < .9 else Vector((0, 1, 0))
    u = (u - e * u.dot(e)).normalized(); w = e.cross(u); vs = []
    for t, r in perfil:
        for j in range(n):
            g = 2 * math.pi * j / n + giro; p = .72 if n >= 10 and r > .06 else 1; vs.append(a + (b - a) * t + u * sp(math.cos(g), p) * r * esc[0] + w * sp(math.sin(g), p) * r * esc[1])
    L = len(perfil); f = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(L - 1) for j in range(n)]
    return malha(vs, f + [tuple(range(n)), tuple(range((L - 1) * n, L * n))], mat, parte, pai, liso)
def capsula(a, b, r0, r1, mat, parte, pai=None):
    d = (Vector(b) - Vector(a)).length; p = []
    for i in range(6): t = math.pi / 2 * i / 5; p.append((-r0 * math.cos(t) / d, max(.004, r0 * math.sin(t))))
    for i in range(6): t = math.pi / 2 * i / 5; p.append((1 + r1 * math.sin(t) / d, max(.004, r1 * math.cos(t))))
    return torno(a, b, p, mat, parte, pai)
def caixa(c, t, mat, parte, pai=None, rot=None):
    R = Matrix.Rotation(math.radians(rot[1]), 3, rot[0]) if rot else Matrix.Identity(3)
    vs = [Vector(c) + R @ Vector((i * t[0] / 2, j * t[1] / 2, k * t[2] / 2)) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)]
    return malha(vs, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], mat, parte, pai, False, min(min(t) * .22, QMAX))
def prisma(pts, y0, y1, mat, parte, pai=None):
    """poligono em (x,z) extrudado em y"""
    n = len(pts); vs = [(x, y0, z) for x, z in pts] + [(x, y1, z) for x, z in pts]
    return malha(vs, [tuple(range(n)), tuple(range(n, 2 * n))] + [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)], mat, parte, pai, False, .012)
EL = math.radians(38); DIR = Vector((math.cos(EL) * .70711, -math.cos(EL) * .70711, math.sin(EL)))        # do alvo para a camera: 30 graus de altura, 45 de lado
TELA = []
def recorte():
    """retangulo da tela onde a criatura esta; o resto nao precisa ser renderizado"""
    w, h, ax, ay = TELA; P = [np.array([tuple(o.matrix_world @ Vector(c)) for c in o.bound_box]) for o in bpy.context.scene.objects if o.type == "MESH" and o.name[:4] != "pele"]
    for me, *_ in PELE: a = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get("co", a); P.append(a.reshape(-1, 3))
    x, y, z = np.concatenate(P).T; X = ax + (x + y) * .70711 * PPU; Y = ay + ((x - y) * .70711 * math.sin(EL) - z * math.cos(EL)) * PPU
    return max(0, int(X.min()) - 3), min(w, int(X.max()) + 4), max(0, int(Y.min()) - 3), min(h, int(Y.max()) + 4)
def estudio(w, h, ax, ay):
    """tela de w x h pixels; o ponto (0,0,0) do mundo cai no pixel (ax, ay)"""
    TELA[:] = [w, h, ax, ay]; s = bpy.context.scene; s.render.engine = "BLENDER_EEVEE"; s.render.film_transparent = True; s.view_settings.view_transform = "Raw"
    s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = w * K, h * K, 100; s.render.filter_size = .01
    s.render.image_settings.file_format = "OPEN_EXR"; s.render.image_settings.color_mode = "RGBA"; s.render.image_settings.color_depth = "32"; s.render.image_settings.exr_codec = "NONE"
    cam = bpy.data.cameras.new("c"); cam.type = "ORTHO"; cam.ortho_scale = max(w, h) / PPU; cam.clip_end = 200; co = bpy.data.objects.new("c", cam); s.collection.objects.link(co); s.camera = co
    q = DIR.to_track_quat("Z", "Y"); co.rotation_euler = q.to_euler(); R = q.to_matrix()
    co.location = DIR * 60 + R @ Vector(((w / 2 - ax) / PPU, (ay - h / 2) / PPU, 0))
    sol = bpy.data.lights.new("sol", "SUN"); sol.energy = 2.25; sol.angle = 0; so = bpy.data.objects.new("sol", sol); s.collection.objects.link(so)
    so.rotation_euler = (Vector((-.42, -.42, 0)) * .95 + Vector((.7, -.7, 0)) * .30 + Vector((0, 0, .85))).to_track_quat("Z", "Y").to_euler()
    s.world = bpy.data.worlds.new("w"); s.world.use_nodes = True; bg = s.world.node_tree.nodes["Background"]; bg.inputs[0].default_value = (1, 1, 1, 1); bg.inputs[1].default_value = .26
    M = {}
    for nome in ("id", "loc", "luz", "nor"):
        m = bpy.data.materials.new(nome); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); N, L = t.nodes.new, t.links.new; o = N("ShaderNodeOutputMaterial")
        if nome == "luz": d = N("ShaderNodeBsdfDiffuse"); d.inputs[0].default_value = (1, 1, 1, 1); L(d.outputs[0], o.inputs[0])
        else:
            e = N("ShaderNodeEmission"); L(e.outputs[0], o.inputs[0])
            if nome == "nor":
                a = N("ShaderNodeVectorMath"); a.inputs[1].default_value = (2, 2, 2); L(N("ShaderNodeNewGeometry").outputs["Normal"], a.inputs[0]); L(a.outputs[0], e.inputs[0])
            elif nome == "loc":                     # +50: emissao nao aceita numero negativo
                a = N("ShaderNodeVectorMath"); a.inputs[1].default_value = (50, 50, 50); at = N("ShaderNodeAttribute"); at.attribute_name = "rest"; L(at.outputs["Vector"], a.inputs[0]); L(a.outputs[0], e.inputs[0])
            else:
                i, z, sp, cb = N("ShaderNodeAttribute"), N("ShaderNodeCameraData"), N("ShaderNodeSeparateColor"), N("ShaderNodeCombineColor")
                i.attribute_name = "cor"; L(i.outputs["Color"], sp.inputs[0]); L(sp.outputs[0], cb.inputs[0]); L(sp.outputs[1], cb.inputs[1]); L(z.outputs["View Z Depth"], cb.inputs[2]); L(cb.outputs[0], e.inputs[0])
        M[nome] = m
    return M
def passes(M, tmp):
    if PECAS: polir(); PECAS.clear()
    dobrar(); w0, h0 = TELA[:2]; x0, x1, y0, y1 = recorte(); q = bpy.context.scene.render; q.use_border = q.use_crop_to_border = True; q.border_min_x, q.border_max_x, q.border_min_y, q.border_max_y = (x0 + .1) / w0, (x1 + .1) / w0, (h0 - y1 + .1) / h0, (h0 - y0 + .1) / h0
    s = bpy.context.scene; vl = bpy.context.view_layer; P = {}
    for nome, m in M.items():
        vl.material_override = m; s.eevee.taa_render_samples = 8 if nome == "luz" else 1
        s.render.filepath = tmp; bpy.ops.render.render(write_still=True)
        im = bpy.data.images.load(tmp); w, h = im.size; a = np.empty(w * h * 4, np.float32); im.pixels.foreach_get(a); bpy.data.images.remove(im)
        assert (w, h) == ((x1 - x0) * K, (y1 - y0) * K), (w, h, x0, x1, y0, y1)
        a = a.reshape(h, w, 4)[::-1]; P[nome] = a.reshape(h // K, K, w // K, K, 4).swapaxes(1, 2).reshape(h // K, w // K, K * K, 4)
    d = P["id"]; ok = d[..., 3] > .5; cod = np.where(ok, np.round(d[..., 0]) * 10000 + np.round(d[..., 1]), 0)
    peso = np.where(np.isin(cod // 1000, [MAT['olho'], MAT['verdeluz']]) | np.isin(cod % 1000, [203, 204]) & (cod > 0), 1.6, 1.0) * np.where(cod > 0, 1, .8); ganha = ((cod[..., None] == cod[..., None, :]) * peso[..., None, :]).sum(-1).argmax(-1); venc = np.take_along_axis(cod, ganha[..., None], -1); mm = (cod == venc)[..., None]; n = mm.sum(2)
    med = lambda x: (x * mm).sum(2) / n
    R = np.zeros((h0, w0, 10), np.float32); R[y0:y1, x0:x1] = np.concatenate([venc // 10000, venc % 10000, med(d[..., 2:3]), med(P["loc"][..., :3] - 50), med(P["luz"][..., :1]), med(P["nor"][..., :3] - 2)], -1); return R

def tufos(pontos, comp, r, mat, parte, pai=None):
    """pontos: [(posicao, direcao)]; mechas pontudas"""
    vs, fs = [], []
    for p, d in pontos:
        p, d = Vector(p), Vector(d).normalized(); u = d.orthogonal().normalized(); w = d.cross(u); b = len(vs)
        for k in range(4): a = k * math.pi / 2; vs.append(p + (u * math.cos(a) + w * math.sin(a) * .6) * r - d * r * .5)
        for k in range(4): a = k * math.pi / 2; vs.append(p + (u * math.cos(a) + w * math.sin(a) * .6) * r * .7 + d * comp * .5)
        vs.append(p + d * comp + Vector((0, 0, -comp * .12)))
        fs += [(b + k, b + (k + 1) % 4, b + 4 + (k + 1) % 4, b + 4 + k) for k in range(4)] + [(b + 4 + k, b + 4 + (k + 1) % 4, b + 8) for k in range(4)]
    return malha(vs, fs, mat, parte, pai, False)
