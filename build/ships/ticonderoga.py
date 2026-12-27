"""Steel Currents: Naval Battles. USS Ticonderoga, an anti-aircraft light cruiser of the missile age as the game has her: six single 8-inch Mk 71s, three forward and three aft, each firing over the next; six 76 mm
singles in tubs along her sides, a Phalanx before her bridge, five torpedo tubes a side; a narrow tall casing with her bridge on it, a raked tripod of plated legs, two funnels under raked caps, four dish directors.

How her levels, her houses and her guns lie is off a detailed model of the ship cut level by level; what they look like is off photographs of the Navy's cruisers and destroyers of the sixties and seventies, and
of the USS Hull with the one Mk 71 that went to sea. Metres from the middle of her length (z), her centreline (x, port) and her waterline (y)."""
from usn_decks import *
from ticonderoga_lines import L, STATIONS, STERN, f_
from usn_late import *
from usn_modern import *
import usn_modern as um, usn as old
from usn_walls import Wall, casing
from superbb import gallery
from pt import surf

SH = Ship(L, f_); MD, ME, F_ = SH.MD, SH.ME, SH.F
S0, S1, S2, S3, S4, S5 = 6.72, 8.1, 14.05, 16.4, 20.0, 9.78                          # the long trunk's roof; her superstructure deck; her bridge's; the walk round the house on it; that house's roof; the gallery round her fore funnel
A1, A2, A3 = 11.15, 13.7, 15.85                                                     # aft: three steps up to the deck her after directors stand on
TT = [(59.11, 6.95, 0), (46.01, 9.2, 0), (35.69, 11.5, 0), (-34.91, 9.55, pi), (-44.96, 7.3, pi), (-56.65, 5.2, pi)]
DP = [(4.72, 28.6, 7.3, 0), (5.72, 14.52, 6.95, .22), (4.85, -23.69, 6.5, pi)]


# ---- her guns ------------------------------------------------------------------------------------------------------------------------------------------------------------------
def cloven(b, lv, nw, ny, n=9, mat='grey'):
    """A rounded shell closed right round, split down its front by a slot `nw` wide from height `ny` up. lv: (y, half-breadth, front, middle, back, the slot's depth)."""
    R = []
    for y, w, zf, zm, zb, d in lv:
        a0 = math.asin(min(.95, nw/w)); h = [(nw, zm+(zf-zm)*math.cos(a0))]+[(w*math.sin(a), zm+(zf-zm)*math.cos(a)) for a in [lerp(a0, pi/2, i/n) for i in range(1, n+1)]]+[(w*math.sin(a), zm+(zm-zb)*math.cos(a)) for a in [pi/2+pi/2*i/n for i in range(1, n+1)]]; i0 = (nw, h[0][1]-d)
        h[-1] = (0, h[-1][1]); R.append([(x, y, z) for x, z in [i0]+h]+[(-x, y, z) for x, z in reversed([i0]+h[:-1])])
    b.loft(R, mat); return R


def mk71(b, g):
    """The 8-inch/55 Mk 71: a tall coned house split down its face by the gun's slot, the loader's round-backed box out behind it, on a flat skirted ring."""
    ty, tz = 2.32, .35; b.lathe([(2.72, -.12), (2.8, -.06), (2.8, .1), (2.66, .16), (2.66, .26), (0, .26)], ax='y', seg=52, mat='grey'); b.bolts(36, 2.73, 0, .1, 0, r=.026)
    cloven(b, [(.24, 2.55, 2.58, .1, -1.9, .02), (.5, 2.5, 2.5, .1, -1.9, .02), (1.1, 2.24, 2.22, .1, -1.8, .02), (1.14, 2.22, 2.2, .1, -1.8, 1.15), (2.2, 1.82, 1.74, .08, -1.6, 1.0), (3.14, 1.48, 1.34, .05, -1.4, .85), (3.36, 1.34, 1.16, .05, -1.3, .8), (3.42, 1.2, 1.0, .05, -1.2, .7)], .5, 1.1)
    b.side([(-.4, .34), (-3.0, .34), (-3.4, .62), (-3.62, 1.1), (-3.72, 1.85), (-3.6, 2.6), (-3.3, 3.2), (-2.8, 3.52), (-.3, 3.56)], 2.76, 0, mat='grey', c=.09); b.side([(-.6, .5), (-2.96, .5), (-3.3, .74), (-3.48, 1.15), (-3.57, 1.85), (-3.46, 2.54), (-3.2, 3.06), (-2.74, 3.34), (-.6, 3.38)], 2.82, 0, mat='grey', c=.03)
    [b.wall([(e*.5, 1.0+.2), (e*.5, 2.1)][::e], .3, .3, .02) for e in ()]; b.box(.92, .3, .4, 0, 1.0, 1.75, .04, 'grey')
    for q in (-1, 1):
        for y0, y1 in ((.5, 1.7), (1.72, 3.1)):                                          # the straps over its seams
            k = lambda y: (lerp(2.5, 1.48, (y-.5)/2.64), .1+lerp(2.4, 1.29, (y-.5)/2.64))
            for a in (.62, 1.15): r = lambda y: Vector((q*math.sin(a)*(k(y)[0]+.012), y, .1+(k(y)[1]-.1)*math.cos(a)+.012*math.cos(a))); b.beam(tuple(r(y0)), tuple(r(y1)), .09, .025, 'grey')
        with b.at(T(q*1.42, .62, -1.55) @ RY(q*pi/2)): b.door(0, 0, 0, 'z+', .74, 1.7); jb = um.stud; [jb(b, e, 1.96, .01, .02) for e in (-.3, 0, .3)]
        with b.at(T(q*1.42, 2.0, -2.7) @ RY(q*pi/2)): louvre(b, .62, .8, 6)
        for k in range(8): b.tube([(q*1.4, .8+.33*k, -3.02), (q*1.52, .8+.33*k, -3.02), (q*1.52, .8+.33*k, -2.64+.0), (q*1.4, .8+.33*k, -2.64)], .015, 4, 'rail') if k < 2 else None
        b.tube([(q*1.25, 3.56, -.5), (q*1.25, 3.72, -.5), (q*1.25, 3.72, -2.7), (q*1.25, 3.5, -2.75)], .018, 4, 'rail'); b.box(.32, .4, .5, q*1.3, 3.2, .55, .05, 'grey', RZ(-q*.3)); b.cube(.2, .2, .02, q*1.32, 3.24, .82, 'glass')
        [b.lathe([(.09, 0), (.09, .06), (.05, .1), (0, .1)], q*x, y, z, 'y', 10, 'dark') for x, y, z in ((.6, 3.42, .6), (.8, 3.55, -2.4))]
    for z in (-1.0, -2.1): b.box(.8, .07, .8, 0, 3.58, z, .025, 'grey'); [b.cube(.06, .05, .16, e*.3, 3.63, z-.36, 'dark') for e in (-1, 1)]
    with b.at(T(0, .9, -3.72) @ RY(pi)): [b.tube([(-.2, .33*k, -.12), (-.2, .33*k, .1), (.2, .33*k, .1), (.2, .33*k, -.12)], .015, 4, 'rail') for k in range(1, 7)]
    b.lathe([(.34, 0), (.38, .05), (.38, .34), (.28, .5), (0, .54)], .0, 3.42, .1, 'y', 20, 'grey'); b.cube(.4, .12, .02, 0, 3.66, .47, 'glass')
    # what elevates: the slot's round shield, the slide, the barrel in its sleeve
    g.lathe([(.0, -.46), (.9, -.46), (.9, .46), (0, .46)], 0, ty, tz, 'x', 30, 'grey'); g.box(.8, .62, 1.3, 0, ty, tz+.9, .08, 'grey'); g.tube([(0, ty+.33, tz+.5), (0, ty+.33, tz+1.5)], .07, 8, 'grey')
    g.lathe([(0, 1.4), (.33, 1.4), (.33, 1.6), (.29, 1.66), (.27, 3.1), (.25, 3.16), (.2, 3.2), (.185, 5.2), (.17, 5.24), (.142, 8.6), (.158, 8.68), (.158, 8.82), (.104, 8.82), (.104, 8.2), (0, 8.2)], 0, ty, tz, 'z', 26, 'gun'); g.ring(.335, .02, 0, ty, tz+1.52, 'z', 26, 5, 'dark')
    return ty, tz


