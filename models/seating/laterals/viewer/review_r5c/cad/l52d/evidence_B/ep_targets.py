# l52d B: run the skill's edge_probe.py with its target list T replaced by a JSON file (no edit of the skill).
# usage: [CTL=1] <py> ep_targets.py <stl dir> <targets.json>
import os, sys, json
p = os.path.expanduser('~/.claude/skills/gobabygo-onshape-cad/scripts/checks/edge_probe.py'); s = open(p).read()
J = json.load(open(sys.argv[2]))['targets']; sys.argv = [p, sys.argv[1]]
i0 = s.index('T = [('); i1 = s.index('SB, EB = {}, {}')
s = s[:i0] + 'T = ' + repr([(t['label'], t['part'], tuple(t['S'])) for t in J]) + '\n' + s[i1:]
exec(compile(s, p, 'exec'), {'__name__': '__main__', '__file__': p})
