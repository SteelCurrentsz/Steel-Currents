"""Steel Currents: Naval Battles. The destroyer Samidare of the Shiratsuyu class, late in the war: two 12.7 cm twins, the single that
stood between them aft landed for anti-aircraft guns, two shielded banks of four 61 cm tubes, three 25 mm twins and eight singles.

The Yukikaze came of her class, so her hull (samidare_lines.py), what is fitted along her decks and her funnels are the Yukikaze's
(yukikaze.py) drawn down to her size and moved to where hers stood. Her bridge, a round tower with a low glazed house spread over it
and a round director tower rising through its roof, the boxed stage before it, her platforms, the raised deck her fore tubes stand
over, her two after houses and her masts are her own, off pictures of a detailed model of her and photographs of her sisters.
Metres: x to port, z ahead of her middle, y over her waterline."""
import os, types

import special as sp
from special import *
from ise import run_
from matsu import raft
from kriegsmarine import valve

_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'yukikaze.py'); _y = open(_p).read()
def _r(a, b, n=1):
    global _y; assert _y.count(a) == n, (_y.count(a), a); _y = _y.replace(a, b)
KX, KY, KZ = 9.9/10.8, 3.5/3.76, 111/118.5                                                # what a place on the Yukikaze is multiplied by to stand on her
FWD, MID = -2.0, -1.6                                                                     # her funnels, against the Yukikaze's (in the Yukikaze's metres)
TZ = (6.0, -11.6); ZT1, ZT2 = 38.7, -35.2
_r("from yukikaze_lines import", "from samidare_lines import"); _r("Z1, Z3, T1, T2 = 41.4, -35.0, 7.5, -10.7", f"Z1, Z3, T1, T2 = {ZT1/KZ:.3f}, {ZT2/KZ:.3f}, {TZ[0]/KZ:.3f}, {TZ[1]/KZ:.3f}")
_r("HA_ = [(2.05, 12.9), (2.3, 13.5), (2.3, 21.6), (2.05, ZB)]", f"HA_ = [(2.05, 13.8), (2.3, 14.4), (2.3, 21.6), (2.05, ZB+{-FWD})]"); _r("mirror(HA_[:-1]+[(2.05, ZB-.02)])", f"mirror(HA_[:-1]+[(2.05, ZB+{-FWD}-.02)])"); _r("U(0, 12.9)+.1, 12.9)", "U(0, 12.9)+.1, 13.78)"); _r("(1.95, 12.98), (2.2, 13.5)", "(1.95, 13.9), (2.2, 14.45)"); _r("(1.6, 13.75, s*1.9, .95)", "(1.55, 14.75, s*1.9, .8)")
_r("reload_locker(A, s*3.45, U(3.4, 17.3)-.02, 17.35, 8.9, s); torpedo_gantry(A, s, 1.35, 4.35, U(4.3, 12.2)-.02, 7.0, 12.15, 6.6); A.beam((s*1.3, 6.55, 12.2), (s*1.15, 6.3, 14.9), .3, .06, 'grey')", "pass")
_r("AG1 = [(3.35, 36.1, .5), (3.75, 33.1, .8), (4.1, 28.6, 1.3), (4.4, -14.6, 1.6), (4.45, -28.6, 1.8), (4.05, -39.9, 2.0), (3.05, -48.0, 2.4)]", "AG1 = [(3.3, 34.7, .5), (3.75, 31.4, .9), (0, 0, 0), (0, 0, 0), (0, 0, 0), (2.7, -49.4, 2.4)]"); _r("AG1[:3]", "AG1[:2]"); _r("x, z, _ = AG1[3]; A.lathe([(.6, 0), (.6, .045), (.54, .06)], s*x, U(x, z)-.03, z, 'y', 24, 'grey'); ready_box(A, s*(x-.95), U(x-1, z)-.01, z-1.0, .7, .55, .4, s*pi/2)", "pass")
_r("(39.2, 3.4, .22, .7)", "(39.6, 3.7, .22, .7)"); _r("(36.2, 2.0, .28, .85), (33.0, 1.9, .24, .75), ", "(36.4, 1.6, .26, .8), "); _r("hosereel(F, sg*2.5, U(2.5, 34.6), 34.4, sg*pi/2, .34, .5)", "hosereel(F, sg*1.9, U(1.9, 34.4), 34.2, 0, .34, .5)")
_r("((16.2, 7.5, True), (-4.2, 7.0, False))", "((15.0, 7.0, False), (-2.4, 7.4, True))"); _r("y_gun(F, 0, U(0, -45.2)-.01, -45.2)", "pass"); _i = _y.index("        F.tube([(s*1.4, U(1.4, -43.6), -43.4)"); _j = _y.index("\n", _i); _y = _y[:_i]+_y[_j+1:]; _r("us.paravane(F, s*3.0, U(3, -43.4)+.32, -42.6, pi)", "pass"); _r("K_.lines(F, fr(-31.0), fr(-56.0), 1.35, h=.95)", "K_.lines(F, fr(-26.0), fr(-56.0), 1.35, h=.95)")
_r("charge_rack(F, s*2.0, U(2.0, -45.2)-.01, -45.2, 5, pi/2)", "charge_rack(F, s*1.5, U(1.5, -46.6)-.01, -46.6, 4, pi/2)"); _r("(2.6, -39.0, .24, .75), (1.4, -41.4, .22, .7), (3.6, -37.0, .22, .7)", "(3.4, -40.6, .24, .75), (1.4, -42.4, .22, .7)")
Y = types.ModuleType('yukikaze_for_samidare'); Y.__file__ = _p; exec(compile(_y, _p, 'exec'), Y.__dict__)
UY, MYY, FCY, MEY, LY = Y.U, Y.MY, Y.FC, Y.ME, Y.L
from ijn import main_director, y_gun
from mutsu_bridge import table
U = lambda x, z: UY(x/KX, z/KZ)*KY; ME = lambda z: MEY(z/KZ)*KX; MY = lambda z: MYY(z/KZ)*KY; FC = lambda z: FCY(z/KZ)*KY; ZB = Y.ZB*KZ
def by(dz, *m, dy=0): return lambda out: moved(out, lambda x, y, z: (x*KX, y*KY+dy, (z+dz)*KZ), m)

