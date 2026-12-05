import json, collections
d = json.load(open('fit_r2.json'))
T = collections.defaultdict(dict)
for r in d['rows']: T[(r['car'], r['mode'], r['fam'])][r['deg']] = r
def cell(r):
    leg = 'clear' if r['leg'] >= 300 else f"{r['leg']:.0f}"
    return f"{r['hip_back']:+.0f} / {r['seat_rise']:+.0f} / {leg} / {r['knee_wheel']:.0f} / {r['head_clr']:.0f}"
L = ["# fit_r2 per-car table (ESTIMATE: car shells ±10–15 %, child ±30, dash/wheel guessed)",
     "Cell = hip rearward vs mode-A 0° on the R2 deck (+ = further back) / hip rise vs the same / straight legs, wheel OFF (margin mm, 'clear' = over the dash) / knee-to-wheel-rim, wheel ON (mm, need ≥ 25) / head to the nearest car part (rim, rear deck; no roof or roll bar modelled).", ""]
for fam in ('R2A', 'R2B', 'HOLD'):
    L += [f"## {fam}", "| car | mode | h_w | 0° | 10° | 20° | 30° |", "|---|---|---|---|---|---|---|"]
    for (car, mode, f), rows in T.items():
        if f != fam: continue
        L.append(f"| {car} | {mode} | | " + " | ".join(cell(rows[a]) for a in (0, 10, 20, 30)) + " |")
    L.append("")
open('table_r2.md', 'w').write("\n".join(L))
# summary at 30 deg, my pick R2A, modes A and B
print("car | A: hip/rise/legs/knee | B: hip/rise/legs/knee | HOLD raise A / B")
for car in dict.fromkeys(k[0] for k in T):
    a = T[(car, 'A', 'R2A')][30]; b = T[(car, 'B', 'R2A')][30]; ha = T[(car, 'A', 'HOLD')][30]; hb = T[(car, 'B', 'HOLD')][30]
    f = lambda r: f"{r['hip_back']:+.0f} / {r['seat_rise']:+.0f} / {'clear' if r['leg']>=300 else int(r['leg'])} / {r['knee_wheel']:.0f}"
    print(f"| {car} | {f(a)} | {f(b)} | {ha['raise_rb']:.0f} / {hb['raise_rb']:.0f} |")
print()
for car in dict.fromkeys(k[0] for k in T):
    print(car, 'A0', T[(car,'A','R2A')][0]['leg'], 'B0', T[(car,'B','R2A')][0]['leg'], 'B-R2B30 hip', T[(car,'B','R2B')][30]['hip_back'], 'A-R2B30', T[(car,'A','R2B')][30]['hip_back'], 'firstclear A', min([a for a in (0,10,20,30) if T[(car,'A','R2A')][a]['leg']>=300] or [99]), 'B', min([a for a in (0,10,20,30) if T[(car,'B','R2A')][a]['leg']>=300] or [99]), 'headmin', min(r['head_clr'] for (c,m,f),rr in T.items() if c==car for r in rr.values()))
