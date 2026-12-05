"""load round4c/proofs/r4c_checks.py as a library WITHOUT letting it rewrite its own log/json (round4c is read-only)."""
import io, contextlib
SRC = 'docs/design/onshape-notes/addons/carmount/r1/round4c/proofs/r4c_checks.py'
def load():
    src = open(SRC).read(); cut = src.index("json.dump(OUT, open(R1 + '/round4c")
    G = {'__name__': 'r4c_lib'}
    with contextlib.redirect_stdout(io.StringIO()): exec(compile(src[:cut], SRC, 'exec'), G)
    return G
