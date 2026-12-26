"""Steel Currents: Naval Battles. The Owari, a battleship of the game's own: a ship on the Ise's lines, heavier and faster, with
twelve 41 cm in six twins, sixteen 14 cm in casemates, eight twin 12.7 cm, twenty-four triple and six twin 25 mm; two uptakes
that lean together into one stack, a long house between them and her pagoda with light guns along its roof and a pair of tubs on
drums above it, and a Type 21 aerial on her great rangefinder. No such ship was ever laid down.

What she shares with the Ise is read out of ise.py and her pagoda is ise_bridge.py's with her aerials added; her funnel, the
long house, her light guns' stands and where her turrets stand are her own. Metres: x to port, z ahead of her middle, y over
her waterline."""
import os, types
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ise.py'); _s = open(_p).read()
def _r(a, b, n=1):
    global _s; assert _s.count(a) == n, (_s.count(a), a); _s = _s.replace(a, b)
_r("TT = [(60.6, 8.05), (47.8, 11.1), (-10.2, 9.1), (-22.7, 6.05), (-53.4, 8.85), (-65.9, 6.05)]", "TT = [(61.8, 8.05), (48.4, 11.3), (-8.9, 9.3), (-21.4, 6.05), (-55.6, 9.3), (-68.6, 6.05)]"); _r("\"('t36'\")", "\"('t41r'\")"); _r("('(z, y1), r = TT[i], 4.62' if False else", '') if False else None; _r('"(z, y1), r = TT[i], 4.7"', '"(z, y1), r = TT[i], 5.05"')
_r('MD(0, -65.9)', 'MD(0, -68.6)'); _r('barbette(F, 0, FC(60.6)); barbette(F, 1, FC(47.8))', 'barbette(F, 0, FC(61.8)); barbette(F, 1, FC(48.4))'); _r('barbette(A, 2, L.main_y(-10)); barbette(A, 3, MD(0, -22.7))', 'barbette(A, 2, L.main_y(-10)); barbette(A, 3, MD(0, -21.4)); barbette(A, 4, MD(0, -55.6))'); _r('barbette(A, 4, MD(0, -53.4)); f = mirror(B0)', 'f = mirror(B0)')
_r('HAG = [(5.0, 12.95, 31.2), (10.95, 7.95, 22.7)]', 'HAG = [(5.0, 12.95, 31.2), (10.95, 7.95, 22.7), (9.3, 7.85, .2), (10.6, 5.65, -43.4)]'); _r("way((-106.5, -107.9), (-100, -101.6), (-55, -55.4))", "way((-106.5, -107.9), (-100, -101.6), (-71, -76.4), (-55, -57.4))")
i = _s.index('A2 = [(kb.G1[0]'); j = _s.index('FIT = dict('); _s = _s[:i]+_s[j:]
_r('sponsons, funnel, after_house, after_control, mainmast, boats, catapult', 'sponsons, gun_floors, long_house, funnel, after_part, mainmast, crane, catapult'); _r("{'t36': 32,", "{'t41r': 32,"); _r('MZ = -42.7', 'MZ = -44.9')
_r("raft_flat(A, s*10.6, U(10.6, 45)+.24, 45.0, 1.4, 2.6, .18); us.paravane(A, s*7.6, U(7.6, 41)+.5, 41.8, pi)", 'us.paravane(A, s*7.4, U(7.4, 41)+.5, 40.4, pi)'); _r('(10.8, 6.6, .36, 1.0), (9.6, .4, .4, 1.1), ', ''); _r('(13.0, -38.6, .36, .95), (8.6, -40.8, .4, 1.1), (10.6, -48.8, .36, 1.0), (7.4, -51.6, .36, .95)', '(12.6, -37.6, .36, .95), (8.0, -38.4, .4, 1.1), (7.4, -47.4, .36, 1.0), (7.4, -60.6, .36, .95)'); _r('(11.8, -43.6)):', '(8.6, -61.8)):'); _r('(12.2, -46.6)):', '(9.0, -36.4)):'); _r("cowl(A, s*8.8, U(8.8, -46), -46.4, pi, .34, 1.8); ", ''); _r('(9.4, 36.6, .36, 1.0), (8.0, 21.6, .4, 1.1), (11.6, 15.0, .34, .95), ', '(10.0, 38.0, .36, 1.0), '); _r("cowl(A, s*8.8, U(8.8, 18), 18.0, 0, .36, 2.0); ", ''); _r('for z0 in (-29.0, -46.6):', 'for z0 in (-31.0,):')
_r("fn.open_boat(A, s*x, MD(x, z)+.5, z, 9.0, 2.35, .95, s*.06, power=s > 0)", "(fn.motor_boat(A, s*x, MD(x, z)+.5, z, 0, 10.6, 2.6, 1.4) if s > 0 else seabee(A, s*x, MD(x, z)+.5, z, 10.6, 2.6, 1.4))"); _r("x = 10.4; z = -24.4; fn.chocks(A, s*x, MD(x, z), z, 9.0, 2.35, .95, s*.06, .5)", "x = 9.6; z = -23.4; fn.chocks(A, s*x, MD(x, z), z, 10.6, 2.6, 1.4, 0, .5)")
_M = types.ModuleType('ise_for_owari'); _M.__file__ = _p; exec(compile(_s, _p, 'exec'), _M.__dict__)
globals().update({k: v for k, v in _M.__dict__.items() if not k.startswith('__')})
from ijn import radar21, horn22
import yumihari as yu
plinth = yu.plinth

