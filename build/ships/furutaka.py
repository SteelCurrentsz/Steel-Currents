"""Steel Currents: Naval Battles. The cruiser Furutaka as she was from her rebuilding of 1939 until she
was lost off Cape Esperance in October 1942: six 20.3 cm in three twins, four 12 cm high-angle singles in
their sponsons, two quadruple banks of 61 cm tubes, four twin 25 mm, two twin 13 mm.

Where things stand along her, and how high, is taken off the photograph of her on her trials of June
1939, square off her side, allowing for how far ahead of her middle it was taken and for how far off her
centreline each thing stands; the US Navy's plate of her class of 1943 and a photograph of her sister Kako
from the air, late in 1941, give her plan; one of her in 1941 off her bow the shapes of her bridge. What no
photograph shows is the game's. Metres: x to port, z ahead of her middle, y over her waterline. Her
catapult's girder and her searchlights are the game's own (seaplaneFits.js, shared/lampSeats.js)."""
from ijn import *
from hullform import FT
from furutaka_lines import L, STATIONS, STERN, F0, T0
from marine import windows
from usn_battleship import side
from decks import *
from yukikaze import soft, blower
from matsu import big_cowl, raft, lip, compass_stand
from parts import bilge_keel, rudder
import ijn as jn
import random
import usn

P.port_seg = 14; P.door_seg = 3
CAM = .02
K_ = Deck(L, CAM); MD, ME = K_.MD, K_.ME
fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT; SH_ = L.sheer
def U(x, z): return MD(x, z)
D1, D2, D3, D4, D5, D6, D7 = 8.75, 12.0, 14.1, 16.7, 20.0, 22.1, 24.9                    # the decks of her bridge, from the top of its lowest house to the roof her director stands on
HT, PA, LP, LC, AD, HB_ = 8.1, 9.5, 14.0, 11.6, 11.9, 7.8                               # the house under her funnels; the light guns' platforms; her lamps' platforms, fore pair and middle; her after director's; her after house
TT = [(57.0, 0), (48.4, 10.35), (-54.7, 5.5)]; TT[0] = (57.0, U(0, 57.0)+.95)
SX, SZ = 6.35, (15.2, -5.0); TX, TZ = 6.35, -23.2; SY = 5.5
KINDS = jn.KINDS
SEATS = [('t203er' if i == 1 else 't203e', f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (z, v) in enumerate(TT)]
A25 = [(3.25, PA, -5.6, 1.7), (3.25, PA, -13.9, 1.8)]; A13 = [(1.75, D2, 34.0, .3)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, z in enumerate(SZ): SEATS.append(('s120', f'Twelve_{s}{i+1}', sg*SX, SY+.02, z, sg*pi/2))
    SEATS.append(('tt4j', f'Tubes_{s}', sg*TX, U(TX, TZ)+.1, TZ, pi))
    for i, (x, v, z, a) in enumerate(A25): SEATS.append(('aa25d', f'Twin25_{s}{i+1}', sg*x, v+.03, z, sg*a))
    for i, (x, v, z, a) in enumerate(A13): SEATS.append(('aa13d', f'Twin13_{s}{i+1}', sg*x, v+.03, z, sg*a))

SHEET = {'main': ['t203e', 't203er'], 'sec': ['s120'], 'aa': [
    ('aa25d', '25 mm Type 96 twin', 25, .16, 3000, 'aa25d', (-.17, 1.4), ['Four twin 25 mm, two a side on the platforms abreast her after funnel and her after director.']),
    ('aa13d', '13.2 mm Type 93 twin', 13.2, .12, 1500, 'aa13d', (-.17, 1.45), ['And two twin 13 mm at the fore end of her bridge.'])]}
FIT = dict(seed=80, dense=1.3, bridges=('Bridge', 'Compass_Bridge', 'Upper_Bridge', 'Tower_Top', 'After_Director'))
VIEWS = {'bow': ((-62, 24, 138), (0, 7, 22), 32), 'quarter': ((62, 25, -140), (0, 6, -22), 32), 'port': ((245, 14, 0), (0, 10, 0), 44), 'stbd': ((-245, 14, 0), (0, 10, 0), 44), 'top': ((0, 256, 0), (0, 0, .01), 43),
         'trial': ((-88, 11, 82), (0, 13, 17), 27), 'bridge': ((-23, 21, 58), (0, 15.5, 26), 40), 'bridgeaft': ((23, 27, -2), (0, 15.5, 21), 44), 'towertop': ((-12, 28, 45), (0, 22.5, 26), 36), 'fcsl': ((20, 17, 98), (0, 6, 62), 42), 'waist': ((-30, 19, -2), (0, 8, 10), 48), 'waist2': ((28, 20, -30), (0, 8.5, -6), 48),
         'after': ((-26, 19, -66), (0, 7, -36), 46), 'mast': ((22, 23, -66), (0, 14, -46), 40), 'stern': ((-20, 13, -112), (0, 3, -78), 42), 'under': ((-34, -13, -110), (0, -3.6, -72), 34), 'sponson': ((-24, 9, 26), (-6, 5, 12), 34), 'anchors': ((22, 9, 104), (0, 5.4, 84), 40)}
LAMPS = []


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=34, camber=CAM, across=12, paint=lambda z: 'lino' if -60.5 < z < 64.4 else 'grey'); H.crease = 40; out.append(H); LAMPS.clear()
    for f in (underwater, on_side, forecastle, barbettes, bridge, bridge_wings, compass_bridge, upper_bridge, tower_top, foremast, funnel_house, fore_funnel, after_funnel, lamps, gun_platforms, after_director, waist, boats, after_house, mainmast, quarterdeck, rigging): f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t203e': 34, 't203er': 34, 's120': 34, 'tt4j': 34})


def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K_.screws(K, [q(4.3, -44.0, -3.9, 5.3, -66.0, -3.95, ((-64.4, 2.9, 5.0), (-55.6, 3.8, 5.6)), 5.4), q(2.0, -57.0, -3.95, 2.2, -76.4, -3.75, ((-74.8, .7, 2.9),), 7.0)])
    rudder(K, [(-5.1, -80.2), (-3.4, -79.8), (-2.0, -79.6), (-1.0, -79.7)], [(-5.1, -85.4), (-3.0, -86.0), (-1.0, -85.9)], .5); K.lathe([(.34, -1.6), (.34, -.3)], 0, 0, -81.6, 'y', 20, 'hull')
    bilge_keel(K, L, -30, 28, y=lambda z: -4.2+.5*((z-1)/30)**2, d=.7)


# ---- on her side ----------------------------------------------------------------------------------------------
def scuttle(F, sg, z, v, r=.15):
    x = L.half(z, v); dz = L.half(z+.2, v)-L.half(z-.2, v); dy = L.half(z, v+.15)-L.half(z, v-.15); F.push(T(sg*x, v, z) @ RY(sg*(pi/2-math.atan2(dz, .4))) @ RX(math.atan2(dy, .3))); F.port(0, 0, 0, 'z+', r); F.pop()


def strake(F, sg, z0, z1, v, r=.05, n=60, out=.0, mat='grey'): F.tube([(sg*(L.half(z, v(z) if callable(v) else v)+out), v(z) if callable(v) else v, z) for z in [lerp(z0, z1, i/n) for i in range(n+1)]], r, 6, mat)


def one_anchor(F, sg, z, v, size=1.0):
    x = L.half(z, v); a = math.atan2(L.half(z-.5, v)-L.half(z+.5, v), 1.0); b = math.atan2(L.half(z, v+.4)-L.half(z, v-.4), .8)
    with F.at(T(sg*(x+.03), v, z) @ RY(sg*(pi/2-a)) @ RX(b)):
        F.lathe([(.74, -.1), (.8, .05), (.72, .17), (.5, .13), (.42, -.1)], 0, .85, 0, 'z', 30, 'grey'); F.lathe([(.48, .08), (0, .07)], 0, .85, 0, 'z', 20, 'black'); F.plate(soft([(-1.0, .5), (1.0, .5), (.95, -1.0), (.55, -1.9), (-.55, -1.9), (-.95, -1.0)]), .03, m=T(0, 0, .0), c=.0, mat='grey')
        with F.at(T(0, 0, .02) @ Matrix.Scale(size, 4)):
            F.beam((0, .85, .16), (0, -1.0, .32), .22, .22, 'grey'); F.side(soft([(.08, -1.4), (.54, -1.34), (.6, -1.0), (.1, -.86)], 1), 1.4, 0, mat='grey')
            for q in (-1, 1): F.plate(soft([(-.26, 0), (.26, 0), (.22, .8), (0, 1.3), (-.22, .8)], 1)[::1], .12, m=T(q*.52, -1.14, .4) @ RZ(-q*.14) @ RX(.14), c=.012, mat='grey')


def sponson(F, sg, x, z, y, R, v0):
    """The round shelf that carries a 12 cm out over her side: its underside drawn in to her plating like half a cone."""
    N = 26; A_ = [lerp(-pi*.62, pi*.62, i/N) for i in range(N+1)]; rim = [(x+R*math.cos(a), z+R*math.sin(a)) for a in A_]; G = []
    for t in [i/9 for i in range(10)]:
        v = lerp(y-.32, v0, t); row = []
        for a, (rx, rz) in zip(A_, rim):
            qz = z+(rz-z)*(1-t)**.9; hx = L.half(qz, v)-.05; row.append((sg*max(hx, lerp(rx, hx, t**1.1)), v, qz))
        G.append(row)
    V = [p for g in G for p in g]; M_ = N+1; f = [(j*M_+i, j*M_+i+1, (j+1)*M_+i+1, (j+1)*M_+i) for j in range(9) for i in range(N)]; F.add(V, f if sg > 0 else [q[::-1] for q in f], 'grey'); [F.tube(g[4:-4], .02, 4, 'grey') for g in G[2:8:2]]
    [F.tube([(p[0]+sg*.012, p[1], p[2]) for p in (G[j][i] for j in range(10))], .02, 4, 'grey') for i in (4, 9, 13, 17, 22)]


def on_side(out):
    F = P('Hull_Fittings'); out.append(F); sh = SH_
    F.tube([(0, h, z+.02) for h, z in [(v-T0, F0-L.stem(v/FT)) for v in [lerp(2.6, 14.6, i/26) for i in range(27)]]], .065, 8, 'hull')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.014), sh(z)+.014, z) for z in [lerp(-91.6, 92.2, i/130) for i in range(131)]], .05, 6, 'grey')
        strake(F, sg, -88, 90.0, lambda z: sh(z)-.9, .045, 110); strake(F, sg, -80, 86, lambda z: .95+max(0, z-40)*.014, .028, 90); strake(F, sg, -56, 70, lambda z: 2.7+.012*max(0, z-20), .028, 80); strake(F, sg, 62, 90, lambda z: sh(z)-2.4, .03, 34)
        for i in range(44):
            z = -84+3.95*i; t = sh(z); F.tube([(sg*(L.half(z, v)+.004), v, z) for v in [lerp(.14, t-.05, k/7) for k in range(8)]], .018, 5, 'grey')
        near = lambda z: any(abs(z-q) < 3.0 for q in SZ)
        for i in range(58):
            z = -66+2.6*i
            if i % 7 != 5 and not near(z) and not 78 < z < 85.5: scuttle(F, sg, z, sh(z)-1.25)
        for i in range(56):
            z = -62+2.35*i
            if i % 6 != 4 and not near(z) and not -22 < z < 26: scuttle(F, sg, z, sh(z)-3.3+.1*(z > 60))
        for z in (78, 70.5, 62, 53.5, 44, 36, 27, 8, -11.5, -19, -28.6, -37, -46, -57, -66, -74):                      # her scuppers' pipes
            t = sh(z); F.tube([(sg*(L.half(z, t-.6)-.05), t-.6, z)]+[(sg*(L.half(z, v)+.055), v, z) for v in [lerp(t-.7, 1.0, k/7) for k in range(8)]], .048, 6, 'grey')
        for z in (66.4, 33.4, 3.6, -30.8, -61.6):
            v = 1.0; h1 = sh(z)-.35
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.13), v, z-.2), (sg*(x+.13), v, z+.2), (sg*(x-.02), v, z+.2)], .015, 4, 'rail'); v += .36
        one_anchor(F, sg, 82.2, 5.6, .95)
        for z in SZ: sponson(F, sg, SX, z, SY, 2.96, 1.55)
        for e in (0, .075, .15): strake(F, sg, -76, 74, lambda z, e=e: sh(z)-.42-e, .024, 120, .03)                       # the coils that hide her from mines, in their clips
        for i in range(38): z = -74+3.95*i; x = L.half(z, sh(z)-.5); F.box(.05, .3, .1, sg*(x+.05), sh(z)-.5, z, .01, 'grey')
        o = lambda a: (sg*(L.half(-65.6+3.4*math.cos(a), .9)+1.35*max(0, math.sin(a))**.8), .9, -65.6+3.4*math.cos(a)); F.tube([o(lerp(.02, pi-.02, i/18)) for i in range(19)], .075, 8, 'grey')
        for a in (.45, .95, 1.57, 2.2, 2.7): x, v, z = o(a); F.rod((x, v, z), (sg*(L.half(z, v)-.05), v, lerp(z, -65.6, .2)), .05, 6, 'grey'); F.rod((x, v, z), (sg*(L.half(z, v+1.2)-.05), v+1.2, lerp(z, -65.6, .2)), .04, 6, 'grey')
    for q in (-1.5, 0, 1.5):
        z = F0-L.stern((2.6+T0)/FT)
        if q: z = min((z+.02*k for k in range(1, 300)), key=lambda c: abs(L.half(c, 2.6)-abs(q))); a = math.atan2(L.half(z+.15, 2.6)-L.half(z-.15, 2.6), .3)
        F.push(T(q, 2.6, z) @ RY(pi if not q else (pi/2+a if q > 0 else -pi/2-a))); F.port(0, 0, 0, 'z+', .14); F.pop()


