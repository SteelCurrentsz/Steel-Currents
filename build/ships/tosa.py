# Tosa (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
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
        c = S_([(9.9, 1.6), (12.4, 3.4), (12.95, 8.8), (13.0, 12.4)], s); lines_on(A, c, D2, every=1.3)                              # the plated bulwark abreast the boats and the high-angle guns
        x, v, z = AAH[1]; A.lathe([(1.0, 0), (1.0, .05), (.9, .06), (0, .06)], s*x, v-.02, z, 'y', 32, 'grey'); [A.locker(s*12.3, v, zz, .85, .8, .45, s*pi/2, 'grey') for zz in (5.4, 9.8)]
        A.rungs(s*8.35, FC(0)+.2, D2+.0, -5.6, 'x+' if s > 0 else 'x-', .42, .33, .13) if False else A.stairs((s*7.4, U(7.4, -14), -13.6), (s*6.8, D2, -10.4), .7)
        for x, z, r, h in ((8.8, 25.6, .4, 1.1), (6.8, 33.6, .36, 1.0), (4.4, 34.4, .34, .95), (6.4, 15.6, .36, 1.0), (9.4, 12.4, .34, .95), (3.4, -10.2, .4, 1.1)): mushroom(A, s*x, D2, z, r, h)
        cowl(A, s*7.6, D2, 28.4, 0, .36, 2.0); cowl(A, s*5.0, D2, 15.8, 0, .34, 1.9); hosereel(A, s*8.4, D2, 30.4, s*1.2, .4, .6); hatch(A, s*9.2, D2, 22.4, .9, 1.3); hatch(A, s*5.6, D2, 37.0 if False else 35.6, .85, 1.2)
    z, y1 = TT[1]; A.ring(5.08, .05, 0, D2+.05, z, 'y', 72, 5, 'grey')


# ---- her funnel --------------------------------------------------------------------------------------------------------------------------------------------------------------
FF, FT_ = 10.85, 24.0; FHO = [(1.0, 1.7), (1.9, 2.3), (4.7, 7.5), (4.75, 13.3), (4.2, 14.2), (3.2, 14.6)]           # her foot's house: straight sides, drawn in like a boat's stern abaft
def fsec(y, k=1.0, n=14):
    """Her plan at a height: flat sides, round ends, opening out a little all the way up, its middle drifting aft with the rake."""
    t = (y-FF)/(FT_-FF); hw, hl, c = lerp(2.28, 2.62, t)*k, lerp(3.5, 4.02, t)+(k-1)*2.6, lerp(9.35, 8.98, t); e = hl-hw
    return [(hw*math.sin(a), y, c+e+hw*math.cos(a)) for a in [lerp(-pi/2, pi/2, i/n) for i in range(n+1)]]+[(hw, y, c+e-2*e*i/8) for i in range(1, 8)]+[(hw*math.sin(a), y, c-e+hw*math.cos(a)) for a in [lerp(pi/2, 3*pi/2, i/n) for i in range(n+1)]]+[(-hw, y, c-e+2*e*i/8) for i in range(1, 8)]


