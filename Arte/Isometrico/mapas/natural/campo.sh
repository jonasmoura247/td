#!/bin/bash
# campo.sh fase raca:estado,... [jogo] ("jogo" faz tambem a agua animada) : desenha a fase no tamanho grande -> f/c<fase>_base.png e f/c<fase>_vista_<raca><estado>.png
cd "$(dirname "$0")"; B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"; D=$(cygpath -m "$PWD"); mkdir -p f; n=f/c$1
timeout 590 "$B" -b --factory-startup --python campo.py -- "$D/$n" $1 $2 $3 </dev/null 2>&1 | command grep -aE "Error|line [0-9]+|arvores|comprimento|chao"
printf "%s\n" "p0 0 0" "p1 1888 0" "p2 0 1048" "p3 1888 1048" $(echo ${2//:/} | tr , '\n' | sed 's/$/_2850_200/') | tr _ ' ' | xargs -P 3 -I{} bash -c "set -- {}; python tinta.py ${n}_\$1 ${n}_\$1.png 3 \$2 \$3 3840 2160 && rm -f ${n}_\$1_[abc].npy"
[ -n "$3" ] && for i in 0 1 2 3 4 5 6 7; do echo "A$i 2190 0"; echo "B$i 2540 1440"; done | xargs -P 3 -I{} bash -c "set -- {}; python tinta.py ${n}_agua\$1 ${n}_agua\$1.png 2 \$2 \$3 3840 2160 >/dev/null && rm -f ${n}_agua\$1_[abc].npy"
python ../gelo/cola4.py $n ${2//,/ }
