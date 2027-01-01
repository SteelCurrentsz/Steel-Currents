"""Steel Currents: Naval Battles. The light cruiser Tenryū as she was at Savo Island in August 1942: the Navy's first light cruiser,
a big destroyer leader of 1919, four 14 cm singles down her centreline, two open triple banks of 53 cm tubes, and the pair of twin
25 mm she was given that February in tubs fenced with rolled mats either side of her fore funnel.

Her hull is the 5,500-ton cruisers' form (kuma_lines.py) at her own size, with her own sheer; what the old light cruisers share is
in old_cruiser.py. Her bridge, a round tower against an angular deckhouse with a canvas-roofed compass platform over both, the lamp
stage and control top on her tripod, the boat-deck house with her three raked funnels, spare torpedoes and fan trunks, her boats in
their spread davits, her after house with its two guns on pillars and the tower of mats between them are drawn for her off pictures
of a detailed model of her sister Tatsuta and photographs of the two. Metres: x to port, z ahead of her middle, y over her
waterline."""
from old_cruiser import *
import dd_fine as dd
import kuma_lines as KL

P.port_seg = 14; P.door_seg = 3
LOA, BEAM, T0 = 142.9, 12.3, 4.0; F0 = LOA/2
L, STATIONS, STERN = KL.lines(LOA, BEAM, T0, F0-30.6, .93, [(0, 11.6), (8, 11.0), (20, 10.52), (F0-30.6, 10.2), (LOA, 10.0)], [(0, 8.0), (40, 7.6), (110, 7.5), (LOA, 7.7)])
H_ = Dress(L, L.zb, 71.0, -71.0); U, ME, MY, FC, ZB, K_ = H_.U, H_.ME, H_.MY, H_.FC, H_.ZB, H_.K
H1, HA = 5.85, 5.85                                                                       # the roofs of her boat-deck house and of her after house
C1, C2, C3 = 16.3, 4.0, -8.7                                                              # her funnels
ZT, FL, RF = 44.2, 11.0, 13.2                                                             # the middle of her bridge, its floor, its roof
KINDS = dict(KINDS); TB = (3.95, 17.9); TY = 6.0                                          # her 25 mm tubs: where, how high
ZG = (53.3, 33.4, -31.6, -43.6); TZ = (25.0, -18.6)
SEATS = [('g140s', 'Gun_1', 0, U(0, ZG[0])+.02, ZG[0], 0), ('g140s', 'Gun_2', 0, U(0, ZG[1])+.02, ZG[1], pi), ('g140s', 'Gun_3', 0, HA+.02, ZG[2], 0), ('g140s', 'Gun_4', 0, HA+.02, ZG[3], pi), ('tt3o', 'Tubes_1', 0, U(0, TZ[0])+.55, TZ[0], 0), ('tt3o', 'Tubes_2', 0, U(0, TZ[1])+.55, TZ[1], 0)]
for s, n in ((1, 'P'), (-1, 'S')): SEATS.append(('aa25d', f'Twin25_{n}', s*TB[0], TY+.03, TB[1], s*1.5))
SHEET = {'main': ['g140s'], 'names': ['No.1', 'No.2', 'No.3', 'No.4'], 'aa': [('aa25d', '25 mm Type 96 twin', 25, .16, 3000, 'aa25d', (-.175, 1.396), ['Her two twin 25 mm of February 1942, one in the tub either side of her fore funnel.'])]}
FIT = dict(seed=92, dense=1.2, bridges=('Bridge',))
VIEWS = {'port': ((185, 11, 0), (0, 9, 0), 46), 'bow': ((-48, 18, 108), (0, 5, 26), 34), 'top': ((0, 190, 0), (0, 0, .01), 43), 'bridge': ((-18, 18, 66), (0, 10, 43), 38), 'bridgeaft': ((16, 18, 22), (0, 10.5, 39), 48), 'front': ((3, 11.5, 78), (0, 11, 44), 24), 'mast': ((-22, 24, 54), (0, 19, 39), 42), 'waistp': ((24, 17, 34), (0, 5.5, 14), 48), 'mid': ((-22, 15, 8), (0, 5.5, -2), 50), 'aft': ((20, 14, -14), (0, 5.5, -30), 46), 'ahouse': ((-18, 14, -58), (0, 6.5, -38), 42), 'stern': ((-15, 12, -88), (0, 4, -60), 42), 'under': ((-26, -9, -92), (0, -2, -60), 34), 'side': ((34, 8, 41), (0, 8, 40), 40), 'gun': ((7, 10, 60), (0, 7.4, 52.4), 34), 'fcsl': ((13, 15, 78), (0, 7, 59), 40)}
LAMPS = []


