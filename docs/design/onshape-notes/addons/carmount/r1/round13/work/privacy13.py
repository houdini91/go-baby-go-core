#!/usr/bin/env python3
"""Lane A privacy gate (PR #23 review, 6 Dec: the repo is PUBLIC). Run before every commit on this lane:

    <venv>/bin/python docs/design/onshape-notes/addons/carmount/r1/round13/work/privacy13.py          # staged diff + whole branch
    <venv>/bin/python docs/design/onshape-notes/addons/carmount/r1/round13/work/privacy13.py staged   # staged diff only

Refuses (exit 1) when the staged diff (added lines) or any tracked file at HEAD contains a host path or the house folder:
/Users/, /home/, leos_agent. Prints file:line for each hit. Exit 0 = clean.
A git hook is not used: hooks live in the shared clone's .git (other agents' worktrees), which this lane must not change."""
import re, subprocess, sys

PAT = re.compile(r'/Users/|/home/|leos_agent')


def git(*a):
    return subprocess.run(['git', *a], capture_output=True, text=True).stdout


def staged():
    hits, f = [], None
    for line in git('diff', '--cached', '-U0').splitlines():
        if line.startswith('+++ '): f = line[6:]
        elif line.startswith('+') and not line.startswith('+++') and PAT.search(line) and not (f or '').endswith('privacy13.py'):
            hits.append(f'{f}: {line[1:120]}')                     # the gate's own pattern strings are not leaks
    return hits


def branch():
    out = git('grep', '-n', '-I', '-E', PAT.pattern, 'HEAD', '--', '.', ':!*privacy13.py')
    return [l[:160] for l in out.splitlines() if l.strip()]


if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'all'
    hits = staged() + ([] if mode == 'staged' else branch())
    for h in hits: print('HIT', h)
    print('privacy13:', 'CLEAN' if not hits else f'{len(hits)} hit(s): REFUSE the commit')
    sys.exit(1 if hits else 0)
