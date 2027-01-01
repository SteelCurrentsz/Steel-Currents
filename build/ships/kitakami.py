"""Steel Currents: Naval Battles. The torpedo cruiser Kitakami as she was rebuilt in 1941 for a night battle that never came: a
5,500-ton cruiser of 1920 with sponsons built out along sixty metres of either side and ten shielded banks of four 61 cm tubes on
them, forty in all; four 14 cm singles left to her forward, two twin 25 mm.

Her hull is kuma_lines.py; what the Navy's old light cruisers share is in old_cruiser.py. Her tall bridge with its bullet-shaped
glazed house and the director over it, the wireless office carried on posts behind it over her wing guns, the lamp and control tops
of her tripod, the houses, fan trunks and funnels in their row down her middle, her after control station and the long boat deck
over her quarter with its openings are drawn for her off pictures of a detailed model and the photographs of her. Metres: x to
port, z ahead of her middle, y over her waterline."""
from old_cruiser import *
import dd_fine as dd
import kuma_lines as KL

P.port_seg = 14; P.door_seg = 3
L, STATIONS, STERN = KL.lines(); H_ = Dress(L, L.zb, 80.6, -80.6); U, ME, MY, FC, ZB, K_ = H_.U, H_.ME, H_.MY, H_.FC, H_.ZB, H_.K
MD = MY(0)                                                                               # her main deck, dead level where her tubes stand
WS = 8.45; S0, S1 = -43.5, 19.0                                                           # her sponsons: how far out, from where to where at their full breadth
BD = 6.25; BZ0, BZ1 = -69.3, -46.0                                                        # the boat deck over her quarter: its height, its after and fore ends
TZ = (14.3, 1.7, -13.0, -27.2, -40.7); TX = 5.75
C1, C2, C3 = 21.0, 8.2, -5.1                                                              # her funnels
KINDS = dict(KINDS)
ZT, FL, RF = 44.8, 12.2, 14.4                                                             # the middle of her bridge, its floor, its roof
SEATS = [('g140s', 'Gun_1', 0, U(0, 60.0)+.02, 60.0, 0), ('g140s', 'Gun_2', 0, U(0, 54.6)+.02, 54.6, pi)]+[('g140s', f'Gun_{i+3}', s*4.45, U(4.4, 38.3)+.02, 38.3, 0) for i, s in enumerate((1, -1))]
for i, z in enumerate(TZ): SEATS += [('tt4j', f'Tubes_{2*i+1}', TX, MD+.26, z, 0), ('tt4j', f'Tubes_{2*i+2}', -TX, MD+.26, z, 0)]
TB = (5.75, 21.4)
for s, n in ((1, 'P'), (-1, 'S')): SEATS.append(('aa25d', f'Twin25_{n}', s*TB[0], FC(21)+.08, TB[1], s*1.5))
SHEET = {'main': ['g140s'], 'names': ['No.1', 'No.2', 'No.3', 'No.4'], 'aa': [('aa25d', '25 mm Type 96 twin', 25, .16, 3000, 'aa25d', (-.175, 1.396), ['Her two twin 25 mm, one in the tub either side of her fore funnel.'])]}
FIT = dict(seed=91, dense=1.2, bridges=('Bridge',))
VIEWS = {'bow': ((-52, 20, 122), (0, 5, 28), 34), 'port': ((205, 11, 0), (0, 8, 0), 46), 'top': ((0, 210, 0), (0, 0, .01), 44), 'bridge': ((-19, 20, 70), (0, 11, 44), 38), 'bridgeaft': ((17, 20, 22), (0, 11.5, 40), 48), 'front': ((3, 13, 84), (0, 12, 46), 24), 'mast': ((-22, 24, 50), (0, 19, 38), 40), 'waistp': ((26, 19, 28), (0, 5.5, 8), 50), 'mid': ((-26, 18, 6), (0, 6, -8), 50), 'aft': ((24, 17, -20), (0, 5, -36), 50),
         'boats': ((22, 16, -76), (0, 6, -56), 46), 'stern': ((-17, 13, -98), (0, 4, -72), 42), 'under': ((-30, -10, -104), (0, -2, -70), 34), 'side': ((38, 9, 42), (0, 8, 40), 40), 'gun': ((6, 10, 66), (0, 8, 59), 34), 'fcsl': ((14, 16, 86), (0, 7, 66), 40), 'spon': ((26, 7, 34), (6, 3, 14), 40)}
LAMPS = []


def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); f0 = KL.LOA/2; fr = lambda z: f0-z; hf = lambda v: (v+KL.T0)/FT; q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K.push(Matrix.Identity(4)); K_.screws(K, [q(4.5, -36.0, -2.9, 4.7, -58.6, -2.85, ((-56.6, 2.4, 5.4), (-46.0, 3.2, 5.4)), 7.0), q(1.9, -48.0, -2.9, 2.1, -68.2, -2.95, ((-66.2, .7, 2.9), (-57.0, 1.0, 3.0)), 7.0)]); K.pop()
    rudder(K, [(-4.5, -72.2), (-3.4, -71.6), (-2.0, -71.4), (-1.2, -71.5)], [(-4.5, -75.4), (-3.0, -76.3), (-1.2, -76.2)], .5); K.lathe([(.32, -1.6), (.32, .2)], 0, 0, -73.2, 'y', 18, 'hull'); bilge_keel(K, L, -30, 28, y=lambda z: -3.95+.3*(z/30)**2, d=.6)


