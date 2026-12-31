cd "$(dirname "$0")"
f(){ for n in "$@"; do for k in 1 2; do rm -rf novos/px_$n; r=$(BLOCO=6 bash um.sh $n tudo 0,1,2,3,4,5,6,7 2>&1); [ "$(ls novos/px_$n/q*.png 2>/dev/null|wc -l)" = 288 ] && break; done; cp novos/t_$n/tela.json novos/px_$n/; z=$(BLOCO=6 DANCA=1 SUF=_z bash um.sh $n tudo 0 2>&1); cp novos/t_${n}_z/tela.json novos/px_${n}_z/; echo "$n $(ls novos/px_$n/q*.png|wc -l) $(ls novos/px_${n}_z/q*.png|wc -l) $r $z"; rm -rf novos/t_$n novos/t_${n}_z; done; }

f mer_nnnnnn mer_cnnnnn mer_ncnnnn mer_nncnnn mer_nnncnn mer_nnnncn mer_nnnnnc mer_cccccc & f mer_fnnnnn mer_nfnnnn mer_nnfnnn mer_nnnfnn mer_nnnnfn mer_nnnnnf mer_ffffff & wait; echo CAMADAS OK
