cd "$(dirname "$0")"; q=${Q:-0,8,17,20}; d=${D:-0,1,5}; printf "%s\n" "$@" | xargs -P2 -I{} bash um.sh {} $q $d
