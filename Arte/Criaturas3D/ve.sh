# ve.sh criatura "q(...);q(...)" dirs saida
cd "$(dirname "$0")"; n=$(echo "$2" | tr -cd ';' | wc -c); FS="$2" SUF=_v$4 bash um.sh $1 tudo $3 && V=v$4.png python mostra.py ${5:-8} 2 $(for i in $(seq 0 $n); do for d in ${3//,/ }; do printf "novos/px_$1_v$4/q%02d_d$d.png " $i; done; done)
