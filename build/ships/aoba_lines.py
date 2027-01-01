"""The Aoba's lines: the Furutaka's (furutaka_lines.py), whose hull hers was laid down as, carried out to her own
published beam over the bulges she was given in 1938-40, 17.56 m, on 5.66 m of draught."""
import furutaka_lines as B
from hullform import Form, FT
from kitship import table

T0, F0, STATIONS, STERN = 5.66, B.F0, B.STATIONS, B.STERN
OUT = table([(0, 0), (22, 0), (52, .3), (76, .32), (108, .32), (132, .24), (156, 0), (186, 0)])     # what her bulge stands out further than her sister's, a side


def section(f):
    o = OUT(f); return [(h, b if b < .3/FT else b+o/FT*max(0, min(1, (h*FT-.3)/1.6))*max(0, min(1, 1-(h*FT-B.T0-.5)/2.6))) for h, b in B.section(f)]


L = Form({f: section(f) for f in B.FR}, keel=B.M(B.KEEL), deck=B.M(B.DECK), stem=B.L.stem if False else B.S_([(2.4, 4.6), (3.6, 2.7), (4.6, 1.8), (5.61, 1.45), (7.5, 1.36), (9.4, 1.42), (11, 1.62), (12.2, 1.62), (13.1, 1.2), (13.9, .55), (14.72, 0)]),
         stern=B.S_([(5.5, 183.5), (6.2, 184.4), (7.2, 185.0), (8.4, 185.17), (9.6, 185.0)]), plan=[(0, 0), (.05, .16), (.15, .28), (.35, .43), (.7, .6), (1.2, .76), (1.9, .9), (2.7, 1.02), (3.6, 1.12), (5, 1.24)],
         space=1.0, f0=F0, base=-T0, k0=(2.4/FT, 5.5/FT), bar=.18)
