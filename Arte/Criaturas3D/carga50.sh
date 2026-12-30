# carga50.sh nome quadros [negro tipo]: o quadro 50, so a carga no chao, nas 8 direcoes
cd "$(dirname "$0")"; n=$1; [ -e novos/ok50_$n ] && exit 0
r=$(SEM=1 bash um.sh $n 50 0,1,2,3,4,5,6,7); case "$r" in *fim*) ;; *) echo "ERRO $n $r"; exit 0;; esac
L=$n; [ -n "$3" ] && { python negro.py novos/t_$n novos/t_$3 $4 >/dev/null && L="$n $3"; }
for m in $L; do BLOCO=6 python acaba.py novos/t_$m novos/j6_$m && cp novos/t_$m/tela.json novos/j6_$m/; rm -rf novos/t_$m; echo "$m $(ls novos/j6_$m/q50*.png | wc -l)"; done; touch novos/ok50_$n