def oto76(b, g):
    """The 76 mm/62 single: a smooth round dome split up its face, a slim barrel with a pepper-pot at its muzzle."""
    ty, tz = 1.16, .1; b.lathe([(1.34, -.1), (1.4, -.06), (1.4, .06), (1.3, .1), (1.3, .16), (0, .16)], ax='y', seg=40, mat='grey'); b.bolts(24, 1.35, 0, .06, 0, r=.018)
    lv = [(.14, 1.28, 1.28, 0, -1.28, .01), (.55, 1.3, 1.3, 0, -1.34, .01), (.6, 1.3, 1.3, 0, -1.34, .7)]+[(.95+1.16*math.sin(t), 1.3*math.cos(t), 1.3*math.cos(t), 0, -1.34*math.cos(t), .7*max(.25, math.cos(t))) for t in [1.12*i/7 for i in range(8)]]; cloven(b, lv, .3, .58, 10); b.lathe([(.52, 0), (.42, .08), (.2, .13), (0, .14)], 0, 1.98, -.02, 'y', 22, 'grey')
    b.tube([(1.315*math.sin(a), .78, 1.315*math.cos(a)) for a in [.3+(2*pi-.6)*i/36 for i in range(37)]], .014, 4, 'grey')
    for q in (-1, 1):
        with b.at(T(q*1.3, .74, -.1) @ RY(q*pi/2)): b.box(.6, .5, .03, 0, .2, .0, .02, 'grey'); [stud(b, e*.24, .2+f*.19, .02, .012, .01) for e in (-1, 1) for f in (-1, 1)]
        b.box(.12, .16, .2, q*.78, 1.94, .3, .03, 'grey')
    b.push(T(0, .3, -1.33) @ RY(pi)); b.door(0, 0, 0, 'z+', .5, .8); b.pop()
    g.lathe([(0, -.28), (.56, -.28), (.56, .28), (0, .28)], 0, ty, tz, 'x', 24, 'grey'); g.box(.42, .36, .7, 0, ty, tz+.6, .05, 'grey'); g.lathe([(0, .9), (.16, .9), (.16, 1.3), (.13, 1.36), (.1, 2.3), (.085, 2.34), (.068, 4.2), (.1, 4.24), (.1, 4.66), (.085, 4.7), (.04, 4.7), (.04, 4.4), (0, 4.4)], 0, ty, tz, 'z', 18, 'gun'); [g.ring(.101, .008, 0, ty, tz+4.3+.08*k, 'z', 14, 4, 'dark') for k in range(4)]
    return ty, tz


def quint(b, g): return old.quint(b, g)


KINDS = {'g203': (mk71, 1), 'o76': (oto76, 1), 'cwp': um.KINDS['cwp'], 'tt5': (old.quint, 5)}
SEATS = [('g203', f'Turret_{i+1}', 0, v, z, a) for i, (z, v, a) in enumerate(TT)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, v, a) in enumerate(DP): SEATS.append(('o76', f'Gun76_{s}{i+1}', sg*x, v, z, sg*a if a < 3 else a))
    SEATS.append(('tt5', f'Tubes_{s}', sg*6.35, MD(6.35, -15.4)+.12, -15.4, 0))
SEATS.append(('cwp', 'Phalanx', 0, 13.06, 29.3, 0))
SHEET = {'more': {'cwp': 'ciws: true'}, 'main': ['g203'], 'sec': ['o76'], 'names': ['A', 'B', 'C', 'X', 'Y', 'Z'], 'aa': [('cwp', 'Phalanx CIWS', 20, .02, 1800, 'ciws', (-.44, 1.4), ['Her one Phalanx Mk 15, on her centreline before her bridge.'])]}
FIT = dict(seed=47, dense=1.3, bridges=('Bridge', 'Pilothouse', 'Upper_House', 'After_House'))
VIEWS = {'bow': ((60, 24, 138), (0, 7, 22), 32), 'quarter': ((-62, 24, -138), (0, 7, -22), 32), 'port': ((238, 14, 0), (0, 11, 0), 44), 'stbd': ((-238, 14, 0), (0, 11, 0), 44), 'top': ((0, 250, 0), (0, 0, .01), 43), 'under': ((34, -14, -116), (0, -3, -68), 34),
         'bridge': ((28, 26, 52), (0, 14, 18), 38), 'bridgeaft': ((-30, 28, -14), (0, 15, 12), 42), 'fcsl': ((20, 18, 104), (0, 7, 72), 40), 'waist': ((34, 20, -12), (0, 9, 6), 46), 'after': ((26, 22, -58), (0, 11, -24), 42), 'afterb': ((-26, 20, 0), (0, 10, -18), 46), 'quarterdeck': ((-24, 22, -98), (0, 6, -64), 42),
         'stern': ((20, 14, -116), (0, 5, -84), 38), 'mast': ((28, 36, 36), (0, 26, 8), 44), 'gun': ((11, 13, 46), (0, 11, 35), 44), 'gun2': ((-10, 12, 29), (0, 9, 36), 50), 'low': ((26, 10, 34), (4, 8, 20), 44), 'torp': ((22, 13, -8), (5, 6.5, -20), 44), 'st2': ((16, 6, -96), (4, 3, -84), 40), 'bow2': ((18, 6, 112), (0, 4, 84), 36)}
LAMPS = []


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=34, camber=.018, across=12, paint=lambda z: 'deck'); H.crease = 40; out.append(H)
    underwater(out); sides(out); forecastle(out); trunk(out); casing_(out); galleries(out); bridge(out); pilothouse(out); upper(out); tubs(out); funnels(out); after_house(out); masts(out); decks_(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'g203': 32, 'o76': 32, 'cwp': 34, 'tt5': 34})


def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); foot = table([(-26, -6.7), (-61.5, -6.7), (-63.2, -6.4), (-65.4, -4.6), (-67, -3.2)]); w = table([(-26, .5), (-45, .6), (-60, .46), (-67, .16)]); R = []
    for z in (-26, -31, -36, -41, -46, -51, -56, -60, -61.5, -63.2, -65.4, -67):
        h0, h1 = foot(z), L.y(L.k(f_(z)))+.8; h1 = max(h1, h0+.1); hh = [lerp(h0, h1, t) for t in (0, .03, .2, .5, .8, 1)]; q = [w(z)*.7]+[w(z)]*5; R.append([(a, h, z) for a, h in zip(q, hh)]+[(-a, h, z) for a, h in reversed(list(zip(q, hh)))])
    K.loft(R, 'hull'); rudder(K, [(-6.7, -76.6), (-4.2, -76.0), (-1.3, -75.7)], [(-6.7, -82.0), (-3.4, -82.1), (-1.0, -82.0)], .74); K.lathe([(.4, -1.9), (.4, -.6)], 0, 0, -78.2, 'y', 20, 'hull')
    for sg in (1, -1):
        a, b = Vector((sg*4.2, -3.7, -49)), Vector((sg*4.44, -5.41, -72.9)); u = (b-a).normalized(); c = lambda z: a.lerp(b, (z-a.z)/(b.z-a.z)); K.tube([tuple(a), tuple(b)], .2, 16, 'hull'); K.tube([tuple(c(-49)+Vector((0, .5, 0))), tuple(c(-52)), tuple(c(-54)), tuple(c(-55))], .4, 18, 'hull')
        for z in (-70.8, -60.8):
            q = c(z); K.tube([tuple(q-u*.9), tuple(q-u*.7), tuple(q+u*.7), tuple(q+u*.9)], .38, 18, 'hull')
            for X in (2.9, 5.2): e = Vector((sg*X, 0, z+.2)); e.y = next((v for v in [q.y+.02*k for k in range(600)] if L.half(e.z, v) > X), q.y+2.5)+.25; foil(K, q, e, .85, .14)
    bilge_keel(K, L, -26, 28, y=lambda z: -5.2, d=.75)


def sides(out):
    F = P('Hull_Fittings'); out.append(F); SH.side(F, -89.0, 89.8, ports=(), steps=(68, 26, -26, -74), guard=((-79, -69),), stem=(-6.0, -5, -3, -1, 1, 3, 5, 7, 8.4), cable=(3.4, -84, 80), strakes=((2.2, -52, 48),)); SH.numbers(out, '47', (76.0, 3.9, 2.4), (-82.0, 2.6, 1.0))