def funnel(out):
    """One tall uptake: seven bright laps of plate round it, the top fifth black, a fat lip with the grilled mouth and its cage over it; a flat-roofed house at its foot, the steam pipe up its fore end."""
    A = P('Funnel'); A.crease = 36; out.append(A); f = mirror(FHO); A.prism(f, D2-.05, FF-.04, 'grey', top=False, bottom=False); c = lambda k, y: [(x*k, y, 8+(z-8)*k) for x, z in f]; A.loft([c(1.0, FF-.3), c(1.03, FF-.22), c(1.03, FF-.1), c(1.0, FF-.03), c(.9, FF+.03), c(.3, FF+.05)], 'grey', caps=True)
    [A.tube(c(1.004, y), .035, 5, 'grey', closed=True) for y in (D2+.1,)]; lines_on(A, [(x*.98, 8+(z-8)*.98) for x, z in f]+[(f[0][0]*.98, 8+(f[0][1]-8)*.98)], FF, every=1.1)
    for s in (1, -1):
        a_, b_ = ((FHO[2], FHO[3]) if s > 0 else (FHO[3], FHO[2])); q = Line([(s*a_[0], a_[1]), (s*b_[0], b_[1])]); g = lambda t: t if s > 0 else q.L-t
        for t in (1.2, 4.5): A.push(q.frame(g(t), D2+.9, .01)); louvre(A, 1.2, .8); A.pop()
        A.push(q.frame(g(2.9), D2+.08, .01)); A.door(0, 0, 0, 'z+', .7, 1.45); A.pop(); mushroom(A, s*3.6, FF, 12.6, .34, .7); mushroom(A, s*3.7, FF, 7.4, .3, .6)
    A.loft([fsec(FF-.02, 1.1), fsec(FF+.16, 1.1), fsec(FF+.3, 1.0), fsec(21.2)], 'grey', caps=False); A.loft([fsec(21.2), fsec(21.2, 1.004), fsec(FT_-.5, 1.004)], 'slate', caps=False); A.tube(fsec(21.2, 1.006), .025, 6, 'dark', closed=True)
    for i, y in enumerate((11.25, 12.8, 14.27, 15.8, 17.3, 18.75, 20.2, 21.75, 22.9)):
        m = 'grey' if y < 21 else 'slate'; A.loft([fsec(y-.045), fsec(y-.03, 1.014), fsec(y+.03, 1.014), fsec(y+.045)], m, caps=False)
        for j in range(i % 2*2, 44, 4): a, b = fsec(y+.05, 1.004)[j], fsec(min(y+1.45, 23.3), 1.004)[j]; A.tube([a, b], .012, 4, m)
    # the lip: rolled, a dark band under it; the plates across the mouth with their slots, the two uptakes' round throats, the hooped cage
    A.loft([fsec(FT_-.5, 1.0), fsec(FT_-.42, 1.045), fsec(FT_-.2, 1.07), fsec(FT_-.02, 1.07), fsec(FT_+.05, 1.04), fsec(FT_+.05, .99), fsec(FT_-.1, .96), fsec(FT_-.9, .95)], 'black', caps=False); d = [(x, z) for x, _, z in fsec(FT_-.55, .955)]; A.prism(d, FT_-.6, FT_-.55, 'slate')
    for z0, hl, n in ((11.0, .5, 3), (6.9, .5, 2)):
        for i in range(n): A.box(3.6 if z0 < 8 else 3.9, .05, .5, 0, FT_-.53, z0+(i-1)*.85, .01, 'black'); A.box(4.2, .22, .06, 0, FT_-.44, z0+(i-1)*.85+.3, .01, 'slate')
    A.lathe([(0, .02), (1.3, .02), (1.3, .34), (1.22, .34), (1.22, .05), (0, .05)], 0, FT_-.56, 8.95, 'y', 40, 'slate'); A.lathe([(0, 0), (1.2, 0), (0, .02)], 0, FT_-.5, 8.95, 'y', 40, 'black')
    top = fsec(FT_+.03, 1.0); cz = 8.98
    for z0, r in ((11.0, 1.0), (9.6, 1.0), (8.2, 1.0), (6.9, 1.0)): w = 2.55 if 6.6 < z0 < 11.4 else 1.9; A.tube([(w*math.sin(a), FT_+.05+.78*max(0, math.cos(a))**.7, z0) for a in [lerp(-pi/2, pi/2, i/14) for i in range(15)]], .03, 6, 'dark')
    for x in (-1.3, 0, 1.3): A.tube([(x, FT_+.05+.8*max(0, math.cos(a))**.5, cz+(4.0-.28*abs(x))*math.sin(a)) for a in [lerp(-pi/2, pi/2, i/18) for i in range(19)]], .03, 6, 'dark')
    for z0 in (11.35, 6.65): A.push(T(0, FT_+.62, z0)); A.ring(1.15, .026, 0, 0, 0, 'y', 36, 6, 'dark'); A.pop()
    for x, rr, y1, e in ((.0, .15, 22.35, .17), (.42, .09, 21.0, .12), (-.42, .09, 21.0, .12), (.75, .06, 19.6, .1)):
        p = lambda y: (x, y, max(q[2] for q in fsec(y) if abs(q[0]-x) < .45)+rr+e-.02); steam(A, [p(FF+.05), p((FF+y1)/2), p(y1)], rr, .3, 2.4)
    A.lathe([(.15, 0), (.2, .06), (.2, .3), (.13, .34), (0, .34)], 0, 22.3, max(q[2] for q in fsec(22.3))+.3, 'y', 16, 'dark')
    for s in (1, -1): steam(A, [(s*.5, FF+.05, 5.45), (s*.5, 21.4, 4.75)], .11, .2, 2.4); A.tube([(s*2.52, FF+.2, 9.9), (s*2.74, 23.3, 9.9)], .03, 6, 'grey')
    with A.at(T(2.44, 0, 7.6) @ RY(pi/2)): fn.cage(A, T(0, 0, 0) @ Matrix.Rotation(-.022, 4, 'X'), FF+.1, FT_-.3, .42, .2, False)


