"""Steel Currents: Naval Battles. The battlecarrier Hyuga as she fought at Cape Engaño: the Ise's sister (ise.py), rebuilt in
1943 with a hangar and a flight deck over her quarter where her two after turrets had stood. Eight 36 cm in four twins, eight
twin 12.7 cm, twenty-nine triple and ten single 25 mm, six launchers of twenty-eight 12 cm rockets; a T-shaped lift, the rails
her aeroplanes were wheeled along to a catapult at either side; no casemates, her battery plated up.

What she shares with the Ise is read out of ise.py with her own places put in. The flight deck's length and breadth, the lift
and the catapults are off the published accounts of the conversion; the platforms along it, the hangar's side, the rails and the
launchers' galleries off photographs of the two sisters of 1943 to 1945 and pictures of detailed models of them; what is under
the deck where nobody took a picture is worked out. Metres: x to port, z ahead of her middle, y over her waterline."""
import os, types
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ise.py'); _s = open(_p).read()
def _r(a, b, n=1):
    global _s; assert _s.count(a) == n, (_s.count(a), a); _s = _s.replace(a, b)
_r('import ise_bridge as kb', 'import hyuga_bridge as kb'); _r(", (-53.4, 8.85), (-65.9, 6.05)]')", "]')"); _r("barbette(F, 5, MD(0, -65.9))", 'pass')
_r("C1 = [(8.9, 56.4), (10.4, 49.4), (11.5, 42.2), (12.15, 34.9), (12.5, 27.4), (12.65, 19.6), (12.6, 10.8), (11.7, 3.8)]", 'C1 = []'); _r('XW = [10.15, 11.65, 12.75, 13.4, 13.75, 13.9, 13.85, 12.95]', 'XW = []'); _r("'for i in range(7, -1, -1)'", "'for i in range(0)'"); _r("W1 += [(9.95, 63.4), (9.75, 66.4)]", "W1 += [(13.5, 4.0), (13.95, 14.0), (14.0, 26.0), (13.55, 36.0), (12.6, 45.0), (11.4, 53.0), (10.3, 60.4), (9.75, 66.4)]")
_r('HAG = [(5.1, 11.85, 31.5), (10.95, 8.34, 22.7)]', 'HAG = [(5.1, 11.85, 31.5), (10.95, 8.34, 22.7), (6.9, 8.15, 40.4), (9.7, 7.85, 1.6)]')
i = _s.index('A2 = [(kb.G1[0]'); j = _s.index('FIT = dict('); _s = _s[:i]+_s[j:]
_r('kb.tower, sponsons, funnel, after_house, after_control, mainmast, boats, catapult, quarterdeck, rigging)', 'kb.tower, sponsons, gun_floors, funnel, hangar, flight_deck, galleries, launchers, after_control, mainmast, aerials, catapults, boats, quarterdeck, rigging)')
_r("for s in (1, -1): x, z = 8.3, 33.4;", "for s in (): x, z = 8.3, 33.4;"); _r('FT1, FT2, TR = (4.1, 6.7), (4.75, -2.7), 1.62', 'FT1, FT2, TR = (4.5, 6.9), (5.0, -2.7), 1.84'); _r('AT = [(3.75, -38.9)]', 'AT = [(3.75, -38.9), (3.8, -44.5)]'); _r("raft_flat(A, s*12.8, U(12.8, -33)+.24, -32.8, 1.5, 2.7, .18); ", ''); _r("for z0 in (-29.0, -46.6):", "for z0 in (-22.0,):"); _r("(12.2, -46.6)):", "(9.0, -30.0)):")
_r("us.paravane(A, s*7.6, U(7.6, 41)+.5, 41.8, pi)", "us.paravane(A, s*3.2, U(3.2, 41)+.5, 41.6, pi)"); _r("hosereel(A, s*8.8, U(8.8, 40), 40.6,", "hosereel(A, s*10.6, U(10.6, 41.8), 41.9,"); _r("(9.6, .4, .4, 1.1), ", "(8.0, -2.4, .4, 1.1), "); _r("_shift('forecastle', way((35.4, 40.2),", "_r('(35.8, 6.6, .4, 1.05)', '(33.2, 6.9, .4, 1.05)'); _shift('forecastle', way((35.4, 40.2),")      # nothing stands under her foremost and after 12.7 cm
_r("big_glasses(A, s*3.6, TP, -43.0, s*1.7, .12); ", ''); _r("(s*9.4, U(9.4, -48), -48.0)", "(s*15.1, 11.95, -49.2)")                # her mast's after stays, made fast at the flight deck's edge, clear of the triples
_r("(s*.05, 12.1, -107.72), .8)", "(s*.05, 17.6, -111.0), .8)"); _r("lerp(43.6, 12.16, t)-4.6*t*(1-t), lerp(z-.2, -107.74, t)", "lerp(43.6, 17.72, t)-4.6*t*(1-t), lerp(z-.2, -111.08, t)")                # to the head of her own staff
_M = types.ModuleType('ise_for_hyuga'); _M.__file__ = _p; exec(compile(_s, _p, 'exec'), _M.__dict__)
globals().update({k: v for k, v in _M.__dict__.items() if not k.startswith('__')})
from ijn import ladder13
import ijn_fine as jf


def rack28s(b, g):
    """Her rocket mounting has a tall splinter plate at either side, the aimer's and his mate's, each with a slot to see by; no broader than leaves the next one room to train."""
    r = jf.rack28(b, g); o = [(.86, .56), (1.42, .56), (1.54, .4), (1.54, -.16)]; b.wall(o, .52, 1.86, .025); b.tube([(x, 1.86, z) for x, z in o], .024, 6, 'grey'); [b.beam((x, .54, z), (x, 1.84, z), .04, .03, 'grey') for x, z in ((.9, .52), (1.38, .52), (1.5, -.12))]
    b.prism([(.86, -.3), (1.54, -.3), (1.54, .4), (1.42, .56), (.86, .56)], .49, .53, 'dark'); [b.beam((.7, .78, z), (1.48, .52, z), .06, .08, 'grey') for z in (-.24, .34)]
    b.push(T(1.16, 1.6, .56)); b.box(.36, .32, .05, 0, 0, .02, .012, 'grey'); b.cube(.24, .18, .02, 0, 0, .05, 'glass'); b.add([(-.2, .19, .02), (.2, .19, .02), (.2, .13, .22), (-.2, .13, .22)], [(0, 3, 2, 1), (0, 1, 2, 3)], 'grey'); b.pop(); return r


