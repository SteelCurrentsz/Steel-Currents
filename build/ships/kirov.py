# Kirov (Remodeled)
"""Steel Currents: Naval Battles. The cruiser Kirov as she was rebuilt by 1953: nine 180 mm in three triples, six
single 100 mm on a gallery abreast her after funnel, twin 37 mm, her main director on a round top carried by
four raking legs over an enclosed bridge, two funnels with their mouths cut on a slant, a tripod mainmast.

What stands where, how high and how broad was measured off two pictures of a model of her supplied by the owner of
the game, by working out where each was taken from; every face here is drawn new, in her own plain greys. What the
pictures don't show is off her published figures, or is the game's. Metres: x to port, z ahead of her middle, y over
her waterline. Her searchlights are the game's own (shared/lampSeats.js)."""
from soviet import *
import soviet as sv, kirov_guns as kg, regia_dd
import roma as ro, doria as do
from kriegsmarine import smooth, cowl, cable_drum, cradle, windscreen, voicepipes, stand_box, plated
from usn_cruiser import pole, yard_on
from hullform import FT
from kirov_lines import L, STATIONS, STERN, F0, T0
from parts import bilge_keel, rudder
import random, types
from marine import windows
from decks import *
from ijn import glasses

P.port_seg = 12; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)
K_ = Deck(L, None); ME = K_.ME; ZB = L.zb
fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT; FC = L.upper_y; FM = L.main_y
def U(x, z): return L.deck(x, z)
def Q(x, z): return L.deck(x, z, True)
bind = lambda f: types.FunctionType(f.__code__, globals(), f.__name__, f.__defaults__)
scuttle, strake, one_anchor, solid, round_, sight, storey = map(bind, (ro.scuttle, ro.strake, ro.one_anchor, ro.solid, ro.round_, ro.sight, do.storey))
F1, FL, WL_, RF, ST = 9.8, 12.6, 12.55, 15.65, 15.0                                     # her shelter deck, the walks round her bridge, the wheelhouse's floor, its roof, the stage behind
TB, D0, D1 = 17.7, 20.8, 24.2                                                            # the tub over her bridge, the foot and the head of her round top
G = 7.3; BK = 9.05; AR = 10.65                                                            # the gallery her 100 mm stand on, the roof of her boats' house, that of her after house
TT = [(57.7, 7.7), (47.1, 9.55), (-54.4, 5.2)]; BR = 2.95
S100 = [(5.95, -17.6), (5.95, -24.7), (6.3, -32.2)]
A37 = [(2.0, RF, 41.6, .0), (6.5, F1, 23.6, pi/2), (2.9, 11.25, 11.0, 2.4), (4.0, AR, -36.2, 2.0), (1.95, AR, -46.3, pi)]
FZ = (18.2, 17.1, 16.8); AZ = (-19.6, -20.5, -20.7); MZ = -10.35
KINDS = {**sv.KINDS, **kg.KINDS, 'tt3i': regia_dd.KINDS['tt3i']}
SEATS = [('t180k', f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (z, v) in enumerate(TT)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z) in enumerate(S100): SEATS.append(('s100b', f'Hundred_{s}{i+1}', sg*x, G+.06, z, sg*.22))
    for i, (x, v, z, a) in enumerate(A37): SEATS.append(('aa37v', f'Twin37_{s}{i+1}', sg*x, v+.03, z, sg*a))
    SEATS.append(('tt3i', f'Tubes_{s}', sg*6.9, None, -5.0, 0))
SHEET = {'main': ['t180k'], 'sec': ['s100b'], 'tt': ['tt3i'], 'aa': [
    ('aa37v', '37 mm/67 V-11 twin', 37, .4, 3500, 'aa2', (-.17, 1.48), ['Her ten 37 mm V-11 twins: a pair on her bridge, a pair abreast her fore funnel, a pair abaft it,', 'four on the roof of her after house.'])]}
FIT = dict(seed=53, dense=1.4, bridges=('Bridge', 'Wheelhouse', 'Tower', 'After_House'))
VIEWS = {'port': ((272, 16, 0), (0, 11, 0), 42), 'top': ((0, 284, 0), (0, 0, .01), 41), 'bow': ((68, 28, 158), (0, 8, 30), 32), 'quarter': ((74, 34, -164), (0, 6, -32), 32), 'bridge': ((27, 21, 66), (0, 16, 34), 40), 'bridgeaft': ((27, 27, 2), (0, 16, 28), 42), 'tower': ((15, 29, 56), (0, 24, 32), 38), 'ahead': ((0, 19, 86), (0, 16, 30), 30),
         'waist': ((36, 22, -14), (2, 8, -8), 44), 'funnel': ((25, 25, 2), (0, 14, 17), 42), 'after': ((26, 20, -62), (0, 9, -38), 42), 'mast': ((26, 26, 4), (0, 16, -12), 44), 'fcsl': ((22, 18, 102), (0, 6, 70), 42), 'stern': ((26, 12, -122), (0, 3, -84), 40), 'under': ((-34, -14, -118), (0, -4, -74), 34), 'side': ((36, 17, 30), (0, 13, 28), 44), 'guns': ((20, 13, 70), (0, 9, 52), 40)}
LAMPS = []


def build():
    for i, s in enumerate(SEATS):
        if s[3] is None: SEATS[i] = (*s[:3], Q(abs(s[2]), s[4])+.12, *s[4:])
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=32); H.crease = 40; out.append(H); dk(top, lambda z: 'deck' if z > 70 else 'wood', 14); dk(low, lambda z: 'wood' if z > -86 else 'deck')
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t180k': 34, 's100b': 34})


def louvre(A, s, x, y, z, w, h=1.0, n=7):
    A.push(T(s*x, y, z) @ RY(s*pi/2)); A.box(w, h, .1, 0, 0, .02, .03, 'grey'); [A.cube(w-.18, .04, .06, 0, -h*.4+h*.8/(n-1)*k, .09, 'dark') for k in range(n)]; A.pop()


def ribbed(A, q, v, h, step=.62, lip=.12):
    """Her bridge's screens: thin plate on the outside of a platform's edge, a knee before every frame of it, a wind lip turned out at the head."""
    A.wall(q, v-.12, v+h, .035); A.tube([(x, v+h, z) for x, z in q], .035, 6, 'grey'); c = (sum(x for x, _ in q)/len(q), sum(z for _, z in q)/len(q))
    for (x0, z0), (x1, z1) in zip(q, q[1:]):
        l = math.hypot(x1-x0, z1-z0); n = max(1, round(l/step)); nx, nz = (z1-z0)/max(l, 1e-6), -(x1-x0)/max(l, 1e-6)
        if nx*((x0+x1)/2-c[0])+nz*((z0+z1)/2-c[1]) < 0: nx, nz = -nx, -nz
        for i in range(n): t = (i+.5)/n; x, z = lerp(x0, x1, t), lerp(z0, z1, t); A.beam((x+nx*.03, v-.1, z+nz*.03), (x+nx*.13, v+h-.05, z+nz*.13), .05, .16, 'grey')
        if l > .5: A.beam((x0+nx*.1, v+h+.01, z0+nz*.1), (x1+nx*.1, v+h+.01, z1+nz*.1), lip*2, .03, 'grey')


def screen(A, s, q, v, h=1.05, **k): ribbed(A, side(q, s), v, h, **k)


