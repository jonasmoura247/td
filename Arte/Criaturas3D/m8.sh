# m8.sh: refaz em tela maior so os quadros cortados do lote8 -> novos/j6_<n>_m
cd "$(dirname "$0")"
f() { n=$1; read Q D < <(python - $n <<'P'
import sys,glob,numpy as np
from PIL import Image
c=[f[-10:-4] for f in glob.glob(f"novos/j6_{sys.argv[1]}/q*.png") for a in[np.asarray(Image.open(f))[...,3]>0] if a[0].any() or a[-1].any() or a[:,0].any() or a[:,-1].any()]
print(",".join(sorted({str(int(x[1:3])) for x in c},key=int)),",".join(sorted({x[-1] for x in c})))
P
); [ -z "$Q" ] && exit 0
FOLGA=${FOLGA:-60} SUF=_m SEM=1 bash um.sh $n $Q $D; BLOCO=6 python acaba.py novos/t_${n}_m novos/j6_${n}_m; rm -rf novos/t_${n}_m
python - $n <<'P'
import sys,glob,numpy as np
from PIL import Image
c=[f[-10:-4] for f in glob.glob(f"novos/j6_{sys.argv[1]}_m/q*.png") for a in[np.asarray(Image.open(f))[...,3]>0] if a[0].any() or a[-1].any() or a[:,0].any() or a[:,-1].any()]
print(sys.argv[1],"refeitos, ainda cortados",c)
P
}
export -f f; printf '%s\n' $* | xargs -P1 -I{} bash -c 'f {}'; echo TERMINOU
