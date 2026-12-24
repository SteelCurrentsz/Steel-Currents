"""Steel Currents: Naval Battles. USS Fletcher (DD-445) as she was built, 1942: the
round-bridged, high-directored first Fletchers, five single 5"/38s, two quintuple
banks of tubes, a twin Bofors aft and six Oerlikons.

Off the Navy's booklet of general plans for the class (see fletcher_lines.py) and
the Navy's photographs of her. Positions are read off the plans in frames (Z) and
feet (FT). Her two 36-inch searchlights, on their platform before her forward stack,
and the signal lights in her wings are the game's own, which train and light
(shared/lampSeats.js)."""
from usn import *
from hullform import number, FT
from fletcher_lines import L, STATIONS, STERN
from parts import onside, anchor, bilge_keel, rudder, yard
import guns as light

Z = L.z
DK = lambda x, z: L.deck(x, z)
ED = L.edge
SD = lambda z: 6.19+(max(z, 15.6)-18)*.0331                    # superstructure deck
MR = lambda z: 5.26+(z+2.9)*.0243                              # top of her midship deckhouse
CR = 5.2                                                       # of the casing under her after bank
AR = 4.8                                                       # of her after deckhouse
NB, RF = 8.70, 11.05                                           # her navigating bridge, her pilothouse's top

KINDS = {**{k: v for k, v in {'dp30': (five38e, 1), 'tt5': (quint, 5), 'tt5s': (quint_shield, 5)}.items()}, 'aa2': light.KINDS['aa2'], 'aa1': light.KINDS['aa1']}
SEATS = [('dp30', 'Gun_51', 0, DK(0, Z(32.75))+.02, Z(32.75), 0), ('dp30', 'Gun_52', 0, SD(Z(46.58))+.08, Z(46.58), 0), ('dp30', 'Gun_53', 0, AR+.08, Z(140.95), 0),
         ('dp30', 'Gun_54', 0, AR+.08, Z(164.08), pi), ('dp30', 'Gun_55', 0, DK(0, Z(179))+.02, Z(179), pi),
         ('tt5', 'Tubes_1', 0, MR(2.05)+.2, Z(100.74), 0), ('tt5s', 'Tubes_2', 0, CR+.1, Z(125.6), 0),
         ('aa2', 'Bofors', 0, 7.06, Z(154.6), pi)]
for sg, s in ((1, 'P'), (-1, 'S')):
    SEATS += [('aa1', f'Oerlikon_{s}1', sg*3.12, SD(25.5)+.1, 25.5, sg*.7), ('aa1', f'Oerlikon_{s}2', sg*4.36, DK(4.36, -11.64)+.06, -11.64, sg*pi/2), ('aa1', f'Oerlikon_{s}3', sg*4.36, DK(4.36, -14.09)+.06, -14.09, sg*pi/2)]

VIEWS = {'bow': ((34, 15, 92), (0, 5, 14), 34), 'quarter': ((-36, 17, -92), (0, 4, -14), 34), 'port': ((150, 8, 0), (0, 7, 0), 45), 'stbd': ((-150, 8, 0), (0, 7, 0), 45), 'top': ((0, 160, 0), (0, 0, .01), 40),
         'bridge': ((17, 16, 46), (0, 8.5, 20), 32), 'bridgeaft': ((-19, 20, -2), (0, 9.5, 15), 36), 'waist': ((19, 14, -2), (0, 6, 0), 46), 'waist2': ((-19, 14, -20), (0, 6, -8), 46), 'aft': ((16, 13, -44), (0, 5, -27), 38), 'stern': ((11, 8.5, -68), (0, 3, -50), 36),
         'fcsl': ((10, 11, 62), (0, 5.5, 45), 38), 'under': ((26, -12, -82), (0, -2, -42), 36), 'boat': ((14, 9, 22), (4.2, 6.6, 13), 26), 'mast': ((14, 22, 30), (0, 19, 15), 42), 'bowlow': ((20, 1.5, 78), (0, 3, 44), 34)}


def both(half, f=Z):
    """An outline from its port side, [(x, frame)...] aft to forward, as [(x, z)...] all round."""
    a = [(x, f(q)) for x, q in half]; return a+[(-x, z) for x, z in reversed(a) if abs(x) > 1e-6]


def bow_round(half, aft, spring, fore, n=9, corner=0.0, m=4):
    """Straight sides from `aft` to `spring` (frames) and a round front out to `fore`; after corners rounded by `corner` metres. As [(x, z)] port side, aft to forward."""
    out = []; za, zs, zf = Z(aft), Z(spring), Z(fore)
    if corner:
        for i in range(m+1): a = pi/2*i/m; out.append((half-corner+corner*math.sin(a), za+corner-corner*math.cos(a)))
    else: out.append((half, za))
    for i in range(n+1): a = pi/2*i/n; out.append((half*math.cos(a), zs+(zf-zs)*math.sin(a)))
    out[-1] = (0.0, zf); return out


def mirror(a): return a+[(-x, z) for x, z in reversed(a) if abs(x) > 1e-6]


def house(p, out, y0, y1, mat='grey', top='deck', lip=.05, over=0.0):
    """A deckhouse: its walls, its roof plate standing out by `lip`, a rubbing strake at its foot."""
    p.prism(out, y0, y1, mat, bottom=False, top=False)
    p.prism(out, y1, lambda x, z: (y1(x, z) if callable(y1) else y1)+.001, top, bottom=False)
    ring = [(x, (y1(x, z) if callable(y1) else y1), z) for x, z in out]; p.tube(ring, .035, 5, 'grey', closed=True)


def deck_plate(p, out, y, th=.08, mat='deck', edge=True, bottom='grey'):
    """A deck standing out over what carries it: its plate, its edge angle."""
    f = (lambda x, z: y(x, z)-th) if callable(y) else y-th
    p.prism(out, f, y, bottom, top=False); p.prism(out, y, (lambda x, z: y(x, z)+.001) if callable(y) else y+.001, mat, bottom=False)
    if edge: p.tube([(x, (y(x, z) if callable(y) else y)-.01, z) for x, z in out], .035, 5, 'grey', closed=True)


def lines_on(p, pts, y, **k): stanchions(p, [(x, y(x, z) if callable(y) else y, z) for x, z in pts], **k)


def build():
    out = []
    H = P('Hull'); L.shell(H, STATIONS, STERN); H.crease = 40; out.append(H)
    underwater(out); fittings(out); forward(out); bridge(out); aloft(out); midships(out); after(out); quarterdeck(out)
    return out, stand(out)


def stand(parts):
    """Each mounting as two nodes on its seat, turned to its rest; drawn once a kind and copied."""
    made = {}
    for kind, name, x, y, z, rest in SEATS:
        if kind not in made: b, g = P(kind), P(kind+'_g'); tr = KINDS[kind][0](b, g); turn_out(b); turn_out(g); made[kind] = (b, g, tr)
        b, g, _ = made[kind]
        for src, nm in ((b, name), (g, name+'_Guns')):
            if not src.V: continue
            q = P(nm); M = T(x, y, z) @ RY(rest); q.V = [tuple(M @ Vector(v)) for v in src.V]; q.F, q.M, q.mats, q.solid = src.F, src.M, src.mats, True; q.crease = 26 if kind == 'dp30' else 35; parts.append(q)
    return {k: v[2] for k, v in made.items()}


# ---- below her waterline ---------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); out.append(K); y = lambda h: h*FT-4.0
    # her skeg, down to her base line, its after edge rounded
    a = [(Z(147), -3.99)]+[(Z(f), y(L.k(f)+.25)) for f in (152, 158, 164, 170, 176, 179.5)]; prof = [(Z(147), -4.0), (Z(177.6), -4.0), (Z(178.2), -3.93), (Z(178.7), -3.4), (Z(179.6), y(5.3))]
    K.side(prof+a[::-1][1:-1], .37, 0, mat='hull', c=.12)
    bilge_keel(K, L, Z(137), Z(60), y=lambda z: y(3.35), d=.62)
    # her sound dome, streamlined
    for k in (0,):
        rings = []; n = 14
        for i in range(n+1):
            t = i/n; w = 1.4845*math.sqrt(t)-.63*t-1.758*t*t+1.4215*t**3-.5075*t**4; z = Z(24)-t*(Z(24)-Z(26.8)); r = max(.012, .62*w)
            rings.append([(r*math.cos(b), max(-4.86, -4.5-min(.36, r*1.6)*max(0, math.sin(b))) if math.sin(b) > 0 else -3.7, z) for b in [2*pi*q/20 for q in range(20)]])
        K.loft(rings, 'hull')
    # her shafts, their bossings, the V struts that carry them
    for sg in (1, -1):
        x = sg*2.62; A, B = (sg*2.5, y(3.35), Z(169.5)), (x, y(1.73), Z(199.1))
        K.tube([A, B], .165, 14, 'hull'); d = Vector(B)-Vector(A)
        at = lambda f: Vector(A)+d*((f-169.5)/(199.1-169.5))
        def boss(f, r, L_): c = at(f); K.tube([c-d.normalized()*L_/2, c-d.normalized()*L_*.42, c+d.normalized()*L_*.42, c+d.normalized()*L_/2], r, 16, 'hull')
        # the bossing where she comes out of her plating
        c = at(171.5); K.tube([at(165)+Vector((0, .1, 0)), at(168.5)+Vector((0, .04, 0)), at(171.5), at(173.2)], .3, 16, 'hull')
        for f, inn, outb in ((197.4, .95, 3.35), (183.2, 1.35, 3.55)):
            boss(f, .27, .95); c = at(f)
            for X in (inn, outb):
                e = Vector((sg*X, 0, c.z+.05)); e.y = next(yy for yy in [c.y+.02*k for k in range(400)] if L.half(e.z, yy) > X)+.12
                foil(K, c, e, .62, .1)
    # her rudder on its stock, the horn over it
    rudder(K, [(-4.55, Z(203.3)), (-3.2, Z(202.7)), (-1.33, Z(202.2))], [(-4.55, Z(207.6)), (-3.6, Z(208.7)), (-2.2, Z(208.95)), (-1.33, Z(208.7))], .42)
    K.lathe([(.3, -1.4), (.3, -.7)], 0, 0, Z(204.2), 'y', 20, 'hull')