# ---- her forecastle ------------------------------------------------------------------------------------------------------------------------
def seams(F, z0, z1, n):
    for z in [lerp(z0, z1, i/n) for i in range(n+1)]: w = ME(z)-.28; F.tube([(x, U(x, z)+.005, z) for x in [lerp(-w, w, k/8) for k in range(9)]], .017, 4, 'brass')
    for sg in (1, -1): F.tube([(sg*(ME(z)-.28), U(ME(z)-.28, z)+.005, z) for z in [lerp(z0, z1, i/(2*n)) for i in range(2*n+1)]], .017, 4, 'brass')


def forecastle(out):
    F = P('Forecastle'); out.append(F); seams(F, 14.0, 64.2, 27)
    for sg in (1, -1):
        zh, xh, zc, xc = 84.2, sg*1.35, 76.6, sg*1.35; n = 18; f = lambda t: (lerp(xh, xc, t), lerp(zh, zc+.9, t)); F.cable([(f(i/n)[0], U(*f(i/n))+.12, f(i/n)[1]) for i in range(n+1)]+[(xc, U(xc, zc)+.44, zc+.5)], .072)
        F.lathe([(.56, 0), (.56, .14), (.4, .26), (.28, .26), (.28, .02), (0, .02)], xh, U(xh, zh), zh+.05, 'y', 24, 'grey')
        for t in (.3, .62): x, z = f(t); F.box(.46, .28, .85, x, U(x, z)+.17, z, .04, 'grey'); F.beam((x, U(x, z)+.28, z), (x, U(x, z)+.62, z-.36), .07, .07, 'dark')
        x, z = xc, zc; v = U(x, z); F.lathe([(.86, -.04), (.86, .08), (.7, .14), (.54, .28), (.42, .42), (.4, .84), (.46, 1.04), (.62, 1.14), (.62, 1.27), (.48, 1.36), (0, 1.4)], x, v, z, 'y', 32, 'grey'); [F.beam((x+.42*math.cos(a), v+.4, z+.42*math.sin(a)), (x+.49*math.cos(a), v+1.02, z+.49*math.sin(a)), .07, .07, 'grey') for a in [2*pi*i/9 for i in range(9)]]
        F.lathe([(.11, 0), (.09, .74), (0, .75)], x+sg*1.15, U(x, z-1), z-1.2, 'y', 10, 'grey'); F.handwheel(.24, x+sg*1.15, U(x, z-1)+.8, z-1.2, ax='y', mat='dark', knob=False); F.lathe([(.46, 0), (.46, .1), (.3, .18), (.26, .66), (.38, .78), (.38, .88), (0, .94)], sg*2.9, U(2.9, 73.4), 73.4, 'y', 22, 'grey')
        for z, w, r, hh in ((86.0, 1.9, .24, .72), (80.0, 3.0, .28, .82), (74.6, 4.4, .3, .88), (69.0, 4.0, .32, .95), (66.2, 5.4, .3, .86), (63.0, 3.9, .32, .95), (52.8, 5.8, .3, .9), (43.6, 6.2, .34, 1.0), (41.0, 4.6, .32, .95), (37.6, 6.0, .3, .9), (88.8, 1.0, .2, .62), (71.6, 1.6, .28, .8)): mushroom(F, sg*w, U(w, z), z, r, hh)
        cowl(F, sg*3.0, U(3.0, 41.6), 41.4, 0, .3, 1.5); cowl(F, sg*4.4, U(4.4, 63.9), 60.9, 0, .28, 1.4); hosereel(F, sg*4.4, U(4.4, 39.6), 39.4, sg*pi/2, .4, .62); hosereel(F, sg*3.3, U(3.3, 70.6), 70.4, sg*.4, .36, .56)
        for x, z, w, l in ((2.4, 80.6, .85, 1.15), (3.4, 67.6, .85, 1.2), (5.4, 46.0, .85, 1.2), (3.6, 36.6, .85, 1.2)): hatch(F, sg*x, U(x, z), z, w, l)
        F.locker(sg*5.2, U(5.2, 40.9)-.01, 41.4, 1.5, .8, .6, sg*pi/2, 'grey'); valve(F, sg*2.1, U(2.1, 65.4)+.6, 65.7, 0, .12, .1, .6); F.box(1.8, 1.3, .9, sg*5.3, U(5.3, 37.2)+.65, 34.6 if False else 39.0, .05, 'grey') if sg > 0 else None
        # the breakwater: a V of plate across her deck, stayed from behind
        q = [(0, 66.0), (2.6, 65.1), (5.0, 64.3), (5.95, 63.8)]; w = side(q, sg); F.wall(w, lambda a, b: U(a, b)-.04, lambda a, b: U(a, b)+1.05-.05*abs(a), .05); F.tube([(a, U(a, b)+1.05-.05*abs(a), b) for a, b in w], .04, 6, 'grey')
        for x in (1.0, 2.3, 3.6, 4.9): zb_ = 66.0-.35*x; F.side([(zb_-.03, U(x, zb_)-.03), (zb_-.03, U(x, zb_)+.9-.05*x), (zb_-.85, U(x, zb_)-.03)], .04, sg*x, mat='grey')
        for z in (86.6, 78.0, 68.0, 50.0, 36.0): e = ME(z); a = math.atan2(ME(z-.4)-ME(z+.4), .8); chock(F, sg*(e-.22), U(e-.2, z), z, -sg*a, .95, .38)
        for z in (84.6, 75.4, 60.0, 46.4): e = ME(z); a = math.atan2(ME(z-.4)-ME(z+.4), .8); bitt(F, sg*(e-.85), U(e-.8, z), z, -sg*a, .15, .54, .78)
        us.paravane(F, sg*5.6, U(5.6, 53.6)+.44, 54.6, 0); [F.box(.12, .9, .1, sg*(ME(z)-1.1), U(6, z)+.45, z, .02, 'grey') for z in (56.4, 57.6)]
    hatch(F, 0, U(0, 82.4), 82.4, .8, 1.1); hatch(F, 0, U(0, 70.0), 69.2, .9, 1.3); hatch(F, 0, U(0, 88.0), 87.8, .65, .85)
    K_.lines(F, fr(91.4), fr(28.4), 1.6, h=1.0)
    z = 91.9; v = SH_(z)+.02; s_ = 1.15                                                  # the bull ring in the head of her stem, her jackstaff over it
    q = lambda w, zz, yy, h: [(w*s_*math.cos(t)*(1 if math.sin(t) > 0 else .9), yy+h*s_*math.sin(t), zz) for t in [2*pi*k/18 for k in range(18)]]; rings_(F, [q(.2, z+.66, v-.02, .12), q(.34, z+.52, v-.06, .2), q(.46, z+.12, v-.07, .24), q(.54, z-.5, v-.1, .22), q(.58, z-1.4, v-.14, .16)]); F.add(q(.2, z+.66, v-.02, .12), [tuple(range(18))[::-1]], 'grey')
    F.tube([(-.48*math.cos(a), v+.08+.6*math.sin(a)**.8, z+.24) for a in [pi*k/18 for k in range(19)]], .15, 11, 'grey'); [F.tube([(e*.48, v+.36, z+.2), (e*.5, v+.28, z-.22), (e*.54, v+.02, z-.95)], .12, 9, 'grey') for e in (-1, 1)]
    F.tube([(.3, v+.02, z-.6), (.3, v+3.6, z-.45), (.3, v+5.6, z-.2)], .045, 8, 'grey'); F.lathe([(.09, 0), (.09, .06), (0, .14)], .3, v+5.6, z-.2, 'y', 10, 'grey'); [F.rod((.3+e*.5, U(.4, z-1.9), z-1.9), (.3, v+3.2, z-.47), .03, 6, 'grey') for e in (-1, 1)]


def barbettes(out):
    F = P('Barbettes'); out.append(F)
    for i, (z, y1) in enumerate(TT):
        r = 2.86 if i != 1 else 2.8; y0 = U(0, z); F.lathe([(r, y0-.6), (r, y1-.4), (r+.12, y1-.3), (r+.12, y1-.1), (r-.1, y1), (0, y1)], 0, 0, z, 'y', 72, 'grey'); F.ring(r+.02, .045, 0, y0+.04, z, 'y', 72, 5, 'grey')
        if i == 1:
            [F.ring(r+.015, .035, 0, v, z, 'y', 72, 5, 'grey') for v in (7.6, 9.1)]; [F.beam(((r+.004)*math.sin(a), y0, z+(r+.004)*math.cos(a)), ((r+.004)*math.sin(a), y1-.42, z+(r+.004)*math.cos(a)), .16, .02, 'grey') for a in [2*pi*(k+.5)/10 for k in range(10)]]
            for a in (1.9, -1.9): F.push(T(0, 0, z) @ RY(a)); F.rungs(0, y0+.3, y1-.5, r+.0, 'z+', .42, .34, .11); F.pop()
            # the ready-use house behind its foot, its men's shelter; the great cowls either side
            o = [(1.9, 42.6), (2.1, 42.9), (2.1, 46.4)]; F.prism(mirror(o), lambda a, b: U(a, b)-.05, 8.3, 'grey', top=False, bottom=False); deck_plate(F, lip(mirror(o)), 8.35, .08, 'grey'); doors(F, o[1], o[2], U(2, 44)+.08, (.25,), .68, 1.55); ports(F, o[1], o[2], 7.6, (.55, .8), .15); F.push(T(0, U(0, 42.6)+.08, 42.6) @ RY(pi)); F.door(0, 0, 0, 'z+', .7, 1.55); F.pop(); lines_on(F, [(2.05, 45.6), (2.05, 42.95), (1.85, 42.65), (-1.85, 42.65), (-2.05, 42.95), (-2.05, 45.6)], 8.35, h=.95, every=1.2)
            [F.locker(s*1.2, 8.35, 43.6, 1.1, .7, .5, 0, 'grey') for s in (1, -1)]
        else: [F.beam(((r+.004)*math.sin(a), y0-.1, z+(r+.004)*math.cos(a)), ((r+.004)*math.sin(a), y1-.42, z+(r+.004)*math.cos(a)), .16, .02, 'grey') for a in [2*pi*(k+.5)/12 for k in range(12)]]


# ---- her bridge ---------------------------------------------------------------------------------------------------------------------------
OA = [(4.0, 17.4), (4.4, 17.8), (4.4, 28.6), (3.8, 31.6), (2.7, 33.7), (1.5, 34.8)]
OB = [(3.7, 17.8), (4.0, 18.2), (4.0, 27.8), (3.4, 30.8), (2.4, 32.7), (1.3, 33.6)]
PB = [(3.9, 26.0), (4.4, 27.8), (3.9, 31.0), (3.15, 33.2), (2.75, 34.9), (2.1, 35.7), (.9, 35.95)]                                                         # the light guns' platform, run out before it on knees
OC = [(3.1, 18.8), (3.4, 19.2), (3.4, 28.2), (2.9, 30.8), (1.9, 32.6), (.9, 33.4)]
PC = [(3.2, 24.6), (3.9, 25.0), (3.9, 28.6), (3.4, 31.6), (2.4, 33.8), (1.1, 34.8)]
OD = [(2.5, 20.3), (2.8, 20.7), (2.8, 27.6), (2.3, 29.6), (1.2, 30.8)]
zk = lambda o, k, z0=26: [(x*k, z0+(z-z0)*k) for x, z in o]


