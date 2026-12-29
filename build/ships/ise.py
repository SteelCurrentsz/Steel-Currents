"""Steel Currents: Naval Battles. The battleship Ise as she was from her rebuilding of 1935-37 until her conversion of 1943:
twelve 36 cm in six twins, two forward, two together abaft her funnel, two aft; sixteen 14 cm in casemates, four twin 12.7 cm
and ten twin 25 mm; the pagoda (ise_bridge.py), one funnel with its lamps and light guns round it on lattice legs, her after
control in its great plated trunk with the mainmast rising out of it, and her aeroplanes' catapult at her starboard quarter.

What battleships of her navy had alike is read out of ijn_rebuilt.py with her own places put in; her hull stands on ise_lines.py.
Her bridge, funnel, after control, mast and boats are hers, off photographs of her and her sister of 1937 to 1942 and off
pictures of detailed models of the two; sizes no figure gives are the game's own reading of them. Metres: x to port, z ahead
of her middle, y over her waterline."""
import os, re, types
import ise_bridge as kb, mutsu_bridge as mb
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ijn_rebuilt.py'); _s = open(_p).read()
def _r(a, b, n=1):
    global _s; assert _s.count(a) == n, (_s.count(a), a); _s = _s.replace(a, b)
NUM = r'(?<![\w.])-?\d+\.\d+|(?<![\w.])-?\d\d+(?![\w.])'
def _shift(name, f):
    global _s; i = _s.index(f'\ndef {name}('); j = _s.index('\n\n\n', i+5); _s = _s[:i]+re.sub(NUM, lambda m: (lambda v: m[0] if f(v) == v else f'{f(v):.2f}')(float(m[0])), _s[i:j])+_s[j:]
def way(*pts): return lambda v: v if not pts[0][0] <= v <= pts[-1][0] else next(b+(d-b)*(v-a)/(c-a) for (a, b), (c, d) in zip(pts, pts[1:]) if a <= v <= c)
_r('from fuso_lines import', 'from ise_lines import'); _r('TT = [(56.2, 7.6), (43.5, 11.1), (6.6, 7.7), (-24.8, 9.3), (-53.5, 7.6), (-66.4, 4.5)]', 'TT = [(60.6, 8.05), (47.8, 11.1), (-10.2, 9.1), (-22.7, 6.05), (-53.4, 8.85), (-65.9, 6.05)]')
_s = re.sub(r'\nC1 = \[.*', '\nC1 = [(8.9, 56.4), (10.4, 49.4), (11.5, 42.2), (12.15, 34.9), (12.5, 27.4), (12.65, 19.6), (12.6, 10.8), (11.7, 3.8)]; CY = 4.42', _s, count=1); _s = re.sub(r'\nXW = \[.*', '\nXW = [10.15, 11.65, 12.75, 13.4, 13.75, 13.9, 13.85, 12.95]', _s, count=1)
_r("(('t36', 't36a', 't36a', 't36a', 't36a', 't36')[i]", "('t36'"); _r('0 if i < 3 else pi)', '0 if i < 2 else pi)'); _r('sg*(.52 if i < 5 else 2.65)', 'sg*(.3 if i < 6 else 2.85)'); _r("('c15', f'Casemate", "('c14', f'Casemate"); _r('HAG = [(8.0, HA, 26.5), (4.45, PA, -46.4)]', 'HAG = [(5.1, 11.85, 31.5), (10.95, 8.34, 22.7)]')
for n in ('A3', 'A2G'): _s = re.sub(rf'\n{n} = \[.*', f'\n{n} = []', _s, count=1)
_s = re.sub(r'\nAG1 = \[.*\n.*', '\nAG1 = []', _s, count=1); _s = re.sub(r"\nSEATS \+= \[\('aa25d'.*", '', _s, count=1); _r('for n in (2, 3, 4, 5):  ', 'for n in ():  '); _r('z > ZB or z < -51', 'z > ZB or z < -12.9')
_r('(lerp(i, xo, .42), zg+d*3.1), (lerp(i, xo, .8), zg+d*4.8), (xo, zg+d*6.4)]', '(lerp(i, xo, .42), zg+d*2.6), (lerp(i, xo, .82), zg+d*3.9), (xo, zg+d*5.0)]')
_r("W1 = [(4.2, -52.6), (6.6, -52.3), (12.2, -46.8), (12.6, -43.6)]", "W1 = [(3.9, -13.1), (5.6, -12.7), (11.6, -4.6), (12.6, -2.6)]"); _r('for i in range(6, -1, -1)', 'for i in range(7, -1, -1)'); _r('1 if i < 5 else -1', '1 if i < 6 else -1', 2); _r('W1 += [(12.5, 51.6), (11.4, 57.0), (10.6, 62.4)]', 'W1 += [(9.95, 63.4), (9.75, 66.4)]')
_r('D1C = [(10.02, ZB)]', 'D1C = [(L.edge(ZB+.05), ZB)]'); _r('[(4.1, -52.65)]', '[(3.8, -13.15)]'); _r('X0, X1 = L.half(ZB, L.main_y(ZB)), 10.02', 'X0, X1 = L.half(ZB, L.main_y(ZB)), L.edge(ZB+.05)'); _r("zz = [ZB, 70.4, 68.2, 65.4, ze-.05]", "zz = [ZB, 72.2, 70.4, 68.4, ze-.05]"); _r('(9.9, ZB-.1)', '(L.edge(ZB+.05)-.12, ZB-.1)')
_r('[(1.62, L.main_y(z)-.1-CY), (1.62, -.12), (1.52, -.02), (1.4, .03), (0, .03)]', '[(1.5, L.main_y(z)-.1-CY), (1.5, -.08), (1.4, -.02), (1.3, .02), (0, .02)]')
_s = '\n'.join(l for l in _s.split('\n') if not l.startswith(('    for a, b in ((W1[2], W1[3]), ((14.7', '    for a, b in (((14.7, 7.8)')))
_r('v = 5.0; flats', 'v = 5.75; flats'); _r("for z in (-9.6 if False else -8.4, 10.6, 24.4): A.rungs(sg*14.7,", "for z in (): A.rungs(sg*14.7,"); _r('for z in (-42, -29.6, -17.6, 6.2, 19.6, 33.4, 49.4, 58.6)', 'for z in (-1.0, 14.6, 31.4, 46.4, 62.0)'); _r('for z in (-45, -38, -22, -8, 9, 23, 38, 47, 55, 65)', 'for z in (-4, 8, 24, 38, 53, 60)')
_s = '\n'.join(l for l in _s.split('\n') if not l.startswith(("    F.lathe([(.78, 0), (.78, .05), (.7, .07)], 0, U(0, 88.6)", "    F.lathe([(.8, 0), (.8, .05), (.7, .06)], 0, MD(0, -80.6)")))
_r('barbette(F, 5, MD(0, -66.4))', 'barbette(F, 5, MD(0, -65.9))'); _r('barbette(F, 0, FC(56.2)); barbette(F, 1, FC(43.5))', 'barbette(F, 0, FC(60.6)); barbette(F, 1, FC(47.8))'); _r("K_.lines(F, fr(-46.0 if False else -47.4), fr(-102.4), 1.8)", "K_.lines(F, fr(-14.0), fr(-103.8), 1.8)"); _r('CP = (-4.4, 4.55, -90.0)', 'CP = (-4.4, 6.35, -88.6)'); _r("cowl(F, sg*7.6, U(7.6, 34.4), 34.4, 0, .34, 1.8)", "pass")
_shift('forecastle', way((35.4, 40.2), (45.6, 53.4), (53, 55.0), (60.2, 66.8), (63, 68.6), (72, 75.0), (76, 78.6), (106, 107.5))); _shift('quarterdeck', way((-106.5, -107.9), (-100, -101.6), (-55, -55.4)))
_s = '\n'.join(l.replace("sg*10.4, U(10.4, 53", "sg*9.6, U(9.6, 53") for l in _s.split('\n'))
for a, b in (("lerp(ZB, 105.8, i/60)", "lerp(ZB, 107.3, i/60)"), ("lerp(ZB, 104.9, i/50)", "lerp(ZB, 106.4, i/50)"), ("lerp(-105.8, ZB-.02", "lerp(-107.3, ZB-.02"), ("strake(F, sg, ZB, 102, lambda z: 3.1", "strake(F, sg, ZB, 103, lambda z: 3.8"), ("strake(F, sg, -98, -45", "strake(F, sg, -100, -16"), ("i in range(27): z = -100.6+2.05*i", "i in range(40): z = -102.0+2.15*i"),
             ("(75.6, 83, 90, -52, -60, -68, -78, -88)", "(77, 85, 91, -18, -30, -44, -58, -70, -80, -92)"), ("(-58, -40, -19, 8, 21, 36, 55, 79, 93)", "(-74, -36, -8, 12.6, 38, 80, 95)"), ("F.tube([(0, h, z+.02) for h, z in [(v-T0, F0-L.stem(v/FT)) for v in (7.4, 8.4, 9.69, 11.2, 12.8, 14.3, 15.8, 17.2, 18.2)]]", "F.tube([(0, L.k(f)*FT-T0+.09*t, F0-f+.02-.17*t) for f, t in ((6.4, 1), (5.9, .8), (5.5, .55), (5.2, .35), (4.9, .15), (4.6, 0))]+[(0, h, z+.02) for h, z in [(v-T0, F0-L.stem(v/FT)) for v in (7.0, 7.95, 9.2, 10.7, 12.2, 13.6, 15.0, 16.4, 17.3)]]"), ("one_anchor(F, sg, 92.4, 5.7); one_anchor(F, sg, 88.0, 5.6, 1.05)", "one_anchor(F, sg, 94.4, 5.7); one_anchor(F, sg, 90.0, 5.6, 1.05)"), ("z = 95.6; e = ME(z)", "z = 97.4; e = ME(z)"), ("bilge_keel(K, L, -36, 32, y=lambda z: -7.55", "bilge_keel(K, L, -34, 32, y=lambda z: -7.05"),
             ("T(0, 7.5, F0-L.stem((7.5+T0)/FT)+.16)", "T(0, 6.8, F0-L.stem((6.8+T0)/FT)+.16)"), ("0, 7.5, F0-L.stem((7.5+T0)/FT)+.1,", "0, 6.8, F0-L.stem((6.8+T0)/FT)+.1,"), ("(z, y1), r = TT[i], 4.62", "(z, y1), r = TT[i], 4.7")): _r(a, b)
