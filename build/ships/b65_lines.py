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
SEC = {f*KF: [(UP(h*FT)/FT, b*KB) for h, b in m.section(f)] for f in m.FR}
BRK = m.BRK*KF
STEM = [(1.1, 5.6), (1.6, 4.95), (2.3, 4.4), (3.3, 4.15), (4.3, 4.35), (5.3, 5.0), (6.3, 5.85), (7.4, 6.6), (8.6, 7.05), (9.8, 7.22), (10.4, 7.2), (11.6, 6.85), (13, 6.1), (14.6, 4.95), (16.2, 3.6), (17.8, 2.15), (19.2, .9), (20.4, 0)]
STEM_ = [(UP(h), f*KF) for h, f in STEM]
STERN_ = [(10.35, 258.6), (10.7, 259.6), (11.4, 260.7), (12.4, 261.7), (13.6, 262.5), (15.25, 263), (18.75, 263)]
L = Broken(SEC, keel=M(m.KEEL), deck=M(m.DECK), main=M(m.MAIN), brk=BRK, camber=.011, stem=[(h/FT, f) for h, f in STEM_], stern=[(UP(h)/FT, f*KF) for h, f in STERN_],
           plan=[(0, 0), (.05, .13), (.15, .23), (.35, .35), (.7, .49), (1.2, .62), (2.0, .77), (3.0, .88), (4.4, .96), (6.0, 1.0), (8.0, 1.05)], space=1.0, f0=F0, base=-T0, k0=(UP(1.1)/FT, UP(10.35)/FT), bar=.17)
STATIONS = [round(q*KF, 3) for q in m.STATIONS]; STERN = m.STERN
