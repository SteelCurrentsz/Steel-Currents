"""Steel Currents: Naval Battles. The battlecruiser Amagi as she might have gone to war: laid down at Yokosuka in 1920,
broken on her slip by the earthquake of 1923, and here finished and rebuilt as the Nagatos were. Ten 41 cm in five twins,
sixteen 14 cm in casemates, eight twin 10 cm of the Akizukis' pattern about her two funnels, twin and triple 25 mm.

Nothing of her is to be measured. Her hull is her design's and her sister Akagi's (amagi_lines.py); her tower bridge
stands in amagi_bridge.py; what battleships of her navy had alike (anchors and cables, casemates, scuttles, quarterdeck
gear) is read out of ijn_rebuilt.py, and the make-up of her after tower and her mainmast out of mutsu.py and nagato.py, with
her own places put in. Her funnels, platforms, boats and light guns are the game's own, after those ships and after
pictures of models others have made of her. Metres: x to port, z ahead of her middle, y over her waterline."""
import os, re, types
import amagi_bridge as ab, mutsu_bridge as mb
_d = os.path.dirname(os.path.abspath(__file__)); _p = os.path.join(_d, 'ijn_rebuilt.py'); _s = open(_p).read()
def _r(a, b, n=1):
    global _s; assert _s.count(a) == n, (_s.count(a), a); _s = _s.replace(a, b)
NUM = r'(?<![\w.])-?\d+\.\d+|(?<![\w.])-?\d\d+(?![\w.])'
def _shift(name, f):
    """The places along her in one of its makers, moved by f(z)."""
    global _s; i = _s.index(f'\ndef {name}('); j = _s.index('\n\n\n', i+5); _s = _s[:i]+re.sub(NUM, lambda m: (lambda v: m[0] if f(v) == v else f'{f(v):.2f}')(float(m[0])), _s[i:j])+_s[j:]
