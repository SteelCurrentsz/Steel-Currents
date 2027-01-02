"""Steel Currents: Naval Battles. The heavy cruiser Maya as she came out of Yokosuka in April 1944, an anti-aircraft
cruiser: eight 20.3 cm in four twins, her third turret landed; six twin 12.7 cm; thirteen triple and twenty-seven
single 25 mm; four quadruple banks of 61 cm tubes; the tall bridge she was built with (maya_bridge.py).

She is the Takao's sister: what the two share (her hull with its bulges, her uptakes, her boats' well, her aircraft
deck) is read out of takao_1944.py with her own numbers put in. Her fore and main masts, the platforms about her
uptakes and the terraces before her bridge are hers, off photographs of her in 1938 and in May 1944 and off
pictures of detailed models of her. Metres: x to port, z ahead of her middle, y over her waterline."""
import os, re, types
import maya_bridge as mb
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'takao_1944.py'); _s = open(_p).read()
def _r(a, b, n=1):
    global _s; assert _s.count(a) == n, (_s.count(a), a); _s = _s.replace(a, b)
_r('import takao_bridge as br\n', 'import maya_bridge as br\n'); _r('(43.0, U(0, 43.0)+.4), ', ''); _r("'t203em' if i in (1, 3)", "'t203em' if i in (1, 2)"); _r('if i != 3 else SD', 'if i != 2 else SD'); _r('if i not in (1, 3): F.lathe', 'if i not in (1, 2): F.lathe')
_r('(41.2, 7.4, .3, .9), (37.8, 6.3, .3, .9)', '(33.8, 7.9, .3, .9), (35.6, 5.0, .3, .9)'); _r('cowl(F, sg*4.9, U(4.9, 36.2), 36.2, 0, .3, 1.5); ', 'cowl(F, sg*4.9, U(4.9, 46.0), 46.0, 0, .3, 1.5); '); _r('(4.6, 38.2, .85, 1.2)', '(6.6, 34.9, .85, 1.2)'); _r('(7.9, 39.6, 1.3), (7.9, 48.0, 1.3)', '(7.9, 45.9, 1.3), (7.9, 48.2, 1.3)')
# the tall round trunk of the fans between her uptakes, open at its head, in place of the Takao's box and closed sights
_s, _n = re.subn(r"\n        A\.push\(T\(s\*3\.35, SD, \.2\)\);[^\n]*", "\n        fan_trunk(A, s)", _s); assert _n == 1
_s, _n = re.subn(r"\n        covered_sight\(A, s, 3\.4, 2\.0[^\n]*", "", _s); assert _n == 1
_m = types.ModuleType('takao_for_maya'); _m.__file__ = _p; exec(compile(_s, _p, 'exec'), _m.__dict__)
globals().update({k: v for k, v in _m.__dict__.items() if not k.startswith('__')})
import fine as fn
full = mb.full

G1, G2, G3, WK = 11.4, 11.35, 11.75, 9.75                                               # the light guns' platforms: abreast her fore uptake, her after one, her mainmast; the walk round the house under it
XT, ZT, YT = 6.25, 39.6, 1.0                                                            # the fore pair of her high-angle twins, one on either side where her third turret stood
PZ, LZ = -11.75, -10.5                                                                  # her mainmast's post and its legs
A3 = [(5.95, mb.LG, 27.4, 1.2), (2.35, mb.L2, 35.1, .35), (5.3, G1, 10.9, 1.57), (5.0, G1, 5.7, 1.57), (5.3, G2, -4.0, 1.57), (5.0, G3, -12.9, 1.75)]
A1 = [(3.3, None, 74.4, .7), (5.4, None, 70.8, .8), (6.9, None, 58.4, 1.0), (7.3, None, 33.4 if False else 31.4, 1.1), (9.2, SD, 1.2, 1.57), (9.3, SD, -4.6, 1.57), (8.4, SD, -13.6, 1.57), (4.3, SD, -40.2, 1.8), (8.1, None, -43.6, 1.8), (6.0, None, -65.2, 2.2), (5.3, None, -69.6, 2.2), (4.4, None, -74.4, 2.3), (3.3, None, -83.6, 2.4)]
SEATS = [('t203em' if i in (1, 2) else 't203e', f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (z, v) in enumerate(TT)]
for sg, s in ((1, 'P'), (-1, 'S')):
    SEATS.append(('h127t', f'High_{s}1', sg*XT, U(XT, ZT)+YT+.03, ZT, sg*1.2)); SEATS += [('h127t', f'High_{s}{i+2}', sg*SX, SD+.03, z, sg*pi/2) for i, z in enumerate(SZ)]
    for k, n, S__ in (('aa25t', 'Triple25', A3), ('aa25s', 'Single25', A1)):
        for i, (x, v, z, a) in enumerate(S__): SEATS.append((k, f'{n}_{s}{i+1}', sg*x, (U(x, z) if v is None else v)+.03+(.045 if k == 'aa25t' and i < 2 else 0), z, sg*a))
SEATS += [('aa25t', 'Triple25_C', 0, mb.L1+.075, 39.35, 0), ('aa25s', 'Single25_C', 0, U(0, -88.4)+.03, -88.4, pi)]
SHEET = {'main': ['t203e', 't203em'], 'sec': ['h127t'], 'aa': [
    ('aa25t', '25 mm Type 96 triple', 25, .16, 3000, 'aa', (-.175, 1.396), ['Thirteen triples: five on the terraces before her bridge and on its shoulders, eight on the platforms about', 'her uptakes and her mainmast.']),
    ('aa25s', '25 mm Type 96 single', 25, .16, 2500, 'aa25s', (-.175, 1.396), ['And twenty-seven singles along her weather decks.'])]}
FIT = dict(seed=85, dense=1.3, bridges=('Bridge', 'Lower_Bridge', 'Compass_Bridge', 'Upper_Bridge', 'Bridge_Ladders', 'After_House'))
VIEWS = {**VIEWS, 'bridge': ((-32, 23, 62), (0, 13.5, 28), 38), 'front': ((-9, 13, 76), (0, 13.5, 30), 32), 'kit': ((46, 36, 60), (0, 10.5, 22), 34), 'kitaft': ((40, 36, -28), (0, 11, 4), 40), 'waist': ((34, 25, 14), (0, 10.5, 1), 46), 'after': ((30, 26, -32), (0, 11, -9), 44), 'mastf': ((26, 27, -6), (0, 20, 13), 46), 'mastm': ((26, 26, -30), (0, 18, -13), 48), 'terr': ((22, 18, 58), (0, 8, 38), 42), 'side': ((90, 20, 8), (0, 15, 8), 38)}


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=34, camber=CAM, across=12, paint=lambda z: 'lino' if -93.5 < z < 78.4 else 'grey'); H.crease = 40; out.append(H); LAMPS.clear()
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t203e': 34, 't203em': 34, 'h127t': 34})


