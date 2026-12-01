# lane 20, Concept A: press / insert / hold / stop, hand model (ESTIMATE). ONE spring OD 6 x 0.6 free 16, k 1.18, solid ~5.35,
# installed 15.0 latched (1.0 preload), compressed along the bolt's travel. Release point = engagement + 0.3; hard stop = + 0.9.
# Press: spring at the release point x (1 + guide friction: the thumb force is on the slider's axis, side load ~ mu x 0.25 F).
#   U1 (travel along -x, the button's own axis): no direction change. D1 (travel along -d', the button pressed along -d').
# Insert: the 30 deg lead-in meets the R3 mouth lip: F = Fs (tan a + mu) / (1 - mu tan a) (+ wall friction mu Fs/cos(travel to the
# wall) along the 14-24 mm ride + plug friction ~1 N). Hold: the bearing face contains the travel, so a pull has no component along
# it (independent of mu: holds at mu 0.05). 50 N press: lands on the cap's stop (cavity floor) with the spring at L >= solid + 1.
import math
K, FREE, SOLID, L0 = 1.18, 16.0, 5.35, 15.0
for name, e, cos_w in (('U1 (bolt along -x, e 7)', 7.0, 0.7958), ('D1T (bolt along -d\', e 7)', 7.0, 1.0)):
    rel = e + 0.3; stop = e + 0.9
    Fs_rel = K * (FREE - L0 + rel); Fs_stop = K * (FREE - L0 + stop); L_stop = L0 - stop
    print(f"{name}: spring latched {K * (FREE - L0):.2f} N, at release {Fs_rel:.2f} N, at the stop {Fs_stop:.2f} N (L {L_stop:.2f} vs solid {SOLID}: margin {L_stop - SOLID:.2f})")
    for mu in (0.2, 0.3):
        press = Fs_rel * (1 + mu * 0.25)
        a = math.radians(30.0); ins_cam = Fs_rel * (math.tan(a) + mu) / (1 - mu * math.tan(a)); ride = mu * Fs_rel / cos_w
        print(f"   mu {mu}: press {press:.1f} N (target <= {12 if mu == 0.2 else 15}), insert peak {ins_cam + 1.0:.1f} N at the lip, then {ride + 1.0:.1f} N riding the wall (target <= 25)")
    print(f"   hold: face // travel -> 0 N along the travel at any mu (mu 0.05 holds); 50 N press -> cap stop (spring {Fs_stop:.1f} N, rest on the collar)")
