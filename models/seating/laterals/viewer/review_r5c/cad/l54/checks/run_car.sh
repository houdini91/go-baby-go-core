#!/bin/sh
# l54: carrier-set checks on the kit-only carrier studio export (stl_l54/carriers): HI/LO plug sweep x 8 (right = mirrored), NC control,
# arm-rest sweep, kit_sharp on the carriers (+ rmin 3 control). Logs in l54/checks.
cd /home/mikey/gbg-wt/r5c-x/models/seating/laterals/viewer/review_r5c/cad; SK=$HOME/.claude/skills/gobabygo-onshape-cad
PY=$HOME/go-baby-go-core/models/seating/laterals/viewer/.venv/bin/python; O=l54/checks
for v in L-S-LO L-S-HI L-L-LO L-L-HI; do
  OUT=$O TAGS=l54_$v GATE=REV MIN=2.0 $PY -u $SK/scripts/strength/plug_sweep.py $PWD/stl_l54/carriers "GBG-SP-AR-$v-r5c carrier" > $O/plugsweep_$v.log 2>&1; echo "EXIT=$?" >> $O/plugsweep_$v.log
  OUT=$O TAGS=l54_R$v GATE=REV MIN=2.0 $PY -u $SK/scripts/strength/plug_sweep.py $PWD/l54/mir "GBG-SP-AR-$v-r5c carrier MIRRORED-FROM-R" > $O/plugsweep_R_$v.log 2>&1; echo "EXIT=$?" >> $O/plugsweep_R_$v.log
done
OUT=$O TAGS=l54_NC GATE=REV MIN=2.0 $PY -u $SK/scripts/strength/plug_sweep.py /tmp/claude-1000/-home-mikey-mikey/361a8116-886a-46f6-82ed-6fdd40aedccb/scratchpad/l30/stl_ps1d "GBG-SP-AR-L-L-LO-r5c carrier" > $O/plugsweep_CTL.log 2>&1; echo "EXIT=$?" >> $O/plugsweep_CTL.log
[ -n "$PLUGONLY" ] || $PY -u $SK/scripts/checks/armrest_sweep.py stl_l54 carriers > $O/armrest_l54.log 2>&1; echo "EXIT=$?" >> $O/armrest_l54.log
[ -n "$PLUGONLY" ] || $PY -u $SK/scripts/checks/kit_sharp.py stl_l54/carriers --scene > $O/kitsharp_car.log 2>&1; echo "EXIT=$?" >> $O/kitsharp_car.log
[ -n "$PLUGONLY" ] || $PY -u $SK/scripts/checks/kit_sharp.py stl_l54/carriers --scene --rmin 3 > $O/kitsharp_car_CTL.log 2>&1; echo "EXIT=$?" >> $O/kitsharp_car_CTL.log
echo ALLDONE
