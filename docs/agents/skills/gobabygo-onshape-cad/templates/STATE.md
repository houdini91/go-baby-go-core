# <design> state (lane NN, YYYY-MM-DD HH:MM UTC)
<!-- OVERWRITE at every commit point. Keep it <= 2 KB (wc -c). Details go in PROGRESS.md (archive) or cad/lNN/. -->
git: <branch> HEAD <sha> (pushed? y/n). FS in git = <file> (<built in Onshape? which mv>).
Onshape: FS1 mv <8>, PS1 mv <8> (<N> parts), review <8> (<n>/<n> fixed, 0 missing), kit-off <8> (<n>/<n>), carriers L <8> / R <8>.
API: MCP remaining <start> -> <end> (this lane used <n>); <`governor.py status --lane lNN` line: REST used/budget, STOP>.
Scratch elements alive: <none | names + eids> (delete before the lane ends).
Last export: <dir> = PS1 mv <8>; checks: <out dir> (run_checks.sh tag <tag>): <PASS n / FAIL n / UNDETERMINED n>.

## Built vs only in git
1. <change>: BUILT (mv) | GIT ONLY | NOT STARTED — one line, the number that matters.

## Next (in order)
1. ...

## Open owner decisions
- <question> (options; recommendation) — or "none".

## Accepted deviations (not to be re-opened)
- ...

## Live pitfalls (<= 5)
- API: <OK | 429 until HH:MM UTC>. Chrome: <signed in | signed out since HH:MM>.
- ...
