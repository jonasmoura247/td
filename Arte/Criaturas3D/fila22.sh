# fila22.sh <pista>: cada pista pega a proxima peca da fila
cd "$(dirname "$0")"; mkdir -p fila
for c in gnnnnn ngnnnn nngnnn nnngnn ggggvn; do
 mkdir fila/$c 2>/dev/null || continue
 bash camadas22.sh $c > fila/$c/log.txt 2>&1; tail -1 fila/$c/log.txt
done; echo "PISTA $1 OK"
