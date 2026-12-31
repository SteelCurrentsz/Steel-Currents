"""Steel Currents: Naval Battles. The B-65, the super cruiser Japan's designers drew in 1941 to lead her night squadrons through
the American line: nine 31 cm in three triples, twelve 10 cm in six twin shields, a closed tower, one great raked funnel, a
catapult amidships. Two were asked for in 1942 and dropped after Midway.

The published figures of the design give her length, her breadth, her guns and how they stood; the rest is worked out from the
Yamato's class, whose office and whose years were the same, and from pictures of detailed models of her. Her weather deck is
read out of musashi42.py with its places drawn in to her length; her tower is b65_bridge.py. Metres: x to port, z ahead of her
middle, y over her waterline."""
import os, re, types
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'musashi42.py'); _s = open(_p).read()
def _r(a, b, n=1):
    global _s; assert _s.count(a) == n, (_s.count(a), a); _s = _s.replace(a, b)
NUM = r'(?<![\w.])-?\d+\.\d+|(?<![\w.])-?\d\d+(?![\w.])'
def _fit(name):
    """One of the Musashi's makers brought in to her size: what is along her by the length, what is across her by the breadth."""
    global _s; i = _s.index(f'\ndef {name}('); j = _s.index('\n\n\n', i+5); f = lambda v: v*240/263 if abs(v) > 17 else v*.72 if abs(v) >= 5 else v
    _s = _s[:i]+re.sub(NUM, lambda m: (lambda v: m[0] if f(v) == v else f'{f(v):.2f}' if '.' in m[0] else str(round(f(v))))(float(m[0])), _s[i:j])+_s[j:]
_r('from musashi_lines import', 'from b65_lines import'); _r("TT = [(53.2, 8.0), (30.5, 11.95), (-63.5, 9.4)]", "TT = [(61.6, 7.25), (45.0, 10.05), (-56.6, 8.1)]")
_r("(z, y1), r = TT[i], 7.3", "(z, y1), r = TT[i], 5.25"); _r("fr(129.8), fr(120.0)", "fr(130.8), fr(130.0)"); _r("for z in (101.2, 1.1" if False else "((101.2, 1.1, 1.6), (119.4, .9, 1.1), (86.2, 1.2, 1.7), (76.4, 1.1, 1.6), (64.6, 1.1, 1.6))", "((101.2, 1.1, 1.6), (119.4, .9, 1.1), (90.2, 1.2, 1.7), (84.4, 1.1, 1.6))")
_r("K_.davit_boat(F, sg, fr(70.6), True, 9.0, -.35); K_.davit_boat(F, sg, fr(21.0), True, 9.0, -.35)", 'K_.davit_boat(F, sg, fr(-22.0*263/240), True, 9.0, -.35)'); _r("((92.0, 10.2, 8.5, .75), (68.4, 13.8, 9.5, 1.15))", "((94.0, 10.2, 8.5, .75), (88.4, 13.8, 9.5, 1.05))"); _r("(74.8, 7.2, .46, 1.2), (71.4, 3.0, .36, 1.0)", "(76.8, 10.2, .46, 1.1)"); _r("(39.2, 9.8, .44, 1.15)", "(41.2, 13.2, .4, 1.1)"); _r("(80.8, 4.0, .4, 1.05)", "(83.6, 4.4, .4, 1.05)")
_r("(13.0, 33.8, .95, 1.4)", "(13.6, 33.8, .95, 1.4)"); _r("(10.6, 25.6, pi/2)", "(14.2, 36.6, pi/2)"); _r("us.paravane(F, sg*13.0, U(13, 57)+.5, 58.0, pi)", "us.paravane(F, sg*13.6, U(13, 57)+.5, 58.0, pi)"); _r("raft_flat(F, sg*10.4, U(10.4, 24)+.24, 29.4, 1.5, 2.9, .18); ", ''); _r("(3.4, 89.6, 1.1, 1.6), (8.4, 78.8, .95, 1.4), (11.8, 66.4, .95, 1.4)", "(3.4, 91.6, 1.1, 1.6), (10.4, 78.8, .95, 1.4), (12.6, 66.4, .95, 1.4)"); _r("cowl(F, sg*9.0, U(9, 82.6), 82.6, 0, .34, 1.8)", "cowl(F, sg*9.0, U(6, 80.6), 87.6, 0, .34, 1.7)"); _r("cowl(F, sg*11.6, U(11.6, 40), 40.4", "cowl(F, sg*14.0, U(14, 36), 37.0"); _r("(58.8, 14.4, .4, 1.1)", "(63.4, 14.4, .4, 1.1)"); _r("(12.2, 52.0, 1.0, 1.5)", "(13.8, 52.0, .95, 1.4)"); _r("x, z in ((13.6, 62.6), (12.4, 44.2), (13.2, 27.4))", "x, z in ((13.8, 46.2),)")
_r("[(v-T0, F0-L.stem(v/FT)) for v in (8.6, 9.8, 10.4, 11.6, 13, 14.6, 16.2, 17.8, 19.2, 20.2)]", "[(v_-T0, F0-L.stem(v_/FT)) for v_ in [lerp(T0-1.6, T0+(L.upper_y(F0)), k_/9) for k_ in range(10)]]"); _r("v = 7.7; z = F0-L.stem((v+T0)/FT)+.1", "v = 6.6*1.0; z = F0-L.stem((v+T0)/FT)+.1"); _r("one_anchor(F, sg, 117.4, 6.3)", "one_anchor(F, sg, 118.4, 4.99, 1.3)")
for n in ('on_side', 'forecastle', 'fantail'): _fit(n)
_r('tuple(range(17))[::-1]', 'tuple(range(19))[::-1]'); _s = _s.replace('v = 4.75*1.0', 'v = 6.3')                                                 # her crest
_i = _s.index('\ndef underwater('); _j = _s.index('\n\n\n', _i); _s = _s[:_i]+'''
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K_.screws(K, [q(6.8, -60.0, -5.6, 7.3, -84.0, -5.7, ((-81.8, 5.0, 7.7), (-72.0, 6.1, 7.9)), 8.0), q(2.7, -71.0, -6.4, 2.8, -94.6, -5.9, ((-92.4, .8, 3.1),), 9.0)])
    rudder(K, [(-8.6, -99.8), (-7.1, -99.2), (-5.1, -98.9), (-2.9, -99.3)], [(-8.5, -105.2), (-5.4, -106.3), (-2.8, -105.9)], 1.0); K.lathe([(.55, -4.1), (.55, -1.9)], 0, 0, -101.2, 'y', 22, 'hull')
    rudder(K, [(-8.5, -84.5), (-7.1, -84.1), (-5.3, -84.0)], [(-8.4, -88.0), (-6.8, -88.5), (-5.3, -88.3)], .7); K.lathe([(.4, -6.3), (.4, -4.7)], 0, 0, -85.6, 'y', 20, 'hull')
    bilge_keel(K, L, -44, 31, y=lambda z: -7.2+.45*((z+6)/38)**2, d=.9)'''+_s[_j:]