KINDS = sp.KINDS
ZT, FL, RF = 25.0, 8.45, 10.6                                                             # the middle of her bridge, its floor, its roof
SPEC = dict(foot=[(1.5, -2.7), (2.05, -2.0), (2.25, -.4), (2.2, 1.0), (1.75, 2.2), (.95, 2.85), (0, 3.05)], head=[(1.52, -2.7), (2.1, -2.0), (2.32, -.4), (2.26, 1.05), (1.8, 2.27), (.98, 2.93), (0, 3.13)], glass=[(2.62, -.35), (2.66, .9), (2.4, 2.0), (1.85, 2.8), (1.0, 3.35), (.4, 3.5)],
            wing=[(1.3, -6.6), (2.1, -6.0), (2.72, -3.2), (2.78, -.9), (2.66, -.4)], FL=FL, RF=RF, SILL=9.5, h=.74, roof=[(0, -2.9), (1.4, -2.6), (2.3, -1.6), (2.68, -.4), (2.74, .92), (2.48, 2.06), (1.92, 2.92), (1.05, 3.48), (0, 3.62)], DZ=-1.35, DY=11.9, stair=True)
SY = 6.9; H5 = 4.55                                                                       # the stage before her bridge; the roofs of her after houses
P2 = (Y.PL*KY+.03, (3.45+MID)*KZ, 2.8*KX)
A3 = [(0, SY+.03, 30.5, 0), (P2[2], P2[0], P2[1], 1.4)]; ZS = -29.4; PS = 5.35              # the 25 mm twins; the platform for the pair of singles ahead of her after gunhouse
SEATS = [('t127c', 'Turret_1', 0, U(0, ZT1)+.26, ZT1, 0), ('t127c', 'Turret_3', 0, U(0, ZT2)+.29, ZT2, pi)]+[('tt4j', f'Tubes_{i+1}', 0, U(0, z)+.23, z, i*pi) for i, z in enumerate(TZ)]+[('aa25d', 'Twin25_F', 0, A3[0][1], A3[0][2], 0)]
AG = [(x*KX, None, z*KZ, a) for x, z, a in Y.AG1 if x]; AG.insert(2, (2.05, PS+.02, ZS, 2.0))
for sg, s in ((1, 'P'), (-1, 'S')):
    x, v, z, a = A3[1]; SEATS.append(('aa25d', f'Twin25_{s}', sg*x, v, z, sg*a))
    for i, (x, v, z, a) in enumerate(AG): SEATS.append(('aa25s', f'Single25_{s}{i+1}', sg*x, v or U(x, z)+.02, z, sg*a))