def stack_(A, zs, a_, b_, yb, yc, dy, top, name_y):
    """A funnel: a tall oval that leans aft and broadens as it climbs, a collar on the slant, and over it her hood, its mouth cut aslant with the wires of its
    grid rayed from a boss. zs: its middle at the foot, at the collar, at the mouth; yc the collar's height amidships and dy its fall aft; top (fore, aft)."""
    N = 60; z0, z1, z2 = zs; (a0, a1), (b0, b1) = a_, b_; slant = lambda q: yc-dy*q
    def ring(t, e=0.0, k=1.0):
        a, b, c = lerp(a0, a1, t)+e, lerp(b0, b1, t)+e, lerp(z0, z1, t); return [(x*k, yb+(slant(-q/b)-yb)*t, c+q*k) for x, q in oval(a, b, N, .3)]
    A.loft([ring(0, .09), ring(.05, .09), ring(.06, 0)]+[ring(t) for t in (.2, .35, .5, .65, .8, .955)]+[ring(.965, .1), ring(.985, .14), ring(1, .1), ring(1, -.12)], 'grey', caps=False)
    for t in (.06, .28, .5, .72): A.tube(ring(t, .008), .024, 5, 'grey', closed=True)
    A.tube(ring(.985, .14), .05, 6, 'grey', closed=True); [A.tube([ring(t, .006)[i] for t in (.06, .5, .95)], .02, 4, 'grey') for i in range(0, N, 5)]
    a, b = a1-.24, b1-.3; f, g_ = top; hood = lambda y, k, q0=0.0: [(x*k, y(q/b) if callable(y) else y, z2+q0+q*k) for x, q in oval(a, b, N, .25)]; mouth = lambda q: lerp(g_, f, (1+q)/2)-.0*q
    base = [(x, slant(-q/b1)-.05, lerp(z1, z2, .3)+q) for x, q in oval(a+.04, b+.05, N, .28)]; mid = [tuple(lerp(u, v, .55) for u, v in zip(p, q)) for p, q in zip(base, hood(mouth, .99))]
    lip = hood(mouth, .97); A.loft([base, mid, lip], 'black', caps=False); inn = hood(lambda q: mouth(q)-.05, .9); deep = hood(lambda q: slant(-q)-.3, .82, .1); A.loft([lip, inn, deep], 'black', caps=False)
    V = deep; A.add(V, [tuple(range(len(V)))], 'black'); A.add(V, [tuple(range(len(V)))[::-1]], 'black'); A.tube(lip, .055, 6, 'black', closed=True); A.tube(hood(lambda q: mouth(q)-.42, 1.0), .03, 5, 'black', closed=True)
    c = (0, mouth(0)+.1, z2); e = hood(lambda q: mouth(q)-.01, .955); [A.tube([c, e[i]], .03, 5, 'black') for i in range(2, N, 5)]; A.lathe([(.16, -.06), (.16, .03), (0, .06)], *c, 'y', 14, 'black')
    for k in (.4, .72): A.tube([tuple(lerp(u, v, k) for u, v in zip(c, p)) for p in e[::2]], .02, 4, 'black', closed=True)
    # steam pipes up her fore side with their bends, rungs on either flank, a whistle
    fore = max(range(N), key=lambda i: ring(0)[i][2]); aft = min(range(N), key=lambda i: ring(0)[i][2])
    for d, r_, t1 in ((-4, .13, 1.0), (-2, .1, .9), (2, .1, .94), (4, .13, 1.0)):
        q = [ring(t, r_+.03)[(fore+d) % N] for t in (.07, .3, .6, .88)]; q += [ring(.95, r_+.26)[(fore+d) % N]]; u = ring(1.0, r_+.3)[(fore+d) % N]; q += [(u[0], u[1]+.55*t1, u[2])]; A.tube(q, r_, 10, 'grey'); A.ring(r_+.012, .02, *q[-1], 'y', 10, 4, 'black'); [A.box(r_*2+.1, .05, r_*2+.12, *ring(t, r_*.7)[(fore+d) % N], .01, 'grey') for t in (.2, .45, .75)]
    for d in (-3, 3): A.tube([ring(t, .1)[(aft+d) % N] for t in (.08, .4, .7, .93)], .08, 8, 'grey')
    for i in (0, N//2):
        for k in range(int((yc-yb-1.2)/.36)):
            t = (.5+.36*k)/(yc-yb); p, m = ring(t, -.01)[i], ring(t, .13)[i]; A.tube([(p[0], p[1], p[2]-.2), (m[0], m[1], m[2]-.2), (m[0], m[1], m[2]+.2), (p[0], p[1], p[2]+.2)], .016, 4, 'rail')
    for s in (1, -1):                                                                     # the plate boxed on her side, a grab rail round her under the collar
        x, y, z = ring(.52, .03)[0 if s > 0 else N//2]; A.push(T(x, y, z-1.3) @ RY(s*pi/2)); A.box(.5, .36, .07, 0, 0, .0, .02, 'grey'); A.cube(.34, .2, .03, 0, 0, .04, 'black'); A.pop()
    A.tube(ring(.86, .12), .018, 4, 'rail', closed=True); [A.rod(ring(.86, -.01)[i], ring(.86, .12)[i], .014, 4, 'rail') for i in range(0, N, 6)]


# ---- under water --------------------------------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K_.screws(K, [q(2.9, -50.0, -4.5, 3.3, -76.0, -4.05, ((-74.6, .9, 4.2), (-63.5, 2.0, 3.7)), 7.0)])
    rudder(K, [(-6.1, -80.9), (-4.2, -80.4), (-2.9, -80.2), (-.9, -80.4)], [(-6.0, -87.0), (-3.4, -87.9), (-.7, -88.0)], .66); K.lathe([(.44, -2.4), (.44, -.5)], 0, 0, -82.6, 'y', 20, 'hull')
    bilge_keel(K, L, -32, 27, y=lambda z: -4.75+.5*((z+2)/30)**2, d=.75)


# ---- on her side ----------------------------------------------------------------------------------------------------------------------------------
def on_side(out):
    F = P('Hull_Fittings'); out.append(F); sh = FC; lo = FM; F.tube([(0, h, z+.02) for h, z in [(v-T0, F0-L.stem(v/FT)) for v in (1.0, 2.2, 4.0, 5.6, 7.2, 9.0, 11, 12.8, 14.3)]], .075, 8, 'hull'); bt = 1.3; b0, b1 = -52, 54
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.014), sh(z)+.016, z) for z in [lerp(ZB, 95.1, i/100) for i in range(101)]], .05, 6, 'grey'); F.tube([(sg*(L.half(z, lo(z))+.012), lo(z)+.016, z) for z in [lerp(ZB, -93, i/90) for i in range(91)]], .05, 6, 'grey')
        strake(F, sg, ZB+.1, 94.0, lambda z: sh(z)-.34, .03, 90); strake(F, sg, -91, 91, lambda z: lo(z)-.02 if z > ZB else lo(z)-.36, .024, 110); strake(F, sg, -84, 82, lambda z: 2.95, .018, 110); strake(F, sg, b0, b1, bt, .05, 80); strake(F, sg, b0, b1, .25, .03, 80)
        for e in (b0, b1): F.tube([(sg*L.half(e, v), v, e) for v in [lerp(.1, bt, i/6) for i in range(7)]], .04, 6, 'grey')
        for i in range(50):
            z = -90+3.7*i
            if z > 88: break
            for a, b in (((sh(z)-.34, lo(z)+.04),) if z > ZB+.5 else ())+((lo(z)-.08 if z > ZB else lo(z)-.36, bt if b0 < z < b1 else .2),): z_ = z+(1.85 if b < 2 else 0); F.tube([(sg*(L.half(z_, v)+.004), v, z_) for v in [lerp(a, b, k/4) for k in range(5)]], .015, 5, 'grey') if a > b+.3 else None
        for z in (76, 56, 29, -8, -30, -48, -66, -84):                                                                                        # rungs up her side
            v = .8; h1 = (sh(z) if z > ZB else lo(z))-.3
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.19), (sg*(x+.11), v, z-.19), (sg*(x+.11), v, z+.19), (sg*(x-.02), v, z+.19)], .015, 4, 'rail'); v += .36
        for z in (87, 84.6, 81, 78, 75.4, 72, 69.6, 67.2, 63.6, 61, 58, 55.4, 52.6, 50, 48, 45.6, 43, 41, 38.6, 36.6, 34.4, 32, 29.6, 26.6, 24.4, 20.4, 18.2, 15.8, 14.4): scuttle(F, sg, z, sh(z)-1.0, .15)
        for z in (82, 79, 76, 71, 68, 64, 59.6, 56.4, 52, 49, 46.6, 42.4, 39.6, 36, 33, 30.6, 28.2, 26, 23.8, 21.4, 19, 16.6, 14.4, 12, 9.6, 7.4, 5.2, 3, 1.6, .2, -2, -4.2, -6.2, -8.8, -11.4, -13.6, -16.2, -18.4, -20.8, -23.6, -26, -29.4, -32, -35, -37.4, -40, -43, -45.4, -48, -50.4, -53.6, -56, -59.4, -62, -65, -68, -70.4, -73, -76, -78.6, -82, -85): scuttle(F, sg, z, lo(z)-.85, .15)
        for z in (66, 49, 33, -2, -12, -30, -46, -56, -71): t = sh(z) if z > ZB else lo(z); b_ = bt+.12 if b0 < z < b1 else 1.0; F.tube([(sg*(L.half(z, t-.5)-.05), t-.5, z)]+[(sg*(L.half(z, v)+.06), v, z) for v in [lerp(t-.6, b_, k/6) for k in range(7)]], .044, 6, 'grey')
        one_anchor(F, sg, 86.6, sh(87)-1.75, .95)
        q = [(sg*(L.half(z, 6.0)+.2), 6.0, z) for z in [lerp(31, 20, i/6) for i in range(7)]]; F.tube(q, .1, 10, 'wood'); [F.cube(.34, .1, .14, a-sg*.1, b-.14, c, 'grey') for a, b, c in q[::3]]                                                       # her boat boom
        R = 2.5; zg, v = -76.6, .7; o = lambda a: (sg*(L.half(zg+R*math.cos(a), v)+1.25*max(0, math.sin(a))**.8), v, zg+R*math.cos(a)); F.tube([o(a) for a in [lerp(.02, pi-.02, i/18) for i in range(19)]], .075, 8, 'grey')                          # the guards over her screws
        for a in (.42, .86, 1.32, 1.82, 2.28, 2.72): x, _, z = o(a); F.rod((x, v, z), (sg*(L.half(z, v)-.04), v, lerp(z, zg, .2)), .044, 6, 'grey'); F.rod((x, v, z), (sg*(L.half(z, v+1.1)-.04), v+1.1, lerp(z, zg, .2)), .038, 6, 'grey')
        # her side comes down from her forecastle to her main deck in one straight slope
        n = 10; V = []
        for i in range(n+1): t = i/n; z = lerp(ZB, ZB-3.4, t); h = lerp(sh(ZB), lo(z)+.02, t); x = L.half(z, lo(z)); V += [(sg*(x+.004), lo(z)-.02, z), (sg*(lerp(L.half(ZB, sh(ZB)), x, t)+.004), h, z)]
        W = [(x-sg*.05, y, z) for x, y, z in V]; f = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n)]; F.add(V, f if sg < 0 else [q[::-1] for q in f], 'grey'); F.add(W, [q[::-1] for q in f] if sg < 0 else f, 'grey'); F.tube([((a[0]+b[0])/2, a[1], a[2]) for a, b in zip(V[1::2], W[1::2])], .045, 6, 'grey')


# ---- her forecastle ----------------------------------------------------------------------------------------------------------------------------------
def winch(F, x, z, k):
    v = U(x, z); F.lathe([(a*k, b*k) for a, b in ((1.3, -.05), (1.3, .08), (1.1, .14), (.92, .3), (.68, .5), (.62, .95), (.74, 1.3), (.94, 1.42), (.96, 1.5), (.96, 1.82), (.86, 1.9), (0, 1.94))], x, v, z, 'y', 32, 'grey'); [F.box(.2*k, .16*k, .05, x+.96*k*math.sin(a), v+1.66*k, z+.96*k*math.cos(a), .01, 'black', RY(a)) for a in [2*pi*i/8 for i in range(8)]]
    for i in range(8): a = 2*pi*i/8; F.tube([(x+r_*k*math.sin(a), v+h_*k, z+r_*k*math.cos(a)) for r_, h_ in ((1.06, .2), (.8, .44), (.68, .8), (.74, 1.12), (.91, 1.38))], .055*k, 5, 'dark')
    F.bolts(14, 1.18*k, x, v+.08*k, z, r=.024)