_m = types.ModuleType('fuso_for_ise'); _m.__file__ = _p; exec(compile(_s, _p, 'exec'), _m.__dict__)
globals().update({k: v for k, v in _m.__dict__.items() if not k.startswith('__')})
import fine as fn, takao_bridge as tb
from fine import *
from bearn import run_
from mutsu import head, curve
from kongo import seabee
import ijn_fine as jf
pu, rnd, S_ = mb.pu, mb.rnd, mb.S_
U = lambda x, z: MD(x, z) if z > ZB or z < -12.9 else FCD(x, z)
KINDS = {**jn.KINDS, **jf.KINDS}
FZ, FTP = 3.1, 25.4                                                                      # her funnel
P1, P2, HT = 17.55, 20.45, 11.3                                                             # the platforms round it; the roof of the house at its foot
FT1, FT2, TR = (4.1, 6.7), (4.75, -2.7), 1.62                                                # the tubs of the light guns by her funnel, how far they reach
TP = 16.9                                                                              # the platform on her after trunk
AT = [(3.75, -38.9)]                                                                     # the tubs at its corners
BD = 9.15                                                                              # her boat deck
A2 = [(kb.G1[0], kb.GP, kb.G1[1], .9), (kb.G2[0], kb.LG, kb.G2[1], 2.2), (FT1[0], P1, FT1[1], 1.3), (FT2[0], P1, FT2[1], 1.75), (AT[0][0], TP, AT[0][1], 1.2)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, v, z, a) in enumerate(A2): SEATS.append(('aa25d', f'Twin25_{s}{i+1}', sg*x, v+.04, z, sg*a))
SHEET = {'main': ['t36'], 'sec': ['c14'], 'aa': [
    ('h127t', '12.7 cm Type 89', 127, 4.0, 6200, 'ha', (-.14, 1.57), ['Her four twin 12.7 cm Type 89, two a side: within the belt of plate at the foot of her pagoda,', 'and on sponsons abaft it.'], 'dp'),
    ('aa25d', '25 mm Type 96 twin', 25, .16, 3000, 'aa25d', (-.175, 1.396), ['Her ten twin 25 mm Type 96: two pairs in her pagoda, two pairs round her funnel, and a pair on', 'her after control.'])]}
FIT = dict(seed=17, dense=1.3, bridges=('Lower_Bridge', 'Compass_Bridge', 'Bridge_Wings', 'Gun_Platform', 'Lamp_Deck', 'Fighting_Bridge', 'Lookout_Deck', 'Yard_Deck', 'Foretop'))
VIEWS = {'bowlit': ((40, 9, 138), (0, 1, 84), 36), 'stem': ((9, 3, 122), (0, 1.0, 105), 34), 'wave': ((9, 14.5, 90), (3, 8.0, 77), 40), '01_profile_starboard': ((-330, 16, 0), (0, 14, 0), 40), '02_hero_bow_3quarter': ((-92, 30, 168), (0, 13, 26), 34), '03_bridge_closeup_fwd': ((-34, 33, 84), (0, 26.5, 33), 34), '04_superstructure_closeup_side': ((-66, 32, -2), (0, 17, 6), 42), '05_stern_3quarter': ((-88, 34, -168), (0, 11, -28), 34), '06_top_plan': ((0, 306, 0), (0, 0, .01), 43),
         'bow': ((-72, 28, 168), (0, 9, 32), 32), 'quarter': ((78, 32, -168), (0, 7, -32), 32), 'port': ((282, 18, 0), (0, 14, 0), 45), 'stbd': ((-282, 18, 0), (0, 14, 0), 45), 'top': ((0, 300, 0), (0, 0, .01), 43), 'tower': ((-38, 28, 80), (0, 22, 30), 44), 'toweraft': ((36, 36, -8), (0, 22, 22), 48), 'foot': ((-24, 16, 58), (-4, 10, 30), 48),
         'funnel': ((34, 27, 22), (0, 15, 2), 46), 'funnela': ((-30, 28, -20), (0, 16, 2), 46), 'after': ((30, 26, -24), (0, 14, -42), 46), 'aftb': ((-26, 24, -62), (0, 14, -43), 44), 'boats': ((26, 30, 30), (0, 9, 14), 48), 'mid': ((90, 15, -6), (0, 12, -6), 30), 'turrets': ((26, 24, 100), (0, 9, 56), 42), 'gunaft': ((24, 26, -96), (0, 9, -58), 46), 'cas': ((40, 9, 60), (12, 5, 36), 40), 'casa': ((38, 13, -14), (11, 6, 6), 44),
         'quarterdeck': ((-32, 26, -122), (0, 5, -80), 44), 'stern': ((28, 13, -136), (0, 3, -98), 38), 'under': ((-44, -16, -130), (0, -5, -86), 34), 'ahead': ((0, 16, 190), (0, 18, 30), 20), 'fcsl': ((28, 24, 122), (0, 7, 78), 44)}
LAMPS = []


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=34); H.crease = 40; out.append(H); dk(top, lambda z: 'wood'); dk(low, lambda z: 'wood' if z < -12.9 else 'grey')
    dk([(x, FC(z)+.0, z) for x, z in D1C], lambda z: 'wood'); LAMPS.clear()
    for f in (underwater, on_side, casemates, forecastle, waist, kb.tower, sponsons, funnel, after_house, after_control, mainmast, boats, catapult, quarterdeck, rigging): f(out)
    for s in (1, -1): x, z = kb.SL; LAMPS.append(('sl_jpn60', s*x, kb.RD+.86, z, s))
    return out, stand(out, SEATS, KINDS, crease_by={'t36': 32, 'c14': 30, 'h127t': 34})


