"""17 criaturas -> folhas do Unity. Uso: exporta_unity.py <Assets/Sprites/Isometrico> [nomes]"""
import sys, os, pickle, numpy as np; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "racas"))
import importlib.util as _u; _s = _u.spec_from_file_location("racas_exp", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "racas", "exporta_unity.py")); B = _u.module_from_spec(_s); _s.loader.exec_module(B)
N = dict(orc="Orc", ogro="Ogro", tigre="Tigre", minotauro="Minotauro", golem="Golem", formiga="Formiga", espantalho="Espantalho", amazona="Amazona", harpia="Harpia", fada="Fada", pirata="Pirata", goblin_chefe="ChefeGoblin", lobo="Lobo", esqueleto="Esqueleto", zumbi="Zumbi", rato="Rato", aranha="Aranha")
ACOES = (("parado", 6, .15), ("andar", 8, .072), ("atacar", 10, .09), ("morrer", 8, .09))
def um(b):
    it = {}; c = 0; ac = []
    for a, n, t in ACOES:
        L = pickle.load(open(f"jogo/{b}_{a}.pkl", "rb")); assert len(L) == 8 * n, (b, a, len(L)); assert not any(x[5] for x in L), ("cortado", b, a); ac.append(dict(inicio=c, quantidade=n, tempo=t))
        for d, i, im, ox, oy, _ in L: assert set(np.unique(im[..., 3])) <= {0, 255}; it[d, c + i] = (f"d{d}_q{c + i:02}", im, -ox, -oy)
        c += n
    B.junta(N[b] + "Isometrico", [it[k] for k in sorted(it)], quadrosPorDirecao=c, quadroDoGolpe=6, velocidadeDoPasso=2.14, acoes=ac)
if __name__ == "__main__":
    from concurrent.futures import ProcessPoolExecutor
    B.OUT = sys.argv[1]
    with ProcessPoolExecutor(5) as p: list(p.map(um, sys.argv[2:] or N))