SHEET = {'main': ['t127c'], 'names': ['No.1', 'No.2'], 'aa': [
    ('aa25d', '25 mm Type 96 twin', 25, .16, 3000, 'aa25d', (-.175, 1.396), ['Three 25 mm twins: one on the stage before her bridge and a pair on the platform ahead of her', 'after funnel.']),
    ('aa25s', '25 mm Type 96 single', 25, .22, 3000, 'aa25s', (-.175, 1.396), ['And eight singles: two pairs abreast her bridge, a pair on the platform where her single 12.7 cm', 'stood, a pair on her quarterdeck.'])]}
FIT = dict(seed=82, dense=1.25, bridges=('Bridge',))
VIEWS = {**Y.VIEWS, 'port': ((150, 9, 0), (0, 6, 0), 44), 'bridge': ((-15, 15, 45), (0, 8.4, 25), 38), 'bridgeaft': ((13, 15, 7), (0, 8.6, 21), 46), 'front': ((3, 8.5, 54), (0, 8.2, 25), 26), 'waistp': ((20, 14, 14), (0, 4.5, 3), 48), 'mid': ((-20, 13, -10), (0, 4.5, -10), 52), 'ahouse': ((15, 11, -44), (0, 4.5, -28), 46), 'stern': ((-12, 12, -65), (0, 3, -46), 44), 'side': ((28, 7, 26), (0, 6, 21), 36), 'fun': ((-13, 14, 4), (0, 6, 12), 52), 'break': ((-15, 9, 14), (-3, 4.5, 20), 40)}
LAMPS = []


def bridge_(out):
    dd.LAMPS.clear(); tower(out, U, ZT, SPEC); LAMPS.extend(dd.LAMPS); A = stage(out, U, A3[0][2], SY, 2.6, (1.95, 1.7)); B = P('Bridge_Foot'); B.crease = 32; out.append(B)
    for s in (1, -1): B.locker(s*2.9, U(2.9, 23.4), 23.4, .8, .55, .8, s*pi/2, 'grey'); mushroom(B, s*2.4, U(2.4, 21.0), 20.8, .24, .7); hosereel(B, s*1.2, U(1.2, 33.9), 33.7, 0, .36, .8) if False else None