def forecastle(out):
    F = P('Forecastle'); out.append(F); anchor(F, L, 82.6, 6.2, 1.0); SH.tackle(F, 80.2, 70.0, (77.0, 73.4), (2.3, 68.2), .85, 1.5, .062, .9); SH.staffs(F, 89.6, None, 5.4); SH.breakwater(F, 65.6, 4.0, 2.2); n = 22
    o = [(ME(z)-.04, z) for z in [lerp(83.0, 90.1, i/n) for i in range(n+1)]]; q = o+[(-x, z) for x, z in reversed(o)]; h = lambda z: lerp(.12, .95, min(1, (z-83)/2.6)); F.wall(q, lambda a, b: MD(a, b)-.05, lambda a, b: MD(a, b)+h(b), .04); F.tube([(a, MD(a, b)+h(b), b) for a, b in q], .05, 6, 'grey')
    SH.put(F, vents=((2.2, 66.8, .4, 1.0), (4.3, 53.6, .4, 1.0), (4.6, 50.6, .34, .9), (3.4, 63.4, .34, .9)), hatches=((3.3, 53.0, .95, 1.3),), mid=((85.4, .8, 1.0), (75.2, .85, 1.1), (67.0, .95, 1.3), (52.6, 1.0, 1.4)), hoses=((3.6, 61.4), (5.0, 48.6)), reels=((3.3, 70.6), (4.4, 56.0)), geese=((2.0, 79.0), (4.9, 52.0)), lockers=((4.2, 58.4, 1.3), (5.3, 46.4, 1.2)))
    SH.barbette(F, 59.11, TT[0][1], 2.62); SH.rails(F, (82.8, 46)); SH.gear(F, (80.0, 68.0, 52.0), (77.0, 62.4, 47.4))
    for sg in (1, -1): um.lifeboat(F, sg*3.9, MD(3.9, 64.4), 64.4, sg*.1, 1)


# ---- her long low trunk, and the block her forward guns are fed from -------------------------------------------------------------------------------------------------------------------------
H1 = [(2.28, 11.2), (5.95, 11.2), (5.55, 20.0), (4.75, 40.4), (3.1, 43.4), (2.7, 46.0)]


def trunk(out):
    A = P('Deckhouse_Main'); out.append(A); lo = lambda x, z: MD(x, z)-.06; ring = [(2.7*math.sin(a), 46.01+2.7*math.cos(a)) for a in [pi/2-pi/2*i/10 for i in range(1, 11)]]; ring[-1] = (0, ring[-1][1]); A.prism(M(H1+ring), lo, S1-.1, 'grey', top=False, bottom=False); d = [(2.28, 11.1), (6.05, 11.1), (5.65, 20.0), (4.85, 40.5), (3.18, 43.5), (2.8, 46.0)]+[(x*1.035, 46.01+(z-46.01)*1.035) for x, z in ring]; deck_plate(A, M(d), S1, .11)
    W = Wall(A, H1[1:5], 5.5, S1-.1); W.door(W.z(18.6), W.z(24.4), W.z(33.2), W.z(39.4)); W.ladder(W.z(36.4)); W.took += [(W.z(14.5), 3.6), (W.z(28.6), 3.8)]; W.fill(11, ('stow', 'hose', 'pipes', 'jbox', 'spares', 'lamp', 'buoy'), .4, .85); W.ports(1.5, 2.2, .16); W.plates(2.2)
    A.push(T(0, 0, 11.2) @ RY(pi)); [A.push(T(x, 5.4, 0)) or A.door(0, 0, 0, 'z+', .7, 1.6) or A.pop() for x in ()]; A.pop(); [put(A, T(s*4.0, 5.3, 11.18) @ RY(pi), P.door, 0, 0, 0, 'z+', .7, 1.6) for s in (1, -1)]
    A.lathe([(2.62, 8.1), (2.62, 9.0), (2.72, 9.06), (2.72, 9.2), (0, 9.2)], 0, 0, 46.01, 'y', 52, 'grey'); A.lathe([(2.56, S1-.02), (2.56, 11.0), (2.68, 11.12), (2.68, 11.5), (0, 11.5)], 0, 0, 35.69, 'y', 52, 'grey')
    for k in range(12): put(A, T(0, 0, 35.69) @ RY(2*pi*k/12+.26), lambda p: (strap(p, .1, 2.8, 0, 9.55, 2.56, .018),))
    o = [(3.3*math.cos(a), 35.69+3.3*math.sin(a)) for a in [2*pi*i/36 for i in range(36)]]; deck_plate(A, o, 10.4, .07, 'dark'); lines_on(A, [(x*.98, 35.69+(z-35.69)*.98) for x, z in o if z > 32.6], 10.4, every=1.3); [put(A, T(0, 0, 35.69) @ RY(a), lambda p: web(p, [(2.5, 10.33), (3.24, 10.33), (3.24, 10.2), (2.5, 9.6)][::-1], .05)) for a in [2*pi*k/12 for k in range(12)]]
    for sg in (1, -1):
        rails(A, side([(x*.985, z) for x, z in d[1:7]], sg), S1, closed=False, holes=[(sg*4.72, 28.6, 5.6), (sg*5.72, 14.52, 5.6)], every=1.6)
        um.lifeboat(A, sg*3.7, S1, 40.6, sg*.2, 1); mushroom(A, sg*3.3, S1, 38.4, .36, .9); mushroom(A, sg*3.0, S1, 21.0, .34, .6); ready_box(A, sg*2.9, S1, 22.6, 1.2, .6, .5, sg*pi/2); ready_box(A, sg*2.9, S1, 19.4, 1.2, .6, .5, sg*pi/2); hosereel(A, sg*3.6, S1, 36.6, sg*pi/2, .4, .6); stair(A, (sg*6.6, MD(6.6, 21), 22.4), (sg*5.2, S1, 22.4), .66) if 0 else A.stairs((sg*4.9, MD(4.9, 9), 9.3), (sg*4.9, S1, 11.3), .66)
        A.beam((sg*(H1[3][0]-.02), 5.9, 39.6), (sg*(H1[3][0]+.36), 7.5, 33.2), .14, .14, 'wood')                       # a boom housed along her side
    # the trunk her funnels and her after house rise from
    T_ = P('Trunk'); out.append(T_); sc = [(3.75*math.sin(a), -34.91+3.75*math.cos(a)) for a in [lerp(.66, pi-.66, i/10) for i in range(11)]]; t = [(2.28, -44.2)]+[q for q in reversed(sc)]+[(2.28, 11.3)]; T_.prism(M(t), lo, S0-.08, 'grey', top=False, bottom=False); deck_plate(T_, M([(x+.06, z) for x, z in t]), S0, .09)
    V = Wall(T_, [(2.28, -31.4), (2.28, 11.1)], MD(2.3, -10), S0-.08); V.took += [(V.z(-8.6), 11)]; V.fill(12, ('stow', 'hose', 'lamp', 'duct'), .8, .6); V.plates(2.4)
    for sg in (1, -1):
        T_.box(1.36, .92, 10.0, sg*2.9, MD(3, -8)+.4, -8.6, .1, 'grey'); [T_.box(1.42, .08, .1, sg*2.9, MD(3, -8)+.86, z, .02, 'grey') for z in (-12.4, -9.9, -7.4, -4.9)]; lines_on(T_, [(sg*2.2, 2.0), (sg*2.2, -3.9)], S0, every=1.5); lines_on(T_, [(sg*2.2, -30.6), (sg*2.2, -31.6)], S0, every=1.0)
        put(T_, T(sg*2.36, MD(2.4, 1.4)+.2, 1.4) @ RY(sg*pi/2), hung_float, 1.3, 2.6); T_.stairs((sg*2.75, MD(2.75, 4), 5.0+1.2), (sg*1.6, S0, 4.6), .6) if 0 else T_.stairs((sg*3.0, MD(3, 0), -3.2+4.6), (sg*3.0, S0-.02, -1.2+4.6), .6) if 0 else None
        lines_on(T_, side([(x*.98, z) for x, z in sc[::-1]], sg), S0, every=1.4); srboc(T_, sg*1.4, S0, -1.2, sg*pi/2); srboc_locker(T_, sg*1.5, S0, 1.4, sg*pi/2)
    T_.lathe([(2.56, S0-.02), (2.56, 9.05), (2.68, 9.17), (2.68, 9.55), (0, 9.55)], 0, 0, -34.91, 'y', 52, 'grey'); T_.lathe([(2.6, 4.9), (2.6, 7.0), (2.72, 7.1), (2.72, 7.3), (0, 7.3)], 0, 0, -44.96, 'y', 52, 'grey'); [put(T_, T(0, 0, -34.91) @ RY(2*pi*k/12+.26), lambda p: (strap(p, .1, 2.2, 0, 7.9, 2.56, .018),)) for k in range(12)]


