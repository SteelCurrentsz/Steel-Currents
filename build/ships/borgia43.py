# RN Cesare Borgia (Remodeled)
"""Steel Currents: Naval Battles. The Cesare Borgia, an Italian large light cruiser that never was: twelve 152 mm in four triples, six 75 mm a side in round
houses on drums along her waist and four more behind shields, fourteen twin 37 mm, two quadruple banks of tubes under the break of her deck, one catapult on her
stern worked along a curved rail.

What stands where, how high and how broad was measured off five pictures of her supplied by the owner of the game, by working out where each was taken from; every
face here is drawn new, in plain greys. What the pictures don't show is the game's. Metres: x to port, z ahead of her middle, y over her waterline.

  python build/ships/run.py borgia43 assets/models/RN-Cesare-Borgia-blender.glb
  python build/ships/sheet.py borgia:borgia43"""
import borgia as old
from regia import *
import regia as rg, borgia_guns as bg, roma_fc as fc, roma_up as ru, roma as ro
from borgia43_lines import L, STATIONS, STERN, F0, T0
from hullform import FT
from parts import bilge_keel, rudder
from decks import *
import borgia_up as up
import types

FACE_JUDGE = True
P.port_seg = 12; P.door_seg = 2
K_ = Deck(L, None); ME = K_.ME; ZB = L.zb; FC = L.upper_y; FM = L.main_y
fr = lambda z: F0-z; hf = lambda v: (v+T0)/FT
def U(x, z): return L.deck(x, z)
def Q(x, z): return L.deck(x, z, True)
up.hers(U=U, Q=Q, ME=ME, FC=FC, FM=FM, L=L); fc.hers(L=L, U=U, ME=ME)
bind = lambda f: types.FunctionType(f.__code__, globals(), f.__name__, f.__defaults__)
scuttle, one_anchor = map(bind, (ro.scuttle, ro.one_anchor))
at, ccw, rail, plate, cir = up.at, up.ccw, up.rail, up.plate, up.cir
CZ, CV = -98.0, FM(-98.0)
UD_ = 7.07                                                                          # the sponsons' deck
KINDS = {**bg.KINDS}
SEATS = [('t152b', f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (z, v) in enumerate(up.TT)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(up.S75): SEATS.append(('s75h', f'Seventyfive_{s}{i+1}', sg*x, U(x, z)+.97 if z > ZB else 8.03, z, a))
    for i, (x, v, z, a) in enumerate(up.P75): SEATS.append(('s75o', f'Pedestal_{s}{i+1}', sg*x, (U(x, z) if v is None else v)+.03, z, sg*a))
    SEATS.append(('tt4b', f'Tubes_{s}', sg*up.TUBES[0], Q(*up.TUBES)+.02, up.TUBES[1], 0))
    for i, (x, v, z, a) in enumerate(up.A37): SEATS.append(('aa37i', f'Twin37_{s}{i+1}', sg*x, (U(x, z) if v is None else v)+.03, z, sg*a))
SHEET = {'main': ['t152b'], 'names': ['A', 'B', 'X', 'Y'], 'sec': ['s75h', 's75o'], 'secpieces': {'s75o': 'dp2'}, 'aa': [
    ('aa37i', '37 mm/54 Breda 1932', 37, .4, 3500, 'aa2', (-.17, 1.4), ['Her fourteen 37 mm/54 Breda twins: a pair on her forecastle, four pairs on and about her long house,', 'one on her after house, and a pair on her quarterdeck.'])]}
VIEWS = old.VIEWS
LAMPS = up.LAMPS
BF = [(200, 103.9, 'white'), (103.9, 98.08, 'red'), (98.08, 92.26, 'white'), (92.26, 86.44, 'red'), (86.44, 80.62, 'white'), (80.62, 74.8, 'red'), (74.8, 68.98, 'white'), (68.98, 63.16, 'red'), (63.16, 57.34, 'white'), (57.34, 51.52, 'red'), (51.52, 45.7, 'white'), (45.7, 39.88, 'red'), (39.88, -300, 'white')]
BA = [(200, -63.0, 'white'), (-63.0, -68.76, 'red'), (-68.76, -74.52, 'white'), (-74.52, -80.28, 'red'), (-80.28, -86.04, 'white'), (-86.04, -91.8, 'red'), (-91.8, -97.56, 'white'), (-97.56, -103.32, 'red'), (-103.32, -300, 'white')]
ZS, ZK = lambda x: 53-.84*abs(x), -69.2                                                            # her forecastle's bands stop at the breakwater either side of her foremost turret; those on her quarterdeck begin on a line straight across
def paint(x, z):
    if z < ZB: return 'deck' if z > ZK else next(m for a, b, m in BA if z-x > b)
    return 'deck' if z < ZS(x) else next(m for a, b, m in BF if z-x > b)
fc.paint = lambda x, z: 'grey'


def clip(poly, f):
    "what of a polygon lies where f >= 0"
    r = []
    for a, b in zip(poly, poly[1:]+poly[:1]):
        u, v = f(a), f(b)
        if u >= 0: r.append(a)
        if (u >= 0) != (v >= 0): t = u/(u-v); r.append(tuple(lerp(p, q, t) for p, q in zip(a, b)))
    return [p for i, p in enumerate(r) if math.dist(p, r[i-1]) > 1e-4]


def deck(p, top, n, bands, plain, slant=1.0):
    "her deck with the red and white bands let into it: one skin, each plate cut along the lines"
    rows = [[((2*j/n-1)*x, y+L.camber*x*(1-(2*j/n-1)**2), z) for j in range(n+1)] for x, y, z in top]
    def put(q, m):
        if len(q) >= 3: p.add(q, [tuple(range(len(q)))], m)
    for a, b in zip(rows, rows[1:]):
        for j in range(n):
            q = [a[j], a[j+1], b[j+1], b[j]]; q = [v for i, v in enumerate(q) if math.dist(v, q[i-1]) > 1e-5]
            if len(q) < 3: continue
            s = sum((u[0]*v[2]-v[0]*u[2]) for u, v in zip(q, q[1:]+q[:1])); q = q if s < 0 else q[::-1]
            put(clip(q, plain), 'deck'); q = clip(q, lambda v: -plain(v))
            if len(q) < 3: continue
            for hi, lo, m in bands:
                c = [v[2]-slant*v[0] for v in q]
                if max(c) <= lo or min(c) >= hi: continue
                put(clip(clip(q, lambda v: v[2]-slant*v[0]-lo), lambda v: hi-v[2]+slant*v[0]), m)


def build():
    out = []; H = P('Hull'); top, low, _ = L.shell(H, STATIONS, STERN, rows=34); H.crease = 40; out.append(H); D = P('Decks'); out.append(D); deck(D, top, 16, BF, lambda v: ZS(v[0])-v[2]); deck(D, low, 14, BA, lambda v: v[2]-ZK)
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t152b': 28, 's75h': 34, 's75o': 34})


def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K_.screws(K, [q(5.4, -56.0, -4.6, 6.4, -79.6, -4.55, ((-78.0, 3.5, 6.6),), 5.9), q(3.2, -73.0, -4.9, 3.2, -93.2, -4.55, ((-91.5, .9, 4.1),), 8.4)])
    rudder(K, [(-6.4, -95.9), (-4.6, -95.6), (-3.4, -95.6), (-1.6, -95.7)], [(-6.35, -103.85), (-3.6, -104.0), (-1.3, -104.0)], .7); K.lathe([(.45, -2.9), (.45, -.3)], 0, 0, -98.2, 'y', 20, 'hull'); fin(K)


# ---- on her side -----------------------------------------------------------------------------------------------------------------------------------------------------------------
def fin(K, z0=-31.8, z1=30.2, w=1.15):
    "her bilge keels, as the pictures from ahead and astern have them: broad blades standing out a little downward from the turn of her bilge, drawn to nothing at either end"
    n = 44
    for s in (1, -1):
        V = []
        for i in range(n+1):
            z = lerp(z0, z1, i/n); t = abs(2*i/n-1); d = w*(1-t**2.4)**.7+.02; y = -4.95+.5*t*t; x = L.half(z, y); V += [(s*(x-.12), y+.13, z), (s*(x-.12), y-.13, z), (s*(x+.93*d), y-.5*d-.025, z), (s*(x+.93*d), y-.5*d+.025, z)]
        K.add(V, [((4*i+k, 4*i+4+k, 4*i+4+(k+1) % 4, 4*i+(k+1) % 4) if s < 0 else (4*i+(k+1) % 4, 4*i+4+(k+1) % 4, 4*i+4+k, 4*i+k)) for i in range(n) for k in (1, 2, 3)], 'hull')


def on_side(out):
    F = P('Hull_Fittings'); out.append(F)
    for s in (1, -1):
        F.tube([(s*(ME(z)+.012), FC(z)+.016, z) for z in [lerp(ZB, 106.6, i/90) for i in range(91)]], .05, 6, 'grey'); F.tube([(s*(L.half(z, FM(z))+.012), FM(z)+.016, z) for z in [lerp(ZB, -105.0, i/60) for i in range(61)]], .05, 6, 'grey')
        # her belt: it stands out from her side in one step, dies into her plating under it and at either end
        n = 64; zz = [lerp(45, -51, i/n) for i in range(n+1)]; e = [.17*min(1, i/8, (n-i)/8) for i in range(n+1)]; x = lambda z, y: L.half(z, y); V = []
        for z, d in zip(zz, e): V += [(s*(x(z, 2.5)-.03), 2.5, z), (s*(x(z, 2.5)+d), 2.5, z), (s*(x(z, 1.2)+d*.75), 1.2, z), (s*(x(z, .05)+.012), .05, z), (s*(x(z, -.35)-.03), -.35, z)]
        for i in range(n):
            for j in range(4): a, b = 5*i+j, 5*i+j+1; f = (a, b, b+5, a+5); F.add([V[q] for q in f], [(0, 1, 2, 3) if s > 0 else (3, 2, 1, 0)], 'hull')
        for z in (96, 92.6, 89, 85.2, 81.4, 78, 74, 70.4, 66.6, 63, 59, 55.4, 51.6, 47.4, 43.6, 39.8, 36, 32.4, 28.6, 24.8, 21, 17.4): scuttle(F, s, z, FC(z)-1.0, .15)
        for z in [88-5.1*i for i in range(16)]+[2.6-3.4*i for i in range(3)]: scuttle(F, s, z, 3.85+max(0, z-20)*.012, .15)
        for z in [-7.6-3.4*i for i in range(29) if i != 27]: scuttle(F, s, z, FM(z)-1.0, .15)
        # curved tubes her boats are swung by, housed along her side; her long boom; the ladders triced up; a guard over her screws
        for z, e in ((72.5, 1), (42.5, 1), (38.1, 1), (29.5, 1), (17.9, 1), (-51.3, 1), (-56.7, 1), (-63.2, 1), (-101.0, 1)):
            t = lambda w: (FC if w > ZB else FM)(w)-.45; y = t(z); A_ = [(0, 0), (1.9, .05), (2.5, -.02), (2.85, -.3), (2.95, -.85)]; F.tube([(s*(L.half(z+e*a, y+b)+.11), y+b, z+e*a) for a, b in A_], .075, 8, 'grey'); F.cube(.16, .3, .3, s*(L.half(z, y)+.05), y, z, 'grey')
        q = [(s*(L.half(z, 3.35)+.2), 3.35, z) for z in [lerp(4.2, -5.9, i/10) for i in range(11)]]; F.tube(q, .13, 10, 'grey'); [F.cube(.36, .1, .16, a-s*.12, b-.17, c, 'grey') for a, b, c in q[1::4]]
        for z0, z1 in ((29.6, 22.0), (-40.4, -47.8)): y = 4.65; x = max(L.half(z, y) for z in (z0, z1))+.5; F.cube(.95, .05, 1.7, s*x, y+.03, z0-.85, 'wood'); [F.beam((s*(x+e), y, z0), (s*(x+e), y, z1), .06, .24, 'grey') for e in (-.36, .36)]+[F.cube(.66, .03, .2, s*x, y+.02, lerp(z0-1.8, z1, (k+.5)/18), 'wood') for k in range(18)]+[F.beam((s*(x-.9), y-.16, z), (s*(x+.3), y-.14, z), .08, .1, 'grey') for z in (z0-.5, (z0+z1)/2, z1+.5)]
        a = [(s*(L.half(z, y)+.1+.3*math.sin(pi*t)), y, z) for t, y, z in [(i/18, .9+1.45*math.sin(pi*i/18)**.7, lerp(-76.2, -81.8, i/18)) for i in range(19)]]; F.tube(a, .09, 8, 'grey')
        for z in (-83.3, -94.0): x = L.half(z, FM(z)-.5)+.14; F.push(T(s*x, FM(z)-.55, z) @ RY(s*pi/2)); F.ring(.36, .085, 0, 0, .05, 'z', 24, 7, 'red'); F.pop()
        for z0, z1 in ((105.6, 32.0), (30.5, 21.0), (19.4, 15.6)): pts = [(s*(ME(z)-.1), z) for z in [z0+(z1-z0)*i/max(2, round(abs(z1-z0)/3)) for i in range(max(2, round(abs(z1-z0)/3))+1)]]; rail(F, pts, lambda x, z: U(x, z)+.02, .95, 2, 1.7)
        for z0, z1 in ((-20.0+.5*0-10.0, -41.2), (-42.6, -71.5), (-73.5, -87.0), (-88.5, -103.8)): n = max(2, round(abs(z1-z0)/3)); rail(F, [(s*(L.half(z, FM(z))-.1), z) for z in [lerp(z0, z1, i/n) for i in range(n+1)]], lambda x, z: Q(x, z)+.02, .95, 2, 1.7)
    [one_anchor(F, s, -98.9, 3.4, .68) for s in (1, -1)]
    # the star at her stem
    zs = L.z(1.25)+.2; o = [((.34 if k % 2 == 0 else .14)*math.sin(pi*k/5), 5.55+(.34 if k % 2 == 0 else .14)*math.cos(pi*k/5)) for k in range(10)]; F.add([(x, y, zs+(y-5.55)*.42) for x, y in o]+[(x, y, zs-.3) for x, y in o], [tuple(range(10))[::-1]]+[(k, (k+1) % 10, 10+(k+1) % 10, 10+k) for k in range(10)], 'brass')
    # the end of her upper deck
    E = P('Break'); out.append(E); xs = [lerp(-1, 1, i/16) for i in range(17)]; V = [(L.half(ZB, y)*u*.999, y if j else Q(L.half(ZB, y)*u, ZB)-.1, ZB) for j, y in enumerate([lerp(FM(ZB)-.1, FC(ZB)-.02, i/6) for i in range(7)]) for u in xs]; V[6*17:] = [(x, U(x, ZB+.01), z) for x, y, z in V[6*17:]]
    E.add(V, [(j*17+i, (j+1)*17+i, (j+1)*17+i+1, j*17+i+1) for j in range(6) for i in range(16)], 'grey')


# ---- her decks' gear ---------------------------------------------------------------------------------------------------------------------------------------------------------------
def anchor(F, a, b):
    "a stockless anchor housed over her deck's edge: its crown `a` stands upright at the fore end, a fluke runs aft from its head and another from its foot, its shank goes in over the deck to `b`; all on a dark bed let down into her side"
    (x0, z0), (x1, z1) = a, b; s = 1 if x0 > 0 else -1; yd = U(ME(z0)-.1, z0); c = yd-.22; B = (x1, U(x1, z1)+.3, z1)
    H = [(-1.02, .1, .14), (-.95, .2, .26), (-.5, .26, .34), (0, .28, .38), (.5, .26, .34), (.95, .2, .26), (1.02, .1, .14)]; V = [(x0+p*w, c+h, z0+q*d) for h, w, d in H for p, q in ((1, .3), (.45, 1), (-.45, 1), (-1, .3), (-1, -.7), (1, -.7))]; n = len(H)
    F.add(V, [(6*i+k, 6*i+(k+1) % 6, 6*i+6+(k+1) % 6, 6*i+6+k)[::-1] for i in range(n-1) for k in range(6)]+[tuple(range(6)), tuple(range(6*n-6, 6*n))[::-1]], 'dark'); F.beam((x0-.33, c, z0+.02), (x0+.33, c, z0+.02), .1, .8, 'dark')
    for q in (-1, 1):
        R = []; m = 10
        for i in range(m+1): t = i/m; w = .3*(1-.25*t)*(1-max(0, (t-.62)/.38)**2.2)**.5+.015; th = .1*(1-.75*t)+.012; x = x0+s*(.12+.38*t*t); y = c+q*(.72+.16*math.sin(pi*t*.8)); z = z0-.1-1.75*t; R += [(x+e*th+s*q*k*w*.45, y+k*w, z) for e, k in ((1, -1), (1, 1), (-1, 1), (-1, -1))]
        F.add(R, [(4*i+k, 4*i+4+k, 4*i+4+(k+1) % 4, 4*i+(k+1) % 4) for i in range(m) for k in range(4)]+[(4*m, 4*m+3, 4*m+2, 4*m+1)], 'dark')
    F.tube([(x0, c, z0-.2), (x0-s*.1, c+.45, z0-.9), B], .15, 10, 'dark'); F.ring(.24, .06, B[0], B[1], B[2]-.18, 'x', 16, 6, 'dark'); F.box(.5, .24, .3, B[0], B[1]-.24, B[2]+.9, .03, 'dark')
    # the bed: her deck's edge dips and her side swells out under it, fading out fore and aft
    zz = [lerp(z0+.9, z0-3.4, i/10) for i in range(11)]; R = []
    for k, z in enumerate(zz): g = math.sin(pi*k/10)**.7 if 0 < k < 10 else 0; yd = U(ME(z)-.05, z); R += [(s*(L.half(z, yd-2.2)+.0), yd-2.2, z), (s*(L.half(z, yd-1.45)+.34*g), yd-1.45, z), (s*(L.half(z, yd-.7)+.3*g+.015), yd-.7, z), (s*(ME(z)+.1*g+.01), yd+.02, z), (s*(ME(z)-.55), yd+.05, z)]
    G = [(i*5+j, i*5+j+1, (i+1)*5+j+1, (i+1)*5+j) for i in range(10) for j in range(4)]; G = G if s < 0 else [g[::-1] for g in G]; F.add(R, [g for n, g in enumerate(G) if not (8 <= n < 32 and n % 4) and n % 4 != 3], 'hull'); F.add(R, [g for n, g in enumerate(G) if 8 <= n < 32 and n % 4], 'dark')

def chain(F, x0, z0, x1, z1): n = max(6, round(math.dist((x0, z0), (x1, z1))*3)); f = lambda t: (lerp(x0, x1, t), lerp(z0, z1, t)); F.cable([(f(i/n)[0], U(*f(i/n))+.14, f(i/n)[1]) for i in range(n+1)], .1)
def cap(F, x, z, k=1.0):
    "the cable holders: a dark waisted drum, its top in the band's own colour, a wheel on it"
    y = U(x, z); F.lathe([(.8*k, -.03), (.8*k, .06), (.62*k, .1), (.52*k, .35), (.5*k, .7), (.58*k, .95), (.66*k, 1.0)], x, y, z, 'y', 32, 'dark'); F.lathe([(.66*k, 1.0), (.7*k, 1.03), (.7*k, 1.2), (.62*k, 1.26), (0, 1.28)], x, y, z, 'y', 32, paint(x, z)); F.ring(.3*k, .03, x, y+1.36, z, 'y', 20, 5, 'dark'); F.cyl(.06, .12, x, y+1.32, z, 'y', 10, .01, 'dark')
def bitts(F, x, z, yaw=0.0, d=.62, r=.25, h=.82):
    m = 'dark'; y = U(x, z)
    with F.at(T(x, y, z) @ RY(yaw)):
        F.box(d*2+.6, .1, .8, 0, .04, 0, .03, paint(x, z)); [F.lathe([(r, .05), (r, h*.7), (r*1.2, h*.76), (r*1.2, h*.9), (r*.95, h), (0, h+.01)], q*d, 0, 0, 'y', 20, m) for q in (-1, 1)]
def lead(F, s, z, l=1.15):
    "a fairlead of two horns at her deck's edge"
    x = ME(z)-.22; yaw = math.atan2(ME(z-.6)-ME(z+.6), 1.2)*s
    with F.at(T(s*x, U(x, z), z) @ RY(-yaw)): F.box(.36, .12, l, 0, .05, 0, .03, 'dark'); [F.tube([(0, .1, q*l*.44), (0, .42, q*l*.44), (0, .5, q*l*.3), (0, .44, q*l*.12)], .09, 8, 'dark') for q in (-1, 1)]
def wheel(F, x, z, h=.95):
    y = U(x, z); F.lathe([(.16, 0), (.16, .05), (.07, .1), (.07, h), (0, h)], x, y, z, 'y', 10, paint(x, z)); F.ring(.32, .03, x, y+h, z, 'y', 22, 5, 'red' if paint(x, z) != 'red' else 'white'); [F.rod((x-.31*math.cos(a), y+h, z-.31*math.sin(a)), (x+.31*math.cos(a), y+h, z+.31*math.sin(a)), .015, 4, 'dark') for a in (0, pi/2)]


def gear(out):
    F = P('Forecastle'); out.append(F); b = U(0, 106.6)
    for a, b_ in (((4.0, 101.4), (3.35, 97.3)), ((-4.0, 101.4), (-3.35, 97.3)), ((-5.3, 94.3), (-4.5, 90.2))): anchor(F, a, b_)
    for x, z, k in ((1.95, 87.15, 1.15), (-1.95, 87.15, 1.15), (-1.95, 75.1, 1.15), (3.1, 59.8, .8), (-3.1, 59.8, .8)): cap(F, x, z, k)
    for x, z in ((-2.2, 94.2), (2.2, 94.2), (-2.2, 82.2)):
        y = U(x, z); F.lathe([(.6, -.03), (.6, .05), (.46, .08), (.45, 1.0)], x, y, z, 'y', 24, 'dark'); F.lathe([(.45, 1.0), (.47, 1.02), (.47, 1.1), (.4, 1.14), (0, 1.15)], x, y, z, 'y', 24, paint(x, z)); F.box(.4, .34, .5, x, y+.2, z+.72, .08, 'dark')
    for c in ((3.35, 97.0, 2.35, 88.0), (1.45, 92.0, 1.45, 88.0), (-3.35, 97.0, -2.35, 88.0), (-1.45, 92.0, -1.45, 88.0), (-4.5, 90.0, -2.4, 76.0), (-1.45, 80.0, -1.45, 76.0)): chain(F, *c)
    for x, z, a in ((-.6, 97.6, pi/2), (.65, 97.5, pi/2), (-5.35, 83.4, 1.45), (5.2, 84.3, -1.45), (-1.2, 68.2, pi/2), (1.2, 68.2, pi/2), (-7.05, 65.7, 1.45), (7.05, 65.7, -1.45), (-8.0, 51.3, 1.48), (8.0, 51.3, -1.48)): bitts(F, x, z, a)
    for x, z in ((-1.0, 101.5), (-.35, 93.8), (.3, 90.6), (-2.8, 85.5), (2.8, 85.5), (-3.4, 76.3), (2.7, 77.7), (-4.6, 67.8), (4.7, 67.8), (-7.1, 62.7), (7.1, 62.7), (-.3, 61.9), (.3, 59.4), (-7.1, 56.8), (7.1, 56.8), (-7.7, 45.0), (7.7, 45.0), (-4.0, 37.0), (4.0, 37.0)): fc.mushroom(F, x, z, .36, .66)
    for x, z in ((.4, 100.7), (-.45, 95.7), (.4, 81.2), (2.2, 76.1), (-1.2, 65.7), (1.2, 65.7), (-2.65, 42.4), (2.65, 42.4), (4.0, 38.2), (-4.0, 38.2)): hatch(F, x, U(x, z)+.02, z, .9, 1.15)
    for x, z, a in ((1.25, 79.1, 0), (-2.5, 71.6, 0), (0, 52.9, 0), (3.4, 51.0, .45), (-3.4, 51.0, -.45), (2.55, 39.5, .45), (-2.55, 39.5, -.45)): up.drumwarp(F, x, z, a)
    for x, z in ((-.65, 84.9), (.65, 84.9), (-.65, 73.1), (-1.0, 59.7), (1.0, 59.7)): wheel(F, x, z)
    for s in (1, -1):                                                                                                          # the long fairlead at her bow: a low bed, four rollers, horns at its after end
        zz = [105.9-.3*i for i in range(12)]; F.tube([(s*(ME(z)-.16), U(ME(z)-.16, z)+.1, z) for z in zz], .17, 8, 'dark'); [F.lathe([(.2, 0), (.15, .1), (.15, .28), (.22, .36), (0, .42)], s*(ME(z)-.16), U(ME(z)-.16, z)+.12, z, 'y', 14, 'dark') for z in (105.7, 105.1, 104.5, 103.9)]; lead(F, s, 103.1)
    for s, z in ((1, 88.3), (-1, 88.3), (1, 68.1), (-1, 68.1), (1, 47.7), (-1, 47.7)): lead(F, s, z)
    # her breakwater: straight in from her side on either hand to the ring of her foremost turret, knees behind it
    for s in (1, -1):
        xo = ME(45.7)-.2; X = [lerp(xo, 2.15, i/16) for i in range(17)]; w = [(s*x, 53-.84*x) for x in X]; w = w if s > 0 else w[::-1]; hh = .55; F.wall(w, lambda x, z: U(x, z)-.04, lambda x, z: U(x, z)+hh, .07); F.tube([(x, U(x, z)+hh, z) for x, z in w], .07, 6, 'grey')
        for x in (8.4, 7.6, 6.8, 5.8, 4.9, 3.9, 3.0): z = 53-.84*x; F.beam((s*x, U(x, z)+hh-.08, z-.05), (s*(x-.35), U(x, z)+.02, z-.42), .05, .1, 'grey')
        F.box(1.5, .5, .4, s*5.0, U(5, 48.4)+.28, 48.4, .04, 'grey', RY(s*.7))
        up.gig(F, s*4.75, U(4.75, 44.9), 44.9, 0, 4.1, 1.5, .6); [F.beam((s*(6.12+e), U(6, 38)+.16, 40.0-.7*abs(e-.37)), (s*(6.12+e), U(6, 38)+.16, 35.4+.5*abs(e-.37)), .12, .12, 'grey') for e in (0, .37, .74)]; [F.box(1.1, .1, .16, s*6.5, U(6.5, z)+.07, z, .02, 'grey') for z in (39.0, 36.4)]
        # a minesweeping float on its bed beside the second turret
        y = U(4, 35)+.5; F.lathe([(0, -1.0), (.16, -.9), (.26, -.6), (.28, .3), (.2, .8), (0, 1.0)], s*4.1, y, 34.9, 'z', 16, 'grey'); F.box(.9, .05, .5, s*4.1, y+.05, 34.9, .02, 'grey'); F.box(.5, .05, .3, s*4.1, y, 33.95, .01, 'grey'); [F.box(.5, .26, .12, s*4.1, y-.34, z, .02, 'grey') for z in (34.4, 35.4)]
    F.tube([(0, b-.02, 107.0), (0, 14.7, 107.6)], .07, 8, 'grey'); [F.lathe([(.1, 0), (.1, .16), (0, .2)], 0, y, 107.3, 'y', 10, 'grey') for y in (11.0, 12.8)]; F.lathe([(.09, 0), (0, .12)], 0, 14.7, 107.6, 'y', 10, 'grey'); [F.rod((q*.55, U(.5, 105.6), 105.6), (0, b+2.6, 107.2), .028, 4, 'grey') for q in (-1, 1)]
    G = P('Quarterdeck'); out.append(G)
    for s in (1, -1):
        up_y = lambda x, z: Q(x, z); cap(G, s*3.35, -66.7, .95); x, z = s*3.4, -70.9; y = Q(x, z); G.lathe([(.6, -.03), (.6, .05), (.46, .08), (.45, 1.0)], x, y, z, 'y', 24, 'dark'); G.lathe([(.45, 1.0), (.47, 1.02), (.47, 1.1), (.4, 1.14), (0, 1.15)], x, y, z, 'y', 24, paint(x, z)); G.box(.4, .34, .5, x, y+.2, z-.72, .08, 'dark')
        bitts(G, s*7.65, -71.8, s*-1.5); bitts(G, s*5.2, -91.1, s*-1.45); [lead(G, s, z) for z in (-74.2, -89.6, -97.6, -102.4, -104.1)]; [fc.mushroom(G, s*x, z, .3, .6) for x, z in ((3.4, -79.0), (3.4, -94.1))]; wheel(G, s*2.9, -57.5); hatch(G, s*3.4, Q(3.4, -60)+.02, -60.0, 1.4, .9)
        # the rails a seaplane's trolley runs on, out either side of her middle and across her after end
        q = [(s*2.12, -57.8), (s*2.15, -69), (s*2.3, -69.05), (s*2.3, -80.2), (0, -80.2)]; G.tube([(x, Q(x, z)+.05, z) for x, z in q], .05, 4, 'dark')
        q = [(s*4.6, -69.3), (s*5.72, -85.0)]; f = lambda t: (lerp(q[0][0], q[1][0], t), Q(4, lerp(q[0][1], q[1][1], t))+.34, lerp(q[0][1], q[1][1], t)); ts = [0]+[t for t in [i/60 for i in range(1, 60)] if paint(*f(t)[::2]) != paint(*f(t-1/60)[::2])]+[1]; [G.tube([f(t0), f(t1)], .13, 10, paint(*f((t0+t1)/2)[::2])) for t0, t1 in zip(ts, ts[1:])]; [G.box(.34, .28, .26, lerp(q[0][0], q[1][0], t), Q(4, lerp(q[0][1], q[1][1], t))+.13, lerp(q[0][1], q[1][1], t), .03, 'grey') for t in (.06, .5, .94)]
    for x, z in ((-.9, -99.9),): fc.mushroom(G, x, z, .32, .6)
    for x, z, a, b in ((1.2, -88.6, 1.4, 1.0), (.9, -100.8, .8, .8))+tuple((s*x, z, a, b) for s in (1, -1) for x, z, a, b in ((3.4, -45.2, .8, .8), (3.4, -48.6, .8, .8), (5.5, -47.3, 1.4, .9))): hatch(G, x, Q(x, z)+.02, z, b, a)
    up.drumwarp(G, 4.35, -53.3, 0); up.drumwarp(G, -4.35, -53.3, 0); up.drumwarp(G, -.5, -46.5, 0); [fc.mushroom(G, x, z, .3, .5) for x, z in ((-2.1, -45.9), (-3.95, -55.3), (3.5, -51.9), (3.5, -56.3))]
    for s in (1, -1):
        x = 7.4; G.lathe([(.3, 0), (.3, .06), (.2, .1), (.2, .9), (.26, .95), (.26, 1.05), (0, 1.1)], s*x, Q(x, -46.5), -46.5, 'y', 16, 'dark'); G.tube([(s*7.0, Q(7, -46.7)+.35, -46.7), (s*7.0, Q(7, -51.3)+.35, -51.3)], .09, 8, 'grey'); [G.box(.24, .3, .2, s*7.0, Q(7, z)+.13, z, .03, 'grey') for z in (-47.6, -50.4)]
        with G.at(T(s*4.05, Q(4.05, -43.4), -43.4) @ RY(0 if s > 0 else pi)): [G.box(.12, .05, 1.7, e, .46, 0, .01, 'wood') for e in (-.2, 0, .2)]; [G.box(.05, .1, 1.7, -.32-.05*k, .62+.17*k, 0, .01, 'wood') for k in range(3)]; [G.tube([(.25, 0, z), (.2, .44, z), (-.28, .44, z), (-.42, 1.05, z)], .025, 5, 'dark') or G.rod((-.28, .44, z), (-.3, 0, z), .025, 5, 'dark') for z in (-.7, .7)]
    for s, z in ((1, -31.2), (1, -52.5), (-1, -31.2), (-1, -52.5)): bitts(G, s*(L.half(z, FM(z))-.75), z, pi/2)
    G.tube([(0, FM(-106)-.02, -106.0), (0, 14.7, -106.9)], .07, 8, 'grey'); G.lathe([(.09, 0), (0, .12)], 0, 14.7, -106.9, 'y', 10, 'grey'); [G.rod((q*.5, FM(-104.8), -104.8), (0, FM(-106)+2.3, -106.2), .028, 4, 'grey') for q in (-1, 1)]
    # the turntable of her catapult, and the curved rail its long end rides on
    y = CV; G.lathe([(1.35, -.02), (1.35, .14), (1.25, .18), (1.0, .18), (1.0, .06), (0, .06)], 0, y, CZ, 'y', 44, 'grey'); o = [(6.85, -87.7), (5.1, -86.75), (3.1, -86.05), (1.1, -85.72), (-1.1, -85.72), (-3.1, -86.05), (-5.1, -86.75), (-6.85, -87.7)]
    o = up.smooth_(o, 3); [G.prism(ccw([(o[i][0]+.1*o[i][0]/22, o[i][1]-.1), (o[i+1][0]+.1*o[i+1][0]/22, o[i+1][1]-.1), (o[i+1][0], o[i+1][1]+.1), (o[i][0], o[i][1]+.1)]), lambda a, b: Q(a, b)-.03, lambda a, b: Q(a, b)+.3, paint(*o[i])) for i in range(len(o)-1)]; [G.box(.12, .9, .8, x, Q(x, z)+.02, z, .03, 'grey', RY(.3 if x > 0 else -.3)) for x, z in (o[0], o[-1])]
    [G.cyl(.14, .5, .55*c, y+.3, CZ+.55*d, 'y', 14, .01, 'grey') for c in (-1, 1) for d in (-1, 1)]


def ahead(f, d):
    "a part's pieces set d metres further forward than it draws them"
    def g(out):
        n = len(out); f(out)
        for p in out[n:]: p.V = [(x, y, z+d) for x, y, z in p.V]
    g.__name__ = f.__name__; return g
PARTS = [underwater, on_side, gear, up.barbettes, up.sponsons, up.houses, ahead(up.tower_low, .4), ahead(up.tower_high, .4), up.foremast, up.funnels, up.gallery, up.mainmast, up.after_tower, up.boats, up.rigging]


if __name__ == '__main__':
    import traceback
    for f in PARTS:
        o = []
        try: f(o); print(f.__name__, [(p.name, len(p.F)) for p in o])
        except Exception: print('XX', f.__name__, traceback.format_exc().splitlines()[-5:])
    for k in ('t152b', 's75h', 's75o', 'tt4i', 'aa37i'): print(k, k in KINDS)
