"""Steel Currents: Naval Battles. The battlecarrier Hyuga as she fought at Cape Engaño: the Ise's sister (ise.py), rebuilt in
1943 with a hangar and a flight deck over her quarter where her two after turrets had stood. Eight 36 cm in four twins, eight
twin 12.7 cm, twenty-seven triple and ten single 25 mm, six launchers of twenty-eight 12 cm rockets; a T-shaped lift, the rails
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
_r('HAG = [(5.0, 12.95, 31.2), (10.95, 7.95, 22.7)]', 'HAG = [(5.0, 12.95, 31.2), (10.95, 7.95, 22.7), (6.9, 8.15, 40.4), (9.7, 7.85, 1.6)]')
i = _s.index('A2 = [(kb.G1[0]'); j = _s.index('FIT = dict('); _s = _s[:i]+_s[j:]
_r('kb.tower, sponsons, funnel, after_house, after_control, mainmast, boats, catapult, quarterdeck, rigging)', 'kb.tower, sponsons, gun_floors, funnel, hangar, flight_deck, galleries, launchers, after_control, mainmast, aerials, catapults, boats, quarterdeck, rigging)')
_r("x = 8.4; v = U(x, z); fn.chocks(A, s*x, v, z, 8.6, 2.2, .9, 0, .5); fn.open_boat(A, s*x, v+.5, z, 8.6, 2.2, .9, 0)", 'pass'); _r("raft_flat(A, s*12.8, U(12.8, -33)+.24, -32.8, 1.5, 2.7, .18); ", ''); _r("for z0 in (-29.0, -46.6):", "for z0 in (-22.0,):"); _r("(12.2, -46.6)):", "(9.0, -30.0)):"); _r("for x, z in ((4.0, 6.7), (4.9, -2.6)): G.lathe([(.9, 0), (.9, .05), (.8, .06), (0, .06)]", "for x, z in ((4.35, 7.1), (5.25, -2.6)): G.lathe([(1.1, 0), (1.1, .05), (1.0, .06), (0, .06)]")
_r("x, z = 3.15, -39.2; A.lathe([(.9, 0), (.9, .05), (.8, .06), (0, .06)]", "x, z = 3.3, -39.3; A.lathe([(1.1, 0), (1.1, .05), (1.0, .06), (0, .06)]"); _r("A.locker(s*3.9, TP, -41.4, .8, .7, .45, s*pi/2, 'grey'); big_glasses(A, s*3.6, TP, -43.0, s*1.7, .12); ", ''); _r("TF = [(0, -45.8), (2.6, -45.8), (3.2, -44.6), (4.4, -42.2)", "TF = [(0, -46.2), (3.2, -46.2), (4.6, -45.4), (4.9, -43.8), (4.5, -42.0)"); _r('q if p[1] > -44.2', 'q if p[1] > -46.0', 2)
_M = types.ModuleType('ise_for_hyuga'); _M.__file__ = _p; exec(compile(_s, _p, 'exec'), _M.__dict__)
globals().update({k: v for k, v in _M.__dict__.items() if not k.startswith('__')})
from ijn import ladder13
import ijn_mounts; KINDS.update(ijn_mounts.KINDS)                                        # her rocket launchers are of the finer sort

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
SG = [(8.6, -49.6), (9.4, -60.6), (9.2, -70.4), (8.0, -80.4), (5.6, -92.4)]                   # the single 25 mm on her flight deck
A3 = [(kb.G1[0], kb.GP, kb.G1[1], .9), (kb.G2[0], kb.LG, kb.G2[1], 2.2), (kb.G3[0], kb.SD, kb.G3[1], 1.9), (4.35, P1, 7.1, 1.3), (5.25, P1, -2.6, 1.75), (3.3, TP, -39.3, 1.0), (3.55, TP, -44.3, 2.1), (9.5, None, 35.2, 1.2)]+[(x, GY, z, 1.57) for x, z in G4]+[(4.2, FD, -104.3, 2.75)]
SEATS.append(('aa25t', 'Triple25_B', 0, 17.69, kb.G0[1], 0))
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, v, z, a) in enumerate(A3): SEATS.append(('aa25t', f'Triple25_{s}{i+1}', sg*x, (U(x, z) if v is None else v)+.04, z, sg*a))
    for i, (x, z) in enumerate(SG): SEATS.append(('aa25s', f'Single25_{s}{i+1}', sg*x, FD+.06, z, sg*2.4))
    for i, (x, z) in enumerate(RKT): SEATS.append(('rk28', f'Rocket_{s}{i+1}', sg*x, RY_+.03, z, sg*pi/2))
SHEET = {'main': ['t36'], 'aa': [
    ('h127t', '12.7 cm Type 89', 127, 4.0, 6200, 'ha', (-.14, 1.57), ['Her eight twin 12.7 cm Type 89, four a side: abreast her conning tower, on the house at the', 'foot of her pagoda, on sponsons abaft it, and abreast her funnel.'], 'dp'),
    ('aa25t', '25 mm Type 96 triple', 25, .16, 3000, 'aa', (-.175, 1.396), ['Her twenty-seven triple 25 mm Type 96: about her pagoda, her funnel and her after control, along', 'the galleries either side of her flight deck, and two at its after end.']),
    ('aa25s', '25 mm Type 96 single', 25, .16, 3000, 'aa25s', (-.175, 1.396), ['And her ten single 25 mm, on her flight deck.'])]}
VIEWS = {**VIEWS, 'deck': ((40, 44, -128), (0, 9, -78), 44), 'gallery': ((46, 6, -92), (10, 8, -68), 46), 'rockets': ((26, 5, -124), (4, 8, -96), 42), 'cat': ((40, 26, -12), (6, 10, -40), 48), 'afterd': ((-30, 30, -70), (0, 16, -42), 44), 'decktop': ((0, 90, -76), (0, 10, -75.9), 48), 'hside': ((90, 12, -72), (0, 8, -72), 40)}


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
    for s in (1, -1): A.push(T(s*2.2, 0, -37.12)); A.door(0, 5.3, .02, 'z+', .72, 1.62); A.pop(); A.push(T(s*.9, 0, -37.12)); A.port(0, 7.2, .02, 'z+', .16); A.pop()
    A.push(T(0, 0, HA0) @ RY(pi)); [A.port(x, 7.0, .02, 'z+', .16) for x in (-4.6, -2.8, 2.8, 4.6)]; A.door(0, MD(0, HA0)+.1, 0, 'z+', 1.0, 1.9); [louvre(A, .9, .7, x=x, y=9.6, z=.02) if False else None for x in ()]; A.pop()
    A.push(T(0, 0, HA1)); [A.door(x, MD(8, HA1)+.12, 0, 'z+', .8, 1.7) for x in (-8.0, 8.0)]; [A.port(x, y, .02, 'z+', .16) for x in (-12.4, -10.2, -5.8, 5.8, 10.2, 12.4) for y in (6.8, 9.6)]; [strap(A, .12, 6.4, x, 8.4, 0, .02) for x in run_(-14.0, 14.0, 1.75)]; A.pop()
    # her open stern: solid webs either side, a pair of lattice posts right aft, cross girders over them
    for s in (1, -1):
        for z, x in ((-94.4, 4.9), (-99.2, 4.0)):
            b = MD(x, z); u = FD-.9; A.side([(z-.9, b), (z+.9, b), (z+.55, u), (z-.55, u)], .1, s*x, [[(z+.32*math.cos(a), b+1.4*k+.32*math.sin(a)) for a in [2*pi*i/14 for i in range(14)]] for k in (1, 2, 3)], mat='grey'); A.beam((s*x, b+.04, z-1.0), (s*x, b+.04, z+1.0), .5, .08, 'grey'); A.rod((s*x, b+.4, z), (s*(E(z)-.4), u, z), .1, 9, 'grey')
        x, z = 2.2, -105.2; b = MD(x, z); _m.lattice(A, s*x-.42, s*x+.42, z-.42, z+.42, b, FD-.75, r=.05, n=5)


# ---- her flight deck ------------------------------------------------------------------------------------------------------------------------------------
LFT = [(3.35, -84.0), (3.35, -68.0), (6.1, -68.0), (6.1, -61.8), (0, -61.8)]                   # half the T of her lift
def rail_(A, a, b, w=1.0):
    """A pair of the rails her aeroplanes ran on, on their trolleys, flush but for the lips."""
    a, b = Vector((a[0], FD+.012, a[1])), Vector((b[0], FD+.012, b[1])); d = (b-a).normalized(); n = Vector((d.z, 0, -d.x))*w*.5
    for q in (n, -n): A.beam(tuple(a+q), tuple(b+q), .2, .02, 'grey'); [A.beam(tuple(a+q+n.normalized()*e+Vector((0, .02, 0))), tuple(b+q+n.normalized()*e+Vector((0, .02, 0))), .035, .035, 'dark') for e in (-.055, .055)]


def flight_deck(out):
    D_ = P('Flight_Deck'); D_.crease = 30; out.append(D_); o = whole(FO[1:-1]); f = mirror(FO); D_.prism(f, FD-.28, FD-.003, 'grey', top=False); D_.prism(f, FD-.003, FD, 'deck', bottom=False); D_.tube([(x, FD-.05, z) for x, z in f], .06, 6, 'grey', closed=True); D_.tube([(x*.995, FD-.27, z) for x, z in f], .05, 5, 'grey', closed=True)
    A = P('Deck_Fittings'); A.crease = 34; out.append(A)
    for z in run_(-106.5, -42.6, 2.6):                                                      # the plates' butts, the beams that show beneath her edge
        w = E(z)-.1; A.cube(2*w, .006, .05, 0, FD+.002, z, 'grey') if abs(z+42) > 3 else None; x0 = WX(z) if z > HA0 else 0
        if z > HA0: [A.side([(-.05, 0), (.05, 0), (.05, .01), (-.05, .01)], .01, 0, mat='grey') if False else A.prism([(s*x0, z-.05), (s*(E(z)-.15), z-.05), (s*(E(z)-.15), z+.05), (s*x0, z+.05)][::s], FD-.62, FD-.27, 'grey') for s in (1, -1)]; [A.rod((s*(E(z)-.4), FD-.6, z), (s*(x0-.02), FD-.6-min(1.6, (E(z)-x0)*.7), z), .06, 7, 'grey') for s in (1, -1) if not -89.5 < z < -81]
        else: A.box(2*w-.3, .55, .12, 0, FD-.55, z, .01, 'grey'); A.box(2*w-.3, .05, .34, 0, FD-.82, z, .01, 'grey')
    for x in (-5.4, -2.2, 0, 2.2, 5.4): A.beam((x, FD-.5, HA0), (x*.55 if abs(x) > 3 else x, FD-.5, -107.0), .1, .44, 'grey')
    for x in run_(-14.4, 14.4, 2.4): A.beam((x, FD+.004, -47.5 if abs(x) < 5.2 else -41.5), (x*.66, FD+.004, -88.0), .05, .006, 'grey')
    # the lift: a gap all round, a lip either side of it, its own plates
    f = mirror([(0, -84.0)]+LFT if False else LFT[:4]); f = mirror(LFT[:4]); A.tube([(x, FD+.008, z) for x, z in f], .05, 5, 'dark', closed=True); [A.tube([(x*k, FD+.012, -72+(z+72)*k2) for x, z in f], .03, 5, 'grey', closed=True) for k, k2 in ((1.03, 1.01), (.97, .99))]; [A.cube(6.5, .006, .04, 0, FD+.003, z, 'dark') for z in run_(-82, -69, 2.2)]
    [A.box(.34, .08, .34, s*x, FD+.03, z, .02, 'grey') for s in (1, -1) for x, z in ((3.75, -83.6), (3.75, -76), (6.5, -67.6), (6.5, -62.2))]
    # the rails: one road up her middle over the lift, one to each catapult, the parking roads slantwise off them, turntables where they cross
    rail_(A, (0, -105.0), (0, -50.6)); T_ = [(0, -56.0), (0, -88.4)]
    for s in (1, -1):
        rail_(A, (s*.8, -56.8), (s*13.2, -41.5)); rail_(A, (s*.9, -88.0), (s*10.8, -60.0)); [rail_(A, (s*(a+.4), z), (s*(E(z-2.6)-1.1), z-2.6)) for a, z in ((9.4, -64.4), (8.2, -71.4), (7.0, -78.4))]; T_.append((s*6.9, -49.3)) if False else None
        rail_(A, (s*4.4, -52.4), (s*(E(-56)-1.4), -54.8))
    for x, z in T_: A.lathe([(1.5, 0), (1.5, .03), (1.42, .035), (1.42, .015), (0, .015)], x, FD+.004, z, 'y', 44, 'grey'); [A.beam((x+q, FD+.035, z-1.36), (x+q, FD+.035, z+1.36), .16, .03, 'dark') for q in (-.5, .5)]
    for z in run_(-102.0, -45.0, 3.8):                                                      # lashing eyes, scuppers and lamps along her edge
        for s in (1, -1):
            for x in run_(1.9, E(z)-1.0, 3.1): A.lathe([(.14, 0), (.14, .012), (.05, .02), (0, .0)], s*x, FD+.002, z, 'y', 10, 'dark')
            A.box(.12, .1, .22, s*(E(z)+.06), FD-.12, z, .02, 'grey')
    for s in (1, -1):
        r = [(x-.12, z) for x, z in FO[1:-1] if z > -103] ; r = [(E(-101.2)-.12, -101.2)]+[p for p in r if p[1] > -101]; lines_on(A, S_(r, s), FD, h=.95, every=1.75); lines_on(A, S_([(3.05, -109.5), (3.75, -107.4), (6.3, -104.6)], s), FD, h=.95, every=1.3)
        for x, z, a in ((13.6, -44.2, 1.5), (12.6, -61.6, 1.5), (10.4, -83.6, 1.5), (6.3, -98.0, 1.5)): A.locker(s*x, FD, z, 1.1, .8, .5, s*a, 'grey')
        for z in (-53.0, -66.6, -76.0, -87.0): valve(A, s*(E(z)-.7), FD+.4, z, 0, .12, .08, .5) if False else hosereel(A, s*(E(z)-.9), FD, z, s*pi/2, .34, .5)
        for x, z in SG: A.lathe([(.8, 0), (.8, .05), (.7, .06), (0, .06)], s*x, FD, z, 'y', 28, 'grey')
        A.lathe([(1.1, 0), (1.1, .05), (1.0, .06), (0, .06)], s*4.2, FD-.02, -104.3, 'y', 32, 'grey'); [A.box(.8, .62, .45, s*5.7, FD+.31, z, .04, 'grey', RY(pi/2)) for z in (-103.4, -102.3)]
        A.prism([(s*11.6, -41.35), (s*14.8, -41.35), (s*14.4, -39.4), (s*12.0, -39.4)][::-s], FD-.32, FD-.02, 'grey'); [A.rod((s*x, FD-.3, -39.6), (s*x, MD(x, -41.6)+3.2, -41.7), .07, 8, 'grey') for x in (12.2, 14.2)]; A.stairs((s*7.6, MD(7.6, -38.6), -37.6), (s*7.6, FD, -41.5), .8) if s < 0 else None; A.stairs((s*9.6, MD(9.6, -37), -36.4), (s*9.6, FD, -41.5), .8) if s > 0 else None
    # the crane that lifted floatplanes back aboard, laid down along her port side
    a, b = Vector((8.6, FD+.55, -91.0)), Vector((12.6, FD+.55, -66.4)); n = 14; A.lathe([(.7, 0), (.7, .08), (.5, .2), (.42, .5), (.42, 1.1), (0, 1.12)], a.x, FD, a.z-.2, 'y', 26, 'grey'); d = (b-a).normalized(); v = Vector((d.z, 0, -d.x)); R_ = [[a.lerp(b, i/n)+(v*e+Vector((0, g, 0)))*(.14+.3*math.sin(pi*max(.05, i/n))) for e, g in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for i in range(n+1)]; [A.tube([tuple(q[k]) for q in R_], .05, 7, 'grey') for k in range(4)]
    for i in range(n):
        for k in range(4): A.rod(tuple(R_[i][k]), tuple(R_[i+1][(k+1) % 4]), .024, 4, 'grey'); A.rod(tuple(R_[i][k]), tuple(R_[i][(k+1) % 4]), .024, 4, 'grey')
    fn.hook(A, b.x, FD+.42, b.z); [A.box(.5, .26, .8, *(a.lerp(b, t)-Vector((0, .42, 0))), .03, 'grey') for t in (.3, .65, .92)]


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
