"""Steel Currents: Naval Battles. KMS Hagen (Remodeled), an O-class battlecruiser as the owner's pictures have her: the raiders Plan Z called for in 1939, three of them
ordered and none laid down. Nine 30.5 cm in three triples, fourteen 12.8 cm in seven twins, two banks of four tubes in hollows in her sides, 5.5 cm twins on the roofs of
Bruno and Caesar, on a stand by her bridge and on one by her after funnel, fourfold 3 cm and 2 cm all about her.

Her hull (hagen_lines.py), her bridge, tower, funnels, boats, masts and the gear on her decks were traced off five pictures through a solved camera each (hagen_up.py draws
what stands above her weather deck; what she has in common with the Hildebrand is in raider_up.py). *Worked out*: her guns, which are the game's own. Metres: z from her
middle, y from her waterline. Her big searchlights are the game's own (shared/lampSeats.js), and so is her catapult's car."""
from common import *
from decks import Deck
from kriegsmarine import *
from parts import bilge_keel, rudder
import kriegsmarine as km
import kurfurst as kf
import hannover as hv
import hagen_up as up, raider_up as ru
from hannover_up import plate_, rail_, deck_, arc, both, ladder, reel, chest, boxes, louvre
from traced import body as body_
from scharnhorst_up import ringbuoy, at_
from hagen_lines import L, STATIONS, STERN, M as FEET, F as FR

CAM = .012; K_ = Deck(L, CAM); MD, ME = K_.MD, K_.ME
def on(x, z): return MD(x, z)
LAMPS = []; S2_ = (1, -1); DRT = 8.95
POCKET = (-11.15, -1.15, 3.22, 5.42)                                     # the hollow in her side for the tubes: aft, forward, its floor, its head
CORNER = 0                                                                # how far its corners are rounded (the Hildebrand's are)

# ---- her mountings ------------------------------------------------------------------------------------------
less = hv.less
KINDS = {**km.KINDS, **{n: (less(k, km.KINDS[n][0]), km.KINDS[n][1]) for n, k in (('t305t', 1.0), ('t305tf', 1.0), ('dp128', .85))}, 'tt4n': (less(.84, km.KINDS['tt4h'][0]), 4)}      # (to the size they have in the pictures)
TT = [(57.15, 7.75), (39.15, 10.5), (-73.3, 7.1)]; RR = 5.55
D1 = up.DL
S12 = [(11.9, 11.3, None, 0), (12.2, 2.4, 9.25, 0), (9.75, -42.8, None, pi)]; S12C = (-56.6, 8.25)
S55 = [(8.25, 11.7, 12.58), (7.0, -33.0, 13.01)]
S30 = [(9.75, 36.75, None, .5), (6.0, 28.9, D1, .7), (3.0, 24.9, up.DW+.06, .4), (2.55, 19.6, up.DX+.06, .6), (4.1, 18.1, 24.06, .8), (5.45, -38.9, 13.01, 2.3)]; S30C = (0, 21.25, up.DX+.5, 0)
S20 = [(5.05, 15.5, 20.33, 1.0), (3.72, 13.7, 27.01, .9), (3.6, 10.7, 27.01, 2.0), (2.72, -4.55, 17.3, 2.5), (3.84, -94.4, None, 2.6)]
TUBES = (12.75, 3.25, -7.35)
up.GUNS.update({'dp128': S12, 'aa55': S55, 'aa30q': S30+[S30C], 'aa20q': S20})
SEATS = [('t305t', 'Turret_1', 0, TT[0][1], TT[0][0], 0), ('t305tf', 'Turret_2', 0, TT[1][1], TT[1][0], 0), ('t305tf', 'Turret_3', 0, TT[2][1], TT[2][0], pi)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, v, a) in enumerate(S12): SEATS.append(('dp128', f'Five_{s}{i+1}', sg*x, on(x, z)+.25 if v is None else v, z, a))
    for i, (x, z, v) in enumerate(S55): SEATS.append(('aa55', f'Flak55_{s}{i+1}', sg*x, v, z, sg*pi/2))
    for i, (x, z, v, a) in enumerate(S30): SEATS.append(('aa30q', f'Flak30_{s}{i+1}', sg*x, (on(x, z) if v is None else v)+.02, z, sg*a))
    for i, (x, z, v, a) in enumerate(S20): SEATS.append(('aa20q', f'Vierling_{s}{i+1}', sg*x, (on(x, z)+.05 if v is None else v)+.02, z, sg*a))
    SEATS.append(('tt4n', f'Tubes_{s}', sg*TUBES[0], TUBES[1], TUBES[2], 0))
SEATS += [('dp128', 'Five_C', 0, S12C[1], S12C[0], pi), ('aa30q', 'Flak30_C', 0, S30C[2]+.02, S30C[1], 0)]
SHEET = {'main': ['t305t', 't305tf'], 'sec': ['dp128'], 'names': ['Anton', 'Bruno', 'Caesar'], 'aa': [
    ('aa55', '5.5 cm Gerät 58', 55, 1.0, 6000, 'aa55', (-.17, 1.57), ['Her 5.5 cm twins: one a side by her bridge and one by her after funnel. (Two more ride on the roofs of Bruno and Caesar', 'and are drawn with them.)'], 'dp'),
    ('aa30q', '3 cm Flak 103/38', 30, .25, 3000, 'aa30', (-.17, 1.57), ['Thirteen fourfold 3 cm: abreast Bruno, on her bridge and before her tower, up her tower and by her mainmast.']),
    ('aa20q', '2 cm Flakvierling 38', 20, .1, 2000, 'aa20q', (-.17, 1.57), ['And ten fourfold 2 cm, in the wings of her bridge, in her foretop, abaft her fore funnel and on her quarterdeck.'])]}
