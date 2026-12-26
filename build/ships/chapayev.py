"""Steel Currents: Naval Battles. The light cruiser Chapayev as she was commissioned in 1950: twelve
152 mm in four triples, eight 100 mm in four stabilised twins on a gallery deck stood on pillars abaft
her break, fourteen 37 mm twins, a round tower with her main director on its head, two hooded
funnels and a tripod mainmast between them that works her boats' long boom.

What stands where along her and how high was read by eye off a small published side view of her of
1950; how it looks off two photographs of her sisters, the Zheleznyakov from her bow and the
Komsomolets alongside, and the Navy's photographs of the class that followed. What none of them
shows is the game's. Metres: x to port, z ahead of her middle, y over her waterline. Her
searchlights are the game's own (shared/lampSeats.js)."""
from soviet import *
import soviet as sv
import roma as ro, doria as do
from kriegsmarine import smooth, cowl, cable_drum, seabee, cradle, lamp_, windscreen, voicepipes, stand_box, wall_gear, tower_gear, plated
from usn_cruiser import pole, yard_on
from hullform import FT
from chapayev_lines import L, STATIONS, STERN, F0, T0
from parts import bilge_keel, rudder
import random, types
from marine import windows
from decks import *

P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)
K_ = Deck(L, None); ME = K_.ME; ZB = L.zb
fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT; FC = L.upper_y; FM = L.main_y
def U(x, z): return L.deck(x, z)
def Q(x, z): return L.deck(x, z, True)
bind = lambda f: types.FunctionType(f.__code__, globals(), f.__name__, f.__defaults__)
scuttle, strake, one_anchor, solid, round_, sight, storey = map(bind, (ro.scuttle, ro.strake, ro.one_anchor, ro.solid, ro.round_, ro.sight, do.storey))
G = 6.95                                                                              # her gallery deck, on its pillars
F1, F2 = 9.4, 12.2                                                                    # the roofs of the two storeys under her bridge
WB, DR, SK, HT, HD_ = 13.9, 17.5, 19.1, 23.0, 23.7                                      # her bridge's floor, its drum's roof, the neck over it, the top drum's roof, her director's foot
A1, A2 = 9.6, 11.95                                                                   # aft: the roofs of her after house's two storeys
TZ = 37.6                                                                             # the middle of her tower
TT = [(61.8, 7.45), (48.9, 10.1), (-48.8, 9.75), (-60.9, 5.05)]; BR = 3.08
S100 = [(6.35, -9.2, .15), (6.35, -24.4, 2.9)]
A37 = [(7.55, None, 33.6, 1.2), (7.6, None, 28.9, 1.35), (7.65, None, 24.2, 1.57), (7.65, None, 19.5, 1.7), (2.75, A1, -39.6, 2.5), (4.35, A1, -36.1, 1.9), (3.1, None, -77.4, 2.8)]
FZ, AZ = 23.2, -17.4; MZ = -11.4                                                       # her funnels, her mainmast
KINDS = sv.KINDS
SEATS = [('t152s', f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (z, v) in enumerate(TT)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(S100): SEATS.append(('s100s', f'Hundred_{s}{i+1}', sg*x, G+.34, z, sg*a))
    for i, (x, v, z, a) in enumerate(A37): SEATS.append(('aa37v', f'Twin37_{s}{i+1}', sg*x, (U(x, z) if v is None else v)+.03, z, sg*a))
SHEET = {'main': ['t152s'], 'sec': ['s100s'], 'aa': [
    ('aa37v', '37 mm/67 V-11 twin', 37, .4, 3500, 'aa2', (-.17, 1.48), ['Her fourteen 37 mm V-11 twins: four a side along the edge of her forecastle abreast her tower,', 'two a side on her after house, and a pair right aft.'])]}
FIT = dict(seed=68, dense=1.3, bridges=('Bridge', 'Tower', 'After_House'))
VIEWS = {'port': ((272, 16, 0), (0, 11, 0), 43), 'top': ((0, 284, 0), (0, 0, .01), 42), 'bow': ((-68, 28, 162), (0, 8, 30), 32), 'quarter': ((74, 34, -168), (0, 6, -32), 32), 'bridge': ((-27, 21, 62), (0, 14, 34), 38), 'bridgeaft': ((27, 28, 2), (0, 15, 26), 44), 'tower': ((-16, 27, 58), (0, 20, 37), 38), 'ahead': ((0, 17, 92), (0, 15, 36), 28),
         'waist': ((38, 24, -30), (2, 9, -8), 44), 'funnel': ((25, 25, 38), (0, 14, 18), 42), 'after': ((-28, 22, -58), (0, 10, -32), 42), 'mast': ((24, 26, 6), (0, 14, -12), 44), 'fcsl': ((22, 18, 106), (0, 6, 74), 42), 'stern': ((-26, 12, -126), (0, 3, -88), 40), 'under': ((-34, -14, -122), (0, -4, -78), 34), 'side': ((36, 17, 40), (6, 9, 22), 46), 'guns': ((21, 18, 84), (0, 9, 56), 36), 'aft': ((19, 15, -78), (0, 7, -52), 42)}
LAMPS = [('sl_eu75', sg*2.95, 15.45, FZ-.4, sg) for sg in (1, -1)]+[('sl_eu120', sg*3.55, 14.65, AZ-.6, sg) for sg in (1, -1)]


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=32); H.crease = 40; out.append(H); dk(top, lambda z: 'deck' if z > 72 else 'wood', 14); dk(low, lambda z: 'wood' if z > -88 else 'deck')
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t152s': 28, 's100s': 36})


def louvre(A, s, x, y, z, w, h=1.0, n=7):
    A.push(T(s*x, y, z) @ RY(s*pi/2)); A.box(w, h, .1, 0, 0, .02, .03, 'grey'); [A.cube(w-.18, .04, .06, 0, -h*.4+h*.8/(n-1)*k, .09, 'dark') for k in range(n)]; A.pop()


# ---- under water --------------------------------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K_.screws(K, [q(3.6, -58.0, -4.8, 4.1, -83.0, -4.35, ((-81.4, 1.2, 4.6), (-70.0, 2.4, 4.0)), 7.0)])
    rudder(K, [(-6.65, -86.9), (-4.6, -86.4), (-3.2, -86.3), (-1.2, -86.4)], [(-6.65, -93.2), (-3.6, -94.0), (-.8, -94.1)], .72); K.lathe([(.46, -2.6), (.46, -.7)], 0, 0, -88.8, 'y', 20, 'hull')
    bilge_keel(K, L, -32, 28, y=lambda z: -5.25+.5*((z+2)/30)**2, d=.8)


# ---- on her side ----------------------------------------------------------------------------------------------------------------------------------
def on_side(out):
    F = P('Hull_Fittings'); out.append(F); sh = FC; lo = FM; F.tube([(0, h, z+.02) for h, z in [(v-T0, F0-L.stem(v/FT)) for v in (1.2, 2.4, 4.0, 5.6, 7.2, 9.0, 11, 12.8, 14.1)]], .08, 8, 'hull'); bt = 2.4; b0, b1 = -52, 56
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.014), sh(z)+.016, z) for z in [lerp(ZB, 98.9, i/100) for i in range(101)]], .055, 6, 'grey'); F.tube([(sg*(L.half(z, lo(z))+.012), lo(z)+.016, z) for z in [lerp(ZB, -96.6, i/90) for i in range(91)]], .055, 6, 'grey')
        strake(F, sg, ZB+.1, 98.0, lambda z: sh(z)-.34, .032, 90); strake(F, sg, -95, 95, lambda z: lo(z)-.02 if z > ZB else lo(z)-.36, .026, 110); strake(F, sg, b0, b1, bt, .046, 80); strake(F, sg, b0, b1, .3, .034, 80)
        for e in (b0, b1): F.tube([(sg*L.half(e, v), v, e) for v in [lerp(.1, bt, i/6) for i in range(7)]], .04, 6, 'grey')
        for i in range(52):
            z = -94+3.7*i
            if z > 92: break
            for a, b in (((sh(z)-.34, lo(z)+.04),) if z > ZB+.5 else ())+((lo(z)-.08 if z > ZB else lo(z)-.36, bt if b0 < z < b1 else .2),): z_ = z+(1.85 if b < 3 else 0); F.tube([(sg*(L.half(z_, v)+.004), v, z_) for v in [lerp(a, b, k/4) for k in range(5)]], .016, 5, 'grey') if a > b+.3 else None
        for z in (80, 60, 40, 18, -6, -28, -50, -70, -88):                                                                                     # rungs up her side
            v = .8; h1 = (sh(z) if z > ZB else lo(z))-.3
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.19), (sg*(x+.11), v, z-.19), (sg*(x+.11), v, z+.19), (sg*(x-.02), v, z+.19)], .015, 4, 'rail'); v += .36
        # her scuttles: a long row under each deck, a third low down forward
        for z in (90.2, 88, 84.6, 81, 78.6, 75, 72.4, 70, 66, 63.6, 60, 57.4, 55, 52, 50, 47.6, 45, 43, 40.4, 38.6, 36, 33, 31, 28.8, 26, 24, 21.4, 18): scuttle(F, sg, z, sh(z)-1.05, .15)
        for z in (86, 82.6, 79, 74, 71, 66.4, 62, 58.6, 54, 51, 48.4, 44, 41, 37.4, 34, 31.6, 27, 24.6, 20, 16.4, 12, 9.6): scuttle(F, sg, z, lo(z)-.85, .15)
        for z in (-3, -7.4, -10, -14, -16.8, -21, -24, -28.6, -31, -35, -38.4, -42, -45, -50, -53, -56.4, -59, -61.6, -64, -66.8, -70, -72.4, -75, -78, -80.6, -84, -87, -90): scuttle(F, sg, z, lo(z)-.95, .15)
        for z in (77, 73.4, 69, 65, 61.6): scuttle(F, sg, z, 1.35, .14)
        for z in (70, 53, 36, 20, 4, -12, -30, -46, -58, -74): t = sh(z) if z > ZB else lo(z); b_ = bt+.12 if b0 < z < b1 else 1.0; F.tube([(sg*(L.half(z, t-.5)-.05), t-.5, z)]+[(sg*(L.half(z, v)+.06), v, z) for v in [lerp(t-.6, b_, k/6) for k in range(7)]], .046, 6, 'grey')
        one_anchor(F, sg, 90.0, sh(90)-1.75, 1.0)
        q = [(sg*(L.half(z, 4.75)+.2), 4.75, z) for z in [lerp(33, 21, i/6) for i in range(7)]]; F.tube(q, .11, 10, 'wood'); [F.cube(.34, .1, .14, a-sg*.1, b-.15, c, 'grey') for a, b, c in q[::3]]                                                        # her boat boom
        z0, z1 = -47.4, -41.6; x, v = sg*(ME(-44.5)+.48), lo(-44.5)-.55; F.stairs((x, v-.05, z0), (x, v+.02, z1), .8); [F.beam((sg*(ME(e)-.25), v-.16, e), (x+sg*.42, v-.13, e), .08, .1, 'grey') for e in (z0+.4, (z0+z1)/2, z1-.4)]
        zg, v = -83.6, .7; R = 2.7; o = lambda a: (sg*(L.half(zg+R*math.cos(a), v)+1.35*max(0, math.sin(a))**.8), v, zg+R*math.cos(a)); A_ = [lerp(.02, pi-.02, i/18) for i in range(19)]; F.tube([o(a) for a in A_], .08, 8, 'grey')                                # the guards over her screws
        for a in (.42, .86, 1.32, 1.82, 2.28, 2.72): x, _, z = o(a); F.rod((x, v, z), (sg*(L.half(z, v)-.04), v, lerp(z, zg, .2)), .046, 6, 'grey'); F.rod((x, v, z), (sg*(L.half(z, v+1.1)-.04), v+1.1, lerp(z, zg, .2)), .04, 6, 'grey')
        # her side comes down from her forecastle to her main deck in one long slope abaft the break
        n = 10; V = []
        for i in range(n+1): t = i/n; z = lerp(ZB, ZB-4.6, t); h = lerp(sh(ZB), lo(z)+.02, (t*t*(3-2*t))**.8); x = L.half(z, lo(z)); V += [(sg*(x+.004), lo(z)-.02, z), (sg*(lerp(L.half(ZB, sh(ZB)), x, t)+.004), h, z)]
        W = [(x-sg*.05, y, z) for x, y, z in V]; f = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n)]; F.add(V, f if sg < 0 else [q[::-1] for q in f], 'grey'); F.add(W, [q[::-1] for q in f] if sg < 0 else f, 'grey'); F.tube([((a[0]+b[0])/2, a[1], a[2]) for a, b in zip(V[1::2], W[1::2])], .045, 6, 'grey')
        # and a bulwark stands along her forecastle's edge abreast her light guns
        q = [(ME(z)-.05, z) for z in [lerp(ZB+.1, 38.4, i/16) for i in range(17)]]; q = side(q, sg); F.wall(q, lambda a, b: U(a, b)-.03, lambda a, b: U(a, b)+.92, .04); F.tube([(a, U(a, b)+.92, b) for a, b in q], .04, 6, 'grey')
        for a, b in q[1::2]: F.beam((a-sg*.45, U(a, b), b), (a-sg*.06, U(a, b)+.8, b), .05, .06, 'grey')