DZA = -2.2                                                                             # how far abaft the Ise's her after control stands
FZ, HW, HL, YJ, FTP = 5.0, 2.65, 5.3, 13.0, 24.0; GL, RF_ = 16.2, 10.35                       # her stack: its middle, half breadth, half length, where the uptakes meet, its lip; the gallery round it; the long house's roof
TB = (3.35, 14.9, 17.6)                                                                  # the tubs on their drums
T3 = [(11.5, None, 5.6), (11.6, None, 10.2), (11.3, None, 15.0), (4.9, None, 80.4), (TB[0], TB[1], TB[2]), (6.4, RF_, 9.6), (6.4, RF_, 13.4), (6.4, RF_, 17.2), (8.9, None, 32.6), (9.3, None, 43.8), (11.2, None, -49.0), (10.9, None, -53.4)]
A2 = [(kb.G1[0], kb.GP, kb.G1[1], .9), (kb.G2[0], kb.LG, kb.G2[1], 2.2), (3.15, TP, -39.2+DZA, 1.2)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, v, z, a) in enumerate(A2): SEATS.append(('aa25d', f'Twin25_{s}{i+1}', sg*x, v+.04, z, sg*a))
    for i, (x, v, z) in enumerate(T3): SEATS.append(('aa25t', f'Triple25_{s}{i+1}', sg*x, (U(x, z) if v is None else v)+.04, z, sg*(.6 if z > 40 else 2.0 if z < -40 else 1.57)))
SHEET = {'main': ['t41r'], 'sec': ['c14'], 'aa': [
    ('h127t', '12.7 cm Type 89', 127, 4.0, 6200, 'ha', (-.14, 1.57), ['Her eight twin 12.7 cm Type 89, four a side: on the house at the foot of her pagoda, on sponsons', 'abaft it, abreast her funnel and abreast her after control.'], 'dp'),
    ('aa25t', '25 mm Type 96 triple', 25, .16, 3000, 'aa', (-.175, 1.396), ['Her twenty-four triple 25 mm Type 96, twelve a side: three on the roof of the house before her', 'funnel and one in a tub over it, three along her battery\'s deck, two forward of that and one on', 'her forecastle, and two abreast No.5.']),
    ('aa25d', '25 mm Type 96 twin', 25, .16, 3000, 'aa25d', (-.175, 1.396), ['And six twins: two pairs in her pagoda and a pair on her after control.'])]}
FIT = dict(FIT, seed=29)
VIEWS = {**VIEWS, 'house': ((30, 26, 34), (0, 11, 12), 48), 'fcslg': ((20, 18, 104), (3, 7, 76), 44)}


