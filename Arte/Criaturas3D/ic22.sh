cd "$(dirname "$0")"
for l in $1; do for i in ${2:-0 1 2 3 4 5}; do d=1; case $i in 0) [ $l = v ] && d=0;; 4) d=0;; 5) d=0;; esac; bash um.sh pec_$l$i 0 $d 2>&1 | command grep -i "error\|line\|assert"; done; done