def tier(B, o, y0, y1, rng, sc=(), busy={}, dr={}, bands=(.5,), gear=(1, 2)):
    """One storey of her bridge: its walls, the seams round it, scuttles (height, step), doors by wall."""
    B.prism(mirror(o), y0, y1, 'grey', top=False, bottom=False); b = (lambda x, z: y0(x, z)+.05) if callable(y0) else y0
    [B.tube([(x*1.003, v, 26+(z-26)*1.003) for x, z in mirror(o)], .024, 5, 'grey', closed=True) for v in [lerp(b if not callable(b) else b(0, 26), y1, t) for t in bands]+[y1-.06]]
    B.tube([(x*1.003, b(x, z)+.02 if callable(b) else b+.04, 26+(z-26)*1.003) for x, z in mirror(o)], .04, 5, 'grey', closed=True); yb = b if not callable(b) else b(3, 26)
    for i, ts in dr.items(): doors(B, o[i], o[i+1], yb+.12, ts, .68, 1.6)
    for v, step in sc:
        for i in range(1, len(o)-1): lit(B, o[i], o[i+1], v, step, .16, skip=busy.get((i, v), ()))
    for i in gear: wall_gear(B, o[i], o[i+1], yb+.12, y1-.15, [(t, .06) for t in dr.get(i, ())], rng)
    for i in range(1, len(o)-1):
        x, z, w = wallspot(o[i], o[i+1], .5); [B.beam((s*x*1.003, (yb if i < 2 else yb-.0)+.05, 26+(z-26)*1.003), (s*x*1.003, y1-.08, 26+(z-26)*1.003), .1, .02, 'grey') for s in (1, -1)]


def bridge(out):
    B = P('Bridge'); out.append(B); rng = random.Random(5); y0 = U(4.4, 24)
    tier(B, OA, lambda a, b: U(a, b)-.05, D1, rng, sc=((7.7, 1.75),), busy={(1, 7.7): (0, 3)}, dr={1: (.05, .5, .93)}); deck_plate(B, lip(mirror(OA)), D1, .1, 'lino')
    tier(B, OB, D1-.02, D2-.05, rng, sc=((10.9, 1.7),), dr={1: (.12, .62)}, bands=(.33, .66)); tier(B, OC, D2-.02, D3-.05, rng, sc=((13.25, 1.6),), dr={1: (.2, .75)}, gear=(1,)); tier(B, OD, D3-.02, D4-.05, rng, sc=((15.6, 1.35),), dr={1: (.3,)}, gear=(1,))
    # the platform her light guns stand on, out before her on knees and two long struts; the deck over it with its screen
    deck_plate(B, mirror([(3.78, 17.7), (4.1, 18.1)]+PB[1:]), D2, .1, 'lino'); f = whole(PB); shield(B, f, D2-.1, D2+1.0, every=1.1); plated(B, f, D2-.05, D2+.94, 1.4); B.loft([[(x*.985, D2-.11, 28+(z-28)*.985) for x, z in mirror(PB)], [(x*.86, D2-1.15, 28+(z-28)*.8) for x, z in mirror(PB)]], 'grey', caps=False)
    [B.beam((s*1.5, D1+1.2, 33.3), (s*1.9, D2-.2, 35.5), .12, .16, 'grey') for s in (1, -1)]; [B.lathe([(.8, 0), (.8, .05), (.72, .07)], s*A13[0][0], D2-.01, A13[0][2], 'y', 28, 'grey') for s in (1, -1)]
    deck_plate(B, lip(mirror(OC)), D3-.03, .06, 'lino'); deck_plate(B, mirror(PC), D3, .1, 'lino'); f = whole(PC); shield(B, f, D3-.1, D3+1.05, every=1.1); plated(B, f, D3-.05, D3+.99, 1.4); scoop(B, PC[1:], D3-.1, .8, 1.5, lambda x, z: (x*.86, 27+(z-27)*.92)); deck_plate(B, lip(mirror(OD)), D4-.02, .08, 'grey')
    for s in (1, -1):
        for x, z, a in ((2.4, 33.2, .5), (3.4, 30.6, 1.1)): glasses(B, s*x, D3, z, s*a)
        rf15(B, s*1.55, D3, 32.4, s*.5, 1.6); B.locker(s*3.3, D3, 27.3, 1.0, .7, .45, s*pi/2, 'grey'); voicepipes(B, s*.7, D3, 33.9, 0, 3, 1.05); B.locker(s*2.9, D2, 31.4, 1.0, .7, .45, s*.9, 'grey'); ready_box(B, s*2.5, D2, 32.6, .8, .6, .45, s*1.0); glasses(B, s*3.6, D2, 29.6, s*1.4); raft(B, s*4.44, y0+.3, 23.1, s*pi/2, 2.1, 1.5)
        for x, z, d in ((4.43, 19.6, .4), (4.43, 26.2, .35)): B.tube([(s*x, y0, z), (s*x, D1-.2, z)], .06, 7, 'grey'); hosecoil(B, s*x, y0+1.5, z+d*1.6, s*pi/2)
        for k in range(4): B.tube([(s*4.05, D1+.05, 26.4+.14*k), (s*4.05, D2-.35-.1*k, 26.4+.14*k), (s*4.05, D2-.28-.1*k, 22.0)], .034, 6, 'grey')
        B.rungs(s*4.42, y0+.3, D1-.1, 28.0, 'x+' if s > 0 else 'x-', .42, .34, .11); ladderway(B, s*3.1, 16.0 if False else 15.7, HT, 17.3, D1, .62) if False else None
    B.push(T(0, U(0, 34.8)+.1, 34.8)); B.door(0, 0, 0, 'z+', .7, 1.6); [B.port(q*.95, 1.95, 0, 'z+', .15) for q in (-1, 1)]; B.pop(); B.push(T(0, D1+.1, 33.6)); [B.port(q*.7, 2.1, 0, 'z+', .15) for q in (-1, 0, 1)]; B.pop(); [B.locker(s*.95, D1, 34.1, .9, .7, .4, 0, 'grey') for s in (1, -1)]
    lines_on(B, whole([(4.35, 27.4), (4.35, 28.6), (3.75, 31.5), (2.65, 33.6), (1.45, 34.72)]), D1, h=.95, every=1.4)


WG = [(3.9, 17.9), (6.6, 18.6), (7.0, 19.3), (7.0, 20.6), (5.6, 27.0), (4.9, 28.2), (4.3, 28.4)]


def bridge_wings(out):
    """The gallery round her second storey, spread wide at its after end for her signalmen; the tubs of her high-angle rangefinders on their cones at either side."""
    B = P('Bridge_Wings'); out.append(B)
    for s in (1, -1):
        q = side(WG, s); deck_plate(B, q+([(3.9*s, 28.4), (3.9*s, 17.9)] if False else []), D2+.004, .1, 'lino'); w = side(WG[0:1]+WG[1:], s); shield(B, w, D2-.1, D2+1.05, every=1.2); plated(B, w, D2-.05, D2+.99, 1.5)
        for z, x in ((18.8, 6.7), (20.4, 6.9), (22.4, 6.4), (26.2, 5.6)): bracket(B, (s*3.95, z), (s*x, z), D2-.1, 1.5, .06)
        for x, z in ((6.5, 19.0), (6.4, 21.4)): B.tube([(s*x, U(x, z)-.02, z), (s*x, D2-.12, z)], .11, 10, 'grey'); B.lathe([(.26, 0), (.26, .05), (.15, .14)], s*x, U(x, z), z, 'y', 14, 'grey')
        B.rod((s*6.48, U(6.4, 19)+.3, 19.0), (s*6.42, D2-.4, 21.4), .04, 6, 'grey'); B.rod((s*6.42, U(6.4, 21)+.3, 21.4), (s*6.48, D2-.4, 19.0), .04, 6, 'grey')
        lamp60(B, s*6.1, D2, 19.6, s*1.7); glasses(B, s*5.0, D2, 18.6, s*2.6); glasses(B, s*5.2, D2, 27.2, s*1.1); glasses(B, s*5.6, D2, 26.0, s*1.4)
        for i in range(2):                                                               # her flag lockers, a pigeonhole to a flag
            z = 19.5+1.35*i; B.box(.42, 1.0, 1.25, s*4.3, D2+.55, z, .03, 'grey'); [B.cube(.02, .17, .16, s*4.52, D2+.25+.21*j, z-.45+.18*k, 'dark') for j in range(4) for k in range(6)]
        B.push(T(s*7.04, D2+.45, 20.0) @ RY(s*pi/2)); B.ring(.31, .075, 0, 0, .05, 'z', 26, 8, 'white'); [B.box(.17, .06, .17, .31*math.cos(a), .31*math.sin(a), .05, .02, 'dark', RZ(a+pi/2)) for a in (.8, 2.37, 3.94, 5.5)]; B.pop()
        # the tub
        x, z = s*5.0, 23.9; B.lathe([(0, 10.62), (.5, 10.66), (.95, 10.86), (1.28, 11.2), (1.46, 11.65), (1.5, 12.1), (1.5, 15.5), (1.56, 15.55), (1.56, 15.68), (0, 15.68)], x, 0, z, 'y', 40, 'grey'); [B.ring(1.515, .024, x, v, z, 'y', 40, 5, 'grey') for v in (12.15, 13.6, 14.9)]; [B.beam((x+1.503*math.sin(a), 12.1, z+1.503*math.cos(a)), (x+1.503*math.sin(a), 15.5, z+1.503*math.cos(a)), .1, .015, 'grey') for a in [2*pi*k/8 for k in range(8)]]
        f = ring_of(x, z, 1.5, 0, 2*pi, 28)[:-1]; shield(B, f, 15.6, 16.55, closed=True, every=1.0); arm_rf(B, x, 16.95, z, 4.6, .2, s*.9); B.lathe([(.5, 0), (.5, .08), (.3, .16), (.24, .95), (0, .95)], x, 15.68, z, 'y', 20, 'grey'); B.beam((s*3.4, 13.2, z), (x-s*1.4, 13.2, z), 1.3, .1, 'grey'); [B.beam((s*3.38, D3-2.6, z+e), (x-s*.7, 11.0, z+e*.7), .1, .14, 'grey') for e in (-.7, .7)]
        x1, z1 = s*4.75, 28.1; B.lathe([(0, 11.0), (.5, 11.05), (.95, 11.3), (1.2, 11.75), (1.24, 12.1), (1.24, 13.3), (1.29, 13.33), (1.29, 13.42), (0, 13.42)], x1, 0, z1, 'y', 36, 'grey'); [B.ring(1.255, .022, x1, v, z1, 'y', 36, 5, 'grey') for v in (12.1, 12.8)]; f = ring_of(x1, z1, 1.22, 0, 2*pi, 24)[:-1]; shield(B, f, 13.36, 14.2, closed=True, every=1.0); sight95(B, x1, 13.42, z1, s*.8); [B.beam((s*3.9, 11.2, z1+e), (x1-s*.5, 11.4, z1+e*.7), .09, .12, 'grey') for e in (-.6, .6)]
        for a in (s*.7, s*2.2): B.push(T(x, 0, z) @ RY(a)); B.port(0, 14.3, 1.5, 'z+', .15); B.pop()
        B.push(T(x, 0, z) @ RY(s*2.75)); B.rungs(0, D2+.3, 15.6, 1.5, 'z+', .4, .34, .11); B.pop()


OE = [(3.05, 25.1), (3.45, 25.5), (3.45, 29.4), (2.95, 31.0), (1.85, 32.1), (.7, 32.35)]
PE = [(2.4, 19.7), (3.7, 20.1), (4.15, 21.2), (4.15, 24.2), (3.5, 25.2)]                                                                                    # the open wings abaft it


