#!/bin/bash
# renders every PNG of page 4 into ../img (needs the http server on 8797 serving page4/)
cd "$(dirname "$0")"; OUT=../img; mkdir -p $OUT
LIST=(
"a_M_iso|scene=a&car=M"
"a_M_section|scene=a&car=M&view=side"
"a_M_rear|scene=a&car=M&view=rear&cut=0"
"a_S_iso|scene=a&car=S"
"a_L_iso|scene=a&car=L"
"b_M_iso|scene=b&car=M"
"b_M_section|scene=b&car=M&view=side"
"b_M_H40_20_section|scene=b&car=M&angle=20&view=side"
"c_M_10_section|scene=c&car=M&angle=10&view=side"
"c_M_20_section|scene=c&car=M&angle=20&view=side"
"c_M_30_section|scene=c&car=M&angle=30&view=side"
"c_M_30_iso|scene=c&car=M&angle=30"
"c_S_30_section|scene=c&car=S&angle=30&view=side"
"d_M_notilt|scene=d&car=M"
"d_M_20|scene=d&car=M&angle=20"
"e_1|scene=e&step=1"
"e_2|scene=e&step=2"
"e_3|scene=e&step=3"
"e_4|scene=e&step=4"
"e_5|scene=e&step=5"
"f_M_0|scene=f&car=M"
"f_M_30|scene=f&car=M&angle=30&view=f2"
"g_M|scene=g&car=M"
"g_M_2|scene=g&car=M&view=g2"
)
n=0
for e in "${LIST[@]}"; do
  name=${e%%|*}; q=${e#*|}
  if [ -n "$ONLY" ] && [[ ! " $ONLY " =~ " $name " ]]; then continue; fi
  ./shot.sh $OUT/$name.png "$q&fs=${FS:-17}" ${W:-1400} ${H:-860} &
  n=$((n+1)); if [ $((n%2)) = 0 ]; then wait; fi
done; wait
ls -la $OUT | tail -n +2 | awk '{s+=$5} END {print "img total MB", s/1e6}'
