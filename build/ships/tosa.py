"""Steel Currents: Naval Battles. The battleship Tosa as she would have been finished: ten 41 cm in five twins, twenty 14 cm in
casemates on two decks, four 8 cm high-angle guns, one tall funnel, seven-legged fore mast (tosa_bridge.py) and a pole mainmast
on a tripod before her after control. The treaty stopped her in 1922, and she went down as a target in 1925.

Her published figures give her size and her guns; photographs of her hull under tow in 1922 and 1925, of the Nagato and the Mutsu
as new, and pictures of models of the Kaga class show what those figures leave out. The gear all battleships of her navy had
alike is read out of fuso42.py with her own places put in; her hull stands on tosa_lines.py. What is under her decks' edge between
the guns, and where her boats lay, is worked out. Metres: x to port, z ahead of her middle, y over her waterline."""
import os, re, types
import tosa_bridge as kb, mutsu_bridge as mb
_d = os.path.dirname(os.path.abspath(__file__)); _p = os.path.join(_d, 'fuso42.py'); _s = open(_p).read()
def _r(a, b, n=1):
    global _s; assert _s.count(a) == n, (_s.count(a), a); _s = _s.replace(a, b)
NUM = r'(?<![\w.])-?\d+\.\d+|(?<![\w.])-?\d\d+(?![\w.])'
def _shift(name, f):
    global _s; i = _s.index(f'\ndef {name}('); j = _s.index('\n\n\n', i+5); _s = _s[:i]+re.sub(NUM, lambda m: (lambda v: m[0] if f(v) == v else f'{f(v):.2f}')(float(m[0])), _s[i:j])+_s[j:]