def foil(p, a, b, chord, th):
    """A strut arm, streamlined, from a to b, its chord along her."""
    prof = [(t, 1.4845*math.sqrt(t)-.63*t-1.758*t*t+1.4215*t**3-.5075*t**4) for t in (0, .04, .14, .3, .55, .8, 1)]
    u = (b-a).normalized(); s = u.cross(Vector((0, 0, 1))).normalized(); rs = []
    for c in (a, b): h = [(th*k, chord*(.4-t)) for t, k in prof]; rs.append([tuple(c+s*w+Vector((0, 0, q))) for w, q in h]+[tuple(c-s*w+Vector((0, 0, q))) for w, q in reversed(h[1:-1])])
    p.loft(rs, 'hull')


# ---- on her hull and her weather deck ------------------------------------------------------------------------
BW0, BW1 = Z(99.2), Z(75.6)                                    # her waist's bulwark
TUB = [(2.75, -10.3), (3.4, -9.45), (4.6, -9.2), (5.35, -9.42), (5.72, -10.1), (5.72, -15.6), (5.35, -16.3), (4.6, -16.52), (3.4, -16.3), (2.75, -15.4)]      # an Oerlikon pair's shield


def edge_run(z0, z1, inn=.09, step=1.6):
    n = max(2, round(abs(z1-z0)/step)); return [(ED(z)-inn, z) for z in [lerp(z0, z1, i/n) for i in range(n+1)]]


def fittings(out):
    F = P('Hull_Fittings'); out.append(F)
    # the half round at her deck edge, all the way round her
    zs = [z for _, _, z in L.top]; top = [(x, y, z) for x, y, z in L.top]
    F.tube([(x+.01, y+.012, z) for x, y, z in top if x > .02 or z > 50]+[(-x-.01, y+.012, z) for x, y, z in reversed(top) if x > .02 or z > 50], .045, 6, 'grey', closed=True)
    F.tube([(0, L.y(h), L.z(L.stem(h))+.01) for h in (2, 6, 10, 14, 18, 22, 26, 30, 31.7)], .06, 8, 'hull')
    # anchors in their hawse pipes, their chain to the capstan
    anchor(F, L, Z(3.6), 4.55, .62)
    c = Z(15.6); y = DK(0, c)
    F.lathe([(.62, -.03), (.62, .05), (.5, .08), (.42, .16), (.3, .24), (.27, .5), (.31, .68), (.44, .76), (.44, .86), (.36, .92), (0, .94)], 0, y, c, 'y', 28, 'grey')
    for k in range(8): a = 2*pi*k/8; F.beam((.29*math.cos(a), y+.24, c+.29*math.sin(a)), (.33*math.cos(a), y+.68, c+.33*math.sin(a)), .05, .05, 'grey'); F.cube(.1, .07, .1, .4*math.cos(a), y+.81, c+.4*math.sin(a), 'dark', RY(-a))
    for sg in (1, -1):
        h = (sg*.98, Z(6.0)); w = (sg*.44, Z(13.2)); n = 9
        F.cable([(lerp(h[0], w[0], i/n), DK(lerp(h[0], w[0], i/n), lerp(h[1], w[1], i/n))+.07, lerp(h[1], w[1], i/n)) for i in range(n+1)]+[(sg*.3, DK(0, c+.75)+.2, c+.5)], .042)
        F.lathe([(.27, 0), (.27, .1), (.19, .17), (.12, .17), (.12, .02), (0, .02)], sg*1.0, DK(1, Z(5.6)), Z(5.6), 'y', 18, 'grey')
        z = Z(9.2); F.box(.26, .22, .5, sg*.72, DK(.7, z)+.12, z, .03, 'grey'); F.beam((sg*.72, DK(.7, z)+.2, z), (sg*.72, DK(.7, z)+.42, z-.25), .05, .05, 'dark')     # chain stoppers
        z = Z(13.6); F.lathe([(.17, 0), (.17, .2), (.23, .24), (.23, .3), (0, .33)], sg*.42, DK(.4, z), z, 'y', 14, 'grey')                                             # chain pipes
        for f in (2.0, 9.5, 24.5, 53.0, 118.5, 169, 193.5): z = Z(f); a = math.atan2(ED(z-.4)-ED(z+.4), .8); chock(F, sg*(ED(z)-.17), DK(ED(z)-.17, z), z, -sg*a)
        for f in (14.8, 48.0, 119.5, 170.6, 198.6): z = Z(f); a = math.atan2(ED(z-.4)-ED(z+.4), .8); bitt(F, sg*(ED(z)-(.5 if f != 119.5 else .55)), DK(ED(z)-.5, z), z, -sg*a, gap=.56)
        # propeller guards on her quarters
        g = [(ED(Z(f))+o, 1.25, Z(f)) for f, o in ((195.2, -.12), (196.4, .55), (198.2, .86), (201.2, .9), (203.4, .72), (204.8, -.1))]; F.tube([(sg*a, b, q) for a, b, q in g], .06, 8, 'grey')
        for f in (197.6, 199.8, 202.2): F.rod((sg*(ED(Z(f))-.1), 2.2, Z(f)), (sg*(ED(Z(f))+.84), 1.28, Z(f)), .045, 6, 'grey')
        # scuppers and overboard discharges along her side
        for f, yy in ((30, 3.7), (56, 2.9), (88, 1.2), (98, 1.3), (112, 1.1), (121, 1.2), (134, 1.0), (156, 1.1), (174, 1.2)):
            x, a, b = onside(L, Z(f), yy); F.push(T(sg*(x-.02), yy, Z(f)) @ RY(sg*(pi/2-a))); F.lathe([(.13, 0), (.13, .05), (.09, .05), (.09, .01), (0, .01)], seg=14, mat='hull'); F.pop()
    N_ = P('Hull_Number'); N_.solid = True; out.append(N_); number(N_, L, '445', Z(9.6), 2.05, 1.22); number(N_, L, '445', Z(207.0), 1.35, .62)
    # jackstaff, her bow light and the breakwater ahead of 51
    F.tube([(0, DK(0, 56.4)-.02, 56.4), (0, DK(0, 56.4)+2.9, 56.5)], .032, 8, 'grey'); F.lathe([(.05, 0), (.05, .05), (0, .08)], 0, DK(0, 56.4)+2.9, 56.5, 'y', 8, 'grey')
    for sg in (1, -1):
        A, B = (.03, Z(23.6)), (3.35, Z(26.3)); n = 7
        q = [(sg*lerp(A[0], B[0], i/n), lerp(A[1], B[1], i/n)) for i in range(n+1)]
        F.wall(q if sg < 0 else q[::-1], lambda x, z: DK(x, z)-.03, lambda x, z: DK(x, z)+.78*(1-.45*(abs(x)/3.4)**2), .04)
        F.tube([(x, DK(x, z)+.78*(1-.45*(abs(x)/3.4)**2), z) for x, z in q], .035, 6, 'grey')
        for i in (1, 3, 5): x, z = q[i]; F.side([(z-.06, DK(x, z)-.02), (z-.62, DK(x, z)-.02), (z-.06, DK(x, z)+.62*(1-.45*(abs(x)/3.4)**2))], .035, x, mat='grey')
    # on her forecastle: hatch, vents, mushroom heads, reels
    hatch(F, .55, DK(.5, Z(20.8)), Z(20.8), .62, .95); mushroom(F, -.6, DK(.6, Z(18.2)), Z(18.2), .2, .62); mushroom(F, .9, DK(.9, Z(27.9)), Z(27.9), .24, .7); mushroom(F, -1.0, DK(1, Z(26.9)), Z(26.9), .2, .6)
    F.lathe([(.2, 0), (.2, .3), (.1, .34), (.1, .8), (.22, .84), (.22, .9), (0, .92)], -.62, DK(.6, Z(17)), Z(17), 'y', 16, 'grey')        # her capstan's controller
    hosereel(F, 1.55, DK(1.5, Z(40.4)), Z(40.4), pi/2)
    # her lifelines, stopping at her bulwark, her gun tubs and round her stern
    for sg in (1, -1):
        for a, b in ((Z(-1.2), BW1-.1), (BW0-.15, -9.0), (-16.75, Z(206.5))):
            r = edge_run(a, b); lines_on(F, [(sg*x, z) for x, z in r], lambda x, z: DK(x, z)-.01)
    st = [(L.half(z, 9)-.09, z) for z in (Z(206.5), Z(208), Z(209.2), Z(210.2), Z(211.0))]; st = [(max(0, x), z) for x, z in st]
    for sg in (1, -1): lines_on(F, [(sg*x, z) for x, z in st], lambda x, z: DK(x, z)-.01, every=1.4)
    lines_on(F, [(x, Z(211.95)+.05) for x in (-1.25, 0, 1.25)], lambda x, z: DK(x, z)-.01, every=1.25)
    # her waist's bulwark, bolted to her deck edge, with its stays and the ramp of its ends
    n = 16; zs = [BW0+.02]+[lerp(BW0+1.5, BW1-.2, i/n) for i in range(n+1)]
    H_ = lambda z: .98 if z > BW0+1.4 else lerp(.12, .98, max(0, (z-BW0)/1.5))
    for sg in (1, -1):
        q = [(sg*(ED(z)-.03), z) for z in zs]; F.wall(q if sg > 0 else q[::-1], lambda x, z: DK(9, z)-.05, lambda x, z: DK(9, z)+H_(z), .035)
        F.tube([(x, DK(9, z)+H_(z), z) for x, z in q], .045, 6, 'grey')
        for x, z in q[1:]: F.front([(x-sg*.03, DK(9, z)), (x-sg*.42, DK(9, z)+.02), (x-sg*.08, DK(9, z)+.86), (x-sg*.03, DK(9, z)+.86)], .03, z, mat='grey')
        for i in range(3, n, 4): z = (zs[i]+zs[i+1])/2; F.cube(.02, .16, .62, sg*(ED(z)-.018), DK(9, z)+.17, z, 'dark')         # freeing ports


