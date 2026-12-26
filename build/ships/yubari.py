"""Steel Currents: Naval Battles. The light cruiser Yūbari as she was in the spring of 1944: Hiraga's experiment of 1923, a 5,500-ton cruiser's
broadside on three thousand tons, her fires all led up one great swept funnel, her bridge heaped on a tripod. No.1 a 14 cm single on her
forecastle, a twin over it and a twin aft, two shielded twin banks of 61 cm tubes, and the 25 mm of her last refit.

Her hull is the old light cruisers' form (kuma_lines.py) at her size with her own sheer; what those ships share is in old_cruiser.py and
tenryu.py. Her gunhouses, the funnel with its trunk swept up from her fore boiler room, the bridge from the shelter deck to the control
top, the stage between her tubes, the lamp tower, the after house with its blast screen are drawn for her off pictures of a detailed
model of her and photographs of her at Sasebo in 1924 and off Balikpapan. Metres: x to port, z ahead of her middle, y over her waterline."""
import inspect, os, re
from old_cruiser import *
import dd_fine as dd
import kuma_lines as KL

P.port_seg = 14; P.door_seg = 3
LOA, BEAM, T0 = 139.5, 12.0, 3.6; F0 = LOA/2; ZB = 15.5
L, STATIONS, STERN = KL.lines(LOA, BEAM, T0, F0-ZB, .93, [(0, 11.1), (10, 10.3), (20, 9.75), (30, 9.4), (F0-ZB, 9.2), (LOA, 9.0)], [(0, 7.8), (40, 7.4), (110, 7.33), (LOA, 7.4)])
H_ = Dress(L, ZB, F0-.4, -F0+.4); U, ME, MY, FC, K_ = H_.U, H_.ME, H_.MY, H_.FC, H_.K
SD, HA, FB, RF, UP, CT = 8.45, 6.5, 11.35, 13.95, 14.35, 17.8                              # her shelter deck, her after house's roof; bridge floor, its roof, the stage over it, the control top
TB = (-13.1, -24.5); PM = 6.3                                                             # her banks, the stage between them
LAMPS = []


def _take(name, *subs):
    """a piece the Tenryū's file draws, on this ship's lines and numbers"""
    t = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tenryu.py')).read(); q = re.search(rf"\ndef {name}\(.*?(?=\n\n\n)", t, re.S)[0]
    for a, b in subs: assert a in q, a; q = q.replace(a, b)
    exec(compile(q, f'tenryu.py for yubari: {name}', 'exec'), globals())


tubes2 = sp._draw(sp._jn.tubes61, 'tubes2', [("def tubes61", "def tubes2"), ("W = 1.84", "W = 1.5"), ("range(4):\n        x = (i-1.5)*d", "range(2):\n        x = (i-.5)*.92"), ("q*1.25, .5", "q*.8, .5"), ("(-1.62, h-.05), (-1.55, .5), (1.55, .5), (1.62, h-.05)", "(-1.0, h-.05), (-.94, .5), (.94, .5), (1.0, h-.05)"),
    ("(-1.62, h+.12), (-1.62, h-.06), (1.62, h-.06), (1.62, h+.12)", "(-1.0, h+.12), (-1.0, h-.06), (1.0, h-.06), (1.0, h+.12)"), ("(-.62, 0, .62)", "(-.46, .46)"), ("(.9, -.35, .2), (-.9, -.35, .2)", "(.75, -.35, .2), (-.75, -.35, .2)")])


def twin140(b, g):
    """Her 14 cm twin, a gunhouse no other ship had: rounded behind, plumb sides, its front drawn back over two tall slots; hatches and the layers' hoods on its roof, a guard rail over it for the guns above."""
    ty, tz = 1.52, .85; H = 2.42
    b.lathe([(0, -.05), (1.62, -.05), (1.62, .08), (1.5, .14), (1.5, .3), (0, .3)], ax='y', seg=48, mat='grey'); b.bolts(30, 1.56, 0, .08, 0, r=.022)
    def o(y):
        k = max(0, (y-.95)/(H-.95)); f = [(0, -2.82), (.62, -2.76), (1.16, -2.5), (1.56, -2.08), (1.78, -1.5), (1.84, -.8), (1.84, .3), (1.8, 1.0-.35*k), (1.6, 1.55-.6*k), (1.26, 1.9-.72*k), (.98, 2.02-.76*k)]; return [(x*(1-.03*k), y, z) for x, z in f]
    ys = [.26, .55, .95, 1.3, 1.66, 2.02, 2.3, H]; G = [o(y) for y in ys]; G[-1] = [(x*.985, H, z*.985) for x, _, z in G[-1]]
    for s in (1, -1): R = [[(s*x, y, z) for x, y, z in r] for r in G]; fn.grid(b, R, 'grey', flip=s > 0); b.tube([r[-1] for r in R], .028, 5, 'grey'); b.tube(R[0], .028, 5, 'grey'); b.tube(R[-1], .024, 5, 'grey'); [b.tube([r[k] for r in R], .012, 4, 'grey') for k in (3, 5, 7)]; b.tube([(x*1.002, y, z*1.002) for x, y, z in R[2]], .011, 4, 'grey')
    top = [(x, z) for x, y, z in G[-1]]+[(0, G[-1][-1][2])]; q = top+[(-x, z) for x, z in top[::-1][1:-1]]; b.prism(q, H-.03, H+.005, 'grey')
    # her face between and beside the two slots, dark behind
    F = [(y, 2.02-.76*max(0, (y-.95)/(H-.95))) for y in ys]
    for x0, x1 in ((-.99, -.88), (-.3, .3), (.88, .99)): V = [(x, y, z) for y, z in F for x in (x0, x1)]; b.add(V, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(F)-1)], 'grey'); [b.tube([(x, y, z) for y, z in F], .02, 4, 'grey') for x in (x0, x1)]
    for c in (-.59, .59): V = [(c+e*.3, y, z) for y, z in F[:2] for e in (-1, 1)]; b.add(V, [(0, 1, 3, 2)], 'grey'); b.add([(c-.3, .5, 1.5), (c+.3, .5, 1.5), (c+.3, H-.05, .8), (c-.3, H-.05, .8)], [(0, 1, 2, 3)], 'black')
    for s in (1, -1):
        for x, z in ((s*.75, -1.5), (s*.75, .25)): b.lathe([(.27, 0), (.27, .05), (.24, .08), (0, .09)], x, H, z, 'y', 22, 'grey'); b.rod((x-.1, H+.09, z), (x+.1, H+.09, z), .014, 4, 'dark')
        with b.at(T(s*1.85, .32, -.65) @ RY(s*pi/2)): b.door(0, 0, 0, 'z+', .56, 1.45)
        for k in range(6): v = .5+.33*k; b.tube([(s*1.8, v, .62), (s*1.94, v, .62), (s*1.94, v, .92), (s*1.79, v, .92)], .013, 4, 'rail')
        b.push(T(s*1.52, 1.62, 1.3) @ RY(s*.95) @ RX(-.32)); b.box(.36, .26, .1, 0, 0, .06, .015, 'grey'); b.cube(.24, .13, .02, 0, 0, .12, 'black'); b.cube(.44, .03, .16, 0, .16, .12, 'grey'); b.pop(); rivets_(b, (s*1.845, .4, .1), (s*1.83, 2.3, .1), 11, 'x' if s > 0 else '-x', .015)
    b.box(.7, .24, .5, 0, H+.1, .1, .03, 'grey'); b.cube(.5, .1, .02, 0, H+.13, .36, 'black'); b.tube([(0, H, -2.5), (0, H+.55, -2.35), (0, H+.62, -1.6), (0, H+.5, .6), (0, H, 1.0)], .035, 7, 'grey'); [b.rod((s*.5, H, -1.6), (0, H+.6, -1.6), .02, 5, 'grey') for s in (1, -1)]; [b.port(x, 1.75, z, 'z-', .13) for x, z in ((0, -2.8),)] if False else None
    for s in (1, -1):
        x = s*.59; g.box(.44, .46, 1.7, x, ty, tz-.3, .04, 'grey'); g.box(.4, .4, .4, x, ty, tz-1.3, .03, 'dark'); g.cyl(.08, 1.5, x, ty+.31, tz+.0, 'z', 14, .015, 'grey')
        g.lathe([(.27, .55), (.31, .72), (.27, .86), (.29, 1.0), (.24, 1.14), (.25, 1.28), (.2, 1.42), (.2, 1.52), (0, 1.52)], x, ty, tz, 'z', 20, 'canvas'); g.lathe([(0, .7), (.18, .7), (.18, 1.9), (.162, 1.98), (.152, 2.7), (.13, 3.5), (.108, 4.35), (.105, 4.42), (.118, 4.5), (.118, 4.62), (.108, 4.66), (.0725, 4.66), (.07, 4.4), (.07, 3.9), (0, 3.9)], x, ty, tz, 'z', 22, 'grey'); g.ring(.17, .014, x, ty, tz+1.94, 'z', 20, 4, 'grey'); g.lathe([(.069, 4.0), (0, 4.01)], x, ty, tz, 'z', 14, 'black')
    return ty, tz


