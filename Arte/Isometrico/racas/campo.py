import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sys, os, random; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
from base import *
import base; base.QMAX = .010
est, out = sys.argv[sys.argv.index("--") + 1:]; est = int(est); out = os.path.abspath(out); limpar(); g = random.Random(5)
H = 3.0
malha([(-40, -40, 0), (40, -40, 0), (40, 40, 0), (-40, 40, 0)], [(0, 1, 2, 3)], "grama", 1, liso=False)
def cai(chance): x = g.random(); return x < chance * est          # parte que ja caiu neste estado
def entulho(x, y, n, r, mat="pedra"):
    for _ in range(n):
        a, d, s, t = g.random() * 6.28, g.random() * r, .18 + g.random() * .3, g.random() * 90
        if est: caixa((x + math.cos(a) * d, y + math.sin(a) * d, s * .35), (s, s * .8, s * .7), mat, 100 + g.randrange(3), rot=("Z", t))
# ---- enfeites do campo (sorteio proprio: iguais nos tres estados)
g = random.Random(11); D = []
import bmesh
def folhas(c, r, n, comp, parte, mat="folha"):               # copa: miolo + folhas pontudas viradas para fora
    elipse(c, (r * .86, r * .86, r * .74), mat, parte, None, None, 10, 7); P = []
    for k in range(n):
        z = 1 - 1.75 * (k + .5) / n; a = k * 2.39996 + g.random() * .5; q = math.sqrt(max(0, 1 - z * z)); d = (q * math.cos(a), q * math.sin(a), z)
        P.append(((c[0] + d[0] * r * .8, c[1] + d[1] * r * .8, c[2] + d[2] * r * .7), (d[0], d[1], d[2] * .7 - .35 + g.uniform(-.2, .2))))
    tufos(P, comp, comp * .42, mat, parte)
def lasca(c, r, parte, mat="rocha", n=13):                      # pedra facetada
    bm = bmesh.new()
    for _ in range(n): d = Vector((g.gauss(0, 1), g.gauss(0, 1), g.gauss(0, 1))).normalized(); bm.verts.new((c[0] + d.x * r[0], c[1] + d.y * r[1], max(-.05, c[2] + d.z * r[2])))
    bmesh.ops.convex_hull(bm, input=bm.verts); bm.verts.index_update(); vs = [v.co.copy() for v in bm.verts]; fs = [tuple(v.index for v in f.verts) for f in bm.faces]; bm.free(); malha(vs, fs, mat, parte, None, False)
def arvore(x, y, e, i):
    torno((x, y, 0), (x + .08, y, 1.7 * e), [(0, .36 * e), (.12, .25 * e), (.5, .18 * e), (1, .15 * e)], "tronco", 200 + i, None, 8, liso=False)
    for k in range(5): a = k * 1.256 + g.random(); torno((x + .12 * math.cos(a), y + .12 * math.sin(a), .22 * e), (x + .62 * e * math.cos(a), y + .62 * e * math.sin(a), -.03), [(0, .13 * e), (1, .03)], "tronco", 200 + i, None, 6)
    folhas((x, y, 2.55 * e), .78 * e, 80, .30, 300 + i * 10)
    for k in range(7): a = k * .8976 + g.random() * .4; d = .74 * e; folhas((x + d * math.cos(a), y + d * math.sin(a), (1.72 + .42 * (k % 2) + g.random() * .15) * e), (.46 + g.random() * .12) * e, 46, .27, 301 + i * 10 + k)
def pedra(x, y, e, i):
    for k in range(5): a = k * 1.3 + g.random(); d = (0 if k == 0 else .52) * e; r = (.52 if k == 0 else g.uniform(.22, .36)) * e; lasca((x + d * math.cos(a), y + d * math.sin(a), r * .5), (r, r * .85, r * (1.35 if k == 0 else 1)), 300 + i * 10 + k)
    folhas((x + .5 * e, y - .5 * e, .05), .16, 14, .22, 200 + i, "capim")
def moita(x, y, e, i):
    for k in range(4): r = g.uniform(.27, .40) * e; a = k * 1.57 + g.random(); folhas((x + .36 * e * math.cos(a), y + .36 * e * math.sin(a), r * .6), r, 30, .23, 300 + i * 10 + k)
