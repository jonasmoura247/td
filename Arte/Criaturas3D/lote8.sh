# lote8.sh criatura... : as 7 direcoes que faltam (a 1 ja existe), acabamento no tamanho do jogo, confere e apaga os passes
cd "$(dirname "$0")"
um8() { n=$1; livre=0; [ -e novos/ok_$n ] && exit 0
  for _ in $(seq 60); do [ $(awk '/MemFree/{print int($2/1024)}' /proc/meminfo) -gt 3500 ] && { livre=1; break; }; sleep 5; done; [ $livre = 1 ] || { echo "SEM MEMORIA $n"; exit 0; }
  D=0,2,3,4,5,6,7; [ $(ls novos/t_$n/*_d1_a.png 2>/dev/null | wc -l) = 36 ] && [ -z "$FOLGA" ] || D=0,1,2,3,4,5,6,7
  r=$(MANTEM=1 SEM=1 bash um.sh $n tudo $D); case "$r" in *Error*|*VAZIO*) echo "ERRO $n $r"; exit 0;; *fim*) ;; *) echo "SEM FIM $n $r"; exit 0;; esac
  rm -rf novos/j6_$n; BLOCO=6 python acaba.py novos/t_$n novos/j6_$n || { echo "ERRO acaba $n"; exit 0; }
  cp novos/t_$n/tela.json novos/j6_$n/; python - $n <<'P'
import sys,glob,numpy as np
from PIL import Image
n=sys.argv[1]; F=sorted(glob.glob(f"novos/j6_{n}/q*.png")); c=[];v=[]
for f in F:
    a=np.asarray(Image.open(f))[...,3]>0; k=f[-10:-4]
    if not a.any(): v.append(k)
    elif a[0].any() or a[-1].any() or a[:,0].any() or a[:,-1].any(): c.append(k)
print(n,len(F),"cortados",len(c),c[:6],"vazios",len(v),v[:6])
P
  [ $(ls novos/j6_$n/q*.png | wc -l) = 288 ] && touch novos/ok_$n && rm -rf novos/t_$n && cp -r novos/j6_$n novos/ok_$n "$HOME/Desktop/Tower Defense - Resumo/arquivos-de-trabalho/orc4/novos/"; }
export -f um8; printf '%s\n' $* | xargs -P2 -I{} bash -c 'um8 {}'; echo TERMINOU