# ---- her forward deckhouse and what stands on it --------------------------------------------------------------------
HF = [(3.84, 72.6), (3.78, 68), (3.54, 60), (3.30, 53), (3.22, 50.5), (3.02, 47.3), (2.45, 44.2), (1.78, 41.9)]


def forward(out):
    A = P('Deckhouse_Forward'); out.append(A); w = both(HF); sd = lambda x, z: SD(z)
    A.prism(w, lambda x, z: DK(x, z)-.06, sd, 'grey', top=False, bottom=False)
    A.tube([(x*1.004, DK(x, z)+.03, z) for x, z in w], .04, 5, 'grey', closed=True)
    # the superstructure deck over it, out to the wings abaft
    D_ = [(4.78, 74.4), (4.72, 72.4), (3.92, 71.0), (3.9, 68), (3.66, 60), (3.42, 53), (3.34, 50.4), (3.13, 47.1), (2.53, 43.9), (1.83, 41.6)]
    deck_plate(A, both(D_), lambda x, z: SD(z)+.05, .07)
    for sg in (1, -1):
        for zz in (Z(74.1), Z(72.9)): A.beam((sg*3.8, SD(zz)-.9, Z(72.55)), (sg*4.6, SD(zz)-.03, zz), .07, .08, 'grey')
        # Oerlikon platforms standing out over her side, on their brackets
        x, z = sg*3.12, 25.5; y = SD(z)+.1; r = 1.28
        A.lathe([(0, -.12), (r, -.12), (r, 0), (0, 0)], x, y, z, 'y', 32, 'grey'); a0 = -D(118); a1 = D(118)
        q = [(x+sg*r*math.cos(a), z+r*math.sin(a)) for a in [lerp(a0, a1, i/22) for i in range(23)]]
        A.wall(q if sg > 0 else q[::-1], y-.12, y+1.02, .035); A.tube([(a, y+1.02, b) for a, b in q], .04, 6, 'grey')
        for i in range(1, 22, 3): a, b = q[i]; c, s = (a-x)/r, (b-z)/r; A.beam((x+(r+.03)*c, y-.1, z+(r+.03)*s), (x+(r+.03)*c, y+.98, z+(r+.03)*s), .04, .06, 'grey')
        for dz in (-.75, 0, .75): wx = sg*3.36; A.front([(wx, y-.12), (x+sg*(1.22 if dz == 0 else .98), y-.12), (x+sg*(1.22 if dz == 0 else .98), y-.24), (wx, y-1.25)], .05, z+dz, mat='grey')
        ready_box(A, sg*2.45, SD(27.6)+.05, 27.6, .9, .66, .45, sg*pi/2); ready_box(A, sg*2.4, SD(23.7)+.05, 23.75, .8, .6, .42, pi/2)
        # doors, ports and lockers down her sides
        wall = table([(Z(f), x) for x, f in HF])
        for f in (69.6, 55.6): side_door(A, wall, sg, Z(f), DK(3.5, Z(f))+.28)
        for f in (65.5, 62.6, 58.6, 51.8, 49.6): zz = Z(f); a = math.atan2(wall(zz-.3)-wall(zz+.3), .6); A.port(sg*(wall(zz)+.005), SD(zz)-.72, zz, sg*(pi/2-a), .15)
        # her boat boom stowed along the house, the fire main and its plugs
        q = [(sg*(wall(z)+.16), DK(3.6, z)+.95, z) for z in (Z(66.8), Z(62), Z(57.2))]; A.tube(q, .075, 8, 'wood'); [A.cube(.24, .06, .08, a-sg*.06, b-.08, c, 'grey') for a, b, c in q]
        A.tube([(sg*(wall(z)+.06), SD(z)-.3, z) for z in (Z(72), Z(66), Z(60), Z(54), Z(50.5))], .035, 6, 'grey')
        for f in (60.9, 53.9): zz = Z(f); A.tube([(sg*(wall(zz)+.06), SD(zz)-.3, zz), (sg*(wall(zz)+.08), DK(3.5, zz)+.75, zz), (sg*(wall(zz)+.24), DK(3.5, zz)+.68, zz)], .035, 6, 'grey'); A.lathe([(.06, 0), (.06, .06), (0, .06)], sg*(wall(zz)+.24), DK(3.5, zz)+.68, zz, 'x' if sg > 0 else '-x', 10, 'dark')
        A.rungs(sg*(wall(Z(66.4))), DK(3.6, Z(66.4))+.2, SD(Z(66.4))+.02, Z(64.2), 'x+' if sg > 0 else 'x-', .4, .3, .1)
        # Carley floats on their skids at her side, one behind another
        z = 22.1; y = 5.15; carley(A, sg*4.82, y, z, RZ(-sg*(pi/2-.1)), 1.42, 2.85, .19, nest=2)
        for dz in (-.8, .8):
            A.beam((sg*3.6, SD(z)-.04, z+dz), (sg*5.45, SD(z)-.04, z+dz), .06, .09, 'grey'); A.beam((sg*4.56, SD(z)-.04, z+dz), (sg*4.66, DK(4.6, z)+.02, z+dz), .06, .06, 'grey'); A.beam((sg*4.58, y-.85, z+dz), (sg*5.4, y-.8, z+dz), .06, .07, 'grey')
        # the ladders down to her main deck abaft it
        A.stairs((sg*3.02, DK(3, 13.6), 13.55), (sg*3.02, SD(15.7)+.05, 15.1), .72)
        # her lifelines round this deck
        lines_on(A, [(sg*x, Z(f)) for x, f in ((4.72, 74.3), (4.66, 72.5), (3.86, 71.1), (3.84, 68), (3.6, 60.6))], lambda x, z: SD(z)+.05)
        lines_on(A, [(sg*x, Z(f)) for x, f in ((3.38, 53.1), (3.28, 50.5), (3.07, 47.2), (2.47, 44.0), (1.77, 41.7))], lambda x, z: SD(z)+.05)
    lines_on(A, [(x, Z(41.7)) for x in (-1.77, 0, 1.77)], lambda x, z: SD(z)+.05)
    for a, b in ((-4.72, -3.5), (-2.55, -.75), (.75, 2.55), (3.5, 4.72)): lines_on(A, [(a, Z(74.3)), (b, Z(74.3))], lambda x, z: SD(z)+.05, every=1.2)
    # her bulkhead forward: a door each side of the middle, a reel and the net's basket under the overhang
    z = Z(41.9); A.door(.98, DK(1, z)+.24, z, 'z+', .66, 1.5); hosereel(A, -.95, DK(1, z+.45), z+.42, 0); netbasket(A, 0, SD(z)-.02, z+.28, 2.6, .5, .5, pi/2)
    for sg in (1, -1): A.beam((sg*1.0, SD(z)-.35, z), (sg*1.0, SD(z)+.0, z+.5), .05, .05, 'grey')
    # aft: doors, vents, a hose reel
    z = Z(72.6); A.door(1.6, DK(1.5, z)+.26, z, 'z-', .66, 1.55); A.door(-1.6, DK(1.5, z)+.26, z, 'z-', .66, 1.55); hosereel(A, .1, DK(0, z-.4), z-.42, pi)
    # round mount 52: the barbette's foot, ready service boxes, vents
    y = SD(Z(46.58))+.05; A.lathe([(1.42, 0), (1.42, .03), (0, .03)], 0, y, Z(46.58), 'y', 40, 'grey')
    for sg in (1, -1): mushroom(A, sg*1.75, SD(Z(53.6))+.05, Z(53.8), .24, .72)
    F = A
    F.lathe([(1.42, 0), (1.42, .04), (0, .04)], 0, DK(0, Z(32.75))-.015, Z(32.75), 'y', 40, 'grey')


def side_door(p, wall, sg, z, y, w=.68, h=1.52):
    a = math.atan2(wall(z-.3)-wall(z+.3), .6); p.push(T(sg*wall(z), y, z) @ RY(sg*(pi/2-a))); p.door(0, 0, 0, 'z+', w, h); p.pop()


# ---- her bridge ------------------------------------------------------------------------------------------------------------
WING = [(1.5, 74.6), (4.2, 74.6), (4.55, 74.45), (4.72, 74.1), (4.75, 73.6), (4.58, 65.0), (3.05, 61.1), (2.55, 60.75)]


