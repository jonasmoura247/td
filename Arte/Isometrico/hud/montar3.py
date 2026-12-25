import base64, json, io, glob, pickle, sys
from PIL import Image
I = {}; V = "../v6/"
def b(n, a, mime="png"): I[n] = f"data:image/{mime};base64," + base64.b64encode(open(a, "rb").read()).decode()
def pal(n, a):
    im = Image.open(a).convert("RGBA"); f = io.BytesIO(); cor = im.getcolors(1 << 24)
    if len(cor) <= 256: im = im.quantize(256, method=Image.Quantize.FASTOCTREE) if False else im
    im.save(f, "PNG", optimize=True); I[n] = "data:image/png;base64," + base64.b64encode(f.getvalue()).decode()
info = json.load(open(V + "info.json"))
b("campo", "../racas/campo.png")
for f in glob.glob("../racas/cast_*.png") + glob.glob("../racas/som_*.png") + glob.glob("../racas/t_*_*.png"): b(f.replace("\\", "/").split("/")[-1][:-4], f)
for f in glob.glob("../racas/t_*_*.png"):
    q = Image.open(f); q = q.crop(q.getbbox()); q.save("tmp_t.png"); b("m_" + f.replace("\\", "/").split("/")[-1][:-4], "tmp_t.png")
[pal(f"enf{i}", f"{V}enf{i}.png") for i in range(len(info["enfeites"]))]
for f in [q for q in glob.glob("pecas/*.png") if "chefe" not in q]: b(f.replace("\\", "/").split("/")[1][:-4], f)
for n in "pirata".split(): b(n, n + ".png")
B = dict(lobo=dict(nome="Lobo", vel=2.0, pe=1.3, hp=80, ouro=8, s=40, txt="Corre na frente dos outros e chega cedo ao portão."), esqueleto=dict(nome="Esqueleto", vel=1.15, pe=1, hp=90, ouro=10, s=26, txt="Soldado antigo, de espada e escudo de madeira."), zumbi=dict(nome="Zumbi", vel=.8, pe=.8, hp=130, ouro=10, s=26, txt="Anda devagar, mas aguenta muita pancada."), rato=dict(nome="Rato", vel=1.6, pe=1.25, hp=60, ouro=6, s=24, txt="Pequeno e ligeiro, ataca de longe com a lança."), aranha=dict(nome="Aranha", vel=1.3, pe=1.2, hp=110, ouro=12, s=46, txt="Oito patas, muitos olhos e veneno nas presas."))
CARA = json.load(open("caras.json"))
for n in B:
    b("m_" + n, f"m_{n}.png"); a = pickle.load(open(f"../v12/dados/{n}_teste.pkl", "rb"))[0]; im = Image.fromarray(a[2]); im.save(f"v_{n}.png"); b("v_" + n, f"v_{n}.png"); B[n].update(cx=im.width // 2, cy=im.height, cara=CARA[n])
info.update(bichos=B, anim=json.load(open("anim.json")), quadros=json.load(open("quadros.json")))
t = open("castelos.html", encoding="utf8").read().replace("/*FONTE*/", "data:font/ttf;base64," + base64.b64encode(open("fonte/jersey10_Jersey10-Regular.ttf", "rb").read()).decode()).replace("/*IMG*/", json.dumps(I)).replace("/*INFO*/", json.dumps(info))
open("TD - prototipo castelos e HUD.html", "w", encoding="utf8").write(t); print("MB", round(len(t) / 1e6, 1))
