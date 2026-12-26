"""Steel Currents: Naval Battles. The battleship Mutsu as she lay with the Combined Fleet in 1933, the year before her
rebuilding: eight 41 cm in four twins, twenty 14 cm in casemates, four twin 12.7 cm and two twin 40 mm; two funnels,
the fore one bent back in a long S to carry its smoke clear of her bridge; the pagoda of platforms round her seven-
legged foremast (mutsu_bridge.py).

She is the Nagato's sister: what the two shared all their lives (her forecastle and quarterdeck, her casemates, her
barbettes, her mainmast) is read out of nagato.py with her own numbers put in, and stands on her own lines
(mutsu_lines.py), narrower and shorter than the Nagato's after her rebuilding. Her funnels, the towers of her
searchlights and directors between them, her boats and her after tower are hers, off photographs of her and her sister
from 1927 to 1933 and off pictures of detailed models of the two. Metres: x to port, z ahead of her middle, y over her
waterline; she is drawn on the Nagato's own z and set back as a whole at the end."""
import os, re, types
import mutsu_bridge as mb
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'nagato.py'); _s = open(_p).read()
def _r(a, b, n=1):
    global _s; assert _s.count(a) == n, (_s.count(a), a); _s = _s.replace(a, b)
def _cut(a, b=''):
    """Leaves out the lines that begin so."""
    global _s; q = _s.split('\n'); k = [i for i, l in enumerate(q) if l.strip().startswith(a)]; assert k, a; _s = '\n'.join(l if i not in k else (l[:len(l)-len(l.lstrip())]+b if b else '') for i, l in enumerate(q))
_r('from nagato_lines import', 'from mutsu_lines import'); _r("KINDS = jn.KINDS", "import ijn_fine as jf; KINDS = {**jn.KINDS, **jf.KINDS}"); _r("(('t41', 't41a', 't41a', 't41')[i]", "('t41r'")
_s = re.sub(r"\nA3 = \[.*", "\nA3 = []", _s, count=1); _s = re.sub(r"\nA2G = \[.*", "\nA2G = []", _s, count=1); _s = re.sub(r"\nAG1 = \[.*", "\nAG1 = []", _s, count=1); _r('for n, (z, v) in ((2, TT[1]), (3, TT[2])):', 'for n, (z, v) in ():')
_r('HAG = [(9.35, HA, 27.3), (6.1, 10.2, -16.0)]', 'HAG = [(8.05, 11.95, 25.3), (6.1, 10.2, -16.0)]'); _r('AM, D2, HA, HR = 8.2,', 'AM, D2, HA, HR = 6.75,')
# the seventh pair of her lower casemates, beside her second turret, that the Nagato lost in her rebuilding
_r("[(12.55, 39.6), (13.05, 42.0), (13.05, 47.2), (12.1, 50.6), (12.1, 57.6)]", "[(12.55, 39.6), (13.05, 41.6)]+bay(*C0, 13.05)+[(12.3, 53.2), (12.1, 57.6)]"); _r('W1 = [(4.7,', 'C0 = (12.0, 43.9)\nW1 = [(4.7,')
_r('for x, z in C1], XO)', 'for x, z in C1+[C0]], XO)'); _r("for x, z in C1:   ", "for x, z in C1+[C0]:   "); _r("    for i, (x, z) in enumerate(C2): SEATS", "    SEATS.append(('c14', f'Casemate_{s}10', sg*12.0, 3.36, 43.9, sg*.62))\n    for i, (x, z) in enumerate(C2): SEATS")
_r("for a, b in zip(W1[-6:], W1[-5:])", "for a, b in zip(W1[-3:], W1[-2:])"); _r(", ((13.05, 42.0), (13.05, 47.2))):", "):"); _r("(-30.6, 44.2, 7.4)", "(-30.6, 56.0, 7.4)"); _r("XO if z < 20 else 13.05), 3.4", "XO if z < 20 else 12.1), 3.4"); _r("(-36, -4.4, 24.4, 41, 52.6)", "(-36, -31)")
_cut("x, z, v, R = A3[0][0]"); _cut("lockers(A, sg*x, v, z, R, 7,"); _cut("x, v, z, R = A3[3][0]"); _cut("x, v, z = A2G[2][:3]"); _cut("x, v, z = A3[5][:3]")
_s = _s[:_s.index("    # on the deck abaft the turret: ventilators")]+"    battery_deck(A)\n"+_s[_s.index("\n\n# ---- the boat deck between"):]
# her shorter stern
for a, b in (("lerp(-111.9, ZB-.02", "lerp(-102.8, ZB-.02"), ("strake(F, sg, -106, ZB", "strake(F, sg, -98, ZB"), ("strake(F, sg, -104, -42", "strake(F, sg, -97, -42"), ("z = -106.5+2.05*i", "z = -98.3+2.05*i"), ("-76, -86, -97):", "-76, -86, -93):"), ("(-98.0, 3.2, .3, .85)", "(-95.4, 2.9, .3, .85)"),
             ("for z in (-101.4, -103.0)", "for z in (-93.0, -94.6)"), ("((0, -97.0), (0, -74.8))", "((0, -93.6), (0, -74.8))"), ("(-101.6, .85, 1.0)", "(-97.6, .8, .9)"), ("fr(-108.4), 1.8); o = [(ME(z)-.12, z) for z in (-108.8, -110.0, -111.0, -111.6)]+[(.9, -112.0)]", "fr(-99.6), 1.8); o = [(ME(z)-.12, z) for z in (-100.0, -101.2, -102.0, -102.5)]+[(.9, -102.9)]"),
             ("(-48.0, -62.4, -76.6, -90.0, -104.6)", "(-48.0, -62.4, -76.6, -88.0, -96.8)"), ("(-58.2, -84.4, -99.4)", "(-58.2, -84.4, -91.0)"), ("z = -109.6; v = MD(0, z)", "z = -100.6; v = MD(0, z)"), ("(4.6, -95.0), -95.0", "(4.6, -90.6), -90.6") if False else ("cowl(F, sg*4.6, MD(4.6, -95.0), -95.0", "cowl(F, sg*4.6, MD(4.6, -91.6), -91.8"), ("-7.35+.6*((z+2)/38)**2, d=.9", "-6.95+.5*((z+2)/38)**2, d=.8"),
             ("[(-9.0, -91.4), (-7.0, -90.9), (-5.0, -90.8), (-2.6, -91.0)], [(-9.0, -96.4), (-6.0, -97.2), (-2.6, -97.0)]", "[(-8.6, -89.9), (-6.8, -89.5), (-4.8, -89.4), (-2.5, -89.6)], [(-8.6, -94.8), (-5.8, -95.5), (-2.5, -95.3)]"), ("K.lathe([(.5, -3.6), (.5, -1.4)], x, 0, -92.9", "K.lathe([(.5, -3.4), (.5, -.7)], x, 0, -91.4")): _r(a, b)