def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT; q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K.push(Matrix.Identity(4)); K_.screws(K, [q(3.2, -34.0, -2.3, 3.4, -50.4, -2.35, ((-48.6, 1.4, 4.0), (-41.0, 2.0, 4.4)), 6.0)]); K.pop()
    K.tube([(0, -2.55, -49.0), (0, -2.6, -60.2)], .17, 16, 'hull'); K.lathe([(.17, -.5), (.26, -.42), (.28, .5), (.17, .9)], 0, -2.59, -58.6, 'z', 18, 'hull'); [K.beam((s*.1, -2.5, -58.6), (s*1.0, L.k(fr(-58.6))*FT-T0+.35, -58.4), .5, .1, 'hull') for s in (1, -1)]
    rudder(K, [(-3.75, -63.2), (-2.8, -62.8), (-1.6, -62.6), (-1.0, -62.7)], [(-3.75, -66.2), (-2.4, -66.9), (-1.0, -66.8)], .44); K.lathe([(.28, -1.4), (.28, .2)], 0, 0, -64.2, 'y', 18, 'hull'); bilge_keel(K, L, -27, 25, y=lambda z: -3.25+.28*(z/27)**2, d=.5)


def sides(out):
    F = H_.sides(out, 'Hull_Fittings', ((33, 63, 1.95, 1.2, 6), (32, 54, 2.2, 2.9, 5)), None, ((-66, -20, 2.0, 1.1, 5),), True, (58, 47, 38, 22, 6, -10, -26, -40, -55), (42, 21, -13, -48))
    for q in (1, -1):
        for z0, r, w in ((-50.6, 2.5, 1.0),):
            o = lambda a: (q*(L.half(z0+r*math.cos(a), .6)+w*math.sin(a)**.8), .6, z0+r*math.cos(a)); F.tube([o(lerp(.02, pi-.02, i/18)) for i in range(19)], .06, 7, 'grey')
            for a in (.5, 1.05, 1.57, 2.1, 2.65): x, v, z = o(a); F.rod((x, v, z), (q*(L.half(z, v)-.04), v, lerp(z, z0, .2)), .035, 6, 'grey'); F.rod((x, v, z), (q*(L.half(z, v+.9)-.04), v+.9, lerp(z, z0, .2)), .03, 6, 'grey')
        F.tube([(q*(L.half(z, FC(z)-.95)+.14), FC(z)-.95, z) for z in (43.0, 38, 33.6)], .08, 9, 'grey')


def forecastle(out):
    F = H_.head(out, 62.6, 5.0, 58.4, size=.74); H_.deck_gear(F, (68.6, 56.2, 42.0, 33.0), (66.4, 54.2, 44.0, 32.2), ((3.0, 56.6, .24, .75), (1.8, 50.0, .24, .75), (3.7, 49.0, .24, .75), (4.2, 36.4, .24, .75), (.9, 64.2, .2, .65)), ((0, 60.8, .75, 1.0), (0, 65.2, .65, .85), (0, 50.6, .8, 1.1), (2.8, 53.6, .7, .9)), ((2.7, 47.9, .5),), ((3.0, 45.6, .9, .55, .85), (3.4, 40.2, 1.0, .6, .9)))
    H_.rails(F, ((69.8, ZB+.15),)); H_.battens(F, ((ZB+.4, 55.8),)); H_.ends(F, 70.2, -70.0)
    q = [(4.0, 55.6), (2.2, 56.5), (.02, 57.0)]; F.wall(whole(q), lambda a, b: U(abs(a), b)-.05, lambda a, b: U(abs(a), b)+.55, .04); F.tube([(a, U(abs(a), b)+.55, b) for a, b in whole(q)], .03, 6, 'grey')
    for z in ZG[:2]: v = U(0, z); F.lathe([(1.5, v-.12), (1.5, v+.0), (1.42, v+.02), (0, v+.02)], 0, 0, z, 'y', 44, 'grey')