def fan_trunk(A, s):
    """Between her uptakes, either side: a tall round trunk down to her boiler rooms' fans, a bowl at its head with the grating sunk in it, a low hood behind."""
    x, z = 4.05, -.35; A.lathe([(1.12, SD-.04), (1.12, SD+.08), (1.04, SD+.14), (1.04, 10.9), (1.1, 11.1), (1.36, 11.6), (1.42, 11.66), (1.42, 12.2), (1.36, 12.2), (1.34, 11.72), (0, 11.72)], s*x, 0, z, 'y', 44, 'grey'); [A.ring(1.05, .022, s*x, v, z, 'y', 44, 5, 'grey') for v in (8.4, 9.6, 10.8)]; [A.beam((s*x-w, 11.78, z+e), (s*x+w, 11.78, z+e), .04, .08, 'dark') for e in run_(-1.2, 1.2, .24) for w in (math.sqrt(max(0, 1.3**2-e*e)),)]; A.beam((s*x, 11.8, z-1.3), (s*x, 11.8, z+1.3), .05, .08, 'dark')
    for k in range(10): A.push(T(s*x, 0, z) @ RY(2*pi*k/10)); strap(A, .08, 3.5, 0, 8.9, 1.03, .02); web(A, [(1.05, 11.0), (1.38, 11.6), (1.05, 11.6)], .03); A.pop()
    A.push(T(s*x, 0, z) @ RY(s*pi/2)); louvre(A.push(T(0, 8.6, 1.0)) or A, .8, 1.3); A.pop(); A.rungs(.0, 9.7, 12.1, 1.04, 'z+', .36, .33, .14); A.pop(); A.box(1.0, 1.1, 1.3, s*2.75, SD+.55, z, .06, 'grey')
_m.fan_trunk = fan_trunk


def tub(A, x, y, z, R, h, legs=(), n=8, a0=.5, gap=None):
    """A gun's tub: eight flats of plate on a raised floor."""
    o = oct_(x, z, R, n, a0); plate(A, o, y, 'deck', .1); screen(A, o, y-.1, y+h, .6, closed=True, plates=True); A.lathe([(1.7, -.02), (1.7, .02), (0, .02)], x, y, z, 'y', 40, 'deck'); A.ring(1.74, .035, x, y+.02, z, 'y', 40, 5, 'grey')


def fore_guns(out):
    """The two twins that came aboard when her third turret went ashore, each on a round trunk in an eight sided tub at her deck's edge."""
    A = P('Fore_High_Angle'); out.append(A)
    for s in (1, -1):
        u = U(XT, ZT); y = u+YT; tub(A, s*XT, y, ZT, 2.62, 1.0); o = oct_(s*XT, ZT, 2.5); A.wall(o, lambda x, z: U(x, z)-.12, y-.06, .05, closed=True); [A.port(0, 0, 0, 'z+', .12) if False else None]
        for k in range(8): a = 2*pi*k/8; A.push(T(s*XT, y, ZT) @ RY(a)); web(A, [(2.3, -.9), (2.6, -.1), (2.3, -.1)], .035); A.pop()
        for e in (-1.0, .15, 1.2): a = -s*pi/2+e*.75; A.locker(s*XT+2.05*math.sin(a), y, ZT+2.05*math.cos(a), .9, .5, .4, a, 'grey')
        with A.at(T(s*(XT-2.35), 0, ZT-.0) @ RY(-s*pi/2)): A.rungs(0, u+.1, y+.9, .13, 'z+', .42, .33, .12)
        for z in (43.3, 36.2): fn.ready_box(A, s*6.9, U(6.9, z)-.01, z, .8, .6, .5, s*pi/2) if hasattr(fn, 'ready_box') else ready_box(A, s*6.9, U(6.9, z)-.01, z, .8, .6, .5, s*pi/2)
        for q in (-.55, .15): dc = None


