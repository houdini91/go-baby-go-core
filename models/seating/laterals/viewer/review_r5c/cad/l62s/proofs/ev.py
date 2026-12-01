"""fast in-process evaluator of forces_S.py (no validation; the full CLI run with controls is used for the final rows)."""
import os, sys, json, importlib.util, io, contextlib
sys.path.insert(0, os.path.expanduser('~/.claude/skills/gobabygo-design-cycle/scripts'))
import forces
HERE = os.path.dirname(os.path.abspath(__file__))
os.environ.update(CFG=os.path.join(HERE, 'lay_l59b_r3.json'), TH='0', RIM='2.05', CT0='-28.93', CT1='-16.85')
class Rep:
    def __init__(s): s.r = {}
    def add(s, rule, v, note=''): s.r[rule] = v
    def control(s, *a): pass
def ev(spr, LB, BI, KS=1.0):
    os.environ['SPR'] = json.dumps(spr) if spr else ''
    os.environ['LB'] = str(LB); os.environ['BI'] = str(BI); os.environ['KS'] = str(KS)
    sp = importlib.util.spec_from_file_location('spec', os.path.join(HERE, 'forces_S.py')); m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m); rep = Rep(); api = forces.API(rep)
    with contextlib.redirect_stdout(io.StringIO()): m.run(api)
    r = rep.r; return dict(press=r['PRESS-MU02'], press3=r['PRESS-MU03'], ret=r['RETURN'], relatch=r['RELATCH'], solidm=r['SPRING-SOLID'], ins=r['INSERT'], pmin=r['PRESS-MIN'])
if __name__ == '__main__':
    print(ev(None, 16.5, 14.3))
