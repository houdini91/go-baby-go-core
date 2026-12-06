"""round 12: search the chair lock-hole pair (c1, c2) against the measured x-axis bore (y -17.77, z 7.33..14.8 teardrop) and every other
rule. Paper/polygon in the (y, z) plane at x 45. Writes logs/lockscan12.json."""
import json, math, itertools, os
from shapely.geometry import Point, Polygon, box
from shapely.ops import unary_union
BY, BZ, BR = -17.77, 10.41, 3.08
bore = unary_union([Point(BY, BZ).buffer(BR, 64), Polygon([(BY - BR * 0.7071, BZ + BR * 0.7071), (BY, 14.8), (BY + BR * 0.7071, BZ + BR * 0.7071), (BY, BZ)])])
CBR, CBF = 9.2, 13.4                     # Ø18.4 pocket, floor z 13.4
def chair_feat(y): return unary_union([box(y - 3.3, 6.4, y + 3.3, CBF), box(y - CBR, CBF, y + CBR, 20.0)])
def access(y): return box(y - 6.5, 0, y + 6.5, 20)
TODAY54 = box(54.45 - 11.32, 16, 54.45 + 11.32, 20)
rows = []
for c1 in [x / 2 for x in range(-150, 121)]:
    for c2 in [x / 2 for x in range(int(c1 * 2) + 1, 121)]:
        runner = sorted({c1, c2, c1 - 25, c2 - 25})
        spare = [y for y in runner if y not in (c1, c2)]
        acc = sorted(set(spare[:1] + [16.0]))                       # tack: one spare runner bore at position 0 + the front spool bore
        why = []
        for c in (c1, c2):
            if chair_feat(c).distance(bore) < 4: why.append(f'chair {c} to bore {chair_feat(c).distance(bore):.2f}')
            if c + CBR > 54.5 - 1: why.append(f'chair {c} off the flat top')
            if chair_feat(c).distance(TODAY54) < 4: why.append(f'chair {c} to today 54.45 cb')
            for a in acc:
                if chair_feat(c).distance(access(a)) < 4: why.append(f'chair {c} to access {a}')
        if abs(c2 - c1) - 2 * CBR < 4: why.append('pockets in the chair')
        for a in acc:
            if access(a).distance(bore) < 4: why.append(f'access {a} to bore')
        for a, b in itertools.combinations(runner, 2):
            if abs(a - b) < 9.3 * 2 + 4: why.append(f'runner pockets {a}/{b}')
        for y in runner:
            if abs(y - 16) < 9.3 + 4 + 12: why.append(f'runner {y} to front spool well')
            if y < -70: why.append(f'runner {y} in the nose')
            if 31 - 2 < y < 84 + 2 and False: pass
        if not why: rows.append(dict(c1=c1, c2=c2, runner=runner, access=acc, n_runner=len(runner)))
best = sorted(rows, key=lambda r: (r['n_runner'], abs(r['c1'] + 33.43), r['c2'] - r['c1']))
# what blocks the round-11/12 pair
c1, c2 = -33.43, -8.4
print('feasible pairs:', len(rows)); print('best 8:', json.dumps(best[:8]))
print('round-12 pair -33.43 / -8.4: chair-8.4 to bore', round(chair_feat(-8.4).distance(bore), 2), '; -33.43 to bore', round(chair_feat(-33.43).distance(bore), 2),
      '; channel roof z 6.4 to bore', round(box(-100, 0, 125, 6.4).distance(bore), 2))
json.dump(dict(feasible=len(rows), best=best[:30], r12_pair=dict(c2_to_bore=round(chair_feat(-8.4).distance(bore), 2), c1_to_bore=round(chair_feat(-33.43).distance(bore), 2)),
               channel_roof_to_bore=round(box(-100, 0, 125, 6.4).distance(bore), 2)), open('logs/lockscan12.json', 'w'), indent=1)

# near misses: pairs that break exactly one rule (for the fix candidates)
near = {}
for c1 in [x / 2 for x in range(-150, 121)]:
    for c2 in [x / 2 for x in range(int(c1 * 2) + 1, 121)]:
        runner = sorted({c1, c2, c1 - 25, c2 - 25}); spare = [y for y in runner if y not in (c1, c2)]; acc = sorted(set(spare[:1] + [16.0]))
        why = []
        for c in (c1, c2):
            if chair_feat(c).distance(bore) < 4: why.append('chair-bore')
            if c + CBR > 54.5 - 1: why.append('flat top')
            if chair_feat(c).distance(TODAY54) < 4: why.append('today 54.45')
            for a in acc:
                if chair_feat(c).distance(access(a)) < 4: why.append('chair-access')
        if abs(c2 - c1) - 2 * CBR < 4: why.append('chair pockets')
        for a in acc:
            if access(a).distance(bore) < 4: why.append('access-bore')
        for a, b in itertools.combinations(runner, 2):
            if abs(a - b) < 22.6: why.append('runner pockets')
        for y in runner:
            if abs(y - 16) < 25.3: why.append('runner-spool')
            if y < -70: why.append('nose')
        why = sorted(set(why))
        if len(why) == 1: near.setdefault(why[0], []).append((c1, c2, runner))
for k, v in near.items(): print(k, len(v), v[:4])