F1 = [(2.6, 2.7), (4.3, 2.8), (5.7, 3.7), (6.75, 4.7), (6.75, 6.7), (6.0, 7.7), (5.55, 8.3), (5.75, 8.9), (6.75, 9.5), (7.15, 10.2), (7.15, 11.6), (6.3, 12.7), (4.6, 13.2), (2.7, 13.1)]
F2 = [(2.4, -10.2), (5.0, -10.2), (5.95, -9.2), (5.95, -6.4), (6.35, -5.8), (7.0, -5.0), (7.0, -3.1), (6.1, -2.1), (4.7, -1.75), (2.4, -1.75)]
F3 = [(3.1, -14.6), (5.9, -14.6), (6.9, -13.7), (6.9, -12.1), (6.0, -11.2), (3.1, -11.2)]
def gun_platforms(out):
    A = P('Gun_Platforms'); out.append(A)
    post = lambda x, z, y0, y1, r=.11: (A.tube([(x, y0, z), (x, y1, z)], r, 10, 'grey'), A.lathe([(.26, 0), (.26, .05), (.15, .14)], x, y0, z, 'y', 14, 'grey'), A.lathe([(.12, y1-.35), (.3, y1-.04), (.3, y1)], x, 0, z, 'y', 14, 'grey'))
    for s in (1, -1):
        for o, y, wa, ra, seats in ((F1, G1, slice(1, 13), None, A3[2:4]), (F2, G2, slice(3, 9), S_([(2.5, -10.12), (4.95, -10.12), (5.87, -9.16), (5.87, -6.5)], s), A3[4:5]), (F3, G3, slice(0, 6), None, A3[5:6])):
            q = S_(o, s); A.prism(q, y-.1, y-.002, 'grey', top=False); A.prism(q, y-.002, y, 'deck', bottom=False); tread(A, q, y, .46); A.tube([(x, y-.05, z) for x, z in q], .05, 6, 'grey', closed=True); screen(A, S_(o[wa], s), y-.1, y+.92, .55, plates=True)
            if ra: lines_on(A, ra, y, h=.95, every=.9)
            for x, _, z, _ in seats: A.lathe([(1.12, 0), (1.12, .03), (1.0, .035)], s*x, y-.005, z, 'y', 34, 'grey')
        for a, b, y in (((3.0, 4.2), (6.4, 4.4), G1), ((3.0, 6.0), (6.7, 6.0), G1), ((3.0, 8.4), (5.5, 8.4), G1), ((2.7, 10.2), (7.1, 10.3), G1), ((2.6, 11.9), (6.9, 11.9), G1), ((3.0, -2.6), (6.4, -2.6), G2), ((3.0, -4.2), (6.95, -4.2), G2), ((3.0, -6.2), (6.0, -6.2), G2), ((2.4, -8.2), (5.9, -8.2), G2), ((3.1, -12.2), (6.85, -12.3), G3), ((3.1, -13.6), (6.85, -13.6), G3)):   # the beams that carry them, tapered to their ends
            A.push(T(0, 0, 0)); V = [(s*a[0], y-.1, a[1]), (s*a[0], y-.62, a[1]), (s*b[0], y-.26, b[1]), (s*b[0], y-.1, b[1])]; A.add(V+[(x, v, z+.05) for x, v, z in V], [(0, 1, 2, 3), (7, 6, 5, 4), (1, 5, 6, 2), (2, 6, 7, 3)] if s > 0 else [(3, 2, 1, 0), (4, 5, 6, 7), (2, 6, 5, 1), (3, 7, 6, 2)], 'grey'); A.pop()
        for x, z, y0, y1 in ((4.9, 12.2, SD, G1-.3), (5.1, 8.2, SD, G1-.3), (5.3, 4.6, SD, G1-.3), (5.0, -5.7, SD, G2-.3), (5.5, -2.7, SD, G2-.3), (4.75, -11.6, SD, G3-.3), (4.75, -14.2, WK, G3-.3)): post(s*x, z, y0, y1)
        for (x0, z0, x1, z1) in ((4.9, 12.2, 5.1, 8.2), (5.0, -5.7, 5.5, -2.7)): A.rod((s*x0, SD+.4, z0), (s*x1, 10.4, z1), .035, 6, 'grey'); A.rod((s*x1, SD+.4, z1), (s*x0, 10.4, z0), .035, 6, 'grey')
        # the ready lockers in their row along the foot of her uptake, those by the after guns
        for z in (4.2, 5.3, 6.4, 7.5, 8.6): A.push(T(s*3.42, G1, z)); A.box(.72, .56, .86, 0, .3, 0, .03, 'grey'); A.box(.78, .05, .92, 0, .6, 0, .015, 'grey'); [A.cube(.74, .035, .03, 0, .635, e, 'grey') for e in (-.28, 0, .28)]; [A.box(.03, .1, .12, s*.375, .42, e, .008, 'dark') for e in (-.25, .25)]; A.pop()
        for x, z in ((3.35, -2.4), (4.2, -2.4), (5.05, -2.35)): ready_box(A, s*x, G2, z, .74, .6, .55, 0)
        ready_box(A, s*3.6, G3, -11.75, .7, .56, .45, 0); ready_box(A, s*3.6, G3, -14.0, .7, .56, .45, 0)
        ladderway(A, s*5.95 if False else s*4.3, 14.35, P2_-1.9 if False else SD, 13.3 if False else 17.0, SD, .5) if False else None
        # the walk slung from her bridge to the platform
        q = S_([(3.7, 13.15), (4.5, 13.15), (4.5, 15.25), (3.7, 15.25)], s); A.prism(q, G1-.06, G1, 'dark'); [A.beam((s*x, G1-.1, 13.1), (s*x, G1-.1, 15.25), .06, .16, 'grey') for x in (3.72, 4.48)]; [lines_on(A, [(s*x, 13.2), (s*x, 15.2)], G1, h=.95, every=.95) for x in (3.76, 4.44)]
        A.rungs(s*4.9, SD+.2, G1-.1, 12.2, 'z+', .38, .33, .16); A.rungs(s*5.0, SD+.2, G2-.1, -5.7, 'z-', .38, .33, .16)
        for i, (x, v, z, a) in enumerate(A1): v = U(x, z) if v is None else v; A.lathe([(.7, -.03), (.7, .03), (.6, .035)], s*x, v, z, 'y', 26, 'grey'); ready_box(A, s*(x-.95*math.sin(a)), v-.01, z-.95*math.cos(a), .55, .45, .36, s*a)
        fn.raft(A, s*7.7 if False else s*3.12, SD+1.2, 6.4, s*pi/2, 2.6, .5) if hasattr(fn, 'raft') else [A.beam((s*(3.12+.09*j), SD+1.5+.17*i, 4.3), (s*(3.12+.09*j), SD+1.5+.17*i, 8.0), .08, .15, 'wood') for i in range(4) for j in range(2)]
    v = U(0, -88.4); A.lathe([(.7, -.03), (.7, .03), (.6, .035)], 0, v, -88.4, 'y', 26, 'grey'); ready_box(A, 0, v-.01, -87.3, .55, .45, .36, 0)