# ---- the narrow casing up the middle of her --------------------------------------------------------------------------------------------------------------------------------------------------------------
def bite(x, z, r, wx, up=True):
    """Where a 76 mm's sweep cuts into the wall at wx: the arc of it, aft to forward."""
    d = math.sqrt(r*r-(x-wx)**2); a = math.asin(d/r); return [(x-r*math.cos(t), z+r*math.sin(t)) for t in [lerp(-a, a, i/10) for i in range(11)]]
C1 = [(1.3, 3.0), (2.3, 9.4), (2.3, 25.4)]+bite(4.72, 28.6, 3.5, 2.3)[1:-1]+[(2.2, 31.55)]


def casing_(out):
    A = P('Casing'); out.append(A); q = [(.0, 2.35)]+C1; A.prism(M(q), lambda x, z: (S1 if z > 11 else MD(x, z))-.06, S2-.1, 'grey', top=False, bottom=False)
    deck_plate(A, M([(2.36, 10.4), (2.36, 9.35), (1.36, 2.95), (.4, 2.4)][::-1]), S2-.006, .11)
    W = Wall(A, [(2.3, 9.6), (2.3, 25.2)], S1, S2-.1); W.door(W.z(12.6), W.z(20.8)); W.ladder(W.z(23.8)); W.put(W.z(17.0), S1+3.6, louvre, 2.2, 1.5, 9, w=2.5); W.put(W.z(20.0), S1+3.6, louvre, 2.2, 1.5, 9, w=2.5); W.fill(21, ('stow', 'hose', 'pipes', 'jbox', 'spares', 'duct', 'lamp', 'buoy'), .3, .85); W.ports(1.4, 2.1, .16); W.plates(1.9, laps=(S1+2.45,))
    V = Wall(A, [(1.36, 3.2), (2.24, 9.0)], S0, S5-.1); V.door(.5); V.fill(22, ('jbox', 'hose'), .3, .9); V.plates(1.8)
    put(A, T(0, S1+.15, 31.56), P.door, 0, 0, 0, 'z+', .7, 1.6); [put(A, T(s*1.4, S1+2.2, 31.56), louvre, .9, .8, 5) for s in (1, -1)]; [A.port(s*1.5, S1+1.4, 31.56, 'z+', .16) for s in (1, -1)]; A.rungs(0, S1+1.9, 11.8, 31.56, 'z+', .42, .33, .11)
    # the platform her Phalanx stands on, its screen, the drum under it
    p_ = [(2.3, 27.5), (3.0, 27.9), (3.05, 30.9), (2.5, 31.75), (1.2, 32.1)]; deck_plate(A, M(p_), 12.05, .13); o = [(x*.985, z) for x, z in p_[1:]]; screen(A, o+[(-x, z) for x, z in reversed(o)], 11.95, 13.2, every=.9); A.box(2.5, 1.0, 2.5, 0, 12.55, 29.3, .06, 'grey'); [knee(A, (s*x0, z0), (s*x1, z1), 11.94, 1.1, .06, True) for s in (1, -1) for x0, z0, x1, z1 in ((1.3, 28.4, 2.95, 28.4), (2.2, 30.6, 3.0, 30.6), (.9, 31.5, .9, 32.0))]
    [put(A, T(s*1.26, 12.35, 29.3) @ RY(s*pi/2), P.box, .9, .6, .04, 0, .2, 0, .02, 'grey') for s in (1, -1)]


G1 = [(2.3, 13.2), (3.95, 11.3), (3.95, 9.2), (3.4, 9.0), (2.45, 3.0), (1.3, 1.5), (.0, 1.15)]
G2 = [(2.3, 14.7), (4.05, 14.7), (4.05, 9.3), (2.3, 9.3)]


def galleries(out):
    """Two screened walks round her fore funnel's foot: the lower brought to a point aft, the upper a box either side with a long wing trained back."""
    A = P('Funnel_Galleries'); out.append(A); o = [(x, z) for x, z in reversed(G1)]; deck_plate(A, M(o[1:])+[] if 0 else mirror([(a, b) for a, b in G1[::-1] if a > 0]), S5, .1); full = [(x*.985, z) for x, z in G1[:-1]]; full = full+[(0, 1.17)]+[(-x, z) for x, z in reversed(full)]; screen(A, full, S5-.08, S5+1.12, every=1.0)
    for sg in (1, -1):
        [knee(A, (sg*w0, z), (sg*w1, z), S5-.1, 1.0, .06, True) for z, w0, w1 in ((11.0, 2.3, 3.9), (9.6, 2.3, 3.9), (7.2, 1.98, 3.0), (5.0, 1.62, 2.7))]
        deck_plate(A, side(G2[::-1], sg), 12.05, .1); s_ = [(4.0, 14.65), (4.0, 9.35)]; screen(A, side([(2.35, 14.65)]+s_, sg), 11.95, 13.15, every=1.0); w_ = [(4.25, 9.35), (4.3, 9.0), (2.75, 5.9)]; screen(A, side(w_, sg), 11.95, 13.15, every=1.0); deck_plate(A, side([(2.0, 9.3), (4.2, 9.3), (2.7, 5.9), (1.62, 5.9)], sg), 12.056, .09); [knee(A, (sg*2.3, z), (sg*4.0, z), 11.95, 1.1, .06, True) for z in (14.0, 12.4, 10.8)]; knee(A, (sg*2.0, 7.6), (sg*3.4, 7.6), 11.95, .9, .06)
        signal12(A, sg*3.4, 12.05, 13.6, sg*pi/2, 1.2); pelorus(A, sg*3.4, 12.05, 11.6); A.locker(sg*2.7, 12.05, 12.6, 1.4, .9, .5, sg*pi/2, 'grey'); lookout(A, sg*3.4, S5, 10.4, sg*pi/2); stair(A, (sg*3.0, S1, 16.4), (sg*3.0, 12.05, 13.6), .6) if 0 else None; A.stairs((sg*3.1, S5, 7.0), (sg*3.1, 12.05, 9.2), .55) if 0 else A.rungs(sg*2.32, S1+.3, 12.2, 13.9, 'x+' if sg > 0 else 'x-', .42, .33, .11)
        raft_flat(A, sg*3.0, S5+.3, 5.6, .9, 1.8, .16) if 0 else um.lifeboat(A, sg*2.9, S5, 8.0, sg*.1, 1)


# ---- her bridge -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
B1 = [(4.05, 10.4), (3.78, 26.1), (1.3, 28.15)]; PH = [(2.3, 19.2), (1.5, 22.5), (2.3, 22.6), (2.3, 25.3), (1.35, 26.6)]


