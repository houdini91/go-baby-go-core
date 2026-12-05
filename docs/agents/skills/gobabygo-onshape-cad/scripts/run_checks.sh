#!/usr/bin/env bash
# The local check battery on ONE export, in parallel, every check beside its negative control.
# Merges cad/l30/run_all.sh (be1c4a7) + cad/l15/checks.sh (214a9a8): same checks, same gates, paths as arguments.
# usage: run_checks.sh [<stl dir> (default $GBG_STL_DIR)] [tag] [out dir]         (logs: <out>/<check>_<tag>.log, each ends with EXIT=<code>)
# env (same names as the repo batteries after fa56525):
#        GBG_VENV       venv with trimesh + manifold3d + scipy + matplotlib (default: the session l10venv, else the core viewer venv)
#        GBG_CORE_VENV  venv for the strength sweep, with shapely (default: the go-baby-go-core viewer venv, else GBG_VENV)
#        GBG_NC_STL     an export that MUST fail the plug-sweep gate (lane 30's ps1d, pins at t' -3.2) = the sweep's negative control
#        OLD            previous export dir: latch_checks D3b (wing child-side face unchanged) compares against it
#        GBG_EXHAUST  repo viewer/exhaust (strength model), see scripts/strength/strength_d.py
#        ONLY     space-separated subset of check names to run (default: all)
# Read the summary at the end: a check whose control is NOT red is blind -- its PASS means nothing.
set -u
K=$(cd "$(dirname "$0")" && pwd); CK=$K/checks; ST=$K/strength
D=$(readlink -f "${1:-${GBG_STL_DIR:?pass the stl dir or set GBG_STL_DIR}}"); T=${2:-run}; O=$(readlink -f "${3:-.}"); mkdir -p "$O"
SP=${GBG_SCRATCH:-/nonexistent}   # optional scratch dir holding l10venv/
CORE=${GBG_REPO:-$HOME/go-baby-go-core}/models/seating/laterals/viewer/.venv
GBG_VENV=${GBG_VENV:-$( [ -x $SP/l10venv/bin/python ] && echo $SP/l10venv || echo $CORE )}; GBG_CORE_VENV=${GBG_CORE_VENV:-$( [ -x $CORE/bin/python ] && echo $CORE || echo $GBG_VENV )}
PY=$GBG_VENV/bin/python; PYS=$GBG_CORE_VENV/bin/python
OLD=${OLD:-}; NC_DIR=${GBG_NC_STL:-}; ONLY=${ONLY:-}
[ -x "$PY" ] || { echo "GBG_VENV=$GBG_VENV has no bin/python"; exit 2; }
want() { [ -z "$ONLY" ] || [[ " $ONLY " == *" $1 "* ]]; }
r() { local n=$1; shift; want "${n%%_CTL*}" || want "$n" || return 0; { timeout 1800 "$@" > "$O/${n}_$T.log" 2>&1; echo "EXIT=$?" >> "$O/${n}_$T.log"; } & }
cd "$O"
r latch_checks        $PY -u $CK/latch_checks.py "$D" $OLD
for c in CTL CTL5 CTL8 CTLT; do r latch_checks_$c env $c=1 $PY -u $CK/latch_checks.py "$D"; done
r print_audit         $PY -u $CK/print_audit_latch.py "$D"
r print_audit_zup     env BTN_ZUP=1 $PY -u $CK/print_audit_latch.py "$D"
r latch_reach         $PY -u $CK/latch_reach.py "$D"
r latch_reach_CTL     env CTL=1 $PY -u $CK/latch_reach.py "$D"
r edge_probe          $PY -u $CK/edge_probe.py "$D"
r edge_probe_CTL      env CTL=1 $PY -u $CK/edge_probe.py "$D"
r kitsharp            $PY -u $CK/kit_sharp.py "$D" --scene
r kitsharp_CTL        $PY -u $CK/kit_sharp.py "$D" --scene --rmin 3
r pinch_push          $PY -u $CK/pinch_push.py "$D"
r pinch_probe         $PY -u $CK/pinch_probe.py 8.9 "$D"   # U = full press (STROKE 8.9)
r carwing             $PY -u $CK/carwing_depth.py "$D"
r channel_skin        $PY -u $CK/channel_skin.py "$D"
r lipgap3             $PY -u $CK/lipgap3.py "$D"
r carbonskin          $PY -u $CK/carbon_skin.py "$D"
r carbonskin_CTL      env SKIN=3 $PY -u $CK/carbon_skin.py "$D"
[ -d "$D/carriers" ] && r armrest $PY -u $CK/armrest_sweep.py "$D" carriers
if [ -x "$PYS" ]; then
  r plugsweep         env OUT="$O" TAGS=${T}_REV GATE=REV MIN=2.0 $PYS $ST/plug_sweep.py "$D" "GBG-SP-AR-L-L-LO-r5c carrier"
  r plugsweep_LIN     env OUT="$O" TAGS=${T}_LIN GATE=LIN MIN=1.9 $PYS $ST/plug_sweep.py "$D" "GBG-SP-AR-L-L-LO-r5c carrier"
  [ -d "$D/carriers" ] && r plugsweep_HI env OUT="$O" TAGS=${T}_HI GATE=REV MIN=2.0 $PYS $ST/plug_sweep.py "$D/carriers" "GBG-SP-AR-L-L-HI-r5c carrier"
  [ -n "$NC_DIR" ] && r plugsweep_CTL env OUT="$O" TAGS=${T}_NC GATE=REV MIN=2.0 $PYS $ST/plug_sweep.py "$NC_DIR" "GBG-SP-AR-L-L-LO-r5c carrier"
fi
wait
echo "== summary ($O, tag $T)"
for f in "$O"/*_"$T".log; do printf '%-22s %s  %s\n' "$(basename "$f" _"$T".log)" "$(tail -1 "$f")" "$(grep -c -E 'FAIL|NO .* mesh|Traceback' "$f") fail/err lines"; done
# plug sweep control: RED only for the right reason = gate exit 1, no Traceback, and its JSON written (lane 32's l15/checks.sh
# went RED by crashing while writing the JSON after a chdir: fixed in r5c-mergeprep 83749d8; here OUT is absolute).
if [ -f "$O/plugsweep_CTL_$T.log" ]; then
  if grep -q "EXIT=1" "$O/plugsweep_CTL_$T.log" && ! grep -q Traceback "$O/plugsweep_CTL_$T.log" && [ -s "$O/plug_sweep_${T}_NC.json" ]; then
    echo "plugsweep negative control: RED by the gate (json written, no crash), as required"
  else echo "plugsweep negative control: NOT RED by the gate (crash or pass) -> the sweep is blind / broken"; fi
fi
for f in "$O"/plugsweep*_"$T".log; do [ -f "$f" ] && grep -q Traceback "$f" && echo "CRASH in $(basename "$f"): a crash is not a gate result"; done
echo "Controls (*_CTL*) must show the defect (FAIL lines / reachable / EXIT=1). A control that comes back clean = that check is blind."
