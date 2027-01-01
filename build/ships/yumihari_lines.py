"""The Yumihari's lines. She is a ship of the game's own, a battlecruiser of the Amagi's descent drawn out for eight
guns in place of ten: the Amagi's lines (amagi_lines.py) brought in a little in length and let out in the beam.
Metres: a frame is a metre, frame 0 at the head of her stem; heights are over her keel, 9.7 m under her waterline."""
import amagi_lines as a
from hullform import Broken, FT
from kitship import table

KL, KW, DY = 250.05/252.0, 32.9/30.8, .2                                                 # how much shorter, broader and deeper than the Amagi
T0, F0, BRK = a.T0+DY, a.F0*KL, a.BRK*KL
z_ = lambda f: f*KL
lift = lambda h: h+DY*min(1, h/a.T0) if h < a.T0 else h+DY                                 # her heights over her keel, her sides over the water as the Amagi's
_t = lambda rows: [(z_(f), h) for f, h in rows]
KEEL = [(z_(f), lift(h)) for f, h in a.KEEL]; DECK = [(z_(f), h+DY) for f, h in a.DECK]; MAIN = [(z_(f), h+DY) for f, h in a.MAIN]
M = lambda rows: [(f, h/FT) for f, h in rows]
FR = [z_(f) for f in a.FR]
ease = lambda f: 1+(KW-1)*min(1, f/40)


def section(f): return [(lift(h*FT)/FT, b*ease(f)) for h, b in a.section(f/KL)]


L = Broken({f: section(f) for f in FR}, keel=M(KEEL), deck=M(DECK), main=M(MAIN), brk=BRK, camber=.012,
           stem=[(lift(h*FT)/FT, z_(f)) for h, f in a.L_STEM], stern=[(lift(h*FT)/FT, z_(f)) for h, f in a.L_STERN],
           plan=a.PLAN, space=1.0, f0=F0, base=-T0, k0=(lift(5.6)/FT, lift(9.05)/FT), bar=.22)
STATIONS = [z_(f) for f in a.STATIONS]; STERN = a.STERN


if __name__ == '__main__':
    print([(z, round(L.half(z, 3.5), 2), round(L.half(z, 0), 2)) for z in (120, 110, 100, 85, 66, 54, 48, 35, 20, 0, -30, -45, -60, -80, -100, -115)])