def way(*pts): return lambda v: v if not pts[0][0] <= v <= pts[-1][0] else next(b+(d-b)*(v-a)/(c-a) for (a, b), (c, d) in zip(pts, pts[1:]) if a <= v <= c)
_r('from fuso_lines import', 'from amagi_lines import'); _r('TT = [(56.2, 7.6), (43.5, 11.1), (6.6, 7.7), (-24.8, 9.3), (-53.5, 7.6), (-66.4, 4.5)]', 'TT = [(66.3, 7.6), (51.9, 10.85), (-27.9, 8.7), (-56.0, 8.05), (-70.4, 4.75)]')
_s = re.sub(r'\nC1 = \[.*', '\nC1 = [(11.0, 36.4), (12.0, 26.4), (12.9, 15.2), (13.35, 4.0), (13.45, -7.2), (13.4, -18.4), (13.1, -28.0), (12.3, -35.6)]; CY = 3.58', _s, count=1); _s = re.sub(r'\nXW = \[.*', '\nXW = [12.15, 13.15, 14.05, 14.5, 14.6, 14.55, 14.25, 13.45]', _s, count=1)
_r("(('t36', 't36a', 't36a', 't36a', 't36a', 't36')[i]", "(('t41', 't41a', 't41a', 't41a', 't41')[i]"); _r('0 if i < 3 else pi)', '0 if i < 2 else pi)'); _r('sg*(.52 if i < 5 else 2.65)', 'sg*(.52 if i < 6 else 2.62)'); _r("(('c15', f'Casemate" if False else "('c15', f'Casemate", "('c14', f'Casemate"); _r('HAG = [(8.0, HA, 26.5), (4.45, PA, -46.4)]', 'HAG = [(8.2, 10.3, 23.9), (12.35, 7.55, 8.6), (12.3, 7.35, -2.0), (6.9, 10.0, -8.2)]'); _r("('h127t', f'Flak", "('t100h', f'Flak")
_s = re.sub(r'\nA3 = \[.*', '\nA3 = [(7.0, None, 82.0, .4), (10.2, None, 58.6, .9), (12.3, None, -14.0, 1.57), (12.0, None, -23.6, 1.7), (10.6, None, -63.4, 1.9), (8.7, None, -84.0, 2.2)]', _s, count=1); _s = re.sub(r'\nA2G = \[.*', '\nA2G = []', _s, count=1)
_s = re.sub(r'\nAG1 = \[.*\n.*', '\nAG1 = [(4.6, 92.6, .4), (10.6, 46.0, 1.3), (12.9, 21.4, 1.5), (11.4, -40.0, 1.9), (7.6, -92.6, 2.4), (6.2, -99.4, 2.6)]', _s, count=1); _s = re.sub(r"\nSEATS \+= \[\('aa25d'.*", '', _s, count=1); _r('(FCD(x, z) if v is None else v)+.03', '(deck_at(x, z) if v is None else v)+.03')
_r('for n in (2, 3, 4, 5):  ', 'for n in (2, 3, 4):  '); _r('d = 1 if n < 4 else -1', 'd = 1 if n < 3 else -1'); _r("SEATS.append(('aa25d', nm, sg*1.95, v+2.65+.45, z-d*2.45, sg*1.57))", "SEATS.append(('aa25t', nm, sg*2.05, v+2.95+.45, z-d*2.7, sg*1.57))"); _r('z > ZB or z < -51', 'z > ZB or z < -45')
_r("W1 = [(4.2, -52.6), (6.6, -52.3), (12.2, -46.8), (12.6, -43.6)]", "W1 = [(4.7, -45.0), (7.2, -44.7), (12.4, -42.9), (13.2, -42.3)]"); _r('for i in range(6, -1, -1)', 'for i in range(7, -1, -1)'); _r('1 if i < 5 else -1', '1 if i < 6 else -1', 2); _r('W1 += [(12.5, 51.6), (11.4, 57.0), (10.6, 62.4)]', 'W1 += [(12.0, 46.0)]')
_r('D1C = [(10.02, ZB)]', 'D1C = [(12.68, ZB)]'); _r('[(4.1, -52.65)]', '[(4.6, -45.05)]'); _r('X0, X1 = L.half(ZB, L.main_y(ZB)), 10.02', 'X0, X1 = L.half(ZB, L.main_y(ZB)), 12.68'); _r("zz = [ZB, 70.4, 68.2, 65.4, ze-.05]", "zz = [ZB, 51.4, 49.8, 48.0, ze-.05]"); _r('(9.9, ZB-.1)', '(12.5, ZB-.1)')
_r('[(1.62, L.main_y(z)-.1-CY), (1.62, -.12), (1.52, -.02), (1.4, .03), (0, .03)]', '[(1.46, L.main_y(z)-.1-CY), (1.46, -.08), (1.38, -.02), (1.28, .02), (0, .02)]'); _r('[(0, -.02), (1.5, -.02), (1.5, .1), (0, .1)]', '[(0, -.02), (1.4, -.02), (1.4, .1), (0, .1)]')
_s = '\n'.join(l for l in _s.split('\n') if not l.startswith('    for a, b in ((W1[2], W1[3]), ((14.7')); _s = re.sub(r"\n    for a, b in \(\(\(14\.7, 7\.8\).*", "\n    for a, b in [(p, q) for p, q in flats if 3.2 < q[1]-p[1] < 4.8 and abs(p[0]-q[0]) < .5][:4]: wall_gear(A, a, b, 3.55, 6.3, [(.72, .1)], rng); doors(A, a, b, 3.56, (.3,), .74, 1.7)", _s, count=1); _r('v = 5.0; flats', 'v = 5.1; flats')
_r("for z in (-9.6 if False else -8.4, 10.6, 24.4): A.rungs(sg*14.7, 3.1, 6.4, z", "for z in (2.0, 13.2, 24.6): A.rungs(sg*(14.6 if z < 10 else 14.2 if z < 20 else 13.5), 3.6, 6.4, z"); _r('for z in (-42, -29.6, -17.6, 6.2, 19.6, 33.4, 49.4, 58.6)', 'for z in (-41.4, -21.8, -11.4, 10.6, 21.8, 33.2, 43.4, 49.6)'); _r('L.half(z, 2.8)-.55', 'L.half(z, 3.3)-.5'); _r('L.half(z, 2.8)-.3', 'L.half(z, 3.3)-.28'); _r('(-45, -38, -22, -8, 9, 23, 38, 47, 55, 65)', '(-43, -32, -15, -3, 8, 19, 30, 41, 46.6, 51)')
_r('for z in (-44, -38' if False else 'z = -44+4.3*i', 'z = -46+3.75*i')
_s = '\n'.join(l for l in _s.split('\n') if not l.startswith(("    F.lathe([(.78, 0), (.78, .05), (.7, .07)], 0, U(0, 88.6)", "    F.lathe([(.8, 0), (.8, .05), (.7, .06)], 0, MD(0, -80.6)"))); _r('for x, z, _ in AG1[:6]:', 'for x, z, _ in AG1[:3]:'); _r('for x, z, _ in AG1[12:18]:', 'for x, z, _ in AG1[4:]:'); _r('r = TT[i], 4.62', 'r = TT[i], 5.05')
_r('barbette(F, 5, MD(0, -66.4))', 'barbette(F, 3, MD(0, -56.0)); barbette(F, 4, MD(0, -70.4))'); _r('barbette(F, 0, FC(56.2)); barbette(F, 1, FC(43.5))', 'barbette(F, 0, FC(66.3)); barbette(F, 1, FC(51.9))')
_shift('underwater', lambda v: v-19.6 if v < -45 else v); _shift('forecastle', way((35.4, 40.4), (47, 47.8), (53, 60.0), (63, 74.5), (72, 90.4), (76, 95.6), (106, 125.6)))
_shift('quarterdeck', way((-106.5, -126.1), (-80, -98.6), (-71, -78.4), (-63, -63.4), (-55, -51), (-45, -45.2)))
_r('barbette(F, 3, MD(0, -51.60)); barbette(F, 4, MD(0, -76.97))' if False else 'barbette(F, 3, MD(0', 'barbette(F, 3, MD(0')
for a, b in (("lerp(ZB, 105.8, i/60)", "lerp(ZB, 125.4, i/60)"), ("lerp(ZB, 104.9, i/50)", "lerp(ZB, 124.4, i/50)"), ("lerp(-105.8, ZB-.02", "lerp(-125.4, ZB-.02"), ("strake(F, sg, ZB+.1, 100", "strake(F, sg, ZB+.1, 119"), ("strake(F, sg, ZB, 102, lambda z: 3.1", "strake(F, sg, ZB, 121, lambda z: 3.55"), ("strake(F, sg, -100, ZB", "strake(F, sg, -119, ZB"), ("strake(F, sg, -98, -45", "strake(F, sg, -117, -45"),
             ("for i in range(14): z = 74.4+2.06*i", "for i in range(28): z = 56.0+2.06*i"), ("for i in range(10): z = 75.2+2.5*i", "for i in range(22): z = 57.0+2.5*i"), ("for i in range(27): z = -100.6+2.05*i", "for i in range(34): z = -118.0+2.1*i"), ("(75.6, 83, 90, -52, -60, -68, -78, -88)", "(58, 68, 78, 88, 99, -50, -62, -74, -86, -98, -109)"), ("(-58, -40, -19, 8, 21, 36, 55, 79, 93)", "(-86, -62, -40, -14, 10, 32, 56, 80, 104)"), ("v, zc, R = .6, -74.4, 4.2", "v, zc, R = .6, -94.0, 4.2"),
             ("one_anchor(F, sg, 92.4, 5.7); one_anchor(F, sg, 88.0, 5.6, 1.05)", "one_anchor(F, sg, 110.6, 5.6); one_anchor(F, sg, 106.0, 5.5, 1.05)"), ("z = 95.6; e = ME(z)", "z = 114.4; e = ME(z)"), ("(7.4, 8.4, 9.69, 11.2, 12.8, 14.3, 15.8, 17.2, 18.2)", "(5.8, 6.8, 8.0, 9.5, 11.2, 12.8, 14.4, 16.0, 17.8)"), ("bilge_keel(K, L, -36, 32, y=lambda z: -7.55", "bilge_keel(K, L, -42, 40, y=lambda z: -7.5")): _r(a, b)
