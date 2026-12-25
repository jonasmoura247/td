"""Gera todas as pecas de HUD das quatro racas em pecas/."""
import os, numpy as np
from PIL import Image
from temas import painel, casa, PINTA
from brasoes import encolhe, abre, R
TAM = dict(vida=(450, 116), ouro=(180, 116), onda=(476, 116), comandos=(264, 116), heroi=(360, 148), obra=(860, 172), reliq=(120, 440), dica=(640, 76), aviso=(600, 128), torre=(380, 356), pausa=(580, 480), best=(1420, 780), fim=(880, 580), escolha=(1640, 860), cartao=(350, 600))
UNI = dict(goblin=("Goblins/GoblinLanceiro", "Goblins/GoblinBruxo_01"), humano=("Humanos/HumanoArqueiro_01", "Humanos/HumanoMago_01"), elfo=("Elfos/ElfoLadino_01", "Elfos/ElfoHealer_01"), anao=("Anoes/AnaoGuerreiro_01", "Anoes/AnaoBucaneiro_01"))
BAND = dict(goblin="BadeiraGoblin", humano="BandeiraHumano", elfo="BandeiraElfo", anao="BandeiraAnao")
def mascara(r, im):
    a = np.array(im); H, W = a.shape[:2]; y, x = np.mgrid[:H, :W]; c = a[..., :3].astype(int)
    if r == "goblin": k = (y < 21) & (abs(x - 47) < 37) | (((x - 47) / 27) ** 2 + ((y - 32) / 28) ** 2 < 1)
    elif r == "humano": k = ((x - 22) / 22.5) ** 2 + ((y - 22) / 26) ** 2 < 1
    elif r == "elfo": k = (y < 26) & (c[..., 1] >= c[..., 0] - 4) | (((x - 51) / 15) ** 2 + ((y - 40) / 27) ** 2 < 1) & (c[..., 1] >= c[..., 0] - 6)
    else: k = ((x - 31) / 31) ** 2 + ((y - 20) / 25) ** 2 < 1
    a[~k, 3] = 0; return Image.fromarray(a).crop(Image.fromarray(a).getbbox())
if __name__ == "__main__":
    os.makedirs("pecas", exist_ok=True)
    for r in PINTA:
        for k, (n, (w, a)) in enumerate(TAM.items()): painel(r, w // 2, a // 2, k + 7).save(f"pecas/{r}_{n}.png")
        for n, w, a in (("slot", 52, 60), ("cel", 34, 34), ("ret", 52, 52)):
            for s in (0, 1): casa(r, w, a, s).save(f"pecas/{r}_{n}{s}.png")
        mascara(r, Image.open(f"b_{r}_c.png")).save(f"pecas/{r}_topo.png"); [Image.open(f"b_{r}_{l}.png").save(f"pecas/{r}_{l}.png") for l in "ed"]
        b = abre(f"Bandeiras/{BAND[r]}.png"); encolhe(b, 88, 48).save(f"pecas/{r}_flamula.png"); encolhe(b, 150).save(f"pecas/{r}_bandeira.png")
        for k, u in enumerate(UNI[r]): i = abre(f"Racas/{u}.png"); encolhe(i, 40 if "Lanceiro" not in u else 32, 40).save(f"pecas/{r}_u{k}.png"); encolhe(i, 62 if "Lanceiro" not in u else 48, 48).save(f"pecas/{r}_g{k}.png")
    for n in ("carvao", "olho", "bussola"): f = {"carvao": "CarvaoEnxofreSalitre", "olho": "OlhoQueNadaVe", "bussola": "QEDVSV"}[n]; i = abre(f"Reliquias/{f}.png"); encolhe(i, min(26, int(26 * i.height / i.width)), 32).save(f"pecas/r_{n}.png")
    print(len(os.listdir("pecas")), "pecas")