def lamps(out):
    """Her four big searchlights: the fore pair on stout drums at the edge of her shelter deck, the after pair in tubs on the platform abaft her second uptake, a bridge between them; canvas laced round each."""
    A = P('Searchlight_Towers'); out.append(A)
    ped = lambda x, y, z: (A.lathe([(.62, 0), (.62, .06), (.5, .1), (.42, .28), (.52, .34), (.52, .42), (0, .42)], x, y-.01, z, 'y', 28, 'grey'), A.bolts(10, .56, x, y+.05, z, r=.018))
    def rim(x, z, R, y): [A.ring(R, .03, x, v, z, 'y', 40, 6, 'grey') for v in (y+.02, y+.44, y+.86)]; A.lathe([(R, y-.02), (R+.015, y+.1), (R-.01, y+.3), (R+.02, y+.44), (R-.01, y+.65), (R, y+.86)], x, 0, z, 'y', 40, 'canvas' if False else 'grey'); [A.tube([(x+(R+.02)*math.sin(a), y+.86, z+(R+.02)*math.cos(a)), (x+(R+.045)*math.sin(a+.05), y+.44, z+(R+.045)*math.cos(a+.05)), (x+(R+.02)*math.sin(a), y+.02, z+(R+.02)*math.cos(a))], .012, 4, 'rail') for a in run_(0, 2*pi-.05, .3)]
    for s in (1, -1):
        x, z = s*7.35, 1.75; A.lathe([(1.2, SD-.02), (1.2, SD+.08), (1.1, SD+.14), (1.1, LF-.3), (1.22, LF-.12), (1.3, LF-.04), (1.3, LF), (0, LF)], x, 0, z, 'y', 44, 'grey'); [A.ring(1.11, .02, x, v, z, 'y', 44, 5, 'grey') for v in (7.95, 8.8, 9.65)]
        for k in range(10): A.push(T(x, 0, z) @ RY(2*pi*k/10)); strap(A, .08, 2.7, 0, 8.6, 1.09, .02); A.pop()
        screen(A, ring_of(x, z, 1.28, n=26), LF-.04, LF+.86, .6, closed=True, plates=False); rim(x, z, 1.33, LF); A.push(T(x, 0, z) @ RY(-s*pi/2)); A.door(0, SD+.12, 1.08, 'z+', .56, 1.5); A.pop(); A.push(T(x, 0, z) @ RY(s*2.5)); A.rungs(0, SD+.3, LF+.8, 1.12, 'z+', .38, .33, .16); A.pop(); tread(A, ring_of(x, z, 1.2, n=20), LF, .36); ped(x, LF, z); LAMPS.append(('sl_jpn110', x, LF+.42, z, s))
        x, z, v = s*4.35, -8.05, G2+.45; A.lathe([(1.05, G2-.02), (1.05, v-.2), (1.4, v-.06), (1.44, v), (0, v)], x, 0, z, 'y', 44, 'grey'); screen(A, ring_of(x, z, 1.42, n=28), v-.04, v+.9, .6, closed=True, plates=False); rim(x, z, 1.47, v); tread(A, ring_of(x, z, 1.32, n=20), v, .36); ped(x, v, z); LAMPS.append(('sl_jpn110', x, v+.42, z, s)); A.push(T(x, 0, z) @ RY(-s*2.4)); A.rungs(0, G2, v+.85, 1.45, 'z+', .36, .33, .1); A.pop()
    z = -8.05; A.prism([(-2.95, z-.35), (2.95, z-.35), (2.95, z+.35), (-2.95, z+.35)], G2+1.15, G2+1.25, 'dark') if False else None


