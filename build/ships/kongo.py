# Kongō (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
"""Steel Currents: Naval Battles. The battleship Kongō as she put to sea in December 1941: eight 36 cm in four
twins, fourteen 15.2 cm in casemates, four twin 12.7 cm and ten twin 25 mm; two funnels, the tower bridge of her
second rebuilding (kongo_bridge.py), her mainmast on its three legs between the funnels, her after tower with its
three directors, and the raised deck her aeroplanes were handled on between her after turrets.

What battleships of her time and navy had alike (their anchors and cables, casemates, scuttles, quarterdeck gear) is
read out of fuso42.py with her own places put in, and stands on her own lines (kongo_lines.py). Her turrets, bridge,
funnels, masts, towers, boats and aircraft deck are hers, off photographs of her of 1936 to 1944 and off pictures of
detailed models of the class. Metres: x to port, z ahead of her middle, y over her waterline. The girder of her
catapult and her searchlights are the game's own (seaplaneFits.js, shared/lampSeats.js)."""
import os, re, types
import kongo_bridge as kb, mutsu_bridge as mb
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fuso42.py'); _s = open(_p).read()
def _r(a, b, n=1):
    global _s; assert _s.count(a) == n, (_s.count(a), a); _s = _s.replace(a, b)
def _shift(name, f):
    """The places along her in one of its makers, moved by f(z)."""
    global _s; i = _s.index(f'\ndef {name}('); j = _s.index('\n\n\n', i+5); _s = _s[:i]+re.sub(r'(?<![\w.])-?\d+\.\d+|(?<![\w.])-?\d\d+(?![\w.])', lambda m: (lambda v: m[0] if f(v) == v else f'{f(v):.2f}')(float(m[0])), _s[i:j])+_s[j:]
_r('from fuso_lines import', 'from kongo_lines import'); _r('TT = [(56.2, 7.6), (43.5, 11.1), (6.6, 7.7), (-24.8, 9.3), (-53.5, 7.6), (-66.4, 4.5)]', 'TT = [(61.3, 7.75), (48.3, 10.75), (-24.2, 8.95), (-65.7, 5.2)]')
_s = re.sub(r'\nC1 = \[.*', '\nC1 = [(9.75, 46.8), (10.65, 34.5), (11.25, 19.1), (11.4, 5.5), (11.4, -8.0), (11.0, -19.8), (9.9, -28.8)]; CY = 4.03', _s, count=1); _s = re.sub(r'\nXW = \[.*', '\nXW = [10.95, 11.85, 12.45, 12.6, 12.6, 12.2, 11.1]', _s, count=1)
_r("(('t36', 't36a', 't36a', 't36a', 't36a', 't36')[i]", "(('t36k', 't36kr', 't36kr', 't36k')[i]"); _r('0 if i < 3 else pi)', '0 if i < 2 else pi)'); _r('sg*(.52 if i < 5 else 2.65)', 'sg*(.74 if i < 3 else 2.4)'); _r('HAG = [(7.9, HA, 26.5), (4.25, PA, -46.4)]', 'HAG = [(9.75, 8.35, 28.1), (6.6, 8.6, 2.0)]')
_s = re.sub(r'\nA3 = \[.*', '\nA3 = []', _s, count=1); _s = re.sub(r'\nA2G = \[.*', '\nA2G = []', _s, count=1); _s = re.sub(r'\nAG1 = \[.*\n.*', '\nAG1 = []', _s, count=1); _s = re.sub(r"\nSEATS \+= \[\('aa25d'.*", '', _s, count=1); _r('for n in (2, 3, 4, 5):  ', 'for n in ():  '); _r('z > ZB or z < -51', 'z > ZB or z < -41.6')
_r("W1 = [(4.2, -52.6), (6.6, -52.3), (12.2, -46.8), (12.6, -43.6)]", "W1 = [(4.0, -41.6), (6.5, -41.4), (9.1, -41.0), (9.25, -33.4)]"); _r('W1 += bay(*C1[i], XW[i], 1 if i < 5 else -1)', 'W1 += bight(i)'); _r("W1 = [(4.0, -41.6)", '''def bight(i):
    """Her side runs flush from her belt up to her forecastle deck; at each gun it is cut in, short abaft it and long ahead, for the barrel to look along her."""
    x, z = C1[i]; d = 1 if i < 3 else -1; E = lambda v: L.half(v, L.main_y(v))-.03; a, b = z-d*(3.3 if i < 6 else 2.6), z+d*4.2; r = [(E(a), a), (x+1.2, z-d*1.15), (x-1.2, z+d*1.15), (x-1.2, z+d*1.6)]+([(E(b), b)] if i < 6 else [])
    return r if d > 0 else r[::-1]


W1 = [(4.0, -41.6)'''); _r("[(x, z, 1 if i < 5 else -1)", "[(x, z, 1 if i < 3 else -1)"); _r('W1 += [(12.5, 51.6), (11.4, 57.0), (10.6, 62.4)]', 'W1 += [(L.half(z, L.main_y(z))-.03, z) for z in (57.0, 62.0, 68.0, 73.0)]')
_r('D1C = [(10.02, ZB)]', 'D1C = [(8.62, ZB)]'); _r('[(4.1, -52.65)]', '[(3.9, -41.65)]'); _r('X0, X1 = L.half(ZB, L.main_y(ZB)), 10.02', 'X0, X1 = L.half(ZB, L.main_y(ZB)), 8.62'); _r("zz = [ZB, 70.4, 68.2, 65.4, ze-.05]", "zz = [ZB, 80.2, 78.0, 75.6, ze-.05]"); _r('(9.9, ZB-.1)', '(8.5, ZB-.1)')
_s = '\n'.join(l for l in _s.split('\n') if not l.startswith('    for a, b in ((W1[2], W1[3]), ((14.7')); _s = re.sub(r"\n    for a, b in \(\(\(14\.7, 7\.8\).*", "\n    for a, b in ((W1[-3], W1[-2]), (W1[-5], W1[-4])): wall_gear(A, a, b, 4.05, 6.6, [(.72, .1)], rng)", _s, count=1); _r('v = 5.0; flats', 'v = 5.55; flats'); _r("for z in (-9.6 if False else -8.4, 10.6, 24.4): A.rungs(sg*14.7, 3.1, 6.4, z", "for z in (12.4, 26.6): A.rungs(sg*(L.half(z, L.main_y(z))-.03), 4.1, 6.9, z")
_r("if g or l < 1.0" if False else "if i == 0 or g or l < 1.0: continue", "if i == 0 or g or l < 1.0: continue")
_r('for z in (-42, -29.6, -17.6, 6.2, 19.6, 33.4, 49.4, 58.6)', 'for z in (-46, 55.4, 62.6)'); _r('for z in (-45, -38, -22, -8, 9, 23, 38, 47, 55, 65)', 'for z in (-45, 58, 65)')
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
K36 = {**H36, 'H': 2.72, 'foot': [(2.25, 4.75), (4.1, 2.35), (4.45, .4), (4.45, -2.5), (3.75, -4.75), (2.75, -5.15)], 'head': [(2.05, 3.2), (3.95, 1.5), (4.72, 0.0), (4.72, -2.7), (4.0, -5.0), (2.9, -5.45)], 'rail': [(3.8, 1.1), (4.5, -.3), (4.5, -2.6), (3.85, -4.7)], 'rf': (-5.2, .3, 5.15), 'cap2': -4.0, 'straps': ((0, (.3, .7)), (1, (.5,)), (2, (.25, .5, .75)), (3, (.5,))), 'butts': ((.6, 4.0), (-2.3, 4.2)), 'vents': ((-.4, 3.6, .28), (-2.8, 3.4, .25), (.9, .95, .2))}
def turret36k(b, g): return gunhouse(b, g, K36)
def turret36kr(b, g): return gunhouse(b, g, K36, True)
import ijn_fine as jf
KINDS = {**jn.KINDS, **jf.KINDS, 't36k': (turret36k, 2), 't36kr': (turret36kr, 2)}

