# lane 30 (copy of lane 29): the full local battery on an export. usage: bash l29/run_all.sh <stl dir> <tag>
cd ~/gbg-wt/r5c-x/models/seating/laterals/viewer/review_r5c/cad
D=$1; T=$2; S=/tmp/claude-1000/-home-mikey-mikey/361a8116-886a-46f6-82ed-6fdd40aedccb/scratchpad; V=$S/l10venv/bin/python
r() { local n=$1; shift; { timeout 1800 "$@" > l30/${n}_$T.log 2>&1; echo "EXIT=$?" >> l30/${n}_$T.log; }; }
r latch_checks $V -u l29/latch_checks.py $D $S/stl_8cb5 &
for c in CTL CTL5 CTL8 CTLT; do r latch_checks_$c env $c=1 $V -u l29/latch_checks.py $D & done
r print_audit $V -u l29/print_audit.py $D &
r print_audit_zup env BTN_ZUP=1 $V -u l29/print_audit.py $D &
r latch_reach $V -u l29/latch_reach.py $D &
r latch_reach_CTL env CTL=1 $V -u l29/latch_reach.py $D &
r kitsharp $V -u l17/kit_sharp.py $D --scene &
r pinch_push $V -u l20/pinch_push.py $D &
r carwing $V -u l12/carwing_depth.py $D &
r channel_skin $V -u l28/channel_skin.py $D &
wait