def samambaia(x, y, e, i):
    P = [((x, y, .04), (math.cos(k * .7), math.sin(k * .7), .45 + .5 * (k % 3))) for k in range(16)]; tufos(P, .62 * e, .085, "capim", 200 + i)
    if i % 2: tufos([((x + g.uniform(-.3, .3), y + g.uniform(-.3, .3), .42 + g.random() * .2), (0, 0, 1)) for _ in range(6)], .12, .06, "flor", 300 + i * 10)
def estacas(x, y, e, i):
    for k in range(4): d = (k - 1.5) * .34; s = 1 if x > 0 else -1; torno((x + d * .7, y + d * .7, 0), (x + d * .7 + s * .25, y + d * .7 - s * .1, 1.1 * e + .15 * (k % 2)), [(0, .10), (.78, .10), (1, .01)], "madeira", 300 + i * 10 + k, None, 7, liso=False)
    capsula((x - .5, y - .5, .5), (x + .5, y + .5, .55), .05, .05, "couro", 200 + i)
def poste(x, y, e, i):
    torno((x, y, 0), (x, y, 1.35), [(0, .10), (1, .075)], "madeira", 200 + i, None, 7, liso=False); torno((x, y, 1.3), (x, y, 1.55), [(0, .08), (.3, .17), (1, .21)], "aco", 300 + i * 10, None, 8, liso=False); lasca((x, y, .08), (.26, .24, .16), 301 + i * 10)
L = [("a", -7, -6, 1.25), ("a", -5.2, -8.6, 1.1), ("a", -9, -4, 1.1), ("a", 6.5, 7, 1.25), ("a", 9, 4.6, 1.1), ("a", 4.4, 9.2, 1.15), ("a", -5.5, 5, 1.0), ("a", -4.4, 7.2, 1.1), ("a", -7.4, 4, 1.1), ("a", -8, -8.6, 1.3), ("a", 8.6, 8, 1.2), ("a", -6.5, 6.8, 1.2),
     ("r", 5, 5.4, 1.2), ("r", -4.8, -4.6, 1.1), ("r", 5.6, -5.2, 1.0), ("r", 9.5, -3, 1.4), ("r", 3, -9.6, 1.4), ("m", 6.8, -4, 1.1), ("m", 4, -7, 1.1), ("m", -3.6, -6.3, 1.0), ("m", 6.4, 3.4, 1.0), ("m", 7.6, -7.4, 1.3), ("m", 9.8, -5.4, 1.2), ("m", 5.2, -9.8, 1.3), ("m", -5.4, -3, .9), ("m", 3, 5.4, .9),
     ("f", 5.2, -6.6, 1.1), ("f", 7.9, -5.6, 1.2), ("f", 6.4, -8.8, 1.2), ("f", 8.6, -2.6, 1), ("f", 2.6, -8.2, 1), ("f", 5.4, 4.2, 1), ("f", -4.2, -5.4, 1), ("f", -3, 5, 1), ("e", 6.2, -2.3, 1), ("e", 2.3, -6.2, 1), ("e", 8, 2.4, 1), ("e", -2.4, -8, 1), ("p", 4.9, -1.9, 1), ("p", 1.9, -4.9, 1), ("p", 4.9, 2.0, 1), ("p", -2.0, -4.9, 1)]
g = random.Random(21); n_ = 0                                  # mata em volta, fora das estradas e do castelo
while len(L) < 92 and n_ < 9000:
    n_ += 1; x, y = g.uniform(-21, 21), g.uniform(-21, 21); a, b = (x + y) * 24.04, (x - y) * 12.02
    if abs(a) > 500 or not -285 < b < 262 or min(abs(x), abs(y)) < 2.5 or max(abs(x), abs(y)) < 8.6: continue
    longe = max(abs(a) / 480, abs(b) / 270); t = g.choices("amrf", (5 if longe > .72 and b < 170 else .5, 3, 1.6, 3))[0]
    if any(math.hypot(x - u, y - w) < (2.5 if t == q == "a" else 1.7) for q, u, w, _ in L): continue
    L.append((t, round(x, 2), round(y, 2), round(g.uniform(1, 1.3), 2)))
g = random.Random(11)
for i, (t, x, y, e) in enumerate(L): dict(a=arvore, r=pedra, m=moita, f=samambaia, e=estacas, p=poste)[t](x, y, e, i)
M = estudio(960 * E, 540 * E, 480 * E, 290 * E); P = passes(M, os.path.join(out, f"campo{est}.exr")); np.savez_compressed(os.path.join(out, f"campo{est}.npz"), a=P)
print("PRONTO cena", est)
