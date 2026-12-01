#!/bin/sh
# l53: FS-kit text = gbg_sidepad_r5c.fs with the ChairPS import after the std import + the kit-PS tail. Usage: mk_kitps.sh <out> [<SPS eid> <SPS mv>]
D=$(cd "$(dirname "$0")" && pwd); E=${2:-ea4d3727f798579d2adb1f0e}; M=${3:-435cac4830bc76bb104fc2d2}
{ sed -n 1,2p $D/gbg_sidepad_r5c.fs; echo "ChairPS::import(path : \"$E\", version : \"$M\");   // l53: the wing source Part Studio (SCRATCH lane39 PS, fs47i)"; sed -n '3,$p' $D/gbg_sidepad_r5c.fs; cat $D/gbg_sidepad_r5c_kitps.fs.tail; } > "$1"