KINDS = dict(KINDS); KINDS['t140y'] = (twin140, 2); KINDS['tt2j'] = (tubes2, 2); KINDS['g140y'] = (single140, 1)
if 'aa25s' not in KINDS: import ijn; KINDS['aa25s'] = ijn.KINDS['aa25s']
Z1, Z2, Z3 = 43.2, 35.5, -39.4
SEATS = [('g140y', 'Gun_1', 0, U(0, Z1)+.02, Z1, 0), ('t140y', 'Gun_2', 0, SD+.06, Z2, 0), ('t140y', 'Gun_3', 0, HA+.06, Z3, pi), ('tt2j', 'Tubes_1', 0, U(0, TB[0])+.26, TB[0], 0), ('tt2j', 'Tubes_2', 0, U(0, TB[1])+.26, TB[1], pi)]
TR = [(4.55, PM+.03, -19.0, 1.5)]; TW = [(4.65, SD+.08, 26.7, .5), (4.75, HA+.03, -32.4, 2.6)]; SG = [(2.3, 51.0, .5), (4.55, 40.6, .9), (3.3, -51.4, 2.4), (2.6, -57.6, 2.7)]
SEATS.append(('aa25t', 'Triple25_A', 0, U(0, -47.1)+.03, -47.1, pi))
for s, n in ((1, 'P'), (-1, 'S')): SEATS += [('aa25t', f'Triple25_{n}', s*x, y, z, s*a) for x, y, z, a in TR]+[('aa25d', f'Twin25_{n}{i+1}', s*x, y, z, s*a) for i, (x, y, z, a) in enumerate(TW)]+[('aa25s', f'Single25_{n}{i+1}', s*x, U(x, z)+.02, z, s*a) for i, (x, z, a) in enumerate(SG)]
_G = ('aa25s', '25 mm Type 96 single', 25, .16, 3000, 'aa25s', (-.175, 1.48), ['Her eight single 25 mm along her deck.'])
SHEET = {'main': ['g140y', 't140y'], 'pieces': {'g140y': 'main1'}, 'reach': {'g140y': 5.12}, 'names': ['No.1', 'No.2', 'No.3'], 'aa': [('aa25t', '25 mm Type 96 triple', 25, .16, 3000, 'aa', (-.175, 1.396), ['Her three triple 25 mm: a pair on the stage between her tubes, one in the well abaft No.3.']), ('aa25d', '25 mm Type 96 twin', 25, .16, 3000, 'aa25d', (-.175, 1.396), ['Four twins: a pair ahead of her bridge, a pair on her after house.']), _G]}
FIT = dict(seed=93, dense=1.2, bridges=('Bridge',))
VIEWS = {'port': ((182, 11, 0), (0, 9, 0), 46), 'bow': ((-46, 19, 104), (0, 5, 24), 34), 'top': ((0, 186, 0), (0, 0, .01), 43), 'bridge': ((-16, 19, 44), (0, 11.5, 19), 42), 'bridgeaft': ((15, 20, -2), (0, 12, 17), 50), 'front': ((3, 13, 56), (0, 13, 20), 24), 'mast': ((-20, 24, 32), (0, 19, 16), 42), 'funnel': ((20, 14, -8), (0, 8, 5), 48), 'funnelp': ((-22, 15, 22), (0, 8, 5), 48), 'mid': ((22, 14, -8), (0, 5.5, -19), 48), 'aft': ((18, 14, -24), (0, 6.5, -38), 46), 'afts': ((-15, 12, -58), (0, 5.5, -42), 46), 'stern': ((-14, 11, -86), (0, 4, -60), 42), 'under': ((-25, -8, -90), (0, -2, -58), 34), 'fcsl': ((13, 15, 70), (0, 7, 50), 40), 'shelter': ((16, 15, 40), (0, 8, 27), 44), 'side': ((34, 11, 20), (0, 11, 19), 40), 'gun': ((7, 12, 44), (0, 9.6, 36), 38)}

_take('underwater', ("-34.0, -2.3, 3.4, -50.4, -2.35, ((-48.6, 1.4, 4.0), (-41.0, 2.0, 4.4)), 6.0", "-36.0, -2.05, 3.7, -54.5, -2.1, ((-52.8, 1.4, 3.6), (-44.0, 2.0, 4.2)), 6.0"), ("-2.55, -49.0", "-2.35, -48.6"), ("-2.6, -60.2", "-2.42, -59.2"), ("-2.59, -58.6", "-2.41, -57.8"), ("-2.5, -58.6", "-2.32, -57.8"), ("fr(-58.6)", "fr(-57.8)"), ("-58.4)", "-57.6)"), ("[(-3.75, -63.2), (-2.8, -62.8), (-1.6, -62.6), (-1.0, -62.7)], [(-3.75, -66.2), (-2.4, -66.9), (-1.0, -66.8)]", "[(-3.4, -62.4), (-2.5, -62.0), (-1.4, -61.8), (-.8, -61.9)], [(-3.4, -65.4), (-2.2, -66.1), (-.8, -66.0)]"), ("0, 0, -64.2", "0, 0, -63.4"), ("-3.25+", "-2.9+"))
_take('break_', ("ladderway(A, s*4.0, z-2.3, MY(z)+.02, z-.1, v, .6)", "ladderway(A, s*4.3, z-2.3, MY(z)+.02, z-.1, v, .6)"), ("for k in range(3): A.locker(s*(1.0+.85*k), v, z+.75+.35*k, .7, .5, .45, 0, 'grey')", "pass"))
_take('quarterdeck', ("(-55.0, -65.4), (-52.6, -63.4, -67.2)", "(-54.0, -64.0), (-52.0, -62.0, -65.6)"), ("(1.2, -56.8", "(1.0, -56.0"), ("-66.2, .6", "-64.9, .6"), ("(3.0, -57.6, 1.0", "(1.2, -53.6, 1.0"), ("(-58.0, -62, -66, -68.6, -69.8)", "(-48.5, -53, -58, -62, -65, -67.4, -68.4)"), ("(.6, -71.0)", "(.6, -69.3)"), ("z = -62.6", "z = -60.6"), ("-69.4", "-67.9"), ("-59.6-.52*k", "-62.4-.52*k"), ("-59.2", "-62.0"), ("-61.6", "-64.4"), ("3.1-.0*k", "2.3"), ("U(3, -60)", "U(2.3, -63)"), ("q*2.75", "q*1.95"))


def sides(out):
    F = H_.sides(out, 'Hull_Fittings', ((18, 60, 1.95, 1.1, 6), (18, 50, 2.2, 2.7, 5)), None, ((-64, 8, 2.0, .95, 5),), True, (56, 45, 34, 22, 6, -10, -26, -40, -55), (40, 20, -13, -48))
    for q in (1, -1):
        o = lambda a, z0=-55.0, r=2.6: (q*(L.half(z0+r*math.cos(a), .5)+1.0*math.sin(a)**.8), .5, z0+r*math.cos(a)); F.tube([o(lerp(.02, pi-.02, i/18)) for i in range(19)], .06, 7, 'grey')
        for a in (.5, 1.05, 1.57, 2.1, 2.65): x, v, z = o(a); F.rod((x, v, z), (q*(L.half(z, v)-.04), v, lerp(z, -55, .2)), .035, 6, 'grey'); F.rod((x, v, z), (q*(L.half(z, v+.9)-.04), v+.9, lerp(z, -55, .2)), .03, 6, 'grey')


