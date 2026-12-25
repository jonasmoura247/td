"""Artes dos saloes na escala da HUD (960x540, 1 pixel = 2 na tela), recorte do chefe e retrato da carta."""
import cv2, numpy as np
from PIL import Image
from temas import painel, PINTA
R = "C:/Users/Jonas/Desktop/Projetos/Jogos/TD/td-visual-novo/TD/Assets/Scenes/Lobby/"
A = dict(goblin="LobbyGoblins/LobbyGoblin.jpg", humano="LobbyHumanos/Humanos.jpg", elfo="LobbyElfos/Elfos.png", anao="LobbyAnoes/Anoes.png")
CX = dict(goblin=(425, 200, 180, 260), humano=(395, 170, 210, 220), elfo=(395, 90, 275, 435), anao=(330, 85, 285, 275))   # caixa do chefe
ROSTO = dict(goblin=(502, 262), humano=(500, 245), elfo=(500, 240), anao=(497, 235))   # centro do retrato
v = Image.new("RGB", (1920, 1080 + 330), (60, 60, 70))
for i, r in enumerate(A):
    im = Image.open(R + A[r]).convert("RGB"); w = round(im.width * 540 / im.height); im = im.resize((w, 540), Image.Resampling.LANCZOS).crop(((w - 960) // 2, 0, (w - 960) // 2 + 960, 540))
    im.save(f"pecas/{r}_salao.png", optimize=True)
    a = np.array(im)[..., ::-1].copy(); m = np.zeros(a.shape[:2], np.uint8); cv2.grabCut(a, m, CX[r], np.zeros((1, 65)), np.zeros((1, 65)), 8, cv2.GC_INIT_WITH_RECT)
    k = ((m == 1) | (m == 3)).astype(np.uint8); n, l, s, _ = cv2.connectedComponentsWithStats(k); k = l == 1 + s[1:, 4].argmax()
    x, y, w, h = CX[r]; c = np.dstack([np.array(im), k * 255]).astype(np.uint8)[y:y + h, x:x + w]; Image.fromarray(c).save(f"pecas/{r}_chefe.png", optimize=True)
    x, y = ROSTO[r]; q = im.crop((x - 75, y - 85, x + 75, y + 85)); q.save(f"pecas/{r}_retrato.png", optimize=True)
    v.paste(im, (i % 2 * 960, i // 2 * 540)); f = Image.fromarray(c); v.paste(f.resize((f.width * 3 // 4, f.height * 3 // 4)), (i * 480, 1080), f.resize((f.width * 3 // 4, f.height * 3 // 4))); v.paste(q, (i * 480 + 250, 1090))
    for n, (w, a_) in dict(perfil=(560, 132), menu=(400, 780), partida=(470, 372), cofre=(200, 116)).items(): painel(r, w // 2, a_ // 2, len(n) + 3).save(f"pecas/{r}_{n}.png")
m = Image.open(R + "IconsLobbys/mapa.png").convert("RGBA"); m = m.crop(m.getchannel("A").point(lambda q: 255 * (q > 128)).getbbox()); m.thumbnail((190, 95), Image.Resampling.LANCZOS); m.putalpha(m.getchannel("A").point(lambda q: 255 * (q > 128))); m.save("pecas/mapa.png"); print(m.size)
v.save("ver_salao.png")
