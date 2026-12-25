"""12 castelos + sombra no chao (so os pixels que mudam) + campo sem castelo."""
import numpy as np, sys
from concurrent.futures import ProcessPoolExecutor as PP
from PIL import Image
from ver import cena
from pintar_cena import pintar, textura, viz
X0, Y0, X1, Y1 = 480, 10, 1640, 950
def um(n):
    im, c = cena(n); ch = np.array(Image.open("chao.png")); k = im.copy(); k[~c] = 0; s = im.copy(); s[c | (im == ch).all(-1)] = 0; f = np.ones(c.shape, bool); f[Y0:Y1, X0:X1] = 0
    fora = (f & ((k[..., 3] > 0) | (s[..., 3] > 0))).sum(); Image.fromarray(k[Y0:Y1, X0:X1]).save(f"cast_{n}.png", optimize=True); Image.fromarray(s[Y0:Y1, X0:X1]).save(f"som_{n}.png", optimize=True); return n, int(c.sum()), int(fora)
if __name__ == "__main__":
    Image.fromarray(cena("chao0")[0]).save("chao.png")
    P = np.load("dados/campo0.npz")["a"]; im = pintar(P, False, textura, .16, False); par = P[..., 1]; o = np.zeros(par.shape, bool); d = par >= 200
    for dy, dx in ((0, 1), (0, -1), (-1, 0), (1, 0)): o |= viz(d, dy, dx, False) & (viz(P[..., 2], dy, dx, 999) < P[..., 2])
    im[o & (par < 200)] = (18, 12, 34, 255); Image.fromarray(im).convert("RGB").save("campo.png", optimize=True)
    with PP(4) as p: [print(*q) for q in p.map(um, [r + str(e) for r in ("goblin", "humano", "elfo", "anao") for e in range(3)])]
