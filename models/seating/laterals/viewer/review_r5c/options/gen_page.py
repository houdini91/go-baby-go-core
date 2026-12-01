# Writes index.html (static: images + tables from options.json, pins.json, interfere_*.json). Run after the gen_* and render steps.
import json, html
O = json.load(open('options.json')); PN = json.load(open('pin_study.json'))
I1 = json.load(open('interfere_43a901a2.json')); I2 = json.load(open('interfere_0fce541f.json'))
def key(r): return (r['a'].replace(' (1)', ''), r['b'].replace(' (1)', ''))
def merge():
    rows = {}
    for lab, J in (('old', I1), ('new', I2)):
        for r in J['pairs']:
            k = key(r)
            e = rows.setdefault(k, dict(a=k[0], b=k[1], kind=r['kind'], note=r['note'], S=r['S'], size=r['size'], old={}, new={}))
            e[lab][r['side']] = r['vol']
    return sorted(rows.values(), key=lambda e: -max(list(e['old'].values()) + list(e['new'].values()) + [0]))
VERDICT = {
 ('AR-L-L-LO-r5c carrier', 'left_wing'): ('NOT deliberate', 'plug side faces vs the socket walls in the plug\'s rear 10 mm (t\' -1..9), both walls, up to 2.8 deep, z 212-297. Still in the re-export. CAD lane to check the rear wedge / socket width.'),
 ('AR-L-L-LO-r5c carrier', 'RD-r5c release rod Ø4'): ('fixed in re-export', 'rod vs its channel in the collar (t\' -21..-13)'),
 ('AR-L-L-LO-r5c carrier', 'DP-D1-T0-r5c depth piece'): ('fixed in re-export', 'tenon vs depth piece, 1.3 deep'),
 ('BT-r5c button', 'TS-r5c tell sleeve (orange)'): ('fixed in re-export', 'cap vs sleeve'),
 ('HW-M5x20K static pin M5x20 DIN 7991 z 266', 'left_wing'): ('open (fix pushed, regen pending)', 'countersunk head vs its seat on the low-z side (sheared cone); CAD lane commit 14e2a5f'),
 ('HW-M5x20K static pin M5x20 DIN 7991 z 222', 'left_wing'): ('open (fix pushed, regen pending)', 'same as above'),
 ('CT-r5c catch', 'left_wing'): ('fixed in re-export', 'catch 0.7 into the notch floor'),
 ('DP-D1-T0-r5c depth piece', 'PD-r5c pad shell'): ('contact', '0.07 thick face contact'),
 ('DP-D1-T0-r5c depth piece', 'RG-r5c clip ring'): ('contact', '0.05 thick face contact'),
}
def verdict(e):
    k = (e['a'], e['b'].replace('right_wing', 'left_wing').replace('AR-R-', 'AR-L-'))
    k2 = (e['a'].replace('AR-R-', 'AR-L-'), e['b'].replace('right_wing', 'left_wing'))
    for kk in (k, k2):
        for vk, v in VERDICT.items():
            if kk[0].startswith(vk[0]) and kk[1].startswith(vk[1]): return v
    if 'spring' in e['a'] + e['b'] and 'wing' in e['b']: return ('deliberate', 'return-spring rear ends preloaded on the pocket\'s rear wall (0.3 mm3); gone in the re-export')
    if e['note']: return ('deliberate', e['note'].replace('deliberate: ', ''))
    return ('check', '')
def vol(d):
    if not d: return '<span class="z">0</span>'
    v = sorted(set(round(x, 2) for x in d.values())); return ' / '.join(f'{x:g}' for x in v)
rows = merge()
seen = set(); trs = []
for e in rows:
    k = (e['a'].replace('AR-R-', 'AR-L-'), e['b'].replace('right_wing', 'left_wing').replace('AR-R-', 'AR-L-'))
    if k in seen: continue
    seen.add(k); v, why = verdict(e)
    cls = {'deliberate': 'ok', 'contact': 'ok', 'NOT deliberate': 'bad', 'check': 'bad'}.get(v, 'fix' if v.startswith('fixed') else 'warn')
    trs.append(f'<tr class="{cls}"><td>{html.escape(e["a"])}</td><td>{html.escape(k[1])}</td><td>{e["kind"]}</td><td class="n">{vol(e["old"])}</td><td class="n">{vol(e["new"])}</td>'
               f'<td class="n">{e["S"][0]:.0f}, {e["S"][1]:.0f}, {e["S"][2]:.0f}</td><td><b>{v}</b> {html.escape(why)}</td></tr>')
