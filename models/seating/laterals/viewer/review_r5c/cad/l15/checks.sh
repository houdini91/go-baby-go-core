# lane 14: l13/checks.sh with the logs in l15/
# lane 13 (from l12/checks.sh, logs to l13/, + lipgap3 + carbon skin). usage: bash l13/checks.sh <stl dir> <tag>
# lane 12: the local check battery on one export. usage: bash l12/checks.sh <stl dir> <tag>   (writes l12/<check>_<tag>.log)
D=$(readlink -f "$1"); T=$2; V=${GBG_VENV:-$(cd "$(dirname "$(readlink -f "$0")")/../../.." && pwd)/.venv}/bin/python
cd "$(dirname "$0")/.."
run() { local n=$1; shift; { "$@" > l15/${n}_$T.log 2>&1; echo "EXIT=$?" >> l15/${n}_$T.log; }; echo "== $n"; tail -12 l15/${n}_$T.log; }
run carwing $V l12/carwing_depth.py "$D"
run lipgap2 $V l12/lipgap2.py "$D"
run lipgap3 $V l13/lipgap3.py "$D"
run carbonskin $V l13/carbon_skin.py "$D"
(cd l10 && { $V -c "import sys; sys.path.insert(0,'../l9'); import sframe; sframe.STL='$D'; exec(open('parentface.py').read().replace('from sframe import *','from sframe import *; STL=\"$D\"'))" > ../l15/parentface_$T.log 2>&1; echo "EXIT=$?" >> ../l15/parentface_$T.log; }); echo "== parentface"; tail -6 l15/parentface_$T.log
run captive $V l11/captive_check.py "$D"
run insert $V l11/insert_check.py "$D"
run wallskin $V l11/wall_skin.py "$D"
# lane 32 (reviews2 mech-strength finding 1): STANDING plug mesh-section sweep t' -14..9 (l32/plug_sweep.py; needs shapely: core venv).
# GATE REV (the reviewer's method) >= 2.0 all along; LIN (beam stress field, honest fibres) reported, gated >= 1.9 (the latch-zone
# channel floor, inherent: l32 PROGRESS). Negative control: lane 30's ps1d export (pins at t' -3.2) MUST fail the REV gate (exit 1).
# GBG_CORE_VENV: a venv with shapely (default: GBG_VENV, else <viewer>/.venv)
# OUT is absolute: l32/plug_sweep.py (through l28/strength_d.py) changes the working directory before it writes its JSON.
G=${GBG_CORE_VENV:-${GBG_VENV:-$(cd ../.. && pwd)/.venv}}/bin/python
run plugsweep env OUT=$PWD/l15 TAGS=${T}_REV GATE=REV MIN=2.0 $G l32/plug_sweep.py "$D" "GBG-SP-AR-L-L-LO-r5c carrier"
run plugsweep_LIN env OUT=$PWD/l15 TAGS=${T}_LIN GATE=LIN MIN=1.9 $G l32/plug_sweep.py "$D" "GBG-SP-AR-L-L-LO-r5c carrier"
run plugsweep_HI env OUT=$PWD/l15 TAGS=${T}_HI GATE=REV MIN=2.0 $G l32/plug_sweep.py "$D/carriers" "GBG-SP-AR-L-L-HI-r5c carrier"
run plugsweep_NC env OUT=$PWD/l15 TAGS=${T}_NC GATE=REV MIN=2.0 $G l32/plug_sweep.py "${GBG_NC_STL:-${GBG_STL_DIR:-$PWD/stl}/l30/stl_ps1d}" "GBG-SP-AR-L-L-LO-r5c carrier"
grep -q "EXIT=1" l15/plugsweep_NC_$T.log && echo "plugsweep negative control: RED as required" || echo "plugsweep negative control: NOT RED -> the sweep is blind"
