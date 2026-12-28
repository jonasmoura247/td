#!/bin/bash
# previa.sh base raca:estado,...
cd "$(dirname "$0")"; B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"; D=$(cygpath -m "$PWD"); mkdir -p "$(dirname $1)"; TI=../natural/tinta.py
time timeout 1500 "$B" -b --factory-startup --python gelo.py -- "$D/$1" previa $2 </dev/null 2>&1 | command grep -aE "Error|line [0-9]+|PECAS|estrago|fora|travessia|passe b|chao" | head -90
T="3840 2160"; python $TI $1_p0 $1_p0.png 3 0 0 $T & python $TI $1_p1 $1_p1.png 3 1888 0 $T & wait; python $TI $1_p2 $1_p2.png 3 0 1048 $T & python $TI $1_p3 $1_p3.png 3 1888 1048 $T & wait
for q in ${2//,/ }; do n=$1_${q/:/}; python $TI $n $n.png 3 2850 200 $T & done; wait; rm -f $1_*_[abc].npy; python cola4.py $1 ${2//,/ }
