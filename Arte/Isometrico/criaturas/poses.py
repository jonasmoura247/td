import random
from base import *
g_ = random.Random(3)
def leque(c, rx, ry, a0, a1, n, desce, abre=1.0):
    P = []
    for i in range(n):
        a = math.radians(a0 + (a1 - a0) * i / max(1, n - 1)); P.append(((c[0] + rx * math.cos(a), c[1] + ry * math.sin(a), c[2] + g_.uniform(-.02, .02)), (math.cos(a) * abre, math.sin(a) * abre, -desce + g_.uniform(-.15, .15))))
    return P
r = math.radians
def pose(**g):
    for n, o in J.items():
        a = g.get(n, (0, 0, 0)); o.rotation_euler = (r(a[0]), r(-a[1]), r(a[2]))     # (abrir, para a frente, girar)
    J["raiz"].location = Vector((g.get("dx", 0), 0, .66 + g.get("dz", 0)))
def sola(cx, jo):
    """altura mais baixa do pe com a coxa em cx e o joelho dobrado jo"""
    c, d = r(cx), r(cx - jo); q = lambda x, z, a: (x * math.cos(a) - z * math.sin(a), x * math.sin(a) + z * math.cos(a))
    _, z1 = q(0, -.28, c); return min(.62 + z1 + q(x, -.34, d)[1] for x in (-.10, .24))
def pernas(ce, je, cd, jd, lean=0): return dict(coxae=(0, ce, 0), canelae=(0, -je, 0), coxad=(0, cd, 0), canelad=(0, -jd, 0), dz=-min(sola(ce, je), sola(cd, jd)))
A = {}
W = []
for i in range(8):
    q = 2 * math.pi * i / 8; S, C = math.sin(q), math.cos(q)
    W.append(dict(pernas(32 * S, 6 + 42 * max(0, C), -32 * S, 6 + 42 * max(0, -C)), raiz=(0, 0, 0), tronco=(3 * C, -7, -9 * S), cabeca=(0, 5, 7 * S), ombroe=(10, -30 * S, 0), cotove=(0, 22 + 10 * max(0, -S), 0), ombrod=(-12, 22 * S + 6, 0), cotovd=(0, 32, 0), maod=(0, 18, 0)))
A["andar"] = W
#        ombro cot  punho lean giro bracoE passo dx
T = [(20, 34, 22, -4, 0, 10, 0, 0), (75, 60, 10, 4, -10, 25, 6, -.05), (130, 62, -12, 11, -16, 40, 10, -.10), (150, 58, -8, 14, -18, 45, 12, -.12), (152, 56, -6, 14, -18, 45, 12, -.12),
     (112, 26, -40, -2, 0, 10, -4, .04), (66, 8, -62, -20, 14, -30, -16, .14), (52, 6, -62, -26, 16, -38, -18, .16), (52, 6, -60, -25, 15, -36, -18, .16), (36, 22, -20, -14, 7, -12, -9, .08)]
A["atacar"] = [dict(pernas(-p + 4, 8 + abs(p) * .5, p + 4, 8 + abs(p) * .5), dx=dx, tronco=(0, le, g), cabeca=(0, -le * .6, -g * .6), ombrod=(-14, o, 0), cotovd=(0, c, 0), maod=(0, m, 0), ombroe=(12, b, 0), cotove=(0, 30, 0)) for o, c, m, le, g, b, p, dx in T]
A["parado"] = [dict(pernas(5, 8, -3, 6), tronco=(0, -3 - 1.5 * math.sin(2 * math.pi * i / 6), 0), cabeca=(0, 2 * math.sin(2 * math.pi * i / 6 - .8), 0), ombroe=(10 + 2 * math.sin(2 * math.pi * i / 6), 6, 0), cotove=(0, 22, 0), ombrod=(-12 - 2 * math.sin(2 * math.pi * i / 6), 8, 0), cotovd=(0, 34, 0), maod=(0, 18, 0)) for i in range(6)]
A["morrer"] = [dict(raiz=(0, a, 0), dz=z, dx=-x, tronco=(0, 8, 0), cabeca=(0, h, 0), ombroe=(10 + a * .6, 20 + a * .3, 0), cotove=(0, 20, 0), ombrod=(-10 - a * .7, 10 + a * .3, 0), cotovd=(0, 20, 0), maod=(0, 10, 0), coxae=(8, k, 0), coxad=(-8, k * .6, 0), canelae=(0, -k, 0), canelad=(0, -k * .7, 0))
               for a, z, x, h, k in ((8, -.02, .03, 15, 5), (22, -.06, .1, 20, 12), (42, -.14, .22, 10, 20), (66, -.25, .36, 0, 26), (84, -.34, .45, -5, 22), (90, -.36, .47, -8, 14), (89, -.35, .47, -6, 12), (90, -.36, .47, -8, 10))]
