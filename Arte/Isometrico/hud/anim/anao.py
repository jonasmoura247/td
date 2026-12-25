"""Anao confere a peca: antebraco + mao + tenaz + ferro giram juntos no cotovelo; todo o resto e a arte original."""
from boneco import *
import math
O = cena("anao"); M = chefe("anao"); f6 = lambda *P: poli(*[(400 + x / 6, 180 + y / 6) for x, y in P])
corte = f6((992, 655), (998, 622), (1050, 580), (1120, 553), (1200, 558), (1264, 620), (1268, 660), (1252, 692), (1250, 792), (1385, 772), (1408, 865), (1258, 924), (1252, 975), (1170, 1024), (1040, 1030), (900, 1038), (855, 1052), (805, 1092), (750, 1078), (620, 1124), (275, 1172), (258, 1135), (400, 1092), (590, 1056), (690, 1026), (716, 978), (790, 952), (852, 962), (1000, 896), (972, 880), (982, 838), (1026, 800), (1026, 760), (1000, 700)) & ~f6((762, 1002), (796, 1000), (796, 1026), (772, 1026)) & ~f6((1264, 866), (1340, 838), (1412, 800), (1412, 846), (1345, 850), (1264, 882))
antebraco = peca(O, corte)
def limpo():
    p = O.copy(); p[280:330] = O[280:330, 557][:, None]; p[330:357] = O[330:357, 614][:, None]           # parede
    r = (X >= 617) & (Y >= 305) & (Y < 334); p[r] = O[336, X[0]][X[r]]                                       # pilastra
    s = (X < 555) & (Y >= 325) & (Y < 357); p[s] = O[np.minimum(Y, 349), X - 50][s]; p[325:356, 555] = hx("0b0a10")      # saia
    t = Y >= 354; p[t] = O[Y, 561][t]; g = (Y >= 359); p[g] = hx("6b6664"); b = f6((90, 1125), (240, 1105), (330, 1075), (560, 1066), (760, 1085), (920, 1105), (760, 1135), (620, 1175), (330, 1180), (180, 1150)); p[b] = O[365, 452]
    c = O.copy(); m = cresce(corte, 2) & ~(~corte & (Y < 292)) | (X > 622) & (X < 638) & (Y > 304) & (Y < 335); c[m] = p[m]; k = b & (Y > 356) & (c[..., 0] > 180); c[k] = (c[k] * .72 + np.array(hx("6b6664")) * .28).astype(np.uint8)
    q = f6((300, 1150), (420, 1115), (620, 1085), (640, 1100), (430, 1145), (300, 1165)); c[q] = hx("ff9a4a"); return c
F0 = limpo(); C = (587, 279)
def ergue(g):
    t = F0.copy(); a = math.radians(g); osso(t, antebraco, C, (C[0], C[1] + 60), C, (C[0] - 60 * math.sin(a), C[1] + 60 * math.cos(a))); return t
def respira(dy): t = O.copy(); cola(t, estica(peca(O, M), dy, 325, 355)); t[Y >= 356] = O[Y >= 356]; return t
def pousa(): t = O.copy(); k = (Y > 356) & (Y < 382) & (X > 410) & (X < 556) & (O[..., 0].astype(int) - O[..., 2] > 90); t[k] = np.minimum(255, t[k].astype(int) + (20, 45, 30)); return t
P = dict(a=O, a2=respira(-1), l1=ergue(2), l2=ergue(6), l3=ergue(10), l4=ergue(13), l5=ergue(11.5), d=pousa())
SEQ = [("a", 500), ("a2", 700), ("a", 400), ("l1", 80), ("l2", 80), ("l3", 90), ("l4", 900), ("l5", 100), ("l4", 100), ("l5", 100), ("l4", 1000), ("l3", 100), ("l2", 90), ("l1", 80), ("d", 160)]
if __name__ == "__main__": Image.fromarray(np.vstack([np.hstack([P[k][80:400, 320:680] for k in l]) for l in (("a", "l2"), ("l4", "d"))])).resize((1440, 1280), 0).save("z_anao.png")
