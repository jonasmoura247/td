import pickle, numpy as np
from PIL import Image
R = "C:/Users/Jonas/Desktop/Projetos/Jogos/TD/td-visual-novo/TD/Assets/Sprites/"
def reduz(f, alt, nome, cores=40):
    im = Image.open(R + f + ".png").convert("RGBA"); im = im.crop(im.getbbox()); k = alt / im.height; a = np.array(im).astype(float); a[..., :3] *= a[..., 3:] / 255
    s = np.stack([np.array(Image.fromarray(a[..., c].astype(np.float32)).resize((round(im.width * k), alt), Image.BOX)) for c in range(4)], -1); al = s[..., 3]; rgb = np.clip(s[..., :3] * 255 / np.maximum(al, 1)[..., None], 0, 255).astype(np.uint8)
    q = np.array(Image.fromarray(rgb).quantize(cores).convert("RGB")); Image.fromarray(np.dstack([q, np.where(al > 127, 255, 0).astype(np.uint8)])).save(nome + ".png"); print(nome, round(im.width * k), alt)
for n in ("Besta", "Fogo", "Veneno"): reduz("Torres/TorreGoblin" + n, 168, "t_" + n.lower())
reduz("Reliquias/CarvaoEnxofreSalitre", 56, "r_carvao"); reduz("Reliquias/OlhoQueNadaVe", 52, "r_olho"); reduz("Reliquias/QEDVSV", 56, "r_bussola")
reduz("Racas/Goblins/GoblinGuerreiroN", 76, "u_guerreiro"); reduz("Racas/Goblins/GoblinLanceiro", 70, "u_lanceiro")
a = pickle.load(open("../v10/dados/pirata_teste.pkl", "rb"))[0]; im = Image.fromarray(a[2]); im.save("pirata.png"); print("pirata", im.size)
S = Image.new("RGB", (1300, 200), (28, 34, 48)); x = 5
for n in "t_besta t_fogo t_veneno r_carvao r_olho r_bussola u_guerreiro u_lanceiro pirata".split(): i = Image.open(n + ".png"); S.paste(i, (x, 10), i); x += i.width + 10
S.save("ver_artes.png")
