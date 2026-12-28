#!/bin/bash
# jogo.sh pasta_do_Unity : mapa + 12 castelos (~2min40 de Blender, ~1min30 de pintura) -> folhas ChaoGelo, MapaGelo e CastelosGelo
cd "$(dirname "$0")"; B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"; D=$(cygpath -m "$PWD"); OUT=$(cygpath -m "$(realpath "$1")"); mkdir -p f
L=$(for r in goblin humano elfo anao; do for e in 0 1 2; do printf "$r:$e,"; done; done)
timeout 590 "$B" -b --factory-startup --python gelo.py -- "$D/f/j" jogo ${L%,} </dev/null 2>&1 | command grep -aE "Error|line [0-9]+"
printf "%s\n" "p0 0 0" "p1 1888 0" "p2 0 1048" "p3 1888 1048" {goblin,humano,elfo,anao}{0,1,2}" 2850 200" | xargs -P 3 -I{} bash -c 'set -- {}; python ../natural/tinta.py f/j_$1 f/j_$1.png 3 $2 $3 3840 2160'
python cola4.py f/j; python ../natural/recorte.py f/j "$OUT" Gelo