# ---- her after control and the mainmast -----------------------------------------------------------------------------------------------------------------------------------
AZ = -14.6; A1, A2_, A3_ = 13.95, 17.05, 19.95
AO = lambda k: [(0, AZ-3.25*k), (1.5*k, AZ-2.95*k), (2.75*k, AZ-1.8*k), (3.2*k, AZ-.2), (2.9*k, AZ+1.3*k), (1.9*k, AZ+2.2*k), (.8, AZ+2.25*k)]
ALAMP = [(1.85, A3_, AZ+1.0), (1.55, A3_, AZ-1.75)]
def after_tower(out):
    """A tall trunk on a wedge-sided foot, three round decks on it: her after conning place, the walk round her after control, the four great searchlights; over them a little director with its loop."""
    A = P('After_Control'); A.crease = 34; out.append(A); N = 48; rd = lambda hw, hl, v, e=0.0: [(hw*math.sin(2*pi*i/N), v, AZ+e+hl*math.cos(2*pi*i/N)) for i in range(N)]; b = FC(AZ)-.05
    h = [(1.7, AZ-2.6), (2.45, AZ-2.0), (2.6, AZ-.4), (2.45, AZ+1.2), (1.5, AZ+1.95)]; f = mirror(h); A.prism(f, b, 9.1, 'grey', top=False, bottom=False); deck_plate(A, [(x*1.03, AZ+(z-AZ)*1.03) for x, z in f], 9.15, .09); [A.tube([(x*1.004, y, z) for x, z in f], .035, 5, 'grey', closed=True) for y in (b+.15, 8.7)]
    A.loft([rd(2.25, 2.35, 9.12), rd(2.15, 2.25, 11.0), rd(2.05, 2.15, A1-.6), rd(2.2, 2.3, A1-.05)], 'grey', caps=False); A.loft([rd(1.98, 2.08, A1-.02), rd(1.9, 2.0, A2_-.5), rd(2.1, 2.2, A2_-.05)], 'grey', caps=False); A.loft([rd(1.15, 1.3, A2_-.02), rd(1.05, 1.15, A3_-.4), rd(1.3, 1.4, A3_-.05)], 'grey', caps=False)
    [A.tube(rd(r, r+q, v), .024, 5, 'grey', closed=True) for v, r, q in ((9.3, 2.26, .1), (10.6, 2.18, .1), (12.2, 2.11, .1), (A1+.1, 1.99, .1), (15.5, 1.95, .1), (A2_+.1, 1.17, .14), (18.5, 1.12, .11))]
    for s in (1, -1):
        for v, r, zs in ((12.9, 2.06, (-.9, .5)), (11.2, 2.13, (.6,)), (16.2, 1.9, (-.8, .7)), (8.0, 2.42, (-1.2,)), (19.0, 1.1, (0,))): [(A.push(T(s*math.sqrt(max(.1, 1-(z/(r+.15))**2))*r, v, AZ+z) @ RY(s*(pi/2-z*.5))), A.port(0, 0, .02, 'z+', .15), A.pop()) for z in zs]
        A.push(T(s*1.96, A1+.06, AZ+.1) @ RY(s*pi/2)); A.door(0, 0, .02, 'z+', .62, 1.6); A.pop(); A.push(T(s*2.57, b+.12, AZ-.5) @ RY(s*pi/2)); A.door(0, 0, .03, 'z+', .7, 1.65); A.pop(); A.tube([(s*1.0, 9.2, AZ-2.05), (s*.9, A3_-.1, AZ-1.35)], .06, 7, 'grey'); steam(A, [(s*2.15, 9.15, AZ-.95), (s*2.0, A1-.1, AZ-.95)], .05, .2, 1.2)
    for y, k in ((A1, .98), (A2_, 1.03), (A3_, .96)):
        o = rnd(AO(k), 2); mb.deckp(A, o, y, .12, .62); mb.under(A, o, y, .55, AZ, .95, .5, (.8,)); q = whole(o)[1:-1]; lines_on(A, q, y, every=.95)
    A.lathe([(.95, A3_), (.95, A3_+1.5), (.82, A3_+1.7), (.82, 22.3), (0, 22.35)], 0, 0, AZ+.1, 'y', 36, 'grey'); A.push(T(0, 0, AZ+.1) @ RY(pi)); A.door(0, A3_+.05, .94, 'z+', .5, 1.2); A.pop(); arm_rf(A, 0, 22.55, AZ+.1, 2.9, .17); A.lathe([(0, 22.72), (1.1, 22.72), (1.15, 22.78), (1.15, 22.95), (.6, 23.1), (0, 23.12)], 0, 0, AZ+.1, 'y', 32, 'grey')
    A.push(T(0, 23.5, AZ+.1) @ RY(-.7)); A.ring(.46, .045, 0, 0, 0, 'z', 32, 7, 'dark'); A.pop()
    for s in (1, -1):
        for x, y, z in ALAMP: A.lathe([(.74, 0), (.74, .1), (.56, .22), (.52, .5), (.66, .58), (.66, .66), (0, .66)], s*x, y, z, 'y', 34, 'grey'); LAMPS.append(('sl_jpn110', s*x, y+.66, z, s))
        big_glasses(A, s*2.5, A1, AZ-1.2, s*2.0, .12); big_glasses(A, s*2.7, A1, AZ+.5, s*1.4, .12); lamp60(A, s*2.3, A2_, AZ-1.75, s*2.3); A.locker(s*1.0, A2_, AZ-2.3, .8, .6, .4, pi, 'grey'); voicepipes(A, s*1.2, A1, AZ-2.5, pi, 2, 1.0); stand_box(A, s*2.5, A2_, AZ+.3, s*1.5, 1)
        A.tube([(s*2.5, A1+.05, AZ+.6), (s*2.6, A2_-.1, AZ+.7)], .045, 8, 'grey'); A.tube([(s*2.2, A2_+.05, AZ-1.3), (s*2.1, A3_-.1, AZ-1.2)], .045, 8, 'grey')
    ladderway(A, 2.2, AZ-1.4, A1, AZ+.5, A2_, .46); ladderway(A, -1.9, AZ-1.2, A2_, AZ+.5, A3_, .46); A.rungs(0, 9.2, A1-.1, AZ-2.12, 'z-', .42, .33, .12); A.rungs(1.0, b+.2, 9.1, AZ-2.45, 'z-', .42, .33, .12)


