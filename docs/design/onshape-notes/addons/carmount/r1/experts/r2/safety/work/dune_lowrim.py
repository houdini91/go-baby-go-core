# mode B on the Dune Racer with the SOLID body rim (4.83 in, estimates.json note) instead of the seat-back loop (9.4 in). ESTIMATE.
import sys, copy; sys.argv=['x']
exec(open('body_cars.py').read().split('rows = []')[0])
c = copy.deepcopy(E['pw_dune_racer_12v']); c['rear_wall_above_seat']['v'] = 4.83
for fam in 'AB':
    for th in (0,10,20,30):
        r = run(c,'B',fam,th); print(f"dune B rim4.83 R2-{fam} {th:2d} hip{r['hip_back']:+5.0f} seat{r['seat']:+5.0f} knW{r['knee_whl']:+5.0f} head{r['head']:+5.0f} hw {r['hw']:.0f}")
# slope of the trade line, 30 deg, mode A, R2-A vs R2-B per car
for cid,car in E.items():
    a=run(car,'A','A',30); b=run(car,'A','B',30)
    print(f"{cid:34s} hw {a['hw']:4.0f}  dHip {a['hip_back']-b['hip_back']:+4.0f} / dSeat {a['seat']-b['seat']:+4.0f} = {(a['hip_back']-b['hip_back'])/(a['seat']-b['seat']):.2f} mm/mm")
