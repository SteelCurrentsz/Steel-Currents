"""Steel Currents: Naval Battles. The battleship Ise as she was from her rebuilding of 1935-37 until her conversion of 1943:
twelve 36 cm in six twins, two forward, two together abaft her funnel, two aft; sixteen 14 cm in casemates, four twin 12.7 cm
and ten twin 25 mm; the pagoda (ise_bridge.py), one funnel with its lamps and light guns round it on lattice legs, her after
control in its great plated trunk with the mainmast rising out of it, and her aeroplanes' catapult at her starboard quarter.

What battleships of her navy had alike is read out of fuso42.py with her own places put in; her hull stands on ise_lines.py.
Her bridge, funnel, after control, mast and boats are hers, off photographs of her and her sister of 1937 to 1942 and off
pictures of detailed models of the two; sizes no figure gives are the game's own reading of them. Metres: x to port, z ahead
of her middle, y over her waterline."""
import os, re, types
import ise_bridge as kb, mutsu_bridge as mb
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fuso42.py'); _s = open(_p).read()
def _r(a, b, n=1):
    global _s; assert _s.count(a) == n, (_s.count(a), a); _s = _s.replace(a, b)
NUM = r'(?<![\w.])-?\d+\.\d+|(?<![\w.])-?\d\d+(?![\w.])'
def _shift(name, f):
    global _s; i = _s.index(f'\ndef {name}('); j = _s.index('\n\n\n', i+5); _s = _s[:i]+re.sub(NUM, lambda m: (lambda v: m[0] if f(v) == v else f'{f(v):.2f}')(float(m[0])), _s[i:j])+_s[j:]
def way(*pts): return lambda v: v if not pts[0][0] <= v <= pts[-1][0] else next(b+(d-b)*(v-a)/(c-a) for (a, b), (c, d) in zip(pts, pts[1:]) if a <= v <= c)
_r('from fuso_lines import', 'from ise_lines import'); _r('TT = [(56.2, 7.6), (43.5, 11.1), (6.6, 7.7), (-24.8, 9.3), (-53.5, 7.6), (-66.4, 4.5)]', 'TT = [(60.6, 8.05), (47.8, 11.1), (-10.2, 9.1), (-22.7, 6.05), (-53.4, 8.85), (-65.9, 6.05)]')
_s = re.sub(r'\nC1 = \[.*', '\nC1 = [(8.9, 56.4), (10.4, 49.4), (11.5, 42.2), (12.15, 34.9), (12.5, 27.4), (12.65, 19.6), (12.6, 10.8), (11.7, 3.8)]; CY = 4.42', _s, count=1); _s = re.sub(r'\nXW = \[.*', '\nXW = [10.15, 11.65, 12.75, 13.4, 13.75, 13.9, 13.85, 12.95]', _s, count=1)
_r("(('t36', 't36a', 't36a', 't36a', 't36a', 't36')[i]", "('t36'"); _r('0 if i < 3 else pi)', '0 if i < 2 else pi)'); _r('sg*(.52 if i < 5 else 2.65)', 'sg*(.3 if i < 6 else 2.85)'); _r("('c15', f'Casemate", "('c14', f'Casemate"); _r('HAG = [(7.9, HA, 26.5), (4.25, PA, -46.4)]', 'HAG = [(5.0, 12.95, 31.2), (10.95, 7.95, 22.7)]')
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
             ("(75.6, 83, 90, -52, -60, -68, -78, -88)", "(77, 85, 91, -18, -30, -44, -58, -70, -80, -92)"), ("(-58, -40, -19, 8, 21, 36, 55, 79, 93)", "(-74, -36, -8, 12.6, 38, 80, 95)"), ("(7.4, 8.4, 9.69, 11.2, 12.8, 14.3, 15.8, 17.2, 18.2)", "(7.0, 7.95, 9.2, 10.7, 12.2, 13.6, 15.0, 16.4, 17.3)"), ("one_anchor(F, sg, 92.4, 5.7); one_anchor(F, sg, 88.0, 5.6, 1.05)", "one_anchor(F, sg, 94.4, 5.7); one_anchor(F, sg, 90.0, 5.6, 1.05)"), ("z = 95.6; e = ME(z)", "z = 97.4; e = ME(z)"), ("bilge_keel(K, L, -36, 32, y=lambda z: -7.55", "bilge_keel(K, L, -34, 32, y=lambda z: -7.05"),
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
TP = 16.9                                                                              # the platform on her after trunk
A2 = [(kb.G1[0], kb.GP, kb.G1[1], .9), (kb.G2[0], kb.LG, kb.G2[1], 2.2), (4.0, P1, 6.7, 1.3), (4.9, P1, -2.6, 1.75), (3.15, TP, -39.2, 1.2)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, v, z, a) in enumerate(A2): SEATS.append(('aa25d', f'Twin25_{s}{i+1}', sg*x, v+.04, z, sg*a))
SHEET = {'main': ['t36'], 'sec': ['c14'], 'aa': [
    ('h127t', '12.7 cm Type 89', 127, 4.0, 6200, 'ha', (-.14, 1.57), ['Her four twin 12.7 cm Type 89, two a side: on the house at the foot of her pagoda, and on', 'sponsons abaft it.'], 'dp'),
    ('aa25d', '25 mm Type 96 twin', 25, .16, 3000, 'aa25d', (-.175, 1.396), ['Her ten twin 25 mm Type 96: two pairs in her pagoda, two pairs round her funnel, and a pair on', 'her after control.'])]}