def bridge(out):
    B = P('Bridge'); out.append(B); deck_plate(B, M([(2.2, 10.3)]+B1), S2, .13); o = [(x*.985, z) for x, z in B1]; o[0] = (3.99, 10.45); f = [(2.35, 10.45)]+o+[(-x, z) for x, z in reversed(o)]+[(-2.35, 10.45)]; screen(B, f, S2-.12, S2+1.2, every=1.0); ln = Line(o+[(-x, z) for x, z in reversed(o)])
    n = 28; q = [ln.at(ln.L*lerp(.3, .7, i/n)) for i in range(n+1)]; B.tube([(x*1.07, S2+1.52, 26+(z-26)*1.16) for x, z in q], .035, 5, 'grey'); [B.beam((x, S2+1.1, z), (x*1.07, S2+1.52, 26+(z-26)*1.16), .035, .045, 'grey') for x, z in q[::2]]
    for a, b in zip(q, q[1:]): v = [(a[0]*1.005, S2+1.22, a[1]+.02), (b[0]*1.005, S2+1.22, b[1]+.02), (b[0]*1.07, S2+1.51, 26+(b[1]-26)*1.16), (a[0]*1.07, S2+1.51, 26+(a[1]-26)*1.16)]; B.add(v, [(0, 1, 2, 3)], 'grey'); B.add([(x, y_-.02, z-.02) for x, y_, z in v], [(3, 2, 1, 0)], 'grey')
    for sg in (1, -1):
        [knee(B, (sg*2.3, z), (sg*lerp(4.02, 3.76, (z-10.4)/15.7), z), S2-.12, 1.2, .06, True) for z in (11.4, 13.4, 15.4, 17.4, 19.4, 21.4, 23.4, 25.0)]; [knee(B, (sg*x, 26.6), (sg*x, 27.9), S2-.12, .8, .05) for x in (.6,)]
        pelorus(B, sg*3.1, S2, 24.8); lookout(B, sg*3.2, S2, 22.6, sg*1.2); signal12(B, sg*3.4, S2, 20.0, sg*pi/2, 1.25); flagbag(B, sg*3.15, S2, 15.0, 1.2); lookout(B, sg*3.3, S2, 18.0, sg*pi/2); B.locker(sg*2.65, S2, 17.0, 1.2, .9, .4, sg*pi/2, 'grey'); big_glasses(B, sg*3.3, S2, 12.4, sg*1.6); stair(B, (sg*3.0, S2, 11.0), (sg*2.75, S3, 13.2), .55) if 0 else None
        put(B, T(sg*3.98, S2+.7, 12.8) @ RY(sg*pi/2), lambda p: (p.box(1.7, .36, .26, 0, 0, .16, .04, 'grey'),)); put(B, T(sg*3.9, S2-.35, 19.0) @ RY(sg*pi/2), lambda p: (p.box(.5, .4, .3, 0, 0, .16, .03, 'grey'), p.lathe([(.12, 0), (.14, .1), (0, .12)], 0, 0, .3, 'z', 14, 'glass')))


def pilothouse(out):
    B = P('Pilothouse'); out.append(B); half = [(2.3, 12.9)]+PH; run = half+[(-x, z) for x, z in reversed(half)]; y0, sill, h = S2-.02, S2+1.12, .78; B.prism(M(half), y0, sill, 'grey', top=False, bottom=False); B.prism(M(half), sill+h, S3-.1, 'grey', top=False, bottom=False); front = PH[2:]; fr = front+[(-x, z) for x, z in reversed(front)]; framed(B, Line(fr), sill, h, .62, mull=.08, visor=.22, wipe=2)
    for s in (1, -1): o = side([(2.3, 12.9), (2.3, 19.2), (1.5, 22.5), (2.3, 22.6)], s); B.wall(o, sill-.02, sill+h+.02, .05)
    B.wall([(2.3, 12.92), (-2.3, 12.92)], sill-.02, sill+h+.02, .05); B.prism(M([(x*.94, 13.1+(z-12.9)*.98) for x, z in half]), y0+.03, y0+.05, 'dark', bottom=False)
    W = Wall(B, [(2.3, 13.0), (2.3, 19.0)], S2, S3-.1); W.door(W.z(14.2), W.z(18.2)); W.fill(31, ('jbox', 'hose', 'pipes', 'lamp'), .3, .7); W.ports(1.45, 1.4, .15); W.plates(1.6); V = Wall(B, [(2.26, 19.4), (1.54, 22.3)], S2, S3-.1); V.ports(1.45, 1.2, .15); [B.door(s*1.2, S2+.12, 12.9, 'z-', .66, 1.5) for s in (1, -1)]
    r_ = [(3.05, 12.7), (3.05, 23.3), (2.5, 24.7), (2.5, 25.5), (1.5, 26.9)]; deck_plate(B, M(r_), S3, .11); o = [(x*.98, z) for x, z in r_[:3]]; [screen(B, side([(2.3, 12.75)]+o, s), S3-.1, S3+1.15, every=1.0) for s in (1, -1)]; [knee(B, (s*2.3, z), (s*3.0, z), S3-.1, .7, .05) for s in (1, -1) for z in (13.6, 15.6, 17.6)]
    B.lathe([(1.2, 0), (1.2, 1.05), (1.5, 1.2), (1.5, 1.28), (0, 1.28)], 0, S3, 25.2, 'y', 32, 'grey'); lines_on(B, [(1.44*math.cos(a), 25.2+1.44*math.sin(a)) for a in [pi*.62+2*pi*.86*i/18 for i in range(19)]], S3+1.28, h=.8, every=.9); dish_director(B, 0, S3+1.28, 25.2, 0)
    for sg in (1, -1): lookout(B, sg*2.65, S3, 21.8, sg*pi/2); pelorus(B, sg*2.65, S3, 19.8) ; B.box(.34, .7, .5, sg*2.68, S3+.35, 15.0, .03, 'grey')


def dish_director(p, x, y, z, yaw=0.0, r=1.28):
    """A missile-age fire control radar: a pedestal's drum, two tapered cheeks, a deep round dish tipped at the sky with its feed on a tripod, counterweights behind."""
    p.lathe([(.8, 0), (.8, .08), (.62, .14), (.56, .8), (.7, .88), (.7, 1.02), (0, 1.02)], x, y, z, 'y', 30, 'grey'); p.bolts(18, .72, x, y+.08, z, r=.016)
    with p.at(T(x, y+1.0, z) @ RY(yaw)):
        p.box(1.3, .16, .9, 0, .08, 0, .03, 'grey')
        for q in (-1, 1): p.side([(-.42, .1), (.42, .1), (.2, 1.0), (.0, 1.22), (-.2, 1.0)], .14, q*.58, mat='grey'); p.lathe([(.2, 0), (.2, .08), (0, .1)], q*.66, 1.0, 0, 'x' if q > 0 else '-x', 18, 'grey'); p.box(.2, .5, .56, q*.76, .42, -.1, .03, 'grey')
        with p.at(T(0, 1.02, 0) @ RX(-.42)):
            p.box(.86, .62, .9, 0, 0, -.12, .05, 'grey'); p.box(.6, .4, .4, 0, .02, -.72, .04, 'grey'); d = lambda t: .34+.44*t*t; p.lathe([(0, d(0)-.05)]+[(r*t, d(t)-.05) for t in (.25, .5, .75, .97)]+[(r+.03, d(1)-.04), (r+.03, d(1)+.03)]+[(r*t, d(t)) for t in (1, .75, .5, .25)]+[(0, d(0))], seg=36, mat='grey')
            for a in [pi/6*k for k in range(12)]: p.tube([(r*t*math.cos(a), r*t*math.sin(a), d(t)-.07) for t in (.2, .5, .75, .96)], .018, 4, 'grey')
            [p.rod((r*.6*math.cos(a), r*.6*math.sin(a), d(.6)), (0, 0, 1.36), .02, 4, 'rail') for a in (pi/2, pi/2+2.1, pi/2-2.1)]; p.lathe([(0, 1.2), (.11, 1.2), (.13, 1.36), (.08, 1.5), (0, 1.52)], seg=14, mat='dark'); p.box(.3, .24, .6, .5, r*.78, .5, .03, 'grey')


def upper(out):
    """The house on top of it: sloping plated sides with a long row of glass leaning in all round, its roof the after of her two forward directors' own deck."""
    B = P('Upper_House'); out.append(B); lo, hi = [(2.2, 13.9), (2.2, 22.0), (1.3, 23.4)], [(1.45, 14.9), (1.45, 20.9), (.85, 21.9)]; Y0, Y1 = S3-.02, S4-.1; at = lambda t: [(lerp(a[0], b[0], t), lerp(Y0, Y1, t), lerp(a[1], b[1], t)) for a, b in zip(lo, hi)]; full = lambda h: h+[(-x, y, z) for x, y, z in reversed(h)]
    B.loft([full(at(t)) for t in (0, .34, .72, 1)], 'grey', caps=False); deck_plate(B, M([(x*1.06, 14.9+(z-14.9)*1.03) for x, z in hi]), S4, .1); [B.tube(full(at(t)), .03, 5, 'grey', closed=True) for t in (.02, .34, .72)]
    h = full(at(0))
    for i in range(len(h)-1):                                                                              # its panes, each in a frame, straight on the slope
        a0, b0, a1, b1 = (Vector(full(at(t))[k]) for t in (.36, .7) for k in (i, i+1)); l = (b0-a0).length; n = max(1, round(l/1.0)); nn = (b0-a0).cross(a1-a0).normalized(); nn = nn if nn.dot(Vector((a0.x, 0, a0.z-18.5))) > 0 else -nn
        for k in range(n):
            q = [a0.lerp(b0, (k+.1)/n), a0.lerp(b0, (k+.9)/n), a1.lerp(b1, (k+.9)/n), a1.lerp(b1, (k+.1)/n)]; c = sum(q, Vector())/4; B.add([tuple(v+nn*.018) for v in q], [(0, 1, 2, 3) if (q[1]-q[0]).cross(q[3]-q[0]).dot(nn) > 0 else (3, 2, 1, 0)], 'glass'); B.tube([tuple(v+nn*.02) for v in q], .035, 4, 'grey', closed=True); B.beam(tuple(q[3]+nn*.04), tuple(q[2]+nn*.04), .16, .03, 'grey')
    B.door(0, S3+.1, 13.98, 'z-', .7, 1.6); lines_on(B, [(x*.98, 14.9+(z-14.9)*1.0) for x, z in hi]+[(-x*.98, 14.9+(z-14.9)*1.0) for x, z in reversed(hi)]+[(hi[0][0]*.98, hi[0][1])], S4, h=.9, every=1.2); dish_director(B, 0, S4, 18.2, 0, 1.4)
    for sg in (1, -1): LAMPS.append((sg*1.1, S4, 16.0, sg)); whip9(B, sg*1.3, S4+.1, 21.2, 4.2)
    B.box(.7, .8, .7, 0, S4+.4, 15.6, .04, 'grey')


