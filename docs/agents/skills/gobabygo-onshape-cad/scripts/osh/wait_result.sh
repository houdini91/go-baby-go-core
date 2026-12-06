#!/usr/bin/env bash
# Background waiter: blocks until the page's bg('<name>', fn) result lands in <serve dir>/<name>.json (written by the loopback sink),
# or until a named export file appears, then prints it once and exits. Run it with run_in_background (or under Monitor) so the lane
# wakes ONCE when Onshape is done, instead of 720 setTimeout polls through model turns (retro: 8.9 h).
# Generalises the lanes' `until [ -s ...zip ]` loops (lane 29) + lane 32's bg()/sink pattern.
# usage: wait_result.sh <serve dir> <name | file.zip | file.stl> [timeout s, default 2700]
# exit:  0 done | 1 page error (incl. a governor STOP / refusal) | 124 timeout (nothing written: the page call may still be running or the tab died)
set -u
DIR=$1; N=$2; TMO=${3:-2700}
case "$N" in *.zip|*.stl|*.json|*.fs|*.txt) F="$DIR/$N" ;; *) F="$DIR/$N.json" ;; esac
t0=$(date +%s)
while [ ! -s "$F" ]; do
  [ $(( $(date +%s) - t0 )) -ge "$TMO" ] && { echo "TIMEOUT after ${TMO}s: no $F"; exit 124; }
  sleep 5
done
el=$(( $(date +%s) - t0 ))
case "$F" in
  *.json) echo "after ${el}s: $(head -c 1500 "$F")"
          if grep -q '"state":"error"' "$F"; then
            grep -q 'STOP' "$F" && echo ">>> governor STOP (429 / 5xx): stop ALL Onshape work now, commit, tell the lead. No retries. \`governor.py status\`"
            grep -q 'REFUSED by governor\|PUSH GATE\|REGEN LOCK\|GOVERNOR' "$F" && echo ">>> refused by the API governor (see the message; \`governor.py status\`)"
            exit 1; fi ;;
  *)      echo "after ${el}s: $F $(stat -c %s "$F") bytes" ;;
esac
exit 0