def way(*pts): return lambda v: v if not pts[0][0] <= v <= pts[-1][0] else next(b+(d-b)*(v-a)/(c-a) for (a, b), (c, d) in zip(pts, pts[1:]) if a <= v <= c)
_r('from fuso_lines import', 'from tosa_lines import'); _r('TT = [(56.2, 7.6), (43.5, 11.1), (6.6, 7.7), (-24.8, 9.3), (-53.5, 7.6), (-66.4, 4.5)]', 'TT = [(53.2, 8.05), (39.0, 11.3), (-25.6, 7.25), (-50.2, 10.45), (-64.4, 7.2)]')
# one deck from stem to stern: abaft the flush plating it is the wall over the sill that carries it
_r('MD, ME = K_.MD, K_.ME', 'ME = K_.ME; _md = K_.MD; K_.MD = lambda x, z: _md(x, z) if z > L.zb else L.upper_y(z)+.15*max(0, 1-(x/13)**2)*min(1, ME(z)/9); MD = K_.MD')
_s = re.sub(r'\nC1 = \[.*', '\nCZ = [56.6, 48.9, 41.2, 33.4, 23.6, 15.8]; C1 = [(ME(z)-1.5, z) for z in CZ]; CY = 3.72', _s, count=1); _s = re.sub(r'\nXW = \[.*', '\nXW = [ME(z) for z in CZ]', _s, count=1)
_r("(('t36', 't36a', 't36a', 't36a', 't36a', 't36')[i]", "(('t41r', 't41r', 't41r', 't41r', 't41r')[i]"); _r('0 if i < 3 else pi)', '0 if i < 2 else pi)'); _r('sg*(.52 if i < 5 else 2.65)', 'sg*.52'); _r("('c15', f'Casemate", "('c14', f'Casemate"); _r('HAG = [(7.9, HA, 26.5), (4.25, PA, -46.4)]', 'HAG = []')
for n in ('A3', 'A2G'): _s = re.sub(rf'\n{n} = \[.*', f'\n{n} = []', _s, count=1)
_s = re.sub(r'\nAG1 = \[.*\n.*', '\nAG1 = []', _s, count=1); _s = re.sub(r"\nSEATS \+= \[\('aa25d'.*", '', _s, count=1); _r('for n in (2, 3, 4, 5):  ', 'for n in ():  '); _r('z > ZB or z < -51', 'z > ZB')
_r("; return q if d > 0 else q[::-1]", "; q = [(x-xo+ME(z), z) for x, z in q]; return q if d > 0 else q[::-1]"); _r("W1 = [(4.2, -52.6), (6.6, -52.3), (12.2, -46.8), (12.6, -43.6)]", "SZ = [-117.0, -116.8, -116.2, -115.2, -113.8, -112, -109.4, -106.4, -102.4, -97, -91, -84, -77, -70, -62, -54, -46, -38, -30, -22, -14, -6, 2, 9.6, 14.2]; W1 = [(max(.05, ME(z)-.02), z) for z in SZ]"); _r('for i in range(6, -1, -1)', 'for i in range(5, -1, -1)'); _r('1 if i < 5 else -1', '1', 2)
_r('W1 += [(12.5, 51.6), (11.4, 57.0), (10.6, 62.4)]', 'W1 += [(ME(63.6), 63.6)]'); _r('D1E = cover(W1[1:], [(x, z, 1) for i, (x, z) in enumerate(C1)])', 'D1E = [(max(.05, ME(z))+.05, z) for z in SZ+[15.8+3.98*k for k in range(1, 13)]]')
_r('D1C = [(10.02, ZB)]', 'D1C = [(L.edge(ZB+.05), ZB)]'); _r('+[(4.1, -52.65)]', ''); _r('X0, X1 = L.half(ZB, L.main_y(ZB)), 10.02', 'X0, X1 = L.half(ZB, L.main_y(ZB)), L.edge(ZB+.05)'); _r("zz = [ZB, 70.4, 68.2, 65.4, ze-.05]", "zz = [ZB, 64.7, 64.3, 63.9, ze-.05]"); _r('(9.9, ZB-.1)', '(L.edge(ZB+.05)-.12, ZB-.1)')
_r('[(1.62, L.main_y(z)-.1-CY), (1.62, -.12), (1.52, -.02), (1.4, .03), (0, .03)]', '[(1.46, L.main_y(z)-.1-CY), (1.46, -.08), (1.38, -.02), (1.28, .02), (0, .02)]'); _r('[(0, -.02), (1.5, -.02), (1.5, .1), (0, .1)]', '[(0, -.02), (1.4, -.02), (1.4, .1), (0, .1)]')
_s = '\n'.join(l for l in _s.split('\n') if not l.startswith(('    for a, b in ((W1[2], W1[3]), ((14.7', '    for a, b in (((14.7, 7.8)')))
_r('v = 5.0; flats', 'v = 5.15; flats'); _r("for z in (-9.6 if False else -8.4, 10.6, 24.4): A.rungs(sg*14.7,", "for z in (): A.rungs(sg*14.7,"); _r('for z in (-42, -29.6, -17.6, 6.2, 19.6, 33.4, 49.4, 58.6)', 'for z in ()'); _r('for z in (-45, -38, -22, -8, 9, 23, 38, 47, 55, 65)', 'for z in ()')
_s = '\n'.join(l for l in _s.split('\n') if not l.startswith(("    F.lathe([(.78, 0), (.78, .05), (.7, .07)], 0, U(0, 88.6)", "    F.lathe([(.8, 0), (.8, .05), (.7, .06)], 0, MD(0, -80.6)")))
_r('r = TT[i], 4.62', 'r = TT[i], 5.05'); _r('barbette(F, 5, MD(0, -66.4))', 'barbette(F, 3, FC(-50.2)); barbette(F, 4, FC(-64.4))'); _r('barbette(F, 0, FC(56.2)); barbette(F, 1, FC(43.5))', 'barbette(F, 0, FC(53.2)); barbette(F, 1, FC(39.0))'); _r("K_.lines(F, fr(-46.0 if False else -47.4), fr(-102.4), 1.8); ", ''); _r("    K_.gear(F, tuple(fr(z) for z in (-55.8", "    K_.gear(F, tuple(fr(z) for z in (-54.8"); _r("cowl(F, sg*7.6, U(7.6, 34.4), 34.4, 0, .34, 1.8)", "pass")
_r("[F.beam((sg*(ME(e)-.3), w-.2, e)", "[F.beam((sg*(ME(e)-.3), w-.2, e)")
_shift('underwater', lambda v: v-10.6 if v < -45 else v); _shift('forecastle', way((35.4, 34.6), (47, 45.8), (53, 59.4), (63, 66.4), (72, 78.2), (76, 82.8), (106, 116.6))); _shift('quarterdeck', way((-106.5, -117.1), (-80, -89.6), (-71, -74.6), (-63, -56.6), (-55, -42), (-45, -36)))
for a, b in (("lerp(ZB, 105.8, i/60)", "lerp(ZB, 116.4, i/60)"), ("lerp(ZB, 104.9, i/50)", "lerp(ZB, 115.4, i/50)"), ("lerp(-105.8, ZB-.02", "lerp(-116.4, ZB-.02"), ("strake(F, sg, ZB+.1, 100", "strake(F, sg, ZB+.1, 110"), ("strake(F, sg, ZB, 102, lambda z: 3.1", "strake(F, sg, ZB, 112, lambda z: 3.75"), ("strake(F, sg, -100, ZB", "strake(F, sg, -110, ZB"), ("strake(F, sg, -98, -45", "strake(F, sg, -108, -45"),
             ("z = -44+4.3*i", "z = -48+4.1*i"), ("for i in range(14): z = 74.4+2.06*i", "for i in range(21): z = 67.0+2.06*i"), ("for i in range(10): z = 75.2+2.5*i", "for i in range(16): z = 68.0+2.5*i"), ("for i in range(27): z = -100.6+2.05*i", "for i in range(48): z = -109.0+2.3*i"), ("(75.6, 83, 90, -52, -60, -68, -78, -88)", "(70, 80, 90, 12, -8, -30, -52, -70, -86, -99)"), ("(-58, -40, -19, 8, 21, 36, 55, 79, 93)", "(-80, -44, -12, 11, 45.6, 76, 96)"), ("v, zc, R = .6, -74.4, 4.2", "v, zc, R = .6, -85.0, 4.2"),
             ("one_anchor(F, sg, 92.4, 5.7); one_anchor(F, sg, 88.0, 5.6, 1.05)", "one_anchor(F, sg, 102.4, 5.9); one_anchor(F, sg, 98.0, 5.8, 1.05)"), ("z = 95.6; e = ME(z)", "z = 106.0; e = ME(z)"), ("(7.4, 8.4, 9.69, 11.2, 12.8, 14.3, 15.8, 17.2, 18.2)", "(5.8, 6.8, 8.0, 9.4, 11.1, 12.7, 14.4, 16.2, 17.9)"), ("bilge_keel(K, L, -36, 32, y=lambda z: -7.55", "bilge_keel(K, L, -38, 36, y=lambda z: -7.4")): _r(a, b)
