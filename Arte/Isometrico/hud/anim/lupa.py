import sys
from PIL import Image, ImageDraw
def lupa(im, x, y, w, h, k, out, passo=20):
    q = im.convert("RGB").crop((x, y, x + w, y + h)).resize((w * k, h * k), 0); d = ImageDraw.Draw(q)
    for i in range(-(-x // passo) * passo, x + w, passo): d.line([((i - x) * k, 0), ((i - x) * k, h * k)], fill=(255, 0, 255) if i % 100 == 0 else (110, 60, 130)); d.text(((i - x) * k + 2, 1), str(i), fill=(255, 255, 0))
    for j in range(-(-y // passo) * passo, y + h, passo): d.line([(0, (j - y) * k), (w * k, (j - y) * k)], fill=(255, 0, 255) if j % 100 == 0 else (110, 60, 130)); d.text((1, (j - y) * k + 1), str(j), fill=(255, 255, 0))
    q.save(out)
if __name__ == "__main__":
    for r, *c in (("anao", 325, 80, 320, 300, 5), ("elfo", 390, 90, 290, 290, 5), ("goblin", 410, 200, 190, 200, 7), ("humano", 380, 170, 240, 250, 6)): lupa(Image.open(f"pecas/{r}_salao.png"), *c, f"anim/l_{r}.png")
