# um.sh criatura quadros dirs  -> t_<criatura>/ (passes) e px_<criatura>/
cd "$(dirname "$0")"; B="/c/Program Files/Blender Foundation/Blender 5.3/blender.exe"; n=$1; [ -z "$MANTEM" ] && rm -rf novos/t_$n${SUF} novos/px_$n${SUF}
timeout 1500 "$B" -b --factory-startup --disable-autoexec --python faz.py -- "$(cygpath -m $PWD/../tresd)" "$(cygpath -m $PWD)/novos/t_$n$SUF" $2 $3 $n </dev/null 2>&1 | command grep -E "Error|line [0-9]+, in|VAZIO|fim|assert" | sed "s/^/$n: /"
[ -z "$SEM" ] && python acaba.py novos/t_$n$SUF novos/px_$n$SUF
