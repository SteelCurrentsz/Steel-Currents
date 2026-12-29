"""Steel Currents: Naval Battles. The battleship Kongō as she put to sea in December 1941: eight 36 cm in four
twins, fourteen 15.2 cm in casemates, four twin 12.7 cm and ten twin 25 mm; two funnels, the tower bridge of her
second rebuilding (kongo_bridge.py), her mainmast on its three legs between the funnels, her after tower with its
three directors, and the raised deck her aeroplanes were handled on between her after turrets.

What battleships of her time and navy had alike (their anchors and cables, casemates, scuttles, quarterdeck gear) is
read out of ijn_rebuilt.py with her own places put in, and stands on her own lines (kongo_lines.py). Her turrets, bridge,
funnels, masts, towers, boats and aircraft deck are hers, off photographs of her of 1936 to 1944 and off pictures of
detailed models of the class. Metres: x to port, z ahead of her middle, y over her waterline. The girder of her
catapult and her searchlights are the game's own (seaplaneFits.js, shared/lampSeats.js)."""
import os, re, types
import kongo_bridge as kb, mutsu_bridge as mb
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ijn_rebuilt.py'); _s = open(_p).read()
def _r(a, b, n=1):
    global _s; assert _s.count(a) == n, (_s.count(a), a); _s = _s.replace(a, b)
def _shift(name, f):
    """The places along her in one of its makers, moved by f(z)."""
    global _s; i = _s.index(f'\ndef {name}('); j = _s.index('\n\n\n', i+5); _s = _s[:i]+re.sub(r'(?<![\w.])-?\d+\.\d+|(?<![\w.])-?\d\d+(?![\w.])', lambda m: (lambda v: m[0] if f(v) == v else f'{f(v):.2f}')(float(m[0])), _s[i:j])+_s[j:]
_r('from fuso_lines import', 'from kongo_lines import'); _r('TT = [(56.2, 7.6), (43.5, 11.1), (6.6, 7.7), (-24.8, 9.3), (-53.5, 7.6), (-66.4, 4.5)]', 'TT = [(61.3, 7.75), (48.3, 10.75), (-24.2, 8.95), (-65.7, 5.2)]')
_s = re.sub(r'\nC1 = \[.*', '\nC1 = [(9.75, 46.8), (10.65, 34.5), (11.25, 19.1), (11.4, 5.5), (11.4, -8.0), (11.0, -19.8), (9.9, -28.8)]; CY = 4.03', _s, count=1); _s = re.sub(r'\nXW = \[.*', '\nXW = [10.95, 11.85, 12.45, 12.6, 12.6, 12.2, 11.1]', _s, count=1)
_r("(('t36', 't36a', 't36a', 't36a', 't36a', 't36')[i]", "(('t36k', 't36kr', 't36kr', 't36k')[i]"); _r('0 if i < 3 else pi)', '0 if i < 2 else pi)'); _r('sg*(.52 if i < 5 else 2.65)', 'sg*(.52 if i < 3 else 2.62)'); _r('HAG = [(8.0, HA, 26.5), (4.45, PA, -46.4)]', 'HAG = [(9.75, 8.35, 28.1), (7.65, 9.85, 2.8)]')
_s = re.sub(r'\nA3 = \[.*', '\nA3 = []', _s, count=1); _s = re.sub(r'\nA2G = \[.*', '\nA2G = []', _s, count=1); _s = re.sub(r'\nAG1 = \[.*\n.*', '\nAG1 = []', _s, count=1); _s = re.sub(r"\nSEATS \+= \[\('aa25d'.*", '', _s, count=1); _r('for n in (2, 3, 4, 5):  ', 'for n in ():  '); _r('z > ZB or z < -51', 'z > ZB or z < -41.6')
_r("W1 = [(4.2, -52.6), (6.6, -52.3), (12.2, -46.8), (12.6, -43.6)]", "W1 = [(4.0, -41.6), (6.4, -41.3), (10.4, -37.6), (10.9, -36.0)]"); _r('1 if i < 5 else -1', '1 if i < 3 else -1', 2); _r('W1 += [(12.5, 51.6), (11.4, 57.0), (10.6, 62.4)]', 'W1 += [(10.7, 57.0), (10.0, 62.0), (9.2, 68.0), (8.7, 73.0)]')
_r('D1C = [(10.02, ZB)]', 'D1C = [(8.62, ZB)]'); _r('[(4.1, -52.65)]', '[(3.9, -41.65)]'); _r('X0, X1 = L.half(ZB, L.main_y(ZB)), 10.02', 'X0, X1 = L.half(ZB, L.main_y(ZB)), 8.62'); _r("zz = [ZB, 70.4, 68.2, 65.4, ze-.05]", "zz = [ZB, 80.2, 78.0, 75.6, ze-.05]"); _r('(9.9, ZB-.1)', '(8.5, ZB-.1)')
_s = '\n'.join(l for l in _s.split('\n') if not l.startswith('    for a, b in ((W1[2], W1[3]), ((14.7')); _s = re.sub(r"\n    for a, b in \(\(\(14\.7, 7\.8\).*", "\n    for a, b in ((W1[-3], W1[-2]), (W1[-5], W1[-4])): wall_gear(A, a, b, 4.05, 6.6, [(.72, .1)], rng)", _s, count=1); _r('v = 5.0; flats', 'v = 5.55; flats'); _r("for z in (-9.6 if False else -8.4, 10.6, 24.4): A.rungs(sg*14.7, 3.1, 6.4, z", "for z in (12.4, 26.6): A.rungs(sg*(12.56 if z < 20 else 12.0), 4.1, 6.9, z")
_r("if g or l < 1.0" if False else "if i == 0 or g or l < 1.0: continue", "if i == 0 or g or l < 1.0: continue")
# no light guns on her weather decks yet
_s = '\n'.join(l for l in _s.split('\n') if not l.startswith(("    F.lathe([(.78, 0), (.78, .05), (.7, .07)], 0, U(0, 88.6)", "    F.lathe([(.8, 0), (.8, .05), (.7, .06)], 0, MD(0, -80.6)")))
# her longer ends
_shift('underwater', lambda v: v-4.8 if v < -45 else v); _shift('forecastle', lambda v: v+4.65 if v >= 43.5 else v); _shift('quarterdeck', lambda v: v-4.65 if v < -88 else v)
for a, b in (("lerp(ZB, 105.8, i/60)", "lerp(ZB, 110.4, i/60)"), ("lerp(ZB, 104.9, i/50)", "lerp(ZB, 109.5, i/50)"), ("lerp(-105.8, ZB-.02", "lerp(-110.4, ZB-.02"), ("strake(F, sg, ZB+.1, 100", "strake(F, sg, ZB+.1, 104.6"), ("strake(F, sg, ZB, 102, lambda z: 3.1", "strake(F, sg, ZB, 106.6, lambda z: 4.0"), ("strake(F, sg, -100, ZB", "strake(F, sg, -104.6, ZB"), ("strake(F, sg, -98, -45", "strake(F, sg, -102.6, -41"),
             ("z = 74.4+2.06*i", "z = 84.0+1.72*i"), ("z = 75.2+2.5*i", "z = 84.8+2.0*i"), ("z = -100.6+2.05*i", "z = -105.2+2.2*i"), ("(75.6, 83, 90, -52, -60, -68, -78, -88)", "(84.6, 89, 94, -46, -56, -68, -80, -92)"), ("(-58, -40, -19, 8, 21, 36, 55, 79, 93)", "(-58, -40, -14, 12, 26, 55, 86, 97)"), ("v, zc, R = .6, -74.4, 4.2", "v, zc, R = .6, -79.2, 4.2"),
             ("one_anchor(F, sg, 92.4, 5.7); one_anchor(F, sg, 88.0, 5.6, 1.05)", "one_anchor(F, sg, 97.0, 5.9); one_anchor(F, sg, 92.6, 5.8, 1.05)"), ("z = 95.6; e = ME(z)", "z = 100.2; e = ME(z)"), ("(7.4, 8.4, 9.69, 11.2, 12.8, 14.3, 15.8, 17.2, 18.2)", "(6.8, 8.0, 9.7, 11.2, 12.8, 14.4, 16.0, 17.4, 18.5)"), ("bilge_keel(K, L, -36, 32, y=lambda z: -7.55", "bilge_keel(K, L, -34, 34, y=lambda z: -7.5"), ("barbette(F, 5, MD(0", "barbette(F, 3, MD(0"), ("(z, y1), r = TT[i], 4.62", "(z, y1), r = TT[i], 4.6")): _r(a, b)