_m = types.ModuleType('fuso_for_amagi'); _m.__file__ = _p; exec(compile(_s, _p, 'exec'), _m.__dict__)
globals().update({k: v for k, v in _m.__dict__.items() if not k.startswith('__')})
import fine as fn, takao_bridge as tb
from fine import *
from bearn import run_
from mutsu import head, curve
from kongo import seabee
import ijn_fine as jf
pu, rnd, S_ = mb.pu, mb.rnd, mb.S_
U = lambda x, z: FCD(x, z)
KINDS = {**jn.KINDS, **jf.KINDS, 't100h': (jn.turret100, 2)}
FAZ, FBZ, FA, FB = 19.6, 6.0, 25.6, 23.4                                                    # her funnels, how high each stands
LP, UP = 14.7, 20.0                                                                       # the platforms round them, and the fore one's upper
AT_ = -13.4
A2 = [(*ab.A25[0], 1.9), (*ab.A25[1], 1.7), (4.5, LP, 22.9, 1.2), (4.9, LP, 16.6, 1.8), (4.3, LP, 2.9, 1.9)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, v, z, a) in enumerate(A2): SEATS.append(('aa25d', f'Twin25_{s}{i+1}', sg*x, v+.04, z, sg*a))
SHEET = {'main': ['t41', 't41a'], 'sec': ['c14'], 'on': ON, 'aa': [
    ('t100h', '100 mm/65 Type 98', 100, 3.2, 8500, 'ha', (-.175, 1.57), ['Eight twin 10 cm/65 Type 98, the Akizukis\' gun, four a side about her funnels: dual purpose, at', 'aircraft and at ships alike.'], 'dp'),
    ('aa25t', '25 mm Type 96 triple', 25, .16, 3000, 'aa', (-.175, 1.396), ['Eighteen triple 25 mm Type 96: six a side on her decks, and a pair on the roof of each of', 'her three superfiring turrets, which train with it.']),
    ('aa25d', '25 mm Type 96 twin', 25, .16, 3000, 'aa25d', (-.175, 1.396), ['Ten pairs, up her tower bridge and round her funnels.']),
    ('aa25s', '25 mm Type 96 single', 25, .22, 3000, 'aa25s', (-.175, 1.396), ['And twelve singles, along her weather decks.'])]}