# ---- the tubs her 76 mm stand in -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def tubs(out):
    A = P('Gun_Tubs'); out.append(A)
    for sg in (1, -1):
        for i, (x, z, v, rest) in enumerate(DP):
            R = 3.0; xs = sg*x; base = S1 if i < 2 else S0; b0 = MD(x, z); A.lathe([(1.66, b0-.06), (1.66, v-.42), (1.74, v-.36), (1.74, v-.14), (0, v-.14)], xs, 0, z, 'y', 40, 'grey'); fl = v-.16
            half = [(R*math.sin(a), R*math.cos(a)) for a in [pi*k/22 for k in range(23)]]; o = [(xs+sg*a, z+b) for a, b in half]+[(sg*2.3, z-R), (sg*2.3, z+R)]; o = o if sg > 0 else o[::-1]; deck_plate(A, o[::-1], fl, .1); ring = [(xs+sg*a*.99, z+b*.99) for a, b in half]; ring = [(sg*(x-1.0), z+R*.99)]+ring+[(sg*(x-1.0), z-R*.99)]; screen(A, ring if sg < 0 else ring[::-1], fl-.1, fl+1.12, every=.9)
            for k in range(7):
                with A.at(T(xs, 0, z) @ RY(sg*pi*(k+.5)/7)): web(A, [(1.66, fl-.1), (R-.06, fl-.1), (R-.06, fl-.24), (1.66, fl-1.0)][::-1], .06)
            put(A, T(xs, b0+.15, z) @ RY(sg*pi/2), P.door, 0, 0, 1.64, 'z+', .62, 1.2); [put(A, T(xs, fl+.02, z) @ RY(sg*(pi/2+e)), lambda p: (p.box(.9, .7, .36, 0, .36, R-.34, .03, 'grey'), p.box(.94, .05, .4, 0, .73, R-.34, .01, 'grey'))) for e in (-.9, -.45, .45, .9)]
            if i == 2: A.stairs((sg*3.6, MD(3.6, z), z-R-2.0), (sg*3.6, fl, z-R+.1), .6)


# ---- her funnels ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def stack(out, name, z0, z1, w, y0, y1, up, plat=None, boxes=()):
    """A round-ended funnel: its casing, the collar that flares about its head, the raked hood open to the sky over it, a grating down the mouth; `plat` a walk part way up, `boxes` the louvred trunks on its flanks."""
    p = P(name); out.append(p); n = 12; zc = (z0+z1)/2; hl = (z1-z0)/2; half = lambda k=1.0, e=0.0: [((w*k+e)*math.cos(t), zc+math.copysign(hl*k+e-(w*k+e), math.sin(t))+(w*k+e)*math.sin(t)) for t in [-pi/2+pi*i/n for i in range(n+1)]]; O = lambda k=1.0, e=0.0: half(k, e)+[(-x, z) for x, z in reversed(half(k, e)[1:-1])]; o = O(); casing(p, o, y0-.05, y1, 1.4, [lerp(y0, y1, k/6) for k in range(1, 6)])
    p.loft([[(x, y1-.03, z) for x, z in O()], [(x, y1+.42, z) for x, z in O(1, .42)], [(x, y1+.5, z) for x, z in O(1, .42)], [(x, y1+.52, z) for x, z in O(1, .0)]], 'grey', caps=False); p.tube([(x, y1+.46, z) for x, z in O(1, .43)], .04, 5, 'grey', closed=True); lines_on(p, [(x, z) for x, z in O(1, .36)+[O(1, .36)[0]]][::3]+[O(1, .36)[0]], y1+.5, h=.7, every=1.1) if up > 1.5 else None
    rim = lambda z: y1+.5+lerp(up*.3, up, (z-z0)/(z1-z0)); a, b = O(1, .02), O(1, -.1); p.loft([[(x, y1+.45, z) for x, z in a], [(x, rim(z), z) for x, z in a], [(x, rim(z)-.01, z) for x, z in b], [(x, y1+.6, z) for x, z in b]], 'grey', caps=False); p.tube([(x, rim(z), z) for x, z in O(1, -.04)], .055, 6, 'grey', closed=True); p.prism(b, y1+.52, y1+.6, 'black', bottom=False)
    for i in range(1, 6): z = lerp(z0, z1, i/6); p.beam((-w+.1, rim(z)-.18, z), (w-.1, rim(z)-.18, z), .05, .16, 'dark')
    [p.beam((x, rim(z0+.5)-.2, z0+.5), (x, rim(z1-.5)-.2, z1-.5), .05, .16, 'dark') for x in (-.5, 0, .5)]
    for i in range(0, 2*n, 2): x, z = a[i]; p.beam((x*1.01, y1+.5, zc+(z-zc)*1.01), (x*1.01, rim(z)-.05, zc+(z-zc)*1.01), .06, .04, 'grey')
    for sg in (1, -1):
        for y, z, l, h in boxes: p.box(.34, h, l, sg*(w+.12), y, z, .05, 'grey'); put(p, T(sg*(w+.3), y, z) @ RY(sg*pi/2), louvre, l-.3, h-.3, int(h/.16))
        steam(p, [(sg*(w+.08), y0+.3, z0+1.6), (sg*(w+.08), y1-.3, z0+1.6), (sg*(w+.6), y1+.6, z0+1.6), (sg*(w+.6), y1+1.6, z0+1.6)], .1, .35, 1.8, sec=9); steam(p, [(sg*(w+.06), y0+.3, z0+2.1), (sg*(w+.06), y1-.6, z0+2.1)], .07, .3, 1.8, sec=8)
    p.rungs(0, y0+.4, y1-.1, z1, 'z+', .42, .34, .13); [p.lathe([(.08, 0), (.08, .26), (.14, .44), (.14, .5), (0, .5)], s*.36, y1-1.5, z1+.42, 'y', 14, 'brass') for s in (1, -1)]; p.box(1.2, .06, .66, 0, y1-1.53, z1+.36, .015, 'grey')
    if plat: v = plat; q = O(1, 1.0); deck_plate(p, q[::-1], v, .08, 'dark'); lines_on(p, [(x*.98, zc+(z-zc)*.985) for x, z in q+[q[0]]], v, h=.95, every=1.3); [knee(p, (x, z), (x+(x2-x)*.95, z+(z2-z)*.95), v-.08, .7, .05) for (x, z), (x2, z2) in list(zip(O(), q))[1::3]]
    return p