_m = types.ModuleType('fuso_for_kongo'); _m.__file__ = _p; exec(compile(_s, _p, 'exec'), _m.__dict__)
globals().update({k: v for k, v in _m.__dict__.items() if not k.startswith('__')})
import fine as fn, takao_bridge as tb
from fine import *
from bearn import run_
from mutsu import head, curve
from ijn import gunhouse, H36
pu, rnd, S_ = mb.pu, mb.rnd, mb.S_
U = lambda x, z: FCD(x, z)

# Her turrets, laid down at Barrow and raised to 43 degrees at Yokosuka: a long house of flat plates, its flanks
# leaning out from a narrow foot, the face in three flats, the roof falling forward in two pitches.
K36 = {**H36, 'H': 2.72, 'port': .7, 'foot': [(2.55, 4.75), (4.1, 2.35), (4.45, .4), (4.45, -2.5), (3.75, -4.75), (2.75, -5.15)], 'head': [(2.35, 3.2), (3.95, 1.5), (4.72, 0.0), (4.72, -2.7), (4.0, -5.0), (2.9, -5.45)], 'rail': [(3.8, 1.1), (4.5, -.3), (4.5, -2.6), (3.85, -4.7)], 'rf': (-5.2, .3, 5.15), 'cap2': -4.0, 'straps': ((0, (.3, .7)), (1, (.5,)), (2, (.25, .5, .75)), (3, (.5,))), 'butts': ((.6, 4.0), (-2.3, 4.2)), 'vents': ((-.4, 3.6, .28), (-2.8, 3.4, .25), (.9, .95, .2))}
def turret36k(b, g): return gunhouse(b, g, K36)
def turret36kr(b, g): return gunhouse(b, g, K36, True)
import ijn_fine as jf
KINDS = {**jn.KINDS, **jf.KINDS, 't36k': (turret36k, 2), 't36kr': (turret36kr, 2)}

FAZ, FBZ, FTOP = 9.0, -6.6, 21.6                                                        # her funnels
GP = 15.7                                                                              # the platforms round them
AT_ = -12.9                                                                              # her after tower
A2 = [(4.55, kb.HD, 35.0, .7), (3.4, GP+.6, 17.4, 1.1), (kb.Q25[0], kb.HP, kb.Q25[1], 1.0), (3.5, GP, -.9, 1.57), (7.9, 11.05, 19.5, 1.7)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, v, z, a) in enumerate(A2): SEATS.append(('aa25d', f'Twin25_{s}{i+1}', sg*x, v+.04, z, sg*a))
SHEET = {'main': ['t36k', 't36kr'], 'sec': ['c15'], 'aa': [
    ('h127t', '12.7 cm Type 89', 127, 4.0, 6200, 'ha', (-.14, 1.57), ['Four 12.7 cm/40 Type 89 twins in their shields, two a side: abreast her tower bridge, and on', 'the platforms between her funnels.'], 'dp'),
    ('aa25d', '25 mm Type 96 twin', 25, .16, 3000, 'aa25d', (-.175, 1.396), ['Ten twin 25 mm Type 96, as she had them in December 1941: at the foot of her tower bridge and', 'half way up it, before and between her funnels, and on stands abreast the fore one.'])]}
FIT = dict(seed=36, dense=1.3, bridges=('Lower_Bridge', 'Compass_Bridge', 'Bridge_Roof', 'Director_Deck', 'Fighting_Block', 'Operations_Bridge'))
VIEWS = {'bow': ((-72, 28, 172), (0, 9, 36), 32), 'quarter': ((76, 32, -172), (0, 7, -32), 32), 'port': ((290, 18, 0), (0, 12, 0), 45), 'stbd': ((-290, 18, 0), (0, 12, 0), 45), 'top': ((0, 306, 0), (0, 0, .01), 43), 'tower': ((-38, 27, 80), (0, 21, 32), 42), 'toweraft': ((34, 32, -4), (0, 21, 26), 46), 'foot': ((-20, 15, 56), (-3, 11, 33), 46),
         'funnels': ((44, 26, 8), (0, 13, 2), 50), 'funnelf': ((-26, 27, 32), (0, 14, 8), 46), 'mid': ((90, 15, 2), (0, 13, 2), 26), 'waist': ((-30, 22, -14), (-3, 10, 2), 48), 'after': ((-30, 24, -40), (0, 12, -13), 42), 'aftp': ((26, 26, -34), (0, 12, -12), 46), 'turrets': ((24, 22, 98), (0, 9, 56), 42), 'gun': ((14, 14, 72), (0, 10, 54), 40), 'gunaft': ((-14, 19, 34), (0, 11.5, 50), 40) if False else ((13, 17, -34), (0, 10, -24), 40),
         'side': ((52, 12, 56), (12, 5, 28), 40), 'air': ((30, 24, -72), (0, 7, -48), 44), 'quarterdeck': ((32, 26, -124), (0, 5, -80), 44), 'stern': ((-28, 13, -138), (0, 2, -100), 38), 'under': ((-44, -16, -132), (0, -5, -86), 34), 'ahead': ((0, 16, 190), (0, 18, 30), 20), 'fcsl': ((26, 22, 118), (0, 7, 76), 42), 'cas': ((32, 10, 50), (11, 5, 32), 36)}