MZ, MH = -11.8, 34.0; STAR = 30.2
def spar(A, a, b, r0, r1, mat='dark', n=8, seg=12):
    a, b = Vector(a), Vector(b); [A.tube([tuple(a.lerp(b, i/n)), tuple(a.lerp(b, (i+1)/n))], lerp(r0, r1, (i+.5)/n), seg, mat) for i in range(n)]


def mainmast(out):
    """A pole stepped before the after control and two legs raked down aft from its head to her weather deck; the black star of six holed arms; the black topmast up its fore side with its long yard; the boats' derrick, a plain pole, topped right up."""
    A = P('Mainmast'); A.crease = 38; out.append(A); b = D2; us.pole(A, (0, b-.1, MZ), (0, MH-.6, MZ), table([(9, .52), (28, .46), (MH, .44)]), 28); [A.tube([(0, y-.05, MZ), (0, y+.05, MZ)], .53-.0035*(y-9), 28, 'grey') for y in run_(b+1.2, 28.0, 1.9)]; A.lathe([(1.0, b), (1.0, b+.08), (.66, b+.3), (.54, b+.7)], 0, 0, MZ, 'y', 30, 'grey'); A.rungs(0, b+.6, 28.0, MZ-.5, 'z-', .42, .33, .13)
    A.lathe([(.5, MH-.75), (.56, MH-.7), (.56, MH-.45), (.46, MH-.4), (.46, MH-.12), (.36, MH), (0, MH+.05)], 0, 0, MZ, 'y', 28, 'dark')
    A.lathe([(.56, 28.2), (.56, 29.7), (.5, 29.75)], 0, 0, MZ, 'y', 28, 'slate')
    for s in (1, -1):
        f, h = Vector((s*5.5, FC(-14.5)-.05, -14.5)), Vector((s*.5, 29.7, MZ-.45)); q = lambda t: tuple(f.lerp(h, t)); A.tube([q(0), q(.935)], .36, 24, 'grey'); A.tube([q(.935), q(1.0)], .385, 24, 'slate'); A.lathe([(.78, 0), (.78, .08), (.5, .3), (.42, .7)], f.x, f.y, f.z, 'y', 28, 'grey'); [A.tube([q(t), q(t+.005)], .378, 24, 'grey') for t in run_(.08, .92, .08)]
        p, o_ = f.lerp(h, .78), f.lerp(h, .9); A.rod(tuple(p), (0, p.y, MZ-.3), .09, 10, 'grey'); A.rod((-p.x, p.y, p.z), tuple(p), .08, 8, 'grey') if s > 0 else None; A.tube([tuple(f.lerp(h, t)+Vector((s*.38, 0, 0))) for t in (.05, .9)], .03, 6, 'dark')
    # the star: six arms, each a deep holed web under a flange running out into a spar
    for yaw, L_, w in ((pi/2+.83, 9.4, .95), (-pi/2-.83, 9.4, .95), (pi/2-.83, 9.4, .95), (-pi/2+.83, 9.4, .95), (pi/2, 6.4, .7), (-pi/2, 6.4, .7)):
        A.push(T(0, STAR, MZ) @ RY(yaw)); e = L_*.52; H = [[(z+.17*(1-k*.14)*math.cos(2*pi*j/12), -.42+k*.06+.17*(1-k*.14)*math.sin(2*pi*j/12)) for j in range(12)] for k, z in enumerate((1.35, 2.05, 2.7))] if w > .8 else []
        A.side([(.4, 0), (e, 0), (e, -.1), (.4, -w)], .05, 0, H, mat='dark'); A.beam((0, .02, .4), (0, .02, e), .3, .04, 'dark'); A.beam((0, -w-.01, .4), (0, -.11, e), .2, .04, 'dark'); A.tube([(0, -.04, e-.5), (0, -.02, L_*.8)], .07, 8, 'dark'); A.tube([(0, -.02, L_*.8), (0, 0, L_)], .045, 8, 'dark'); [A.lathe([(.03, 0), (.06, -.05), (.06, -.14), (0, -.19)], 0, -.07, z, 'y', 8, 'dark') for z in (L_*.6, L_*.74, L_*.88, L_*.97)]; A.pop()
    A.lathe([(.5, STAR-1.0), (.62, STAR-.95), (.62, STAR+.05), (.5, STAR+.1)], 0, 0, MZ, 'y', 28, 'dark')
    # the topmast, doubled at its heel and half way, its yard, the spreader up aft of it
    tz = MZ+.62; spar(A, (0, 28.6, tz), (0, 46.6, tz-.1), .2, .13, 'dark', 10); spar(A, (0, 43.0, tz+.26), (0, 56.0, tz+.05), .1, .045, 'dark', 8); [A.box(.34, .14, .5, 0, y, tz+.08, .02, 'dark') for y in (43.2, 46.4)]; [A.box(.5, .16, 1.0, 0, y, tz-.3, .03, 'dark') for y in (28.9, 33.3)]
    for s in (1, -1): spar(A, (0, 41.75, tz-.2), (s*11.0, 41.75, tz-.2), .09, .04, 'dark', 6, 8); [A.lathe([(.03, 0), (.06, -.05), (.06, -.14), (0, -.19)], s*x, 41.68, tz-.2, 'y', 8, 'dark') for x in (3.0, 5.6, 8.2, 10.6)]; A.rod((0, 45.0, tz-.1), (s*10.6, 41.8, tz-.2), .012, 4, 'rail')
    spar(A, (0, 45.5, tz-.2), (0, 47.7, -15.7), .045, .03, 'dark', 3, 7); [A.lathe([(.13, 0), (.13, .22), (.05, .3), (0, .31)], 0, v, tz+.2, 'y', 10, 'dark') for v in (37.4, 50.6)]
    a, c = Vector((0, 13.4, MZ+1.0)), Vector((0, 36.2, -4.8)); A.box(.7, .6, .9, 0, 13.2, MZ+.75, .05, 'grey'); A.lathe([(.16, -.5), (.16, .5), (0, .5)], 0, 13.35, MZ+1.05, 'y', 12, 'dark'); spar(A, a, a.lerp(c, .5), .2, .3, 'grey', 5, 18); spar(A, a.lerp(c, .5), c, .3, .17, 'grey', 5, 18); [A.tube([tuple(a.lerp(c, t)), tuple(a.lerp(c, t+.006))], .32, 18, 'grey') for t in (.25, .5, .72)]; A.lathe([(0, 0), (.22, .05), (.22, .3), (0, .36)], *tuple(c-Vector((0, .1, 0))), 'y', 12, 'dark')
    [A.rod((q*.15, MH-.5, MZ+.3), tuple(c+Vector((q*.1, .1, 0))), .016, 4, 'rail') for q in (-1, 1)]; fn.fall(A, tuple(c-Vector((0, .3, -.3))), (0, 30.0, c.z+.5)); fn.hook(A, 0, 29.8, c.z+.5); fn.block(A, .2, 35.0, c.z+.3) ; fn.wire_reel(A, -1.8, D2, MZ+.3, 0)


