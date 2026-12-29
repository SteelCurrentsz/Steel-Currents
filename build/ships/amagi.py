"""Steel Currents: Naval Battles. The battlecruiser Amagi as she might have gone to war: laid down at Yokosuka in 1920,
broken on her slip by the earthquake of 1923, and here finished and rebuilt as the Nagatos were. Ten 41 cm in five twins,
sixteen 14 cm in casemates, eight twin 12.7 cm about her bridge and her one swept funnel, twin, triple and single 25 mm.

Nothing of her is to be measured. Her hull is her design's and her sister Akagi's (amagi_lines.py). Her tower bridge
(amagi_bridge.py), her funnel, her light guns' deck, her after tower and her mast (amagi_works.py) are laid out on a picture the owner
gave of a detailed model of her: looked at only, and drawn afresh. What battleships of her navy had alike (anchors and cables,
casemates, scuttles, quarterdeck gear) is read out of ijn_rebuilt.py with her own places put in.
Metres: x to port, z ahead of her middle, y over her waterline."""
import os, re, types
import amagi_bridge as ab, amagi_works as aw, mutsu_bridge as mb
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
_r("(('t36', 't36a', 't36a', 't36a', 't36a', 't36')[i]", "(('t41', 't41r', 't41r', 't41r', 't41')[i]"); _r('0 if i < 3 else pi)', '0 if i < 2 else pi)'); _r('sg*(.52 if i < 5 else 2.65)', 'sg*(.52 if i < 6 else 2.62)'); _r("(('c15', f'Casemate" if False else "('c15', f'Casemate", "('c14', f'Casemate"); _r('HAG = [(8.0, HA, 26.5), (4.45, PA, -46.4)]', f'HAG = [({ab.GUN[0]}, {ab.GP}, {ab.GUN[1]+ab.DZ:.2f}), (12.2, 7.0, 17.7), (12.4, 7.0, 8.7), ({aw.AGUN[0]}, {aw.G0}, {aw.AGUN[1]})]'); _r("('h127t', f'Flak", "('h127t', f'Flak")
_s = re.sub(r'\nA3 = \[.*', '\nA3 = [(7.0, None, 82.0, .4), (10.2, None, 58.6, .9), (10.6, None, -63.4, 1.9), (8.7, None, -84.0, 2.2)]', _s, count=1); _s = re.sub(r'\nA2G = \[.*', '\nA2G = []', _s, count=1)
_s = re.sub(r'\nAG1 = \[.*\n.*', '\nAG1 = [(4.6, 92.6, .4), (9.7, 42.7, 1.2), (8.7, 38.6, 1.4), (13.2, -10.6, 1.6), (7.6, -92.6, 2.4), (6.2, -99.4, 2.6)]', _s, count=1); _s = re.sub(r"\nSEATS \+= \[\('aa25d'.*", '', _s, count=1); _r('(FCD(x, z) if v is None else v)+.03', '(deck_at(x, z) if v is None else v)+.03')
_r('for n in (2, 3, 4, 5):  ', 'for n in ():  '); _r('z > ZB or z < -51', 'z > ZB or z < -45')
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
             ("one_anchor(F, sg, 92.4, 5.7); one_anchor(F, sg, 88.0, 5.6, 1.05)", "one_anchor(F, sg, 110.6, 5.6); one_anchor(F, sg, 106.0, 5.5, 1.05)"), ("z = 95.6; e = ME(z)", "z = 114.4; e = ME(z)"), ("[(v-T0, F0-L.stem(v/FT)) for v in (7.4, 8.4, 9.69, 11.2, 12.8, 14.3, 15.8, 17.2, 18.2)]", "[(L.k(f)*FT-T0+.03+.12*i/14, F0-f) for i, f in ((i, 8.7+5.6*(i/14)**1.4) for i in range(14, 0, -1))]+[(v-T0, F0-L.stem(v/FT)) for v in [lerp(5.6, 17.8, i/28) for i in range(29)]]"), ("bilge_keel(K, L, -36, 32, y=lambda z: -7.55", "bilge_keel(K, L, -42, 40, y=lambda z: -7.5")): _r(a, b)