def compass_bridge(out):
    """Her compass bridge: a faceted box of plate with its row of windows right under the roof, open aft on to wings with glasses and lamps."""
    B = P('Compass_Bridge'); out.append(B); o = mirror(OE); B.prism(o, D4-.02, D5-.16, 'grey', top=False, bottom=False); deck_plate(B, mirror([(2.4, 19.7), (3.7, 20.1), (4.15, 21.2), (4.15, 24.2), (3.6, 25.4)]+[(x+.06, z+.05) for x, z in OE[2:]]), D4, .1, 'lino'); f = whole(OE[1:])
    windows(B, f, D4+2.42, .66, .54, .68, .14); [B.tube([(x*1.004, v, 28+(z-28)*1.004) for x, z in f], r, 5, 'grey') for v, r in ((D4+2.22, .045), (D4+.06, .045), (D4+1.1, .022))]; plated(B, f, D4+.1, D4+2.15, 1.3)
    B.loft([[(x*.99, D4-.1, 27+(z-27)*.99) for x, z in mirror(OE)], [(x*.84, D4-1.0, 27+(z-27)*.72) for x, z in mirror(OE)]], 'grey', caps=False)
    B.push(T(0, D4+.05, 25.1) @ RY(pi)); [B.door(q*1.5, 0, 0, 'z+', .72, 1.75) for q in (-1, 1)]; [B.port(q*.45, 1.75, 0, 'z+', .16) for q in (-1, 1)]; B.box(.6, .9, .22, 0, .75, .1, .03, 'grey'); B.pop()
    # its roof, out over the wings, its edge turned down
    R_ = [(2.3, 21.6), (3.5, 21.8), (4.0, 22.4), (4.0, 24.8), (3.75, 25.6), (3.75, 29.5), (3.2, 31.25), (2.05, 32.42), (.8, 32.7)]; k_ = lambda k, y: [(x*k, y, 26.5+(z-26.5)*k) for x, z in mirror(R_)]
    rings_(B, [k_(*q)[::-1] for q in ((.985, D5-.24), (1, D5-.2), (1, D5-.05), (.99, D5))]); B.prism([(x, z) for x, _, z in k_(.985, 0)], D5-.26, D5-.235, 'grey', top=False); B.tube(k_(1.002, D5-.12), .032, 5, 'grey', closed=True)
    for s in (1, -1):
        w = side(PE, s); shield(B, w, D4-.1, D4+1.15, every=1.1); plated(B, w, D4-.05, D4+1.09, 1.3); [bracket(B, (s*2.75, z), (s*4.05, z), D4-.1, .9, .05) for z in (20.9, 22.4, 24.0)]
        for x, z in ((3.85, 22.6), (3.85, 24.4)): B.tube([(s*x, D4, z), (s*x, D5-.22, z)], .055, 8, 'grey')
        glasses(B, s*3.6, D4, 23.6, s*1.3, .09); glasses(B, s*3.6, D4, 22.3, s*1.7, .09); lamp60(B, s*3.3, D4, 21.0, s*2.0); voicepipes(B, s*2.9, D4, 24.7, s*pi/2, 3, 1.1); B.locker(s*2.7, D4, 20.5, .9, .6, .4, 0, 'grey')
        B.beam((s*3.5, D4-1.5, 27.2), (s*3.5, D4-1.5, 28.7), .6, .06, 'grey') if False else None; B.lathe([(.17, 0), (.2, .05), (.2, .38), (.13, .46), (0, .48)], s*3.75, D4+.2, 26.4, 'y', 16, 'grey'); B.lathe([(.206, .09), (.206, .33)], s*3.75, D4+.2, 26.4, 'y', 16, 'glass'); B.beam((s*3.4, D4+.16, 26.4), (s*3.98, D4+.16, 26.4), .5, .05, 'grey'); B.cube(.03, .5, 1.1, s*3.52, D4+.45, 26.8, 'black')
    # the trunk of the tower abaft the bridge, up from her lower decks to her fire control top
    B.lathe([(1.5, D4-.05), (1.5, D6-.5), (1.56, D6-.46), (1.56, D6-.36), (0, D6-.3)], 0, 0, 23.6, 'y', 38, 'grey'); [B.ring(1.515, .026, 0, v, 23.6, 'y', 38, 5, 'grey') for v in (D4+.06, 18.4, 21.0)]; B.push(T(0, D4+.08, 23.6) @ RY(pi)); B.door(0, 0, 1.48, 'z+', .64, 1.6); B.rungs(.8, .3, 3.0, 1.27, 'z+', .38, .33, .11); B.pop(); [(B.push(T(0, 0, 23.6) @ RY(a)), B.port(0, 18.6, 1.5, 'z+', .15), B.pop()) for a in (1.9, -1.9)]


PF = [(1.7, 22.2), (2.9, 22.7), (3.1, 23.6), (3.1, 27.6), (2.5, 29.1), (1.2, 29.85)]
O6 = [(1.5, 22.3), (2.35, 22.8), (2.7, 23.8), (2.7, 26.4), (2.2, 27.7), (1.1, 28.4)]


def upper_bridge(out):
    """The open bridge on the roof, its screen and its sights; over it the lookouts' gallery that flares from her tower, glazed all round."""
    B = P('Upper_Bridge'); out.append(B); f = whole(PF); shield(B, f, D5-.02, D5+1.2, every=1.0); plated(B, f, D5+.02, D5+1.14, 1.2); deck_plate(B, mirror(PF), D5+.03, .04, 'lino'); lines_on(B, [(1.7, 22.2), (-1.7, 22.2)], D5+.03, h=1.0, every=1.1); q = whole([(x*1.09, 25.5+(z-25.5)*1.07) for x, z in PF[2:]]); [B.beam((a[0]/1.09, D5+1.16, 25.5+(a[1]-25.5)/1.07), (a[0]*1.02, D5+1.42, a[1]), .5, .03, 'grey') for a in q]
    for s in (1, -1):
        for x, z, a in ((2.55, 24.4, 1.6), (2.6, 26.0, 1.4), (2.3, 27.9, .8)): glasses(B, s*x, D5+.03, z, s*a, .09)
        voicepipes(B, s*.5, D5+.03, 29.2, 0, 2, 1.05); B.locker(s*2.4, D5+.03, 23.2, .8, .6, .4, s*2.4, 'grey'); B.tube([(s*1.9, D5, 29.0), (s*1.95, D5+3.2, 29.2)], .03, 6, 'grey'); B.lathe([(.05, 0), (.07, .05), (.05, .1), (.07, .15), (0, .2)], s*1.9, D5+1.2, 29.0, 'y', 8, 'dark')
        q = [(3.9, 22.5), (3.9, 24.8), (3.65, 25.6), (3.65, 29.4), (3.1, 31.1), (1.95, 32.25), (.7, 32.5)]; lines_on(B, side(q, s), D5+.004, h=.95, every=1.3)
    compass_stand(B, 0, D5+.03, 28.6); rf15(B, 0, D5+.03, 27.2, 0, 1.6); B.tube([(1.2, D5, 31.6), (1.22, D5+3.4, 31.8)], .03, 6, 'grey')
    # her fire control top: a flared shelf round her tower, plate to breast height, windows over it, a roof with its edge turned down
    B.lathe([(1.5, D5), (1.5, D6-1.0)], 0, 0, 24.6, 'y', 38, 'grey'); [B.ring(1.515, .025, 0, v, 24.6, 'y', 38, 5, 'grey') for v in (D5+.1, D6-1.0)]; g = lambda k, y: [(x*k, y, 24.9+(z-24.9)*k) for x, z in mirror(O6)]
    c = [(1.5*math.sin(t), D6-.95, 24.6+1.5*math.cos(t)) for t in [math.atan2(x, z-24.9) for x, z in mirror(O6)]]; rings_(B, [c[::-1], g(.8, D6-.5)[::-1], g(1, D6-.05)[::-1], g(1, D6+1.5)[::-1]]); [B.tube(g(1.004, v), .026, 5, 'grey', closed=True) for v in (D6-.04, D6+.72, D6+1.48)]; plated(B, [(x, z) for x, _, z in g(1, 0)], D6, D6+1.44, 1.1, True); None
    I = [(x*.8, 24.9+(z-24.9)*.8) for x, z in O6]; B.prism(mirror(I), D6+1.45, D7-.1, 'grey', top=False, bottom=False); windows(B, whole(I), D6+1.98, .62, .5, .62, .12); [B.beam((s*x, D6+1.5, z), (s*x*1.0, D7-.1, z), .05, .05, 'grey') for s in (1, -1) for x, z in (O6[1], O6[2], O6[3], O6[4])]
    rings_(B, [g(k, y)[::-1] for k, y in ((1.05, D7-.22), (1.08, D7-.18), (1.08, D7-.04), (1.06, D7))]); B.prism([(x, z) for x, _, z in g(1.05, 0)], D7-.23, D7-.2, 'grey', top=False); B.tube(g(1.083, D7-.11), .028, 5, 'grey', closed=True)
    for s in (1, -1): [B.lathe([(.12, 0), (.12, .16), (.16, .2), (.16, .32), (0, .36)], s*x, D6+1.5, z, 'y', 12, 'grey') for x, z in ((2.3, 24.4), (2.3, 26.0))]; B.push(T(s*1.52, 0, 24.6) @ RY(s*pi/2)); B.port(0, D5+.9, 0, 'z+', .14); B.pop()


def tower_top(out):
    """Her main director on the roof of all: a drum on its path, its sighting ports; abaft it the six-metre rangefinder across a stand of its own."""
    B = P('Tower_Top'); out.append(B); z = 25.55; R = 2.14; H = 1.5; B.lathe([(R+.1, D7-.02), (R+.1, D7+.06), (R, D7+.12), (R, D7+H-.05), (R+.05, D7+H-.02), (R+.05, D7+H+.05), (R-.06, D7+H+.05), (R-.06, D7+.62), (0, D7+.62)], 0, 0, z, 'y', 56, 'grey'); [B.ring(R+.012, .024, 0, D7+v, z, 'y', 56, 5, 'grey') for v in (.5, 1.0)]; [B.beam(((R+.005)*math.sin(a), D7+.12, z+(R+.005)*math.cos(a)), ((R+.005)*math.sin(a), D7+H-.05, z+(R+.005)*math.cos(a)), .1, .02, 'grey') for a in [2*pi*k/14 for k in range(14)]]
    main_director(B, 0, D7+.62, 26.02); zr = 24.02; B.lathe([(.62, D7+.6), (.62, D7+1.2), (.8, D7+1.28), (.8, D7+1.42), (0, D7+1.42)], 0, 0, zr, 'y', 30, 'grey'); arm_rf(B, 0, D7+1.86, zr, 6.6, .27); B.push(T(0, 0, z) @ RY(pi*.8)); B.rungs(0, D7+.1, D7+H, R, 'z+', .36, .32, .1); B.pop()
    f = whole([(2.55, 22.7), (2.86, 23.8), (2.86, 26.45), (2.32, 27.85), (1.15, 28.55)]); lines_on(B, f, D7, h=.95, every=1.1); lines_on(B, [(2.5, 22.65), (-2.5, 22.65)], D7, h=.95, every=1.1); B.tube([(-1.9, D7, 27.7), (-1.95, D7+3.0, 27.9)], .028, 6, 'grey')


def foremast(out):
    """Her foremast: the pole raked over her funnel, its two legs braced down to her bridge deck, the yards, the lookout's stage, the aerials' spreaders."""
    M_ = P('Foremast'); out.append(M_); at = lambda y: (0, y, 22.0-(y-17)*.142); us.pole(M_, (0, D3-.05, at(D3)[2]), at(35.6), table([(14, .26), (20, .22), (28, .15), (35.6, .06)]), 18); M_.lathe([(.46, 0), (.46, .08), (.3, .2)], 0, D3, at(D3)[2], 'y', 20, 'grey')
    for s in (1, -1): M_.tube([(s*2.2, D3, 20.0), (s*.16, 25.4, at(25.4)[2]+.0)], .13, 12, 'grey'); M_.lathe([(.28, 0), (.28, .06), (.17, .16)], s*2.2, D3, 20.0, 'y', 14, 'grey'); [M_.rod((s*lerp(2.2, .16, (v-D3)/11.3), v, lerp(20.0, at(25.4)[2], (v-D3)/11.3)), (0, v, at(v)[2]), .045, 6, 'grey') for v in (18.4, 21.4, 23.6)]
    M_.rod((2.2*(1-4.3/11.3)+.06, 18.4, 20.3), (-2.2*(1-4.3/11.3)-.06, 18.4, 20.3), .05, 6, 'grey')
    M_.lathe([(.34, 25.2), (.42, 25.3), (.42, 25.7), (.3, 25.8), (0, 25.8)], 0, 0, at(25.5)[2], 'y', 20, 'grey')
    for y, hy, r in ((29.4, 7.0, .1), (27.7, 2.6, .07)): z = at(y)[2]-.1; us.yard_on(M_, y, z, hy, r, (.3, .55, .8)); [M_.rod((q*hy*t, y, z), (0, y+2.2*t, at(y+2.2*t)[2]), .014, 4, 'rail') for q in (-1, 1) for t in (.5, .92)]; [M_.lathe([(.02, 0), (.06, -.06), (.06, -.2), (0, -.25)], q*hy*t, y-.07, z, 'y', 8, 'dark') for q in (-1, 1) for t in (.35, .5, .65, .8, .97)]
    y = 26.3; z = at(y)[2]; M_.lathe([(.18, y-1.0), (.5, y-.75), (.56, y-.7), (.58, y+.5), (.52, y+.5), (.5, y-.55), (0, y-.55)], 0, 0, z-.72, 'y', 28, 'grey'); [M_.ring(.585, .022, 0, v, z-.72, 'y', 28, 5, 'grey') for v in (y-.66, y+.46)]; M_.beam((0, y-.6, z), (0, y-.6, z-.6), .4, .12, 'grey')
    for y in (24.4, 31.2, 32.4): p = at(y); M_.beam((0, y-.03, p[2]), (0, y-.03, p[2]+.7), .2, .05, 'grey'); M_.lathe([(.1, 0), (.13, .05), (.13, .26), (.07, .32), (0, .34)], 0, y, p[2]+.55, 'y', 14, 'brass')
    v = D3+.6
    while v < 34: p = at(v); r = .3 if v < 20 else .22; M_.tube([(-.17, v, p[2]-r*.5), (-.17, v, p[2]-r-.14), (.17, v, p[2]-r-.14), (.17, v, p[2]-r*.5)], .013, 4, 'rail'); v += .36
    M_.tube([(0, 28.4, at(28.4)[2]-.1), (0, 29.9, at(29.9)[2]-4.4)], .05, 8, 'grey'); M_.rod((0, 32.6, at(32.6)[2]), (0, 29.9, at(29.9)[2]-4.3), .012, 4, 'rail'); p = at(33.6); M_.rod((-.9, 33.6, p[2]), (.9, 33.6, p[2]), .035, 6, 'grey'); [M_.lathe([(.0, 0), (.055, .02), (.055, .07), (0, .1)], q*.9+.14*math.cos(a), 33.9, p[2]+.14*math.sin(a), 'y', 8, 'dark') for q in (1,) for a in (0, 2.1, 4.2)]; M_.rod((.9, 33.6, p[2]), (.9, 33.95, p[2]), .02, 5, 'grey'); M_.lathe([(.06, 0), (.06, .1), (.14, .17), (.12, .34), (0, .34)], 0, 35.58, at(35.6)[2], 'y', 10, 'grey')