LAMPS = []


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=34); H.crease = 40; out.append(H); dk(top, lambda z: 'wood'); dk(low, lambda z: 'wood' if z < -41 else 'grey')
    dk([(x, FC(z)+.0, z) for x, z in D1C], lambda z: 'wood'); LAMPS.clear()
    for f in (underwater, on_side, casemates, forecastle, waist, kb.tower, gun_stands, fore_funnel, after_funnel, mainmast, after_tower, boats, aircraft_deck, quarterdeck, rigging): f(out)
    for s in (1, -1): x, z = kb.SL[0]; LAMPS.append(('sl_jpn60', s*x, kb.RF+.68, z, s))
    return out, stand(out, SEATS, KINDS, crease_by={'t36k': 30, 't36kr': 30, 'c15': 30, 'h127t': 34})


def pick(base, hw, hl, a): return base[min(range(len(base)), key=lambda j: abs((math.atan2(base[j][0]/hw, base[j][1]/hl)-a+pi) % (2*pi)-pi))]


# ---- her deck from the bridge to the break ------------------------------------------------------------------------------------------------------------------
def waist(out):
    A = P('Waist'); A.crease = 34; out.append(A); barbette(A, 2, FC(-24.2))
    for s in (1, -1):
        for x, z, r, h in ((9.4, 22.4, .4, 1.1), (8.6, 14.8, .36, 1.0), (4.4, 21.2, .42, 1.2), (3.6, -13.6 if False else -19.0, .4, 1.1), (8.2, -4.4, .36, 1.0), (7.4, -20.2, .42, 1.1), (6.4, -31.0, .4, 1.05), (8.4, -34.4, .34, .95), (3.0, -34.8, .36, 1.0), (5.0, -38.6, .4, 1.05), (9.6, 38.8, .36, 1.0)): mushroom(A, s*x, U(x, z), z, r, h)
        cowl(A, s*7.0, U(7, 23), 23.0, 0, .36, 2.0); cowl(A, s*6.0, U(6, -18), -18.2, pi, .34, 1.8); cowl(A, s*6.8, U(6.8, -36.4), -36.6, pi, .34, 1.8); hatch(A, s*8.4, U(8.4, -24), -23.6, .95, 1.4); hatch(A, s*8.9, U(8.9, 36), 36.0, .95, 1.4); hatch(A, s*4.0, U(4, -32), -32.0, .9, 1.3); hosereel(A, s*7.4, U(7.4, -28), -28.0, s*pi/2, .42, .66); hosereel(A, s*7.6, U(7.6, 38.8), 39.4, s*pi/2, .42, .66)
        for z, x in ((-21.6, 9.6), (-31.8, 8.9), (12.2, 11.7), (40.8, 9.8)): A.box(1.5, .95, .7, s*x, U(x, z)+.5, z, .05, 'grey', RY(pi/2)) if z < 0 else bitt(A, s*x, U(x, z), z, 0, .14, .44, .72)
        raft_flat(A, s*7.2, U(7.2, -33)+.24, -35.6 if False else -33.4, 1.4, 2.6, .18); us.paravane(A, s*8.0, U(8, 41)+.5, 43.4, pi)
        A.stairs((s*2.6, L.main_y(-44)-.0, -44.4), (s*2.6, FC(-41)+.0, -41.7), .7) if False else None


# ---- the stands of her guns ------------------------------------------------------------------------------------------------------------------------------------
def gun_stands(out):
    """The platforms of her four 12.7 cm twins and the light guns' tubs abreast the fore funnel: the fore pair low on a bowed drum abreast the bridge, the after pair on a wing of the
    boat deck carried on an arcade of plate, arched between its posts."""
    A = P('Gun_Platforms'); A.crease = 34; out.append(A); R = 3.12
    x, v, z = HAG[0]; b = FC(28)
    for s in (1, -1):
        A.lathe([(1.95, b-v-.06), (1.95, b-v+.2), (2.05, -.75), (R-.03, -.3), (R, -.24), (R, 0), (0, 0)], s*x, v, z, 'y', 48, 'grey'); A.lathe([(R-.05, .005), (0, .005)], s*x, v, z, 'y', 44, 'deck'); A.lathe([(1.75, 0), (1.75, .04), (1.6, .05)], s*x, v, z, 'y', 40, 'grey')
        screen(A, ring_of(s*x, z, R, *((-.95, pi+.95) if s > 0 else (pi-.95, 2*pi+.95)), 32), v-.05, v+1.0, .8, plates=True); [(pu(A, T(s*x, v, z) @ RY(s*lerp(-.4, 3.5, k/8))), web(A, [(2.05, -.8), (R-.1, -.26), (2.05, -.24)], .04), A.pop()) for k in range(9)]
        for a in (.5, 1.1, 1.7, 2.3): A.locker(s*x+s*(R-.24)*math.sin(a), v, z-(R-.24)*math.cos(a), .8, .8, .34, s*(pi-a), 'grey')
        A.stairs((s*(x-1.2), b, z+R+1.6), (s*(x-1.2), v, z+R-.1), .6)
        # the after stand: its plate, kidney shaped, the wall under it with its arches
        X, V, Z = HAG[1]; o = [(3.0, -1.6), (4.6, -1.6), (8.0, -.6), (9.85, .3), (10.75, 1.8), (10.75, 3.8), (9.85, 5.3), (8.0, 6.1), (3.0, 6.1)]; q = S_(rnd(o, 1), s); w = S_(rnd(o, 1)[1:-1], s)
        A.prism(q, V-.12, V-.002, 'grey', top=False); A.prism(q, V-.002, V, 'deck', bottom=False); tread(A, q, V, .62); screen(A, w, V-.12, V+1.0, .85, plates=True); A.lathe([(1.75, 0), (1.75, .04), (1.6, .05)], s*X, V, Z, 'y', 40, 'grey'); b2 = FC(2)
        f = Line(S_([(5.0, -1.2), (7.8, -.3), (9.55, .65), (10.3, 2.0), (10.3, 3.6), (9.55, 4.95), (7.9, 5.65), (4.4, 5.65)], s)); n = 7; l = f.L/n
        for i in range(n):
            a, c = f.at(l*i), f.at(l*(i+1)); d = math.dist(a, c); yaw = math.atan2(c[0]-a[0], c[1]-a[1]); H_ = V-.1-b2; r = min(.42, d*.35)
            arch = [(.12, 0), (.12, H_-.35-r)]+[(.12+r-r*math.cos(t), H_-.35-r+r*math.sin(t)) for t in [pi/2*k/6 for k in range(1, 7)]]+[(d-.12-r+r*math.sin(t), H_-.35-r+r*math.cos(t)) for t in [pi/2*k/6 for k in range(7)]]+[(d-.12, 0)]
            with A.at(T(a[0], b2, a[1]) @ RY(yaw)): A.side([(0, 0), (0, H_), (d, H_), (d, 0)]+arch[::-1], .07, 0, mat='grey'); A.box(.24, H_, .24, 0, H_/2, 0, .03, 'grey')
        for a in (.2, .9, 1.6): A.locker(s*(X+2.84*math.sin(a+.3)), V, Z+2.84*math.cos(a+.3), .8, .8, .34, s*(a+.3), 'grey')
        A.rungs(s*3.4, b2+.2, V+.0, -1.66, 'z-', .42, .33, .12); mushroom(A, s*3.8, V, 4.6, .32, .8)
        # the tubs abreast the fore funnel, long and six-sided, on a plated foot
        x4, v4, z4 = A2[4][:3]; v4 = 11.05; o = [(6.35, 17.5), (7.0, 16.6), (9.3, 16.6), (9.75, 17.6), (9.75, 21.4), (9.3, 22.3), (7.0, 22.3), (6.35, 21.4)]; q = S_(o, s); b4 = FC(19.5); m = S_([(lerp(8.0, x_, .62), lerp(19.45, z_, .7)) for x_, z_ in o], s)
        A.loft([[(x_, b4-.05, z_) for x_, z_ in m], [(x_, v4-1.0, z_) for x_, z_ in m], [(x_, v4-.12, z_) for x_, z_ in q]], 'grey', caps=False); A.prism(q, v4-.12, v4-.002, 'grey', top=False); A.prism(q, v4-.002, v4, 'deck', bottom=False); tread(A, q, v4, .6); screen(A, q, v4-.1, v4+1.1, .85, closed=True, plates=True); [A.tube([(x_*1.0, y, z_) for x_, z_ in m], .03, 5, 'grey', closed=True) for y in (b4+.06, v4-1.0)]
        A.push(T(m[3][0]+s*.0, 0, 19.4) @ RY(s*pi/2)); A.door(.6, b4+.1, .02, 'z+', .66, 1.55); A.port(-.8, b4+1.4, .02, 'z+', .16); A.rungs(-1.6, b4+.2, v4-.9, .02, 'z+', .4, .33, .1); A.pop(); A.lathe([(.85, 0), (.85, .05), (.76, .06), (0, .06)], s*x4, v4-.02, z4, 'y', 30, 'grey'); sight95(A, s*8.05, v4, 21.5, s*1.2); [A.locker(s*x_, v4, z_, .8, .7, .42, a, 'grey') for x_, z_, a in ((7.2, 17.1, 0), (9.0, 17.1, 0), (6.8, 21.3, s*pi/2))]


