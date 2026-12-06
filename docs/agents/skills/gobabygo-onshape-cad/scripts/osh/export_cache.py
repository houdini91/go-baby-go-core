# Microversion cache for STL exports: export (and re-check) only the elements whose microversion changed.
# Lanes recorded microversions by hand (mv_l28b.txt, mv_l29.txt) and re-exported anyway; translations 429 after ~10 per-part calls.
# The cache is one JSON file: {element id: {"mv": ..., "dir": unpacked STL dir, "zip": ..., "t": iso time}}.
#   python export_cache.py need  <cache.json> <eid>=<mv> [<eid>=<mv> ...]  -> prints the eids that need an export (exit 0), or
#                                                                           "NONE (all cached)" and exit 3 (skip the export AND the re-check)
#   python export_cache.py done  <cache.json> <eid>=<mv> <zip> <out dir>     -> unpacks the zip (unpack.py rules) and records it
#   python export_cache.py show  <cache.json>
# Get the mvs with ONE page call: bg('mvs', async () => ({ps1: await elMv(PS1), car: await elMv(CARPS)})) -> serve/mvs.json.
import json, os, sys, subprocess, datetime
H = os.path.dirname(os.path.abspath(__file__))
def rd(p): return json.load(open(p)) if os.path.exists(p) else {}
def wr(p, c): tmp = p + '.tmp'; json.dump(c, open(tmp, 'w'), indent=1); os.replace(tmp, p)
cmd, cache = sys.argv[1], sys.argv[2]; c = rd(cache)
if cmd == 'need':
    need = [kv.split('=', 1)[0] for kv in sys.argv[3:] if c.get(kv.split('=', 1)[0], {}).get('mv') != kv.split('=', 1)[1]]
    if not need: print('NONE (all cached):', ', '.join(f"{e} -> {c[e]['dir']}" for e in (kv.split('=')[0] for kv in sys.argv[3:]))); sys.exit(3)
    print(' '.join(need))
elif cmd == 'done':
    e, mv = sys.argv[3].split('=', 1); z, out = sys.argv[4], os.path.abspath(sys.argv[5])
    subprocess.run([sys.executable, os.path.join(H, 'unpack.py'), z, out], check=True)
    c[e] = dict(mv=mv, dir=out, zip=os.path.abspath(z), t=datetime.datetime.now().isoformat(timespec='seconds')); wr(cache, c)
    print('cached', e, mv, '->', out)
elif cmd == 'show':
    print(json.dumps(c, indent=1))
else: sys.exit(__doc__ or 'need | done | show')