def funnels(out):
    A = stack(out, 'Funnel_Forward', 2.2, 7.9, 1.42, S5, 21.7, 1.9, None, ((18.9, 5.9, 1.5, 2.6), (18.9, 4.1, 1.5, 2.6)))
    for sg in (1, -1):                                                                                          # a light director's stage out on either flank
        q = side([(1.4, 3.6), (3.3, 3.6), (3.5, 4.0), (3.5, 5.6), (3.3, 6.0), (1.4, 6.0)], sg); deck_plate(A, q, 16.3, .09, 'dark'); lines_on(A, side([(1.7, 3.68), (3.24, 3.68), (3.42, 4.05), (3.42, 5.55), (3.24, 5.92), (1.7, 5.92)], sg), 16.3, h=.95, every=1.1); [knee(A, (sg*1.42, z), (sg*3.4, z), 16.21, 1.2, .06, True) for z in (4.1, 5.5)]; bb.mk56(A, sg*2.6, 16.32, 4.8, sg*pi/2) if 0 else mk63(A, sg*2.6, 16.32, 4.8, sg*pi/2)
    B = stack(out, 'Funnel_After', -12.0, -6.5, 1.3, 8.9, 18.4, 1.7, 13.3, ((16.1, -8.0, 1.2, 2.3), (16.1, -9.6, 1.2, 2.3)))
    for sg in (1, -1): mk63(B, sg*2.5-sg*.35, 13.3, -9.2, sg*pi/2); um.whip(B, sg*1.6, 18.9, -7.4, 8.4, (sg*.5, .3)); srboc_locker(B, sg*1.6, 9.0, -5.4, 0) if 0 else None


# ---- her after house ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def after_house(out):
    A = P('After_House'); out.append(A); ar = bite(4.85, -23.69, 3.55, 2.28); base = [(1.4, -29.9), (2.28, -29.2)]+ar+[(2.28, -10.0)]; A.prism(M([(2.28, -10.02), (2.28, -4.9), (1.7, -4.5)]), S0-.05, 8.95, 'grey', top=False, bottom=False); deck_plate(A, M([(2.34, -10.0), (2.34, -4.85), (1.75, -4.4)]), 9.02, .1); lines_on(A, [(2.2, -9.9), (2.2, -4.95), (1.66, -4.55), (-1.66, -4.55), (-2.2, -4.95), (-2.2, -9.9)], 9.02, every=1.3)
    A.prism(M(base), S0-.05, A1-.02, 'grey', top=False, bottom=False); up = [(1.4, -29.9), (2.28, -29.2), (2.28, -14.3)]; deck_plate(A, M([(2.34, -14.4), (2.34, -9.95)]), A1, .1); A.prism(M(up), A1-.05, A2-.1, 'grey', top=False); deck_plate(A, M([(2.34, -17.7), (2.34, -14.2)]), A2, .1); A.prism(M([(1.5, -26.7), (2.28, -26.1), (2.28, -17.6)]), A2-.1, A3-.1, 'grey', top=False, bottom=False); A.prism(M([(1.5, -29.6), (2.28, -29.1), (2.28, -26.0)]), A2-.12, A2-.02, 'deck', bottom=False)
    W = Wall(A, [(2.28, -20.4), (2.28, -10.2)], S0, A1-.05); W.door(W.z(-12.8), W.z(-18.6)); W.fill(41, ('stow', 'hose', 'pipes', 'jbox', 'spares', 'duct', 'lamp'), .3, .85); W.ports(1.4, 1.9, .16); W.plates(1.9, laps=(9.0,)); W2 = Wall(A, [(2.28, -29.1), (2.28, -14.4)], A1, A2-.1); W2.fill(42, ('stow', 'hose', 'jbox', 'lamp', 'duct'), .5, .7); W2.ports(1.4, 2.0, .16); W2.plates(2.0); W3 = Wall(A, [(2.28, -26.0), (2.28, -17.7)], A2, A3-.1); W3.door(W3.z(-19.4)); W3.fill(43, ('hose', 'jbox', 'pipes'), .4, .7); W3.ports(1.35, 1.7, .16); W3.plates(1.9)
    t = [(1.0, -26.95), (3.1, -24.7), (3.1, -18.9), (2.2, -18.0), (2.2, -17.6)]; deck_plate(A, M(t), A3, .12); o = [(x*.985, z) for x, z in t[:4]]; o = [(-x, z) for x, z in reversed(o)]+o; screen(A, o, A3-.1, A3+1.12, every=1.0); lines_on(A, [(2.15, -17.65), (-2.15, -17.65)], A3, every=1.1); [knee(A, (s*2.28, z), (s*3.05, z), A3-.12, .8, .05) for s in (1, -1) for z in (-19.6, -21.4, -23.2, -24.6)]
    A.lathe([(1.62, 0), (1.62, .9), (1.95, 1.05), (1.95, 1.12), (0, 1.12)], 0, A3, -21.4, 'y', 36, 'grey'); lines_on(A, [(1.88*math.cos(a), -21.4+1.88*math.sin(a)) for a in [pi*.62+2*pi*.86*i/20 for i in range(21)]], A3+1.12, h=.85, every=1.0); dish_director(A, 0, A3+1.12, -21.4, pi, 1.4)
    zt, R = -28.3, 2.62; A.lathe([(1.5, 11.6), (1.9, 12.8), (R-.04, A2-.12)], 0, 0, zt, 'y', 44, 'grey'); c = [(R*math.cos(a), zt+R*math.sin(a)) for a in [2*pi*i/44 for i in range(44)]]; deck_plate(A, c, A2+.012, .12); g = [(R*.985*math.sin(a), zt+R*.985*math.cos(a)) for a in [lerp(.98, 2*pi-.98, i/34) for i in range(35)]]; screen(A, g[::-1], A2-.1, A2+1.14, every=.95); dish_director(A, 0, A2+.02, zt-.2, pi)
    [A.door(s*.9, S0+.15, -29.92, 'z-', .66, 1.55) for s in (0,)]; [A.beam((s*2.32, S0+.1, z), (s*2.32, A2-.1, z), .05, .14, 'grey') for s in (1, -1) for z in (-28.9, -27.4)]
    for sg in (1, -1):
        A.stairs((sg*1.7, S0, -2.4), (sg*1.7, 9.02, -4.6), .55); A.stairs((sg*1.75, 9.02, -8.0+.0), (sg*1.75, A1, -10.1), .5) if 0 else A.rungs(sg*1.8, 9.2, A1+.1, -9.98, 'z+', .42, .33, .11); A.rungs(sg*1.4, A1+.2, A2+.1, -14.28, 'z+', .42, .33, .11); A.rungs(sg*1.0, A2+.2, A3+.1, -17.58, 'z+', .42, .33, .11); lines_on(A, [(sg*2.25, -10.1), (sg*2.25, -14.2)], A1, every=1.3); lines_on(A, [(sg*2.25, -14.4), (sg*2.25, -17.5)], A2, every=1.2)
        A.box(2.4, .5, .6, 0, A2+.7, -15.2, .04, 'grey') if sg > 0 else None; lookout(A, sg*2.5, A3, -19.6, sg*pi/2); signal12(A, sg*2.3, A3, -25.0, sg*2.2, 1.1); LAMPS.append((sg*2.45, A3, -23.0, sg)); q = side([(2.25, -13.9), (3.3, -13.9), (3.3, -10.6), (2.25, -10.6)], sg); deck_plate(A, q, 8.4, .08, 'dark'); lines_on(A, side([(2.35, -13.82), (3.22, -13.82), (3.22, -10.68), (2.35, -10.68)], sg), 8.4, every=1.1); [knee(A, (sg*2.28, z), (sg*3.2, z), 8.32, .7, .05) for z in (-13.4, -11.1)]; um.lifeboat(A, sg*1.55, A1, -11.9, 0, 1) if 0 else None
        with A.at(T(sg*1.35, 0, -23.69) @ RY(sg*pi/2)): hoserack(A) if 0 else None


# ---- her masts ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def spar(p, a, b, w0, w1):
    """A plated leg of diamond section from a to b."""
    a, b = Vector(a), Vector(b); u = (b-a).normalized(); s = u.cross(Vector((0, 0, 1))).normalized() if abs(u.z) < .95 else Vector((1, 0, 0)); t = s.cross(u).normalized(); r = lambda c, w: [tuple(c+s*w*x+t*w*1.25*z) for x, z in ((1, 0), (.12, 1), (-.12, 1), (-1, 0), (-.12, -1), (.12, -1))]; n = 5; p.loft([r(a.lerp(b, i/n), lerp(w0, w1, i/n)) for i in range(n+1)], 'grey')
    for i in range(1, n): p.tube([tuple(Vector(v)) for v in r(a.lerp(b, i/n), lerp(w0, w1, i/n)*1.02)], .02, 4, 'grey', closed=True)