FAZ, FBZ, FTOP = 7.95, -7.4, 21.5                                                        # her funnels
GP = 15.4                                                                              # the platforms round them
AT_ = -12.6                                                                              # her after tower
A2 = [(4.85, kb.HD, 34.25, 1.1), (3.0, GP, 16.6, .9), (kb.Q25[0], kb.HP, kb.Q25[1], 1.3), (kb.G25[0], kb.G3, kb.G25[1], .5), (8.3, 9.5, 19.4, 1.5), (3.7, GP, -3.0, 1.5)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, v, z, a) in enumerate(A2): SEATS.append(('aa25d', f'Twin25_{s}{i+1}', sg*x, v+.04, z, sg*a))
SHEET = {'main': ['t36k', 't36kr'], 'sec': ['c15'], 'aa': [
    ('h127t', '12.7 cm Type 89', 127, 4.0, 6200, 'ha', (-.14, 1.57), ['Four 12.7 cm/40 Type 89 twins in their shields, two a side: abreast her tower bridge, and on', 'the platforms between her funnels.'], 'dp'),
    ('aa25d', '25 mm Type 96 twin', 25, .16, 3000, 'aa25d', (-.175, 1.396), ['Twelve twin 25 mm Type 96: at the foot of her tower bridge and half way up it, before and', 'between her funnels, and on stands abreast the fore one.'])]}
FIT = dict(seed=36, dense=1.3, bridges=('Lower_Bridge', 'Compass_Bridge', 'Bridge_Roof', 'Director_Deck', 'Fighting_Block', 'Operations_Bridge'))
VIEWS = {'bow': ((-72, 28, 172), (0, 9, 36), 32), 'quarter': ((76, 32, -172), (0, 7, -32), 32), 'port': ((290, 18, 0), (0, 12, 0), 45), 'stbd': ((-290, 18, 0), (0, 12, 0), 45), 'top': ((0, 306, 0), (0, 0, .01), 43), 'tower': ((-38, 27, 80), (0, 21, 32), 42), 'toweraft': ((34, 32, -4), (0, 21, 26), 46), 'foot': ((-20, 15, 56), (-3, 11, 33), 46),
         'funnels': ((44, 26, 8), (0, 13, 2), 50), 'funnelf': ((-26, 27, 32), (0, 14, 8), 46), 'mid': ((90, 15, 2), (0, 13, 2), 26), 'waist': ((-30, 22, -14), (-3, 10, 2), 48), 'after': ((-30, 24, -40), (0, 12, -13), 42), 'aftp': ((26, 26, -34), (0, 12, -12), 46), 'turrets': ((24, 22, 98), (0, 9, 56), 42), 'gun': ((14, 14, 72), (0, 10, 54), 40), 'gunaft': ((-14, 19, 34), (0, 11.5, 50), 40) if False else ((13, 17, -34), (0, 10, -24), 40),
         'side': ((52, 12, 56), (12, 5, 28), 40), 'air': ((30, 24, -72), (0, 7, -48), 44), 'quarterdeck': ((32, 26, -124), (0, 5, -80), 44), 'stern': ((-28, 13, -138), (0, 2, -100), 38), 'under': ((-44, -16, -132), (0, -5, -86), 34), 'ahead': ((0, 16, 190), (0, 18, 30), 20), 'fcsl': ((26, 22, 118), (0, 7, 76), 42), 'cas': ((32, 10, 50), (11, 5, 32), 36)}
LAMPS = []


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=34); H.crease = 40; out.append(H); dk(top, lambda z: 'wood'); dk(low, lambda z: 'wood' if z < -41 else 'grey')
    dk([(x, FC(z)+.0, z) for x, z in D1C], lambda z: 'wood'); LAMPS.clear()
    for f in (underwater, on_side, casemates, forecastle, waist, kb.tower, gun_stands, fore_funnel, after_funnel, mainmast, after_tower, boats, aircraft_deck, quarterdeck, rigging): f(out)
    for s in (1, -1): x, z = kb.SL[0]; LAMPS.append(('sl_jpn110', s*x, kb.RF+.18, z, s))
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
    A = P('Gun_Platforms'); A.crease = 34; out.append(A); R = 2.8
    x, v, z = HAG[0]; b = FC(28)
    for s in (1, -1):
        A.lathe([(1.95, b-v-.06), (1.95, b-v+.2), (2.05, -.75), (R-.03, -.3), (R, -.24), (R, 0), (0, 0)], s*x, v, z, 'y', 48, 'grey'); A.lathe([(R-.05, .005), (0, .005)], s*x, v, z, 'y', 44, 'deck'); A.lathe([(1.75, 0), (1.75, .04), (1.6, .05)], s*x, v, z, 'y', 40, 'grey')
        screen(A, ring_of(s*x, z, R, *((-.95, pi+.95) if s > 0 else (pi-.95, 2*pi+.95)), 32), v-.05, v+1.0, .8, plates=True); [(pu(A, T(s*x, v, z) @ RY(s*lerp(-.4, 3.5, k/8))), web(A, [(2.05, -.8), (R-.1, -.26), (2.05, -.24)], .04), A.pop()) for k in range(9)]
        for a in (.5, 1.1, 1.7, 2.3): A.locker(s*x+s*(R-.4)*math.sin(a), v, z-(R-.4)*math.cos(a), .8, .8, .42, s*(pi-a), 'grey')
        A.stairs((s*(x-1.2), b, z+R+1.6), (s*(x-1.2), v, z+R-.1), .6)
        # the after stand: a round-fronted platform on straight legs, a shut house behind it, its roof stepped back and aft
        X, V, Z = HAG[1]; o = [(4.4, -5.6), (6.9, -2.6), (8.3, -.6), (9.0, 1.1), (9.15, 2.8), (8.85, 4.0), (8.1, 4.9), (7.0, 5.25), (5.7, 5.0), (4.4, 3.9)]; q = S_(rnd(o, 1), s); w = S_(rnd(o, 1), s); b2 = FC(2)
        A.prism(q, V-.32, V-.29, 'grey', top=False); A.prism(q, V-.03, V, 'deck', bottom=False); tread(A, q, V, .62); screen(A, w, V-.32, V+.85, .95, plates=True); A.lathe([(2.0, V-.95), (2.1, V-.32)], s*X, 0, Z, 'y', 44, 'grey'); A.lathe([(2.0, 0), (0, 0)][::-1], s*X, V-.95, Z, 'y', 40, 'grey'); A.lathe([(1.75, 0), (1.75, .04), (1.6, .05)], s*X, V, Z, 'y', 40, 'grey')
        h = [(0, .35), (3.5, 1.85), (3.65, -.35), (4.4, -1.05), (6.8, -1.95), (8.0, -2.35), (7.9, -2.9), (5.3, -6.1), (0, -6.1)]; H_ = V+2.25; hq = S_(h, s); A.prism(hq, V-.05, H_-.06, 'grey', top=False); A.prism([(a*1.003, b) for a, b in hq], H_-.06, H_, 'grey'); A.tube([(a, H_-.02, b) for a, b in hq[1:-1]], .05, 6, 'grey')
        hq2 = S_([(0, .3), (3.3, 1.6), (3.4, -.6), (3.9, -1.4), (4.1, -4.4), (3.9, -6.0), (0, -6.0)], s); A.prism(hq2, b2-.1, V, 'grey', top=False, bottom=False)
        for a, c in ((8.6, 4.0), (8.75, 2.0), (8.5, .7), (8.0, -.4), (7.2, -1.7), (6.6, 4.8)): A.beam((s*a, b2, c), (s*a, V-.3, c), .2, .2, 'grey'); A.box(.42, .04, .42, s*a, b2+.03, c, .01, 'grey')
        A.push(T(s*3.52, V, .8) @ RY(s*pi/2)); A.door(0, .06, .05, 'z+', .62, 1.5); A.pop(); mushroom(A, s*2.2, H_, -.9, .3, .6); A.locker(s*7.2, V, -1.2, .9, .8, .42, s*2.4, 'grey'); A.lathe([(.2, 0), (.2, .05), (0, .05)], s*2.6, H_, .6, 'y', 18, 'dark')
        # the light guns' stands abreast the fore funnel: a boxed foot, a flat table over it on arched brackets
        x4, v4, z4 = A2[4][:3]; o = [(5.8, 23.9), (7.7, 24.1), (9.9, 20.9), (9.9, 17.5), (8.2, 16.9), (5.8, 16.9)]; q = S_(o, s); b4 = FC(19.5); m = S_([(5.9, 23.2), (7.5, 23.4), (9.0, 20.7), (9.0, 17.7), (5.9, 17.7)], s); A.prism(m, b4-.05, v4-.35, 'grey', top=False, bottom=False)
        A.prism(q, v4-.38, v4-.35, 'grey', top=False); A.prism(q, v4-.03, v4, 'deck', bottom=False); tread(A, q, v4, .7); screen(A, q, v4-.38, v4+.82, 1.0, closed=True, plates=True)
        for a, c in ((8.0, 23.4), (9.75, 20.7), (9.8, 19.1), (9.75, 17.7)): A.beam((s*a, b4, c), (s*a, v4-.36, c), .16, .16, 'grey'); A.box(.4, .04, .4, s*a, b4+.03, c, .01, 'grey')
        A.push(T(s*9.0, 0, 19.2) @ RY(s*pi/2)); [A.port(e, b4+1.3, .02, 'z+', .17) for e in (-.9, .9)]; A.pop(); A.lathe([(.85, 0), (.85, .05), (.76, .06), (0, .06)], s*x4, v4-.02, z4, 'y', 30, 'grey'); sight95(A, s*7.4, v4, 22.4, s*1.2); A.box(.9, 1.0, .5, s*6.6, v4+.5, 17.6, .03, 'grey'); A.box(.96, .05, .56, s*6.6, v4+1.02, 17.6, .015, 'grey'); A.locker(s*6.3, v4, 20.4, .9, .7, .42, s*pi/2, 'grey')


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


