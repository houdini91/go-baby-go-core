#!/bin/bash
# page 10 renders (back only), ONE at a time (low memory). Needs: python3 -m http.server 8799 --directory page10/work
cd "$(dirname "$0")"; OUT=../img; mkdir -p $OUT
LIST=(
"kA_M_0|scene=k&mode=A&car=M&angle=0"
"kB_M_30|scene=k&mode=B&car=M&angle=30"
"q_key|scene=q"
"f_lock|scene=f&mode=A&car=M&angle=0"
"e_1|scene=e&step=1"
"e_2|scene=e&step=2"
"e_3|scene=e&step=3"
"e_4|scene=e&step=4"
)
for e in "${LIST[@]}"; do
  name=${e%%|*}; q=${e#*|}
  if [ -n "$ONLY" ] && [[ ! " $ONLY " =~ " $name " ]]; then continue; fi
  ./shot.sh $OUT/$name.png "$q&fs=${FS:-16}" ${W:-1400} ${H:-860}
done
ls -la $OUT | tail -n +2 | awk '{s+=$5} END {print "img total MB", s/1e6}'