# ---- her boats ----------------------------------------------------------------------------------------------------------------------------------------------------------------------
def steam_pinnace(A, x, v, z, L=14.0, B=2.9, H=1.55):
    """Her admiral's barge: decked fore and aft, a blue-grey engine casing with its cowl and a buff funnel, a glazed cabin abaft it."""
    fn.chocks(A, x, v, z, L, B, H, 0, .5); w = v+.5; fn.open_boat(A, x, w, z, L, B, H, 0, inside=False, cover=False, oars=False, mat='slate'); d = w+H*.97
    hb = lambda t: B/2*(1-abs(2*t-1)**2.6)**.62*.95; o = [(hb(t), z-L/2+L*t) for t in [.02+.96*i/24 for i in range(25)]]; g = [(x+a, b) for a, b in mirror(o)]; A.prism(g, d-.06, d, 'wood'); A.tube([(a, d+.03, b) for a, b in g], .05, 5, 'grey', closed=True)
    q = [(.0, z+4.2), (.55, z+3.6), (.95, z+2.4), (1.0, z-.9), (.0, z-.9)]; f = [(x+a, b) for a, b in [(-p, r) for p, r in q[:0:-1]]+q[:-1]]; k = lambda e, y: [(x+(a-x)*e, y, z+1.2+(b-z-1.2)*e) for a, b in f]; A.loft([k(1, d-.02), k(.98, d+.5), k(.85, d+.85), k(.5, d+1.0)], 'slate', caps=True)
    A.lathe([(.2, 0), (.2, .85), (.23, .87), (.23, .93), (.2, .95), (0, .95)], x, d+.9, z+.5, 'y', 18, 'brass'); A.lathe([(.215, 0), (.215, .3), (0, .3)], x, d+1.6, z+.5, 'y', 18, 'black'); [cowl(A, x+e, d+.1, z+3.1, 0, .17, .9) for e in (-.72, .72)]; A.box(1.3, .5, .5, x, d+.95, z-.75, .03, 'dark')
    A.box(1.75, .75, 3.0, x, d+.38, z-3.2, .06, 'lino'); A.loft([[(x+a*e, y, z-3.2+c*e) for a, c in ((-.98, -1.65), (.98, -1.65), (.98, 1.65), (-.98, 1.65))] for e, y in ((1, d+.74), (1, d+.8), (.7, d+.95), (.05, d+.98))], 'canvas', caps=True)
    for s in (1, -1): [A.cube(.03, .34, .38, x+s*.885, d+.46, z-4.4+.48*i, 'glass') for i in range(6)]
    A.rod((x, d, z-L/2+.5), (x, d+1.3, z-L/2+.3), .025, 5, 'grey'); [A.box(.16, .2, .16, x, d+.1, z+e, .02, 'dark') for e in (5.9, -6.0)]; [A.box(.1, .5, .05, x+e, d-.0+.25, z+5.0, .01, 'brass') for e in (-.5, .5)]