VIEWS = {**kf.VIEWS, 'mid': ((52, 34, 20), (0, 12, -4), 46), 'mid2': ((-50, 32, -52), (0, 12, -22), 44), 'fun': ((34, 38, -40), (0, 15, -12), 44), 'after': ((38, 32, -88), (0, 12, -46), 38), 'cat': ((34, 20, -10), (0, 8, -19), 44), 'tubes': ((40, 14, 6), (13, 6, -6), 30)}


def hers(): [setattr(hv, k, v) for k, v in (('on', on), ('ME', ME), ('MD', MD), ('K_', K_), ('L', L))]
def build():
    LAMPS.clear(); up.LAMPS.clear(); up.MD = on; keep = {k: getattr(hv, k) for k in ('on', 'ME', 'MD', 'K_', 'L')}; hers(); out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=48, camber=CAM, across=12, paint=lambda z: 'wood' if z < 125.6 else 'deck'); H.crease = 40; [pierce(H, s) for s in S2_]; out.append(H)
    underwater(out); sides(out); pockets(out); forecastle(out); barbettes(out); up.lower(out); up.bridge(out); up.tower(out); up.fore_funnel(out); up.after_funnel(out); up.waist(out); up.after(out); up.mainmast(out); deck_gear(out); quarterdeck(out); rigging(out)
    LAMPS.extend(up.LAMPS); [setattr(hv, k, v) for k, v in keep.items()]; return out, stand(out, SEATS, KINDS, crease_by={'t305tf': 28, 't305t': 28, 'dp128': 28})


def pierce(H, s):
    "opens the hollow in her side: every face of her shell that crosses its edge is cut along it, and what lies inside is taken out"
    za, zf, y0, y1 = POCKET; lim = [(2, za, 1), (2, zf, -1), (1, y0, 1), (1, y1, -1)]; F, M = [], []
    def cut(q, ax, v, f):
        "the part of a polygon within a limit, and the part beyond it"
        a, b = [], []; n = len(q)
        for i in range(n):
            p0, p1 = q[i], q[(i+1) % n]; d0, d1 = f*(p0[ax]-v), f*(p1[ax]-v)
            if d0 >= 0: a.append(p0)
            if d0 <= 0: b.append(p0)
            if d0*d1 < 0: t = d0/(d0-d1); c = tuple(p0[j]+(p1[j]-p0[j])*t for j in range(3)); a.append(c); b.append(c)
        return a if len(a) > 2 else None, b if len(b) > 2 else None
    for f, m in zip(H.F, H.M):
        q = [tuple(H.V[i]) for i in f]
        if min(s*p[0] for p in q) < 9 or max(p[2] for p in q) <= za or min(p[2] for p in q) >= zf or max(p[1] for p in q) <= y0 or min(p[1] for p in q) >= y1: F.append(f); M.append(m); continue
        for ax, v, d in lim:
            q, r = cut(q, ax, v, d)
            if r: k = len(H.V); H.V.extend(r); F.append(tuple(range(k, k+len(r)))); M.append(m)
            if not q: break
    H.F[:] = F; H.M[:] = M
def quad_(A, k, u, v, s):
    "one thin slip of her plating across a corner, facing outboard"
    n = (Vector(u)-Vector(k)).cross(Vector(v)-Vector(k)); A.add([k, u, v], [(0, 1, 2) if n.x*s > 0 else (2, 1, 0)], 'grey')
def ring_order(r, zc, yc): return sorted(r, key=lambda p: math.atan2((p[1]-yc), (p[2]-zc)/5))
def pockets(out):
    "the two hollows: floor, head, back and ends, a rim round each mouth, the ring the tubes turn on"
    A = P('Tube_Hollows'); out.append(A); za, zf, y0, y1 = POCKET
    for s in S2_:
        x0 = TUBES[0]-3.15; zz = [lerp(za, zf, i/16) for i in range(17)]; X = lambda z, y: s*(L.half(z, y)+.012)
        quad = lambda a, b, c, d, n, m='grey': A.add([a, b, c, d], [(0, 1, 2, 3) if (Vector(b)-Vector(a)).cross(Vector(c)-Vector(a)).dot(Vector(n)) > 0 else (3, 2, 1, 0)], m)
        for a, b in zip(zz, zz[1:]): quad((s*x0, y0, a), (X(a, y0), y0, a), (X(b, y0), y0, b), (s*x0, y0, b), (0, 1, 0), 'deck'); quad((s*x0, y1, a), (X(a, y1), y1, a), (X(b, y1), y1, b), (s*x0, y1, b), (0, -1, 0))
        quad((s*x0, y0, za), (s*x0, y0, zf), (s*x0, y1, zf), (s*x0, y1, za), (s, 0, 0))
        for z, n in ((za, 1), (zf, -1)): quad((s*x0, y0, z), (X(z, y0), y0, z), (X(z, y1), y1, z), (s*x0, y1, z), (0, 0, n))
        r = [(X(z, y0), y0, z) for z in zz]+[(X(zf, lerp(y0, y1, i/5)), lerp(y0, y1, i/5), zf) for i in range(1, 5)]+[(X(z, y1), y1, z) for z in zz[::-1]]+[(X(za, lerp(y1, y0, i/5)), lerp(y1, y0, i/5), za) for i in range(1, 5)]
        if CORNER:
            r = []; c_ = CORNER
            for z, y, e, f in ((za, y0, 1, 1), (zf, y0, -1, 1), (zf, y1, -1, -1), (za, y1, 1, -1)):
                q = [(z+e*c_*(1-math.cos(t)), y+f*c_*(1-math.sin(t))) for t in [pi/2*i/8 for i in range(9)]]
                w = [(X(a, b), b, a) for a, b in q]; k = (X(z, y), y, z); [quad_(A, k, u, v, s) for u, v in zip(w, w[1:])]; r += w
            r = ring_order(r, (za+zf)/2, (y0+y1)/2); r = [v for i, v in enumerate(r) if math.dist(v, r[i-1]) > 1e-4]; o = []
            for a, b in zip(r, r[1:]+r[:1]):
                n = max(1, round(abs(a[2]-b[2])/.6)); o += [(X(lerp(a[2], b[2], i/n), lerp(a[1], b[1], i/n)), lerp(a[1], b[1], i/n), lerp(a[2], b[2], i/n)) for i in range(n)]
            r = o
        A.tube(r, .06, 8, 'grey', closed=True)
        A.lathe([(1.35, 0), (1.35, .04), (0, .04)], s*TUBES[0], y0, TUBES[2], 'y', 44, 'dark'); [A.beam((s*x0, y1-.12, z), (X(z, y1)-s*.1, y1-.12, z), .12, .22, 'grey') for z in (za+1.75, zf-1.85)]; [A.box(.3, 1.2, .8, s*(x0+.18), y0+.62, z, .04, 'grey') for z in (za+.95, zf-1.05)]; ladder(A, s*(x0+.02), y0+.1, y1-.1, zf-3.05, 'x+' if s > 0 else 'x-')


