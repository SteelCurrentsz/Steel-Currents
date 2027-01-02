# B-65 (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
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
    K_.screws(K, [q(6.6, -50.0, -4.4, 7.0, -68.9, -5.5, ((-67.3, 5.6, 7.9),), 6.0), q(2.6, -62.0, -5.3, 2.8, -82.4, -6.2, ((-80.7, 1.2, 3.1),), 6.0)])
    # the fin her screws work either side of, the small rudder on its end; the great rudder hung from a horn, its foot carried forward under it
    K.loft([[(x, y, z) for x, z in ((-w, -86.93), (w, -86.93), (w, -74), (w*.9, -64), (.05, za), (-.05, za), (-w*.9, -64), (-w, -74))] for y, w, za in ((-4.7, .34, -56), (-8.3, .3, -56), (-8.72, .2, -56.5))], 'hull')
    rudder(K, [(-8.65, -87.7), (-8.2, -87.0), (-5.05, -86.95)], [(-8.65, -89.8), (-7.9, -90.5), (-5.5, -90.85), (-5.05, -90.5)], .6); K.lathe([(.3, -5.3), (.3, -4.2)], 0, 0, -88.0, 'y', 20, 'hull')
    rudder(K, [(-8.78, -102.0), (-8.2, -99.95), (-6.8, -99.3), (-5.85, -99.75), (-5.75, -102.05), (-2.5, -102.1)], [(-8.74, -106.3), (-8.0, -107.8), (-6.4, -108.4), (-2.2, -108.3)], .9); K.lathe([(.45, -3.1), (.45, -1.2)], 0, 0, -103.6, 'y', 22, 'hull')
    K.loft([[(x, y, z) for x, z in ((-w, za), (w, za), (w, zf-.9), (.04, zf), (-.04, zf), (-w, zf-.9))] for y, za, zf, w in ((-5.55, -102.03, -100.3, .24), (-4.9, -102.03, -98.9, .3), (-4.1, -102.03, -97.6, .34), (-3.5, -102.03, -95.9, .36), (-3.0, -102.03, -92.0, .36), (-1.9, -102.03, -92.0, .36))], 'hull')
    bilge_keel(K, L, -44, 31, y=lambda z: -7.2+.45*((z+6)/38)**2, d=.9)'''+_s[_j:]
_i = _s.index('\nHAG = ['); _j = _s.index('\nLAMPS = []'); _s = _s[:_i]+"\nHAG = []; A3 = []; S15 = []\nSEATS = []"+_s[_j:]; _r('S15 = [(0, 15.9, 14.6, 0), (0, 12.7, -47.0, pi), (12.0, 9.4, -19.5, 0), (-12.0, 9.4, -19.5, 0)]\n', '')
_r("barbette(F, 0, FC(48.55)); barbette(F, 1, FC(27.83))", "barbette(F, 0, FC(61.6)); barbette(F, 1, FC(45.0))"); _r("K_.lines(F, fr(60.77" if False else "'grey', RY(a))\n", "'grey', RY(a))\n")
_r('recess_cut(H); ', 'recess_cut(H); '); _r('REC = (-97.0, -116.5)', 'REC = (-88.6, -106.2)'); _r("'grey' if z > 92 or z < -78 else 'wood'", "'grey' if z > 86 or z < -95 else 'wood'")
_r("houses_, waist, tower_foot, tower, compass_bridge, tower_head, funnel, lamps, after_tower, mainmast, boats, aircraft_deck, fantail, rigging)", "house, stands, waist, bu.tower, bu.funnel, planes, after_, bu.mainmast, boats, afterdeck, rigging)")
_r("crease_by={'t46': 32, 't155': 34, 'h127s': 34, 'aa25ts': 34}", "crease_by={'t31': 32, 't100s': 34, 'aa25ts': 34, 'aa25t': 34, 'aa25s': 34}"); _r("us.lattice_crane(F, 0, y(0, -115.17)-.02, -115.17, 0, 8.28, 9.36) if False else crane(F, 0, y(0, -114.8), -114.8)" if 'y(0, -114.80)-.02' not in _s else 'zzz', 'pass') if False else None
_i = _s.index(' if False else crane(F, 0, '); _s = _s[:_i]+' if False else None'+_s[_s.index('\n', _i):]
_s = re.sub(r'strake\(F, sg, -[\d.]+, [\d.]+, lambda z: L\.main_y\(z\), \.035, \d+\)', 'ledge(F, sg)', _s); assert 'ledge(F, sg)' in _s; _s, _n = re.subn(r"        for i in range\(\d+\): z = -[\d.]+\+2\.[35]\*i; \(scuttle[^\n]*\n", '', _s); assert _n == 2, _n
_s = re.sub(r"(for i in range\(\d+\):[^\n]*the butts of her plates[^\n]*\n\s+z = [^;]+;) (F\.tube\(\[\(sg\*\(L\.half\(z, v\)\+\.004\), v, z\) for v in \[lerp\(L\.main_y\(z\), sh\(z\)-\.4, k/4\) for k in range\(5\)\]\], \.022, 5, 'grey'\));", r"\1 (\2 if butt_(z) else None);", _s); assert 'if butt_(z) else None);' in _s                # nothing of hers crosses the places let into her side
_s, _n = re.subn(r"(        for z in \(-[\d.]+, -[\d.]+, -[\d.]+, -[\d.]+, -[\d., ]+\):\n            v = 1\.0;)", lambda m: m.group(1).replace('):', '):\n            if not clear_(z): continue', 1), _s); assert _n == 1, _n
_s, _n = re.subn(r"            t = sh\(z\); F\.tube\(\[\(sg\*\(L\.half\(z, t-\.7\)", lambda m: '            if not clear_(z): continue\n'+m.group(0), _s); assert _n == 1, _n
_M = types.ModuleType('musashi_for_b65'); _M.__file__ = _p; exec(compile(_s, _p, 'exec'), _M.__dict__)
globals().update({k: v for k, v in _M.__dict__.items() if not k.startswith('__')})
import b65_lines as bl, b65_up as bu, musashi_guns as mg, fine as fn, math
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
    for i, (x, z) in enumerate(bu.SINGLE+bu.AFTER): SEATS.append(('aa25s', f'Single25_{s}{i+1}', sg*x, U(x, z)+.02, z, sg*1.57))
SHEET = {'main': ['t31'], 'sec': ['t100s'], 'aa': [
    ('aa25ts', '25 mm Type 96 triple', 25, .16, 3000, 'aa', (-.175, 1.396), ['Six triple 25 mm Type 96 in round shields, hung out of the side of her long house.']),
    ('aa25t', '25 mm Type 96 triple', 25, .16, 3000, 'aa25', (-.175, 1.396), ['Sixteen open triples behind rolled mats: two on her tower\'s prow, two abreast her funnel, four by', 'her after tower and eight round her quarterdeck.']),
    ('aa25s', '25 mm Type 96 single', 25, .26, 3000, 'aa25s', (-.175, 1.4), ['Fourteen singles behind pale screens: four a side by her after tower, three a side on her quarterdeck.'])]}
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


# ---- her side and her stern, off the owner's pictures of her ------------------------------------------------------------------------------------
RLO, RHI = (lambda z: lerp(L.main_y(z), FC(z), (3 if -44 < z < -38 else 2)/8)), (lambda z: lerp(L.main_y(z), FC(z), (6 if -44 < z < -38 else 5)/8))
def in_rec(q):
    z = sum(v[2] for v in q)/len(q); y = sum(v[1] for v in q)/len(q); return any(b < z < a for a, b in bl.RECS) and RLO(z) < y < RHI(z) and all(abs(v[0]) > 1 for v in q)


def clear_(z): return z > -21
def butt_(z): return not any(b-.3 < z < a+.3 for a, b in bl.RECS)


def ledge(F, sg):
    """The plate's edge along her side: high forward, and a deck's half lower from abreast her tower aft."""
    zz = [60-i*1.6 for i in range(41)]+[-4.8, -7.4]+[-9-i*1.5 for i in range(69)]+[-111.8, -113.5, -115.2, -116.4, -117.4, -118.2, -118.8, -119.3, -119.6]; h = lambda z: 6.2 if z > -4.8-1e-6 else 4.4 if z > -111.9 else lerp(4.4, 6.25, (-111.8-z)/3.4) if z > -115.2 else 6.3
    F.tube([(sg*(L.half(z, h(z))+.02), h(z), z) for z in zz], .06, 6, 'grey')
    e = F0-L.stern((6.3+T0)/FT); F.tube([(sg*(L.half(-119.6, 6.3)+.02), 6.3, -119.6), (sg*L.half(-119.85, 6.3), 6.3, -119.86), (sg*.5, 6.3, e-.01), (0, 6.3, e-.03)], .06, 6, 'grey')
    for z in (-71.9, -76.6, -81.7, -84.1, -89.0, -93.6, -99.4, -103.9, -105.9): scuttle(F, sg, z, 5.75)
    z = -108.3; [F.tube([(sg*(L.half(z+q, v)+.07), v, z+q) for v in run_(3.0, 7.0, .8)], .022, 5, 'rail') for q in (-.24, .24)]; [F.rod((sg*(L.half(z-.24, v)+.07), v, z-.24), (sg*(L.half(z+.24, v)+.07), v, z+.24), .016, 4, 'rail') for v in run_(3.1, 7.0, .3)]; [F.rod((sg*(L.half(z+q, v)-.03), v, z+q), (sg*(L.half(z+q, v)+.07), v, z+q), .018, 4, 'rail') for q in (-.24, .24) for v in (3.1, 5.0, 6.9)]
    y = 5.35; z0, z1 = -10.4, -19.2; F.tube([(sg*(L.half(z, y)+.16), y, z) for z in run_(z1, z0, 1.1)], .05, 8, 'grey'); [F.beam((sg*(L.half(z, y)-.03), y, z), (sg*(L.half(z, y)+.2), y, z), .1, .1, 'grey') for z in run_(z1, z0, 2.2)]


def recesses(out):
    """Shallow places let into her side under her deck's edge, round at their ends: her ladders and boat booms stow in them."""
    A = P('Side_Stowage'); A.crease = 34; out.append(A); D = .85
    for s in (1, -1):
        for n, (za, zb) in enumerate(bl.RECS):
            zz = sorted({za, zb, za-.38, zb+.38, *[F0-q for q in bl.STATIONS if zb < F0-q < za]}, reverse=True); e = lambda z, y, d=0: (s*(L.half(z, y)-d), y, z)
            def strip(a, b, flip): k = len(a); A.add(a+b, [(j, j+1, k+j+1, k+j)[::-1] if flip else (j, j+1, k+j+1, k+j) for j in range(k-1)], 'grey')
            lo, hi = [e(z, RLO(z)) for z in zz], [e(z, RHI(z)) for z in zz]; I = lambda z: L.half(z, RLO(z))-D; li, hi_ = [(s*I(z), RLO(z), z) for z in zz], [(s*I(z), RHI(z), z) for z in zz]
            strip(lo, li, s < 0); strip(li, hi_, s < 0); strip(hi_, hi, s < 0)
            for z, q in ((za, -1), (zb, 1)):                                                                 # its ends, and the plate left in its corners
                a, b = RLO(z), RHI(z); c = (a+b)/2; r = (b-a)/2; A.add([e(z, a), e(z, b), (s*I(z), b, z), (s*I(z), a, z)], [(0, 1, 2, 3) if (q < 0) == (s > 0) else (3, 2, 1, 0)], 'grey')
                for v, w in ((a, -1), (b, 1)):
                    arc = [(z+q*r*(1-math.sin(t)), c+w*r*math.cos(t)) for t in [pi/2*k/7 for k in range(8)]]; p = [(z, v)]+arc; m = len(p)
                    for d, k in ((.002, 1), (.05, -1)): f = tuple(range(m)); A.add([e(g, h, d) for g, h in p], [f if ((q*w*s > 0) == (k > 0)) else f[::-1]], 'grey')
                    k = len(arc); A.add([e(g, h, .002) for g, h in arc]+[e(g, h, .05) for g, h in arc], [(j, j+1, k+j+1, k+j) if q*w*s < 0 else (k+j, k+j+1, j+1, j) for j in range(k-1)], 'grey')
            r = (RHI(za)-RLO(za))/2; c = lambda z: (RHI(z)+RLO(z))/2; path = [(za-r+r*math.sin(t), c(za)+r*math.cos(t)) for t in [pi*k/12 for k in range(13)]]+[(z, RLO(z)) for z in zz if zb+.4 < z < za-.4]+[(zb+r-r*math.sin(t), c(zb)-r*math.cos(t)) for t in [pi*k/12 for k in range(13)]]+[(z, RHI(z)) for z in zz[::-1] if zb+.4 < z < za-.4]
            A.tube([e(z, y, -.012) for z, y in path], .03, 6, 'grey', closed=True)
            y = lambda z: RLO(z)+.02; x = lambda z: L.half(z, y(z))-.42
            A.box(D-.1, .04, abs(za-zb)-.8, s*(L.half((za+zb)/2, RLO(za))-D/2-.02), y((za+zb)/2), (za+zb)/2, .01, 'canvas', RY(s*math.atan2(x(za)-x(zb), za-zb)))                       # the pale floor, and what is stowed on it
            if n != 1:
                a, b = (za-4.2, zb+1.0) if n == 0 else (za-4.0, zb+1.2); A.loft([[(s*(x(z)+o), v, z) for z, v in ((a, y(a)+.02), (a-.9, y(a)+.36), (b, y(b)+.36), (b, y(b)+.02))] for o in (-.3, .2)], 'canvas', caps=True); A.cyl(.11, 3.0, s*x(a+2), y(a)+.14, a+2, 'z', 14, .02, 'wood')
            else:                                                                                            # her accommodation ladder, folded up under its platform
                a, b = za-.6, zb+.6
                for o in (-.2, .28): A.beam((s*(x(a)+o), y(a)+.25, a), (s*(x(b)+o), y(b)+.25, b), .05, .24, 'canvas')
                for i in range(15): z = lerp(a-.1, b+.1, i/14); A.beam((s*(x(z)-.2), y(z)+.25, z), (s*(x(z)+.28), y(z)+.25, z), .18, .03, 'wood')
                z = lerp(a, b, .4); A.box(.9, .06, 1.1, s*(x(z)+.35), y(z)+.5, z, .02, 'canvas'); [A.rod((s*(x(z)+.7), y(z)+.5, z+q), (s*(x(z)-.1), y(z)+1.0, z+q), .025, 5, 'grey') for q in (-.45, .45)]; A.cyl(.1, 2.2, s*(x(z)-.1), y(z)+.95, z, 'z', 14, .02, 'wood')
                for v in (5.5, 6.1, 6.7): A.box(.3, .1, .5, s*(L.half(-38.1, v)+.1), v, -38.1, .03, 'grey')
        A.cyl(.13, .04, s*(L.half(-35.0, 6.15)+.005), 6.15, -35.0, 'x', 20, .01, 'dark'); A.ring(.15, .025, s*(L.half(-35.0, 6.15)+.01), 6.15, -35.0, 'x', 20, 5, 'grey')
        # two boat booms laid back along her side, each off its hinge post
        for z, l in ((-56.4, 3.9), (-63.3, 4.3)):
            w = lambda q, v, o: (s*(L.half(q, v)+o), v, q); A.tube([w(z, 5.75, .12), w(z, 7.0, .12)], .09, 10, 'grey'); [A.box(.34, .16, .3, s*(L.half(z, v)+.08), v, z, .03, 'grey') for v in (5.8, 6.4, 6.95)]; A.ball(.13, s*(L.half(z, 5.6)+.14), 5.66, z) if hasattr(A, 'ball') else None
            A.tube([w(z, 6.85, .2), w(z-.7, 6.6, .32), w(z-1.5, 6.5, .34), w(z-l+.6, 6.72, .3), w(z-l, 6.85, .22)], .06, 8, 'grey'); A.tube([w(z, 6.4, .2), w(z-.9, 6.45, .3), w(z-1.6, 6.5, .34)], .04, 7, 'grey'); A.box(.3, .12, .2, s*(L.half(z-l, 6.8)+.12), 6.78, z-l, .02, 'grey')


def edge_aft(z0=-113.4):
    """Her deck's edge from one quarter round her stern to the other."""
    q = [(L.half(z, FC(z)), z) for z in (z0, -114.6, -115.8, -116.9, -117.8, -118.6, -119.2, -119.6, -119.85)]; return q+[(0, -119.985)]+[(-x, z) for x, z in q[::-1]]


def vent_hood(A, x, z, r=1.08):
    """A domed hood over the trunk from her steering flat: round, its after side cut away in a curve with four slots up it."""
    v = U(x, z); n = 40; A.lathe([(r+.06, v-.05), (r+.06, v+.06), (r, v+.1), (r, v+1.0), (r+.03, v+1.02), (r+.03, v+1.09), (r, v+1.11)], x, 0, z, 'y', 52, 'grey')
    def ring(a, e=0.0): c = math.cos(a); k = r*(1-c)*.75; return [(x+(r+e)*max(.03, c**.62)*math.sin(t), v+1.1+1.0*math.sin(a)+e, z+k+(r+e)*max(.03, c)*math.cos(t)*(1 if math.cos(t) < 0 else .45+.55*c)) for t in [2*pi*i/n for i in range(n)]]
    A.loft([ring(pi/2*k/12) for k in range(13)], 'grey', caps=True)
    for q in (-.48, -.16, .16, .48):
        o = [ring(a, .012) for a in [.18+1.12*k/8 for k in range(9)]]; g = []
        for w in o: m = [p for p in w if p[2] < z+.9]; p0 = min(((p, abs(p[0]-x-q*r)) for p in w if p[2] <= sum(c[2] for c in w)/n), key=lambda e: e[1])[0]; g.append((x+q*r*.95, p0[1], p0[2]))
        A.tube(g, .045, 6, 'black')


def horned(A, s, z):
    """A horned fairlead on her deck's edge."""
    x = ME(z)-.1; a = math.atan2(ME(z-.5)-ME(z+.5), 1)
    with A.at(T(s*x, U(x, z), z) @ RY(s*(pi/2+a))):
        A.box(1.7, .12, .5, 0, .05, 0, .03, 'grey')
        for q in (-1, 1): A.tube([(q*.66, .05, 0), (q*.74, .34, 0), (q*.6, .56, 0), (q*.3, .6, 0)], .11, 10, 'grey')


def afterdeck(out):
    """Right aft on one level: planked to where the steel deck begins, the low house with its two reels, domed vents, the capstan with a cable either way, bitts, horned fairleads, the staff and the stern anchor."""
    A = P('Afterdeck'); A.crease = 34; out.append(A); y = lambda x, z: U(x, z)
    for s in (1, -1):
        vent_hood(A, s*2.9, -102.4)
        for x, z, a in ((1.25, -109.8, 0), (ME(-105.6)-.7, -105.6, -s*.17), (ME(-90.8)-.55, -90.8, -s*.1)): bitt(A, s*x, y(x, z), z, a, .2, .62, .95)
        for z in (-112.0, -101.0, -84.0): horned(A, s, z)
        for x, z in ((4.2, -55.0), (4.9, -62.4), (4.0, -65.0)): hosereel(A, s*x, y(x, z), z, pi/2, .36, .8)
        x, z = 9.6, -57.0; A.box(1.0, .14, 7.0, s*x, y(x, z)+.05, z, .03, 'grey', RY(s*.05)); [A.box(.95, .06, .17, s*(x+.05*q), y(x, z)+.14, z+q, .01, 'wood') for q in [-3.3+.3*k for k in range(23)]]
        z = -110.1; x = ME(z)+.05; a = math.atan2(ME(z-.5)-ME(z+.5), 1)                                         # a lifebuoy in its rack outboard of the rail
        with A.at(T(s*x, y(x, z)-.1, z) @ RY(s*(pi/2+a))):
            for q in (-.55, .55): A.tube([(q, -.35, -.05), (q, -.3, .32), (q, .95, .32)], .025, 5, 'rail')
            for v in (-.3, .3, .95): A.tube([(-.55, v, .32), (.55, v, .32)], .02, 5, 'rail')
            A.ring(.34, .09, 0, .35, .22, 'z', 26, 10, 'white')
        lines_on(A, side([(ME(z)-.12, z) for z in run_(-113.2, -70.6, 3.05)], s), lambda x, z: y(x, z)-.01, every=1.8)
    # the low house: rounded corners, slots in its sides, her two cable reels at its after end
    z = -90.7; v = y(0, z); hh = 1.05; w, l, r = 2.0, 3.05, .75; o = [(a*(w-r)+r*math.sin(t), b*(l-r)+r*math.cos(t)) for a, b, t0 in ((1, 1, 0), (1, -1, pi/2), (-1, -1, pi), (-1, 1, 3*pi/2)) for t in [t0+pi/2*k/7 for k in range(8)]]
    R_ = lambda k, h: [(a*k, v+h, z+b*(1-(1-k)*w/l)) for a, b in o]; A.loft([R_(1.0, -.1), R_(1.0, hh-.1), R_(.985, hh-.03), R_(.955, hh)], 'grey'); A.tube(R_(1.004, .02), .05, 6, 'grey', closed=True)
    for s in (1, -1):
        for q in (-1.55, 1.35): A.box(.06, .52, 1.25, s*(w+.005), v+.52, z+q, .01, 'grey'); A.cube(.05, .4, 1.1, s*(w+.02), v+.52, z+q, 'black'); [A.cube(.04, .03, 1.1, s*(w+.04), v+.52+.13*k, z+q, 'grey') for k in (-1, 0, 1)]
        A.locker(s*(w+.38), v-.02, z-.1, .9, .5, .55, s*pi/2, 'grey'); hosereel(A, s*1.0, v, -94.7, 0, .55, 1.2)
    for q, m in ((1.3, 'black'), (1.9, 'black'), (2.45, 'wood')): A.box(1.9, .06, .3, 0, v+hh+.02, z+q, .01, 'grey'); A.box(1.7, .12, .2, 0, v+hh+.06, z+q, .02, m); [A.cube(.05, .15, .26, e, v+hh+.06, z+q, 'grey') for e in (-.6, 0, .6)]
    A.lathe([(.32, 0), (.32, .06), (0, .09)], .7, v+hh-.01, z-2.3, 'y', 26, 'canvas')
    for q in (-.6, .6): A.rod((q, v+hh, z-1.4), (q, v+hh+.25, z-1.4), .05, 8, 'grey')
    A.box(.9, .62, 2.1, 0, y(0, -97.9)+.3, -97.9, .03, 'grey'); A.box(1.0, .06, 2.2, 0, y(0, -97.9)+.63, -97.9, .02, 'canvas'); A.box(1.15, .6, .8, .2, y(0, -81.3)+.3, -81.3, .03, 'grey'); A.box(1.25, .05, .9, .2, y(0, -81.3)+.62, -81.3, .02, 'grey')
    # the capstan and the two cables off it: one aft to the stern pipe, one down to the locker
    z = -106.6; v = y(0, z); A.lathe([(.95, -.03), (.95, .08), (.8, .14), (.62, .26), (.46, .4), (.42, .66), (.5, .86), (.72, .98), (.72, 1.1), (.56, 1.18), (0, 1.2)], 0, v, z, 'y', 40, 'grey'); [A.beam((.45*math.cos(a), v+.34, z+.45*math.sin(a)), (.52*math.cos(a), v+.9, z+.52*math.sin(a)), .08, .08, 'grey') for a in [2*pi*k/8 for k in range(8)]]; A.bolts(16, .87, 0, v+.08, z, r=.024)
    f = lambda t: (lerp(-.42, 0, t), lerp(-107.1, -118.5, t)); A.cable([(f(k/26)[0], y(*f(k/26))+.14+.3*max(0, 1-k/3), f(k/26)[1]) for k in range(27)], .1); A.lathe([(.5, -.02), (.5, .1), (.36, .2), (.26, .1), (.26, -.02)], 0, y(0, -118.7), -118.7, 'y', 26, 'grey')
    A.cable([(lerp(.4, 1.0, k/5), y(.6, -107.6)+.14+.3*max(0, 1-k/2.5), lerp(-107.0, -108.3, k/5)) for k in range(6)], .1); A.lathe([(.48, -.02), (.48, .1), (.34, .2), (.24, .1), (.24, -.02)], 1.05, y(1, -108.5), -108.5, 'y', 26, 'grey')
    for z in run_(-117.4, -95.2, 2.7): w = ME(z)-.35; A.tube([(x, y(x, z)+.003, z) for x in [lerp(-w, w, k/10) for k in range(11)]], .014, 4, 'grey')                # the steel deck's straps, and its seam with the planking
    w = ME(-95)-.1; A.tube([(x, y(x, -95)+.008, -95) for x in [lerp(-w, w, k/12) for k in range(13)]], .035, 5, 'grey')
    # round her stern: the edge, the rail, the ledge under it, lights and the staff
    q = edge_aft(); A.tube([(x, FC(z)+.02, z) for x, z in q], .08, 7, 'grey'); lines_on(A, [(x*(1-.14/max(abs(x), .6)) if x else 0, z+.14*(1 if z < -117 else 0)) for x, z in q], lambda x, z: y(x, z)-.01, every=1.35)
    zb = -119.75; v = y(0, zb); g = lambda h: zb-.1-h*.19; A.tube([(0, v-.05, g(0)), (0, v+6.3, g(6.3))], .06, 10, 'grey'); A.lathe([(.1, 0), (.1, .1), (0, .14)], 0, v+6.3, g(6.3), 'y', 12, 'grey'); A.box(.5, .16, .4, 0, v+.05, zb+.1, .03, 'grey')
    for e in (-1, 1): A.tube([(e*1.3, y(1.3, -117.3), -117.3), (0, v+3.1, g(3.1))], .032, 6, 'grey'); A.rod((e*.5, y(.5, -117.9), -117.9), (0, v+2.1, g(2.1)), .022, 5, 'grey')
    for h in (.9, 2.1, 3.1): A.tube([(0, v+h, g(h)), (0, v+h-.05, g(h)-.4)], .03, 6, 'grey'); A.lathe([(.1, -.14), (.12, 0), (.1, .14), (0, .18)], 0, v+h, g(h)-.45, 'y', 14, 'grey')                       # her stern lights on their arms
    # the stern anchor, hove up close under her counter's edge
    h0 = 5.7; e = F0-L.stern((h0+T0)/FT)
    with A.at(T(0, h0, e-.02) @ RY(pi) @ RX(-.06)):
        A.lathe([(.42, -.25), (.46, .05), (.38, .14), (.26, .08), (.24, -.25)], 0, .1, 0, 'z', 26, 'grey'); A.beam((0, .1, .16), (0, -1.35, .24), .2, .18, 'grey'); A.box(1.15, .26, .3, 0, -1.4, .26, .05, 'grey')
        for q in (-1, 1): A.plate([(-.18, 0), (.18, 0), (.15, .55), (0, .85), (-.15, .55)], .1, m=T(q*.42, -1.35, .38) @ Matrix.Rotation(-q*.1, 4, 'Z') @ RX(.14), c=.01, mat='grey')
    K_.gear(A, (), (), (), nets=(), rafts=())


for k in ('clear_', 'butt_', 'in_rec', 'recesses', 'ledge', 'house', 'stands', 'waist', 'planes', 'after_', 'boats', 'afterdeck', 'rigging', 'bu', 'SEATS', 'KINDS', 'U'): _M.__dict__[k] = globals()[k]
build = _M.build
