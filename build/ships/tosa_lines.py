"""The Tosa's lines, had she been finished. No body plan of the Kaga class is to be had here, so her sections are filled out
for the game between her published figures (234.1 m over all, 30.5 m in the beam, 9.4 m of draught, 39,900 tonnes) with the
Amagi's run (amagi_lines.py) shortened to her length: a hollow raked stem, one deck unbroken from stem to stern, a small round
stern. Forward of her foremost casemate her side is plated flush; abaft it the shell stops at the sill of her lower battery
and the wall over it (tosa.py) stands on the shell's edge, cut in at each gun.
Metres: a frame is a metre, frame 0 at the head of her stem; heights are over her keel."""
import os, types
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'amagi_lines.py'); _s = open(_p).read()
def _r(a, b):
    global _s; assert _s.count(a) == 1, (_s.count(a), a); _s = _s.replace(a, b)
_r('T0, F0, BRK = 9.5, 126.0, 73', 'T0, F0, BRK = 9.5, 126.0, 56'); _r('DECK = [(0, 18.0), (12, 17.45), (26, 17.0), (46, 16.6), (73, 16.2), (90, 16.05), (253, 16.0)]', 'DECK = [(0, 18.2), (12, 17.6), (26, 17.1), (46, 16.65), (73, 16.25), (100, 15.95), (180, 15.85), (253, 16.0)]')
_r('MAIN = [(0, 13.2), (73, 13.1),', 'MAIN = [(0, 13.4), (56, 13.35), (73, 13.15),'); _r('AFT = table([(73, 13.35)', 'AFT = table([(56, 11.55), (64, 12.4), (73, 13.35)')
A = types.ModuleType('amagi_for_tosa'); A.__file__ = _p; exec(compile(_s, _p, 'exec'), A.__dict__)
from hullform import Broken, FT

KL, KW, DY = 234.1/252.0, 30.5/30.8, -.1
T0, F0, BRK = A.T0+DY, A.F0*KL, A.BRK*KL
z_ = lambda f: f*KL
lift = lambda h: h+DY*min(1, h/A.T0)
KEEL = [(z_(f), lift(h)) for f, h in A.KEEL]; DECK = [(z_(f), h+DY) for f, h in A.DECK]; MAIN = [(z_(f), h+DY) for f, h in A.MAIN]
M = lambda rows: [(f, h/FT) for f, h in rows]
FR = [z_(f) for f in A.FR]


def section(f): return [(lift(h*FT)/FT, b*KW) for h, b in A.section(f/KL)]


L = Broken({f: section(f) for f in FR}, keel=M(KEEL), deck=M(DECK), main=M(MAIN), brk=BRK, camber=.012, stem=[(lift(h*FT)/FT, z_(f)) for h, f in A.L_STEM], stern=[(lift(h*FT)/FT, z_(f)) for h, f in A.L_STERN],
           plan=A.PLAN, space=1.0, f0=F0, base=-T0, k0=(lift(5.6)/FT, lift(9.05)/FT), bar=.22)
STATIONS = sorted([z_(f) for f in A.STATIONS if abs(f-56) > 3]+[z_(56)]); STERN = A.STERN


if __name__ == '__main__':
    print(BRK, L.zb, [(z, round(L.half(z, 3.6), 2), round(L.main_y(z), 2), round(L.upper_y(z), 2)) for z in (110, 80, 66, 60, 50, 40, 20, 0, -30, -60, -80, -100, -110, -114, -116)])
