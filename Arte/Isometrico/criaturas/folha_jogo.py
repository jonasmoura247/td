"""Junta os quadros de cada monstro numa folha unica para o jogo do prototipo."""
import pickle, json, sys, numpy as np
from PIL import Image
ANIMS = (("andar", 8), ("atacar", 10), ("morrer", 8)); Q = {}; W = 2048
for b in "lobo esqueleto zumbi rato aranha".split():
    it = []; c = 0
    for n, k in ANIMS:
        L = pickle.load(open(f"jogo/{b}_{n}.pkl", "rb")); assert len(L) == 8 * k, (b, n, len(L)); assert not any(x[5] for x in L), ("cortado", b, n)
        for d, i, a, ox, oy, _ in L: assert set(np.unique(a[..., 3])) <= {0, 255}; it.append((d, c + i, a, ox, oy))
        c += k
    it.sort(key=lambda t: -t[2].shape[0]); x = y = h = 0; R = [[None] * c for _ in range(8)]; P = []
    for d, k, a, ox, oy in it:
        if x + a.shape[1] > W: x = 0; y += h; h = 0
        h = max(h, a.shape[0]); R[d][k] = [x, y, a.shape[1], a.shape[0], ox, oy]; P.append((x, y, a)); x += a.shape[1]
    S = np.zeros((y + h, W, 4), np.uint8)
    for x, y, a in P: S[y:y + a.shape[0], x:x + a.shape[1]] = a
    Image.fromarray(S).save(f"../hud/m_{b}.png", optimize=True); Q[b] = R; print(b, S.shape, "altura andando", -min(r[5] for r in (R[d][0] for d in range(8))))
    # conferencia: 4 direcoes x quadros escolhidos
    sel = [0, 2, 4, 6, 8, 11, 13, 14, 16, 18, 20, 22, 25]; T = Image.new("RGB", (len(sel) * 190, 4 * 180), (96, 110, 80))
    for l, d in enumerate((0, 2, 4, 6)):
        for m, k in enumerate(sel): q = R[d][k]; im = Image.fromarray(S[q[1]:q[1] + q[3], q[0]:q[0] + q[2]]); T.paste(im, (m * 190 + 95 + q[4], l * 180 + 125 + q[5]), im)
    T.save(f"jogo/confere_{b}.png")
json.dump(Q, open("../hud/quadros.json", "w"))
