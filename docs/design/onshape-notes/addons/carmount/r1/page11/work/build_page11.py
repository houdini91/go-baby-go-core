#!/usr/bin/env python3
"""page11 (updated in place 2026-12-03): the car-mount baseline with the HINGE joint (D-cm-041) + 3 stations + extras + access
review. Reads round9hinge/work/hinge9.json, page11/work/access9.json, scene_info9.json -> ../index.html."""
import json, os, html
HERE = os.path.dirname(os.path.abspath(__file__))
R1 = os.path.abspath(os.path.join(HERE, '../..'))
J = lambda p: json.load(open(p)) if os.path.exists(p) else {}
HG = J(os.path.join(R1, 'round9hinge/work/hinge9.json')); AC = J(os.path.join(HERE, 'access9.json'))
e = html.escape


def fig(src, cap, cls=''):
    return f'<figure class="{cls}"><img src="img/{src}" alt="{e(cap)}" loading="lazy"><figcaption>{cap}</figcaption></figure>'


OK, TI, NO = '<span class="ok">✓</span>', '<span class="am">tight</span>', '<span class="no">✗</span>'
st = {(r['theta']): r for r in HG.get('strength', []) if r['o'] == 0}
s0, s30 = st.get(0, {}), st.get(30, {})

# ---------------- access: swing-up rows from access9.json (hinge9 swing() with each tool length)
CN = {'pw_jeep_wrangler_12v': 'Jeep', 'pw_lightning_mcqueen_12v': 'McQueen', 'costway_mercedes_amg_cla45_12v': 'CLA45', 'pp_jd_gator_xuv_12v': 'Gator'}
HOLD = 30.0


def sw_cell(car, th, tool):
    r = AC.get('swing', {}).get(f'{car}|{th}', {}).get(tool)
    if not r: return '<span class="am">n/a</span>'
    a, h = r['a_tool'], r['a_hit']
    if tool != 'lkey' and th == 0 and a is not None:
        return f'<span class="am">UNDET.</span> <span class="mut">line clear at {a:g}°, hand not modelled</span>'
    if a is None or (h is not None and a >= h): return f'{NO} <span class="mut">(hits {h:g}°)</span>' if h else NO
    if a <= HOLD and (h is None or h >= HOLD + 5): return f'{OK} <span class="mut">{a:g}°</span>'
    if a <= HOLD: return f'{TI} <span class="mut">{a:g}°, wheel {h:g}°</span>'
    return f'{TI} <span class="mut">needs {a:g}° (&gt; 30° pin), wheel {h:g}°</span>'


cars = list(CN)
def sw_row(tool):
    return ''.join(f'<td>{sw_cell(c, th, tool)}</td>' for c in cars for th in (0, 30))


side = AC.get('side', {})
def side_cell(key, need):
    out = ''
    for c in cars:
        g = side.get(c, {}).get(key)
        v = TI if g is not None and g >= need else NO
        out += f'<td colspan=2>{v} <span class="mut">{g} mm</span></td>'
    return out