def bridge(out):
    B = P('Bridge'); out.append(B)
    # the house under her navigating bridge: round in front, its after corners eased
    h2 = bow_round(2.41, 72.1, 63.3, 59.05, 11, .42); o2 = mirror(h2)
    B.prism(o2, lambda x, z: SD(z)+.03, NB-.02, 'grey', top=False, bottom=False); B.tube([(x, SD(z)+.08, z) for x, z in o2], .03, 5, 'grey', closed=True)
    # the pilothouse over it
    h3 = bow_round(2.41, 73.1, 63.4, 58.9, 11, 1.75, 6); o3 = mirror(h3)
    B.prism(o3, NB, RF-.05, 'grey', top=False, bottom=False)
    # the bridge deck: her wings and the lip round her front
    w = both(WING); deck_plate(B, w, NB, .09)
    lip = [(x*1.035, z+(.08 if z > Z(63.4) else 0)) for x, z in h3 if z > Z(62.6)]; lip = [(2.55, Z(61.0))]+lip; deck_plate(B, mirror(lip), NB, .09, mat='grey')
    for sg in (1, -1):
        # the wings' bulwarks, their coping, stiffeners and the wind deflector along their front
        b = [(sg*x, Z(f)) for x, f in WING[1:]]
        B.wall(b if sg > 0 else b[::-1], NB-.2, NB+1.26, .035); B.tube([(x, NB+1.26, z) for x, z in b], .042, 6, 'grey'); B.tube([(x, NB-.2, z) for x, z in b], .03, 5, 'grey')
        B.tube([(b[-1][0]*.95, NB+1.2, b[-1][1]-.05), (sg*2.36, NB+1.2, Z(61.2))], .02, 5, 'grey')
        q = b[4:7]; B.wall([(x+sg*.13, z+.05) for x, z in (q if sg > 0 else q[::-1])], NB+1.12, NB+1.5, .02)
        for (x, z) in ((sg*lerp(4.75, 4.58, t), Z(lerp(73.6, 65, t))) for t in (0, .25, .5, .75, 1)): B.front([(x-sg*.02, NB), (x-sg*.26, NB), (x-sg*.05, NB+1.15), (x-sg*.02, NB+1.15)], .03, z, mat='grey')
        for t in (.3, .75): x, z = sg*lerp(4.58, 3.05, t), Z(lerp(65, 61.1, t)); B.beam((x, NB+.02, z-.03), (x, NB+1.2, z-.03), .06, .04, 'grey')
        # brackets under them, off the house and the superstructure deck
        for f in (73.6, 70.2, 66.4): zz = Z(f); B.front([(sg*2.4, NB-.09), (sg*4.5, NB-.09), (sg*4.5, NB-.2), (sg*2.4, NB-.95)], .05, zz, mat='grey')
        for f in (73.6, 65.6): zz = Z(f); B.tube([(sg*4.45, NB-.1, zz), (sg*(4.45 if f > 72 else 3.62), SD(zz)+.05, zz)], .055, 8, 'grey')
        # doors out to the wings, the house's doors and ports
        for f, y, h in ((66.2, NB+.16, 1.6),): B.door(sg*2.41, y, Z(f), 'x+' if sg > 0 else 'x-', .68, h)
        B.door(sg*2.41, SD(Z(64.6))+.26, Z(64.4), 'x+' if sg > 0 else 'x-', .68, 1.6)
        for f in (70.4, 68.2, 62.4): B.port(sg*2.415, NB-.75, Z(f), 'x+' if sg > 0 else 'x-', .15)
        for f in (69.0,): B.port(sg*2.415, NB+1.62, Z(f), 'x+' if sg > 0 else 'x-', .17)
        # what stands on her wings
        pelorus(B, sg*3.62, NB, Z(64.6)); torp_director(B, sg*3.72, NB, Z(72.2), sg*.9);
        # flag bags, hung abaft the wings, their pigeonholes and flags' toggles
        flagbag(B, sg*2.55, NB+.02, Z(74.6)-.36, 1.95)
        # the searchlight for signalling and the ship's side lights in their screens
        s = sg*4.86; zz = Z(66.0); B.box(.12, .42, 1.0, sg*4.72, NB+.35, zz-.2, .02, 'grey'); B.box(.2, .22, .26, s, NB+.38, zz-.45, .02, 'dark'); B.lathe([(.08, 0), (.08, .15), (0, .2)], s, NB+.3, zz-.1, 'y', 12, 'glass')
        # ladder up from the superstructure deck inside the wings
        B.stairs((sg*3.25, SD(Z(70.8))+.05, Z(70.6)), (sg*3.25, NB, Z(66.9)), .6) if sg < 0 else None
    # fixed ports round her front, each with its eyebrow; under them the bridge's lower row of lights
    Q = bow_round(2.41, 73.1, 63.4, 58.9, 60); tot = 0; arc_ = [0]
    for a, b in zip(Q[1:], Q[2:]): tot += math.hypot(b[0]-a[0], b[1]-a[1]); arc_.append(tot)
    def onfront(s):                                             # a place round her front, `s` metres from the middle to port
        t = tot-abs(s); i = next(k for k in range(1, len(arc_)) if arc_[k] >= t-1e-9); u = (t-arc_[i-1])/(arc_[i]-arc_[i-1]); a, b = Q[i], Q[i+1]; nx, nz = (b[1]-a[1]), -(b[0]-a[0])
        x, z = lerp(a[0], b[0], u), lerp(a[1], b[1], u); return (math.copysign(x, s) if s else x, z, math.atan2(math.copysign(nx, s) if s else 0, nz))
    for k in range(-7, 8):
        x, z, a = onfront(k*.575); B.port(x, NB+1.68, z, a, .195)
        with B.at(T(x, NB+1.68, z) @ RY(a)): B.tube([(.25*math.cos(t), .25*math.sin(t), .07) for t in (D(25), D(60), D(90), D(120), D(155))], .022, 5, 'grey')
    for k in (-4.5, -1.5, 1.5, 4.5):
        x, z, a = onfront(k*.72); B.port(x*1.0, NB-.75, z, a, .15)
    # a grab rail round her front under the ports
    B.tube([(x*1.03, NB+1.18, z+.06*a_) for (x, z), a_ in zip(mirror([q for q in h3 if q[1] >= Z(63.5)]), [1]*99)], .018, 5, 'rail')
    # abaft: her sea cabin's door and ports in the round of it, the voice pipes and her bell
    B.door(1.05, SD(16)+.28, Z(72.1), 'z-', .66, 1.6); B.port(-1.1, NB-.85, Z(72.1), 'z-', .15); B.port(0, NB+1.6, Z(73.1), 'z-', .17); B.door(-.0+.75, NB+.16, Z(73.1), 'z-', .6, 1.58) if False else None
    B.lathe([(.03, .3), (.1, .27), (.13, .12), (.2, 0), (.18, 0), (0, .2)], -.95, NB+1.35, Z(73.35), 'y', 16, 'brass'); B.beam((-.95, NB+1.66, Z(73.0)), (-.95, NB+1.66, Z(73.45)), .04, .05, 'grey')
    # ---- her pilothouse's top: the platform, its lookouts' lobes, the mast's bracket
    top = bow_round(2.5, 73.3, 62.4, 57.9, 10, 1.5, 5); lobe = []
    base = [(x, z) for x, z in top if z < Z(72.3)]; fr = [(x, z) for x, z in top if z > Z(67.5)]
    c = (2.42, Z(70.3)); lobe = [(c[0]+1.12*math.cos(a), c[1]+1.12*math.sin(a)) for a in [lerp(-D(75), D(80), i/9) for i in range(10)]]
    tp = [(0.42, Z(76.2)), (.3, Z(76.5))][::-1]+base+lobe+fr; deck_plate(B, mirror(tp), RF, .1)
    outl = base+lobe+fr
    # rails abaft and abeam; a splinter shield round her front where her light directors stand
    zs_ = 22.75; aft_ = [(x, z) for x, z in outl if z < zs_]+[(2.46, zs_)]; fore = [(2.46, zs_)]+[(x*.985, z-.03) for x, z in outl if z > zs_+.05]
    for sg in (1, -1): lines_on(B, [(sg*(x-.04), z) for x, z in aft_ if x > .9], RF)
    q = mirror(fore); B.wall(q, RF-.02, RF+1.08, .035); B.tube([(x, RF+1.08, z) for x, z in q], .042, 6, 'grey')
    for i in range(1, len(q)-1, 2): x, z = q[i]; n = math.hypot(x, z-22.0); B.beam((x*.985, RF, z-.03), (x*.985, RF+1.05, z-.03), .05, .05, 'grey')
    for sg in (1, -1):
        mk51(B, sg*1.25, RF, 23.75, sg*.35); lookout(B, sg*2.62, RF, Z(70.3), sg*pi/2); ready_box(B, sg*2.05, RF, 21.9, 1.2, .6, .42, pi/2)
        B.tube([(sg*2.2, NB+.4, Z(72.4)), (sg*2.2, RF-.1, Z(72.4))], .03, 6, 'grey')
    # her range light on its stand, a whip each side
    B.lathe([(.14, 0), (.14, .04), (.05, .08), (.05, .85), (.12, .88), (.12, 1.14), (.05, 1.18), (0, 1.19)], 0, RF, 22.35, 'y', 14, 'grey')
    whip9(B, 0.0, RF+.9, Z(57.9)-.0, 8.0); B.cube(.16, .5, .12, 0, RF+.75, Z(57.9)+.08, 'grey')
    # the direction finder's loop on its stand by the mast
    B.lathe([(.16, 0), (.16, .04), (.07, .1), (.07, .85), (.1, .88), (.1, 1.0), (0, 1.02)], 0, RF, Z(74.6), 'y', 14, 'grey'); B.ring(.36, .032, 0, RF+1.4, Z(74.6), 'x', 28, 7, 'grey')
    # the tower under her main battery director, her range keeper's ports, its ladder and the walk round it
    Q_ = P('Director'); out.append(Q_); z = 19.9; y0, y1 = RF, 13.35
    Q_.lathe([(1.47, y0-.02), (1.47, y1-.12), (1.54, y1-.1), (1.54, y1-.06), (0, y1-.06)], 0, 0, z, 'y', 40, 'grey'); Q_.ring(1.49, .03, 0, y0+.02, z, 'y', 40, 6, 'grey'); Q_.ring(1.48, .022, 0, y0+1.15, z, 'y', 40, 6, 'grey')
    for k in range(8): a = 2*pi*(k+.5)/8; Q_.push(T(0, y1-.62, z) @ RY(a)); Q_.cube(.34, .09, .03, 0, 0, 1.475, 'glass'); Q_.cube(.42, .03, .06, 0, .065, 1.48, 'grey'); Q_.pop()
    Q_.door(0, y0+.2, z-1.47, 'z-', .6, 1.45); Q_.rungs(1.47, y0+.2, y1+.1, z, 'x+', .4, .3, .1)
    for k in range(12): a = 2*pi*k/12; Q_.side([(1.44, y0), (1.66, y0), (1.44, y0+.3)], .03, 0, mat='grey') if False else Q_.push(T(0, 0, z) @ RY(a+.13)) and Q_.side([(1.45, y0), (1.7, y0), (1.45, y0+.32)], .03, 0, mat='grey') or Q_.pop()
    mk37(Q_, 0, y1, z)