def masts(out):
    A = P('Foremast'); out.append(A); Zm = lambda y: 14.4-(y-14.1)*.277; spar(A, (0, S3-.1, Zm(S3)), (0, 36.0, Zm(36)), .62, .34); [spar(A, (s*2.85, S2-.05, 9.7), (s*.3, 27.4, Zm(27.4)-.1), .42, .3) for s in (1, -1)]; [A.box(1.1, .1, 1.2, s*2.85, S2+.02, 9.7, .02, 'grey') for s in ()]; [deck_plate(A, side([(2.2, 9.0), (3.5, 9.0), (3.5, 10.5), (2.2, 10.5)], s), S2+.004, .13) for s in (1, -1)]
    [A.rod((s*1.7, 20.6, 10.35), (0, 21.4, Zm(21.4)), .09, 8, 'grey') for s in (1, -1)]; A.rod((-1.72, 20.5, 10.3), (1.72, 20.5, 10.3), .09, 8, 'grey')
    v = 27.6; q = [(.9, 7.0), (1.9, 8.2), (1.9, 12.6), (1.2, 15.4)]; deck_plate(A, M(q), v, .12, 'dark'); lines_on(A, [(x*.97, z) for x, z in M(q)]+[(.87, 7.0)], v, every=1.2); [knee(A, (0, Zm(26)+e*.4), (0, Zm(26)+e*3.6), v-.12, 2.4, .08, True) for e in (1, -1)]; [A.rod((s*.3, 25.0, Zm(25)), (s*1.8, v-.1, 11.6), .07, 6, 'grey') for s in (1, -1)]; sps67(A, 0, v, 14.2, .5, 2.6); [A.box(.5, 1.0, .6, s*1.4, v+.55, 8.6, .04, 'grey') for s in (1, -1)]; slq = [(A.box(.7, .9, .9, s*2.1, v+.5, 10.8, .04, 'grey'), put(A, T(s*2.46, v+.5, 10.8) @ RY(s*pi/2), lambda p: (p.box(.7, .7, .03, 0, 0, 0, .02, 'dark'),))) for s in (1, -1)]
    for y, w, r in ((29.9, 5.6, .11), (32.6, 3.8, .08)):
        z = Zm(y)+.5; A.rod((-w, y, z), (w, y, z), r, 8, 'grey'); [A.rod((s*w*.62, y, z), (0, y-1.9, Zm(y-1.9)+.35), .05, 6, 'grey') for s in (1, -1)]; [A.lathe([(.05, -.25), (.05, .45), (.1, .5), (.1, .9), (0, .94)], s*w*k, y, z, 'y', 10, 'dark' if k == .78 else 'grey') for s in (1, -1) for k in (.55, .78, .98)]
    v = 35.0; q = [(1.0, 6.2), (1.5, 7.2), (1.5, 10.2), (.8, 11.4)]; deck_plate(A, M(q), v, .1, 'dark'); lines_on(A, [(x*.97, z) for x, z in M(q)]+[(.97, 6.2)], v, h=.95, every=1.1); knee(A, (0, Zm(34)+.3), (0, 11.2), v-.1, 1.8, .07, True); knee(A, (0, Zm(34)-.3), (0, 6.3), v-.1, 1.2, .07, True); bb.radar_sps6(A, 0, v, 9.4, 4.8, 1.5, .4); A.tube([(0, 35.9, 7.6), (0, 40.6, 7.2)], .09, 9, 'grey'); A.lathe([(.36, 0), (.4, .06), (.4, .7), (.3, .8), (0, .82)], 0, 38.4, 7.4, 'y', 20, 'grey'); A.rod((-1.1, 37.5, 7.45), (1.1, 37.5, 7.45), .04, 6, 'grey'); [A.lathe([(.04, 0), (.04, .3), (.09, .34), (.09, .7), (0, .74)], s*1.05, 37.5, 7.45, 'y', 10, 'grey') for s in (1, -1)]
    n = 60; [A.rod((-.2, y, Zm(y)-.72), (.2, y, Zm(y)-.72), .014, 4, 'rail') for y in [lerp(17.0, 34.6, i/n) for i in range(n+1)]]; [A.rod((s*.2, 17.0, Zm(17)-.72), (s*.2, 34.6, Zm(34.6)-.72), .02, 4, 'rail') for s in (1, -1)]; [A.rod((s*.2, y, Zm(y)-.72), (s*.1, y, Zm(y)-.2), .014, 3, 'rail') for s in (1, -1) for y in (18, 21, 24, 28.6, 31, 33.4)]


# ---- what stands about her decks -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def decks_(out):
    F = P('Deck_Gear'); out.append(F); SH.put(F, vents=((6.6, 33.0, .4, 1.0), (7.3, 23.0, .36, .9), (7.0, 4.0, .4, 1.0), (4.4, 3.6, .36, .9), (4.8, -27.8, .36, .9), (3.4, -51.0, .4, 1.0), (4.4, -63.4, .45, 1.05), (3.6, -72.6, .4, 1.0), (5.2, -49.0, .36, .9)), hatches=((5.6, 1.2, 1.0, 1.4), (4.6, -9.0, 1.0, 1.4), (4.6, -48.6, 1.0, 1.4), (3.8, -66.4, 1.0, 1.4)), mid=((-62.6, 1.0, 1.4), (-70.4, 1.0, 1.4), (-87.0, .8, 1.0)),
           hoses=((6.6, 37.6), (6.9, 6.6), (4.2, -30.4), (4.8, -61.0)), reels=((6.4, 8.6), (4.6, -68.4)), lockers=((6.5, 30.8, 1.3), (6.9, -5.2, 1.4), (5.6, -52.6, 1.3)), geese=((5.9, 36.0), (5.4, -65.4)))
    SH.rails(F, (45.4, -88.4)); SH.gear(F, (30.0, -2.0, -46.0, -72.0, -85.0), (34.0, -6.0, -42.0, -66.0, -82.6)); SH.barbette(F, -56.65, TT[5][1], 2.62); SH.staffs(F, None, -88.8, 5.4, 5.0, 1.1); SH.pit(F, 2.6, -84.4, 2.4, .3) if 0 else None
    B = P('Boats'); out.append(B)
    for sg in (1, -1):
        x, z = sg*6.95, -33.4; v = MD(6.9, z); chocks(B, x, v, z, 9.6, 2.7, 1.4, 0, .5); motor_boat(B, x, v+.5, z, 0, 9.6, 2.7, 1.35); [davit(B, sg, sg*5.2, v, z+e, 2.0, 3.6) for e in (-3.6, 3.6)]
        x, z = sg*3.2, -80.4; v = MD(3.2, z); B.whaleboat(x, v+1.0, z, yaw=0, cover=True, gripes=(-2.4, 2.4)); [(B.beam((x-.9, v, z+e), (x, v+1.0, z+e), .1, .12, 'grey'), B.beam((x+.9, v, z+e), (x, v+1.0, z+e), .1, .12, 'grey'), B.beam((x-.9, v+.05, z+e), (x+.9, v+.05, z+e), .1, .1, 'grey')) for e in (-2.2, 2.2)]
        um.lifeboat(B, sg*5.0, MD(5.0, -56.6), -56.6, 0, 2); um.lifeboat(B, sg*4.4, MD(4.4, -74.4), -74.4, 0, 2); um.lifeboat(B, sg*7.2, MD(7.2, 0), 0.0-1.8, 0, 1)
        B.box(1.5, .1, 9.0, sg*6.35, MD(6.35, -15.4)+.02, -15.4, .02, 'dark') if 0 else B.lathe([(1.3, -.05), (1.3, .08), (1.15, .12), (0, .12)], sg*6.35, MD(6.35, -15.4), -15.4, 'y', 36, 'grey')
    # the grating rafts of spare torpedoes were never hers; her brow lies along her rail instead
    for sg in (1, -1): x = sg*7.7; v = MD(7.7, -5); B.stairs((x, v+.12, -8.0), (x, v+.2, -3.2), .7); [B.beam((x-.45, v+.06, z), (x+.45, v+.06, z), .12, .1, 'grey') for z in (-7.4, -3.8)]


def rigging(out):
    w = P('Rigging'); out.append(w)
    for s in (1, -1):
        [wire(w, (s*5.6*k, 29.8, 10.5), (s*(3.4), S2+1.0, 14.6+k), .1) for k in (.55, .78, .98)]; wire(w, (s*3.6, 32.5, 9.7), (s*1.2, 19.4, -11.4), .7); wire(w, (s*1.0, 35.0, 11.2), (s*.7, 9.6, 48.4), .5) if 0 else None
    wire(w, (0, 35.0, 6.4), (0, A3+3.6, -21.2), .8)
