#!/bin/bash
# page 11 renders, ONE at a time (memory). Needs: python3 -m http.server 8811 --directory page11/work
cd "$(dirname "$0")"; OUT=../img; mkdir -p $OUT
LIST="hero|hero lock|hero spine11|spine11 spine22|spine22 spine44|spine44 tilt10|tilt10 tilt30|tilt30 extras_rubber|extras extras_foot|extras cutseat|cutseat after|after i1|install i2|install i3|install i4|install i5|install i6|install i7|install lineup|lineup"
for e in $LIST; do
  s=${e%%|*}; c=${e#*|}
  if [ -n "$ONLY" ] && [[ ! " $ONLY " =~ " $s " ]]; then continue; fi
  ./shot.sh $OUT/$s.png $s $c ${W:-1400} ${H:-860}; echo "$s done"
done