FIT = dict(seed=41, dense=1.3, bridges=('Fighting_Bridge', 'Lower_Platforms', 'Lamp_Platform', 'Director_Platform', 'Tower', 'Lookout_Platform'))
VIEWS = {'bow': ((-78, 30, 186), (0, 9, 40), 32), 'quarter': ((82, 34, -188), (0, 7, -34), 32), 'port': ((320, 18, 0), (0, 13, 0), 46), 'stbd': ((-320, 18, 0), (0, 13, 0), 46), 'top': ((0, 340, 0), (0, 0, .01), 44), 'tower': ((-40, 30, 88), (0, 23, 34), 42), 'toweraft': ((36, 36, -4), (0, 23, 28), 46), 'foot': ((-24, 16, 60), (-3, 11, 34), 46),
         'funnels': ((46, 28, 22), (0, 14, 12), 50), 'funnelf': ((-28, 30, 0), (0, 16, 14), 46), 'mid': ((90, 15, 6), (0, 13, 6), 30), 'waist': ((-32, 24, -12), (-3, 10, 4), 48), 'after': ((-30, 26, -42), (0, 14, -13), 44), 'aftp': ((28, 28, 8), (0, 14, -12), 46), 'turrets': ((26, 24, 108), (0, 9, 60), 42), 'gunaft': ((22, 26, -92), (0, 8, -58), 46), 'ha': ((26, 14, 18), (12, 8, 5), 40),
         'side': ((56, 12, 56), (12, 5, 26), 40), 'quarterdeck': ((34, 28, -140), (0, 5, -92), 44), 'stern': ((-30, 13, -156), (0, 2, -114), 38), 'under': ((-48, -16, -150), (0, -5, -102), 34), 'ahead': ((0, 16, 214), (0, 20, 30), 20), 'fcsl': ((28, 24, 138), (0, 7, 92), 44), 'cas': ((36, 10, 50), (12, 5, 30), 36)}
LAMPS = []; _L0 = []


# ---- what she has of the Mutsu's and the Nagato's: the after tower with its two walled platforms, the mainmast on its three legs ------------------------------------
_far = lambda t: re.sub(NUM, lambda m: f'{float(m[0])+7.5:.2f}' if float(m[0]) < -15 else m[0], t)
def _of(f, a, b, *sw):
    t = open(os.path.join(_d, f)).read(); i = t.index(a); t = _far(t[i:t.index(b, i)])
    for x, y in sw: assert t.count(x), x; t = t.replace(x, y)
    n = dict(globals()); exec(compile(t, f, 'exec'), n); return n
after_tower = _of('mutsu.py', '\nB1, B2_ = ', '\n\n\ndef rigging', ('HAG[1]; R = 3.12', 'HAG[3]; R = 4.0'), ('(1.9, FC(0)-v-.05), (1.9, -1.9)', '(2.1, FC(0)-v-.05), (2.1, -2.0)'), ('A.ring(1.915', 'A.ring(2.115'), ('(1.75, .0), (1.75, .04), (1.6, .05)', '(2.4, .0), (2.4, .05), (2.25, .06)'), ("A.door(0, 0, 1.88", "A.door(0, 0, 2.08"), ("v-1.8, 1.9, 'z+'", "v-1.8, 2.1, 'z+'"), ("8.4, 1.88, 'z+'", "8.4, 2.08, 'z+'"), ('(-.7, pi+.9) if s > 0 else (pi-.9, 2*pi+.7)', '(-.55, pi+.5) if s > 0 else (pi-.5, 2*pi+.55)'))['after_tower']
MZ = -8.25
mainmast = _of('nagato.py', '\ndef mainmast', '\n\n\n', ('A2', '14.9'), ('(-5.6, 12.5, .6)', '(-5.9, 12.5, 7.6)'), ('c.x+e, AM, c.z', 'c.x+e, FC(6), c.z'))['mainmast']


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=34); H.crease = 40; out.append(H); dk(top, lambda z: 'wood'); dk(low, lambda z: 'wood' if z < -45 else 'grey')
    dk([(x, FC(z)+.0, z) for x, z in D1C], lambda z: 'wood'); LAMPS.clear(); _L0.clear()
    for f in (underwater, on_side, casemates, forecastle, waist, ab.tower, fore_funnel, after_funnel, after_tower, mainmast, boats, quarterdeck, rigging): f(out)
    LAMPS.extend(_L0); x, z = ab.SL; LAMPS.extend(('sl_jpn110', s*x, ab.PB+.68, z, s) for s in (1, -1))
    return out, stand(out, SEATS, KINDS, crease_by={'t41': 32, 't41a': 32, 'c14': 30, 't100h': 34})