# ---- her two funnels ---------------------------------------------------------------------------------------------------------------------------------------------
def pipes(A, base, hw, hl, z0, y0, L_):
    for a, rr, e in L_: x, q = pick(base, hw, hl, a); n = Vector((x/hw, 0, q/hl)).normalized(); X, Z = x+n.x*(rr+.07), z0+q+n.z*(rr+.07); steam(A, [(X, y0, Z), (X, (y0+FTOP)/2, Z), (X, FTOP-1.0+e, Z)], rr, .3, 2.6)


def plinth(A, o, y1, vents, seed=1):
    """A low house an uptake comes up through, its intakes, doors and scuttles."""
    f = mirror(o); b = lambda x, z: U(x, z)-.05; A.prism(f, b, y1-.05, 'grey', top=False, bottom=False); deck_plate(A, mirror([(x+.08, z) for x, z in o]), y1, .09); A.tube([(x*1.004, y1-.6, z) for x, z in f], .026, 5, 'grey', closed=True); A.tube([(x*1.004, U(x, z)+.12, z) for x, z in f], .045, 5, 'grey', closed=True)
    i = max(range(len(o)-1), key=lambda i: abs(o[i+1][1]-o[i][1])); a, c = o[i], o[i+1]
    for s in (1, -1):
        L_ = Line(S_([a, c], s)); g = lambda t: t if s > 0 else L_.L-t
        for k, t in enumerate(run_(1.0, L_.L-.9, 1.7)): A.push(L_.frame(g(t), U(a[0], a[1])+1.35, .01)); (louvre(A, 1.15, .85) if k % 3 != 1 else A.door(0, -1.22, 0, 'z+', .68, 1.55)); A.pop()
        for t in run_(.2, L_.L-.1, 1.7): A.push(L_.frame(g(t), 0, 0)); strap(A, .1, y1-FC(0)-.3, 0, (y1+FC(0))/2, 0, .02); A.pop()