# ---- her funnels and the house under them ---------------------------------------------------------------------------------------------------------
HA_ = [(2.5, -16.6), (2.9, -16.2), (2.9, 16.9), (2.9, 17.45)]
FAFT, FFWD = table([(HT, 2.95), (10, 2.7), (14, 2.15), (20.4, 1.25)]), table([(HT, 8.6), (9.4, 9.1), (11, 10.2), (12.6, 11.3), (14, 11.95), (15.4, 12.05), (20.4, 11.3)])
FW = 2.35


def funnel_house(out):
    A = P('Funnel_House'); out.append(A); o = mirror(HA_); A.prism(o, lambda a, b: U(a, b)-.05, HT-.05, 'grey', top=False, bottom=False); deck_plate(A, lip(mirror(HA_[:-1]+[(2.9, 17.38)])), HT, .1, 'grey'); A.tube([(x*1.002, U(x, z)+.05, z) for x, z in o[:3]], .045, 5, 'grey'); rng = random.Random(4); a, b = HA_[1], HA_[2]; y0 = U(2.9, 0)
    doors(A, a, b, y0+.1, (.05, .3, .45, .72, .95), .66, 1.6); lit(A, a, b, 7.2, 1.62, .15, skip=(1, 6, 9, 14, 15, 19)); wall_gear(A, a, b, y0+.1, HT-.12, [(t, .03) for t in (.05, .3, .45, .72, .95)], rng, rich=1.3); [A.tube([(s*2.915, 7.75-.12*k, z) for z in (-15.6, 16.6)], .034, 6, 'grey') for s in (1, -1) for k in range(3)]
    A.push(T(0, U(0, -16.6)+.1, -16.6) @ RY(pi)); [A.door(q*1.3, 0, 0, 'z+', .66, 1.6) for q in (-1, 1)]; A.port(0, 1.7, 0, 'z+', .15); A.pop()
    for i in range(12): z = -14.5+2.7*i; [A.beam((s*2.905, y0, z), (s*2.905, HT-.1, z), .09, .02, 'grey') for s in (1, -1)]
    for s in (1, -1):
        for z0, z1 in ((-11.4, -8.6), (-3.0, 7.8), (13.4, 17.0)): lines_on(A, side([(2.8, z0), (2.8, z1)], s), HT, h=.95, every=1.4)
        for x, z, a_, k in ((2.1, 1.4, 1.57, 1.1), (2.05, 13.9, 1.57, 1.1), (2.05, 16.0, 1.57, 1.1)): blower(A, s*x, HT, z, s*a_, 1.0*k, 1.1*k, 1.1*k)
        mushroom(A, s*2.2, HT, -9.8, .3, .95); mushroom(A, s*1.0, HT, 1.7, .26, .8); A.locker(s*2.3, HT, 11.9, 1.2, .7, .45, s*pi/2, 'grey'); A.rungs(s*2.91, y0+.2, HT, 12.4, 'x+' if s > 0 else 'x-', .42, .34, .11); A.rungs(s*2.91, y0+.2, HT, -10.4, 'x+' if s > 0 else 'x-', .42, .34, .11)
        for z, w, h_ in ((9.8, 2.6, 1.0), (-1.4, 2.0, 1.0)):                             # her boiler rooms' screened intakes, let into the house's side
            A.push(T(s*2.92, 6.55, z) @ RY(s*pi/2)); A.box(w, h_, .06, 0, 0, 0, .02, 'grey'); [A.cube(w-.2, .04, .05, 0, -h_/2+.15+.14*k, .04, 'dark') for k in range(int(h_/.14)-1)]; [A.cube(.035, h_-.14, .07, -w/2+.2+.3*k, 0, .05, 'dark') for k in range(int(w/.3))]; A.pop()


def fore_funnel(out):
    """Her great fore funnel: a long oval raked aft, its head cut on a slope under a black cap; the trunk of her foremost boilers climbs aft into the front of it."""
    A = P('Fore_Funnel'); out.append(A); N = 60; base = oval(1, 1, N, .26); yt = 18.25; sl = 2.05; bl = 1.9; s_ = lambda y: sl*max(0, min(1, (y-13.5)/(yt-bl-13.5))) if y < yt-bl else sl
    def ring(y, k=1.0, e=0.0):
        f = min(y, 20.4); a, b = FAFT(f), FFWD(f); c, l = (a+b)/2, (b-a)/2; return [(x*(FW*k+e), y+s_(y)*(q+1)/2, c+q*(l*k+e)-.05*s_(y)*(q+1)/2) for x, q in base]
    ys = [HT+.15, 9.4, 11, 12.6, 14, 15.2, yt-bl]; A.loft([ring(HT-.03, 1.03), ring(HT+.08, 1.03)]+[ring(y) for y in ys], 'grey', caps=False); A.loft([ring(yt-bl), ring(yt-bl, 1, .035), ring(yt-.16, 1, .035), ring(yt-.1, 1, .12), ring(yt, 1, .12), ring(yt+.02, 1, 0), ring(yt-.12, .965), ring(yt-1.5, .95)], 'black', caps=False); A.loft([ring(yt-1.56, .955), ring(yt-1.5, .955)], 'black')
    A.tube(ring(yt-bl, 1, .045), .035, 5, 'grey', closed=True); [A.tube(ring(v, 1, .012), .024, 5, 'grey', closed=True) for v in (10.2, 11.8, 13.4, 14.8)]; [A.tube(ring(v, 1, .05), .02, 4, 'black', closed=True) for v in (yt-1.3, yt-.7)]
    for i in range(0, N, 5): p = [ring(v, 1, .006)[i] for v in ys]; [A.beam(a, b, .07, .014, 'grey') for a, b in zip(p, p[1:])]
    f = 20.0; c, l = (FAFT(f)+FFWD(f))/2, (FFWD(f)-FAFT(f))/2; hy = lambda q: yt+sl*(q+1)/2
    for e in [lerp(-.9, .9, i/11) for i in range(12)]: x = FW*max(0, 1-abs(e)**2.5)**(1/2.5)*.95; A.beam((-x, hy(e)-.22, c+e*l), (x, hy(e)-.22, c+e*l), .05, .15, 'black')
    for u in (-.5, 0, .5): x = max(0, 1-abs(u)**2.5)**(1/2.5)*.94; A.beam((u*FW, hy(-x)-.22, c-x*l), (u*FW, hy(x)-.22, c+x*l), .05, .15, 'black')
    [A.tube([(FW*u, hy(q_)+.12+.75*(1-q_*q_*1.1), c+q_*l*.94) for q_ in [lerp(-.94, .94, i/14) for i in range(15)]], .03, 5, 'black') for u in (-.4, .4)]; [A.tube([(FW*.96*math.cos(t), hy(q_)+.1+.62*math.sin(t), c+q_*l) for t in [pi*i/12 for i in range(13)]], .03, 5, 'black') for q_ in (-.5, 0, .5)]            # the hoops over her head
    for t, rr, tp, mat in ((.45, .13, 20.9, 'grey'), (-.45, .13, 20.9, 'grey'), (.2, .1, 20.4, 'grey'), (2.9, .13, 18.6, 'grey'), (-2.9, .13, 18.6, 'grey'), (1.25, .1, 17.0, 'grey'), (-1.25, .1, 17.0, 'grey'), (1.95, .09, 16.2, 'grey'), (-1.95, .09, 16.2, 'grey')):       # pipes up it
        i = min(range(N), key=lambda i: abs((math.atan2(base[i][0], base[i][1])-t+pi) % (2*pi)-pi)); nx, nz = math.sin(t), math.cos(t); y0 = 14.9 if abs(t) < 1 else HT+.02
        def g(v): vv = min(v, tp); u = (vv-y0)/(tp-y0); w = lerp(y0, yt-.1, u); p = ring(min(w, yt-.1))[i]; return (p[0]+nx*(rr+.12), p[1] if u < 1 else p[1]+(.7 if abs(t) < .6 else .3), p[2]+nz*(rr+.12))
        q = [g(lerp(y0, tp, k/9)) for k in range(10)]; A.tube(q, rr, 10, 'grey'); A.ring(rr+.015, .026, *q[-1], 'y', 12, 4, mat); [(A.beam(q[k], (q[k][0]-nx*(rr+.14), q[k][1], q[k][2]-nz*(rr+.14)), .08, .08, 'grey'), A.ring(rr+.015, .024, *q[k], 'y', 12, 4, 'grey')) for k in (2, 5, 7)]
    for y in (9.6, yt-bl-.7):                                                             # footrails round it, the rungs up its after side
        [A.tube([(x, yy, z) for x, yy, z in ring(y, 1, .16)[i:i+8]], .018, 4, 'rail') for i in range(3, N-6, 11)]
    k = min(range(N), key=lambda i: abs(base[i][0]-.35)+(9 if base[i][1] > 0 else 0)); v = HT+.4
    while v < yt-.2: p = ring(v)[k]; A.tube([(p[0]-.17, p[1], p[2]+.02), (p[0]-.17, p[1], p[2]-.16), (p[0]+.17, p[1], p[2]-.16), (p[0]+.17, p[1], p[2]+.02)], .014, 4, 'rail'); v += .35
    # the trunk: out of the house before it, up and aft in one long back
    G = []; W = 2.25; M = 26
    for z, lo, hi in ((18.6, 9.0, 10.5), (18.2, 9.0, 11.1), (17.0, 9.1, 12.0), (15.2, 9.3, 12.95), (13.4, 9.7, 13.95), (12.2, 10.3, 14.75), (11.2, 11.2, 15.35), (10.2, 12.2, 15.7), (9.0, 12.8, 15.85), (7.6, 13.2, 15.9)):
        cy, h = (lo+hi)/2, (hi-lo)/2; G.append([(W*(abs(math.cos(t))**.55)*math.copysign(1, math.cos(t)), cy+h*(abs(math.sin(t))**.55)*math.copysign(1, math.sin(t)), z) for t in [2*pi*i/M for i in range(M)]])
    V = [p for g in G for p in g]; A.add(V, [(j*M+i, (j+1)*M+i, (j+1)*M+(i+1) % M, j*M+(i+1) % M)[::-1] for j in range(len(G)-1) for i in range(M)], 'grey'); A.add(G[0], [tuple(range(M))], 'grey'); [A.tube([((x)*1.006, y+(.012 if y > 12 else -.012), z) for x, y, z in g], .03, 5, 'grey', closed=True) for g in G[1:-4]]
    for s in (1, -1):
        for z in (17.4, 14.6): A.beam((s*1.9, HT, z), (s*1.9, 9.5, z), .16, .16, 'grey'); A.beam((s*1.9, HT, z), (s*.2, 9.3, z), .1, .1, 'grey')
        A.tube([(s*2.28, 9.9, 17.9), (s*2.28, 10.9, 15.0), (s*2.28, 12.2, 12.9)], .05, 6, 'grey'); A.push(T(s*2.27, 11.2, 15.9) @ RY(s*pi/2)); A.box(1.3, .9, .06, 0, 0, 0, .02, 'grey'); [A.lathe([(.03, 0), (.02, .03), (0, .035)], e*.55, f_*.35, .03, 'z', 6, 'grey') for e in (-1, 0, 1) for f_ in (-1, 1)]; A.pop()
        for k in range(9): z = 17.6-.62*k; y = table([(11.8, 15.1), (12.2, 14.75), (13.4, 13.95), (15.2, 12.95), (17.0, 12.0), (18.2, 11.1)])(z)+.02; A.tube([(s*1.0-.18, y, z), (s*1.0-.18, y+.14, z+.04), (s*1.0+.18, y+.14, z+.04), (s*1.0+.18, y, z)], .015, 4, 'rail')
    # the drain from her bridge that ends over its lip
    q = [(.9, 12.6, 18.7), (.9, 13.3, 16.2), (.8, 14.6, 13.5), (.7, 15.6, 12.55), (.7, 20.3, 11.85), (.7, 21.1, 11.7)]; A.tube(q, .15, 11, 'grey'); A.tube([(.7, 21.1, 11.7), (.7, 21.2, 11.4), (.7, 21.2, 10.3)], .13, 11, 'grey'); [A.lathe([(.19, -.42), (.21, -.4), (.21, .42), (.17, .44), (.17, .26), (0, .26)], .7, 21.2, z, 'y', 16, 'grey') for z in (11.3, 10.2)]; [A.box(.4, .06, .4, .7, v, lerp(12.55, 11.85, (v-15.6)/4.7)-.15, .012, 'grey') for v in (16.4, 18.4)]