def low_house(A, o, y1):
    """A house a man could not stand in, for the trunks under a tower or an uptake: a long wire grille in its side, a scuttle and a carley float by it."""
    f = mirror(o); b = lambda x, z: U(x, z)-.05; A.prism(f, b, y1-.05, 'grey', top=False, bottom=False); deck_plate(A, mirror([(x+.05, z) for x, z in o]), y1, .07); A.tube([(x*1.004, U(x, z)+.1, z) for x, z in f], .04, 5, 'grey', closed=True); i = max(range(len(o)-1), key=lambda i: abs(o[i+1][1]-o[i][1])); a, c = o[i], o[i+1]
    for s in (1, -1):
        L_ = Line(S_([a, c], s)); g = lambda t: t if s > 0 else L_.L-t; v = U(a[0], a[1])+.78; w = L_.L*.52; A.push(L_.frame(g(L_.L*.6), v, .0)); A.cube(w, .74, .02, 0, 0, .012, 'dark'); [A.beam((-w/2-.03, q, .035), (w/2+.03, q, .035), .06, .05, 'grey') for q in (-.4, .4)]; [A.beam((q, -.4, .035), (q, .4, .035), .06, .05, 'grey') for q in (-w/2, w/2)]; [A.beam((lerp(-w/2, w/2, k/14), -.38, .03), (lerp(-w/2, w/2, k/14), .38, .03), .025, .02, 'grey') for k in range(1, 14)]; [A.beam((-w/2, q, .032), (w/2, q, .032), .025, .02, 'grey') for q in (-.2, 0, .2)]; A.pop()
        A.push(L_.frame(g(L_.L*.2), v+.12, .01)); A.port(0, 0, 0, 'z+', .16); A.pop(); A.push(L_.frame(g(L_.L*.09), v, .06)); A.tube([(.2*math.sin(t), .42*math.cos(t), 0) for t in [2*pi*k/18 for k in range(18)]], .07, 8, 'white', closed=True); A.pop()


def mouth(A, base, z0, hw, hl):
    """A funnel's head as she wore it: the shell black from the smoke line up, a flat collar round its lip, a second oval standing within the first, flat bars across them, light hoops for the canvas."""
    r = lambda k, y: [(x*k, y, z0+q*k) for x, q in base]; y = FTOP; A.loft([r(1.0, 19.8), r(1.0, y-.28), r(1.055, y-.22), r(1.055, y), r(.95, y), r(.94, y-3.4)], 'black', caps=False); A.prism([(p[0], p[2]) for p in r(.94, y)], y-3.4, y-3.35, 'black')
    [A.tube(r(k, v), t, 6, 'black', closed=True) for k, v, t in ((1.06, y-.02, .045), (1.06, y-.22, .035), (1.005, 19.8, .02))]
    i = lambda v: [(x*.66, v, z0+q*.66) for x, q in base]; A.loft([i(y-1.1), i(y+.02)], 'black', caps=False); A.loft([[(a*.97, b, z0+(c-z0)*.97) for a, b, c in i(v)] for v in (y+.02, y-1.1)], 'black', caps=False); A.tube([(a*.985, b, z0+(c-z0)*.985) for a, b, c in i(y+.03)], .05, 6, 'black', closed=True)
    for a, c in (((-hw, .9), (hw, .9)), ((-hw, -.9), (hw, -.9)), ((0, -hl), (0, hl))): A.beam((a[0]*.95, y-.1, z0+a[1]*.95), (c[0]*.95, y-.1, z0+c[1]*.95), .06, .16, 'black')
    for k in range(9): e = lerp(-hl*.86, hl*.86, k/8); w = hw*max(0, 1-(abs(e)/hl)**2.4)**(1/2.4); A.tube([(w*math.sin(t), y+.42*math.cos(t)**.7 if math.cos(t) > 0 else y, z0+e) for t in [lerp(-pi/2, pi/2, j/8) for j in range(9)]], .02, 5, 'black') if k % 2 == 0 else None


def ledge(A, base, z0, y, arc=(0, 2*pi), n=40):
    """The sloped shelf round a funnel that turns the rain and the soot off what is under it."""
    p = lambda a, k, v: (lambda q: (q[0]*k, v, z0+q[1]*k))(base[int(round((a % (2*pi))/(2*pi)*len(base))) % len(base)]); an = [lerp(*arc, i/n) for i in range(n+1)]
    grid(A, [[p(a, 1.0, y+.42) for a in an], [p(a, 1.13, y+.02) for a in an], [p(a, 1.13, y-.08) for a in an], [p(a, 1.0, y-.1) for a in an]], 'white', flip=True)


def flanged(A, base, z0, hw, hl, a, r, y0, y1, bend_=0):
    """A steam pipe up a funnel's side, its flanges, its bent or open head: black over the smoke line."""
    x, q = pick(base, hw, hl, a); n = Vector((x/hw, 0, q/hl)).normalized(); X, Z = x+n.x*(r+.1), z0+q+n.z*(r+.1)
    for lo, hi, m in ((y0, min(y1, 19.8), 'grey'), (19.8, y1, 'black')):
        if hi > lo: A.tube([(X, lo, Z), (X, hi, Z)], r, 12, m)
    [A.lathe([(r*1.75, -.05), (r*1.75, .05), (r, .08)], X, v, Z, 'y', 14, 'grey' if v < 19.8 else 'black') for v in run_(y0+.3, y1-.1, 2.6)]; A.beam((X-n.x*r, y1-.8, Z-n.z*r), (X-n.x*(r+.12), y1-.8, Z-n.z*(r+.12)), .06, .06, 'grey')
    if bend_: A.tube([(X, y1, Z), (X, y1+.12, Z+bend_*.05), (X, y1+.2, Z+bend_*.5)], r, 12, 'black'); A.lathe([(r*1.6, 0), (r*1.6, .5), (r*1.3, .55), (0, .55)], X, y1-.05, Z+bend_*.62, 'y', 12, 'black')


def round_base(hw, hl, N=64): return [(hw*math.copysign(abs(math.sin(a))**.92, math.sin(a)), hl*math.copysign(abs(math.cos(a))**.92, math.cos(a))) for a in [2*pi*i/N for i in range(N)]]


