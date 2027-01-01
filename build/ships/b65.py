"""Steel Currents: Naval Battles. The B-65, the super cruiser Japan's designers drew in 1941 to lead her night squadrons through
the American line: nine 31 cm in three triples, sixteen 10 cm in eight twin shields, a closed tower, one raked funnel, a
catapult amidships. Two were asked for in 1942 and dropped after Midway.

The published figures of the design give her length, her breadth, her guns and how they stood; the rest is worked out from the
Yamato's class, whose office and whose years were the same, and from pictures of detailed models of her. Her weather deck is
read out of musashi42.py with its places drawn in to her length; all that stands on it between her turrets is b65_up.py,
traced off the owner's two pictures of her (1 Jan 2027). Metres: x to port, z ahead of her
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
_r("K_.davit_boat(F, sg, fr(70.6), True, 9.0, -.35); K_.davit_boat(F, sg, fr(21.0), True, 9.0, -.35)", 'pass'); _r("((92.0, 10.2, 8.5, .75), (68.4, 13.8, 9.5, 1.15))", "((94.0, 10.2, 8.5, .75), (88.4, 13.8, 9.5, 1.05))"); _r("(74.8, 7.2, .46, 1.2), (71.4, 3.0, .36, 1.0)", "(76.8, 10.2, .46, 1.1)"); _r("(39.2, 9.8, .44, 1.15)", "(41.2, 13.2, .4, 1.1)"); _r("(80.8, 4.0, .4, 1.05)", "(83.6, 4.4, .4, 1.05)")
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
_r('recess_cut(H); ', 'recess_cut(H); '); _r('REC = (-97.0, -116.5)', 'REC = (-88.6, -106.2)'); _r("'grey' if z > 92 or z < -78 else 'wood'", "'grey' if z > 86 else 'wood'")
_r("houses_, waist, tower_foot, tower, compass_bridge, tower_head, funnel, lamps, after_tower, mainmast, boats, aircraft_deck, fantail, rigging)", "house, stands, waist, bu.tower, bu.funnel, planes, after_, bu.mainmast, boats, afterdeck, fantail, rigging)")
_r("crease_by={'t46': 32, 't155': 34, 'h127s': 34, 'aa25ts': 34}", "crease_by={'t31': 32, 't100s': 34, 'aa25ts': 34, 'aa25t': 34, 'aa25s': 34}"); _r("us.lattice_crane(F, 0, y(0, -115.17)-.02, -115.17, 0, 8.28, 9.36) if False else crane(F, 0, y(0, -114.8), -114.8)" if 'y(0, -114.80)-.02' not in _s else 'zzz', 'pass') if False else None
_i = _s.index(' if False else crane(F, 0, '); _s = _s[:_i]+' if False else None'+_s[_s.index('\n', _i):]
_M = types.ModuleType('musashi_for_b65'); _M.__file__ = _p; exec(compile(_s, _p, 'exec'), _M.__dict__)
globals().update({k: v for k, v in _M.__dict__.items() if not k.startswith('__')})
import b65_up as bu, musashi_guns as mg, fine as fn, math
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
KINDS['t31'] = (turret31, 3); KINDS['aa25ts'] = (mg.shield25, 3)

bu.U_[0] = U
HAX = [(9.5, 6.5), (9.5, -2.2), (9.5, -10.1), (9.5, -18.0)]                          # her 10 cm, four a side
SEATS[:] = [('t31', f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (z, v) in enumerate(TT)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z) in enumerate(HAX): SEATS.append(('t100s', f'Ten_{s}{i+1}', sg*x, U(x, z)+.6, z, sg*(1.1 if i < 2 else 2.0)))
    for i, (x, y, z) in enumerate(bu.DOME): SEATS.append(('aa25ts', f'Hooded25_{s}{i+1}', sg*x, y+.03, z, sg*(1.2, 1.4, 1.75)[i]))
    for i, (x, y, z) in enumerate(bu.PROW+bu.TUBS): SEATS.append(('aa25t', f'Light25_{s}{i+1}', sg*x, y+.03, z, sg*(.15, 1.45, 1.5, 1.9)[i]))
    for i, (x, z) in enumerate(bu.STERN):
        if x or sg > 0: SEATS.append(('aa25t', f'Stern25_{s}{i+1}', sg*x, U(x, z)+.05, z, sg*(1.9, 2.2, 2.5, pi)[i]))
    for i, (x, z) in enumerate(bu.SINGLE): SEATS.append(('aa25s', f'Single25_{s}{i+1}', sg*x, U(x, z)+.02, z, sg*1.57))
SHEET = {'main': ['t31'], 'sec': ['t100s'], 'aa': [
    ('aa25ts', '25 mm Type 96 triple', 25, .16, 3000, 'aa', (-.175, 1.396), ['Six triple 25 mm Type 96 in round shields, hung out of the side of her long house.']),
    ('aa25t', '25 mm Type 96 triple', 25, .16, 3000, 'aa25', (-.175, 1.396), ['Sixteen open triples behind rolled mats: two on her tower\'s prow, two abreast her funnel, four by', 'her after tower and eight round her quarterdeck.']),
    ('aa25s', '25 mm Type 96 single', 25, .26, 3000, 'aa25s', (-.175, 1.4), ['Eight singles behind a pale screen along her quarters.'])]}
FIT = dict(seed=83, dense=1.25, bridges=('Tower', 'Tower_Prow', 'Compass_Bridge', 'Tower_Top', 'After_Control'))
VIEWS = {'bow': ((-80, 30, 186), (0, 8, 44), 32), 'quarter': ((84, 36, -186), (0, 6, -36), 32), 'port': ((300, 18, 0), (0, 12, 0), 46), 'stbd': ((-300, 18, 0), (0, 12, 0), 46), 'top': ((0, 310, 0), (0, 0, .01), 45), 'tower': ((-34, 26, 66), (0, 19, 22), 44), 'mid': ((46, 28, -22), (0, 13, 4), 48), 'midb': ((-46, 24, 26), (0, 11, -10), 48),
         'after': ((-30, 28, -76), (0, 13, -38), 44), 'afterf': ((28, 26, -8), (0, 14, -36), 46), 'fcsl': ((26, 20, 122), (0, 6, 80), 44), 'turrets': ((24, 22, 86), (0, 9, 50), 42), 'stern': ((-32, 16, -148), (0, 4, -104), 40), 'under': ((-46, -16, -136), (0, -4, -88), 34), 'ahead': ((0, 14, 150), (0, 17, 0), 26), 'gunaft': ((26, 20, -92), (0, 7, -56), 44)}


def house(out): bu.houses(out, U)
def stands(out): bu.stands(out, U); LAMPS.extend(bu.LAMPS)
def planes(out): bu.catapult(out, U); bu.crane(out, U)
def after_(out): bu.after_tower(out, U)
def boats(out): bu.boats(out, U)
def rigging(out): bu.rigging(out, U, F0)


def waist(out):
    A = P('Gun_Stands'); A.crease = 34; out.append(A)
    for i in (0, 1): pass
    barbette(A, 2, FC(-56.6))
    for s in (1, -1):
        for x, z in HAX: b = U(x, z); A.lathe([(2.72, b-.12), (2.72, b+.1), (2.58, b+.2), (2.58, b+.48), (2.68, b+.53), (2.68, b+.6), (0, b+.6)], s*x, 0, z, 'y', 56, 'grey'); A.bolts(32, 2.65, s*x, b+.1, z, r=.024)
        for z in (14.6, 2.15, -6.1, -14.0): A.locker(s*8.0, U(8, z), z, 1.0, .8, .5, s*pi/2, 'grey')
        for x, z, r, h in ((11.2, 15.4, .36, 1.0), (11.6, 2.2, .36, 1.0), (11.6, -6.2, .4, 1.1), (11.4, -14.0, .34, .95), (10.9, -21.8, .36, 1.0), (7.8, -31.0, .4, 1.1), (6.6, -47.6, .36, 1.0), (9.8, -50.4, .36, 1.0), (8.8, -64.0, .4, 1.05), (4.2, -68.0, .36, 1.0)): mushroom(A, s*x, U(x, z), z, r, h)
        cowl(A, s*8.4, U(8.4, -36.4), -36.4, pi, .34, 1.8); cowl(A, s*6.4, U(6.4, -66.6), -66.6, pi, .32, 1.7); hosereel(A, s*6.3, U(6.3, -8.0), -8.0, s*pi/2, .44, .7); hosereel(A, s*9.2, U(9.2, -54), -54.6, s*pi/2, .44, .7); [hatch(A, s*x, U(x, z), z, .95, 1.4) for x, z in ((6.9, -24.6), (8.2, -46.0), (9.2, 13.4))]
    K_.lines(A, fr(16.0), fr(-70.0), 1.8); K_.gear(A, tuple(fr(z) for z in (26.0, -9.0, -34.0, -60.6)), tuple(fr(z) for z in (31.0, -14.0, -48.0)), (), nets=(), rafts=())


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


for k in ('house', 'stands', 'waist', 'planes', 'after_', 'boats', 'afterdeck', 'rigging', 'bu', 'SEATS', 'KINDS', 'U'): _M.__dict__[k] = globals()[k]
build = _M.build