FIT = dict(seed=17, dense=1.3, bridges=('Lower_Bridge', 'Compass_Bridge', 'Bridge_Wings', 'Gun_Platform', 'Lamp_Deck', 'Fighting_Bridge', 'Lookout_Deck', 'Yard_Deck', 'Foretop'))
VIEWS = {'bow': ((-72, 28, 168), (0, 9, 32), 32), 'quarter': ((78, 32, -168), (0, 7, -32), 32), 'port': ((282, 18, 0), (0, 14, 0), 45), 'stbd': ((-282, 18, 0), (0, 14, 0), 45), 'top': ((0, 300, 0), (0, 0, .01), 43), 'tower': ((-38, 28, 80), (0, 22, 30), 44), 'toweraft': ((36, 36, -8), (0, 22, 22), 48), 'foot': ((-24, 16, 58), (-4, 10, 30), 48),
         'funnel': ((34, 27, 22), (0, 15, 2), 46), 'funnela': ((-30, 28, -20), (0, 16, 2), 46), 'after': ((30, 26, -24), (0, 14, -42), 46), 'aftb': ((-26, 24, -62), (0, 14, -43), 44), 'boats': ((26, 30, 30), (0, 9, 14), 48), 'mid': ((90, 15, -6), (0, 12, -6), 30), 'turrets': ((26, 24, 100), (0, 9, 56), 42), 'gunaft': ((24, 26, -96), (0, 9, -58), 46), 'cas': ((40, 9, 60), (12, 5, 36), 40), 'casa': ((38, 13, -14), (11, 6, 6), 44),
         'quarterdeck': ((-32, 26, -122), (0, 5, -80), 44), 'stern': ((28, 13, -136), (0, 3, -98), 38), 'under': ((-44, -16, -130), (0, -5, -86), 34), 'ahead': ((0, 16, 190), (0, 18, 30), 20), 'fcsl': ((28, 24, 122), (0, 7, 78), 44)}
