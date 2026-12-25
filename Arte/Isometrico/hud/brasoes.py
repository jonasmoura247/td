"""Recorta do proprio jogo as cabecas, bandeiras e unidades de cada raca, em pixel de 2x."""
import numpy as np
from PIL import Image
R = "C:/Users/Jonas/Desktop/Projetos/Jogos/TD/td-visual-novo/TD/Assets/Sprites/"
def encolhe(im, alt, cores=48):
    k = alt / im.height; a = np.array(im.convert("RGBA")).astype(np.float32); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    fora = a[..., 3] < 128; perto = fora.copy()
    for _ in range(7): p = perto.copy(); p[1:] |= perto[:-1]; p[:-1] |= perto[1:]; p[:, 1:] |= perto[:, :-1]; p[:, :-1] |= perto[:, 1:]; perto = p
    a[perto & (g > 1.6 * np.maximum(r, b)) & (g > 110), 3] = 0; a[..., :3] *= a[..., 3:] / 255; L = round(im.width * k)
    s = np.stack([np.array(Image.fromarray(a[..., c]).resize((L, alt), Image.BOX)) for c in range(4)], -1); al = s[..., 3]
    rgb = np.clip(s[..., :3] * 255 / np.maximum(al, 1)[..., None], 0, 255).astype(np.uint8); return Image.fromarray(np.dstack([np.array(Image.fromarray(rgb).quantize(cores).convert("RGB")), np.where(al > 127, 255, 0).astype(np.uint8)]))
def abre(f): im = Image.open(R + f).convert("RGBA"); return im.crop(im.getbbox())
RACAS = dict(goblin=("Goblin", "Goblin", "BadeiraGoblin", 205, (30, 0, 190, 108)), humano=("Humanos", "Humano", "BandeiraHumano", 142, (66, 0, 146, 86)), elfo=("Elfos", "Elfo", "BandeiraElfo", 128, (34, 0, 218, 120)), anao=("Anoes", "Anao", "BandeiraAnao", 146, (74, 0, 188, 82)))
if __name__ == "__main__":
    S = Image.new("RGB", (1500, 900), (90, 100, 110)); y = 5
    for r, (t, q, bd, larg, cx) in RACAS.items():
        im = abre(f"HUD/HudTorres{t}.png"); e = encolhe(im.crop((0, 0, larg, im.height)), 74); d = encolhe(im.crop((im.width - larg, 0, im.width, im.height)), 74); c = abre(f"HUD/Reliquias{q}Hud.png").crop(cx); c = encolhe(c, round(c.height * .56))
        b = encolhe(abre(f"Bandeiras/{bd}.png") if __import__("os").path.exists(R + f"Bandeiras/{bd}.png") else None, 150)
        x = 5
        for n, i in (("e", e), ("d", d), ("c", c), ("b", b)): i.save(f"b_{r}_{n}.png"); j = i.resize((i.width * 2, i.height * 2), 0).crop((0, 0, 400, 215)); S.paste(j, (x, y), j); x += j.width + 20; print(r, n, i.size)
        y += 222
    S.save("ver_b.png")