# ---- her deck from the bridge to the break ------------------------------------------------------------------------------------------------------------------
def tub(A, x, z, v, R, s, a0, a1, foot=.0, lk=5):
    """A light gun's stand on her deck: a round plate, its splinter screen with laps and stiffeners, ready lockers inside."""
    A.lathe([(R+.04, -.35-foot), (R+.04, .02), (1.1, .021), (1.1, .05), (1.0, .07), (0, .07)], s*x, v-.02, z, 'y', 40, 'grey'); q = (a0, a1) if s > 0 else (2*pi-a1, 2*pi-a0); screen(A, ring_of(s*x, z, R, *q, 26), v-.05, v+1.05, .8, plates=True); lockers(A, s*x, v, z, R, lk, q[0]+.5, q[1]-.5, .6, .55)


def waist(out):
    A = P('Waist'); A.crease = 34; out.append(A); barbette(A, 2, FC(-27.9))
    for s in (1, -1):
        for i, (x, _, z, _) in enumerate(A3): tub(A, x, z, deck_at(x, z), 1.98, s, *((-.5, pi+.5) if i > 1 else (.2, pi+1.2)))
        for x, z, _ in AG1[3:4]: A.lathe([(.78, 0), (.78, .05), (.7, .07)], s*x, U(x, z)-.05, z, 'y', 26, 'grey'); ready_box(A, s*(x-1.4), U(x, z)-.02, z-.2, .8, .62, .45, s*pi/2)
        for x, z, r, h in ((11.0, 30.4, .4, 1.1), (9.4, 32.6, .34, .95), (10.4, 14.4, .4, 1.1), (6.2, 12.9, .42, 1.2), (4.4, 12.6, .34, .95), (8.0, -14.6, .42, 1.1), (5.6, -20.0, .4, 1.1), (9.0, -20.0, .34, .95), (8.0, -34.0, .42, 1.1), (6.2, -36.6, .36, 1.0), (3.4, -37.4, .4, 1.05), (9.6, -40.6, .34, .95), (4.4, -42.4, .32, .9)): mushroom(A, s*x, U(x, z), z, r, h)
        cowl(A, s*8.6, U(8, 13), 13.2, 0, .36, 2.0); cowl(A, s*7.2, U(7, -17), -17.6, pi, .34, 1.8); cowl(A, s*7.4, U(7.4, -39), -39.4, pi, .34, 1.8); cowl(A, s*6.4, U(6.4, 36), 38.2, 0, .32, 1.7) if False else None
        for x, z in ((9.6, 38.8), (10.2, -30.0), (9.2, -26.0), (4.6, -39.8), (8.6, 17.2)): hatch(A, s*x, U(x, z), z, .95, 1.4)
        hosereel(A, s*8.2, U(8.2, -23), -23.2, s*pi/2, .42, .66); hosereel(A, s*8.4, U(8.4, 35), 35.6, s*pi/2, .42, .66); hosereel(A, s*9.0, U(9, 13), 15.2, s*pi/2, .42, .66)
        for z in (31.6, 17.6, -9.2, -32.4): bitt(A, s*(13.2 if z > -20 and z < 20 else 12.0), U(12, z), z, 0, .14, .44, .72)
        raft_flat(A, s*9.8, U(9.8, -36)+.24, -36.0, 1.5, 2.7, .18); raft_flat(A, s*10.6, U(10, 42)+.24, 41.6, 1.5, 2.7, .18); A.box(1.6, .95, .75, s*7.4, U(7.4, -30)+.5, -31.6, .05, 'grey', RY(pi/2)); us.paravane(A, s*8.4, U(8, 41)+.5, 43.4, pi)
        # the stands of her two pairs of 10 cm out on her deck: a round step, an eight-sided screen open toward her middle, shell lockers in it
        for x, v, z in HAG[1:3]:
            b = U(x, z); A.lathe([(2.75, b-v-.12), (2.75, -.05), (2.68, 0), (0, 0)], s*x, v, z, 'y', 56, 'grey'); A.lathe([(2.42, 0), (2.42, .04), (2.3, .05)], s*x, v, z, 'y', 48, 'grey'); A.bolts(30, 2.6, s*x, v, z, r=.022)
            k = [(3.35, -1.55), (3.35, 1.55), (1.5, 3.45), (-1.7, 3.45)]; q = [(-1.7, -3.45), (1.5, -3.45), (2.35, -2.6)]+[(2.35, -2.6)][:0]; o = S_([(x+a, z+c) for a, c in [(-1.9, -4.0), (1.2, -4.0), (2.2, -3.3)]], s); screen(A, o, b-.05, b+1.05, .8, plates=True); o = S_([(x+a, z+c) for a, c in [(2.2, 3.3), (1.2, 4.0), (-1.9, 4.0)]], s); screen(A, o, b-.05, b+1.05, .8, plates=True); lines_on(A, S_([(x+2.2, z-3.2), (x+2.2, z+3.2)], s), U, every=1.3)
            for c in (-3.72, 3.72): [A.locker(s*(x+a), b, z+c, .85, .85, .36, 0 if c < 0 else pi, 'grey') for a in (-1.2, -.1)]


