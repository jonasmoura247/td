#!/bin/bash
export PYTHONDONTWRITEBYTECODE=1
# torres_novas.sh pasta : corpos e armas das 4 torres de elemento (raio, gelo, vento, oleo), no formato do monta_torres.py; dois Blenders por vez
cd "$(dirname "$0")"; B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"; mkdir -p "$1"; O=$(cygpath -m "$1")
r(){ timeout 400 "$B" -b --factory-startup --python recursos.py -- "$O/$1" torres "${@:2}" </dev/null 2>&1 | command grep -aE "Error|line [0-9]+" | head -20; python tinta.py "$O/$1" "$O/$1.png" 3 && rm -f "$O/$1"_[abc].npy; }
r corpo corpo
for n in 0 1 2 3; do for p in 0 2; do for q in $p $((p+1)); do r a${n}_$q $n $q "$O/corpo_pe.json" & done; wait; done; python cola.py "$O" $n; done
