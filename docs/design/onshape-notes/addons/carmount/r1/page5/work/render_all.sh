#!/bin/bash
# renders every PNG of page 5 into ../img (needs the http server on 8798 serving page5/work). Two at a time (low memory).
cd "$(dirname "$0")"; OUT=../img; mkdir -p $OUT
LIST=(
"a_M_iso|scene=a&car=M"
"a_M_side|scene=a&car=M&view=side"
"b_M_iso|scene=b&car=M"
"b_M_side|scene=b&car=M&view=side"
"c_M_10|scene=c&car=M&angle=10&view=side"
"c_M_20|scene=c&car=M&angle=20&view=side"
"c_M_30|scene=c&car=M&angle=30&view=side"
"c_M_30_iso|scene=c&car=M&angle=30"
"c_S_10|scene=c&car=S&angle=10&view=side"
"b_M_30|scene=b&car=M&angle=30&view=side"
"k_M_0|scene=k&car=M"
"k_M_30|scene=k&car=M&angle=30"
"x_a|scene=x&car=M"
"x_b|scene=x&car=M&mode=b"
"e_1|scene=e&step=1"
"e_2|scene=e&step=2"
"e_3|scene=e&step=3"
"e_4|scene=e&step=4"
)
n=0
for e in "${LIST[@]}"; do
  name=${e%%|*}; q=${e#*|}
  if [ -n "$ONLY" ] && [[ ! " $ONLY " =~ " $name " ]]; then continue; fi
  ./shot.sh $OUT/$name.png "$q&fs=${FS:-17}" ${W:-1400} ${H:-860} &
  n=$((n+1)); if [ $((n%2)) = 0 ]; then wait; fi
done; wait
ls -la $OUT | tail -n +2 | awk '{s+=$5} END {print "img total MB", s/1e6}'