# ---- her decks from the bridge to the after control ------------------------------------------------------------------------------------------------------------
def waist(out):
    A = P('Waist'); A.crease = 34; out.append(A); barbette(A, 2, L.main_y(-10)); barbette(A, 3, MD(0, -22.7)); W = Line(W1[:4])
    for s in (1, -1):
        for x, z, r, h in ((9.4, 36.6, .36, 1.0), (8.0, 21.6, .4, 1.1), (11.6, 15.0, .34, .95), (10.8, 6.6, .36, 1.0), (9.6, .4, .4, 1.1), (6.6, -5.6, .36, 1.0), (7.6, -16.6, .4, 1.1), (11.6, -14.0, .36, 1.0), (13.2, -22.0, .34, .95), (8.0, -29.0, .42, 1.1), (11.4, -33.6, .36, 1.0), (5.6, -29.6, .36, 1.0), (13.0, -38.6, .36, .95), (8.6, -40.8, .4, 1.1), (10.6, -48.8, .36, 1.0), (7.4, -51.6, .36, .95)): mushroom(A, s*x, U(x, z), z, r, h)
        cowl(A, s*8.8, U(8.8, 18), 18.0, 0, .36, 2.0); cowl(A, s*9.2, U(9.2, -26), -25.8, pi, .36, 1.9); cowl(A, s*8.8, U(8.8, -46), -46.4, pi, .34, 1.8); hatch(A, s*10.4, U(10.4, 38.2), 38.2, .95, 1.4); hatch(A, s*8.0, U(8, 1.8), 2.0, .9, 1.3) if False else None
        for x, z in ((10.6, -18.4), (7.2, -33.2), (11.8, -43.6)): hatch(A, s*x, U(x, z), z, .95, 1.4)
        hosereel(A, s*8.4, U(8.4, -21), -21.0, s*pi/2, .42, .66); hosereel(A, s*9.2, U(9.2, -37), -37.4, s*pi/2, .42, .66); hosereel(A, s*8.8, U(8.8, 40), 40.6, s*pi/2, .42, .66)
        for x, z in ((12.6, -28.0), (9.6, -13.6), (12.2, -46.6)): A.box(1.5, .95, .72, s*x, U(x, z)+.5, z, .05, 'grey', RY(pi/2))
        for z in (-19.6, -36.0, -52.6): bitt(A, s*(ME(z)-1.1), MD(ME(z)-1.1, z), z, 0, .16, .54, .8)
        raft_flat(A, s*12.8, U(12.8, -33)+.24, -32.8, 1.5, 2.7, .18); raft_flat(A, s*10.6, U(10.6, 45)+.24, 45.0, 1.4, 2.6, .18); us.paravane(A, s*7.6, U(7.6, 41)+.5, 41.8, pi)
        # the deck's fall from the forecastle to the upper deck: a door and lights in the bulkhead, a ladder down it
        l = W.L; doors(A, W1[1], W1[2], L.main_y(-9)+.25, (.3,), .74, 1.65); lit(A, W1[1], W1[2], L.main_y(-9)+1.55, 1.7, skip=(1,)); p, q = (6.8, -14.4), (6.8, -10.9); A.stairs((s*p[0], MD(*p), p[1]), (s*q[0], FCD(*q)+.02, q[1]), .72)
        # her boats abaft: cutters on the upper deck either side of the after guns of No.4
        x, z = 4.4 if False else 6.0, -31.6; fn.chocks(A, s*x, MD(x, z), z, 9.0, 2.35, .95, s*-.05, .5); fn.open_boat(A, s*x, MD(x, z)+.5, z, 9.0, 2.35, .95, s*-.05, oars=True)
        x, z = 9.4, -20.6 if False else -17.8; x = 10.4; z = -24.4; fn.chocks(A, s*x, MD(x, z), z, 9.0, 2.35, .95, s*.06, .5); fn.open_boat(A, s*x, MD(x, z)+.5, z, 9.0, 2.35, .95, s*.06, power=s > 0)
        for z0 in (-29.0, -46.6):                                                      # accommodation ladders stowed along her rail
            x = ME(z0+2)-.35; A.beam((s*x, MD(x, z0)+.75, z0), (s*(ME(z0+6)-.35), MD(x, z0)+.75, z0+6), .34, .1, 'grey'); [A.rod((s*(lerp(x, ME(z0+6)-.35, t)), MD(x, z0), z0+6*t), (s*(lerp(x, ME(z0+6)-.35, t)), MD(x, z0)+.7, z0+6*t), .03, 6, 'grey') for t in (.1, .5, .9)]


def sponsons(out):
    """The after pair of her 12.7 cm twins, on drums that stand out through the edge of her forecastle deck, screened outboard."""
    A = P('Gun_Platforms'); A.crease = 34; out.append(A); R = 2.55; x, v, z = HAG[1]; b = FC(z)
    for s in (1, -1):
        A.lathe([(1.9, L.main_y(z)-v), (1.9, -1.4), (R-.03, -.42), (R, -.36), (R, 0), (0, 0)], s*x, v, z, 'y', 52, 'grey'); A.lathe([(R-.05, .005), (0, .005)], s*x, v, z, 'y', 48, 'deck'); A.lathe([(1.75, 0), (1.75, .04), (1.6, .05)], s*x, v, z, 'y', 44, 'grey'); [A.ring(1.91, .025, s*x, v+w, z, 'y', 44, 5, 'grey') for w in (-2.4, -1.5)]
        screen(A, ring_of(s*x, z, R, *((-.7, pi+.7) if s > 0 else (pi-.7, 2*pi+.7)), 30), v-.05, v+1.0, .8, plates=True); [(pu(A, T(s*x, v, z) @ RY(s*lerp(-.2, 3.3, k/8))), web(A, [(1.9, -1.4), (R-.08, -.42), (1.9, -.4)], .04), A.pop()) for k in range(9)]
        for w in (20.0, 25.6): A.locker(s*8.6, U(8.6, w), w, 1.2, .85, .55, s*pi/2, 'grey')


# ---- her funnel and all that stands round it ---------------------------------------------------------------------------------------------------------------------
def pick(base, hw, hl, a): return base[min(range(len(base)), key=lambda j: abs((math.atan2(base[j][0]/hw, base[j][1]/hl)-a+pi) % (2*pi)-pi))]


H0 = [(3.0, -4.4), (3.5, -3.4), (3.8, -.6), (5.8, 1.6), (6.2, 4.4), (5.6, 8.0), (3.6, 10.2)]
L1 = [(0, -4.7), (3.0, -4.7), (4.0, -4.0), (4.0, -1.4), (3.45, -.3), (3.45, 5.4), (3.6, 8.2), (2.8, 9.7), (0, 9.7)]
def tub(A, s, x, z, r, y, h=1.0, drop=1.8, wide=.45):
    """A round stand hung out on a cone of plate: its floor, the drum's lip, the webs down the cone, a bulwark open inboard."""
    A.lathe([(0, y-drop-.08), (r*.26, y-drop), (r*.93, y-.44), (r, y-.36), (r, y-.004), (0, y-.004)], s*x, 0, z, 'y', 44, 'grey'); A.lathe([(r-.03, y), (0, y)], s*x, 0, z, 'y', 44, 'deck'); [A.ring(r*a+.008, .026, s*x, y-b, z, 'y', 44, 5, 'grey') for a, b in ((1.0, .34), (1.0, .04), (.6, .44+(drop-.44)*.5))]
    for k in range(9): A.push(T(s*x, y, z) @ RY(s*lerp(-.35, 3.5, k/8))); web(A, [(r*.3, -drop+.05), (r*.97, -.42), (r*.8, -.56)], .035); A.pop()
    screen(A, ring_of(s*x, z, r-.03, *((-wide, pi+wide) if s > 0 else (pi-wide, 2*pi+wide)), 26), y-.05, y+h, .72, plates=True)


