#!/bin/bash
# page 9 renders, ONE at a time (low memory). Needs: python3 -m http.server 8809 --directory page9/work
cd "$(dirname "$0")"; OUT=../img; mkdir -p $OUT
LIST=(
"r_before|scene=r&v=before"
"r_after|scene=r&v=after"
"u_before|scene=u&v=before"
"u_after|scene=u&v=after"
"u_keys|scene=u&v=keys"
"a_M_iso|scene=a&car=M"
"a_M_side|scene=a&car=M&view=side"
"x_a|scene=x&car=M"
"b_M_iso|scene=b&car=M"
"b_M_side|scene=b&car=M&view=side"
"b_M_front|scene=b&car=M&view=front"
"x_b|scene=x&car=M&mode=b"
"c_M_10|scene=c&car=M&angle=10&view=side"
"c_M_30|scene=c&car=M&angle=30&view=side"
"c_S_10|scene=c&car=S&angle=10&view=side"
"b_M_10|scene=b&car=M&angle=10&view=side"
"b_M_30|scene=b&car=M&angle=30&view=side"
"b_M_30_iso|scene=b&car=M&angle=30"
"kA_M_0|scene=k&mode=A&car=M&angle=0"
"kA_M_10|scene=k&mode=A&car=M&angle=10"
"kB_M_0|scene=k&mode=B&car=M&angle=0"
"kB_M_30|scene=k&mode=B&car=M&angle=30"
"kA_M_0_front|scene=k&mode=A&car=M&angle=0&view=front"
"kB_M_30_front|scene=k&mode=B&car=M&angle=30&view=front"
"e_1|scene=e&step=1"
"e_2|scene=e&step=2"
"e_3|scene=e&step=3"
"e_4|scene=e&step=4"
)
for e in "${LIST[@]}"; do
  name=${e%%|*}; q=${e#*|}
  if [ -n "$ONLY" ] && [[ ! " $ONLY " =~ " $name " ]]; then continue; fi
  ./shot.sh $OUT/$name.png "$q&fs=${FS:-16}" ${W:-1400} ${H:-860}
  echo "$name $(date +%T)"
done
ls -la $OUT | tail -n +2 | awk '{s+=$5} END {print "img total MB", s/1e6}'