_i = _s.index('\nHAG = ['); _j = _s.index('\nLAMPS = []'); _s = _s[:_i]+"\nHAG = []; A3 = []; S15 = []\nSEATS = []"+_s[_j:]; _r('S15 = [(0, 15.9, 14.6, 0), (0, 12.7, -47.0, pi), (12.0, 9.4, -19.5, 0), (-12.0, 9.4, -19.5, 0)]\n', '')
_r("barbette(F, 0, FC(48.55)); barbette(F, 1, FC(27.83))", "barbette(F, 0, FC(61.6)); barbette(F, 1, FC(45.0))"); _r("K_.lines(F, fr(60.77" if False else "'grey', RY(a))\n", "'grey', RY(a))\n")
_r('recess_cut(H); ', 'recess_cut(H); '); _r('REC = (-97.0, -116.5)', 'REC = (-88.6, -106.2)'); _r("'grey' if z > 92 or z < -78 else 'wood'", "'grey' if z > 86 or z < -70 else 'wood'")
_r("houses_, waist, tower_foot, tower, compass_bridge, tower_head, funnel, lamps, after_tower, mainmast, boats, aircraft_deck, fantail, rigging)", "house, bb.tower_, funnel_, waist, planes, after_, mainmast, boats, afterdeck, fantail, rigging)")
_r("crease_by={'t46': 32, 't155': 34, 'h127s': 34, 'aa25ts': 34}", "crease_by={'t31': 32, 't100s': 34, 'aa25t': 34}"); _r("us.lattice_crane(F, 0, y(0, -115.17)-.02, -115.17, 0, 8.28, 9.36) if False else crane(F, 0, y(0, -114.8), -114.8)" if 'y(0, -114.80)-.02' not in _s else 'zzz', 'pass') if False else None
_M = types.ModuleType('musashi_for_b65'); _M.__file__ = _p; exec(compile(_s, _p, 'exec'), _M.__dict__)
globals().update({k: v for k, v in _M.__dict__.items() if not k.startswith('__')})
import b65_bridge as bb, yumihari as yu, fine as fn, math
import mutsu_bridge as mb
from mutsu_bridge import *
from kongo_bridge import seamed
from ise import run_, seabee
U, KINDS, SEATS, LAMPS, tread = _M.U, _M.KINDS, _M.SEATS, _M.LAMPS, fn.tread