def plinth(A, o, y1):
    """The low house an uptake comes up through: bowed walls, a lipped roof, intakes and doors."""
    f = mirror(o); b = lambda x, z: U(x, z)-.05; A.prism(f, b, y1-.05, 'grey', top=False, bottom=False); deck_plate(A, mirror([(x+.1, z) for x, z in o]), y1, .1); [A.tube([(x*1.004, y, z) for x, z in f], r_, 5, 'grey', closed=True) for y, r_ in ((y1-.7, .026), (FC(0)+.14, .045))]
    for s in (1, -1):
        L_ = Line(S_(o, s)); g = lambda t: t if s > 0 else L_.L-t
        for k, t in enumerate(run_(.9, L_.L-.7, 1.45)): A.push(L_.frame(g(t), FC(0)+1.45, .01)); (louvre(A, 1.0, .85) if k % 3 == 1 else A.port(0, 0, 0, 'z+', .16) if k % 3 == 0 else A.door(0, -1.3, 0, 'z+', .68, 1.55)); A.pop()
        for t in run_(.2, L_.L-.1, 1.45): A.push(L_.frame(g(t), 0, 0)); strap(A, .1, y1-FC(0)-.35, 0, (y1+FC(0))/2, 0, .02); A.pop()


def stack(A, Z, hw, hl, y0, top, L_):
    """An uptake: its skirt, its shell in laps each ringed with a flange, vertical butts between them, a rolled cap and cage, the pipes up its flanks."""
    N = 60; base = oval(hw, hl, N, .27); r = lambda k, y: [(x*k, y, Z+q*k) for x, q in base]
    A.loft([r(1.12, y0-.02), r(1.12, y0+.3), r(1.0, y0+.6), r(1.0, top-1.5)], 'grey', caps=False); A.tube(r(1.12, y0+.27), .035, 5, 'grey', closed=True); head(A, r, top, Z, hw, hl, N, 4.2)
    for i, y in enumerate(run_(y0+2.0, top-2.4, 1.55)):
        A.loft([r(1.0, y-.09), r(1.028, y-.05), r(1.028, y+.05), r(1.0, y+.09)], 'grey', caps=False)
        for j in range(i % 2*3, N, 6): x, q = base[j]; A.tube([(x*1.004, v, Z+q*1.004) for v in (y+.1, min(top-1.55, y+1.45))], .014, 4, 'grey')
    for a, rr, e in L_: x, q = pick(base, hw, hl, a); n = Vector((x/hw, 0, q/hl)).normalized(); X, Z_ = x+n.x*(rr+.1), Z+q+n.z*(rr+.1); steam(A, [(X, y0, Z_), (X, (y0+top)/2, Z_), (X, top-1.0+e, Z_)], rr, .3, 2.6)
    return base, r


def gallery(A, o, y, inner, mid, seams=True):
    """A platform carried round an uptake: the deck between its edge and the shell, holed knees under it, the plated screen."""
    f = rnd(o, 2); w = whole(f) if abs(f[0][0]) < .01 and abs(f[-1][0]) < .01 else mirror(f); mb.deckp(A, f, y, .1, .62); mb.under(A, f, y, .52, mid, 1.05, .5, (.84,)); mb.bulwark(A, f, y, 1.05, closed=False)


def pick(base, hw, hl, a): return base[min(range(len(base)), key=lambda j: abs((math.atan2(base[j][0]/hw, base[j][1]/hl)-a+pi) % (2*pi)-pi))]