def forecastle(out):
    F = P('Forecastle'); out.append(F); zc, zh = 75.4, 86.0
    for sg in (1, -1):
        xc, xh = sg*1.45, sg*2.05; n = 24; f = lambda t: (lerp(xh, xc, t), lerp(zh, zc+1.0, t)); F.cable([(f(i/n)[0], U(*f(i/n))+.13, f(i/n)[1]) for i in range(n+1)]+[(xc, U(xc, zc)+.48, zc+.62)], .08)
        F.lathe([(.56, 0), (.56, .16), (.44, .3), (.34, .3), (.32, .02), (0, .02)], xh, U(xh, zh), zh+.12, 'y', 24, 'grey')
        for t in (.3, .62): x, z = f(t); F.box(.46, .28, .95, x, U(x, z)+.16, z, .04, 'grey'); F.beam((x, U(x, z)+.28, z), (x, U(x, z)+.62, z-.4), .08, .08, 'dark')
        winch(F, xc, zc, .8); F.lathe([(.12, 0), (.1, .8), (0, .82)], sg*3.2, U(3.2, 73.6), 73.6, 'y', 12, 'grey'); F.handwheel(.26, sg*3.2, U(3.2, 73.6)+.9, 73.6, ax='y', mat='dark', knob=False)
        for x, z, r, h in ((.9, 91.4, .26, .62), (2.2, 82.4, .3, .7), (4.1, 73.8, .3, .7), (4.6, 67.6, .32, .75), (2.8, 66.2, .3, .7), (5.9, 62.6, .32, .75), (6.6, 52.8, .32, .75), (4.9, 52.2, .32, .75), (6.9, 43.2, .32, .75)): fungo(F, sg*x, U(x, z), z, r, h)
        for x, z, w, l in ((3.8, 71.2, .85, 1.2), (5.6, 64.2, .85, 1.2), (6.5, 50.6, .9, 1.3), (7.2, 38.6, .85, 1.2)): hatch(F, sg*x, U(x, z), z, w, l)
        for x, z, a in ((4.5, 76.8, .3), (7.0, 41.0, pi/2)): hosereel(F, sg*x, U(x, z), z, sg*a, .38, .6)
        cable_drum(F, sg*5.6, U(5.6, 43.0), 42.6, sg*.3, .5, .8); us.paravane(F, sg*6.9, U(6.9, 47.6), 47.6, pi)
        q = side([(6.3, 65.0), (4.2, 66.6), (1.9, 67.9), (.02, 68.4)], sg); hh = .62; F.wall(q, lambda a, b: U(a, b)-.05, lambda a, b: U(a, b)+hh, .05); F.tube([(a, U(a, b)+hh, b) for a, b in q], .04, 6, 'grey')                              # her breakwater, its knees behind
        for (a, b), (c, d) in zip(q, q[1:]):
            for t in (.18, .5, .82): x, z = lerp(a, c, t), lerp(b, d, t); F.push(T(x, U(x, z), z-.03)); F.side([(0, 0), (0, hh-.05), (-.08, hh-.05), (-.56, .05), (-.56, 0)], .035, 0, mat='grey'); F.pop()
        # the davits' feet and the rails that stand bent over at her deck's edge, a spare anchor's stock along it, her lifeline's reels
        for z in (62.0, 33.4): b_ = U(7.6, z); x = ME(z)-.35; F.tube([(sg*x, U(x, z-1.9), z-1.9), (sg*(x-.05), b_+1.15, z+.1), (sg*(x+.02), b_+.75, z+.9), (sg*x, U(x, z+1.7), z+1.7)], .05, 7, 'grey'); F.rod((sg*(x-.5), U(x, z-1.2)+.1, z-1.2), (sg*(x-.5), U(x, z+1.3)+.1, z+1.3), .07, 7, 'dark')
        F.locker(sg*3.0, U(3.0, 80), 80.0, 1.1, .8, .55, .3*sg, 'grey')
    for z, w, l in ((88.6, .7, .9), (80.0, .8, 1.1), (71.6, .9, 1.2), (64.4, 1.0, 1.1), (52.9, 1.0, 1.0)): hatch(F, 0, U(0, z), z, w, l)
    v = U(0, 83.6); F.lathe([(.62, 0), (.62, .1), (.42, .17), (.4, .42), (0, .42)], 0, v, 83.6, 'y', 24, 'grey'); F.box(.78, .6, .62, 0, v+.7, 83.6, .04, 'grey'); [F.cyl(.15, .14, q*.46, v+.72, 83.6, 'x', 16, .02, 'dark') for q in (-1, 1)]
    K_.lines(F, fr(93.8), fr(88.4), 1.4); K_.lines(F, fr(85.0), fr(13.2), 1.7); K_.gear(F, tuple(fr(z) for z in (90.8, 79.0, 65.4, 50.0, 30.2)), tuple(fr(z) for z in (76.2, 58.6, 36.4, 24.2)), (), nets=(), rafts=())
    b = U(0, 93.8); F.tube([(.2, b, 93.8), (.2, b+4.9, 94.1)], .042, 8, 'grey'); F.lathe([(.07, 0), (.07, .08), (0, .12)], .2, b+4.9, 94.1, 'y', 10, 'grey'); [F.rod((.2+q*.45, b, 93.0), (.2, b+2.2, 93.94), .024, 5, 'grey') for q in (-1, 1)]


# ---- the rings under her turrets ------------------------------------------------------------------------------------------------------------------
def barbettes(out):
    A = P('Barbettes'); out.append(A); r = BR
    for i, (z, y1) in enumerate(TT):
        y0 = (FC if i < 2 else FM)(z); v1 = y1-.2; A.lathe([(r, y0-.4), (r, v1-.1), (r+.06, v1-.07), (r+.06, v1-.01), (r-.1, v1), (0, v1)], 0, 0, z, 'y', 68, 'grey'); A.ring(r+.02, .04, 0, U(0, z)+.02, z, 'y', 68, 5, 'grey')
        if i != 1: continue
        A.ring(r+.01, .028, 0, y0+1.2, z, 'y', 68, 5, 'grey')
        with A.at(T(0, 0, z)):
            for s in (1, -1):
                for a in (.55, 1.15, 1.75): A.push(RY(s*a)); A.port(0, v1-.75, r, 'z+', .15); A.pop()
                A.push(RY(s*2.35)); A.door(0, y0+.14, r, 'z+', .66, 1.5); A.pop(); A.push(RY(s*.85)); A.rungs(0, y0+.3, v1-.1, r, 'z+', .36, .33, .11); A.pop(); A.push(RY(s*.22)); [A.beam((x, y0+.1, r+.03), (x, v1-.15, r+.03), .09, .09, 'grey') for x in (-.3, 0, .3)]; A.pop()
                A.push(RY(s*1.45)); A.ring(.36, .075, 0, y0+1.3, r+.09, 'z', 20, 8, 'canvas'); A.pop()


def gun_seats(out):
    A = P('Gun_Seats'); out.append(A)
    for s in (1, -1):
        for x, z in S100: A.lathe([(1.5, G-.02), (1.5, G+.04), (0, G+.04)], s*x, 0, z, 'y', 44, 'grey'); ready_box(A, s*(x-1.75), G, z-1.6, .95, .8, .46, s*pi/2); ready_box(A, s*(x-1.75), G, z-2.9, .95, .8, .46, s*pi/2)
        for x, v, z, _ in A37: A.lathe([(1.12, v-.03), (1.12, v+.02), (0, v+.02)], s*x, 0, z, 'y', 34, 'grey')
        x, v, z, _ = A37[1]; [ready_box(A, s*(x+.1), v, z+d, .95, .8, .46, s*pi/2) for d in (2.2, -2.1)]
        x, v, z, _ = A37[3]; ready_box(A, s*(x-1.9), v, z, .95, .7, .46, s*pi/2); x, v, z, _ = A37[4]; ready_box(A, s*.9, v, z+1.7, .8, .7, .46, 0)
        t = [y for k, _, a, y, z, _ in SEATS if k == 'tt3i' and a*s > 0][0]; A.lathe([(1.3, t-.3), (1.3, t-.02), (1.2, t), (0, t)], s*6.9, 0, -5.0, 'y', 40, 'grey')