def mast_(out): tripod(out, U, 18.3, 16.9, (1.3, 2.3), FL-.02, 21.6, ((13.0, 1.15), (17.0, .8)), ((15.6, 3.6), (19.9, 1.6)), dy=FL)
def post(out):
    """The posts under the after end of her wings and the foot of her foremast, on the house at the break."""
    A = P('Mast_Foot'); out.append(A); h = Y.H1T*KY
    for s in (1, -1):
        x, z = 1.2, 18.55; v = h if z < ZB else U(x, z); A.tube([(s*x, v, z), (s*x, FL-.1, z)], .11, 12, 'grey'); A.lathe([(.26, 0), (.26, .05), (.14, .15)], s*x, v, z, 'y', 14, 'grey'); A.rod((s*x, v+.2, z), (s*1.3, FL-.2, 21.4), .05, 7, 'grey'); A.rod((s*x, v+.2, z), (-s*x, FL-.3, z), .035, 6, 'grey')
    A.beam((-1.25, FL-.2, 18.55), (1.25, FL-.2, 18.55), .1, .22, 'grey'); A.tube([(0, h, 18.3), (0, FL, 18.3)], .15, 14, 'grey')


def after_houses(out):
    """Two houses along her after deck: the fore one with a rangefinder, hooded ventilators and her mainmast on it; the after one, which had her single 12.7 cm, with a round-ended platform for two 25 mm."""
    A = P('After_House'); A.crease = 32; out.append(A); o = [(.9, -24.4), (1.6, -23.9), (1.8, -23.0), (1.8, -17.9), (1.4, -17.2), (.8, -16.9)]
    walled(A, o, U, H5, ((3.85, (1.7, 2.6, 4.4, 5.4)),), (3.5, 7.0), louv=((6.2, 3.9, .55, .45),)); z = -18.4; A.lathe([(.85, 0), (.85, .38), (.95, .42), (.95, .5), (0, .5)], 0, H5-.02, z, 'y', 32, 'grey'); rf15(A, 0, H5+.47, z, 0, 2.4)
    for s in (1, -1):
        lines_on(A, S_([(.9, -24.3), (1.55, -23.8), (1.72, -23.0), (1.72, -17.95), (1.32, -17.3), (.75, -17.0)], s), H5, h=.92, every=1.1); A.rungs(s*1.81, U(1.8, -22.4)+.2, H5, -22.4, 'x+' if s > 0 else 'x-', .38, .32, .1); goose(A, s*.95, H5-.02, -20.0, s*1.3, .3, 1.7, 1.0, .5); mushroom(A, s*1.1, H5, -23.2, .22, .65); steam(A, [(s*1.86, 3.3, -23.0), (s*1.86, 3.3, -17.7)], .05, .1, 1.1)
        raft(A, s*1.9, U(1.9, -20)+.6, -20.4, s*pi/2, 1.6, 1.1); A.locker(s*2.4, U(2.4, -18.4)-.01, -18.6, .8, .5, .5, s*pi/2, 'grey'); mushroom(A, s*3.0, U(3.0, -21.6), -21.6, .22, .7); hosereel(A, s*3.0, U(3.0, -25.6), -25.8, s*pi/2, .3, .46)
    with A.at(T(0, U(0, -24.4)+.08, -24.42) @ RY(pi)): A.door(0, 0, 0, 'z+', .62, 1.5)
    B = P('After_Gun_House'); B.crease = 32; out.append(B); o = [(1.0, -31.0), (1.5, -30.6), (1.6, -29.8), (1.6, -27.4), (1.2, -26.8), (.6, -26.6)]; walled(B, o, U, PS-.12, ((3.95, (1.6, 2.6)),), (3.6,), louv=((3.9+.8, 3.9, .5, .4),), lip_=False)
    f = mirror([(.7, ZS-1.75), (1.9, ZS-1.5), (2.85, ZS-.7), (3.0, ZS+.4), (2.5, ZS+1.5), (1.5, ZS+2.1), (.6, ZS+2.2)]); B.prism(f, PS-.1, PS-.002, 'grey', top=False); B.prism(f, PS-.002, PS, 'deck', bottom=False); tread(B, f, PS, .5); B.tube([(a, PS-.05, b) for a, b in f], .045, 6, 'grey', closed=True); screen(B, f, PS-.08, PS+.86, .7, closed=True)
    for s in (1, -1):
        [knee(B, (s*1.58, ZS+d), (s*w, ZS+d), PS-.1, .8, .045, True, .12) for d, w in ((-.9, 2.5), (.2, 2.9), (1.2, 2.55))]; B.lathe([(.6, 0), (.6, .045), (.54, .06)], s*AG[2][0], PS-.01, ZS, 'y', 24, 'grey'); ready_box(B, s*1.2, PS, ZS+1.6, .7, .55, .4, 0); ready_box(B, s*.9, PS, ZS-1.35, .62, .5, .38, pi); B.rungs(s*3.03, U(2.9, ZS)+.2, PS+.6, ZS+.1, 'x+' if s > 0 else 'x-', .36, .32, .12)
    sight95(B, 0, PS, ZS+.4, pi); z = -21.6; M = P('Mainmast'); M.crease = 34; out.append(M); H = 10.6; legs = [((0, H5, z), (0, H, z-.05)), ((.95, H5, z+1.7), (.1, H, z+.1)), ((-.95, H5, z+1.7), (-.1, H, z+.1))]; at = lambda i, v: tuple(lerp(legs[i][0][k], legs[i][1][k], (v-H5)/(H-H5)) for k in range(3))
    for a, b in legs: M.tube([a, b], .085, 9, 'grey'); M.lathe([(.2, 0), (.2, .05), (.1, .12)], a[0], a[1], a[2], 'y', 12, 'grey')
    for v0, v1 in ((6.3, 7.9), (7.9, 9.3)):
        for i, j in ((0, 1), (0, 2), (1, 2)): M.rod(at(i, v0), at(j, v0), .035, 6, 'grey'); M.rod(at(i, v0), at(j, v1), .022, 5, 'grey'); M.rod(at(j, v0), at(i, v1), .022, 5, 'grey')
    us.pole(M, (0, 9.4, z-.04), (0, 15.2, z-.2), table([(9, .12), (12, .09), (15.2, .045)]), 14); us.yard_on(M, 12.0, z-.12, 2.3, .05, (.35, .6, .85)); [M.rod((q*1.6, 12.0, z-.12), (0, 13.3, z-.16), .011, 4, 'rail') for q in (-1, 1)]; ladder13(M, 0, 10.9, z-.36, 3.2, .75, pi); [M.beam((0, v, z-.1), (0, v, z-.32), .08, .07, 'grey') for v in (11.3, 13.4)]
    for v in run_(H5+.5, H, .33): M.tube([(-.14, v, z-.08), (-.14, v, z-.2), (.14, v, z-.2), (.14, v, z-.08)], .011, 4, 'rail')
    M.lathe([(.06, 0), (.06, .06), (0, .1)], 0, 15.2, z-.2, 'y', 8, 'grey')
    for s in (1, -1): x, z = 2.45, -46.5*KZ-1.0; v = U(x, z); D = P(f'Thrower_{"P" if s > 0 else "S"}'); out.append(D); thrower(D, s, x, v, z)


