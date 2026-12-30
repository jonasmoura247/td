cd "$(dirname "$0")"; n=$1; r=$(SEM=1 FOLGA=40 bash um.sh $n 31,32,33,34,35 2,6); echo "$r"; python negro.py novos/t_$n novos/t_$2 $3 >/dev/null
for m in $n $2; do BLOCO=6 python acaba.py novos/t_$m novos/j6_${m}_m; rm -rf novos/t_$m; done