LAMPS = []


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=34); H.crease = 40; out.append(H); dk(top, lambda z: 'wood'); dk(low, lambda z: 'wood' if z < -12.9 else 'grey')
    dk([(x, FC(z)+.0, z) for x, z in D1C], lambda z: 'wood'); LAMPS.clear()
    for f in (underwater, on_side, casemates, forecastle, waist, kb.tower, sponsons, funnel, after_house, after_control, mainmast, boats, catapult, quarterdeck, rigging): f(out)
    for s in (1, -1): x, z = kb.SL; LAMPS.append(('sl_jpn60', s*x, kb.SD+.86, z, s))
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
L1 = [(0, -4.5), (4.2, -4.5), (5.9, -4.1), (6.7, -2.9), (6.5, -1.5), (5.3, -.6), (4.6, .6), (4.4, 2.2), (4.4, 4.4), (4.7, 5.2), (5.5, 6.0), (5.6, 7.6), (4.7, 8.6), (3.4, 9.4), (2.8, 10.1), (0, 10.1)]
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
    G = P('Funnel_Platforms'); G.crease = 32; out.append(G); o = rnd(L1, 1); mb.deckp(G, o, P1, .12, .62)
    for z0, z1, x0 in ((6.9, 9.4, 2.35), (-3.4, -1.0, 2.6)):
        _m.lattice(G, -x0, x0, z0, z1, HT, P1-.12, r=.075, n=3)
        for s in (1, -1): [G.beam((s*x0, P1-.3, z), (s*(5.2 if z < 0 else 4.9), P1-.2, z), .1, .34, 'grey') for z in (z0, z1)]; G.tube([(s*x0, HT+2.2, (z0+z1)/2), (s*(5.8 if z0 < 0 else 5.0), P1-.15, (z0+z1)/2-(.4 if z0 < 0 else 0))], .16, 14, 'grey')
    mb.under(G, o, P1, .55, 2.8, 1.15, .5, (.8,))
    for s in (1, -1):
        w = [p for p in o if p[0] > 3.0]; screen(G, S_(w, s), P1-.1, P1+1.05, .9, plates=True); [(G.beam((s*3.3, HT, z), (s*3.5, P1-.1, z), .16, .3, 'grey')) for z in (1.2, 5.0)]
        for x, z in ((4.0, 6.7), (4.9, -2.6)): G.lathe([(.9, 0), (.9, .05), (.8, .06), (0, .06)], s*x, P1-.02, z, 'y', 30, 'grey')
        x, z = 4.75, 3.1; G.lathe([(.5, P1-1.5), (1.3, P1-.2), (1.36, P1), (1.36, P1+1.5), (1.42, P1+1.54), (1.42, P1+1.6), (0, P1+1.6)], s*x, 0, z, 'y', 44, 'grey'); [G.ring(1.375, .02, s*x, v, z, 'y', 44, 5, 'grey') for v in (P1+.05, P1+.8)]; tb.lamp_sight(G, s*x, P1+1.6, z, s*1.5); lines_on(G, ring_of(s*x, z, 1.3, *((-1.2, pi+1.2) if s > 0 else (pi-1.2, 2*pi+1.2)), 20), P1+1.6, h=.85, wires=2, every=.9)
        for x, z, a in ((3.4, 8.7, .4), (5.6, -1.4, 1.2), (3.2, -4.0, 3.1)): G.locker(s*x, P1, z, .8, .7, .45, s*a, 'grey')
        G.rungs(s*2.62, HT+.1, P1+.1, -3.45, 'z-', .42, .33, .14); G.rungs(s*2.36, HT+.1, P1+.1, 9.45, 'z+', .42, .33, .14)
        # her four great searchlights: on wings of a second storey, two before the pipe, two abaft it
        for z, d in ((8.0, 1), (-2.2, -1)):
            q = rnd([(1.0, z-d*1.5), (2.9, z-d*1.5), (3.6, z-d*.6), (3.6, z+d*.7), (2.8, z+d*1.45), (1.0, z+d*1.5)], 1); f = S_(q, s) if d > 0 else S_(q[::-1], s); G.prism(f, P2-.1, P2-.002, 'grey', top=False); G.prism(f, P2-.002, P2, 'deck', bottom=False); G.tube([(a, P2-.05, b) for a, b in f], .055, 6, 'grey', closed=True); lines_on(G, S_([p for p in (q if d > 0 else q[::-1]) if p[0] > 1.2], s), P2, every=.9)
            for a, b in ((3.2, z-d*1.0), (3.2, z+d*1.0), (1.3, z+d*1.2)): G.tube([(s*a, P1, b), (s*a, P2-.1, b)], .08, 9, 'grey'); G.lathe([(.18, 0), (.18, .04), (.1, .1)], s*a, P1, b, 'y', 12, 'grey')
            G.rod((s*3.2, P1+.2, z-d*1.0), (s*3.2, P2-.3, z+d*1.0), .035, 6, 'grey'); G.rod((s*3.2, P2-.3, z-d*1.0), (s*3.2, P1+.2, z+d*1.0), .035, 6, 'grey')
            x = 2.35; G.lathe([(.78, 0), (.78, .1), (.6, .18), (.6, .4), (.76, .48), (.76, .56), (0, .56)], s*x, P2, z, 'y', 36, 'grey'); LAMPS.append(('sl_jpn110', s*x, P2+.56, z, s)); G.rungs(s*1.5, P1+.1, P2+.1, z+d*1.52, 'z+' if d > 0 else 'z-', .4, .33, .1)
    for z in (9.5, -3.7): lines_on(G, [(-1.0, z), (1.0, z)] if z > 0 else [(1.0, z), (-1.0, z)], P2, every=.9) if False else None
    lines_on(G, [(-2.7, 10.0), (2.7, 10.0)], P1, every=1.0); lines_on(G, [(3.0, -4.42), (-3.0, -4.42)], P1, every=1.0)