def rail3(A, x, z, s, a0=-.6, a1=pi+.6, r=2.0): v = U(x, z); A.lathe([(1.1, 0), (1.1, .06), (1.0, .07), (0, .07)], s*x, v-.03, z, 'y', 34, 'grey'); shield(A, ring_of(s*x, z, r, *((a0, a1) if s > 0 else (pi-a1, pi-a0)), 22), v-.05, v+1.0, every=.9)


def gun_floors(out):
    """The stands of the guns the Ise had not: low drums for two more pairs of 12.7 cm a side, floors and screens for the triples on her decks."""
    A = P('Gun_Floors'); A.crease = 34; out.append(A)
    for s in (1, -1):
        for x, v, z in HAG[2:]: b = U(x, z)-.1; A.lathe([(2.15, b), (2.15, v-.12), (2.25, v-.06), (2.25, v), (0, v)], s*x, 0, z, 'y', 48, 'grey'); A.lathe([(1.75, 0), (1.75, .04), (1.6, .05)], s*x, v, z, 'y', 44, 'grey'); screen(A, ring_of(s*x, z, 2.7, *((-.2, pi-.2) if s > 0 else (pi+.2, 2*pi+.2)), 22), b, b+1.25, .85, plates=True); [A.locker(s*(x-2.8), b+.1, z+e, 1.1, .85, .5, s*pi/2, 'grey') for e in (-1.4, 1.4)]
        for i in (0, 1, 2): x, _, z = T3[i]; v = U(x, z); A.lathe([(1.1, 0), (1.1, .06), (1.0, .07), (0, .07)], s*x, v-.03, z, 'y', 34, 'grey'); [A.locker(s*(x-1.75), v, z+e, .85, .75, .45, s*pi/2, 'grey') for e in (-.7, .7)]
        for i, a in ((3, (-1.2, 2.6)), (8, (-.6, pi+.6)), (9, (-.7, 2.9)), (10, (.2, pi+.7)), (11, (.2, pi+.9))): x, _, z = T3[i]; rail3(A, x, z, s, *a); A.locker(s*(x-1.6), U(x, z), z-1.3, .85, .75, .45, s*pi/2, 'grey') if x > 6 else None