def fore_funnel(out):
    A = P('Fore_Funnel'); A.crease = 36; out.append(A); hw, hl = 2.55, 3.3; plinth(A, [(1.6, 14.7), (3.0, 15.2), (3.8, 16.6), (3.8, 21.6), (3.2, 23.4), (1.8, 24.0)], 10.3)
    stack(A, FAZ, hw, hl, 10.3, FA, ((.3, .16, 1.9), (-.3, .16, 1.9), (.62, .1, .6), (-.62, .1, .6), (1.9, .13, 1.0), (-1.9, .13, 1.0), (2.15, .13, .9), (-2.15, .13, .9), (pi-.2, .15, 1.6), (pi+.2, .15, 1.6)))
    # the lower platform, broad and eight-sided, for her light guns and the hooded sights; the upper, for lamps
    gallery(A, [(0, 13.2), (3.2, 13.2), (5.2, 14.4), (6.1, 16.4), (5.3, 18.4), (4.9, 19.8), (5.4, 21.4), (5.4, 23.2), (4.2, 24.6), (2.4, 24.7), (0, 24.7)], LP, None, FAZ)
    gallery(A, [(0, 15.0), (2.4, 15.0), (4.2, 16.0), (4.9, 18.0), (4.9, 20.4), (4.2, 22.4), (2.4, 23.7), (0, 23.7)], UP, None, FAZ)
    for s in (1, -1):
        for x, y, z, _ in A2[2:4]: A.lathe([(.85, 0), (.85, .05), (.76, .06), (0, .06)], s*x, y-.02, z, 'y', 30, 'grey')
        mb.hooded(A, s*4.0, LP, 19.6, s*pi/2); A.locker(s*3.4, LP, 14.4, .9, .7, .42, pi, 'grey'); A.locker(s*3.7, LP, 22.0, .8, .7, .42, s*pi/2, 'grey'); big_glasses(A, s*2.0, LP, 24.1, s*.3, .12); mushroom(A, s*1.6, LP, 14.6, .26, .8)
        x, z = 3.95, 18.6; A.lathe([(.72, 0), (.72, .1), (.55, .18), (.55, .75), (.72, .84), (.72, .92), (0, .92)], s*x, UP, z, 'y', 34, 'grey'); _L0.append(('sl_jpn110', s*x, UP+.92, z, s)); tb.lamp_sight(A, s*3.9, UP, 21.2, s*1.3); big_glasses(A, s*3.3, UP, 16.6, s*2.2, .12); A.locker(s*1.6, UP, 23.3, .8, .7, .42, 0, 'grey')
        for (x0, z0), (x1, z1) in (((3.7, 16.4), (5.2, 15.6)), ((3.75, 21.6), (4.9, 22.6))): A.tube([(s*x0, 10.3, z0), (s*x1, LP-.12, z1)], .11, 10, 'grey'); A.tube([(s*x1*.93, LP+1.05, z1), (s*x1*.86, UP-.12, lerp(z1, FAZ, .12))], .07, 8, 'grey')
        ladderway(A, s*2.9, 22.9, LP, 21.0, LP+2.4, .5) if False else A.rungs(s*1.0, LP+.1, UP+.05, FAZ+hl+.02, 'z+', .42, .33, .12); A.lathe([(.12, 0), (.12, .35), (.2, .6), (.2, .7), (0, .7)], s*.7, 22.6, FAZ+hl+.45, 'y', 14, 'brass'); A.tube([(s*.7, 21.2, FAZ+hl+.1), (s*.7, 22.6, FAZ+hl+.45)], .05, 7, 'grey')
    A.box(1.9, .06, .7, 0, 22.55, FAZ+hl+.4, .01, 'dark')
    with A.at(T(-2.62, 0, FAZ+.6) @ RY(-pi/2)): fn.cage(A, T(0, 0, 0), UP+.1, FA-.2, .42, .16, True)


def after_funnel(out):
    A = P('After_Funnel'); A.crease = 36; out.append(A); hw, hl = 2.55, 3.1; plinth(A, [(1.4, .6), (2.8, 1.0), (3.5, 2.4), (3.5, 8.6), (2.9, 10.4), (1.6, 11.0)], 9.4)
    stack(A, FBZ, hw, hl, 9.4, FB, ((.3, .13, .8), (-.3, .13, .8), (1.15, .15, 1.2), (-1.15, .15, 1.2), (1.5, .1, -1.5), (-1.5, .1, -1.5), (2.3, .17, 1.9), (-2.3, .17, 1.9), (pi-.2, .12, 1.0), (pi+.2, .12, 1.0)))
    gallery(A, [(0, .9), (2.4, .9), (4.4, 1.4), (5.6, 2.6), (5.3, 4.2), (4.5, 5.4), (4.3, 7.6), (3.9, 9.4), (2.4, 10.5), (0, 10.5)], LP, None, FBZ)
    for s in (1, -1):
        x, y, z, _ = A2[4]; A.lathe([(.85, 0), (.85, .05), (.76, .06), (0, .06)], s*x, y-.02, z, 'y', 30, 'grey'); sight95(A, s*3.6, LP, 6.6, s*1.4); big_glasses(A, s*3.2, LP, 9.2, s*.8, .12); A.locker(s*2.2, LP, 1.4, .9, .7, .42, pi, 'grey'); A.tube([(s*3.4, 9.4, 2.6), (s*4.7, LP-.12, 2.4)], .11, 10, 'grey'); A.tube([(s*3.4, 9.4, 8.4), (s*3.8, LP-.12, 8.8)], .1, 10, 'grey')
        A.prism(S_([(2.2, FBZ+1.6), (3.2, FBZ+1.4), (3.2, FBZ-1.0), (2.4, FBZ-1.0)], s)[::-1], 18.95, 19.0, 'dark'); lines_on(A, S_([(3.15, FBZ-.95), (3.15, FBZ+1.4)], s), 19.0, every=.8)
    with A.at(T(2.62, 0, FBZ+.2) @ RY(pi/2)): fn.cage(A, T(0, 0, 0), LP+.1, FB-.2, .42, .16, True)


