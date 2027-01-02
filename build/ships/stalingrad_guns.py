"""Steel Currents: Naval Battles. The Stalingrad's guns (1 Jan 2027): her triple 305 mm turret off the owner's picture of her, a long low house of flat plate, its
sides leaning in, its nose cut to three faces, the guns coming out of plain ports; her twin 130 mm, the Ushakov's house with one gun to a slot. Her lesser guns are
the Ushakov's own."""
from ushakov_guns import *
import ushakov_guns as ug
S2 = (1, -1)
GX3 = (-2.3, 0.0, 2.3)


def turret305(b, g):
    "the triple 305: twelve inches, low on her deck; y0 her gunhouse's floor, its roof nearly level"
    ty, tz = 2.07, 2.6; y0 = .5
    lo = [(3.5, 7.3), (4.7, 5.5), (5.5, 2.8), (5.6, -.4), (5.3, -4.0), (4.5, -8.2)]; tp = [(3.2, 5.5), (4.0, 4.3), (4.65, 2.4), (4.75, -.4), (4.5, -3.9), (3.8, -7.9)]
    roof = table([(-8, 4.2), (-2, 4.32), (3, 4.2), (5.6, 3.72)]); hi = [(lerp(a[0], c[0], .84), lerp(a[1], c[1], .84)) for a, c in zip(lo, tp)]; y1 = lambda z: lerp(y0, roof(z), .84)
    W = box_(b, lo, hi, tp, y0, y1, roof, .03)
    b.lathe([(0, .02), (5.3, .02), (5.3, .14), (5.2, .18), (5.2, .44), (5.3, .5), (0, .5)], ax='y', seg=112, mat='dark')
    F_ = lambda x, v, o=0.0: (x, lerp(y0, roof(5.5), v)+o*.45, lerp(7.3, 5.5, v)+o)                                    # her sloping face
    b.add([F_(-3.5, 0), F_(3.5, 0), F_(3.2, 1), F_(-3.2, 1)], [(0, 1, 2, 3)], 'grey')
    for x in GX3:
        w = .62; b.add([F_(x-w, .12, .012), F_(x+w, .12, .012), F_(x+w, .97, .012), F_(x-w, .97, .012)], [(0, 1, 2, 3)], 'black'); b.tube([F_(x+p*(w+.05), v, .03) for p, v in ((-1, .1), (1, .1), (1, .98), (-1, .98))], .055, 6, 'grey', closed=True)
        g.lathe([(0, 1.6), (.56, 1.6), (.56, 4.5), (.5, 4.62), (.5, 5.3), (.44, 5.42), (.41, 8.4), (.37, 8.5), (.26, 13.3), (.285, 13.38), (.285, 13.72), (.2, 13.75), (.16, 13.75), (.155, 13.2), (.155, 12.0), (0, 12.0)], x, ty, tz, 'z', 40, 'smooth'); g.lathe([(.154, 12.1), (0, 12.1)], x, ty, tz, 'z', 20, 'black'); [g.ring(r_, .016, x, ty, tz+z, 'z', 32, 4, 'dark') for z, r_ in ((4.56, .53), (8.45, .4))]
    for s in S2:                                                                                                      # the sight hoods at her shoulders, two lids, the ladder and door behind
        b.lathe([(.32, 0), (.32, .1), (.26, .16), (.26, .5), (.18, .66), (0, .7)], s*3.9, roof(1.6)+.01, 1.6, 'y', 24, 'grey'); b.lathe([(.14, .1), (.14, .4), (0, .42)], s*3.9, roof(1.6)+.36, 1.6, 'z', 14, 'dark'); b.box(.8, .08, .8, s*1.6, roof(-3)+.05, -3.2, .03, 'grey')
        b.door(s*1.5, .65, -8.24, 'z-', .76, 1.6); None
    return ty, tz


def turret305r(b, g):
    "No.2's: the same, and on its roof the small radar on its stand as the picture has it"
    r = turret305(b, g); y = 4.24; b.box(1.6, .12, 1.2, 0, y+.02, -6.4, .03, 'grey'); b.lathe([(.28, .05), (.28, .15), (.18, .25), (.16, .7), (.3, .78), (.3, .95), (0, .97)], 0, y, -6.4, 'y', 22, 'grey'); b.loft([[(a, y+1.25+h, -6.4+e) for h, e in ((-.28, -.1), (.28, -.2), (.28, -.15), (-.28, -.04))] for a in (-.75, .75)], 'grey', caps=True); return r


def twin130(b, g): return ug.quad130(b, g, True)
KINDS = {'sm305': (turret305, 3), 'sm305r': (turret305r, 3), 'bl109': (twin130, 2), 'sm45': (quad45, 4), 'bl25': (quad25, 4)}