_m = types.ModuleType('fuso_for_amagi'); _m.__file__ = _p; exec(compile(_s, _p, 'exec'), _m.__dict__)
globals().update({k: v for k, v in _m.__dict__.items() if not k.startswith('__')})
import fine as fn, takao_bridge as tb
from common import Scuttles
from fine import *
from bearn import run_
from mutsu import head, curve
from kongo import seabee
import ijn_fine as jf
pu, rnd, S_ = mb.pu, mb.rnd, mb.S_
U = lambda x, z: FCD(x, z)
KINDS = {**jn.KINDS, **jf.KINDS, 't100h': (jn.turret100, 2)}
# her light guns: single ones about her bridge, on the long house and on the two stages abaft her funnel, pairs on her signal deck and the deck round her funnel
A2 = [(*ab.A25[2], 1.9)]+[(x, aw.AAD, z+aw.FDZ, a) for x, z, a in aw.A25F]
A1 = [(*ab.A25[0], 1.4), (*ab.A25[1], 1.5)]+[(-x, y, z+aw.FDZ, a) for (x, y, z), a in zip(aw.AG, (2.4, 1.7))]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, v, z, a) in enumerate(A2): SEATS.append(('aa25d', f'Twin25_{s}{i+1}', sg*x, v+.04, z, sg*a))
    for i, (x, v, z, a) in enumerate(A1): SEATS.append(('aa25s', f'Tower25_{s}{i+1}', sg*x, v+.04, z, sg*a))
for i, y in enumerate((19.45, 15.65)): SEATS.append(('aa25s', f'Stage25_{i+1}', 0, y+.04, -.7+aw.FDZ, pi))
_n = lambda k: sum(q[0] == k for q in SEATS); WORD = dict(enumerate('no one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty twenty-one twenty-two twenty-three twenty-four'.split()))
SHEET = {'main': ['t41', 't41r'], 'sec': ['c14'], 'aa': [
    ('h127t', '127 mm/40 Type 89', 127, 3.2, 7400, 'ha', (-.14, 1.57), ['Eight twin 12.7 cm/40 Type 89 in shields, four a side from her bridge to her after tower: dual purpose,', 'at aircraft and at ships alike.'], 'dp'),
    ('aa25t', '25 mm Type 96 triple', 25, .16, 3000, 'aa', (-.175, 1.396), [f'{WORD[_n("aa25t")].capitalize()} triple 25 mm Type 96 in tubs on her forecastle and quarterdeck.']),
    ('aa25d', '25 mm Type 96 twin', 25, .16, 3000, 'aa25d', (-.175, 1.396), [f'{WORD[_n("aa25d")].capitalize()} pairs, on her signal deck and on the deck round her funnel.']),
    ('aa25s', '25 mm Type 96 single', 25, .22, 3000, 'aa25s', (-.175, 1.396), [f'And {WORD[_n("aa25s")]} singles, about her bridge, her funnel and her weather decks.'])]}
FIT = dict(seed=41, dense=1.3, bridges=('Fighting_Bridge', 'Lower_Platforms', 'Lamp_Deck', 'Director_Platform', 'Tower', 'Signal_Deck'))
VIEWS = {'bow': ((-78, 30, 186), (0, 9, 40), 32), 'quarter': ((82, 34, -188), (0, 7, -34), 32), 'port': ((320, 18, 0), (0, 13, 0), 46), 'stbd': ((-320, 18, 0), (0, 13, 0), 46), 'top': ((0, 340, 0), (0, 0, .01), 44), 'tower': ((-40, 30, 88), (0, 23, 34), 42), 'toweraft': ((36, 36, -4), (0, 23, 28), 46), 'foot': ((-24, 16, 60), (-3, 11, 34), 46),
         'photo': ((-46.4, 20.7, 37.4), (25.8, 20.6, 4.7), 87.4, .07), 'funnels': ((46, 28, 22), (0, 16, 8), 60), 'funnelf': ((-28, 30, 0), (0, 16, 14), 46), 'mid': ((90, 15, 6), (0, 13, 6), 30), 'waist': ((-32, 24, -12), (-3, 10, 4), 48), 'after': ((-30, 26, -42), (0, 14, -13), 44), 'aftp': ((28, 28, 8), (0, 14, -12), 46), 'turrets': ((26, 24, 108), (0, 9, 60), 42), 'gunaft': ((22, 26, -92), (0, 8, -58), 46), 'ha': ((26, 14, 18), (12, 8, 5), 40),
         'side': ((56, 12, 56), (12, 5, 26), 40), 'quarterdeck': ((34, 28, -140), (0, 5, -92), 44), 'stern': ((-30, 13, -156), (0, 2, -114), 38), 'under': ((-48, -16, -150), (0, -5, -102), 34), 'ahead': ((0, 16, 214), (0, 20, 30), 20), 'fcsl': ((28, 24, 138), (0, 7, 92), 44), 'cas': ((36, 10, 50), (12, 5, 30), 36)}