lk = AC.get('lock', {})
lock_r = min(lk.values()) if lk else None
same = lambda v, n='same in every car (inside the chair)': f'<td colspan=8>{v} <span class="mut">{n}</span></td>'
hdr = ''.join(f'<th>{CN[c]} 0°</th><th>{CN[c]} 30°</th>' for c in cars)
acc_rows = f'''
<tr><td>Hinge pins M6×80 + nyloc (×3 per runner)</td><td>bench</td><td>4 mm hex; nyloc sits in a hex pocket</td><td>across the runner</td>{same(OK, 'bench, runner in hand')}<td>–</td></tr>
<tr><td>Lock nut + Ø20 washer (×3 per runner)</td><td>bench</td><td>fingers</td><td>outboard side slot</td>{same(OK, 'bench; never needed in the car (nut stays in all 3 stations)')}<td>Keep side slots bench-only: the arm rest covers that side in the car (chair 165 wide each side).</td></tr>
<tr><td>Spine tack 4.5 (through the lock slot)</td><td>3</td><td>T20 bit 150 + handle</td><td>horizontal, from inside the chair toward the seat back</td>{same(TI, 'about 240 mm of straight room over the seat pan; wheel ≥ 350 mm ahead in all four (ESTIMATE)')}<td>Use a 150 mm bit in a stubby handle; take the cushion out first.</td></tr>
<tr><td>Hold-open pin M5 (ear hole)</td><td>4</td><td>fingers (T-knob)</td><td>from outboard, 5 mm behind the arm-rest front, 12 above the seat</td>{side_cell('side_gap_ear', 40)}<td><b>tight everywhere</b> (under the arm-rest corner). Fix: M5 pin with a printed T-knob, pushed in from the front-outboard corner.</td></tr>
<tr><td>Rear tack 4.5 through the rear station (new)</td><td>5</td><td>T20 L-key (45 mm upright)</td><td>down, chair at 30°</td>{sw_row('lkey')}<td>Fits at about 17° in all four cars, both tilts, under the 30° pin. No change needed.</td></tr>
<tr><td>(old step 7) Hole saw Ø41 at the rear station</td><td>–</td><td>drill + saw (≈ 260 upright)</td><td>down, chair at 30°</td>{sw_row('holesaw')}<td><b>Moved:</b> hole-saw with the chair OFF (step 6), centred on the tack hole.</td></tr>
<tr><td>Rear spool M6 with a 100 / 150 mm driver</td><td>–</td><td>straight 4 mm hex driver + hand</td><td>down, chair at 30°</td>{sw_row('drv150')}<td>Not used: spool bolts go in with the chair off (step 6).</td></tr>
<tr><td>Spools, spool M6 (×4), hole saw (×4)</td><td>6</td><td>4 mm hex, drill</td><td>down, chair OFF, seat out</td>{same(OK, 'chair off: open from above in every car')}<td>–</td></tr>
<tr><td>Foot screws 4.5 (×4–6)</td><td>6</td><td>T20, 100 mm driver</td><td>horizontal, toward the seat back</td>{same(OK, 'chair OFF: open. With the chair on: ✗ (the chair back sits 26–66 mm in front of the foot)')}<td><b>Moved</b> from step 5 to step 6 (chair off). The tack holds the spine meanwhile.</td></tr>
<tr><td>Hook on + swing down: CLICK</td><td>7</td><td>hands</td><td>front then rear</td>{same(OK, 'needs ~12° of swing, all cars clear (wheel ≥ 27.5°)')}<td>–</td></tr>
<tr><td>Lock M6 (×2), from the seat</td><td>8, daily</td><td>4 mm hex</td><td>down through the seat pan</td>{same(TI, f"room around the bolt axis: {lk.get('20-60')} mm low down (seat-pan wall), {lk.get('120-200')} mm at hand height. A straight driver fits; an L-key can't turn low down.")}<td>Use a <b>straight 4 mm hex driver, 100–150 mm</b> (T-handle or ball-end), so the hand is above the arm-rest wall.</td></tr>
<tr><td>Latch release + red flag</td><td>daily</td><td>the same 4 mm key, pushed down</td><td>down through a 12×5 window in the seat pan</td>{same(OK, 'window x ±19.5, inside the seat pan (moved from the outboard side: the arm rest hid it)')}<td>Changed: release and flag come up through the seat (was a side tail).</td></tr>
'''