def thrower(D, s, x, v, z):
    """A depth charge thrower on its bedplate: the breech, the arbor, the drum in its cradle, looking out over her side."""
    D.box(.9, .06, .9, s*x, v+.03, z, .015, 'grey'); [D.beam((s*x+e*.3, v+.05, z+d*.3), (s*x+e*.12, v+.45, z+d*.12), .05, .08, 'grey') for e in (-1, 1) for d in (-1, 1)]; a = (s*x-s*.05, v+.4, z); b = (s*x+s*.5, v+1.05, z); D.tube([a, b], .13, 14, 'grey'); D.tube([(s*x+s*.36, v+.88, z), b], .16, 14, 'grey'); D.lathe([(.18, -.16), (.18, .16)], s*x-s*.05, v+.42, z, 'z', 16, 'grey'); D.lathe([(0, -.17), (.18, -.17)], s*x-s*.05, v+.42, z, 'z', 16, 'grey'); D.lathe([(.18, .17), (0, .17)], s*x-s*.05, v+.42, z, 'z', 16, 'grey')
    c = (s*x+s*.66, v+1.22, z); D.lathe([(0, -.38), (.2, -.38), (.225, -.36), (.225, .36), (.2, .38), (0, .38)], c[0], c[1], c[2], 'z', 20, 'dark'); [D.ring(.23, .018, c[0], c[1], c[2]+q, 'z', 20, 5, 'grey') for q in (-.2, .2)]; [D.beam((b[0], b[1], z+q), (c[0]+s*.05, c[1]-.22, z+q), .05, .05, 'grey') for q in (-.2, .2)]