LAMPS = []; _L0 = []


def cleared(out, names, x, z, r):
    """Takes off her deck whatever small fitting of hers lies where a gun's stand has come (`r` round it, on either side)."""
    for p in out:
        if p.name not in names: continue
        n = len(p.V); up = list(range(n))
        def root(i):
            while up[i] != i: up[i] = up[up[i]]; i = up[i]
            return i
        for f in p.F:
            a = root(f[0])
            for i in f[1:]: up[root(i)] = a
        bad = {root(i) for i, (u, v, w) in enumerate(p.V) if v < U(x, z)-.25 or math.hypot(abs(u)-x, w-z) > r}; d = r-.45
        def across(f):                                                                      # a length of her rails that runs through the stand
            q = [p.V[i] for i in f]
            if min(v[1] for v in q) < U(x, z)+.2: return False
            for (a, _, c), (b, _, e) in zip(q, q[1:]+q[:1]):
                a, b = abs(a)-x, abs(b)-x; c, e = c-z, e-z; l = (b-a)**2+(e-c)**2; t = max(0, min(1, -(a*(b-a)+c*(e-c))/l)) if l > 1e-9 else 0
                if math.hypot(a+(b-a)*t, c+(e-c)*t) < d: return True
            return False
        k = [i for i, f in enumerate(p.F) if root(f[0]) in bad and not across(f)]; p.F = [p.F[i] for i in k]; p.M = [p.M[i] for i in k]


def battery_end(out):
    """The plate across the narrow step where her casemates' wall runs in behind the shell at the break."""
    A = next(p for p in out if p.name == 'Casemates')
    for sg in (1, -1):
        A.loft([[(sg*x, y, z) for x, z in ((L.half(ZB, y)-.004, ZB-.02), (L.half(ZB, y)-.3, ZB-.02), (L.half(ZB, y)-.3, ZB+.012), (L.half(ZB, y)-.004, ZB+.012))] for y in (3.4, 4.1, 4.8, 5.5, 6.1, 6.69)], 'grey', caps=True)


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=34); H.crease = 40; out.append(H); dk(top, lambda z: 'wood'); dk(low, lambda z: 'wood' if z < -45 else 'grey')
    dk([(x, FC(z)+.0, z) for x, z in D1C], lambda z: 'wood'); LAMPS.clear(); _L0.clear(); _m.scuttle = sc = Scuttles(H)
    for f in (underwater, on_side, lambda out: sc.done(), casemates, battery_end, forecastle, waist, ab.tower): f(out)
    aw.midships(out, U, _L0); aw.after_tower(out, U); aw.mainmast(out, U)
    for f in (boats, quarterdeck, rigging): f(out)
    for x, z, r in [(x, z, 3.3) for x, _, z in HAG[1:3]]+[(x, z, 1.75) for x, z, _ in AG1[1:4]]: cleared(out, ('Casemates', 'Forecastle'), x, z, r)
    LAMPS.extend(_L0); x, z = ab.SL; LAMPS.extend(('sl_jpn110', s*x, ab.PB+.68, z, s) for s in (1, -1))
    return out, stand(out, SEATS, KINDS, crease_by={'t41': 32, 't41r': 32, 'c14': 30, 'h127t': 34})


# ---- her deck from the bridge to the break ------------------------------------------------------------------------------------------------------------------
def tub(A, x, z, v, R, s, a0, a1, foot=.0, lk=5):
    """A light gun's stand on her deck: a round plate, its splinter screen with laps and stiffeners, ready lockers inside."""
    A.lathe([(R+.04, -.35-foot), (R+.04, .02), (1.1, .021), (1.1, .05), (1.0, .07), (0, .07)], s*x, v-.02, z, 'y', 40, 'grey'); q = (a0, a1) if s > 0 else (2*pi-a1, 2*pi-a0); screen(A, ring_of(s*x, z, R, *q, 26), v-.05, v+1.05, .8, plates=True); lockers(A, s*x, v, z, R, lk, q[0]+.5, q[1]-.5, .6, .55)