# ---- the houses under her bridge -------------------------------------------------------------------------------------------------------------------
H1 = [(3.9, 14.0), (5.2, 14.0), (5.3, 20.0), (5.3, 27.0), (5.1, 32.0), (4.6, 35.6), (3.4, 37.6), (1.8, 38.5)]
O1 = [(2.6, 12.6), (6.6, 12.9), (7.1, 15.6), (8.1, 16.6), (8.25, 20.9), (7.3, 23.0), (7.3, 30.6), (6.5, 33.9), (5.1, 36.7), (3.7, 38.2), (2.0, 39.0)]
H2 = [(2.5, 23.4), (3.5, 23.8), (3.5, 31.0), (3.1, 32.6), (1.9, 33.4)]
def house_(out):
    A = P('Deckhouse'); out.append(A); rng = random.Random(53); foot = lambda x, z: U(x, z)
    ys = [lerp(L.main_y(ZB)-.3, L.upper_y(ZB), i/6) for i in range(7)]; V = [(L.half(ZB, y)*u*.999, y if j < 6 else U(L.half(ZB, y)*u, ZB+.01), ZB) for j, y in enumerate(ys) for u in [lerp(-1, 1, i/16) for i in range(17)]]; A.add(V, [(j*17+i, (j+1)*17+i, (j+1)*17+i+1, j*17+i+1) for j in range(6) for i in range(16)], 'grey')       # the bulkhead across the break of her forecastle
    A.tube([(x, U(x, ZB+.01)+.01, ZB-.01) for x in [lerp(-1, 1, i/20)*L.half(ZB, L.upper_y(ZB)) for i in range(21)]], .05, 6, 'grey')
    storey(A, H1, 5.0, F1-.12, {1: (.3, .8), 3: (.5,), 5: (.5,)}, 8.75, rng, 1.6, .02, foot=foot); deck_plate(A, mirror(O1), F1, .12); storey(A, H2, F1, FL-.12, {1: (.25, .8), 2: (.5,)}, 11.3, rng, 1.5, .02)
    for s in (1, -1):
        q = side(O1[1:], s); lines_on(A, q, F1, every=1.6)
        for z in (15.4, 22.0, 25.4, 28.6, 31.6): x = next(lerp(a[0], b[0], (z-a[1])/(b[1]-a[1])) for a, b in zip(O1[1:], O1[2:]) if a[1] <= z <= b[1]); A.beam((s*5.2, F1-.2, z), (s*(x-.1), F1-.16, z), .08, .16, 'grey'); A.tube([(s*(x-.25), U(x, z), z), (s*(x-.25), F1-.12, z)], .06, 8, 'grey')
        for z, a, b in ((34.4, 4.7, 6.0), (36.4, 4.1, 5.0)): bracket(A, (s*a, z), (s*b, z), F1-.12, .7, .05)
        for z, w in ((17.6, 1.5), (24.0, 1.6)): louvre(A, s, 5.32, U(5.3, z)+1.25, z, w)
        A.stairs((s*6.4, U(6.4, 30.0), 30.4), (s*6.4, F1, 33.0), .7); A.stairs((s*7.0, Q(7.0, 8.6), 9.2), (s*7.0, U(7, ZB+.2), ZB+.1), .8); A.stairs((s*3.0, U(3.0, 12.6), 12.3), (s*3.0, F1, 13.9), .7) if False else None
        # the ball director on its stout column, the walk carried out round it
        x, z = 6.6, 18.9; b = U(x, z)-.1; round_(A, s*x, z, [(1.05, b), (1.05, b+.2), (.95, b+.35), (.95, F1-.35), (1.15, F1-.12), (1.15, F1-.1)], 40, beads=((.96, 8.6),)); round_(A, s*x, z, [(1.3, F1), (1.3, F1+.08), (1.12, F1+.16), (1.12, F1+.3), (0, F1+.3)], 40); kg.ball(A, s*x, F1+.3, z, s*.35)
        A.push(T(s*x, 0, z) @ RY(s*2.2)); A.door(0, b+.3, .96, 'z+', .58, 1.45); A.pop()
        for x, z, r, h in ((5.0, 15.2, .34, .8), (4.6, 26.6, .34, .8), (4.5, 30.6, .34, .8)): fungo(A, s*x, F1, z, r, h)
        cowl(A, s*4.9, F1, 33.4, s*.6, .3, 1.7); hosereel(A, s*3.9, F1, 28.6, s*pi/2, .38, .56); A.locker(s*6.7, F1, 26.6, 1.1, .8, .5, s*pi/2, 'grey'); hosereel(A, s*4.3, F1, 35.6, s*.8, .36, .5)
        A.box(1.9, 2.0, 1.9, s*4.75, F1+1.0, 21.4-.0, .05, 'grey'); A.push(T(s*4.75, F1+.1, 20.44) @ RY(pi)); A.door(0, 0, .02, 'z+', .6, 1.5); A.pop(); A.port(s*5.71, F1+1.35, 21.6, 'x+' if s > 0 else 'x-', .14)                                        # the little house by her fore funnel's foot
        A.stairs((s*5.5, F1, 27.6), (s*4.5, FL, 30.2), .62)
    # her conning tower, standing up under the wheelhouse through both
    round_(A, 0, 35.4, [(2.0, F1-.05), (2.0, FL-.1), (0, FL-.1)], 48, beads=((2.01, F1+.5), (2.01, 11.2)))
    o = mirror(B0); n_ = len(o); c_ = [(2.02*math.sin(a), 35.4+2.02*math.cos(a)) for a in [math.atan2(x, z-35.4) for x, z in o]]; A.loft([[(x*.97, WL_-.14, 35.4+(z-35.4)*.97) for x, z in o], [(lerp(a[0], b[0], .5), 11.95, lerp(a[1], b[1], .5)) for a, b in zip(o, c_)], [(x, 11.3, z) for x, z in c_]], 'grey', caps=False)     # the wheelhouse's floor drawn in beneath to the tower's head
    for a in (-1.5, -1.0, -.5, 0, .5, 1.0, 1.5): A.push(T(0, 11.0, 35.4) @ RY(a)); A.box(.56, .2, .06, 0, 0, 2.0, .02, 'grey'); A.cube(.42, .07, .04, 0, 0, 2.03, 'black'); A.pop()
    for s in (1, -1): A.push(T(0, 0, 35.4) @ RY(s*1.9)); A.door(0, F1+.1, 2.01, 'z+', .58, 1.5); A.pop(); A.push(T(0, 0, 35.4) @ RY(s*.8)); A.rungs(0, F1+.2, 11.3, 2.0, 'z+', .36, .33, .11); A.pop()
    # abaft her fore funnel the shelter deck steps up to a platform for two of her 37 mm, its edge on brackets over the boats
    o = [(1.6, 14.2), (3.2, 14.0), (4.1, 12.6), (4.3, 10.6), (3.6, 9.0), (2.0, 8.3)][::-1]; o = [(1.6, 8.3), (3.3, 8.9), (4.3, 10.4), (4.3, 12.4), (3.6, 13.6), (1.8, 13.9)]; deck_plate(A, mirror(o), 11.25, .12); lines_on(A, mirror([(0.02, 8.3)]+o[:]), 11.25, every=1.3); storey(A, [(1.5, 9.4), (2.4, 9.9), (2.4, 13.0), (1.5, 13.5)], 9.4, 11.13, {1: (.5,)}, None, rng, 1.5, .02)
    for s in (1, -1): [bracket(A, (s*2.38, z), (s*4.1, z), 11.13, 1.0, .05) for z in (10.6, 12.2)]; A.stairs((s*5.2, F1, 15.8), (s*3.9, 11.25, 13.9), .6)


# ---- her bridge: the wheelhouse ------------------------------------------------------------------------------------------------------------------
B0 = [(3.2, 34.5), (3.2, 36.6), (2.9, 37.9), (2.45, 38.7), (2.35, 40.2), (1.7, 41.8), (.4, 42.45)]
R0 = [(3.4, 33.6), (3.7, 36.2), (4.0, 39.4), (3.8, 41.1), (3.0, 42.6), (1.6, 43.55), (.5, 43.8)]
LEGS = [((1.45, 33.7), (3.55, 36.2)), ((1.5, 30.5), (3.75, 27.9))]
leg = lambda i, y: tuple(lerp(b, a, (y-F1)/(D0-F1)) for a, b in zip(*LEGS[i]))
def bridge(out):
    W = P('Wheelhouse'); out.append(W); W.crease = 30; rng = random.Random(6)
    f = mirror([(2.6, 31.0)]+B0); W.prism(f, WL_-.16, WL_, 'grey'); W.prism(f, WL_-.02, RF-.12, 'grey', top=False, bottom=False); g_ = [(x*.985, z-.02) for x, z in B0]
    for y in (WL_+.04, WL_+1.28, 14.98): W.tube([(x*1.004, y, z) for x, z in mirror(B0)], .026, 5, 'grey')
    # her windows: one long band round her front and her sides, mullions between, a brow over all
    w_ = smooth(B0, 0); v = 14.48
    for (a, c), (b, d) in zip(B0, B0[1:]):
        l = math.hypot(b-a, d-c); n = max(1, round(l/.86)); w = math.atan2(-(d-c), b-a) if False else math.atan2(d-c, -(b-a))
        for s in (1, -1):
            for i in range(n):
                t = (i+.5)/n; x, z = s*lerp(a, b, t), lerp(c, d, t); wd = l/n-.13
                with W.at(T(x, v, z) @ RY(s*w if False else (math.atan2(-(d-c), (b-a))+pi if s > 0 else -(math.atan2(-(d-c), (b-a))+pi)))): W.cube(wd+.1, .98, .05, 0, 0, .005, 'grey'); W.cube(wd, .86, .035, 0, 0, .022, 'glass'); W.cube(l/n+.02, .045, .24, 0, .52, .1, 'grey'); W.cube(.05, .98, .09, wd/2+.065, 0, .03, 'grey'); W.cube(wd+.1, .05, .1, 0, -.49, .03, 'grey')
    for s in (-1, 1): x = .0; W.cube(.62, .86, .035, s*.0, v, 42.475, 'glass') if s > 0 else None
    W.cube(.76, .045, .24, 0, v+.52, 42.58, 'grey'); W.cube(.74, .05, .1, 0, v-.49, 42.5, 'grey')
    for s in (1, -1):
        W.push(T(s*2.9, 0, 32.8) @ RY(s*(pi/2-.17))); W.door(0, WL_+.1, .02, 'z+', .66, 1.6); W.pop(); W.box(.5, .36, .2, s*2.42, 13.3, 39.5, .03, 'grey', RY(s*1.5)); W.lathe([(.1, 0), (.1, .16), (0, .2)], s*3.3, 13.6, 35.2, 'x' if s > 0 else '-x', 12, 'glass'); W.lathe([(.16, -.04), (.16, .03), (0, .03)], s*3.24, 13.6, 35.2, 'x' if s > 0 else '-x', 14, 'grey')
        W.rungs(s*3.2, WL_+.2, RF, 36.0, 'x+' if s > 0 else 'x-', .36, .33, .12)
        for z, x in ((33.0, 2.6), (30.4, 2.6)): bracket(W, (s*1.9, z), (s*x, z), WL_-.14, .5, .05)
    # the block abaft it, its walks either side with their own screened stands
    B = P('Bridge'); out.append(B); B.crease = 32; storey(B, [(1.8, 24.6), (2.55, 25.0), (2.55, 31.2)], FL, ST-.12, {1: (.2, .75)}, 14.1, rng, 1.4, .02); B.prism(mirror([(2.5, 31.0), (2.5, 33.0)]), FL, RF-.1, 'grey', top=False, bottom=False)
    o = [(2.3, 24.2), (4.0, 24.4), (5.9, 25.4), (5.95, 29.6), (4.9, 30.6), (4.8, 35.0), (3.2, 35.7)]; deck_plate(B, mirror(o), FL, .12)
    for s in (1, -1):
        screen(B, s, [(4.0, 25.5), (5.9, 25.5), (5.95, 29.5), (4.9, 29.9)], FL, 1.15); lines_on(B, side([(4.9, 30.4), (4.8, 34.9), (3.3, 35.6)], s), FL, every=1.2); lines_on(B, side([(2.4, 24.3), (4.0, 24.5), (4.0, 25.3)], s), FL, every=1.1)
        for z in (25.8, 27.6, 29.2): bracket(B, (s*3.48, z), (s*5.7, z), FL-.12, 1.1, .055)
        for z in (31.6, 33.2): bracket(B, (s*3.2, z), (s*4.7, z), FL-.12, .7, .05)
        pelorus(B, s*5.1, FL, 28.6); glasses(B, s*5.4, FL, 26.4, s*1.6); stand_box(B, s*3.4, FL, 27.4, s*pi/2, 0); voicepipes(B, s*2.75, FL, 29.4, s*pi/2, 3); B.locker(s*3.1, FL, 25.4, 1.0, .8, .45, s*pi/2, 'grey'); hosereel(B, s*3.9, FL, 32.2, s*pi/2, .32, .5)
        B.stairs((s*4.1, FL, 33.6), (s*4.1, RF, 31.6), .58)
        # the lamps that tell her course, green and red, in their screens on her wings
        x = s*4.86; B.box(.16, .36, .7, x, FL+.85, 33.9, .02, 'dark'); B.lathe([(.08, 0), (.08, .16), (0, .2)], x+s*.13, FL+.76, 34.0, 'y', 12, 'glass')