page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Car mount: the Runner + Spine baseline with the HINGE joint (page 11)</title>
<style>
:root{{--bg:#fbfaf7;--fg:#1d1d1b;--mut:#6b6a66;--card:#fff;--line:#d9d6cf;--part:#e8772e;--mod:#8e3fd6;--ok:#2e7d4f;--warn:#9a3412;--no:#b91c1c}}
@media (prefers-color-scheme:dark){{:root{{--bg:#171716;--fg:#ecebe7;--mut:#a3a19b;--card:#21211f;--line:#3a3935;--ok:#6fcf97;--warn:#f0a070;--no:#f87171}}}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--fg);font:16px/1.55 system-ui,-apple-system,Segoe UI,Roboto,sans-serif}}
main{{max-width:1180px;margin:0 auto;padding:26px 18px 70px}}h1{{font-size:28px;margin:0 0 4px}}
h2{{font-size:22px;margin:38px 0 8px;border-top:1px solid var(--line);padding-top:20px}}h3{{font-size:16px;margin:18px 0 4px}}
.mut{{color:var(--mut);font-size:13px}}.pill{{display:inline-block;font-size:12px;font-weight:600;padding:2px 9px;border-radius:99px;border:1.5px solid var(--part);color:var(--warn);margin:2px 4px 2px 0}}
.chg{{border:2px solid var(--mod);border-radius:12px;padding:12px 18px;background:var(--card);max-width:1000px}}
.rec{{border:2px solid var(--part);border-radius:12px;padding:12px 18px;background:var(--card);max-width:1000px;margin-top:12px}}
.dec{{border:2px solid var(--ok);border-radius:12px;padding:10px 18px;background:var(--card);max-width:1000px;margin-top:12px}}
.g{{display:grid;gap:14px;margin-top:10px}}.g2{{grid-template-columns:repeat(auto-fit,minmax(440px,1fr))}}.g3{{grid-template-columns:repeat(auto-fit,minmax(320px,1fr))}}
figure{{margin:0;background:var(--card);border:1px solid var(--line);border-radius:12px;overflow:hidden}}figure img{{width:100%;display:block;background:#f3f2ef}}
figcaption{{font-size:14px;padding:7px 12px 9px}}table{{border-collapse:collapse;width:100%;font-size:14px;margin:6px 0}}
th,td{{border-bottom:1px solid var(--line);padding:5px 8px;text-align:left;vertical-align:top}}th{{color:var(--mut);font-weight:600}}td.n{{text-align:right;font-variant-numeric:tabular-nums}}
.ok{{color:var(--ok);font-weight:600}}.no{{color:var(--no);font-weight:600}}.am{{color:var(--warn);font-weight:600}}
.key{{display:flex;flex-wrap:wrap;gap:6px 18px;font-size:14px;margin:10px 0}}.key span{{display:inline-flex;align-items:center;gap:6px}}.key i{{width:15px;height:15px;border-radius:4px;border:1px solid #0004;display:inline-block}}
.wrap{{overflow-x:auto}}ol li,ul li{{margin:3px 0}}.ux{{display:inline-block;font-size:12px;font-weight:700;padding:1px 8px;border-radius:6px;background:#efe7fb;color:#5b21b6;margin-right:4px}}
@media (prefers-color-scheme:dark){{.ux{{background:#3b2a5c;color:#e9d5ff}}}}
</style></head><body><main>
<div class="mut">GoBabyGo chair · car mount · page 11, updated 3 Dec 2026 for the hinge joint (D-cm-041) · baseline for CAD</div>
<h1>Car mount baseline: Runner + Spine, with a front HINGE and a rear click-latch</h1>
<div><span class="pill">new parts: concept shapes (smooth SDF meshes)</span><span class="pill">chair: real CAD (l62)</span><span class="pill">cars: ESTIMATE shells</span><span class="pill">strength + access: paper / ESTIMATE</span></div>

<div class="chg" style="margin-top:16px"><b>What changed: the hinge joint</b> (D-cm-041, plus your three additions)
<ul>
<li><b>Front:</b> the old 4-bolt key joint is gone. Each runner's front is a <b>station rack</b> carrying <b>3 steel pins</b> (M6×80 + nyloc in a hex pocket). The chair base gets <b>2 hook cheeks per side</b> (15 mm, mouth down, R11 round about the pin) that drop onto a pin.</li>
<li><b>Rear:</b> a <b>spring latch clicks</b> into a notch in the runner when the chair swings down. While it is not latched a <b>red flag</b> fills a small window in the seat pan. Then <b>one M6 lock per side</b> from the seat.</li>
<li><b>Back:</b> a plain <b>U-rail 20×7</b> replaces the dovetail (the dovetail bound on the swing and left a 13 mm finger trap).</li>
<li><b>Swing-up:</b> an <b>M5 hold-open pin</b> keeps the chair at 30° while you work underneath. <b>Side skirts</b> and a centre fin keep fingers out of the hinge scissor.</li>
<li><b>No access holes, no front tack.</b> Tape on the rubber holds the runners while the chair swings.</li>
<li><b>New, your additions:</b> (1) <b>3 forward positions</b> S0/S1/S2 (0 / 25 / 50 mm) with no new spool holes. (2) <b>Zip-tie slots and spare screw points</b> where they make sense. (3) An <b>access review</b> of every tool point in the car. It moved two steps and two features; see section 8.</li>
<li><b>Knock-on changes:</b> runner 20 mm tall at 0° (was 16), to make room for the R11 hook. Front spool moved to y −40 (was 16), clear of the 3 lock stations. Latch moved to the inboard side: on the outboard side the arm rest hid it.</li>
</ul></div>
<div class="key"><span><i style="background:#e8772e"></i>printed PETG</span><span><i style="background:#8e3fd6"></i>chair change (base only)</span><span><i style="background:#7d858f"></i>steel (stock)</span><span><i style="background:#d8232a"></i>red flag / hold-open pin</span><span><i style="background:#eee8dc"></i>chair (existing)</span><span><i style="background:#9ea3a8"></i>car</span><span><i style="background:#6fb7e8"></i>tape / tool envelope</span><span><i style="background:#464e58"></i>tools</span></div>

<h2>1. The design</h2>
{fig('hero.png', 'Small seat, 0°, chair at station S2 (50 mm forward): the front is 60 mm past the seat edge. Runners on spools, spine in the U-rail.')}

<h2>2. How it connects</h2>
<p><span class="ux">obvious</span>The hooks only go on one way: mouth down, onto a pin. <span class="ux">click</span>The rear clicks itself shut as it swings down. <span class="ux">red flag</span>Red in the seat window means "not latched". <span class="ux">one 4 mm key</span>The same 4 mm hex does the locks, and its tip pushes the latch to release it.</p>
<div class="g g2">{fig('hinge.png', 'Front: the purple hook cheek sits on the steel pin. The round R11 shape turns about the pin without digging in. The nose load bears flat on the runner top, not on the pin.')}
{fig('swing.png', 'Swing-up: the rear lifts on the front pins. At 30° the red M5 pin holds it open, and the spine stays tacked to the seat back.')}</div>
<div class="g g2">{fig('latch_top.png', 'Section at the lock station, latched: the pawl (orange) sits in the runner notch on the inboard side; the M6 lock goes down into its nut. The red cap is on the pawl top: latched, it sits under the housing roof, out of the window.')}
{fig('latch_c.png', 'From the seat (cushion lifted): the M6 lock and the 12×5 latch window. Push the 4 mm key down here to release. Not latched: the pawl slides 5.5 mm inboard and its red cap moves under the window. This concept render does not resolve the pawl through the 5 mm window, so CAD must confirm the red is visible.')}</div>
<div class="g g2">{fig('rail.png', 'Back: the key in a plain U-rail 20×7, seen from below. No lips, so it slides out as the chair swings (clear by 10°) and leaves no finger trap.')}
<div><h3>Joint, in numbers (hot PETG, per side, need 2×; hinge9, unchanged at every station)</h3><table>
<tr><th></th><th>0°</th><th>30°</th></tr>
<tr><td>rear lock (counterbore / nut)</td><td class=n>{s0.get('lock_counterbore','–')} / {s0.get('lock_nut_shearout','–')}×</td><td class=n>{s30.get('lock_counterbore','–')} / {s30.get('lock_nut_shearout','–')}×</td></tr>
<tr><td>pin shear M6</td><td class=n>{s0.get('M6_double_shear','–')}×</td><td class=n>{s30.get('M6_double_shear','–')}×</td></tr>
<tr><td>pin bearing (cheeks / tongue)</td><td class=n>{s0.get('bear_cheeks','–')}×</td><td class=n>{s30.get('bear_cheeks','–')}×</td></tr>
<tr><td>cheek tear-out</td><td class=n>{s0.get('tearout_cheek_x0.6','–')}×</td><td class=n>{s30.get('tearout_cheek_x0.6','–')}×</td></tr>
<tr><td>nose load on the cradle (30×30)</td><td class=n>{s0.get('cradle_bear_30x30','–')}×</td><td class=n>{s30.get('cradle_bear_30x30','–')}×</td></tr>
<tr><td>sideways 70 N, cheek</td><td class=n>{s0.get('lateral_cheek_bend','–')}×</td><td class=n>{s30.get('lateral_cheek_bend','–')}×</td></tr>
</table><p class="mut">Controls red: 8 mm cheeks with the pin carrying the nose load 0.57×; lock moved to the front row 0.80×.</p></div></div>

<h2>3. Three forward positions (S0 / S1 / S2)</h2>
<div class="g g2">{fig('stations.png', 'One runner, three pin stations 25 mm apart, with a latch notch and lock nut at the matching 3 rear stations. Hook on where you want it: the spools stay.')}
<div><ul>
<li><b>How:</b> pins at y −76 / −101 / −126 and rear stations at 54.5 / 29.5 / 4.5. The pitch is the same (25), so the hook and the latch always line up on the same station.</li>
<li><b>Wrong pairing can't happen:</b> the chair is one rigid piece with both hook pairs at the same depth, and both runners carry all 3 pins. A front at S1 with a rear at S3 would need the chair 50 mm longer. If the rear misses its notch, the latch can't click and the red flag stays up. Control: a 24 mm notch pitch misses by 2 mm at S2, and the flag catches it.</li>
<li><b>Strength at the most forward station (S2):</b> the hinge and lock loads move with the chair, so the numbers above hold (lock 2.05× at 0°). The runner sees S2 as 50 mm more overhang. Its chin is sized for o<sub>S0</sub> + 50 and is held to the round-8 limit (2× up to 70/64/66/76 mm at 0/10/20/30°). That means S0 overhang ≤ 14 mm at 10°. The S2 pin has 21 mm of PETG in front of it (8 needed).</li>
<li><b>Unused holes are safe:</b> all 3 pins stay fitted (no open pin holes). The unused lock bores have their nut fitted, so they are 7.6 mm deep blind dimples (under 10). Hold-open holes are Ø5.3 (under 5.5). Cheek slots are 15.6 wide (12 or more).</li>
<li><b>Cost:</b> at S0 the runner nose stands 50 mm ahead of the chair front, below seat level, R10 tip (leg-zone check open for CAD).</li>
</ul></div></div>

<h2>4. Extras: tie and screw points</h2>
<div class="g g2">{fig('extras.png', 'Chair at S1, ghosts at S0 and S2. Zip slots are 8×3 pills; spare screws are Ø4.5 countersunk; every mouth R1+.')}
<div><table><tr><th>where</th><th>what</th><th>what for</th></tr>
<tr><td>runner tail flange (outboard, under the chair)</td><td>zip pill 8×3 + Ø4.5 countersunk</td><td>tie to the seat frame or a ledge, or one extra screw into the seat</td></tr>
<tr><td>runner tail</td><td>vertical zip slot 12×4.5</td><td>strap around a seat crossbar</td></tr>
<tr><td>back foot lobes</td><td>2 spare spot-faced 4.5 points + 2 zip slots</td><td>deep stacks (55–66 mm) or a tie to the seat-back frame</td></tr>
<tr><td>spine layers 11/22/44</td><td>side-to-side zip slot 8×3 (above the screws)</td><td>tie a loose stack together, or to a headrest post</td></tr>
<tr><td>chair skirts (outboard)</td><td>2 strap slots 8×3 per side</td><td>tie-down strap to the car body</td></tr>
</table><p class="mut">All are clear of the load paths (the pins, lock stations and spool stations) and of the gap/trap rule: slots 3 wide and holes Ø4.5 are under 5.5.</p></div></div>

<h2>5. Tilt</h2>
<div class="g g2">{fig('tilt10.png', '10°: the runner wedge and the key wedge change; the hinge and latch are the same.')}{fig('tilt30.png', '30°: a deep wedge with pill windows. At 30° in small cars the steering wheel comes off for the first install.')}</div>

<h2>6. Assembly order</h2>
<p class="mut">Bench first, then first fit in the car, then daily. Steps 5 and 6 changed after the access review (section 8): the hole saw and the foot screws now happen with the chair off.</p>
<div class="g g3">
{fig('a1.png', '<b>1 · Bench.</b> Check the hooks and latch slide free (0.3 feeler). Pins + nylocs into the runners (4 mm hex; nyloc in its hex pocket). Lock nuts + washers into all 3 rear slots. Spring + pawl into the latch. Choose the spine layers (11/22/44; they only fit in ascending order). Rubber 50×152 strips, carpet tape on the runner bellies.')}
{fig('a2.png', '<b>2 · Place.</b> Hook the runners onto the chair at your station (they hang, mouth down). Stand the spine in the U-rail. Place the chair, push it back, press: the tape grabs.')}
{fig('a3.png', '<b>3 · Tack the spine.</b> Long T20 bit (150 mm, shaft ≤ 4.5) through the lock slot: one 4.5 screw into the seat back.')}
{fig('a4.png', '<b>4 · Swing up + pin.</b> Lift the rear to 30°; push the M5 hold-open pin through the ear into the cheek. Small cars at a 30° tilt: wheel off first.')}
{fig('a5.png', '<b>5 · Rear tacks</b> (chair hidden in the picture)<b>.</b> One 4.5 self-tapper through each rear station into the seat (T20 L-key). Runners are now pinned front (hinge) and rear (tack).')}
{fig('a6.png', '<b>6 · Chair off.</b> Pull the hold-open pin; lift the chair off the hooks. Seat out: drill the front stations, hole-saw Ø41 on each tack hole, spools in from below, 4 × M6 (4 mm). Foot screws ×4–6 (T20).')}
{fig('a7.png', '<b>7 · Hook on + CLICK.</b> Seat in. Hook the front onto the pins, swing the rear down: the latch clicks and the red flag disappears.')}
{fig('a8.png', '<b>8 · Lock.</b> One M6 per side from the seat (straight 4 mm hex driver). Check a 2 mm feeler at the back.')}
{fig('a9.png', '<b>Daily.</b> Off: 2 × M6 out, push the 4 mm key down in the window, swing, lift. On: steps 7 + 8. One 4 mm key, nothing else.')}
{fig('a10.png', '<b>Tilt change.</b> Chair off; swap the runner pair (4 spool M6, 4 mm); hook on, click, lock. <b>Forward change:</b> hook on at another station (S0/S1/S2); no new holes.')}
</div>

<h2>7. Parts and fasteners</h2>
{fig('lineup.png', 'Runners 0/10/20/30° (each with the station rack and the chin), spool, key with the U tongue, layers 11/22/44, foot, the chair change (hook cheeks, skirt, fin, latch housing), pawl + red flag, pin.')}
<div class="wrap"><table><tr><th>part (from stock)</th><th>qty</th><th>where</th></tr>
<tr><td>M6×80 + M6 nyloc</td><td class=n>6 + 6</td><td>hinge pins, 3 per runner (all fitted)</td></tr>
<tr><td>M6 nut + Ø20 washer</td><td class=n>6 + 6</td><td>lock stations, 3 per runner (all fitted)</td></tr>
<tr><td>M6×30 ISO 7380 + Ø20 washer</td><td class=n>2</td><td>rear lock, from the seat</td></tr>
<tr><td>M6 ×30–55 ISO 7380 + nut + Ø20 washer</td><td class=n>4</td><td>spools (length per car)</td></tr>
<tr><td>M5×25 + printed T-knob</td><td class=n>2</td><td>hold-open pins (kept in the kit)</td></tr>
<tr><td>compression spring (the kit's one spring type)</td><td class=n>2</td><td>latch pawls</td></tr>
<tr><td>M5 stack screw (16–80 by depth), 4.5 tack, 4.5×25 foot screws ×4–6</td><td class=n>–</td><td>spine (unchanged from round 8)</td></tr>
<tr><td>4.5×30 self-tapper</td><td class=n>2</td><td>rear tacks (first fit; removed by the hole saw)</td></tr>
<tr><td>carpet tape, 3 mm rubber 50×152 ×2</td><td class=n>–</td><td>runner bellies</td></tr>
<tr><td>4.5×25 countersunk, zip ties</td><td class=n>spare</td><td>extras (section 4)</td></tr>
</table></div>
<p class="mut">Tools: 4 mm hex (straight 100–150 mm driver + an L-key), T20 bit 150 mm + T20 L-key, Ø6 drill + Ø41 hole saw (first fit only). No 10 mm spanner (hex pocket).</p>

<h2>8. Access review: can you reach every point in the car?</h2>
<p>Every fastener and click point, by step. Swing-up rows reuse the round-9 swing model (ESTIMATE shells, wheel at the r2 guess): the angle the chair needs for that tool vs. the angle where it first hits the wheel or dash, with the hold-open pin at 30°. Side rows use the car width minus the chair or ear. ✓ = room to spare, tight = fits with care or with the stated tool, ✗ = blocked.</p>
<div class="wrap"><table><tr><th>point</th><th>step</th><th>tool</th><th>approach</th>{hdr}<th>fix</th></tr>{acc_rows}</table></div>
<p class="mut">Control: a 600 mm tool at the Jeep's rear station, 0° tilt, still shows the line clear at {AC.get('control_600', {}).get('a_tool')}°. The control is NOT red, so the long-tool rows at 0° tilt are UNDETERMINED: the model checks the tool line, not the hand. The L-key rows and all 30° rows still discriminate (30°: drivers blocked before the wheel hit in 3 of 4 cars). Side walls: CLA/McQueen are 401 wide, so 35 mm each side of the chair. Nothing in the order needs a hand down the side of the chair; side slots are bench-only.</p>
<div class="g g2">{fig('acc_swing.png', 'Worst case, rear station at 30° swing (Jeep, 0° tilt): a straight 150 mm driver + hand (blue). At 0° tilt the line clears the chair, with the hand right next to the spine top (UNDETERMINED); at 30° tilt it is blocked in 3 of 4 cars. Fix: T20 L-key for the tack (step 5), everything else with the chair off.')}{fig('acc_lock.png', 'Lock bolt: a straight 100 mm hex driver; the hand (blue Ø80) sits above the seat-pan wall, close to the arm rest. Tight but it fits; an L-key would not turn.')}</div>

<h2>9. Checks (round 9 + this update)</h2>
<table><tr><th>check</th><th>result</th><th>limit</th><th></th></tr>
<tr><td>rear lock, per side, 0° / 30°</td><td class=n>{s0.get('lock_counterbore','–')}× / {s30.get('lock_counterbore','–')}×</td><td>≥ 2×</td><td>{OK}</td></tr>
<tr><td>pin shear M6, 0°</td><td class=n>{s0.get('M6_double_shear','–')}×</td><td>≥ 2×</td><td>{OK}</td></tr>
<tr><td>cheek bearing / tear-out, 0°</td><td class=n>{s0.get('bear_cheeks','–')}× / {s0.get('tearout_cheek_x0.6','–')}×</td><td>≥ 2×</td><td>{OK}</td></tr>
<tr><td>cradle (nose load bypasses the pin)</td><td class=n>{s0.get('cradle_bear_30x30','–')}×</td><td>≥ 2×</td><td>{OK}</td></tr>
<tr><td>station S2: same joint loads; runner overhang o<sub>S0</sub>+50</td><td>≤ 70/64/66/76 mm</td><td>round-8 2× table</td><td>{TI} sets S0</td></tr>
<tr><td>swing, 0° tilt, 13 cars</td><td>all pass (wheel 43–71.5°)</td><td>24.5° needed</td><td>{OK}</td></tr>
<tr><td>swing, 30° tilt</td><td>4 pass, Jeeps at o 0, 5 fail (27.5–39.5°)</td><td>44.5° needed</td><td>{TI} wheel off</td></tr>
<tr><td>over centre (stays up alone)</td><td class=n>~{HG.get('over_centre_deg','43')}°</td><td>hold-open pin at 30°</td><td>{OK}</td></tr>
<tr><td>spine in the rail during the swing</td><td>U-rail never binds; key clear by 10°</td><td>dovetail bound at 0.13°</td><td>{OK}</td></tr>
<tr><td>kit-off openings (5.5 probe band 5.5–12 AND ≥ 10 deep)</td><td>hook mouth 6.4 for ≤ 4 then ≥ 12; cheek slots 15.6; valleys ≤ 9 deep; ear gap 13; cheek–skirt 12.6; cheek–fin 12.0; lock bores 7.6 (nut in); hold-open Ø5.3; window 5; zips 3</td><td>rule</td><td>{OK} paper; <span class="am">cheek–fin 12.0 is on the line</span></td></tr>
<tr><td>pinch: hinge scissor</td><td>~1100 N at 20 mm from the pin</td><td>skirts 0–80 mm + child out</td><td>{TI} F5</td></tr>
<tr><td>forgotten lock</td><td>latch alone ≥ 1×, + M6 = 2×, red flag while open</td><td>F3</td><td>{OK}</td></tr>
</table>
<p class="mut">Strength: paper, PETG hot (shear 6, bearing 8.33 MPa), hard stop 1400 N at the CG, every family with a red control (round9hinge/work/hinge9.py). The opening sizes in this update are paper values from the frozen constants, not a probe run on meshes.</p>

<h2>10. Open for CAD</h2>
<ol>
<li><b>30° tilt in small cars:</b> wheel-off step for the first install (CLA, McQueen, Land Rover, Lambo, Porsche fail at 27.5–39.5°). Add a second hold-open hole at 45° for the 30° tilt.</li>
<li><b>Roof bars:</b> UNDETERMINED. The chair top is 466 mm above the seat at the tool angle (547 at 30° tilt); measure each car.</li>
<li><b>Tape drag coupon:</b> carpet tape on the rubber must hold ≥ 30 N of drag while the chair swings (ESTIMATE so far).</li>
<li><b>Probe confirmations on the CAD export:</b> hook mouth (6.4 → 12 flare), cheek slots, valleys, the cheek–fin gap (12.0, on the line: widen to 13), the lock bores with the nut fitted, the latch window and channel, and the nose at S0 (50 mm ahead of the chair: leg zone). Pinch: the hinge scissor with the skirts, and the latch pawl.</li>
<li><b>Latch:</b> spring rate from the kit's one spring type; click force, holding force (≥ 1× alone), and the cam angle for the 4 mm key push.</li>
<li><b>Access:</b> the hand envelope for straight tools (the swing model checks only the tool line; its 600 mm control was not red), the lock-driver hand room against the real arm rest, and the hold-open T-knob at the arm-rest corner.</li>
<li><b>Coupons</b> carried from round 8: self-tapper pull-out in seat-back PP, skin punching, 70 °C M6 creep.</li>
</ol>

<h2>11. Decided</h2>
<div class="dec"><ul>
<li>D-cm-033/034: <b>Runner + Spine</b> is the baseline ("pick A is fine").</li>
<li>D-cm-036: stacking counts as a pinch (layers slide on); a child on the bare seat with the kit left in counts.</li>
<li>D-cm-039 → D-cm-041: positioning without access holes. The hinge holds the front while the rear swings; tape holds the runners.</li>
<li><b>D-cm-041: joint = front HINGE + rear lock with fixes F1–F5</b> (hook cheeks + R11 cradle, U-rail, spring latch + red flag, hold-open pin, side skirts). Daily on/off: 2 × M6 and one 4 mm key.</li>
<li>Owner additions (this update): 3 forward stations; zip and screw extras; access review. Defaults taken: all pins fitted; latch on the inboard side with a seat window; foot screws and hole saw with the chair off.</li>
</ul></div>
</main></body></html>'''
open(os.path.join(HERE, '..', 'index.html'), 'w').write(page)
print('wrote', len(page))