def eight(A, x, z, v, R=1.5, h=.95):
    """A single gun's eight-sided tub: a plate a hand off her deck, eight flat screens bent out a little at the head, a gap to get in by, a locker outside it."""
    q = lambda k: [(x+R*k*math.sin(pi/8+pi/4*i), z+R*k*math.cos(pi/8+pi/4*i)) for i in range(8)]; f = q(1); A.prism(f, U(x, z)-.12, v, 'grey', bottom=False); s = 1 if x > 0 else -1; j = 5 if s > 0 else 1; e = [f[(j+i) % 8] for i in range(1, 9)]
    for a, b in zip(e, e[1:]):
        hi = lambda p, y, k: (x+(p[0]-x)*k, y, z+(p[1]-z)*k)
        for d in (0, .035): A.add([hi(a, v-.02, 1-d), hi(b, v-.02, 1-d), hi(b, v+h, 1.05-d), hi(a, v+h, 1.05-d)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey')
        A.tube([hi(a, v+h, 1.035), hi(b, v+h, 1.035)], .032, 5, 'grey'); A.beam(hi(a, v, 1.0), hi(a, v+h, 1.05), .05, .05, 'grey'); m = ((a[0]+b[0])/2, (a[1]+b[1])/2); A.beam(hi(m, v, .97), hi(m, v+h*.9, 1.0), .035, .06, 'grey')
    A.lathe([(.7, 0), (.7, .05), (.62, .07), (0, .07)], x, v-.02, z, 'y', 28, 'grey'); A.locker(x-s*(R+.55), v-.1, z+.2, .95, .8, .45, s*pi/2, 'grey')


def waist(out):
    A = P('Waist'); A.crease = 34; out.append(A); barbette(A, 2, FC(-27.9))
    for s in (1, -1):
        for i, (x, _, z, _) in enumerate(A3): tub(A, x, z, deck_at(x, z), 1.98, s, *((-.5, pi+.5) if i > 1 else (.2, pi+1.2)))
        for x, z, _ in AG1[1:4]: eight(A, s*x, z, deck_at(x, z)+.02)
        for x, z, r, h in ((10.2, 34.2, .4, 1.1), (9.0, 13.2, .4, 1.1), (7.6, 14.6, .34, .95), (6.9, -17.6, .42, 1.1), (5.6, -20.6, .4, 1.1), (9.6, -20.0, .34, .95), (8.0, -34.0, .42, 1.1), (6.2, -36.6, .36, 1.0), (3.4, -37.4, .4, 1.05), (9.6, -40.2, .34, .95), (4.4, -42.4, .32, .9)): mushroom(A, s*x, U(x, z), z, r, h)
        cowl(A, s*8.6, U(8.6, 12), 11.6, 0, .36, 2.0); cowl(A, s*9.4, U(9.4, -15), -15.4, pi, .34, 1.8); cowl(A, s*7.4, U(7.4, -39), -39.4, pi, .34, 1.8)
        for x, z in ((6.6, 44.2), (10.6, -26.6), (9.2, -23.6), (4.6, -39.8), (10.9, 13.2), (3.9, 45.6)): hatch(A, s*x, U(x, z), z, .95, 1.4)
        hosereel(A, s*11.4, U(11.4, -16), -16.4, s*pi/2, .42, .66); hosereel(A, s*10.6, U(10.6, 34), 32.0, s*pi/2, .42, .66)
        for z in (31.6, 1.6, -13.8, -32.4): bitt(A, s*(13.4 if -20 < z < 20 else 12.0), U(12, z), z, 0, .14, .44, .72)
        raft_flat(A, s*9.8, U(9.8, -36)+.24, -36.0, 1.5, 2.7, .18); A.box(1.6, .95, .75, s*8.4, U(8.4, -30)+.5, -30.6, .05, 'grey', RY(pi/2))
        # the stands of her two pairs of high-angle guns out on her deck: a round step, flat splinter screens open toward her middle, ready lockers against them
        for x, v, z in HAG[1:3]:
            b = U(x, z)-.12; o = [(-2.1, -3.5), (1.0, -3.5), (2.5, -2.3), (2.75, -.8), (2.75, .8), (2.5, 2.3), (1.0, 3.5), (-2.1, 3.5)]; o = [(x+a, z+c) for a, c in o]; q = S_(o, s); A.prism(q, b, v, 'grey', bottom=False); tread(A, q, v, .66); screen(A, q, v-.05, v+1.12, .8, plates=True)
            A.lathe([(2.3, 0), (2.3, .05), (2.15, .06)], s*x, v, z, 'y', 44, 'grey'); A.bolts(30, 2.22, s*x, v+.05, z, r=.022); [A.locker(s*(x-1.3), v, z+c, .95, .85, .4, 0 if c < 0 else pi, 'grey') for c in (-3.2, 3.2)]; A.box(1.0, .16, .5, s*(x-2.45), U(x-2.4, z)+.1, z, .02, 'grey')


# ---- her boats, and the cradles they lie in ---------------------------------------------------------------------------------------------------------------------------------
def boats(out):
    A = P('Boats'); out.append(A)
    for s in (1, -1):
        x, z = 7.95, 1.6; v = U(x, z); fn.chocks(A, s*x, v, z, 13.6, 3.0, 1.6, 0, .55); fn.motor_boat(A, s*x, v+.55, z, 0, 13.6, 3.0, 1.6)
        x, z = 11.75, .2; v = U(x, z); fn.chocks(A, s*x, v, z, 9.0, 2.4, 1.0, 0, .55); fn.open_boat(A, s*x, v+.55, z, 9.0, 2.4, 1.0, 0, oars=True)
        x, z = 10.4, -32.0; v = U(x, z); fn.chocks(A, s*x, v, z, 9.0, 2.35, .95, 0, .5); fn.open_boat(A, s*x, v+.5, z, 9.0, 2.35, .95, 0); [fn.davit(A, s, s*12.0, v-.05, z+e, 1.9, 4.0, foot=None) for e in (-3.4, 3.4)]


# ---- her rigging ---------------------------------------------------------------------------------------------------------------------------------------------------------------
def rigging(out):
    w = P('Rigging'); out.append(w); Y = ab.YD+.1; tz = lambda y: aw.topm(y)[2]; ft = 33.2+ab.DZ
    def aerial(A, B, sag=1.0, n=14, ins=(.05, .95)):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .013, 4, 'rail')
        for t in ins: c = pt(t); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.055, -.22), (.035, -.12), (.055, -.03), (.035, .05), (.055, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
        return pt
    for s in (1, -1):
        # the flat aerials from the spreaders on her mast to the corners of her foretop, their leads down before the funnel
        for x0, x1 in ((2.35, 3.4), (.9, 1.2)):
            f = aerial((s*x0, 37.1 if x0 > 2 else 41.2, 30.3+ab.DZ if x0 > 2 else 32.0+ab.DZ), (s*x1, 37.4, -6.6), 1.6); p = f(.42); w.rod(tuple(p), (s*1.6, aw.AAD+.4, 20.4), .011, 4, 'rail')
        # signal halyards off her yard to the signal deck's rail and to the light guns' deck
        for t in (.3, .44, .58, .72, .86, .98): x, z = lerp(2.9, 9.0, t), lerp(32.4, 26.2, t)+ab.DZ; w.rod((s*x, Y-.55*(1-t)-.1, z), (s*6.1, aw.AAD+.95, 20.1+.8*t), .009, 3, 'rail')
        w.rod((s*.3, 32.4, -11.2), (s*12.6, U(12.6, -24), -22.0), .016, 4, 'rail'); w.rod((s*.3, 32.2, -11.4), (s*11.6, U(11.6, -26), -27.0), .016, 4, 'rail'); w.rod((s*4.1, 46.85, tz(46.9)), (s*7.0, 36.3, tz(36.2)), .011, 4, 'rail'); w.rod((s*.05, 53.8, tz(53.8)), (s*4.1, 47.0, tz(46.9)), .011, 4, 'rail')
        w.rod((s*2.3, 27.4, 8.6), (s*5.9, aw.HR+.1, 12.2), .012, 4, 'rail'); w.rod((s*2.3, 27.2, 3.0), (s*5.7, aw.HR+.1, 2.2), .012, 4, 'rail'); aerial((s*5.5, 32.85, -16.85), (s*8.4, U(8.4, -40)+2.2, -40.4), .8); w.tube([(s*8.4, U(8.4, -40)-.05, -40.4), (s*8.4, U(8.4, -40)+2.3, -40.4)], .05, 7, 'grey')
    b = MD(0, 124.0)+7.0; z0 = 36.5+ab.DZ
    w.tube([(0, 47.0, tz(47)-.1)]+[(0, lerp(47.0, 10.6, t)-6.5*t*(1-t), lerp(tz(47)-.1, -122.6, t)) for t in (.25, .5, .75)]+[(0, 10.6, -122.6)], .012, 4, 'rail'); w.tube([(0, lerp(ab.DT+.2, b, t)-4.0*t*(1-t), lerp(z0+1.6, 124.4, t)) for t in (0, .25, .5, .75, 1)], .012, 4, 'rail'); w.tube([(0, lerp(50.0, ab.DT+.3, t)-3.0*t*(1-t), lerp(tz(50)+.1, z0-1.5, t)) for t in (0, .25, .5, .75, 1)], .012, 4, 'rail')
