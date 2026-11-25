# lane 17: l16/checks.sh with the logs in l17/
# lane 16: l15/checks.sh with the logs in l17/
# lane 14: l13/checks.sh with the logs in l17/
# lane 13 (from l12/checks.sh, logs to l13/, + lipgap3 + carbon skin). usage: bash l13/checks.sh <stl dir> <tag>
# lane 12: the local check battery on one export. usage: bash l12/checks.sh <stl dir> <tag>   (writes l12/<check>_<tag>.log)
D=$(readlink -f "$1"); T=$2; V=/tmp/claude-1000/-home-mikey-mikey/361a8116-886a-46f6-82ed-6fdd40aedccb/scratchpad/l10venv/bin/python
cd "$(dirname "$0")/.."
run() { local n=$1; shift; { "$@" > l17/${n}_$T.log 2>&1; echo "EXIT=$?" >> l17/${n}_$T.log; }; echo "== $n"; tail -12 l17/${n}_$T.log; }
run carwing $V l12/carwing_depth.py "$D"
run lipgap2 $V l12/lipgap2.py "$D"
run lipgap3 $V l13/lipgap3.py "$D"
run carbonskin $V l13/carbon_skin.py "$D"
(cd l10 && { $V -c "import sys; sys.path.insert(0,'../l9'); import sframe; sframe.STL='$D'; exec(open('parentface.py').read().replace('from sframe import *','from sframe import *; STL=\"$D\"'))" > ../l17/parentface_$T.log 2>&1; echo "EXIT=$?" >> ../l17/parentface_$T.log; }); echo "== parentface"; tail -6 l17/parentface_$T.log
run captive $V l11/captive_check.py "$D"
run insert $V l11/insert_check.py "$D"
run wallskin $V l11/wall_skin.py "$D"