# her mainmast: no aerials of a later war on it, a taller topmast, the boats' boom laid down ahead of the boats
_s = re.sub(r"; ladder13\(M_[^\n]*", "", _s, count=1); _r("(0, 41.6, zt(41.6)), table([(28, .15), (34, .11), (41.6, .05)])", "(0, 53.0, zt(53.0)), table([(28, .19), (40, .13), (53, .05)])"); _r("for v in (33.6, 38.8)]", "for v in (33.6, 38.8, 47.0, 52.6)]"); _r("Vector((-5.6, 12.5, .6))", "Vector((-8.0, 12.3, 1.9))"); _r("c = a.lerp(b, .88)", "c = a.lerp(b, .95)")
_m = types.ModuleType('nagato_for_mutsu'); _m.__file__ = _p; exec(compile(_s, _p, 'exec'), _m.__dict__)
globals().update({k: v for k, v in _m.__dict__.items() if not k.startswith('__')})
import fine as fn, takao_bridge as tb
from fine import *
from bearn import run_
pu, rnd, S_ = mb.pu, mb.rnd, mb.S_
U = lambda x, z: FCD(x, z)

DZ = -4.57                                                                              # from the Nagato's middle to her own
P40 = (12.35, -4.9)                                                                     # her pair of twin 40 mm
AZ, FYT, HYT = -.15, 22.4, 23.1                                                         # her after funnel; the heads of the two
LT = [(3.8, 18.6, 6.5), (3.85, 16.2, 3.35)]                                             # her searchlights between them: off her middle, how high, how far forward
DT = (8.35, 12.4, 6.1)                                                                  # the high-angle directors' towers


def pom40(b, g):
    """The 40 mm Type 91 in pairs, the Vickers two-pounder built under licence: a round pedestal, a plate carriage, two short water-jacketed barrels with their flash cones, the long
    ammunition boxes either side, a seat and a ring sight for each man."""
    ty, tz = 1.42, .05
    b.lathe([(0, 0), (1.02, 0), (1.02, .06), (.9, .1), (.72, .16), (.6, .5), (.66, .58), (.66, .66), (0, .66)], ax='y', seg=40, mat='grey'); b.bolts(20, .96, 0, .06, 0, r=.022); b.box(1.5, .06, 1.5, 0, .69, -.1, .02, 'dark')
    for q in (-1, 1):
        b.side([(-.55, .7), (.45, .7), (.26, ty+.16), (-.2, ty+.16)], .055, q*.44, [[(.0+.1*math.cos(t), 1.02+.12*math.sin(t)) for t in [2*pi*i/10 for i in range(10)]]], mat='grey'); b.cyl(.13, .1, q*.5, ty, tz, 'x', 18, .014, 'grey')
        b.box(.3, .42, .85, q*.7, ty+.0, -.12, .03, 'grey'); [b.cube(.02, .34, .03, q*.86, ty, -.42+.2*k, 'dark') for k in range(4)]; b.handwheel(.16, q*.62, 1.0, -.62, ax='z', mat='dark', knob=True); b.rod((q*.62, 1.0, -.6), (q*.5, 1.0, -.2), .02, 6, 'dark')
        b.rod((q*.75, .72, -.9), (q*.75, 1.0, -.95), .03, 6, 'grey'); b.box(.3, .05, .28, q*.75, 1.03, -.95, .02, 'canvas'); b.box(.28, .24, .04, q*.75, 1.24, -1.1, .012, 'canvas'); b.tube([(q*.52, ty+.1, -.2), (q*.56, 1.95, -.24)], .016, 5, 'grey'); [b.ring(r, .008, q*.56, 2.08, -.22, 'z', 14, 3, 'dark') for r in (.14, .07)]
    b.tube([(-1.0, .7, -1.2), (-1.0, 1.25, -1.25), (1.0, 1.25, -1.25), (1.0, .7, -1.2)], .02, 6, 'grey')
    g.cyl(.075, .86, 0, ty, tz, 'x', 16, .01, 'grey')
    for x in (-.2, .2):
        g.box(.2, .3, 1.0, x, ty, tz-.3, .025, 'gun'); g.box(.12, .12, .5, x, ty+.2, tz-.3, .02, 'dark'); g.lathe([(0, .15), (.1, .15), (.1, .95), (.085, 1.0), (.06, 1.05), (.05, 1.3), (.055, 1.32), (.1, 1.66), (.093, 1.66), (.03, 1.42), (0, 1.42)], x, ty, tz, 'z', 16, 'gun'); [g.ring(.103, .01, x, ty, tz+z, 'z', 16, 4, 'gun') for z in (.2, .9)]; g.rod((x, ty-.13, tz+.1), (x, ty-.13, tz+.95), .025, 6, 'dark')
    return ty, tz


KINDS = {**_m.KINDS, 'm40v': (pom40, 2)}
for sg, s in ((1, 'P'), (-1, 'S')): SEATS.append(('m40v', f'Twin40_{s}', sg*P40[0], U(*P40)+.42, P40[1], sg*1.75))
SEATS0, SEATS = SEATS, [(k, n, x, y, z+DZ, a) for k, n, x, y, z, a in SEATS]
SHEET = {'main': ['t41r'], 'sec': ['c14'], 'aa': [
    ('h127t', '12.7 cm Type 89', 127, 4.0, 6200, 'ha', (-.14, 1.57), ['Four 12.7 cm/40 Type 89 twins in their shields, two a side: abreast her pagoda, and abreast', 'her mainmast a deck lower.'], 'dp'),
    ('m40v', '40 mm Type 91', 40, .6, 3600, 'aa', (-.087, 1.4), ['Two twin 40 mm, the Vickers two-pounder built under licence as the Type 91, on her deck\'s', 'edge abreast her after funnel.'])]}
FIT = dict(seed=52, dense=1.3, bridges=('Lower_Bridge', 'Compass_Bridge', 'Signal_Deck', 'Lamp_Deck', 'Lookout_Deck', 'Night_Glass_Deck', 'Foretop'))
V_ = {'bow': ((-72, 28, 170), (0, 9, 34), 32), 'quarter': ((76, 32, -172), (0, 7, -34), 32), 'port': ((290, 18, 0), (0, 12, 0), 45), 'stbd': ((-290, 18, 0), (0, 12, 0), 45), 'top': ((0, 306, 0), (0, 0, .01), 43), 'pagoda': ((-40, 28, 78), (0, 23, 30), 42), 'pagodaft': ((38, 34, -10), (0, 22, 24), 46),
      'funnel': ((34, 27, 26), (0, 14, 6), 46), 'funnels': ((90, 16, 6), (0, 14, 6), 27), 'waist': ((-30, 25, -16), (-3, 9, 2), 46), 'boats': ((26, 26, -14), (3, 8, -4), 44), 'after': ((-34, 26, -50), (0, 13, -20), 44), 'aftp': ((30, 24, -40), (0, 12, -20), 44), 'turrets': ((24, 24, 96), (0, 9, 54), 42), 'side': ((52, 14, 58), (12, 6, 30), 40),
      'quarterdeck': ((32, 26, -118), (0, 5, -74), 44), 'stern': ((-28, 13, -130), (0, 2, -92), 38), 'under': ((-44, -16, -128), (0, -5, -82), 34), 'ahead': ((0, 16, 190), (0, 18, 30), 20), 'pom': ((20, 11, -9), (12, 7.5, -5), 34), 'cas': ((30, 10, 56), (12, 5, 36), 34)}
