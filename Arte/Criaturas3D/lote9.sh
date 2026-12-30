# lote9.sh "nome quadros [negro tipo]" : 8 direcoes, acabamento, versao negra pela pintura, confere e apaga os passes
cd "$(dirname "$0")"; n=$1; q=$2; [ -e novos/ok9_$n ] && exit 0
for _ in $(seq 40); do [ $(awk '/MemFree/{print int($2/1024)}' /proc/meminfo) -gt 3000 ] && break; sleep 5; done
r=$(SEM=1 bash um.sh $n $q 0,1,2,3,4,5,6,7); case "$r" in *Error*|*VAZIO*) echo "ERRO $n $r"; exit 0;; *fim*) ;; *) echo "SEM FIM $n $r"; exit 0;; esac
L=$n; [ -n "$3" ] && { python negro.py novos/t_$n novos/t_$3 $4 && L="$n $3"; }
for m in $L; do rm -rf novos/j6_$m; BLOCO=6 python acaba.py novos/t_$m novos/j6_$m && cp novos/t_$m/tela.json novos/j6_$m/; python - $m <<'P'
import sys,glob,numpy as np
from PIL import Image
n=sys.argv[1]; F=sorted(glob.glob(f"novos/j6_{n}/q*.png")); c=[f[-10:-4] for f in F for a in[np.asarray(Image.open(f))[...,3]>0] if a[0].any() or a[-1].any() or a[:,0].any() or a[:,-1].any()]; print(n,len(F),"cortados",len(c),c[:8])
P
done; echo "$(ls novos/j6_$n/q*.png | wc -l)"; touch novos/ok9_$n; for m in $L; do rm -rf novos/t_$m; done
