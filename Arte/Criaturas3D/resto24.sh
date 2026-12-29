cd "$(dirname "$0")"; N=$(command cat n24.txt | tr -d '\r\n')
P=1 bash final.sh $N > final24.log 2>&1; python conserta.py $N > conserta24.log 2>&1; bash jogo.sh $N > jogo24.log 2>&1
command tail -26 final24.log; command cat conserta24.log; command tail -3 jogo24.log
