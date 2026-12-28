# render final: cada criatura em 2 metades de direcoes, 4 processos por vez; depois acabamento nos 2 tamanhos
cd "$(dirname "$0")"; N="${*:-ogro minotauro golem espantalho amazona pirata chefe esqueleto zumbi tigre rato harpia fada lobo aranha formiga}"
export MANTEM=1 SEM=1; 
for n in $N; do echo "$n 0,1,2,3"; echo "$n 4,5,6,7"; done | xargs -P${P:-2} -L1 bash parte.sh
for n in $N; do echo "$n px 4"; echo "$n pj 10"; done | xargs -P${P:-2} -L1 bash -c '[ $(command ls novos/feito_$0_* | wc -l) = 2 ] && { [ "$(command ls novos/$1_$0 2>/dev/null | wc -l)" = 288 ] || BLOCO=$2 python acaba.py novos/t_$0 novos/$1_$0; } || echo FALTA $0'
python - $N <<'P'
import sys,glob,numpy as np
from PIL import Image
for n in sys.argv[1:]:
    F=sorted(glob.glob(f"novos/px_{n}/*.png")); c=[f[-10:-4] for f in F for a in[np.asarray(Image.open(f))[...,3]>0] if a[0].any() or a[-1].any() or a[:,0].any() or a[:,-1].any()]; print(n,len(F),len(glob.glob(f"novos/pj_{n}/*.png")),"cortados",len(c),c[:10])
P
echo TERMINOU
