"""Pecas de castelo e torre por raca."""
import sys, os, random, math; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
from base import *
import base; base.QMAX = .012
LADO = [(1, 0), (0, 1), (-1, 0), (0, -1)]
def P(k, f, l, z=0): c, s = LADO[k]; return (c * f - s * l, s * f + c * l, z)
def T(k, f, l, z): return (f, l, z) if k % 2 == 0 else (l, f, z)
def cone(a, b, r, mat, p, n=10, liso=False): return torno(a, b, [(0, r), (.7, r * .55), (1, .012)], mat, p, None, n, liso=liso)
def poste(a, b, r, mat, p, n=8): return torno(a, b, [(0, r), (1, r * .85)], mat, p, None, n, liso=False)
def estaca(x, y, h, r, p, g, mat="madeira"):
    dx, dy = g.uniform(-.05, .05), g.uniform(-.05, .05); return torno((x, y, 0), (x + dx, y + dy, h), [(0, r), (1 - .22 / h, r * .92), (1, .015)], mat, p, None, 7, liso=False)
def lasca(c, r, parte, mat, g, n=13):
    import bmesh
    bm = bmesh.new()
    for _ in range(n): d = Vector((g.gauss(0, 1), g.gauss(0, 1), g.gauss(0, 1))).normalized(); bm.verts.new((c[0] + d.x * r[0], c[1] + d.y * r[1], max(-.05, c[2] + d.z * r[2])))
    bmesh.ops.convex_hull(bm, input=bm.verts); bm.verts.index_update(); vs = [v.co.copy() for v in bm.verts]; fs = [tuple(v.index for v in f.verts) for f in bm.faces]; bm.free(); malha(vs, fs, mat, parte, None, False)
def telhado(a, topo, r, mat, p, n=20, N=8, curva=1.3, beiral=.06):
    """telhado em camadas; a -> topo pode ser torto"""
    a, topo = Vector(a), Vector(topo); R = lambda q: r * (1 - q) ** curva + .025
    for q in range(N): torno(a.lerp(topo, q / N), a.lerp(topo, (q + 1) / N + .012), [(0, R(q / N) + beiral * .8), (.14, R(q / N) + beiral), (1, R((q + 1) / N))], mat, p, None, n)
def folhas(c, r, n, comp, parte, g, mat="folha"):
    elipse(c, (r * .86, r * .86, r * .74), mat, parte, None, None, 10, 7); Q = []
    for k in range(n):
        z = 1 - 1.75 * (k + .5) / n; a = k * 2.39996 + g.random() * .5; q = math.sqrt(max(0, 1 - z * z)); d = (q * math.cos(a), q * math.sin(a), z)
        Q.append(((c[0] + d[0] * r * .8, c[1] + d[1] * r * .8, c[2] + d[2] * r * .7), (d[0], d[1], d[2] * .7 - .35 + g.uniform(-.2, .2))))
    tufos(Q, comp, comp * .42, mat, parte)
def cristal(c, h, r, p, mat="cristal"): x, y, z = c; return torno((x, y, z), (x, y, z + h), [(0, .02), (.35, r), (1, .012)], mat, p, None, 6, liso=False)
def caveira(c, r, p, giro=-45, chifre=True):
    """olha para (cos giro, sin giro)"""
    x, y, z = c; a = math.radians(giro); fx, fy = math.cos(a), math.sin(a); L = lambda f, l, h: (x + (fx * f - fy * l) * r, y + (fy * f + fx * l) * r, z + h * r)
    elipse(L(0, 0, .15), (r, r, r * .95), "osso", p); elipse(L(.45, 0, -.55), (r * .62, r * .62, r * .5), "osso", p); caixa(L(.62, 0, -.95), (r * .55, r * .8, r * .34), "osso", p + 1, None, ("Z", giro))
    for s in (-1, 1): elipse(L(.86, s * .38, .08), (r * .27, r * .27, r * .28), "boca", p + 2); elipse(L(1.02, s * .36, .06), (r * .09, r * .09, r * .10), "janela", p + 3)
    elipse(L(.98, 0, -.3), (r * .13, r * .13, r * .16), "boca", p + 2)
    for s in range(-2, 3): caixa(L(.92, s * .15, -.82), (r * .06, r * .03, r * .26), "boca", p + 2, None, ("Z", giro))
    if chifre:
        for s in (-1, 1): torno(L(0, s * .8, .4), L(.25, s * 1.6, .75), [(0, r * .27), (1, r * .2)], "osso", p + 4, None, 9); torno(L(.25, s * 1.6, .72), L(.45, s * 1.75, 1.7), [(0, r * .2), (.5, r * .13), (1, .01)], "osso", p + 4, None, 9)
def pano(c, l, h, giro, mat, p, simbolo=None, esp=.04):
    """estandarte rasgado em ponta, na parede; giro = para onde olha"""
    x, y, z = c; a = math.radians(giro); fx, fy = math.cos(a), math.sin(a); L = lambda f, w, q: (x + fx * f - fy * w, y + fy * f + fx * w, z + q)
    pts = [(-l / 2, 0), (l / 2, 0), (l / 2, -h * .85), (l / 4, -h * .72), (0, -h), (-l / 4, -h * .72), (-l / 2, -h * .85)]; n = 7
    malha([L(0, *q) for q in pts] + [L(esp, *q) for q in pts], [tuple(range(n)), tuple(range(n, 2 * n))] + [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)], mat, p, None, False)
    poste(L(esp, -l * .62, .02), L(esp, l * .62, .02), .03, "ouro" if mat == "azul" else "madeira", p + 1, 6)
    if simbolo: caixa(L(esp + .015, 0, -h * .36), (.03, l * .42, l * .42), simbolo, p + 2, None, ("Z", giro)) if simbolo != "losango" else malha([L(esp + .03, 0, -h * .16), L(esp + .03, l * .26, -h * .40), L(esp + .03, 0, -h * .64), L(esp + .03, -l * .26, -h * .40)], [(0, 1, 2, 3)], "ouro", p + 2, None, False)