# ---- her 31 cm triple: the Yamato's house brought down to a cruiser's, thinner in the wall and quicker to turn ----------------------------------------
H31 = dict(ty=1.45, tz=2.35, H=2.95, gx=2.2, guns=(-2.2, 0, 2.2), port=.68, roller=4.95, foot=[(3.55, 5.3), (4.8, 2.4), (4.95, -1.0), (4.65, -5.0), (3.4, -7.2)], head=[(3.1, 3.75), (3.95, 1.85), (4.05, -1.2), (3.8, -4.9), (2.95, -7.0)],
           straps=((0, (.3, .72)), (1, (.33, .67)), (2, (.25, .5, .75)), (3, (.5,))), sight=(1, .2), cap=(1, .6), slit=(2, .18), rungs=(2, .52), grab=2, door=2.1, hood=(3.2, 1.0), vents=((-1.7, 3.15, .28), (-3.7, 3.0, .28), (.3, 1.1, .22)), lid=-2.5,
           rail=[(3.8, 1.2), (3.9, -1.5), (3.65, -4.6), (2.85, -6.7)], butts=((1.2, 3.7), (-1.2, 3.8), (-3.4, 3.7), (-5.4, 3.4)), mid=1.6, aa=(-4.35, -.95, 3.85), rf=(-6.6, -.72, 5.3), cap2=-5.0,
           gun=[(0, 1.7), (.6, 1.7), (.6, 3.2), (.55, 3.3), (.55, 5.4), (.48, 5.55), (.47, 7.6), (.41, 7.75), (.33, 11.0), (.275, 13.4), (.275, 13.55), (.315, 13.75), (.315, 13.95), (.295, 14.0), (.175, 14.0), (.166, 13.8), (.166, 12.8), (0, 12.8)],
           hoops=((3.26, .58), (5.48, .515), (7.68, .455), (9.6, .37)))
def turret31(b, g): return jn.gunhouse(b, g, H31, True)
KINDS['t31'] = (turret31, 3)