def after_house(out):
    """The house about the foot of her mainmast: a rounded end over the boats' well, a railed walk round it, her after sights in the closed drum on its head."""
    A = P('After_House'); out.append(A)
    o = [(1.9, -10.5), (2.0, -8.2)]; w = full_(S_(o, 1)); A.wall(mirror([(2.0, -10.45), (2.0, -7.7)]), SD-.03, G2-.06, .05, closed=True); plate(A, mirror([(2.5, -10.2), (2.5, -7.55)]), G2, 'deck', .1)
    A.box(2.3, 1.55, 1.7, 0, G2+.77, -9.0, .08, 'grey'); A.box(2.45, .08, 1.85, 0, G2+1.58, -9.0, .03, 'grey'); [(A.push(T(s*1.16, G2+.8, -9.0) @ RY(s*pi/2)), louvre(A, 1.2, .9), A.pop()) for s in (1, -1)]; A.push(T(0, G2+.05, -9.86) @ RY(pi)); A.door(0, 0, 0, 'z+', .62, 1.4); A.pop(); [A.lathe([(.12, 0), (.12, .4), (.2, .44), (.2, .56), (0, .62)], e, G2+1.6, -9.1, 'y', 14, 'grey') for e in (-.6, .6)]
    e = [(2.55*math.sin(a), -12.4-2.15*math.cos(a)) for a in [pi/2*i/8 for i in range(9)]]; h = [p for p in e if p[0] > .01]+[(2.55, -10.5)]; f = mirror(h); A.wall(f, SD-.03, WK-.05, .05, closed=True); seams(A, Line(f+f[:1]), SD+.05, WK-.15, .95, laps=(8.4,))
    wk = [(5.7, -14.55), (5.7, -10.7), (2.3, -10.7)]; q = mirror([(1.6, -14.55)]+wk[:2]); plate(A, q, WK, 'deck', .09)
    for s in (1, -1):
        lines_on(A, S_([(1.65, -14.47), (5.62, -14.47), (5.62, -10.78)], s), WK, h=.95, every=1.1); [knee(A, (s*2.5, z), (s*5.6, z), WK-.09, .95, .05, True, .12) for z in (-11.2, -12.7, -14.2)]
        for z in (-11.3,): A.push(T(s*2.57, SD+.1, z) @ RY(s*pi/2)); A.door(0, 0, 0, 'z+', .68, 1.55); A.pop()
        for a in (.35, .8, 1.25): x, z = 2.57*math.sin(a), -12.4-2.17*math.cos(a); A.push(T(s*x, 8.8, z) @ RY(s*(pi-a))); A.port(0, 0, 0, 'z+', .15); A.pop()
        # the little bowl by the mast's foot, its glasses
        x, z = s*2.45, -14.0; A.lathe([(.3, WK), (.3, 11.1), (.78, G3-.05), (.84, G3), (.84, G3+.95), (.79, G3+.95), (.79, G3+.03), (0, G3+.03)], x, 0, z, 'y', 30, 'grey'); [A.ring(.85, .022, x, v, z, 'y', 30, 5, 'grey') for v in (G3+.04, G3+.93)]; big_glasses(A, x, G3+.03, z, s*2.4, .1)
        ladderway(A, s*3.5, -10.6 if False else -15.0, SD, -13.2 if False else -16.6, SD, .5) if False else None
    A.lathe([(1.4, WK-.02), (1.4, WK+.08), (1.28, WK+.16), (1.28, 11.75), (1.36, 11.8), (1.36, 11.92), (1.28, 11.96), (1.28, 12.95), (1.2, 13.1), (.4, 13.2), (0, 13.21)], 0, 0, -13.9, 'y', 48, 'grey'); A.bolts(24, 1.34, 0, WK+.08, -13.9, r=.02); [A.ring(1.29, .02, 0, v, -13.9, 'y', 48, 5, 'grey') for v in (10.5, 11.2, 12.4)]
    for k in range(12): A.push(T(0, 0, -13.9) @ RY(2*pi*k/12)); strap(A, .07, 1.7, 0, 10.8, 1.27, .02); A.pop()
    for a in (pi, pi-.6, pi+.6, pi/2, -pi/2): A.push(T(0, 12.45, -13.9) @ RY(a)); A.box(.4, .28, .06, 0, 0, 1.28, .015, 'grey'); A.cube(.28, .17, .02, 0, 0, 1.32, 'glass'); A.cube(.44, .03, .15, 0, .19, 1.33, 'grey'); A.pop()
    A.lathe([(.2, 13.18), (.2, 13.4), (.3, 13.44), (.3, 13.56), (0, 13.62)], .3, 0, -14.1, 'y', 16, 'grey')


