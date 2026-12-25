B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"; for q in "$@"; do ("$B" -b -P castelo.py -- ${q%?} ${q: -1} dados 2>&1 | grep -E "Error|PRONTO|line " ) & done; wait