VIEWS = {k: ((a, b, c+DZ), (d, e, f+DZ), g) for k, ((a, b, c), (d, e, f), g) in V_.items()}
_L0 = LAMPS; LAMPS = []


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=34); H.crease = 40; out.append(H); dk(top, lambda z: 'wood'); dk(low, lambda z: 'wood' if z < -42 else 'grey')
    dk([(x, FC(z)+.0, z) for x, z in D1C], lambda z: 'wood'); _L0.clear(); LAMPS.clear()
    underwater(out); on_side(out); casemates(out); forecastle(out); upper_battery(out); mb.tower(out); casing(out); fore_funnel(out); after_funnel(out); lamp_towers(out); director_towers(out)
    after_tower(out); mainmast(out); boats(out); catapult(out); quarterdeck(out); rigging(out)
    tr = stand(out, SEATS0, KINDS, crease_by={'t41r': 32, 'c14': 30, 'h127t': 34})
    def back(q):                                                                             # the whole of her set back to her own middle
        if isinstance(q, (tuple, list)): return (q[0], q[1], q[2]+DZ) if len(q) == 3 and all(isinstance(v, (int, float)) for v in q) else type(q)(back(v) for v in q)
        return q
    for p in out: p.V = [(x, y, z+DZ) for x, y, z in p.V]; p.rec = [(r[0], *map(back, r[1:])) for r in p.rec]
    LAMPS.extend((k, x, y, z+DZ, s) for k, x, y, z, s in _L0); return out, tr


# ---- her deck between the bridge and the mainmast ----------------------------------------------------------------------------------------------------------
RH = 10.55                                                                              # the roof of the house her fore uptake comes out of


def battery_deck(A):
    """On the deck over her upper casemates abaft the bridge: the house her fore uptake comes up through, ventilators, lockers, the cranes and cutters under the funnel's bend."""
    o = [(3.1, 15.9), (3.45, 16.3), (3.45, 21.9)]; f = mirror(o); A.prism(f, D2-.03, RH-.05, 'grey', top=False, bottom=False); deck_plate(A, mirror([(x+.1, z-.1) for x, z in o]), RH, .09); [A.tube([(x*1.004, y, z) for x, z in f], .03, 5, 'grey', closed=True) for y in (D2+.08, D2+.95)]
    doors(A, o[1], o[2], D2+.06, (.18,), .62, 1.35); lit(A, o[1], o[2], D2+1.0, 1.5, skip=(0,))
    for s in (1, -1):
        for x, z, r, h in ((7.4, 19.4, .4, 1.1), (4.6, 14.2, .44, 1.2), (9.0, 9.6, .34, .95), (2.0, 9.4, .4, 1.0), (5.0, 20.4, .36, 1.0)): mushroom(A, s*x, D2, z, r, h)
        cowl(A, s*6.0, D2, 18.2, 0, .36, 2.1); hosereel(A, s*3.9, D2, 19.4, s*pi/2, .4, .6); ready_box(A, s*8.4, D2, 39.4, 1.0, .8, .5, 0); hatch(A, s*7.6, D2, 40.6, .85, 1.1); hatch(A, s*2.0, D2, 12.6, .9, 1.2); A.locker(s*4.2, D2, 17.2, 1.2, .8, .5, s*pi/2, 'grey')
        # a cutter in its chocks under the bend, the light crane that lifts it: a lattice post and jib, its wires, its winch
        x, z = 5.3, 11.4; fn.chocks(A, s*x, D2, z, 7.0, 2.0, .8, s*.12, .42); fn.open_boat(A, s*x, D2+.42, z, 7.0, 2.0, .8, s*.12)
        X, Z = s*7.9, 13.0; c = fn.lattice(A, (X, D2+.35, Z), (X, 14.4, Z), .62, .4, 5, .05, .03, 4, False); A.lathe([(.55, 0), (.55, .12), (.45, .2), (.45, .35), (0, .35)], X, D2, Z, 'y', 28, 'grey'); A.bolts(14, .5, X, D2+.12, Z, r=.02); a = Vector((X, 10.6, Z)); b = Vector((s*6.1, 15.4, 9.4)); n = 7
        d = (b-a); sd = Vector((d.z, 0, -d.x)).normalized(); R_ = [[a.lerp(b, i/n)+sd*(e*lerp(.26, .1, i/n)) for e in (-1, 1)] for i in range(n+1)]; [A.tube([tuple(r[k]) for r in R_], .045, 7, 'grey') for k in (0, 1)]; [(A.rod(tuple(R_[i][0]), tuple(R_[i][1]), .024, 4, 'grey'), A.rod(tuple(R_[i][i % 2]), tuple(R_[min(n, i+1)][1-i % 2]), .02, 4, 'grey')) for i in range(n+1)]
        A.box(.5, .3, .4, X, 14.5, Z, .04, 'grey'); [A.rod((X+e, 14.6, Z), tuple(b+Vector((e, .05, 0))), .014, 4, 'rail') for e in (-.08, .08)]; fn.fall(A, tuple(b-Vector((0, .1, 0))), (b.x, 11.6, b.z)); fn.hook(A, b.x, 11.5, b.z, .7); fn.wire_reel(A, X, D2+.0, Z-1.0, 0)
        lines_on(A, S_([(3.6, 8.42), (11.0, 8.42)], s), D2, every=1.7) if s > 0 else lines_on(A, [(-11.0, 8.42), (-3.6, 8.42)], D2, every=1.7); A.stairs((s*3.6, U(3, 6.4), 6.2), (s*3.6, D2, 8.3), .62)