def funnel(out):
    """The house her uptakes meet in; the shut pipe; the jacket that stands off it from her lamps' platforms up to three metres short of its lip; the two storeys of platforms on lattice legs."""
    B = P('Funnel_House'); B.crease = 32; out.append(B); o = [H0[0]]+rnd(H0, 1)[1:-1]+[H0[-1]]; f = mirror(o); B.prism(f, lambda x, z: U(x, z)-.06, HT-.05, 'grey', top=False, bottom=False); deck_plate(B, mirror([(x+.1, z) for x, z in o]), HT, .1); [B.tube([(x*1.004, y, 2.8+(z-2.8)*1.004) for x, z in f], r, 5, 'grey', closed=True) for y, r in ((FC(2)+.15, .05), (9.5, .024), (HT-.5, .024))]
    for s in (1, -1):
        L_ = Line(S_(o, s)); g = lambda t: t if s > 0 else L_.L-t
        for k, t in enumerate(run_(1.2, L_.L-.8, 1.55)): B.push(L_.frame(g(t), 10.45, .01)); louvre(B, 1.15, .95); B.pop(); B.push(L_.frame(g(t), 8.75, .02)); (B.port(0, 0, 0, 'z+', .16) if k % 4 != 2 else B.door(0, -1.35, 0, 'z+', .7, 1.62)); B.pop()
        for t in run_(.4, L_.L-.2, 1.55): B.push(L_.frame(g(t), 0, 0)); strap(B, .1, HT-FC(0)-.3, 0, (HT+FC(0))/2, 0, .02); B.pop()
        lines_on(B, S_([(x, z) for x, z in o], s), HT, every=1.3); mushroom(B, s*4.9, HT, 4.8, .4, 1.1); cowl(B, s*4.5, HT, 7.6, 0, .34, 1.8); B.locker(s*4.6, HT, 2.6, .9, .7, .45, s*pi/2, 'grey'); B.rungs(s*5.98, U(6, 3)+.2, HT+.1, 3.0, 'x+' if s > 0 else 'x-', .42, .33, .14)
    A = P('Funnel'); A.crease = 36; out.append(A); N = 64; hw, hl = 2.1, 2.85; base = oval(hw, hl, N, .3); r = lambda k, y, e=.0: [(x*k+e*x/hw, y, FZ+q*k+e*q/hl) for x, q in base]; z_ = 22.7
    A.loft([r(1.18, HT-.02), r(1.18, HT+.25), r(1.0, HT+.7), r(1.0, FTP-1.5)], 'grey', caps=False); head(A, lambda k, y: r(k, y), FTP, FZ, hw, hl, N, 2.6)
    A.loft([r(1, P1-.2, .1), r(1, P1+1.4, .62), r(1, z_-.1, .78), r(1, z_, .78), r(1, z_, .72), r(1, P1+1.4, .56)], 'grey', caps=False); [A.tube(r(1, y, e), t, 5, 'grey', closed=True) for y, e, t in ((z_, .77, .04), (P1+1.4, .63, .03), (19.9, .69, .022), (21.4, .74, .022))]
    for i in range(0, N, 4): x, q = base[i]; n = Vector((x/hw, 0, q/hl)).normalized(); A.beam((x+n.x*.02, z_-.05, FZ+q+n.z*.02), (x+n.x*.76, z_-.05, FZ+q+n.z*.76), .05, .16, 'grey'); A.tube([(x+x/hw*.65, P1+1.4, FZ+q+q/hl*.65), (x+x/hw*.8, z_-.05, FZ+q+q/hl*.8)], .016, 4, 'grey')
    for y in run_(HT+1.6, P1-.5, 1.6): A.tube(r(1.004, y), .024, 5, 'grey', closed=True)
    for a, rr, e in ((.3, .15, 1.0), (-.3, .15, 1.0), (.75, .1, .2), (-.75, .1, .2), (2.4, .16, .9), (-2.4, .16, .9), (2.8, .12, .5), (-2.8, .12, .5)): x, q = pick(base, hw, hl, a); n = Vector((x/hw, 0, q/hl)).normalized(); X, Z = x+n.x*(rr+.08), FZ+q+n.z*(rr+.08); steam(A, [(X, HT+.05, Z), (X, 18.0, Z), (X, FTP-.9+e, Z)], rr, .3, 2.4)
    for s in (1, -1): A.lathe([(.12, 0), (.12, .32), (.19, .56), (.19, .66), (0, .66)], s*.55, 23.6, FZ+hl+.42, 'y', 14, 'brass'); A.tube([(s*.55, 22.9, FZ+hl-.1), (s*.55, 23.6, FZ+hl+.42)], .045, 7, 'grey')
    with A.at(T(2.86, 0, FZ-.4) @ RY(pi/2)): fn.cage(A, T(0, 0, 0), P1+1.5, z_-.1, .42, .14, True)
    # the legs: lattice bents fore and aft of the pipe, plated webs between them, the storey tied to the house
    G = P('Funnel_Platforms'); G.crease = 32; out.append(G); o = [L1[0]]+rnd(L1, 1)[1:-1]+[L1[-1]]; mb.deckp(G, o, P1, .12, .62); mb.under(G, o, P1, .62, 2.6, 1.15, .5, (.84,))
    for z0, z1, x0 in ((6.9, 9.4, 2.35), (-3.4, -1.0, 2.6)):
        _m.lattice(G, -x0, x0, z0, z1, HT, P1-.12, r=.075, n=3); [G.beam((s*x0, P1-.3, z), (s*3.6, P1-.2, z), .1, .34, 'grey') for z in (z0, z1) for s in (1, -1)]
    lines_on(G, [(-2.6, 9.62), (2.6, 9.62)], P1, every=1.0); lines_on(G, [(2.7, -4.62), (-2.7, -4.62)], P1, every=1.0)
    for s in (1, -1):
        rail_ = lambda q, y, **k: lines_on(G, S_(q, s), y, every=.95, **k); rail_([(3.4, .9), (3.4, 4.4)], P1); rail_([(3.6, -4.2), (3.9, -4.0)], P1) if False else None; [G.beam((s*3.1, HT, z), (s*3.25, P1-.1, z), .16, .3, 'grey') for z in (1.2, 4.6)]
        # the light guns' tubs, each on its cone, a leg from the house up into it
        for (x, z), f in ((FT1, (3.6, 6.2)), (FT2, (4.0, -2.3))): tub(G, s, x, z, TR, P1+.03, 1.02, 1.75); a, b = Vector((s*f[0], HT, f[1])), Vector((s*x*.985, P1-1.55, z)); G.tube([tuple(a), tuple(b)], .17, 16, 'grey'); G.lathe([(.36, 0), (.36, .06), (.2, .2)], a.x, a.y, a.z, 'y', 16, 'grey')
        for x, z, a in ((3.05, 8.7, .4), (3.2, -4.0, 3.1)): G.locker(s*x, P1, z, .8, .7, .45, s*a, 'grey')
        G.rungs(s*2.62, HT+.1, P1+.1, -3.45, 'z-', .42, .33, .14); G.rungs(s*2.36, HT+.1, P1+.1, 9.45, 'z+', .42, .33, .14)
        # her great searchlights, three a side: one ahead and one abaft on tubs of a second storey, one low on the pipe's flank
        for x, y, z, d in ((2.45, P2, 7.95, 1), (2.45, P2, -2.3, -1), (4.1, P1+1.0, 2.6, 0)):
            tub(G, s, x, z, 1.42 if d else 1.3, y, .78, 1.45 if d else 1.9, wide=.15 if d else .75); G.lathe([(.78, 0), (.78, .1), (.6, .18), (.6, .4), (.76, .48), (.76, .56), (0, .56)], s*x, y, z, 'y', 36, 'grey'); LAMPS.append(('sl_jpn110', s*x, y+.56, z, s))
            if not d: [G.beam((s*2.5, y-.25, z+e), (s*3.4, y-.2, z+e), .1, .3, 'grey') for e in (-.7, .7)]; G.beam((s*3.2, HT+3.6, z), (s*(x-.1), y-1.7, z), .2, .26, 'grey'); continue
            for a, b in ((3.25, z-d*.9), (3.25, z+d*.95), (1.25, z+d*.9)): G.tube([(s*a, P1, b), (s*(x+(a-x)*.8), y-.5, z+(b-z)*.8)], .08, 9, 'grey'); G.lathe([(.18, 0), (.18, .04), (.1, .1)], s*a, P1, b, 'y', 12, 'grey')
            G.rod((s*3.25, P1+.2, z-d*.9), (s*3.05, P2-.7, z+d*.75), .035, 6, 'grey'); G.rod((s*3.05, P2-.7, z-d*.75), (s*3.25, P1+.2, z+d*.95), .035, 6, 'grey'); G.rungs(s*1.2, P1+.1, P2+.1, z+d*.95, 'z+' if d > 0 else 'z-', .36, .33, .1)
        # the walk between the pair ahead and between the pair abaft; what the lamps are laid by, on a stand hung out abaft them
        x, y, z = 2.95, P2-.55, -5.25; tub(G, s, x, z, .98, y, .95, 1.35, wide=.3); tb.lamp_sight(G, s*x, y, z, s*2.2); G.beam((s*2.6, P2-.3, -3.6), (s*2.85, y-.25, -4.5), .5, .12, 'grey'); [G.rod((s*(3.4+e), P1-.1, -4.2), (s*(2.9+e), y-1.1, -5.15), .06, 8, 'grey') for e in (-.3, .3)]
    for z in (8.3, -2.65): G.box(2.4, .1, 1.1, 0, P2-.05, z, .02, 'grey'); [lines_on(G, [(1.0, z+e), (-1.0, z+e)], P2, every=.9, wires=2) for e in (-.5, .5)]