# ---- below her waterline: three shafts, a rudder before the middle screw and one abaft it ------------------------------------------------------------------------
def roof(x, z):
    "the height of her bottom over a shaft"
    v = -DRT+.05
    while v < 0 and L.half(z, v) < x: v += .05
    return v
def bossing(K, x, zf, za, rb, top, yb, w=.3, bite=2.3, N_=34, H_=12):
    "plating faired down off her bottom round a shaft: a round boot along its foot, a web up to her, its after edge hollowed out for the screw"
    R = []
    for i in range(N_+1):
        u = i/N_; q = []; c = lerp(zf, za, u); r = rb*min(1, .35+1.3*u); y0 = yb(u)
        for a in [pi*k/14 for k in range(15)]: q.append((x+r*math.cos(a), y0-r*math.sin(a), c))
        side = []
        for k in range(1, H_+1):
            f = k/H_; z_ = lerp(zf, za+bite*math.sin(pi*min(1, f*1.02))**.75 if f < .98 else za+.1, u); th = lerp(r, w*lerp(1, .32, u**3), min(1, f*2.6)); side.append((th, [lerp(y0, max(top(c, abs(x))+.9, y0+.05), f)]*2, z_))
        R.append(q+[(x-a, b[1], c_) for a, b, c_ in side]+[(x+a, b[0], c_) for a, b, c_ in side[::-1]])
    K.loft(R, 'hull')
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); Y = -7.15
    for s in S2_:
        bossing(K, s*6.05, -58, -98.3, .74, lambda z, q: roof(q, z), lambda u: lerp(roof(6.05, -58)+.9, Y, min(1, u*1.35)**.8)); K.lathe([(.6, -3.2), (.72, -2.6), (.74, 0), (.74, .25), (.62, .42), (0, .42)], s*6.05, Y, -98.3, '-z', 30, 'hull')
    bossing(K, 0, -86, -106.4, .66, lambda z, q: L.y(L.foot(FR(z)))+.1, lambda u: lerp(-8.25, Y, min(1, u*1.15)**1.3), .6, 2.0)
    K.lathe([(.5, -3.0), (.64, -2.4), (.66, 0), (.66, .9), (.5, 1.2), (0, 1.2)], 0, Y, -106.4, '-z', 28, 'hull')
    for s in S2_: rudder(K, [(-7.0, -104.7), (-5.2, -104.4), (-3.1, -104.3)], [(-7.0, -107.6), (-5.2, -108.5), (-3.1, -108.7)], .72, x=s*2.9); K.lathe([(.42, -3.6), (.42, -2.4)], s*2.9, 0, -105.8, 'y', 20, 'hull')
    rudder(K, [(-7.0, -112.8), (-4.9, -112.5), (-2.5, -112.4)], [(-7.0, -116.1), (-4.9, -117.1), (-2.5, -117.7)], .9, x=0); K.lathe([(.5, -3.0), (.5, -1.8)], 0, 0, -114.0, 'y', 20, 'hull')
    bilge_keel(K, L, -40, 36, y=lambda z: -7.9+.00095*abs(z+2)**1.75, d=.85)


