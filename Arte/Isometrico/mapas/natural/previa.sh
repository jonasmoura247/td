#!/bin/bash
# previa.sh base raca:estado,...
cd "$(dirname "$0")"; B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"; D=$(cygpath -m "$PWD")
time timeout 590 "$B" -b --factory-startup --python natural.py -- "$D/$1" previa $2 </dev/null 2>&1 | command grep -aE "Error|line [0-9]+|PECAS|estrago" | head -40
for q in ${2//,/ }; do n=$1_${q/:/}; python tinta.py $n $n.png & done; wait; rm -f $1_*_[abc].npy
