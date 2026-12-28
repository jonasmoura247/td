#!/bin/bash
export PYTHONDONTWRITEBYTECODE=1
# torres.sh pasta [estagios] : corpos + armas (que miram ou se mexem) dos estagios pedidos
cd "$(dirname "$0")"; B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"; O=$(cygpath -m "$1"); mkdir -p "$1"
r(){ timeout 300 "$B" -b --factory-startup --python torres.py -- "$O/$1" "${@:2}" </dev/null 2>&1 | command grep -aE "Error|line [0-9]+|PECAS" | head -20; }
t(){ python tinta.py "$O/$1" "$O/$1.png" 3 && rm -f "$O/$1"_[abc].npy; }
[ -f "$O/corpo.png" ] || { r corpo corpo; t corpo; }
for n in ${2:-0 1 2 3}; do for p in 0 1 2 3 4 5 6 7 8 9; do r a${n}_$p arma $n $p "$O/corpo_pe.json"; t a${n}_$p & done; wait; python cola.py "$O" $n; done