# ---- her forecastle ----------------------------------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); zc, zh = 78.4, 89.4; dk = 0
    for sg in (1, -1):
        xc, xh = sg*1.6, sg*2.3; n = 24; f = lambda t: (lerp(xh, xc, t), lerp(zh, zc+1.0, t)); F.cable([(f(i/n)[0], U(*f(i/n))+.13, f(i/n)[1]) for i in range(n+1)]+[(xc, U(xc, zc)+.48, zc+.62)], .08); F.cable([(xc-sg*.66, U(xc, zc)+.42, zc+.1), (xc-sg*.76, U(xc, zc)+.18, zc-.85), (xc-sg*.38, U(xc, zc)+.14, zc-1.6)], .08)
        F.lathe([(.6, 0), (.6, .16), (.46, .3), (.34, .3), (.32, .02), (0, .02)], xh, U(xh, zh), zh+.12, 'y', 24, 'grey')
        for t in (.3, .62): x, z = f(t); F.box(.48, .28, .95, x, U(x, z)+.16, z, .04, 'grey'); F.beam((x, U(x, z)+.28, z), (x, U(x, z)+.62, z-.4), .08, .08, 'dark')
        for x, z, k in ((xc, zc, .82), (sg*2.6, 73.6, .56)):
            v = U(x, z); F.lathe([(a*k, b*k) for a, b in ((1.3, -.05), (1.3, .08), (1.1, .14), (.92, .3), (.68, .5), (.62, .95), (.74, 1.3), (.94, 1.42), (.96, 1.5), (.96, 1.82), (.86, 1.9), (0, 1.94))], x, v, z, 'y', 34, 'grey'); [F.box(.2*k, .16*k, .05, x+.96*k*math.sin(a), v+1.66*k, z+.96*k*math.cos(a), .01, 'black', RY(a)) for a in [2*pi*i/12 for i in range(12)]]
            for i in range(8): a = 2*pi*i/8; F.tube([(x+r_*k*math.sin(a), v+h_*k, z+r_*k*math.cos(a)) for r_, h_ in ((1.06, .2), (.8, .44), (.68, .8), (.74, 1.12), (.91, 1.38))], .055*k, 5, 'dark')
            F.bolts(14, 1.18*k, x, v+.08*k, z, r=.024)
        F.lathe([(.12, 0), (.1, .8), (0, .82)], sg*3.4, U(3.4, 76.6), 76.6, 'y', 12, 'grey'); F.handwheel(.28, sg*3.4, U(3.4, 76.6)+.9, 76.6, ax='y', mat='dark', knob=False)
        for x, z, r, h, w in ((.9, 95.0, .26, .66, 0), (2.4, 86.0, .32, .75, 1), (3.5, 82.0, .3, .7, 0), (4.4, 77.4, .32, .75, 0), (4.8, 71.0, .34, .8, 1), (3.0, 69.6, .3, .7, 0), (6.4, 63.6, .34, .8, 0), (6.9, 58.0, .32, .75, 1), (5.0, 55.4, .32, .75, 0), (7.4, 51.4, .34, .8, 0), (6.2, 44.2, .34, .8, 0), (7.9, 41.6, .32, .75, 0)): fungo(F, sg*x, U(x, z), z, r, h, bool(w))
        for x, z, w, l in ((4.0, 74.8, .85, 1.2), (5.6, 60.6, .9, 1.3), (6.8, 48.6, .9, 1.3), (7.4, 39.8, .85, 1.2)): hatch(F, sg*x, U(x, z), z, w, l)
        for x, z, a in ((4.7, 80.2, .3), (6.4, 66.6, .25), (8.0, 46.0, pi/2)): hosereel(F, sg*x, U(x, z), z, sg*a, .4, .62)
        cable_drum(F, sg*5.6, U(5.6, 57.6), 57.4, 0, .58, .9); us.paravane(F, sg*7.0, U(7.0, 54)+.45, 54.6, pi); raft_flat(F, sg*8.0, U(8, 44)+.2, 43.6, 1.4, 2.4, .15)
        q = side([(6.6, 68.4), (4.4, 70.0), (2.0, 71.3), (.02, 71.8)], sg); hh = .62; F.wall(q, lambda a, b: U(a, b)-.05, lambda a, b: U(a, b)+hh, .05); F.tube([(a, U(a, b)+hh, b) for a, b in q], .042, 6, 'grey')                               # her breakwater, its knees behind
        for (a, b), (c, d) in zip(q, q[1:]):
            for t in (.18, .5, .82): x, z = lerp(a, c, t), lerp(b, d, t); F.push(T(x, U(x, z), z-.03)); F.side([(0, 0), (0, hh-.05), (-.08, hh-.05), (-.56, .05), (-.56, 0)], .035, 0, mat='grey'); F.pop()
        lk = F.locker; lk(sg*3.3, U(3.3, 84), 84.0, 1.2, .8, .55, .3*sg, 'grey')
    for z, w, l in ((92.4, .7, .9), (83.6, .8, 1.1), (75.2, .9, 1.2), (69.4, 1.0, 1.2), (55.2, 1.1, 1.3)): hatch(F, 0, U(0, z), z, w, l)
    v = U(0, 87.4); F.lathe([(.66, 0), (.66, .1), (.45, .17), (.42, .42), (0, .42)], 0, v, 87.4, 'y', 24, 'grey'); F.box(.82, .6, .66, 0, v+.7, 87.4, .04, 'grey'); [F.cyl(.16, .14, q*.48, v+.72, 87.4, 'x', 16, .02, 'dark') for q in (-1, 1)]
    K_.lines(F, fr(97.6), fr(91.6), 1.4); K_.lines(F, fr(88.4), fr(38.9), 1.7); K_.gear(F, tuple(fr(z) for z in (94.6, 82.4, 68.0, 54.0, 42.0)), tuple(fr(z) for z in (79.6, 62.0, 46.8)), (), nets=(), rafts=())
    b = U(0, 97.6); F.tube([(.22, b, 97.6), (.22, b+5.6, 97.8)], .045, 8, 'grey'); F.lathe([(.07, 0), (.07, .08), (0, .12)], .22, b+5.6, 97.8, 'y', 10, 'grey'); [F.rod((.22+q*.5, b, 96.7), (.22, b+2.4, 97.7), .025, 5, 'grey') for q in (-1, 1)]


