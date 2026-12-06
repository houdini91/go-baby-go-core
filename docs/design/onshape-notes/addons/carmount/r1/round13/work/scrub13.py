"""Lane A privacy helpers (PR #23, the repo is PUBLIC): no host paths in committed results.
Repo files -> repo-relative, the venv -> <venv>, anything else under a home / temp folder -> <host-path>.
Used by proofs13_l.save() and printres13_l.py; privacy13.py is the commit gate."""
import re

_ABS = re.compile(r'(?:/private)?/(?:Users|home|tmp|var/folders)/[^\s"\'),\]]*')


def _rel(m):
    p = m.group(0)
    if '/site-packages/' in p: return '<venv>/' + p.split('/site-packages/', 1)[1]
    if '.venv' in p: return '<venv>'
    if '/docs/' in p: return 'docs/' + p.split('/docs/', 1)[1]
    return '<host-path>'


def scrub(o):
    if isinstance(o, str): return _ABS.sub(_rel, o)
    if isinstance(o, dict): return {k: scrub(v) for k, v in o.items()}
    if isinstance(o, list): return [scrub(v) for v in o]
    return o


def last_line(s):
    """stderr / traceback -> its last non-empty line only, scrubbed"""
    ls = [l for l in str(s).splitlines() if l.strip()]
    return scrub(ls[-1].strip()) if ls else ''