# ---- the open bridge on the wheelhouse's roof, the stage behind, the tub over all --------------------------------------------------------------------
TUB = [(1.85, 33.6), (1.95, 36.9), (1.6, 38.6), (.75, 40.0), (.14, 40.4)]
def open_bridge(out):
    B = P('Open_Bridge'); out.append(B); B.crease = 32; r = mirror([(2.6, 29.0), (3.6, 29.2), (4.1, 30.0), (4.15, 33.4)]+R0[1:]); deck_plate(B, r, RF, .12); B.tube([(x, RF-.06, z) for x, z in r], .05, 6, 'grey', closed=True)
    for a, c, b, d in ((1.6, 41.85, 2.2, 42.9), (2.3, 40.3, 3.5, 41.4), (2.45, 38.9, 3.85, 39.4), (.02, 42.4, .02, 43.5), (3.2, 36.0, 3.7, 36.2)):
        for s in (1, -1): bracket(B, (s*a, c), (s*b, d), RF-.12, .55, .05) if d-c < 2.6 else None
    for s in (1, -1):
        lines_on(B, side([(3.72, 35.0)]+R0[1:]+[(.02, 43.8)], s), RF, every=1.15); screen(B, s, [(2.7, 29.1), (3.6, 29.3), (4.05, 30.1), (4.1, 33.4), (3.9, 34.7)], RF, 1.15)
        pelorus(B, s*3.3, RF, 37.6); glasses(B, s*3.4, RF, 35.2, s*1.5); glasses(B, s*3.5, RF, 31.6, s*1.7); signal12(B, s*2.7, RF, 30.4, s*2.3); stand_box(B, s*2.2, RF, 35.8, s*.6, 1); voicepipes(B, s*1.35, RF, 37.7, s*pi/2, 3); stand_box(B, s*1.1, RF, 39.1, 0, 0); ready_box(B, s*.55, RF, 42.7, .8, .7, .4, 0); ready_box(B, s*3.0, RF, 39.9, .9, .7, .45, s*pi/2)
    # the chart house under the tub, the tub itself: a prow of thin plate, ribbed, with a lookout's post in its point
    storey(B, [(1.1, 33.4), (1.35, 33.9), (1.35, 36.4), (.9, 37.2)], RF, TB-.12, {1: (.4,)}, None, random.Random(3), 1.4, .02); o = mirror(TUB); deck_plate(B, o, TB, .1); [B.tube([(s*1.45, RF, 38.3), (s*1.45, TB-.1, 38.3)], .05, 8, 'grey') for s in (1, -1)]
    for s in (1, -1): screen(B, s, TUB, TB, 1.1, step=.55); windscreen(B, side([(1.95, 36.9), (1.6, 38.8), (.75, 40.3)], s), TB+1.1); glasses(B, s*1.3, TB, 37.3, s*.9); sight(B, s*.95, TB, 35.4, s*1.3); stand_box(B, s*.5, TB, 38.8, 0, 0); B.beam((s*1.0, TB-.16, 37.4), (s*1.5, TB-.14, 38.7), .06, .16, 'grey'); bracket(B, (s*1.33, 35.0), (s*1.85, 35.0), TB-.1, .5, .05)
    B.wall(mirror([(1.85, 33.6), (.5, 33.6)])[:2], TB-.1, TB+1.1, .035); B.wall([(-.5, 33.6), (-1.85, 33.6)], TB-.1, TB+1.1, .035); B.lathe([(.2, 0), (.2, .06), (.13, .1), (.13, 1.25), (.2, 1.3), (.24, 1.5), (.24, 1.9), (.16, 2.0), (0, 2.02)], 0, TB, 37.0, 'y', 18, 'grey'); B.rungs(0, RF+.2, TB+.9, 33.36, 'z-', .36, .33, .12)
    # the stage behind, half a man lower, the radar's office standing on it
    o = [(2.2, 22.9), (4.95, 23.0), (5.0, 28.3), (4.2, 29.1), (2.6, 29.1)]; deck_plate(B, mirror(o), ST, .12)
    for s in (1, -1):
        screen(B, s, [(.02, 22.9), (4.95, 23.0), (5.0, 28.3), (4.2, 29.0)], ST, 1.1)
        for z in (23.8, 25.4, 27.0, 28.4): bracket(B, (s*2.55, max(z, 25.1)), (s*4.8, z), ST-.12, 1.2, .055)
        glasses(B, s*4.3, ST, 24.0, s*2.4); glasses(B, s*4.4, ST, 27.6, s*1.5); flag = [(s*3.5, 25.2), (s*3.5, 26.9)]; B.box(.55, .95, 1.7, s*3.3, ST+.48, 26.1, .03, 'grey'); [B.cube(.03, .2, .22, s*3.59, ST+.25+.25*j, 25.45+.26*i, 'dark') for i in range(6) for j in range(3)]; stand_box(B, s*2.1, ST, 24.0, pi, 1); B.locker(s*4.1, ST, 28.6, .9, .7, .4, s*2.4, 'grey')
        B.stairs((s*3.0, ST, 27.9), (s*3.0, RF, 29.1), .6)
    B.box(2.75, 3.35, 2.6, 0, ST+1.67, 26.3, .05, 'grey'); B.box(2.95, .1, 2.8, 0, ST+3.36, 26.3, .03, 'grey')
    for s in (1, -1): B.port(s*1.38, ST+2.3, 26.7, 'x+' if s > 0 else 'x-', .15); B.rungs(s*1.38, ST+.3, ST+3.4, 25.5, 'x+' if s > 0 else 'x-', .36, .33, .11); fungo(B, s*.8, ST+3.41, 25.6, .22, .5); [B.beam((s*1.385, ST+.1, z), (s*1.385, ST+3.3, z), .07, .03, 'grey') for z in (25.1, 27.5)]; louvre(B, s, 1.39, ST+1.3, 26.9, .8, .7, 5)
    B.door(0, ST+.1, 24.99, 'z-', .66, 1.6)
    # the four legs her top stands on
    M = P('Tower_Legs'); out.append(M)
    for i in (0, 1):
        for s in (1, -1):
            a, b = leg(i, F1), leg(i, D0+.4); M.tube([(s*a[0], F1, a[1]), (s*b[0], D0+.4, b[1])], .37, 20, 'grey'); M.lathe([(.66, 0), (.66, .08), (.5, .12), (.42, .32)], s*a[0], F1, a[1], 'y', 24, 'grey')
            for y in (FL, ST if i else RF, 17.4, 19.6): c = leg(i, y); M.lathe([(.44, -.06), (.44, .09), (.37, .12)], s*c[0], y, c[1], 'y', 20, 'grey')
            d = math.atan2(-s if i else s, -1 if i else 1)
            y = F1+.5
            while y < D0-.3: c = leg(i, y); M.push(T(s*c[0], y, c[1]) @ RY(s*.75 if i == 0 else s*2.4)); M.tube([(-.17, 0, .33), (-.17, 0, .5), (.17, 0, .5), (.17, 0, .33)], .014, 4, 'rail'); M.pop(); y += .36
    for y in (18.9,): a, b = leg(0, y), leg(1, y); [M.tube([(s*a[0], y, a[1]), (s*b[0], y, b[1])], .1, 8, 'grey') for s in (1, -1)]; M.tube([(-b[0], y, b[1]), (b[0], y, b[1])], .1, 8, 'grey')
    M.tube([(0, RF, 32.0), (0, D0+.2, 32.0)], .22, 12, 'grey'); M.rungs(0, RF+.3, D0-.1, 31.8, 'z-', .34, .33, .1); [M.tube([(s*.34, RF, 32.1), (s*.34, D0+.1, 32.1)], .05, 6, 'grey') for s in (1, -1)]