def boats(out):
    """As the picture has them: the barge and two launches side by side between funnel and mast, a pair of cutters one in the other outboard of them, a cutter turned in at davits abreast, another either side of her quarter."""
    A = P('Boats'); out.append(A); D = D2; ob = lambda x, z, L_, B, H, **k: (fn.chocks(A, x, D, z, L_, B, H, 0, .45), fn.open_boat(A, x, D+.45, z, L_, B, H, 0, mat='slate', **k))
    steam_pinnace(A, 2.35, D, -5.6); ob(-1.05, -4.9, 10.4, 2.4, 1.15, oars=False, power=True); ob(-4.0, -4.6, 11.2, 2.7, 1.3, oars=False, cover=True); ob(7.9, 6.6, 10.2, 2.6, 1.05, oars=True); fn.open_boat(A, 7.55, D+.95, 5.9, 7.6, 1.95, .8, 0, mat='slate', oars=False); ob(-7.9, 6.6, 10.2, 2.6, 1.05, oars=True); fn.open_boat(A, -7.55, D+.95, 5.9, 7.6, 1.95, .8, 0, mat='slate', oars=False)
    fn.chocks(A, -7.15, D, -4.6, 7.8, 1.9, .95, 0, .45); fn.motor_boat(A, -7.15, D+.45, -4.6, 0, 7.8, 1.9, .95)
    for s in (1, -1):
        for x, z, L_, B, H in ((14.15, 12.2, 7.8, 1.85, .8), (ME(-40.2)-1.25, -40.2, 8.2, 1.9, .8)):
            v = U(ME(z)-.3, z); fn.open_boat(A, s*x, v+1.05, z, L_, B, H, 0, mat='slate', oars=False); [A.box(1.3, .5, .12, s*x, v+.85, z+e, .02, 'grey') for e in (-1.9, 1.9)]; [A.beam((s*x+q*.5, v-.02, z+e), (s*x+q*.5, v+.65, z+e), .09, .09, 'grey') for q in (-1, 1) for e in (-1.9, 1.9)]
            for e in (-L_/2-.15, L_/2+.15): X = ME(z+e)-.32; w = U(X, z+e); A.lathe([(.2, 0), (.2, .06), (.1, .12)], s*X, w, z+e, 'y', 14, 'grey'); pts = [(s*X, w, z+e), (s*X, w+3.0, z+e), (s*(X-.1), w+3.45, z+e), (s*(X-.45), w+3.75, z+e), (s*(x+.0), w+3.8, z+e*.94)]; A.tube(pts, .085, 10, 'grey'); fn.fall(A, (s*x, w+3.7, z+e*.94), (s*x, v+2.0, z+e*.86))
        z = 2.4; x = ME(z)-1.1; v = U(x, z); [A.tube([(s*(x+e), v+h, z-3.6), (s*(x+e), v+h, z+3.6)], .045, 7, 'grey') for h in (.32, .98) for e in (-.2, .2)]; [A.rod((s*(x+e), v+(.32 if (i+j) % 2 else .98), z-3.6+.6*i), (s*(x+e), v+(.98 if (i+j) % 2 else .32), z-3.0+.6*i), .022, 5, 'grey') for i in range(12) for j, e in enumerate((-.2, .2))]; [A.rod((s*(x-.2), v+h, z-3.6+.6*i), (s*(x+.2), v+h, z-3.6+.6*i), .02, 5, 'grey') for i in range(13) for h in (.32, .98)]; [A.beam((s*x, v, z+e), (s*x, v+.35, z+e), .14, .14, 'grey') for e in (-2.6, 0, 2.6)]   # the boat boom's gangway, stowed inside her rail
        fn.wire_reel(A, s*9.9, D, 8.6, s*pi/2); A.locker(s*10.1, D, 4.6, 1.5, .7, .6, s*pi/2, 'grey')