def boats_(out):
    A = P('Cutters'); out.append(A)
    for s in (1, -1): cutter(out, A, s, 3.75, 24.2, 6.4, U, 1.3)
def rigging_(out):
    w = P('Rigging'); out.append(w); pz = 18.0; mz = -21.75
    def aerial(A, B, sag=.5, n=12, ins=(.05, .95)):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .009, 4, 'rail')
        for t in ins:
            for d in (-.012, 0, .012): c = pt(t+d); w.lathe([(0, -.05), (.04, -.03), (.04, .03), (0, .05)], c[0], c[1], c[2], 'z', 7, 'dark')
    yy = 12.0; tt = 15.1
    for s in (1, -1):
        aerial((s*3.3, 15.6, pz+.1), (s*2.1, yy, mz)); aerial((s*1.4, 19.9, pz), (s*1.1, yy+.05, mz), .7); [w.rod((s*3.6*t, 15.5, pz+.1), (s*(1.4+1.0*t), FL+1.08, 18.9+1.4*t), .008, 3, 'rail') for t in (.45, .6, .75, .9)]
        w.rod((s*.08, 18.6, pz), (s*4.3, U(4.3, 12.4)+.05, 12.4), .011, 4, 'rail'); w.rod((s*.05, tt-.6, mz), (s*3.7, U(3.7, -27)+.02, -27.0), .011, 4, 'rail'); w.rod((s*.05, tt-.6, mz), (s*4.1, U(4.1, -16)+.02, -15.6), .011, 4, 'rail')
    a, b = (0, 21.4, pz-.1), (.23, FC(54.3)+3.7, 54.9); w.tube([(.25*t, lerp(a[1], b[1], t)-2.0*t*(1-t), lerp(a[2], b[2], t)) for t in (0, .25, .5, .75, 1)], .009, 4, 'rail'); aerial((0, 21.2, pz-.1), (0, tt, mz-.1), .6); a, b = (0, tt, mz-.1), (.22, U(0, -54.3)+3.7, -55.9); w.tube([(.24*t, lerp(a[1], b[1], t)-1.6*t*(1-t), lerp(a[2], b[2], t)) for t in (0, .25, .5, .75, 1)], .009, 4, 'rail')


PARTS = [by(0, Y.underwater, Y.on_side, Y.break_, Y.forecastle), bridge_, mast_, post, by(FWD, Y.fore_house), by(MID, Y.funnels, Y.lamp_tower), by(0, Y.waist), after_houses, by(0, Y.boats, Y.quarterdeck), boats_, rigging_]


def build():
    out = []; LAMPS.clear(); Y.LAMPS.clear()
    def hull(o): H = P('Hull'); top, low, dk = LY.shell(H, Y.STATIONS, Y.STERN, rows=30); H.crease = 40; o.append(H); dk(top, lambda z: 'lino' if Y.ZB < z < 44.6 else 'grey', 12); dk(low, lambda z: 'lino' if -42.6 < z < Y.ZB else 'grey')
    by(0, hull)(out)
    for f in PARTS: f(out)
    LAMPS.extend((k, x*KX, y*KY, (z+MID)*KZ, *r) for k, x, y, z, *r in Y.LAMPS); return out, stand(out, SEATS, KINDS, crease_by={'t127c': 34, 'tt4j': 34})