def forecastle(out):
    F = H_.head(out, 61.4, 5.0, 56.0, size=.74); H_.deck_gear(F, (67.0, 53.6, 38.0, 22.0), (65.0, 51.8, 36.2, 19.0), ((2.7, 54.4, .22, .7), (1.6, 48.4, .22, .7), (4.4, 47.0, .22, .7), (.9, 62.8, .2, .65)), ((0, 59.2, .75, 1.0), (0, 63.8, .6, .8), (0, 49.0, .8, 1.1), (2.4, 57.8, .6, .8)), ((3.6, 49.4, .5),), ((1.2, 46.9, .9, .55, .7),))
    H_.rails(F, ((68.2, ZB+.15),)); H_.battens(F, ((ZB+.4, 54.0),)); H_.ends(F, 68.5, -68.2)
    q = [(4.5, 46.4), (2.6, 48.0), (.02, 48.6)]; F.wall(whole(q), lambda a, b: U(abs(a), b)-.05, lambda a, b: U(abs(a), b)+.6, .04); F.tube([(a, U(abs(a), b)+.6, b) for a, b in whole(q)], .03, 6, 'grey')
    v = U(0, Z1); F.lathe([(1.5, v-.12), (1.5, v+.0), (1.42, v+.02), (0, v+.02)], 0, 0, Z1, 'y', 44, 'grey')


SH = [(2.6, 13.9), (5.3, 13.9), (5.5, 16.0), (5.5, 20.0), (4.6, 23.6), (4.15, 25.3), (5.75, 25.5), (5.75, 27.9), (4.0, 28.3), (3.3, 29.6), (3.3, 31.0), (3.9, 33.2), (3.95, 36.4), (3.5, 38.6), (2.4, 40.2), (1.2, 40.8)]


def shelter(out):
    """Her shelter deck from abaft her bridge to over No.1, its edge stepping out for the 25 mm and round No.2; the house under it; the canopy at its head that kept No.2's blast off No.1's crew."""
    A = P('Shelter_Deck'); A.crease = 32; out.append(A)
    walled(A, [(2.4, 15.6), (2.95, 16.0), (3.1, 20.0), (3.1, 31.0), (3.45, 34.0), (3.3, 37.2), (2.4, 39.4), (1.2, 40.3)], U, SD-.05, ((7.15, tuple(t for i, t in enumerate(run_(1.2, 25.5, 1.5)) if i % 4 != 1)),), (3.4, 10.4, 17.2), louv=((6.4, 7.3, .8, .55), (14.2, 7.3, .8, .55)), every=1.15)
    f = mirror(SH); A.prism(f, SD-.1, SD-.002, 'grey', top=False); A.prism(f, SD-.002, SD, 'lino', bottom=False); A.tube([(a, SD-.05, b) for a, b in f], .045, 6, 'grey', closed=True)
    for s in (1, -1):
        lines_on(A, S_([(3.15, 28.9), (3.2, 31.0), (3.8, 33.2), (3.85, 36.4), (3.4, 38.6), (2.4, 40.0)], s), SD, h=.95, every=1.0); lines_on(A, S_([(5.3, 14.1), (5.4, 16.0), (5.4, 20.0), (4.5, 23.6), (4.1, 25.2)], s), SD, h=.95, every=1.1)
        screen(A, S_([(3.9, 25.45), (5.72, 25.55), (5.72, 27.85), (3.95, 28.25)], s), SD-.08, SD+1.05, .7)
        for x, z in ((5.35, 14.2), (5.35, 16.8), (5.35, 19.6), (4.4, 23.4), (5.55, 25.7), (5.55, 27.7), (3.75, 33.4), (3.75, 36.4)): v = U(x, z); A.tube([(s*x, v-.02, z), (s*x, SD-.1, z)], .08, 10, 'grey'); A.lathe([(.18, 0), (.18, .04), (.1, .12)], s*x, v, z, 'y', 12, 'grey')
        for z in run_(17, 37.6, 2.05): xw = 5.4 if z < 20.5 else 4.3 if z < 25 else 5.6 if z < 28 else 3.25 if z < 31 else 3.8; xi = 3.1 if z < 31 else 3.35; knee(A, (s*xi, z), (s*xw, z), SD-.1, .55, .045, True, .1) if xw-xi > .3 else None
        # the lee of her bridge's after end, boarded in below the shelter deck: framed openings between the posts
        for z in (14.2, 15.5): [A.beam((s*5.35, v, z), (s*5.35, v, z+1.3), .05, .08, 'grey') for v in (U(5.35, z)+1.0, U(5.35, z)+2.2)]; [A.beam((s*5.35, U(5.35, z)+.02, z+q), (s*5.35, SD-.1, z+q), .06, .06, 'grey') for q in (0, .65, 1.3)]; A.box(.04, .95, 1.3, s*5.35, U(5.35, z)+.52, z+.65, .01, 'grey')
        A.lathe([(.95, 0), (.95, .05), (.86, .07)], s*TW[0][0], SD-.0, TW[0][2], 'y', 30, 'grey'); ladderway(A, s*3.75, 26.6-3.2, U(3.7, 23.4)+.02, 25.4, SD, .55) if False else A.rungs(s*3.12, U(3.1, 30.2)+.2, SD+.9, 30.2, 'x+' if s > 0 else 'x-', .4, .33, .1)
        ladderway(A, s*4.75, 11.6, MY(11.6)+.02, 13.85, SD, .6) if False else None; raft(A, s*3.2, 6.6, 26.6-3.2, s*pi/2, 1.4, 1.0)
        ready_box(A, s*3.4, SD, 25.0, .7, .55, .4, s*.6); ready_box(A, s*2.6, SD, 27.6, .7, .55, .4, s*.3); A.lathe([(.26, 0), (.26, .08), (.18, .2)], s*4.95, SD, 21.5, 'y', 14, 'grey')
        # the paravanes on their cradles, noses in, and the boom that swung them out
        with A.at(T(s*2.75, SD+.62, 24.3) @ RY(s*2.55)): A.lathe([(0, -1.75), (.1, -1.7), (.26, -1.2), (.33, -.4), (.33, .5), (.25, 1.2), (.1, 1.7), (0, 1.78)], 0, 0, 0, 'z', 20, 'grey'); A.box(1.75, .05, .5, 0, 0, .3, .02, 'grey'); [A.lathe([(0, -.22), (.1, -.18), (.1, .18), (0, .22)], q*.88, 0, .3, 'z', 10, 'grey') for q in (-1, 1)]; A.box(.05, .7, .45, 0, .1, -1.35, .015, 'grey'); [A.box(.6, .3, .1, 0, -.42, z, .02, 'grey') for z in (-.7, .8)]
        a, b = (s*4.55, SD+.4, 20.6), (s*1.5, 11.2, 25.4); A.tube([a, b], .09, 10, 'grey'); A.lathe([(.3, 0), (.3, .06), (.16, .2), (.14, .4), (0, .42)], a[0], SD, a[2], 'y', 14, 'grey'); [A.ring(.11, .022, *tuple(Vector(a).lerp(Vector(b), t)), 'y', 12, 5, 'grey') for t in (.1, .5, .92)]; fn.block(A, b[0], b[1]-.2, b[2], .1)
        hosereel(A, s*4.6, SD, 18.6, s*pi/2, .32, .5); A.locker(s*4.75, SD, 16.6, 1.0, .5, .6, s*pi/2, 'grey'); A.locker(s*2.75, SD, 32.6, .8, .5, .5, s*pi/2, 'grey')
    # the canopy: a plate falling forward from the shelter deck's head, its edge rolled up, on webs from the house
    c = [[(-3.5, SD, 38.7), (-2.4, SD, 40.3), (-1.2, SD, 40.9), (0, SD, 41.0)], [(-3.9, SD+.42, 40.0), (-2.7, SD+.5, 41.2), (-1.35, SD+.52, 41.7), (0, SD+.52, 41.8)], [(-4.2, SD+.36, 41.0), (-3.0, SD+.44, 42.2), (-1.5, SD+.46, 42.6), (0, SD+.46, 42.7)]]; R = [r+[(-x, y, z) for x, y, z in r[::-1][1:]] for r in c]; fn.grid(A, R, 'grey', flip=True); fn.grid(A, [[(x, y-.035, z) for x, y, z in r] for r in R], 'grey'); [A.tube(r, .03, 6, 'grey') for r in R[1:]]; [A.tube([r[k] for r in R], .02, 5, 'grey') for k in (0, 1, 3, 5, 6)]; [A.tube([(s*1.0, SD-.9, 40.2), (s*1.4, SD+.4, 42.4)], .04, 7, 'grey') for s in (1, -1)]
    A.lathe([(1.7, SD-.02), (1.7, SD+.03), (1.62, SD+.06), (0, SD+.06)], 0, 0, Z2, 'y', 48, 'grey')
    # the ready house behind No.2
    walled(A, [(1.1, 29.4), (1.55, 29.7), (1.55, 31.5), (1.1, 31.9)], SD-.02, SD+1.75, ((SD+1.15, (.8, 2.2)),), (1.5,), every=.75); [mushroom(A, s*.8, SD+1.75, 30.6, .2, .5) for s in (1, -1)]; [A.locker(s*.55, SD, 28.6, .8, .55, .7, pi, 'grey') for s in (1, -1)]