_m = types.ModuleType('fuso_for_tosa'); _m.__file__ = _p; exec(compile(_s, _p, 'exec'), _m.__dict__)
globals().update({k: v for k, v in _m.__dict__.items() if not k.startswith('__')})
import fine as fn, takao_bridge as tb
from fine import *
from bearn import run_
from mutsu import head, curve
from kongo import seabee
import ijn_fine as jf
pu, rnd, S_ = mb.pu, mb.rnd, mb.S_
U = lambda x, z: MD(x, z)


def gun8(b, g):
    """The 8 cm/40 3rd Year Type high-angle single: a turned pedestal, the forked carriage with its pinion arc and handwheels, the short gun in its slipper with the recoil cylinder over it."""
    ty, tz = 1.55, 0.0
    b.lathe([(0, 0), (.78, 0), (.78, .05), (.7, .08), (.5, .16), (.36, .4), (.3, .8), (.34, .98), (.42, 1.02), (.42, 1.1), (0, 1.1)], ax='y', seg=32, mat='grey'); b.bolts(14, .7, 0, .06, 0, r=.024); b.ring(.31, .02, 0, .62, 0, 'y', 28, 5, 'grey')
    for q in (-1, 1):
        b.side([(-.24, 1.08), (.24, 1.08), (.12, ty+.1), (-.12, ty+.1)], .07, q*.22, mat='grey'); b.cyl(.09, .08, q*.27, ty, tz, 'x', 16, .01, 'grey'); b.handwheel(.16, q*.46, 1.32, .18, ax='z', mat='dark', knob=True); b.rod((q*.24, 1.3, .1), (q*.46, 1.32, .16), .02, 6, 'grey')
        b.tube([(q*.34, 1.04, -.3), (q*.5, .72, -.62), (q*.5, .7, -.86)], .024, 6, 'grey'); b.lathe([(0, 0), (.15, 0), (.17, .035), (0, .05)], q*.5, .7, -.86, 'y', 14, 'dark'); b.tube([(q*.28, 1.5, .1), (q*.42, 1.72, .16)], .02, 5, 'grey'); b.cyl(.032, .34, q*.42, 1.76, .1, 'z', 10, .006, 'dark')
    g.box(.24, .24, .95, 0, ty, tz+.02, .03, 'grey'); g.cyl(.062, 1.15, 0, ty+.2, tz+.18, 'z', 14, .012, 'grey'); g.box(.24, .26, .3, 0, ty, tz-.58, .025, 'dark'); g.lathe([(.05, 0), (.05, .03), (0, .03)], 0, ty, tz-.73, '-z', 12, 'brass'); g.tube([(-.13, ty+.05, tz-.66), (-.2, ty-.04, tz-.76)], .014, 5, 'dark')
    g.lathe([(0, .45), (.115, .45), (.115, 1.0), (.1, 1.04), (.092, 1.7), (.074, 2.3), (.062, 2.62), (.07, 2.66), (.07, 2.76), (.04, 2.76), (.038, 2.6), (.038, 2.2), (0, 2.2)], 0, ty, tz, 'z', 20, 'gun'); g.ring(.108, .01, 0, ty, tz+1.02, 'z', 18, 4, 'gun')
    return ty, tz


KINDS = {**jn.KINDS, **jf.KINDS, 's76j': (gun8, 1)}
D2 = kb.D2; FZ, FT_ = 9.4, 24.5
C2 = [(9.6, 24.4, 1), (11.5, 16.4, 1), (11.7, 8.2, -1), (9.0, .4, -1)]; X2 = [10.85, 12.75, 12.95, 10.25]
AAH = [kb.AAG, (10.6, D2, 7.4)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, d) in enumerate(C2): SEATS.append(('c14', f'Upper_{s}{i+1}', sg*x, FC(z)+.12, z, sg*(.42 if d > 0 else 2.72)))
    for i, (x, v, z) in enumerate(AAH): SEATS.append(('s76j', f'Flak_{s}{i+1}', sg*x, v+.05, z, sg*1.57))
SHEET = {'main': ['t41r'], 'sec': ['c14'], 'aa': [
    ('s76j', '8 cm/40 3rd Year Type', 76, 3, 6000, 'ha', (-.122, 1.31), ['Her four 8 cm/40 3rd Year Type high-angle guns: a pair on wings off her bridge\'s house, and a', 'pair on her upper deck abreast her funnel.'], 'dp')]}
FIT = dict(seed=22, dense=1.3, bridges=('Closed_Bridge', 'Bridge_Wings', 'Searchlight_Deck', 'Lookout_Deck', 'Foretop'))
VIEWS = {'bow': ((-72, 28, 176), (0, 9, 36), 32), 'quarter': ((78, 32, -178), (0, 7, -32), 32), 'port': ((300, 18, 0), (0, 14, 0), 46), 'stbd': ((-300, 18, 0), (0, 14, 0), 46), 'top': ((0, 320, 0), (0, 0, .01), 44), 'tower': ((-38, 28, 78), (0, 21, 25), 44), 'toweraft': ((34, 34, -14), (0, 21, 18), 48), 'foot': ((-26, 16, 52), (-4, 10, 24), 48),
         'funnel': ((32, 28, 28), (0, 14, 7), 48), 'waist': ((-34, 26, -22), (0, 10, 0), 50), 'after': ((-28, 26, -44), (0, 15, -14), 48), 'aftp': ((26, 26, 6), (0, 14, -14), 48), 'turrets': ((26, 24, 96), (0, 9, 48), 42), 'gunaft': ((24, 26, -92), (0, 9, -54), 46), 'cas': ((40, 9, 62), (12, 5, 36), 40), 'casu': ((36, 14, 30), (11, 7, 10), 42),
         'quarterdeck': ((32, 26, -132), (0, 5, -86), 44), 'stern': ((-28, 13, -146), (0, 3, -106), 38), 'under': ((-44, -16, -140), (0, -5, -94), 34), 'ahead': ((0, 16, 200), (0, 18, 26), 20), 'fcsl': ((28, 24, 130), (0, 7, 84), 44)}
