# lane 26: trend probe -- how press / return scale with the ledge position TC and the two spring forces (linear loads).
import sys, os; sys.path.insert(0, os.path.dirname(__file__)); from twopart import solve, TB3, REL, F
print("press mu.2 per 1 N of bolt spring at release (Sc 0), thumb -22/-27/-17, vs TC:")
for tc in (-2, -6, -10, -14, -18, -21, -25):
    print(f"  TC {tc:4d}: " + "/".join(F(solve('press', .2, t, 0.0, 1.0, tc=tc)) for t in TB3) + "   mu.3 " + "/".join(F(solve('press', .3, t, 0.0, 1.0, tc=tc)) for t in TB3))
print("press mu.2 per 1 N of button spring (ledge open): " + "/".join(F(solve('press', .2, t, 1.0, 0, engaged=False)) for t in TB3)
      + "  mu.3 " + "/".join(F(solve('press', .3, t, 1.0, 0, engaged=False)) for t in TB3))
print("return mu.3 per 1 N button spring, latched (ledge open): " + "/".join(F(solve('return', .3, t, 1.0, 0, engaged=False)) for t in TB3))
print("return mu.3 engaged (u 4), Sc 1, Sb x, TC -2 / -14 / -21:")
for sb in (0.25, 0.5, 0.75, 1.0, 1.5):
    print(f"  Sb/Sc {sb}: " + " | ".join("/".join(F(solve('return', .3, t, 1.0, sb, tc=tc, u=4.0)) for t in TB3) for tc in (-2, -14, -21)))
