"""The B-65's lines. The Navy's designers got no further than a sketch of her: 240 m over all, 27.2 m broad, 8.8 m of draught
at 34,800 tonnes. Her form here is the class's that the same office drew the year before -- the Yamato's, as musashi_lines.py
fills it out -- fined down to those figures: the length by one measure, the breadth by another, her sheer flattened a little.

Metres: a frame is a metre, frame 0 at the head of her stem; heights are over her keel, 8.8 m under her waterline."""
from hullform import Broken, FT
import musashi_lines as m
from kitship import table

T0, F0 = 8.8, 120.0
KF, KH, KB = 240/263, T0/m.T0, 27.4/38.9
UP = lambda h: h*KH if h <= m.T0 else T0+(h-m.T0)*.86                                    # her freeboard, 7.4 m amidships
M = lambda rows: [(a*KF, UP(b)/FT) for a, b in rows]
sm = lambda t: (lambda u: u*u*(3-2*u))(min(1, max(0, t)))
# Her after end is read off the owner's picture of it (1 Jan 2027). Under water she is cut away over her screws to a thin fin (b65.py's), which ends
# ahead of her small rudder; her quarterdeck carries its breadth further aft than the Yamato's, and her stern post rakes.
THIN = lambda f, h: (1-.65*sm((f-148)/42)*sm((T0+.6-h)/3.4))*(1-.6*sm((f-176)/26)*sm((T0-3.3-h)/2.0))
WIDE = table([(0, 1), (180, 1), (195, 1.0), (205, 1.03), (210, 1.06), (215, 1.08), (220, 1.09), (226, 1.12), (233.612, 1.15), (240, 1.15)])
FINE = lambda f, h: THIN(f, h)*(1+(WIDE(f)-1)*sm((h-T0-.4)/4.5))
SEC = {f*KF: [(UP(h*FT)/FT, b*KB*FINE(f*KF, UP(h*FT))) for h, b in m.section(f)] for f in m.FR}
# Her weather deck runs level right aft: no step down to a lower quarterdeck, as the Yamato has for her aeroplanes. So her main
# deck's edge is brought up to it on the way to her last station, and her side is plated to the top all round her stern.
BRK = round(m.STATIONS[-1]*KF, 3); RECS = [(-24.9, -33.8), (-38.7, -43.8), (-46.3, -55.1)]   # the shallow places in her side her ladders and booms stow in
STEM = [(1.1, 5.6), (1.6, 4.95), (2.3, 4.4), (3.3, 4.15), (4.3, 4.35), (5.3, 5.0), (6.3, 5.85), (7.4, 6.6), (8.6, 7.05), (9.8, 7.22), (10.4, 7.2), (11.6, 6.85), (13, 6.1), (14.6, 4.95), (16.2, 3.6), (17.8, 2.15), (19.2, .9), (20.4, 0)]
STEM_ = [(UP(h), f*KF) for h, f in STEM]
STERN_ = [(9.1, 237.9), (9.35, 238.7), (9.85, 239.2), (10.7, 239.45), (12.5, 239.72), (15.9, 239.98), (18.75, 240.0)]
KEEL = [q for q in M(m.KEEL) if q[0] < 176]+[(f, (T0+y)/FT) for f, y in ((180, -8.72), (186, -8.25), (193, -7.2), (200, -6.0), (207, -5.0), (213.7, -3.75), (222, -2.35), (228.3, -1.3), (233.5, -.45), (237.9, .3), (240, .3))]
L = Broken(SEC, keel=KEEL, deck=M(m.DECK), main=[q for q in M(m.MAIN) if q[0] < 190]+[(206.0, M(m.MAIN)[-2][1])]+[(f, M(m.DECK)[-2][1]+(M(m.DECK)[-1][1]-M(m.DECK)[-2][1])*(f-M(m.DECK)[-2][0])/(240-M(m.DECK)[-2][0])) for f in (BRK, 240.0)], brk=BRK, camber=.011, stem=[(h/FT, f) for h, f in STEM_], stern=[(h/FT, f) for h, f in STERN_],
           plan=[(0, 0), (.05, .13), (.15, .23), (.35, .35), (.7, .49), (1.2, .62), (2.0, .77), (3.0, .88), (4.4, .96), (6.0, 1.0), (8.0, 1.05)], space=1.0, f0=F0, base=-T0, k0=(UP(1.1)/FT, 9.1/FT), bar=.17)
STATIONS = sorted({round(q*KF, 3) for q in m.STATIONS} | {round(F0-z, 3) for r in RECS for z in (*r, r[0]-.38, r[1]+.38)} | {215.0}); STERN = m.STERN