# ---- her after control: the house at its foot, the plated trunk, what stands on it --------------------------------------------------------------------------------------
HB = 8.55
B0 = [(4.3, -50.2), (5.0, -48.6), (5.4, -45.0), (5.2, -41.0), (4.8, -39.35), (3.6, -38.65)]                       # its front clear of No.4's muzzles, here and on the Owari
def after_house(out):
    A = P('After_House'); A.crease = 32; out.append(A); barbette(A, 4, MD(0, -53.4)); f = mirror(B0); A.prism(f, lambda x, z: U(x, z)-.06, HB-.05, 'grey', top=False, bottom=False); deck_plate(A, mirror([(x+.1, z) for x, z in B0]), HB, .1); A.prism(f, HB, HB+.014, 'wood', bottom=False); [A.tube([(x*1.004, y, -44+(z+44)*1.004) for x, z in f], .04, 5, 'grey', closed=True) for y in (MD(5, -44)+.16, HB-.45)]
    for a, b in zip(B0, B0[1:]): lit(A, a, b, MD(5, -44)+1.7, 1.4); 
    doors(A, B0[2], B0[3], MD(5, -42)+.16, (.3, .75), .74, 1.65); wall_gear(A, B0[2], B0[3], MD(5, -42)+.1, HB-.5, [(.3, .14), (.75, .14)], random.Random(5)); lit(A, B0[2], B0[3], HB-.75 if False else 7.7, 1.4)
    for s in (1, -1): lines_on(A, S_([(x-.05, z) for x, z in B0], s), HB, every=1.3); A.stairs((s*6.6, MD(6.6, -47), -49.2), (s*5.2, HB, -46.4), .7) if False else A.rungs(s*5.38, MD(5.4, -44)+.2, HB+.1, -43.6, 'x+' if s > 0 else 'x-', .42, .33, .14); mushroom(A, s*4.4, HB, -48.2, .38, 1.1); mushroom(A, s*4.2, HB, -46.2, .34, .95); hatch(A, s*3.6, HB, -47.6, .85, 1.2) if False else None; A.locker(s*4.5, HB, -41.4, 1.1, .85, .5, s*pi/2, 'grey')


TK = [(0, -47.5), (1.2, -47.4), (2.2, -46.2), (3.1, -43.6), (3.95, -41.8), (4.05, -39.5), (3.3, -38.95), (0, -38.85)]
TF = [(0, -45.8), (2.6, -45.8), (3.2, -44.6), (4.4, -42.2), (4.6, -40.2), (4.45, -38.2), (3.9, -37.6), (0, -37.6)]
HD_ = (3.55, -45.4)                                                                    # her after high-angle directors
MZ = -42.7
def after_director(A, s):
    """One of her two after high-angle directors on its coned stand."""
    x, z = HD_; A.lathe([(.5, TP-2.3), (1.25, TP-.5), (1.36, TP-.1), (1.36, TP+.5), (1.42, TP+.56), (1.42, TP+.64), (0, TP+.64)], s*x, 0, z, 'y', 46, 'grey'); [(pu(A, T(s*x, TP, z) @ RY(2*pi*k/10)), web(A, [(1.36, -.08), (1.6, .56), (1.36, .56)], .035), A.pop()) for k in range(10)]; ha_director(A, s*x, TP+.62, z, s*2.2); A.beam((s*1.6, TP-1.6, z+.2), (s*(x-.7), TP-1.4, z), .3, .5, 'grey')


def after_control(out):
    """The trunk is one broad curve of plate, open in front above the men's shoulders, on it a platform for two light guns with a director at either corner; behind, a small shut bridge hung out over No.5; over all her after main director and a rangefinder on a stalk."""
    A = P('After_Control'); A.crease = 32; out.append(A); o = [TK[0]]+rnd(TK, 2)[1:-1]+[TK[-1]]; m = mirror(o); r = lambda k, y, zc=-42.4: [(x*k, y, zc+(z-zc)*k) for x, z in m]; yb = 14.9
    A.loft([r(1.085, HB-.05), r(1.0, 12.0), r(.94, yb)], 'grey', caps=False); [A.tube(r(k, y), t, 5, 'grey', closed=True) for k, y, t in ((1.088, HB+.12, .05), (1.045, 10.3, .024), (1.004, 12.0, .024), (.965, 13.6, .024), (.943, yb, .045))]; A.prism([(x*.95, -42.4+(z+42.4)*.95) for x, z in m], 13.7, 13.78, 'deck')
    Q = Line([(a[0], a[2]) for a in r(1.053, 0)]+[(r(1.053, 0)[0][0], r(1.053, 0)[0][2])])
    for t in run_(.3, Q.L-.2, 1.35):
        x, z = Q.at(t); a = lambda k: (x/1.053*k, -42.4+(z+42.4)/1.053*k); A.tube([(a(1.087)[0], HB, a(1.087)[1]), (a(1.004)[0], 12.0, a(1.004)[1]), (a(.944)[0], yb, a(.944)[1])], .02, 4, 'grey')
    for i, t in enumerate(run_(1.0, Q.L-.6, 1.8)): A.push(Q.frame(t if False else Q.L-t, 10.6 if i % 2 else 9.7, .03) if False else Q.frame(t, 10.7 if i % 2 else 12.4, -.02 if i % 2 == 0 else .02)); A.port(0, 0, .02, 'z+', .16); A.pop()
    c = [(1.6, -45.6), (2.5, -44.4), (2.5, -40.2), (1.8, -39.6)]; A.prism(mirror(c), 13.7, TP-.1, 'grey', top=False, bottom=False); [doors(A, c[1], c[2], 13.84, (.55,), .64, 1.6)]
    q = [TF[0]]+rnd(TF, 1)[1:-1]+[TF[-1]]; mb.deckp(A, q, TP, .12, .62); mb.under(A, q, TP, .55, -41.8, 1.1, .5, ()); [lines_on(A, S_([p for p in q if p[1] < -37.7 and p[1] > -44.2 and all(math.dist(p, t) > TR+.1 for t in AT)], e), TP, every=.95) for e in (1, -1)]; lines_on(A, [(2.3, -37.65), (-2.3, -37.65)], TP, every=.95)
    for s in (1, -1):
        a, b = Vector((s*5.3, U(5.3, -38.0), -38.0)), Vector((s*3.8, TP-.85, -38.85)); A.tube([tuple(a), tuple(b)], .36, 20, 'grey'); A.lathe([(.7, 0), (.7, .06), (.5, .2), (.4, .5)], a.x, a.y, a.z, 'y', 24, 'grey'); [A.tube([tuple(a.lerp(b, t)), tuple(a.lerp(b, t+.012))], .38, 20, 'grey') for t in run_(.1, .95, .14)]        # the two legs at her fore corners
        after_director(A, s)
        [tub(A, s, x, z, TR, TP+.03, 1.02, 1.2, .3) for x, z in AT]; A.locker(s*1.9, TP, -38.2, .9, .75, .45, 0, 'grey'); A.locker(s*3.9, TP, -41.4, .8, .7, .45, s*pi/2, 'grey'); big_glasses(A, s*3.6, TP, -43.0, s*1.7, .12); A.stairs((s*2.9, 13.78, -40.0), (s*2.9, TP, -42.0), .55) if s > 0 else None
    # the room on it at the mast's foot; the small shut bridge astern
    c = rnd([(1.3, -45.2), (1.9, -44.4), (1.9, -41.6), (1.4, -41.0)], 1); f = mirror(c); A.prism(f, TP, TP+2.2, 'grey', bottom=False); [A.tube([(x*1.005, y, -43+(z+43)*1.005) for x, z in f], .03, 5, 'grey', closed=True) for y in (TP+.08, TP+2.16)]; lit(A, (1.9, -44.4), (1.9, -41.6), TP+1.55, 1.1); doors(A, (1.9, -44.4), (1.9, -41.6), TP+.06, (.7,), .6, 1.5, sides=(1,)); lines_on(A, whole(c)+[c[0]], TP+2.2, every=.95)
    w = [(1.9, -46.4), (2.2, -46.9), (2.2, -48.1), (1.5, -48.9), (0, -49.0)]; f = whole(w); y0 = 13.0; k = lambda q_, y: [(x*q_, y, -47.4+(z+47.4)*q_) for x, z in mirror([(1.9, -46.4)]+w[1:])]; A.loft([k(.45, y0-1.3), k(1, y0), k(1, y0+1.15)], 'grey', caps=False); A.prism([(x, z) for x, _, z in k(.985, 0)], y0+.0, y0+.05, 'deck'); L_ = Line(f); framed(A, L_, y0+1.15, .6, .55, visor=.15, wipe=2); A.wall(f, y0+1.75, y0+2.15, .05); f2 = [(x, z) for x, _, z in k(1.05, 0)]; A.prism(f2, y0+2.15, y0+2.25, 'grey'); A.tube([(x, y0+2.2, z) for x, z in f2], .045, 5, 'grey', closed=True)
    A.prism(mirror([(1.6, -47.0), (1.6, -45.6)]), y0-1.0, TP-.1, 'grey', top=False, bottom=False); [A.side([(-49.0, TP-1.6), (-45.4, TP-.2), (-45.4, TP-2.2), (-47.0, TP-3.4)], .06, s*1.2, [[(-46.0-.75*j+.2*math.cos(a), TP-1.15-.42*j+.2*math.sin(a)) for a in [2*pi*i/14 for i in range(14)]] for j in range(3)], mat='grey') for s in (1, -1)] if False else None
    # her after main director on its ribbed stand, her after rangefinder on a stalk that rakes out over the bridge
    z = -45.2; A.lathe([(1.35, TP), (1.35, TP+.1), (1.05, TP+.25), (.95, TP+2.7), (1.35, TP+2.95), (1.35, TP+3.05), (0, TP+3.05)], 0, 0, z, 'y', 44, 'grey'); [(pu(A, T(0, TP, z) @ RY(2*pi*k/10)), web(A, [(1.02, .15), (1.36, .1), (1.02, 2.6)], .04), A.pop()) for k in range(10)]; main_director(A, 0, TP+3.05, z, pi)
    a, b = (0, TP-.4, -46.6), (0, TP+2.2, -48.5); A.tube([a, b], .34, 18, 'grey'); [A.beam((s*.9, TP-.2, -45.8), (s*.35, TP+2.1, -48.4), .1, .22, 'grey') for s in (1, -1)]; y = TP+2.3; z = -48.6; A.lathe([(.4, y-.4), (.95, y-.05), (1.0, y), (1.0, y+1.15), (.92, y+1.26), (0, y+1.3)], 0, 0, z, 'y', 42, 'grey'); [A.ring(1.01, .02, 0, v, z, 'y', 42, 5, 'grey') for v in (y+.05, y+1.1)]; arm_rf(A, 0, y+.62, z, 4.2, .2); A.tube([(-.4, y+1.28, z), (-.4, y+2.0, z), (.4, y+2.0, z), (.4, y+1.28, z)], .02, 5, 'rail')


