"""Poses-chave desenhadas para cada acao. (tempo, mudancas em relacao a base); a curva 'dura' segura a pose e solta rapido, como em animacao feita a mao."""
import math
from goblin import BASE
def mis(a, b, t): return tuple(x + (y - x) * t for x, y in zip(a, b)) if isinstance(a, tuple) else (a + (b - a) * t if isinstance(a, (int, float)) and isinstance(b, (int, float)) else a)
suave = lambda t: t * t * (3 - 2 * t); sai = lambda t: 1 - (1 - t) ** 3; entra = lambda t: t ** 3; reta = lambda t: t
def segue(ch, t):
    for (t0, a, _), (t1, b, c) in zip(ch, ch[1:]):
        if t <= t1: u = c((t - t0) / (t1 - t0)); return {k: mis(a[k], b[k], u) if k in a and k in b else a.get(k, b.get(k)) for k in a | b} | {k: a[k] for k in ("cara", "rastro", "troca", "cot") if k in a}
    return dict(ch[-1][1])
P = lambda **k: BASE | k
S = math.sin; TAU = 2 * math.pi
def parado(t):                                                      # guarda baixa, balanco nos joelhos
    f = t * TAU; b = S(f); return P(hy=-12.6 + b * .9, incl=9 + b * 1.5, comp=10.6 + S(f - .6) * .5, cy=S(f - .9) * .7 + .3, cx=2, pf=(8, 0), pp=(-7, 0), mf=(12, -17 + S(f - .8) * 1.4), mp=(-10 + S(f - 1.2) * .8, -11 + S(f - .9) * 1.4), faca=-28 + S(f - 1.3) * 7, orelha=S(f - 1.5) * 9, cara="pisca" if .60 < t < .68 else "")
def correr(t):
    f = t * TAU
    def pe(f):                                                      # apoio reto no chao, volta alta
        u = (f / TAU) % 1
        if u < .45: return (11 - 23 * u / .45, 0.), (-14 if u < .06 else 0) + max(0, u - .3) * 170
        v = (u - .45) / .55; return (-12 + 23 * suave(v), -9.5 * S(math.pi * v) ** .9), 45 * (1 - v) ** 1.2 - 18 * v
    (a, aa), (b, ba) = pe(f), pe(f + math.pi); s = math.cos(f + .5)
    return P(hy=-13.6 - abs(S(f + .75)) * 2.6, incl=21, comp=10.8, cx=4, cy=1.2 + S(2 * f) * .8, pf=a, af=aa, pp=b, ap=ba, mf=(8 - 9 * s, -17 - 2 * abs(s)), mp=(-3 + 10 * s, -15 - 2.5 * abs(s)), faca=-52 + 34 * s, orelha=-22 + S(2 * f) * 13)