# ---- on her side ---------------------------------------------------------------------------------------------------------
def sides(out):
    F = P('Hull_Fittings'); out.append(F); zz = [lerp(-127.9, 127.6, i/160) for i in range(161)]
    for s in S2_:
        F.tube([(s*(ME(z)+.015), L.sheer(z)+.012, z) for z in zz], .055, 6, 'grey')
        belt(F, s, -85.8, 66.9, lambda z: table([(-85.8, 5.2), (-60, 5.2), (20, 5.25), (48, 5.6), (66.9, 6.1)])(z), lambda z: table([(-85.8, .95), (66.9, .9)])(z)); bower(F, s, 107.9, 112.5, 110.2, 105.6)
        # two rows of scuttles under her forecastle and two right aft
        for z0, z1, n, v in ((-88, -122.5, 20, 4.3), (-90, -119, 15, 2.6), (72, 112.5, 17, 4.6), (74, 109, 13, 3.0)): [side_port(F, L, s, c, v+max(0, (L.sheer(c)-5.9)*.55), .16) for c in [lerp(z0, z1, i/(n-1)) for i in range(n)]]
        # booms housed along her side, the rungs down to them; a pair of spars hinged at her quarter, hanging to the water's edge
        for z0, z1, v in ((-103.7, -110.2, 4.3),): q = [(s*(L.half(c, v)+.28), v, c) for c in [lerp(z0, z1, i/6) for i in range(7)]]; F.tube(q, .12, 10, 'canvas'); [F.cube(.5, .12, .16, a_-s*.2, b_-.16, c_, 'grey') for a_, b_, c_ in q[::3]]
        for z in (-98.6, -104.2, -110.6):
            for i in range(6): v = 5.5-.3*i; x = L.half(z, v); F.tube([(s*(x-.02), v, z-.22), (s*(x+.13), v, z-.22), (s*(x+.13), v, z+.22), (s*(x-.02), v, z+.22)], .018, 4, 'grey')
        for z, d in ((-99.55, 0), (-99.95, .25)): v = 5.0-d*2; x = L.half(z, v); F.tube([(s*(x+.1), v, z), (s*(x+2.0), 1.3-d, z+.45)], .1, 9, 'canvas'); F.lathe([(.16, -.1), (.16, .1)], s*(x+.12), v, z, 'z', 12, 'grey')
        # water pipes' mouths low along her belt
        for z in (34, 8, -24, -52): side_port(F, L, s, z, 1.9, .13)
    stem_anchor(F, 5.55); quarter_anchor(F, -124.4, 3.3)


def belt(F, s, za, zf, hd, ft):
    "the belt's edges: a ledge along its head (broken where the tubes' hollow is), a ledge along its foot, and its ends"
    c = [lerp(za, zf, i/90) for i in range(91)]
    for f, r in ((hd, .05), (ft, .085)):
        for run in ([q for q in c if q < POCKET[0]-.05], [q for q in c if q > POCKET[1]+.05]) if f is hd else (c,): F.tube([(s*(L.half(z, f(z))+.015), f(z), z) for z in run], r, 6, 'grey')
    for z in (za, zf): F.tube([(s*(L.half(z, v)+.012), v, z) for v in [lerp(ft(z), hd(z), i/8) for i in range(9)]], .05, 6, 'grey')