def break_(out):
    """Her forecastle's end: a bulkhead with doors and drums of wire on it, her side brought down in a hollow sweep, steep ladders, the boxes along its head."""
    A = P('Break'); A.crease = 34; out.append(A); z = ZB; w0, w1 = L.half(z, MY(z)), L.half(z, FC(z)); top = [(w1*(1-k/8), U(w1*abs(1-k/8), z+.01), z) for k in range(17)]; A.add([(-w0, MY(z)-.03, z), (w0, MY(z)-.03, z)]+top, [tuple(range(19))[::-1]], 'grey'); A.tube([(x, y+.01, z-.02) for x, y, z in top], .045, 5, 'grey')
    v = FC(z); f = mirror([(0, z-1.0), (1.5, z-1.0), (2.2, z-.3), (2.2, z+.05)]); A.prism(f, v-.1, v+.01, 'grey'); lines_on(A, whole([(3.3, z+.08), (2.15, z-.25), (1.45, z-.92), (.02, z-.92)]), v, h=1.0, every=1.0)
    for s in (1, -1):
        n = 12; Q = [(z-.3*t-1.5*t**2.4, lerp(v-.04, MY(z-1.8)+.05, 1-(1-t)**1.5)) for t in [k/n for k in range(n+1)]]; X = lambda q: s*(ME(min(q, z-.02))+.01)
        V = [(X(a), b, a) for a, b in Q]+[(X(a), MY(a)-.03, a) for a, b in Q]; G = [(k, k+1, n+2+k, n+1+k) for k in range(n)]; a, b, c = Vector(V[0]), Vector(V[1]), Vector(V[n+2]); G = G if (b-a).cross(c-a).x*s > 0 else [g[::-1] for g in G]; A.add(V, G, 'grey'); A.add([(x-s*.04, y, q) for x, y, q in V], [g[::-1] for g in G], 'grey'); A.tube(V[:n+1], .045, 7, 'grey'); V = [(X(z), v-.04, z), (X(z-.3), v-.04, z-.3), (X(z-.3), MY(z)-.03, z-.3), (X(z), MY(z)-.03, z)]; A.add(V, [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey')
        with A.at(T(s*2.9, MY(z)+.08, z-.01) @ RY(pi)): A.door(0, 0, 0, 'z+', .68, 1.6)
        with A.at(T(s*1.2, MY(z)+1.5, z-.01) @ RY(pi)): A.port(0, 0, 0, 'z+', .16)
        ladderway(A, s*4.0, z-2.3, MY(z)+.02, z-.1, v, .6); hosereel(A, s*4.95, MY(z)+.9, z-.35, 0, .3, .5); hosecoil(A, s*2.05, MY(z)+1.3, z-.03, pi)
        for k in range(3): A.locker(s*(1.0+.85*k), v, z+.75+.35*k, .7, .5, .45, 0, 'grey')
        A.lathe([(.16, 0), (.16, 2.55)], s*1.75, MY(z), z-.85, 'y', 14, 'grey')


def lamp_stage(B, x, y, z, yaw):
    """The lamp stage on the fore side of her tripod: an oblong platform on webs, a screen round it, her fore searchlight on its roller path."""
    o = [(1.0, z-2.0), (1.35, z-1.5), (1.35, z+.9), (.9, z+1.6)]; f = mirror(o); B.prism(f, y-.1, y-.002, 'grey', top=False); B.prism(f, y-.002, y, 'deck', bottom=False); screen(B, f, y-.07, y+.98, .7, closed=True); B.lathe([(.55, 0), (.55, .06), (.45, .08), (0, .08)], 0, y, z+.45, 'y', 26, 'grey'); dd.LAMPS.append(('sl_jpn110', 0, y+.08, ZT+z+.45, 1))
    for s in (1, -1): [knee(B, (s*.3, z+d), (s*1.3, z+d), y-.1, .7, .045, True, .1) for d in (-1.3, .5)]


_f = [(1.5, -7.0), (2.2, -6.5), (2.5, -5.0), (2.5, -2.9), (1.98, -1.2), (1.95, .2), (1.45, 1.35), (.55, 1.95), (0, 2.02)]
SPEC = dict(foot=_f, head=_f, glass=[(3.05, -2.5), (3.16, -1.0), (2.65, .6), (1.75, 1.85), (.7, 2.4)], FL=FL, RF=RF, SILL=11.98, h=.82, wing=[(1.3, -7.4), (2.3, -7.0), (3.1, -5.2), (3.28, -3.3), (3.08, -2.55)],
            roof=[(0, -4.2), (1.5, -4.0), (2.7, -3.4), (3.12, -2.4), (3.24, -.96), (2.72, .66), (1.8, 1.94), (.72, 2.52), (0, 2.58)], DZ=-4.6, DY=15.3, cz=1.15, stair=True, dir=lamp_stage)


def bridge_(out):
    dd.LAMPS.clear(); tower(out, U, ZT, SPEC); LAMPS.extend(dd.LAMPS); A = P('Bridge_Fittings'); A.crease = 32; out.append(A)
    for s in (1, -1):
        with A.at(T(s*2.52, 8.7, 40.4) @ RY(s*pi/2)): A.tube([(-s*.0, -.1, 0), (0, .1, .22), (0, .05, .5)], .16, 12, 'grey')                                # a bent ventilator on her side
        raft(A, s*2.62, 8.4, 38.4, s*pi/2, 1.1, 1.0); A.lathe([(0, 0), (.32, .0), (.36, .06), (.36, 1.0), (.3, 1.12), (0, 1.16)], s*3.3, U(3.3, 38.0), 37.8, 'y', 20, 'grey'); [A.ring(.37, .02, s*3.3, U(3.3, 38)+v, 37.8, 'y', 20, 5, 'grey') for v in (.3, .8)]
    q = [(p[0]*1.012, p[1]*1.012) for p in SPEC['glass']]; mats(A, [(x, z+ZT) for x, z in outset(whole([(a, b) for a, b in q[1:]]), .1)], FL-.02, .92, .08)


def mast_(out):
    on = tripod(out, U, 38.9, 22.6, (2.2, -3.0), U(0, 38.9)-.02, 35.0, ((18.4, .95),), ((26.6, 3.9), (31.5, 1.7)), .035); A = P('Control_Top'); A.crease = 32; out.append(A); at = lambda y: on(y).z; v = 22.6
    f = top_(A, at, v, [(0, -1.4), (.95, -1.2), (1.35, -.4), (1.35, .8), (.95, 1.45), (0, 1.65)], 8, 1.05); c = at(v); A.prism([(a*1.05, c+(b-c)*1.05) for a, b in f], v+2.0, v+2.06, 'grey'); [A.rod((a*.97, v+.95, c+(b-c)*.97), (a*.97, v+2.0, c+(b-c)*.97), .03, 6, 'grey') for a, b in f[::2]]; [big_glasses(A, s*.8, v, c+.5, s*.8, .1) for s in (1, -1)]; rf15(A, 0, v+2.05, c+.2, 0, 1.5)


def tubs(out):
    """Her two 25 mm tubs and the bridge between them ahead of her fore funnel, fenced with rolled mats, on posts from her deck."""
    A = P('Gun_Tubs'); A.crease = 32; out.append(A); x, z = TB; R = 1.75; arc = [(x+R*math.cos(a), z+R*math.sin(a)) for a in [-2.35+k*(2.35+2.2)/16 for k in range(17)]]; o = [(2.25, z-1.25)]+arc+[(1.6, z+1.85), (0, z+1.85)]; f = mirror(o); A.prism(f, TY-.1, TY-.002, 'grey', top=False); A.prism(f, TY-.002, TY, 'deck', bottom=False); A.tube([(a, TY-.05, b) for a, b in f], .045, 6, 'grey', closed=True)
    mats(A, whole(o[1:]), TY, 1.08, .085)
    for s in (1, -1):
        A.lathe([(.98, 0), (.98, .05), (.88, .07)], s*x, TY-.02, z, 'y', 32, 'grey'); [A.tube([(s*a, U(a, b)-.02, b), (s*a, TY-.1, b)], .085, 10, 'grey') for a, b in ((x+1.35, z-.9), (x+1.35, z+.9), (x-.4, z+1.5), (x-.2, z-1.5))]; A.rod((s*(x+1.35), U(5, z)+.15, z-.9), (s*(x+1.35), TY-.25, z+.9), .028, 6, 'grey'); A.rod((s*(x+1.35), U(5, z)+.15, z+.9), (s*(x+1.35), TY-.25, z-.9), .028, 6, 'grey'); [A.beam((s*(x-1.6), TY-.2, b), (s*(x+1.55), TY-.2, b), .08, .2, 'grey') for b in (z-.9, z+.9)]
        ladderway(A, s*(x+.55), z+3.6, U(4.6, z+3.6)+.02, z+1.55, TY, .55); ready_box(A, s*1.7, TY, z+1.4, .7, .55, .4, pi); ready_box(A, s*(x-1.3), TY, z+.9, .6, .5, .38, s*2.3); A.locker(s*.75, TY, z+1.4, .8, .5, .5, pi, 'grey')
    A.lathe([(.28, 0), (.28, .06), (.12, .16), (.1, 1.0), (.2, 1.06), (.2, 1.24), (0, 1.3)], 0, TY, z+1.1, 'y', 18, 'grey')


def boat_house(out):
    """The long house down her middle: her three funnels on it, her spare torpedoes under their covers, fan trunks and ventilators, the stage of mats at its after end."""
    A = P('Boat_Deck_House'); A.crease = 32; out.append(A); o = [(1.7, -14.0), (2.2, -13.4), (2.2, 18.6), (1.6, 19.4)]; walled(A, o, U, H1, ((4.75, tuple(t for i, t in enumerate(run_(1.4, 32.6, 1.5)) if i % 4 != 2)),), (4.2, 11.0, 18.2, 26.0), louv=((7.6, 4.9, .9, .6), (15.0, 4.9, .9, .6), (22.5, 4.9, .9, .6)), every=1.1)
    for s in (1, -1): lines_on(A, S_([(2.12, 12.6), (2.12, -13.3), (1.65, -13.9)], s), H1, h=.95, every=1.3); [A.rungs(s*2.22, U(2.2, z)+.2, H1, z, 'x+' if s > 0 else 'x-', .4, .33, .1) for z in (12.9, -3.0)]; steam(A, [(s*2.26, 4.1, 12.0), (s*2.26, 4.1, -12.6)], .06, .1, 1.3)
    for c, l, w in ((C1, 1.85, 1.62), (C2, 1.9, 1.62), (C3, 1.45, 1.4)):
        q = P('f'); q.crease = 32; tall_funnel(q, 0, H1-.02, 12.95, (l, w), 1.3, 2.2, ((.5, .09, H1+.6, 11.0, 'grey'), (-.5, .09, H1+.6, 11.0, 'grey'), (2.65, .1, H1+.6, 12.2, 'grey'), (-2.65, .1, H1+.6, 12.2, 'grey')))
        q.V = [(x, y, z+c-(y-H1)*.055) for x, y, z in q.V]; q.name = f'Funnel_{(C1, C2, C3).index(c)+1}'; q.stack = [Matrix.Identity(4)]; q.rec = [(r[0], *[([(a, b, d+c-(b-H1)*.055) for a, b, d in t] if t and isinstance(t[0], (tuple, list)) else t) if isinstance(t, (list, tuple)) else t for t in r[1:]]) for r in q.rec]; out.append(q)
        for s in (1, -1): [A.rod((s*w*.8, 10.2, c+d*.8), (s*2.1, H1+.03, c+d*3.0), .014, 4, 'rail') for d in (1, -1)]
    y = H1
    # the spare fish, two to a side of the middle, under a cover's ridge
    for z in (10.3,):
        A.box(2.5, .9, 3.6, 0, y+.45, z, .05, 'grey'); [A.tube([(x, y+.93, z+q), (x, y+1.18, z+q)], .04, 6, 'grey') for x in (-.75, 0, .75) for q in (-1.1, 1.1)]
        for x in (-.75, 0, .75): A.lathe([(0, -3.05), (.05, -3.0), (.12, -2.75), (.22, -2.3), (.265, -1.7), (.265, 2.2), (.25, 2.5), (.15, 2.78), (0, 2.85)], x, y+1.42, z, 'z', 18, 'dark'); [A.ring(.272, .016, x, y+1.42, z+q, 'z', 18, 5, 'grey') for q in (-1.1, 0, 1.1)]; [A.beam((x+.1*math.cos(r), y+1.42+.1*math.sin(r), z-2.75), (x+.3*math.cos(r), y+1.42+.3*math.sin(r), z-2.75), .02, .36, 'dark') for r in (0, pi/2, pi, 1.5*pi)]
    A.lathe([(.22, 0), (.22, .08), (.14, .2), (.12, 2.6), (0, 2.6)], 1.7, y, 13.2, 'y', 14, 'grey'); A.tube([(1.7, y+.6, 13.2), (1.0, y+3.0, 11.2)], .07, 8, 'grey'); A.rod((1.7, y+2.55, 13.2), (1.0, y+3.0, 11.2), .015, 4, 'rail'); fn.block(A, 1.0, y+2.75, 11.2, .1)
    # fan trunks, ventilators and the galley's cover between the funnels
    for z, w, h, l in ((7.2, 1.0, 2.1, .75), (.7, .75, 1.6, .6), (-5.6, .85, 2.0, .7)): walled(A, [(w-.15, z-l), (w, z-l+.15), (w, z+l-.15), (w-.15, z+l)], y, y+h, ((y+h-.6, (.7,)),), (), every=.6); A.box(w*2.2, .08, l*2.2, 0, y+h+.05, z, .02, 'grey'); louvred_head(A, 0, y+h+.05, z, w*.8, l*.8, .5) if h > 1.8 else None
    A.box(2.3, .7, 3.2, 0, y+.35, -2.5, .05, 'grey'); A.front([(-1.2, y+.7), (-.9, y+1.15), (.9, y+1.15), (1.2, y+.7)], 3.3, -2.5, mat='canvas')
    for s in (1, -1): goose(A, s*1.5, y, 1.3, s*.5, .26, 1.7, 1.0, .5); goose(A, s*1.5, y, -11.0, s*2.6, .26, 1.7, 1.0, .5); mushroom(A, s*1.6, y, 8.8, .24, .7); mushroom(A, s*1.6, y, -5.6, .24, .7); A.locker(s*1.6, y, -4.9+1.1, .9, .5, .5, s*pi/2, 'grey')
    mats(A, [(2.08, -11.9), (2.08, -13.4), (1.6, -13.9), (-1.6, -13.9), (-2.08, -13.4), (-2.08, -11.9)], y, 1.1, .085); sight95(A, 0, y, -12.7, pi)


def waist(out):
    A = P('Waist'); out.append(A)
    for z in TZ: v = U(0, z); A.lathe([(1.35, v-.05), (1.3, v+.05), (1.22, v+.42), (1.3, v+.5), (1.3, v+.55), (0, v+.55)], 0, 0, z, 'y', 40, 'grey'); [A.beam((1.27*math.cos(a), v+.02, z+1.27*math.sin(a)), (1.22*math.cos(a), v+.44, z+1.22*math.sin(a)), .06, .03, 'grey') for a in [2*pi*k/12 for k in range(12)]]; A.tube([(3.4*math.sin(a), U(3.4*abs(math.sin(a)), z+3.4*math.cos(a))+.025, z+3.4*math.cos(a)) for a in [2*pi*k/52 for k in range(52)]], .028, 4, 'dark', closed=True)
    H_.battens(A, ((-49.5, ZB-.3),)); H_.rails(A, ((ZB-2.0, -58.0),)); H_.deck_gear(A, (21.8, 9.4, -4.0, -16.0, -28.0, -46.0), (23.4, 7.6, -14.4, -30.0, -44.6), ((4.4, 28.0, .24, .75), (4.8, 21.4, .22, .7), (3.6, -16.4, .24, .75), (4.2, -24.2, .22, .7), (3.3, -34.0, .24, .75), (3.6, -38.4, .22, .7)), ((3.0, 28.4, .75, 1.0), (-3.0, 28.4, .75, 1.0), (3.6, 13.2, .7, .9), (3.4, -1.0, .7, .9), (3.4, -21.0, .75, 1.0), (-3.4, -21.0, .75, 1.0)), ((3.3, -23.0, 1.57),), ((2.9, 12.0, 1.0, .6, .9), (2.8, -9.4, 1.0, .6, .9)))
    for s in (1, -1): torpedo_rails(A, [(s*2.9, 27.5), (s*2.9, 21.0), (s*3.1, 15), (s*3.1, -14), (s*2.7, -20.0)], U, .4)
    B = P('Boats'); out.append(B)
    for s in (1, -1):
        for i, (z, l) in enumerate(((11.2, 7.0), (2.2, 8.6), (-7.4, 8.4))):
            x = s*4.75; v = MY(z)+1.85; (fn.motor_boat(B, x, v, z, 0, 8.4, 2.1, 1.15) if s < 0 and i == 2 else fn.open_boat(B, x, v, z, l, 2.1, .85, 0)); a = s*(ME(z)-.35)
            davits(B, a, z, l, MY(z), x+s*.15, v+.1, 4.4, .4); [B.tube([(a, MY(z)+3.4, z+e*.4*l), (a+s*.05, MY(z)+1.5, z-e*.4*l)], .05, 8, 'wood') for e in (-1, 1)]
            for e in (-.27, .27): [B.rod((x+q*.7, U(4.6, z)-.02, z+e*l+d*.35), (x+q*.25, v+.02, z+e*l+d*.08), .045, 6, 'grey') for q in (-1, 1) for d in (-1, 1)]; B.beam((x-.6, v+.02, z+e*l), (x+.6, v+.02, z+e*l), .14, .12, 'wood')


def after_house(out):
    """Her after house: closed in the middle, its ends a deck on pillars with a 14 cm on either; between the guns the tower of her after control, two stages fenced with mats, a searchlight on its head; her raked mainmast."""
    A = P('After_House'); A.crease = 32; out.append(A)
    walled(A, [(1.5, -29.0), (2.0, -28.6), (2.0, -23.2), (1.4, -22.6)], U, HA, ((4.75, (1.5, 2.6, 4.2, 5.2)),), (3.4,), louv=((6.3, 4.6, .6, .5),)); walled(A, [(1.4, -41.0), (1.8, -40.6), (1.8, -34.2), (1.4, -33.8)], U, HA, ((4.75, (1.4, 2.6, 4.6, 5.8)),), (3.6,)); walled(A, [(1.3, -49.4), (1.75, -48.8), (1.75, -46.4), (1.3, -46.0)], U, HA, ((4.75, (1.0, 2.4)),), (1.8,))
    f = mirror([(1.6, -49.7), (2.3, -49.0), (2.6, -47.0), (2.75, -44.0), (2.6, -40.4), (2.6, -35.4), (2.75, -31.6), (2.6, -28.4), (2.2, -22.9), (1.5, -22.3)]); A.prism(f, HA-.1, HA-.002, 'grey', top=False); A.prism(f, HA-.002, HA, 'lino', bottom=False); A.tube([(a, HA-.05, b) for a, b in f], .045, 6, 'grey', closed=True); f2 = f+[f[0]]
    for s in (1, -1):
        lines_on(A, S_([(2.52, -28.3), (2.12, -22.9)], s), HA, h=.95, every=1.0); lines_on(A, S_([(1.55, -49.6), (2.22, -48.95), (2.5, -47.0)], s), HA, h=.95, every=1.0); lines_on(A, S_([(2.5, -40.4), (2.5, -35.3)], s), HA, h=.95, every=1.1)
        for z in (-30.0, -31.6, -33.0, -41.9, -43.6, -45.2): x = 2.45; A.tube([(s*x, U(x, z)-.02, z), (s*x, HA-.1, z)], .085, 10, 'grey'); A.lathe([(.18, 0), (.18, .04), (.1, .12)], s*x, U(x, z), z, 'y', 12, 'grey')
        for a, b in ((-30.0, -33.0), (-41.9, -45.2)): A.rod((s*2.45, U(2.4, a)+.2, a), (s*2.45, HA-.2, (a+b)/2), .025, 6, 'grey'); A.rod((s*2.45, U(2.4, b)+.2, b), (s*2.45, HA-.2, (a+b)/2), .025, 6, 'grey')
        ladderway(A, s*3.05, -26.6, U(3, -26.6)+.02, -28.6, HA, .55); A.locker(s*1.8, HA, -37.0, 1.0, .5, .6, s*pi/2, 'grey'); A.locker(s*2.0, HA, -40.2, .9, .5, .6, s*pi/2, 'grey'); mushroom(A, s*1.7, HA, -27.8, .22, .6); [A.locker(s*.9, U(1, z), z, .9, .55, 1.0, s*pi/2, 'grey') for z in (-31.0, -43.0)]; raft(A, s*2.08, 4.45, -25.6, s*pi/2, 1.3, 1.0)
        for v in (4.1, 4.45): A.tube([(s*2.3, v, -40.3), (s*2.3, v, -34.6)], .05, 7, 'wood'); [A.box(.5, .05, .06, s*2.05, v-.09, z, .01, 'grey') for z in (-39.6, -37.4, -35.2)]
    for z in ZG[2:]: A.lathe([(1.5, HA-.1), (1.5, HA), (1.42, HA+.02), (0, HA+.02)], 0, 0, z, 'y', 44, 'grey'); A.lathe([(.9, U(0, z)-.03), (.9, HA-.1)], 0, 0, z, 'y', 30, 'grey')
    walled(A, [(.9, -26.0), (1.2, -25.8), (1.2, -23.6), (.9, -23.4)], HA-.02, HA+2.5, ((HA+1.6, (.7, 1.7)),), (1.2,), every=.7); A.tube([(.5, HA+2.45, -25.4), (.5, HA+3.6, -25.4), (.5, HA+3.75, -25.6)], .11, 10, 'grey'); louvred_head(A, -.4, HA+2.5, -24.4, .5, .5, .6)
    B = P('After_Control'); B.crease = 32; out.append(B); y1, y2 = HA+2.3, HA+4.75; walled(B, [(.8, -39.9), (1.05, -39.7), (1.05, -35.9), (.8, -35.7)], HA-.02, y1, ((HA+1.5, (.9, 2.6)),), (1.8,), every=.8); q = mirror([(1.5, -38.4), (1.75, -38.0), (1.75, -35.8), (1.3, -35.2)]); B.prism(q, y1-.1, y1, 'grey'); mats(B, [(a, b) for a, b in q], y1, 1.08, .085, True); [knee(B, (s*1.03, z), (s*1.7, z), y1-.1, .6, .045, True, .1) for s in (1, -1) for z in (-36.2, -37.6)]; rf15(B, 0, y1+.35, -36.8, 0, 2.0); B.lathe([(.6, 0), (.6, .35), (0, .35)], 0, y1, -36.8, 'y', 26, 'grey')
    B.lathe([(.78, y1-.2), (.78, y2-.55), (1.35, y2-.1), (1.42, y2-.08), (1.42, y2), (0, y2)], 0, 0, -39.0, 'y', 40, 'grey'); [B.ring(r, .02, 0, v, -39.0, 'y', 40, 5, 'grey') for r, v in ((.79, y1+.9), (.8, y2-.56))]; mats(B, [(1.36*math.cos(a), -39.0+1.36*math.sin(a)) for a in [2*pi*k/28 for k in range(28)]], y2, 1.02, .08, True); B.lathe([(.55, 0), (.55, .06), (.45, .08), (0, .08)], 0, y2, -39.0, 'y', 26, 'grey'); LAMPS.append(('sl_jpn110', 0, y2+.08, -39.0, 1))
    with B.at(T(0, HA+.05, -39.0) @ RY(pi)): B.rungs(0, .3, y2-HA+.3, .8, 'z+', .38, .32, .12)
    M = P('Mainmast'); M.crease = 34; out.append(M); z = -34.4; at = lambda v: z-(v-HA)*.06; us.pole(M, (0, HA, z), (0, 26.0, at(26.0)), table([(HA, .2), (12, .17), (18, .12), (26, .05)]), 16); M.lathe([(.38, 0), (.38, .06), (.23, .22)], 0, HA, z, 'y', 18, 'grey')
    for v, h in ((18.6, 3.0), (22.8, 1.6)): us.yard_on(M, v, at(v), h, .05, (.35, .6, .85)); [M.rod((q*h*.62, v, at(v)), (0, v+1.3, at(v+1.3)), .011, 4, 'rail') for q in (-1, 1)]
    for v in run_(HA+.5, 22, .36): M.tube([(-.14, v, at(v)+.14), (-.14, v, at(v)+.27), (.14, v, at(v)+.27), (.14, v, at(v)+.14)], .011, 4, 'rail')
    [M.rod((s*.06, 15.5, at(15.5)), (s*2.5, HA+.03, z+d), .016, 5, 'rail') for s in (1, -1) for d in (-5.2, 5.6)]; M.lathe([(.06, 0), (.06, .06), (0, .1)], 0, 26.0, at(26), 'y', 8, 'grey')


def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); H_.deck_gear(F, (-55.0, -65.4), (-52.6, -63.4, -67.2), ((2.6, -51.4, .24, .75), (1.2, -56.8, .22, .7), (2.4, -61.6, .22, .7)), ((0, -52.6, .8, 1.1), (0, -59.6, .75, 1.0), (0, -66.2, .6, .8)), ((2.2, -54.8, 1.57), (1.5, -58.4, .3)), ((3.0, -57.6, 1.0, .55, .6),)); o = [(ME(z)-.12, z) for z in (-58.0, -62, -66, -68.6, -69.8)]+[(.6, -71.0)]; lines_on(F, whole(o), lambda x, z: U(abs(x), z)-.01, h=1.0, every=1.3)
    z = -62.6; v = U(0, z); F.lathe([(.55, -.03), (.55, .06), (.42, .11), (.31, .22), (.27, .55), (.32, .74), (.42, .8), (.42, .9), (0, .98)], 0, v, z, 'y', 28, 'grey')
    for q in (-1, 1):
        F.lathe([(0, 0), (.23, .01), (.25, .05), (.25, .98), (.19, 1.09), (.08, 1.13), (.08, 1.22), (0, 1.23)], q*.42, U(0, -69.4), -69.4, 'y', 18, 'grey')
        for k in range(4): F.lathe([(0, 0), (.2, 0), (.225, .03), (.225, .72), (.2, .75), (0, .75)], q*(3.1-.0*k), U(3, -60)+.0, -59.6-.52*k, 'y', 16, 'dark')
        F.tube([(q*2.75, U(3, -60), -59.2), (q*2.75, U(3, -60)+.62, -59.2), (q*2.75, U(3, -60)+.62, -61.6), (q*2.75, U(3, -60), -61.6)], .025, 5, 'grey'); x = q*3.6; b = U(3.6, -56); F.tube([(x, b, -55.8), (x, b+2.0, -55.8), (x+q*.2, b+2.6, -55.8), (x+q*1.0, b+2.9, -55.8)], .06, 8, 'grey'); fn.block(F, x+q*.95, b+2.7, -55.8, .09)


def rigging(out):
    w = P('Rigging'); out.append(w); fz = lambda y: 38.9-(y-U(0, 38.9))*.035; mz = lambda y: -34.4-(y-HA)*.06
    def aerial(A, B, sag=.6, n=14, ins=(.05, .95)):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .01, 4, 'rail')
        for t in ins:
            for d in (-.01, 0, .01): c = pt(t+d); w.lathe([(0, -.06), (.045, -.035), (.045, .035), (0, .06)], c[0], c[1], c[2], 'z', 7, 'dark')
    for s in (1, -1):
        aerial((s*3.6, 26.6, fz(26.6)), (s*2.7, 18.6, mz(18.6))); aerial((s*1.5, 31.5, fz(31.5)), (s*1.3, 22.8, mz(22.8)), .9); [w.rod((s*3.9*t, 26.5, fz(26.6)), (s*(1.6+1.0*t), FL+1.1, 38.4+1.6*t), .009, 3, 'rail') for t in (.4, .55, .7, .85)]
        for d in (-6.4, -8.6): w.rod((s*.08, 27.5, fz(27.5)), (s*(ME(31)-.2), (FC(32) if d > -7 else MY(29))+.03, 38.9+d-.5), .012, 4, 'rail')
    g = lambda a, b, d: w.tube([(b[0]*t, lerp(a[1], b[1], t)-d*t*(1-t), lerp(a[2], b[2], t)) for t in [i/8 for i in range(9)]], .01, 4, 'rail'); g((0, 34.6, fz(34.6)), (.24, U(0, 70.2)+4.2, 70.8), 3.0); aerial((0, 34.4, fz(34.4)), (0, 25.8, mz(25.8)), 1.0); g((0, 25.8, mz(25.8)), (.24, U(0, -70)+4.2, -70.6), 2.0)
    w.tube([(0, FC(ZB)+.9, ZB-.9), (0, TY+1.3, TB[1]+1.2)], .045, 7, 'grey')                # the rail over her fore bank that its fish were slung from


def build():
    out = []; LAMPS.clear(); H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=30); H.crease = 40; out.append(H); dk(top, lambda z: 'lino' if ZB < z < 56 else 'grey', 14); dk(low, lambda z: 'lino' if -49.6 < z < ZB else 'grey')
    for f in (underwater, sides, forecastle, break_, bridge_, mast_, tubs, boat_house, waist, after_house, quarterdeck, rigging): f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'g140s': 34})