def after_funnel(out):
    A = P('After_Funnel'); out.append(A); N = 48; base = oval(1, 1, N, .06); z0, z1 = -6.35, -7.4; yt = 16.35; sl = .75; bl = 1.75; W, Lh = 1.36, 1.72; c = lambda y: lerp(z0, z1, (y-HT)/(yt-HT)); s_ = lambda y: sl*max(0, min(1, (y-12)/(yt-bl-12)))
    ring = lambda y, k=1.0, e=0.0: [(x*(W*k+e), y+s_(y)*(q+1)/2, c(y)+q*(Lh*k+e)) for x, q in base]; ys = [lerp(HT, yt-bl, i/5) for i in range(6)]
    A.loft([ring(HT-.03, 1.06), ring(HT+.1, 1.06)]+[ring(y+(.14 if not i else 0)) for i, y in enumerate(ys)], 'grey', caps=False); A.loft([ring(yt-bl), ring(yt-bl, 1, .03), ring(yt-.14, 1, .03), ring(yt-.08, 1, .1), ring(yt, 1, .1), ring(yt+.02), ring(yt-.1, .95), ring(yt-1.2, .93)], 'black', caps=False); A.loft([ring(yt-1.26, .935), ring(yt-1.2, .935)], 'black')
    A.tube(ring(yt-bl, 1, .04), .032, 5, 'grey', closed=True); [A.tube(ring(v, 1, .01), .024, 5, 'grey', closed=True) for v in ys[1:-1]]; A.tube(ring(yt-.9, 1, .045), .018, 4, 'black', closed=True)
    for i in range(0, N, 6): p = [ring(v, 1, .005)[i] for v in ys]; [A.beam(a, b, .06, .013, 'grey') for a, b in zip(p, p[1:])]
    hy = lambda q: yt+sl*(q+1)/2; cz = c(yt)
    for e in [lerp(-.82, .82, i/7) for i in range(8)]: x = W*math.sqrt(1-e*e)*.94; A.beam((-x, hy(e)-.2, cz+e*Lh), (x, hy(e)-.2, cz+e*Lh), .045, .13, 'black')
    for u in (-.4, .4): x = math.sqrt(1-u*u)*.93; A.beam((u*W, hy(-x)-.2, cz-x*Lh), (u*W, hy(x)-.2, cz+x*Lh), .045, .13, 'black')
    [A.tube([(W*.95*math.cos(t)*math.cos(a), hy(math.cos(t)*math.sin(a))+.1+.6*math.sin(t), cz+Lh*.95*math.cos(t)*math.sin(a)) for t in [pi*i/12 for i in range(13)]], .028, 5, 'black') for a in (0, pi/3, 2*pi/3)]
    for t, rr, dy in ((.3, .1, .5), (-.3, .1, .5), (2.8, .1, -.5), (-2.8, .1, -.5), (1.6, .08, -1.9)):
        i = min(range(N), key=lambda i: abs((math.atan2(base[i][0], base[i][1])-t+pi) % (2*pi)-pi)); nx, nz = math.sin(t), math.cos(t); g = lambda v: (lambda p: (p[0]+nx*(rr+.1), p[1], p[2]+nz*(rr+.1)))(ring(v)[i]); q = [g(lerp(HT+.02, yt-.1+min(0, dy), k/8)) for k in range(9)]; q[-1] = (q[-1][0], q[-1][1]+max(0, dy), q[-1][2]); A.tube(q, rr, 9, 'grey'); A.ring(rr+.014, .022, *q[-1], 'y', 12, 4, 'grey'); [(A.beam(q[k], (q[k][0]-nx*(rr+.12), q[k][1], q[k][2]-nz*(rr+.12)), .07, .07, 'grey'), A.ring(rr+.013, .02, *q[k], 'y', 12, 4, 'grey')) for k in (3, 6)]
    k = N//2; v = HT+.5; k = min(range(N), key=lambda i: abs(base[i][0])+(9 if base[i][1] > 0 else 0))
    while v < yt-.2: p = ring(v)[k]; A.tube([(-.17, p[1], p[2]+.02), (-.17, p[1], p[2]-.15), (.17, p[1], p[2]-.15), (.17, p[1], p[2]+.02)], .014, 4, 'rail'); v += .35
    for y in (9.9, yt-bl-.5): [A.tube(ring(y, 1, .15)[i:i+7], .017, 4, 'rail') for i in range(2, N-6, 12)]


# ---- her lamps, her light guns' platforms, her after director ---------------------------------------------------------------------------------------
LX, LZ = 4.6, 10.9


def lamps(out):
    A = P('Searchlight_Towers'); out.append(A)
    for s in (1, -1):                                                                    # the fore pair: a round pan on a trestle of four legs up from her deck
        x, z, R = s*LX, LZ, 1.42; b = U(LX, LZ); legs = [((x+q*.62, b-.02, z+e*.66), (x+q*.5, LP-.5, z+e*.52)) for q in (-1, 1) for e in (-1, 1)]; at = lambda l, v: tuple(lerp(l[0][k], l[1][k], (v-b)/(LP-.5-b)) for k in range(3))
        for l in legs: A.tube([l[0], l[1]], .085, 9, 'grey'); A.lathe([(.2, 0), (.2, .05), (.11, .12)], l[0][0], b-.01, l[0][2], 'y', 12, 'grey')
        lv = (b+.4, 7.7, 9.8, 11.7, LP-.6)
        for v0, v1 in zip(lv, lv[1:]):
            for i, j in ((0, 1), (2, 3), (0, 2), (1, 3)): A.rod(at(legs[i], v0), at(legs[j], v1), .03, 5, 'grey'); A.rod(at(legs[j], v0), at(legs[i], v1), .03, 5, 'grey'); A.rod(at(legs[i], v1), at(legs[j], v1), .045, 6, 'grey')
        A.lathe([(.7, LP-.75), (.95, LP-.6), (R-.06, LP-.16), (R, LP-.1), (R, LP), (0, LP)], x, 0, z, 'y', 40, 'grey'); f = ring_of(x, z, R-.03, 0, 2*pi, 32)[:-1]; shield(A, f, LP-.05, LP+.92, closed=True, every=1.0); plated(A, f, LP, LP+.86, 1.2, True); A.lathe([(.62, 0), (.62, .06), (.5, .1), (.42, .28), (.52, .34), (.52, .42), (0, .42)], x, LP-.01, z, 'y', 28, 'grey'); LAMPS.append(('sl_jpn110', x, LP+.42, z, s))
        A.push(T(x, 0, z) @ RY(pi)); A.rungs(0, b+.3, LP-.3, .74, 'z+', .36, .34, .1); A.pop(); A.beam((s*2.4, HT+.0, z), (x-s*.6, 9.8, z), .1, .12, 'grey')
    # the middle one: a square tower on the house between her funnels, its round deck
    q = [(1.3, -3.2), (1.6, -2.9), (1.6, .3), (1.3, .6)]; A.prism(mirror(q), HT-.02, LC-.6, 'grey', bottom=False); [A.tube([(x*1.003, v, -1.3+(z+1.3)*1.003) for x, z in mirror(q)], .026, 5, 'grey', closed=True) for v in (HT+.05, 9.7, 10.9)]; doors(A, q[1], q[2], HT+.06, (.3,), .64, 1.55); ports(A, q[1], q[2], 10.35, (.2, .5, .8), .15); wall_gear(A, q[1], q[2], HT+.1, 10.9, [(.3, .14)], random.Random(9)); z = -1.3; R = 1.98
    A.lathe([(1.5, LC-.8), (R-.08, LC-.18), (R, LC-.1), (R, LC), (0, LC)], 0, 0, z, 'y', 46, 'grey'); f = ring_of(0, z, R-.03, .4, 2*pi-.4, 34); shield(A, f, LC-.05, LC+.95, every=1.05); plated(A, f, LC, LC+.89, 1.3); A.push(T(0, 0, z) @ RY(pi)); A.rungs(0, HT+.3, LC, 1.92, 'z+', .4, .34, .1); A.pop(); A.lathe([(.62, 0), (.62, .06), (.5, .1), (.42, .3), (.52, .36), (.52, .46), (0, .46)], 0, LC-.01, z, 'y', 28, 'grey'); LAMPS.append(('sl_jpn110', 0, LC+.45, z, 1))
    [(glasses(A, s*1.4, LC, z+.9, s*.8), A.locker(s*1.35, LC, z-1.0, .7, .55, .36, s*2.3, 'grey')) for s in (1, -1)]


GP = [((4.0, -3.45), (4.55, -4.2), (4.55, -7.2), (4.0, -7.9)), ((4.0, -11.75), (4.55, -12.5), (4.55, -15.4), (4.0, -16.1))]


def gun_platforms(out):
    A = P('Gun_Platforms'); out.append(A)
    for g in GP:
        for s in (1, -1):
            zf, za = g[0][1], g[-1][1]; o = side([(1.75, zf)]+list(g)+[(1.75, za)], s); deck_plate(A, o, PA, .1, 'lino'); f = side(g, s); shield(A, f, PA-.1, PA+.95, every=1.0); plated(A, f, PA-.05, PA+.89, 1.2); A.lathe([(.74, 0), (.74, .05), (.66, .07)], s*3.25, PA-.01, A25[0 if za > -9 else 1][2], 'y', 28, 'grey')
            for z in (zf-.7, (zf+za)/2, za+.7): bracket(A, (s*2.95, z), (s*4.4, z), PA-.1, 1.15, .055); A.beam((s*1.8, PA-.18, z), (s*4.4, PA-.18, z), .08, .18, 'grey')
            for z in (zf-.5, za+.5): A.tube([(s*2.6, HT-.02, z), (s*2.6, PA-.1, z)], .08, 9, 'grey'); A.locker(s*4.05, PA, z-.35*(1 if z == zf-.5 else -1), .75, .65, .38, s*(1.2 if z == zf-.5 else 1.9), 'grey'); ready_box(A, s*2.2, PA, z+(-.4 if z == zf-.5 else .4), .7, .55, .42, 0)
            A.rungs(s*2.3, HT+.1, PA+.0, zf+.03, 'z+', .38, .34, .1); lines_on(A, side([(1.8, zf-.05), (3.95, zf-.05)], s), PA, h=.95, every=1.1); lines_on(A, side([(1.8, za+.05), (3.95, za+.05)], s), PA, h=.95, every=1.1)
    sight95(A, 0, HT, -9.6, pi) if False else None


def after_director(out):
    """The tower of her after director: a house, the round stage on it, the drum; the loop of her direction finder abaft it."""
    A = P('After_Director'); out.append(A); q = [(1.3, -15.6), (1.62, -15.2), (1.62, -10.4), (1.3, -10.0)]; A.prism(mirror(q), HT-.02, 10.45, 'grey', top=False, bottom=False); deck_plate(A, lip(mirror(q)), 10.5, .09, 'grey'); [A.tube([(x*1.003, v, -12.8+(z+12.8)*1.003) for x, z in mirror(q)], .026, 5, 'grey', closed=True) for v in (HT+.05, 9.3)]; doors(A, q[1], q[2], HT+.06, (.12, .88), .62, 1.5); ports(A, q[1], q[2], 9.75, (.32, .5, .68), .14); wall_gear(A, q[1], q[2], HT+.1, 10.35, [(.12, .1), (.88, .1)], random.Random(3))
    z = -12.1; A.lathe([(1.3, 10.5), (1.3, 11.3), (1.75, AD-.12), (1.86, AD-.05), (1.86, AD+.02), (0, AD+.02)], 0, 0, z, 'y', 42, 'grey'); [A.ring(1.31, .024, 0, v, z, 'y', 42, 5, 'grey') for v in (10.56, 11.28)]; A.push(T(0, 10.55, z) @ RY(pi)); A.rungs(0, .1, 1.3, 1.32, 'z+', .38, .33, .1); A.pop()
    A.lathe([(1.68, 0), (1.68, .12), (1.56, .2), (1.56, 1.42), (1.62, 1.5), (1.5, 1.62), (0, 1.7)], 0, AD, z, 'y', 46, 'grey'); [A.ring(1.57, .024, 0, AD+v, z, 'y', 46, 5, 'grey') for v in (.26, 1.36)]
    for a in (0, .5, -.5, 1.4, -1.4): A.push(T(0, AD+.95, z) @ RY(pi+a)); A.box(.42, .32, .1, 0, 0, 1.57, .02, 'grey'); A.cube(.28, .16, .02, 0, 0, 1.63, 'glass'); A.cube(.5, .04, .16, 0, .2, 1.62, 'grey'); A.pop()
    for a in (.9, 2.2, -.9, -2.2): A.push(T(0, AD+.8, z) @ RY(a)); A.box(.1, 1.1, .03, 0, 0, 1.565, .01, 'grey'); A.pop()
    A.push(T(0, AD+.2, z)); A.door(0, 0, 1.55, 'z+', .5, 1.0); A.pop(); [A.lathe([(.16, 0), (.16, .28), (.22, .32), (.22, .48), (0, .52)], s*.6, AD+1.64, z-.3, 'y', 14, 'grey') for s in (1, -1)]
    f = [(1.55, -13.9), (1.55, -15.15), (1.25, -15.5), (-1.25, -15.5), (-1.55, -15.15), (-1.55, -13.9)]; lines_on(A, f, 10.5, h=.95, every=1.1)
    A.lathe([(.3, 0), (.3, .06), (.12, .16), (.07, .4)], 0, 10.5, -14.9, 'y', 14, 'grey'); A.tube([(0, 10.7, -14.9), (0, 14.55, -14.9)], .055, 8, 'grey'); [A.tube([(.47*math.sin(a)*c_, 15.02+.47*math.cos(a), -14.9+.47*math.sin(a)*q_) for a in [2*pi*k/28 for k in range(28)]], .045, 7, 'dark', closed=True) for c_, q_ in ((0, 1), (1, 0))]; [glasses(A, s*1.0, 10.5, -14.4, s*2.6) for s in (1, -1)]


