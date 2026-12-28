#!/bin/bash
cd "$(dirname "$0")"; B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"; D=$(cygpath -m "$PWD"); mkdir -p f
time timeout 590 "$B" -b --factory-startup --python natural.py -- "$D/f/n" base </dev/null 2>&1 | command grep -aE "Error|line [0-9]+|Trace" | head
pinta(){ for q in "$@"; do python tinta.py f/n_$q f/n_$q.png $K; rm -f f/n_${q}_[abc].npy; done; }
K=3 pinta base; (K=2 pinta agua{0,1,2,3}; K=3 pinta fogo{0,1,2,3}) & (K=2 pinta agua{4,5,6,7}; K=3 pinta fogo{4,5,6,7})& (K=3 pinta {goblin,humano}{0,1,2})& (K=3 pinta {elfo,anao}{0,1,2})& wait; command ls f/*.png | wc -l