LH = [(5.2, 7.6), (7.7, 8.0), (8.3, 9.2), (8.3, 17.6), (7.7, 19.6), (6.0, 20.6), (4.0, 20.8)]
def long_house(out):
    """The house between her funnel and her pagoda: louvres and scuttles down its sides, the triples along the edge of its roof behind a plated screen, a drum either side of the fore uptake with a tub on its head."""
    A = P('Long_House'); A.crease = 32; out.append(A); o = [LH[0]]+rnd(LH, 1)[1:-1]+[LH[-1]]; f = mirror(o); y0 = FC(14); A.prism(f, lambda x, z: U(x, z)-.06, RF_-.05, 'grey', top=False, bottom=False); mb.deckp(A, [(0, o[0][1])]+[(x+.12, z) for x, z in o]+[(0, o[-1][1])], RF_, .1, .64); [A.tube([(x*1.003, y, z) for x, z in f], r, 5, 'grey', closed=True) for y, r in ((y0+.18, .05), (RF_-.5, .024))]
    for s in (1, -1):
        L_ = Line(S_(o, s)); g = lambda t: t if s > 0 else L_.L-t
        for k, t in enumerate(run_(1.4, L_.L-1.0, 1.5)): A.push(L_.frame(g(t), y0+1.7, .02)); (louvre(A, 1.05, .85) if k % 3 == 1 else A.door(0, -1.5, 0, 'z+', .72, 1.64) if k % 6 == 3 else A.port(0, .1, 0, 'z+', .16)); A.pop(); A.push(L_.frame(g(t+.75), 0, 0)); strap(A, .1, RF_-y0-.3, 0, (RF_+y0)/2, 0, .02); A.pop()
        w = [p for p in o if p[1] > 8.0 and p[0] > 6.4]; screen(A, S_(w, s), RF_-.1, RF_+1.05, .9, plates=True)
        for x, v, z in T3[5:8]: A.lathe([(1.1, 0), (1.1, .05), (1.0, .06), (0, .06)], s*x, RF_-.02, z, 'y', 32, 'grey')
        for z in (11.5, 15.3, 19.0): A.locker(s*6.9, RF_, z, .9, .8, .5, s*pi/2, 'grey'); 
        x, v, z = TB; A.lathe([(1.35, RF_), (1.35, RF_+.08), (1.2, RF_+.16), (1.15, v-1.3), (1.4, v-.8), (2.05, v-.12), (2.1, v-.06), (2.1, v), (0, v)], s*x, 0, z, 'y', 48, 'grey'); [A.ring(1.17, .025, s*x, y, z, 'y', 48, 5, 'grey') for y in (RF_+1.3, RF_+2.5)]; screen(A, ring_of(s*x, z, 2.05, *((-1.2, pi+1.2) if s > 0 else (pi-1.2, 2*pi+1.2)), 28), v-.05, v+1.05, .8, plates=True); A.lathe([(1.1, 0), (1.1, .05), (1.0, .06), (0, .06)], s*x, v, z, 'y', 32, 'grey'); lockers(A, s*x, v, z, 2.05, 4, (-.6 if s > 0 else pi-.2), (pi-.6 if s > 0 else 2*pi-.2), .55, .5)
        A.push(T(s*x, 0, z) @ RY(s*2.6)); A.door(0, RF_+.12, 1.17, 'z+', .64, 1.55); A.pop(); A.push(T(s*x, 0, z) @ RY(pi)); A.rungs(0, RF_+.3, v+.05, 1.18, 'z+', .42, .33, .13); A.pop()
        A.rungs(s*5.6, y0+.2, RF_+.1, 20.75, 'z+', .42, .33, .14); mushroom(A, s*4.6, RF_, 9.4, .36, 1.0); cowl(A, s*4.8, RF_, 20.0 if False else 19.4, 0, .32, 1.7)
    A.beam((-TB[0], TB[1]-.5, TB[2]), (TB[0], TB[1]-.5, TB[2]), .16, .4, 'grey'); lines_on(A, [(-3.8, 20.7), (3.8, 20.7)], RF_, every=1.1)


