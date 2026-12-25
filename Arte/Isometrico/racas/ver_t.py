import numpy as np
from PIL import Image
from pintar_cena import pintar, textura, viz
F = Image.new("RGB", (3 * 400, 4 * 480), (72, 128, 72))
for j, r in enumerate(("goblin", "humano", "elfo", "anao")):
    for i, t in enumerate(("besta", "fogo", "veneno")):
        im = pintar(np.load(f"dados/t_{r}_{t}.npz")["a"], True, textura, .16, False); k = Image.fromarray(im); k.save(f"t_{r}_{t}.png"); q = k.crop((0, 40, 200, 280)).resize((400, 480), 0); F.paste(q, (i * 400, j * 480), q)
F.save("v2.png")