def bower(F, s, za, zf, zc, zh, swell=.75, deep=1.45):
    "her bower anchor in a round lip that stands out of her deck's edge from `za` to `zf`, its shank run in and aft to the cable at `zh`"
    n_, m_ = 30, 14; R = []; v = L.sheer(zc); E = Vector((ME(zc), v, zc)); c = Vector((2.9, v, zh)); yaw = math.atan2(s*(c.x-E.x), c.z-E.z)
    for i in range(n_+1):
        t = i/n_; c_ = lerp(zf, za, t); k = math.sin(pi*t)**.6 if 0 < t < 1 else 0; y_ = L.sheer(c_); R.append([(s*(L.half(c_, y_+.1-1.6*(1-math.cos(a))/2)-.12+(.12+swell*k)*math.sin(a)), y_+.1+.12*k-(.25+deep*k)*(1-math.cos(a))/2, c_) for a in [pi*q/m_ for q in range(m_+1)]])
    body_(F, R, 'grey')
    with F.at(T(s*(E.x-.15), v, E.z) @ RY(yaw) @ Matrix.Diagonal((.82, .9, .82, 1))):
        F.prism([(-1.25, -.5), (1.25, -.5), (1.15, 2.4), (.5, 5.9), (-.5, 5.9), (-1.15, 2.4)], -.02, .16, 'grey'); [F.tube([(q*1.2, .2, -.4), (q*1.1, .2, 2.4), (q*.47, .2, 5.8)], .1, 8, 'grey') for q in S2_]
        F.loft([[(a*.3*w, .36+b*.26*w, c_) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for c_, w in ((-.9, 1.0), (1.5, .9), (4.6, .62), (4.7, .5))], 'grey', caps=True); F.ring(.3, .08, 0, .42, 4.95, 'x', 22, 8, 'dark')
        F.loft([[(a*w, .36+b*h, c_) for a, b in ((-1, -.7), (-.8, -1), (.8, -1), (1, -.7), (1, .7), (.8, 1), (-.8, 1), (-1, .7))] for c_, w, h in ((-1.25, .8, .3), (-1.05, .98, .44), (-.55, .98, .44), (-.4, .8, .32))], 'grey', caps=True)
        for q in S2_: F.loft([[(q*x_+a*w, y_+b*h, c_) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for x_, y_, c_, w, h in ((.95, .42, -.9, .2, .34), (1.02, .55, .3, .26, .2), (.95, .68, 1.3, .2, .13), (.78, .78, 2.1, .03, .04))], 'grey', caps=True)
def stem_anchor(F, y):
    "the stream anchor housed at her stem under her deck"
    z = L.z(L.stem((y+DRT)*FEET)); F.loft([[(a*w, y+b*h, c) for a, b in ((-1, -.7), (-.8, -1), (.8, -1), (1, -.7), (1, .7), (.8, 1), (-.8, 1), (-1, .7))] for c, w, h in ((z+.72, .7, .34), (z+.55, .86, .46), (z+.1, .86, .46), (z-.05, .7, .36))], 'grey', caps=True); F.lathe([(.5, 0), (.62, .12), (.5, .24), (.3, .2), (0, .1)], 0, y+.75, z-.05, 'z', 26, 'grey'); F.beam((0, y, z+.35), (0, y+.95, z+.1), .26, .26, 'grey')
    for q in S2_: F.loft([[(q*x_+a*w, y_+b*h, c) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for x_, y_, c, w, h in ((.8, y, z+.3, .15, .4), (1.0, y-.1, z-.8, .12, .34), (1.16, y-.2, z-1.9, .08, .22), (1.24, y-.28, z-2.7, .02, .04))], 'grey', caps=True)
def quarter_anchor(F, z, v):
    "the one housed at her port quarter"
    x = L.half(z, v)
    with F.at(T(x+.1, v, z) @ RY(pi/2+math.atan2(L.half(z+.6, v)-L.half(z-.6, v), 1.2))): F.beam((-1.4, 0, .16), (1.0, .2, .16), .2, .22, 'canvas'); F.tube([(.75, .9, .16), (1.1, .55, .18), (1.15, .1, .18), (1.0, -.4, .18), (.55, -.75, .16)], .17, 9, 'canvas'); F.lathe([(.42, -.05), (.52, .05), (.42, .14), (.3, .1), (0, .05)], -1.5, 0, 0, 'z', 22, 'grey')


# ---- her forecastle ---------------------------------------------------------------------------------------------------------
def striped(F, x, z, mat):
    "a capstan in its harbour paint: a broad waisted drum, white, its whelps in a colour, on a dark ring the cable lies round"
    v = on(x, z); F.lathe([(1.5, -.03), (1.5, .08), (0, .08)], x, v, z, 'y', 40, 'dark'); F.lathe([(1.15, .06), (1.15, .24), (.98, .34), (.86, .62), (.9, .9), (1.08, 1.04), (1.08, 1.16), (.9, 1.22), (0, 1.24)], x, v, z, 'y', 48, 'canvas')
    for i in range(12):
        t = 2*pi*i/12; c, d = math.sin(t), math.cos(t); F.loft([[(x+r*math.sin(t+q), v+y, z+r*math.cos(t+q)) for r, q in ((rr+.03, -.12), (rr+.07, -.1), (rr+.07, .1), (rr+.03, .12), (rr-.06, .1), (rr-.06, -.1))] for y, rr in ((.3, .99), (.45, .92), (.62, .86), (.9, .9), (1.02, 1.05))], mat if i % 2 else 'canvas', caps=True)
def twin_drums(F, x, z, pale=False, k=1.0):
    "two small warping drums and the wheel between them, on a hipped plate"
    v = on(x, z); m = 'canvas' if pale else 'dark'; F.loft([[(x+a*w, v+h, z+b*l) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for w, l, h in ((1.0*k, 1.75*k, -.04), (1.0*k, 1.75*k, .06), (.72*k, 1.45*k, .34), (.72*k, 1.45*k, .36))], 'dark', caps=True)
    for e in S2_: F.lathe([(.5*k, .34), (.43*k, .44), (.4*k, .82), (.5*k, .92), (.5*k, 1.04), (.3*k, 1.1), (0, 1.1)], x-.1, v, z+e*.82*k, 'y', 30, m); [F.ring(.43*k, .022, x-.1, v+.5+.1*i, z+e*.82*k, 'y', 26, 5, 'dark') for i in range(3)] if pale else None
    F.lathe([(.28*k, .34), (.28*k, .8), (0, .8)], x+.1, v, z, 'y', 22, 'dark'); [(F.push(T(x+.1, v+.92, z) @ RY(2*pi*i/9)), F.box(.16, .2, .34*k, 0, 0, .38*k, .05, m), F.pop()) for i in range(9)]; F.lathe([(.34*k, .84), (.34*k, 1.02), (0, 1.04)], x+.1, v, z, 'y', 24, m)
def skylight(F, x, z, w=1.0, l=1.2, h=.5, yaw=0.0): F.push(T(x, on(x, z), z) @ RY(yaw)); F.loft([[(a*p, y, b*q) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for p, q, y in ((w/2, l/2, -.04), (w/2, l/2, h*.55), (w*.32, l*.32, h), (w*.3, l*.3, h+.01))], 'grey', caps=True); F.pop()
def rollers(F, s, z):
    "a fairlead: two round-headed cheeks grown out of a long foot at the deck's edge, a dark roller standing in each"
    x = s*(ME(z)-.4); v = on(abs(x), z); a = math.atan2(ME(z-1)-ME(z+1), 2.0); F.push(T(x, v, z) @ RY(-s*a)); F.loft([[(p*.38, y, q*l) for p, q in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for y, l in ((-.06, 1.75), (.06, 1.75), (.2, 1.2), (.21, 1.2))], 'grey', caps=True)
    for e in S2_: F.side([(e*.18, .1), (e*1.15, .1), (e*.98, .7), (e*.8, .95), (e*.58, .98), (e*.42, .85), (e*.3, .5)], .14, s*.2, mat='grey'); F.side([(e*.18, .1), (e*1.15, .1), (e*.98, .7), (e*.8, .95), (e*.58, .98), (e*.42, .85), (e*.3, .5)], .14, -s*.2, mat='grey'); F.lathe([(.2, .1), (.15, .25), (.15, .75), (.22, .85), (0, .88)], 0, 0, e*.68, 'y', 18, 'dark')
    F.pop()
def vents(F, z):
    "the cross of ventilators abaft her breakwater"
    v = on(0, z); F.prism([(2.85, z-1.9), (2.95, z-1.6), (2.6, z+1.4), (2.2, z+1.85), (.35, z+1.8), (.2, z+1.5), (.2, z-1.4), (.5, z-1.7)][::-1], v-.05, v+1.0, 'grey'); F.box(2.0, .8, 1.7, -.95, v+.38, z+0.6, .1, 'grey'); F.box(1.0, 1.75, 1.0, -1.0, v+.85, z-0.7, .08, 'grey'); F.box(1.12, .1, 1.12, -1.0, v+1.75, z-0.7, .04, 'grey'); [F.cube(.05, .5, 1.6, 2.86, v+.5, z-0.1, 'dark') for _ in (0,)]
def breakwater(F, z0, z1):
    "a V of plate on knees, its point to her bow"
    xe = ME(z1)-.12; h_ = lambda x: lerp(.95, .22, (abs(x)/xe)**1.3)
    for s in S2_:
        n = 14; Q = [(s*xe*i/n, lerp(z0, z1, i/n)) for i in range(n+1)]; lo = [(x, on(x, z)-.04, z) for x, z in Q]; hi = [(x, on(x, z)+h_(x), z+.5*h_(x)) for x, z in Q]; b = [(x, y, z-.08) for x, y, z in lo]; d = [(x, y, z-.08) for x, y, z in hi]; V = lo+hi+b+d; m = n+1; fs = []
        for i in range(n): fs += [(i, i+1, m+i+1, m+i), (2*m+i, 3*m+i, 3*m+i+1, 2*m+i+1), (m+i, m+i+1, 3*m+i+1, 3*m+i)]
        fs.append((n, 2*m+n, 3*m+n, m+n)); F.add(V, fs if s > 0 else [f[::-1] for f in fs], 'grey'); F.tube(hi, .045, 6, 'grey')
        for i in range(1, 2*n): t_ = i/(2*n); x = s*xe*t_; z = lerp(z0, z1, t_); k = h_(x); F.side([(z-.05, on(x, z)), (z+.5*k-.05, on(x, z)+k-.05), (z-.55*k, on(x, z))], .04, x, mat='grey')
        for e in (-.35, .35): x = s*(1.9+e); z = lerp(z0, z1, (1.9+e)/xe); F.tube([(x, on(x, z)+.02, z+1.0), (x, on(x, z)+1.1, z+.45), (x, on(x, z)+1.1, z-.1), (x, on(x, z)+.02, z-.75)], .035, 6, 'grey')
def forecastle(out):
    F = P('Forecastle'); out.append(F)
    for s in S2_:
        striped(F, s*3.05, 93.7, 'green' if s < 0 else 'red'); w = (s*3.05, 93.7); h = (s*2.95, 105.7); n = 40; F.cable([(lerp(h[0], w[0]+s*1.2, i/n), on(3, lerp(h[1], w[1]+.2, i/n))+.16, lerp(h[1], w[1]+.2, i/n)) for i in range(n+1)], .15)
        F.lathe([(.28, -.75), (.42, -.6), (.46, .1), (.36, .75), (0, .85)], s*2.0, on(2, 97.3)+.34, 97.3, 'z', 24, 'grey'); F.cable([(lerp(s*2.0, s*2.3, i/5), on(2, 96)+.34, lerp(96.5, 94.9, i/5)) for i in range(6)], .12)
        rollers(F, s, 105.3); hv.bollards(F, s, 95.4); hv.bollards(F, s, 77.3); hv.bollards(F, s, 52.0); [(F.tube([(s*(ME(z)-.5+a*.0), on(5, z)+.1+(b+1)*.5, z+a*.5) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .09, 8, 'wood', closed=True)) for z in (101.9, 100.2)]; F.lathe([(0, -.2), (.2, 0), (0, .2)], s*(ME(101)-.7), on(5, 101)+.24, 101.05, 'y', 16, 'green' if s < 0 else 'red')
        for x, z in ((3.9, 84.3), (6.0, 71.0), (2.2, 88.0)): hv.scuttle(F, s*x, z)
        for x, z in ((8.8, 70.2), (10.2, 62.0)): mushroom(F, s*x, on(x, z), z, .3, .7)
        # the tub for the 3 cm abreast Bruno: a low many-sided screen, a tall locker closing its after corner
        q = [(8.15, 33.9), (7.65, 39.7), (11.2, 38.9), (11.85, 35.9), (11.3, 33.8)]; F.wall([(s*a, b) for a, b in (q if s > 0 else q)][::1 if s < 0 else -1], lambda a, b: on(a, b)-.05, lambda a, b: on(a, b)+1.0, .08); F.tube([(s*a, on(a, b)+1.0, b) for a, b in q], .05, 6, 'grey'); F.box(.9, 2.0, 1.1, s*8.75, on(9, 33.9)+1.0, 33.7, .08, 'grey'); F.lathe([(.9, 0), (.9, .06), (0, .06)], s*9.75, on(9.75, 36.75), 36.75, 'y', 32, 'grey')
        # barrels, reels and lockers along the low house
        for x, z in ((4.75, 46.5), (7.45, 28.0)): F.lathe([(.38, 0), (.44, .4), (.44, 1.5), (.36, 1.75), (.18, 1.82), (.18, 1.95), (0, 1.97)], s*x, on(x, z), z, 'y', 22, 'bronze')
        reel(F, s*6.85, on(7, 44.0), 44.0, .75, 1.2, 'x'); reel(F, s*8.1, on(8, 23.2), 23.2, .85, 1.3, 'z'); reel(F, s*9.4, on(9, 7.2), 7.2, .8, 1.2, 'z'); [chest(F, s*x, on(x, z), z, a, 1.3, .8, .9) for x, z, a in ((7.6, 42.1, .3*s), (7.7, 26.2, pi/2), (8.0, 19.2, pi/2))]
        F.tube([(s*7.5, on(7, 24.6), 24.6), (s*7.5, on(7, 24.6)+1.9, 24.6), (s*7.9, on(7, 24.6)+2.1, 24.6)], .05, 7, 'grey')
        # the drum her second 12.8 cm stands on
        x, z, v, _ = S12[1]; F.lathe([(3.05, on(x, z)-.25), (3.05, v-.5), (3.3, v-.25), (3.3, v-.1), (0, v-.1)], s*x, 0, z, 'y', 72, 'grey'); F.lathe([(3.08, on(x, z)-.25), (3.08, on(x, z)+.12), (3.05, on(x, z)+.12)], s*x, 0, z, 'y', 72, 'dark'); [ringbuoy_(F, s*x, 7.2, z, 3.07, s*t) for t in (.95, 2.2)]; [(F.push(T(s*x, 0, z) @ RY(s*t)), F.rungs(0, on(x, z)+.2, v-.4, 3.06, 'z+', .42, .33, .12), F.pop()) for t in (1.55,)]
        for z in (11.3, -42.8): x = 11.9 if z > 0 else 9.75; F.lathe([(1.9, on(x, z)-.08), (1.9, on(x, z)+.16), (0, on(x, z)+.16)], s*x, 0, z, 'y', 52, 'dark')
    twin_drums(F, .4, 96.0); z = 103.4; F.box(.9, .1, 2.5, 0, on(0, z)+.04, z, .03, 'dark'); [F.lathe([(.38, .05), (.34, .12), (.34, .74), (.41, .82), (.41, .94), (.3, 1.0), (0, 1.0)], 0, on(0, z), z+e, 'y', 24, 'dark') for e in (-.72, .72)]
    hv.scuttle(F, -1.0, 111.7, 1.2, 1.6); hv.scuttle(F, 1.2, 80.6, 1.1, 1.3)
    vents(F, 77.9); breakwater(F, 87.6, 80.2)
    z = 127.3; y = on(0, z); F.tube([(0, y, z), (0, 15.05, z+.55)], .06, 9, 'grey'); [F.rod((s*.5, on(.5, z-1.2), z-1.2), (0, y+2.0, z+.2), .03, 5, 'grey') for s in S2_]; F.lathe([(.09, 0), (.09, .08), (0, .13)], 0, 15.05, z+.55, 'y', 10, 'grey')
    K_.lines(F, FR(41), FR(126.4), 1.8)
def ringbuoy_(F, x, y, z, r, t): F.push(T(x, y, z) @ RY(t)); F.ring(.36, .075, 0, 0, r, 'z', 22, 8, 'red'); F.pop()


def barbettes(out):
    A = P('Barbettes'); out.append(A)
    for i, (z, y1) in enumerate(TT):
        K_.barbette(A, FR(z), y1-.3, RR, RR+.05); v = D1 if i == 1 else on(5, z); A.lathe([(RR+.1, v-.3), (RR+.1, v+.12), (RR+.03, v+.2)], 0, 0, z, 'y', 72, 'dark')
    for s in S2_:
        z, y1 = TT[1]; A.push(T(0, 0, z) @ RY(s*2.0)); A.rungs(0, D1+.2, y1-.5, RR+.02, 'z+', .42, .33, .12); A.pop(); chest(A, s*4.0, D1, 32.9, 0, 1.4, .8, .8)


# ---- along her side and aft --------------------------------------------------------------------------------------------------------
def deck_gear(out):
    F = P('Lifelines'); out.append(F); K_.lines(F, FR(40.6), FR(-.6), 1.8); K_.lines(F, FR(-11.7), FR(-126.6), 1.8)
    for s in S2_:
        for z in (18.3, -20.6, -37.9, -56.0, -79.5, -96.0): hv.bollards(F, s, z)
        for x, z in ((12.9, 6.3), (11.9, -37.6), (8.2, -58.5)): hv.scuttle(F, s*x, z)
        for x, z in ((13.1, 26.5), (12.8, -49.5), (10.6, -63.5)): mushroom(F, s*x, on(x, z), z, .28, .5)
        # the grey paint of the deck about her catapult
        q = [(0, -12.0), (ME(-12)-.42, -12.0), (ME(-20)-.42, -20.0), (ME(-27)-.42, -27.0), (10.9, -27.6), (0, -27.6)]
        V = []; n = 12
        for z in [lerp(-12.0, -27.4, i/n) for i in range(n+1)]: V += [(s*t*(ME(z)-.42), on(t*(ME(z)-.42), z)+.014, z) for t in [j/6 for j in range(7)]]
        f = [(i*7+j, i*7+j+1, (i+1)*7+j+1, (i+1)*7+j) for i in range(n) for j in range(6)]; a = (Vector(V[1])-Vector(V[0])).cross(Vector(V[8])-Vector(V[0])); F.add(V, f if a.y > 0 else [k[::-1] for k in f], 'deck')


def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F)
    for s in S2_:
        twin_drums(F, s*2.2, -100.7, True); rollers(F, s, -102.9); x, z, _, _ = S20[4]; F.lathe([(1.0, -.02), (1.0, .05), (0, .05)], s*x, on(x, z), z, 'y', 32, 'grey')
        reel(F, s*3.9, on(4, -87.2), -87.2, .8, 1.3, 'z'); hv.scuttle(F, s*4.7, -82.5, 1.3, 1.6); hv.scuttle(F, s*1.2, -88.0, 1.0, 1.2)
        for q in ((.55, -92.7), (.55, -94.1)): chest(F, s*q[0], on(0, q[1]), q[1], 0, .95, .8, 1.1)
        skylight(F, s*2.8, -106.6, 1.3, 1.3, .6, .3*s); mushroom(F, s*6.6, on(6.6, -86.0), -86.0, .3, .55); [F.lathe([(.28, -.02), (.28, .05), (0, .07)], s*x, on(x, z), z, 'y', 20, 'dark') for x, z in ((4.0, -99.0), (2.6, -113.0), (5.6, -91.0))]
    z = -84.3; v = on(0, z); F.loft([[(a*w, v+h, z+b*l) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for w, l, h in ((1.35, 1.9, -.05), (1.35, 1.9, .75), (.85, 1.35, 1.15), (.8, 1.3, 1.16))], 'grey', caps=True); skylight(F, 0, -90.2, 1.5, 1.6, .6)
    F.box(2.2, .75, 1.2, 0, on(0, -81.3)+.36, -81.3, .03, 'wood')
    # the stern cable's reel in its box, the cable run to its pipe
    z = -117.6; v = on(0, z); F.box(.85, .75, 2.1, .3, v+.35, z, .06, 'dark'); F.ring(.38, .035, .3, v+1.05, z-.1, 'y', 24, 6, 'dark'); F.rod((.3, v+.6, z-.1), (.3, v+1.05, z-.1), .04, 7, 'dark'); [F.rod((.3-.38*math.cos(t), v+1.05, z-.1-.38*math.sin(t)), (.3+.38*math.cos(t), v+1.05, z-.1+.38*math.sin(t)), .02, 5, 'dark') for t in (0, pi/3, 2*pi/3)]; F.cable([(lerp(.35, 1.55, i/12), on(1, -120)+.15, lerp(-118.7, -123.9, i/12)) for i in range(13)], .13); F.push(T(1.7, on(1.7, -124.4)+.07, -124.6) @ RY(-.25)); F.box(.7, .22, 1.9, 0, 0, 0, .05, 'grey'); F.pop(); F.box(1.1, .12, 1.3, -.85, on(1, -123.3)+.04, -123.3, .03, 'grey')
    a = -126.9; y = on(0, a); F.tube([(0, y, a), (0, 14.2, -130.5)], .085, 9, 'grey'); [F.rod((s*1.25, on(1.0, a), a+1.7), (0, y+2.7, a-1.15), .05, 6, 'canvas') for s in S2_]; F.lathe([(.11, 0), (.11, .1), (0, .16)], 0, 14.2, -130.5, 'y', 10, 'grey')
    o = [(ME(z)-.12, z) for z in (-126.6, -127.4, -127.85)]; lines_on(F, o+[(0, -128.05)]+[(-x, z) for x, z in o[::-1]], lambda x, z: on(x, z)-.01, every=1.6)


def rigging(out):
    w = P('Rigging'); out.append(w)
    def span(A, B, sag=.5, r=.012, n=10, pots=True):
        A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], r, 4, 'rail')
        for t in (.06, .94) if pots else (): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.26), (.05, -.2), (.03, -.1), (.05, 0), (.03, .1), (.05, .2), (0, .26)], ax='y', seg=7, mat='dark'); w.pop()
    zf, zm = 7.45, up.ZM+.35
    for q in S2_:
        for a, v, b, u in ((2.3, 36.05, 6.1, 31.6), (1.5, 36.05, 2.0, 41.1), (2.9, 36.1, 4.0, 31.6), (9.3, 26.9, 5.9, 31.55)): span((q*a, v, zf if v > 30 else 6.15), (q*b, u, zm), .7)
        span((q*6.1, 31.6, -38.5), (q*2.1, 21.3, -46.9), .3, .01); span((q*4.1, 31.3, -44.4), (q*.9, 22.5, -47.1), .2, .01); span((q*9.25, 26.9, 6.2), (q*2.3, 36.05, zf), .15, .01, 8, False); span((q*8.9, 23.95, 19.75), (q*.1, 28.3, 22.15), .1, .01, 8, False)
        # halyards from the yards down to the stages, the stays of her mainmast
        for t in (.35, .6, .85): w.rod((q*lerp(5.45, 9.3, t), 26.9, lerp(10.3, 6.15, t)), (q*lerp(2.6, 5.0, t), 18.0, 9.2), .009, 3, 'rail'); w.rod((q*2.3*t, 35.3, zf), (q*(1.0+.5*t), 20.4, 6.6), .009, 3, 'rail')
        for a, b, c in ((5.9, 3.0, -41.6), (4.6, 3.3, -42.0), (3.4, 2.2, -41.6)): w.rod((q*a, 31.5, -38.5), (q*b, 12.9, c), .011, 3, 'wood')
        w.rod((q*.2, 31.0, -39.5), (q*6.3, 13.0, -40.4), .014, 4, 'rail'); w.rod((q*8.6, 23.6, 19.5), (q*6.2, 14.1, 25.0), .018, 5, 'wood')
    span((0, 43.9, -39.9), (0, 38.6, 6.95), .7); span((0, 22.5, -47.3), (0, 31.5, -41.3), .15)