# ---- her after control: the house at its foot, the plated trunk, what stands on it --------------------------------------------------------------------------------------
HB = 8.55
B0 = [(4.3, -50.2), (5.0, -48.6), (5.4, -45.0), (5.2, -40.0), (4.6, -37.4), (3.6, -36.6)]
def after_house(out):
    A = P('After_House'); A.crease = 32; out.append(A); barbette(A, 4, MD(0, -53.4)); f = mirror(B0); A.prism(f, lambda x, z: U(x, z)-.06, HB-.05, 'grey', top=False, bottom=False); deck_plate(A, mirror([(x+.1, z) for x, z in B0]), HB, .1); [A.tube([(x*1.004, y, -44+(z+44)*1.004) for x, z in f], .04, 5, 'grey', closed=True) for y in (MD(5, -44)+.16, HB-.45)]
    for a, b in zip(B0, B0[1:]): lit(A, a, b, MD(5, -44)+1.7, 1.4); 
    doors(A, B0[2], B0[3], MD(5, -42)+.16, (.3, .75), .74, 1.65); wall_gear(A, B0[2], B0[3], MD(5, -42)+.1, HB-.5, [(.3, .14), (.75, .14)], random.Random(5)); lit(A, B0[2], B0[3], HB-.75 if False else 7.7, 1.4)
    for s in (1, -1): lines_on(A, S_([(x-.05, z) for x, z in B0], s), HB, every=1.3); A.stairs((s*6.6, MD(6.6, -47), -49.2), (s*5.2, HB, -46.4), .7) if False else A.rungs(s*5.38, MD(5.4, -44)+.2, HB+.1, -43.6, 'x+' if s > 0 else 'x-', .42, .33, .14); mushroom(A, s*4.4, HB, -48.2, .38, 1.1); mushroom(A, s*4.2, HB, -46.2, .34, .95); hatch(A, s*3.6, HB, -47.6, .85, 1.2) if False else None; A.locker(s*4.5, HB, -41.4, 1.1, .85, .5, s*pi/2, 'grey')


TK = [(0, -47.5), (1.2, -47.4), (2.2, -46.2), (3.1, -43.6), (3.95, -41.4), (4.05, -38.4), (3.3, -37.7), (0, -37.6)]
TF = [(0, -45.8), (2.6, -45.8), (3.2, -44.6), (4.4, -42.2), (4.6, -40.2), (4.45, -38.2), (3.9, -37.6), (0, -37.6)]
HD_ = (3.55, -45.4)                                                                    # her after high-angle directors
MZ = -42.7
def after_director(A, s):
    """One of her two after high-angle directors on its coned stand."""
    x, z = HD_; A.lathe([(.5, TP-2.3), (1.25, TP-.5), (1.36, TP-.1), (1.36, TP+.5), (1.42, TP+.56), (1.42, TP+.64), (0, TP+.64)], s*x, 0, z, 'y', 46, 'grey'); [(pu(A, T(s*x, TP, z) @ RY(2*pi*k/10)), web(A, [(1.36, -.08), (1.6, .56), (1.36, .56)], .035), A.pop()) for k in range(10)]; ha_director(A, s*x, TP+.62, z, s*2.2); A.beam((s*1.6, TP-1.6, z+.2), (s*(x-.7), TP-1.4, z), .3, .5, 'grey')