KINDS = _M.KINDS = {**KINDS, 'rk12': (rack28s, 28)}

FD = 11.95                                                                             # her flight deck
FO = [(0, -109.6), (3.2, -109.6), (3.9, -107.4), (6.6, -104.4), (7.2, -100.4), (9.4, -90.4), (12.0, -79.6), (14.0, -68.0), (15.3, -57.0), (15.9, -48.0), (16.0, -41.3), (0, -41.3)]
def E(z):
    """The edge of her flight deck."""
    q = [p for p in FO[1:-1]]; return next((lerp(a[0], b[0], (z-a[1])/(b[1]-a[1])) for a, b in zip(q, q[1:]) if a[1] <= z <= b[1]), 0)
WX = lambda z: ME(z)-.4                                                                   # the side of her hangar
GY = 9.35                                                                              # the galleries along it
G4 = [(17.3, -50.4), (16.7, -57.8), (15.0, -72.7), (13.4, -79.7)]                            # the triples on them
RKT = [(9.59, -93.66), (9.255, -97.1), (8.91, -100.45)]; RY_ = 8.05                          # her rocket launchers
CP2 = (13.2, 9.43, -32.0)                                                                # the heads of her catapults' columns
SG = [(9.3, -50.4), (5.4, -60.8), (8.3, -69.6), (5.5, -81.6), (7.0, -92.9)]                   # the single 25 mm on her flight deck
A3 = [(kb.G1[0], kb.GP, kb.G1[1], .9), (kb.G2[0], kb.LG, kb.G2[1], 2.2), (kb.G3[0], kb.YD, kb.G3[1], 1.2), (kb.G4_[0], kb.SD, kb.G4_[1], 2.0), (FT1[0], P1, FT1[1], 1.3), (FT2[0], P1, FT2[1], 1.75), (AT[0][0], TP, AT[0][1], 1.0), (AT[1][0], TP, AT[1][1], 2.1), (9.5, None, 35.2, 1.2)]+[(x, GY, z, 1.57) for x, z in G4]+[(4.2, FD, -104.3, 2.75)]
SEATS.append(('aa25t', 'Triple25_B', 0, kb.CP_+.04, kb.G0[1], 0))
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, v, z, a) in enumerate(A3): SEATS.append(('aa25t', f'Triple25_{s}{i+1}', sg*x, (U(x, z) if v is None else v)+.04, z, sg*a))
    for i, (x, z) in enumerate(SG): SEATS.append(('aa25s', f'Single25_{s}{i+1}', sg*x, FD+.06, z, sg*2.4))
    for i, (x, z) in enumerate(RKT): SEATS.append(('rk12', f'Rocket_{s}{i+1}', sg*x, RY_+.03, z, sg*pi/2))
SHEET = {'main': ['t36'], 'aa': [
    ('h127t', '12.7 cm Type 89', 127, 4.0, 6200, 'ha', (-.14, 1.57), ['Her eight twin 12.7 cm Type 89, four a side: abreast her conning tower, within the belt of plate', 'at the foot of her pagoda, on sponsons abaft it, and abreast her funnel.'], 'dp'),
    ('aa25t', '25 mm Type 96 triple', 25, .16, 3000, 'aa', (-.175, 1.396), ['Her twenty-nine triple 25 mm Type 96: about her pagoda, her funnel and her after control, along', 'the galleries either side of her flight deck, and two at its after end.']),
    ('aa25s', '25 mm Type 96 single', 25, .16, 3000, 'aa25s', (-.175, 1.396), ['And her ten single 25 mm, on her flight deck.'])]}
VIEWS = {**VIEWS, 'deck': ((40, 44, -128), (0, 9, -78), 44), 'gallery': ((46, 6, -92), (10, 8, -68), 46), 'rockets': ((26, 5, -124), (4, 8, -96), 42), 'cat': ((40, 26, -12), (6, 10, -40), 48), 'afterd': ((-30, 30, -70), (0, 16, -42), 44), 'decktop': ((0, 92, -76), (0, 10, -75.9), 52), 'runway': ((52, 30, -66), (0, 11, -76), 60), 'lift': ((8.5, 15.0, -93), (1.2, 11.9, -84), 40), 'spur': ((21, 15.5, -90), (10.5, 12, -80), 44), 'casing': ((-7, 15.5, -58), (0, 12, -50), 46), 'road': ((9, 17.5, -101), (0, 11.5, -84), 50), 'hside': ((90, 12, -72), (0, 8, -72), 40)}


def after_director(A, s): pass
_M.after_director = after_director


def gun_floors(out):
    """Low drums under the foremost and the after pairs of her 12.7 cm, stands for the triples on her forecastle deck."""
    A = P('Gun_Floors'); A.crease = 34; out.append(A)
    for s in (1, -1):
        for x, v, z in HAG[2:]: b = U(x, z)-.1; A.lathe([(2.15, b), (2.15, v-.12), (2.25, v-.06), (2.25, v), (0, v)], s*x, 0, z, 'y', 48, 'grey'); A.lathe([(1.75, 0), (1.75, .04), (1.6, .05)], s*x, v, z, 'y', 44, 'grey'); screen(A, ring_of(s*x, z, 2.7, *((-.2, pi-.2) if s > 0 else (pi+.2, 2*pi+.2)), 22), b, b+1.25, .85, plates=True); A.locker(s*(x-2.9), b+.1, z-2.4 if z > 20 else z+2.8, 1.2, .85, .5, s*pi/2, 'grey')
        x, z = 9.5, 35.2; v = U(x, z); A.lathe([(1.1, 0), (1.1, .06), (1.0, .07), (0, .07)], s*x, v-.03, z, 'y', 34, 'grey'); shield(A, ring_of(s*x, z, 1.95, *((-.7, pi+.4) if s > 0 else (pi-.4, 2*pi+.7)), 22), v-.05, v+1.0, every=.9)