A0 = parado(0)
CH_ATACAR = [
 (.00, A0, suave),
 (.16, P(hx=-4, hy=-8.5, incl=26, comp=9.2, cx=4, cy=2.5, pf=(8, 0), pp=(-9, 0), mf=(12, -9), mp=(-15, -14), faca=165, orelha=22), sai),                                          # encolhe
 (.24, P(hx=-5, hy=-7.8, incl=29, comp=8.8, cx=4, cy=3, pf=(8, 0), pp=(-9, 0), mf=(12, -8), mp=(-16, -14), faca=172, orelha=26, cara="grito"), suave),
 (.32, P(hx=4, hy=-16, incl=20, comp=12.6, cx=2, pf=(3, -7), af=40, pp=(-9, -2), ap=58, mf=(15, -26), mp=(-8, -36), faca=-130, orelha=-34, cara="grito", y=-10, x=12), sai),     # estica e salta
 (.42, P(hx=2, hy=-15, incl=-8, comp=11.5, cx=0, cy=-1, pf=(8, -7), af=-12, pp=(-5, -4), ap=30, mf=(14, -23), mp=(-11, -40), faca=-160, orelha=4, cara="grito", y=-20, x=26), reta),  # topo, faca atras da cabeca
 (.47, P(hx=3, hy=-12, incl=34, comp=10.5, cx=5, cy=2, pf=(9, -2), pp=(-8, -5), ap=40, mf=(6, -10), mp=(17, -14), faca=28, orelha=-30, cara="grito", y=-6, x=37, cot=1, rastro=(3, -24, 33, -128, 30, 13)), entra),
 (.52, P(hx=3, hy=-8, incl=42, comp=9.4, cx=6, cy=4, pf=(12, 0), pp=(-10, 0), ap=14, mf=(3, -8), mp=(13, -5), faca=74, orelha=26, cara="grito", x=40, cot=1, rastro=(3, -22, 32, -40, 78, 9)), sai),   # impacto
 (.66, P(hx=3, hy=-8.6, incl=38, comp=9.6, cx=6, cy=3.4, pf=(12, 0), pp=(-10, 0), ap=10, mf=(3, -9), mp=(12, -5), faca=80, orelha=14, x=40, cot=1), sai),                          # segura
 (.78, P(hx=-1, hy=-15, incl=-6, comp=11.8, pf=(6, -6), af=-16, pp=(-4, -4), ap=18, mf=(14, -20), mp=(-9, -19), faca=-10, orelha=-16, y=-9, x=20), suave),                          # pulo para tras
 (.88, P(hx=-2, hy=-9.6, incl=17, comp=9.8, cx=3, cy=1.6, pf=(8, 0), pp=(-9, 0), mf=(13, -14), mp=(-11, -9), faca=-20, orelha=20, x=0), entra),
 (1.0, A0, suave)]
CH_MORRER = [
 (.00, A0, suave),
 (.10, P(hx=-4, hy=-13, incl=-20, comp=11, cx=-3, cy=-1, pf=(8, 0), pp=(-7, 0), mf=(14, -24), mp=(-6, -25), faca=-70, orelha=-26, cara="dor", x=-3), sai),
 (.30, P(hx=-3, hy=-12, incl=-12, comp=10.6, cx=-1, cy=0, pf=(8, 0), pp=(-7, 0), mf=(8, -13), mp=(-8, -10), faca=40, orelha=16, cara="dor", x=-5), suave),
 (.50, P(hx=-3, hy=-7, incl=14, comp=10.2, cx=2, cy=2, pf=(3, 0), pp=(-9, 0), ap=30, mf=(9, -7), mp=(-9, -4), faca=70, orelha=26, cara="dor", x=-5), entra),
 (.64, P(hx=-3, hy=-6.4, incl=22, comp=10, cx=3, cy=3, pf=(3, 0), pp=(-10, 0), ap=40, mf=(10, -4), mp=(-9, -3), faca=78, orelha=30, cara="pisca", x=-5), suave),
 (.80, P(hx=-4, hy=-4.6, incl=72, comp=9.6, cx=7, cy=10, pf=(-8, -.5), af=70, pp=(-14, -.5), ap=80, mf=(17, -2), mp=(-6, -2), faca=12, orelha=-20, cara="pisca", x=-5), entra),
 (.88, P(hx=-4, hy=-4.8, incl=70, comp=9.8, cx=7, cy=9, pf=(-8, -.5), af=70, pp=(-14, -.5), ap=80, mf=(17, -2), mp=(-6, -2), faca=10, orelha=8, cara="pisca", x=-5), sai),
 (1.0, P(hx=-4, hy=-4.6, incl=72, comp=9.6, cx=7, cy=10, pf=(-8, -.5), af=70, pp=(-14, -.5), ap=80, mf=(17, -2), mp=(-6, -2), faca=12, orelha=20, cara="pisca", x=-5), suave)]
DUR = dict(parado=1.1, correr=.56, atacar=1.5, morrer=1.6)
def pose(n, t): return dict(parado=parado, correr=correr, atacar=lambda t: segue(CH_ATACAR, t), morrer=lambda t: segue(CH_MORRER, t))[n](t)