def funnel(out):
    """Two uptakes out of the long house and a low one of its own abaft it, leaning together over the deck into one stack with a raked, flared lip; a plated web across the crotch, a gallery round the stack for her lamps."""
    A = P('Funnel'); A.crease = 34; out.append(A); N = 72; hw = HW; F1 = [(RF_-.02, 12.6, 2.05, 2.2), (11.2, 11.4, 2.25, 2.35), (12.1, 9.9, 2.5, 2.5), (YJ, 7.7, hw, 2.65)]; F2 = [(9.3, -1.2, 2.05, 2.3), (10.5, -.4, 2.25, 2.4), (11.8, 1.0, 2.5, 2.55), (YJ, 2.3, hw, 2.65)]
    plinth(A, [(1.5, -4.2), (2.6, -3.9), (3.1, -2.8), (3.1, 2.2), (2.6, 4.4), (1.5, 5.0)], 9.3)
    for G in (F1, F2):
        C = curve([(y, z) for y, z, _, _ in G], 5); m = len(C); R_ = []
        for i, ((y, z), a) in enumerate(C): t = i/(m-1); w, l = lerp(G[0][2], hw, min(1, t*1.4)), lerp(G[0][3], 2.65, t); a *= 1-t; R_.append([(x, y-q*math.sin(a)*.6, z+q) for x, q in oval(w, l, N, .3)])
        A.loft([[(x*1.12, G[0][0]-.02, G[0][1]+(q-G[0][1])*1.12) for x, _, q in R_[0]], [(x*1.12, G[0][0]+.2, G[0][1]+(q-G[0][1])*1.12) for x, _, q in R_[0]], R_[0]], 'grey', caps=False); A.loft(R_, 'grey', caps=False); [A.tube([(x*1.008, y, z) for x, y, z in R_[i]], .035, 5, 'grey', closed=True) for i in range(2, m, 3)]; [A.tube([(R_[i][j][0]*1.006, R_[i][j][1], R_[i][j][2]) for i in range(m)], .02, 4, 'grey') for j in range(0, N, 8)]
    base = oval(hw, HL, N, .2); lift_ = lambda q: max(0, (q/HL-.2)/.8)**1.5*.9; r = lambda k, y, up=0.0: [(x*k, y+up*lift_(q), FZ+q*(1+(k-1)*hw/HL)) for x, q in base]; T_ = FTP
    A.loft([r(1.0, YJ-.55), r(1.045, YJ-.45), r(1.045, YJ+.1), r(1.0, YJ+.2)], 'grey', caps=False); A.prism([(p[0], p[2]) for p in r(1.0, 0)], YJ-.56, YJ-.5, 'grey')
    for s in (1, -1):
        o = [(2.6, YJ-.5), (7.6, YJ-.5), (8.2, 11.4), (6.6, 11.9), (5.1, 12.05), (3.4, 11.8), (1.9, 11.0)]; A.push(T(s*(hw-.12), 0, 0)); A.side(o, .07, 0, mat='grey'); A.pop(); A.tube([(s*(hw-.1), y, z) for z, y in o[2:]], .05, 6, 'grey')
    A.loft([r(1.0, YJ), r(1.0, T_-1.9)], 'grey', caps=False); A.loft([r(1.0, T_-1.9), r(1.015, T_-1.88), r(1.015, T_-.5, .9), r(1.09, T_-.24, .95), r(1.09, T_, 1.0), r(.98, T_, 1.0), r(.95, T_-.14, .9), r(.94, T_-3.6)], 'black', caps=False); A.prism([(p[0], p[2]) for p in r(.94, 0)], T_-3.6, T_-3.55, 'black'); [A.tube(r(k, y, u), t, 6, 'black', closed=True) for k, y, u, t in ((1.022, T_-1.88, 0, .05), (1.095, T_-.12, .97, .06))]
    for y in run_(YJ+1.5, T_-2.3, 1.4): A.loft([r(1.0, y-.09), r(1.03, y-.05), r(1.03, y+.05), r(1.0, y+.09)], 'grey', caps=False)
    for i, y in enumerate(run_(YJ+.2, T_-2.4, 1.4)): [A.tube([(base[j][0]*1.004, v, FZ+base[j][1]*1.002) for v in (y, min(T_-1.95, y+1.3))], .014, 4, 'grey') for j in range(i % 2*3, N, 6)]
    W = lambda q: hw*.94*max(0, 1-(abs(q)/HL)**6)**.5
    for e in run_(-HL*.86, HL*.86, 1.0): A.beam((-W(e), T_-.55, FZ+e), (W(e), T_-.55, FZ+e), .05, .3, 'black'); A.tube([(W(e)*math.sin(a), T_+lift_(e)+.65*math.cos(a), FZ+e) for a in [lerp(-pi/2, pi/2, j/10) for j in range(11)]], .032, 6, 'black')
    for x in (-1.5, 0, 1.5): A.beam((x, T_-.55, FZ-HL*.92), (x, T_-.55, FZ+HL*.92), .05, .3, 'black'); A.tube([(x, T_+lift_(q)+.65*math.sqrt(max(0, 1-(x/2.5)**2))*min(1, (HL-abs(q))/1.0), FZ+q) for q in [HL*.95*j/12 for j in range(-12, 13)]], .032, 6, 'black')
    on = lambda s, z, d: (s*(hw*max(0, 1-(abs(z-FZ)/HL)**10)**.1+d), z)
    for s in (1, -1):
        for z, rr, e in ((1.6, .15, 1.4), (2.3, .11, .6), (7.4, .14, 1.0), (8.4, .11, .3)): x, z = on(s, z, rr+.08); steam(A, [(x*.93, 9.5 if z < 5 else RF_+.05, z+(-1.6 if z < 5 else 2.6)), (x*.97, 11.6, z+(-.7 if z < 5 else 1.2)), (x, YJ+.4, z), (x, 18.0, z), (x, T_-1.2+e, z)], rr, .5, 2.4)
        q = FZ-HL-.24; steam(A, [(s*.7, 9.5, -3.6), (s*.7, 11.0, -2.0), (s*.7, YJ+.6, q), (s*.7, 18.0, q), (s*.7, T_+.6, q)], .16, .5, 2.4)
        A.lathe([(.12, 0), (.12, .35), (.2, .6), (.2, .7), (0, .7)], s*.7, 20.6, FZ+HL+.45, 'y', 14, 'brass'); A.tube([(s*.7, 19.4, FZ+HL+.1), (s*.7, 20.6, FZ+HL+.45)], .05, 7, 'grey')
        [A.tube([(s*hw, YJ+.1, z), (s*4.5, GL-.12, z)], .11, 10, 'grey') for z in (1.4, 3.8, 6.4, 8.8)]
        for z in (8.2, 1.4): x = 4.45; A.lathe([(.8, 0), (.8, .1), (.62, .18), (.62, .8), (.78, .88), (.78, .96), (0, .96)], s*x, GL, z, 'y', 36, 'grey'); LAMPS.append(('sl_jpn110', s*x, GL+.96, z, s))
        tb.lamp_sight(A, s*4.3, GL, 4.8, s*1.5); A.locker(s*3.3, GL, 5.8, .9, .7, .42, s*pi/2, 'grey'); big_glasses(A, s*3.4, GL, 10.8, s*.5, .12)
    A.box(1.9, .06, .7, 0, 20.55, FZ+HL+.4, .01, 'dark'); yu.gallery(A, [(0, -2.0), (2.6, -2.0), (4.9, -1.2), (5.7, .6), (5.5, 2.6), (4.9, 4.8), (5.5, 7.0), (5.6, 9.0), (4.6, 10.8), (3.0, 11.9), (0, 12.1)], GL, None, FZ)
    with A.at(T(-hw-.06, 0, FZ+.6) @ RY(-pi/2)): fn.cage(A, T(0, 0, 0), GL+.1, T_-.2, .42, .16, True)