def after_control(out):
    """The trunk is one broad curve of plate, open in front above the men's shoulders, on it a platform for two light guns with a director at either corner; behind, a small shut bridge hung out over No.5; over all her after main director and a rangefinder on a stalk."""
    A = P('After_Control'); A.crease = 32; out.append(A); o = [TK[0]]+rnd(TK, 2)[1:-1]+[TK[-1]]; m = mirror(o); r = lambda k, y, zc=-42.4: [(x*k, y, zc+(z-zc)*k) for x, z in m]; yb = 14.9
    A.loft([r(1.1, HB-.05), r(1.0, 12.0), r(.94, yb)], 'grey', caps=False); [A.tube(r(k, y), t, 5, 'grey', closed=True) for k, y, t in ((1.105, HB+.12, .05), (1.053, 10.3, .024), (1.004, 12.0, .024), (.965, 13.6, .024), (.943, yb, .045))]; A.prism([(x*.95, -42.4+(z+42.4)*.95) for x, z in m], 13.7, 13.78, 'deck')
    Q = Line([(a[0], a[2]) for a in r(1.053, 0)]+[(r(1.053, 0)[0][0], r(1.053, 0)[0][2])])
    for t in run_(.3, Q.L-.2, 1.35):
        x, z = Q.at(t); a = lambda k: (x/1.053*k, -42.4+(z+42.4)/1.053*k); A.tube([(a(1.103)[0], HB, a(1.103)[1]), (a(1.004)[0], 12.0, a(1.004)[1]), (a(.944)[0], yb, a(.944)[1])], .02, 4, 'grey')
    for i, t in enumerate(run_(1.0, Q.L-.6, 1.8)): A.push(Q.frame(t if False else Q.L-t, 10.6 if i % 2 else 9.7, .03) if False else Q.frame(t, 10.7 if i % 2 else 12.4, -.02 if i % 2 == 0 else .02)); A.port(0, 0, .02, 'z+', .16); A.pop()
    c = [(1.6, -45.6), (2.5, -44.4), (2.5, -40.2), (1.8, -39.6)]; A.prism(mirror(c), 13.7, TP-.1, 'grey', top=False, bottom=False); [doors(A, c[1], c[2], 13.84, (.55,), .64, 1.6)]
    q = [TF[0]]+rnd(TF, 1)[1:-1]+[TF[-1]]; mb.deckp(A, q, TP, .12, .62); mb.under(A, q, TP, .55, -41.8, 1.1, .5, ()); lines_on(A, S_([p for p in q if p[1] > -44.2], 1), TP, every=.95); lines_on(A, S_([p for p in q if p[1] > -44.2], -1), TP, every=.95)
    for s in (1, -1):
        a, b = Vector((s*5.3, U(5.3, -36.2), -36.0)), Vector((s*3.75, TP-.1, -38.5)); A.tube([tuple(a), tuple(b)], .36, 20, 'grey'); A.lathe([(.7, 0), (.7, .06), (.5, .2), (.4, .5)], a.x, a.y, a.z, 'y', 24, 'grey'); [A.tube([tuple(a.lerp(b, t)), tuple(a.lerp(b, t+.012))], .38, 20, 'grey') for t in run_(.1, .95, .14)]        # the two legs at her fore corners
        after_director(A, s)
        x, z = 3.15, -39.2; A.lathe([(.9, 0), (.9, .05), (.8, .06), (0, .06)], s*x, TP-.02, z, 'y', 30, 'grey'); A.locker(s*1.9, TP, -38.2, .9, .75, .45, 0, 'grey'); A.locker(s*3.9, TP, -41.4, .8, .7, .45, s*pi/2, 'grey'); big_glasses(A, s*3.6, TP, -43.0, s*1.7, .12); A.stairs((s*2.9, 13.78, -40.0), (s*2.9, TP, -42.0), .55) if s > 0 else None
    # the room on it at the mast's foot; the small shut bridge astern
    c = rnd([(1.3, -45.2), (1.9, -44.4), (1.9, -41.6), (1.4, -41.0)], 1); f = mirror(c); A.prism(f, TP, TP+2.2, 'grey', bottom=False); [A.tube([(x*1.005, y, -43+(z+43)*1.005) for x, z in f], .03, 5, 'grey', closed=True) for y in (TP+.08, TP+2.16)]; lit(A, (1.9, -44.4), (1.9, -41.6), TP+1.55, 1.1); doors(A, (1.9, -44.4), (1.9, -41.6), TP+.06, (.7,), .6, 1.5, sides=(1,)); lines_on(A, whole(c)+[c[0]], TP+2.2, every=.95)
    w = [(1.9, -46.4), (2.2, -46.9), (2.2, -48.1), (1.5, -48.9), (0, -49.0)]; f = whole(w); y0 = 13.0; k = lambda q_, y: [(x*q_, y, -47.4+(z+47.4)*q_) for x, z in mirror([(1.9, -46.4)]+w[1:])]; A.loft([k(.45, y0-1.3), k(1, y0), k(1, y0+1.15)], 'grey', caps=False); A.prism([(x, z) for x, _, z in k(1, 0)], y0+.0, y0+.05, 'deck'); L_ = Line(f); framed(A, L_, y0+1.15, .6, .55, visor=.15, wipe=2); A.wall(f, y0+1.75, y0+2.15, .05); f2 = [(x, z) for x, _, z in k(1.05, 0)]; A.prism(f2, y0+2.15, y0+2.25, 'grey'); A.tube([(x, y0+2.2, z) for x, z in f2], .045, 5, 'grey', closed=True)
    A.prism(mirror([(1.6, -47.0), (1.6, -45.6)]), y0-1.0, TP-.1, 'grey', top=False, bottom=False); [A.side([(-49.0, TP-1.6), (-45.4, TP-.2), (-45.4, TP-2.2), (-47.0, TP-3.4)], .06, s*1.2, [[(-46.0-.75*j+.2*math.cos(a), TP-1.15-.42*j+.2*math.sin(a)) for a in [2*pi*i/14 for i in range(14)]] for j in range(3)], mat='grey') for s in (1, -1)] if False else None
    # her after main director on its ribbed stand, her after rangefinder on a stalk that rakes out over the bridge
    z = -45.2; A.lathe([(1.35, TP), (1.35, TP+.1), (1.05, TP+.25), (.95, TP+2.7), (1.35, TP+2.95), (1.35, TP+3.05), (0, TP+3.05)], 0, 0, z, 'y', 44, 'grey'); [(pu(A, T(0, TP, z) @ RY(2*pi*k/10)), web(A, [(1.02, .15), (1.36, .1), (1.02, 2.6)], .04), A.pop()) for k in range(10)]; main_director(A, 0, TP+3.05, z, pi)
    a, b = (0, TP-.4, -46.6), (0, TP+2.2, -48.5); A.tube([a, b], .34, 18, 'grey'); [A.beam((s*.9, TP-.2, -45.8), (s*.35, TP+2.1, -48.4), .1, .22, 'grey') for s in (1, -1)]; y = TP+2.3; z = -48.6; A.lathe([(.4, y-.4), (.95, y-.05), (1.0, y), (1.0, y+1.15), (.92, y+1.26), (0, y+1.3)], 0, 0, z, 'y', 42, 'grey'); [A.ring(1.01, .02, 0, v, z, 'y', 42, 5, 'grey') for v in (y+.05, y+1.1)]; arm_rf(A, 0, y+.62, z, 4.2, .2); A.tube([(-.4, y+1.28, z), (-.4, y+2.0, z), (.4, y+2.0, z), (.4, y+1.28, z)], .02, 5, 'rail')