def fore_funnel(out):
    """Her fore funnel: a plain oval, black over the smoke line, wrapped to the platforms' height and over by one great apron of plate whose top slopes down from its fore side aft; round it the wide platform on lattice legs with the light guns', sights' and lamps' tubs along its edge."""
    A = P('Fore_Funnel'); A.crease = 38; out.append(A); N = 64; hw, hl = 2.12, 2.98; base = round_base(hw, hl, N); r = lambda k, y: [(x*k, y, FAZ+q*k) for x, q in base]; KA, KF = 9.7, 11.0
    plinth(A, [(2.9, 2.3), (3.7, 2.9), (3.7, 12.0), (3.2, 12.4)], KA, ()); f = mirror([(3.6, 11.6), (4.0, 12.0), (4.0, 16.0), (3.0, 17.3)]); A.prism(f, FC(15)-.05, KF, 'grey', bottom=False); A.tube([(x, KF-.02, z) for x, z in f], .05, 5, 'grey', closed=True); A.tube([(x*1.003, FC(15)+.1, z) for x, z in f], .045, 5, 'grey', closed=True)
    for s in (1, -1): A.push(T(s*4.0, 0, 14.0) @ RY(s*pi/2)); A.door(-1.1, FC(15)+.1, .02, 'z+', .68, 1.6); [A.port(e, FC(15)+2.2, .02, 'z+', .18) for e in (.2, 1.3)]; A.pop(); mushroom(A, s*2.2, KF, 15.4, .32, .7)
    A.loft([r(1.0, KA-.1), r(1.0, 19.8)], 'grey', caps=False); mouth(A, base, FAZ, hw, hl); A.tube(r(1.02, KA+.06), .06, 5, 'grey', closed=True); [A.tube(r(1.004, y), .022, 5, 'grey', closed=True) for y in run_(KA+1.6, 19.6, 1.5)]
    for j in range(0, N, 8): A.tube([(base[j][0]*1.004, y, FAZ+base[j][1]*1.004) for y in (KA, 19.7)], .016, 4, 'grey'); A.tube([(base[j][0]*1.005, y, FAZ+base[j][1]*1.005) for y in (19.85, FTOP-.3)], .016, 4, 'black')
    # the apron
    k = 1.17; tp = lambda q: lerp(16.45, 20.35, ((q/hl+1)/2)**.92); c = base+[base[0]]; o_ = [(x*k, FAZ+q*k, tp(q)) for x, q in c]; grid(A, [[(x, KA+.6, z) for x, z, t in o_], [(x, GP, z) for x, z, t in o_], [(x, t, z) for x, z, t in o_]], 'grey', flip=True); grid(A, [[(x*.985, GP-.2, FAZ+(z-FAZ)*.985) for x, z, t in o_], [(x*.985, t, FAZ+(z-FAZ)*.985) for x, z, t in o_]], 'grey'); A.tube([(x, t, z) for x, z, t in o_[:-1]], .045, 6, 'grey', closed=True)
    for j in range(4, N, 8): x, z, t = o_[j]; A.tube([(x*1.003, KA+.7, FAZ+(z-FAZ)*1.003), (x*1.003, t, FAZ+(z-FAZ)*1.003)], .016, 4, 'grey'); A.rod((x, t-.1, z), (base[j][0], t-.1, FAZ+base[j][1]), .03, 6, 'grey')
    [A.tube([(x*1.003, y, FAZ+(z-FAZ)*1.003) for x, z, t in o_[:-1]], .02, 4, 'grey', closed=True) for y in (KA+.62, 12.4, GP-.6)]; ledge(A, base, FAZ, 17.6, (.95, 2*pi-.95), 40)
    for a, rr, y0, y1, b in ((.16, .13, 16, 21.2, 0), (-.3, .1, 16, 20.9, 0), (2.62, .13, GP, 20.4, 0), (-2.62, .13, GP, 21.3, -1), (pi, .16, GP, 21.7, -1), (2.0, .1, GP, 18.6, 0)): flanged(A, base, FAZ, hw, hl, a, rr, y0, y1, b)
    for s in (1, -1): p = [pick(base, hw, hl, s*q) for q in (1.7, 2.3)]; A.tube([(p[0][0]*1.09, GP+.1, FAZ+p[0][1]*1.09), (p[0][0]*1.09, 18.2, FAZ+p[0][1]*1.09), (p[0][0]*1.09, 18.5, FAZ+p[0][1]*1.09-.25), (p[1][0]*1.1, 19.8, FAZ+p[1][1]*1.1)], .09, 9, 'grey')
    with A.at(T(0, 0, FAZ-hl-.02) @ RY(pi)): fn.cage(A, T(.55, 0, 0), GP+.1, FTOP-.2, .42, .16, False)
    # the platform: its deck, one plate round its edge swept in and out past every tub
    ar = lambda x, z, R, a0, a1, n=9: [(x+R*math.sin(a), z+R*math.cos(a)) for a in [lerp(a0, a1, i/n) for i in range(n+1)]]
    E_ = [(0, 18.05), (3.0, 18.02)]+ar(3.6, 16.75, 1.27, .15, 2.0, 8)+[(4.15, 15.0), (4.05, 14.2), (4.05, 11.9)]+ar(4.75, 10.5, 1.05, -.45, 3.05, 11)+[(4.75, 9.2), (4.85, 7.2)]+ar(4.9, 5.4, 1.25, .35, 3.0, 11)+[(4.2, 3.75), (2.4, 3.6)]
    P_ = E_[::-1]; f = P_[:-1]+[(0, 18.05)]+[(-x, z) for x, z in P_[:-1]][::-1]; A.prism(f, GP-.14, GP-.11, 'grey', top=False); A.prism(f, GP-.03, GP, 'deck', bottom=False); tread(A, f, GP, .75); e_ = [(-x, z) for x, z in E_[:0:-1]]+E_; screen(A, e_[::-1], GP-.14, GP+.72, .95, plates=True)
    lines_on(A, [(-2.3, 3.7), (2.3, 3.7)], GP, every=.9)
    # the fore lamps' raised double tub on it
    d = [(1.5, 10.9), (2.7, 11.35), (3.65, 12.3), (3.78, 13.2), (3.4, 14.15), (2.6, 14.6), (1.8, 14.5), (1.0, 14.05), (0, 13.95)]; m = mirror(rnd(d, 1)); A.prism(m, GP-.02, GP+.92, 'grey', bottom=False); A.prism(m, GP+.92, GP+.93, 'deck', bottom=False); screen(A, whole(rnd(d, 1)), GP, GP+1.72, .9, plates=True)
    for s in (1, -1):
        for x, z, v in ((2.45, 13.0, GP+.93), (4.9, 5.4, GP)): A.lathe([(.55, 0), (.55, .06), (.42, .1), (.42, .3), (.5, .34), (.5, .4), (0, .4)], s*x, v, z, 'y', 32, 'grey'); LAMPS.append(('sl_jpn110', s*x, v+.4, z, s))
        sight95(A, s*4.75, GP, 10.5, s*1.5); A.lathe([(.85, 0), (.85, .05), (.76, .06), (0, .06)], s*A2[1][0], GP-.02, A2[1][2], 'y', 30, 'grey'); A.box(1.3, .75, .4, s*1.6, GP+.4, 17.7, .03, 'grey'); A.box(.8, .5, .35, s*4.1, GP+.25, 15.3, .03, 'grey')
        for z_, x_ in ((14.9, 2.2), (15.2, 2.2)): A.tube([(s*x_, GP, z_), (s*x_, GP+2.3, z_)]+[(s*x_, GP+2.3+.75*math.sin(t), z_-1.5*(1-math.cos(t))*.9) for t in [pi*.5*i/7 for i in range(1, 8)]], .045, 7, 'grey') if z_ > 15 else None
        # its legs, latticed, the sloped plate up to it from the house
        b = lambda z: FC(z) if z < 2.2 or z > 17.3 else FC(z); A.tube([(s*3.4, KF, 16.0), (s*3.4, GP-.12, 16.4)], .16, 14, 'grey'); lattice(A, (s*4.35, FC(16.5), 16.6), (s*4.3, GP-.12, 16.7), 1.0, 1.0, 6, .05, .028, 4, False); lattice(A, (s*4.75, FC(10), 10.5), (s*4.75, GP-.12, 10.5), 1.0, .95, 6, .055, .028, 4, False)
        [lattice(A, (s*4.75, FC(5), z_), (s*4.75, GP-.12, z_), .95, .95, 6, .055, .028, 4, False) for z_ in (6.2, 4.5)]; A.box(1.3, .08, 1.3, s*4.75, FC(10)+.03, 10.5, .02, 'grey')
        A.add([(s*3.9, KF, 13.6), (s*3.9, KF, 16.6), (s*3.5, GP-.12, 15.2), (s*3.5, GP-.12, 11.6)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey'); A.tube([(s*3.9, KF, 13.6), (s*3.5, GP-.12, 11.6)], .05, 6, 'grey')
        for (xa, za), (xb, zb) in (((3.5, 11.6), (4.75, 10.5)), ((4.75, 10.5), (4.75, 6.2))): a_, b_ = (s*xa, GP-.3, za), (s*xb, KA+.6, zb); A.rod(a_, b_, .035, 6, 'grey'); A.rod((a_[0], KA+.6, za), (b_[0], GP-.3, zb), .035, 6, 'grey')
        # the low searchlights' tubs ahead of it, each on four legs beside the bridge
        x, z, v = 4.35, 20.6, 10.95; R = 1.22; A.lathe([(R, v-.32), (0, v-.32)], s*x, 0, z, 'y', 32, 'grey'); A.lathe([(0, v), (R, v)][::-1], s*x, 0, z, 'y', 32, 'deck'); screen(A, ring_of(s*x, z, R, 0, 2*pi, 32)[:-1], v-.34, v+.72, .85, closed=True, plates=True); [A.tube([(s*x+.8*a, FC(20), z+.8*c), (s*x+.8*a, v-.33, z+.8*c)], .07, 9, 'grey') for a in (-1, 1) for c in (-1, 1)]; A.lathe([(.5, 0), (.5, .06), (.4, .1), (.4, .34), (0, .34)], s*x, v, z, 'y', 30, 'grey'); LAMPS.append(('sl_jpn110', s*x, v+.34, z, s))


def after_funnel(out):
    A = P('After_Funnel'); A.crease = 38; out.append(A); N = 64; hw, hl = 2.08, 3.1; base = round_base(hw, hl, N); r = lambda k, y: [(x*k, y, FBZ+q*k) for x, q in base]; KB_ = 8.6
    low_house(A, [(2.9, -11.0), (3.4, -10.6), (3.4, -3.9), (2.8, -3.5)], KB_); A.loft([r(1.12, KB_-.02), r(1.12, KB_+.3), r(1.0, KB_+.6), r(1.0, 19.8)], 'grey', caps=False); mouth(A, base, FBZ, hw, hl); A.tube(r(1.12, KB_+.28), .035, 5, 'grey', closed=True)
    [A.tube(r(1.004, y), .022, 5, 'grey', closed=True) for y in run_(KB_+1.9, 19.6, 1.5)]
    for j in range(0, N, 8): A.tube([(base[j][0]*1.004, y, FBZ+base[j][1]*1.004) for y in (KB_+.6, 19.7)], .016, 4, 'grey'); A.tube([(base[j][0]*1.005, y, FBZ+base[j][1]*1.005) for y in (19.85, FTOP-.3)], .016, 4, 'black')
    ledge(A, base, FBZ, 17.6)
    for a, rr, y0, y1, b in ((.9, .12, KB_+.4, 19.4, 0), (-.9, .12, KB_+.4, 19.4, 0), (1.55, .1, KB_+.4, 17.5, 0), (-1.55, .1, KB_+.4, 17.5, 0), (2.15, .15, KB_+.4, 21.6, -1), (-2.15, .15, KB_+.4, 21.6, -1), (.35, .13, GP, 20.3, 0), (-.35, .13, GP, 20.3, 0)): flanged(A, base, FBZ, hw, hl, a, rr, y0, y1, b)
    A.lathe([(.14, 0), (.14, .5), (.22, .8), (.18, 1.5), (0, 1.6)], .5, 19.4, FBZ+hl+.35, 'y', 14, 'grey'); A.tube([(.5, GP, FBZ+hl+.35), (.5, 19.4, FBZ+hl+.35)], .07, 9, 'grey')
    with A.at(T(0, 0, FBZ-hl-.02) @ RY(pi)): fn.cage(A, T(0, 0, 0), KB_+.6, FTOP-.2, .42, .16, True)
    for s in (1, -1): A.prism(S_([(3.2, -10.2), (4.9, -9.6), (5.3, -8.9), (5.2, -8.0), (4.5, -7.6), (3.2, -7.9)], s), FC(-9)-.05, FC(-9)+1.75, 'grey'); A.tube([(s*3.6, FC(-9)+1.9, -8.6), (s*3.6, FC(-9)+2.2, -8.6), (s*4.3, FC(-9)+2.2, -8.9), (s*4.3, FC(-9)+1.9, -8.9)], .08, 9, 'grey')


# ---- her mainmast -------------------------------------------------------------------------------------------------------------------------------------------------
MZ, MH = -2.3, 28.7
def two_tone(A, a, b, r, seg=20, y=19.8, r2=None):
    """A round spar painted grey to the smoke line, black over it."""
    a, b = Vector(a), Vector(b); r2 = r2 or r
    if a.y > b.y: a, b, r, r2 = b, a, r2, r
    t = max(0, min(1, (y-a.y)/((b.y-a.y) or 1))); m = a.lerp(b, t); rm = lerp(r, r2, t); [us.pole(A, tuple(p), tuple(q), table([(p.y, u), (q.y, v)]), seg) if False else A.tube([tuple(p), tuple(q)], (u+v)/2, seg, c) for p, q, u, v, c in ((a, m, r, rm, 'grey'), (m, b, rm, r2, 'black')) if (q-p).length > .05]


def mainmast(out):
    """A tripod: the thick mast before the after funnel, two legs run aft and out past either side of it, black over the smoke line; the winged platform of the light guns; the round top the three meet under; the topmast, its swept yards and gaff; the great boats' derrick at its fore side with its blocks."""
    A = P('Mainmast'); A.crease = 38; out.append(A); b = 10.8; hd = Vector((0, MH-.4, MZ-.35)); two_tone(A, (0, FC(MZ), MZ), (0, MH, MZ), .42, 24)
    A.lathe([(.85, b), (.85, b+.08), (.55, b+.25), (.45, b+.6)], 0, 0, MZ, 'y', 28, 'grey'); [A.ring(.43, .03, 0, y, MZ, 'y', 24, 5, 'grey' if y < 19.8 else 'black') for y in run_(b+1.6, MH-.8, 2.2)]; A.rungs(0, b+.6, 19.6, MZ-.4, 'z-', .4, .33, .13)
    for s in (1, -1):
        f = Vector((s*7.0, FC(-6), -5.9)); h = hd+Vector((s*.35, 0, 0)); two_tone(A, f, h, .32, 20); A.box(1.5, .1, .9, f.x, f.y+.04, f.z, .02, 'grey'); [A.box(.16, .8, .8, f.x+q*.4, f.y+.4, f.z, .03, 'grey') for q in (-1, 1)]; d = (h-f).normalized(); n = d.cross(Vector((1, 0, 0))).normalized(); n = n if n.z < 0 else -n
        for t in run_(.06, .94, .0155*1.05): p = f.lerp(h, t); c = 'grey' if p.y < 19.8 else 'black'; A.tube([tuple(p+n*.3+Vector((-.16, 0, 0))), tuple(p+n*.46+Vector((-.16, 0, 0))), tuple(p+n*.46+Vector((.16, 0, 0))), tuple(p+n*.3+Vector((.16, 0, 0)))], .012, 4, c)
    # the platform: out from the mast in two round wings, its after edge back to the funnel
    o = [(2.1, -5.5), (4.7, -5.2), (5.25, -4.2), (5.3, -2.9), (4.9, -1.75), (3.9, -1.2), (2.4, -1.5), (.9, -2.35), (0, -2.6)]; o = [(x, z+(.75 if x < 1 else .3 if x < 2.5 else 0)) for x, z in o]; q = rnd(o, 1); f = mirror(q); A.prism(f, GP-.12, GP-.09, 'grey', top=False); A.prism(f, GP-.03, GP, 'deck', bottom=False); tread(A, f, GP, .7); screen(A, whole(q)[1:-1], GP-.12, GP+.75, .95, plates=True)
    for s in (1, -1):
        A.lathe([(.85, 0), (.85, .05), (.76, .06), (0, .06)], s*A2[5][0], GP-.02, A2[5][2], 'y', 30, 'grey'); A.box(1.0, .6, .4, s*1.5, GP+.3, -2.6, .03, 'grey'); knee(A, (s*.4, -2.9), (s*4.9, -2.9), GP-.12, 1.0, .06, True, .14); knee(A, (s*1.9, -4.8), (s*4.6, -4.8), GP-.12, .8, .06, True, .12); A.tube([(s*2.0, 11.2, -4.4), (s*4.4, GP-.15, -3.4)], .1, 10, 'grey')
        A.tube([(s*4.3, GP+.1, -1.3), (s*3.9, GP-.6, 1.4), (s*3.4, GP-1.7, 3.2)], .07, 9, 'grey')
    # the round top where the legs come in under it
    y = MH-.1; A.box(1.5, .75, .95, 0, y-.5, MZ-.2, .08, 'black'); A.lathe([(.5, y-.25), (1.05, y-.06), (1.12, y), (1.12, y+.32), (1.08, y+.32), (1.08, y+.04), (0, y+.04)], 0, 0, MZ-.25, 'y', 40, 'black'); lines_on(A, [(1.08*math.sin(a), MZ-.25+1.08*math.cos(a)) for a in [2*pi*i/10 for i in range(11)]], y+.3, h=.75, wires=2, every=.6)
    # the topmast and what it carries
    A.tube([(0, y-.2, MZ-.35), (0, 35.2, MZ+.35)], .16, 12, 'black'); A.tube([(0, 32.0, MZ+.5), (0, 40.2, MZ+1.3)], .07, 9, 'black'); A.lathe([(.11, 0), (.11, .16), (0, .18)], 0, 40.2, MZ+1.3, 'y', 12, 'grey'); A.lathe([(.09, 0), (.09, .14), (0, .16)], 0, 39.4, MZ+1.2, 'y', 12, 'grey'); [A.box(1.3, .08, .9, 0, v, MZ+.25, .02, 'black') for v in (31.8, 33.4)]; [A.rod((e*.6, 31.8, MZ+q), (e*.6, 33.4, MZ+q), .03, 5, 'black') for e in (-1, 1) for q in (-.1, .6)]
    A.tube([(0, 34.6, MZ+.3), (0, 37.3, MZ-3.0)], .05, 8, 'black'); A.rod((0, 37.6, MZ+1.0), (0, 37.3, MZ-3.0), .012, 4, 'rail')
    for s in (1, -1):
        A.tube([(0, 32.3, MZ), (s*3.5, 32.5, MZ-4.0)], .07, 8, 'black'); A.rod((0, 33.6, MZ), (s*2.2, 32.45, MZ-2.5), .014, 4, 'rail'); A.rod((0, 31.0, MZ-.1), (s*1.9, 32.35, MZ-2.2), .03, 5, 'black')
        for t in (.45, .65, .85, .98): A.lathe([(.03, 0), (.06, -.05), (.06, -.14), (0, -.19)], s*3.5*t, 32.42+.2*t-.2, MZ-4.0*t, 'y', 8, 'dark')
    # the derrick: a round boom heeled at the mast's fore side, topped up forward; the topping lift's blocks up the mast, the falls down
    a, c = Vector((-.15, 13.0, MZ+1.0)), Vector((-.75, 30.3, 7.1)); A.box(.9, .22, 1.2, 0, 12.6, MZ+.7, .03, 'grey'); A.box(.9, .16, 1.1, 0, 13.5, MZ+.65, .03, 'grey'); A.lathe([(.2, 0), (.2, .9)], a.x, 12.6, a.z, 'y', 16, 'dark'); d = (c-a).normalized(); two_tone(A, a+d*.6, c-d*1.0, .3, 18, 19.4, .24); A.tube([tuple(a), tuple(a+d*.9)], .34, 18, 'grey'); A.tube([tuple(c-d*1.6), tuple(c-d*.9)], .33, 16, 'black'); A.tube([tuple(c-d*1.0), tuple(c)], .2, 12, 'black')
    hp = [c+Vector((0, .1, .35)), c+Vector((0, .05, -.55)), c+Vector((0, -.75, .3))]; [fn.block(A, *p, .26, 'x', 1) for p in hp]
    for y_, t in ((28.0, hp[1]), (26.0, hp[1]), (23.8, c-d*1.3)):
        p = Vector((0, y_, MZ+1.55)); A.rod((0, y_+.45, MZ+.35), tuple(p), .05, 6, 'dark'); fn.block(A, *p, .26, 'x', 1); [A.rod((e, p.y, p.z+.1), (t.x+e, t.y, t.z-.1), .012, 4, 'rail') for e in ((-.1, .1) if y_ > 24 else (0,))]
    for e in (-.12, 0, .12): A.rod((hp[2].x+e, hp[2].y, hp[2].z), (a.x+e-.3, 12.9, a.z+1.5), .012, 4, 'rail')
    fn.block(A, a.x-.3, 12.8, a.z+1.5, .22, 'x', 1); fn.hook(A, a.x-.3, 12.4, a.z+1.5); fn.wire_reel(A, -3.4, 10.86, -.2, 0)


# ---- her after tower ----------------------------------------------------------------------------------------------------------------------------------------------
def after_tower(out):
    """A plain broad tower, round-ended, on a low house; the after main director under its flat lid on its head; abaft it on one curved sponson the two high-angle directors, a long gusset under each."""
    A = P('After_Tower'); A.crease = 34; out.append(A); N = 64; ov = lambda hw, hl, v, z=AT_: [(x, v, z+q) for x, q in round_base(hw, hl, N)]; Y1 = 15.0; KB_ = 8.6; D_ = lambda v: (lerp(3.2, 2.85, (v-KB_)/(Y1-KB_)), lerp(3.35, 3.05, (v-KB_)/(Y1-KB_)))
    low_house(A, [(3.4, -16.2), (4.2, -15.8), (4.2, -9.3), (3.5, -8.8)], KB_); A.loft([ov(*D_(KB_-.05), KB_-.05), ov(*D_(Y1), Y1)], 'grey', caps=False); A.prism([(x, z) for x, _, z in ov(*D_(Y1), 0)], Y1-.02, Y1, 'deck'); [A.tube(ov(D_(v)[0]*1.004, D_(v)[1]*1.004, v), t, 5, 'grey', closed=True) for v, t in ((KB_+.05, .05), (10.5, .022), (12.2, .022), (13.9, .022), (Y1, .05))]
    lines_on(A, [(x*.97, AT_+(z-AT_)*.97) for x, _, z in ov(*D_(Y1), 0) if z > AT_-1.6][::2], Y1, every=1.0) if False else [lines_on(A, [(s*D_(Y1)[0]*.97*math.sin(a), AT_+D_(Y1)[1]*.97*math.cos(a)) for a in [lerp(0, 1.75, i/10) for i in range(11)]], Y1, every=1.0) for s in (1, -1)]
    # the main director: a narrower foot, a broad drum, a flat lid with a rail; a ladder up its side
    A.lathe([(1.62, Y1), (1.62, Y1+.1), (1.5, Y1+.18), (1.5, Y1+1.2), (1.68, Y1+1.3), (1.68, Y1+3.3), (1.76, Y1+3.34), (1.76, Y1+3.42), (0, Y1+3.5)], 0, 0, AT_-.1, 'y', 52, 'grey'); [A.ring(1.69, .022, 0, Y1+v, AT_-.1, 'y', 48, 5, 'grey') for v in (1.34, 2.3)]
    for a in (pi, pi-.75, pi+.75, .5, -.5): A.push(T(0, Y1+2.85, AT_-.1) @ RY(a)); A.box(.95, .5, .3, 0, 0, 1.72, .03, 'grey'); A.cube(.74, .24, .03, 0, .02, 1.88, 'black'); A.pop()
    with A.at(T(0, 0, AT_-.1) @ RY(1.35)): A.rungs(0, Y1+.2, Y1+4.2, 1.7, 'z+', .42, .32, .12)
    lines_on(A, [(1.62*math.sin(a), AT_-.1+1.62*math.cos(a)) for a in [2*pi*i/12 for i in range(13)]], Y1+3.42, h=1.0, wires=2, every=.82)
    def at(a, v, o=.0): hw, hl = D_(v); b = round_base(hw, hl, 128); q = min(b, key=lambda q: abs((math.atan2(q[0]/hw, q[1]/hl)-a+pi) % (2*pi)-pi)); return T(q[0], v, AT_+q[1]) @ RY(math.atan2(q[0]/hw**2, q[1]/hl**2)) @ T(0, 0, o)
    # the sponson abaft it for the high-angle directors
    ZH = -15.7; XH = 2.75; YH = 14.45; R = 1.5; sp = [(0, -14.4), (0, -17.4), (1.2, -17.35)]+[(XH+R*math.sin(a), ZH+R*math.cos(a)) for a in [lerp(pi+.75, .55, i/14) for i in range(15)]]+[(2.9, -13.6)]
    for s in (1, -1):
        q = S_(sp, s); A.prism(q, YH-.6, YH-.57, 'grey', top=False); A.prism(q, YH-.03, YH, 'deck', bottom=False); screen(A, S_(sp[1:], s), YH-.6, YH+.5, .95, plates=True); lines_on(A, [(s*(XH+1.42*math.sin(a)), ZH+1.42*math.cos(a)) for a in [lerp(pi+.6, .5, i/10) for i in range(11)]], YH+.45, h=.6, wires=1, every=.9)
        A.lathe([(1.3, YH), (1.3, YH+.62), (1.38, YH+.68), (1.38, YH+.8), (1.22, YH+.86), (1.22, YH+2.35), (1.32, YH+2.42), (1.32, YH+2.52), (0, YH+2.58)], s*XH, 0, ZH, 'y', 46, 'grey'); [A.lathe([(.05, 0), (.05, .12), (.09, .14), (.09, .2), (0, .22)], s*XH+1.34*math.sin(a), YH+.74, ZH+1.34*math.cos(a), 'y', 8, 'dark') for a in [2*pi*k/14 for k in range(14)]]
        with A.at(T(s*XH, YH+1.7, ZH) @ RY(s*2.3)): A.box(1.5, .16, .8, 0, -.05, 1.45, .03, 'grey'); A.box(.24, .5, .5, .55, .1, 1.3, .03, 'grey'); A.cube(.8, .4, .06, 0, .22, 1.24, 'black'); [A.lathe([(.13, 1.2), (.13, 1.85), (.19, 1.88), (.19, 2.15), (0, 2.17)], 0, .1, -.1, e, 14, 'grey') for e in ('x', '-x')]
        # the gusset: a hollow bracket curved in to the tower's flank
        G = [[(s*(2.0+w_), YH-.6, ZH+1.0), (s*(XH+1.1), YH-.6, ZH+.2), (s*(2.0+w_*.6), YH-.6, ZH-1.0)] for w_ in (.5,)][0]; tip = at(s*2.35, 12.0) @ Vector((0, 0, 0)); A.loft([[(s*1.7, YH-.6, -14.6), (s*(XH+.9), YH-.6, ZH+1.1), (s*(XH+1.2), YH-.6, ZH-.1), (s*(XH+.3), YH-.6, ZH-1.2), (s*1.2, YH-.6, -16.2)], [(s*1.75, 13.2, -14.4), (s*(XH+.2), 13.2, -14.7), (s*(XH+.35), 13.2, -15.3), (s*(XH-.2), 13.2, -15.6), (s*1.3, 13.2, -15.5)], [(tip.x-s*.3, 11.9, tip.z+.2), (tip.x, 11.9, tip.z+.1), (tip.x+s*.02, 11.9, tip.z), (tip.x-s*.05, 11.9, tip.z-.05), (tip.x-s*.3, 11.9, tip.z)]], 'grey')
        for a, v in ((.35, 14.3), (.85, 13.9), (1.5, 14.3), (.45, 12.7), (1.0, 11.2), (.3, 10.6), (1.75, 11.4), (2.1, 10.4), (1.7, 12.9)): A.push(at(s*a, v, .02)); A.port(0, 0, 0, 'z+', .17); A.pop()
        A.push(at(s*.75, KB_+.08)); A.door(0, 0, 0, 'z+', .64, 1.55); A.pop(); lines_on(A, S_([(3.4, -16.1), (4.0, -15.7), (4.0, -9.4)], s), KB_, every=1.3); A.lathe([(.18, -.05), (.26, -.05), (.28, 0), (.26, .05), (.18, .05), (.18, -.05)], s*4.14, 8.0 if False else 7.9, -15.2, 'x', 18, 'canvas')


# ---- her boats -----------------------------------------------------------------------------------------------------------------------------------------------------------
def awning(A, x, y, z, L_, B, h=1.35, n=14):
    """A canvas cover laced over a boat's hoops, little windows let into its side."""
    q = lambda t: B/2*(1-abs(2*t-1)**5*.35); rows = [[(x+q(i/n)*math.cos(a), y+h*math.sin(a)**.62*(1-.22*abs(2*i/n-1)**4), z+L_*(i/n-.5)) for i in range(n+1)] for a in [pi*k/12 for k in range(13)]]
    grid(A, rows, 'canvas', flip=True); [A.add([(x, y, z+e*L_/2)]+[r[0 if e < 0 else -1] for r in rows], [((0, k+1, k+2) if e < 0 else (0, k+2, k+1)) for k in range(12)]+[((0, k+2, k+1) if e < 0 else (0, k+1, k+2)) for k in range(12)], 'canvas') for e in (-1, 1)]
    for i in range(1, n, 2): A.tube([(r[i][0], r[i][1]+.012, r[i][2]) for r in rows], .014, 4, 'canvas'); [A.cube(.03, .22, .34, x+e*q(i/n)*.985, y+.42, z+L_*(i/n-.5), 'dark') for e in (-1, 1) if 2 < i < n-2]


def boats(out):
    A = P('Boats'); out.append(A)
    for s in (1, -1):
        # the launch and a cutter inboard, on chocks; the covered boat outboard, under its lattice derrick
        x, z = 6.05, 12.0; v = U(x, z)+.75; L1 = 15.4; A.box(3.6, .16, 15.0, s*7.3, v-.08, 11.4, .03, 'grey'); [A.beam((s*x_, U(7, z_)-.05, z_), (s*x_, v-.1, z_), .16, .16, 'grey') for x_ in (5.8, 8.9) for z_ in (4.6, 8.0, 11.4, 14.8, 18.2)]; fn.chocks(A, s*x, v, z, L1, 2.7, 1.4, 0, .7); (fn.motor_boat(A, s*x, v+.7, z, 0, L1, 2.7, 1.4) if s > 0 else seabee(A, s*x, v+.7, z, L1, 2.7, 1.4))
        x, z = 8.4, 11.2; v = U(x, z)+.75; fn.chocks(A, s*x, v, z, 10.4, 2.0, 1.0, 0, .5); fn.open_boat(A, s*x, v+.5, z, 10.4, 2.0, 1.0, 0, oars=True)
        x, z = 11.35, 12.3; v = U(x, z); fn.chocks(A, s*x, v, z, 11.8, 2.6, 1.15, 0, .45); fn.open_boat(A, s*x, v+.45, z, 11.8, 2.6, 1.15, 0, power=True, oars=False); awning(A, s*x, v+1.55, z, 8.6, 2.35)
        a, c = Vector((s*13.1, U(13, 9.4), 9.0)), Vector((s*11.6, 13.6, 14.4)); n = 9; d = (c-a).normalized(); sd = d.cross(Vector((0, 0, 1))).normalized(); up_ = sd.cross(d); R_ = [[a.lerp(c, i/n)+(sd*e+up_*g)*(.1+.14*math.sin(pi*max(.05, i/n))) for e, g in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for i in range(n+1)]
        [A.tube([tuple(q[k]) for q in R_], .035, 6, 'grey') for k in range(4)]; [(A.rod(tuple(R_[i][k]), tuple(R_[i+1][(k+1) % 4]), .016, 4, 'grey'), A.rod(tuple(R_[i][k]), tuple(R_[i][(k+1) % 4]), .016, 4, 'grey')) for i in range(n) for k in range(4)]
        lattice(A, (s*13.1, U(13, 9), 8.4), (s*13.0, 12.6, 8.2), .42, .3, 9, .03, .014, 4, False); fn.fall(A, tuple(c), (c.x, U(11, 11)+2.6, c.z), 2); A.rod((s*13.0, 12.6, 8.2), tuple(c), .014, 4, 'rail'); A.lathe([(.4, 0), (.4, .12), (.25, .3), (.2, .8)], s*13.1, U(13, 9)-.02, 8.7, 'y', 20, 'grey')
        # the whaler on her deck abaft the mast's leg, between two bent davits
        x, z = 10.9, -7.9; v = U(x, z); fn.chocks(A, s*x, v, z, 9.2, 2.3, .95, 0, .45); fn.open_boat(A, s*x, v+.45, z, 9.2, 2.3, .95, 0, oars=True); [A.tube([(s*13.4, v-.05, z+e), (s*13.4, v+2.6, z+e), (s*11.2, v+4.4, z+e*.92)], .075, 9, 'grey') for e in (-3.6, 3.6)]; A.rod((s*11.2, v+4.4, z-3.3), (s*11.2, v+4.4, z+3.3), .012, 4, 'rail'); [(A.lathe([(.2, 0), (.2, .1), (.12, .2)], s*13.4, v-.02, z+e, 'y', 16, 'grey'), fn.fall(A, (s*11.2, v+4.35, z+e*.92), (s*10.8, v+1.6, z+e*.9), 2)) for e in (-3.6, 3.6)]
        A.box(2.6, .3, 1.0, s*7.4, U(7, -14)+.16, -14.4, .03, 'wood', RY(pi/2)) ; A.box(1.6, .45, .9, s*8.2, U(8, -11.5)+.24, -12.4, .04, 'grey'); A.box(.7, .3, .5, s*8.6, U(8, -8)+.16, -9.0, .03, 'grey')
        x, z = 8.6, -47.4; v = MD(x, z); fn.chocks(A, s*x, v, z, 9.0, 2.35, .95, 0, .45); fn.open_boat(A, s*x, v+.45, z, 9.0, 2.35, .95, 0, oars=True)


# ---- the deck her aeroplanes were handled on -------------------------------------------------------------------------------------------------------------------------------
CATP = (0.0, 7.75, -48.6)                                                              # the head of the catapult's column
def aircraft_deck(out):
    """The deck her aeroplanes were handled on, level with the forecastle's and running aft off it over her quarterdeck to a blunt point: brown linoleum between brass strips, the trolleys' rails and turntables let into it, the catapult's column in its midst, scuttled walls under it."""
    A = P('Aircraft_Deck'); A.crease = 34; out.append(A); y = FC(-41.6)+.03; o = [(2.3, -57.9), (6.5, -50.6), (6.5, -41.3), (9.05, -40.7), (9.3, -33.0)]; f = mirror(o); w = [(2.1, -57.5), (6.2, -50.4), (6.2, -41.4)]
    A.prism(mirror(w), lambda x, z: MD(x, z)-.05, y-.1, 'grey', top=False, bottom=False); A.prism(mirror(o[:3]), y-.16, y-.1, 'grey', top=False); A.prism(f, y-.1, y, 'lino', bottom=False); A.tube([(x, y-.06, z) for x, z in mirror(o[:3])], .07, 6, 'grey', closed=True); A.tube([(x*1.004, MD(x, z)+.12, z) for x, z in mirror(w)], .045, 5, 'grey', closed=True)
    hw = lambda z: next(lerp(a[0], b[0], (z-a[1])/((b[1]-a[1]) or 1)) for a, b in zip(o, o[1:]) if a[1]-1e-6 <= z <= b[1]+1e-6)
    for z in run_(-56.6, -33.2, 1.95): h = hw(z)-.12; A.cube(2*h, .02, .13, 0, y+.006, z, 'canvas')
    for s in (1, -1):
        for a, b in zip(o, o[1:]): L_ = math.dist(a, b); A.push(T(s*(a[0]+b[0])/2, y+.007, (a[1]+b[1])/2) @ RY(math.atan2(s*(b[0]-a[0]), b[1]-a[1]))); A.cube(.13, .022, L_, 0, 0, 0, 'canvas'); A.pop()
        for e in (-.5, .5): A.tube([(s*5.0+e, y+.03, z) for z in (-50.4, -45, -33.4)], .04, 4, 'dark')                          # the trolleys' rails
        A.lathe([(1.3, 0), (1.3, .03), (1.2, .05), (0, .05)], s*5.2, y, -37.6, 'y', 44, 'grey'); [A.ring(q, .02, s*5.2, y+.05, -37.6, 'y', 44, 4, 'dark') for q in (.55, .95)]; [A.cube(.05, .03, 2.5, s*5.2+e, y+.055, -37.6, 'dark') for e in (-.5, .5)]
        for z in run_(-49.6, -42.0, 1.5): L_ = 0; A.push(T(s*6.2, 0, z) @ RY(s*pi/2)); A.port(0, MD(6, z)+1.6, .01, 'z+', .16); A.pop()
        a, b = w[0], w[1]; L_ = Line(S_([a, b], s)); [(pu(A, L_.frame(L_.L*t, 0, .01)), (A.port(0, MD(4, -54)+1.6, 0, 'z+', .16) if t != .5 else A.door(0, MD(4, -54)+.1, 0, 'z+', .7, 1.6)), A.pop()) for t in (.2, .5, .8)]
        [knee(A, (s*5.9, z), (s*6.45, z), y-.15, .45, .045, False, .1) for z in run_(-49.8, -42, 1.95)]; A.stairs((s*7.9, MD(7.9, -43), -43.6), (s*7.9, y, -40.9), .7); lines_on(A, S_([(2.3, -57.7), (6.4, -50.5), (6.4, -42.2)], s), y, every=1.6); A.locker(s*7.6, y, -34.2, 1.1, .8, .5, 0, 'grey')
    for s in (1, -1):                                                                  # the long bulwark that slopes from the break of her forecastle down to her quarterdeck
        g = lambda t: (s*lerp(7.35, 7.7, t), lerp(-40.8, -60.6, t)); rows = [[(q[0]+e*s*.07, h, q[1]) for t in [i/12 for i in range(13)] for q in [g(t)] for h in [(MD(abs(q[0]), q[1])-.03 if j == 0 else lerp(y-.02, MD(abs(q[0]), q[1])+.12, t))]] for e, j in ((1, 0), (1, 1), (-1, 1), (-1, 0))]; grid(A, rows, 'grey', flip=s > 0); A.tube([tuple((Vector(p)+Vector(q))/2) for p, q in zip(rows[1], rows[2])], .07, 6, 'grey')
    lines_on(A, [(2.2, -57.8), (-2.2, -57.8)], y, every=1.4); x, h, z = CATP; h -= y; A.lathe([(1.7, 0), (1.7, .08), (1.45, .18), (1.4, h-.3), (1.55, h-.2), (1.55, h), (0, h)], x, y, z, 'y', 44, 'grey'); A.bolts(26, 1.58, x, y+.08, z, r=.026); A.ring(6.4, .03, x, y+.01, z, 'y', 72, 4, 'dark')
    x = -7.7; ijn_crane(A, x, MD(-x, -56.0)-.02, -56.0, -.04, 8.4, 11.6, .3)


# ---- her rigging ---------------------------------------------------------------------------------------------------------------------------------------------------------------
def rigging(out):
    w = P('Rigging'); out.append(w)
    def aerial(A, B, sag=1.0, n=14, ins=(.05, .95)):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .013, 4, 'rail')
        for t in ins: c = pt(t); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.055, -.22), (.035, -.12), (.055, -.03), (.035, .05), (.055, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
    ya, za = kb.TP+.55, 21.6
    for s in (1, -1):
        for t, x1 in ((1.0, 7.6), (.72, 5.4)): aerial((s*lerp(1.5, 8.1, t), ya, lerp(26.6, 21.2, t)), (s*(3.4 if x1 > 6 else 2.4), 32.4, MZ-(3.9 if x1 > 6 else 2.7)), .7)
        for t in (.3, .42, .54, .66, .78, .9): x, z = lerp(1.5, 8.1, t), lerp(26.6, 21.2, t); w.rod((s*x, kb.TP-.7, z), (s*(5.6+1.2*t), kb.CF+.95, 24.2+.5*t), .009, 3, 'rail')
        [w.rod((s*.3, 31.6, MZ), (s*x_, U(x_, z_), z_), .012, 4, 'rail') for x_, z_ in ((11.8, -1.4), (11.9, -4.6), (12.0, -13.8))]; w.rod((s*3.4, 32.5, MZ-3.9), (s*9.6, U(9, -24), -24.0), .009, 3, 'rail'); w.rod((s*2.4, 32.4, MZ-2.7), (s*9.0, U(9, -20), -20.0), .009, 3, 'rail')
    b = MD(0, 109.0)+7.0; w.tube([(0, lerp(kb.TP+8.2, b, t)-3.6*t*(1-t), lerp(28.65, 109.5, t)) for t in (0, .25, .5, .75, 1)], .012, 4, 'rail'); w.tube([(0, lerp(39.6, 11.4, t)-4.5*t*(1-t), lerp(MZ+1.2, -110.6, t)) for t in (0, .25, .5, .75, 1)], .012, 4, 'rail'); w.tube([(0, lerp(39.0, kb.TP+6.0, t)-1.6*t*(1-t), lerp(MZ+1.2, 28.6, t)) for t in (0, .25, .5, .75, 1)], .012, 4, 'rail')
