#!/usr/bin/env bash
# Car mount acceptance checks on ONE STL folder (the milestone export, or a concept folder), in parallel, every check beside its
# negative control, one PASS / FAIL / UNDETERMINED table at the end (RESULTS.md + results.json in the out dir).
#
# usage: run_cm_checks.sh <stl dir> [tag] [out dir]          (run it with run_in_background; never poll it in model turns)
# env:   GBG_VENV   venv with trimesh + manifold3d + scipy + shapely + networkx (default: the session l10venv)
#        ONLY       space-separated subset: canon baseref teeth clash ahead drop ligaments backgap trap print pinch edges
#        JOBS       parallel jobs (default: nproc - 1)
#        CONSTANTS  a HANDOFF constants.json to override roles.json design numbers (default: r1/round12/HANDOFF/constants.json if present)
#
# Layers:  1. cm_mesh.py canon      the ONLY new mesh-loading layer: names -> roles, units, sides, chair frame scenes
#          2. cm_checks.py          round-11 proofs (proofs11.layout_check / vol / verdict, build11.place) measured from the meshes
#          3. design-cycle tools    probe.py trap, printcheck.py, pinch.py (each runs its own control)
#          4. CAD-skill tool        kit_sharp.py --scene (R1.5 edge audit) + its --rmin 3 control
# A check whose control is not red is UNDETERMINED; a missing part is "could not look" = UNDETERMINED; neither is a PASS.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
DC=$HOME/.claude/skills/gobabygo-design-cycle/scripts
CK=$HOME/.claude/skills/gobabygo-onshape-cad/scripts/checks
SP=<scratchpad>
SRC=$(readlink -f "${1:?pass the STL dir}"); TAG=${2:-run}; OUT=$(readlink -f "${3:-./cm_$TAG}")
GBG_VENV=${GBG_VENV:-$SP/l10venv}; PY=$GBG_VENV/bin/python
[ -x "$PY" ] || { echo "GBG_VENV=$GBG_VENV has no bin/python"; exit 2; }
# memory decides the parallelism: pinch / kit_sharp jobs take 1-3 GB each on dense meshes (15 parallel got OOM-killed on 2026-12-04)
MEMG=$(( $(awk '/MemAvailable/{print $2}' /proc/meminfo) / 1048576 )); NJ=$(( MEMG / 3 )); [ $NJ -lt 1 ] && NJ=1; [ $NJ -gt $(( $(nproc) - 1 )) ] && NJ=$(( $(nproc) - 1 ))
JOBS=${JOBS:-$NJ}; ONLY=${ONLY:-}
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
mkdir -p "$OUT/logs"; C=$OUT/canon; L=$OUT/logs
want() { [ -z "$ONLY" ] || [[ " $ONLY " == *" $1 "* ]]; }
t0=$(date +%s)

# 1. canonical folder (serial; everything else reads it)
if want canon || [ ! -f "$C/manifest.json" ]; then
  $PY "$HERE/cm_mesh.py" canon "$SRC" "$C" ${CONSTANTS:+--constants "$CONSTANTS"} > "$L/canon.log" 2>&1; rc=$?
  echo "EXIT=$rc" >> "$L/canon.log"; cat "$L/canon.log"
  [ $rc -eq 0 ] || { echo "canon failed (exit $rc): could not look"; $PY "$HERE/cm_summary.py" "$OUT" "$TAG"; exit 2; }
fi
eval "$($PY - "$C" <<'EOF'
import json, sys
m = json.load(open(sys.argv[1] + '/manifest.json')); d = m['design']
print('TILTS="%s"' % ' '.join(str(t) for t in m['tilts']))
print('XR=%s' % d['XR']); print('ACC="%s"' % ' '.join(str(y) for y in d['ACCESS_Y'])); print('LRY="%s"' % ' '.join(str(y) for y in d['LOCK_RUNNER_Y']))
print('PARTS="%s"' % ' '.join(k for k in m['parts'] if not k.startswith('chair_') or k == 'chair_base'))
EOF
)"