def mainmast(out):
    A = P('Mainmast'); A.crease = 38; out.append(A); H = 32.6; us.pole(A, (0, TP+2.1, MZ+.6), (0, H, MZ+.6), table([(16, .48), (26, .4), (H, .32)]), 24); z = MZ+.6; [A.tube([(0, y-.06, z), (0, y+.06, z)], .5-.0095*(y-17), 24, 'grey') for y in run_(TP+3.2, H-1.8, 1.9)]
    v = TP+2.4
    while v < H-1.6: A.tube([(-.2, v, z+.34), (-.2, v, z+.56), (.2, v, z+.56), (.2, v, z+.34)], .015, 4, 'rail'); v += .36
    p = rnd([(.6, z+.2), (1.3, z+.4), (1.3, z+1.5), (.7, z+1.9)], 1); deck_plate(A, mirror(p), 23.9, .08); lines_on(A, whole(p)+[p[0]], 23.9, every=.9); [A.rod((s*.3, 22.6, z+.3), (s*.8, 23.85, z+1.3), .04, 6, 'grey') for s in (1, -1)]; A.lathe([(.08, 23.9), (.08, 24.7), (.16, 24.76), (.16, 25.1), (0, 25.16)], 0, 0, z+1.5, 'y', 12, 'grey')
    y = H-1.2; A.lathe([(.34, -1.6), (.8, -.5), (.95, -.1), (.95, .1), (0, .12)], 0, y-.6, z, 'y', 28, 'grey'); p = [(1.2, z-1.5), (2.0, z-1.0), (2.0, z+1.0), (1.2, z+1.5)]; deck_plate(A, mirror(p), y-.45, .08); lines_on(A, whole(p)+[p[0]], y-.45, every=.9)
    for s in (1, -1):
        A.lathe([(0, 0), (.13, 0), (.11, 5.0), (.05, 9.0), (0, 9.0)], 0, y+.9, z, 'x' if s > 0 else '-x', 14, 'grey'); [A.rod((s*x, y+.85, z), (s*min(1.9, x*.6), y-.45, z), .045, 6, 'grey') for x in (2.0, 3.6, 5.2)]; [A.lathe([(.03, 0), (.065, -.05), (.065, -.14), (0, -.19)], s*x, y+.8, z, 'y', 8, 'dark') for x in (3.2, 4.6, 6.0, 7.4, 8.6)]
        for a in (.9, -.9): A.rod((s*1.6, y-.4, z+a), (s*3.4, y+.85, z), .035, 5, 'grey')
    us.pole(A, (0, H-.6, z), (0, 44.2, z-.2), table([(30, .19), (38, .12), (44.2, .05)]), 14); us.yard_on(A, 38.6, z-.1, 3.6, .06, (.35, .6, .85)); [A.lathe([(.13, 0), (.13, .22), (.05, .3), (0, .31)], 0, v, z+.12, 'y', 10, 'dark') for v in (35.0, 41.2)]; A.tube([(0, 26.6, z-.3), (0, 29.4, z-5.6)], .07, 8, 'grey'); A.rod((0, 30.6, z-.3), (0, 29.4, z-5.5), .014, 4, 'rail')