# ---- the rings under her turrets, what her other guns stand on ------------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A); r = BR
    for i, (z, y1) in enumerate(TT):
        y0 = (FC if i < 2 else FM)(z); v1 = y1-.16; A.lathe([(r, y0-.4), (r, v1-.1), (r+.06, v1-.07), (r+.06, v1-.01), (r-.1, v1), (0, v1)], 0, 0, z, 'y', 68, 'grey'); A.ring(r+.02, .04, 0, U(0, z)+.02, z, 'y', 68, 5, 'grey')
        [A.beam(((r+.004)*math.sin(a), y0+.03, z+(r+.004)*math.cos(a)), ((r+.004)*math.sin(a), v1-.12, z+(r+.004)*math.cos(a)), .16, .018, 'grey') for a in [2*pi*(k+.5)/12 for k in range(12)]]
        if i in (0, 3): continue
        m = lerp(y0, v1, .52); A.ring(r+.01, .028, 0, m, z, 'y', 68, 5, 'grey')
        with A.at(T(0, 0, z) @ RY(0 if i == 1 else pi)):
            for s in (1, -1):
                for a in (.3, 1.0, 1.62): A.push(RY(s*a)); A.port(0, v1-.6, r, 'z+', .15); A.pop()
                A.push(RY(s*.66)); A.door(0, y0+.14, r, 'z+', .66, 1.55); A.pop(); A.push(RY(s*1.32)); A.rungs(0, y0+.4, v1-.1, r, 'z+', .36, .33, .11); A.pop(); A.push(RY(s*.14)); A.box(.62, .85, .2, .3, y0+1.0, r+.06, .03, 'grey'); A.pop()
                A.push(RY(s*1.0)); A.tube([(-.75, m+.4, r+.03), (0, m+.38, r+.2), (.75, m+.4, r+.03)], .13, 9, 'canvas'); A.pop()