def lookout(p, x, y, z, yaw):
    """A sky lookout's chair: reclining seat, its arms and the glasses on their bracket."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.3, 0), (.3, .05), (.1, .1), (.09, .42), (0, .42)], ax='y', seg=16, mat='grey'); p.box(.52, .07, .5, 0, .46, 0, .02, 'grey'); p.box(.5, .9, .07, 0, .86, -.38, .02, 'grey', RX(-.45)); p.box(.42, .78, .05, 0, .87, -.33, .02, 'canvas', RX(-.45)); p.box(.42, .05, .42, 0, .52, .02, .02, 'canvas')
        for q in (-1, 1): p.tube([(q*.28, .46, .18), (q*.28, .8, .16), (q*.28, .86, -.3)], .02, 6, 'grey')
        p.tube([(.28, .82, .1), (.28, 1.12, .3), (0, 1.2, .3)], .022, 6, 'grey'); [p.cyl(.05, .3, q*.06, 1.2, .34, 'z', 12, .008, 'dark') for q in (-1, 1)]


def flagbag(p, x, y, z, w):
    """A signal flag bag: a sloping rack of pigeonholes, the hoists' toggles standing in it."""
    p.side([(z+.32, y+.02), (z+.32, y+.95), (z-.05, y+.95), (z-.32, y+.35), (z-.32, y+.02)], w, x, mat='grey', c=.02)
    n = 14
    for i in range(n): X = x-w/2+w*(i+.5)/n; p.cube(w/n*.72, .03, .3, X, y+.96, z+.14, 'canvas' if i % 3 else 'dark'); p.cube(w/n*.6, .5, .03, X, y+.66, z-.2, 'canvas' if i % 2 else 'dark', RX(.42))


def whip9(p, x, y, z, h):
    p.box(.14, .3, .14, x, y, z, .02, 'dark'); p.lathe([(.035, .1), (.03, h*.35), (.018, h*.7), (.008, h), (0, h)], x, y, z, 'y', 7, 'grey')


# ---- her mast ------------------------------------------------------------------------------------------------------------------
def aloft(out):
    M = P('Mast'); out.append(M); foot = Vector((0, DK(0, 16.04)-.05, 16.04)); head = Vector((0, 24.1, 14.36)); at = lambda y: foot+(head-foot)*((y-foot.y)/(head.y-foot.y)); r = table([(3, .25), (11, .235), (17, .19), (21.3, .15), (24.2, .09)])
    ys = [foot.y, 6, 9, 11, 13.5, 16, 18.5, 20.6, 21.3, 22.4, 23.4, 24.1]
    rings = [[tuple(at(y)+Vector((r(y)*math.cos(2*pi*k/18), 0, r(y)*math.sin(2*pi*k/18)))) for k in range(18)] for y in ys]; M.loft(rings, 'grey')
    M.lathe([(.4, 0), (.4, .06), (.3, .1), (.3, .2), (0, .2)], *foot+Vector((0, .05, 0)), 'y', 20, 'grey'); c = at(RF); M.lathe([(.4, 0), (.4, .06), (.28, .1), (.26, .2), (0, .2)], c.x, c.y, c.z, 'y', 18, 'grey')
    for y in (13.5, 18.5, 20.6): c = at(y); M.lathe([(r(y)+.03, -.12), (r(y)+.035, .12), (0, .12)], *c, 'y', 18, 'grey')
    # rungs up her after side
    for k in range(int((23.2-RF-.3)/.36)): y = RF+.5+.36*k; c = at(y); q = r(y); M.tube([(-.17, y, c.z-q*.6), (-.17, y, c.z-q-.13), (.17, y, c.z-q-.13), (.17, y, c.z-q*.6)], .013, 4, 'rail')
    # her signal yard with its halyards, blinkers and foot ropes
    c = at(21.4); yy = 21.4; hy = 4.6
    M.tube([(-hy, yy+.1, c.z), (-hy*.5, yy+.03, c.z), (0, yy, c.z), (hy*.5, yy+.03, c.z), (hy, yy+.1, c.z)], .062, 9, 'grey'); M.box(.34, .22, .42, 0, yy, c.z, .03, 'grey')
    for q in (-1, 1):
        M.rod((q*hy*.62, yy+.05, c.z), (0, yy+1.5, at(22.9).z), .016, 5, 'grey'); M.tube([(q*.2, yy-.1, c.z), (q*.35, yy-.5, c.z-.05), (q*hy*.6, yy-.42, c.z-.05), (q*hy*.96, yy+.03, c.z)], .011, 4, 'rail')
        for t in (.25, .45, .65, .85): M.rod((q*hy*t, yy+.04, c.z), (q*hy*t, yy-.47+.4*max(0, t-.6)*2, c.z-.05), .009, 3, 'rail')
        M.lathe([(.07, 0), (.07, .04), (.055, .05), (.055, .2), (.07, .21), (.07, .24), (0, .28)], q*hy*.95, yy+.14, c.z, 'y', 12, 'glass'); M.lathe([(.075, -.03), (.075, .04), (0, .04)], q*hy*.95, yy+.14, c.z, 'y', 12, 'grey')
        for t in (.42, .56, .7, .84): x = q*hy*t; M.box(.05, .12, .05, x, yy-.1, c.z, .008, 'dark'); M.rod((x, yy-.15, c.z), (q*(1.6+1.1*(t-.42)/.42*1.0+.3), NB+1.0, Z(74.6)-.3), .0075, 3, 'rail')
    # vertical fighting lights and the masthead light on their brackets
    for y, s in ((20.2, 1), (15.2, 1), (20.2, -1), (15.2, -1)):
        c = at(y); q = r(y); M.beam((s*q*.7, y, c.z), (s*(q+.26), y, c.z), .04, .05, 'grey'); M.box(.1, .62, .12, s*(q+.26), y, c.z, .02, 'dark'); [M.lathe([(.04, 0), (.04, .03), (0, .05)], s*(q+.31), y+.19*k, c.z, 'x' if s > 0 else '-x', 8, 'glass') for k in (-1, 0, 1)]
    c = at(18.0); M.beam((0, 18.0, c.z), (0, 18.1, c.z+.55), .05, .07, 'grey'); M.box(.24, .22, .22, 0, 18.25, c.z+.5, .02, 'grey'); M.lathe([(.08, 0), (.08, .06), (0, .07)], 0, 18.25, c.z+.61, 'z', 12, 'glass')
    # the SG on its bracket ahead of her, the SC-2 at her masthead over its platform
    y = 22.3; c = at(y); sz = 15.65
    M.lathe([(0, -.07), (.46, -.07), (.46, 0), (0, 0)], 0, y, sz, 'y', 22, 'grey'); [M.beam((q*.1, y-.04, c.z), (q*.3, y-.04, sz+.1), .06, .07, 'grey') for q in (-1, 1)]; M.tube([(0, y-.95, at(y-.95).z), (0, y-.08, sz+.05)], .045, 7, 'grey'); radar_sg(M, 0, y, sz, 0)
    c = at(24.1); M.lathe([(0, -.08), (.62, -.08), (.62, 0), (0, 0)], c.x, 24.1, c.z, 'y', 24, 'grey'); [M.beam((0, 23.5, at(23.5).z), (.55*math.cos(a), 24.03, c.z+.55*math.sin(a)), .035, .05, 'grey') for a in (0, pi/2, pi, 1.5*pi)]
    stanchions(M, [(c.x+.58*math.cos(a), 24.1, c.z+.58*math.sin(a)) for a in [pi*k/6+pi*.65 for k in range(9)]], .85, 2, .6); radar_sc(M, c.x, 24.1, c.z, 0)
    c = at(22.75); M.lathe([(0, -.05), (.5, -.05), (.5, 0), (0, 0)], 0, 22.75, c.z-.45, 'y', 18, 'grey', a0=0, a1=2*pi)
    # her stays and shrouds, the wireless run to her after funnel
    w = R_ = P('Rigging'); out.append(w); k = 21.05; a = at(k)
    for q in (-1, 1):
        w.rod((q*.1, k, a.z), (q*2.3, RF+.02, Z(73.1)), .014, 4, 'rail'); w.rod((q*.1, k, a.z), (q*2.35, RF+.02, 21.9), .014, 4, 'rail'); w.rod((q*.1, 20.6, at(20.6).z), (q*4.1, NB+1.26, Z(74.5)), .014, 4, 'rail')
        n = 8; A, B = Vector((q*hy*.8, 21.48, at(21.4).z)), Vector((q*1.35, 13.15, -3.0)); w.tube([A+(B-A)*(i/n)-Vector((0, 1.1*4*(i/n)*(1-i/n)*.5, 0)) for i in range(n+1)], .011, 4, 'rail')
        for t in (.06, .94): c_ = A+(B-A)*t-Vector((0, 2.2*t*(1-t), 0)); w.lathe([(0, -.14), (.035, -.1), (.02, -.05), (.035, 0), (.02, .05), (.035, .1), (0, .14)], *c_, 'y', 8, 'dark')


# ---- amidships -------------------------------------------------------------------------------------------------------------------------
S1, S2 = (10.07, 1.76, 1.41), (-4.25, 1.68, 1.39)          # her stacks: middle, half length, half breadth