KH = 8.75
def casing(out):
    """The low casing down her middle that her after funnel stands on, her boats' cradles on its roof; intakes along its walls."""
    A = P('Casing'); A.crease = 34; out.append(A); o = [(2.5, -13.7), (3.0, -13.2), (3.0, 8.3)]; f = mirror(o); A.prism(f, lambda x, z: U(x, z)-.05, KH-.05, 'grey', top=False, bottom=False); deck_plate(A, mirror([(x+.08, z) for x, z in o]), KH, .09); [A.tube([(x*1.004, y, z) for x, z in f], .035, 5, 'grey') for y in (KH-.7,)]
    for s in (1, -1):
        for z in (-11.4, -8.6, -5.8, -2.0, .6, 5.4): A.push(T(s*3.01, U(3, z)+1.25, z) @ RY(s*pi/2)); (louvre(A, 1.2, .8) if z not in (-8.6, .6) else A.door(0, -1.15, 0, 'z+', .66, 1.45)); A.pop()
        for z in run_(-12.6, 7.6, 1.6): A.push(T(s*3.0, 0, z) @ RY(s*pi/2)); strap(A, .09, KH-6.9, 0, (KH+6.75)/2, 0, .02); A.pop()
        lines_on(A, S_([(2.95, -13.1), (2.95, -10.2)], s), KH, every=1.3); lines_on(A, S_([(2.95, 3.9), (2.95, 8.2)], s), KH, every=1.3)
        for x, z, r, h in ((6.4, 3.4, .42, 1.3), (6.0, .9, .4, 1.1), (11.0, 1.6, .36, 1.0), (4.3, -13.2, .38, 1.1)): mushroom(A, s*x, U(x, z), z, r, h)
        cowl(A, s*5.0, U(5, 1.4), 1.9, 0, .36, 2.2); hosereel(A, s*3.5, U(3.5, -3.6), -3.8, s*pi/2, .4, .6); hatch(A, s*8.0, U(8, .6), .8, .95, 1.3); hatch(A, s*4.6, FCD(4.6, -42.6), -42.4, .95, 1.4); hosereel(A, s*11.8, FCD(11.8, -9.6), -14.6, s*pi/2, .42, .66)
        # the tub of her twin 40 mm on her deck's edge
        x, z = P40; v = U(x, z)+.4; R = 1.95; A.lathe([(R, v-.5), (R, v), (0, v)], s*x, 0, z, 'y', 40, 'grey'); A.lathe([(R-.02, v+.004), (0, v+.004)], s*x, 0, z, 'y', 40, 'deck'); c = ring_of(s*x, z, R, *((-.35, 3.0) if s > 0 else (2*pi-3.0, 2*pi+.35)), 24); screen(A, c, v-.06, v+.92, .6, plates=True); [A.locker(s*(x-2.55), U(x-2.5, z+e), z+e, .8, .72, .45, -s*pi/2, 'grey') for e in (-1.0, .2)]
        for z_, r in ((-15.2, .32), (8.0, .32)): mushroom(A, s*12.4, U(12.4, z_), z_, r, .9)
        lines_on(A, side([(x-.12, z) for x, z in D1E if -44 < z < -7.5]+[(14.0, -7.2)], s), lambda x, z: FCD(x, z)-.02, every=2.0); lines_on(A, side([(14.1, -2.6), (14.1, 3.4), (14.1, 9.0)], s), lambda x, z: FCD(x, z)-.02, every=2.0)
        for x, z, r in ((3.2, -28.6, .4), (10.6, -23.6, .34)): mushroom(A, s*x, FCD(x, z), z, r, 1.0)
        raft_flat(A, s*7.4, FCD(7, -38)+.24, -39.6, 1.5, 2.7, .18); K_.davit_boat(A, s, fr(-53.6), True, 9.0, -.35)


# ---- her two funnels --------------------------------------------------------------------------------------------------------------------------------
PATH = [(8.2, 21.7), (10.2, 20.1), (12.3, 18.3), (14.5, 16.2), (16.6, 13.9), (18.3, 12.1), (19.7, 11.15), (21.2, 10.85), (FYT, 10.8)]    # the middle of her fore uptake: height, how far forward


def curve(P_, n=5):
    """A smooth line through points (Catmull and Rom's), with the way it runs at each."""
    q = [P_[0]]+P_+[P_[-1]]; out = []
    for a, b, c, d in zip(q, q[1:], q[2:], q[3:]):
        for t in [i/n for i in range(n)]: out.append(tuple(.5*(2*b[k]+(c[k]-a[k])*t+(2*a[k]-5*b[k]+4*c[k]-d[k])*t*t+(3*b[k]-a[k]-3*c[k]+d[k])*t**3) for k in (0, 1)))
    out.append(P_[-1]); return [(p, math.atan2(out[min(len(out)-1, i+1)][1]-out[max(0, i-1)][1], out[min(len(out)-1, i+1)][0]-out[max(0, i-1)][0])) for i, p in enumerate(out)]


def head(A, r, y, z0, hw, hl, N, deep=4.2):
    """A funnel's head: the black band's rolled rims, the plates across the mouth, the cage of round bars over it."""
    [A.tube(r(1.02+.03*(k == 1), y-d), .05 if k else .035, 6, 'black', closed=True) for k, d in enumerate((1.5, .05))]
    A.loft([r(1.0, y-1.5), r(1.01, y-1.5), r(1.01, y-.06), r(1.04, y), r(.97, y), r(.95, y-.1), r(.94, y-deep)], 'black', caps=False); A.prism([(p[0], p[2]) for p in r(.94, y)], y-deep, y-deep+.05, 'black')
    for e in run_(-hl*.8, hl*.8, 1.0): w = hw*.94*max(0, 1-(abs(e)/hl)**2.4)**(1/2.4); A.beam((-w, y-.4, z0+e), (w, y-.4, z0+e), .05, .2, 'black')
    for x in (-1.3, 0, 1.3): w = hl*.94*max(0, 1-(abs(x)/hw)**2.4)**(1/2.4); A.beam((x, y-.4, z0-w), (x, y-.4, z0+w), .05, .2, 'black')
    for k in range(8): a = pi*k/8; e = (hw*math.sin(a), hl*math.cos(a)); A.tube([(e[0]*t, y+.02+.82*(1-t*t)**.6, z0+e[1]*t) for t in [math.sin(pi/2*j/7) for j in range(-7, 8)]], .032, 6, 'black')
    for k in (.42, .75): A.tube([(p[0], y+.02+.82*(1-k*k)**.6, p[2]) for p in r(k, y)], .026, 5, 'black', closed=True)