def gun_seats(out):
    A = P('Gun_Seats'); out.append(A)
    for s in (1, -1):
        for x, z, _ in S100: A.lathe([(2.36, G-.02), (2.36, G+.06), (2.24, G+.1), (2.24, G+.16), (2.3, G+.18), (2.3, G+.22), (0, G+.22)], s*x, 0, z, 'y', 52, 'grey'); [ready_box(A, s*x+2.62*math.sin(a), G, z+2.62*math.cos(a), .95, .8, .46, a) for a in ((s*-1.1, s*-1.9))]
        for x, v, z, _ in A37:
            b = U(x, z) if v is None else v
            A.lathe([(1.12, b-.03), (1.12, b+.02), (0, b+.02)], s*x, 0, z, 'y', 34, 'grey')
        for z in (31.2, 26.5, 21.8, 17.1): ready_box(A, s*8.55, U(8.5, z), z, 1.0, .8, .46, -s*pi/2); A.locker(s*5.9, U(5.9, z), z, .9, .7, .45, s*pi/2, 'grey')
        x, _, z, _a = A37[6]; b = U(x, z); shield(A, ring_of(s*x, z, 1.75, 0, 2*pi, 30)[:30], b-.05, b+.9, closed=True, every=1.05); ready_box(A, s*(x-.1), b, z+2.2, .95, .8, .46, 0)


# ---- the houses under her bridge -----------------------------------------------------------------------------------------------------------------------
H1 = [(3.4, 11.4), (5.0, 11.4), (5.2, 13.49), (5.2, 13.53), (5.2, 20.0), (5.2, 28.0), (5.2, 36.0), (5.0, 39.0), (4.3, 42.0), (3.0, 44.4), (1.2, 45.3)]
H2 = [(4.4, 12.3), (4.5, 14.0), (4.5, 22.0), (4.5, 30.0), (4.5, 36.4), (4.2, 38.8), (3.2, 40.9), (1.7, 42.0), (.6, 42.3)]
def house_(out):
    A = P('Deckhouse'); out.append(A); rng = random.Random(50)
    ys = [lerp(L.main_y(ZB)-.3, L.upper_y(ZB), i/6) for i in range(7)]; V = [(L.half(ZB, y)*u*.999, y if j < 6 else U(L.half(ZB, y)*u, ZB+.01), ZB) for j, y in enumerate(ys) for u in [lerp(-1, 1, i/16) for i in range(17)]]; A.add(V, [(j*17+i, (j+1)*17+i, (j+1)*17+i+1, j*17+i+1) for j in range(6) for i in range(16)], 'grey')                        # the wall her deck is cut down at
    A.tube([(x, U(x, ZB+.01)+.01, ZB-.01) for x in [lerp(-1, 1, i/20)*L.half(ZB, L.upper_y(ZB)) for i in range(21)]], .05, 6, 'grey')
    storey(A, H1, 5.0, F1, {0: (.5,), 3: (.5,), 4: (.2, .75), 5: (.4, .85), 6: (.5,), 8: (.5,)}, 8.3, rng, 1.6, .1, foot=lambda x, z: U(x, z)); storey(A, H2, F1, F2, {1: (.2, .7), 2: (.35, .8), 3: (.25, .7), 5: (.5,)}, 11.15, rng, 1.5, .1)
    for s in (1, -1):
        A.stairs((s*7.3, Q(7.3, 10.0), 10.4), (s*7.3, U(7.3, ZB+.2), ZB+.1), .85); [A.port(s*x, Q(x, 12)+1.45, ZB-.01, 'z-', .15) for x in (5.9, 8.5)]
        for z, w in ((17.4, 1.5), (24.4, 1.6), (32.4, 1.5)): louvre(A, s, 5.22, U(5.2, z)+1.35, z, w)
        for z, w in ((15.4, 1.3), (20.6, 1.4), (27.0, 1.3)): louvre(A, s, 4.52, F1+1.2, z, w, .9)
        lines_on(A, side([(3.5, 11.5), (4.95, 11.5), (5.1, 13.6), (5.1, 36.0), (4.9, 39.0), (4.2, 41.9), (2.9, 44.3), (1.2, 45.2)], s), F1, every=1.6); lines_on(A, side([(4.3, 12.4), (4.4, 14.0), (4.4, 32.4)], s), F2, every=1.6)
        for z in (15.0, 34.6): A.rungs(s*5.22, U(5.2, z)+.2, F1-.1, z, 'x+' if s > 0 else 'x-', .42, .33, .11)
        for z in (18.0, 33.4): A.rungs(s*4.52, F1+.2, F2-.1, z, 'x+' if s > 0 else 'x-', .4, .33, .11)
        for x, z, r, h in ((3.4, 13.4, .34, .8), (3.5, 30.6, .34, .8), (3.3, 28.6, .32, .75)): fungo(A, s*x, F2, z, r, h)
        cowl(A, s*3.4, F2, 17.6, 0, .3, 1.7); hosereel(A, s*3.9, F2, 15.6, s*pi/2, .38, .56)
        # the ball director on its column at the corner of her break
        x, z = 6.7, 14.9; b = U(x, z)-.1; round_(A, s*x, z, [(1.15, b), (1.15, b+.2), (.92, b+.35), (.88, 10.2), (1.2, 10.75), (1.25, 10.85), (1.25, 10.95), (0, 10.95)], 40, beads=((.9, 8.4), (1.25, 10.86))); director_ball(A, s*x, 10.95, z, s*1.2); A.push(T(s*x, 0, z) @ RY(s*.7)); A.door(0, b+.3, .92, 'z+', .56, 1.45); A.pop(); A.push(T(s*x, 0, z) @ RY(s*2.0)); A.rungs(0, b+.4, 10.9, .92, 'z+', .34, .33, .12); A.pop(); A.beam((s*4.5, 10.8, z), (s*(x-1.0), 10.8, z), .7, .08, 'grey')
    lines_on(A, [(-3.4, 11.5), (3.4, 11.5)], F1, every=1.5); lines_on(A, [(-4.3, 12.4), (4.3, 12.4)], F2, every=1.5)