def SPAR(k): a = 2*pi*(k+.5)/8; return 6.1*math.sin(a), 32.9+(.55 if k % 2 else -.25), MZ+.6+6.1*math.cos(a)               # the tips of the spars at her mainmast's head, from ahead round by port
def mainmast(out):
    A = P('Mainmast'); A.crease = 38; out.append(A); H = 32.6; us.pole(A, (0, TP+2.1, MZ+.6), (0, H, MZ+.6), table([(16, .48), (26, .4), (H, .32)]), 24); z = MZ+.6; [A.tube([(0, y-.06, z), (0, y+.06, z)], .5-.0095*(y-17), 24, 'grey') for y in run_(TP+3.2, H-1.8, 1.9)]
    v = TP+2.4
    while v < H-1.6: A.tube([(-.2, v, z+.34), (-.2, v, z+.56), (.2, v, z+.56), (.2, v, z+.34)], .015, 4, 'rail'); v += .36
    p = rnd([(.6, z+.2), (1.3, z+.4), (1.3, z+1.5), (.7, z+1.9)], 1); deck_plate(A, mirror(p), 23.9, .08); lines_on(A, whole(p)+[p[0]], 23.9, every=.9); [A.rod((s*.3, 22.6, z+.3), (s*.8, 23.85, z+1.3), .04, 6, 'grey') for s in (1, -1)]; A.lathe([(.08, 23.9), (.08, 24.7), (.16, 24.76), (.16, 25.1), (0, 25.16)], 0, 0, z+1.5, 'y', 12, 'grey')
    y = H-1.2; A.lathe([(.34, -1.6), (.8, -.5), (.95, -.1), (.95, .1), (0, .12)], 0, y-.6, z, 'y', 28, 'grey'); p = [(1.2, z-1.5), (2.0, z-1.0), (2.0, z+1.0), (1.2, z+1.5)]; deck_plate(A, mirror(p), y-.45, .08); lines_on(A, whole(p)+[p[0]], y-.45, every=.9)
    b = lambda v: .492-.0109*(v-19); A.loft([[(b(v)*math.cos(2*pi*k/24), v, z+b(v)*math.sin(2*pi*k/24)) for k in range(24)] for v in (25.4, H-1.9)], 'black', caps=False); A.ring(b(25.4), .03, 0, 25.4, z, 'y', 24, 5, 'grey')
    # her aerials' spreader: eight spars like the ribs of a parasol, a wire laced round them, an insulator at each tip
    A.lathe([(.42, H-.62), (.46, H-.5), (.46, H-.2), (.34, H-.08), (0, H-.06)], 0, 0, z, 'y', 24, 'dark')
    for k in range(8):
        e = Vector(SPAR(k)); c = Vector((0, H-.35, z)); A.tube([tuple(c), tuple(c.lerp(e, .5)), tuple(e)], .06, 8, 'dark'); A.lathe([(.09, -.05), (.09, .05), (0, .05)], *c.lerp(e, .55), 'y', 8, 'dark'); A.rod((0, y-.42, z), tuple(c.lerp(e, .34)), .03, 5, 'dark') if k % 2 == 0 else None
        A.lathe([(0, -.2), (.055, -.14), (.035, -.06), (.06, 0), (.035, .06), (.055, .14), (0, .2)], *(e-Vector((0, .22, 0))), 'y', 8, 'glass'); [A.rod(tuple(c.lerp(e, t)), tuple(c.lerp(Vector(SPAR(k+1)), t)), .014, 4, 'rail') for t in (.55, .8)]
    us.pole(A, (0, H-.6, z), (0, 44.2, z-.2), table([(30, .19), (38, .12), (44.2, .05)]), 14); us.yard_on(A, 38.6, z-.1, 3.6, .06, (.35, .6, .85)); [A.lathe([(.13, 0), (.13, .22), (.05, .3), (0, .31)], 0, v, z+.12, 'y', 10, 'dark') for v in (35.0, 41.2)]; A.tube([(0, 26.6, z-.3), (0, 29.4, z-5.6)], .07, 8, 'grey'); A.rod((0, 30.6, z-.3), (0, 29.4, z-5.5), .014, 4, 'rail')


