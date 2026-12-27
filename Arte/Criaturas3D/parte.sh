# parte.sh criatura dirs : espera ter 5 GB livres, renderiza e marca como feito
cd "$(dirname "$0")"; m=novos/feito_$1_${2//,/}; [ -e $m ] && exit 0
for _ in $(seq 60); do [ $(awk '/MemFree/{print int($2/1024)}' /proc/meminfo) -gt 5000 ] && break; sleep 5; done
r=$(MANTEM=1 SEM=1 bash um.sh $1 tudo $2); echo "$r"; case "$r" in *Error*|*VAZIO*) ;; *fim*) touch $m;; esac