def after_part(out):
    B = []; _M.after_house(B); _M.after_control(B)
    def back(q):
        if isinstance(q, (tuple, list)): return (q[0], q[1], q[2]+DZA) if len(q) == 3 and all(isinstance(v, (int, float)) for v in q) else type(q)(back(v) for v in q)
        return q
    for p in B: p.V = [(x, y, z+DZA) for x, y, z in p.V]; p.rec = [(r[0], *map(back, r[1:])) for r in p.rec]
    out += B


def crane(out):
    """Her boats' crane at the deck's edge to starboard, her aerials on the pagoda."""
    A = P('Boat_Crane'); A.crease = 34; out.append(A); x = 12.6; ijn_crane(A, -x, U(x, -15.6)-.02, -15.6, -.02, 8.6, 11.8, .3)
    B = P('Bridge_Aerials'); B.crease = 32; out.append(B); yr = kb.FT_+2.6; z = 27.0; [B.rod((s*.8, yr+1.6, z+.55), (s*.8, yr+2.35, z+.75), .05, 6, 'grey') for s in (1, -1)]; B.box(2.6, .12, .45, 0, yr+2.35, z+.8, .03, 'grey'); radar21(B, 0, yr+2.42, z+.85, 3.3, 1.75)
    for s in (1, -1): x, z_ = 4.75, 31.4; B.lathe([(0, -.52), (.34, -.5), (.6, -.14), (.6, 0), (0, 0)], s*x, kb.YD, z_, 'y', 24, 'grey'); B.beam((s*3.6, kb.YD-.25, 31.0), (s*4.6, kb.YD-.25, 31.4), .3, .22, 'grey'); horn22(B, s*x, kb.YD, z_, s*.35)


for k in ('gun_floors', 'long_house', 'funnel', 'after_part', 'crane', 'FZ', 'FTP'): _M.__dict__[k] = globals()[k]
_M.P2 = GL
build = _M.build