# ---- her boat deck, between the bridge and the funnel, and the boats on it ---------------------------------------------------------------------------------------------------
def steam_pinnace(p, x, y, z, L=12.0, B=2.7, H=1.45, yaw=0.0):
    """Her steam pinnace: a carvel hull with a raked stem and a counter, laid decks, the boiler's casing with its funnel, a cuddy before it and a cabin abaft, skylights, cowls, a towing post, rails."""
    n, m = 26, 8; T_ = [math.sin(pi/2*(-1+2*i/n)*.94)/math.sin(pi/2*.94) for i in range(n+1)]
    def at(t, u): a, b = max(0, t), max(0, -t); w = B/2*(1-.985*a**2.8)*(1-.42*b**3); return max(.02, w*math.sin(pi/2*min(1, 1.12*u))**lerp(.6, 1.35, a) if u else .03), lerp(.3*a**5+.42*b**3, H*(1+.26*a*a+.1*b*b), u**1.3), t*L/2-.07*L*(1-u)*a**4+.03*L*(1-u)*b**5
    with p.at(T(x, y, z) @ RY(yaw)):
        w = m+1
        for sg in (1, -1):
            p.add([(sg*a, b, c) for t in T_ for a, b, c in [at(t, j/m) for j in range(w)]], [((i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j) if sg > 0 else (i*w+j, (i+1)*w+j, (i+1)*w+j+1, i*w+j+1)) for i in range(n) for j in range(m)], 'grey')
            p.tube([(sg*at(t, 1)[0], at(t, 1)[1], at(t, 1)[2]) for t in T_], .055, 6, 'wood'); p.tube([(sg*(at(t, .82)[0]+.01), *at(t, .82)[1:]) for t in T_], .035, 5, 'wood'); [p.port(sg*(at(t, .72)[0]-.01), at(t, .72)[1], at(t, .72)[2], sg*pi/2, .1) for t in (-.62, -.46, .42, .56)]
            k = [(sg*(at(t, 1)[0]-.1), at(t, 1)[1], at(t, 1)[2]) for t in (-.9, -.74, -.58, -.42)]; [p.rod(a, (a[0], a[1]+.55, a[2]), .014, 5, 'rail') for a in k]; p.tube([(a[0], a[1]+.55, a[2]) for a in k], .012, 4, 'rail'); p.tube([(-at(-1, 1)[0], at(-1, 1)[1], at(-1, 1)[2]), (at(-1, 1)[0], at(-1, 1)[1], at(-1, 1)[2])], .05, 6, 'wood')
        q = [at(-1, j/m) for j in range(w)]; p.add([a for a in q]+[(-a, b, c) for a, b, c in q], [(j+1, j, w+j, w+j+1) for j in range(m)], 'grey'); p.add([(sg*at(t, 1)[0], at(t, 1)[1]-.03, at(t, 1)[2]) for t in T_ for sg in (1, -1)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n)], 'wood'); p.tube([(0, *at(1, u)[1:]) for u in (0, .3, .6, 1)], .05, 6, 'wood')
        def cas(a, b, k, h, top='grey'): f = [(at(t, 1)[0]*k, at(t, 1)[2]) for t in [lerp(a, b, i/5) for i in range(6)]]; p.prism(mirror(f), H*.96, H+h, 'grey', top=False); p.prism(mirror([(c+.04, e) for c, e in f]), H+h, H+h+.05, top); return f
        cas(-.72, -.3, .66, .62, 'wood'); cas(-.24, .3, .6, .5); cas(.4, .66, .56, .42, 'wood')
        for sg in (1, -1): [p.box(.03, .2, .3, sg*(at(t, 1)[0]*.66+.01), H+.38, at(t, 1)[2], .01, 'glass') for t in (-.64, -.52, -.4)]; p.lathe([(.07, 0), (.07, .4), (.13, .52), (.13, .64), (0, .6)], sg*.42, H+.5, -.05*L, 'y', 12, 'grey'); [p.lathe([(.1, 0), (.1, .06), (0, .08)], sg*.35, H+.55, e*L, 'y', 10, 'dark') for e in (0, .08)]
        p.lathe([(.24, H+.5), (.24, H+.62), (.19, H+.68), (.19, H+1.75), (.215, H+1.78), (.215, H+1.86), (.17, H+1.86), (.17, H+1.2)], 0, 0, .06*L, 'y', 20, 'grey'); p.box(.5, .12, .7, 0, H+.68, -.255*L, .03, 'wood'); p.box(.36, .12, .5, 0, H+.48, .265*L, .03, 'wood'); p.cyl(.07, .5, 0, H*1.2+.2, .41*L, 'y', 10, .01, 'wood'); p.cyl(.06, .42, 0, H+.2, -.43*L, 'y', 10, .01, 'wood'); p.handwheel(.24, 0, H+1.0, .175*L, ax='z', mat='wood'); p.cyl(.05, .55, 0, H+.72, .175*L, 'y', 8, .006, 'grey')
        p.beam((0, .3, -L/2+.1), (0, H*.8, -L/2-.02), .05, .5, 'wood'); p.tube([(0, .36, -.3*L), (0, .32, -.455*L)], .04, 6, 'dark'); [p.beam((0, .32, -L*.46), (.26*math.cos(e), .32+.26*math.sin(e), -L*.46), .1, .02, 'brass') for e in (.5, .5+2*pi/3, .5+4*pi/3)]
    return at


def lashings(p, x, y, z, L, B, H, top, yaw=0.0, at=(-.3, 0, .3)):
    """The red webbing that holds a boat down: a strap over her at each place, down either side to an eye in the deck."""
    with p.at(T(x, y, z) @ RY(yaw)):
        for e in at:
            c = e*L; q = [(-B*.56, .02), (-B*.53, H*.96), (-B*.3, top), (B*.3, top), (B*.53, H*.96), (B*.56, .02)]
            for a, b in zip(q, q[1:]): p.beam((a[0], a[1], c), (b[0], b[1], c), .1, .02, 'red')
            [(p.ring(.06, .018, k*B*.56, .06, c, 'x', 10, 5, 'dark'), p.box(.08, .16, .08, k*B*.555, .34, c, .015, 'dark')) for k in (-1, 1)]