# 2. the job list: one line per job = "<name>\t<command>"; controls run inside each job
JL=$OUT/jobs.tsv; : > "$JL"
job() { printf '%s\t%s\n' "$1" "$2" >> "$JL"; }
for c in baseref teeth clash ahead drop ligaments backgap; do want $c && job "$c" "$PY $HERE/cm_checks.py $C $c"; done
if want trap; then
  for ya in $ACC; do
    job "trap_base_y${ya%.*}" "$PY $DC/probe.py trap $C/parts --fixed chair_base --box=10,$(echo "$ya-12" | bc),-4:60,$(echo "$ya+12" | bc),34 --step 0.5 --into 0,0,-1 --ctl-at $(echo "$XR-22" | bc),$ya,26 --concept 'access hole y $ya, chair off'"
  done
  for t in $TILTS; do for y in $LRY; do
    job "trap_runT${t}_y${y%.*}" "$PY $DC/probe.py trap $C/parts --fixed runner_T${t}_L --box=$(echo "$XR-16" | bc),$(echo "$y-12" | bc),-40:$(echo "$XR+10" | bc),$(echo "$y+12" | bc),12 --step 0.5 --into 0,0,-1 --ctl-at $(echo "$XR-10" | bc),$y,3 --concept 'runner T$t lock hole y $y, chair off'"
  done; done
fi
if want print; then
  for p in $PARTS; do
    up=$($PY -c "
import json,sys; u=json.load(open('$HERE/roles.json'))['print_up']; p='$p'
k = p if p in u else ('runner_'+p[-1] if p.startswith('runner_') else p.split('_T')[0].split('_')[0])
print(u.get(k,''))")
    [ -n "$up" ] && job "print_$p" "$PY $DC/printcheck.py $C/parts/$p.stl --up=$up --units m --concept '$p up $up'"
  done
  # reference (not judged): the UNMODIFIED chair base in the same orientation, so new print problems can be told from old ones
  up=$($PY -c "import json; print(json.load(open('$HERE/roles.json'))['print_up']['chair_base'])")
  job "print_chair_base_ORIG_REF" "$PY $DC/printcheck.py $HOME/research/onshape/gobabygo/chair_mesh/chair_base.stl --up=$up --units mm --concept 'UNMODIFIED chair base (reference)'"
fi
if want pinch; then
  KEEP="~((np.abs(np.abs(x)-$XR) < 9.6) & (z < 6.6))"      # inside the channels the chair is guided by the rail: not finger-accessible
  for t in $TILTS; do for s in L R; do
    job "pinch_slide_T${t}_$s" "$PY $DC/pinch.py $C/pinch/T${t}_p0 --moving moving_$s --fixed runner_$s --push 0,1,0 --travel 50 --keep '$KEEP' --concept 'T$t $s: slide back 50 -> 0'"
    job "pinch_drop_T${t}_$s" "$PY $DC/pinch.py $C/pinch/T${t}_p50 --moving moving_$s --fixed runner_$s --push 0,0,-1 --travel 30 --keep '$KEEP' --concept 'T$t $s: drop at +50 (last 30 mm)'"
  done; done
  [ -f "$C/pinch/T0_p0/moving_dock.stl" ] && job "pinch_dock_T0" "$PY $DC/pinch.py $C/pinch/T0_p0 --moving moving_dock --fixed $(cd $C/pinch/T0_p0 && ls dock_*.stl 2>/dev/null | sed 's/\.stl//' | paste -sd,) --push 0,1,0 --travel 50 --concept 'T0 key docks on the stack (reference stack pose)'"
fi
if want edges; then
  for t in $TILTS; do
    job "edges_T$t" "$PY $CK/kit_sharp.py $C/scenes/T${t}_p0 --scene"
    job "edges_T${t}_CTL" "$PY $CK/kit_sharp.py $C/scenes/T${t}_p0 --scene --rmin 3"
  done
fi
n=$(wc -l < "$JL"); echo "== $n jobs, $JOBS parallel ($(date -u +%H:%M:%S) UTC)"
# 3. run: each job writes logs/<name>.log ending with EXIT=<code>, 30 min cap each
export L
tr '\n' '\0' < "$JL" | xargs -0 -P "$JOBS" -I{} bash -c '
  line="$1"; name=${line%%$'"'"'\t'"'"'*}; cmd=${line#*$'"'"'\t'"'"'}
  s=$(date +%s); timeout 1800 bash -c "$cmd" > "$L/$name.log" 2>&1; rc=$?
  echo "SECONDS=$(( $(date +%s) - s ))" >> "$L/$name.log"; echo "EXIT=$rc" >> "$L/$name.log"' _ {}
# 4. one table
echo "== wall time $(( $(date +%s) - t0 )) s"
$PY "$HERE/cm_summary.py" "$OUT" "$TAG" "$(( $(date +%s) - t0 ))"
