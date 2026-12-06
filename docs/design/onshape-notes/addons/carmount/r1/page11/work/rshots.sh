#!/bin/bash
# all page11 shots, one at a time (memory): shot|cfg
cd "$(dirname "$0")"; OUT=../img; mkdir -p $OUT
LIST="hero|hero hinge|hero rail|hero latch_c|latch latch_o|latch latch_top|latch swing|swing a4|swing a5|swing acc_swing|swing tilt10|tilt10 tilt30|tilt30 a10|tilt30 a1|inst a2|inst a3|inst a6|inst a8|inst acc_lock|inst a7|hook a9|hook extras|extras stations|extras lineup|lineup"
for e in $LIST; do
  s=${e%%|*}; c=${e#*|}
  if [ -n "$ONLY" ] && [[ ! " $ONLY " =~ " $s " ]]; then continue; fi
  ./shot.sh $OUT/$s.png $s $c ${W:-1400} ${H:-860}; echo "$s done"
done
