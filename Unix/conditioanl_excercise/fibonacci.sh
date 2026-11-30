echo "todays revision of last 5topics "
echo "function"
function isiteven {
  if [[ $(($1%2)) -eq 0 ]]
  then
    echo 1
  else
     echo 0
  fi
}
#!/usr/bin/env bash
<< 'COMMENT'
echo "plese enter an number "
read response
echo "you entered: $response"

dna=(ATCG GCAG TATC TATAT)
echo ${dna[0]}
echo ${#dna[*]}
number=(1 2 3 4)
for i in ${number[*]}
  do
    echo $i+2
    echo $(($i+2))
  done
num=4
fibo=1
while [[ $num -gt 1 ]]
do
  let fibo=$num*$fibo
  let num=$num-1
done
echo  $fibo
echo "22 / 7" | bc -l
expr 5 + 2
function nevens {
local count=0
for i in $@
do
  local even=$(isiteven "$i")
  count=$((count + even))
done
echo "$count"
}
echo "new topics for today"
dna_segments = {
    "promoter": "TATAAT",
    "start_codon": "ATG",
    "exon_1": "GCGTACGTAGCT",
    "stop_codon": "TAA"
}

echo "making programme executable"
ls -l | head -3
echo 'echo "a small program"' > short
ls -l short
chmod u+x short
ls -l short
chmod g+x short
ls -l short
chmod o+x short
ls -l short
echo '#!/usr/bin/env bash' > short
echo 'echo "a small program"' >> short
COMMENT
echo "environmental variable"
echo $HOME
echo $PWD
echo $PATH
alias docs='cd ~/Documents'
alias edbp='nano ~/.bash_profile'

export PATH=~/Code/Commands:$PATH