def trunk(p, zc, hl, hw, y0, y1, rake):
    """The fire room intakes round a stack's foot: a trunk each side of it, louvred outboard."""
    for sg_ in (1, -1):
        for dz in (-.86, .86):
            z0 = zc+dz; a = [(z0-.72, y0), (z0+.72, y0), (z0+.72-rake*(y1-y0), y1), (z0-.72-rake*(y1-y0), y1)]
            p.side(a, .66, sg_*(hw+.02), mat='grey', c=.03); zm = z0-rake*(y1-y0)/2
            with p.at(T(sg_*(hw+.35), (y0+y1)/2, zm) @ RX(math.atan(rake)) if False else T(sg_*(hw+.35), (y0+y1)/2, zm)): louvre(p, 0, 0, 0, sg_*pi/2, 1.08, (y1-y0)*.76, 11, .07)
        p.tube([(sg_*(hw+.35), y1, zc-1.58-rake*(y1-y0)), (sg_*(hw+.35), y1, zc+1.58-rake*(y1-y0))], .025, 5, 'grey')


def midships(out):
    C = P('Deckhouse_Midships'); out.append(C); mr = lambda x, z: MR(z)
    h = [(3.02, 110.0), (3.02, 83.1)]; o = both(h)
    C.prism(o, lambda x, z: DK(x, z)-.06, mr, 'grey', top=False, bottom=False); deck_plate(C, both([(3.1, 110.15), (3.1, 82.95)]), lambda x, z: MR(z)+.05, .07)
    c = both([(1.41, 83.2), (1.41, 75.3)]); C.prism(c, lambda x, z: DK(x, z)-.06, 5.6, 'grey', top=False, bottom=False); deck_plate(C, both([(1.48, 83.1), (1.48, 75.15)]), 5.66, .07)
    c = both([(1.41, 132.0), (1.41, 109.9)]); C.prism(c, lambda x, z: DK(x, z)-.06, CR-.02, 'grey', top=False, bottom=False); deck_plate(C, both([(1.48, 132.15), (1.48, 109.8)]), CR+.02, .07)
    for sg in (1, -1):
        s = 'x+' if sg > 0 else 'x-'
        for f in (106.3, 96.2, 87.4): C.door(sg*3.02, DK(3, Z(f))+.28, Z(f), s, .68, 1.55)
        for f in (103.6, 101, 98.6, 93.2, 90.4): C.port(sg*3.025, MR(Z(f))-.7, Z(f), s, .15)
        C.door(sg*1.41, DK(1.4, Z(78.3))+.28, Z(78.3), s, .66, 1.55); C.door(sg*1.41, DK(1.4, Z(113.2))+.28, Z(112.4), s, .66, 1.55)
        for f in (125.2, 116.4): louvre(C, sg*1.41, DK(1.4, Z(f))+1.35, Z(f), s, 1.45, .8, 7, .1)
        ready_box(C, sg*3.35, DK(3.3, Z(93.4)), Z(94), 1.3, .8, .5, sg*pi/2) if sg > 0 else None; C.locker(sg*1.8, DK(1.8, Z(120.4)), Z(120.6), 1.5, .95, .6, sg*pi/2); ready_box(C, sg*1.86, DK(1.8, Z(128.6)), Z(129), 1.2, .8, .55, sg*pi/2)
        C.tube([(sg*3.08, MR(z)-.28, z) for z in (Z(109.5), Z(97), Z(83.6))], .035, 6, 'grey'); C.rungs(sg*3.02, DK(3, Z(108.4))+.2, MR(Z(108.4)), Z(108.6), s, .4, .3, .1)
        for f in (110.0, 104.5, 90.0): zz = Z(f)+.12; C.tube([(sg*3.08, MR(zz)-.28, zz), (sg*3.1, DK(3, zz)+.8, zz), (sg*3.26, DK(3, zz)+.72, zz)], .032, 6, 'grey'); C.lathe([(.055, 0), (.055, .06), (0, .06)], sg*3.26, DK(3, zz)+.72, zz, 'x' if sg > 0 else '-x', 10, 'dark')
        # her lifelines round the tops of both, broken for her crane and her boats
        lines_on(C, [(sg*3.04, Z(109.9)), (sg*3.04, Z(92.2 if sg < 0 else 84.5))], lambda x, z: MR(z)+.05, h=.82); lines_on(C, [(sg*1.43, Z(82.0)), (sg*1.43, Z(75.4))], 5.66)
        # vents along her deckhouse's top, clear of the bank's sweep
        for f, X in ((90.0, 2.55), (109.0, 2.45)): mushroom(C, sg*X, MR(Z(f))+.05, Z(f), .2, .6)
        # her boats' chocks and the beams that carry them out from her deckhouse
    lines_on(C, [(-3.04, Z(109.95)), (-1.6, Z(109.95))], lambda x, z: MR(z)+.05); lines_on(C, [(1.6, Z(109.95)), (3.04, Z(109.95))], lambda x, z: MR(z)+.05)
    # rings under both banks
    C.lathe([(1.62, 0), (1.62, .04), (1.45, .06), (1.4, .16), (0, .16)], 0, MR(2.05)+.04, Z(100.74), 'y', 44, 'grey'); C.lathe([(1.4, 0), (1.4, .03), (1.34, .08), (0, .08)], 0, CR+.02, Z(125.6), 'y', 44, 'grey')
    for f in (108.9, 107.7): C.box(.75, .5, .5, .0, MR(Z(f))+.3, Z(f), .03, 'grey') if f < 108 else None
    # ---- her stacks, her fire room intakes round their feet, the steam pipes and whistles before and abaft them
    K = P('Stacks'); out.append(K)
    for (z, hl, hw), y0, y1, sh in ((S1, 5.6, 14.17, 1.49), (S2, CR, 13.13, 1.13)):
        zc = stack(K, z, hl, hw, y0, y1, .11, sh); trunk(K, z, hl, hw, y0+.02, y0+3.05, .11)
        K.prism([(hw+.42, z-1.75), (hw+.42, z+1.75), (-hw-.42, z+1.75), (-hw-.42, z-1.75)], y0-.35 if z > 0 else y0-.1, y0+.03, 'grey', bottom=False) if False else None
        for x, r in ((.42, .1), (-.42, .1), (0, .13)):       # the escape pipes up her after side
            q = [(x, y0+.1, zc(y0)-hl-.2-abs(x)*.0+(.12 if x else 0)), (x, y1-sh-.7, zc(y1-sh-.7)-hl-.2+(.12 if x else 0)), (x, y1-sh+.25, zc(y1-sh+.25)-hl-.26+(.12 if x else 0))]; K.tube(q, r, 12, 'grey'); K.lathe([(r*.72, 0), (0, .001)], q[-1][0], q[-1][1]+.002, q[-1][2], 'y', 12, 'black'); K.ring(r+.01, .02, *q[-1], 'y', 14, 5, 'grey')
            for t in (.3, .6, .9): y = lerp(y0, y1-sh, t); K.cube(.05 if x else .06, .05, .3, x, y, zc(y)-hl-.1, 'grey')
    # whistle and siren on the fore side of her forward stack
    z, hl, _ = S1; y = 12.6; K.box(1.0, .06, .6, 0, y, z-.11*(y-5.6)+hl+.28, .01, 'grey'); [K.lathe([(.05, 0), (.05, .14), (.09, .18), (.09, .55), (.06, .58), (0, .6)], q*.26, y+.03, z-.11*(y-5.6)+hl+.35, 'y', 12, 'brass') for q in (-1, 1)]
    K.tube([(0, 6.0, z+hl+.1), (0, y, z-.11*(y-5.6)+hl+.12)], .05, 8, 'grey')
    # her aerial lead-in and battle flag staff on her after stack
    z, hl, _ = S2; K.tube([(0, 9.2, z-.11*4-hl-.05), (0, 12.6, z-.11*4-hl-1.9)], .04, 7, 'grey'); K.rod((0, 10.4, z-.11*5.2-hl-.05), (0, 10.9, z-.11*4-hl-1.0), .025, 5, 'grey')
    for q in (-1, 1): K.beam((q*1.0, 11.6, z-.11*6.4), (q*1.95, 12.5, z-.11*6.4), .05, .05, 'grey'); K.lathe([(.05, 0), (.05, .06), (.03, .08), (.05, .12), (.03, .16), (.05, .2), (0, .24)], q*1.95, 12.5, z-.7, 'y', 8, 'dark')
    searchlights(out); boats(out)
    # ---- her after catwalk to starboard, her cranes
    W = P('Walkways'); out.append(W)
    cat = [(-1.45, -2.9), (-2.28, -2.9), (-2.28, Z(133)), (-1.45, Z(133))]
    W.prism([(-1.45, Z(133.5)), (-2.28, Z(133.5)), (-2.28, -6.6), (-1.45, -6.6)], CR-.06, CR, 'dark')
    lines_on(W, [(-2.24, Z(133.4)), (-2.24, -6.7)], CR, h=.7); z = -7.2
    while z > Z(133): W.front([(-1.4, CR-.06), (-2.26, CR-.06), (-2.26, CR-.14), (-1.4, CR-.7)], .045, z, mat='grey'); z -= 1.75
    W.prism([(-1.0, Z(137.1)), (-1.85, Z(137.1)), (-1.85, Z(132.0)), (-1.0, Z(132.0))], CR-.42, CR-.36, 'dark')
    for X in (-1.03, -1.82): lines_on(W, [(X, Z(137.0)), (X, Z(132.3))], CR-.36, every=1.25)
    torp_crane(W, -2.55, DK(2.5, Z(134.2)), 6.4, Z(134.2), .0, 1.9, .55)       # stowed low, under 53's muzzle
    torp_crane(W, -3.42, DK(3.4, Z(89)), 7.7, Z(89), .06, 4.2, .55)