LAMPS = []


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=34); H.crease = 40; out.append(H); dk(top, lambda z: 'wood'); dk(low, lambda z: 'grey')
    dk([(x, FC(z)+.0, z) for x, z in D1C], lambda z: 'wood'); LAMPS.clear()
    for f in (underwater, on_side, casemates, forecastle, waist, upper_battery, kb.tower, funnel, after_tower, mainmast, boats, quarterdeck, rigging): f(out)
    for s in (1, -1): LAMPS.extend(('sl_jpn110', s*x, y+.66, z, s) for x, y, z in kb.LAMP)
    return out, stand(out, SEATS, KINDS, crease_by={'t41r': 32, 'c14': 30, 's76j': 34})


# ---- her deck abreast the battery and abaft it ------------------------------------------------------------------------------------------------------------------------
def waist(out):
    A = P('Waist'); A.crease = 34; out.append(A); barbette(A, 2, FC(-25.6))
    for s in (1, -1):
        for x, z, r, h in ((12.0, 30.4, .36, 1.0), (13.2, 2.6, .34, .95), (11.0, -5.4, .4, 1.1), (7.2, -17.6, .4, 1.1), (9.6, -22.0, .34, .95), (8.2, -32.0, .42, 1.1), (5.4, -36.4, .36, 1.0), (7.4, -42.6, .4, 1.1), (10.4, -44.0, .34, .95), (3.0, -40.4, .4, 1.05), (3.2, -18.6, .36, 1.0)): mushroom(A, s*x, U(x, z), z, r, h)
        cowl(A, s*8.6, U(8, -12), -12.0, pi, .36, 1.9); cowl(A, s*6.4, U(6.4, -38), -38.6, pi, .34, 1.8); cowl(A, s*10.0, U(10, -28), -28.0, pi, .34, 1.7)
        for x, z in ((12.6, -9.6), (9.4, -17.0), (6.8, -34.6), (9.0, -38.8), (4.8, -43.4)): hatch(A, s*x, U(x, z), z, .95, 1.4)
        hosereel(A, s*8.4, U(8.4, -19), -20.4, s*pi/2, .42, .66); hosereel(A, s*8.8, U(8.8, -46), -46.4, s*pi/2, .42, .66); A.box(1.6, .95, .75, s*8.6, U(8.6, -35)+.5, -36.4, .05, 'grey', RY(pi/2)); A.box(1.5, .95, .7, s*12.2, U(12, -13)+.5, -14.4, .05, 'grey', RY(pi/2))
        for z in (37.0, 6.0, -10.6, -27.0, -42.0): bitt(A, s*(ME(z)-1.1), U(ME(z)-1.1, z), z, 0, .16, .54, .8)
        raft_flat(A, s*11.2, U(11, -33)+.24, -33.0, 1.5, 2.7, .18)
        x, z = 11.6, -21.6; v = U(x, z); fn.chocks(A, s*x, v, z, 9.0, 2.35, .95, 0, .5); fn.open_boat(A, s*x, v+.5, z, 9.0, 2.35, .95, 0); [fn.davit(A, s, s*13.6, v-.05, z+e, 1.9, 4.0, foot=None) for e in (-3.4, 3.4)]