def fore_funnel(out):
    """Her fore uptake, bent back in a long S from under her bridge to stand upright clear of it: ringed with the laps of its plates, stiffened under the bend by a holed girder on two struts; the steam pipes and the ladder that follow it."""
    A = P('Fore_Funnel'); A.crease = 40; out.append(A); N = 56; hw, hl = 2.6, 2.95; base = oval(hw, hl, N, .22); C = curve(PATH, 5); m = len(C)
    def ring(i, k=1.0):
        (y, z), a = C[i]; t = i/(m-1); w = lerp(.97, 1, min(1, t*2)); h = lerp(.93, 1, min(1, t*2)); return [(x*w*k, y-q*h*k*math.sin(a), z+q*h*k*math.cos(a)) for x, q in base]
    A.loft([ring(i) for i in range(m)], 'grey', caps=False); r = lambda k, y: [(x*k, y, PATH[-1][1]+q*k) for x, q in base]; head(A, r, HYT, PATH[-1][1], hw, hl, N, 1.7); A.loft([ring(m-1), r(1.0, HYT-1.5)], 'grey', caps=False)
    for i in range(3, m, 3): A.tube(ring(i, 1.006), .03, 5, 'grey', closed=True)
    for j in range(0, N, 7): A.tube([ring(i, 1.004)[j] for i in range(m)], .02, 4, 'grey')
    # pipes up its back and its flanks, each on its clips, their black heads
    on_ = lambda i, a, d: (lambda R, c: (c[0]+(R[0]-c[0])*(1+d/hw), c[1]+(R[1]-c[1])*(1+d/hl), c[2]+(R[2]-c[2])*(1+d/hl)))(ring(i)[min(range(N), key=lambda j: abs((math.atan2(base[j][0]/hw, base[j][1]/hl)-a+pi) % (2*pi)-pi))], (0, C[i][0][0], C[i][0][1]))
    for a, rr, e in ((.16, .15, 1.9), (-.16, .15, 1.9), (.42, .1, .6), (1.75, .17, -1.2), (-1.75, .17, -1.2), (2.02, .1, -1.9), (-2.02, .1, -1.9)):
        q = [on_(i, a, rr+.05) for i in range(3, m, 2)]; q[-1] = (q[-1][0], HYT-1.7, q[-1][2]); q.append((q[-1][0], HYT-1.4+e+.4, q[-1][2])); steam(A, q, rr, .4, 2.4)
    for i in range(4, m-1): R0, R1 = on_(i, -.55, .12), on_(i+1, -.55, .12); A.rod(R0, R1, .02, 4, 'rail'); S0, S1 = on_(i, -.75, .12), on_(i+1, -.75, .12); A.rod(S0, S1, .02, 4, 'rail'); [A.rod(tuple(Vector(R0).lerp(Vector(R1), t)), tuple(Vector(S0).lerp(Vector(S1), t)), .014, 4, 'rail') for t in (0, .33, .66)]
    # the stay under its bend: two plate struts off the deck, a cross girder with holes through it
    for s in (1, -1):
        A.beam((s*1.9, D2, 10.3), (s*1.75, 15.6, 11.6), .3, .3, 'grey'); A.beam((s*1.9, D2, 13.6), (s*1.75, 13.5, 13.8), .26, .26, 'grey'); A.rod((s*1.88, D2+.3, 10.4), (s*1.8, 13.0, 13.7), .06, 7, 'grey'); [A.box(.6, .06, .6, s*1.9, D2+.03, z, .01, 'grey') for z in (10.3, 13.6)]
        A.push(T(s*1.8, 0, 0)); A.side([(10.7, 13.8), (14.6, 11.9), (14.9, 12.6), (11.2, 15.6)], .06, 0, [[(lerp(11.6, 14.2, k/2)+.2*math.cos(t), lerp(14.1, 12.75, k/2)+.2*math.sin(t)) for t in [2*pi*j/12 for j in range(12)]] for k in range(3)], mat='grey'); A.pop()
        # the sirens on their shelf at its fore side
        A.lathe([(.12, 0), (.12, .35), (.2, .6), (.2, .7), (0, .7)], s*.8, 18.8, PATH[-1][1]+hl+.5, 'y', 14, 'brass'); A.tube([(s*.8, 17.6, PATH[-1][1]+hl+.45), (s*.8, 18.8, PATH[-1][1]+hl+.5)], .05, 7, 'grey')
    A.box(2.2, .06, .8, 0, 18.75, PATH[-1][1]+hl+.4, .01, 'dark'); A.lathe([(3.02, RH), (3.02, RH+.12), (2.7, RH+.2)], 0, 0, 18.6, 'y', 40, 'grey') if False else None


def after_funnel(out):
    A = P('After_Funnel'); A.crease = 40; out.append(A); N = 56; hw, hl = 2.6, 3.05; base = oval(hw, hl, N, .22); r = lambda k, y: [(x*k, y, AZ+q*k) for x, q in base]
    A.loft([r(1.1, KH-.02), r(1.1, KH+.22), r(1.0, KH+.42), r(1.0, HYT-1.5)], 'grey', caps=False); head(A, r, HYT, AZ, hw, hl, N); A.tube(r(1.1, KH+.2), .03, 5, 'grey', closed=True)
    for y in run_(KH+1.7, HYT-3.0, 1.45): A.tube(r(1.006, y), .03, 5, 'grey', closed=True)
    for j in range(0, N, 7): A.tube([(x*1.004, y, AZ+q*1.004) for x, q in (base[j],) for y in (KH+.45, HYT-1.55)], .02, 4, 'grey')
    for a, rr, e in ((pi-.18, .16, 2.4), (pi+.18, .16, 2.4), (pi-.45, .1, -2.4), (pi+.45, .1, -2.4), (1.95, .15, -1.0), (-1.95, .15, -1.0), (2.2, .08, -3.0), (-2.2, .08, -3.0), (.3, .13, .8), (-.3, .13, .8)):
        x, q = base[min(range(N), key=lambda j: abs((math.atan2(base[j][0]/hw, base[j][1]/hl)-a+pi) % (2*pi)-pi))]; n = Vector((x/hw, 0, q/hl)).normalized(); X, Z = x+n.x*(rr+.07), AZ+q+n.z*(rr+.07); steam(A, [(X, KH+.1, Z), (X, 15, Z), (X, HYT-1.0+e, Z)], rr, .3, 2.6)
    with A.at(T(2.62, 0, AZ+.2) @ RY(pi/2)): fn.cage(A, T(0, 0, 0), KH+.4, HYT-.2, .42, .16, False)
    for s in (1, -1):
        for v, l in ((13.6, 1.5),): A.prism(S_([(2.55, AZ-1.9), (3.35, AZ-1.7), (3.35, AZ-.4), (2.6, AZ-.3)], s), v-.05, v, 'dark'); lines_on(A, S_([(3.3, AZ-1.65), (3.3, AZ-.45)], s), v, every=.7)
        A.push(T(s*2.66, KH+1.2, AZ-1.2) @ RY(s*(pi/2+.12))); A.door(0, -.9, 0, 'z+', .56, 1.2); A.pop()


# ---- the towers between them ------------------------------------------------------------------------------------------------------------------------------
def mantlet(A, x, y, z, R, h, a0=0.0, a1=2*pi, r=.085):
    """Splinter mats lashed round a platform's rail: rolled canvas bolsters standing side by side, two lashings round them."""
    n = max(3, round(R*(a1-a0)/(r*2.02)))
    for i in range(n): a = lerp(a0, a1, (i+.5)/n); A.push(T(x+(R+r)*math.sin(a), y, z-(R+r)*math.cos(a))); A.lathe([(0, 0), (r*.7, .02), (r, .1), (r, h-.1), (r*.7, h-.02), (0, h)], ax='y', seg=8, mat='canvas'); A.pop()
    for v in (h*.25, h*.75): A.tube([(x+(R+2*r)*math.sin(a), y+v, z-(R+2*r)*math.cos(a)) for a in run_(a0, a1, .15)], .014, 4, 'rail')