# ---- her waist ----------------------------------------------------------------------------------------------------------------------------------
CP = (0, 7.9, -27.5)                                                                   # the head of the catapult's column


def waist(out):
    A = P('Waist'); out.append(A); seams(A, -47.8, 14.0, 33)
    for s in (1, -1):
        v = U(TX, TZ); A.lathe([(1.62, v-.3), (1.62, v+.04), (1.55, v+.1), (0, v+.1)], s*TX, 0, TZ, 'y', 48, 'grey'); A.tube([(s*TX+2.6*math.sin(a), min(U(min(ME(TZ), abs(s*TX+2.6*math.sin(a))), TZ+2.6*math.cos(a)), v)+.02, TZ+2.6*math.cos(a)) for a in [lerp(-pi, 0, k/30) if s > 0 else lerp(0, pi, k/30) for k in range(31)]], .03, 5, 'dark')
        for z in SZ:                                                                     # the round shelf of each 12 cm, its low screen, its ready lockers
            b = U(SX, z); A.lathe([(2.96, SY-.34), (2.96, SY-.04), (2.9, SY), (0, SY)], s*SX, 0, z, 'y', 56, 'grey'); [A.ring(2.975, .03, s*SX, SY+q, z, 'y', 56, 5, 'grey') for q in (-.32, -.05)]; f = ring_of(s*SX, z, 2.9, *((pi*.5-1.75, pi*.5+1.75) if s > 0 else (pi*1.5-1.75, pi*1.5+1.75)), 30); shield(A, f, SY-.02, SY+.5, every=1.1); lines_on(A, f, SY+.48, h=.45, wires=1, every=1.1); [A.locker(s*(SX-1.7), SY, z+e*1.9, .85, .75, .48, s*(pi/2+e*.8), 'grey') for e in (-1, 1)]
        reload_locker(A, s*5.7, U(5.7, -12.4)-.02, -12.4, 8.9, s)
        for x in (4.6, 8.0 if False else 7.55): A.tube([(s*x, U(x, z)+.03, z) for z in [lerp(-18.3, 1.5, i/16) for i in range(17)]], .026, 4, 'dark') if x < 5 else None
        for x, z, r, h in ((4.2, 7.0, .32, .95), (4.4, 3.4, .3, .9), (4.2, -1.0, .3, .85), (3.8, -17.4, .28, .8), (5.0, -33.4, .32, .95), (4.7, -30.8, .3, .9), (4.0, 13.8, .28, .85), (6.4, 28.4, .3, .9), (5.6, 21.8, .28, .85), (7.0, -39.0, .3, .9)): mushroom(A, s*x, U(x, z), z, r, h)
        for x, z, w, l in ((4.4, 5.2, .85, 1.2), (4.2, 1.2, .85, 1.2), (4.3, -30.0, .9, 1.3) if False else (2.4, -20.4, .9, 1.3), (6.2, -34.6, .85, 1.2), (6.0, 24.0, .85, 1.2), (6.6, -42.8, .85, 1.2)): hatch(A, s*x, U(x, z), z, w, l)
        hosereel(A, s*4.1, U(4.1, 8.9), 8.9, s*pi/2, .4, .62); hosereel(A, s*6.7, U(6.7, -32.4), -32.2, s*pi/2, .4, .62); valve(A, s*3.4, U(3.4, -3.4)+.6, -3.4, 0, .12, .1, .6); A.locker(s*4.0, U(4, -8.6), -7.6, 1.2, .7, .5, s*pi/2, 'grey')
        torpedo_gantry(A, s, 4.0, 7.4, U(6, -18.9)-.02, 7.6, -18.0, 8.8)
        for z in (29.0, 7.4, -9.6, -30.4, -44.0): e = ME(z); a = math.atan2(ME(z-.4)-ME(z+.4), .8); chock(A, s*(e-.22), U(e-.2, z), z, -s*a, .95, .38)
        for z in (31.4, 9.6, -32.6, -46.2): e = ME(z); a = math.atan2(ME(z-.4)-ME(z+.4), .8); bitt(A, s*(e-.8), U(e-.8, z), z, -s*a, .15, .54, .78)
        for z0, z1 in ((28.0, 18.4), (11.8, -1.8), (-8.2, -18.6), (-28.4, -47.2)): K_.lines(A, fr(z0), fr(z1), 1.6, h=1.0) if s > 0 else None
        # the rails her aeroplanes are wheeled along
        A.beam((s*.62, U(.6, -34)+.05, -34.0), (s*.62, U(.6, -18)+.05, -17.4), .1, .1, 'dark')
    x, y1, z = CP; b = U(0, z); A.lathe([(1.55, b-.1), (1.55, b+.08), (1.25, b+.2), (1.15, b+1.2), (1.15, y1-.5), (1.4, y1-.3), (1.4, y1), (0, y1)], x, 0, z, 'y', 42, 'grey'); A.bolts(24, 1.42, x, b+.08, z, r=.026); [A.ring(1.165, .024, x, v, z, 'y', 42, 5, 'grey') for v in (b+1.3, y1-.6)]; [A.beam((1.15*math.sin(a), b+.2, z+1.15*math.cos(a)), (1.15*math.sin(a), y1-.5, z+1.15*math.cos(a)), .1, .05, 'grey') for a in [2*pi*k/8 for k in range(8)]]; A.push(T(0, b+.15, z) @ RY(pi/2)); A.door(0, 0, 1.17, 'z+', .56, 1.4); A.pop()
    big_cowl(A, 0, U(0, -19.4), -18.6, .8)


def boats(out):
    A = P('Boats'); out.append(A)
    for s in (1, -1):
        for z, l, kind in ((5.3, 9.0, 0), (25.4, 8.4, 1)):
            xb = s*(ME(z)-.35); v = U(7, z)+1.55; (us.launch(A, xb, v, z, l, 2.4, 1.3, cover=True) if not kind else A.whaleboat(xb, v+.1, z, yaw=0, cover=s < 0, gripes=(-2.1, 2.1)))
            for e in (-l*.38, l*.38):
                a = s*(ME(z)-1.55); t = U(6.6, z); q = [(a, t, z+e), (a, t+2.7, z+e), (a+s*.05, t+3.5, z+e), (a+s*.3, t+4.05, z+e), (a+s*.75, t+4.3, z+e), (xb+s*.05, t+4.28, z+e)]; A.tube(q, .1, 10, 'grey'); A.lathe([(.27, 0), (.27, .08), (.17, .24), (.16, .95), (0, .95)], a, t, z+e, 'y', 16, 'grey'); A.lathe([(.06, 0), (.12, -.06), (.12, -.26), (0, -.31)], xb, t+4.23, z+e, 'y', 10, 'dark')
                [A.rod((xb+k, t+3.94, z+e), (xb+k, v+1.05, z+e*.96), .013, 4, 'rail') for k in (-.06, .06)]; A.box(.15, .26, .14, xb, v+1.15, z+e*.96, .02, 'dark'); A.beam((a, v+.35, z+e*.7), (xb+s*.1, v+.2, z+e*.7), .12, .14, 'wood'); A.beam((a, t, z+e*.7), (a, v+.4, z+e*.7), .1, .1, 'grey')
            A.rod((s*(ME(z)-1.4), U(6.6, z)+3.9, z-l*.38), (s*(ME(z)-1.4), U(6.6, z)+3.9, z+l*.38), .014, 4, 'rail')
    # the dinghy across her abaft the catapult, on chocks; two cutters nested on the after house
    A.whaleboat(-3.6, HB_+.55, -40.2, L=6.6, B=1.7, H=.95, yaw=0, cover=True); [A.beam((-4.3, HB_+.2, z), (-2.9, HB_+.2, z), .14, .4, 'wood') for z in (-42.0, -38.4)]


# ---- her after house, her mainmast and its crane --------------------------------------------------------------------------------------------------
HC = [(3.6, -47.3), (4.4, -46.4), (4.9, -44.6), (4.9, -36.6), (4.3, -35.4)]


def after_house(out):
    A = P('After_House'); out.append(A); o = mirror(HC); A.prism(o, lambda a, b: U(a, b)-.05, HB_-.05, 'grey', top=False, bottom=False); deck_plate(A, lip(o), HB_, .1, 'lino'); A.tube([(x*1.003, U(x, z)+.05, z) for x, z in o], .045, 5, 'grey', closed=True); rng = random.Random(12); a, b = HC[2], HC[3]; y0 = U(4.9, -40)
    doors(A, a, b, y0+.1, (.12, .5, .88), .68, 1.6); ports(A, a, b, 7.05, (.24, .36, .64, .76), .16); wall_gear(A, a, b, y0+.1, HB_-.12, [(t, .06) for t in (.12, .5, .88)], rng); ports(A, HC[1], HC[2], 7.05, (.3, .7), .16); ports(A, HC[0], HC[1], 7.05, (.5,), .16)
    A.push(T(0, y0+.05, -35.4)); A.box(3.4, 2.1, .1, 0, 1.1, 0, .03, 'grey'); [A.cube(.05, 2.0, .06, x, 1.1, .06, 'grey') for x in (-1.6, -.8, 0, .8, 1.6)]; [A.door(q*3.0, 0, 0, 'z+', .68, 1.6) for q in (-1, 1)]; A.pop(); A.push(T(0, U(0, -47.3)+.1, -47.3) @ RY(pi)); [A.door(q*1.9, 0, 0, 'z+', .68, 1.6) for q in (-1, 1)]; [A.port(q*.6, 1.7, 0, 'z+', .16) for q in (-1, 1)]; A.pop()
    for s in (1, -1):
        lines_on(A, side([(3.5, -47.2), (4.3, -46.3), (4.8, -44.55), (4.8, -36.65), (4.25, -35.5)], s), HB_, h=.95, every=1.4); A.rungs(s*4.92, y0+.2, HB_, -37.4, 'x+' if s > 0 else 'x-', .42, .34, .11); A.beam((s*.62, HB_+.05, -45.0), (s*.62, HB_+.05, -35.5), .1, .1, 'dark')
        for x, z, r, h in ((3.9, -44.2, .32, .95), (2.2, -46.2, .3, .9), (4.0, -36.8, .28, .85)): mushroom(A, s*x, HB_, z, r, h)
        hatch(A, s*1.9, HB_, -37.8, .85, 1.2) if s > 0 else None; A.locker(s*2.0, HB_, -36.2, 1.2, .7, .5, 0, 'grey'); cowl(A, s*3.0, HB_, -45.6, pi, .28, 1.4); raft(A, s*4.94, y0+.3, -42.7, s*pi/2, 2.0, 1.5)
    lines_on(A, [(3.5, -47.25), (-3.5, -47.25)], HB_, h=.95, every=1.4)