# ---- the upper battery, the deck on it ------------------------------------------------------------------------------------------------------------------------------------
_bay = lambda xg, zg, xo, d: (lambda q: q if d > 0 else q[::-1])([(xo, zg-d*1.1), (xg-1.2, zg+d*1.1), (xg-1.2, zg+d*1.5), (lerp(xg-1.2, xo, .42), zg+d*2.6), (lerp(xg-1.2, xo, .82), zg+d*3.9), (xo, zg+d*5.0)])
W2 = [(4.4, -12.4), (6.0, -11.6), (8.2, -7.0)]+_bay(*C2[3][:2], X2[3], -1)[1:]+_bay(*C2[2][:2], X2[2], -1)+[(13.0, 12.2)]+_bay(*C2[1][:2], X2[1], 1)[:-1]+[(12.0, 21.0), (11.2, 22.6)]+_bay(*C2[0][:2], X2[0], 1)[:-1]+[(9.8, 29.2), (8.6, 32.4), (6.4, 37.0), (5.2, 40.0)]
def upper_battery(out):
    """The house her upper 14 cm stand in, wide abreast the funnel and drawn in at either end, each gun half out of its corner; its roof is her boat deck, bulwarked round the boats."""
    A = P('Upper_Battery'); A.crease = 34; out.append(A); o = mirror(W2); A.prism(o, lambda x, z: U(x, z)-.06, D2-.04, 'grey', top=False, bottom=False); e = [(4.4, -12.6), (6.1, -11.8), (8.4, -7.0), (10.4, -4.2), (10.55, 1.0), (10.6, 2.5), (13.1, 2.9), (13.15, 8.8), (13.2, 12.2), (12.95, 17.0), (12.4, 21.0), (11.4, 22.8), (11.0, 25.0), (10.3, 28.0), (8.9, 32.4), (6.6, 37.2), (5.3, 40.2)]; deck_plate(A, mirror(e), D2, .1, 'wood'); L_ = Line(W2)
    for s in (1, -1):
        A.tube([(s*(x+.02), U(x, z)+.1, z) for x, z in W2[1:]], .05, 5, 'grey'); A.tube([(s*(x+.02), D2-.5, z) for x, z in W2[1:]], .026, 5, 'grey')
        for x, z, d in C2: A.lathe([(1.44, -.1), (1.44, .03), (1.3, .06), (0, .06)], s*x, FC(z)+.1, z, 'y', 36, 'grey'); A.lathe([(0, 0), (1.4, 0), (1.4, .1), (0, .1)], s*x, D2-.2, z, 'y', 36, 'grey')
        for a, b in zip(W2, W2[1:]):
            l = math.dist(a, b); g = any(abs((a[1]+b[1])/2-z-d*1.4) < 1.3 for _, z, d in C2)
            if l > 1.9 and not g: a_, b_ = (a, b) if s > 0 else (b, a); [(A.push(Line([(s*a_[0], a_[1]), (s*b_[0], b_[1])]).frame(t, FC(0)+1.55, .01)), A.port(0, 0, 0, 'z+', .16), A.pop()) for t in run_(.8, l-.5, 1.5)]
        for a, b, t in ((W2[1], W2[2], .5), (W2[-2], W2[-1], .5), (W2[-4], W2[-3], .6)): a_, b_ = (a, b) if s > 0 else (b, a); q = Line([(s*a_[0], a_[1]), (s*b_[0], b_[1])]); A.push(q.frame(q.L*t, FC(0)+.16, .012)); A.door(0, 0, 0, 'z+', .74, 1.65); A.pop()
        lines_on(A, S_([p for p in [(x-.12, z) for x, z in e] if p[1] > 13 or p[1] < 1.5][:5], s), D2, every=1.6); lines_on(A, S_([(x-.12, z) for x, z in e if z > 13], s), D2, every=1.6)
        c = S_([(9.9, 1.6), (12.4, 3.4), (12.95, 8.8), (13.0, 12.4)], s); screen(A, c, D2-.05, D2+1.15, .9, plates=True)                              # the plated bulwark abreast the boats and the high-angle guns
        x, v, z = AAH[1]; A.lathe([(1.0, 0), (1.0, .05), (.9, .06), (0, .06)], s*x, v-.02, z, 'y', 32, 'grey'); [A.locker(s*12.3, v, zz, .85, .8, .45, s*pi/2, 'grey') for zz in (5.4, 9.8)]
        A.rungs(s*8.35, FC(0)+.2, D2+.0, -5.6, 'x+' if s > 0 else 'x-', .42, .33, .13) if False else A.stairs((s*7.4, U(7.4, -14), -13.6), (s*6.8, D2, -10.4), .7)
        for x, z, r, h in ((8.8, 25.6, .4, 1.1), (6.8, 33.6, .36, 1.0), (4.4, 34.4, .34, .95), (6.4, 15.6, .36, 1.0), (9.4, 12.4, .34, .95), (3.4, -10.2, .4, 1.1)): mushroom(A, s*x, D2, z, r, h)
        cowl(A, s*7.6, D2, 28.4, 0, .36, 2.0); cowl(A, s*5.0, D2, 15.8, 0, .34, 1.9); hosereel(A, s*8.4, D2, 30.4, s*1.2, .4, .6); hatch(A, s*9.2, D2, 22.4, .9, 1.3); hatch(A, s*5.6, D2, 37.0 if False else 35.6, .85, 1.2)
    z, y1 = TT[1]; A.ring(5.08, .05, 0, D2+.05, z, 'y', 72, 5, 'grey')


# ---- her funnel --------------------------------------------------------------------------------------------------------------------------------------------------------------
def pick(base, hw, hl, a): return base[min(range(len(base)), key=lambda j: abs((math.atan2(base[j][0]/hw, base[j][1]/hl)-a+pi) % (2*pi)-pi))]