def lamp_towers(out):
    """The two lattice towers that carry her four great searchlights between her funnels, the higher pair ahead: four legs of angle, girts and crossed ties, a landing half way, the pans on their brackets with splinter mats round them."""
    A = P('Searchlight_Towers'); A.crease = 34; out.append(A)
    for s in (1, -1):
        c = [(3.25, 7.35), (4.5, 7.35), (4.5, 2.6), (3.25, 2.6)]; y0 = U(4, 5)-.02; ys = [y0, 9.0, 11.2, 13.4, 15.6]; w = lambda i, y: (s*lerp(c[i][0], 3.35 if c[i][0] < 4 else 4.4, (y-y0)/9), y, lerp(c[i][1], 7.1 if c[i][1] > 5 else 2.85, (y-y0)/9))
        for i in range(4): A.tube([w(i, y0), w(i, 15.6 if i > 1 else 17.9)], .1, 8, 'grey'); A.box(.42, .06, .42, *w(i, y0+.03), .01, 'grey')
        for a, b in zip(ys, ys[1:]):
            for i, j in ((0, 1), (1, 2), (2, 3), (3, 0)):
                A.beam(w(i, b), w(j, b), .09, .12, 'grey'); [A.rod(p, q, .026, 5, 'grey') for p, q in ((w(i, a), w(j, b)), (w(j, a), w(i, b)))]; m = [(p+q)/2 for p, q in zip(w(i, (a+b)/2), w(j, (a+b)/2))]; A.box(.18, .18, .18, *m, .01, 'grey') if i % 2 else None
        v = 12.35; o = S_([(3.0, 2.4), (5.3, 2.4), (5.3, 7.6), (3.0, 7.6)], s); A.prism(o, v-.08, v, 'grey', top=False); A.prism(o, v-.002, v, 'deck', bottom=False); lines_on(A, S_([(3.1, 2.45), (5.25, 2.45), (5.25, 7.55), (3.1, 7.55)], s), v, every=1.2); tb.lamp_sight(A, s*4.6, v, 6.8, s*1.3); tb.lamp_sight(A, s*4.6, v, 3.2, s*1.8); A.locker(s*3.5, v, 5.0, 1.2, .8, .45, s*pi/2, 'grey'); [knee(A, (s*4.45, z), (s*5.25, z), v-.08, .5, .04, False, .08) for z in (2.9, 5.0, 7.1)]
        A.stairs((s*5.7, U(5.7, 4), 3.0), (s*5.0, v, 6.6), .6) if False else A.push(T(s*4.52, 0, 5.0) @ RY(s*pi/2)); fn.cage(A, T(0, 0, 0), y0+.1, v+.9, .42, .1, True); A.pop()
        for x, y, z in LT:
            R = 1.32; q = 15.6 if y < 17 else 17.9; A.lathe([(.5, -.9), (.72, -.85), (.72, -.45), (R-.08, -.14), (R, -.1), (R, 0), (0, 0)], s*x, y, z, 'y', 40, 'grey'); A.lathe([(R-.03, .004), (0, .004)], s*x, y, z, 'y', 40, 'deck'); [(pu(A, T(s*x, y, z) @ RY(2*pi*k/10)), web(A, [(.7, -.8), (R-.06, -.12), (.72, -.12)], .035), A.pop()) for k in range(10)]
            e = ring_of(s*x, z, R, n=30); screen(A, e, y-.08, y+.5, .7, closed=True, plates=False); mantlet(A, s*x, y-.35, z, R, .95, *((.35, 2*pi-.35))); A.lathe([(.55, .004), (.55, .1), (.5, .12), (0, .12)], s*x, y, z, 'y', 28, 'grey'); _L0.append(('sl_jpn110', s*x, y+.12, z, s))
        # the head of the taller half: a round drum over the legs, its rungs; the bridge from it to the lower pan
        x, y, z = LT[0]; A.lathe([(.62, 15.6), (.62, y-.85)], s*x, 0, z, 'y', 28, 'grey'); [A.ring(.635, .022, s*x, v_, z, 'y', 28, 5, 'grey') for v_ in (15.7, 16.7)]; A.prism(S_([(3.1, 2.5), (4.7, 2.5), (4.7, 7.5), (3.1, 7.5)], s), 15.55, 15.63, 'grey'); A.push(T(s*x, 0, z) @ RY(pi)); A.rungs(0, 15.7, y+.1, .64, 'z+', .38, .32, .1); A.pop()
    for z in (4.9,): A.beam((-3.3, 15.4, z), (3.3, 15.4, z), .12, .3, 'grey'); A.beam((-3.1, 12.3, z), (3.1, 12.3, z), .7, .06, 'dark'); [lines_on(A, [(-3.0, z+e), (3.0, z+e)], 12.33, every=1.2) for e in (-.33, .33)]


def director_towers(out):
    """Outboard of them the high-angle directors: a plated house on legs, holed at its foot, the director's drum on its roof, and lower at its outer corner the round house of a hooded sight."""
    A = P('Director_Towers'); A.crease = 34; out.append(A); X, Y, Z = DT
    for s in (1, -1):
        o = [(X-1.35, Z-1.7), (X+1.2, Z-1.7), (X+1.35, Z-1.5), (X+1.35, Z+1.5), (X+1.2, Z+1.7), (X-1.35, Z+1.7)]; q = S_(o, s); y0 = 8.45; b = U(X, Z)
        A.wall(q, y0, Y, .05, closed=True); A.prism(q, Y-.08, Y-.002, 'grey', top=False); A.prism(q, Y-.002, Y, 'deck', bottom=False); A.prism(q, y0, y0+.05, 'grey'); [A.tube([(x, y, z) for x, z in q], .035, 6, 'grey', closed=True) for y in (y0, Y-.04, 10.4)]; lines_on(A, q+[q[0]], Y, every=1.0)
        for x, z in ((X-1.2, Z-1.5), (X+1.15, Z-1.5), (X-1.2, Z+1.5), (X+1.15, Z+1.5)):
            A.beam((s*x, b, z), (s*x, y0, z), .3, .3, 'grey'); A.box(.5, .06, .5, s*x, b+.03, z, .01, 'grey')
        for z in (Z-1.62, Z+1.62): A.push(T(0, 0, z)); f = [(s*(X-1.2), y0), (s*(X+1.15), y0), (s*(X+1.15), b+.25), (s*(X+.9), b+.95), (s*(X-.95), b+.95), (s*(X-1.2), b+.25)]; A.front(f[::s], .05, 0, mat='grey'); A.pop()
        for z in (Z-.8, Z, Z+.8): [(pu(A, T(s*(X+e*1.36), 9.4, z) @ RY(s*e*pi/2)), A.port(0, 0, 0, 'z+', .15) if z != Z else louvre(A, .6, .7), A.pop()) for e in (1, -1)]
        A.push(T(s*X, y0+.1, Z-1.71) @ RY(pi)); A.door(.4, 0, 0, 'z+', .62, 1.5); A.port(-.6, 1.2, 0, 'z+', .15); A.pop(); A.push(T(s*X, 0, Z+1.71)); A.port(-.5, 9.6, 0, 'z+', .15); A.port(.5, 9.6, 0, 'z+', .15); A.rungs(0, b+.2, Y+.2, 0, 'z+', .4, .33, .13); A.pop()
        for i in range(3): A.push(T(s*(X+1.36), 0, Z-1.2+1.2*i) @ RY(s*pi/2)); strap(A, .09, Y-y0-.1, 0, (Y+y0)/2, 0, .02); A.pop()
        # the director on it
        A.lathe([(1.25, Y), (1.25, Y+.12), (1.12, Y+.18), (1.12, Y+.62), (1.3, Y+.7), (1.3, Y+.78), (0, Y+.78)], s*X, 0, Z, 'y', 44, 'grey'); A.bolts(20, 1.2, s*X, Y+.12, Z, r=.02); ha_director(pu(A, T(s*X, Y+.78, Z) @ RY(s*pi/2) @ Matrix.Diagonal((.86, .92, .86, 1))) and A, 0, 0, 0, 0); A.pop()
        # the hooded sight's house at the outer corner, on its round bracket
        x, y, z = X+2.25, 10.9, Z-.55; A.lathe([(.22, -1.15), (.5, -1.05), (.92, -.5), (1.02, -.28), (1.02, 0), (0, 0)], s*x, y, z, 'y', 36, 'grey'); mb.hooded(A, s*x, y, z, s*pi/2, .98, 1.85); A.beam((s*(X+1.3), y-.5, z), (s*(x-.6), y-.3, z), .7, .4, 'grey'); [A.ring(1.03, .024, s*x, y-v, z, 'y', 36, 5, 'grey') for v in (.02, .3)]; [(pu(A, T(s*x, y, z) @ RY(2*pi*k/8)), web(A, [(.5, -1.95), (1.0, -.32), (.9, -1.1)], .035), A.pop()) for k in ()]
        A.lathe([(.22, 0), (.22, y-1.1-b)], s*x, b, z, 'y', 18, 'grey'); A.lathe([(.4, 0), (.4, .05), (.24, .1)], s*x, b, z, 'y', 18, 'grey'); lamp60(A, s*(X+1.9), b, Z+2.6, s*1.0)