BO = [(0, 10.15), (3.7, 10.15), (5.35, 8.9), (8.4, 8.9), (8.4, 17.2), (7.8, 19.4), (6.7, 20.7), (3.6, 20.7), (3.6, 18.95), (0, 18.95)]
def boats(out):
    B = P('Boat_Deck'); B.crease = 32; out.append(B); f = mirror(BO); B.prism(f, lambda x, z: U(x, z)-.06, BD-.12, 'grey', top=False, bottom=False); g = mirror([(x+(.16 if x > 4 else 0), z) for x, z in BO]); B.prism(g, BD-.12, BD, 'grey'); B.prism([(x*.985, z) for x, z in g], BD, BD+.016, 'wood', bottom=False); B.tube([(x, BD-.06, z) for x, z in g], .06, 6, 'grey', closed=True)
    for s in (1, -1):
        w = [p for p in BO if p[0] > 3.65]; e = S_(w, s); W = Line(e); G_ = lambda t: t if s > 0 else W.L-t; B.tube([(x*1.002, U(x, z)+.12, z) for x, z in e], .045, 5, 'grey')
        for k, t in enumerate(run_(.7, W.L-.5, 1.3)): B.push(W.frame(G_(t), 0, 0)); strap(B, .1, BD-FC(14)-.3, 0, (BD+FC(14))/2-.05, 0, .02); web(B, [(0, BD-.7), (.15, BD-.14), (0, BD-.14)], .035); B.pop(); B.push(W.frame(G_(t+.65), FC(14)+1.25, .02)); (B.port(0, 0, 0, 'z+', .15) if k % 3 else louvre(B, .8, .5)); B.pop()
        lines_on(B, S_([(x+.08, z) for x, z in BO[3:8] if x > 4], s), BD, every=1.2); [B.box(.5, .26, 1.0, s*x, BD+.13, z, .03, 'grey') for x, z in ((5.25, 10.9), (5.25, 18.6))]; B.stairs((s*3.0, U(3, 21)+.02, 21.3), (s*3.0, BD, 18.9), .6) if False else None; ladderway(B, s*5.0, 22.3 if False else 21.45, U(5, 21)+.02, 20.5, BD, .6) if False else B.rungs(s*8.5, U(8.5, 15)+.2, BD, 15.2, 'x+' if s > 0 else 'x-', .42, .33, .14)
        # the tall screen that keeps No.3's blast off her boats: from the deck's corner in to the funnel's house, stiffened inboard, two brows stowed on its face
        a, b = Vector((s*8.52, 0, 8.86)), Vector((s*6.16, 0, 4.7)); n = Vector((b.z-a.z, 0, a.x-b.x)).normalized(); n = n if n.x*s > 0 else -n; l = (b-a).length; top = lambda t: lerp(BD+1.05, 12.7, t); P_ = lambda t, y, o=0.0: tuple(a.lerp(b, t)+Vector((0, y, 0))+n*o)
        q = [P_(0, U(a.x, a.z)-.05), P_(1, U(b.x, b.z)-.05), P_(1, top(1)), P_(0, top(0))]; k = [tuple(Vector(v)-n*.05) for v in q]; F_ = [(0, 1, 2, 3), (7, 6, 5, 4), (3, 2, 6, 7), (0, 3, 7, 4), (1, 5, 6, 2)]; o_ = (Vector(q[1])-Vector(q[0])).cross(Vector(q[2])-Vector(q[1])).dot(n) > 0; B.add(q+k, F_ if o_ else [u[::-1] for u in F_], 'grey'); B.tube([P_(0, top(0), -.025), P_(1, top(1), -.025)], .05, 6, 'grey'); B.tube([P_(0, U(a.x, a.z), -.025), P_(0, top(0), -.025)], .05, 6, 'grey')
        for t in (.1, .3, .5, .7, .9): y = U(8, 7); B.beam(P_(t, y, -.12), P_(t, top(t)-.05, -.12), .06, .16, 'grey'); B.beam(P_(t, y, -1.0) if t < .8 else P_(t, y+1.6, -.12), P_(t, lerp(y, top(t), .72), -.1), .07, .1, 'grey')
        B.tube([P_(.0, 9.0, .01), P_(1, 9.35, .01)], .02, 4, 'grey'); ang = math.atan2(b.x-a.x, b.z-a.z)
        for y in (8.05, 9.1):
            c = P_(.5, y, .2); B.push(T(*c) @ RY(ang)); [B.beam((0, e, -1.95), (0, e, 1.95), .05, .09, 'grey') for e in (-.3, .3)]; [B.beam((0, -.3, v), (0, .3, v), .05, .05, 'grey') for v in run_(-1.85, 1.85, .3)]; [B.beam((s*-.2 if False else 0, -.36, v), (0, .36, v), .16, .05, 'dark') for v in (-1.2, 1.2)]; B.pop()
    A = P('Boats'); A.crease = 34; out.append(A); y = BD+.016
    x, z = 6.85, 15.0; fn.chocks(A, x, y, z, 11.4, 2.7, 1.45, 0, .5, grip=False); steam_pinnace(A, x, y+.5, z, 11.4); lashings(A, x, y, z, 11.4, 2.7, 1.95, 2.18, at=(-.36, -.26, .38))
    fn.chocks(A, -x, y, z, 11.4, 2.8, 1.5, 0, .5, grip=False); fn.motor_boat(A, -x, y+.5, z, 0, 11.4, 2.8, 1.5); lashings(A, -x, y, z, 11.4, 2.8, 2.0, 2.55, at=(-.36, -.2, .36))
    x, z = 3.45, 14.6
    for s in (1, -1): fn.chocks(A, s*x, y, z, 8.4, 2.5, 1.25, 0, .5, grip=False); fn.open_boat(A, s*x, y+.5, z, 8.4, 2.5, 1.25, 0, power=True, cover=True) if s > 0 else seabee(A, s*x, y+.5, z, 8.6, 2.5, 1.35); lashings(A, s*x, y, z, 8.4, 2.5, 1.85, 2.24 if s > 0 else 2.42, at=(-.32, 0, .3) if s > 0 else (-.34, -.16))
    for s in (1, -1): x, z = 8.3, 33.4; v = U(x, z); fn.chocks(A, s*x, v, z, 9.0, 2.35, .95, 0, .5); fn.open_boat(A, s*x, v+.5, z, 9.0, 2.35, .95, 0, oars=True)          # the cutters abreast her conning tower
    # their derrick, stepped at the back of the pagoda and topped to a post on the funnel's fore platform
    a, b = Vector((0, 11.5, 22.15)), Vector((0, 23.4, 11.2)); A.box(.86, .5, .62, 0, 11.22, 22.5, .04, 'grey'); [A.beam((s*.36, 11.1, 22.2), (s*.36, 11.75, 22.1), .1, .5, 'grey') for s in (1, -1)]; A.cyl(.09, .95, 0, 11.5, 22.15, 'x', 12, .01, 'dark'); A.lathe([(.4, 11.0), (.46, 11.05), (.46, 11.42), (.4, 11.47)], 0, 0, 22.95, 'y', 26, 'grey'); A.tube([tuple(a), tuple(a.lerp(b, .5)), tuple(b)], .26, 18, 'grey'); [A.tube([tuple(a.lerp(b, t)), tuple(a.lerp(b, t+.01))], .29, 18, 'grey') for t in run_(.06, .97, .11)]; A.lathe([(.05, 0), (.16, .1), (.16, .3), (0, .34)], *tuple(b-Vector((0, .1, 0))), 'y', 14, 'dark')
    [A.rod((s*.5, kb.LG-.12, 23.35), tuple(b), .018, 4, 'rail') for s in (1, -1)]; [A.rod((s*.14, b.y-.1, b.z), (s*.14, 15.2, b.z), .013, 4, 'rail') for s in (1, -1)]; fn.hook(A, 0, 15.0, b.z); fn.wire_reel(A, 2.0, U(2, 21), 22.0, 0) if False else None


def rigging(out):
    w = P('Rigging'); out.append(w); z = MZ+.6; y = 32.2
    def aerial(A, B, sag=1.0, n=14, ins=(.05, .95)):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .013, 4, 'rail')
        for t in ins: c = pt(t); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.055, -.22), (.035, -.12), (.055, -.03), (.035, .05), (.055, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
    for s in (1, -1):
        for t, k in ((.97, 1), (.66, 0)): aerial((s*lerp(3.55, 9.8, t), kb.YD+1.0, lerp(27.0, 20.5, t)), (s*SPAR(k)[0], SPAR(k)[1]-.4, SPAR(k)[2]), 1.0)
        for t in (.3, .45, .6, .75, .9): w.rod((s*lerp(3.55, 9.8, t), kb.YD-.15, lerp(27.0, 20.5, t)), (s*(5.9+2.3*t), kb.WK+.1, 21.0), .009, 3, 'rail')
        w.rod((s*.3, 30.6, z), (s*4.5, TP+1.0, -39.6), .016, 4, 'rail'); w.rod((s*.3, 30.6, z), (s*9.4, U(9.4, -48), -48.0), .016, 4, 'rail'); w.rod((s*.05, 43.4, z-.2), SPAR(1 if s > 0 else 6), .012, 4, 'rail'); [w.rod((s*SPAR(k)[0], SPAR(k)[1]-.4, SPAR(k)[2]), (s*x_, TP+1.0, z_), .01, 4, 'rail') for k, x_, z_ in ((0, .8, -37.7), (1, 1.5, -37.7), (2, 4.4, -42.0), (3, 1.9, -47.0))]
        for t, k, u, foot in ((.97, 1, .3, (s*2.2, FTP-2.6, FZ+2.6)), (.97, 1, .36, (s*2.4, FTP-2.6, FZ+1.6)), (.66, 0, .72, (s*1.9, TP+1.0, -37.7)), (.66, 0, .8, (s*2.2, TP+1.0, -37.7))): a, b = Vector((s*lerp(3.55, 9.8, t), kb.YD+1.0, lerp(27.0, 20.5, t))), Vector((s*SPAR(k)[0], SPAR(k)[1]-.4, SPAR(k)[2])); w.rod(tuple(a.lerp(b, u)-Vector((0, 4*u*(1-u), 0))), foot, .01, 4, 'rail')
        aerial((s*SPAR(3)[0], SPAR(3)[1]-.4, SPAR(3)[2]), (s*.05, 12.1, -107.72), .8)                # over the scout on her catapult, to the head of the staff
        w.rod((s*1.9, FTP-1.0, FZ+1.6), (s*3.4, P2+.95, 8.6), .012, 4, 'rail')
    b = 15.2; w.tube([(0, lerp(43.6, 12.16, t)-4.6*t*(1-t), lerp(z-.2, -107.74, t)) for t in (0, .25, .5, .75, 1)], .012, 4, 'rail'); w.tube([(0, lerp(kb.FT_+8.4, b, t)-3.8*t*(1-t), lerp(26.9, 106.4, t)) for t in (0, .25, .5, .75, 1)], .012, 4, 'rail')