# ---- her masts ------------------------------------------------------------------------------------------------------------------------------------------------
FT0, FT1 = 14.37, 28.0                                                                  # the foot of the leg on her bridge, the stage at their head
fore_leg = lambda v: Vector((0, v, lerp(15.45, 13.55, (v-FT0)/(FT1-FT0)))); aft_leg = lambda s, v: Vector((s*lerp(3.95, .85, (v-SD)/(FT1-SD)), v, lerp(10.7, 12.1, (v-SD)/(FT1-SD))))
def foremast(out):
    """Her foremast, open work: one leg up from the platform abaft her bridge, two from her shelter deck astride the sweep of her uptake, struts with arched knees and crossed rods between; the bow fronted office
    half way up it, the stage at its head with the mattress that searched the sky, her other set's ladder up its back, a slanting yard out to either side."""
    M_ = P('Foremast'); out.append(M_); r3 = lambda v: (fore_leg(v), aft_leg(1, v), aft_leg(-1, v))
    M_.tube([fore_leg(FT0), fore_leg(FT1+.05)], .13, 14, 'grey'); [M_.tube([aft_leg(s, SD-.02), aft_leg(s, 18.0), aft_leg(s, FT1+.05)], .15, 14, 'grey') for s in (1, -1)]; [M_.lathe([(.36, 0), (.36, .07), (.22, .2)], *p, 'y', 18, 'grey') for p in (fore_leg(FT0), aft_leg(1, SD), aft_leg(-1, SD))]
    lv = (16.2, 18.7, 21.0, 22.85, 25.3, 27.0)
    def gus(a, b, d=.62):                                                                # the arched plate in the corner of a strut and a leg: a on the leg, along b, down the leg
        u = (b-a).normalized(); dn = Vector((0, -1, 0)); K = [a, a+u*d]+[a+u*(d*(1-math.sin(t)))+dn*(d*1.15*(1-math.cos(t))) for t in [pi/2*i/6 for i in range(1, 6)]]+[a+dn*d*1.15]; n = u.cross(dn).normalized()*.02; m = len(K); M_.add([tuple(k+n) for k in K]+[tuple(k-n) for k in K], [tuple(range(m)), tuple(range(m, 2*m))[::-1]]+[(i, m+i, m+(i+1) % m, (i+1) % m) for i in range(m)], 'grey')
    for i, v in enumerate(lv):
        T3 = r3(v)
        for a, b in ((0, 1), (1, 2), (2, 0)):
            p, q = T3[a], T3[b]
            if v < 17 and (a, b) == (1, 2): continue
            M_.rod(p, q, .07, 9, 'grey'); [gus(x, y) for x, y in ((p, q), (q, p))] if v > 17 else None
        if i:
            B3 = r3(lv[i-1])
            for a, b in ((0, 1), (1, 2), (2, 0)):
                if (i == 1 and (a, b) == (1, 2)) or i == 3: continue
                M_.rod(B3[a], T3[b], .028, 5, 'grey'); M_.rod(B3[b], T3[a], .028, 5, 'grey'); c = (B3[a]+T3[b]+B3[b]+T3[a])/4; M_.box(.2, .2, .03, *c, .0, 'grey')
        [M_.lathe([(.17, -.12), (.2, -.1), (.2, .1), (.17, .12)], *p, 'y', 14, 'grey') for p in T3]
    for s in (1, -1): M_.rod(aft_leg(s, SD+3.5), fore_leg(16.2), .028, 5, 'grey')
    # the office: its front a bow, a door aft, its ports; its lid a railed stage
    y0, y1 = 21.05, 22.85; o = [(.0, 15.0), (.95, 14.75), (1.5, 14.1), (1.62, 13.3), (1.62, 12.0)]; f = full(o[1:][::-1]); o_ = o[1:][::-1]; M_.wall(full(o_), y0, y1, .05, closed=True); plate(M_, outset(full(o_), .3, True), y1, 'deck', .08); M_.prism(full(o_), y0-.02, y0+.03, 'grey'); R_ = outset(full(o_), .26, True); lines_on(M_, R_+R_[:1], y1, h=.95, every=.85); seams(M_, Line(full(o_)), y0+.05, y1-.12, .8, laps=())
    for s in (1, -1): M_.push(T(s*1.65, 22.05, 12.9) @ RY(s*pi/2)); M_.port(0, 0, 0, 'z+', .15); M_.pop(); M_.push(T(s*1.27, 22.1, 14.45) @ RY(s*.75)); M_.port(0, 0, 0, 'z+', .15); M_.pop(); big_glasses(M_, s*1.3, y1, 13.6, s*1.1, .1)
    M_.push(T(0, y0+.1, 11.98) @ RY(pi)); M_.door(.7, 0, 0, 'z+', .56, 1.45); louvre(M_.push(T(-.6, .9, 0)) or M_, .6, .7); M_.pop(); M_.pop()
    # its head
    q = mirror([(1.0, 11.4), (1.55, 11.9), (1.55, 13.7), (1.0, 14.3)]); plate(M_, q, FT1, 'grey', .09); lines_on(M_, q+q[:1], FT1, h=.92, every=.85); [knee(M_, (s*.6, z), (s*1.5, z), FT1-.09, .7, .04, True, .08) for s in (1, -1) for z in (12.2, 13.3)]
    M_.lathe([(.5, 0), (.5, .08), (.34, .16), (.34, .75), (.55, .82), (.55, .92), (0, .92)], 0, FT1, 13.0, 'y', 26, 'grey'); fn.radar21(M_, 0, FT1+.92, 13.3, 3.0, 1.8, 0.0, False); M_.tube([(0, FT1-.1, 11.9), (0, 32.4, 11.75)], .07, 9, 'grey'); M_.lathe([(.1, 0), (.1, .06), (0, .14)], 0, 32.38, 11.75, 'y', 10, 'grey'); us.yard_on(M_, 31.2, 11.75, 1.2, .035, (.5, .9))
    fn.radar13(M_, 0, 22.1, 11.0, 3.9, pi); [M_.beam((0, v, 11.05), (0, v, 12.2 if v > 25 else 12.0), .06, .08, 'grey') for v in (22.7, 25.35)]
    for s in (1, -1):
        a, b = Vector((s*.5, 26.4, 12.0)), Vector((s*5.9, 28.6, 11.2)); p = lambda t: a+(b-a)*t; M_.tube([a, p(.5), b], .065, 9, 'grey'); M_.rod((s*.8, FT1, 12.0), tuple(p(.55)), .02, 5, 'rail'); [M_.lathe([(.02, 0), (.06, -.06), (.06, -.2), (0, -.25)], *(p(t)-Vector((0, .06, 0))), 'y', 8, 'dark') for t in (.35, .5, .65, .8, .97)]; M_.lathe([(.08, 0), (.1, .05), (.1, .2), (0, .27)], *(b+Vector((0, .05, 0))), 'y', 10, 'brass')
    for v in run_(P2_+.4, FT1-.1, .33): c = aft_leg(1, v); M_.tube([c+Vector((-.12, 0, -.1)), c+Vector((-.12, 0, -.3)), c+Vector((.2, 0, -.3)), c+Vector((.2, 0, -.08))], .014, 4, 'rail')
    M_.lathe([(.1, 0), (.13, .05), (.13, .26), (.07, .32), (0, .34)], 0, 25.36, 13.95, 'y', 14, 'brass'); M_.beam((0, 25.33, 13.7), (0, 25.33, 14.05), .16, .05, 'grey')