# ---- her hangar --------------------------------------------------------------------------------------------------------------------------------
HA0, HA1 = -89.6, -41.6
def hangar(out):
    """Plated from her upper deck to her flight deck right round, a store standing out of either side near its after end, scuttles, doors, straps, vents and pipes along it; abaft it the deck is carried on webs and lattice posts over her open stern."""
    A = P('Hangar'); A.crease = 32; out.append(A); zz = run_(HA0, HA1, 3.0); zz = [HA0]+[z for z in zz if HA0+.5 < z < HA1-.5]+[HA1]; o = [(WX(z), z) for z in zz]; f = mirror(o); top = FD-.3; A.prism(f, lambda x, z: MD(x, z)-.06, top, 'grey', top=False, bottom=False)
    for s in (1, -1):
        e = S_(o, s); A.tube([(x*1.002, MD(x, z)+.06, z) for x, z in e], .05, 5, 'grey'); [A.tube([(x*1.001, y, z) for x, z in e], .022, 5, 'grey') for y in (7.5, 11.0)]; L_ = Line(e); g = lambda t: t if s > 0 else L_.L-t
        for k, t in enumerate(run_(.8, L_.L-.6, 1.5)):
            A.push(L_.frame(g(t), 0, 0)); strap(A, .12, top-5.4, 0, (top+5.2)/2, 0, .02); A.pop()
        for k, t in enumerate(run_(1.55, L_.L-1.4, 3.0)): A.push(L_.frame(g(t), 6.75, .02)); A.port(0, 0, 0, 'z+', .16); A.pop(); A.push(L_.frame(g(t+.0), 10.3, .02)); (louvre(A, .9, .7) if k % 3 == 1 else A.port(0, 0, 0, 'z+', .15)); A.pop()
        for t in (6.0, 21.0, 37.5): A.push(L_.frame(g(t), 5.35, .01)); A.door(0, 0, 0, 'z+', .8, 1.7); A.pop()
        for t in (13.4, 30.4): steam(A, [tuple(L_.frame(g(t), y, .14) @ Vector((0, 0, 0))) for y in (5.2, top-.1)], .09, .1, 1.4)
        A.tube([tuple(L_.frame(g(t), 8.25, .12) @ Vector((0, 0, 0))) for t in run_(2.0, L_.L-2.0, 2.0)], .05, 6, 'grey')
        # the store hung out of her side
        q = [(WX(-88.9)-.3, -88.9), (E(-88.9)-.5, -88.9), (E(-81.6)-.7, -81.6), (WX(-81.6)-.3, -81.6)]; b = S_(q, s); A.prism(b, 7.9, top, 'grey'); [A.tube([(x, y, z) for x, z in b], .03, 5, 'grey') for y in (7.95, 9.9)]; w = Line(S_(q[1:3], s))
        for t in run_(.8, w.L-.5, 1.5): A.push(w.frame(t, 0, 0)); strap(A, .12, top-8.0, 0, (top+7.9)/2, 0, .02); A.pop()
        for t in (1.6, 4.6): A.push(w.frame(t, 10.6, .02)); louvre(A, 1.0, .8); A.pop()
        for z in (-88.3, -85.4, -82.3): A.tube([(s*(E(z)-.9), 7.95, z), (s*(ME(z)-.05), 5.6, z)], .1, 9, 'grey'); A.tube([(s*(E(z)-1.0), 7.95, z), (s*(WX(z)-.05), 7.0, z)], .06, 7, 'grey')
    t_ = [(x*1.1, -42.4+(z+42.4)*1.1) for x, z in mirror([TK[0]]+rnd(TK, 2)[1:-1]+[TK[-1]])]; A.prism(t_, lambda x, z: MD(x, z)-.06, HB+.02, 'grey', top=False, bottom=False); A.tube([(x*1.003, MD(x, z)+.06, z) for x, z in t_], .05, 5, 'grey', closed=True)      # the foot of the trunk her after control stands on
    for s in (1, -1): A.push(T(s*2.2, 0, -38.49)); A.door(0, 5.3, .02, 'z+', .72, 1.62); A.pop(); A.push(T(s*.9, 0, -38.49)); A.port(0, 7.2, .02, 'z+', .16); A.pop()
    A.push(T(0, 0, HA0) @ RY(pi)); [A.port(x, 7.0, .02, 'z+', .16) for x in (-4.6, -2.8, 2.8, 4.6)]; A.door(0, MD(0, HA0)+.1, 0, 'z+', 1.0, 1.9); [louvre(A, .9, .7, x=x, y=9.6, z=.02) if False else None for x in ()]; A.pop()
    A.push(T(0, 0, HA1)); [A.door(x, MD(8, HA1)+.12, 0, 'z+', .8, 1.7) for x in (-8.0, 8.0)]; [A.port(x, y, .02, 'z+', .16) for x in (-12.4, -10.2, -5.8, 5.8, 10.2, 12.4) for y in (6.8, 9.6)]; [strap(A, .12, 6.4, x, 8.4, 0, .02) for x in run_(-14.0, 14.0, 1.75)]; A.pop()
    # her open stern: solid webs either side, a pair of lattice posts right aft, cross girders over them
    for s in (1, -1):
        for z, x in ((-94.4, 4.9), (-99.2, 4.0)):
            b = MD(x, z); u = FD-.9; A.side([(z-.9, b), (z+.9, b), (z+.55, u), (z-.55, u)], .1, s*x, [[(z+.32*math.cos(a), b+1.4*k+.32*math.sin(a)) for a in [2*pi*i/14 for i in range(14)]] for k in (1, 2, 3)], mat='grey'); A.beam((s*x, b+.04, z-1.0), (s*x, b+.04, z+1.0), .5, .08, 'grey'); A.rod((s*x, b+.4, z), (s*(E(z)-.4), u, z), .1, 9, 'grey')
        x, z = 2.2, -105.2; b = MD(x, z); _m.lattice(A, s*x-.42, s*x+.42, z-.42, z+.42, b, FD-.75, r=.05, n=5)


# ---- her flight deck ------------------------------------------------------------------------------------------------------------------------------------
# half her lift: a narrow stem aft, a broad head forward, its corners cut
LFT = [(2.9, -88.7), (3.35, -88.2), (3.35, -74.5), (6.2, -72.6), (6.2, -68.9), (4.3, -66.4)]
LAID = [(2.6, -97.6), (E(-86.0)-1.25, -86.0)]+[(E(z)-1.25, z) for z in (-79.6, -68.0, -57.0, -48.0, -42.1)]      # half of what is laid with linoleum; bare steel all round it
TA, TB = (0, -95.0), (0, -55.0)                                                        # the turntables on her middle road, and those down either side
TS = [(7.0, -85.4), (9.4, -74.6), (10.9, -64.6), (12.0, -55.0), (12.7, -46.4)]; TR_ = 1.62