def mainmast(out):
    """Her mainmast: a stout post with two legs spread aft, plated webs between them, the pole stepped abaft its head; the crane that lifts her aeroplanes hinged at its foot."""
    M_ = P('Mainmast'); out.append(M_); H = 20.1; zf = -43.4; at = lambda s, v: (s*lerp(2.3, .42, (v-HB_)/(17.2-HB_)), v, lerp(-46.2, -44.9, (v-HB_)/(17.2-HB_))); M_.lathe([(.62, HB_-.02), (.62, HB_+.1), (.48, HB_+.2), (.42, 12), (.36, H-.5), (.42, H-.4), (.42, H-.1), (0, H)], 0, 0, zf, 'y', 28, 'grey'); [M_.ring(.46-.004*k, .03, 0, 9.4+2.2*k, zf, 'y', 26, 5, 'grey') for k in range(5)]
    for s in (1, -1):
        M_.tube([at(s, HB_-.02), at(s, 17.2)], .17, 13, 'grey'); M_.lathe([(.36, 0), (.36, .07), (.22, .2)], at(s, HB_)[0], HB_-.01, at(s, HB_)[2], 'y', 16, 'grey')
        for v in (10.4, 12.6, 14.8, 16.8):
            p = at(s, v); M_.rod(p, (0, v, zf), .07, 8, 'grey'); M_.lathe([(.2, -.1), (.22, -.08), (.22, .08), (.2, .1)], *p, 'y', 14, 'grey')
        for v0, v1 in ((10.4, 12.6), (12.6, 14.8), (14.8, 16.8)): M_.rod(at(s, v0), (0, v1, zf), .035, 6, 'grey'); M_.rod((0, v0, zf), at(s, v1), .035, 6, 'grey')
    for v in (10.4, 12.6, 14.8, 16.8): M_.rod(at(1, v), at(-1, v), .07, 8, 'grey')
    # stages on it: the after lamp's, the lookouts', the flat at the head of the legs
    for y, w, l0, l1 in ((11.2, 1.5, -47.0, -45.9), (17.3, 1.7, -46.5, -42.6)): o = mirror([(w*.7, l0), (w, l0+.4), (w, l1-.4), (w*.7, l1)]); deck_plate(M_, o, y, .08, 'grey'); lines_on(M_, [(w*.7, l1), (w, l1-.4), (w, l0+.4), (w*.7, l0), (-w*.7, l0), (-w, l0+.4), (-w, l1-.4), (-w*.7, l1)], y, h=.95, wires=2, every=1.0); [M_.beam((s*w*.8, y-.06, (l0+l1)/2), (s*.6, y-1.2, -45.4 if y < 12 else -44.4), .07, .1, 'grey') for s in (1, -1)]
    lamp60(M_, 0, 11.2, -46.45, pi); [glasses(M_, s*1.2, 17.3, -45.9, s*2.6) for s in (1, -1)]; pz = lambda v: -45.0-(v-17)*.03; us.pole(M_, (0, 15.2, pz(15.2)), (0, 36.3, pz(36.3)), table([(15, .2), (22, .16), (30, .1), (36.3, .05)]), 16); [M_.beam((0, v, zf), (0, v, pz(v)), .16, .3, 'grey') for v in (16.2, 18.8)]
    for y, hy, r in ((33.0, 2.3, .06), (18.4, 3.6, .08)): us.yard_on(M_, y, pz(y)-.12, hy, r, (.35, .6, .85)); [M_.rod((q*hy*.9, y, pz(y)-.12), (0, y+1.7, pz(y+1.7)), .013, 4, 'rail') for q in (-1, 1)]; [M_.lathe([(.02, 0), (.055, -.06), (.055, -.18), (0, -.23)], q*hy*t, y-.06, pz(y)-.12, 'y', 8, 'dark') for q in (-1, 1) for t in (.5, .75, .97)]
    v = HB_+.6
    while v < H-.4: M_.tube([(.2, v, zf+.36), (.2, v, zf+.56), (-.2, v, zf+.56), (-.2, v, zf+.36)], .014, 4, 'rail'); v += .35
    while v < 35: M_.tube([(-.16, v, pz(v)-.06), (-.16, v, pz(v)-.3), (.16, v, pz(v)-.3), (.16, v, pz(v)-.06)], .012, 4, 'rail'); v += .38
    M_.tube([(0, 26.6, pz(26.6)-.1), (0, 28.6, pz(28)-5.0)], .05, 8, 'grey'); M_.rod((0, 32.0, pz(32)), (0, 28.6, pz(28)-4.9), .012, 4, 'rail'); [(M_.lathe([(.1, 0), (.13, .05), (.13, .26), (.07, .32), (0, .34)], 0, y, pz(y)-.62, 'y', 14, 'brass'), M_.beam((0, y-.03, pz(y)), (0, y-.03, pz(y)-.75), .18, .05, 'grey')) for y in (22.4, 24.0, 30.2)]; M_.lathe([(.06, 0), (.06, .08), (0, .14)], 0, 36.28, pz(36.3), 'y', 10, 'grey')
    # the crane: hinged on the fore side of the post, its lattice jib stowed forward along her port side
    a, b = Vector((.5, HB_+1.35, zf+.6)), Vector((3.0, HB_+1.75, -31.4)); n = 12; u = (b-a).normalized(); sd = Vector((u[2], 0, -u[0])).normalized(); up = Vector((0, 1, 0)); w = lambda t: lerp(.42, .2, max(0, t-.45)/.55) if t > .45 else lerp(.16, .42, t/.45); R_ = [[tuple(a+(b-a)*(i/n)+sd*(p*w(i/n))+up*(q*w(i/n))) for p, q in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for i in range(n+1)]
    for k in range(4): M_.tube([r[k] for r in R_], .055, 7, 'grey')
    for i in range(n):
        for k in range(4): M_.rod(R_[i][k if (i+k) % 2 else (k+1) % 4], R_[i+1][(k+1) % 4 if (i+k) % 2 else k], .026, 5, 'grey'); M_.rod(R_[i][k], R_[i][(k+1) % 4], .026, 5, 'grey')
    M_.box(.6, .6, .6, *b, .06, 'grey'); M_.box(1.1, .7, .7, *(a-u*.1), .06, 'grey'); [M_.lathe([(.3, -.03), (.3, .03), (0, .03)], b[0]+q*.14, b[1]+.16, b[2]+.2, 'x', 18, 'dark') for q in (-1, 1)]; [M_.tube([(q*.2, H-.6, zf+.36), (q*.2+.12, HB_+2.75, zf+.62), tuple(b+up*.32+sd*q*.15)], .016, 4, 'rail') for q in (-1, 1)]; M_.box(.6, .16, .34, .12, HB_+2.75, zf+.56, .03, 'grey'); [M_.lathe([(.16, -.03), (.16, .03), (0, .03)], q*.2+.12, HB_+2.75, zf+.7, 'x', 14, 'dark') for q in (-1, 1)]; M_.box(.9, .8, 1.0, -.9, HB_+.45, zf+1.0, .05, 'grey'); M_.cyl(.26, .9, -.9, HB_+.95, zf+1.0, 'x', 18, .02, 'dark')
    z = -33.0; p = a+(b-a)*((z-a[2])/(b[2]-a[2])); v = U(2.8, z); [M_.beam((p[0]+e*.75, v, z), (p[0]+e*.35, p[1]-.3, z), .1, .1, 'grey') for e in (-1, 1)]; M_.beam((p[0]-.6, p[1]-.36, z), (p[0]+.6, p[1]-.36, z), .16, .14, 'wood')


# ---- her quarterdeck -------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); seams(F, -60.3, -47.8, 7)
    for sg in (1, -1):
        for z, w, r, hh in ((-49.6, 5.8, .32, .95), (-61.6, 4.2, .32, .95), (-64.4, 5.0, .3, .9), (-68.4, 3.6, .3, .9), (-73.0, 3.0, .28, .85), (-77.6, 3.2, .28, .85), (-82.4, 2.2, .26, .8), (-86.6, 1.7, .22, .7), (-58.6, 5.6, .28, .85)): mushroom(F, sg*w, U(w, z), z, r, hh)
        cowl(F, sg*2.6, U(2.6, -63.0), -63.2, pi, .28, 1.4); cowl(F, sg*2.2, U(2.2, -75.4), -75.4, pi, .24, 1.25); hosereel(F, sg*3.4, U(3.4, -70.6), -70.6, sg*pi/2, .4, .62); hosereel(F, sg*2.0, U(2, -80.4), -80.4, sg*pi/2, .34, .54)
        for x, z, w, l in ((2.8, -66.0, .85, 1.2), (5.4, -60.9, .85, 1.2), (2.4, -78.9, .8, 1.1)): hatch(F, sg*x, U(x, z), z, w, l)
        for z in (-50.6, -62.8, -75.0, -85.6): e = ME(z); a = math.atan2(ME(z-.4)-ME(z+.4), .8); chock(F, sg*(e-.22), U(e-.2, z), z, -sg*a, .95, .38)
        for z in (-52.8, -65.6, -78.0): e = ME(z); a = math.atan2(ME(z-.4)-ME(z+.4), .8); bitt(F, sg*(e-.85), U(e-.8, z), z, -sg*a, .15, .54, .78)
        us.paravane(F, sg*4.6, U(4.6, -57)+.44, -56.6, 0); charge_rack(F, sg*1.4, U(1.4, -86.0)-.01, -84.6, 4, pi/2); [F.lathe([(0, 0), (.24, .01), (.26, .05), (.26, 1.05), (.2, 1.16), (.08, 1.2), (.08, 1.3), (0, 1.31)], sg*.5, U(0, -90.2), -90.2, 'y', 20, 'grey')]
        F.locker(sg*3.6, U(3.6, -74.6), -74.4, 1.2, .7, .5, sg*pi/2, 'grey')
    for z, w, l in ((-64.8, .95, 1.4), (-70.0, .95, 1.4), (-76.8, .9, 1.3), (-83.6, .8, 1.1)): hatch(F, 0, U(0, z), z, w, l)
    z = -80.6; v = U(0, z); F.lathe([(.7, -.04), (.7, .07), (.56, .12), (.42, .24), (.33, .36), (.31, .74), (.37, .92), (.5, 1.0), (.5, 1.12), (.38, 1.2), (0, 1.24)], 0, v, z, 'y', 28, 'grey')
    K_.lines(F, fr(-48.4), fr(-88.0), 1.6, h=1.0); o = [(ME(z_)-.14, z_) for z_ in (-88.0, -89.4, -90.6)]+[(1.3, -91.5), (.5, -92.0)]; lines_on(F, whole(o), lambda x, z: U(x, z)-.01, h=1.0, every=1.3)
    z = -91.9; v = U(0, z); F.tube([(.28, v, z), (.28, v+5.4, z-1.4)], .045, 8, 'grey'); F.lathe([(.09, 0), (.09, .06), (0, .14)], .28, v+5.4, z-1.4, 'y', 10, 'grey'); [F.rod((.28+q*.5, v, z+.8), (.28, v+2.2, z-.57), .026, 6, 'grey') for q in (-1, 1)]


def rigging(out):
    w = P('Rigging'); out.append(w); fz = lambda y: 22.0-(y-17)*.142; mz = lambda v: -45.0-(v-17)*.03
    def aerial(A, B, sag=.8, n=14, ins=(.04, .96)):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .012, 4, 'rail')
        for t in ins:
            for d in (-.009, 0, .009): c = pt(t+d); w.lathe([(0, -.07), (.055, -.045), (.055, .045), (0, .07)], c[0], c[1], c[2], 'z', 7, 'dark')
    for s in (1, -1):
        for a, b in ((6.7, 2.2), (4.6, 1.5)): aerial((s*a, 29.35, fz(29.4)-.1), (s*b, 32.95, mz(33)-.12))
        aerial((s*2.4, 27.65, fz(27.7)-.1), (s*3.4, 18.35, mz(18.4)-.12), .6)
        for t in (.35, .5, .65, .8, .95): x = s*6.9*t; w.rod((x, 29.3, fz(29.4)-.1), (s*(4.2+2.3*t), D2+1.05, 18.3+.3*t), .01, 3, 'rail')
        w.rod((s*.1, 33.4, fz(33.4)), (s*2.8, D7+.9, 23.9), .013, 4, 'rail'); w.rod((s*.12, 30.6, fz(30.6)), (s*6.3, HT if False else U(6.3, 1.5)+.02, 1.0), .014, 4, 'rail'); w.rod((s*.06, 30, mz(30)), (s*4.75, HB_+.02, -45.2) if False else (s*5.6, U(5.6, -48.6)+.02, -48.8), .014, 4, 'rail'); w.rod((s*.06, 30, mz(30)), (s*6.8, U(6.8, -33.6)+.02, -33.8), .014, 4, 'rail')
        for v, z, x1, y1, z1 in ((15.0, 9.4, 6.9, U(6.9, 12.2)+.02, 11.6 if False else 12.2), (15.0, 4.2, 6.9, U(6.9, 0)+.02, .4), ): w.rod((s*2.4, v, z), (s*x1, y1, z1), .013, 4, 'rail')
        w.rod((s*1.4, 13.9, -7.0), (s*4.5, PA+.95, -4.3), .012, 4, 'rail'); w.rod((s*1.4, 13.9, -7.2), (s*6.8, U(6.8, -9)+.02, -8.8), .012, 4, 'rail')
    a, b = (0, 35.5, fz(35.6)), (.3, SH_(91.9)+5.6, 91.7); w.tube([(.3*t, lerp(a[1], b[1], t)-3.4*t*(1-t), lerp(a[2], b[2], t)) for t in [i/8 for i in range(9)]], .012, 4, 'rail'); aerial((0, 35.3, fz(35.6)), (0, 36.2, mz(36.3)), 1.2); a, b = (0, 36.2, mz(36.3)-.02), (.28, U(0, -91.9)+5.4, -93.3); w.tube([(.28*t, lerp(a[1], b[1], t)-3.0*t*(1-t), lerp(a[2], b[2], t)) for t in [i/8 for i in range(9)]], .012, 4, 'rail')