def hull_sides(out):
    F = H_.sides(out, 'Hull_Fittings', ((24, 72, 2.0, 1.25, 6), (22.6, 60, 2.3, 3.0, 5)), None, ((-76, -46.5, 2.05, 1.15, 5),), True, (66, 50, 36, 26, -49.5, -60, -72), (47, 25, -58))
    for q in (1, -1):                                                                    # the guards over her screws
        for z0, r in ((-59.0, 3.0), (-68.2, 2.6)):
            o = lambda a: (q*(L.half(z0+r*math.cos(a), .7)+1.15*math.sin(a)**.8), .7, z0+r*math.cos(a)); F.tube([o(lerp(.02, pi-.02, i/18)) for i in range(19)], .07, 7, 'grey')
            for a in (.5, 1.05, 1.57, 2.1, 2.65): x, v, z = o(a); F.rod((x, v, z), (q*(L.half(z, v)-.04), v, lerp(z, z0, .2)), .04, 6, 'grey'); F.rod((x, v, z), (q*(L.half(z, v+1.0)-.04), v+1.0, lerp(z, z0, .2)), .035, 6, 'grey')
    # her boat booms along her side
    for q in (1, -1): F.tube([(q*(L.half(z, FC(z)-.95)+.14), FC(z)-.95, z) for z in (33.6, 28, 23.4)], .09, 9, 'grey')