# ---- her boats, on beams between the bridge and the funnel ---------------------------------------------------------------------------------------------------------------
def boats(out):
    A = P('Boats'); A.crease = 34; out.append(A); yb = 9.9
    for z in (11.8, 14.8, 17.8, 20.8):                                                   # the beams they lie on, on posts from the deck
        for s in (1, -1): A.beam((0, yb-.22, z), (s*8.6, yb-.22, z), .16, .3, 'grey'); [(A.beam((s*x, U(x, z)-.04, z), (s*x, yb-.35, z), .16, .16, 'grey'), A.lathe([(.24, 0), (.24, .05), (.12, .1)], s*x, U(x, z), z, 'y', 12, 'grey')) for x in (2.2, 5.4, 8.4)]
    for s in (1, -1):
        for x in (1.0, 3.2, 5.4, 7.6): A.beam((s*x, yb-.04, 11.2), (s*x, yb-.04, 21.4), .12, .1, 'grey')
        x, z, a = 3.6, 16.4, s*.03; fn.chocks(A, s*x, yb, z, 11.6, 2.9, 1.5, a, .5); (fn.motor_boat(A, s*x, yb+.5, z, a, 11.6, 2.9, 1.5) if s > 0 else seabee(A, s*x, yb+.5, z, 11.4, 2.8, 1.5))
        x, z, a = 6.9, 15.6, s*.05; fn.chocks(A, s*x, yb, z, 10.4, 2.5, 1.05, a, .5); fn.open_boat(A, s*x, yb+.5, z, 10.4, 2.5, 1.05, a, power=s < 0, oars=s > 0, nested=(7.2, 1.7, .7) if s > 0 else None)
        x, z, a = 7.6, 38.4 if False else 37.4, s*.22 if False else 0; v = U(x, z)
        # the cutters abreast her conning tower, one over the other on a crutch
        x, z = 8.3, 33.4; v = U(x, z); fn.chocks(A, s*x, v, z, 9.0, 2.35, .95, 0, .5); fn.open_boat(A, s*x, v+.5, z, 9.0, 2.35, .95, 0, oars=True); x, z = 9.6, 7.2 if False else 4.4; x = 8.4; v = U(x, z); fn.chocks(A, s*x, v, z, 8.6, 2.2, .9, 0, .5); fn.open_boat(A, s*x, v+.5, z, 8.6, 2.2, .9, 0)
        lines_on(A, S_([(9.0, 11.6), (9.0, 21.2)], s), yb, every=1.4) if False else None
    # their derrick, stepped at the back of the pagoda and topped to a post on the funnel's fore platform
    a, b = Vector((0, 11.4, 22.2)), Vector((0, 23.6, 8.4)); A.lathe([(.62, U(0, 22.4)), (.62, U(0, 22.4)+.1), (.42, U(0, 22.4)+.3), (.38, 11.2), (.55, 11.3), (.55, 11.6), (0, 11.62)], 0, 0, 22.4, 'y', 24, 'grey'); A.tube([tuple(a), tuple(a.lerp(b, .5)), tuple(b)], .26, 18, 'grey'); [A.tube([tuple(a.lerp(b, t)), tuple(a.lerp(b, t+.01))], .29, 18, 'grey') for t in run_(.06, .97, .11)]; A.lathe([(.05, 0), (.16, .1), (.16, .3), (0, .34)], *tuple(b-Vector((0, .1, 0))), 'y', 14, 'dark')
    [A.rod((s*.5, kb.LG-.4, 23.6), tuple(b), .018, 4, 'rail') for s in (1, -1)]; [A.rod((s*.14, b.y-.1, b.z), (s*.14, 15.2, b.z), .013, 4, 'rail') for s in (1, -1)]; fn.hook(A, 0, 15.0, b.z); fn.wire_reel(A, 2.0, U(2, 21), 22.0, 0) if False else None