# ---- her round top, her main director, her pole mast with its long platform ----------------------------------------------------------------------------
CZ = 32.1
def tower(out):
    T_ = P('Tower'); out.append(T_); T_.crease = 30; r = 3.05; n = 30; af = 27.2
    # a drum before, straight sides that draw in to a square tail behind, its foot tucked up to the tail
    half = [(r*math.sin(a), CZ+r*math.cos(a)) for a in [lerp(.0001, 1.62, i/18) for i in range(19)]]+[(2.5, 30.0), (1.7, 28.3), (1.55, af)]; o = half+[(-x, z) for x, z in reversed(half[1:])]
    lo = lambda z: D0+max(0, (30.2-z)/3.2)*.35; row = lambda k, y: [(x*k, y(z) if callable(y) else y, CZ+(z-CZ)*k) for x, z in o]
    T_.loft([row(.02, D0), row(.9, lambda z: lo(z)-.02), row(.985, lo), row(1, lambda z: lo(z)+.1), row(1, D1-.14), row(1.02, D1-.1), row(1.02, D1), row(.02, D1+.001)], 'grey', caps=False); T_.prism([(x*.99, CZ+(z-CZ)*.99) for x, z in o][::-1], D1+.002, D1+.004, 'deck', bottom=False)
    for y in (lambda z: lo(z)+.1, 21.9, 23.05, D1-.05): T_.tube(row(1.004, y), .026, 5, 'grey', closed=True)
    for a in [-1.5+.3*i for i in range(11)]:
        with T_.at(T(0, 22.45, CZ) @ RY(a)): T_.box(.46, .3, .08, 0, 0, r, .025, 'grey'); T_.cube(.34, .17, .04, 0, 0, r+.035, 'black'); T_.cube(.52, .035, .2, 0, .19, r+.08, 'grey')
    for a in (-2.0, -1.2, -.4, .4, 1.2, 2.0)[1:5]:
        with T_.at(T(0, 21.4, CZ) @ RY(a)): T_.port(0, 0, r, 'z+', .13)
    for i in range(16): a = -1.55+3.1*i/15; T_.beam((r*1.003*math.sin(a), D0+.15, CZ+r*1.003*math.cos(a)), (r*1.003*math.sin(a), D1-.15, CZ+r*1.003*math.cos(a)), .1, .018, 'grey')
    for s in (1, -1):
        T_.push(T(s*1.95, 0, 29.1) @ RY(s*2.0)); T_.door(0, D0+.5, .1, 'z+', .58, 1.45); T_.pop(); T_.port(s*1.58, 22.7, 27.5, 'x+' if s > 0 else 'x-', .13)
        # her head's rail, the yards that stand out of it level with its deck, their stays, a whip at each tip
        lines_on(T_, side([(x, z) for x, z in half[::3]]+[(1.5, 27.1)], s), D1, h=.95, every=1.0)
        for x0, z0, z1 in ((1.9, 34.1, 34.1), (2.3, 30.7, 30.9)):
            T_.tube([(s*x0, D1-.05, z0), (s*5.2, D1+.0, lerp(z0, z1, .5)), (s*8.3, D1+.02, z1)], .07, 7, 'grey'); T_.rod((s*2.6, D1-1.5, z0), (s*5.4, D1-.04, lerp(z0, z1, .6)), .03, 5, 'grey'); T_.rod((s*2.2, D1+1.0, z0), (s*6.4, D1+.06, z1), .018, 4, 'rail'); T_.lathe([(.07, -.05), (.08, .1), (.05, .3), (.022, .34), (.012, 2.95), (0, 2.96)], s*8.3, D1+.02, z1, 'y', 8, 'grey')
            for t in (.35, .55, .75, .9): T_.lathe([(.05, -.2), (.06, -.14), (.05, -.04)], s*lerp(x0, 8.3, t), D1, z0, 'y', 8, 'dark')
        glasses(T_, s*2.5, D1, 33.1, s*1.1); glasses(T_, s*2.05, D1, 29.9, s*2.0); T_.box(.34, .5, .3, s*1.2, D1+.26, 28.3, .03, 'grey')
    T_.wall([(1.5, af-.005), (-1.5, af-.005)], lo(af)+.2, D1-.2, .02); T_.rungs(.7, D0+.5, D1+.2, af-.02, 'z-', .36, .33, .12); kg.director_main(T_, 0, D1, 32.0)
    M = P('Foremast'); out.append(M); m = 27.55; pole(M, (0, FL, m-.0), (0, 31.0, m), lambda y: lerp(.42, .34, (y-FL)/18.4)); M.rungs(0, D1+.3, 30.7, m-.35, 'z-', .36, .33, .12); [M.ring(lerp(.42, .34, (y-FL)/18.4)+.01, .026, 0, y, m, 'y', 20, 5, 'grey') for y in (25.4, 27.0, 29.6)]
    # the ring of her direction finder, a small platform before it with a radar's bar
    o = [(.5, m-1.2), (.75, m), (.62, m+1.3), (.3, 31.6)]; deck_plate(M, mirror(o), 28.05, .08, 'dark'); lines_on(M, side(o[:3], 1), 28.05, h=.85, wires=2, every=.8); lines_on(M, side(o[:3], -1), 28.05, h=.85, wires=2, every=.8); [M.rod((s*.3, 27.2, m+.2), (s*.45, 27.98, m+2.2), .04, 5, 'grey') for s in (1, -1)]
    M.lathe([(.2, 0), (.14, .1), (.12, .35), (0, .36)], 0, 28.05, 31.0, 'y', 14, 'grey'); M.box(1.7, .22, .3, 0, 28.52, 31.0, .05, 'grey', RY(.9)); M.box(1.5, .14, .06, .12, 28.52, 31.15, .02, 'dark', RY(.9)) if False else None
    n_ = 26; M.tube([(0, 28.3+.62*math.cos(2*pi*i/n_), m-1.35+.62*math.sin(2*pi*i/n_)*.9) for i in range(n_)], .035, 6, 'grey', closed=True); M.tube([(0, 27.5, m-.3), (0, 27.6, m-1.35)], .05, 6, 'grey'); M.rod((0, 28.3, m-.3), (0, 28.3, m-.8), .04, 5, 'grey')
    for y in (26.6, 25.3): M.rod((0, y, m-.3), (0, y+.1, m-1.1), .04, 5, 'grey'); M.box(.18, .22, .18, 0, y+.14, m-1.15, .03, 'dark')
    # the long platform at its head: a keel of plate deep at the mast and fined away to each end, its rail, two radars, the topmast off its after end
    Y = 31.05; o = [(.35, 24.1), (.8, 24.6), (1.0, 26.4), (1.0, 29.0), (.7, 32.2), (.42, 33.9)]; f = mirror(o); deck_plate(M, f, Y, .09, 'dark'); lines_on(M, f+f[:1], Y, h=.95, wires=3, every=.9)
    for s in (1, -1): M.side([(24.3, Y-.08), (33.7, Y-.08), (33.7, Y-.3), (m+.6, Y-1.15), (m-.6, Y-1.15), (24.3, Y-.38)], .03, s*.33, mat='grey')
    M.prism([(-.33, 24.3), (.33, 24.3), (.33, 33.7), (-.33, 33.7)], lambda x, z: Y-(lerp(.3, 1.15, (33.7-z)/(33.1-m)) if z > m else .4), lambda x, z: Y-(lerp(.3, 1.15, (33.7-z)/(33.1-m)) if z > m else .4)+.03, 'grey')
    for z in (25.4, 29.4, 31.2): [M.beam((s*.34, Y-.42, z), (s*.85, Y-.1, z), .05, .1, 'grey') for s in (1, -1)]
    M.lathe([(.3, 0), (.3, .08), (.16, .16), (.14, .6), (.26, .66), (.26, 1.0), (0, 1.05)], 0, Y, 31.9, 'y', 18, 'grey'); M.push(T(0, Y+1.3, 31.9) @ RY(.3)); M.loft([[(x*.8, .3*math.cos(a), .3*math.sin(a)) for a in [2*pi*i/14 for i in range(14)]] for x in (-.95, -.8, .8, .95)], 'grey'); M.box(1.2, .26, .1, 0, 0, .3, .03, 'grey'); M.pop()
    for a in [pi/4+pi/2*i for i in range(4)]: M.rod((.42*math.sin(a), Y, 26.7+.42*math.cos(a)), (.24*math.sin(a), Y+1.9, 26.7+.24*math.cos(a)), .035, 5, 'grey')
    for k in range(5): h_ = lerp(.42, .24, k/5); q = [(h_*math.sin(a), Y+.1+.36*k, 26.7+h_*math.cos(a)) for a in [pi/4+pi/2*i for i in range(4)]]; M.tube(q, .018, 4, 'grey', closed=True); q2 = [(x*.94, y+.36, 26.7+(z-26.7)*.94) for x, y, z in q]; [M.rod(q[i], q2[(i+1) % 4], .014, 4, 'grey') for i in range(4)]
    M.box(.55, .7, .5, 0, Y+2.15, 26.7, .05, 'grey'); M.push(T(0, Y+2.6, 26.7) @ RY(-.25)); M.box(1.7, .32, .42, 0, 0, 0, .05, 'grey'); M.cube(1.5, .2, .03, 0, 0, .22, 'dark'); M.pop()
    t = 24.5; pole(M, (0, Y-.3, t), (0, 34.3, t), lambda y: .11); M.tube([(0, 34.1, t), (0, 34.15, t-.85)], .05, 6, 'grey'); M.rod((0, 33.3, t), (0, 34.1, t-.8), .03, 5, 'grey'); M.lathe([(.055, 34.0), (.045, 36.0), (.03, 38.6), (.07, 38.65), (.07, 38.85), (0, 38.9)], 0, 0, t-.85, 'y', 9, 'grey'); M.lathe([(.022, 34.3), (.018, 35.5), (.1, 35.55), (.1, 35.75), (0, 35.8)], 0, 0, t, 'y', 9, 'grey'); [M.cube(.9, .03, .03, 0, y, t, 'grey') for y in (32.6, 33.5)]
    yard_on(M, 29.9, m, 4.1, .06); [M.rod((s*.3, 28.9, m), (s*2.4, 29.86, m), .03, 5, 'grey') for s in (1, -1)]; [M.lathe([(.03, -.45), (.05, -.35), (.03, -.02)], s*4.1*t_, 29.9, m, 'y', 7, 'dark') for s in (1, -1) for t_ in (.5, .75, .98)]


# ---- her funnels ---------------------------------------------------------------------------------------------------------------------------------
def funnels(out):
    A = P('Funnels'); out.append(A); stack_(A, FZ, (1.72, 1.85), (3.7, 4.4), F1-.02, 18.05, .55, (21.4, 17.95), 0); stack_(A, AZ, (1.72, 1.85), (4.45, 4.15), G-.02, 17.05, .6, (20.0, 17.0), 0)
    for s in (1, -1): x = s*.55; A.side([(-23.9, G), (-27.2, G), (-24.95, 12.6), (-24.3, 12.6)], .05, x, mat='grey')                                         # the fin of plate that stays her after funnel's foot
    A.add([(-.55, G, -27.2), (.55, G, -27.2), (.55, 12.6, -24.95), (-.55, 12.6, -24.95)], [(0, 1, 2, 3)[::-1]], 'grey'); A.add([(-.55, 12.6, -24.95), (.55, 12.6, -24.95), (.55, 12.6, -24.3), (-.55, 12.6, -24.3)], [(0, 1, 2, 3)[::-1]], 'grey')
    for s in (1, -1):
        for z, v in ((19.6, 18.0), (-18.2, 17.0)): A.beam((s*1.6, v-.1, z), (s*2.15, v, z), .1, .12, 'grey'); A.box(.24, .2, .24, s*2.15, v+.05, z, .03, 'grey'); whip9(A, s*2.15, v+.1, z, 5.0)


