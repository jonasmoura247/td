#!/bin/bash
# campo.sh fase (2, gelo_2, magma_1...) raca:estado,... | campo.sh fase agua (so a agua animada, para o jogo) : desenha a fase no tamanho grande -> f/c<fase>_base.png e f/c<fase>_vista_<raca><estado>.png
cd "$(dirname "$0")"; B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"; D=$(cygpath -m "$PWD"); mkdir -p f; n=f/c$1; [ "$2" = agua ] || rm -f $n"_fogos.json"
case $1 in gelo_*) ALVO="../gelo/gelo.py -- $D/$n previa $2 ${1#gelo_}";; *) ALVO="campo.py -- $D/$n $1 $2 $3";; esac
timeout 590 "$B" -b --factory-startup --python $ALVO </dev/null 2>&1 | command grep -aE "Error|line [0-9]+|arvores|comprimento|chao"
[ "$2" = agua ] || [ -f ${n}_fogos.json ] || exit 1
if [ "$2" = agua ]; then
  python -c "from campo_fases import FASES; [print(n+str(i),a[0],a[1]) for n,a in zip('AB',FASES['$1']['agua']) for i in range(8)]" | tr -d '\r' | xargs -P 3 -I{} bash -c "set -- {}; python tinta.py ${n}_agua\$1 ${n}_agua\$1.png 2 \$2 \$3 3840 2160 >/dev/null && rm -f ${n}_agua\$1_[abc].npy"; exit
fi
printf "%s\n" "p0 0 0" "p1 1888 0" "p2 0 1048" "p3 1888 1048" $(echo ${2//:/} | tr , '\n' | sed 's/$/_2850_200/') | tr _ ' ' | xargs -P 3 -I{} bash -c "set -- {}; python tinta.py ${n}_\$1 ${n}_\$1.png 3 \$2 \$3 3840 2160 && rm -f ${n}_\$1_[abc].npy"
python ../gelo/cola4.py $n ${2//,/ }