def bridge_(out):
    """Her bridge: the lower house, its nose drawn out ahead as a sighting stage; over it the glazed compass platform, open aft on to the wings with their lamp tubs; the legs of her tripod up through the lot; the look-outs' stage over the roof."""
    A = P('Bridge'); A.crease = 32; out.append(A); lo = [(2.6, 16.3), (3.25, 16.7), (3.4, 18.0), (3.42, 20.7), (2.5, 21.9), (1.75, 23.0), (1.2, 24.0)]
    walled(A, lo, SD-.02, FB-.08, ((SD+1.55, (1.4, 2.6, 4.9, 6.3, 7.7, 9.0)), (SD+2.45, (3.6, 5.6, 7.0))), (3.7,), louv=((2.9, SD+1.5, .5, .4),), every=.95)
    # the nose
    n = [(1.35, 22.9), (1.3, 25.3), (.95, 26.1), (.4, 26.4)]; f = mirror(n); yn = 10.15; A.prism(f, yn-.1, yn, 'grey'); screen(A, whole(n), yn-.08, yn+1.22, .65); tread(A, f, yn, .4); [A.add([(s*1.05+e, yn-.1, 23.9), (s*1.05+e, yn-.1, 25.9), (s*1.05+e, SD+.6, 23.85)], [(0, 1, 2) if (e > 0) == (s*0+1 < 0) else (2, 1, 0)], 'grey') for s in (1, -1) for e in (.02, -.02)]; A.tube([(0, SD, 25.2), (0, yn-.1, 25.2)], .11, 12, 'grey'); rf15(A, 0, yn+.35, 25.2, 0, 1.9); A.lathe([(.45, 0), (.45, .35), (0, .35)], 0, yn, 25.2, 'y', 22, 'grey'); [big_glasses(A, s*.85, yn, 24.2, s*1.2, .1) for s in (1, -1)]
    # the compass platform's floor with her wings
    g = [(3.5, 17.6), (3.5, 20.9), (1.0, 23.05)]; fl = [(2.6, 12.5), (4.95, 12.5), (4.95, 14.7), (3.5, 14.9)]+g; f = mirror(fl); A.prism(f, FB-.1, FB-.002, 'grey', top=False); A.prism(f, FB-.002, FB, 'deck', bottom=False); tread(A, f, FB, .55); A.tube([(x, FB-.05, z) for x, z in f], .035, 5, 'grey', closed=True)
    q = whole(g); L_ = Line(q); SILL, h, top = 12.38, .85, RF-.1; A.wall(q, FB-.06, SILL, .05); A.wall(q, SILL+h, top, .05); framed(A, L_, SILL, h, .58, mull=.075, visor=.16, wipe=2, deep=.05); plated(A, outset(q, .012), FB, SILL-.05, .9); [A.tube([(x, v, z) for x, z in outset(q, .02)], .026, 5, 'grey') for v in (SILL-.03, SILL+h+.03, FB-.03)]
    for s in (1, -1):
        with A.at(T(s*3.52, FB+.55, 18.9) @ RY(s*pi/2)): louvre(A, .55, .4)
        steam(A, [(s*3.56, FB+.05, 18.1), (s*3.56, RF-.15, 18.1)], .045, .1, .8); screen(A, S_([(3.5, 14.95), (3.5, 17.6)], s), FB-.07, FB+1.05, .7)
        lines_on(A, S_([(2.5, 12.6), (4.88, 12.6), (4.88, 14.62), (3.6, 14.8)], s), FB, h=1.0, every=.9); rf15(A, s*4.2, FB+.0, 13.6, s*1.57, 1.5) if False else None; A.lathe([(.22, 0), (.22, .05), (.12, .14), (.1, 1.1), (.2, 1.16), (.2, 1.24), (0, 1.26)], s*4.25, FB, 13.6, 'y', 18, 'grey'); rf15(A, s*4.25, FB+1.25, 13.6, s*1.2, 1.5)
        # framed cages where a signalman stood on the wing's corner
        for v in (.0, .55, 1.1): A.tube([(s*4.7+.36*math.cos(a), FB+.9+v, 12.35+.36*math.sin(a)) for a in [2*pi*k/14 for k in range(14)]], .016, 5, 'rail', closed=True)
        [A.rod((s*4.7+.36*math.cos(a), FB+.9, 12.35+.36*math.sin(a)), (s*4.7+.36*math.cos(a), FB+2.0, 12.35+.36*math.sin(a)), .014, 4, 'rail') for a in [2*pi*k/6 for k in range(6)]]
        A.rod((s*4.7, FB, 12.62), (s*4.7, FB+2.0, 12.0+.35), .028, 6, 'grey'); A.lathe([(.36, 0), (.36, .03), (0, .03)], s*4.7, FB+.88, 12.35, 'y', 16, 'grey')
        for z in (12.7, 14.5): A.beam((s*4.8, FB-.12, z), (s*2.6, FB-.12, z), .07, .14, 'grey'); A.rod((s*4.7, FB-.15, z), (s*3.3, SD+1.0, z+(1.0 if z < 13 else 1.4)), .05, 8, 'grey')
        # splinter boards lashed along the wings' after rail
        A.box(1.5, .95, .16, s*3.6, FB+.52, 12.75, .03, 'canvas'); [A.box(1.54, .05, .2, s*3.6, FB+v, 12.75, .01, 'dark') for v in (.25, .75)]
        # the lamp tub hung outside her plating
        x, z, y = 4.35, 17.4, 10.45; arc = [(s*(3.45), z-.95)]+[(s*(x+.92*math.cos(a)), z+.95*math.sin(a)) for a in [-1.45+2.9*k/12 for k in range(13)]]+[(s*3.45, z+.95)]; ar = arc if s > 0 else arc[::-1]; A.prism(ar, y-.06, y, 'grey'); A.wall(ar, y-.04, y+1.1, .04); A.tube([(a, y+1.1, b) for a, b in ar], .03, 6, 'grey'); [A.tube([(a, y+v, b) for a, b in outset(ar, .012)], .014, 4, 'grey') for v in (.3, .75)]; A.loft([[(a, y-.05, b) for a, b in arc], [(lerp(a, s*3.4, .55), y-.75, lerp(b, z, .3)) for a, b in arc], [(s*3.38, y-1.3, lerp(b, z, .75)) for a, b in arc]], 'grey', caps=False); A.lathe([(.4, 0), (.4, .05), (.28, .1), (.26, .4), (.36, .44), (.36, .48), (0, .48)], s*x, y, z, 'y', 24, 'grey'); LAMPS.append(('sl_jpn60', s*x, y+.48, z, s))
        raft(A, s*3.62, FB+.5, 15.9, s*pi/2, .95, .95); big_glasses(A, s*2.9, FB, 16.4, s*1.6, .12); big_glasses(A, s*2.8, FB, 15.3, s*1.8, .12); voicepipes(A, s*2.4, FB, 17.2, s*1.2, 2, 1.0); big_glasses(A, s*2.3, FB, 21.2, s*.7, .12); stand_box(A, s*2.9, FB, 20.2, s*1.2, 1); voicepipes(A, s*.8, FB, 22.3, 0, 2, 1.0); A.locker(s*1.6, FB, 13.1, 1.0, .5, .5, pi, 'grey')
        A.box(.34, .45, .6, s*3.74, FB+.4, 20.0, .03, 'grey')
    lines_on(A, [(-2.5, 12.6), (2.5, 12.6)], FB, h=1.0, every=1.0); tb.compass_stand_(A, 0, FB, 21.6); A.rungs(1.0, FB+.2, UP+.9, 15.0, 'z-', .4, .33, .1)
    # its roof
    r = mirror([(3.2, 17.7), (3.72, 18.0), (3.72, 21.0), (1.1, 23.28)]); A.prism(r, RF-.1, RF-.02, 'grey', top=False); A.loft([[(x, RF-.02, z) for x, z in r], [(x*.5, RF+.2, lerp(z, 19.8, .5)) for x, z in r]], 'grey', caps=True); A.tube([(x, RF-.06, z) for x, z in r], .045, 6, 'grey', closed=True); [A.beam((-3.6, RF-.16, z), (3.6, RF-.16, z), .05, .12, 'grey') for z in (17.8, 19.0, 20.2)]; [A.tube([(s*3.5, FB, 17.65), (s*3.5, RF-.1, 17.65)], .06, 8, 'grey') for s in (1, -1)]; B_ = [(-3.4, 17.62), (-1.9, 17.62)]; [A.wall([(s*3.45, 17.6), (s*2.1, 17.6)][::s], FB, top, .05) for s in (1, -1)]
    # the look-outs' stage
    B = P('Upper_Stage'); B.crease = 32; out.append(B); o = [(2.05, 13.5), (2.05, 16.9), (2.7, 17.1), (2.7, 18.2), (1.75, 18.5), (1.75, 19.6), (1.15, 20.35)]; f = mirror(o); B.prism(f, UP-.1, UP-.002, 'grey', top=False); B.prism(f, UP-.002, UP, 'deck', bottom=False); screen(B, f, UP-.07, UP+1.02, .75, closed=True); tread(B, f, UP, .5); [B.tube([(s*1.6, RF, z), (s*1.6, UP-.1, z)], .05, 8, 'grey') for s in (1, -1) for z in (18.4, 19.6)]
    horns22(B, 0, UP, 19.0)
    for s in (1, -1):
        for x, z, a in ((1.3, 18.5, .7), (2.2, 17.7, 1.6), (1.6, 14.4, 2.4)): big_glasses(B, s*x, UP, z, s*a, .12)
        [knee(B, (s*.6, z), (s*2.0, z), UP-.1, .5, .045, True, .1) for z in (13.8, 15.2)]; B.locker(s*1.65, UP, 16.0, .8, .4, .5, s*pi/2, 'grey'); x, z = 2.65, 17.6; [B.rod((s*x, UP-.1, z+d), (s*3.55, RF-.05 if d > .3 else FB+1.05, z+d*.5), .03, 6, 'grey') for d in (.45, -.45)]