R1 = 9.9                                                                              # the roof of her long house
HAX = [(9.5, 21.6), (9.5, 9.4), (9.5, -3.4)]                                             # her 10 cm
A3 = [(0, None, 87.6, 0), (6.3, None, 76.0, .3), (8.9, None, 51.6, .8), (8.3, None, 36.4, 1.0), (4.6, R1, -8.0, 1.57) if False else (5.9, 13.0, 3.6, 1.57), (9.9, None, -43.4, 1.9), (7.6, None, -70.4, 2.6), (5.2, None, -99.6, 2.4)]
SEATS[:] = [('t31', f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (z, v) in enumerate(TT)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z) in enumerate(HAX): SEATS.append(('t100s', f'Ten_{s}{i+1}', sg*x, U(x, z)+.6, z, sg*(1.35 if i < 2 else 1.75)))
    for i, (x, v, z, a) in enumerate(A3):
        if x or sg > 0: SEATS.append(('aa25t', f'Light25_{s}{i+1}', sg*x, (U(x, z)+.05 if v is None else v+.03), z, sg*a))
SEATS.append(('aa25t', 'Light25_Prow', 0, bb.GP_[1]+bb.DY+.03, bb.GP_[2]+bb.Z0, 0)); ATZ = -39.4; SEATS.append(('aa25t', 'Light25_After', 0, 17.23, ATZ+6.1, 0))
SHEET = {'main': ['t31'], 'sec': ['t100s'], 'aa': [
    ('aa25t', '25 mm Type 96 triple', 25, .16, 3000, 'aa', (-.175, 1.396), ['Her seventeen triple 25 mm Type 96: along her decks from bow to stern, on her tower\'s prow,', 'either side of her funnel and before her after control.'])]}
FIT = dict(seed=83, dense=1.25, bridges=('Tower_Foot', 'Tower', 'Compass_Bridge', 'Fighting_Bridge', 'Tower_Top', 'After_Control'))
VIEWS = {'bow': ((-80, 30, 186), (0, 8, 44), 32), 'quarter': ((84, 36, -186), (0, 6, -36), 32), 'port': ((300, 18, 0), (0, 12, 0), 46), 'stbd': ((-300, 18, 0), (0, 12, 0), 46), 'top': ((0, 310, 0), (0, 0, .01), 45), 'tower': ((-34, 26, 66), (0, 19, 22), 44), 'mid': ((46, 28, -22), (0, 13, 4), 48), 'midb': ((-46, 24, 26), (0, 11, -10), 48),
         'after': ((-30, 28, -76), (0, 13, -38), 44), 'afterf': ((28, 26, -8), (0, 14, -36), 46), 'fcsl': ((26, 20, 122), (0, 6, 80), 44), 'turrets': ((24, 22, 86), (0, 9, 50), 42), 'stern': ((-32, 16, -148), (0, 4, -104), 40), 'under': ((-46, -16, -136), (0, -4, -88), 34), 'ahead': ((0, 14, 150), (0, 17, 0), 26), 'gunaft': ((26, 20, -92), (0, 7, -56), 44)}


LHO = [(1.6, -45.6), (3.4, -45.2), (4.4, -43.4), (5.2, -34.0), (6.0, -20.0), (6.3, -6.0), (6.3, 14.0), (6.0, 27.0), (5.0, 32.6), (3.2, 34.6), (0, 35.0)]
def house(out):
    """One long house a storey high from her tower to her after control, everything amidships standing on its roof."""
    A = P('Long_House'); A.crease = 32; out.append(A); o = [LHO[0]]+rnd(LHO, 1)[1:-1]+[LHO[-1]]; f = mirror(o); y0 = lambda x, z: U(x, z)-.06; A.prism(f, y0, R1-.05, 'grey', top=False, bottom=False); mb.deckp(A, [(0, o[0][1])]+[(x+.12, z) for x, z in o[:-1]]+[(0, o[-1][1]+.12)], R1, .1, .64); [A.tube([(x*1.003, v(x, z), z) for x, z in f], r, 5, 'grey', closed=True) for v, r in ((lambda x, z: U(x, z)+.1, .05), (lambda x, z: 9.3, .024))]; L0 = Line(o)
    for s in (1, -1):
        L_ = Line(S_(o, s)); g = lambda t: t if s > 0 else L_.L-t
        for k, t in enumerate(run_(1.2, L_.L-1.0, 1.55)):
            m = L_.frame(g(t), 0, .02); b = U(*[abs(m.translation.x), m.translation.z]); A.push(m)
            (louvre(A, 1.0, .8, x=0, y=b+1.75) if False else A.port(0, b+1.7, 0, 'z+', .16)) if k % 6 not in (3,) else A.door(0, b+.1, 0, 'z+', .72, 1.64); A.pop()
            if k % 5 == 2: A.push(L_.frame(g(t+.78), b+1.75, .02)); louvre(A, .8, .7); A.pop()
            A.push(L_.frame(g(t+.75), 0, 0)); strap(A, .1, R1-b-.3, 0, (R1+b)/2, 0, .02) if k % 2 else None; A.pop()
        for t in (8.0, 26.0, 44.0, 63.0): m = L_.frame(g(t), 0, 0); b = U(abs(m.translation.x), m.translation.z); A.push(m); A.rungs(0, b+.3, R1+.05, .02, 'z+', .42, .33, .13); A.pop(); steam(A, [tuple(L_.frame(g(t+2.6), y, .13) @ Vector((0, 0, 0))) for y in (b, R1-.1)], .08, .1, 1.2)
        q = [p for p in o if p[1] < 17.4]; lines_on(A, S_([(x-.05, z) for x, z in q], s), R1, every=1.35); lines_on(A, S_([(x-.05, z) for x, z in o if p_(z)], s), R1, every=1.35) if False else None
        A.stairs((s*8.0, U(8, -14), -15.4), (s*6.4, R1, -12.4), .75) if False else A.stairs((s*6.95, U(7, -26), -27.6), (s*6.0, R1, -24.0), .7)
        for x, z, r, h in ((4.6, -23.4, .36, 1.0), (5.2, -13.2, .36, 1.0), (4.4, -31.4, .34, .95), (5.3, 13.6, .34, .95)): mushroom(A, s*x, R1, z, r, h)
        for z in (-17.4, -28.6): A.locker(s*5.2, R1, z, 1.1, .85, .55, s*pi/2, 'grey')
        cowl(A, s*5.2, R1, 11.2, 0, .32, 1.7); hosereel(A, s*5.4, R1, -10.0, s*pi/2, .42, .66)


def funnel_(out):
    """One great funnel for her eight boilers, raked aft: the Musashi's way of building one, slighter; a platform round it for two lamps and a pair of triple 25 mm on drums before it."""
    import musashi_bridge as mu
    B = []; mu.funnel(B); k = .84; f = lambda x, y, z: (x*k, R1+(y-16.6)*k, 6.2+(z+20.4)*k)
    def back(q):
        if isinstance(q, (tuple, list)): return f(*q) if len(q) == 3 and all(isinstance(v, (int, float)) for v in q) else type(q)(back(v) for v in q)
        return q
    for p in B: p.V = [f(*v) for v in p.V]; p.rec = [(r[0], *map(back, r[1:])) for r in p.rec]
    out += B; A = P('Funnel_Stands'); A.crease = 34; out.append(A)
    yu.plinth(A, [(1.5, -.4), (3.4, .2), (4.3, 1.8), (4.4, 9.6), (3.6, 12.0), (1.5, 12.8)], R1+.9)
    for s in (1, -1):
        x, v, z = 5.9, 13.0, 3.6; A.lathe([(1.2, R1), (1.2, R1+.1), (1.05, R1+.18), (1.0, v-1.1), (1.3, v-.7), (1.95, v-.12), (2.0, v-.06), (2.0, v), (0, v)], s*x, 0, z, 'y', 48, 'grey'); A.lathe([(1.1, 0), (1.1, .05), (1.0, .06), (0, .06)], s*x, v-.02, z, 'y', 32, 'grey'); screen(A, ring_of(s*x, z, 1.95, *((-1.0, pi+1.0) if s > 0 else (pi-1.0, 2*pi+1.0)), 26), v-.05, v+1.05, .8, plates=True); lockers(A, s*x, v, z, 1.95, 3, (-.4 if s > 0 else pi-.4), (pi-1.2 if s > 0 else 2*pi-1.2), .5, .45); A.push(T(s*x, 0, z) @ RY(-s*2.0)); A.rungs(0, R1+.3, v+.05, 1.03, 'z+', .4, .33, .13); A.pop(); [A.beam((s*3.6, R1+w, z+e), (s*(x-.9), v-.4-.0*w, z+e), .12, .2, 'grey') for w, e in ((2.6, .5), (2.6, -.5))]
        x, v, z = 5.0, 15.4, 8.6; A.lathe([(.7, R1), (.6, R1+.3), (.6, v-1.0), (1.05, v-.14), (1.12, v-.08), (1.12, v), (0, v)], s*x, 0, z, 'y', 36, 'grey'); shield(A, ring_of(s*x, z, 1.1, 0, 2*pi, 22)[:-1], v-.05, v+.42, closed=True, every=.9); LAMPS.append(('sl_jpn110', s*x, v+.02, z, s)); A.beam((s*3.0, v-1.3, z), (s*(x-.4), v-1.3, z), .22, .3, 'grey'); A.rungs(s*(x+.61), R1+.3, v-.9, z, 'x+' if s > 0 else 'x-', .36, .33, .11)


def waist(out):
    A = P('Gun_Stands'); A.crease = 34; out.append(A)
    for i in (0, 1): pass
    barbette(A, 2, FC(-56.6))
    for s in (1, -1):
        for x, z in HAX: b = U(x, z); A.lathe([(2.72, b-.12), (2.72, b+.1), (2.58, b+.2), (2.58, b+.48), (2.68, b+.53), (2.68, b+.6), (0, b+.6)], s*x, 0, z, 'y', 56, 'grey'); A.bolts(32, 2.65, s*x, b+.1, z, r=.024)
        for z in (15.6, 3.2): A.locker(s*8.8, U(9, z), z, 1.2, .85, .6, s*pi/2, 'grey'); A.locker(s*10.2, U(10, z), z, 1.2, .85, .6, s*pi/2, 'grey')
        for i, (x, v, z, a) in enumerate(A3):
            if v is not None or (not x and s < 0): continue
            v = U(x, z); r = 1.98; A.lathe([(1.15, -.02), (1.15, .05), (1.05, .07), (0, .07)], s*x, v, z, 'y', 36, 'grey'); c = (s*a if x else 0)+pi; screen(A, ring_of(s*x, z, r, c+.55, c+2*pi-.55, 26), v-.05, v+1.0, .85, plates=True); [A.locker(s*x+math.sin(c+e)*1.6, v, z+math.cos(c+e)*1.6, .7, .55, .42, c+e, 'grey') for e in (-1.2, 1.2)]
        for x, z, r, h in ((11.2, 15.4, .36, 1.0), (11.4, 3.0, .36, 1.0), (10.6, -9.8, .4, 1.1), (8.6, -14.4, .34, .95), (10.8, -20.6, .36, 1.0), (9.4, -33.0, .4, 1.1), (6.6, -47.6, .36, 1.0), (9.8, -50.4, .36, 1.0), (8.8, -64.0, .4, 1.05), (4.2, -68.0, .36, 1.0)): mushroom(A, s*x, U(x, z), z, r, h)
        cowl(A, s*8.4, U(8.4, -36.4), -36.4, pi, .34, 1.8); cowl(A, s*6.4, U(6.4, -66.6), -66.6, pi, .32, 1.7); hosereel(A, s*10.6, U(10.6, -12.6), -12.6, s*pi/2, .44, .7); hosereel(A, s*9.2, U(9.2, -54), -54.6, s*pi/2, .44, .7); [hatch(A, s*x, U(x, z), z, .95, 1.4) for x, z in ((8.0, -10.4), (8.2, -40.0), (7.6, -61.8), (8.4, 28.8))]; raft_flat(A, s*10.4, U(10, 28)+.24, 27.6, 1.5, 2.8, .18); raft_flat(A, s*10.4, U(10, -28)+.24, -29.8, 1.5, 2.8, .18)
    K_.lines(A, fr(16.0), fr(-70.0), 1.8); K_.gear(A, tuple(fr(z) for z in (26.0, -9.0, -34.0, -60.6)), tuple(fr(z) for z in (31.0, -14.0, -48.0)), (), nets=(), rafts=())


CATP = (0, 11.3, -19.6)
def planes(out):
    """Her catapult's column amidships on the house, the raised platform before it where her aeroplanes stood on their trolleys, its rails, the crane at her mast's foot (mainmast)."""
    A = P('Aircraft_Deck'); A.crease = 34; out.append(A); x, h, z = CATP; b = R1; h -= b; A.lathe([(2.2, -.02), (2.2, .08), (1.65, .1), (1.6, .2), (1.45, .28), (1.4, h-.3), (1.55, h-.2), (1.55, h), (0, h)], x, b, z, 'y', 48, 'grey'); A.bolts(30, 1.95, x, b+.08, z, r=.026)
    q = [(1.0, -7.6), (6.6, -7.4), (7.4, -6.2), (7.2, -1.6), (4.6, -.7), (1.0, -.7)]; y = 11.6; f = mirror(q); mb.deckp(A, [(0, -7.6)]+q+[(0, -.7)], y, .1, .62); [A.beam((-6.8, y-.32, z_), (6.8, y-.32, z_), .1, .36, 'grey') for z_ in (-6.4, -4.1, -1.8)]; [A.rod((s*6.6, y-.2, z_), (s*6.35, R1-.6, z_), .09, 9, 'grey') for s in (1, -1) for z_ in (-6.4, -1.8)]; [A.tube([(s*a, R1, z_), (s*a, y-.4, z_)], .1, 10, 'grey') for s in (1, -1) for a in (2.2, 4.8) for z_ in (-6.6, -4.1, -1.6)]
    for s in (1, -1):
        for e in (-.5, .5): A.tube([(s*3.6+e, y+.05, -7.4), (s*3.6+e, y+.05, -.9)], .045, 4, 'dark'); A.tube([(-6.8, y+.05, -4.1+e), (6.8, y+.05, -4.1+e)], .045, 4, 'dark') if s > 0 else None
        A.lathe([(1.35, 0), (1.35, .06), (1.2, .09), (0, .09)], s*3.6, y, -4.1, 'y', 44, 'grey'); lines_on(A, S_([(6.5, -7.3), (7.25, -6.2), (7.1, -1.7), (4.6, -.85)], s), y, every=1.1); A.stairs((s*6.0, R1, -10.6), (s*6.0, y, -7.5), .6)
        for e in (-.5, .5): A.tube([(s*4.4+e, R1+.05, z_) for z_ in (-28.4, -10.0)], .045, 4, 'dark')
        A.lathe([(1.35, 0), (1.35, .06), (1.2, .09), (0, .09)], s*4.4, R1, -19.6, 'y', 44, 'grey')


def after_(out):
    """Her after control: the Musashi's after tower a little slighter, on the end of the long house, a triple 25 mm on a prow before it."""
    B = []; _M.after_tower(B); k = .88; y0 = _M.D1; f = lambda x, y, z: (x*k, R1+(y-y0)*k, ATZ+(z-_M.AZ)*k)
    def back(q):
        if isinstance(q, (tuple, list)): return f(*q) if len(q) == 3 and all(isinstance(v, (int, float)) for v in q) else type(q)(back(v) for v in q)
        return q
    for p in B: p.V = [f(*v) for v in p.V]; p.rec = [(r[0], *map(back, r[1:])) for r in p.rec]; p.name = p.name if p.name != 'After_Tower' else 'After_Control'
    out += B; A = P('After_Prow'); A.crease = 32; out.append(A); y, z = 17.2, ATZ+6.1; q = [(2.0, ATZ+1.6), (2.3, z-1.2), (2.2, z+.6), (1.3, z+1.9), (0, z+2.2)]; o = [q[0]]+rnd(q, 1)[1:]; g = whole(o); A.prism(g, y-.12, y-.002, 'grey', top=False); A.prism(g, y-.002, y, 'deck', bottom=False); A.tube([(x, y-.06, w) for x, w in g], .06, 6, 'grey'); bulwark(A, o, y, 1.0, closed=False); A.lathe([(1.1, 0), (1.1, .05), (1.0, .06), (0, .06)], 0, y-.02, z, 'y', 32, 'grey')
    A.lathe([(1.5, R1), (1.5, R1+.1), (1.35, R1+.2), (1.3, y-1.2), (1.9, y-.12), (0, y-.12)], 0, 0, z, 'y', 44, 'grey'); [A.ring(1.36, .025, 0, v, z, 'y', 44, 5, 'grey') for v in (12.4, 14.6)]; A.push(T(0, R1+.1, z+1.36)); A.door(0, 0, 0, 'z+', .66, 1.6); A.pop(); A.push(T(0, 0, z) @ RY(1.2)); A.rungs(0, R1+.3, y-.2, 1.34, 'z+', .42, .33, .13); A.pop()


MZ = -31.0
def mainmast(out):
    """A tall pole on the house before her after control and two legs raking forward from it, a lattice between them low down that her crane is hinged on, platforms, her yards, the ladder of a search aerial up its after side."""
    A = P('Mainmast'); A.crease = 34; out.append(A); f, h = Vector((0, R1, MZ)), Vector((0, 41.0, MZ-.8)); us.pole(A, tuple(f), tuple(h), table([(R1, .42), (24, .34), (33, .2), (41.0, .09)]), 18); on = lambda y: f.lerp(h, (y-f.y)/(h.y-f.y)); A.lathe([(.8, R1), (.8, R1+.1), (.5, R1+.3), (.45, R1+.7)], 0, 0, MZ, 'y', 24, 'grey')
    legs = {s: (Vector((s*2.7, R1, MZ+3.6)), on(27.4)) for s in (1, -1)}
    for s, (a, b) in legs.items():
        A.tube([tuple(a), tuple(b)], .22, 16, 'grey'); A.lathe([(.6, 0), (.6, .08), (.35, .3)], a.x, a.y, a.z, 'y', 20, 'grey')
        for t in (.12, .25, .38, .52, .68): A.rod(tuple(a.lerp(b, t)), tuple(on(lerp(R1, 27.4, t))), .06, 8, 'grey')
        for t, u in ((0, .12), (.12, .25), (.25, .38), (.38, .52)): A.rod(tuple(a.lerp(b, t)), tuple(on(lerp(R1, 27.4, u))), .045, 7, 'grey')
        for t in run_(.02, .97, .019): c = a.lerp(b, t); A.tube([(c.x+s*.2, c.y, c.z-.17), (c.x+s*.33, c.y, c.z-.17), (c.x+s*.33, c.y, c.z+.17), (c.x+s*.2, c.y, c.z+.17)], .014, 4, 'rail')
    for t in (.12, .25, .38, .52, .68): A.rod(tuple(legs[1][0].lerp(legs[1][1], t)), tuple(legs[-1][0].lerp(legs[-1][1], t)), .06, 8, 'grey')
    for t, u in ((0, .12), (.12, .25), (.25, .38)): [A.rod(tuple(legs[s][0].lerp(legs[s][1], t)), tuple(legs[-s][0].lerp(legs[-s][1], u)), .045, 7, 'grey') for s in (1, -1)]
    for y, w in ((21.4, 1.5), (28.4, 1.3)): c = on(y); q = [(.3, c.z-w), (w*.8, c.z-w*.9), (w, c.z-.2), (w*.8, c.z+w*.8), (.3, c.z+w)]; mb.deckp(A, q, y, .09, .5); lines_on(A, [(x*.95, z) for x, z in mirror(q)]+[(q[0][0]*.95, q[0][1])], y, every=.8); [A.rod((s*w*.75, y-.08, c.z-.4), (s*.25, y-1.9, on(y-1.9).z), .05, 7, 'grey') for s in (1, -1)]
    lamp60(A, .0, 21.4, on(21.4).z-1.0, pi); c = on(33.4); ladder13(A, 0, 31.0, c.z-.9, 4.4, 1.0, pi); [A.beam((0, v, c.z-.1), (0, v, c.z-.85), .08, .08, 'grey') for v in (31.6, 34.8)]
    us.yard_on(A, 30.2, on(30.2).z, 4.6, .09, (.25, .45, .65, .85, .96)); us.yard_on(A, 37.6, on(37.6).z, 2.6, .06, (.45, .9)); A.beam((0, 29.6, on(29.6).z), (0, 32.2, on(29.6).z-3.6), .09, .1, 'grey')
    a, b = Vector((0, 21.6, MZ+2.5)), Vector((0, 33.6, MZ+11.6)); n = 14; d = (b-a).normalized(); v = Vector((1, 0, 0)); w = d.cross(v)                  # the crane's jib, topped up clear over the catapult, its falls
    R_ = [[a.lerp(b, i/n)+(v*e+w*g)*(.12+.34*math.sin(pi*max(.06, i/n)**.8)) for e, g in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for i in range(n+1)]; [A.tube([tuple(q[k]) for q in R_], .055, 7, 'grey') for k in range(4)]; A.lathe([(.4, -.5), (.4, .5)], 0, 21.6, MZ+2.35, 'x', 20, 'grey')
    for i in range(n):
        for k in range(4): A.rod(tuple(R_[i][k]), tuple(R_[i+1][(k+1) % 4]), .026, 4, 'grey'); A.rod(tuple(R_[i][k]), tuple(R_[i][(k+1) % 4]), .026, 4, 'grey')
    for t in (.6, 1.0): A.rod(tuple(a.lerp(b, t)), tuple(on(36.0)), .018, 4, 'rail')
    A.rod(tuple(b), (0, 24.4, b.z), .015, 4, 'rail'); fn.hook(A, 0, 24.0, b.z)


def boats(out):
    A = P('Boats'); out.append(A)
    for s in (1, -1): x, z = 8.6, -21.0; v = U(x, z); fn.chocks(A, s*x, v, z, 11.0, 2.7, 1.45, 0, .5); (fn.motor_boat(A, s*x, v+.5, z, 0, 11.0, 2.7, 1.45) if s > 0 else seabee(A, s*x, v+.5, z, 11.0, 2.7, 1.45))


def afterdeck(out):
    A = P('Afterdeck'); A.crease = 34; out.append(A); y = lambda x, z: U(x, z)
    for s in (1, -1):
        for x, z, r, h in ((8.2, -76.6, .36, 1.0), (6.0, -82.8, .4, 1.05), (7.0, -92.0, .32, .9), (3.0, -95.4, .34, .95), (4.6, -106.4, .3, .85), (2.2, -78.4, .4, 1.05)): mushroom(A, s*x, y(x, z), z, r, h)
        hatch(A, s*4.4, y(4.4, -75.4), -75.4, .95, 1.4); hatch(A, s*5.4, y(5.4, -88.0), -88.0, .95, 1.4); hosereel(A, s*7.6, y(7.6, -86), -86.0, s*pi/2, .42, .66); A.box(1.4, .9, .7, s*7.8, y(7.8, -80)+.45, -80.0, .05, 'grey', RY(pi/2)); cowl(A, s*5.0, y(5, -91), -91.0, pi, .3, 1.6)
        lines_on(A, side([(ME(z)-.12, z) for z in run_(-110.4, -70.6, 3.2)], s), lambda x, z: y(x, z)-.01, every=1.8)
    for z, w, l in ((-73.0, 1.1, 1.6), (-84.6, 1.2, 1.7), (-103.0, 1.1, 1.6)): hatch(A, 0, y(0, z), z, w, l)
    A.lathe([(1.2, -.03), (1.2, .1), (.95, .18), (.75, .34), (.55, .5), (.5, .95), (.6, 1.25), (.85, 1.4), (.85, 1.55), (.68, 1.66), (0, 1.68)], 0, y(0, -96.4), -96.4, 'y', 36, 'grey')
    for z in run_(-109.6, -72.0, 3.2): w = ME(z)-.4; A.tube([(x, y(x, z)+.003, z) for x in [lerp(-w, w, k/10) for k in range(11)]], .014, 4, 'grey')
    K_.gear(A, tuple(fr(z) for z in (-79.0, -100.0)), tuple(fr(z) for z in (-88.0,)), (), nets=(), rafts=())


def rigging(out):
    w = P('Rigging'); out.append(w); LAMPS.extend((k, x, y+bb.DY, z+bb.Z0, s) for k, x, y, z, s in bb.LAMPS)
    def aerial(A, B, sag=1.0, n=14, ins=(.05, .95)):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .013, 4, 'rail')
        for t in ins: c = pt(t); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.055, -.22), (.035, -.12), (.055, -.03), (.035, .05), (.055, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
    z1 = bb.Z0-8.8; top = 43.6+bb.DY
    for s in (1, -1): aerial((s*1.9, 41.0+bb.DY, z1), (s*2.5, 37.6, MZ-.7), 1.4); aerial((s*4.4, 36.4+bb.DY, z1), (s*4.4, 30.2, MZ-.6), 1.6); aerial((s*4.4, 30.2, MZ-.6), (s*2.4, U(2.4, -98)+1.0, -98.0), 1.6); w.rod((s*.2, 32.0, MZ-.6), (s*4.2, R1, MZ-4.4), .014, 4, 'rail')
    a, b = (0, top, z1), (0, U(0, F0-2)+6.4, F0-2.0); w.tube([(lerp(a[0], b[0], t), lerp(a[1], b[1], t)-4.0*t*(1-t), lerp(a[2], b[2], t)) for t in (0, .25, .5, .75, 1)], .012, 4, 'rail')


for k in ('house', 'funnel_', 'waist', 'planes', 'after_', 'mainmast', 'boats', 'afterdeck', 'rigging', 'bb', 'SEATS', 'KINDS', 'U'): _M.__dict__[k] = globals()[k]
build = _M.build