# ---- her bridge: a round-fronted block, its wings, the drum over it with two rows of windows ------------------------------------------------------------------------------------------
B0 = [(3.4, 30.6), (4.1, 31.4), (4.1, 37.0), (3.9, 38.9), (3.0, 40.7), (1.6, 41.8), (.5, 42.1)]
PO = smooth([(2.6, 29.6), (4.6, 30.0), (6.9, 32.0), (7.1, 34.6), (6.0, 37.2), (4.9, 39.4), (3.5, 41.2), (1.9, 42.3), (.6, 42.6)], 2)
RD = 3.05
def bridge(out):
    B = P('Bridge'); out.append(B); B.crease = 32; rng = random.Random(8); storey(B, B0, F2, WB-.13, {1: (.35,), 2: (.6,)}, F2+1.05, rng, 1.35, .02); f = whole(PO); deck_plate(B, mirror(PO), WB, .12)
    shield(B, f, WB-.12, WB+1.15, every=1.05); plated(B, f, WB-.08, WB+1.1, 1.35); g_ = [q for q in f if q[1] > 33]; windscreen(B, g_, WB+1.15); lines_on(B, [(-2.5, 29.65), (2.5, 29.65)], WB, every=1.2)
    for s in (1, -1):
        for z in (31.4, 33.2, 35.0): bracket(B, (s*4.08, z), (s*6.7, z), WB-.12, 1.15, .055)
        for x, z, a, b in ((5.6, 37.8, 3.9, 37.2), (4.5, 39.8, 3.5, 39.4), (2.6, 41.8, 2.2, 41.1)): bracket(B, (s*a, b), (s*x, z), WB-.12, .7, .05)
        pelorus(B, s*6.2, WB, 34.6); signal12(B, s*6.4, WB, 32.6, s*pi/2); glasses(B, s*5.4, WB, 37.4, s*1.0); glasses(B, s*3.7, WB, 40.6, s*.5); sight(B, s*5.0, WB, 31.2, s*2.0); voicepipes(B, s*4.6, WB, 36.0, s*pi/2, 3); stand_box(B, s*4.4, WB, 38.6, s*.8, 0); stand_box(B, s*2.6, WB, 41.4, s*.4, 1)
        x = s*7.18; B.box(.2, .32, .56, x, WB+.7, 33.6, .02, 'dark'); B.lathe([(.08, 0), (.08, .16), (0, .2)], x+s*.03, WB+.62, 33.8, 'y', 12, 'glass'); B.locker(s*3.6, WB, 30.4, 1.1, .8, .45, 0, 'grey')
        B.rungs(s*3.0, F2+.2, WB+1.0, 30.55, 'z-', .38, .33, .14)
    # the drum
    c = TZ; n = 64; r = RD; B.lathe([(r+.05, WB-.02), (r+.05, WB+.1), (r, WB+.14), (r, DR-.32), (r+.22, DR-.2), (r+.26, DR-.1), (r+.26, DR), (0, DR)], 0, 0, c, 'y', n, 'grey'); [B.ring(r+.012, .026, 0, y, c, 'y', n, 5, 'grey') for y in (WB+.55, WB+1.75, WB+2.2)]
    arc = lambda R, a, b, m: [(R*math.sin(t), c+R*math.cos(t)) for t in [lerp(a, b, i/m) for i in range(m+1)]]
    windows(B, arc(r, 1.95, -1.95, 26), WB+1.18, .5, .4, .52, .15); windows(B, arc(r, 1.95, -1.95, 26), WB+2.82, .5, .4, .46, .15)
    for s in (1, -1):
        B.push(T(0, 0, c) @ RY(s*2.35)); B.door(0, WB+.12, r, 'z+', .64, 1.55); B.pop()
        for a in (2.35, 2.75):
            with B.at(T(0, 0, c) @ RY(s*a)): B.port(0, WB+2.75, r, 'z+', .15)
    with B.at(T(0, 0, c) @ RY(pi)): B.rungs(0, WB+.3, DR, r, 'z+', .38, .33, .13)
    q = arc(r+.2, 0, 2*pi, 34)[:-1]; stanchions(B, [(a, DR, b) for a, b in q+q[:1]], h=.95, wires=3, every=1.0); [glasses(B, s*2.55, DR, c+.9, s*1.2) for s in (1, -1)]; [B.box(.34, .5, .3, 2.66*math.sin(a), DR+.26, c+2.66*math.cos(a), .03, 'grey', RY(a)) for a in (.3, -.5, 1.9, -2.0)]


# ---- her tower's neck and head, her main director on it, her foremast behind -----------------------------------------------------------------------------------------------------------------
def tower(out):
    B = P('Tower'); out.append(B); B.crease = 30; n = 60; c = TZ; r0, r1 = 2.75, 3.3
    B.lathe([(2.25, DR-.02), (2.25, DR+.12), (2.12, DR+.2), (1.92, SK-.2), (1.95, SK), (r0, SK+.34), (r0+.04, SK+.44), (r1, HT-.12), (r1+.06, HT-.1), (r1+.06, HT), (0, HT)], 0, 0, c, 'y', n, 'grey'); R = lambda y: lerp(r0+.04, r1, (y-SK-.44)/(HT-.12-SK-.44))
    for y in (SK+.46, 20.8, HT-.2): B.ring(R(y)+.012, .028, 0, y, c, 'y', n, 5, 'grey')
    for k in range(16): a = 2*pi*(k+.5)/16; B.beam((R(SK+.5)*1.003*math.sin(a), SK+.5, c+R(SK+.5)*1.003*math.cos(a)), (R(HT-.2)*1.003*math.sin(a), HT-.2, c+R(HT-.2)*1.003*math.cos(a)), .12, .022, 'grey')
    for y, L_ in ((20.2, (0, .4, -.4, .8, -.8, 1.35, -1.35, 2.0, -2.0, 2.6, -2.6)), (22.0, (.2, -.2, .6, -.6, 1.1, -1.1, 1.75, -1.75, 2.4, -2.4))):
        for a in L_:
            with B.at(T(0, y, c) @ RY(a)):
                if y > 21 and abs(a) < 1.2: B.box(.62, .36, .2, 0, 0, R(y)+.03, .03, 'grey'); B.cube(.46, .2, .03, 0, 0, R(y)+.14, 'glass'); B.cube(.72, .04, .3, 0, .22, R(y)+.08, 'grey')
                else: B.port(0, 0, R(y), 'z+', .15)
    with B.at(T(0, 0, c) @ RY(pi)): B.door(0, DR+.14, 2.1, 'z+', .58, 1.42); B.rungs(.0, SK+.6, HT+.1, 3.0, 'z+', .36, .33, .34)
    for s in (1, -1):
        with B.at(T(0, 0, c) @ RY(s*1.2)): B.port(0, DR+.9, 2.04, 'z+', .14)
        # the stubby yards that stand out of her head, whips and a dipole on each
        for v, l in ((22.5, 3.4), (21.5, 2.6)): B.tube([(s*3.1, v, c-.6), (s*(3.2+l), v+.16, c-.9)], .06, 7, 'grey'); B.rod((s*3.1, v-.8, c-.6), (s*(3.2+l*.6), v+.04, c-.78), .035, 5, 'grey'); [B.lathe([(.035, 0), (.03, .5), (.07, .52), (.07, .66), (0, .7)], s*(3.2+l*t), v+.16*t, c-.6-.3*t, 'y', 8, 'dark') for t in (.55, .98)]
        whip9(B, s*3.1, HT+.2, c-1.6, 5.4)
        # the lamps and the lookouts' stage at the neck
        B.box(.5, .5, .4, s*2.0, HT+.25, c+2.1, .04, 'grey', RY(s*.7)); glasses(B, s*2.75, HT, c+.8, s*1.3)
    q = [((r1-.06)*math.sin(a), c+(r1-.06)*math.cos(a)) for a in [2*pi*k/32 for k in range(32)]]; stanchions(B, [(a, HT, b) for a, b in q+q[:1]], h=.95, wires=3, every=1.05); director_kdp(B, 0, HT, c)
    M = P('Foremast'); out.append(M); m = 33.4; pole(M, (0, F2, m), (0, 27.6, m), lambda y: lerp(.34, .24, (y-F2)/15.4)); pole(M, (0, 27.5, m), (0, 33.2, m), lambda y: lerp(.15, .06, (y-27.5)/5.7)); M.lathe([(.62, F2), (.62, F2+.1), (.4, F2+.3)], 0, 0, m, 'y', 22, 'grey')
    M.rungs(0, F2+.3, 27.2, m-.31, 'z-', .36, .33, .11); [M.ring(.35, .026, 0, y, m, 'y', 18, 5, 'grey') for y in (15.6, 18.4, 21.6, 24.6)]
    for v, z1 in ((HT-.02, c-3.0), (SK+.2, c-2.3)): o = [(.42, m-.7), (.5, m+.5), (.42, z1)]; deck_plate(M, mirror(o), v, .07); [lines_on(M, side(o, s), v, h=.9, wires=2, every=.9) for s in (1, -1)]
    o = ring_of(0, m, 1.05, 0, 2*pi, 22)[:22]; deck_plate(M, o, 27.6, .08, 'dark'); lines_on(M, o+o[:1], 27.6, h=.8, wires=2, every=.8); lattice(M, 0, 27.6, m+.62, 3.0, 1.1); [M.rod((.2*math.sin(a), 26.4, m+.2*math.cos(a)), (.95*math.sin(a), 27.52, m+.95*math.cos(a)), .035, 5, 'grey') for a in (.6, 2.2, 3.8, 5.4)]
    yard_on(M, 30.4, m, 2.6, .05, drops=(.5, .9)); yard_on(M, 25.6, m, 4.2, .06); M.lathe([(.05, 0), (.14, .1), (.14, .26), (.07, .36), (0, .38)], 0, 33.2, m, 'y', 12, 'dark'); [M.box(.2, .28, .2, q*.24, y, m, .03, 'dark') for q in (-1, 1) for y in (29.0, 31.6)]