def funnel(out):
    """One uptake, near upright: a flanged casing at its foot, laps of plate a course high, the steam pipes at its fore and after ends, a flared lip under the cage."""
    A = P('Funnel'); A.crease = 36; out.append(A); N = 64; hw, hl = 2.75, 3.65; base = oval(hw, hl, N, .3); K0 = D2+1.5; rk = lambda y: -.035*(y-K0); r = lambda k, y: [(x*k, y, FZ+rk(y)+q*k) for x, q in base]
    o = [(2.6, 4.0), (3.6, 4.7), (3.9, 6.0), (3.9, 13.0), (3.4, 14.4), (2.4, 15.0)]; f = mirror(o); A.prism(f, D2-.05, K0-.05, 'grey', top=False, bottom=False); deck_plate(A, mirror([(x+.1, z) for x, z in o]), K0, .1); [A.tube([(x*1.004, y, z) for x, z in f], .035, 5, 'grey', closed=True) for y in (D2+.1, K0-.5)]
    for s in (1, -1):
        L_ = Line(S_(o, s)); g = lambda t: t if s > 0 else L_.L-t
        for k, t in enumerate(run_(1.0, L_.L-.8, 1.4)): A.push(L_.frame(g(t), D2+.72, .01)); louvre(A, 1.05, .8); A.pop()
    top = FT_; A.loft([r(1.1, K0-.02), r(1.1, K0+.25), r(1.0, K0+.5), r(1.0, top-1.5)], 'grey', caps=False); A.tube(r(1.1, K0+.22), .035, 5, 'grey', closed=True)
    z0 = FZ+rk(top); head(A, lambda k, y: [(x*k, y, z0+q*k) for x, q in base], top, z0, hw, hl, N, 4.0)
    for i, y in enumerate(run_(K0+1.8, top-1.9, 1.6)):
        A.loft([r(1.0, y-.09), r(1.025, y-.05), r(1.025, y+.05), r(1.0, y+.09)], 'grey', caps=False)
        for j in range(i % 2*3, N, 7): A.tube([(p[0]*1.004, p[1], p[2]) for p in (r(1.003, y+.1)[j], r(1.003, min(top-1.55, y+1.5))[j])], .014, 4, 'grey')
    for a, rr, e in ((.25, .17, 1.8), (-.25, .17, 1.8), (.55, .12, .8), (-.55, .12, .8), (pi-.2, .16, 1.7), (pi+.2, .16, 1.7), (pi-.5, .11, .6), (pi+.5, .11, .6), (1.9, .1, -1.8), (-1.9, .1, -1.8)): x, q = pick(base, hw, hl, a); n = Vector((x/hw, 0, q/hl)).normalized(); X, Z = x+n.x*(rr+.1), FZ+q+n.z*(rr+.1); steam(A, [(X, K0+.05, Z), (X, (K0+top)/2, Z+rk((K0+top)/2)), (X, top-1.0+e, Z+rk(top))], rr, .3, 2.6)
    for s in (1, -1):
        A.lathe([(.12, 0), (.12, .35), (.2, .6), (.2, .7), (0, .7)], s*.7, 21.2, FZ+hl+.2, 'y', 14, 'brass'); A.tube([(s*.7, 19.8, FZ+hl-.25), (s*.7, 21.2, FZ+hl+.2)], .05, 7, 'grey'); y = 18.2; A.prism(S_([(2.5, FZ+1.4), (3.5, FZ+1.2), (3.5, FZ-1.6), (2.6, FZ-1.6)], s)[::-1], y-.05, y, 'dark'); lines_on(A, S_([(3.45, FZ-1.55), (3.45, FZ+1.2)], s), y, every=.8)
    A.box(1.9, .06, .7, 0, 21.15, FZ+hl+.1, .01, 'dark')
    with A.at(T(2.84, 0, FZ-.3) @ RY(pi/2)): fn.cage(A, T(0, 0, 0), K0+.2, top-.4, .42, .16, True)


# ---- her after control and the mainmast -----------------------------------------------------------------------------------------------------------------------------------
AZ = -14.6; A1, A2_, A3_ = 13.2, 16.9, 20.4
AO = lambda k: [(0, AZ-3.4*k), (1.9*k, AZ-3.4*k), (3.4*k, AZ-2.3*k), (3.8*k, AZ-.6), (3.6*k, AZ+1.4*k), (2.4*k, AZ+2.9*k), (.95, AZ+3.3*k)]
ALAMP = [(2.6, A3_, AZ-1.2), (2.4, A2_, AZ+1.5)]
def after_tower(out):
    """A square trunk rounded at its corners with a house at its foot, and three open decks round it: the officers' lookout, the smaller lamps, the great searchlights with the shut sight of her after control between them."""
    A = P('After_Control'); A.crease = 34; out.append(A); N = 48; ov = lambda hw, hl, v: [(x, v, AZ+q) for x, q in oval(hw, hl, N, .22)]; b = FC(AZ)-.05
    h = [(2.3, AZ-3.9), (2.8, AZ-3.4), (2.8, AZ+1.6), (2.3, AZ+2.0)]; f = mirror(h); A.prism(f, b, 9.6, 'grey', top=False, bottom=False); deck_plate(A, mirror([(x+.1, z) for x, z in h]), 9.65, .09); [A.tube([(x*1.004, y, z) for x, z in f], .04, 5, 'grey', closed=True) for y in (b+.15, 9.1)]; lit(A, h[1], h[2], b+1.6, 1.5, skip=(1,)); doors(A, h[1], h[2], b+.16, (.42,), .72, 1.65)
    A.loft([ov(1.75, 2.1, 9.6), ov(1.65, 2.0, A1), ov(1.5, 1.85, A3_)], 'grey', caps=False); [A.tube(ov(1.75-.0232*(v-9.6)+.01, 2.1-.0232*(v-9.6)+.01, v), .028, 5, 'grey', closed=True) for v in (9.75, 11.4, A1+.06, 15.0, A2_+.06, 18.6)]
    for s in (1, -1):
        for v in (11.0, 14.6, 18.0): [(A.push(T(s*(1.75-.0232*(v-9.6)), v, AZ+z) @ RY(s*pi/2)), A.port(0, 0, .01, 'z+', .16), A.pop()) for z in (-.8, .8)]
        A.push(T(s*1.62, A1+.08, AZ+.1) @ RY(s*pi/2)); A.door(0, 0, .02, 'z+', .62, 1.55); A.pop(); A.tube([(s*1.2, 9.7, AZ-2.05), (s*1.05, 20.0, AZ-1.85)], .06, 7, 'grey')
    for y, k in ((A1, .92), (A2_, 1.0), (A3_, 1.06)):
        o = rnd(AO(k), 1); mb.deckp(A, o, y, .1, .62); mb.under(A, o, y, .48, AZ, 1.05, .46, ()); q = whole(o)[1:-1]; lines_on(A, q, y, every=.95)
    A.lathe([(1.15, A3_), (1.15, A3_+1.7), (1.4, A3_+1.85), (1.4, A3_+1.95), (0, A3_+1.98)], 0, 0, AZ-.4, 'y', 40, 'grey'); [(pu(A, T(0, A3_+1.2, AZ-.4) @ RY(a)), A.port(0, 0, 1.15, 'z+', .14), A.pop()) for a in (.9, 1.6, 2.4, -.9, -1.6, -2.4)]; A.push(T(0, 0, AZ-.4) @ RY(pi)); A.door(0, A3_+.06, 1.13, 'z+', .54, 1.4); A.pop(); rf15(A, 0, A3_+1.95, AZ-.4, pi); A.lathe([(.5, A3_+1.95), (.42, A3_+2.5), (0, A3_+2.55)], 0, 0, AZ+.5, 'y', 24, 'grey')
    for s in (1, -1):
        for x, y, z in ALAMP: A.lathe([(.74, 0), (.74, .1), (.56, .18), (.56, .5), (.72, .58), (.72, .66), (0, .66)], s*x, y, z, 'y', 34, 'grey'); LAMPS.append(('sl_jpn110', s*x, y+.66, z, s))
        big_glasses(A, s*2.8, A1, AZ-1.6, s*2.0, .12); big_glasses(A, s*2.9, A1, AZ+.6, s*1.4, .12); lamp60(A, s*2.4, A2_, AZ-2.2, s*2.4); A.locker(s*1.0, A1, AZ-2.7, .9, .7, .42, pi, 'grey'); voicepipes(A, s*1.2, A2_, AZ-2.9, pi, 2, 1.0); stand_box(A, s*2.0, A1, AZ+1.9, s*.5, 1)
        A.tube([(s*2.9, A1+.05, AZ+.9), (s*3.1, A2_-.1, AZ+1.1)], .05, 8, 'grey'); A.tube([(s*2.7, A2_+.05, AZ-1.9), (s*2.9, A3_-.1, AZ-2.0)], .05, 8, 'grey')
    ladderway(A, 1.9, AZ-1.6, A1, AZ+.7, A2_, .5); ladderway(A, -1.9, AZ-1.6, A2_, AZ+.6, A3_, .5); A.stairs((-2.3, 9.7, AZ-4.4) if False else (3.4, U(3.4, AZ), AZ-3.2), (3.4, 9.7, AZ-.4), .6)


