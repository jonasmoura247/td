import importlib, json, sys
from boneco import *
J = {}
for r in ("goblin", "humano", "elfo", "anao"):
    m = importlib.import_module(r); Q = {}; F = []; y = 0
    for n in dict.fromkeys(n for n, _ in m.SEQ):
        d = (m.P[n] != m.O).any(-1)
        if not d.any(): assert n == "a"; continue
        ys, xs = np.where(d); a, b, c, e = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1; f = np.dstack([m.P[n], d * np.uint8(255)])[a:b, c:e]; f[f[..., 3] == 0] = 0; F.append((y, f)); Q[n] = [y, int(e - c), int(b - a), int(c), int(a)]; y += b - a
    s = np.zeros((y, max(f.shape[1] for _, f in F), 4), np.uint8)
    for k, f in F: s[k:k + f.shape[0], :f.shape[1]] = f
    for n, (k, w, h, x, t) in Q.items(): R = m.O.copy(); p = s[k:k + h, :w]; q = p[..., 3] > 0; R[t:t + h, x:x + w][q] = p[q][:, :3]; assert (R == m.P[n]).all(), n      # remontar da a mesma imagem
    if r == 'anao': Image.fromarray(m.O).save('../pecas/anao_salao.png', optimize=True)
    Image.fromarray(s).save(f"../pecas/{r}_anim.png", optimize=True); J[r] = dict(q={k: [int(i) for i in v] for k, v in Q.items()}, seq=m.SEQ); print(r, len(Q), "quadros", sum(t for _, t in m.SEQ) / 1000, "s")
json.dump(J, open("../anim.json", "w"))