# ---- her funnels under their hoods, the lamps' stages ----------------------------------------------------------------------------------------------------------------------------------------
def funnels(out):
    A = P('Funnels'); out.append(A); capped_funnel(A, FZ, (2.15, 2.05), (3.35, 3.2), F2, 17.3, 19.9, 1.84, 2.9, hoops=4); capped_funnel(A, AZ, (2.1, 2.0), (3.2, 3.05), 9.3, 16.5, 19.1, 1.8, 2.75, hoops=5)
    B = P('Lamp_Stages'); out.append(B)
    for s in (1, -1):
        for y, z, xo, rr, w in ((15.4, FZ-.4, 2.95, .95, 2.0), (14.6, AZ-.6, 3.55, 1.25, 1.95)):
            o = ring_of(s*xo, z, rr, 0, 2*pi, 26)[:26]; B.prism(o, y-.1, y, 'grey', top=False); B.prism(o, y-.001, y+.001, 'deck', bottom=False); shield(B, o, y-.1, y+.45, closed=True, every=1.0); lines_on(B, [q for q in o if s*q[0] > xo-.2], y+.42, h=.55, wires=2, every=1.0); [B.rod((s*(xo+.4*rr), y-.1, z+e*rr*.6), (s*w, y-1.6, z+e*.5), .05, 6, 'grey') for e in (-1, 1)]; B.beam((s*w*.92, y-.06, z), (s*(xo-.3), y-.06, z), 1.0, .08, 'grey')


# ---- her waist: the boats' well, the gallery deck on its pillars, the house under it ---------------------------------------------------------------------------------------------------------------------
HG = [(2.6, -45.4), (5.0, -44.4), (5.4, -42.0), (5.4, -30.0), (5.4, -16.0), (5.4, -4.0), (4.6, -1.6), (2.4, -1.2)]
OG = [(5.6, -45.5), (7.2, -44.6), (7.9, -41.0), (8.35, -36.0), (8.6, -30.0), (8.78, -22.0), (8.8, -8.0), (8.6, -3.6), (7.4, -1.4), (4.0, -.7)]
HC1 = [(1.8, -24.6), (3.3, -24.0), (3.3, -14.0), (2.9, -12.6), (1.4, -12.0)]
def waist(out):
    A = P('Waist'); out.append(A); rng = random.Random(9); storey(A, HG, 4.0, G-.14, {1: (.5,), 2: (.2, .75), 3: (.15, .5, .85), 4: (.3, .7), 6: (.5,)}, 6.15, rng, 1.7, .02, foot=lambda x, z: Q(x, z)); o = mirror(OG); deck_plate(A, o, G, .12, mat='wood')
    storey(A, HC1, G, 9.3, {1: (.2, .7)}, 8.7, rng, 1.5, .1); W = P('Lifelines'); out.append(W)
    for s in (1, -1):
        z = -3.8
        while z > -45:                                                                                                                       # her gallery's pillars, a beam over each from the house to its edge
            x = next(lerp(a[0], b[0], (z-a[1])/(b[1]-a[1])) for a, b in zip(OG, OG[1:]) if a[1] <= z <= b[1]); x = min(x-.2, ME(z)-.3); A.tube([(s*x, Q(x, z), z), (s*x, G-.12, z)], .085, 9, 'grey'); A.lathe([(.2, 0), (.2, .04), (.09, .1)], s*x, Q(x, z), z, 'y', 12, 'grey'); A.beam((s*5.4, G-.24, z), (s*x, G-.2, z), .1, .22, 'grey'); z -= 3.4
        for z, w in ((-12.6, 1.6), (-22.4, 1.7), (-34.0, 1.6)): louvre(A, s, 5.42, Q(5.4, z)+1.3, z, w)
        for z, w in ((-16.4, 1.7), (-21.6, 1.7)): louvre(A, s, 3.32, G+1.25, z, w, 1.1, 8)
        q = side([(5.7, -45.4), (7.1, -44.5), (7.8, -41.0), (8.25, -36.0), (8.5, -30.0), (8.68, -22.0), (8.7, -8.0), (8.5, -3.7), (7.3, -1.5), (4.0, -.8)], s); lines_on(W, q, G, every=1.6)
        A.stairs((s*3.4, Q(3.4, 2.0), 2.3), (s*3.4, G, -.7), .75); A.rungs(s*5.42, Q(5.4, -40)+.2, G-.15, -40.4, 'x+' if s > 0 else 'x-', .4, .33, .11)
        for x, z, r, h in ((4.6, -5.0, .36, .85), (4.4, -14.6, .36, .85), (4.6, -17.0, .34, .8), (4.5, -19.4, .36, .85), (4.6, -29.4, .34, .8), (6.6, -31.4, .36, .85), (7.0, -36.4, .34, .8)): fungo(A, s*x, G, z, r, h)
        for x, z, a in ((7.6, -15.8, pi/2), (7.4, -33.6, pi/2)): hosereel(A, s*x, G, z, s*a, .4, .6)
        hatch(A, s*6.6, G, -17.2, .9, 1.3); hatch(A, s*6.0, G, -34.4, .9, 1.3); ready_box(A, s*4.9, G, -21.6, 1.0, .85, .5, s*pi/2); cowl(A, s*3.0, G, -9.4, 0, .32, 1.8); raft_flat(A, s*6.9, G+.2, -4.6, 1.4, 2.4, .15); raft_flat(A, s*6.3, G+.2, -39.4, 1.4, 2.4, .15)
    lines_on(W, [(-4.0, -.8), (4.0, -.8)], G, every=1.5); lines_on(W, [(-5.6, -45.4), (-3.4, -45.4)], G, every=1.2); lines_on(W, [(3.4, -45.4), (5.6, -45.4)], G, every=1.2)
    # in the well: a trunk down her middle, a launch and a cutter either side of it on their chocks
    B = P('Boats'); out.append(B); v = Q(0, 5); T_ = [(1.0, .8), (1.3, 1.2), (1.3, 9.6), (1.0, 10.0)]; storey(B, T_, v, 6.6, {1: (.3, .75)}, None, rng, 1.6, .08, foot=lambda x, z: Q(x, z)); [fungo(B, 0, 6.6, z, .42, .95) for z in (2.4, 5.4, 8.4)]
    for s in (1, -1): b = Q(6.6, 5.4); cradle(B, s*6.55, b, 5.6, 9.0, .55); us.launch(B, s*6.55, b+.5, 5.6, 9.8, 2.7, 1.5, cover=s < 0, cabin=s > 0); b = Q(3.2, 6.6); cradle(B, s*3.2, b, 6.8, 6.6, .45); B.whaleboat(s*3.2, b+.4, 6.8, 7.0, 1.95, .95, cover=s > 0)
    K_.lines(W, fr(ZB-4.8), fr(-46.0), 1.6)


