# lote.sh quadros dirs criaturas...   (4 por vez)
cd "$(dirname "$0")"; q=$1; d=$2; shift 2; printf '%s\n' "$@" | xargs -P4 -I{} bash um.sh {} $q $d