def mast_(out):
    M = P('Foremast'); M.crease = 34; out.append(M); on = lambda y: 14.9-(y-UP)*.19; top = 26.2
    for s in (1, -1):
        a, b = Vector((s*3.78, SD, 15.35)), Vector((s*.78, CT-.1, 15.75)); M.tube([tuple(a), tuple(b)], .17, 14, 'grey'); M.lathe([(.38, 0), (.38, .06), (.24, .22)], a.x, a.y, a.z, 'y', 18, 'grey')
        for t in run_(.02, .97, .036): c = a.lerp(b, t); M.tube([(c.x+s*.12, c.y, c.z-.15), (c.x+s*.27, c.y, c.z-.15), (c.x+s*.27, c.y, c.z+.15), (c.x+s*.12, c.y, c.z+.15)], .012, 4, 'rail') if s > 0 else None
        c = a.lerp(b, .84); M.rod(tuple(c), (0, c.y, 16.95), .05, 8, 'grey'); c = a.lerp(b, .74); M.rod(tuple(c), (0, UP+1.0+1.3, 17.05), .04, 8, 'grey')
    M.tube([(0, FB, 18.15), (0, CT-.1, 16.7)], .15, 14, 'grey'); M.lathe([(.32, 0), (.32, .06), (.2, .2)], 0, FB, 18.15, 'y', 16, 'grey'); c = .84; M.rod((lerp(3.78, .78, c), lerp(SD, CT-.1, c), 15.68), (-lerp(3.78, .78, c), lerp(SD, CT-.1, c), 15.68), .05, 8, 'grey')
    us.pole(M, (0, UP, on(UP)), (0, top, on(top)), table([(UP, .17), (18, .15), (22, .1), (top, .05)]), 16); M.lathe([(.32, 0), (.32, .06), (.2, .2)], 0, UP, on(UP), 'y', 16, 'grey'); [M.beam((0, v, on(v)), (0, v, 15.4), .1, .08, 'grey') for v in (CT+.02,)]
    for v in run_(UP+.6, top-.6, .34): M.tube([(-.13, v, on(v)-.12), (-.13, v, on(v)-.25), (.13, v, on(v)-.25), (.13, v, on(v)-.12)], .011, 4, 'rail')
    for y, h in ((23.3, 3.95), (25.0, 1.5)): us.yard_on(M, y, on(y), h, .055, (.35, .6, .85)); [M.rod((q*h*.62, y, on(y)), (0, y+1.1, on(y+1.1)), .011, 4, 'rail') for q in (-1, 1)]; [M.lathe([(.02, 0), (.05, -.05), (.05, -.16), (0, -.2)], q*h*t, y-.05, on(y), 'y', 8, 'dark') for q in (-1, 1) for t in (.45, .7, .96)]
    ladder13(M, 0, 21.0, on(22.1)+.5, 2.7, .75, 0); [M.beam((0, v, on(v)), (0, v, on(22.1)+.45), .07, .07, 'grey') for v in (21.4, 23.0)]; M.lathe([(.05, 0), (.05, .1), (.11, .16), (.1, .3), (0, .3)], 0, top-.02, on(top), 'y', 10, 'grey'); M.rod((0, top, on(top)), (0, top+1.6, on(top)-.2), .02, 6, 'rail')
    C = P('Control_Top'); C.crease = 32; out.append(C); o = [(1.15, 14.85), (1.72, 15.5), (1.72, 17.3), (1.3, 18.0), (.6, 18.35)]; f = mirror(o); C.prism(f, CT-.1, CT, 'grey'); screen(C, f, CT-.07, CT+1.18, .65, closed=True); tread(C, f, CT, .5); w = mirror([(1.3, 14.4), (2.35, 14.5), (2.35, 16.4), (2.2, 18.2), (.9, 19.2)]); C.prism(w, CT-.12, CT-.08, 'grey'); lines_on(C, w+[w[0]], CT-.08, h=.95, every=.9)
    [knee(C, (s*.7, z), (s*2.2, z), CT-.12, .7, .045, True, .1) for s in (1, -1) for z in (15.6, 16.9)]; [C.rod((s*a, CT+1.1, z), (s*a*.97, CT+2.15, z), .032, 6, 'grey') for s in (1, -1) for a, z in ((1.66, 15.6), (1.66, 17.2), (.62, 18.25), (1.15, 14.95))]; k = lambda e, y: [(x*e, y, 16.5+(z-16.5)*e) for x, z in f]; C.loft([k(1.06, CT+2.12), k(1.06, CT+2.18), k(.62, CT+2.42), k(.1, CT+2.5)], 'grey', caps=True); C.tube(k(1.06, CT+2.15), .035, 6, 'grey', closed=True); sight95(C, 0, CT, 17.2, 0); rf15(C, 0, CT+.95, 16.0, 0, 2.0); C.lathe([(.3, 0), (.3, .1), (.2, .2), (.2, .95), (0, .95)], 0, CT, 16.0, 'y', 20, 'grey'); [big_glasses(C, s*1.25, CT, 16.6, s*1.4, .1) for s in (1, -1)]