# ---- her after house, her second director on it ----------------------------------------------------------------------------------------------------------------------------------------------
HA1 = [(2.6, -41.8), (3.4, -41.2), (3.6, -38.0), (3.6, -28.4), (2.9, -27.2), (1.2, -26.8)]
OA1 = smooth([(2.0, -41.9), (3.6, -41.4), (4.3, -39.8), (5.0, -37.8), (5.75, -36.8), (5.75, -35.2), (4.6, -34.0), (3.75, -33.0), (3.7, -28.2), (3.0, -27.0), (1.2, -26.6)], 1)
HA2 = [(2.0, -34.4), (2.6, -33.8), (2.7, -28.6), (2.1, -27.4), (.9, -27.0)]
def after_house(out):
    B = P('After_House'); out.append(B); rng = random.Random(4); storey(B, HA1, G, A1-.13, {1: (.5,), 2: (.25, .7)}, G+1.5, rng, 1.45, .02); deck_plate(B, mirror(OA1), A1, .12); storey(B, HA2, A1, A2, {1: (.35,)}, A1+1.4, rng, 1.3, .1); c = -30.6
    f = [q for q in whole(OA1) if q[1] < -32.6]; h = len(f)//2; shield(B, f[h:] if f[h][0] < 0 else f[h:], A1-.1, A1+.95, every=1.05); shield(B, f[:h], A1-.1, A1+.95, every=1.05)
    for s in (1, -1):
        for z in (-36.8, -35.6): bracket(B, (s*3.58, z), (s*5.6, z), A1-.12, .9, .05)
        lines_on(B, side([(3.7, -32.6), (3.6, -28.2), (2.9, -27.1), (1.2, -26.7)], s), A1, every=1.3); lines_on(B, side([(2.0, -34.3), (2.5, -33.7), (2.6, -28.6), (2.0, -27.5), (.9, -27.1)], s), A2, every=1.2)
        B.rungs(s*3.62, G+.2, A1-.1, -32.0, 'x+' if s > 0 else 'x-', .4, .33, .11); B.rungs(s*2.68, A1+.2, A2-.1, -30.0, 'x+' if s > 0 else 'x-', .4, .33, .11); louvre(B, s, 3.62, G+1.3, -34.6, 1.4); ready_box(B, s*1.0, A1, -36.2, .9, .8, .46, pi); glasses(B, s*2.0, A2, -28.4, s*.8); whip9(B, s*2.4, A2+.15, -33.8, 6.0); signal12(B, s*2.1, A2, -33.0, s*2.0)
    lines_on(B, [(-1.9, -34.35), (1.9, -34.35)], A2, every=1.2)
    round_(B, 0, c, [(1.75, A2-.02), (1.75, A2+.1), (1.6, A2+.2), (1.55, A2+1.0), (1.75, A2+1.2), (1.75, A2+1.3), (0, A2+1.3)], 46, beads=((1.6, A2+.6),)); B.push(T(0, 0, c) @ RY(-2.2)); B.rungs(0, A2+.2, A2+1.25, 1.62, 'z+', .34, .33, .12); B.pop(); director_kdp(B, 0, A2+1.3, c, pi)