# ---- her boats, and the cradles they lie in ---------------------------------------------------------------------------------------------------------------------------------
def boats(out):
    A = P('Boats'); out.append(A)
    for s in (1, -1):
        x, z = 5.3, 4.6; v = U(x, z); fn.chocks(A, s*x, v, z, 11.0, 2.7, 1.45, 0, .5); (fn.motor_boat(A, s*x, v+.5, z, 0, 11.0, 2.7, 1.45) if s > 0 else seabee(A, s*x, v+.5, z, 11.0, 2.7, 1.45))
        x, z = 7.95, 3.4; v = U(x, z); fn.chocks(A, s*x, v, z, 9.0, 2.2, .95, 0, .5); fn.open_boat(A, s*x, v+.5, z, 9.0, 2.2, .95, 0, power=s < 0, oars=s > 0, nested=(6.4, 1.6, .65) if s > 0 else None)
        x, z = 1.7, -3.4; v = U(x, z); fn.chocks(A, s*x, v, z, 6.4, 1.8, .8, 0, .42); fn.open_boat(A, s*x, v+.42, z, 6.4, 1.8, .8, 0, oars=True)
        x, z = 10.4, -30.4; v = U(x, z); fn.chocks(A, s*x, v, z, 9.0, 2.35, .95, 0, .5); fn.open_boat(A, s*x, v+.5, z, 9.0, 2.35, .95, 0); [fn.davit(A, s, s*12.0, v-.05, z+e, 1.9, 4.0, foot=None) for e in (-3.4, 3.4)]


# ---- her rigging ---------------------------------------------------------------------------------------------------------------------------------------------------------------
def rigging(out):
    w = P('Rigging'); out.append(w); Y = ab.YD+.1
    def aerial(A, B, sag=1.0, n=14, ins=(.05, .95)):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .013, 4, 'rail')
        for t in ins: c = pt(t); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.055, -.22), (.035, -.12), (.055, -.03), (.035, .05), (.055, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
    for s in (1, -1):
        for x0, x1 in ((9.3, 8.6), (7.4, 6.4), (5.6, 4.2)): aerial((s*x0, Y, 31.7+.28*(9.3-x0)), (s*x1, 30.9, MZ), .9)
        for t in (.3, .42, .54, .66, .78, .9): x, z = lerp(3.3, 9.6, t), lerp(33.4, 31.6, t); w.rod((s*x, Y-.45, z), (s*(3.6+1.9*t), ab.PA+1.1, 27.4-1.4*t), .009, 3, 'rail')
        w.rod((s*.3, 30.2, MZ-.4), (s*10.6, U(10.6, -16), -16.0), .018, 4, 'rail'); w.rod((s*.3, 30.2, MZ+.2), (s*9.6, U(9.6, 1.6), 1.6), .018, 4, 'rail'); w.rod((s*.05, 41.0, MZ-1.2), (s*8.4, 31.05, MZ), .012, 4, 'rail')
        for z0, z1, y in ((FAZ-1.6, 13.0, FA-1.8), (FBZ+1.6, 13.4, FB-1.8), (FBZ-1.6, -6.0, FB-1.8)): w.rod((s*2.4, y, z0), (s*9.8, U(9.8, z1), z1), .012, 4, 'rail')
    b = MD(0, 124.0)+7.0; w.tube([(0, 41.0, MZ-1.3)]+[(0, lerp(41.0, 11.4, t)-5.5*t*(1-t), lerp(MZ-1.3, -122.0, t)) for t in (.25, .5, .75)]+[(0, 10.6, -122.6)], .012, 4, 'rail'); w.tube([(0, lerp(42.0, b, t)-4.0*t*(1-t), lerp(32.4, 124.4, t)) for t in (0, .25, .5, .75, 1)], .012, 4, 'rail'); w.tube([(0, lerp(40.6, 41.4, t)-3.0*t*(1-t), lerp(MZ-1.2, 32.0, t)) for t in (0, .25, .5, .75, 1)], .012, 4, 'rail')