def sponsons(out):
    """The decks built out over her sides for her tubes, plated in below: a flat face, then a slope in to her side just clear of the water."""
    A = P('Sponsons'); A.crease = 30; out.append(A); zz = [S0-6.0, S0-4.6, S0-2.6, S0-.8, S0]+run_(S0+2.6, S1-1.3, 2.6)+[S1, S1+.9, S1+2.2, S1+3.2]; w = lambda z: WS-max(0, S0-z)*(WS-ME(S0-6)-.0)/6.0 if z < S0 else WS-max(0, z-S1)*(WS-ME(S1+3.2))/3.2
    for s in (1, -1):
        G = []
        for z in zz: h, x = L.half(z, .55), max(w(z), ME(z)+.02); lo = lerp(.55, MD-.55, 0 if S0+2 < z < S1-1 else min(1, max(S0+2-z, z-S1+1)/8)); G.append([(s*(L.half(z, lo)-.02), lo, z), (s*x, max(lo+.4, MD-1.95), z), (s*x, MD-.02, z), (s*(ME(z)-.35), MD-.0, z)])
        F = [(i*4+j, i*4+j+1, (i+1)*4+j+1, (i+1)*4+j) for i in range(len(G)-1) for j in range(2)]; V = [p for g in G for p in g]; A.add(V, [f if s < 0 else f[::-1] for f in F], 'grey'); D = [(i*4+2, i*4+3, (i+1)*4+3, (i+1)*4+2) for i in range(len(G)-1)]; A.add([(x, y+.012, z) for x, y, z in V], [f if s < 0 else f[::-1] for f in D], 'lino')
        for g in (G[0], G[-1]): A.add(g, [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey')
        A.tube([(g[2][0], MD+.01, g[2][2]) for g in G], .05, 6, 'grey'); A.tube([(g[1][0]+s*.004, g[1][1], g[1][2]) for g in G], .03, 5, 'grey'); [A.tube([(g[2][0]+s*.005, MD-.5-e, g[2][2]) for g in G[3:-3]], .024, 5, 'grey') for e in (0, .1)]
        for i in range(4, len(G)-4): g = G[i]; A.tube([(g[2][0]+s*.004, MD-.05, g[2][2]), (g[1][0]+s*.004, g[1][1], g[1][2]), (g[0][0]+s*.02, g[0][1], g[0][2])], .014, 4, 'grey')
        for z in run_(S0+2.4, S1-3, 4.6): A.push(T(s*(WS+.002), MD-1.2, z) @ RY(s*pi/2)); A.port(0, 0, 0, 'z+', .15); A.pop()
        zr = [z for z in zz if S0-5 <= z <= S1+2.5]; lines_on(A, [(s*(max(w(z), ME(z))-.14), z) for z in (zr if s > 0 else zr)], MD, h=1.0, every=1.7)
        for z in run_(S0+3, S1-3, 6.5): bitt(A, s*(WS-.62), MD, z, 0, .12, .44, .6) if int(z) % 2 else mushroom(A, s*(WS-.55), MD, z, .2, .6)
        for z in (-19.8, -34.4, 8.6): A.lathe([(.26, 0), (.26, .08), (.16, .3), (.14, 1.3), (0, 1.3)], s*(WS-.75), MD, z, 'y', 16, 'grey'); q = (s*(WS-.75), z); A.tube([(q[0], MD+1.2, z), (q[0], MD+2.7, z)], .08, 9, 'grey'); A.tube([(q[0], MD+2.65, z), (q[0]-s*1.3, MD+3.35, z+2.3)], .06, 8, 'grey'); A.rod((q[0], MD+3.1, z), (q[0]-s*1.3, MD+3.35, z+2.3), .016, 5, 'rail'); A.tube([(q[0], MD+2.6, z), (q[0], MD+3.15, z)], .05, 7, 'grey'); fn.block(A, q[0]-s*1.28, MD+3.1, z+2.26, .1); A.handwheel(.17, q[0]+s*.0, MD+1.7, z+.16, ax='z', mat='dark', knob=True)


def tube_deck(out):
    """The deck between and round her banks: the seatings they turn on, the railways her spare fish ran along, the trolleys, hatches, reels."""
    A = P('Tube_Deck'); out.append(A)
    for s in (1, -1):
        for z in TZ: A.lathe([(1.62, MD-.05), (1.62, MD+.19), (1.55, MD+.26), (0, MD+.26)], s*TX, 0, z, 'y', 48, 'grey'); A.tube([(s*TX+2.6*math.sin(a), MD+.025, z+2.6*math.cos(a)) for a in [2*pi*k/44 for k in range(44)]], .028, 4, 'dark', closed=True)
        torpedo_rails(A, [(s*2.9, 17.5), (s*2.95, 6), (s*3.15, 1), (s*3.15, -8), (s*2.8, -14), (s*2.8, -41.5)], MD)
        for z in (8.6, -5.8, -20.2, -34.2): torpedo_rails(A, [(s*3.0, z+3.0), (s*3.5, z+1.6), (s*4.6, z-.6), (s*5.4, z-1.5)], MD, .36); A.box(.5, .3, 2.2, s*4.1, MD+.2, z+.4, .04, 'grey', RY(-s*.45)); A.lathe([(0, -1.9), (.12, -1.85), (.22, -1.5), (.24, -1.0), (.24, 1.2), (.2, 1.6), (.1, 1.9), (0, 1.95)], 0, 0, 0, 'z', 14, 'dark') if False else None
        for z in (9.9, -6.8, -21.0, -33.4): us.hatch(A, s*6.9, MD, z, .8, 1.1)
        for z in (-19.4, -31.6): hosereel(A, s*3.7, MD, z, s*pi/2, .34, .5)
    for z in run_(-43, 17, 1.95): A.tube([(-WS+.3, MD+.018, z), (WS-.3, MD+.018, z)], .014, 4, 'brass')


def forecastle(out):
    F = H_.head(out, 70.6, 5.6, 65.4, size=.85); H_.deck_gear(F, (77.4, 63.2, 45.6, 27.4), (74.8, 61.2, 47.4, 24.8), ((3.4, 63.6, .26, .8), (2.0, 57.2, .26, .8), (4.2, 55.6, .24, .75), (4.8, 50.6, .26, .8), (1.0, 72.4, .22, .7), (5.4, 33.6, .24, .75)), ((0, 68.0, .8, 1.1), (0, 73.4, .7, .9), (0, 57.0, .85, 1.2), (3.2, 60.6, .7, .9)), ((3.4, 52.4, .6), (3.0, 47.6+4.0, .3)), ((3.6, 49.3, 1.0, .6, .9), (2.6, 50.2, .9, .6, .9), (4.6, 46.2, 1.0, .6, .95)))
    H_.rails(F, ((79.4, 24.2),)); H_.battens(F, ((ZB+.4, 62.4),)); H_.ends(F, 79.6, -79.4)
    q = [(4.6, 62.4), (2.6, 63.4), (.02, 64.0)]; F.wall(whole(q), lambda a, b: U(abs(a), b)-.05, lambda a, b: U(abs(a), b)+.62, .04); F.tube([(a, U(abs(a), b)+.62, b) for a, b in whole(q)], .03, 6, 'grey')                           # her breakwater
    for x, z in ((0, 60.0), (0, 54.6), (4.45, 38.3), (-4.45, 38.3)): v = U(abs(x), z); F.lathe([(1.5, v-.12), (1.5, v+.0), (1.42, v+.02), (0, v+.02)], x, 0, z, 'y', 44, 'grey')
    for s in (1, -1):                                                                    # the ends of her forecastle deck, rounded out over her side for her 25 mm
        o = [(ME(22.8)-.4, 23.6)]+[(TB[0]+1.62*math.cos(a), TB[1]+1.95*math.sin(a)) for a in [pi*.42-k*(pi*.42+pi*.5)/12 for k in range(13)]]+[(ME(ZB)-1.7, TB[1]-1.95)]; v = FC(21); f = S_(o, s); F.prism(f, v-.5, v+.028, 'grey', top=False); F.prism(f, v+.028, v+.03, 'deck', bottom=False); F.tube([(a, v-.02, b) for a, b in f], .05, 6, 'grey', closed=True); e = S_(o[1:-1], s); screen(F, e, v-.02, v+.95, .7); F.lathe([(.98, 0), (.98, .05), (.88, .07)], s*TB[0], v+.01, TB[1], 'y', 32, 'grey'); ready_box(F, s*(TB[0]-1.4), v+.03, TB[1]+.9, .7, .55, .4, s*2.4); ready_box(F, s*(TB[0]-1.3), v+.03, TB[1]-1.3, .7, .55, .4, s*.8)


def break_(out):
    """Where her forecastle ends abreast her fore funnel: a bulkhead with its doors, the deck over it carried aft in a round to the funnel's foot, ladders down either side."""
    A = P('Break'); A.crease = 34; out.append(A); z = ZB; w0, w1 = L.half(z, MY(z)), L.half(z, FC(z)); top = [(w1*(1-k/8), U(w1*abs(1-k/8), z+.01), z) for k in range(17)]; A.add([(-w0, MY(z)-.03, z), (w0, MY(z)-.03, z)]+top, [tuple(range(19))[::-1]], 'grey'); A.tube([(x, y+.01, z-.02) for x, y, z in top], .045, 5, 'grey')
    o = [(2.6, z+.05), (2.5, z-.6), (2.0, z-1.3), (1.2, z-1.7), (0, z-1.8)][::-1]; f = mirror(o); v = FC(z); A.prism(f, MD-.05, v, 'grey', bottom=False); A.tube([(a, v-.02, b) for a, b in f], .04, 5, 'grey', closed=True); lines_on(A, whole(o), v, h=.95, every=1.0) if False else None
    for s in (1, -1):
        for x in (3.6, 6.2):
            with A.at(T(s*x, MD+.08, z-.01) @ RY(pi)): A.door(0, 0, 0, 'z+', .7, 1.62)
        with A.at(T(s*4.9, MD+1.5, z-.01) @ RY(pi)): A.port(0, 0, 0, 'z+', .16)
        A.rungs(s*3.15, MD+.25, v+.9, z-.02, 'z-', .42, .33, .12); lines_on(A, [(s*2.6, z+.1), (s*4.45, z+.1)] if s > 0 else [(s*4.45, z+.1), (s*2.6, z+.1)], v, h=1.0, every=.9); hosecoil(A, s*5.5, MD+1.3, z-.03, pi)


def director(B, x, y, z, yaw):
    """The director's stage over the after end of her bridge's roof: a round tower with a rangefinder on trunnions through it, a hooded sight before it."""
    B.lathe([(1.35, y-.02), (1.35, y+.06), (1.2, y+.1), (1.2, y+1.45), (1.26, y+1.5), (1.26, y+1.62), (.7, y+1.78), (0, y+1.8)], x, 0, z, 'y', 40, 'grey'); [B.ring(1.21, .02, x, y+v, z, 'y', 40, 5, 'grey') for v in (.4, 1.1)]
    for a in (-1.3, -.65, 0, .65, 1.3, pi):
        with B.at(T(x, y+1.12, z) @ RY(a)): B.box(.44, .26, .06, 0, 0, 1.2, .014, 'grey'); B.cube(.32, .15, .03, 0, 0, 1.24, 'black')
    B.lathe([(0, -1.85), (.2, -1.85), (.22, -1.8), (.22, -1.35), (.17, -1.3), (.17, 1.3), (.22, 1.35), (.22, 1.8), (.2, 1.85), (0, 1.85)], x, y+.78, z+.1, 'x', 20, 'grey'); [B.cube(.03, .2, .2, x+q*1.6, y+.78, z+.31, 'glass') for q in (-1, 1)]; [B.box(.34, .5, .5, x+q*1.24, y+.78, z+.1, .03, 'grey') for q in (-1, 1)]; B.lathe([(.06, 0), (.06, .9), (0, .95)], x+.4, y+1.75, z-.3, 'y', 8, 'grey')
    with B.at(T(x, y+.1, z) @ RY(pi)): B.door(0, 0, 1.2, 'z+', .52, 1.05)


_f = [(1.6, -3.1), (2.5, -2.5), (2.86, -1.0), (2.82, .5), (2.35, 2.1), (1.5, 3.35), (.6, 3.95), (0, 4.05)]
SPEC = dict(foot=_f, head=[(x*1.0, z*1.0) for x, z in _f], glass=[(3.72, -.7), (3.8, .6), (3.3, 1.75), (2.35, 2.95), (1.3, 3.85), (.5, 4.25)], FL=FL, RF=RF, SILL=13.2, h=.82, wing=[(1.6, -7.6), (2.5, -7.0), (3.2, -4.6), (4.25, -3.7), (4.32, -1.5), (3.76, -.75)],
            roof=[(0, -3.3), (1.8, -3.0), (3.2, -2.0), (3.82, -.75), (3.88, .62), (3.38, 1.82), (2.42, 3.06), (1.35, 3.98), (.5, 4.4), (0, 4.45)], DZ=-1.35, DY=15.15, stair=True, dir=director)


def bridge_(out):
    dd.LAMPS.clear(); tower(out, U, ZT, SPEC); LAMPS.extend(dd.LAMPS)
    A = P('Wireless_Office'); A.crease = 32; out.append(A); y0, y1 = 9.35, FL-.12; zf, za = ZT-3.0, 34.9; o = [(2.2, za), (2.35, za+.25), (2.35, zf-.3), (2.2, zf)]; f = mirror(o); A.prism(f, y0-.1, y0, 'grey'); walled(A, o, y0, y1, ((10.75, (1.1, 2.2, 4.4, 5.6)),), (3.3,), every=1.0, lip_=False); d = [(2.35, za-.05), (2.75, za+.4), (2.75, 37.6), (1.5, 37.75)]; g = mirror(d); A.prism(g, y1-.02, y1+.05, 'grey'); lines_on(A, S_(d[:3], 1), y1+.05, h=1.0, every=.95); lines_on(A, S_(d[:3], -1), y1+.05, h=1.0, every=.95); lines_on(A, [(-2.35, za-.05), (2.35, za-.05)], y1+.05, h=1.0, every=.95)
    for s in (1, -1):
        for z in (za+.35, 38.0, 41.0): A.beam((s*2.15, U(2.1, z)-.02, z), (s*2.15, y0-.08, z), .2, .2, 'grey'); A.box(.42, .05, .42, s*2.15, U(2.1, z)+.03, z, .01, 'grey')
        A.rod((s*2.15, U(2, 35.3)+.2, 35.3), (s*2.15, y0-.2, 37.9), .035, 6, 'grey'); A.rod((s*2.15, U(2, 38)+.2, 38), (s*2.15, y0-.2, 35.3), .035, 6, 'grey'); A.beam((s*2.15, y0-.22, za+.2), (s*2.15, y0-.22, zf), .1, .24, 'grey')
        A.locker(s*1.4, U(1.4, 40.3), 40.3, .9, .6, 1.1, s*pi/2, 'grey'); A.locker(s*1.2, U(1.2, 36.4), 36.4, .8, .5, .9, s*pi/2, 'grey'); steam(A, [(s*2.42, y0+.5, za+.6), (s*2.42, y0+.5, zf-.4)], .04, .08, 1.2)
        # the lamp boxes on her wings, facing out
        x, z = 4.05, ZT-2.6; A.box(.3, .5, .5, s*x, FL+1.32, z, .03, 'grey')
    [A.beam((-2.1, y0-.2, z), (2.1, y0-.2, z), .1, .22, 'grey') for z in (35.3, 38.0, 41.0)]; A.stairs((0, U(0, 41.4), 38.4), (0, y0-.02, 41.0), .6)


def mast_(out):
    on = tripod(out, U, 38.9, 23.2, (2.75, -4.5), U(0, 38.9)-.02, 31.5, ((20.8, .9),), ((25.6, 4.4), (29.6, 2.0)), .0); A = P('Fighting_Tops'); A.crease = 32; out.append(A); at = lambda y: 38.9; y = 18.3
    top_(A, at, y, [(0, -3.6), (1.0, -3.4), (1.55, -2.6), (1.45, -1.3), (1.1, 0), (1.45, 1.3), (1.55, 2.6), (1.0, 3.4), (0, 3.6)], 10, 1.0)
    for d in (2.35, -2.35): A.lathe([(.55, 0), (.55, .06), (.45, .08), (0, .08)], 0, y, 38.9+d, 'y', 26, 'grey'); LAMPS.append(('sl_jpn110', 0, y+.08, 38.9+d, 1))
    v = 23.2; f = top_(A, at, v, [(0, -1.5), (.95, -1.3), (1.35, -.5), (1.35, .8), (.95, 1.5), (0, 1.75)], 8, 1.05); A.prism([(a*1.05, 38.9+(b-38.9)*1.05) for a, b in f], v+2.0, v+2.06, 'grey'); [A.rod((a*.97, v+.95, 38.9+(b-38.9)*.97), (a*.97, v+2.0, 38.9+(b-38.9)*.97), .03, 6, 'grey') for a, b in f[::2]]; [big_glasses(A, s*.8, v, 39.5, s*.8, .1) for s in (1, -1)]; rf15(A, 0, v+2.05, 39.2, 0, 1.6)


def houses(out):
    """The row down her middle, from her bridge aft: a long house with her ready lockers on its roof, her fore funnel; then fan trunks, houses and funnels in turn along the tubes' deck."""
    A = P('Fore_House'); A.crease = 32; out.append(A); v = U(0, 28); T1 = 9.05; walled(A, [(1.9, 25.0), (2.2, 25.4), (2.2, 33.4), (1.9, 33.8)], U, T1, ((8.1, (1.6, 2.6, 4.6, 6.6)),), (3.6, 7.6), louv=((5.6, 8.0, .8, .6),))
    for s in (1, -1):
        z = 32.3; A.box(1.15, 1.35, 2.3, s*1.15, T1+.68, z, .03, 'grey'); A.front([(s*1.15-.64, T1+1.34), (s*1.15, T1+1.85), (s*1.15+.64, T1+1.34)], 2.4, z, mat='grey'); [A.box(1.18, .05, .05, s*1.15, T1+h, z+1.16, .01, 'grey') for h in (.3, .9)]                               # the peaked ready lockers
        with A.at(T(s*1.15, T1+.03, z-1.17) @ RY(pi)): A.door(0, 0, 0, 'z+', .6, 1.15)
        A.locker(s*1.3, T1, 29.9, 1.6, .8, .9, s*pi/2, 'grey'); A.locker(s*1.5, T1, 27.6, 1.0, .6, .7, s*pi/2, 'grey'); lines_on(A, S_([(2.1, 30.8), (2.1, 25.4), (1.7, 25.1)], s), T1, h=.95, every=1.1); A.rungs(s*2.22, U(2.2, 26.4)+.2, T1, 26.4, 'x+' if s > 0 else 'x-', .4, .33, .1); louvred_head(A, s*2.95, U(2.9, 25.6), 25.4, .5, .55, .8); A.box(1.0, .9, 1.1, s*2.95, U(2.9, 25.6)+.0, 25.4, .02, 'grey') if False else None; mushroom(A, s*.6, T1, 26.4, .24, .7)
    A.box(1.3, 1.5, 1.2, 0, T1+.75, 28.2, .03, 'grey'); goose(A, 0, T1, 25.9, 0, .34, 1.9, 1.0, .6) if False else None
    B = P('Fore_Funnel'); B.crease = 32; out.append(B); tall_funnel(B, C1, FC(C1)-.02, 15.1, (1.9, 1.8), 2.0, 2.4, ((.55, .1, 8.0, 15.6, 'grey'), (-.55, .1, 8.0, 15.6, 'grey'), (2.6, .12, 8.0, 15.4, 'grey'), (-2.6, .12, 8.0, 15.4, 'grey')))
    [B.rod((s*1.7, 10.6, C1+d*.9), (s*4.4, FC(C1)+.02, C1+d*3.4), .016, 5, 'rail') for s in (1, -1) for d in (1,)]
    D = P('Midships_Houses'); D.crease = 32; out.append(D); H1 = MD+2.45
    # the strips of house her two after funnels stand on
    for z0, z1, c in ((3.2, 11.6, C2), (-10.0, -1.6, C3)):
        walled(D, [(1.55, z0), (1.9, z0+.4), (1.9, z1-.4), (1.55, z1)], MD, H1, ((MD+1.75, (1.5, 2.6, 4.9, 7.0)),), (3.7,), louv=((6.0, MD+1.5, .8, .6),)); o = [(1.45, c-2.95), (1.7, c-2.7), (1.7, c+2.7), (1.45, c+2.95)]; walled(D, o, H1-.02, H1+1.05, every=.62); tall_funnel(D, c, H1+1.0, 13.9, (1.9, 1.62), .9, 2.3, ((.5, .1, H1+1.3, 13.0, 'grey'), (-.5, .1, H1+1.3, 13.0, 'grey'), (2.7, .1, H1+1.3, 12.0, 'grey'), (-2.7, .1, H1+1.3, 12.0, 'grey')), band=11.0)
        for s in (1, -1):
            lines_on(D, S_([(1.8, z0+.45), (1.8, c-3.1)], s), H1, h=.95, every=1.0); raft(D, s*1.98, MD+1.0, c-2.0, s*pi/2, 1.5, 1.1); mushroom(D, s*1.3, H1, z1-.8, .22, .6); D.rungs(s*1.92, MD+.25, H1, z0+1.0, 'x+' if s > 0 else 'x-', .4, .33, .1); [D.rod((s*1.5, 11.0, c+d*1.0), (s*1.8, H1+.03, c+d*3.25), .014, 4, 'rail') for d in (-1, 1)]
    # the fan trunks between: slatted heads, a stage over them with a rangefinder, a lamp or a sight on it
    for i, (z, w, h) in enumerate(((14.3, 1.42, 7.4), (.75, 1.42, 7.2), (-12.6, 1.42, 6.9))):
        o = [(w-.3, z-1.75), (w, z-1.45), (w, z+1.45), (w-.3, z+1.75)]; walled(D, o, MD, h, ((MD+1.75, (.8, 2.4)),), (1.6,), every=.8); [louvred_head(D, s*(w*.5), h, z+e, .52, .55, .72) for s in (1, -1) for e in (-.85, .85)]; y = h+1.0; q = [(w-.35, z-1.85), (w+.1, z-1.4), (w+.1, z+1.4), (w-.35, z+1.85)]; f = mirror(q); D.prism(f, y-.08, y, 'grey'); [D.rod((s*(w-.05), h, z+e), (s*(w-.05), y-.06, z+e), .045, 7, 'grey') for s in (1, -1) for e in (-1.35, 0, 1.35)]; screen(D, f, y-.05, y+.95, .7, closed=True); tread(D, f, y, .5)
        if i == 1: rf15(D, 0, y+.3, z, 0, 2.6); D.lathe([(.8, 0), (.8, .3), (0, .3)], 0, y, z, 'y', 28, 'grey')
        elif i == 0: sight95(D, 0, y, z, 0); [big_glasses(D, s*1.0, y, z-.7, s*1.4, .1) for s in (1, -1)]
        else: D.lathe([(.55, 0), (.55, .06), (.45, .08), (0, .08)], 0, y, z, 'y', 26, 'grey'); LAMPS.append(('sl_jpn110', 0, y+.08, z, 1))
        D.rungs(w+.01, MD+.25, y+.9, z-.9, 'x+', .4, .33, .1); D.locker(-w-.35, MD, z+.6, 1.2, .55, .9, pi/2, 'grey')
    walled(D, [(1.0, 16.9), (1.3, 17.1), (1.3, 18.6), (1.0, 18.8)], MD, 7.9, ((6.6, (.9,)),), (.9,), every=.6); D.box(1.3, .9, 1.0, 0, H1+.45, -9.0, .03, 'grey')
    # the after houses among her last two pairs of banks
    E = P('After_Midships'); E.crease = 32; out.append(E); walled(E, [(1.35, -30.6), (1.65, -30.2), (1.65, -24.2), (1.35, -23.8)], MD, H1-.3, ((MD+1.6, (1.2, 2.3, 4.6)),), (3.4,), louv=((5.4, MD+1.4, .7, .55),)); walled(E, [(1.0, -27.0), (1.25, -26.7), (1.25, -25.0), (1.0, -24.7)], H1-.32, H1+1.9, ((H1+1.1, (.9,)),), (.8,), every=.6); louvred_head(E, 0, H1-.3, -29.0, .95, .75, .7); louvred_head(E, 0, H1-.3, -30.0+.05, .9, .4, .5) if False else None; sight95(E, 0, H1+1.9, -25.9, pi); mushroom(E, .8, H1-.3, -27.7, .22, .6); E.locker(-.8, H1-.3, -27.8, .8, .5, .5, 0, 'grey')
    lines_on(E, [(1.55, -27.3), (1.55, -30.2), (1.3, -30.5), (-1.3, -30.5), (-1.55, -30.2), (-1.55, -27.3)], H1-.3, h=.9, every=1.0); walled(E, [(1.0, -39.6), (1.3, -39.3), (1.3, -36.6), (1.0, -36.3)], MD, H1-.1, ((MD+1.6, (1.0,)),), (1.7,), every=.7); [louvred_head(E, 0, H1-.1, z, .95, .6, .7) for z in (-37.2, -38.8)]
    for z, w, l in ((-33.4, .85, 1.2), (-21.4, .85, 1.2), (-34.9, .7, .9), (-18.6, .8, 1.1)): us.hatch(E, 0, MD, z, w, l)


def after_control(out):
    """Her after control station and her mainmast: a tall eight-sided house, open at its head, a rangefinder and sights inside its screen; the lamps' stage on the mast."""
    A = P('After_Control'); A.crease = 32; out.append(A); z0, z1 = -52.6, -45.4; y1 = 8.35; o = [(1.5, z0), (2.55, z0+1.2), (2.65, z0+2.8), (2.55, z1-1.4), (1.7, z1-.2), (1.3, z1)]; walled(A, o, MD, y1, ((5.45, (1.4, 3.2, 5.0, 6.6)), (7.4, (2.2, 4.2, 6.2))), (4.1,), louv=((5.8, 7.2, .7, .5),)); f = whole([(0, z0)]+o+[(0, z1)]); screen(A, mirror([(0, z0)]+o+[(0, z1)]), y1-.05, y1+1.05, .8, closed=True); tread(A, mirror(o), y1, .55)
    rf15(A, 0, y1+.35, -48.8, pi, 3.0); A.lathe([(.95, 0), (.95, .35), (0, .35)], 0, y1, -48.8, 'y', 32, 'grey'); sight95(A, 0, y1, -51.2, pi); [big_glasses(A, s*1.7, y1, -50.4, s*2.2, .12) for s in (1, -1)]; [voicepipes(A, s*1.3, y1, -47.2, s*2.6, 2, 1.0) for s in (1, -1)]; [A.locker(s*1.9, y1, -47.8, .8, .5, .4, s*pi/2, 'grey') for s in (1, -1)]
    for s in (1, -1): A.rungs(s*2.68, MD+.3, y1+.9, -49.6, 'x+' if s > 0 else 'x-', .4, .33, .12)
    M = P('Mainmast'); M.crease = 34; out.append(M); z = -44.6; H = 16.5; us.pole(M, (0, MD, z), (0, 28.6, z-.3), table([(MD, .24), (12, .21), (H, .17), (22, .11), (28.6, .05)]), 18); M.lathe([(.44, 0), (.44, .06), (.28, .24)], 0, MD, z, 'y', 20, 'grey')
    for s in (1, -1): a, b = Vector((s*1.3, MD, z+4.3)), Vector((0, H, z)); M.tube([tuple(a), tuple(b)], .13, 12, 'grey'); M.lathe([(.3, 0), (.3, .05), (.17, .17)], a.x, a.y, a.z, 'y', 14, 'grey'); [M.rod(tuple(a.lerp(b, t)), (0, a.lerp(b, t).y, z), .045, 7, 'grey') for t in (.3, .55, .8)]
    y = 11.8; top_(M, lambda v: z, y, [(0, -3.0), (.95, -2.9), (1.4, -2.2), (1.25, -1.0), (1.05, 0), (1.25, 1.0), (1.4, 2.0), (.95, 2.7), (0, 2.8)], 10, .95)
    for d in (1.7, -1.9): M.lathe([(.55, 0), (.55, .06), (.45, .08), (0, .08)], 0, y, z+d, 'y', 26, 'grey'); LAMPS.append(('sl_jpn110', 0, y+.08, z+d, 1))
    for v in run_(MD+.6, 24, .36): M.tube([(-.15, v, z+.2), (-.15, v, z+.34), (.15, v, z+.34), (.15, v, z+.2)], .012, 4, 'rail')
    for v, h in ((20.4, 3.4), (25.2, 1.8)): us.yard_on(M, v, z-.2, h, .055, (.35, .6, .85)); [M.rod((q*h*.62, v, z-.2), (0, v+1.4, z-.25), .011, 4, 'rail') for q in (-1, 1)]
    M.lathe([(.07, 0), (.07, .07), (0, .12)], 0, 28.6, z-.3, 'y', 10, 'grey')


def boat_deck(out):
    """The deck over her quarter that her boats and her landing craft stood on: her side carried up to it in plate, long openings cut through, posts within, the boats in their chocks under davits."""
    A = P('Boat_Deck'); A.crease = 32; out.append(A); n = 26; zz = [lerp(BZ0, BZ1, i/n) for i in range(n+1)]; w = lambda z: ME(z)-.02; f = [(w(z), z) for z in zz]; o = mirror(f); A.prism(o, BD-.12, BD-.002, 'grey', top=False); A.prism(o, BD-.002, BD, 'lino', bottom=False); A.tube([(a, BD-.04, b) for a, b in o], .05, 6, 'grey', closed=True); lines_on(A, [(a-.12 if a > 0 else a+.12, b) for a, b in [(-w(z), z) for z in zz[::-1]]+[(w(z), z) for z in zz]], BD, h=1.0, every=1.7)
    cuts = ((-50.8, -47.6), (-54.9, -51.7)); h0, h1 = MD+1.02, BD-.42
    for s in (1, -1):
        def two(V, F):                                                                    # plate, its two faces a finger apart
            a, b, c = (Vector(V[k]) for k in F[0][:3]); F = F if (b-a).cross(c-a).x*s > 0 else [q[::-1] for q in F]; A.add(V, F, 'grey'); A.add([(x-s*.04, v, z) for x, v, z in V], [q[::-1] for q in F], 'grey')
        def strip(ya, yb, a, b): m = max(1, round(abs(b-a)/.8)); Z = [lerp(a, b, i/m) for i in range(m+1)]; two([(s*w(z), (MY(z)-.03 if ya is None else ya), z) for z in Z]+[(s*w(z), yb, z) for z in Z], [(i, i+1, m+2+i, m+1+i) for i in range(m)])
        strip(None, h0, BZ0+.3, BZ1); strip(h1, BD-.05, BZ0+.3, BZ1); e = [BZ0+.3]+[c for q in sorted(cuts) for c in q]+[BZ1]; [strip(h0-.01, h1+.01, a, b) for a, b in zip(e[::2], e[1::2])]
        for a, b in cuts:
            r = .45; cor = lambda cz, cy, t0: [(cz+r*math.cos(t), cy+r*math.sin(t)) for t in [t0+pi/2*k/6 for k in range(7)]]; Q = cor(b-r, h1-r, 0)+cor(a+r, h1-r, pi/2)+cor(a+r, h0+r, pi)+cor(b-r, h0+r, 1.5*pi); X = lambda z: s*(w(z)+.012); A.tube([(X(z), y, z) for z, y in Q], .05, 7, 'grey', closed=True)
            for k, (cz, cy) in enumerate(((b, h1), (a, h1), (a, h0), (b, h0))): two([(X(z), y, z) for z, y in [(cz, cy)]+Q[7*k:7*k+7]], [(0, m, m+1) for m in range(1, 7)])
            A.tube([(X(a+.05)*.985, h0+.45, a), (X(b-.05)*.985, h0+.45, b)], .018, 5, 'rail')
        [H_.scuttle(A, s, z, MD+1.45) if False else (A.push(T(s*(w(z)+.004), MD+1.45, z) @ RY(s*pi/2)), A.port(0, 0, 0, 'z+', .16), A.pop()) for z in run_(-67.8, -57.2, 1.75)]
        for z in run_(-68, -48, 3.2): A.tube([(s*(w(z)-1.5), MD, z), (s*(w(z)-1.5), BD-.1, z)], .09, 9, 'grey')
        for z in run_(BZ0+1.2, BZ1-.5, 2.4): A.beam((s*(w(z)-.03), MY(z), z), (s*(w(z)-.03), BD-.1, z), .05, .1, 'grey') if not any(a-.1 < z < b+.1 for a, b in cuts) else None
        ladderway(A, s*(w(BZ0)-1.6), BZ0-2.7, MY(-71)+.02, BZ0-.05, BD, .62); A.rungs(s*3.2, MD+.25, BD+.9, BZ1+.02, 'z+', .42, .33, .12)
        for z, l in ((-55.6, 0), (-63.6, 0)): mushroom(A, s*1.6, BD, z, .26, .8); us.hatch(A, 0, BD, z+3, .85, 1.2)
        A.locker(s*1.0, BD, -65.8, 1.1, .6, .6, 0, 'grey'); A.locker(s*1.1, BD, -56.0, 1.1, .6, .6, 0, 'grey')
    A.add([(-w(BZ0), MY(BZ0)-.03, BZ0+.3), (w(BZ0), MY(BZ0)-.03, BZ0+.3), (w(BZ0), BD-.05, BZ0+.3), (-w(BZ0), BD-.05, BZ0+.3)], [(3, 2, 1, 0), (0, 1, 2, 3)][:1] if False else [(0, 1, 2, 3)[::-1]], 'grey')
    for s in (1, -1):
        for x in (1.2, 3.4):
            with A.at(T(s*x, MY(BZ0)+.08, BZ0+.29) @ RY(pi)): A.door(0, 0, 0, 'z+', .7, 1.55) if x > 2 else A.port(0, 1.35, 0, 'z+', .16)
    B = P('Boats'); out.append(B)
    fn.motor_boat(B, 3.55, BD+.5, -52.4, 0, 10.6, 2.7, 1.45); fn.motor_boat(B, -3.55, BD+.5, -52.4, 0, 10.6, 2.7, 1.45); fn.open_boat(B, 3.4, BD+.55, -63.6, 9.0, 2.4, .95, 0); fn.open_boat(B, -3.4, BD+.55, -63.6, 9.0, 2.4, .95, 0, cover=True)
    for s in (1, -1):
        for z, l, h in ((-52.4, 10.6, 3.5), (-63.6, 9.0, 3.3)): davits(B, s*(w(z)-.35), z, l, BD, s*3.5, BD+.7, h, .38); [B.beam((s*2.5, BD+.25, z+e*l), (s*4.5, BD+.25, z+e*l), .16, .5, 'wood') for e in (-.24, .24)]
    # and the cutters abreast her fore house
    for s in (1, -1):
        z = 29.8; v = U(4.2, z); fn.open_boat(B, s*4.35, v+.6, z, 8.4, 2.2, .9, 0); davits(B, s*(ME(z)-.4), z, 8.4, v, s*4.7, v+.7, 3.2, .4); [B.beam((s*3.4, v+.28, z+e*8.4), (s*5.3, v+.28, z+e*8.4), .16, .56, 'wood') for e in (-.24, .24)]


def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); H_.deck_gear(F, (-71.6, -76.4), (-73.4, -78.0), ((1.6, -72.4, .24, .75), (2.8, -74.8, .22, .7), (.9, -78.2, .2, .65)), ((0, -72.0, .85, 1.2), (0, -76.9, .7, .9)), ((2.2, -70.9, 1.2),), ((3.4, -72.6, 1.0, .6, .7),)); H_.rails(F, ((-69.6, -78.4),)); o = [(ME(z)-.12, z) for z in (-78.4, -79.4, -80.2)]+[(.6, -80.7)]; lines_on(F, whole(o), lambda x, z: U(abs(x), z)-.01, h=1.0, every=1.2)
    z = -74.6; v = U(0, z); F.lathe([(.6, -.03), (.6, .06), (.46, .11), (.34, .24), (.3, .6), (.35, .8), (.46, .88), (.46, .98), (0, 1.06)], 0, v, z, 'y', 28, 'grey')
    for q in (-1, 1): F.lathe([(0, 0), (.24, .01), (.26, .05), (.26, 1.0), (.2, 1.12), (.08, 1.16), (.08, 1.25), (0, 1.26)], q*.5, U(0, -79.2), -79.2, 'y', 18, 'grey'); us.paravane(F, q*4.6, U(4.4, -70.6)+.34, -70.8, 0) if False else None


def rigging(out):
    w = P('Rigging'); out.append(w); fz, mz = 38.9, -44.8
    def aerial(A, B, sag=.6, n=14, ins=(.05, .95)):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .01, 4, 'rail')
        for t in ins:
            for d in (-.01, 0, .01): c = pt(t+d); w.lathe([(0, -.06), (.045, -.035), (.045, .035), (0, .06)], c[0], c[1], c[2], 'z', 7, 'dark')
    for s in (1, -1):
        aerial((s*4.1, 25.6, fz), (s*3.1, 20.4, mz)); aerial((s*1.8, 29.6, fz), (s*1.5, 25.2, mz), .9); [w.rod((s*4.4*t, 25.5, fz), (s*(1.6+1.2*t), FL+1.1, 39.6+1.6*t), .009, 3, 'rail') for t in (.4, .55, .7, .85)]
        for y, d in ((27.5, -9.0), (27.5, -6.0)): w.rod((s*.08, y, fz), (s*(ME(30)-.2), FC(30)+.03, fz+d), .012, 4, 'rail')
        for d in (-2.2, -7.5): w.rod((s*.06, 22.5, mz), (s*4.9, BD+.03, mz+d), .012, 4, 'rail')
    g = lambda a, b, d: w.tube([(b[0]*t, lerp(a[1], b[1], t)-d*t*(1-t), lerp(a[2], b[2], t)) for t in [i/8 for i in range(9)]], .01, 4, 'rail'); g((0, 31.2, fz), (.24, U(0, 79.6)+4.2, 80.2), 3.0); aerial((0, 31.0, fz), (0, 28.3, mz-.1), 1.0); g((0, 28.3, mz), (.24, U(0, -79.4)+4.2, -80.0), 2.2)


def build():
    out = []; LAMPS.clear(); H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=30); H.crease = 40; out.append(H); dk(top, lambda z: 'lino' if ZB < z < 62.6 else 'grey', 14); dk(low, lambda z: 'lino' if -69 < z < ZB else 'grey')
    for f in (underwater, hull_sides, sponsons, tube_deck, forecastle, break_, bridge_, mast_, houses, after_control, boat_deck, quarterdeck, rigging): f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'g140s': 34, 'tt4j': 34})