def boats(out):
    A = P('Boats'); out.append(A)
    for s in (1, -1):
        x, z = 5.35, -6.4; v = U(x, z); fn.chocks(A, s*x, v, z, 11.6, 2.8, 1.5, 0, .5); fn.motor_boat(A, s*x, v+.5, z, 0, 11.6, 2.8, 1.5)
        x, z = 9.0, -7.9; v = U(x, z); fn.chocks(A, s*x, v, z, 10.6, 2.6, 1.05, s*.03, .5); fn.open_boat(A, s*x, v+.5, z, 10.6, 2.6, 1.05, s*.03, power=s > 0, oars=s < 0, nested=(7.0, 1.8, .7) if s < 0 else None)
        x, z = 1.55, -8.6; fn.chocks(A, s*x, KH, z, 7.6, 1.9, .8, 0, .42); fn.open_boat(A, s*x, KH+.42, z, 7.6, 1.9, .8, 0)


# ---- her after tower -----------------------------------------------------------------------------------------------------------------------------------------
B1, B2_ = 14.9, 18.7
OP = [(0, -25.9), (2.0, -25.9), (3.6, -25.2), (4.5, -23.6), (4.5, -20.4), (3.7, -17.9), (2.6, -16.7), (1.35, -16.3)]
OQ = [(0, -25.6), (1.8, -25.6), (3.4, -24.9), (4.3, -23.4), (4.3, -20.6), (3.4, -18.2), (2.4, -17.0), (1.35, -16.6)]