# ---- her waist: the boats' house, the boats, the gallery her 100 mm stand on ------------------------------------------------------------------------------
HB = [(2.9, -12.4), (3.9, -12.2), (4.0, -8.1), (2.95, -7.7), (2.95, -2.3), (4.0, -1.9), (4.0, -1.6), (3.5, 0), (3.4, 6.0), (3.4, 11.64)]
OB = [(3.4, -12.7), (5.9, -12.5), (6.0, -6.0), (6.0, -2.4), (4.9, -1.0), (4.6, 4.0), (4.6, 11.2)]
HG = [(2.6, -41.0), (4.6, -40.6), (5.3, -38.6), (5.4, -30.0), (5.4, -20.0), (5.2, -13.6), (3.6, -12.5)]
OG = [(4.7, -41.6), (7.4, -39.4), (8.45, -37.4), (8.6, -33.0), (8.62, -24.0), (8.5, -15.4), (7.9, -14.2), (5.0, -12.9)]
def waist(out):
    A = P('Waist'); out.append(A); rng = random.Random(9); foot = lambda x, z: Q(x, z); storey(A, HB, 4.0, BK-.12, {1: (.3,), 3: (.15, .85), 7: (.4,), 8: (.5,)}, 8.3, rng, 1.6, .02, foot=foot); deck_plate(A, mirror(OB), BK, .12, mat='wood'); W = P('Lifelines'); out.append(W)
    storey(A, HG, 4.0, G-.12, {2: (.3, .8), 3: (.5,), 4: (.5,)}, 6.55, rng, 1.6, .02, foot=foot); deck_plate(A, mirror(OG), G, .12, mat='wood')
    at = lambda O, z: next(lerp(a[0], b[0], (z-a[1])/(b[1]-a[1])) for a, b in zip(O, O[1:]) if a[1] <= z <= b[1])
    for s in (1, -1):
        for z in (-15.0, -17.6, -20.6, -23.8, -27.0, -30.2, -33.4, -36.6): x = min(at(OG, z)-.15, ME(z)-.2); A.tube([(s*x, Q(x, z), z), (s*x, G-.12, z)], .07, 9, 'grey'); A.lathe([(.18, 0), (.18, .04), (.08, .1)], s*x, Q(x, z), z, 'y', 12, 'grey'); A.beam((s*5.3, G-.22, z), (s*(at(OG, z)-.05), G-.18, z), .1, .2, 'grey'); bracket(A, (s*5.38, z), (s*6.6, z), G-.12, .7, .05)
        for z in (-10.8, -8.0, -3.0): bracket(A, (s*3.98, z), (s*5.8, z), BK-.12, 1.3, .055)
        for z in (3.0, 6.6, 10.0): bracket(A, (s*3.4, z), (s*4.5, z), BK-.12, .8, .05)
        lines_on(W, side(OB[1:-1]+[(4.6, 7.2)], s), BK, every=1.4); lines_on(W, side(OG[3:], s), G, every=1.4); screen(A, s, [(4.9, -41.4), (7.4, -39.3), (8.4, -37.4), (8.56, -33.4)], G, .95, step=.5)
        A.stairs((s*6.2, Q(6.2, -14.4), -10.6), (s*6.2, G, -13.4), .75); A.stairs((s*6.0, Q(6, -42), -43.6), (s*5.6, G, -41.0), .7); A.rungs(s*4.02, Q(4, -6)+.2, BK-.15, -8.7, 'x+' if s > 0 else 'x-', .4, .33, .11)
        for z, w, x in ((-5.0, 1.4, 2.97), (-10.2, 1.3, 4.0)): louvre(A, s, x, Q(4, z)+2.6, z, w)
        for z, w in ((-22.6, 1.6), (-31.6, 1.6)): louvre(A, s, 5.42, Q(5.4, z)+1.2, z, w)
        for x, z, r, h in ((3.4, -14.6, .34, .8), (3.3, -28.6, .34, .8), (5.2, -4.0, .34, .8), (5.1, -9.6, .34, .8), (2.4, -4.6, .34, .8), (7.7, -35.0, .32, .75)): fungo(A, s*x, BK if z > -12 else G, z, r, h)
        hosereel(A, s*3.2, G, -16.2, s*pi/2, .38, .58); hatch(A, s*2.6, BK, -7.8, .9, 1.3); A.locker(s*7.9, G, -28.2, 1.1, .7, .5, s*pi/2, 'grey'); raft_flat(A, s*5.2, BK+.2, -7.0, 1.2, 2.2, .14)
        # her boats: two on their chocks over her house, one on her main deck under her side
        B = P('Boats_'+('P' if s > 0 else 'S')); out.append(B); cradle(B, s*3.1, BK, 4.0, 6.6, .45); us.launch(B, s*3.1, BK+.3, 4.0, 9.4, 2.5, 1.4, cover=False, cabin=s < 0); b = Q(7.1, 3.0); cradle(B, s*7.05, b, 3.6, 6.6, .45); B.whaleboat(s*7.05, b+.35, 3.6, 8.6, 2.3, 1.05, cover=False)
        for z in (.9, 6.6):                                                                 # their davits: a post at her side bent over the boat
            x = ME(z)-.12; d = Q(x, z); B.lathe([(.16, 0), (.16, .5), (.1, .56)], s*x, d, z, 'y', 12, 'grey'); B.tube([(s*x, d+.3, z), (s*x, d+2.9, z), (s*(x-.12), d+3.5, z), (s*(x-.55), d+3.95, z), (s*(x-1.5), d+4.05, z)], .085, 10, 'grey'); B.lathe([(.1, -.2), (.1, .1), (0, .12)], s*(x-1.5), d+3.85, z, 'y', 10, 'dark'); [B.rod((s*(x-1.5)+q*.04, d+3.65, z), (s*(x-1.6)+q*.04, d+1.5, z), .012, 4, 'rail') for q in (-1, 1)]
    K_.lines(W, fr(ZB-3.6), fr(-.9), 1.6); K_.lines(W, fr(-9.1), fr(-47.0), 1.6)                       # her rails are down abreast her tubes
    # the winch house at the mainmast's foot, the fan house over it
    storey(A, [(1.5, -15.1), (2.2, -14.9), (2.2, -11.2), (1.4, -10.9)], G, 10.9, {1: (.3, .75)}, 9.6, rng, 1.4, .1); A.box(2.6, 2.9, 2.7, 0, 12.38, -13.3, .06, 'grey'); A.box(2.8, .1, 2.9, 0, 13.85, -13.3, .03, 'grey')
    for s in (1, -1): A.port(s*1.31, 13.1, -12.9, 'x+' if s > 0 else 'x-', .14); louvre(A, s, 1.31, 12.0, -13.7, 1.1, 1.2, 8); A.rungs(s*1.31, 11.1, 13.9, -12.4, 'x+' if s > 0 else 'x-', .34, .33, .11); lines_on(A, side([(2.1, -14.8), (2.1, -11.3), (1.4, -11.0)], s), 10.9, every=1.2)


# ---- her after house -------------------------------------------------------------------------------------------------------------------------------
HA = [(1.6, -48.5), (2.9, -47.6), (3.5, -45.0), (4.2, -40.6), (4.3, -35.0), (4.3, -31.0), (3.4, -30.0)]
HL = [(2.4, -49.3), (3.7, -48.2), (4.4, -45.0), (4.9, -41.2)]
OA = [(1.3, -48.9), (2.9, -48.1), (3.75, -45.2), (4.4, -40.8), (5.5, -39.2), (5.6, -34.6), (4.6, -32.4), (3.2, -30.0), (1.5, -29.5)]
def after_house(out):
    B = P('After_House'); out.append(B); rng = random.Random(4); foot = lambda x, z: Q(x, z); storey(B, HL, 4.0, G, {1: (.5,)}, 6.5, rng, 1.5, .03, foot=foot); storey(B, HA, G, AR-.12, {1: (.5,), 2: (.5,), 4: (.5,), 5: (.4,)}, 9.65, rng, 1.45, .02); deck_plate(B, mirror(OA), AR, .12, mat='wood')
    for s in (1, -1):
        screen(B, s, [(4.5, -40.6), (5.45, -39.2), (5.55, -34.6), (4.55, -32.4), (3.2, -30.0), (.02, -29.5)], AR, 1.1, step=.55); lines_on(B, side([(.02, -48.9)]+OA[:4], s), AR, every=1.2)
        for z in (-39.0, -37.0, -35.0): bracket(B, (s*4.28, z), (s*5.4, z), AR-.12, .9, .05)
        B.rungs(s*4.32, G+.2, AR-.1, -34.0, 'x+' if s > 0 else 'x-', .4, .33, .11); louvre(B, s, 4.32, G+1.5, -36.6, 1.5, 1.3, 9); fungo(B, s*1.3, AR, -39.4, .34, .8); fungo(B, s*2.7, AR, -42.4, .32, .75); B.locker(s*3.2, AR, -43.9, 1.1, .6, .5, s*1.4, 'grey'); hosereel(B, s*.9, AR, -33.0, 0, .36, .55); hatch(B, s*2.2, AR, -33.4, .8, 1.0); raft_flat(B, s*2.9, AR+.2, -40.4, 1.1, 2.0, .13)
        B.stairs((s*4.9, G, -43.0), (s*4.3, AR, -40.9), .6) if False else None; glasses(B, s*3.7, AR, -38.6, s*1.8); cowl(B, s*1.0, G, -48.95, pi, .26, 1.3)
    z = -42.7; M = P('After_Pole'); out.append(M); pole(M, (0, AR, z), (0, 19.3, z), lambda y: lerp(.24, .15, (y-AR)/8.4)); M.lathe([(.5, AR), (.5, AR+.08), (.3, AR+.25)], 0, 0, z, 'y', 20, 'grey'); M.rungs(0, AR+.4, 19.0, z-.22, 'z-', .34, .33, .1); [M.rod((.02, 17.4, z), (s*2.6, AR+.05, z+e), .014, 4, 'rail') for s in (1, -1) for e in (-2.4, 2.4)]
    M.lathe([(.3, 19.25), (.3, 19.35), (0, 19.36)], 0, 0, z, 'y', 16, 'grey'); M.rod((0, 19.3, z+.25), (0, 20.3, z+.25), .03, 6, 'grey'); [M.tube([(R*math.cos(2*pi*i/22)*(1 if j else 0), 20.9+R*math.sin(2*pi*i/22), z+.25+R*math.cos(2*pi*i/22)*(0 if j else 1)) for i in range(22)], .025, 5, 'grey', closed=True) for j, R in ((0, .6), (1, .6))]; M.box(.5, .5, .5, .55, AR+.3, z, .04, 'grey')


