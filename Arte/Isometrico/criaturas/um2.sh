BL="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"; d="$PWD/$3"; mkdir -p "$d"
PPU=$4 "$BL" -b --factory-startup --python-exit-code 1 -P gente.py -- $1 $2 "$d" > "$d/r_$1_$2.log" 2>&1 && grep -h "PRONTO\|alcance" "$d/r_$1_$2.log" || { echo "FALHOU $1 $2"; grep -E "Error|line [0-9]+, in" "$d/r_$1_$2.log" | tail -4; }