def after_tower(out):
    A = P('After_Tower'); A.crease = 34; out.append(A); N = 56; ov = lambda hw, hl, v, z=-20.9: [(x, v, z+q) for x, q in oval(hw, hl, N, .3)]; f0 = FC(0)-.05
    A.loft([ov(3.35, 5.0, f0), ov(3.3, 4.95, 9.0), ov(2.9, 4.6, 12.4), ov(2.85, 4.5, B1)], 'grey', caps=False); A.loft([ov(2.35, 3.9, B1), ov(2.3, 3.85, B2_)], 'grey', caps=False)
    for hw, hl, v in ((3.37, 5.02, f0+.1), (3.32, 4.97, 9.0), (3.07, 4.76, 11.0), (2.92, 4.62, 12.4), (2.88, 4.54, 13.8), (2.37, 3.92, B1+.06), (2.34, 3.9, 16.8)): A.tube(ov(hw, hl, v), .032, 5, 'grey', closed=True)
    def at(a, v, o=0.0):
        hw, hl = (3.32, 4.97) if v < 9 else (lerp(3.3, 2.9, (v-9)/3.4), lerp(4.95, 4.6, (v-9)/3.4)) if v < 12.4 else (2.87, 4.54) if v < B1 else (2.33, 3.88); q = min(oval(hw, hl, 88, .3), key=lambda q: abs((math.atan2(q[0]/hw, q[1]/hl)-a+pi) % (2*pi)-pi)); return T(q[0], v, -20.9+q[1]) @ RY(math.atan2(q[0]/hw**1.4, q[1]/hl**1.4)) @ T(0, 0, o)
    for s in (1, -1):
        for v, n in ((8.0, 6), (10.8, 5), (13.4, 5), (16.6, 4)):
            for k in range(n): A.push(at(s*lerp(.45, 2.7, (k+.5)/n), v, .01)); A.port(0, 0, 0, 'z+', .16); A.pop()
        for a in (.8, 1.35, 1.9, 2.45):
            for v0, v1 in ((7.0, 8.9), (12.5, B1-.6), (B1+.2, B2_-.5)): A.push(at(s*a, (v0+v1)/2, -.005)); strap(A, .09, v1-v0, 0, 0, 0, .02); A.pop()
        for a, v in ((1.55, f0+.17), (1.1, B1+.08)): A.push(at(s*a, v)); A.door(0, 0, 0, 'z+', .7, 1.62); A.pop()
        for a, v in ((1.0, 12.9), (2.1, 15.9), (2.2, 9.6)): A.push(at(s*a, v)); jbox(A, 0, 0, 0, 0, .28, .36, .8); A.pop()
        A.push(at(s*2.2, 11.6, .02)); louvre(A, .7, .6); A.pop(); A.tube([tuple(at(s*1.7, v, .1) @ Vector((0, 0, 0))) for v in run_(7.0, 18.0, .8)], .05, 6, 'grey')
    # its two platforms, walled round, on holed knees
    for o, y, hw, hl in ((rnd(OP, 2), B1, 2.85, 4.5), (rnd(OQ, 2), B2_, 2.3, 3.85)):
        mb.deckp(A, o, y); mb.under(A, o, y, .56, -21.0, 1.05, .5, ()); w = whole(o); screen(A, w, y-.1, y+1.15, .85, plates=True); A.tube([(x, y-.12, z) for x, _, z in ov(hw*1.01, hl*1.01, 0)], .05, 6, 'grey', closed=True); f = Line(o)
    for s in (1, -1):
        for x, y, z, a in ((3.5, B1, -23.6, 2.2), (3.6, B1, -21.0, 1.6), (2.9, B1, -18.4, 1.0), (3.5, B2_, -19.6, 1.2)): big_glasses(A, s*x, y, z, s*a, .12)
        x, z = 3.05, -22.2; A.lathe([(.72, B2_), (.72, B2_+.12), (.55, B2_+.2), (.55, B2_+1.0), (.72, B2_+1.08), (.72, B2_+1.16), (0, B2_+1.16)], s*x, 0, z, 'y', 30, 'grey'); _L0.append(('sl_jpn110', s*x, B2_+1.16, z, s)); A.locker(s*2.5, B1, -25.0, 1.0, .7, .42, s*2.7, 'grey'); stand_box(A, s*3.2, B2_, -18.6, s*.9, 1); voicepipes(A, s*2.2, B2_, -17.8, s*.4, 2, 1.1); sight95(A, s*2.5, B1, -17.6, s*.7)
        A.tube([(s*4.1, B1+1.1, -23.9), (s*4.0, B2_-.1, -23.8)], .06, 8, 'grey'); A.tube([(s*2.6, B1+1.1, -25.6), (s*2.5, B2_-.1, -25.3)], .06, 8, 'grey'); ladderway(A, s*3.0, -20.6, B1, -18.4, B2_, .56) if s > 0 else None
        # the 12.7 cm guns' stand each side: a drum corbelled out, its screen
        x, v, z = HAG[1]; R = 2.85; A.lathe([(1.9, FC(0)-v-.05), (1.9, -1.9), (R-.03, -.35), (R, -.3), (R, 0), (0, 0)], s*x, v, z, 'y', 48, 'grey'); A.lathe([(R-.05, .005), (0, .005)], s*x, v, z, 'y', 44, 'deck'); A.lathe([(1.75, .0), (1.75, .04), (1.6, .05)], s*x, v, z, 'y', 40, 'grey'); [A.ring(1.915, .025, s*x, u, z, 'y', 44, 5, 'grey') for u in (FC(0)+.08, v-1.92)]
        screen(A, ring_of(s*x, z, R, *((-.7, pi+.9) if s > 0 else (pi-.9, 2*pi+.7)), 30), v-.05, v+1.0, .8, plates=True); [(pu(A, T(s*x, 0, z) @ RY(s*k*.62)), web(A, [(1.88, v-1.9), (R-.1, v-.32), (1.9, v-.3)], .04), A.pop()) for k in range(6)]
        A.push(T(s*x, FC(0)+.12, z) @ RY(s*1.9)); A.door(0, 0, 1.88, 'z+', .68, 1.6); A.pop(); A.push(T(s*x, 0, z) @ RY(s*.75)); A.rungs(0, FC(0)+.2, v-1.8, 1.9, 'z+', .4, .33, .1); A.port(0, 8.4, 1.88, 'z+', .16); A.pop()
        for a in (.6, 1.2, 1.8, 2.4): A.locker(s*x+s*(R-.42)*math.sin(a), v, z-(R-.42)*math.cos(a), .8, .8, .42, s*(pi-a), 'grey')
    # her after control: the shut director, the hut behind it
    z = -24.0; A.lathe([(1.3, B2_), (1.3, B2_+1.9), (1.62, B2_+2.05), (1.62, B2_+2.15), (0, B2_+2.15)], 0, 0, z, 'y', 40, 'grey'); [A.ring(1.315, .022, 0, B2_+v, z, 'y', 40, 5, 'grey') for v in (.06, 1.8)]; A.push(T(0, 0, z) @ RY(.5)); A.door(0, B2_+.08, 1.28, 'z+', .56, 1.5); A.pop(); [(pu(A, T(0, B2_+1.35, z) @ RY(a)), A.port(0, 0, 1.3, 'z+', .14), A.pop()) for a in (1.5, 2.3, 3.14, -2.3, -1.5, -.5)]; tb.director(pu(A, T(0, B2_+2.15, z) @ RY(pi) @ Matrix.Scale(.92, 4)) and A, 0, 0, 0); A.pop()


def rigging(out):
    w = P('Rigging'); out.append(w); Y = mb.RG+.35
    def aerial(A, B, sag=1.0, n=14, ins=(.05, .95)):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .013, 4, 'rail')
        for t in ins: c = pt(t); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.055, -.22), (.035, -.12), (.055, -.03), (.035, .05), (.055, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
    for s in (1, -1):
        for x0, x1 in ((9.4, 8.6), (7.4, 6.4), (5.6, 4.2)): aerial((s*x0, Y, 29.7+.25*(9.4-x0)*.5), (s*x1, 30.9, MZ), .9)
        for t in (.3, .42, .54, .66, .78, .9): x, z = lerp(3.6, 9.9, t), lerp(31.2, 29.6, t); w.rod((s*x, Y-.35, z), (s*(3.9+1.2*t), mb.TB+1.0, 24.6-1.2*t), .009, 3, 'rail')
        w.rod((s*.3, 30.2, MZ-.4), (s*9.6, U(9.6, -18), -21.5), .018, 4, 'rail'); w.rod((s*.3, 30.2, MZ+.2), (s*10.6, U(10.6, -13), -13.6), .018, 4, 'rail'); w.rod((s*.06, 46.0, -17.0), (s*8.4, 31.05, MZ), .012, 4, 'rail'); w.rod((s*.06, 40.2, -16.9), (s*10.4, U(10, -14), -14.4), .012, 4, 'rail')
        for z0, z1, y in ((PATH[-1][1]+1.6, 18.5, 20.8), (PATH[-1][1]-1.6, 1.5, 20.8), (AZ+1.6, 7.9, 20.8), (AZ-1.6, -9.0, 20.8)): w.rod((s*2.45, y, z0), (s*(9.6 if z1 != 18.5 else 9.0), D2 if z1 > 8.3 else U(9.6, z1), z1), .012, 4, 'rail')
    w.tube([(0, 52.0, -16.7)]+[(0, lerp(52.0, 11.6, t)-5.0*t*(1-t), lerp(-16.7, -103.0, t)) for t in (.25, .5, .75)]+[(0, 11.6, -103.2)], .012, 4, 'rail'); w.tube([(0, 40.8, 29.4)]+[(0, lerp(40.8, 15.4, t)-3.6*t*(1-t), lerp(29.4, 110.8, t)) for t in (.25, .5, .75)]+[(0, 15.3, 110.9)], .012, 4, 'rail'); w.tube([(0, 48.0, -16.8)]+[(0, lerp(48.0, 40.6, t)-3.0*t*(1-t), lerp(-16.8, 28.8, t)) for t in (.25, .5, .75)]+[(0, 40.6, 28.8)], .012, 4, 'rail')


_m.battery_deck = battery_deck