def rigging(out):
    w = P('Rigging'); out.append(w); z = MZ+.6; y = 32.2
    def aerial(A, B, sag=1.0, n=14, ins=(.05, .95)):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .013, 4, 'rail')
        for t in ins: c = pt(t); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.055, -.22), (.035, -.12), (.055, -.03), (.035, .05), (.055, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
    for s in (1, -1):
        for t, x1 in ((.97, 8.6), (.7, 6.6), (.42, 4.8)): aerial((s*lerp(3.5, 9.9, t), kb.YD+1.0, lerp(27.6, 22.0, t)), (s*x1, y, z), 1.1)
        for t in (.3, .45, .6, .75, .9): w.rod((s*lerp(3.5, 9.9, t), kb.YD-.2, lerp(27.6, 22.0, t)), (s*(5.0+2.6*t), kb.CF+.1, 23.4), .009, 3, 'rail')
        w.rod((s*.3, 30.6, z), (s*4.5, TP+1.0, -39.6), .016, 4, 'rail'); w.rod((s*.3, 30.6, z), (s*9.4, U(9.4, -48), -48.0), .016, 4, 'rail'); w.rod((s*.05, 43.4, z-.2), (s*8.4, y, z), .012, 4, 'rail'); w.rod((s*8.8, y-.1, z), (s*4.4, TP+1.0, -42.4), .01, 4, 'rail')
        w.rod((s*1.9, FTP-1.0, FZ+1.6), (s*3.4, P2+.95, 8.6), .012, 4, 'rail')
    b = MD(0, 105.9)+6.8; w.tube([(0, lerp(43.6, MD(0, -104.6)+6.4, t)-4.6*t*(1-t), lerp(z-.2, -107.0, t)) for t in (0, .25, .5, .75, 1)], .012, 4, 'rail'); w.tube([(0, lerp(kb.FT_+8.4, b, t)-3.8*t*(1-t), lerp(26.9, 106.3, t)) for t in (0, .25, .5, .75, 1)], .012, 4, 'rail')
