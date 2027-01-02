# fila22.sh <pista>: cada pista pega a proxima peca da fila
cd "$(dirname "$0")"; mkdir -p fila
for c in nnnnnn dddddn vvvvvn nnnndn nnnnvn nncnnn nnfnnn nnncnn nnnfnn nnjnnn nnnjnn nnnnjn nnnnnj dnnnnn ndnnnn nndnnn nnndnn nnnnnd knnnnn nknnnn nnknnn nnnknn nnnnkn nnnnnk vnnnnn nvnnnn nnvnnn nnnvnn nnnnnv cnnnnn ncnnnn nnnncn nnnnnc fnnnnn nfnnnn nnnnfn nnnnnf onnnnn jnnnnn njnnnn cccccc ffffff jjjjjj kkkkkk; do
 mkdir fila/$c 2>/dev/null || continue
 bash camadas22.sh $c > fila/$c/log.txt 2>&1; tail -1 fila/$c/log.txt
done; echo "PISTA $1 OK"