def flat(A, outer, holes, y, mat):
    """A sheet with holes cut in it, no plate of it lying over another."""
    from mathutils.geometry import tessellate_polygon as tess
    L_ = [[Vector((x, z, 0)) for x, z in q] for q in [outer]+holes]; V = [(v.x, y, v.y) for q in L_ for v in q]; F = []
    for a, b, c in tess(L_):
        (x0, _, z0), (x1, _, z1), (x2, _, z2) = V[a], V[b], V[c]; n = (z1-z0)*(x2-x0)-(x1-x0)*(z2-z0)
        if abs(n) > 1e-7: F.append((a, b, c) if n > 0 else (a, c, b))
    A.add(V, F, mat)


def circle(x, z, r, n=40): return [(x+r*math.cos(2*pi*(i+.5)/n), z+r*math.sin(2*pi*(i+.5)/n)) for i in range(n)]


def road(A, a, b, ra=0.0, rb=0.0, w=1.0):
    """A pair of the rails her aeroplanes ran on, on their trolleys: a flat bar in the deck with a lip either side of its slot, in lengths, from the rim of one turntable to the rim of the next."""
    a, b = Vector((a[0], FD, a[1])), Vector((b[0], FD, b[1])); d = (b-a).normalized(); a, b = a+d*ra, b-d*rb; n = Vector((d.z, 0, -d.x)); L_ = (b-a).length; k = max(1, round(L_/3.4))
    for q in (-w/2, w/2):
        for i in range(k):
            u, v = a+d*(L_*i/k+(.03 if i else 0)), a+d*(L_*(i+1)/k-(.03 if i < k-1 else 0)); A.beam(tuple(u+n*q+Vector((0, .008, 0))), tuple(v+n*q+Vector((0, .008, 0))), .24, .022, 'grey')
            for e in (-.075, .075): A.beam(tuple(u+n*(q+e)+Vector((0, .03, 0))), tuple(v+n*(q+e)+Vector((0, .03, 0))), .04, .03, 'grey')
            A.beam(tuple(u+n*q+Vector((0, .0225, 0))), tuple(v+n*q+Vector((0, .0225, 0))), .07, .008, 'dark')
    for t in run_(1.1, L_-1.1, 2.2) if L_ > 3 else (): c = a+d*t; A.beam(tuple(c-n*(w/2-.13)+Vector((0, .006, 0))), tuple(c+n*(w/2-.13)+Vector((0, .006, 0))), .09, .014, 'grey')


def turntable(A, x, z, a):
    """Let into the deck: its rim, the gap round it, its own two lengths of rail, chequered plate, the sockets it was walked round by."""
    A.lathe([(TR_+.12, 0), (TR_+.12, .018), (TR_+.03, .024), (TR_+.03, .004), (TR_-.03, .004), (TR_-.03, .02), (TR_-.13, .02), (TR_-.13, 0)], x, FD, z, 'y', 40, 'grey'); A.ring(TR_, .022, x, FD+.004, z, 'y', 40, 4, 'dark')
    A.push(T(x, FD, z) @ RY(a)); c = math.sqrt((TR_-.15)**2-.5**2)
    for q in (-.5, .5): A.beam((q, .012, -c), (q, .012, c), .24, .024, 'grey'); [A.beam((q+e, .034, -c), (q+e, .034, c), .04, .03, 'grey') for e in (-.075, .075)]; A.beam((q, .0265, -c), (q, .0265, c), .07, .008, 'dark')
    A.beam((0, .01, -TR_+.2), (0, .01, TR_-.2), .05, .02, 'grey'); [A.lathe([(.1, 0), (.1, .016), (.05, .02), (.05, .004), (0, .004)], q, 0, w, 'y', 10, 'dark') for q in (-1.05, 1.05) for w in (-.55, .55)]; A.lathe([(.16, 0), (.16, .03), (.1, .045), (0, .045)], 0, .01, 0, 'y', 14, 'grey'); A.pop()


def trolley(A, x, z, a):
    """One of the trucks an aeroplane stood on from the hangar to the catapult: a girder frame on four flanged wheels, a raked saddle at either end for her floats or her belly, stays between, a drawbar."""
    A.push(T(x, FD+.05, z) @ RY(a))
    for s in (1, -1):
        A.beam((s*.5, .3, -1.35), (s*.5, .3, 1.35), .1, .16, 'grey'); [A.beam((s*.5, .3+e, -1.35), (s*.5, .3+e, 1.35), .17, .025, 'grey') for e in (-.08, .08)]
        for w in (-1.0, 1.0): A.lathe([(0, -.05), (.17, -.05), (.17, .03), (.215, .03), (.215, .06), (0, .06)], s*.5, .19, w, 'x' if s < 0 else '-x', 16, 'dark'); A.box(.09, .2, .26, s*.62, .24, w, .02, 'grey')
        for w, y in ((-.95, .92), (.75, 1.12)):
            A.rod((s*.5, .38, w), (s*.86, y, w-.12), .045, 8, 'grey'); A.rod((s*.5, .38, w+.42), (s*.86, y, w-.12), .03, 7, 'grey'); A.rod((-s*.5, .38, w), (s*.86, y-.04, w-.12), .022, 6, 'grey'); A.box(.42, .07, .3, s*.92, y+.04, w-.12, .02, 'grey', RZ(s*.22)); A.box(.34, .05, .24, s*.92, y+.1, w-.12, .02, 'canvas', RZ(s*.22))
    for w in (-1.3, -.4, .4, 1.3): A.beam((-.5, .3, w), (.5, .3, w), .09, .13, 'grey')
    A.rod((-.5, .3, -.4), (.5, .3, .4), .025, 6, 'grey'); A.rod((.5, .3, -.4), (-.5, .3, .4), .025, 6, 'grey')
    for w, y in ((-1.07, .95), (.63, 1.15)): A.rod((-.86, y, w), (.86, y, w), .035, 8, 'grey')
    A.rod((-.3, .3, 1.35), (0, .16, 2.15), .028, 7, 'grey'); A.rod((.3, .3, 1.35), (0, .16, 2.15), .028, 7, 'grey'); A.ring(.07, .02, 0, .16, 2.21, 'y', 12, 6, 'grey'); A.lathe([(.11, 0), (.11, .3), (.13, .32), (0, .34)], .24, .38, -.1, 'y', 14, 'grey'); A.pop()


