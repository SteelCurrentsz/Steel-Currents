"""Steel Currents: Naval Battles. USS Pennsylvania (BB-38) as she put to sea again in 1942 after Pearl Harbor: twelve 14-inch in four triples,
ten 5-inch/51s behind their ports round the foot of her bridge, eight open 5-inch/25s in their bulwarks over them, her two
tripods with their three-storeyed tops, her one round funnel, her boats stacked between it and her cranes.

How her levels, her houses and her guns lie is off the Navy's photographs of her at Mare Island and Pearl Harbor and a
detailed model of her looked at from every side. Metres from the middle of her length (z), her centreline (x, port) and
her waterline (y)."""
from usn_decks import *
from pennsylvania_lines import L, STATIONS, STERN, f_, ZB
from usn_std import *
import usn_std as ud

SH = Ship(L, f_, None); MD, ME, F_ = SH.MD, SH.ME, SH.F
S1 = 10.1                                                                         # the deck her open five-inch stand on, over her casemates
P1, P2, P3, P4, P5 = 14.4, 17.2, 19.3, 21.9, 22.75                                  # her bridge: conning tower deck; flag deck; navigating bridge; directors' deck; the rangefinder's stage
ZF, ZA, YT = 14.5, -24.0, 31.0                                                     # her tripods' upright legs; the foot of their tops
ZC = 4.0                                                                          # her funnel
TT = [(48.6, 8.53), (34.6, 12.25), (-39.05, 10.06), (-52.99, 6.78)]
CAS = [(5.83, 28.15, .45), (10.72, 18.9, .55), (12.55, 9.44, .7), (12.55, -.62, 2.35), (10.72, -10.05, 2.5)]
OPEN = [(6.9, 21.42, 1.0), (8.85, 12.83, 1.2), (10.9, 3.18, 1.6), (9.3, -6.17, 1.8)]
QUAD = [(6.1, 26.89, 10.3, .9), (11.35, -22.66, 6.5, 1.8)]
OE = [(2.0, 16.4, 29.15, .5), (3.65, 2.6, 19.3, 1.5), (1.45, -22.4, 39.4, 1.5)]
MID = [(0, -20.6, 39.4, 0), (0, -24.2, 39.4, pi)]
KINDS = {**{k: ud.KINDS[k] for k in ('t356c4', 't356c4k', 's51f')}, 's25a': us.KINDS['s25'], **{k: uf.KINDS[k] for k in ('bof4', 'oer1')}}
SEATS = [('t356c4k' if i == 2 else 't356c4', f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (z, v) in enumerate(TT)]
SEATS += [('oer1', f'Oerlikon_M{i+1}', x, v+.04, z, a) for i, (x, z, v, a) in enumerate(MID)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(CAS): SEATS.append(('s51f', f'Casemate_{s}{i+1}', sg*x, MD(x, z)-.02, z, sg*a))
    for i, (x, z, a) in enumerate(OPEN): SEATS.append(('s25a', f'Five_{s}{i+1}', sg*x, S1+.05, z, sg*a))
    for i, (x, z, v, a) in enumerate(QUAD): SEATS.append(('bof4', f'Bofors_{s}{i+1}', sg*x, v+PED+.05, z, sg*a))
    for i, (x, z, v, a) in enumerate(OE): SEATS.append(('oer1', f'Oerlikon_{s}{i+1}', sg*x, v+.04, z, sg*a))
SHEET = {'main': ['t356c4', 't356c4k'], 'sec': ['s51f'], 'names': ['No.1', 'No.2', 'No.3', 'No.4'], 'aa': [
    ('s25a', '5"/25 Mk 10', 127, 4.0, 7500, 'aa5', (-.26, 1.48), ['Her eight 5-inch/25 high-angle guns, four a side on the deck over her casemates.'], 'dp'),
    ('bof4', '40mm Bofors quad', 40, .24, 3600, 'quad', (-.26, 1.57), ['Four quads: a pair before her bridge, a pair abaft the break of her forecastle.']),
    ('oer1', '20mm Oerlikon', 20, .1, 1800, 'oer', None, ['Eight single Oerlikons: before her fore top, beside her funnel, on her main top.'])]}
FIT = dict(seed=38, dense=1.3, bridges=('Bridge', 'Navigating_Bridge', 'Fore_Top'))
VIEWS = {'bow': ((74, 30, 142), (0, 7, 18), 34), 'quarter': ((-78, 32, -142), (0, 7, -20), 34), 'port': ((256, 16, 0), (0, 13, 0), 43), 'stbd': ((-256, 16, 0), (0, 13, 0), 43), 'top': ((0, 262, 0), (0, 0, .01), 43), 'under': ((46, -18, -122), (0, -5, -70), 34),
         'bridge': ((34, 32, 58), (0, 18, 15), 40), 'bridgeaft': ((-36, 36, -14), (0, 19, 11), 40), 'fcsl': ((24, 20, 110), (0, 7, 72), 40), 'waist': ((40, 28, -36), (0, 13, -8), 44), 'waist2': ((-42, 24, 30), (0, 10, 6), 44), 'case': ((42, 13, 18), (9, 9, 8), 36),
         'after': ((36, 28, -58), (0, 12, -28), 42), 'quarterdeck': ((-32, 28, -98), (0, 6, -62), 42), 'stern': ((26, 18, -114), (0, 5, -82), 38), 'mast': ((36, 44, 44), (0, 33, 13), 36), 'nav': ((18, 28, 46), (0, 19.5, 15), 42), 'bows': ((40, 10, 120), (0, 3, 82), 28), 'mast2': ((30, 44, -56), (0, 30, -23), 40)}
LAMPS = []


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=36, up=7, across=12); H.crease = 40; out.append(H); dk(top, lambda z: 'deck' if z > 72 else 'wood'); dk(low, lambda z: 'wood')
    underwater(out); sides(out); forecastle(out); casemates(out); gun_deck(out); bridge_foot(out); bridge(out); nav_bridge(out); directors(out); foremast(out); funnel(out); boats(out); cranes(out); after_well(out); mainmast(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t356c4': 34, 't356c4k': 34})


def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); foot = table([(-50, -8.8), (-64, -8.76), (-66, -8.3), (-71, -6.6), (-75.6, -4.9), (-78, -4.7), (-81, -5.2), (-83, -5.6), (-84.2, -5.65)]); w = table([(-50, .8), (-60, .7), (-72, .5), (-80, .42), (-84.2, .4)]); R = []
    for z in (-50, -54, -58, -62, -64, -66, -68.5, -71, -73.5, -75.6, -78, -80, -82, -83.4, -84.2):
        h0, h1 = foot(z), L.y(L.k(f_(z)))+1.0; h1 = max(h1, h0+.5); hh = [lerp(h0, h1, t) for t in (0, .04, .25, .5, .8, 1)]; q = [w(z)*.7]+[w(z)]*5; R.append([(a, h, z) for a, h in zip(q, hh)]+[(-a, h, z) for a, h in reversed(list(zip(q, hh)))])
    K.loft(R, 'hull'); rudder(K, [(-8.6, -82.0), (-5.75, -82.0), (-5.6, -84.6), (-2.6, -84.7)], [(-8.6, -89.9), (-5.75, -90.1), (-5.6, -90.1), (-2.6, -89.9)], 1.3); [K.cyl(.34, .5, 0, y, -84.5, 'y', 16, .03, 'hull') for y in (-3.4, -4.9)]
    for sg in (1, -1):
        for x0, y0, z0, x1, y1, z1, arms in ((7.2, -5.6, -58.5, 7.67, -6.05, -68.1, (-67.0,)), (2.5, -5.9, -66.5, 2.82, -6.46, -76.6, (-75.6,))):
            a, b = Vector((sg*x0, y0, z0)), Vector((sg*x1, y1, z1)); u = (b-a).normalized(); c = lambda z: a.lerp(b, (z-a.z)/(b.z-a.z)); K.tube([tuple(a), tuple(b)], .25, 18, 'hull'); K.tube([tuple(c(z0)+Vector((0, .6, 0))), tuple(c(z0-2.2)), tuple(c(z0-4.0)), tuple(c(z0-4.7))], .5, 18, 'hull')
            for z in arms:
                q = c(z); K.tube([tuple(q-u*.9), tuple(q-u*.7), tuple(q+u*.7), tuple(q+u*.9)], .46, 18, 'hull')
                for X in (x1-1.6, x1+.25):
                    e = Vector((sg*X, 0, z+.2)); e.y = next((v for v in [q.y+.02*k for k in range(500)] if L.half(e.z, v) > X), q.y+2.5)+.25; foil(K, q, e, 1.0, .17)
    bilge_keel(K, L, -26, 30, y=lambda z: -7.8, d=.7)


def sides(out):
    F = P('Hull_Fittings'); out.append(F); SH.side(F, -90.4, 89.4, ports=((40, 78, 3.6, 1.6), (-84, -56, 4.0, 1.5)), steps=(72, 23.4, -25.2, -52, -78), guard=((25, 14.6), (-60, -68)), stem=(-5, -3, -1, 1, 3, 5, 7), cable=(3.35, -66, 62), strakes=((5.2, 20, 80),))
    SH.numbers(out, '38', (76.6, 4.7, 1.3), (-84.0, 2.7, .95))
    for sg in (1, -1):
        q = [(ZB, 7.7), (ZB-.3, 6.8), (ZB-.8, 6.1), (ZB-1.6, 5.6), (ZB-3.0, 5.28), (ZB, 5.2)]; F.add([(sg*(L.half(z, min(y, 7.5))-o), y, z) for o in (0, .1) for z, y in q], [(0, 1, 2, 3, 4, 5) if sg > 0 else (5, 4, 3, 2, 1, 0), (11, 10, 9, 8, 7, 6) if sg > 0 else (6, 7, 8, 9, 10, 11)]+[(i, i+6, (i+1) % 6+6, (i+1) % 6) for i in range(6)], 'grey')
        # the shelf of her deck that stands out by her third and fourth casemates; the plated-up ports of the guns she once had low in her side
        zz = [lerp(-2.4, 10.4, i/10) for i in range(11)]; e = lambda z: L.half(z, 7.6); k = lambda z: min(1, (z+2.4)/.9+.12, (10.4-z)/2.0+.02); g = [(e(z)+.75*k(z), z) for z in zz]
        F.prism(side([(e(zz[0])-.4, zz[0])]+g+[(e(zz[-1])-.4, zz[-1])], sg), 7.5, 7.64, 'grey'); [knee(F, (sg*(e(z)-.05), z), (sg*(e(z)+.68), z), 7.5, .8, .05, False) for z in zz[1:-1]]; F.tube([(sg*x, 7.62, z) for x, z in g], .05, 5, 'grey')
        for z in (67.6, 51.6, -58.6, -72.4): SH.on_side(F, sg, z, (6.35 if z > 0 else 4.0), lambda: (F.box(2.5, 1.5, .1, 0, 0, .02, .04, 'grey'), F.tube(rr_(1.2, .7, .15), .035, 5, 'grey', closed=True), [stud(F, x_, y_, .08, .024, .018) for x_ in [-1.1+.275*i for i in range(9)] for y_ in (-.62, .62)]))
        for z in (70, 56, 40, 12.6, -5.4, -30, -46): F.tube([(sg*(L.half(z, 5)+.07), 6.9 if z > ZB else 4.8, z), (sg*(L.half(z, 4.4)+.08), 4.4, z), (sg*(L.half(z, 3.2)+.1), 3.1, z), (sg*(L.half(z, 2.2)+.1), 2.2, z)], .07, 6, 'grey')
        q = [(sg*(L.half(z, 7.2)+.2), 7.2, z) for z in [lerp(26.6, 15.4, i/5) for i in range(6)]]; F.tube(q, .13, 10, 'wood')
        anchor(F, L, 81.6, 5.5, 1.1) if sg > 0 else None
    B = P('Break_Bulkhead'); out.append(B); w = ME(ZB+.1)-.05; B.prism([(w, ZB-.02), (-w, ZB-.02), (-w, ZB+.1), (w, ZB+.1)], 5.2, lambda x, z: MD(x, z)+.01, 'grey'); B.push(T(0, 0, ZB-.02) @ RY(pi)); [(B.push(T(x, 5.4, 0)), B.door(0, 0, 0, 'z+', .75, 1.6), B.pop()) for x in (-9.0, -5.6, 5.6, 9.0)]; [(B.push(T(x, 6.6, 0)), fn(B), B.pop()) for x, fn in ((-7.2, hoserack), (7.2, hoserack), (-10.6, stow), (10.6, stow))]; B.pop()
    [B.stairs((sg*11.9, 5.35, -20.0), (sg*11.9, MD(11.9, ZB+.2), ZB+.1), .7) for sg in (1, -1)]


def forecastle(out):
    F = P('Forecastle'); out.append(F); anchor(F, L, 85.2, 5.7, 1.1); SH.tackle(F, 82.6, 60.4, (78.2, 73.4), (3.4, 63.2), 1.1, 1.9, .085, 1.15); SH.staffs(F, 89.6, None, 6.6); SH.breakwater(F, 66.6 if 0 else 57.0, 6.8, 2.2)
    SH.put(F, vents=((3.2, 76.4, .42, 1.0), (5.0, 66.4, .5, 1.15), (6.8, 54.6, .5, 1.2), (7.6, 44.4, .5, 1.2), (6.6, 40.8, .42, 1.05), (10.4, 31.0, .42, 1.05), (11.4, 26.0, .4, 1.0)), hatches=((3.6, 71.0, 1.0, 1.4), (6.2, 61.6, 1.1, 1.5), (8.6, 48.6, 1.1, 1.5), (10.4, 35.6, 1.0, 1.4)), mid=((85.4, .8, 1.1), (76.0, 1.0, 1.4), (67.6, 1.1, 1.6), (55.4, 1.0, 1.3)),
           hoses=((6.6, 58.6), (9.6, 41.6), (11.8, 21.8)), reels=((4.6, 69.4), (7.8, 51.0), (9.8, 38.0)), geese=((2.4, 85.0), (5.0, 73.6), (8.6, 46.0)), rafts=((9.6, 44.6, -.12, 2),), boxes=((8.6, 32.4, None),), vanes=((10.8, 33.4),), lockers=((7.4, 53.0, 1.5), (5.8, 64.2, 1.3)))
    # her mooring post, the tall ventilator between her chains
    v = MD(0, 78.8); F.lathe([(.32, 0), (.32, .1), (.22, .2), (.22, 2.3), (.3, 2.34), (.3, 2.6), (0, 2.8)], 0, v, 79.6, 'y', 16, 'grey')
    SH.rails(F, (87.8, ZB+.3)); SH.gear(F, (82.6, 69.4, 53.4, 38.4, 22.0, -14.0), (77.4, 62.6, 46.6, 29.6, -13.0), nets=(65.0, 50.0)); SH.barbette(F, TT[0][0], TT[0][1], 4.65, 4.8); SH.barbette(F, TT[1][0], TT[1][1], 4.65, 4.8); z = TT[1][0]
    skirted(F, z, 4.66, 9.5, skip=lambda a: abs(math.remainder(a-pi, 2*pi)) < .7); [F.tube([(4.67*math.sin(a), v, z+4.67*math.cos(a)) for a in [2*pi*i/60 for i in range(60)]], .035, 5, 'grey', closed=True) for v in (8.7, 10.2, 11.9)]
    for sg in (1, -1):
        F.push(T(0, 0, z) @ RY(sg*1.25)); F.rungs(0, 7.9, 12.2, 4.66, 'z+', .42, .33, .12); F.pop(); wire_reel(F, sg*3.6, MD(3.6, 39.9), 40.2, sg*.5)
        F.push(T(0, 0, z) @ RY(sg*.95) @ T(0, 10.1, 4.9)); boom(F, 4.0, .16); F.pop()


# ---- her casemates ------------------------------------------------------------------------------------------------------------------------------------
CW = [(10.05, -16.8), (10.05, -11.65)]+bay(CAS[4], pi+.35, 2*pi+.35)+[(11.9, -8.0), (11.9, -2.25)]+bay(CAS[3], pi+.35, 2*pi+.25)+[(13.7, 1.2), (13.7, 7.2)]+bay(CAS[2], pi-.25, 2*pi-.3)+[(11.9, 11.2), (11.9, 16.9)]+bay(CAS[1], pi-.35, 2*pi-.35)+[(9.9, 20.8), (9.9, 23.3), (7.2, 26.3)]+bay(CAS[0], pi-.6, 2*pi-.4)+[(5.0, 30.4), (4.0, 31.6)]
OUT = {0: (-.9, 2.1), 1: (-.6, 2.4), 2: (-.5, 2.4), 3: (.6, 3.6), 4: (.7, 3.8)}


def casemates(out):
    A = P('Casemates'); out.append(A); A.prism(M(CW), lambda x, z: MD(x, max(z, ZB+.01))-.06, S1-.04, 'grey', top=False, bottom=False)
    for sg in (1, -1):
        for i, c in enumerate(CAS):                                              # the sill each gun looks over, its rounded coaming, the lip of deck over it
            x, z = c[:2]; lo = MD(x, z); a0, a1 = OUT[i]; f = [(x+1.62*math.sin(a), z+1.62*math.cos(a)) for a in [lerp(pi/2+1.35, pi/2-1.35, k/18) for k in range(19)]]
            A.wall(side(f, sg), lo-.04, lo+.68, .08); A.tube([(sg*a, lo+.68, b) for a, b in f], .055, 6, 'grey'); A.wall(side(f, sg), lo+1.95, S1-.04, .08); A.tube([(sg*a, lo+1.97, b) for a, b in f], .055, 6, 'grey')
            for a in (pi/2+1.35, pi/2-1.35): A.beam((sg*(x+1.62*math.sin(a)), lo+.6, z+1.62*math.cos(a)), (sg*(x+1.62*math.sin(a)), lo+2.0, z+1.62*math.cos(a)), .12, .12, 'grey')
    segs = [([(10.1, -16.6), (10.1, -11.8)], 381, (-13.4,)), ([(11.95, -7.9), (11.95, -2.4)], 382, ()), ([(13.75, 1.3), (13.75, 7.1)], 383, (4.2,)), ([(11.95, 11.3), (11.95, 16.8)], 384, ()), ([(9.95, 20.9), (9.95, 23.2)], 385, ()), ([(9.85, 23.45), (7.35, 26.2)], 386, ())]
    for o, sd, ld in segs:
        W = Wall(A, o, 7.75, S1-.08); [W.ladder(W.z(z), 1.0) for z in ld]; W.door(.3 if o[0][1] != o[1][1] and abs(o[1][1]-o[0][1]) > 3 else .5) if sd != 386 else None; W.fill(sd, ('spares', 'jbox', 'hose', 'pipes', 'stow', 'buoy', 'pipes3'), .25, .95); W.ports(1.5, 1.4); W.plates(1.3)
    for sg in (1, -1): A.stairs((sg*10.9, MD(10.9, 25.7), 26.0), (sg*8.9, S1, 24.2), .62) if 0 else stair(A, (sg*9.6, MD(9.6, 26.4), 26.6), (sg*8.7, S1, 24.4), .62)
    A.push(T(0, 0, -16.8) @ RY(pi)); [(A.push(T(x, 7.85, 0)), A.door(0, 0, 0, 'z+', .72, 1.6), A.pop()) for x in (-7.6, 7.6)]; [(A.push(T(x, 9.0, 0)), pipes(A, 1.6, 3), A.pop()) for x in (-5.4, 5.4)]; A.pop()


D1 = [(10.15, -16.9), (10.15, -11.9)]+around(CAS[4], 2.15, .7, 2.6, 8)+[(12.0, -7.5), (12.0, -2.9)]+around(CAS[3], 2.15, .6, 2.5, 8)+[(13.85, 1.6), (13.85, 6.8)]+around(CAS[2], 2.15, .6, 2.6, 8)+[(12.0, 11.8), (12.0, 16.2)]+around(CAS[1], 2.15, .6, 2.6, 8)+[(10.0, 21.4), (10.0, 23.35), (7.6, 26.0)]+around(CAS[0], 2.1, 1.0, 2.9, 8)+[(4.1, 31.6)]
BW = [[(6.4, 18.4), (9.4, 18.3), (9.75, 19.0), (9.75, 23.2), (8.4, 24.8)], [(8.2, 9.2), (10.4, 9.0), (11.6, 10.3), (11.75, 13.6), (11.0, 15.4), (9.6, 16.2), (7.6, 16.2)],
      [(10.2, -.5), (12.4, -.3), (13.6, 1.0), (13.7, 4.4), (12.6, 6.2), (11.2, 6.8), (9.8, 6.7)], [(8.4, -9.6), (10.6, -9.6), (11.75, -8.4), (11.8, -4.8), (10.9, -3.3), (9.4, -2.7), (8.2, -2.8)]]                # the bulwarks round her open five-inch, port side aft to forward


def gun_deck(out):
    A = P('Gun_Deck'); out.append(A); deck_plate(A, M(D1), S1, .16)
    for sg in (1, -1):
        for o, (gx, gz, _) in zip(BW, OPEN):                                     # each bulwark: high fore and aft, cut down abreast its gun, stayed outside
            ln = Line(chamfer(o, .5, 4)); n = 30; pts = [ln.at(ln.L*i/n) for i in range(n+1)]; hh = lambda x, z: 1.78-.62*max(0, min(1, 1.7-abs(z-gz)/1.1))*(1 if x > gx+1.2 else 0)
            for off, f in ((.03, 1), (-.0, -1)):
                V = [(sg*x, S1, z) for x, z in outset(pts, off)]+[(sg*x, S1+hh(x, z), z) for x, z in outset(pts, off)]; m = len(pts); F_l = [(i, i+1, m+i+1, m+i) for i in range(m-1)]; A.add(V, F_l if (f > 0) == (sg > 0) else [q[::-1] for q in F_l], 'grey')
            A.tube([(sg*x, S1+hh(x, z)+.02, z) for x, z in outset(pts, .015)], .045, 6, 'grey'); lo = Line(outset(pts, .03)); k = 9
            for i in range(k+1):
                t = lo.L*(.02+.96*i/k); x, z = lo.at(t); h = hh(x, z)
                if sg > 0: A.push(lo.frame(t, S1))
                else: A.push(Matrix.Scale(-1, 4, (1, 0, 0)) @ lo.frame(t, S1) @ Matrix.Scale(-1, 4, (1, 0, 0)))
                web(A, [(0, h-.1), (.09, h-.1), (.3, 0), (0, 0)], .05); A.pop()
            A.lathe([(1.35, -.02), (1.35, .05), (0, .05)], sg*gx, S1, gz, 'y', 40, 'grey'); ready_box(A, sg*(gx-2.0), S1, gz-1.6, 1.2, .95, .6, sg*pi/2); ready_box(A, sg*(gx-2.0), S1, gz+1.2, 1.2, .95, .6, sg*pi/2)
        lines_on(A, side([(10.05, -16.8), (10.05, -11.9), (10.6, -11.9)], sg), S1, every=1.5); lines_on(A, side([(12.9, -2.6), (14.2, -1.8), (14.4, -.6), (14.0, .4)], sg), S1, every=1.1); lines_on(A, side([(14.1, 7.6), (14.5, 9.2), (14.0, 10.8), (12.6, 11.4)], sg), S1, every=1.1); lines_on(A, side([(12.2, 17.3), (12.6, 18.9), (12.1, 20.3), (10.3, 21.0)], sg), S1, every=1.1)
        for x, z, r, h in ((7.4, -1.6, .45, 1.1), (6.2, 15.0, .42, 1.05), (7.6, 8.0, .4, 1.0), (7.2, -12.6, .5, 1.2)): mushroom(A, sg*x, S1, z, r, h)
        # the quad's round tub at the shoulder of it, on its drum
        x, z, v = QUAD[0][:3]; quad_pit(A, sg*x, z, v, 2.35, (-pi/2+.3, D(48)), base=S1-.1, n=7, h=1.35)
        A.locker(sg*8.0, S1, -14.6, 1.6, 1.0, .7, 0, 'grey'); hosereel(A, sg*8.6, S1, -11.4, sg*pi/2, .42, .66)
        # the big cowled trunks set askew beside her funnel
        A.push(T(sg*6.1, S1, 4.4) @ RY(sg*.62)); A.box(1.3, 3.2, 3.0, 0, 1.6, 0, .08, 'grey'); A.box(1.4, .1, 3.1, 0, 3.25, 0, .03, 'grey'); [(A.push(T(q*.66, 2.2, e) @ RY(q*pi/2)), louvre(A, 1.1, 1.3, 7), A.pop()) for q in (1, -1) for e in (-.75, .75)]; [A.beam((q*.66, .1, e), (q*.66, 3.1, e), .05, .08, 'grey') for q in (1, -1) for e in (-1.4, 0, 1.4)]; A.pop()
    lines_on(A, [(10.05, -16.8), (4.2, -16.8), (-4.2, -16.8), (-10.05, -16.8)], S1, every=1.5)


# ---- the foot of her bridge: the arches it stands on ------------------------------------------------------------------------------------------------------
DP1 = [(3.4, 7.4), (6.0, 7.4), (6.9, 9.2), (6.95, 13.6), (5.1, 17.5), (4.95, 21.7), (4.2, 24.3), (3.3, 26.0), (1.9, 27.0), (.01, 27.3)]


def arch(p, x0, x1, y0, y1, spans, t=.1, r=.8):
    """A plate wall from x0 to x1 pierced by round-headed openings [(from, to, head)], in its own frame."""
    o = [(x0, y0)]
    for a, b, h in spans: o += [(a, y0), (a, h-r)]+[(a+r-r*math.cos(q), h-r+r*math.sin(q)) for q in [pi/2*i/6 for i in range(1, 7)]]+[(b-r+r*math.sin(q), h-r+r*math.cos(q)) for q in [pi/2*i/6 for i in range(0, 7)]]+[(b, y0)]
    o += [(x1, y0), (x1, y1), (x0, y1)]; V = [(x, y, z) for z in (t/2, -t/2) for x, y in o]; n = len(o); p.add(V, [(i, (i+1) % n, n+(i+1) % n, n+i)[::-1] for i in range(n)], 'grey')
    # its faces as strips: the lintel, the piers
    xs = [x0]+[q for a, b, _ in spans for q in (a, b)]+[x1]
    for z, s in ((t/2, 1), (-t/2, -1)):
        F = []; V = []
        def quad(*q): k = len(V); V.extend((x, y, z) for x, y in q); F.append((k, k+1, k+2, k+3) if s > 0 else (k+3, k+2, k+1, k))
        for i in range(0, len(xs), 2): quad((xs[i], y0), (xs[i+1], y0), (xs[i+1], y1), (xs[i], y1))
        for a, b, h in spans:
            quad((a, h), (b, h), (b, y1), (a, y1))
            for i in range(6): q0, q1 = pi/2*i/6, pi/2*(i+1)/6; quad((a, h-r+r*math.sin(q0)), (a+r-r*math.cos(q0), h-r+r*math.sin(q0)), (a+r-r*math.cos(q1), h-r+r*math.sin(q1)), (a, h-r+r*math.sin(q1))); quad((b-r+r*math.cos(q0), h-r+r*math.sin(q0)), (b, h-r+r*math.sin(q0)), (b, h-r+r*math.sin(q1)), (b-r+r*math.cos(q1), h-r+r*math.sin(q1)))
        p.add(V, F, 'grey')
    for a, b, h in spans: p.tube([(a, y0, 0), (a, h-r, 0)]+[(a+r-r*math.cos(q), h-r+r*math.sin(q), 0) for q in [pi/2*i/6 for i in range(1, 7)]]+[(b-r+r*math.sin(q), h-r+r*math.cos(q), 0) for q in [pi/2*i/6 for i in range(0, 7)]]+[(b, y0, 0)], .07, 6, 'grey')


def bridge_foot(out):
    B = P('Bridge_Foot'); out.append(B)
    for o, sd in (([(3.9, 9.4), (3.9, 12.9)], 387), ([(1.8, 14.2), (1.8, 17.4)], 388), ([(4.8, 18.8), (4.8, 21.4)], 389), ([(3.25, 21.4), (3.25, 24.6), (2.2, 26.1)], 390)):
        B.prism(M(o), S1-.02, P1-.1, 'grey', bottom=False, top=False); W = Wall(B, o, S1, P1-.14); W.door(.4 if sd != 390 else .3); W.fill(sd, ('jbox', 'hose', 'pipes', 'stow'), .3, .95); W.ports(3.2, 1.6); W.plates(1.3)
    for y, x in ((11.6, 1.0), (11.6, -1.0), (13.4, 0)): B.port(x, y, 26.11, 'z+', .17)
    for sg in (1, -1):
        # the arched wall along its flank, the pillars of its after corner
        for (xa, za), (xb, zb), sp in (((6.75, 8.0), (6.85, 13.6), ((.45, 2.35, 13.2), (3.0, 5.1, 13.2))), ((6.85, 13.6), (4.95, 17.9), ((.5, 3.9, 13.2),))):
            l = math.dist((xa, za), (xb, zb)); a = math.atan2(xb-xa, zb-za)
            # its x runs from fore to aft on her port side, so that its face looks outboard
            B.push(T(sg*xb, 0, zb) @ RY(sg*a+(pi/2 if sg > 0 else -pi/2))); q = [(l-t1, l-t0, h) for t0, t1, h in reversed(sp)]; arch(B, 0, l, S1, P1-.12, q) if sg > 0 else arch(B, -l, 0, S1, P1-.12, [(-b_, -a_, h) for a_, b_, h in reversed(q)]); B.pop()
        W = [(4.95, 17.9), (4.95, 18.8)]; B.wall(side(W, sg), S1, P1-.1, .08)
        B.push(T(sg*7.9, 0, 7.6)); B.pop(); B.rod((sg*8.7, S1, 7.2), (sg*8.7, P1-.1, 7.2), .09, 8, 'grey'); deck_plate(B, side([(5.9, 6.4), (8.4, 6.1), (9.4, 6.6), (9.4, 7.8), (8.6, 8.4), (6.6, 8.4)], sg), P1, .1); lines_on(B, side([(6.0, 6.45), (8.4, 6.15), (9.34, 6.64), (9.34, 7.76), (8.56, 8.34), (6.95, 8.34)], sg), P1, every=1.1); LAMPS.append((sg*8.4, P1+.02, 7.2, sg))


def bridge(out):
    """Her conning tower's deck: its bulwark, the pilothouse before it, the armoured drum."""
    N = P('Navigating_Bridge'); out.append(N); deck_plate(N, M(DP1), P1, .13); o = DP1[3:-1]
    ln = [(x, z) for x, z in o]
    for sg in (1, -1):
        q = side(ln, sg); N.wall(q, lambda x, z: P1-.13-(1.1 if z > 21.5 else 0)*min(1, max(0, (z-21.5)/2)), lambda x, z: P1+1.35+.45*min(1, max(0, (z-22)/2)), .05); N.tube([(x, P1+1.35+.45*min(1, max(0, (z-22)/2)), z) for x, z in q], .045, 6, 'grey')
        lo = Line(ln); n = 11
        for i in range(n+1):
            t = lo.L*(.02+.96*i/n); x, z = lo.at(t); a = lo.yaw(t); h = 1.35+.45*min(1, max(0, (z-22)/2)); N.push(T(sg*x, P1, z) @ RY(sg*a)); strap(N, .1, h+.1, 0, h/2-.05, .02, .02); N.pop(); N.push(T(sg*x, P1, z) @ RY(sg*a+pi)); web(N, [(.03, h-.05), (.07, h-.05), (.42, 0), (.03, 0)], .035); N.pop()
        lines_on(N, side([(6.85, 13.4), (6.85, 9.3), (6.0, 7.5), (3.4, 7.5)][::-1], sg), P1, every=1.3)
    N.wall([(1.9, 27.0), (-1.9, 27.0)], P1-1.2, P1+1.8, .05); N.tube([(1.9, P1+1.8, 27.0), (-1.9, P1+1.8, 27.0)], .045, 6, 'grey')
    # her conning tower: a round-cornered block of armour, its slits, its lid
    ov = [(2.95*math.copysign(abs(math.cos(a))**.72, math.cos(a)), 24.15+2.2*math.copysign(abs(math.sin(a))**.72, math.sin(a))) for a in [2*pi*i/48 for i in range(48)]]; N.loft([[(x*k, y, 24.15+(z-24.15)*k) for x, z in ov] for k, y in ((1, P1-.05), (1, 17.0), (.985, 17.12), (.93, 17.2))], 'grey'); N.tube([(x*1.004, 15.2, z) for x, z in ov], .035, 5, 'grey', closed=True)
    for i in (1, 4, 7, 9, 12, 15, 17, 20, 23): x, z = ov[i*2]; a = math.atan2(ov[i*2+1][1]-ov[i*2-1][1], -(ov[i*2+1][0]-ov[i*2-1][0])); N.push(T(x, 16.35, z) @ RY(math.atan2(x/2.95, (z-24.15)/2.2))); N.cube(.62, .13, .05, 0, 0, .0, 'dark'); N.box(.8, .05, .1, 0, .12, .03, .01, 'grey'); N.pop()
    for x, z in ((1.5, 24.6), (-1.5, 24.6), (0, 25.2)): N.lathe([(.12, 0), (.12, .5), (.18, .54), (.18, .8), (0, .84)], x, 17.2, z, 'y', 14, 'grey')
    # the pilothouse abaft it, its square ports
    B = P('Bridge'); out.append(B); w = [(4.35, 17.4), (4.35, 21.0), (3.4, 22.3)]; B.prism(M(w), P1, 15.6, 'grey', bottom=False, top=False); full = w+[(-x, z) for x, z in reversed(w)]
    for sg in (1, -1): framed(B, Line(side(w, sg)) if sg > 0 else Line([(-x, z) for x, z in reversed(w)]), 15.62, .78, .6, mull=.1, visor=.18, wipe=1)
    B.wall([(3.4, 22.3), (-3.4, 22.3)], 15.6, 16.44, .06); B.wall(full, 16.42, P2-.1, .06); B.prism([(x*.9, z-.1 if z > 18 else z+.1) for x, z in full], P1+.04, P2-.1, 'black', bottom=False, top=False) if 0 else B.prism(M([(2.4, 17.5), (2.4, 20.6)]), P1+.04, P2-.1, 'dark', bottom=False, top=False)
    B.push(T(0, 0, 17.4) @ RY(pi)); [(B.push(T(x, P1+.12, 0)), B.door(0, 0, 0, 'z+', .7, 1.6), B.pop()) for x in (-3.4, 3.4)]; B.pop(); W = Wall(B, w[:2], P1, 15.6); W.put(W.z(18.4), 15.0, stow, 1.1, .7, w=1.2); W.plates(1.2)
    # the core of the tower
    q = [(2.35, 12.8), (2.35, 19.6)]; B.prism(M(q), P1-.02, P4-.1, 'grey', bottom=False, top=False); W = Wall(B, q, P1, P2-.1); W.door(W.z(14.2)); W.fill(391, ('jbox', 'hose', 'stow'), .3, .9); W.plates(1.4); W = Wall(B, q, P2, P3-.1); W.door(W.z(16.4), h=1.5); W.fill(392, ('jbox', 'hose', 'stow', 'lamp'), .3, .9); W.plates(1.4)
    B.push(T(0, 0, 12.8) @ RY(pi)); [(B.push(T(0, v+.12, 0)), B.door(0, 0, 0, 'z+', .7, 1.55), B.pop()) for v in (P1, P2, P3)]; [B.port(x, v, 0, 'z+', .16) for x in (-1.5, 1.5) for v in (16.0, 18.7, 20.9)]; [(B.push(T(-1.6, v, 0)), hoserack(B), B.pop()) for v in (15.4,)]; B.pop()


# ---- her flag deck, her navigating bridge ------------------------------------------------------------------------------------------------------------------------
D2 = [(2.4, 10.4), (4.6, 10.4), (4.75, 15.0), (4.75, 21.2), (3.7, 22.7), (.01, 22.8)]
D3 = [(2.4, 11.0), (4.2, 11.0), (4.3, 14.6), (3.6, 17.6), (4.0, 18.6), (4.0, 20.9), (2.9, 22.3), (1.0, 22.9), (.01, 22.95)]


def nav_bridge(out):
    B = P('Flag_Deck'); out.append(B); deck_plate(B, M(D2), P2, .12)
    for sg in (1, -1):
        lines_on(B, side([(2.5, 10.45), (4.55, 10.45), (4.7, 15.0), (4.7, 21.15), (3.65, 22.62)], sg), P2, every=1.3); flagbag(B, sg*4.2, P2, 16.8, 1.6); signal12(B, sg*4.1, P2, 20.6, sg*1.2, 1.4); [B.rod((sg*4.5, P1, z), (sg*4.6, P2-.12, z), .06, 6, 'grey') for z in (10.7, 13.6)]; mk51(B, sg*3.0, P2+.02, 21.4, sg*.6); B.locker(sg*2.9, P2, 14.6, 1.2, .9, .5, sg*pi/2, 'grey')
        stair(B, (sg*3.4, P1, 12.6), (sg*3.4, P2, 10.7), .58); stair(B, (sg*3.2, P2, 13.6), (sg*3.2, P3, 11.6), .58)
    lines_on(B, [(3.4, 22.72), (-3.4, 22.72)], P2, every=1.3)
    N = P('Upper_Bridge'); out.append(N); deck_plate(N, M(D3), P3, .13); f = D3[4:-1]; full = f+[(-x, z) for x, z in reversed(f)]; screen(N, full, P3-.13, P3+1.3, every=.85, deflect=True); [N.rod((sg*3.6, P2, z), (sg*3.8, P3-.13, z), .07, 7, 'grey') for sg in (1, -1) for z in (18.8, 21.0)]
    q = [(2.4, 13.0), (3.0, 14.8), (3.0, 19.0), (2.2, 20.6), (.8, 21.3)]; N.prism(M(q), P3-.02, P4-.1, 'grey', bottom=False, top=False); W = Wall(N, q[1:3], P3, P4-.12); W.door(W.z(17.6)); W.fill(393, ('jbox', 'hose', 'stow'), .3, .9); W.ports(1.6, 1.3); W.plates(1.3); g = q[2:]; framed(N, Line(g+[(-x, z) for x, z in reversed(g)]), P3+1.15, .74, .62, mull=.1, visor=.16, wipe=1)
    for sg in (1, -1):
        lines_on(N, side([(2.5, 11.05), (4.15, 11.05), (4.24, 14.6), (3.56, 17.5)], sg), P3, every=1.2); pelorus(N, sg*3.4, P3, 20.2); lookout(N, sg*3.5, P3, 19.2, sg*1.2); voice(N, sg*1.2, P3, 22.2); stair(N, (sg*3.6, P3, 14.4), (sg*3.6, P4, 12.0), .56) if 0 else None
        # the plotting box that hangs under each director
        N.prism(side([(4.4, 9.3), (7.2, 9.3), (7.2, 12.2), (4.4, 12.2)], sg), P3, 20.9, 'grey'); W = Wall(N, [(7.2, 9.5), (7.2, 12.0)], P3, 20.85) if sg > 0 else None
        if W: W.ports(.95, 1.0); W.plates(.9)
        N.beam((sg*3.4, P3+.1, 10.8), (sg*4.5, P3+.1, 10.8), 1.2, .14, 'grey'); N.push(T(sg*5.8, P3+.1, 9.3) @ RY(pi)); N.door(0, 0, 0, 'z+', .62, 1.35); N.pop()


# ---- the deck of her directors ----------------------------------------------------------------------------------------------------------------------------------------
D4 = [(2.6, 10.4)]+lobe(5.8, 10.8, 2.45, pi+.6, .35, 16)+[(4.6, 14.6), (2.9, 17.6), (1.7, 19.8), (1.3, 21.0)]


def directors(out):
    D = P('Director_Deck'); out.append(D); deck_plate(D, M(D4), P4, .15); w = [(3.0, 13.2), (3.0, 15.8), (2.4, 18.0), (1.2, 19.4)]; full = w+[(-x, z) for x, z in reversed(w)]; screen(D, full, P4, P4+1.4, every=.85); D.prism(M([(2.6, 10.9), (2.9, 13.2)]), P4, P4+1.4, 'grey', bottom=False); deck_plate(D, M([(2.7, 10.8), (3.05, 13.3)]), P4+1.46, .08); lines_on(D, [(2.6, 13.2), (2.6, 10.9), (-2.6, 10.9), (-2.6, 13.2)], P4+1.46, every=1.2)
    for sg in (1, -1):
        c = (5.8, 10.8); lines_on(D, side(lobe(5.8, 10.8, 2.38, pi+.7, .3, 14), sg), P4, every=1.3); lines_on(D, side([(6.5, 13.1), (4.55, 14.5), (3.2, 16.9)], sg), P4, every=1.3)
        # the pillar it stands on, up from her gun deck
        D.lathe([(.62, 0), (.62, .1), (.48, .24), (.48, P3-S1)], sg*c[0], S1, c[1], 'y', 26, 'grey'); [D.lathe([(.5, 0), (.5, .1)], sg*c[0], v, c[1], 'y', 26, 'grey') for v in (12.4, 16.2, 18.2)]; [(D.push(T(sg*c[0], P4-.15, c[1]) @ RY(a)), web(D, [(1.2, -.9), (1.2, 0), (2.35, 0), (2.35, -.1)], .05), D.pop()) for a in [2*pi*i/8 for i in range(8)]]; D.lathe([(1.35, 20.9), (1.35, P4-.12)], sg*c[0], 0, c[1], 'y', 30, 'grey')
        us.mk33(D, sg*c[0], P4+1.0, c[1]); lookout(D, sg*3.6, P4, 15.2, sg*1.2) if 0 else None; lookout(D, sg*2.2, P4, 16.8, sg*1.0)
    # the rangefinder's round stage out over the front of it
    o = ring_of(0, 21.5, 1.65, n=30); deck_plate(D, o, P5, .1); lines_on(D, o+[o[0]], P5, h=.95, every=1.0); D.lathe([(.7, 0), (.7, .7), (1.5, P5-P4-.1)], 0, P4, 21.5, 'y', 28, 'grey'); D.beam((0, P4-.1, 21.6), (0, P3+2.0, 20.9), .5, .1, 'grey'); rangefinder(D, 0, P5, 21.5, 3.8, 0.0, .55); D.tube([(-1.9, P5+.1, 21.5)]*1+[(-1.7, P5+.2, 21.5)], .02, 4, 'grey') if 0 else None
    # the round hood of the lookout's post before the mast
    q = [(1.25*math.sin(a), 16.6+1.25*math.cos(a)) for a in [2*pi*i/10 for i in range(10)]]; D.loft([[(x*k, y, 16.6+(z-16.6)*k) for x, z in q] for k, y in ((1, P4), (1, P4+1.5), (.8, P4+2.1), (.35, P4+2.35))], 'grey'); [D.port(x, P4+1.1, 17.62, 'z+', .13) for x in (0,)]


def foremast(out):
    p = P('Fore_Tripod'); out.append(p); at = tripod(p, ZF, P4, YT, ((4.35, S1, 8.2), (.75, YT, 13.0)), .42, .34, .38, 'z+'); 
    # the walks between its legs; the light guns' stage before it
    for v, k in ((25.8, 1),): a = at(v); deck_plate(p, [(a[0]+.2, a[2]-.2), (a[0]+.2, ZF+.3), (-a[0]-.2, ZF+.3), (-a[0]-.2, a[2]-.2)], v, .07, 'dark'); lines_on(p, [(-a[0]-.15, ZF), (-a[0]-.15, a[2]-.1), (a[0]+.15, a[2]-.1), (a[0]+.15, ZF)], v, h=.95, every=1.0); p.beam((a[0], v-.12, a[2]), (-a[0], v-.12, a[2]), .12, .16, 'grey')
    a, b = at(24.0), at(28.4); [p.rod((q*a[0], a[1], a[2]), (0, 27.6, ZF-.3), .09, 7, 'grey') for q in (1, -1)]; [p.rod((q*b[0], b[1], b[2]), (0, 26.0, ZF-.3), .08, 7, 'grey') for q in (1, -1)]
    o = [(1.0, 14.4), (3.2, 15.2), (3.2, 17.0), (2.2, 17.9)]; v = 29.15; deck_plate(p, M(o), v, .1); f = o[:]; screen(p, f+[(-x, z) for x, z in reversed(f)], v-.1, v+1.1, every=.85); [oerlikon_seat(p, sg*OE[0][0], v, OE[0][1]) for sg in (1, -1)]
    for sg in (1, -1): p.rod((sg*.2, 26.4, ZF+.3), (sg*2.6, v-.1, 17.2), .09, 8, 'grey'); p.rod((sg*.2, 26.4, ZF+.2), (sg*2.8, v-.1, 15.2), .08, 7, 'grey'); p.beam((sg*.3, v-.16, ZF), (sg*2.9, v-.16, 16.6), .1, .14, 'grey')
    t = P('Fore_Top'); out.append(t); y = control_top(t, 14.3, YT)
    # what stands on its roof: the search set on its post, the topmast abaft
    deck_plate(t, [(1.6, 11.0), (1.6, 15.6), (.9, 16.6), (-.9, 16.6), (-1.6, 15.6), (-1.6, 11.0)][::1], y+.35, .08, 'dark'); lines_on(t, [(1.52, 15.55), (1.52, 11.1), (-1.52, 11.1), (-1.52, 15.55)], y+.35, h=.95, every=1.2); t.lathe([(.5, 0), (.5, 2.4), (.7, 2.5), (.7, 2.62), (0, 2.62)], 0, y+.35, 13.6, 'y', 24, 'grey'); radar_sc(t, 0, y+2.95, 13.6); pole(t, (0, y-.4, 11.3), (0, 47.0, 11.3), table([(35, .16), (47, .07)])); t.beam((0, y+.1, 11.3), (0, y+.1, 12.6), .3, .24, 'grey'); t.rungs(0, y+.8, 46.4, 11.16, 'z-', .36, .34, .1); yard(t, 40.6, 11.1, 4.6); yard_on(t, 44.4, 11.14, 1.8, .05, (.4, .7))
    # the light lattice spar that runs aft from its foot for her signal halyards
    for sg in (1, -1): [t.rod((sg*.8, YT+.35+e, 12.2), (sg*.8, YT+.35+e*.4, 5.4), .035, 5, 'grey') for e in (0, .55)]; [t.rod((sg*.8, YT+.35+(0 if i % 2 else .55*(1-.6*i/8)), lerp(12.2, 5.4, i/8)), (sg*.8, YT+.35+(.55*(1-.6*(i+1)/8) if i % 2 else 0), lerp(12.2, 5.4, (i+1)/8)), .02, 4, 'grey') for i in range(8)]
    [t.rod((-.8, YT+.38, z), (.8, YT+.38, z), .025, 4, 'grey') for z in (5.4, 7.4, 9.4, 11.4)]; t.rod((0, 35.0, 11.7), (0, YT+.6, 5.6), .02, 4, 'grey')


# ---- her funnel ------------------------------------------------------------------------------------------------------------------------------------------------------------
def funnel(out):
    p = P('Funnel'); out.append(p); hw, hl = 2.2, 3.0; q = [(3.3, .6), (3.3, 7.2), (2.4, 8.0)]; p.prism(M(chamfer(q, .3)), S1-.02, 13.2, 'grey', bottom=False); W = Wall(p, [(3.3, .9), (3.3, 7.0)], S1, 13.1); W.door(W.z(2.0)); W.put(W.z(5.0), 12.0, louvre, 1.7, 1.3, 7, w=1.9); W.fill(394, ('jbox', 'hose'), .3); W.plates(1.4)
    round_funnel(p, ZC, hw, hl, 13.0, 23.6, .12, (.35, .55), 0, pipes_=((pi-.02, .24, 1.1), (pi+.42, .16, .9), (.05, .14, 1.4), (.45, .1, .8), (-.35, .1, .8)), ladder=None, whips=False, every=1.3)
    m = 8; [p.tube([(0, 24.35, ZC)]+[(0+(hw*.9*math.sin(a)*t), 24.35-.35*t**2, ZC+hl*.9*math.cos(a)*t) for t in (.4, .75, 1.05)], .035, 5, 'grey') for a in [2*pi*i/m for i in range(m)]]
    for v in (20.9, 22.6): p.tube([(hw*1.02*math.cos(a), v, ZC+hl*1.02*math.sin(a)) for a in [2*pi*i/44 for i in range(44)]], .05, 6, 'grey', closed=True)
    # the walks round it: a shut gallery with its long slot, the light guns' deck over it, the lamps' low one before
    for sg in (1, -1):
        g = [(1.6, .9), (3.6, .9), (4.3, 1.6), (4.4, 5.2), (3.7, 6.4), (1.9, 7.0)]; h = [(1.5, .7), (3.6, .7), (4.5, 1.5), (4.6, 5.3), (3.8, 6.6), (1.8, 7.2)]
        deck_plate(p, side(g+[(1.0, 6.4), (1.0, 1.6)], sg), 16.7, .12); screen(p, side(g[1:-1], sg), 16.6, 17.65, every=.9); screen(p, side(g[1:-1], sg), 18.55, 19.2, every=.9, deflect=False); [p.rod((sg*a, 17.6, b), (sg*a, 18.6, b), .05, 6, 'grey') for a, b in g[1:-1]]
        deck_plate(p, side(h+[(1.0, 6.4), (1.0, 1.6)], sg), 19.3, .12); screen(p, side(h[1:-1], sg), 19.2, 20.5, every=.9); oerlikon_seat(p, sg*OE[1][0], 19.3, OE[1][1]); ready_box(p, sg*2.9, 19.3, 5.2, .95, .85, .45, 0)
        for z in (1.8, 4.9): [p.rod((sg*2.6, 13.2, z), (sg*a, 16.58, z), .07, 7, 'grey') for a in (4.1, 2.6)]
        p.rungs(sg*2.6, 13.3, 20.4, .72, 'z-', .4, .34, .1); whip9(p, sg*4.3, 20.5, 1.7, 5.4)
        k = [(2.2, 7.0), (4.2, 5.6), (4.2, 2.2), (2.6, .7)]; lines_on(p, side(k[::-1], sg), 13.2, every=1.4) if 0 else None
    p.rungs(0, 13.5, 23.3, ZC+hl+.02, 'z+', .42, .34, .13); [p.lathe([(.09, 0), (.09, .3), (.16, .5), (.16, .55), (0, .55)], s*.5, 21.2, ZC+hl+.35, 'y', 14, 'brass') for s in (1, -1)]; p.box(1.4, .06, .7, 0, 21.18, ZC+hl+.3, .015, 'grey')


# ---- her boats --------------------------------------------------------------------------------------------------------------------------------------------------------------------
def boats(out):
    A = P('Boats'); out.append(A)
    for x, z, y, l in ((0, -8.0, 11.5, 13.6), (-4.6, -7.4, 11.3, 13.4), (4.5, -7.8, 11.0, 11.0)):                    # the skids they lie on
        for zz in (z-l*.3, z, z+l*.28): A.beam((x-1.75, y-.12, zz), (x+1.75, y-.12, zz), .14, .2, 'grey'); [A.rod((x+e, S1, zz), (x+e, y-.2, zz), .07, 7, 'grey') for e in (-1.5, 0, 1.5)]; [A.rod((x-1.5*s_, S1+.1, zz), (x+1.5*s_, y-.25, zz), .03, 5, 'grey') for s_ in (1, -1)]
        [A.beam((x+e, y-.24, z-l*.36), (x+e, y-.24, z+l*.34), .08, .1, 'grey') for e in (-1.5, 1.5)]
    open_boat(A, 0, 11.5, -8.0, 14.4, 3.7, 1.7, 0, power=True); open_boat(A, 0, 13.7, -8.0, 12.8, 3.2, 1.3, 0, power=True); open_boat(A, 0, 15.25, -8.6, 8.2, 2.2, .95, 0)
    open_boat(A, -4.6, 11.3, -7.4, 14.2, 3.6, 1.7, 0, power=True); open_boat(A, -4.6, 13.4, -6.6, 12.0, 3.0, 1.2, 0); open_boat(A, -4.6, 14.85, -6.4, 7.8, 2.1, .9, 0); launch(A, 4.5, 11.0, -7.8, 11.4, 3.2, 1.6, 0, True)
    for x, z, y0, y1, l in ((0, -8.0, 13.0, 13.7, 12), (-4.6, -6.6, 12.8, 13.4, 11), (0, -8.6, 14.8, 15.25, 7), (-4.6, -6.4, 14.4, 14.85, 7)): chocks(A, x, y0, z, l, 2.4, .8, 0, y1-y0)
    for sg in (1, -1):                                                              # the whaleboats at the edge of the deck, in their davits
        x, z = 8.9, -13.9; chocks(A, sg*x, S1, z, 6.4, 1.9, .85, 0, .5); open_boat(A, sg*x, S1+.5, z, 8.0, 2.0, .95, 0)
    five_drill(A, 6.6, S1, -13.4); hatch(A, 0, S1, -15.2, 2.0, 1.5)


# ---- her cranes: a pair of round posts, a jib to each -------------------------------------------------------------------------------------------------------------------------------------
def cranes(out):
    A = P('Boat_Cranes'); out.append(A)
    for sg in (1, -1):
        x, z = 7.35, -17.75; A.lathe([(1.05, 5.2), (1.05, 5.4), (.72, 5.7), (.7, 15.3), (.95, 15.7), (1.15, 16.0), (1.15, 16.12), (0, 16.12)], sg*x, 0, z, 'y', 30, 'grey'); [A.tube([(sg*x+.72*math.sin(a), v, z+.72*math.cos(a)) for a in [2*pi*i/30 for i in range(30)]], .035, 5, 'grey', closed=True) for v in (7.6, 10.2, 12.8)]
        # the roller path and its caged gallery
        for v, r in ((16.12, 1.2), (17.0, 1.12)): A.lathe([(r, v), (r, v+.14), (0, v+.14)], sg*x, 0, z, 'y', 30, 'grey')
        [A.cube(.12, .74, .12, sg*x+.98*math.sin(a), 16.62, z+.98*math.cos(a), 'grey') for a in [2*pi*i/12 for i in range(12)]]; A.lathe([(.7, 16.2), (.7, 17.05)], sg*x, 0, z, 'y', 24, 'dark'); o = ring_of(sg*x, z, 1.75, n=30); deck_plate(A, o, 16.15, .07, 'dark'); lines_on(A, o+[o[0]], 16.15, h=.9, every=.9)
        A.lathe([(.8, 17.14), (.8, 18.4), (.62, 18.6), (.5, 21.4), (.44, 22.1), (.52, 22.15), (.52, 22.5), (.2, 22.8), (0, 22.8)], sg*x, 0, z, 'y', 26, 'grey'); A.push(T(sg*x, 0, z) @ RY(sg*pi/2)); A.rungs(0, 6.0, 15.4, .71, 'z+', .42, .34, .11); A.rungs(0, 17.4, 22.0, .62, 'z+', .38, .34, .12); A.pop()
        c = Vector((sg*x, 0, z)); d = Vector((sg*(-4.0), 0, 12.4)).normalized(); s_ = Vector((d.z, 0, -d.x)); yaw = math.atan2(d.x, d.z)
        A.push(T(*c) @ RY(yaw)); A.box(1.9, 1.3, 1.7, 0, 19.2, -1.2, .06, 'grey'); [(A.push(T(q*.96, 19.2, -1.2) @ RY(q*pi/2)), louvre(A, 1.0, .8, 5), A.pop()) for q in (1, -1)]
        # its jib: two plated arms out to the knuckle, one from there, tied back to the post's head
        for q in (-.42, .42): A.beam((q, 17.7, .7), (q*.85, 21.9, 8.0), .1, .42, 'grey'); A.beam((q*.85, 21.9, 7.9), (q*.6, 23.3, 14.6), .1, .36, 'grey'); [A.rod((q, 22.3, .2), (q*.85, 22.15, 8.0), .055, 6, 'grey')]
        for i in range(8): t = i/7; A.beam((-.42, lerp(17.7, 21.9, t), lerp(.7, 8.0, t)), (.42, lerp(17.7, 21.9, t), lerp(.7, 8.0, t)), .08, .1, 'grey'); A.rod((-.42*(1 if i % 2 else -1), lerp(17.7, 21.9, t), lerp(.7, 8, t)), (.42*(1 if i % 2 else -1), lerp(17.7, 21.9, min(1, t+1/7)), lerp(.7, 8.0, min(1, t+1/7))), .035, 5, 'grey')
        for i in range(6): t = i/5; A.beam((-.32, lerp(21.9, 23.3, t), lerp(8.0, 14.6, t)), (.32, lerp(21.9, 23.3, t), lerp(8.0, 14.6, t)), .07, .1, 'grey')
        for i in range(9): t = i/8; A.rod((-.4, lerp(22.3, 22.15, t), lerp(.2, 8, t)), (.4, lerp(22.3, 22.15, t), lerp(.2, 8, t)), .03, 5, 'grey')
        for zz, v, h in ((7.4, 21.6, 1.1), (14.4, 23.2, .8)): A.lathe([(.26, -.12), (.26, .12)], 0, v, zz, 'x', 18, 'dark'); A.rod((0, v-.2, zz), (0, v-h-.2, zz), .018, 4, 'rail'); A.box(.18, .32, .24, 0, v-h-.3, zz, .04, 'dark'); A.tube([(0, v-h-.42, zz), (0, v-h-.62, zz), (0, v-h-.7, zz+.1), (0, v-h-.6, zz+.2)], .04, 6, 'dark')
        A.pop()


# ---- abaft the break of her forecastle -----------------------------------------------------------------------------------------------------------------------------------------------------------
def after_well(out):
    A = P('After_Well'); out.append(A); q = [(1.65, -23.6), (1.65, -20.1)]; A.prism(M(q), 5.15, 9.9, 'grey', bottom=False); q2 = [(3.7, -20.2), (3.7, ZB+.1)]; A.prism(M(q2), 5.15, S1-.06, 'grey', bottom=False); deck_plate(A, M([(3.8, -20.3), (3.8, ZB)]), S1, .1); lines_on(A, [(3.75, -17.0), (3.75, -20.2), (-3.75, -20.2), (-3.75, -17.0)], S1, every=1.4); W = Wall(A, q2, 5.3, S1-.1); W.door(.5); W.fill(395, ('jbox', 'hose', 'pipes'), .3, .9); W.plates(1.2); W = Wall(A, q, 5.3, 9.8); W.door(.3); W.fill(396, ('jbox', 'hose', 'pipes3', 'duct'), .3, .9); W.ports(2.8, 1.6); W.plates(1.3)
    [A.lathe([(.2, 0), (.2, 1.6), (.3, 1.66), (.3, 1.95), (0, 2.05)], sg*x, 9.9, z, 'y', 16, 'grey') for sg in (1, -1) for x, z in ((.9, -21.0),)]
    c = [(1.05, -29.7), (1.05, -26.2)]; A.prism(M(c), 5.15, 7.6, 'grey', bottom=False); deck_plate(A, M([(1.15, -29.8), (1.15, -26.1)]), 7.66, .08); W = Wall(A, c, 5.3, 7.6); W.door(.3, h=1.45); W.fill(397, ('jbox', 'hose', 'stow'), .3); W.plates(1.2); A.box(1.9, 1.5, 1.1, 0, 8.4, -29.0, .06, 'grey')
    for sg in (1, -1):
        x, z, v = QUAD[1][:3]; quad_pit(A, sg*x, z, v, 2.35, (-pi/2+.3, D(48)), n=7, h=1.35); A.lathe([(1.15, 5.1-v), (1.15, -.7), (2.28, -.12)], sg*x, v, z, 'y', 36, 'grey'); [(A.push(T(sg*x, v-.1, z) @ RY(a)), web(A, [(1.15, -1.0), (1.15, 0), (2.3, 0), (2.3, -.1)], .05), A.pop()) for a in [2*pi*i/8 for i in range(8)]]
        pit(A, sg*9.1, 7.3, -20.1, sg*pi/2, 1.0, 1.05, 1.9); stair(A, (sg*4.6, 5.3, -20.0), (sg*4.6, S1, ZB-.3), .62)
        # her motor boats in their cradles
        x, z = 4.0, -27.2; chocks(A, sg*x, MD(x, z), z, 9.6, 2.6, 1.0, 0, .55); motor_boat(A, sg*x, MD(x, z)+.55, z, 0, 11.4, 2.7, 1.35)
        # the tall mushroom-headed ventilator
        x, z = 6.35, -31.8; A.lathe([(.62, 0), (.62, .15), (.5, .25), (.5, 5.2), (.62, 5.4), (1.0, 5.55), (1.0, 5.9), (.7, 6.2), (0, 6.3)], sg*x, MD(x, z), z, 'y', 26, 'grey')
        A.box(2.4, 2.6, 2.4, sg*8.4, MD(8.4, -33.2)+1.3, -33.4, .06, 'grey'); A.push(T(sg*8.4, 5.5, -32.2)); A.door(0, 0, 0, 'z+', .7, 1.6); A.pop(); A.box(2.5, .08, 2.5, sg*8.4, MD(8.4, -33.2)+2.62, -33.4, .02, 'grey'); [mushroom(A, sg*8.4, MD(8.4, -33.2)+2.64, -33.4, .4, .7)]
        # a pulling boat outboard, its tall curved davits
        x, z = 11.4, -40.4; chocks(A, sg*x, MD(x, z), z, 6.4, 1.9, .85, 0, .45); open_boat(A, sg*x, MD(x, z)+.45, z, 8.0, 2.0, .95, 0)
        for zz in (-36.0, -44.8): e = ME(zz); A.tube(bend([(sg*(e-.3), MD(e, zz)-.1, zz), (sg*(e-.3), 9.6, zz), (sg*(e+.5), 10.6, zz+.0), (sg*(e+1.6), 10.7, zz)], .7, 6), .12, 10, 'grey'); A.lathe([(.22, 0), (.22, .4), (.16, .5)], sg*(e-.3), MD(e, zz), zz, 'y', 14, 'grey'); A.rod((sg*(e+1.55), 10.6, zz), (sg*(e+1.55), 8.4, zz), .016, 4, 'rail'); A.box(.14, .24, .16, sg*(e+1.55), 8.3, zz, .03, 'dark')


# ---- her main tripod --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def mainmast(out):
    p = P('Main_Tripod'); out.append(p); at = tripod(p, ZA, 5.2, YT, ((4.3, S1, -17.6), (.75, YT, -22.9)), .46, .34, .38, 'z-'); p.lathe([(.05, 0), (.1, -.05), (.15, -.3), (.24, -.46), (.22, -.46)], 0, 13.6, ZA+.8, 'y', 16, 'brass'); p.tube([(0, 13.8, ZA+.4), (0, 13.8, ZA+.82)], .03, 5, 'grey')
    for v in (17.0, 21.6, 26.2): a = at(v); p.beam((a[0], v, a[2]), (-a[0], v, a[2]), .16, .2, 'grey'); [p.rod((q*a[0], v, a[2]), (0, v+2.6, ZA+.3), .08, 7, 'grey') for q in (1, -1)]
    # the lower platform: the after main battery's director at its end
    v = 19.6; a = at(v); o = [(1.0, -28.6), (1.7, -27.8), (1.9, -25.0), (a[0]+.7, a[2]-.8), (a[0]+.7, a[2]+.8), (.8, a[2]+.8)]; deck_plate(p, M(o), v, .1, 'dark'); lines_on(p, [(x*.97, z) for x, z in o]+[(-x*.97, z) for x, z in reversed(o)]+[(.97, -28.6)], v, every=1.3); [p.rod((0, 17.2, ZA-.3), (sg*1.2, v-.1, -28.0), .09, 8, 'grey') for sg in (1, -1)]; [p.beam((sg*1.1, v-.16, -28.3), (sg*1.6, v-.16, a[2]), .1, .18, 'grey') for sg in (1, -1)]; us.mk33(p, 0, v+1.0, -27.0, -1) if 0 else us.dir19(p, 0, v, -27.0)
    # the searching lamps' platform
    v = 23.7; a = at(v); o = [(1.4, -25.9), (3.1, -25.2), (3.1, -23.2), (2.3, -21.6), (3.2, -19.8), (3.2, -17.9), (2.4, -17.2)]; deck_plate(p, M(o), v, .1, 'dark'); lines_on(p, [(x*.97, z) for x, z in o]+[(-x*.97, z) for x, z in reversed(o)]+[(1.36, -25.9)], v, every=1.2)
    for sg in (1, -1):
        LAMPS.append((sg*2.15, v+.02, -18.5, sg)); LAMPS.append((sg*2.05, v+.02, -24.4, sg)); [p.rod((sg*b[0], b[1], b[2]), (sg*2.4, v-.1, -18.0), .07, 7, 'grey') for b in (at(21.4),)]; p.rod((sg*.3, 21.8, ZA), (sg*2.4, v-.1, -25.0), .07, 7, 'grey'); p.beam((sg*2.0, v-.16, -25.4), (sg*2.0, v-.16, -17.4), .1, .18, 'grey')
        [p.beam((sg*x0, v-1.2, z0), (sg*x1, v-.1, z1), .05, .05, 'grey') for x0, z0, x1, z1 in ((1.6, -18.2, 1.6, -18.2), (2.6, -18.2, 2.6, -18.2), (1.6, -19.4, 1.6, -19.4), (2.6, -19.4, 2.6, -19.4))]; p.tube([(sg*x, v-1.2, z) for x, z in ((1.6, -18.2), (2.6, -18.2), (2.6, -19.4), (1.6, -19.4))], .035, 5, 'grey', closed=True)
    yard(p, 27.4, ZA-.5, 5.6)
    t = P('Main_Top'); out.append(t); y = control_top(t, -23.7, YT); zc = -22.4; t.lathe([(1.5, 0), (1.7, .4), (2.9, 1.95-0.0), (3.1, 39.3-y)], 0, y, zc, 'y', 24, 'grey') if 0 else t.lathe([(1.35, 0), (1.35, 1.9), (2.9, 39.28-y)], 0, y, zc, 'y', 12, 'grey')
    o = [(3.05*math.sin(a), zc+3.05*math.cos(a)) for a in [2*pi*(i+.5)/12 for i in range(12)]]; deck_plate(t, o, 39.4, .12); screen(t, o, 39.28, 40.6, every=1.0, closed=True); [oerlikon_seat(t, x, 39.4, z) for x, z in [(0, MID[0][1]), (0, MID[1][1]), (OE[2][0], OE[2][1]), (-OE[2][0], OE[2][1])]]; [(t.push(T(0, 39.28, zc) @ RY(a)), web(t, [(1.36, -1.6), (1.36, 0), (3.0, 0), (3.0, -.12)], .05), t.pop()) for a in [2*pi*i/12 for i in range(12)]]; t.rungs(1.0, y+.2, 40.6, zc-1.42 if 0 else zc-3.1, 'z-', .4, .34, .1) if 0 else None
    pole(t, (0, y-.4, -26.1), (0, 47.4, -26.1), table([(35, .15), (47.4, .06)])); t.beam((0, y+.1, -26.1), (0, y+.1, -25.2), .26, .2, 'grey'); t.rungs(0, y+.4, 46.8, -26.24, 'z-', .36, .34, .1); yard_on(t, 43.6, -26.24, 2.4, .05, (.4, .7))


# ---- her quarterdeck ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); SH.barbette(F, TT[2][0], TT[2][1], 4.65, 4.8); SH.barbette(F, TT[3][0], TT[3][1], 4.65, 4.8); z = TT[2][0]; skirted(F, z, 4.66, 7.1, (stow, hoserack, spares_, pipes)); [F.tube([(4.67*math.sin(a), v, z+4.67*math.cos(a)) for a in [2*pi*i/60 for i in range(60)]], .035, 5, 'grey', closed=True) for v in (6.2, 8.2, 9.7)]
    for sg in (1, -1):
        with F.at(T(0, 0, z) @ RY(sg*2.2) @ T(0, 8.4, 5.0)): [F.lathe([(.0, -.7), (.34, -.62), (.4, -.4), (.4, .4), (.34, .62), (0, .7)], q*.85, 0, 0, 'x', 16, 'grey') for q in (-1, 1)]
        F.push(T(0, 0, z) @ RY(sg*1.7)); F.rungs(0, 5.6, 10.0, 4.66, 'z+', .42, .33, .12); F.pop(); F.push(T(sg*6.3, MD(6.3, -38.2), -38.4)); wire_reel(F, 0, 0, 0); F.pop()
        F.box(1.5, .9, .8, sg*6.6, MD(6.6, -36.6)+.7, -36.4, .06, 'grey'); F.lathe([(.4, -.5), (.4, .5)], sg*6.6, MD(6.6, -36)+.9, -35.6, 'x', 18, 'grey')
    SH.put(F, vents=((9.0, -46.6, .5, 1.2), (6.6, -45.4, .42, 1.05), (8.4, -56.8, .55, 1.25), (6.4, -61.4, .5, 1.15), (4.2, -65.4 if 0 else -64.0, .42, 1.0), (2.6, -84.8, .4, 1.0)), hatches=((9.2, -50.2, 1.1, 1.5), (5.4, -58.6, 1.1, 1.5), (7.6, -65.4 if 0 else -64.6, 1.0, 1.4)), mid=((-60.6, 1.2, 1.7), (-63.4, 1.1, 1.5), (-84.0, .9, 1.2)), hoses=((9.8, -43.8 if 0 else -48.0), (8.6, -60.4)), reels=((9.6, -53.4), (6.0, -65.0)), geese=((7.4, -47.6), (7.4, -58.8)), rafts=((9.2, -55.6 if 0 else -56.0, .05, 2),) if 0 else ((3.0, -58.0, 0, 2),), lockers=((7.4, -52.8, 1.5), (5.6, -62.8, 1.4)))
    SH.rails(F, (-20.4, -88.4)); SH.gear(F, (-27.6, -47.4, -60.4, -78.0, -87.0), (-30.0, -56.0, -68.6, -83.4), nets=(-65.8, -50.4)); SH.staffs(F, None, -90.4, hs=6.6); o = [(ME(z)-.12, z) for z in (-88.4, -89.6, -90.6, -91.3)]; lines_on(F, o+[(-x, z) for x, z in o[::-1]], lambda x, z: MD(x, z)-.01, every=1.6)
    v = MD(0, -75.0); F.lathe([(2.0, -.1), (2.0, .14), (1.8, .22), (0, .22)], 0, v, -75.0, 'y', 44, 'grey'); F.bolts(30, 1.9, 0, v+.14, -75.0, r=.03); us.stern_crane(F, 0, MD(0, -87.4)+.02, -87.4, 0.0, 9.0, 8.0)


def rigging(out):
    w = P('Rigging'); out.append(w)
    for q in (-1, 1):
        a, b = (q*4.2, 40.6, 11.1), (q*5.0, 27.4, -24.5); wire(w, egg(w, a, b, 2), egg(w, b, a, 2), .6, .012, 10, sec=4)
        wire(w, (q*.2, 35.6, 16.0), (q*.4, 8.2, 87.2), 2.4, .013, 16); wire(w, (q*.2, 35.8, -25.6), (q*.12, 14.0, -87.2), .6, .013, 14)
        for t in (.45, .7, .95): wire(w, (q*.8, YT+.32, 5.6+5*t), (q*(3.2+1.6*t), P2+1.1, 11.0+3*t), 0, .009)