def searchlights(out):
    S = P('Searchlight_Platform'); out.append(S); y = 9.72; c = [(2.16, 11.75)]; r = 1.49; zb = 11.0
    # two lobes joined across the fore side of her stack
    pts = []
    for i in range(20): a = lerp(-D(152), D(118), i/19); pts.append((2.16+r*math.cos(a), 11.75+r*math.sin(a)))
    pts = [(1.42, 9.9)]+[p for p in pts if p[0] > 1.35]+[(.8, 13.0), (0, 13.0)]
    deck_plate(S, mirror(pts), y, .09); q = [p for p in pts[2:-2]]
    for sg in (1, -1):
        lines_on(S, [(sg*(2.16+(x-2.16)*.97), 11.75+(z-11.75)*.97) for x, z in q[1:]], y, every=1.1)
        # net baskets hung round the outside of the platform, in the bend of it
        for k, a in enumerate((D(-78), D(-38))): netbasket(S, sg*(2.16+(r+.34)*math.cos(a)), y-.45, 11.75+(r+.34)*math.sin(a), 1.12, .55, .6, -sg*a); S.beam((sg*(2.16+(r-.1)*math.cos(a)), y-.12, 11.75+(r-.1)*math.sin(a)), (sg*(2.16+(r+.6)*math.cos(a)), y-.42, 11.75+(r+.6)*math.sin(a)), .06, .07, 'grey')
        # the legs and struts under it, off her stack and her deckhouse
        S.tube([(sg*2.35, y-.08, 12.7), (sg*1.3, 5.68, 12.7)], .07, 9, 'grey'); S.tube([(sg*2.6, y-.08, 11.0), (sg*1.42, 7.4, 10.4)], .06, 8, 'grey'); S.rod((sg*2.0, 7.9, 12.7), (sg*1.45, 8.8, 11.2), .035, 6, 'grey')
        S.beam((sg*.6, y-.15, 12.95), (sg*3.2, y-.15, 12.3), .07, .16, 'grey'); S.beam((sg*1.3, y-.15, 10.3), (sg*3.45, y-.15, 11.2), .07, .16, 'grey')
    # the catwalk across to her bridge, trussed, its rails
    z0, z1 = 12.95, Z(74.7); X = .42; ya = lambda z: lerp(y, NB+.05, (z-z0)/(z1-z0)); x0 = -.62
    S.add([(x0+q*X, ya(z)+d, z) for d in (0, -.05) for z in (z0, z1) for q in (-1, 1)], [(0, 2, 3, 1), (4, 5, 7, 6), (0, 4, 6, 2), (1, 3, 7, 5), (0, 1, 5, 4), (2, 6, 7, 3)], 'dark')
    for q in (-1, 1): stanchions(S, [(x0+q*X, ya(z0), z0+.05), (x0+q*X, ya(z1), z1-.05)], 1.0, 3, 1.0); S.beam((x0+q*X, ya(z0)-.12, z0), (x0+q*X, ya(z1)-.12, z1), .05, .14, 'grey')
    for sg in (1, -1): S.tube([(sg*1.35, y-.12, z0), (sg*1.35, NB-.12, z1)], .04, 7, 'grey'); S.rod((sg*1.35, y-.14, z0), (0, lerp(y, NB, .5)-.13, (z0+z1)/2), .025, 5, 'grey'); S.rod((0, lerp(y, NB, .5)-.13, (z0+z1)/2), (sg*1.35, NB-.14, z1), .025, 5, 'grey')


def boats(out):
    B = P('Boats'); out.append(B); z = Z(80.7); y = 5.86
    for sg in (1, -1):
        x = sg*4.2; yaw = -sg*D(7); B.whaleboat(x, y, z, yaw=yaw, cover=sg > 0, gripes=(-1.9, 1.9)); at = lambda t: (x+math.sin(yaw)*t, z+math.cos(yaw)*t)
        # rudder and rubbing strakes, gripes and her chocks on a beam out from the casing
        for t in (-1.9, 1.9):
            a, b = at(t); B.beam((sg*1.4, 5.2, b), (a+sg*.95, 5.2, b), .1, .16, 'grey'); B.tube([(sg*3.35, 5.15, b), (sg*3.35, DK(3.3, b), b)], .05, 8, 'grey'); B.beam((sg*3.35, 4.2, b), (sg*4.6, 5.12, b), .05, .06, 'grey')
            B.front([(a-.62, 5.28), (a+.62, 5.28), (a+.76, y+.40), (a+.62, y+.27), (a+.34, y+.1), (a, y+.03), (a-.34, y+.1), (a-.62, y+.27), (a-.76, y+.40)], .1, b, mat='grey')
        # her davits, stood at her deck edge, their heads turned in over her boat
        for t in (-3.05, 3.05):
            a, b = at(t); X = ED(b)-.42; yd = DK(X, b); top = 9.15; hd = abs(a)
            B.lathe([(.27, 0), (.27, .06), (.17, .14), (.15, .55), (0, .55)], sg*X, yd, b, 'y', 16, 'grey')
            pts = [(X, yd)]+[(lerp(X, hd, 1-math.cos(q)), 7.2+(top-7.2)*math.sin(q)) for q in [pi/2*i/9 for i in range(10)]]; B.tube([(sg*p, q, b) for p, q in pts], .105, 14, 'grey')
            B.lathe([(.14, 0), (.14, .12), (0, .12)], sg*X, DK(X, b)+1.6, b, 'y', 14, 'grey')
            B.box(.14, .32, .14, sg*hd, top-.3, b, .02, 'dark'); B.box(.14, .28, .14, sg*hd, y+1.5, b, .02, 'dark')
            for q in (-.045, .045): B.rod((sg*hd+q, top-.4, b), (sg*hd+q, y+1.6, b), .011, 4, 'dark')
            B.rod((sg*hd, y+1.4, b), (sg*hd, y+.9, b), .02, 5, 'dark'); B.tube([(sg*X, 7.0, b), (sg*(X-.02), 7.02, b+(-.35 if t > 0 else .35))], .02, 5, 'dark')
        q0, q1 = [(sg*(ED(at(t)[1])-.6), 8.55, at(t)[1]) for t in (-3.05, 3.05)]; B.rod(q0, q1, .014, 4, 'rail')


# ---- abaft her second bank -----------------------------------------------------------------------------------------------------------------
HA = [(1.31, 172.0), (2.44, 167.8), (2.44, 137.4)]