def fore_funnel(out):
    """Her fore funnel, broader than the other, plated aprons sloped down either flank of it; round its fore end the light guns' and lamps' platforms on four lattice legs and a sloped wall."""
    A = P('Fore_Funnel'); A.crease = 38; out.append(A); N = 56; hw, hl = 2.55, 3.05; base = oval(hw, hl, N, .22); r = lambda k, y: [(x*k, y, FAZ+q*k) for x, q in base]; KA = 9.7
    plinth(A, [(2.9, 3.6), (3.7, 4.2), (3.7, 14.6), (3.2, 15.2)], KA, ()); A.loft([r(1.12, KA-.02), r(1.12, KA+.25), r(1.0, KA+.5), r(1.0, FTOP-1.5)], 'grey', caps=False); head(A, r, FTOP, FAZ, hw, hl, N, 3.6); A.tube(r(1.12, KA+.22), .03, 5, 'grey', closed=True)
    for y in run_(KA+1.7, FTOP-2.0, 1.4): A.tube(r(1.006, y), .03, 5, 'grey', closed=True)
    for j in range(0, N, 7): A.tube([(base[j][0]*1.004, y, FAZ+base[j][1]*1.004) for y in (KA+.5, FTOP-1.55)], .02, 4, 'grey')
    pipes(A, base, hw, hl, FAZ, KA+.1, ((.2, .16, 2.2), (-.2, .16, 2.2), (.5, .12, 1.0), (-.5, .12, 1.0), (pi-.25, .15, 1.6), (pi+.25, .15, 1.6), (2.4, .1, -1.6), (-2.4, .1, -1.6)))
    with A.at(T(-2.6, 0, FAZ) @ RY(-pi/2)): fn.cage(A, T(0, 0, 0), GP+.1, FTOP-.2, .42, .16, True)
    for s in (1, -1):
        # the apron: a jacket of plate that stands off the funnel's flank, its top edge cut on a slope from the after side down to the fore
        q = [pick(base, hw, hl, s*a) for a in [lerp(.55, 2.6, i/12) for i in range(13)]]; e = 1.09; zz_ = [z for x, z in q]; tp = lambda i: lerp(15.6, 19.7, (max(zz_)-q[i][1])/(max(zz_)-min(zz_))); g = [[(x*e, y0_, FAZ+z*e) for x, z in q] for y0_ in (GP-.4,)]+[[(x*e, tp(i), FAZ+z*e) for i, (x, z) in enumerate(q)], [(x*1.01, tp(i)+.18, FAZ+z*1.01) for i, (x, z) in enumerate(q)]]
        grid(A, g, 'grey', flip=s > 0); A.tube(g[1], .035, 6, 'grey'); [A.tube([g[0][i], g[1][i]], .02, 5, 'grey') for i in range(0, 13, 3)]; [A.add([g[0][i], g[1][i], (q[i][0], g[1][i][1], FAZ+q[i][1]), (q[i][0], g[0][i][1], FAZ+q[i][1])], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey') for i in (0, 12)]
        # her sirens on a shelf before her
        A.lathe([(.12, 0), (.12, .35), (.2, .6), (.2, .7), (0, .7)], s*.7, 18.9, FAZ+hl+.45, 'y', 14, 'brass'); A.tube([(s*.7, 17.4, FAZ+hl+.1), (s*.7, 18.9, FAZ+hl+.45)], .05, 7, 'grey')
    A.box(1.9, .06, .7, 0, 18.85, FAZ+hl+.4, .01, 'dark')
    # the platform round her fore end, stepped: the light guns' a little the higher, forward of the lamps'
    PF = [(0, 19.0), (2.6, 19.0), (4.3, 18.5), (4.8, 17.4), (4.5, 16.2), (3.9, 15.4), (4.3, 14.5), (5.0, 13.6), (5.0, 12.4), (4.2, 11.3), (4.2, 5.6), (4.9, 5.0), (5.0, 4.0), (4.2, 3.1), (2.7, 3.0)][::-1]; o = PF; f = rnd(o, 2); hi = lambda z: GP+.6 if z > 15.4 else GP
    lo = [q for q in f if q[1] < 15.3]; up = [q for q in f if q[1] >= 15.1]
    for s in (1, -1):
        k = S_(lo, s); inn = [(x_*1.03, FAZ+z_*1.03) for x_, z_ in [pick(base, hw, hl, s*a) for a in [lerp(2.9, .2, i/len(lo)) for i in range(len(lo))]]]; G = list(zip(S_(lo, 1), [(abs(a), b) for a, b in inn]))
        top = [[(s*a[0], GP, a[1]) for a, b in G], [(s*b[0], GP, b[1]) for a, b in G]]; grid(A, top, 'deck', flip=s < 0); grid(A, [[(x, y-.1, z) for x, y, z in r_] for r_ in top], 'grey', flip=s > 0); screen(A, k, GP-.12, GP+1.0, .85, plates=True)
        for i in range(2, len(lo)-1, 3):
            (x0, z0), (x1, z1) = G[i][1], G[i][0]; A.push(T(0, 0, 0)); knee(A, (s*x0, z0), (s*x1, z1), GP-.1, .5, .04, math.dist(G[i][0], G[i][1]) > 1.0, .1); A.pop()
        # its legs, latticed in pairs, and the wall sloped down to the deck house
        for (xa, za), y1 in (((4.2, 17.5), GP+.5), ((4.5, 13.0), GP-.1), ((4.5, 4.1), GP-.1)):
            b = FC(za); lattice(A, (s*xa, b, za), (s*(xa-.05), y1, za), 1.0, .85, 5, .055, .032, 4, False); A.box(1.3, .08, 1.3, s*xa, b+.03, za, .02, 'grey')
        A.add([(s*3.72, KA, 11.0), (s*3.72, KA, 14.4), (s*2.7, GP-.1, 13.2), (s*2.7, GP-.1, 11.4)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey')
        x, z = 3.85, 13.1; A.lathe([(1.5, GP), (1.5, GP+.9), (1.62, GP+1.0), (1.62, GP+1.1), (0, GP+1.1)], s*x, 0, z, 'y', 40, 'grey') if False else A.lathe([(.8, GP), (.8, GP+.1), (.6, GP+.18), (.6, GP+.8), (.78, GP+.88), (.78, GP+.96), (0, GP+.96)], s*x, 0, z, 'y', 34, 'grey'); LAMPS.append(('sl_jpn110', s*x, GP+.96, z, s))
        tb.lamp_sight(A, s*3.7, GP, 9.0, s*1.4); big_glasses(A, s*3.7, GP, 7.4, s*1.6, .12); sight95(A, s*4.2, GP, 4.1, s*1.9); A.locker(s*3.4, GP, 10.6, .9, .7, .42, s*pi/2, 'grey'); A.lathe([(.85, 0), (.85, .05), (.76, .06), (0, .06)], s*A2[1][0], GP+.58, A2[1][2], 'y', 30, 'grey')
        # the hoops of the awning over the lamps, as she carried them
        for z_ in (15.6, 16.2): A.tube([(s*1.4, GP+.6 if z_ > 15.4 else GP, z_)]+[(s*(1.4+1.0-1.0*math.cos(t)), GP+2.2+.8*math.sin(t), z_) for t in [pi*.62*i/8 for i in range(9)]], .03, 6, 'grey')
    w = mirror(up+[(0, 19.0)] if up[-1][0] > .01 else up); A.prism(w, GP+.5, GP+.598, 'grey', top=False); A.prism(w, GP+.598, GP+.6, 'deck', bottom=False); tread(A, w, GP+.6, .62); screen(A, whole(up), GP+.48, GP+1.65, .85, plates=True); A.wall([(-3.95, 15.25), (3.95, 15.25)], GP-.1, GP+.6, .05); [A.beam((-3.9, GP+.38, z), (3.9, GP+.38, z), .1, .22, 'grey') for z in (15.6, 16.6, 17.6, 18.5)]; lines_on(A, [(3.9, 15.35), (-3.9, 15.35)], GP+.6, every=1.1)


def after_funnel(out):
    A = P('After_Funnel'); A.crease = 38; out.append(A); N = 56; hw, hl = 2.4, 2.7; base = oval(hw, hl, N, .24); r = lambda k, y: [(x*k, y, FBZ+q*k) for x, q in base]; KB_ = 9.0
    plinth(A, [(2.4, -10.2), (3.1, -9.7), (3.1, -3.0), (2.5, -2.3)], KB_, ()); A.loft([r(1.12, KB_-.02), r(1.12, KB_+.25), r(1.0, KB_+.5), r(1.0, FTOP-1.5)], 'grey', caps=False); head(A, r, FTOP, FBZ, hw, hl, N, 3.6); A.tube(r(1.12, KB_+.22), .03, 5, 'grey', closed=True)
    for y in run_(KB_+1.7, FTOP-2.0, 1.4): A.tube(r(1.006, y), .03, 5, 'grey', closed=True)
    for j in range(0, N, 7): A.tube([(base[j][0]*1.004, y, FBZ+base[j][1]*1.004) for y in (KB_+.5, FTOP-1.55)], .02, 4, 'grey')
    pipes(A, base, hw, hl, FBZ, KB_+.1, ((.3, .13, .8), (-.3, .13, .8), (1.2, .15, 1.2), (-1.2, .15, 1.2), (1.75, .1, -1.5), (-1.75, .1, -1.5), (2.3, .17, 1.9), (-2.3, .17, 1.9), (pi-.2, .12, 1.0), (pi+.2, .12, 1.0)))
    with A.at(T(2.44, 0, FBZ-.4) @ RY(pi/2)): fn.cage(A, T(0, 0, 0), KB_+.4, FTOP-.2, .42, .16, True)
    for s in (1, -1): A.prism(S_([(2.2, FBZ+.6), (3.1, FBZ+.8), (3.1, FBZ+2.0), (1.9, FBZ+2.0)], s), 15.95, 16.0, 'dark'); lines_on(A, S_([(3.05, FBZ+.85), (3.05, FBZ+1.95)], s), 16.0, every=.7); A.push(T(s*2.42, KB_+.6, FBZ+.9) @ RY(s*(pi/2-.12))); A.door(0, 0, 0, 'z+', .56, 1.2); A.pop()


# ---- her mainmast -------------------------------------------------------------------------------------------------------------------------------------------------
MZ, MH = 1.6, 33.0
def mainmast(out):
    """A tripod: the thick mast between the funnels, two legs raked aft and out either side of the after one; the light guns' platform round its foot; the starfish, the yard, the topmast; the boats' derrick at its fore side."""
    A = P('Mainmast'); A.crease = 38; out.append(A); b = FC(MZ); us.pole(A, (0, b-.1, MZ), (0, MH, MZ), table([(7, .46), (20, .42), (MH, .32)]), 24); foot_ = lambda s: (s*5.2, FC(-4.6)-.05, -4.7); hd = (0, MH-2.6, MZ-.25)
    for y in run_(b+1.2, MH-1.6, 1.9): A.tube([(0, y-.07, MZ), (0, y+.07, MZ)], .47-.0045*(y-7), 24, 'grey')
    A.lathe([(1.0, b), (1.0, b+.08), (.62, b+.3), (.5, b+.7)], 0, 0, MZ, 'y', 28, 'grey'); A.rungs(0, b+.6, MH-1.0, MZ+.42, 'z+', .42, .33, .13)
    for s in (1, -1):
        f = Vector(foot_(s)); h = Vector(hd)+Vector((s*.3, 0, 0)); A.tube([tuple(f), tuple(f.lerp(h, .5)), tuple(h)], .33, 20, 'grey'); A.lathe([(.75, 0), (.75, .08), (.5, .3), (.42, .7)], f.x, f.y, f.z, 'y', 26, 'grey')
        for t in run_(.08, .95, .085): p = f.lerp(h, t); q = f.lerp(h, t+.006); A.tube([tuple(p), tuple(q)], .35, 20, 'grey')
        for t in (.36, .62): p = f.lerp(h, t); A.rod(tuple(p), (0, p.y, MZ-.3), .1, 10, 'grey')
        p, q = f.lerp(h, .36), f.lerp(h, .62); A.rod((-p.x, p.y, p.z), tuple(p), .08, 8, 'grey') if s > 0 else None; A.rod(tuple(p), (0, q.y, MZ-.3), .045, 6, 'grey')
    # the light guns' platform, two round lobes on struts off the mast
    o = [(0, -2.9), (2.2, -2.9), (4.2, -2.6), (5.0, -1.5), (5.0, -.4), (4.3, .75), (2.6, 1.2), (1.4, 2.6), (0, 2.8)]; f = rnd(o, 2); keep = lambda x, z: abs(x) > 0 or True
    mb.deckp(A, f, GP); mb.under(A, f, GP, .2, 0.0, 1.0, .5, (.62,)); mb.bulwark(A, f, GP, 1.05, closed=False)
    for s in (1, -1):
        A.tube([(s*.35, 13.0, MZ-.2), (s*3.9, GP-.15, -.9)], .11, 10, 'grey'); A.tube([(s*.35, 13.0, MZ-.2), (s*2.0, GP-.15, -2.2)], .08, 8, 'grey'); A.lathe([(.85, 0), (.85, .05), (.76, .06), (0, .06)], s*A2[3][0], GP-.02, A2[3][2], 'y', 30, 'grey'); A.locker(s*1.4, GP, -2.4, .9, .7, .42, 0, 'grey'); A.locker(s*4.5, GP, -1.9, .7, .7, .4, s*2.2, 'grey')
        x, z = 1.75, 1.0; big_glasses(A, s*x, GP, z, s*.8, .12)
    # its head
    y = MH-1.4; A.lathe([(.36, -1.2), (.72, -.4), (.85, -.08), (.85, .1), (0, .12)], 0, y, MZ, 'y', 26, 'grey'); p = [(.9, MZ-1.7), (1.75, MZ-1.1), (1.75, MZ+.9), (.9, MZ+1.4)]; deck_plate(A, mirror(p), y+.18, .08); lines_on(A, whole(p)+[p[0]], y+.18, every=.9)
    for s in (1, -1):
        A.lathe([(0, 0), (.15, 0), (.13, 4.2), (.05, 8.4), (0, 8.4)], 0, y-.25, MZ, 'x' if s > 0 else '-x', 14, 'grey'); [A.rod((s*x, y-.3, MZ), (0, y-2.0-.14*x, MZ), .03, 5, 'grey') for x in (2.4, 4.6, 6.6)]
        for x in (3.0, 4.4, 5.8, 7.2, 8.1): A.lathe([(.03, 0), (.065, -.05), (.065, -.14), (0, -.19)], s*x, y-.36, MZ, 'y', 8, 'dark')
        A.rod((0, y-.2, MZ), (s*2.6, y+.1, MZ-2.0), .05, 7, 'grey')
    us.pole(A, (0, MH-1.5, MZ-.1), (0, 46.5, MZ-.4), table([(30, .19), (38, .13), (46.5, .05)]), 14); us.yard_on(A, 41.0, MZ-.3, 3.6, .06, (.35, .6, .85)); [A.lathe([(.13, 0), (.13, .22), (.05, .3), (0, .31)], 0, v, MZ-.1, 'y', 10, 'dark') for v in (36.4, 43.6)]
    A.tube([(0, 27.6, MZ-.4), (0, 30.4, -4.6)], .07, 8, 'grey'); A.rod((0, 31.6, MZ-.3), (0, 30.4, -4.5), .014, 4, 'rail')
    # the derrick, hinged at the mast's foot and topped up forward to starboard
    a, c = Vector((-1.5, 10.0, 3.3)), Vector((-5.6, 24.0, 14.6)); A.box(.8, .5, .8, -.9, 9.8, 2.7, .05, 'grey'); n = 9; d = (c-a).normalized(); sd = d.cross(Vector((0, 1, 0))).normalized(); up_ = sd.cross(d)
    R_ = [[a.lerp(c, i/n)+(sd*e+up_*g)*(.12+.26*math.sin(pi*max(.04, i/n))) for e, g in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for i in range(n+1)]; [A.tube([tuple(q[k]) for q in R_], .055, 7, 'grey') for k in range(4)]
    for i in range(n):
        for k in range(4): A.rod(tuple(R_[i][k]), tuple(R_[i+1][(k+1) % 4]), .024, 4, 'grey'); A.rod(tuple(R_[i][k]), tuple(R_[i][(k+1) % 4]), .024, 4, 'grey')
    [A.rod((q*.15, y-.5, MZ+.4), tuple(c+Vector((q*.1, .1, 0))), .016, 4, 'rail') for q in (-1, 1)]; fn.fall(A, tuple(c), (c.x, 12.2, c.z)); fn.hook(A, c.x, 12.1, c.z); fn.wire_reel(A, -3.0, FC(0), 2.6, 0)


# ---- her after tower ----------------------------------------------------------------------------------------------------------------------------------------------
def after_tower(out):
    """A tapered column rounded at its corners, her after main director on its head; abaft it, corbelled out either side on dished bowls, the two high-angle directors; the shut hut between them."""
    A = P('After_Tower'); A.crease = 34; out.append(A); N = 48; ov = lambda hw, hl, v, z=AT_: [(x, v, z+q) for x, q in oval(hw, hl, N, .42)]; f0 = FC(AT_)-.05; Y1, Y2 = 17.6, 19.0
    plinth(A, [(2.5, -17.4), (3.2, -16.9), (3.2, -11.1), (2.6, -10.6)], 9.4, ()); D_ = lambda v: (lerp(2.35, 1.75, (v-9.4)/(Y1-9.4)), lerp(2.5, 1.9, (v-9.4)/(Y1-9.4)))
    A.loft([ov(*D_(9.35), 9.35), ov(*D_(13.4), 13.4), ov(*D_(Y1), Y1)], 'grey', caps=False); [A.tube(ov(D_(v)[0]*1.006, D_(v)[1]*1.006, v), .03, 5, 'grey', closed=True) for v in (9.5, 11.4, 13.4, 15.4, Y1-.1)]
    A.loft([ov(1.75, 1.9, Y1-.9), ov(2.5, 2.6, Y1-.1), ov(2.55, 2.65, Y1)], 'grey', caps=False); A.prism([(x, z) for x, _, z in ov(2.55, 2.65, 0)], Y1-.01, Y1, 'deck'); lines_on(A, [(x*.97, AT_+(z-AT_)*.97) for x, _, z in ov(2.55, 2.65, 0)]+[(ov(2.47, 2.57, 0)[0][0], ov(2.47, 2.57, 0)[0][2])], Y1, every=.95)
    A.lathe([(1.35, Y1), (1.35, Y1+.12), (1.2, Y1+.2), (1.2, Y2-.12), (1.5, Y2-.04), (1.5, Y2), (0, Y2)], 0, 0, AT_, 'y', 40, 'grey'); main_director(A, 0, Y2, AT_, pi)
    def at(a, v, o=.0): hw, hl = D_(v); q = min(oval(hw, hl, 96, .42), key=lambda q: abs((math.atan2(q[0]/hw, q[1]/hl)-a+pi) % (2*pi)-pi)); return T(q[0], v, AT_+q[1]) @ RY(math.atan2(q[0]/hw**1.4, q[1]/hl**1.4)) @ RX(-.07) @ T(0, 0, o)
    for s in (1, -1):
        for v in (10.6, 12.6, 14.6, 16.2):
            for a in ((.35, 1.0, 1.6) if v < 16 else (.6, 1.4)): A.push(at(s*a, v, .02)); A.port(0, 0, 0, 'z+', .15); A.pop()
        for a in (.68, 1.3): [(pu(A, at(s*a, (p+q)/2, .0)), strap(A, .1, q-p-.1, 0, 0, 0, .02), [stud(A, e, y, .018, .012, .012) for y in run_(-(q-p)/2+.1, (q-p)/2-.1, .3) for e in (-.035, .035)], A.pop()) for p, q in ((9.5, 11.4), (11.4, 13.4), (13.4, 15.4))]
        A.push(at(s*2.0, 9.5)); A.door(0, 0, 0, 'z+', .62, 1.5); A.pop(); steam(A, [tuple(at(s*.12, v, .12) @ Vector((0, 0, 0))) for v in (9.5, 13.4, Y1-.6)], .06, .1, 1.6)
        # the high-angle directors on their bowls
        x, z, y = 2.75, -16.7, 16.8; A.lathe([(.35, -3.6), (.95, -2.9), (1.45, -1.9), (1.72, -.8), (1.78, -.35), (1.78, 0), (0, 0)], s*x, y, z, 'y', 44, 'grey'); [A.ring(rr+.01, .024, s*x, y+v, z, 'y', 44, 5, 'grey') for rr, v in ((1.78, -.03), (1.78, -.35), (1.45, -1.9))]; [(pu(A, T(s*x, 0, z) @ RY(2*pi*k/10)), A.tube([(0, y-2.9, .97), (0, y-1.9, 1.47), (0, y-.8, 1.735), (0, y-.35, 1.79)], .022, 5, 'grey'), A.pop()) for k in range(10)]
        lines_on(A, [(s*(x+1.7*math.sin(a)), z+1.7*math.cos(a)) for a in ([lerp(.3, pi+.7, i/16) for i in range(17)][::s])], y, h=.95, wires=2, every=.95); ha_director(A, s*x, y+.02, z, s*2.2); [A.front([(s*1.7, y-.1), (s*1.7, y-3.7), (s*(x-.25), y-3.5), (s*x, y-3.5), (s*x, y-.1)][::s], .06, z+e, mat='grey') for e in (-.5, .5)]
        lines_on(A, S_([(2.5, -17.3), (3.1, -16.8), (3.1, -11.2)], s), 9.4, every=1.3)
    # the hut between and under them, joined to the column
    # (its foot is a narrow trunk, so that the long rangefinder of her third turret swings clear under the hut)
    n_ = [(1.0, -15.9), (1.15, -15.6), (1.15, AT_-1.0)]; A.prism(mirror(n_), 9.38, 13.3, 'grey', top=False); A.push(T(0, 0, -15.9) @ RY(pi)); A.door(0, 9.5, 0, 'z+', .66, 1.55); A.rungs(0, 11.4, 13.1, 0, 'z+', .42, .33, .13); A.pop()
    h = [(1.55, -17.9), (1.75, -17.5), (1.75, AT_-1.0)]; f = mirror(h); A.loft([[(x*.66, 12.95, -15+(z+15)*.42) for x, z in f], [(x, 13.45, z) for x, z in f], [(x, 16.6, z) for x, z in f]], 'grey'); [A.tube([(x*1.005, y, z) for x, z in f], rr, 5, 'grey', closed=True) for y, rr in ((16.58, .035), (15.0, .02), (13.47, .03))]; lines_on(A, [(-1.65, -17.3), (-1.5, -17.8), (1.5, -17.8), (1.65, -17.3)], 16.6, every=1.0)
    A.push(T(0, 0, -17.9) @ RY(pi)); [A.port(x, 15.0, 0, 'z+', .15) for x in (-.9, 0, .9)]; A.pop(); [(pu(A, T(s*1.76, 0, -16.6) @ RY(s*pi/2)), A.port(.9*s, 14.4, 0, 'z+', .15), A.pop()) for s in (1, -1)]


# ---- her boats -----------------------------------------------------------------------------------------------------------------------------------------------------------
def boats(out):
    A = P('Boats'); out.append(A)
    for s in (1, -1):
        x, z = 5.35, 12.2; v = U(x, z); fn.chocks(A, s*x, v, z, 11.0, 2.7, 1.45, 0, .5); (fn.motor_boat(A, s*x, v+.5, z, 0, 11.0, 2.7, 1.45) if s > 0 else seabee(A, s*x, v+.5, z, 11.0, 2.7, 1.45))
        x, z = 8.55, 10.2; v = U(x, z); fn.chocks(A, s*x, v, z, 10.6, 2.5, 1.05, 0, .5); fn.open_boat(A, s*x, v+.5, z, 10.6, 2.5, 1.05, 0, power=s < 0, oars=s > 0, nested=(7.0, 1.7, .7) if s > 0 else None)
        x, z = 9.6, -11.4; v = U(x, z); fn.chocks(A, s*x, v, z, 9.0, 2.35, .95, 0, .5); fn.open_boat(A, s*x, v+.5, z, 9.0, 2.35, .95, 0); [fn.davit(A, s, s*11.35, v-.05, z+e, 1.9, 4.0, foot=None) for e in (-3.4, 3.4)]
        x, z = 6.9, -48.2; v = MD(x, z); fn.chocks(A, s*x, v, z, 9.0, 2.35, .95, 0, .45); fn.open_boat(A, s*x, v+.45, z, 9.0, 2.35, .95, 0, oars=True)


# ---- the deck her aeroplanes were handled on -------------------------------------------------------------------------------------------------------------------------------
CATP = (0.0, 7.75, -48.6)                                                              # the head of the catapult's column
def aircraft_deck(out):
    """The raised deck between her after turrets, level with the forecastle's: carried on a house and on pillars, rails and turntables let into it, the catapult's column in its midst, the crane at its after corner to starboard."""
    A = P('Aircraft_Deck'); A.crease = 34; out.append(A); y = FC(-41.6); o = [(4.6, -57.4), (5.4, -56.6), (5.6, -44.0), (5.4, -41.4)]; f = mirror(o); q = [(3.4, -56.2), (4.0, -55.6), (4.0, -41.5)]
    A.prism(mirror(q), lambda x, z: MD(x, z)-.05, y-.1, 'grey', top=False, bottom=False); A.prism(f, y-.1, y-.002, 'grey', top=False); A.prism(f, y-.002, y, 'deck', bottom=False); tread(A, f, y, .75); A.tube([(x, y-.05, z) for x, z in f], .06, 6, 'grey', closed=True); A.tube([(x*1.004, MD(x, z)+.12, z) for x, z in mirror(q)], .045, 5, 'grey', closed=True)
    for s in (1, -1):
        for z in run_(-55.6, -42.6, 1.6): x = 5.2; A.beam((s*x, MD(x, z)-.03, z), (s*x, y-.1, z), .13, .13, 'grey') if round((z+55.6)/1.6) % 2 == 0 else None; knee(A, (s*4.0, z), (s*5.3, z), y-.1, .55, .045, True, .1)
        L_ = Line(S_([(4.0, -55.4), (4.0, -41.8)], s)); g = lambda t: t if s > 0 else L_.L-t
        for k, t in enumerate(run_(1.2, 12.6, 1.6)): A.push(L_.frame(g(t), MD(4, -48)+1.5, .01)); (A.port(0, 0, 0, 'z+', .16) if k % 4 != 1 else A.door(0, -1.42, 0, 'z+', .7, 1.6)); A.pop()
        w = S_([(4.5, -57.3), (5.3, -56.5), (5.5, -44.0), (5.35, -42.0)], s); lines_on(A, w, y, every=1.5)
        for e in (-.5, .5): A.tube([(s*3.4+e, y+.05, z) for z in (-56.4, -50, -42.4)], .045, 4, 'dark')                          # the trolleys' rails
        for z in (-54.4, -44.4): A.lathe([(1.2, 0), (1.2, .06), (1.1, .09), (0, .09)], s*3.4, y, z, 'y', 40, 'grey'); A.ring(.95, .035, s*3.4, y+.09, z, 'y', 40, 5, 'dark')
        A.stairs((s*4.9, MD(4.9, -60), -60.2), (s*4.9, y, -57.0), .7) if False else A.rungs(s*3.0, MD(3, -57)+.2, y, -57.42 if False else -56.24, 'z-', .42, .33, .12); A.locker(s*1.6, y, -56.4, 1.2, .8, .5, 0, 'grey'); fn.wire_reel(A, s*2.4, y, -42.6, pi/2)
    lines_on(A, [(4.5, -57.3), (-4.5, -57.3)], y, every=1.5); x, h, z = CATP; h -= y; A.lathe([(1.7, 0), (1.7, .08), (1.45, .18), (1.4, h-.3), (1.55, h-.2), (1.55, h), (0, h)], x, y, z, 'y', 44, 'grey'); A.bolts(26, 1.58, x, y+.08, z, r=.026)
    x = -7.4; ijn_crane(A, x, MD(-x, -56.0)-.02, -56.0, -.04, 8.4, 11.6, .3)


# ---- her rigging ---------------------------------------------------------------------------------------------------------------------------------------------------------------
def rigging(out):
    w = P('Rigging'); out.append(w)
    def aerial(A, B, sag=1.0, n=14, ins=(.05, .95)):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .013, 4, 'rail')
        for t in ins: c = pt(t); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.055, -.22), (.035, -.12), (.055, -.03), (.035, .05), (.055, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
    ya, za = kb.TP+.5, 21.6
    for s in (1, -1):
        for t, x1 in ((1.0, 7.6), (.72, 5.4)): aerial((s*lerp(3.0, 8.1, t), ya, lerp(27.0, 21.4, t)), (s*x1, MH-1.6, MZ), .7)
        for t in (.3, .42, .54, .66, .78, .9): x, z = lerp(3.0, 8.1, t), lerp(27.0, 21.4, t); w.rod((s*x, ya-.55, z), (s*(3.6+1.4*t), kb.FL+1.0, 25.2-2.2*t), .009, 3, 'rail')
        w.rod((s*.35, MH-2.0, MZ), (s*10.8, U(10.8, -3.2), -3.2), .016, 4, 'rail'); w.rod((s*.05, 45.8, MZ-.4), (s*8.2, MH-1.6, MZ), .012, 4, 'rail'); w.rod((s*.05, 40.8, MZ-.3), (s*1.7, MH-.2, MZ-1.0), .012, 4, 'rail')
        for z0, z1 in ((FAZ+1.7, 16.0), (FAZ-1.7, 4.6), (FBZ-1.5, -14.0)): w.rod((s*2.3, FTOP-1.9, z0), (s*(10.4 if z1 > 0 else 9.0), U(10, z1), z1), .012, 4, 'rail') if z1 < 0 else None
    b = MD(0, 109.0)+7.0; w.tube([(0, lerp(kb.TP+7.8, b, t)-3.6*t*(1-t), lerp(29.8, 109.5, t)) for t in (0, .25, .5, .75, 1)], .012, 4, 'rail'); w.tube([(0, lerp(46.0, 11.4, t)-4.5*t*(1-t), lerp(MZ-.4, -110.6, t)) for t in (0, .25, .5, .75, 1)], .012, 4, 'rail'); w.tube([(0, lerp(43.0, kb.TP+7.4, t)-1.6*t*(1-t), lerp(MZ-.4, 29.5, t)) for t in (0, .25, .5, .75, 1)], .012, 4, 'rail')
