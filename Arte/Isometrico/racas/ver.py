import numpy as np, sys
from PIL import Image
from pintar_cena import pintar, textura, viz
def cena(n):
    P = np.load(f"dados/{n}.npz")["a"]; im = pintar(P, False, textura, .16, False); par = P[..., 1]; c = (par >= 100) & (par < 200); b = np.zeros_like(c)
    for dy, dx in ((0, 1), (0, -1), (-1, 0)): b |= viz(c, dy, dx, False)
    b &= ~c; im[b] = (18, 12, 34, 255); return im, c | b
if __name__ == "__main__":
    for n in sys.argv[1:]: Image.fromarray(cena(n)[0]).convert("RGB").crop((540, 60, 1380, 900)).save(f"ver_{n}.png")