def lifebuoy(A, x, y, z, a):
    """On its cleat at the rail, in its four quarters."""
    A.push(T(x, y, z) @ RY(a)); r = [(.3+.062*math.cos(2*pi*k/8), .062*math.sin(2*pi*k/8)) for k in range(9)]
    for k in range(8): A.lathe(r, 0, 0, .08, 'z', 4, 'red' if k % 2 else 'white', a0=2*pi*k/8, a1=2*pi*(k+1)/8)
    A.beam((-.2, -.3, .02), (.2, -.3, .02), .05, .06, 'grey'); A.pop()


def flight_deck(out):
    D_ = P('Flight_Deck'); D_.crease = 30; out.append(D_); f = mirror(FO); D_.prism(f, FD-.28, FD, 'grey', top=False); D_.tube([(x, FD-.05, z) for x, z in f], .06, 6, 'grey', closed=True); D_.tube([(x*.995, FD-.27, z) for x, z in f], .05, 5, 'grey', closed=True)
    laid, lift = mirror(LAID), mirror(LFT); tt = [(*TA, 0), (*TB, 0)]
    for s in (1, -1):
        for i, (x, z) in enumerate(TS): tt.append((s*x, z, s*(pi/2+.42)))                      # each stands lined up with the spur to her side
    flat(D_, f, [laid], FD, 'grey'); flat(D_, laid, [lift]+[circle(x, z, TR_+.06) for x, z, _ in tt], FD, 'tan')
    for x, z, _ in tt: flat(D_, circle(x, z, TR_+.06), [], FD, 'grey')
    q = [(x-math.copysign(.05, x), z) for x, z in lift]; q = [(x-(math.copysign(.03, x) if abs(x) > 4 and z > -72 else 0), z+(.05 if z < -88 else .03 if z < -72 and abs(x) > 3.4 else 0 if z < -70 else -.05)) for x, z in q]                 # an even gap all round her
    flat(D_, lift, [q], FD-.03, 'dark'); flat(D_, q, [], FD, 'grey')
    A = P('Deck_Fittings'); A.crease = 34; out.append(A)
    for z in run_(-106.5, -42.6, 2.6):                                                      # the beams that show beneath her edge
        w = E(z)-.1; x0 = WX(z) if z > HA0 else 0
        if z > HA0: [A.prism([(s*x0, z-.05), (s*(E(z)-.15), z-.05), (s*(E(z)-.15), z+.05), (s*x0, z+.05)][::s], FD-.62, FD-.27, 'grey') for s in (1, -1)]; [A.rod((s*(E(z)-.4), FD-.6, z), (s*(x0-.02), FD-.6-min(1.6, (E(z)-x0)*.7), z), .06, 7, 'grey') for s in (1, -1) if not -89.5 < z < -81]
        else: A.box(2*w-.3, .55, .12, 0, FD-.55, z, .01, 'grey'); A.box(2*w-.3, .05, .34, 0, FD-.82, z, .01, 'grey')
    for x in (-5.4, -2.2, 0, 2.2, 5.4): A.beam((x, FD-.5, HA0), (x*.55 if abs(x) > 3 else x, FD-.5, -107.0), .1, .44, 'grey')
    # the batten that holds the linoleum's edge, its strips, and the butts of the bare plates round it
    LX = lambda z: next((lerp(a[0], b[0], (z-a[1])/(b[1]-a[1])) for a, b in zip(LAID, LAID[1:]) if a[1] <= z <= b[1]), 0)
    for a, b in zip(laid, laid[1:]+laid[:1]): A.beam((a[0], FD+.004, a[1]), (b[0], FD+.004, b[1]), .12, .016, 'grey')
    clear = lambda x, z: all(math.hypot(x-a, z-b) > TR_+.2 for a, b, _ in tt) and not (-89.0 < z < -74.0 and abs(x) < 3.5 or -74.6 < z < -66.0 and abs(x) < 6.4)
    for z in run_(-95.4, -44.6, 2.54):
        xs = run_(-LX(z)+.1, LX(z)-.1, .3); st = None
        for x in xs+[None]:
            if x is not None and clear(x, z): st = x if st is None else st; en = x
            elif st is not None:
                if en-st > .5: A.cube(en-st, .008, .035, (st+en)/2, FD+.003, z, 'tan')
                st = None
    for z in run_(-107.2, -42.6, 1.9):
        for s in (1, -1): a, b = (max(LX(z), 0)+.1, E(z)-.08); a = 0 if z < LAID[0][1] else a; A.cube(b-a, .008, .05, s*(a+b)/2, FD+.003, z, 'grey')
    for s in (1, -1): A.beam((s*1.9, FD+.003, -98.2), (s*1.9, FD+.003, -108.6), .05, .008, 'grey'); A.beam((s*4.4, FD+.003, -98.6), (s*4.0, FD+.003, -106.6), .05, .008, 'grey'); A.tube([(s*(E(z)-.55), FD+.004, z) for z in run_(-96.0, -42.4, 5.0)], .012, 4, 'grey')
    # the lift: the lip of its well, the joints of its plates, the latches round it
    A.tube([(x+math.copysign(.05, x), FD+.004, z+(-.05 if z < -88 else .05 if z > -67 else 0)) for x, z in lift], .035, 6, 'grey', closed=True); LW = lambda z: 3.2 if z < -74.4 else 3.2+(z+74.4)/1.8*2.85 if z < -72.6 else 6.05 if z < -68.9 else 6.05-(z+68.9)/2.5*1.9
    for z in run_(-86.6, -67.6, 2.1): A.cube(2*LW(z), .008, .045, 0, FD+.003, z, 'grey')
    for x in (-1.6, 1.6): A.cube(.045, .006, 21.6, x, FD+.0025, -77.5, 'grey')
    [A.box(.36, .07, .3, s*x, FD+.03, z, .02, 'grey') for s in (1, -1) for x, z in ((3.72, -86.8), (3.72, -80.6), (3.72, -75.6), (6.55, -71.6), (6.55, -69.8))]
    # the roads: one up her middle over the lift, one down either side from turntable to turntable, cross roads between them, one from the
    # foremost turntable of her middle road to either catapult, and from each turntable at her side a spur out to her edge
    [turntable(A, *t) for t in tt]; road(A, (0, -106.4), TA, 0, TR_+.13); road(A, TA, (0, -88.75), TR_+.13); road(A, (0, -88.6), (0, -66.55)); road(A, (0, -66.35), TB, 0, TR_+.13)
    for s in (1, -1):
        q = [(s*x, z) for x, z in TS]; road(A, TA, q[0], TR_+.13, TR_+.13); [road(A, a, b, TR_+.13, TR_+.13) for a, b in zip(q, q[1:])]; road(A, q[-1], (s*13.1, -41.4), TR_+.13); road(A, TB, q[3], TR_+.13, TR_+.13); road(A, TB, (s*11.0, -41.4), TR_+.13)
        for x, z in TS:
            d = (E(z-1.2)-.35-x); road(A, (s*x, z), (s*(x+d), z-d*math.tan(.42)), TR_+.13); [A.box(.2, .16, .34, s*(x+d+.05)+q_*math.sin(.42)*s, FD+.09, z-d*math.tan(.42)+q_*math.cos(.42), .03, 'grey', RY(s*.42)) for q_ in (-.5, .5)]
    for x, z, a in ((0, -92.0, 0), (0, -79.4, 0), (0, -61.2, 0), (0, -55.0, 0)): trolley(A, x, z, a)
    for z in run_(-102.0, -45.0, 3.8):                                                      # lashing eyes, scuppers and lamps along her edge
        for s in (1, -1):
            for x in run_(1.9, E(z)-1.0, 3.1):
                if z < -97 or clear(x, z): A.lathe([(.14, 0), (.14, .012), (.05, .02), (0, .0)], s*x, FD+.002, z, 'y', 10, 'dark')
            A.box(.12, .1, .22, s*(E(z)+.06), FD-.12, z, .02, 'grey')
    for s in (1, -1):
        r = [(x-.12, z) for x, z in FO[1:-1] if z > -103] ; r = [(E(-101.2)-.12, -101.2)]+[p for p in r if p[1] > -101]; lines_on(A, S_(r, s), FD, h=.95, every=1.75); lines_on(A, S_([(3.05, -109.5), (3.75, -107.4), (6.3, -104.6)], s), FD, h=.95, every=1.3)
        for z in (-50.6, -60.4, -69.4, -80.6): x = E(z)-.62; A.locker(s*x, FD, z, 1.0, .55, .5, s*pi/2, 'grey') if s < 0 or z > -66 else None                    # along the bare plate at her side: lockers, hoses, lifebuoys at the rail
        for z in (-52.4, -62.4, -72.2, -83.0): hosereel(A, s*(E(z)-.55), FD, z, s*pi/2, .3, .45) if s < 0 or z > -66 else None
        for z in (-48.4, -58.0, -78.0, -98.4): lifebuoy(A, s*(E(z)-.2), FD+.56, z, -s*pi/2)
        for x, z in SG: A.lathe([(.8, 0), (.8, .05), (.7, .06), (0, .06)], s*x, FD, z, 'y', 28, 'grey')
        for x, z in SG: ready_box(A, s*(x-1.05 if z < -90 else x+.2), FD, z-1.5 if z > -90 else z-1.1, .55, .95, .45, 0)                                          # the boxes her single guns were fed from, one by each
        A.lathe([(1.1, 0), (1.1, .05), (1.0, .06), (0, .06)], s*4.2, FD-.02, -104.3, 'y', 32, 'grey'); [ready_box(A, s*x, FD, z, .9, .7, .5, 0) for x, z in ((2.55, -101.7), (3.75, -101.7))]
        A.box(.95, .16, .95, s*1.35, FD+.08, -99.8, .03, 'grey'); A.box(.8, .06, .8, s*1.35, FD+.19, -99.8, .02, 'grey'); [A.cube(.1, .05, .1, s*1.35+e, FD+.2, -99.36, 'dark') for e in (-.25, .25)]; mushroom(A, s*5.9, FD, -99.6, .26, .7)
        A.prism([(s*11.6, -41.35), (s*14.8, -41.35), (s*14.4, -39.4), (s*12.0, -39.4)][::-s], FD-.32, FD-.02, 'grey'); [A.rod((s*x, FD-.3, -39.6), (s*x, MD(x, -41.6)+3.2, -41.7), .07, 8, 'grey') for x in (12.2, 14.2)]; A.stairs((s*7.6, MD(7.6, -38.6), -37.6), (s*7.6, FD, -41.5), .8) if s < 0 else None; A.stairs((s*9.6, MD(9.6, -37), -36.4), (s*9.6, FD, -41.5), .8) if s > 0 else None
    # abaft the foot of her after control: the low casing over the lift's engine, its louvres, the bent pipe of the davit beside it
    A.box(1.25, .56, 2.7, 0, FD+.28, -50.5, .06, 'grey'); A.box(1.33, .06, 2.78, 0, FD+.58, -50.5, .02, 'grey'); [A.box(.9, .05, .7, 0, FD+.63, z, .02, 'grey') for z in (-51.3, -49.7)]
    for s in (1, -1): A.push(T(s*.625, FD+.29, -50.5) @ RY(s*pi/2)); [(A.push(T(x, 0, 0)), louvre(A, .6, .3), A.pop()) for x in (-.8, .8)]; A.pop()
    A.lathe([(.16, 0), (.16, .06), (.09, .1), (.09, .5), (0, .5)], 1.05, FD, -49.2, 'y', 14, 'grey'); A.tube([(1.05, FD+.05, -49.2), (1.05, FD+1.7, -49.2), (1.05, FD+1.98, -49.32), (1.05, FD+2.1, -49.6), (1.05, FD+2.1, -51.4)], .06, 9, 'grey'); fn.hook(A, 1.05, FD+1.86, -51.3)
    # the crane that lifted floatplanes back aboard, laid down along her port side
    a, b = Vector((8.6, FD+.62, -90.5)), Vector((13.15, FD+.62, -66.9)); n = 16; A.lathe([(.7, 0), (.7, .08), (.5, .2), (.42, .5), (.42, 1.16), (0, 1.18)], a.x, FD, a.z-.2, 'y', 26, 'grey'); d = (b-a).normalized(); v = Vector((d.z, 0, -d.x)); R_ = [[a.lerp(b, i/n)+(v*e+Vector((0, g, 0)))*(.13+.22*math.sin(pi*max(.05, i/n))) for e, g in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for i in range(n+1)]; [A.tube([tuple(q[k]) for q in R_], .05, 7, 'grey') for k in range(4)]
    for i in range(n):
        for k in range(4): A.rod(tuple(R_[i][k]), tuple(R_[i+1][(k+1) % 4]), .024, 4, 'grey'); A.rod(tuple(R_[i][k]), tuple(R_[i][(k+1) % 4]), .024, 4, 'grey')
    fn.hook(A, b.x, FD+.42, b.z); [A.box(.5, .26, .8, *(a.lerp(b, t)-Vector((0, .49-.1*math.sin(pi*t), 0))), .03, 'grey') for t in (.28, .62, .92)]


# ---- the galleries along her hangar, the guns' tubs on them ------------------------------------------------------------------------------------------------------
def galleries(out):
    A = P('Galleries'); A.crease = 32; out.append(A)
    for s in (1, -1):
        for a, b in ((-81.0, -47.0),):                                                     # the walk itself, on knees from her side
            z_ = run_(a, b, 2.2); q = [(WX(z)-.02, z) for z in z_]+[(WX(z)+1.25, z) for z in z_[::-1]]; f = S_(q, s) if s > 0 else [(-x, z) for x, z in q]; f = f if s < 0 else f[::1]; f = f[::-1] if s > 0 else f; A.prism(f, GY-.09, GY-.002, 'grey', top=False); A.prism(f, GY-.002, GY, 'deck', bottom=False); e = [(WX(z)+1.2, z) for z in z_]; lines_on(A, S_([p for p in e if not any(abs(p[1]-z) < 2.3 for _, z in G4)], s), GY, every=1.4) if False else None
            A.tube([(s*x, GY-.05, z) for x, z in e], .05, 5, 'grey'); [knee(A, (s*(WX(z)-.02), z), (s*(WX(z)+1.2), z), GY-.08, .8, .05, True, .12) for z in z_[::1]]
            for u, w in zip([a]+[z+2.1 for _, z in reversed(G4)], [z-2.1 for _, z in reversed(G4)]+[b]):
                if w-u > .9: lines_on(A, S_([(WX(u)+1.17, u), (WX((u+w)/2)+1.17, (u+w)/2), (WX(w)+1.17, w)], s), GY, every=1.2)
        for x, z in G4:                                                                   # a tub: its floor drawn out to a flat nose, its screen, the two struts and the web it stands on
            x0 = WX(z)-.05; q = [(x0, z-2.7), (x-1.0, z-2.15), (x+1.15, z-1.2), (x+1.15, z+1.2), (x-1.0, z+2.15), (x0, z+2.7)]; f = S_(q, s); A.prism(f, GY-.12, GY-.001, 'grey', top=False); A.prism(f, GY-.001, GY+.001, 'deck', bottom=False); w = S_(q[1:5], s); w = [((WX(z-2.5)+1.25)*s, z-2.45)]+(w if s > 0 else w[::-1])+[((WX(z+2.5)+1.25)*s, z+2.45)]; screen(A, w if s > 0 else w[::-1], GY-.1, GY+1.02, .85, plates=True); A.lathe([(1.1, 0), (1.1, .05), (1.0, .06), (0, .06)], s*x if False else s*x, GY-.02, z, 'y', 32, 'grey')
            for e in (-1.3, 1.3): A.beam((s*(x-.1), GY-.2, z+e*.8), (s*(WX(z)-.02), GY-min(3.6, (x-x0)*1.15), z+e), .22, .22, 'grey'); A.beam((s*x0, GY-.24, z+e), (s*(x+.9), GY-.2, z+e*.85), .1, .26, 'grey')
            A.rod((s*(x-.9), GY-1.0, z-1.0), (s*(x-1.9), GY-1.7, z+1.0), .05, 6, 'grey') if x-x0 > 2.4 else None; [A.box(.8, .6, .42, s*(x0+.55), GY+.31, z+e, .04, 'grey', RY(pi/2)) for e in (-1.7, 1.7)]
        # two small tubs between them for the sights the guns were laid by, on the same gallery
        for z in (-62.8, -67.4):
            x = E(z)+.35; x0 = WX(z)-.05; q = [(x0, z-1.4), (x+.7, z-.75), (x+.7, z+.75), (x0, z+1.4)]; f = S_(q, s); A.prism(f, GY-.1, GY+.003, 'grey'); w = S_(q[0:4], s); screen(A, w, GY-.08, GY+1.02, .8, plates=True); sight95(A, s*x, GY, z, s*pi/2); A.beam((s*(x+.2), GY-.12, z), (s*(WX(z)-.02), GY-min(3.0, (x-x0)*1.1), z), .2, .2, 'grey')
        A.stairs((s*(WX(-48.6)+.75), GY, -48.4), (s*(WX(-45.4)+.75), FD-.3, -45.2), .62); A.rungs(s*(WX(-76.2)+.02), GY+.1, FD-.4, -76.2, 'x+' if s > 0 else 'x-', .42, .33, .13)


def launchers(out):
    """The gallery at either quarter for her rocket launchers, half under the flight deck's edge: its floor on raking lattice struts, its screen, the boxes the rockets were kept in."""
    A = P('Rocket_Galleries'); A.crease = 32; out.append(A); y = RY_
    for s in (1, -1):
        q = [(6.4, -90.2), (11.6, -90.4), (11.9, -91.6), (11.1, -102.0), (10.2, -103.0), (5.4, -103.0)][::-1]; f = S_(q, s); A.prism(f, y-.12, y-.002, 'grey', top=False); A.prism(f, y-.002, y, 'deck', bottom=False); A.tube([(x, y-.06, z) for x, z in f], .06, 6, 'grey', closed=True); w = S_([(10.2, -103.0), (11.1, -102.0), (11.9, -91.6), (11.6, -90.4)], s); lines_on(A, w, y, h=1.0, wires=3, every=1.2); lines_on(A, S_([(5.4, -103.0), (10.2, -103.0)], s), y, h=1.0, wires=3, every=1.2)
        for z in run_(-102.2, -91.2, 2.7):                                                 # the lattice it hangs on
            a, b = Vector((s*(ME(z)-.05), 5.2, z)), Vector((s*(11.0+(z+97)*.07), y-.14, z)); A.beam(tuple(a), tuple(b), .14, .18, 'grey'); A.beam((a.x, y-.3, z), (b.x, y-.24, z), .12, .3, 'grey'); A.beam((s*(ME(z)-.1), 5.2, z), (s*(ME(z)-.1), y-.1, z), .14, .14, 'grey'); [A.rod((lerp(a.x, b.x, t), lerp(a.y, b.y, t), z), (lerp(a.x, b.x, u), y-.3, z), .04, 5, 'grey') for t, u in ((.3, .3), (.3, .6), (.6, .6))]
        for z in run_(-102.2, -93.9, 2.7): A.rod((s*(ME(z)+.6), 5.9, z), (s*(ME(z+2.7)+1.8), y-.4, z+2.7), .045, 6, 'grey')
        for x, z in RKT: A.lathe([(1.0, 0), (1.0, .06), (.86, .08), (0, .08)], s*x, y-.03, z, 'y', 32, 'grey')
        for z in (-91.6, -95.4, -98.8, -102.0): A.box(1.5, 1.1, .7, s*6.9 if z < -92 else s*7.4, y+.56, z, .05, 'grey', RY(pi/2)); A.box(1.56, .06, .76, s*6.9 if z < -92 else s*7.4, y+1.12, z, .02, 'grey', RY(pi/2))
        A.rungs(s*(11.45), y+.1, FD-.3, -90.45, 'z-', .42, .33, .1) if False else None


def catapults(out):
    """The two tall drums her catapults turned on, abreast No.4 turret: a door in each, its rungs, the walk to it."""
    A = P('Catapult_Columns'); A.crease = 34; out.append(A); x, y, z = CP2; b = MD(x, z)
    for s in (1, -1):
        A.lathe([(2.0, b-.06), (2.0, b+.1), (1.86, b+.2), (1.8, y-.55), (1.98, y-.3), (1.98, y), (0, y)], s*x, 0, z, 'y', 52, 'grey'); A.bolts(28, 1.93, s*x, b+.1, z, r=.026); [A.ring(1.835, .025, s*x, v, z, 'y', 52, 5, 'grey') for v in (b+1.4, b+2.8)]
        for k in range(10): A.push(T(s*x, 0, z) @ RY(2*pi*(k+.5)/10)); strap(A, .12, y-b-.9, 0, (y+b)/2-.1, 1.82, .02); A.pop()
        A.push(T(s*x, 0, z) @ RY(-s*pi/2)); A.door(0, b+.15, 1.84, 'z+', .7, 1.6); A.pop(); A.push(T(s*x, 0, z) @ RY(-s*.6)); A.rungs(0, b+.4, y-.1, 1.84, 'z+', .42, .33, .13); A.pop(); A.locker(s*(x-3.0), MD(10, z), z+1.2, 1.2, .9, .55, s*pi/2, 'grey')


# ---- her stern under the flight deck's end --------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    F = P('Quarterdeck'); F.crease = 34; out.append(F)
    for sg in (1, -1):
        for z, w, r_, hh in ((-92.0, 2.6, .34, .95), (-102.8, 1.6, .28, .8)): mushroom(F, sg*w, MD(w, z), z, r_, hh)
        hatch(F, sg*2.8, MD(2.8, -101.2), -100.4, .85, 1.2); lines_on(F, S_([(ME(z)-.12, z) for z in run_(-39.6, -13.4, 3.6)], sg), lambda x, z: MD(x, z)-.01, every=1.6)
        z0, z1 = -26.0, -20.8
    x, z = 0, -96.6; v = MD(x, z); F.lathe([(.86, -.03), (.86, .07), (.68, .13), (.54, .24), (.42, .36), (.38, .72), (.44, .94), (.62, 1.08), (.62, 1.2), (.5, 1.3), (0, 1.32)], x, v, z, 'y', 30, 'grey')
    o = [(ME(z)-.12, z) for z in run_(-106.6, -90.4, 2.0)]; o = [(.9, -107.4)]+o; lines_on(F, whole([(ME(z)-.12, z) for z in run_(-90.4, -106.4, 2.0)]+[(.9, -107.4)]) if False else ([(x, z) for x, z in o[::-1]]+[(-x, z) for x, z in o]), lambda x, z: MD(x, z)-.01, every=1.4)
    K_.gear(F, tuple(fr(z) for z in (-17.0, -37.4, -100.4)), tuple(fr(z) for z in (-25.0, -94.6)), (), nets=(), rafts=())
    # her ensign staff at the after end of the flight deck, stayed
    z = -109.2; F.tube([(0, FD, z), (0, FD+5.8, z-1.9)], .055, 8, 'grey'); F.lathe([(.1, 0), (.1, .09), (0, .13)], 0, FD+5.8, z-1.9, 'y', 10, 'grey'); [F.rod((q*.7, FD, z+.9), (0, FD+2.4, z-.75), .028, 5, 'grey') for q in (-1, 1)]


def aerials(out):
    """Her Type 13 up the mainmast, and the lamp platform half way."""
    A = P('Mast_Aerials'); A.crease = 34; out.append(A); z = MZ+.6; ladder13(A, 0, 33.6, z-1.0, 4.6, 1.0, pi); [A.beam((0, y, z-.1), (0, y, z-.95), .08, .08, 'grey') for y in (34.1, 37.6)]
    y = 26.2; q = [(.3, z-2.8), (1.4, z-2.6), (1.4, z-.8), (.3, z-.6)]; deck_plate(A, mirror(q), y, .1); lines_on(A, whole(q)[1:-1] if False else [(1.4, z-.8), (1.4, z-2.6), (.3, z-2.8), (-.3, z-2.8), (-1.4, z-2.6), (-1.4, z-.8)], y, every=.9); [A.rod((s*.9, y-.1, z-2.2), (s*.2, y-2.2, z-.35), .06, 7, 'grey') for s in (1, -1)]; lamp60(A, 0, y, z-1.9, pi)


for k in ('gun_floors', 'hangar', 'flight_deck', 'galleries', 'launchers', 'catapults', 'quarterdeck', 'aerials'): _M.__dict__[k] = globals()[k]
build = _M.build