MZ, MH = -10.4, 31.6
def mainmast(out):
    """A pole stepped before the after control, two legs raked forward from it to her deck's edge of the boat deck, the starfish, the long topmast, her boats' derrick topped up along the funnel."""
    A = P('Mainmast'); A.crease = 38; out.append(A); b = D2; us.pole(A, (0, b-.1, MZ), (0, MH, MZ), table([(9, .46), (20, .4), (MH, .3)]), 24); [A.tube([(0, y-.07, MZ), (0, y+.07, MZ)], .475-.0066*(y-9), 24, 'grey') for y in run_(b+1.2, MH-1.6, 1.9)]; A.lathe([(1.0, b), (1.0, b+.08), (.62, b+.3), (.5, b+.7)], 0, 0, MZ, 'y', 28, 'grey'); A.rungs(0, b+.6, MH-1.0, MZ-.42, 'z-', .42, .33, .13)
    for s in (1, -1):
        f, h = Vector((s*3.6, D2-.05, MZ+4.6)), Vector((s*.28, MH-3.0, MZ+.2)); A.tube([tuple(f), tuple(f.lerp(h, .5)), tuple(h)], .3, 20, 'grey'); A.lathe([(.7, 0), (.7, .08), (.46, .3), (.38, .7)], f.x, f.y, f.z, 'y', 26, 'grey'); [A.tube([tuple(f.lerp(h, t)), tuple(f.lerp(h, t+.006))], .32, 20, 'grey') for t in run_(.08, .95, .085)]
        for t in (.34, .62): p = f.lerp(h, t); A.rod(tuple(p), (0, p.y, MZ+.25), .09, 10, 'grey'); A.rod((-p.x, p.y, p.z), tuple(p), .07, 8, 'grey') if s > 0 else None
    y = MH-1.4; A.lathe([(.34, -1.2), (.7, -.4), (.82, -.08), (.82, .1), (0, .12)], 0, y, MZ, 'y', 26, 'grey'); p = [(.9, MZ-1.4), (1.7, MZ-.9), (1.7, MZ+.9), (.9, MZ+1.6)]; deck_plate(A, mirror(p), y+.18, .08); lines_on(A, whole(p)+[p[0]], y+.18, every=.9)
    for s in (1, -1):
        A.lathe([(0, 0), (.14, 0), (.12, 4.6), (.05, 8.8), (0, 8.8)], 0, y-.25, MZ, 'x' if s > 0 else '-x', 14, 'grey'); [A.rod((s*x, y-.3, MZ), (0, y-2.0-.14*x, MZ), .03, 5, 'grey') for x in (2.4, 4.6, 6.6)]; [A.lathe([(.03, 0), (.065, -.05), (.065, -.14), (0, -.19)], s*x, y-.36, MZ, 'y', 8, 'dark') for x in (3.0, 4.4, 5.8, 7.2, 8.4)]
        for a, l in ((.75, 3.4), (2.4, 3.4)): e = (s*l*math.sin(a), y+1.6, MZ+l*math.cos(a)); A.tube([(0, y, MZ), e], .05, 7, 'grey'); A.rod(e, (0, y+3.6, MZ), .012, 4, 'rail')
    us.pole(A, (0, MH-1.5, MZ+.1), (0, 49.6, MZ+.2), table([(30, .19), (40, .13), (49.6, .05)]), 14); us.yard_on(A, 42.6, MZ+.2, 3.8, .06, (.35, .6, .85)); [A.lathe([(.13, 0), (.13, .22), (.05, .3), (0, .31)], 0, v, MZ+.3, 'y', 10, 'dark') for v in (36.4, 45.6)]; A.tube([(0, 26.6, MZ-.3), (0, 29.8, MZ-6.0)], .07, 8, 'grey'); A.rod((0, 31.0, MZ-.2), (0, 29.8, MZ-5.9), .014, 4, 'rail')
    a, c = Vector((-1.1, 11.2, MZ+.9)), Vector((-5.4, 25.4, 3.4)); A.box(.8, .5, .8, -.8, 11.0, MZ+.6, .05, 'grey'); n = 10; d = (c-a).normalized(); sd = d.cross(Vector((0, 1, 0))).normalized(); up_ = sd.cross(d)
    R_ = [[a.lerp(c, i/n)+(sd*e+up_*g)*(.12+.26*math.sin(pi*max(.04, i/n))) for e, g in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for i in range(n+1)]; [A.tube([tuple(q[k]) for q in R_], .055, 7, 'grey') for k in range(4)]
    for i in range(n):
        for k in range(4): A.rod(tuple(R_[i][k]), tuple(R_[i+1][(k+1) % 4]), .024, 4, 'grey'); A.rod(tuple(R_[i][k]), tuple(R_[i][(k+1) % 4]), .024, 4, 'grey')
    [A.rod((q*.15, y-.5, MZ+.4), tuple(c+Vector((q*.1, .1, 0))), .016, 4, 'rail') for q in (-1, 1)]; fn.fall(A, tuple(c), (c.x, 13.6, c.z)); fn.hook(A, c.x, 13.5, c.z); fn.wire_reel(A, -3.0, D2, MZ+1.6, 0)


# ---- her boats ----------------------------------------------------------------------------------------------------------------------------------------------------------------------
def boats(out):
    A = P('Boats'); out.append(A)
    for s in (1, -1):
        x, z = 5.7, -1.6; fn.chocks(A, s*x, D2, z, 11.4, 2.8, 1.5, 0, .5); (fn.motor_boat(A, s*x, D2+.5, z, 0, 11.4, 2.8, 1.5) if s > 0 else seabee(A, s*x, D2+.5, z, 11.4, 2.8, 1.5))
        x, z = 8.4, -1.0; fn.chocks(A, s*x, D2, z, 9.0, 2.1, .95, s*.05, .5) if False else None
        x, z = 7.6, 10.6; fn.chocks(A, s*x, D2, z, 9.0, 2.3, .95, 0, .5); fn.open_boat(A, s*x, D2+.5, z, 9.0, 2.3, .95, 0, power=s < 0, oars=s > 0, nested=(6.4, 1.6, .65) if s > 0 else None)
        x, z = 2.3, -2.4; fn.chocks(A, s*x, D2, z, 10.0, 2.4, 1.0, 0, .5); fn.open_boat(A, s*x, D2+.5, z, 10.0, 2.4, 1.0, 0, power=s > 0, oars=s < 0)


def rigging(out):
    w = P('Rigging'); out.append(w)
    def aerial(A, B, sag=1.0, n=14, ins=(.05, .95)):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .013, 4, 'rail')
        for t in ins: c = pt(t); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.055, -.22), (.035, -.12), (.055, -.03), (.035, .05), (.055, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
    y = MH-1.65
    for s in (1, -1):
        for t, x1 in ((.97, 8.4), (.72, 6.2), (.44, 4.0)): aerial((s*lerp(.6, 8.2, t), kb.RG-1.1, lerp(21.4, 20.6, t)), (s*x1, y, MZ), .7)
        for t in (.35, .5, .65, .8, .95): w.rod((s*lerp(.6, 8.2, t), kb.RG-1.45, lerp(21.4, 20.6, t)), (s*(3.4+2.0*t), kb.WG+1.15, 19.4+1.6*t), .009, 3, 'rail')
        w.rod((s*.3, MH-1.8, MZ-.2), (s*9.6, U(9.6, -20), -20.0), .018, 4, 'rail'); w.rod((s*.3, MH-1.8, MZ-.1), (s*11.0, U(11, -14), -15.6), .018, 4, 'rail'); w.rod((s*.05, 48.8, MZ+.2), (s*8.6, y, MZ), .012, 4, 'rail'); w.rod((s*.05, 42.4, MZ+.2), (s*1.6, MH-1.2, MZ), .012, 4, 'rail')
        for z0, z1 in ((FZ+2.0, 14.2), (FZ-2.6, 1.4)): w.rod((s*2.7, FT_-1.8, z0-.4), (s*9.8, D2, z1), .012, 4, 'rail')
    b = MD(0, 114.6)+7.0; w.tube([(0, lerp(49.2, 13.2, t)-6.0*t*(1-t), lerp(MZ+.2, -114.0, t)) for t in (0, .25, .5, .75, 1)], .012, 4, 'rail'); w.tube([(0, lerp(kb.FB+6.2, b, t)-4.0*t*(1-t), lerp(22.1, 115.2, t)) for t in (0, .25, .5, .75, 1)], .012, 4, 'rail'); w.tube([(0, lerp(48.6, kb.FB+6.2, t)-2.0*t*(1-t), lerp(MZ+.2, 22.0, t)) for t in (0, .25, .5, .75, 1)], .012, 4, 'rail')
