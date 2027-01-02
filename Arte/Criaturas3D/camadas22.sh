# camadas22.sh codigo...: quadros normais, danca (_z) e pose de duas maos (_m) de cada peca. Pula o que ja esta pronto
cd "$(dirname "$0")"; D=0,1,2,3,4,5,6,7
n(){ command ls novos/$1/q*.png 2>/dev/null | wc -l; }
faz(){ # pasta, quantos, quadros, direcoes
 for k in 1 2; do [ "$(n px_$1)" = $2 ] && [ -f novos/px_$1/tela.json ] && return; BLOCO=6 bash um.sh $m $3 $4; cp novos/t_$1/tela.json novos/px_$1/; done; }
v(){ seq -s, $1 $2; }
for c in "$@"; do m=mer_$c; N=288; Q=tudo; M=272; QM=$(v 0 33)
 case $c in
  nnnndn) N=96; Q=$(v 24 35); M=192; QM=$(v 0 13),$(v 24 33);;   # so atira
  nnnnvn) N=96; Q=$(v 24 35); M=192; QM=$(v 0 23);;              # so corta
  nnnn[cfjk]n|nnnnn[cfjdkv]) M=0;;                               # uma mao e escudo
  cccccc|ffffff|jjjjjj|kkkkkk) N=32; Q=0,8,18,27; M=0;;          # prova
  vvvvvn|ggggvn) N=0; M=32; QM=0,8,16,19;; dddddn) N=0; M=32; QM=0,8,27,30;; esac
 [ $N != 0 ] && SUF= faz $m $N $Q $D
 case $c in cccccc|ffffff|jjjjjj|kkkkkk|vvvvvn|dddddn|ggggvn) ;; *) DANCA=1 SUF=_z faz ${m}_z 12 tudo 0;; esac
 [ $M != 0 ] && MAOS=1 SUF=_m faz ${m}_m $M $QM $D
 echo "PRONTO $c $(n px_$m)/$N $(n px_${m}_z) $(n px_${m}_m)/$M"; rm -rf novos/t_$m novos/t_${m}_z novos/t_${m}_m
done
