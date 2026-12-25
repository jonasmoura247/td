"""Chao, castelos, torres e fogo -> folhas png + json do ImportadorFolhaBlender. Uso: exporta_unity.py <Assets/Sprites/Isometrico>"""
import sys, json, numpy as np
from PIL import Image
from pintar_cena import pintar, textura
OUT = sys.argv[1]; PPU = 32; R = ("goblin", "humano", "elfo", "anao"); rgba = lambda p: np.array(Image.open(p).convert("RGBA"))
def junta(nome, it, W=2048, **extra):                         # it: (nome, imagem, pivoX, pivoY)
    T = []
    for n, a, px, py in it: q, p = np.where(a[..., 3] > 0); x0, x1, y0, y1 = p.min(), p.max() + 1, q.min(), q.max() + 1; T.append((n, a[y0:y1, x0:x1], px - x0, py - y0))
    x = y = 1; h = 0; P = [None] * len(T)
    for i in sorted(range(len(T)), key=lambda i: -T[i][1].shape[0]):
        a = T[i][1]
        if x + a.shape[1] + 1 > W: x = 1; y += h + 2; h = 0
        h = max(h, a.shape[0]); P[i] = (x, y); x += a.shape[1] + 2
    F = np.zeros((y + h + 1, W, 4), np.uint8); L = []; assert F.shape[0] <= 4096, F.shape
    for (n, a, px, py), (x, y) in zip(T, P): F[y:y + a.shape[0], x:x + a.shape[1]] = a; L.append(dict(nome=n, x=x, y=y, w=a.shape[1], h=a.shape[0], pivoX=float(px), pivoY=float(py)))
    Image.fromarray(F).save(f"{OUT}/{nome}.png", optimize=True); json.dump(dict(pixelsPorUnidade=PPU, sprites=L, **extra), open(f"{OUT}/{nome}.json", "w")); print(nome, F.shape, len(T))
def fogo():
    I = []
    for q in range(6):
        a = np.zeros((40, 48, 4), np.uint8)
        for i, (cor, w, h) in enumerate((((200, 52, 12), 5, 9), ((255, 138, 30), 4, 7), ((255, 208, 96), 2, 4))):
            for j in range(h): l = max(1, round(w * (1 - j / h))); X = 24 - l * 2 + (((q + j) % 3 - 1) * 2 if j > 2 else 0); Y = 34 - j * 2 - i * 2; a[Y:Y + 2, X:X + l * 4] = (*cor, 255)
        I.append((f"fogo_{q}", a, 24, 34))
    return I
if __name__ == "__main__":
    im = pintar(np.load("largo/chao0.npz")["a"], False, textura, .16, False); v = np.array(Image.open("chao.png")); print("chao largo", im.shape, "miolo igual", (im[40:1120, 340:2260] == v).all(-1).mean()); Image.fromarray(im).convert("RGB").save(f"{OUT}/ChaoIsometrico.png", optimize=True)
    junta("Castelos", [(f"{t}_{r}_{e}", rgba(f"{a}_{r}{e}.png"), 480, 570) for t, a in (("castelo", "cast"), ("sombra", "som")) for r in R for e in range(3)], 4096)
    junta("Torres", [(f"torre_{r}_{t}", rgba(f"t_{r}_{t}.png"), 100, 246) for r in R for t in ("besta", "fogo", "veneno")] + fogo())