def rigging(out):
    w = P('Rigging'); out.append(w)
    def aerial(A, B, sag=1.0, n=14, ins=(.05, .95)):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .013, 4, 'rail')
        for t in ins: c = pt(t); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.055, -.22), (.035, -.12), (.055, -.03), (.035, .05), (.055, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
    y = STAR
    for s in (1, -1):
        for t in (.97, .72, .44): aerial((s*lerp(1.6, 8.8, t), kb.RG-1.2-.5*t, 19.55), (s*6.3*t, y, MZ+6.9*t), .5)
        for t in (.5, .65, .8, .95): w.rod((s*lerp(1.6, 8.8, t), kb.RG-1.75-.5*t, 19.55), (s*(3.6+2.2*t), kb.WG+1.2, 19.0), .009, 3, 'rail')
        for X, Y_, Z in ((9.6, U(9.6, -20), -20.0), (11.0, U(11, -14), -15.6)): w.rod((s*.3, MH-.8, MZ-.1), (s*X, Y_, Z), .018, 4, 'rail')
        w.rod((s*.05, 54.0, MZ+.6), (s*6.3, y, MZ-6.9), .012, 4, 'rail'); w.rod((s*.05, 54.0, MZ+.6), (s*6.3, y, MZ+.1), .012, 4, 'rail'); w.rod((s*.05, 47.6, -15.7), (s*6.2, y, MZ-6.9), .012, 4, 'rail'); w.rod((s*.05, 47.6, -15.7), (s*3.4, y, MZ+.1), .012, 4, 'rail')
        for z0, z1 in ((11.4, 14.8), (6.4, 2.6)): w.rod((s*2.62, 22.6, z0), (s*10.0, D2, z1), .012, 4, 'rail')
    w.rod((0, 54.0, MZ+.6), (0, 47.75, -15.7), .012, 4, 'rail')
    # her great aerials: cages of four wires from the topmast's head to bow and stern, their down-leads to the wing and the funnel's fore side
    b = MD(0, 114.6)+7.0
    def cage_(A, B, sag, r=.34, n=22):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0))
        for a in range(4): w.tube([tuple(pt(.04+.92*i/n)+Vector((r*math.cos(pi/2*a+.78), r*math.sin(pi/2*a+.78), 0))) for i in range(n+1)], .011, 3, 'rail')
        for i in range(0, n+1, 2): c = pt(.04+.92*i/n); w.ring(r, .012, c.x, c.y, c.z, 'z', 12, 3, 'rail')
        for t, q in ((.04, 0), (.96, 1)): c = pt(t); e = A if not q else B; w.rod(tuple(c), tuple(e), .012, 4, 'rail'); [w.rod(tuple(c), tuple(c+Vector((r*math.cos(pi/2*a+.78), r*math.sin(pi/2*a+.78), 0))), .01, 3, 'rail') for a in range(4)]
    for s in (1, -1):
        e = (s*4.2, 39.8, 15.0); cage_((s*1.0, 55.4, MZ+.7), e, .5, .3, 14); cage_((s*1.2, 55.0, MZ+.4), (s*2.0, 13.4, -113.4), 1.4); w.rod((0, 55.8, MZ+.6), (s*1.2, 55.2, MZ+.6), .03, 5, 'dark'); w.rod(e, (s*2.3, kb.FH, 20.9), .012, 4, 'rail')
        for k in range(4): dx, dz = (.3*math.cos(pi/2*k+.78), .3*math.sin(pi/2*k+.78)); w.tube([(e[0]+dx, e[1]-.2, e[2]+dz), (s*4.3+dx, 30.0, 15.2+dz), (s*4.4+dx, kb.AB2+2.6, 15.4+dz)], .009, 3, 'rail')
        for y in run_(20.0, 39.0, 3.2): w.ring(.3, .012, lerp(s*4.4, s*4.2, (y-18)/22), y, lerp(15.4, 15.0, (y-18)/22), 'y', 12, 3, 'rail')
        w.rod((s*4.4, kb.AB2+2.6, 15.4), (s*3.3, kb.AB2+.05, 15.4), .012, 4, 'rail')