P2_ = mb.P2
def mainmast(out):
    """Her mainmast, close abaft her second uptake: a stout post that is her crane's king post as well, two legs raked aft to it, a ladder between them; the stages at its head, the yards crossed there, the pole; the
    long lattice jib lying aft over her aeroplanes."""
    M_ = P('Mainmast'); out.append(M_); b = WK; J = 24.4; M_.tube([(0, SD, PZ), (0, 26.4, PZ)], .37, 22, 'grey'); [M_.ring(.39, .03, 0, v, PZ, 'y', 24, 5, 'grey') for v in (10.6, 15.0, 17.4, 19.8, 22.2)]
    lg = lambda s, v: Vector((s*lerp(2.35, .4, (v-b)/(J-b)), v, lerp(LZ+.1, PZ+.55, (v-b)/(J-b))))
    for s in (1, -1): M_.tube([lg(s, b-.02), lg(s, J)], .2, 16, 'grey'); M_.lathe([(.44, 0), (.44, .08), (.28, .24)], *lg(s, b), 'y', 18, 'grey')
    lv = [12.6, 15.0, 17.3, 19.5, 21.6, 23.4]
    for i, v in enumerate(lv):
        M_.rod(lg(1, v), lg(-1, v), .07, 8, 'grey'); [M_.rod(lg(s, v), (0, v, PZ), .06, 8, 'grey') for s in (1, -1)]; [M_.lathe([(.23, -.1), (.25, -.08), (.25, .08), (.23, .1)], *lg(s, v), 'y', 14, 'grey') for s in (1, -1)]
        if i in (1, 3): z = lg(1, v).z; w = lg(1, v).x+.15; q = [(-w, z-.7), (w, z-.7), (w, z+.55), (-w, z+.55)]; plate(M_, q, v+.1, 'grey', .07, .035); lines_on(M_, [(w-.04, z-.65), (w-.04, z+.5), (-w+.04, z+.5), (-w+.04, z-.65)], v+.1, h=.9, every=.8); lamp60(M_, 0, v+.1, z+.15, 0) if i == 1 else None
    for v in run_(b+.3, 24.0, .33): z = lerp(LZ+.1, PZ+.55, (v-b)/(J-b))+.02; M_.tube([(-.2, v, z), (.2, v, z)], .016, 5, 'rail')
    for x in (-.2, .2): M_.tube([(x, b+.05, LZ+.12), (x, 24.1, PZ+.57)], .025, 5, 'grey')
    # her crosstrees: a stage carried forward on brackets, two arms aft, the ribbed housing for the crane's upper sheaves
    q = [(1.0, PZ-1.1), (1.4, PZ-.6), (1.4, PZ+1.5), (.6, PZ+2.9)]; o = mirror(q); plate(M_, o, J, 'grey', .08); lines_on(M_, o+o[:1], J, h=.95, every=.85); [knee(M_, (s*.4, PZ+e), (s*1.35, PZ+e), J-.08, .75, .04, True, .09) for s in (1, -1) for e in (-.5, .7)]; knee(M_, (0, PZ+.4), (0, PZ+2.8), J-.08, 1.2, .05, True, .12); big_glasses(M_, 0, J, PZ+2.2, 0, .1); lamp60(M_, .75, J, PZ+.9, .5)
    M_.box(1.05, 1.5, 1.25, 0, J+1.4, PZ-.1, .06, 'grey'); [M_.beam((s*.54, J+.7, PZ-.1+e), (s*.54, J+2.1, PZ-.1+e), .05, .05, 'grey') for s in (1, -1) for e in (-.4, 0, .4)]; [M_.lathe([(.34, -.04), (.34, .04), (.28, .04), (0, .02)], e, J+1.7, PZ-.85, 'x', 20, 'dark') for e in (-.3, -.1, .1, .3)]; [M_.beam((e, J+1.7, PZ-1.0), (e, J+1.7, PZ-.6), .04, .5, 'grey') for e in (-.42, .42)]
    y = 26.4; M_.lathe([(.4, y-.5), (.85, y-.12), (.9, y-.05), (.9, y), (0, y)], 0, 0, PZ, 'y', 28, 'grey'); lines_on(M_, ring_of(0, PZ, .85, .1, 2*pi-.1, 20), y, h=.85, wires=1, every=.8)
    pz = lambda v: PZ+.3-(v-26)*.05; us.pole(M_, (0, 25.6, pz(25.6)), (0, 36.6, pz(36.6)), table([(25, .15), (30, .1), (36.6, .045)]), 14); us.yard_on(M_, 32.6, pz(32.6)-.1, 2.4, .045, (.45, .7, .95)); us.yard_on(M_, 28.6, pz(28.6)-.1, 1.6, .04, (.6, .95)); M_.lathe([(.06, 0), (.06, .08), (0, .14)], 0, 36.58, pz(36.6), 'y', 10, 'grey'); [(M_.lathe([(.1, 0), (.13, .05), (.13, .26), (.07, .32), (0, .34)], 0, v, pz(v)+.45, 'y', 14, 'brass'), M_.beam((0, v-.03, pz(v)), (0, v-.03, pz(v)+.55), .16, .05, 'grey')) for v in (28.0, 31.4)]
    a, e = Vector((0, 27.6, pz(27.6)-.1)), Vector((0, 30.8, PZ-3.6)); M_.tube([a, e], .06, 9, 'grey'); M_.rod(e, (0, 34.4, pz(34.4)-.05), .012, 3, 'rail')
    for s in (1, -1): M_.beam((s*.3, J-.9, PZ), (s*3.0, J-.55, PZ-.2), .1, .16, 'grey'); M_.rod((s*.4, J-1.9, PZ), (s*2.2, J-.7, PZ-.1), .035, 6, 'grey'); M_.lathe([(.12, 0), (.12, .2), (.2, .24), (.2, .34), (0, .4)], s*2.85, J-.5, PZ-.2, 'y', 14, 'grey')
    for v in run_(27.0, 35.4, .38): z = pz(v); M_.tube([(-.15, v, z-.05), (-.15, v, z-.24), (.15, v, z-.24), (.15, v, z-.05)], .012, 4, 'rail')
    # the crane's jib, its heel on a sleeve that turns on the post
    M_.lathe([(.39, 13.45), (.62, 13.52), (.62, 14.6), (.39, 14.68)], 0, 0, PZ, 'y', 30, 'grey'); [M_.ring(.63, .03, 0, v, PZ, 'y', 30, 5, 'grey') for v in (13.62, 14.5)]; [M_.box(.16, .8, .8, q*.5, 14.05, PZ-.75, .04, 'grey') for q in (-1, 1)]; M_.rod((-.62, 14.05, PZ-.95), (.62, 14.05, PZ-.95), .07, 10, 'dark')
    k0, k1 = Vector((0, 14.05, PZ-.95)), Vector((0, 15.75, -34.2)); n = 28; sd = Vector((1, 0, 0)); u = (k1-k0).normalized(); up = Vector((0, 1, 0))-u*u.y; w = table([(0, .2), (5, .52), (18, .5), (n, .17)]); R_ = [[tuple(k0+(k1-k0)*(i/n)+sd*(p*w(i)*.95)+up*(q*w(i))) for p, q in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for i in range(n+1)]
    for k in range(4): M_.tube([r[k] for r in R_], .06, 7, 'grey')
    for i in range(n):
        for k in range(4): M_.rod(R_[i][k if (i+k) % 2 else (k+1) % 4], R_[i+1][(k+1) % 4 if (i+k) % 2 else k], .026, 5, 'grey'); M_.rod(R_[i][k], R_[i][(k+1) % 4], .026, 5, 'grey')
    e = k1; [M_.lathe([(.34, -.03), (.34, .03), (.27, .03), (0, .015)], q*.13, e.y+.02, e.z-.1, 'x', 20, 'dark') for q in (-1, 1)]; [M_.beam((q*.24, e.y, e.z+.4), (q*.24, e.y, e.z-.3), .04, .3, 'grey') for q in (-1, 1)]
    p = k0+(k1-k0)*.62; [M_.rod((q*.3, J+1.8, PZ-1.1), (q*.3, p.y+.5, p.z), .018, 4, 'rail') for q in (-1, 1)]; [M_.rod((q*.1, J+2.0, PZ-1.15), (q*.13, e.y+.3, e.z), .018, 4, 'rail') for q in (-1, 1)]; block(M_, 0, p.y+.75, p.z, .2, 'x', 1); fall(M_, (0, e.y-.35, e.z-.1), (0, e.y-2.1, e.z-.1), 4, .012, .15); fn.hook(M_, 0, e.y-2.3, e.z-.1, .9)
    # its winches on her shelter deck before the house
    for s in (1, -1): M_.push(T(s*5.0, SD, -16.0)); M_.box(1.0, .12, 1.5, 0, .06, 0, .02, 'grey'); M_.cyl(.3, .7, 0, .55, .2, 'x', 18, .02, 'dark'); [M_.lathe([(.42, -.03), (.42, .03), (0, .03)], q*.38, .55, .2, 'x', 20, 'grey') for q in (-1, 1)]; M_.box(.6, .6, .55, 0, .42, -.5, .05, 'grey'); M_.pop() if True else None


def rigging(out):
    w = P('Rigging'); out.append(w); mz = lambda v: PZ+.2-(v-26)*.05
    def aerial(A, B, sag=.8, n=14, ins=(.04, .96)):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .012, 4, 'rail')
        for t in ins:
            for d in (-.009, 0, .009): c = pt(t+d); w.lathe([(0, -.07), (.055, -.045), (.055, .045), (0, .07)], c[0], c[1], c[2], 'z', 7, 'dark')
    for s in (1, -1):
        aerial((s*5.8, 28.55, 11.2), (s*2.35, 32.6, mz(32.6)), .5); aerial((s*4.0, 27.85, 11.5), (s*1.55, 28.6, mz(28.6)), .5); aerial((s*2.35, 32.6, mz(32.6)), (s*1.9, SD+5.2, -58.0), 1.0) if False else None
        for t in (.35, .5, .65, .8, .95): p = Vector((s*(.5+5.4*t), 26.4+2.2*t-.3, 12.0-.8*t)); w.rod(tuple(p), (s*(3.5+.8*t), D4_+.95, 17.4+1.0*t), .01, 3, 'rail')
        w.rod((s*.4, 25.8, PZ), (s*8.8, SD+.02, -20.9 if False else -27.8), .013, 4, 'rail') if False else None; w.rod((s*.3, 30.0, mz(30)), (s*5.6, SD+.02, -17.3), .013, 4, 'rail')
    a, b = (0, 31.9, 11.8), (.3, SH_(100.1)+5.6, 99.9); w.tube([(.3*t, lerp(a[1], b[1], t)-3.4*t*(1-t), lerp(a[2], b[2], t)) for t in [i/8 for i in range(9)]], .012, 4, 'rail'); aerial((0, 32.2, 11.75), (0, 36.3, mz(36.3)), .6); a, b = (0, 36.3, mz(36.3)), (.28, U(0, -99.5)+5.4, -100.9); w.tube([(.28*t, lerp(a[1], b[1], t)-4.6*t*(1-t), lerp(a[2], b[2], t)) for t in [i/10 for i in range(11)]], .012, 4, 'rail')


D4_ = mb.D4
PARTS = [T_.underwater, T_.on_side, shelter, T_.tubes, T_.forecastle, barbettes]+mb.PARTS+[fore_guns, foremast, funnel_house, funnel, lamps, gun_platforms, after_house, boats, aircraft_deck, mainmast, T_.quarterdeck, rigging]