exp_old = {x['part'].replace('29', 'L'): x for x in I1['exposure']}; exp_new = {x['part'].replace('22', 'L'): x for x in I2['exposure']}
etr = []
for k in exp_old:
    a, b = exp_old[k], exp_new.get(k, {})
    bad = a['exposed_pct'] > 1 or b.get('exposed_pct', 0) > 1
    etr.append(f'<tr class="{"bad" if bad else "ok"}"><td>{html.escape(k.replace("Ø2 x L", "Ø2"))}</td><td class="n">{a["exposed_pct"]}</td><td class="n">{b.get("exposed_pct", "")}</td><td class="n">{", ".join(str(round(v)) for v in a.get("where_world", [])) or "-"}</td></tr>')
def views(prefix):
    return ''.join(f'<figure><img src="img/{prefix}_{v}.png" loading="lazy"><figcaption>{c}</figcaption></figure>' for v, c in [('parent', 'parent side (from +x, beside the chair)'), ('front', 'front'), ('34', '3/4, kit on'), ('close', 'close-up')])
pa = {d['t']: d for d in PN['a']}
H = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Mount X: pick the button placement (design studies)</title>
<style>
body{{font:16px/1.5 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;margin:0;color:#1d232a;background:#fafbfc}}
main{{max-width:1900px;margin:0 auto;padding:24px 28px 80px}}
h1{{font-size:30px;margin:0 0 6px}} h2{{font-size:24px;margin:44px 0 10px;border-top:1px solid #dde2e7;padding-top:24px}} h3{{margin:18px 0 6px}}
.study{{background:#fff4e8;border:1px solid #ffc999;border-radius:8px;padding:10px 14px;margin:12px 0 18px}}
.cols{{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}} .cols4{{display:grid;grid-template-columns:repeat(5,1fr);gap:12px}}
.col h3{{font-size:21px;margin:0 0 4px}} .col p{{margin:4px 0}}
figure{{margin:0 0 14px}} figure img{{width:100%;display:block;border-radius:6px;border:1px solid #e3e6ea;background:#f3f4f6}}
figcaption{{font-size:13px;color:#5b6570;margin-top:3px}}
.rec{{background:#eaf6ee;border:1px solid #9fd5ae;border-radius:8px;padding:12px 16px;margin:16px 0}}
table{{border-collapse:collapse;font-size:14px;width:100%}} td,th{{border-bottom:1px solid #e3e6ea;padding:5px 8px;text-align:left;vertical-align:top}} th{{background:#f0f2f4}}
td.n{{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}} tr.bad td{{background:#fdecec}} tr.warn td{{background:#fff7e0}} tr.fix td{{background:#eef6ff}} .z{{color:#9aa3ab}}
.tag{{display:inline-block;font-size:12px;border-radius:4px;padding:1px 6px;background:#e9edf1;margin-right:4px}}
.small{{font-size:13px;color:#5b6570}}
</style></head><body><main>
<h1>Mount X: pick the button placement</h1>
<div class="study"><b>Design studies, not CAD.</b> A and B are mesh edits on the real r5c parts (Onshape export, microversion 43a901a2): the real carrier and the real button and tell-sleeve meshes. The carrier in front of the socket is re-meshed from a 0.25 mm distance field, so its edges come out slightly softer than in CAD. The CAD lane will rebuild whichever one you pick exactly in Onshape. Today's carrier is shown exactly as exported.</div>

<h2>1. Pick the button placement</h2>
<div class="cols">
 <div class="col"><h3>Today (r5c as built)</h3>
  <p>A block pod (19 × 32) stands 13.7 in front of the collar. Its flat top reads as a <b>ledge</b>, the cap <b>notches the collar's front wall</b>, and the pod <b>ends abruptly at z 228</b>. The stem's foot (orange, lower left in the close-up) sits outside the arm.</p></div>
 <div class="col"><h3>A: smooth pod, same button</h3>
  <p><b>Looks:</b> one soft shape grows out of the collar and the arm. Its top runs up into the collar's face (no ledge). A faired thumb cove carries the land round the cap, so nothing notches the wall. The bottom runs down over the stem into the arm.</p>
  <p><b>Press:</b> the same as today: same position, same direction (d', 37° off straight-in). Crown at |x| 164.1.</p>
  <p><b>Build:</b> a loft/boundary surface plus a swept cove fillet. The land's front edge is the |x| 164.5 trim, only about 0.3 in front of the bore. The stem's foot must move about 1 mm inboard to get a real wall.</p></div>
 <div class="col"><h3>B: flush in the collar's flat face</h3>
  <p><b>Looks:</b> no pod. The collar already has a flat face on its parent side (the |x| 164.5 trim). B carries that face forward and down as <b>one flat face</b>, and the button sits flush in it. It has the fewest lines of the three.</p>
  <p><b>Press:</b> straight in toward the chair (−x), normal to the face, with the collar's child side as the squeeze reaction. The crown is flush at |x| 164.5, so nothing stands proud of the arm-rest line.</p>
  <p><b>Build:</b> extend one planar face and blend it into the arm. Turn the bore 37°. Make a new stem down to the rod's front end (centre t' −27.5, z 244, the same height and t' as today).</p></div>
</div>
<div class="cols">
 <div class="col">{views('now')}</div>
 <div class="col">{views('A')}</div>
 <div class="col">{views('B')}</div>
</div>
<div class="rec"><b>Recommendation: B.</b> It answers all three complaints, because there is no pod left to have a ledge, a notch or an abrupt end, and it has the cleanest surface: one flat face that the collar already has. Pressing straight in toward the chair is the natural squeeze. Because the press now has a rearward component (0.61 mm per mm of travel), the stem can push the rod's front end directly, so one of the two cascaded 45° wedges in the press-force problem could go. That needs the CAD lane's press-force re-run before we claim it. Choose A if you want today's press direction and position untouched.
<br><span class="small">Why B is not at t' −18, as first asked: the collar is only 11 wide (t' −23.3 to −12.3), and a 12 × 24 cap needs about 19 for its lip and walls. The face cannot grow rearward (the wing's lip is at t' −14.3, and a straight-in bore runs rearward). Because the |x| 164.5 line runs diagonally across the corner, the flat face can only grow forward, so its centre lands at t' −27.5. A literal t' −18 button with its crown at x ≤ 164.5 would sit about 7 mm deep. Option D: I found no third placement that is clearly better and still buildable, so there is no D.</span></div>
<p class="small">Numbers (options.json): carrier |x|max is 164.5 in A and B. Clash with the real button, cap and sleeve: A {O['clash_A_button']} / {O['clash_A_tell']} mm³, B {O['clash_B_cap']} / {O['clash_B_tell']} mm³. B's cap is turned {O['theta_deg']}° about z, centre S {O['B_cap_centre_S']}.</p>

<h2>2. Pin-hole crescent (kit off, wing outer face)</h2>
<p>The two optional M5 pins (t' −7, z 222 / 266) are countersunk into the steep front of the bulge, so the 90° countersink breaks out on the low (front) side and leaves a crescent. A full-circle land (R 5.5) needs to be this deep:</p>
<table style="max-width:900px"><tr><th>t'</th><th>z 222</th><th>z 266</th><th></th></tr>
{''.join(f"<tr><td>{t}</td><td class='n'>{PN['scan_land_depth_R5.5']['z222'][t]}</td><td class='n'>{PN['scan_land_depth_R5.5']['z266'][t]}</td><td class='small'>{'today' if t=='-7.0' else 'b2' if t=='-3.0' else 'first t\' with ≤ 1.0 at both' if t=='+2.5' else ''}</td></tr>" for t in ['-7.0','-5.0','-3.0','-1.0','+1.0','+2.0','+2.5','+3.0','+5.0'])}
</table>
<p class="small">The land is ≤ 1 mm deep from t' ≈ +2.5. That is inside the plug (it runs to t' ≈ 10), but the <b>low</b> pin's nut would hit the catch and its spring, which fill t' 2..8 below z 233. So the low pin can only go as far rear as t' −3.2. The high pin can reach +2.5 (its nut clears the return springs, whose top is z 257).</p>
<div class="cols4">
{''.join(f'<div><h3>{t}</h3><figure><img src="img/pin_{k}_zoom.png" loading="lazy"><figcaption>{c}</figcaption></figure><figure><img src="img/pin_{k}.png" loading="lazy"></figure></div>' for k, t, c in [
 ('now', 'Today', 'countersink at t\' −7: crescent on the front side'),
 ('a', '(a) flat land', f'full-circle land at t\' −7, {PN["a"][0]["depth"]} / {PN["a"][1]["depth"]} deep; it cuts into the leading-edge roll'),
 ('b', '(b) rearward', f'high pin t\' +2.5 (land {PN["b"][1]["depth"]}), low pin t\' −3.2 (land {PN["b"][0]["depth"]}), not on one line'),
 ('b2', '(b2) both at t\' −3.2', f'one vertical line, lands {PN["b2"][0]["depth"]} / {PN["b2"][1]["depth"]} deep, R1.5 rim'),
 ('c', '(c) blended rim', 'today\'s countersink, rim blended R ~3 into the surface: a soft dish')])}
</div>
<div class="rec"><b>Recommendation: (b2).</b> Move both pins to t' −3.2 with a flat full-circle land (about 1.5 deep, R1.5 rim). The holes read as round and deliberate, they stay on one vertical line, and they clear the leading-edge roll. The cost is that both nut pockets move 3.7 rearward inside the plug, leaving about 0.5 to the catch, which the CAD lane must confirm. (c) is the zero-change fallback: it is soft, but it still reads as a dent on the front side. (a) is the worst: its land wall is 2.4 tall and it bites into the leading edge.</div>

<h2>3. Interference, review setting</h2>
<p>Every kit pair and every kit-vs-chair pair, both sides, using manifold3d intersection volume (mm³). <b>43a901a2</b> is the export these studies use. <b>0fce541f</b> is the CAD lane's re-export from today (carbon pins 22, rod and depth fixes). Where left and right differ, the value shows L / R. Location is the S-frame centre (d', t', z) of the overlap. Overlaps under 0.005 mm³ count as contact and are left out.</p>
<table><tr><th>part</th><th>vs</th><th>kind</th><th>43a901a2</th><th>0fce541f</th><th>where (S)</th><th>verdict</th></tr>
{''.join(trs)}</table>
<h3>Does anything poke through? (exposure)</h3>
<p>For each part that should be hidden, 600 points are sampled on its surface. A point counts as exposed if a ray in any of 14 directions escapes the whole assembly (left side).</p>
<table style="max-width:1000px"><tr><th>part</th><th>% exposed 43a901a2</th><th>% exposed 0fce541f</th><th>where (world, 43a901a2)</th></tr>{''.join(etr)}</table>
<div class="cols" style="margin-top:14px">
 <figure><img src="img/chk_pins_old_side.png"><figcaption><b>The "pipe" in the arm:</b> in 43a901a2 a 29 mm carbon pin (red) comes out under the arm's bend.</figcaption></figure>
 <figure><img src="img/chk_pins_new_side.png"><figcaption>0fce541f: the pins are 22 mm and stay inside.</figcaption></figure>
 <figure><img src="img/chk_pad_child.png"><figcaption><b>The yellow part out of the pad:</b> the 20 mm foam block (yellow) shows past the neoprene cover's edge on the child face. 166 mm³ of foam lies outside the cover's hull, in both exports. Fix: round the foam's edges to the cover's inside radius, or shrink the foam by about 1 mm.</figcaption></figure>
</div>
<p class="small">The release rod is 0.2 % exposed at its front end next to the button's foot. That is the same foot that sits outside the arm today (see Today's close-up), and A and B cover it. The carrier-vs-wing overlap (177 mm³) is in both exports and is <b>not</b> deliberate: the plug's side faces run up to 2.8 into the socket walls over the plug's last 10 mm.</p>

<h2>How this was made</h2>
<p class="small">All scripts are in this folder: <code>gen_options.py</code> (A, B), <code>gen_pins.py</code> (pin study), <code>interfere.py</code> (table), <code>shots_*.py</code> + <code>render.html</code>/<code>render.sh</code>/<code>server.py</code> (three.js renders on 127.0.0.1), <code>gen_page.py</code> (this page). Input: <code>../cad/stl_old_43a901a2/</code> (the brief's export; the CAD lane moved it there when it re-exported to <code>../cad/stl/</code>). The STLs and meshes are git-ignored. S frame: d' across the tip (+ = parent side), t' along it (− = front), z up, with the lean removed (exh.js QS).</p>
</main></body></html>'''
open('index.html', 'w').write(H); print('ok', len(H))