# ---- her mainmast --------------------------------------------------------------------------------------------------------------------------------
def mainmast(out):
    M = P('Mainmast'); out.append(M); z = MZ; j = 23.0; pole(M, (0, BK, z), (0, 33.3, z), lambda y: lerp(.42, .36, (y-BK)/14) if y < 24 else lerp(.24, .14, (y-24)/9.3)); M.lathe([(.8, BK), (.8, BK+.12), (.5, BK+.4)], 0, 0, z, 'y', 26, 'grey'); M.rungs(0, BK+.4, 23.8, z+.42, 'z+', .36, .33, .1); M.rungs(0, 24.6, 32.8, z-.22, 'z-', .32, .33, .1)
    for s in (1, -1):
        M.tube([(s*3.0, G, -13.75), (s*.3, j, z-.35)], .24, 14, 'grey'); M.lathe([(.55, 0), (.55, .1), (.32, .3)], s*3.0, G, -13.75, 'y', 20, 'grey')
        for t in (.72, .82, .92): a = Vector((3.0, G, -13.75)).lerp(Vector((.3, j, z-.35)), t); M.rod((0, a.y, z), (s*a.x, a.y, a.z), .07, 7, 'grey')
    M.lathe([(.44, j-.5), (.56, j-.3), (.56, j+.5), (.4, j+.7)], 0, 0, z, 'y', 20, 'grey')
    o = [(.6, z-1.5), (1.15, z-.8), (1.2, z+.5), (.8, z+2.6), (.5, z+3.5)]; f = mirror(o); deck_plate(M, f, 24.15, .09, 'dark'); lines_on(M, f+f[:1], 24.15, h=.9, wires=2, every=1.0); M.side([(z-.8, 24.05), (z+3.3, 24.05), (z+3.3, 23.9), (z+.3, 23.2), (z-.5, 23.2)], .04, .25, mat='grey'); M.side([(z-.8, 24.05), (z+3.3, 24.05), (z+3.3, 23.9), (z+.3, 23.2), (z-.5, 23.2)], .04, -.25, mat='grey')
    M.lathe([(.24, 0), (.24, .1), (.14, .18), (.14, .6), (.3, .7), (.46, .95), (.5, 1.3), (.42, 1.65), (.2, 1.85), (0, 1.9)], 0, 24.15, z+2.75, 'y', 22, 'grey')
    yard_on(M, 23.5, z, 4.85, .075); [M.lathe([(.045, 0), (.03, 1.1), (0, 1.12)], s*4.8, 23.5, z, 'y', 7, 'grey') for s in (1, -1)]; yard_on(M, 28.8, z, 4.1, .075); [M.rod((0, 27.7, z), (s*2.3, 28.76, z), .035, 5, 'grey') for s in (1, -1)]; [M.lathe([(.05, -.5), (.06, -.3), (.05, .2), (.02, .24), (.012, 1.1), (0, 1.11)], s*4.1, 28.8, z, 'y', 8, 'grey') for s in (1, -1)]
    M.lathe([(.3, 33.1), (.34, 33.2), (.34, 33.35), (0, 33.36)], 0, 0, z, 'y', 16, 'grey'); M.rod((0, 33.3, z), (0, 36.3, z), .04, 6, 'grey'); [M.cube(1.9, .035, .035, 0, y, z, 'grey') for y in (35.0, 36.1)]; M.tube([(0, 32.4, z-.1), (0, 33.2, z-1.4)], .05, 6, 'grey'); M.tube([(0, 33.2, z-.2), (0, 33.25, z-1.6)], .05, 6, 'grey'); M.lathe([(.035, 33.25), (.03, 35.9), (.25, 36.1), (.28, 36.4), (.2, 36.65), (0, 36.7)], 0, 0, z-1.55, 'y', 14, 'grey')
    M.box(.4, .34, .4, 0, 22.2, z+.55, .05, 'grey'); M.rod((0, 21.9, z+.4), (0, 21.9, z+1.3), .05, 6, 'grey'); M.box(.5, .34, .34, 0, 22.0, z+1.4, .05, 'dark')
    # the boats' boom, its heel on the mast, laid level ahead over them
    a, b = Vector((0, BK+1.9, z+.5)), Vector((0, BK+2.25, 4.6)); M.box(.7, .8, .6, 0, BK+1.8, z+.3, .05, 'grey'); M.tube([a+(b-a)*(i/16) for i in range(17)], .17, 12, 'grey'); [M.ring(.185, .03, *(a+(b-a)*t), 'z', 14, 5, 'grey') for t in (.1, .35, .65, .9)]; [M.rod((q*.1, j-.4, z+.4), (q*.1, b.y+.25, b.z-.2), .016, 4, 'rail') for q in (-1, 1)]; M.beam((0, BK, 4.3), (0, b.y-.15, 4.3), .14, .14, 'grey')
    for s in (1, -1): M.lathe([(.38, 0), (.38, .1), (.25, .2), (.25, .6), (.38, .7), (.38, .8), (0, .82)], s*1.6, BK, z+.2, 'y', 18, 'grey')


# ---- her quarterdeck ---------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    A = P('Quarterdeck'); out.append(A)
    for s in (1, -1):
        for e in (0, .92):                                                                                                                     # a pair of rails down either edge of her to her stern, where her mines were run off
            q = [(s*(ME(z)-1.1-e if z > -88 else lerp(ME(-88)-1.1-e, 1.0+(.46 if e == 0 else -.46), (-88-z)/6.4)), z) for z in [lerp(-58, -94.4, i/44) for i in range(45)]]; A.tube([(a, U(a, max(b, -94.2))+.1, b) for a, b in q], .035, 4, 'dark'); [A.box(.2, .07, .12, a, U(a, max(b, -94.2))+.035, b, .01, 'dark') for a, b in q[::2]]
        for x, z, r, h in ((4.4, -60.4, .34, .8), (3.6, -66.8, .32, .75), (2.4, -71.4, .32, .75), (2.6, -80.0, .3, .7), (1.7, -85.6, .3, .7)): fungo(A, s*x, U(x, z), z, r, h)
        for x, z, w, l in ((4.2, -63.0, .9, 1.3), (2.6, -76.6, .9, 1.2), (2.0, -83.2, .8, 1.0)): hatch(A, s*x, U(x, z), z, w, l)
        hosereel(A, s*3.6, U(3.6, -69.4), -69.4, s*1.4, .38, .58); cable_drum(A, s*1.5, U(1.5, -78.6), -78.6, 0, .5, .8); winch(A, s*1.45, -88.0, .5)
        # her gangway stowed along her edge, the awning's bent rails before her turret
        z0, z1 = -61.6, -70.4; x = lambda z: s*(ME(z)-.35); A.beam((x(z0), U(3, z0)+.55, z0), (x(z1), U(3, z1)+.55, z1), .08, .5, 'grey'); [A.beam((x(z)-s*.3, U(3, z)+.35, z), (x(z)+s*.12, U(3, z)+.35, z), .26, .04, 'dark') for z in [lerp(z0-.2, z1+.2, i/16) for i in range(17)]]; [A.rod((x(z), U(3, z), z), (x(z), U(3, z)+.5, z), .04, 5, 'grey') for z in (z0-.4, z1+.4)]
        for z in (-49.0, -56.4): x_ = ME(z)-.4; b_ = U(x_, z); A.tube([(s*x_, b_, z+1.7), (s*(x_-.05), b_+1.15, z-.1), (s*(x_+.02), b_+.75, z-.9), (s*x_, b_, z-1.7)], .05, 7, 'grey')
        us.paravane(A, s*1.2, U(1.2, -91.6)+.4, -91.6, 0) if False else None
    for z, w, l in ((-68.2, 1.3, 1.7), (-82.6, .9, 1.2), (-86.0, .8, 1.0)): hatch(A, 0, U(0, z), z, w, l)
    K_.lines(A, fr(-47.2), fr(-92.0), 1.7); K_.gear(A, tuple(fr(z) for z in (-50.4, -63.4, -76.8, -89.4)), tuple(fr(z) for z in (-57.4, -81.0)), (), nets=(), rafts=())
    v = U(0, -93.6); A.tube([(0, v, -93.6), (0, v+7.2, -97.0)], .05, 8, 'wood'); A.lathe([(.08, 0), (.08, .1), (0, .14)], 0, v+7.2, -97.0, 'y', 10, 'brass'); [A.rod((q*.5, v, -92.8), (0, v+1.9, -94.5), .026, 5, 'grey') for q in (-1, 1)]


def rigging(out):
    w = P('Rigging'); out.append(w); f, m = 27.55, MZ
    for s in (1, -1):
        for a, b in (((s*3.9, 29.9, f), (s*3.9, 28.8, m)), ((s*2.2, 29.9, f), (s*2.0, 28.8, m)), ((s*4.6, 23.5, m), (s*.1, 18.9, -42.4))):
            A, B = Vector(a), Vector(b); n = 12; w.tube([A+(B-A)*(i/n)-Vector((0, 4*.32*(i/n)*(1-i/n), 0)) for i in range(n+1)], .012, 4, 'rail')
            for t in (.05, .95): c = A+(B-A)*t-Vector((0, 4*.32*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.05, -.22), (.03, -.12), (.05, -.03), (.03, .05), (.05, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
        for x, y, z, X, Y, Z_ in ((.12, 30.4, m+.1, 4.4, BK+.05, m+5.6), (.3, 23.0, m+.2, 4.2, BK+.05, m+8.0), (.12, 28.4, m-.2, 1.2, 17.6, -17.2)): w.rod((s*x, y, z), (s*X, Y, Z_), .015, 4, 'rail')
        for t in (.5, .65, .8, .95): w.rod((s*lerp(2.3, 8.3, t), D1, 30.85), (s*(3.2+1.6*t), ST+.9, 27.6-2*t), .008, 3, 'rail')


PARTS = [underwater, on_side, forecastle, barbettes, gun_seats, house_, bridge, open_bridge, tower, funnels, waist, after_house, mainmast, quarterdeck, rigging]