# ---- her mainmast: a stout pole and two legs astride her funnel, her boats' boom ----------------------------------------------------------------------------------------------------------------
def mainmast(out):
    M = P('Mainmast'); out.append(M); z = MZ; j = 21.4
    pole(M, (0, G, z), (0, 28.0, z), lambda y: lerp(.42, .27, (y-G)/21)); pole(M, (0, 27.9, z), (0, 35.4, z), lambda y: lerp(.17, .06, (y-27.9)/7.5)); M.lathe([(.85, G), (.85, G+.12), (.5, G+.4)], 0, 0, z, 'y', 26, 'grey'); M.rungs(0, G+.4, 27.6, z+.42, 'z+', .36, .33, .1)
    for s in (1, -1): M.tube([(s*4.55, G, -21.4), (s*.12, j, z-.18)], .27, 14, 'grey'); M.lathe([(.6, 0), (.6, .1), (.36, .3)], s*4.55, G, -21.4, 'y', 20, 'grey')
    for t in (.3, .62): a = Vector((4.55, G, -21.4)).lerp(Vector((.12, j, z-.18)), t); M.tube([(-a.x, a.y, a.z), (a.x, a.y, a.z)], .07, 7, 'grey') if a.y > 19.6 else None
    M.lathe([(.44, j-.7), (.55, j-.5), (.55, j+.4), (.4, j+.6)], 0, 0, z-.05, 'y', 20, 'grey')
    o = mirror([(.6, z-1.6), (1.35, z-1.0), (1.45, z+.3), (1.0, z+1.5)]); deck_plate(M, o, 22.6, .09, 'dark'); lines_on(M, o+o[:1], 22.6, h=.9, wires=2, every=1.0); [M.rod((q*.2, 21.5, z), (q*1.2, 22.5, z+e), .045, 5, 'grey') for q in (-1, 1) for e in (-.9, .4)]
    o = ring_of(0, z, 1.25, 0, 2*pi, 24)[:24]; deck_plate(M, o, 28.0, .08, 'dark'); lines_on(M, o+o[:1], 28.0, h=.85, wires=2, every=.85); lattice(M, 0, 28.0, z+.72, 3.6, 1.3, 0, .55, 13, 5); [M.rod((.2*math.sin(a), 26.6, z+.2*math.cos(a)), (1.1*math.sin(a), 27.92, z+1.1*math.cos(a)), .04, 5, 'grey') for a in (.6, 2.2, 3.8, 5.4)]
    n = 18; R = .75; rows = [[(k*math.cos(2*pi*i/n), 24.0+k*math.sin(2*pi*i/n), z+1.05+.3*k*k/R+e) for i in range(n)] for k, e in ((.02, 0), (.42, 0), (R, 0), (R, -.05), (.42, -.05), (.02, -.05))]; M.loft(rows, 'grey', caps=False); M.lathe([(.16, 22.6), (.14, 23.8), (.2, 23.9), (.2, 24.1), (0, 24.2)], 0, 0, z+.85, 'y', 14, 'grey')
    yard_on(M, 25.2, z, 5.0, .07); yard_on(M, 31.4, z, 2.8, .05, drops=(.45, .85)); M.lathe([(.06, 0), (.15, .1), (.15, .28), (.08, .4), (0, .42)], 0, 35.4, z, 'y', 12, 'dark'); [M.box(.22, .3, .22, q*.28, y, z, .03, 'dark') for q in (-1, 1) for y in (30.2, 33.0)]
    M.tube([(0, 24.6, z-.3), (0, 27.0, z-3.0)], .05, 6, 'wood')                                                                         # her ensign's gaff
    # the boom, its heel on the mast's foot, laid ahead over her boats, its topping lift and purchase
    a, b = Vector((0, G+2.3, z+.55)), Vector((0, 9.9, 5.6)); M.box(.7, .8, .6, 0, G+2.2, z+.3, .05, 'grey'); N = 16; M.tube([a+(b-a)*(i/N) for i in range(N+1)], .2, 12, 'grey'); [M.ring(.215, .03, *(a+(b-a)*t), 'z', 14, 5, 'grey') for t in (.1, .35, .65, .9)]
    M.lathe([(.26, -.07), (.26, .07), (0, .07)], b.x, b.y+.08, b.z-.1, 'x', 18, 'dark'); [M.rod((q*.1, j+.2, z+.3), (q*.1, b.y+.3, b.z-.2), .018, 4, 'rail') for q in (-1, 1)]; [M.rod((q*.08, b.y, b.z-.1), (q*.08, b.y-1.3, b.z-.1), .014, 4, 'rail') for q in (-1, 1)]; M.lathe([(0, 0), (.12, -.05), (.18, -.26), (.12, -.46), (.04, -.52), (.04, -.68), (0, -.68)], b.x, b.y-1.25, b.z-.1, 'y', 14, 'dark')
    for s in (1, -1): M.lathe([(.4, 0), (.4, .1), (.26, .2), (.26, .6), (.4, .7), (.4, .8), (0, .82)], s*1.7, G, z+.4, 'y', 18, 'grey'); M.box(.9, .7, .8, s*1.7, G+.36, z+1.9, .05, 'grey')


# ---- her quarterdeck: her mine rails, her stern gear --------------------------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    A = P('Quarterdeck'); out.append(A)
    for s in (1, -1):
        for e in (0, .92):                                                                                                                     # a pair of rails down either edge of her to her stern, where her mines were run off
            q = [(s*(ME(z)-1.15-e if z > -92 else lerp(ME(-92)-1.15-e, 1.0+(.46 if e == 0 else -.46), (-92-z)/6.6)), z) for z in [lerp(-50, -98.6, i/44) for i in range(45)]]; A.tube([(a, U(a, max(b, -98.4))+.1, b) for a, b in q], .035, 4, 'dark'); [A.box(.2, .07, .12, a, U(a, max(b, -98.4))+.035, b, .01, 'grey') for a, b in q[::2]]
        for x, z, r, h in ((5.8, -54.6, .34, .8), (4.6, -66.4, .36, .82), (4.4, -70.8, .34, .8), (2.4, -73.4, .32, .75), (2.9, -83.0, .32, .75), (1.9, -88.6, .3, .7)): fungo(A, s*x, U(x, z), z, r, h)
        for x, z, w, l in ((5.6, -56.8, .9, 1.3), (4.2, -68.6, .9, 1.3), (2.4, -85.6, .8, 1.1)): hatch(A, s*x, U(x, z), z, w, l)
        hosereel(A, s*5.0, U(5, -64.6), -64.6, s*1.4, .4, .6); cable_drum(A, s*1.6, U(1.6, -81.0), -81.0, 0, .55, .85); A.locker(s*3.6, U(3.6, -72.6), -72.8, 1.1, .75, .5, s*pi/2, 'grey')
        A.lathe([(a*.6, b*.6) for a, b in ((1.3, -.05), (1.3, .08), (1.0, .16), (.72, .4), (.64, .9), (.78, 1.25), (1.0, 1.38), (1.0, 1.7), (.85, 1.8), (0, 1.84))], s*1.5, U(1.5, -91.4), -91.4, 'y', 28, 'grey')
    for z, w, l in ((-72.0, 1.4, 1.8), (-87.4, .9, 1.2)): hatch(A, 0, U(0, z), z, w, l)
    K_.lines(A, fr(-46.2), fr(-95.6), 1.7); K_.gear(A, tuple(fr(z) for z in (-52.4, -66.0, -80.0, -93.0)), tuple(fr(z) for z in (-58.4, -84.4)), (), nets=(), rafts=())
    v = U(0, -97.4); A.tube([(.9, v, -97.4), (.9, v+5.2, -98.7)], .05, 8, 'wood'); A.lathe([(.08, 0), (.08, .1), (0, .14)], .9, v+5.2, -98.7, 'y', 10, 'brass'); [A.rod((.9+q*.5, v, -96.6), (.9, v+2.0, -97.9), .026, 5, 'grey') for q in (-1, 1)]


def rigging(out):
    w = P('Rigging'); out.append(w); f, m = 33.4, MZ
    for s in (1, -1):
        for a, b in (((s*3.6, 25.7, f), (s*4.4, 25.3, m)), ((s*2.2, 30.5, f), (s*2.4, 31.5, m)), ((s*4.6, 25.3, m), (s*2.0, A2+1.0, -34.0))):
            A, B = Vector(a), Vector(b); n = 12; w.tube([A+(B-A)*(i/n)-Vector((0, 4*.32*(i/n)*(1-i/n), 0)) for i in range(n+1)], .012, 4, 'rail')
            for t in (.05, .95): c = A+(B-A)*t-Vector((0, 4*.32*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.05, -.22), (.03, -.12), (.05, -.03), (.03, .05), (.05, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
        for x, y, z, X, Y, Z_ in ((.12, 26.8, m+.1, 5.4, G+.05, m+5.6), (.12, 26.6, f, 4.0, F2+.05, f-6.0)): w.rod((s*x, y, z), (s*X, Y, Z_), .016, 4, 'rail')
        for t in (.45, .6, .75, .9): w.rod((s*4.2*t, 25.6, f), (s*(2.6+2.0*t), WB+1.0, 30.2), .008, 3, 'rail')


PARTS = [underwater, on_side, forecastle, barbettes, gun_seats, house_, bridge, tower, funnels, waist, after_house, mainmast, quarterdeck, rigging]