def funnel_(out):
    """Her one funnel: an upright uptake from the after boiler rooms, and the trunk that swept up aft from the fore one to join it, stiffened round, a walk and rails along its back, steam pipes laid up both."""
    A = P('Funnel'); A.crease = 34; out.append(A); HW = 1.85; N = 40; se = lambda a, e: math.copysign(abs(a)**e, a)
    S = [((15.25, 3.7), (11.5, 3.7)), ((15.2, 5.0), (11.45, 4.6)), ((14.6, 6.7), (11.0, 5.4)), ((13.0, 8.2), (10.1, 6.15)), ((10.6, 9.2), (8.7, 6.75)), ((8.2, 9.95), (7.0, 7.3)), ((6.9, 10.5), (5.4, 8.1)), ((6.35, 11.2), (4.3, 9.4)), ((6.2, 12.0), (3.6, 11.4))]
    def ring(t, e=0.0):
        i = min(int(t), len(S)-2); u = t-i; cr = lambda k: [S[max(0, min(len(S)-1, i+d))][k] for d in (-1, 0, 1, 2)]
        def at(k): p = cr(k); return [.5*(2*p[1][m]+(p[2][m]-p[0][m])*u+(2*p[0][m]-5*p[1][m]+4*p[2][m]-p[3][m])*u*u+(3*p[1][m]-p[0][m]-3*p[2][m]+p[3][m])*u**3) for m in (0, 1)]
        a, b = at(0), at(1); c = ((a[0]+b[0])/2, (a[1]+b[1])/2); d = ((a[0]-b[0])/2, (a[1]-b[1])/2); l = math.hypot(*d); d = (d[0]*(1+e/l), d[1]*(1+e/l)); return [((HW+e)*se(math.cos(q), .72), c[1]+d[1]*se(math.sin(q), .72), c[0]+d[0]*se(math.sin(q), .72)) for q in [2*pi*j/N for j in range(N)]]
    n = 32; A.loft([ring(8*i/n) for i in range(n+1)], 'grey', caps=False); [A.tube(ring(t, .01), .024, 5, 'grey', closed=True) for t in run_(.5, 6.6, .55)]; A.tube(ring(.02, .06), .07, 6, 'grey', closed=True); [A.tube([ring(6.4*i/22, .006)[j] for i in range(23)], .014, 4, 'grey') for j in (0, N//2, 4, N//2-4, N-4, N//2+4)]
    v = lambda y, e=0.0: [((HW+e-.0)*se(math.cos(q), .72), y, c+(l+e)*se(math.sin(q), .72)) for c, l in [table2(y)] for q in [2*pi*j/N for j in range(N)]]
    yy = [3.7, 4.3, 4.7, 5.6, 7.5, 9.5, 11.0]; A.loft([v(y) for y in yy], 'grey', caps=False); [A.tube(v(y, .01), .022, 5, 'grey', closed=True) for y in (4.7, 5.9, 7.1, 8.3, 9.5)]; A.tube(v(3.78, .04), .06, 6, 'grey', closed=True)
    # the head both come into
    tall_funnel(A, 2.95, 9.9, 13.95, (3.35, HW), None, 1.7, ((.42, .1, 10.4, 14.3, 'grey'), (-.42, .1, 10.4, 14.3, 'grey'), (2.75, .1, 10.4, 14.5, 'grey'), (-2.75, .1, 10.4, 14.5, 'grey')))
    o = oval(HW, 3.35, 48, .5); A.prism([(x, 2.95+z) for x, z in o], 9.88, 9.92, 'grey')
    for s in (1, -1):
        # the pipes up the trunk, bent over its shoulder; hand rails along its back
        j = 5 if s > 0 else N//2-5; steam(A, [ring(t, .16)[j] for t in run_(.3, 6.6, .42)], .075, .1, 1.3); j = 8 if s > 0 else N//2-8; R = [ring(t, .02)[j] for t in run_(1.6, 6.4, .6)]; [A.rod(p, (p[0], p[1]+.8, p[2]), .016, 4, 'rail') for p in R]; [A.tube([(p[0], p[1]+q, p[2]) for p in R], .012, 4, 'rail') for q in (.4, .8)]
        steam(A, [(s*(HW+.12), y, table2(y)[0]-.7) for y in (3.8, 7, 9.8)]+[(s*(HW+.12), 10.6, 1.4)], .07, .1, 1.3); steam(A, [(s*(HW+.12), y, table2(y)[0]+.6) for y in (3.8, 7, 9.8)], .05, .1, 1.3)
        [A.rungs(s*(HW+.02), 4.2, 10.0, 1.3, 'x+' if s > 0 else 'x-', .4, .33, .1)]; [A.rod((s*1.5, 11.6, z), (s*4.9, MY(z)+.03, z2), .016, 5, 'rail') for z, z2 in ((5.4, 13.2), (.4, -2.4))]
        # the walk round the uptake with its rail, and the siren's stage
        y = 10.05; w = [(s*(x+.45*x/HW if abs(x) > .1 else x), 2.95+z*1.13) for x, z in o if x*s >= -.01]; 
        A.box(.7, .07, 1.0, s*2.15, 11.75, 4.6, .015, 'grey'); lines_on(A, [(s*1.95, 5.1), (s*2.48, 5.1), (s*2.48, 4.1), (s*1.95, 4.1)][::s], 11.78, h=.8, wires=2, every=.5); A.rod((s*2.4, 11.7, 4.6), (s*1.85, 10.9, 4.6), .03, 6, 'grey'); A.lathe([(.05, 0), (.05, .5), (.1, .55), (.13, .8), (.05, .95), (0, .96)], s*2.2, 11.78, 4.6, 'y', 12, 'brass')
    G = [(1.95, 9.9), (1.95, 10.0)]
    # the casing her trunk stands on and the ventilators beside it
    walled(A, [(1.5, 3.8), (2.15, 4.2), (2.15, 11.2), (1.5, 11.6)], U, 5.35, ((4.75, (1.4, 3.0, 4.8, 6.6)),), (2.2,), louv=((5.7, 4.5, .8, .6),), every=1.0)
    for s in (1, -1): goose(A, s*2.75, MY(12.6), 13.3, s*.5, .28, 2.2, 1.1, .55); goose(A, s*2.5, MY(-1.6), -1.7, s*2.6, .28, 2.0, 1.1, .55); mushroom(A, s*2.7, MY(7), 7.4, .24, .8); mushroom(A, s*2.7, MY(3), 2.2, .24, .8); A.locker(s*2.6, MY(5), 5.2, 1.1, .5, .6, s*pi/2, 'grey'); A.locker(s*2.6, MY(9), 9.6, 1.1, .5, .6, s*pi/2, 'grey')


def table2(y):
    """her after uptake: its middle and half length at a height"""
    a = table([(3.7, -.75), (4.3, -.55), (4.7, -.42), (5.6, -.35), (11.0, -.3)])(y); b = table([(3.7, 3.45), (4.3, 3.2), (4.7, 3.0), (5.6, 2.9), (9.5, 3.0), (11, 3.4)])(y); return (a+b)/2, (b-a)/2


def waist(out):
    A = P('Waist'); A.crease = 32; out.append(A)
    # her lamp tower
    walled(A, [(1.9, -7.0), (2.35, -6.7), (2.35, -3.3), (1.9, -3.0)], U, 6.3, ((5.4, (1.1, 2.3, 3.6)),), (1.8,), louv=((3.0, 5.3, .7, .5),), every=.9); z = -5.2; lines_on(A, [(-1.85, -3.1), (1.85, -3.1), (2.25, -3.45), (2.25, -6.6), (1.85, -6.9), (-1.85, -6.9), (-2.25, -6.6), (-2.25, -3.45), (-1.85, -3.1)], 6.3, h=.85, every=1.0); A.lathe([(.85, 6.28), (.85, 7.1), (1.6, 7.5), (1.7, 7.52), (1.7, 7.6), (0, 7.6)], 0, 0, z, 'y', 44, 'grey'); screen(A, [(1.62*math.cos(a), z+1.62*math.sin(a)) for a in [2*pi*k/24 for k in range(24)]], 7.55, 8.35, .8, closed=True); A.lathe([(.55, 0), (.55, .06), (.45, .08), (0, .08)], 0, 7.6, z, 'y', 26, 'grey'); LAMPS.append(('sl_jpn110', 0, 7.68, z, 1)); A.rungs(.0, 6.5, 8.3, z+.86, 'z+', .38, .32, .12); [mushroom(A, s*1.8, 6.3, -3.9, .2, .6) for s in (1, -1)]
    # the stage between her tubes: a deck shaped to clear both banks, on frames of posts, the hut under it where the spare fish were made up
    o = [(1.6, -21.7), (2.6, -20.95), (3.3, -21.3), (5.3, -21.4), (5.72, -20.9), (5.72, -17.1), (5.3, -16.6), (3.3, -16.7), (2.4, -17.0), (1.4, -16.3)]; f = mirror(o); A.prism(f, PM-.1, PM-.002, 'grey', top=False); A.prism(f, PM-.002, PM, 'deck', bottom=False); screen(A, f, PM-.07, PM+1.05, .8, closed=True); tread(A, f, PM, .55)
    walled(A, [(1.1, -20.1), (1.5, -19.8), (1.5, -18.0), (1.1, -17.7)], U, PM-.1, ((5.35, (.8, 2.3)),), (1.5,), every=.8); [ready_box(A, s*x, PM, zz, .8, .6, .42, r) for s in (1, -1) for x, zz, r in ((1.2, -17.0, pi), (1.2, -20.9, 0), (2.9, -19.0, -s*pi/2))]; [A.lathe([(1.05, 0), (1.05, .04), (.95, .06)], s*TR[0][0], PM-.02, TR[0][2], 'y', 32, 'grey') for s in (1, -1)]
    for s in (1, -1):
        for z in (-17.2, -18.45, -19.7, -20.95): v = U(5.5, z); A.beam((s*5.45, v, z), (s*5.45, PM-.1, z), .1, .1, 'grey')
        for a, b in ((-17.2, -18.45), (-18.45, -19.7), (-19.7, -20.95)): r = .3; yt = PM-.12; [A.add([(s*5.45, yt, c), (s*5.45, yt, c+d*r), (s*5.45, yt-r, c)], [(0, 1, 2), (2, 1, 0)], 'grey') for c, d in ((a, -1), (b, 1))]; A.beam((s*5.45, yt-.02, a), (s*5.45, yt-.02, b), .1, .08, 'grey'); A.beam((s*5.45, U(5.5, a)+1.0, a), (s*5.45, U(5.5, a)+1.0, b), .05, .05, 'grey')
        [A.beam((s*1.5, PM-.18, z), (s*5.5, PM-.18, z), .08, .16, 'grey') for z in (-17.4, -19.0, -20.6)]; A.rungs(s*1.52, U(1.5, -18.4)+.2, PM+.9, -18.35, 'x+' if s > 0 else 'x-', .38, .33, .1) if False else None; ladderway(A, s*3.85, -16.55+2.0, U(3.8, -14.6)+.02, -16.65, PM, .5) if False else A.rungs(s*5.5, U(5.5, -18)+.2, PM+1.0, -17.85, 'x+' if s > 0 else 'x-', .4, .33, .1)
    for z in TB: v = U(0, z); A.lathe([(1.62, v-.05), (1.62, v+.19), (1.55, v+.26), (0, v+.26)], 0, 0, z, 'y', 48, 'grey'); A.tube([(4.4*math.sin(a), U(4.4*abs(math.sin(a)), z+4.4*math.cos(a))+.025, z+4.4*math.cos(a)) for a in [2*pi*k/60 for k in range(60)]], .028, 4, 'dark', closed=True)
    # the great spoon-lipped collars in her deck edge are the ladders' and boats' way; reels, bitts, hatches
    H_.battens(A, ((-44.0, ZB-.3),)); H_.rails(A, ((ZB-2.0, -48.0),)); H_.deck_gear(A, (9.4, -9.0, -28.0, -44.0), (7.6, -27.0, -45.6), ((5.0, -27.4, .22, .7), (4.6, -33.6, .24, .75), (4.5, -38.4, .22, .7)), ((2.9, -8.9, .75, 1.0), (-2.9, -8.9, .75, 1.0), (2.7, -28.7, .7, .9), (-2.7, -28.7, .7, .9)), ((4.6, -29.0, 1.57),), ((4.2, -41.4, 1.0, .6, .8),))
    for s in (1, -1): torpedo_rails(A, [(s*3.0, -2.0), (s*3.3, -8.0), (s*3.4, -12), (s*3.4, -27.0), (s*3.6, -30.0)], U, .4)
    B = P('Boats'); out.append(B)
    for s, z, l, m in ((1, -4.4, 10.2, 1), (1, 7.7, 8.6, 0), (-1, -4.6, 8.6, 0), (-1, 5.2, 8.6, 0)):
        x = s*4.75; v = MY(z)+1.65; fn.motor_boat(B, x, v, z, 0, l, 2.4, 1.3) if m else fn.open_boat(B, x, v, z, l, 2.15, .85, 0); a = s*(ME(z)-.3); davits(B, a, z, l, MY(z), x+s*.1, v+.1, 4.2, .4)
        for e in (-.27, .27): [B.rod((x+q*.75, MY(z)-.02, z+e*l+d*.35), (x+q*.28, v+.02, z+e*l+d*.08), .045, 6, 'grey') for q in (-1, 1) for d in (-1, 1)]; B.beam((x-.65, v+.02, z+e*l), (x+.65, v+.02, z+e*l), .14, .12, 'wood')
        [B.beam((x-.5, MY(z)+.75, z+e*l), (x+.5, MY(z)+.75, z+e*l), .05, .05, 'grey') for e in (-.27, .27)]


def after_house(out):
    """Her after house: No.3 on its roof in a round of deck, a platform out to either side for a twin 25 mm, the after control on it with her mainmast, and abaft it a curved screen that threw No.3's blast clear of the crew in the well below."""
    A = P('After_House'); A.crease = 32; out.append(A)
    walled(A, [(1.6, -44.2), (2.7, -43.2), (3.3, -41.0), (3.3, -37.0), (3.0, -34.8), (3.0, -30.9), (2.5, -30.4)], U, HA-.05, ((5.35, tuple(t for i, t in enumerate(run_(1.2, 14.5, 1.4)) if i % 4 != 1)),), (3.0, 9.8), louv=((6.6, 5.3, .8, .55),), every=1.1)
    o = [(1.6, -44.6), (2.9, -43.5), (3.9, -41.4), (4.05, -39.0), (3.7, -36.4), (3.6, -34.6), (5.6, -34.3), (5.78, -33.8), (5.78, -31.0), (5.4, -30.4), (1.5, -30.1)]; f = mirror(o); A.prism(f, HA-.1, HA-.002, 'grey', top=False); A.prism(f, HA-.002, HA, 'lino', bottom=False); A.tube([(a, HA-.05, b) for a, b in f], .045, 6, 'grey', closed=True); A.lathe([(1.7, HA-.02), (1.7, HA+.03), (1.62, HA+.06), (0, HA+.06)], 0, 0, Z3, 'y', 48, 'grey')
    screen(A, whole([(3.7, -34.65), (5.55, -34.3), (5.75, -33.8), (5.75, -31.0), (5.4, -30.45), (1.5, -30.15), (.02, -30.15)]), HA-.08, HA+1.05, .8)
    for s in (1, -1):
        lines_on(A, S_([(2.8, -43.4), (3.8, -41.4), (3.95, -39.0), (3.62, -36.4), (3.6, -34.8)], s), HA, h=.95, every=1.0); [A.tube([(s*x, U(x, z)-.02, z), (s*x, HA-.1, z)], .09, 10, 'grey') for x, z in ((5.5, -33.7), (5.5, -31.1))]; [knee(A, (s*(3.0 if z > -36 else 3.3), z), (s*(5.6 if z > -34.4 else 3.8), z), HA-.1, .6, .045, True, .1) for z in (-31.2, -32.4, -33.6, -37.2, -38.8, -40.4)]
        A.lathe([(.95, 0), (.95, .05), (.86, .07)], s*TW[1][0], HA-.0, TW[1][2], 'y', 30, 'grey'); A.rungs(s*3.02, U(3.0, -35.6)+.2, HA+.9, -35.3, 'x+' if s > 0 else 'x-', .4, .33, .1); ready_box(A, s*3.2, HA, -31.0, .7, .55, .4, pi); ready_box(A, s*3.1, HA, -33.9, .7, .55, .4, 0); mushroom(A, s*2.9, HA, -36.2, .22, .6)
        # a spare 61 cm fish in its box along her side, a reel of wire
        A.box(.5, .5, 5.2, s*3.62, 4.45, -39.6, .04, 'grey'); [A.box(.56, .56, .08, s*3.62, 4.45, z, .01, 'grey') for z in (-41.8, -40.0, -38.4, -37.2)]; hosecoil(A, s*3.05, 5.2, -33.4, s*pi/2)
    # the blast screen
    R = [[(-3.0, HA-.0, -43.6), (-1.7, HA, -44.6), (0, HA, -44.75)], [(-3.4, HA+.75, -44.9), (-1.9, HA+.95, -46.0), (0, HA+.98, -46.15)], [(-3.55, HA+.55, -45.9), (-2.0, HA+.72, -47.0), (0, HA+.75, -47.15)], [(-3.6, HA+.0, -46.5), (-2.05, HA+.1, -47.6), (0, HA+.12, -47.75)]][:3]; R = [r+[(-x, y, z) for x, y, z in r[::-1][1:]] for r in R]; fn.grid(A, R, 'grey'); fn.grid(A, [[(x, y-.035, z) for x, y, z in r] for r in R], 'grey', flip=True); [A.tube(r, .03, 6, 'grey') for r in R[1:]]; [A.tube([r[k] for r in R], .022, 5, 'grey') for k in range(5)]; [A.tube([(s*1.4, HA-1.0, -44.1), (s*1.7, HA+.75, -46.0)], .045, 7, 'grey') for s in (1, -1)]
    # the well of the triple below it
    c = -47.1; w = mirror([(1.0, c-2.1), (2.1, c-1.2), (2.1, c+1.2), (1.4, c+1.9)]); q = [p for p in w]; G = [(1.4, c+1.9), (2.1, c+1.2), (2.1, c-1.2), (1.0, c-2.1), (-1.0, c-2.1), (-2.1, c-1.2), (-2.1, c+1.2), (-1.4, c+1.9)]; v = U(0, c); screen(A, G, v-.06, v+1.05, .8); [ready_box(A, s*2.6, U(2.6, c-1.8), c-2.0, .7, .55, .4, s*2.4) for s in (1, -1)]
    # after control
    B = P('After_Control'); B.crease = 32; out.append(B); y1 = 9.65; o = [(1.3, -35.7), (1.95, -35.1), (1.95, -32.6), (1.4, -31.9)]; walled(B, o, HA-.02, y1, ((HA+1.55, (1.0, 2.0, 3.6)), (HA+2.55, (1.6, 2.8))), (2.9,), every=.8); f = mirror(o); screen(B, f, y1-.05, y1+.95, .75, closed=True); tread(B, f, y1, .5); rf15(B, 0, y1+.35, -33.3, pi, 2.0); B.lathe([(.6, 0), (.6, .35), (0, .35)], 0, y1, -33.3, 'y', 26, 'grey'); [big_glasses(B, s*1.35, y1, -34.6, s*2.2, .1) for s in (1, -1)]; sight95(B, 0, y1, -34.9, pi); B.rungs(1.97, HA+.2, y1+.8, -34.6, 'x+', .38, .32, .1)
    M = P('Mainmast'); M.crease = 34; out.append(M); z = -31.0; at = lambda v: z-(v-HA)*.17; us.pole(M, (0, HA, z), (0, 21.6, at(21.6)), table([(HA, .19), (12, .16), (17, .11), (21.6, .05)]), 16); M.lathe([(.38, 0), (.38, .06), (.23, .22)], 0, HA, z, 'y', 18, 'grey')
    for v, h in ((16.6, 2.6), (19.6, 1.4)): us.yard_on(M, v, at(v), h, .05, (.35, .6, .85)); [M.rod((q*h*.62, v, at(v)), (0, v+1.2, at(v+1.2)), .011, 4, 'rail') for q in (-1, 1)]
    for v in run_(HA+.5, 18, .36): M.tube([(-.14, v, at(v)+.14), (-.14, v, at(v)+.27), (.14, v, at(v)+.27), (.14, v, at(v)+.14)], .011, 4, 'rail')
    [M.rod((s*.06, 14.6, at(14.6)), (s*2.9, HA+.03, zz), .016, 5, 'rail') for s in (1, -1) for zz in (-30.5, -36.0)]; M.lathe([(.06, 0), (.06, .06), (0, .1)], 0, 21.6, at(21.6), 'y', 8, 'grey')


def rigging(out):
    w = P('Rigging'); out.append(w); fz = lambda y: 14.9-(y-UP)*.19; mz = lambda y: -31.0-(y-HA)*.17
    def aerial(A, B, sag=.6, n=14, ins=(.05, .95)):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .01, 4, 'rail')
        for t in ins:
            for d in (-.01, 0, .01): c = pt(t+d); w.lathe([(0, -.06), (.045, -.035), (.045, .035), (0, .06)], c[0], c[1], c[2], 'z', 7, 'dark')
    for s in (1, -1):
        aerial((s*3.6, 23.3, fz(23.3)), (s*2.4, 16.6, mz(16.6))); aerial((s*1.3, 25.0, fz(25)), (s*1.2, 19.6, mz(19.6)), .8); [w.rod((s*3.9*t, 23.2, fz(23.3)), (s*(2.6+2.0*t), FB+1.0, 13.0), .009, 3, 'rail') for t in (.4, .55, .7, .85)]
        for d in (12.4, 9.0): w.rod((s*.08, 22.0, fz(22)), (s*(ME(d)-.25), MY(d)+.03, d), .012, 4, 'rail')
    g = lambda a, b, d: w.tube([(b[0]*t, lerp(a[1], b[1], t)-d*t*(1-t), lerp(a[2], b[2], t)) for t in [i/8 for i in range(9)]], .01, 4, 'rail'); g((0, 25.8, fz(25.8)), (.24, U(0, 67.8)+4.2, 69.0), 3.0); aerial((0, 25.6, fz(25.6)), (0, 21.4, mz(21.4)), .9); g((0, 21.4, mz(21.4)), (.24, U(0, -67.5)+4.2, -68.8), 2.0)


def build():
    out = []; LAMPS.clear(); H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=30); H.crease = 40; out.append(H); dk(top, lambda z: 'lino' if ZB < z < 54 else 'grey', 14); dk(low, lambda z: 'lino' if -44.6 < z < ZB else 'grey')
    for f in (underwater, sides, forecastle, break_, shelter, bridge_, mast_, funnel_, waist, after_house, quarterdeck, rigging): f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'g140y': 34, 't140y': 34})