def after(out):
    A = P('Deckhouse_After'); out.append(A); o = both(HA)
    A.prism(o, lambda x, z: DK(x, z)-.06, AR, 'grey', top=False, bottom=False); A.tube([(x*1.004, DK(x, z)+.03, z) for x, z in o], .04, 5, 'grey', closed=True)
    R_ = [(1.32, 172.4), (3.02, 166.2), (3.02, 154.6), (3.45, 153.6), (3.45, 146.6), (3.02, 145.6), (3.02, 137.0)]; deck_plate(A, both(R_), AR+.05, .08)
    # the 40 mm platform's house between her two after mounts
    h = [(1.32, 157.0), (2.44, 153.2), (2.44, 147.1)]; A.prism(both(h), AR, 6.94, 'grey', top=False, bottom=False)
    pl = [(1.4, 157.1), (2.55, 153.3), (2.55, 147.0)]; deck_plate(A, both(pl), 7.0, .08)
    # its tub and its director's
    z = Z(154.6); r = 2.1; A.lathe([(0, -.1), (r, -.1), (r, 0), (0, 0)], 0, 7.04, z, 'y', 48, 'grey')
    q = [(r*math.cos(a), z+r*math.sin(a)) for a in [lerp(D(52), D(488), 0)]] and [(r*math.sin(a), z+r*math.cos(a)) for a in [lerp(D(38), D(322), i/40) for i in range(41)]]
    A.wall(q[::-1], 6.94, 8.0, .035); A.tube([(x, 8.0, b) for x, b in q], .042, 6, 'grey')
    for i in range(2, 40, 4): x, b = q[i]; A.beam((x*1.015, 6.96, z+(b-z)*1.015), (x*1.015, 7.96, z+(b-z)*1.015), .05, .06, 'grey')
    for i in range(6): a = D(100+32*i); x, b = (r-.2)*math.sin(a), z+(r-.2)*math.cos(a); A.locker(x, 7.3, b, .55, .42, .16, a+pi, 'dark'); [A.lathe([(0, 0), (.03, 0), (.03, .2), (.018, .26), (0, .34)], x+(.12*k)*math.cos(a), 7.74, b-(.12*k)*math.sin(a), 'y', 6, 'brass') for k in (-1.5, -.5, .5, 1.5)]
    zd = Z(148.4); A.lathe([(.95, 7.0), (.95, 7.78), (1.06, 7.8), (1.06, 7.86), (0, 7.86)], 0, 0, zd, 'y', 36, 'grey')
    q = [(1.05*math.sin(a), zd+1.05*math.cos(a)) for a in [D(200)+D(320)*i/28 for i in range(29)]]; A.wall(q[::-1] if q[0][0] > q[1][0] else q, 7.76, 8.9, .035); A.tube([(x, 8.9, b) for x, b in q], .04, 6, 'grey'); mk51(A, 0, 7.86, zd, pi)
    A.rungs(-.95, 7.05, 8.0, zd, 'x-', .36, .3, .08)
    for sg in (1, -1):
        s = 'x+' if sg > 0 else 'x-'; lines_on(A, [(sg*2.5, Z(153.0)), (sg*2.5, Z(147.1)), (sg*1.1, Z(147.1))], 7.0, every=1.5)
        A.beam((sg*2.4, 6.9, Z(153.2)), (sg*2.0, 6.9, Z(156.4)), .06, .1, 'grey')
        for a in (D(118), D(148)): c, e = r*math.sin(a), z+r*math.cos(a); A.side([(0, 0), (.9, 0), (.9, -.1), (0, -.75)], .05, 0, mat='grey') if False else A.beam((sg*c*.62, 6.3, z+(e-z)*.55), (sg*c*.95, 6.95, z+(e-z)*.95), .06, .08, 'grey')
        A.door(sg*2.44, AR+.2, Z(150.8), s, .66, 1.5); A.port(sg*2.445, AR+1.4, Z(148.4), s, .15); A.rungs(sg*2.44, AR+.15, 7.0, Z(152.4), s, .36, .3, .1)
        for f in (170.2,): w = table([(Z(172), 1.31), (Z(167.8), 2.44)]); a_ = math.atan2(2.44-1.31, Z(167.8)-Z(172)); A.push(T(sg*w(Z(f)), DK(1.8, Z(f))+.27, Z(f)) @ RY(sg*(pi/2+a_))); A.door(0, 0, 0, 'z+', .66, 1.52); A.pop()
        for f in (163.5, 151.2, 141.0): A.door(sg*2.44, DK(2.4, Z(f))+.27, Z(f), s, .66, 1.5)
        for f in (166, 161.2, 158.4, 155.4, 148.2, 144.8, 138.6): A.port(sg*2.445, AR-.62, Z(f), s, .15)
        A.tube([(sg*2.5, AR-.25, Z(167.6)), (sg*2.5, AR-.25, Z(137.6))], .035, 6, 'grey')
        # brackets under the overhang of its roof
        for f in (165.6, 162.2, 159, 156, 152.6, 149.4, 146.9, 144, 140.6, 137.8): X = 3.42 if 146.6 <= f <= 153.6 else 2.99; A.front([(sg*2.42, AR-.03), (sg*X, AR-.03), (sg*X, AR-.1), (sg*2.42, AR-.55)], .04, Z(f), mat='grey')
        # rails along the roof, the nets in their baskets abreast 54
        lines_on(A, [(sg*x, Z(f)) for x, f in ((1.28, 172.2), (2.98, 166.1), (2.98, 154.7), (3.41, 153.5), (3.41, 146.7), (2.98, 145.7), (2.98, 137.1))], AR+.05)
        netbasket(A, sg*3.4, AR-.3, Z(163.4), 2.9, .56, .62); [A.beam((sg*2.95, AR-.0, Z(f)), (sg*3.68, AR-.32, Z(f)), .05, .06, 'grey') for f in (161.4, 165.4)]
        # Carley floats abreast 53, laid on their skids out from the house
        zf = Z(140.4); carley(A, sg*4.62, 4.05, zf, RZ(-sg*.95), 1.5, 2.95, .2, nest=2)
        for dz in (-.8, .8): A.beam((sg*2.42, AR-.35, zf+dz), (sg*4.05, AR-.32, zf+dz), .06, .08, 'grey'); A.beam((sg*4.02, AR-.3, zf+dz), (sg*5.05, 3.3, zf+dz), .06, .08, 'grey'); A.beam((sg*4.55, 3.72, zf+dz), (sg*4.55, DK(4.5, zf), zf+dz), .055, .055, 'grey')
        ready_box(A, sg*2.8, DK(2.8, Z(146)), Z(146.4), 1.2, .85, .5, sg*pi/2); hosereel(A, sg*2.9, DK(2.9, Z(156.6)), Z(156.6), sg*pi/2, .3, .42)
        mushroom(A, sg*2.45, AR+.05, Z(145.9), .2, .62); mushroom(A, sg*2.4, AR+.05, Z(158.2), .18, .55)
        # ---- her Oerlikon tubs in the waist
        G = [(sg*x, zz) for x, zz in TUB]; A.wall(G[::-1] if sg > 0 else G, lambda x, zz: DK(x, zz)-.05, lambda x, zz: DK(4.4, zz)+1.1, .035)
        A.tube([(x, DK(4.4, zz)+1.1, zz) for x, zz in G], .042, 6, 'grey')
        for i in range(1, 9): (x, zz) = G[i]; cx = sg*4.3; cz = -12.86; A.beam((x+(cx-x)*.03, DK(x, zz), zz+(cz-zz)*.015), (x+(cx-x)*.03, DK(4.4, zz)+1.05, zz+(cz-zz)*.015), .06, .05, 'grey')
        for zz in (-11.2, -12.3, -13.4, -14.5): A.front([(sg*5.68, DK(5.7, zz)), (sg*5.4, DK(5.7, zz)), (sg*5.66, DK(5.7, zz)+.95)], .03, zz, mat='grey')
        ready_box(A, sg*3.3, DK(3.3, -12.86), -12.86, 1.15, .72, .45, sg*pi/2)
        [A.lathe([(.5, 0), (.5, .05), (0, .05)], sg*4.36, DK(4.36, zz)-.01, zz, 'y', 24, 'grey') for zz in (-11.64, -14.09)]
    lines_on(A, [(x, Z(172.2)) for x in (-1.28, 0, 1.28)], AR+.05); lines_on(A, [(-2.98, Z(137.1)), (-1.95, Z(137.1))], AR+.05); lines_on(A, [(-.95, Z(137.1)), (0, Z(137.1)), (2.98, Z(137.1))], AR+.05)
    A.lathe([(1.42, 0), (1.42, .04), (0, .04)], 0, AR+.045, Z(140.95), 'y', 40, 'grey'); A.lathe([(1.42, 0), (1.42, .04), (0, .04)], 0, AR+.045, Z(164.08), 'y', 40, 'grey')
    A.door(0, AR+.2, Z(157.0), 'z-', .62, 1.45); A.door(1.6, DK(1.6, Z(137.4))+.27, Z(137.4), 'z+', .66, 1.5); A.port(-1.5, AR-.62, Z(137.4), 'z+', .15); A.rungs(.75, DK(.7, Z(172))+.2, AR+.05, Z(172.0), 'z-', .4, .3, .1); A.door(-.35, DK(0, Z(172))+.27, Z(172.0), 'z-', .64, 1.5)
    # the loading machine on her main deck to port, a whip and her after wireless mast
    A.stairs((-1.55, DK(1.5, Z(134.4)), Z(133.8)), (-1.55, AR+.03, Z(136.4)), .66) if False else None
    K = P('Depth_Charge_Gear'); out.append(K)
    # her K-guns, a little further aft than the plan has them, spread to the pattern the game lays with them
    for sg in (1, -1):
        for zz in (-24.6, -28.2, -31.8): k_gun(K, sg*4.5, DK(4.5, zz)-.01, zz, sg); k_rack(K, sg*3.2, DK(3.2, zz-1.05)-.01, zz-1.15, sg)
        dc_track(K, sg*2.2, DK(2.2, -55)-.02, Z(211.9), 4.75, 7)


# ---- her quarterdeck ---------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    Q = P('Quarterdeck'); out.append(Q); z = Z(179); Q.lathe([(1.42, 0), (1.42, .04), (0, .04)], 0, DK(0, z)-.015, z, 'y', 40, 'grey')
    hatch(Q, .95, DK(1, Z(188.6)), Z(188.6), .7, 1.1); mushroom(Q, -1.05, DK(1, Z(188.4)), Z(188.4), .24, .66); hatch(Q, 0, DK(0, Z(200.8)), Z(200.8), .85, 1.15); hosereel(Q, -.0, DK(0, Z(196.6)), Z(196.6), 0); mushroom(Q, .55, DK(.5, Z(204.4)), Z(204.4), .2, .6); mushroom(Q, -.55, DK(.5, Z(204.4)), Z(204.4), .2, .6)
    # smoke generators on her centreline aft, in their rack
    for q in (-1, 1):
        x = q*.4; zz = Z(208.4); y = DK(0, zz); Q.lathe([(0, 0), (.24, .01), (.27, .06), (.27, 1.02), (.2, 1.14), (.08, 1.18), (.08, 1.28), (0, 1.29)], x, y+.06, zz, 'y', 20, 'grey'); [Q.ring(.275, .018, x, y+h, zz, 'y', 20, 5, 'grey') for h in (.25, .85)]; Q.tube([(x, y+1.3, zz), (x, y+1.4, zz-.1), (x, y+1.42, zz-.55)], .05, 8, 'dark')
    Q.beam((-.72, DK(0, Z(208.4))+.55, Z(208.4)+.3), (.72, DK(0, Z(208.4))+.55, Z(208.4)+.3), .05, .07, 'grey'); [Q.beam((q*.72, DK(0, Z(208.4)), Z(208.4)+.3), (q*.72, DK(0, Z(208.4))+.6, Z(208.4)+.3), .05, .05, 'grey') for q in (-1, 1)]
    # her ensign staff, stern light, and the capstan for warping her aft
    zz = Z(211.6); Q.tube([(0, DK(0, zz)-.02, zz), (0, DK(0, zz)+3.1, zz-.5)], .034, 8, 'grey'); Q.lathe([(.055, 0), (.055, .05), (0, .08)], 0, DK(0, zz)+3.1, zz-.5, 'y', 8, 'grey'); Q.box(.14, .16, .14, 0, DK(0, zz)+1.15, zz-.28, .02, 'grey'); Q.lathe([(.05, 0), (.05, .05), (0, .06)], 0, DK(0, zz)+1.15, zz-.35, '-z', 10, 'glass')
    zz = Z(193.4); Q.lathe([(.4, 0), (.4, .05), (.3, .1), (.22, .2), (.2, .42), (.3, .54), (.3, .62), (0, .65)], 0, DK(0, zz), zz, 'y', 24, 'grey')
    for sg in (1, -1): Q.locker(sg*3.6, DK(3.6, Z(196)), Z(196.4), 1.2, .7, .55, sg*(pi/2+.06)); ready_box(Q, sg*1.9, DK(1.9, Z(174.6)), Z(174.8), .9, .7, .5, sg*pi/2)
