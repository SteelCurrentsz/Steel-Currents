"""Steel Currents: Naval Battles. The battlecruiser HMS Tiger, a ship that might have been: she was scrapped in 1932, and here she was
kept, gutted and rebuilt in the 1930s as the Queen Elizabeths were, and stands as she would have in 1943. Her eight 13.5-inch are where they
always were, opened up for thirty degrees, and her twelve 6-inch, five a side in bays cut in her side and one over them; one long funnel in place of three; the Warspite's
bridge; six twin 4-inch, four eight-barrelled pom-poms on stages round her funnel, and Oerlikons; a catapult across her abaft Q turret, on the long point her forecastle deck ends in.

Where her turrets, her funnel, her bridge, her stages and her masts stand is off two drawings of her so rebuilt; the bridge itself, deck by
deck, is on measurements of the game's old Warspite (KojfDiscord's model, CC BY, credited; the owner's asking) and photographs of her in 1942 to
1944: shapes measured and drawn afresh, none of its mesh is in her. Metres: x to port, z ahead of her middle, y over her waterline. Her searchlights
are the game's own (shared/lampSeats.js)."""
from rnguns import *
import rnguns as rn
import royalnavy as ry, roma as ro, doria as do, algerie as al
from kriegsmarine import smooth, cowl, cable_drum, cat_track, cradle, lamp_, windscreen, voicepipes, stand_box, wall_gear, tower_gear, plated, joists, duckboard, speaker, jbox
from usn_cruiser import pole, yard_on, raft_flat
from usn import carley, hatch, hosereel, ready_box, pelorus, signal12, vent_goose, stanchions, oval
from ijn import skin, whole, flat, glasses
from hullform import FT
from tiger_lines import L, STATIONS, STERN, F0, T0, BAYS
from parts import bilge_keel, rudder
import random, types
from marine import windows
from decks import *
from usn_battleship import side

P.port_seg = 14; P.door_seg = 2; tube_ = P.tube
P.tube = lambda s, pts, r, seg=8, *a, **k: tube_(s, pts, r, 4 if r <= .052 and seg == 5 else seg, *a, **k)
K_ = Deck(L, None); MD, ME = K_.MD, K_.ME; fr = L.f; hf = lambda v: (v+T0)/FT; ZB = L.zb; FC = L.upper_y; FM = L.main_y; MM = lambda z: L.edge(z, True)
def FCD(x, z): return MD(x, z)
pomdir = ry.pomdir
bind = lambda f: types.FunctionType(f.__code__, globals(), f.__name__, f.__defaults__)
scuttle, strake, one_anchor, solid, round_, sight, storey, lit = map(bind, (ro.scuttle, ro.strake, ro.one_anchor, ro.solid, ro.round_, ro.sight, do.storey, al.lit))
SD, BD, SG, L1, CD, YD = 10.2, 12.9, 17.95, 20.2, 23.6, 26.1                                       # her shelter deck, the boat deck round her funnel, the signal deck, the admiral's bridge, the compass platform
FZ, FA, FB, FK, YR = 7.5, 2.15, 6.25, .67, 23.5                                         # her funnel: where, how broad, how long, how straight its sides, how high its shell
MF, MZ, DZ = 19.5, -2.6, 26.7                                                           # her foremast, her mainmast, the director on her bridge
TT = [(56.6, 8.98), (42.6, 11.78), (-22.8, 8.6), (-66.2, 6.08)]; BR = 4.42
C6 = tuple(b[2] for b in BAYS); C6X = .75; X6, XZ = 1.02, (-2.3, .6, 12.7, 16.0)                 # her 6-inch: where, how far in from her side; how far her side swells out over each, and the long sponson two of them share
U6 = (11.9, 20.6)                                                                       # the sixth of a side, on her forecastle deck abreast her bridge, a 4-inch on the platform over it
IN6 = [(-40.8, -31.3), (-12.1, 16.2), (19.6, 28.4)]                                     # where her side is bays and swells: nothing else is hung on it there
in6 = lambda z, e=0: any(a-e < z < b+e for a, b in IN6)


def swell(z):
    """How far her forecastle deck stands out past her side over her 6-inch guns."""
    a, b, c, d = XZ; v = max(0, min(1, (z-a)/(b-a), (d-z)/(d-c)))*X6
    return max([v]+[X6*math.cos(pi/2*(z-c)/2.6)**2 for c in (C6[0], C6[1], C6[4]) if abs(z-c) < 2.6])


def scuttle(F, sg, z, v, r=.15):
    """A scuttle in her side, lying flat on the plating as it draws in fore and aft and flares."""
    x = L.half(z, v); dz = L.half(z+.2, v)-L.half(z-.2, v); dy = L.half(z, v+.15)-L.half(z, v-.15); F.push(T(sg*x, v, z) @ RY(sg*(pi/2+math.atan2(dz, .4))) @ RX(math.atan2(dy, .3))); F.port(0, 0, .006, 'z+', r); F.pop()


# her forecastle deck abaft the break, port half, from its blunt point forward: a long slant in to X turret, and round over her aftermost 6-inch; and the bulkhead under it, that
# passes behind the gun
AFT = [(1.5, -58.2), (9.4, -44.6), (10.7, -38.9), (11.1, -37.75), (11.75, -37.0), (12.6, -36.5), (13.4, -36.0), (14.05, -35.4), (14.42, -34.8)]+[(L.half(z, 6.3)+swell(z), z) for z in (-34.35, -33.8, -33.2, -32.7, ZB)]
WALL = [*AFT[:3], (10.95, -36.4), (10.95, ZB)]; ZT = AFT[0][1]; LAD = (.10, .27)                # the ladders up its two slants: from, to, shares of the way along


def across(o, z): return next((lerp(a[0], b[0], (z-a[1])/(b[1]-a[1])) for a, b in zip(o, o[1:]) if a[1] <= z <= b[1] and b[1] > a[1]), 0)
def top_(x, z): return L.deck(min(abs(x), L.edge(z, False)), z, False)


def U(x, z):
    """The deck a thing stands on: her forecastle deck forward of the break and on the long point abaft it, her upper deck beside that."""
    return top_(x, z) if z >= ZB or (z >= ZT and abs(x) <= across(AFT, z)+.06) else L.deck(x, z)


def Q(x, z): return L.deck(x, z, True)


H4 = [(11.4, 20.6, .55, SD), (11.15, -4.0, 2.4), (11.0, -11.8, 2.6)]
PP = [(8.4, 13.5, 11.4, .7), (8.8, 14.7, 2.5, 2.3)]; HF = (5.1, 23.3, 22.75)
O1 = [(7.05, SD+.08, 29.1, .9), (5.3, SD+.08, 33.6, .5), (3.3, L1+2.38, 29.8, 1.0), (6.4, None, -85.4, 2.6), (4.7, None, -91.2, 2.8)]; O2 = [(11.3, None, -28.8, 1.9), (11.4, None, -32.9, 2.1)]; CZ = -49.3                 # her catapult, across her
KINDS = rn.KINDS
SEATS = [('t343p' if n in 'BX' else 't343r', f'Turret_{n}', 0, v, z, 0 if i < 2 else pi) for i, (n, (z, v)) in enumerate(zip('ABQX', TT))]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (_, _, z, d) in enumerate(BAYS[::-1]): SEATS.append(('c152n', f'Six_{s}{i+1}', sg*(L.half(z, 6.3)-C6X), FM(z)+.012, z, sg*(.42 if d > 0 else pi-.42)))
    SEATS.append(('c152n', f'Six_{s}6', sg*U6[0], U(*U6)+.012, U6[1], sg*.42))
    for i, (x, z, a, *v) in enumerate(H4): SEATS.append(('h102n', f'Four_{s}{i+1}', sg*x, (v[0] if v else U(x, z))+.16, z, sg*a))
    for i, (x, v, z, a) in enumerate(PP): SEATS.append(('pp8n', f'Pompom_{s}{i+1}', sg*x, v, z, sg*a))
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, v, z, a) in enumerate(O1): SEATS.append(('aa1n', f'Oerlikon_{s}{i+1}', sg*x, (U(x, z)+.06) if v is None else v, z, sg*a))
    for t, f in ((1, 1), (3, -1)): SEATS.append(('aa1n', f'Oerlikon_{"ABQX"[t]}{s}', sg*1.72, TT[t][1]+3.2, TT[t][0]-.65*f, sg*.35 if f > 0 else sg*(pi-.35)))
    for i, (x, v, z, a) in enumerate(O2): SEATS.append(('aa2n', f'Twin_{s}{i+1}', sg*x, U(x, z)+.06, z, sg*a))
SHEET = {'main': ['t343r', 't343p'], 'names': ['A', 'B', 'Q', 'X'], 'sec': ['c152n'], 'sectrain': (0, 2.75), 'on': {f'Oerlikon_{t}{s}': t for t in 'BX' for s in 'PS'}, 'aa': [
    ('h102n', '4" QF Mk XVI twin', 102, 3.0, 5000, 'dp', (-.175, 1.4), ['Her six twin 4-inch, three a side: one on a platform abreast her bridge, two on her forecastle deck abaft her', 'funnel.'], 'dp'),
    ('pp8n', '2-pdr Mk VIII octuple', 40, .35, 3600, 'pom', (-.17, 1.4), ['Her four eight-barrelled pom-poms, on stages at the four corners of her funnel.']),
    ('aa2n', '20 mm Oerlikon twin', 20, .12, 1800, 'oer2', (-.17, 1.4), ['Her four power-worked twin Oerlikons, abaft Q turret.']),
    ('aa1n', '20 mm Oerlikon', 20, .13, 1800, 'oer', (-.17, 1.4), ['And her fourteen single Oerlikons, two of them in tubs on the roofs of B and of X.'])]}
FIT = dict(seed=14, dense=.8, bridges=('Compass_Platform', 'Admirals_Bridge'))
VIEWS = {'aft0': ((26, 24, -34), (0, 14, -6), 38), 'aft1': ((30, 17, -6), (0, 15, -6), 36), 'aft2': ((-22, 27, 14), (0, 15, -6), 38), 'aft3': ((3, 24, -34), (0, 15, -6), 34),'brk': ((30, 26, -80), (2, 6, -44), 36), 'brktop': ((0, 90, -46), (0, 0, -45.99), 40), 'brkside': ((44, 14, -66), (7, 6, -44), 36), 'brkgun': ((27, 10, -48), (12, 6.5, -36), 48), 'bat': ((58, 17, 30), (10, 6, 4), 36), 'bat1': ((25, 11, 14), (13, 6, 6), 52), 'bat2': ((26, 10, 33), (12, 8, 21), 50), 'batp': ((60, 60, 0), (6, 5, -4), 40), 'cat': ((34, 24, -72), (3, 7, -44), 42), 'bat3': ((25, 10, -46), (12.5, 6, -33), 50), 'port': ((285, 20, 0), (0, 11, 0), 43), 'stbd': ((-285, 14, 0), (0, 14, 0), 43), 'top': ((0, 300, 0), (0, 0, .01), 42), 'bow': ((-70, 30, 165), (0, 9, 40), 34), 'quarter': ((76, 34, -172), (0, 7, -36), 34), 'photo1': ((44, 36, 70), (2, 17, 14), 36), 'photo2': ((-27, 27, 53), (-1, 18.5, 23), 40), 'bridge': ((30, 20, 58), (0, 18, 25), 38), 'bridgeaft': ((27, 31, -2), (0, 20, 21), 44), 'top_': ((-14, 33, 46), (0, 25.5, 27), 38), 'ahead': ((0, 22, 98), (0, 19, 20), 32),
         'sidecl': ((62, 20, 9), (0, 17, 9), 42), 'waist': ((34, 25, -34), (2, 12, -4), 42), 'mid': ((-40, 20, 24), (-6, 12, 4), 44), 'funnel': ((25, 32, 26), (0, 18, 6), 44), 'after': ((-26, 24, -76), (0, 10, -46), 42), 'mast': ((22, 30, -26), (0, 21, -4), 46), 'fcsl': ((22, 20, 112), (0, 7, 78), 42), 'stern': ((-27, 13, -134), (0, 3, -92), 40), 'under': ((-32, -15, -126), (0, -4, -86), 34), 'guns': ((24, 20, 82), (0, 10, 49), 36), 'qdeck': ((21, 18, -84), (0, 6, -68), 46), 'break': ((26, 10, -78), (8, 6, -56), 38), 'case': ((32, 9, 16), (12, 6.5, 8), 42), 'foremast': ((12, 40, 40), (0, 35, 19.5), 40)}
LAMPS = [('sl_gb44', sg*5.7, SG+.12, 18.4, sg) for sg in (1, -1)]+[('sl_gb20', sg*6.1, L1+.02, 25.5, sg) for sg in (1, -1)]


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=34); H.crease = 40; bays_cut(H); out.append(H); dk(top, lambda z: 'wood' if z < 92 else 'grey'); dk(low, lambda z: 'wood')
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t343r': 30, 't343p': 30, 'h102n': 30, 'c152n': 34})


# ---- outlines ------------------------------------------------------------------------------------------------------------------------------------------------
def ring_(o, d=0.0, R=.04, n=6, m=5):
    """A closed outline off its port half `o` (aft to forward, corners only): stood off by `d` metres, its corners rounded to a radius `R`; always the same count of places,
    so two of them can be skinned together."""
    c = list(o)+[(-x, z) for x, z in reversed(o)]; return fil(c, d, R, n, m)


def fil(c, d=0.0, R=.04, n=6, m=5):
    k = len(c); E = []
    for (ax, az), (bx, bz) in zip(c, c[1:]+c[:1]): l = math.hypot(bx-ax, bz-az); u = ((bx-ax)/l, (bz-az)/l); E.append((ax+u[1]*d, az-u[0]*d, *u))
    V = []
    for i in range(k):
        (px, pz, ux, uz), (qx, qz, vx, vz) = E[i-1], E[i]; D = ux*vz-uz*vx; t = ((qx-px)*vz-(qz-pz)*vx)/D if abs(D) > 1e-9 else 0; V.append((px+ux*t, pz+uz*t) if abs(D) > 1e-9 else (qx, qz))
    out = []; L_ = [math.dist(V[i], V[(i+1) % k]) for i in range(k)]; A = []
    for i in range(k):
        (ux, uz), (vx, vz) = E[i-1][2:], E[i][2:]; w = math.atan2(ux*vz-uz*vx, ux*vx+uz*vz); r = min(R[i] if isinstance(R, (list, tuple)) else R, .46*min(L_[i-1], L_[i])/max(1e-6, abs(math.tan(w/2)))); t = r*abs(math.tan(w/2)); s = 1 if w > 0 else -1
        a = (V[i][0]-ux*t, V[i][1]-uz*t); cx, cz = a[0]-uz*r*s, a[1]+ux*r*s; h = math.atan2(a[1]-cz, a[0]-cx); A.append([(cx+r*math.cos(h+w*j/n), cz+r*math.sin(h+w*j/n)) for j in range(n+1)])
    for i in range(k): out += A[i]; a, b = A[i][-1], A[(i+1) % k][0]; out += [(lerp(a[0], b[0], j/m), lerp(a[1], b[1], j/m)) for j in range(1, m)]
    return out


def put(p, M, f):
    p.push(M); f(); p.pop()


def along(p, every, off=0.0):
    """Places every so far down a line: x, z, the bearing its outside faces."""
    t = every/2
    for (ax, az), (bx, bz) in zip(p, p[1:]):
        l = math.hypot(bx-ax, bz-az)
        while l > 1e-6 and t < l: yield lerp(ax, bx, t/l), lerp(az, bz, t/l), math.atan2(bz-az, -(bx-ax)); t += every
        t -= l


def slab(A, o, y0, y1, d=0.0, R=.04, mat='grey', roof=None, lip=.08):
    """Four flat walls meeting at sharp corners, a line of weld at every deck, the plates' butts between."""
    r = ring_(o, d, R); A.prism(r, y0, y1, mat, bottom=False, top=False); deck_plate(A, ring_(o, d+lip, R), y1, .09, mat=roof or 'deck'); return r


def bport(p, a, b, y, ts, r=.16, sides=(1, -1)):
    """One of the bridge's scuttles: a heavy brass ring, a gutter over it."""
    for t in ts:
        x, z, w = wallspot(a, b, t)
        for s in sides:
            p.push(T(s*x, y, z) @ RY(s*w)); p.lathe([(r+.06, -.02), (r+.06, .03), (r+.045, .045), (r+.01, .06), (r-.02, .02), (r-.02, -.02)], ax='z', seg=22, mat='grey'); p.lathe([(r-.02, .008), (0, .008)], ax='z', seg=20, mat='glass')
            p.tube([((r+.12)*math.sin(q), (r+.12)*math.cos(q)-.0, .05) for q in [lerp(-1.25, 1.25, i/8) for i in range(9)]], 1, mat='grey', sq=(.1, .02)); p.pop(); p.rec.append(('hole', (s*x, y, z), r+.2)) if hasattr(p, 'rec') else None


def knees(p, path, y, d, h, every=.5, th=.03):
    """Small ribs under a lip: d out at the top, h deep."""
    for x, z, w in along(path, every): p.push(T(x, y, z) @ RY(w)); p.side([(-.02, 0), (d, 0), (d, -.05), (-.02, -h)], th, 0, mat='grey'); p.pop()


def lip(p, path, y, d=.3, h=.42, every=.55):
    """The flared strake along a bridge screen's head that throws the wind up, on its ribs."""
    lo, hi = outset(path, .02), outset(path, d); n = len(path); V = [(x, y-h, z) for x, z in lo]+[(x, y+.06, z) for x, z in hi]+[(x, y-h, z) for x, z in path]+[(x, y+.06, z) for x, z in outset(path, d-.05)]
    p.add(V, [(i, i+1, n+i+1, n+i) for i in range(n-1)]+[(2*n+i+1, 2*n+i, 3*n+i, 3*n+i+1) for i in range(n-1)], 'grey'); p.tube([(x, y+.06, z) for x, z in outset(path, d-.025)], .03, 5, 'grey')
    for x, z, w in along(path, every): p.push(T(x, y, z) @ RY(w)); p.side([(0, -h-.18), (.07, -h-.02), (d-.05, 0), (0, 0)], .03, 0, mat='grey'); p.pop()


# ---- what stands on her bridge and her masts ---------------------------------------------------------------------------------------------------------------
def louvre(A, s, x, y, z, w, h=1.0, n=7, yaw=None):
    A.push(T(s*x, y, z) @ RY(s*pi/2 if yaw is None else yaw)); A.box(w, h, .1, 0, 0, .02, .03, 'grey'); A.cube(w-.12, h-.12, .02, 0, 0, .065, 'black'); [A.cube(w-.12, .05, .07, 0, -h*.42+h*.84/(n-1)*k, .09, 'grey', RX(.5)) for k in range(n)]; A.pop()


def troughs(p, w, y, z, hs=(0, .56), r=.25):
    """The Type 284's aerial: two half-round troughs of wire, one over the other, the dipoles along their middles."""
    for h in hs:
        for k in range(9): a = lerp(-1.4, 1.4, k/8); p.tube([(-w, y+h+r*math.sin(a), z+r-r*math.cos(a)), (w, y+h+r*math.sin(a), z+r-r*math.cos(a))], .012, 5, 'dark')
        m = max(4, round(w*2/.62)); [p.tube([(lerp(-w, w, i/m), y+h+r*math.sin(a), z+r-r*math.cos(a)) for a in [lerp(-1.4, 1.4, j/10) for j in range(11)]], .02, 5, 'grey') for i in range(m+1)]
        p.rod((-w+.05, y+h, z+r*1.1), (w-.05, y+h, z+r*1.1), .022, 7, 'brass'); [p.rod((x, y+h, z), (x, y+h, z+r*1.1), .014, 5, 'dark') for x in [lerp(-w+.2, w-.2, i/m) for i in range(m+1)]]


def dct(p, x, y, z, yaw=0.0, k=1.0):
    """The main battery's director control tower as the Warspite carried it: its breast rounded over in one sheet to the layers' hood, the spotting
    officers' cab standing up behind, the ports with their flaps thrown open, the Type 284's troughs across its breast and over its cab."""
    with p.at(T(x, y, z) @ RY(yaw) @ Matrix.Scale(k, 4)):
        p.lathe([(1.62, 0), (1.62, .1), (1.52, .16), (1.52, .36), (0, .36)], ax='y', seg=56, mat='grey'); p.bolts(28, 1.57, 0, .1, 0, r=.022)
        arc = lambda cz, cy, r, a0, a1, n=9: [(cz+r*math.cos(a), cy+r*math.sin(a)) for a in [lerp(a0, a1, i/n) for i in range(n+1)]]
        body = [(1.05, .34), (1.42, .72), (1.55, .8)]+arc(.75, 1.62, .8, 0, pi/2)+[(.3, 2.44), (.22, 3.02), (.1, 3.12), (-1.5, 3.12), (-1.62, 3.0), (-1.7, .62), (-1.45, .34)]
        p.side(body, 2.5, 0, mat='grey', c=.07); [p.tube([(q*1.255, v, u) for u, v in body], .02, 5, 'grey', closed=True) for q in (-1, 1)]; [p.tube([(q*1.262, .4, u), (q*1.262, 2.3, u)], 1, mat='grey', sq=(.02, .12)) for q in (-1, 1) for u in (.55, -.55)]
        for q in (-1, 1):                                                                # the layer's and the trainer's glasses under their hoods
            with p.at(T(q*.42, 1.98, 1.46) @ RX(-.42)):
                p.box(.42, .5, .1, 0, 0, .02, .05, 'grey'); p.box(.27, .34, .03, 0, 0, .07, .03, 'black'); p.box(.035, .46, .26, q*.25, 0, .15, .012, 'grey', RY(q*.35)); p.lathe([(.07, -.05), (.07, .2), (.09, .22), (.09, .3), (.06, .3), (.06, .22), (0, .22)], -q*.0, -.04, .05, 'z', 14, 'dark')
            p.lathe([(.13, -.1), (.13, .12), (.17, .15), (.17, .22), (.12, .22), (.12, .14), (0, .14)], q*.17, 1.5, 1.55, 'z', 18, 'brass'); p.lathe([(.12, .145), (0, .145)], q*.17, 1.5, 1.55, 'z', 16, 'glass')
            # the rangefinder's ends through its sides, their shields hung open
            p.box(.5, .62, .8, q*1.42, 1.35, -.15, .06, 'grey'); p.box(.04, .8, .9, q*1.86, 1.25, .1, .015, 'grey', RY(q*.5)); p.lathe([(.17, 0), (.17, .1), (.13, .1), (.13, .05), (0, .05)], q*1.45, 1.38, .24, 'z', 18, 'dark'); p.lathe([(.13, .055), (0, .055)], q*1.45, 1.38, .24, 'z', 16, 'glass')
            for i in range(6): v = .6+.4*i; p.tube([(q*1.24, v, .28), (q*1.36, v, .28), (q*1.36, v, .6), (q*1.24, v, .6)], .015, 5, 'rail') if v > 2.0 or v < .95 else None
            [p.box(.36, .3, .06, q*u, 2.76, .27, .03, 'grey') for u in (.95, .38)]; [p.box(.24, .18, .03, q*u, 2.76, .305, .02, 'black') for u in (.95, .38)]; p.box(.4, .035, .2, q*.95, 2.95, .34, .01, 'grey', RX(.4)); p.box(.4, .035, .2, q*.38, 2.95, .34, .01, 'grey', RX(.4))
            p.push(T(q*1.255, .62, -1.15) @ RY(q*pi/2)); p.door(0, 0, 0, 'z+', .52, 1.4); p.pop(); p.box(.3, .24, .05, q*1.27, 2.72, -.7, .02, 'black', RY(q*pi/2))
            for u, h in ((.05, 3.66), (-.5, 3.5)): p.tube([(q*.92, 3.1, u-.1), (q*.92, h, .1)], .035, 8, 'grey')
        dome(p, 0, 3.12, -.35, .8, .9, .34); p.lathe([(.27, 0), (.27, .06), (.22, .1), (0, .12)], .72, 3.12, -1.0, 'y', 20, 'grey'); p.lathe([(.27, 0), (.27, .06), (.22, .1), (0, .12)], -.72, 3.12, -1.0, 'y', 20, 'grey'); lines_on(p, [(-1.15, .0), (-1.15, -1.5), (1.15, -1.5), (1.15, .0)][::-1], 3.12, h=.6, wires=2, every=.9)
        troughs(p, 1.75, 1.06, 1.62, (0,), .24); troughs(p, 1.75, 3.74, .02, (0,), .24); [p.beam((q*.9, .95, 1.5), (q*.9, 1.02, 1.66), .06, .06, 'grey') for q in (-1, 1)]


def hacs(p, x, y, z, yaw=0.0):
    """The high-angle director, Mark IV: a round tub open to the sky, its crew's hoods and glasses, the four-metre rangefinder across its breast, the Type 285's five fishbones over them."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(1.16, 0), (1.16, .08), (1.06, .14), (1.06, .26), (1.3, .36), (1.34, .4), (1.34, 1.32), (1.37, 1.35), (1.37, 1.4), (1.31, 1.42), (1.27, 1.38), (1.27, .5), (0, .5)], ax='y', seg=56, mat='grey'); [p.ring(1.345, .013, 0, v, 0, 'y', 56, 5, 'grey') for v in (.62, 1.02)]; p.bolts(24, 1.11, 0, .08, 0, r=.018); p.lathe([(1.26, .505), (0, .505)], ax='y', seg=40, mat='deck')
        for i in range(12): a = 2*pi*(i+.5)/12; p.push(RY(a)); p.cube(.06, .86, .02, 0, .87, 1.343, 'grey'); p.pop()
        # the rangefinder: its tube through the front of the tub, its ends' windows
        for q in (-1, 1):
            p.lathe([(0, 0), (.2, 0), (.2, 1.72), (.19, 1.78), (.25, 1.82), (.25, 2.22), (.22, 2.28), (0, 2.29)], 0, 1.36, .62, 'x' if q > 0 else '-x', 28, 'grey'); [p.lathe([(.18, d-.022), (.214, d), (.18, d+.022)], 0, 1.36, .62, 'x' if q > 0 else '-x', 28, 'grey') for d in (.7, 1.3)]; p.lathe([(.15, 0), (.15, .3), (.12, .3), (.12, .27), (0, .27)], q*2.02, 1.36, .62, 'z', 18, 'dark'); p.lathe([(.12, .275), (0, .275)], q*2.02, 1.36, .62, 'z', 16, 'glass')
            p.box(.42, .5, .46, q*.55, 1.3, .1, .08, 'grey'); p.lathe([(0, -.1), (.07, -.1), (.075, .2), (.1, .3), (.1, .42), (.08, .42), (.075, .38), (0, .38)], q*.55, 1.66, .1, 'z', 16, 'dark'); p.box(.34, .06, .34, q*.55, .98, -.5, .025, 'dark'); p.box(.32, .36, .05, q*.55, 1.2, -.68, .022, 'dark')
        w = [(1.3*math.sin(a), 1.3*math.cos(a)) for a in [lerp(-1.25, 1.25, i/14) for i in range(15)]]; p.add([(a, 1.4, b) for a, b in w]+[(a*.93, 1.84, b*.93) for a, b in w], [(i, i+1, 16+i, 15+i) for i in range(14)]+[(i, 15+i, 16+i, i+1) for i in range(14)], 'glass'); p.tube([(a*.93, 1.84, b*.93) for a, b in w], .018, 6, 'grey'); [p.rod((w[i][0], 1.4, w[i][1]), (w[i][0]*.93, 1.84, w[i][1]*.93), .014, 5, 'grey') for i in range(0, 15, 2)]
        p.push(RY(pi)); p.rungs(0, .1, 1.35, 1.35, 'z+', .34, .3, .1); p.pop()
        for q in (-1, 1): p.tube([(q*.98, 1.36, -.1), (q*.98, 2.3, .0)], .035, 8, 'grey'); p.rod((q*.98, 2.0, -.03), (q*.86, 1.4, -.85), .022, 6, 'grey')
        p.tube([(-1.5, 2.3, .0), (1.5, 2.3, .0)], .04, 8, 'grey')
        for x_ in (-1.4, -.7, 0, .7, 1.4):                                                # each fishbone: a boom, its ribs shortening ahead, a reflector behind
            p.tube([(x_, 2.34, -.3), (x_, 2.34, 1.35)], .02, 6, 'dark'); [p.rod((x_, 2.34-h, v), (x_, 2.34+h, v), .009, 5, 'dark') for v, h in [(-.27, .3), (-.08, .27)]+[(.1+.17*i, .235-.012*i) for i in range(8)]]


def lantern(p, x, y, z):
    """The Type 273's lantern: a round perspex house on its seat, the two dishes turning inside."""
    p.lathe([(.7, 0), (.7, .1), (.78, .14), (.78, .24), (0, .24)], x, y, z, 'y', 40, 'grey'); p.lathe([(.74, .24), (.74, 1.62)], x, y, z, 'y', 40, 'glass'); p.lathe([(.8, 1.62), (.8, 1.72), (.7, 1.84), (.3, 1.97), (.1, 2.0), (.1, 2.12), (0, 2.14)], x, y, z, 'y', 40, 'grey')
    [p.rod((x+.745*math.sin(a), y+.24, z+.745*math.cos(a)), (x+.745*math.sin(a), y+1.62, z+.745*math.cos(a)), .017, 5, 'grey') for a in [2*pi*i/12 for i in range(12)]]; [p.ring(.75, .018, x, y+v, z, 'y', 40, 5, 'grey') for v in (.68, 1.16)]
    [p.lathe([(0, .0), (.28, .06), (.42, .16)], x, y+v, z-.05, 'z', 18, 'dark') for v in (.62, 1.22)]


def aerial281(p, y, z, w=1.5):
    """The Type 281's aerial on a topmast's head: a turning head, its frame of dipoles and reflectors."""
    p.lathe([(.13, 0), (.17, .06), (.17, .34), (.1, .42), (0, .43)], 0, y, z, 'y', 18, 'dark')
    for h in (.62, 1.5):
        p.tube([(-w, y+h, z), (w, y+h, z)], .03, 7, 'grey')
        for q in (-1, -.33, .33, 1): p.rod((q*w, y+h, z-.32), (q*w, y+h, z+.42), .016, 5, 'grey'); p.rod((q*w-.38, y+h, z+.42), (q*w+.38, y+h, z+.42), .014, 5, 'dark'); p.rod((q*w-.42, y+h, z-.32), (q*w+.42, y+h, z-.32), .014, 5, 'dark')
    p.tube([(0, y+.4, z), (0, y+1.55, z)], .05, 8, 'grey'); [p.rod((q*w*.7, y+.62, z), (0, y+1.5, z), .013, 5, 'grey') for q in (-1, 1)]


def siren(p, x, y, z, s): p.beam((x, y, z-.12), (x, y, z+.55), .1, .1, 'grey'); p.lathe([(.05, 0), (.07, .25), (.17, .5), (.21, .52), (0, .4)], x, y+.12, z+.4, 'z', 18, 'brass'); p.cyl(.06, .3, x, y-.1, z+.45, 'y', 12, .01, 'brass')


def plinth(p, x, z, y0, y1, r, R, ribs=14, n=56, door=None):
    """A gun's or a director's round tower: its trunk, the stage flared out over it on its knees."""
    p.lathe([(r+.1, y0-.02), (r+.1, y0+.1), (r, y0+.18), (r, y1-.95), (r+.04, y1-.86), (R-.12, y1-.16), (R, y1-.1), (R, y1), (0, y1)], x, 0, z, 'y', n, 'grey'); p.lathe([(R-.05, y1+.004), (0, y1+.004)], x, 0, z, 'y', n, 'deck'); [p.ring(r+.012, .022, x, v, z, 'y', n, 5, 'grey') for v in [lerp(y0, y1, t) for t in (.3, .55)]]
    [p.beam((x+(r+.02)*math.sin(a), y1-1.15, z+(r+.02)*math.cos(a)), (x+(R-.14)*math.sin(a), y1-.17, z+(R-.14)*math.cos(a)), .05, .15, 'grey') for a in [2*pi*(k+.5)/ribs for k in range(ribs)]]
    if door is not None:
        with p.at(T(x, 0, z) @ RY(door)): p.door(0, y0+.18, r-.01, 'z+', .62, 1.5)


# ---- under water ---------------------------------------------------------------------------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); K.crease = 40; out.append(K); q = lambda x0, z0, y0, x1, z1, y1, arms, d: (x0/FT, fr(z0), hf(y0), x1/FT, fr(z1), hf(y1), [(fr(z), a/FT, b/FT) for z, a, b in arms], d)
    K_.screws(K, [q(6.1, -52.0, -7.5, 6.95, -80.0, -6.75, ((-78.2, 4.0, 7.6),), 30.0), q(2.2, -66.0, -7.9, 3.0, -93.4, -7.15, ((-91.6, 1.2, 3.6),), 36.0)])
    for s in (1, -1): rudder(K, smooth([(-9.0, -95.9), (-8.6, -95.55), (-7.6, -95.25), (-6.0, -95.15), (-4.8, -95.25), (-3.6, -95.5)], 4), smooth([(-9.0, -99.1), (-8.6, -99.65), (-7.6, -100.2), (-6.2, -100.45), (-5.0, -100.4), (-3.6, -100.05)], 4), .6, x=s*1.45); K.lathe([(.36, -5.4), (.36, -3.2)], s*1.45, 0, -96.6, 'y', 20, 'hull')
    bilge_keel(K, L, -30, 34, y=lambda z: -8.0+.5*((z-2)/32)**2, d=.85)
    for s in (1, -1):                                                                     # her inlets' gratings
        for z, v in ((12, -6.0), (4, -6.0), (-10, -6.0), (-22, -5.8), (-34, -5.6)): x = L.half(z, v); K.push(T(s*(x-.01), v, z) @ RY(s*pi/2)); K.box(1.3, .7, .06, 0, 0, .0, .02, 'hull'); [K.cube(1.1, .04, .05, 0, -.24+.12*k, .035, 'dark') for k in range(5)]; K.pop()


# ---- on her side ---------------------------------------------------------------------------------------------------------------------------------------------
LET = {'T': [[(0, 1), (1, 1)], [(.5, 1), (.5, 0)]], 'I': [[(.5, 1), (.5, 0)]], 'G': [[(1, .82), (.72, 1), (.28, 1), (0, .75), (0, .25), (.28, 0), (.75, 0), (1, .2), (1, .48), (.6, .48)]], 'E': [[(1, 1), (0, 1), (0, 0), (1, 0)], [(0, .52), (.8, .52)]], 'R': [[(0, 0), (0, 1), (.7, 1), (1, .85), (1, .62), (.7, .48), (0, .48)], [(.5, .48), (1, 0)]]}
def strake(F, sg, z0, z1, v, r=.05, n=60, out=.0, mat='grey'):
    """A line along her side, four-sided: only its outer faces are ever seen."""
    F.tube([(sg*(L.half(z, v(z) if callable(v) else v)+out), v(z) if callable(v) else v, z) for z in [lerp(z0, z1, i/n) for i in range(n+1)]], r, 4, mat)


def fungo(p, x, y, z, r=.42, h=.86, wheel=False):
    """A mushroom ventilator: its lid over a tapered neck, on four splayed feet; some with their handwheel."""
    p.lathe([(r*.62, 0), (r*.6, h*.18), (r*.9, h*.5), (r, h*.56), (r, h*.67), (r*.94, h*.7), (r*1.04, h*.79), (r*1.04, h*.88), (r*.8, h*.95), (0, h)], x, y, z, 'y', 20, 'grey')
    for k in range(4): p.push(T(x, y, z) @ RY(pi/4+pi/2*k)); p.side([(r*.55, 0), (r*1.12, 0), (r*.62, h*.38)], .035, 0, mat='grey'); p.pop()
    if wheel: p.rod((x, y+h, z), (x, y+h+.2, z), .025, 6, 'dark'); p.handwheel(r*.72, x, y+h+.2, z, ax='y', mat='dark', knob=False)


def on_side(out):
    F = P('Hull_Fittings'); out.append(F); lo = FM; F.tube([(0, h, z+.02) for h, z in [(v-T0, L.z(L.stem(v/FT))) for v in (1.2, 3.0, 5.0, 7.0, 9.0, 11, 13, 15, 17, 18.6)]], .1, 8, 'hull')
    y0, y1 = 2.75, -1.2
    F.port_seg = 14; zz = [lerp(-36.8, -101, i/30) for i in range(31)]+[-103, -104.4, -105.4, -105.8, -106.1, -106.35, -106.55, -106.72, -106.85, -106.94]; R = [(L.half(z, lo(z))+.012, lo(z)+.018, z) for z in zz]; F.tube(R+[(0, lo(-107)+.018, -107.0)]+[(-a, b, c) for a, b, c in reversed(R)], .06, 5, 'grey')   # her quarterdeck's edge, right round her stern
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+swell(z)+.014), FC(z)+.018, z) for z in edge_z(ZB, 104.2)], .06, 5, 'grey')
        G6 = [IN6[0][1]]+[e for g in IN6[1:] for e in g]+[97]; [strake(F, sg, a, b, lambda z: FC(z)-.4, .034, max(4, round((b-a)/1.8))) for a, b in zip(G6[::2], G6[1::2])]; strake(F, sg, ZB, 98, lambda z: lo(z)-.02, .03, 90); strake(F, sg, -98, ZB-.2, lambda z: lo(z)-.36, .028, 60)
        # her armour's edges: the upper belt's top, the main belt's top, her degaussing cable in its clips under the deck
        strake(F, sg, -52, 62, lambda z: lo(z)-.1, .04, 70); strake(F, sg, -92, 94, lambda z: y0, .045, 110)
        # her plating, in and out: every other strake lapped over its neighbours, three centimetres proud, each sheet's butt staggered on the next; her main belt's plates under them, thicker, their edges bevelled
        def lapped(za, zb, vb, vt, sheet, t=.03, bev=.03, off=0.0):
            n = max(1, round((zb-za)/sheet)); X = [za]+[za+(zb-za)*(i+off)/n for i in range(n+1) if .15 < i+off < n-.15]+[zb]
            for a, b in zip(X, X[1:]):
                a += .015; b -= .015; m = max(2, round((b-a)/2.2)); Zs = [lerp(a, b, i/m) for i in range(m+1)]; R_ = []
                for k, (f, o) in enumerate(((0, -.01), (0, t), (.5, t), (1, t), (1, -.01))): R_.append([(sg*(L.half(z, lerp(vb(z), vt(z), f))+o), lerp(vb(z), vt(z), f)+(bev if k == 1 else -bev if k == 3 else 0), z) for z in Zs])
                for lo_, hi_ in zip(R_, R_[1:]):
                    q = lo_+hi_; w = len(lo_); F.add(q, [(i, i+1, w+i+1, w+i)[::1 if sg < 0 else -1] for i in range(w-1)], 'grey')
                for e in (0, -1): f = [r_[e] for r_ in R_]; facet(F, f if (e == 0) == (sg > 0) else f[::-1])
        spans = [(a+(.2 if a < -50 else 0), min(b, 95)) for a, b in zip(G6[::2], G6[1::2])]
        for a, b in spans: lapped(a, b, lambda z: lo(z)+.04, lambda z: FC(z)-1.68, 5.4) if b-a > 1 else None
        lapped(-92, ZB-.5, lambda z: 2.28, lambda z: lo(z)-1.52, 5.6, off=.4); lapped(ZB-.5, 92, lambda z: 3.05, lambda z: lo(z)-1.1, 5.6, off=.3)
        lapped(-52, 62, lambda z: 1.72, lambda z: 2.72, 4.6, .05, .05)
        for h in (.74, .84): [F.tube([(sg*(L.half(z, FC(z)-h)+.03), FC(z)-h, z) for z in [lerp(a, b, i/24) for i in range(25)]], .036, 4, 'grey') for a, b in zip(G6[::2], G6[1::2])]
        for i in range(70):
            z = ZB+1+2.2*i
            if in6(z, .15) or z > 104: continue                                             # none past her stem
            F.push(T(sg*(L.half(z, FC(z)-.79)+.04), FC(z)-.79, z) @ RY(sg*pi/2)); F.cube(.07, .28, .09, 0, 0, 0, 'grey'); F.pop()
        for h in (.74, .84): F.tube([(sg*(L.half(z, lo(z)-h)+.03), lo(z)-h, z) for z in [lerp(-99, ZB-.4, i/30) for i in range(31)]], .036, 4, 'grey')
        for i in range(48):                                                               # the butts of her plates
            z = -98+4.1*i
            if z > 97: break
            for a, b in (((FC(z)-.42, lo(z)+.05),) if z > ZB+.5 and not in6(z) else ())+((lo(z)-.08 if z > ZB else lo(z)-.38, y0+.04), (y0-.04, .3)): z_ = z+(2.05 if b < 2 else 0); F.tube([(sg*(L.half(z_, v)+.004), v, z_) for v in [lerp(a, b, k/4) for k in range(5)]], .016, 4, 'grey')
        for z in (89, 70, 49, 34, 18.3, -13.5, -28.5, -46, -63.4, -78, -91):                     # rungs up her side
            v = .7; h1 = (FC(z) if z > ZB else lo(z))-.3
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.12), v, z-.2), (sg*(x+.12), v, z+.2), (sg*(x-.02), v, z+.2)], .016, 4, 'rail'); v += .38
        # her scuttles: the forecastle's row, the old battery's behind its new plating, the row under them fore and aft
        for z in (97, 94.2, 91.4, 88.0, 84.6, 81.8, 78.6, 75.4, 72.4, 69.4, 66.2, 63.6, 60.6, 57.4, 54.6, 51.4, 48.6, 45.4, 42.6, 39.4, 36.6, 33.8, 30.4, 27.6, 24.4, 21.6, 18.6, 15.2, 12.8, 9.4, 6.6, 3.2, .4, -3, -5.8, -9.2, -12, -15.4, -18.2, -21.6, -24.4, -27.8, -30.6, -34.4, -37.2, -40.6, -43.4, -46.6, -49.6, -53, -55.8): in6(z, .3) or z < ZB or scuttle(F, sg, z, FC(z)-1.4, .16)
        for z in (93, 89.8, 86.4, 83, 79.8, 76.4, 73.2, 70, 66.8, 63.4): scuttle(F, sg, z, lo(z)-.85, .16)
        for z in (-38.6, -41.2, -44.4, -47.6, -51.2, -54.4, -58, -61.6, -64.4, -68.4, -71.4, -75, -78.2, -81.4, -84.6, -87.6, -90.6, -93.6, -99.6): scuttle(F, sg, z, lo(z)-1.25, .17)
        for z in (-74, -77.6, -81, -84.4, -88): scuttle(F, sg, z, lo(z)-3.1, .15)
        for z in (76, 57, 29.4, 17.2, -14.6, -22, -42, -56, -83): t = FC(z) if z > ZB else lo(z); F.tube([(sg*(L.half(z, t-.5)-.05), t-.5, z)]+[(sg*(L.half(z, v)+.065), v, z) for v in [lerp(t-.6, 1.6 if abs(z) < 50 else .9, k/8) for k in range(9)]], .05, 6, 'grey')
        for z, v in ((29, 3.6), (22.4, 1.7), (8.8, 1.6), (4.8, 1.6), (-7.6, 1.6), (-11, 1.6), (-26, 1.7), (-45, 3.4), (-70, 1.8)): F.push(T(sg*(L.half(z, v)-.02), v, z) @ RY(sg*pi/2)); F.lathe([(.2, -.05), (.2, .06), (.14, .07), (.13, -.02), (0, -.02)], ax='z', seg=16, mat='grey'); F.box(.5, .04, .22, 0, .27, .09, .012, 'grey'); F.pop()   # her discharges under their lips
        one_anchor(F, sg, 97.4, FC(97.4)-2.0, 1.35)
        q = [(sg*(L.half(z, 5.9)+.24), 5.9, z) for z in [lerp(52, 35, i/8) for i in range(9)]]; F.tube(q, .14, 12, 'wood'); [F.cube(.4, .1, .16, a-sg*.12, b-.18, c, 'grey') for a, b, c in q[::4]]                                             # her boat boom
        # her accommodation ladder griped up along the quarter
        z0, z1 = -80.4, -73.4; x, v = sg*(ME(-77)+.5), lo(-77)-.6; F.stairs((x, v-.05, z0), (x, v+.02, z1), .85); [F.beam((sg*(ME(e)-.3), v-.16, e), (x+sg*.45, v-.13, e), .08, .1, 'grey') for e in (z0+.4, (z0+z1)/2, z1-.4)]
        # her name in brass on her quarter
        h, w, g, z = .34, .24, .15, -96.6
        for c in 'TIGER':
            for st in LET[c]:
                n = [(a, b) for i, (a, b) in enumerate(st)]; F.tube([(sg*(L.half(z-sg*(a*w-.6*sg)*1.0, 3.72+b*h)+.02), 3.72+b*h, z-sg*(a*w-.6*sg)) for a, b in n], .022, 5, 'brass')
            z -= sg*(w+g)
    one_anchor(F, -1, 92.2, FC(92.2)-2.05, 1.2)
    # the fairlead at her stem, the jack's step; the stern light and the lip over her counter
    v = FC(105); F.lathe([(.26, -.35), (.34, -.3), (.34, .3), (.26, .35), (.2, .3), (.2, -.3), (.26, -.35)], 0, v+.28, 105.0, 'z', 24, 'grey'); F.box(.5, .1, .8, 0, v+.02, 105.0, .02, 'grey')


def edge_z(a, b):
    """Places along her deck's edge from a to b, close together where it swells out over her guns."""
    q = {a, b, *XZ, *[z for z in [lerp(-60, 106, i/80) for i in range(81)] if a < z < b and not in6(z)]}
    for c in (C6[0], C6[1], C6[4]): q |= {c-2.6+5.2*i/16 for i in range(17)}
    return sorted(z for z in q if a <= z <= b)


def rails6(F):
    """Her lifelines from her bridge aft, out round the swells over her guns, open where her catapult goes over her side."""
    for sg in (1, -1):
        for a, b, h in ((ZB+.12, 18.2, 1.0), (18.4, 27.0, .5), (27.2, 29.4, 1.0)): lines_on(F, [(sg*(ME(z)+swell(z)-.12), z) for z in edge_z(a, b)], lambda x, z: U(min(abs(x), ME(z)), z)-.01, h=h, every=1.75)       # low before the sixth gun, struck down for its barrel


# ---- her forecastle ----------------------------------------------------------------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); zc, zh = 83.4, 93.6
    for sg in (1, -1):
        xc, xh = sg*1.8, sg*2.5; n = 26; f = lambda t: (lerp(xh, xc, t), lerp(zh, zc+1.2, t)); F.cable([(f(i/n)[0], U(*f(i/n))+.15, f(i/n)[1]) for i in range(n+1)]+[(xc, U(xc, zc)+.56, zc+.72)], .1); F.cable([(xc-sg*.75, U(xc, zc)+.48, zc+.1), (xc-sg*.86, U(xc, zc)+.2, zc-1.0), (xc-sg*.44, U(xc, zc)+.16, zc-1.9)], .1)
        F.lathe([(.72, 0), (.72, .18), (.56, .34), (.42, .34), (.4, .02), (0, .02)], xh, U(xh, zh), zh+.15, 'y', 32, 'grey')
        for t in (.24, .56): x, z = f(t); F.box(.56, .32, 1.1, x, U(x, z)+.18, z, .06, 'grey'); F.beam((x, U(x, z)+.32, z), (x, U(x, z)+.72, z-.46), .09, .09, 'dark')
        # the plate her cables run over, let into the planking
        F.prism([(xc-sg*.75, zc+1.4), (xc+sg*.55, zc+1.4), (xh+sg*.62, zh-.2), (xh-sg*.62, zh-.2)][::sg], lambda x, z: U(x, z)+.004, lambda x, z: U(x, z)+.02, 'grey', bottom=False)
        for x, z, k in ((xc, zc, .95), (sg*4.3, 77.6, .62)):                              # her capstans
            v = U(x, z); F.lathe([(a*k, b*k) for a, b in ((1.3, -.05), (1.3, .08), (1.1, .14), (.92, .3), (.68, .5), (.62, .95), (.74, 1.3), (.94, 1.42), (.96, 1.5), (.96, 1.82), (.86, 1.9), (0, 1.94))], x, v, z, 'y', 44, 'grey'); [F.box(.2*k, .16*k, .05, x+.96*k*math.sin(a), v+1.66*k, z+.96*k*math.cos(a), .01, 'black', RY(a)) for a in [2*pi*i/12 for i in range(12)]]
            for i in range(8): a = 2*pi*i/8; F.tube([(x+r_*k*math.sin(a), v+h_*k, z+r_*k*math.cos(a)) for r_, h_ in ((1.06, .2), (.8, .44), (.68, .8), (.74, 1.12), (.91, 1.38))], .055*k, 5, 'dark')
            F.bolts(16, 1.18*k, x, v+.08*k, z, r=.026)
        for x, z, r, h, w in ((1.3, 100.4, .28, .7, 0), (3.2, 90.4, .34, .8, 1), (6.0, 81.6, .36, .85, 0), (6.8, 76.0, .38, .9, 1), (9.3, 62.4, .38, .9, 0), (10.0, 49.4, .38, .9, 0), (11.0, 40.6, .36, .85, 1), (11.6, 16.4, .34, .8, 0), (11.6, 9.4, .34, .8, 1), (11.6, 3.0, .34, .8, 0), (10.6, -22.6, .36, .85, 1), (11.6, -43.4, .36, .85, 1), (6.6, -28.4, .36, .85, 0), (7.4, -57.4, .34, .8, 1), (10.9, -51.6, .36, .85, 0)): fungo(F, sg*x, U(x, z), z, r, h, bool(w))
        for x, z, w, l in ((5.2, 84.0, .9, 1.3), (7.6, 72.4, .95, 1.4), (9.2, 58.4, 1.0, 1.4), (9.0, 47.4, 1.0, 1.4), (10.4, 36.2, .95, 1.3), (9.6, -24.6, 1.0, 1.4), (4.6, -34.0, 1.0, 1.4), (6.2, -56.4, .9, 1.2), (4.6, -44.6, 1.0, 1.4)): hatch(F, sg*x, U(x, z), z, w, l)
        for x, z, a in ((5.4, 88.4, .3), (8.4, 67.0, .25), (11.0, 46.6, pi/2), (9.1, 15.6, pi/2), (12.4, -26.4, pi/2), (11.6, -45.6, 1.5)): hosereel(F, sg*x, U(x, z), z, sg*a, .44, .68)
        cable_drum(F, sg*5.6, U(5.6, 72.4), 71.4, 0, .6, .95); us.paravane(F, sg*10.6, U(10.6, 55)+.45, 55.0, pi); us.paravane(F, sg*11.0, U(11, 51)+.45, 50.6, pi); F.locker(sg*2.6, U(2.6, 89), 88.6, 1.3, .85, .6, .2*sg, 'grey'); F.locker(sg*2.3, U(2.3, 70), 70.8, 1.4, .85, .6, 0, 'grey'); cable_drum(F, sg*6.2, U(6.2, -36.4), -36.4, pi/2, .55, .9)
        q = side(smooth([(10.2, 63.4), (8.6, 66.6), (6.0, 69.6), (3.0, 72.6), (.02, 74.6)], 3), sg); hh = .95; F.wall(q, lambda a, b: U(a, b)-.05, lambda a, b: U(a, b)+hh, .06); F.tube([(a, U(a, b)+hh, b) for a, b in q], .05, 6, 'grey')         # her breakwater, its knees behind
        for (a, b), (c, d) in zip(q, q[1:]):
            for t in (.25, .75): x, z = lerp(a, c, t), lerp(b, d, t); F.push(T(x, U(x, z), z-.03)); F.side([(0, 0), (0, hh-.05), (-.1, hh-.05), (-.7, .06), (-.7, 0)], .035, 0, mat='grey'); F.pop()
        F.tube([(sg*12.1, U(12, 4)+.55, 14.6), (sg*12.1, U(12, 4)+.55, .4)], .13, 12, 'wood'); [F.box(.3, .5, .2, sg*12.1, U(12, 6)+.22, lerp(14.6, .4, t), .03, 'grey') for t in (.08, .5, .92)]
        for z in (-24.4, -31.6): raft_flat(F, sg*(11.0 if z > -30 else 7.0), U(8.6, z)+.22, z, 1.6, 2.8, .17)
        K_.davit_boat(F, sg, fr(34.2), sg > 0)
        for x, z in ((12.9, 17.2), (12.9, 6.4), (12.9, .4), (11.9, -18.6)): bitt_(F, sg*x, U(x, z), z)
    for z, w, l in ((97.6, .8, 1.0), (87.8, .9, 1.2), (79.4, 1.0, 1.4), (68.6, 1.2, 1.5), (-32.0, 1.6, 2.0), (-55.6, 1.2, 1.5)): hatch(F, 0, U(0, z), z, w, l)
    v = U(0, 91.4); F.lathe([(.76, 0), (.76, .1), (.52, .2), (.48, .48), (0, .48)], 0, v, 91.4, 'y', 28, 'grey'); F.box(.94, .7, .76, 0, v+.8, 91.4, .08, 'grey'); [F.cyl(.18, .16, q*.55, v+.82, 91.4, 'x', 18, .02, 'dark') for q in (-1, 1)]
    K_.lines(F, fr(103.0), fr(98.6), 1.5); K_.lines(F, fr(93.6), fr(39.0), 1.75); rails6(F); K_.gear(F, tuple(fr(z) for z in (99.6, 85.0, 71.0, 53.0, 29.0, -27.0, -45.0)), tuple(fr(z) for z in (80.6, 64.6, 48.0, -25.0, -42.4)), (), nets=(), rafts=())
    b = U(0, 102.6); F.tube([(.26, b, 102.6), (.26, b+5.6, 103.0)], .05, 8, 'grey'); F.lathe([(.08, 0), (.08, .09), (0, .14)], .26, b+5.6, 103.0, 'y', 12, 'grey'); [F.rod((.26+q*.6, b, 101.5), (.26, b+2.8, 102.8), .03, 5, 'grey') for q in (-1, 1)]
    # her rails round the end of her forecastle deck: along its two slants and across its point, open where the ladders come up and where her catapult goes over it
    for sg in (1, -1):
        (ax, az), (bx, bz) = AFT[0], AFT[1]; d = math.dist((ax, az), (bx, bz)); nx, nz = (bz-az)/d, -(bx-ax)/d; e = lambda k: (sg*(lerp(ax, bx, k)-nx*.13), lerp(az, bz, k)-nz*.13); k0 = (CZ-1.7-az)/(bz-az); k1 = (CZ+1.7-az)/(bz-az)
        for a, b in ((.01, LAD[1]+.004), (LAD[1]+.08, k0), (k1, 1)): lines_on(F, [e(a), e(b)], U, every=1.5)
        o = [e(1)]+[(sg*(x-.13), z+(.05 if z < -36 else 0)) for x, z in AFT[2:]]; lines_on(F, o, U, h=.95, every=1.6)
        c = lambda k: (lerp(ax, bx, k)+nx*.54, lerp(az, bz, k)+nz*.54); lo, hi = c(LAD[0]), c(LAD[1]+.012); F.stairs((sg*lo[0], Q(*lo), lo[1]), (sg*hi[0], FC(hi[1])+.05, hi[1]), .8)
        k = LAD[1]+.042; s0, s1 = [(lerp(ax, bx, k+q), lerp(az, bz, k+q)) for q in (-.032, .032)]; y = top_(*s1)                                                                    # the landing the ladder comes up to, on its knees
        F.prism([(sg*x, z) for x, z in ((s0[0], s0[1]), (s0[0]+nx*.98, s0[1]+nz*.98), (s1[0]+nx*.98, s1[1]+nz*.98), (s1[0], s1[1]))][::-sg], y-.06, y+.02, 'grey'); [bracket(F, (sg*x, z), (sg*(x+nx*.94), z+nz*.94), y-.05, .7, .05) for x, z in (s0, s1)]
        lines_on(F, [(sg*(s1[0]+nx*q), s1[1]+nz*q) for q in (.02, .93)]+[(sg*(s0[0]+nx*.93), s0[1]+nz*.93)], y+.02, every=.95)
    lines_on(F, [(-AFT[0][0]+.1, ZT+.1), (AFT[0][0]-.1, ZT+.1)], U, every=1.5)


def bitt_(p, x, y, z, r=.15, h=.46, d=.76):
    with p.at(T(x, y, z)): p.box(d*.9, .08, d*2.1, 0, .04, 0, .02, 'grey'); [p.lathe([(r, 0), (r, h*.8), (r*1.25, h*.86), (r*1.25, h), (0, h+.03)], 0, .06, e*d*.62, 'y', 18, 'grey') for e in (-1, 1)]


# ---- the bulkhead at her forecastle's break ---------------------------------------------------------------------------------------------------------------------
def break_(out):
    """The end of her forecastle: from the corner at her aftermost 6-inch gun its bulkhead runs in on either side to a blunt point before X
    turret, and her forecastle deck lies over it, planked, carried out round over the gun. Flat plates, the corners hard."""
    A = P('Break'); out.append(A); A.crease = 25; N = 14; Y = lambda x, z: top_(x, z)+.003
    zs = sorted({*[z for _, z in AFT], *[lerp(ZT, -38.9, i/14) for i in range(15)]}); V = [(across(AFT, z)*(2*i/N-1), Y(across(AFT, z)*(2*i/N-1), z), z) for z in zs for i in range(N+1)]
    A.add(V, [(k*(N+1)+i, (k+1)*(N+1)+i, (k+1)*(N+1)+i+1, k*(N+1)+i+1) for k in range(len(zs)-1) for i in range(N)], 'wood')
    E = [(0, ZT)]+AFT; dn = lambda o, y: [(x, y(x, z), z) for x, z in o]
    for s in (1, -1):
        def run(o, y0, y1, step=2.2):                                                    # flat plates under a line of the plan, aft to forward
            for (ax, az), (bx, bz) in zip(o, o[1:]):
                n = max(1, round(math.dist((ax, az), (bx, bz))/step)); w = [(lerp(ax, bx, i/n), lerp(az, bz, i/n)) for i in range(n+1)]; strip(A, s, dn(w, y1), dn(w, y0))
        run(E, lambda x, z: top_(x, z)-.2, Y); run([(0, ZT)]+WALL, lambda x, z: Q(x, z)-.1, lambda x, z: top_(x, z)-.01)
        z2 = [z for z in zs if z >= -38.9-1e-6]; strip(A, s, [(across(AFT, z), top_(across(AFT, z), z)-.2, z) for z in z2], [(across(WALL, z)-.05, top_(across(AFT, z), z)-.2, z) for z in z2])       # the ceiling over the gun
        h = L.half(ZB, 6.3)+.01; facet(A, [(s*x, y, ZB-.004) for x, y in ((10.9, FM(ZB)-.05), (h, FM(ZB)-.05), (h, FC(ZB)-.1), (10.9, FC(ZB)-.1))][::s], two=True)                      # and the bulkhead that closes her side ahead of it
        for h_, r_, e in ((.0, .055, .02), (-.2, .032, .012)): A.tube([(s*(x+e), Y(x, z)+h_, z-(e if z == ZT else 0)) for x, z in E], r_, 5, 'grey')
        n = 0
        for (ax, az), (bx, bz) in zip(E[1:], E[2:]):
            l = math.dist((ax, az), (bx, bz)); nx, nz = (bz-az)/l, -(bx-ax)/l; w = math.atan2(s*nx, nz)
            for i in range(max(1, round(l/.45))): t = (i+.5)/max(1, round(l/.45)); A.push(T(s*(lerp(ax, bx, t)+nx*.005), Y(lerp(ax, bx, t), lerp(az, bz, t))-.1, lerp(az, bz, t)+nz*.005) @ RY(w)); A.bolt(0, 0, 0, .022, ax='z', mat='grey'); A.pop()
        for (ax, az), (bx, bz) in zip(WALL, WALL[1:]):                                       # the foot of the bulkhead, its plating, the angle down each corner
            l = math.dist((ax, az), (bx, bz)); nx, nz = (bz-az)/l, -(bx-ax)/l; n = max(1, round(l/2)); A.tube([(s*(lerp(ax, bx, i/n)+nx*.02), Q(lerp(ax, bx, i/n), lerp(az, bz, i/n))+.05, lerp(az, bz, i/n)+nz*.02) for i in range(n+1)], .05, 4, 'grey')
            if az < -39: panels(A, (ax, az), (bx, bz), max(Q(ax, az), Q(bx, bz))+.14, min(FC(az), FC(bz))-.24, 1.9, 0, sides=(s,)); A.tube([(s*(ax+nx*.02), Q(ax, az), az), (s*(ax+nx*.02), top_(ax, az)-.15, az)], .035, 4, 'grey')
        (ax, az), (bx, bz) = WALL[0], WALL[1]; l = math.dist((ax, az), (bx, bz)); nx, nz = (bz-az)/l, -(bx-ax)/l; w = math.atan2(s*nx, nz)
        at = lambda t: T(s*(lerp(ax, bx, t)+nx*.024), Q(lerp(ax, bx, t), lerp(az, bz, t)), lerp(az, bz, t)+nz*.024) @ RY(w)
        for t in (.045, .43, .9): A.push(at(t)); A.door(0, .14, 0, 'z+', .72, 1.62); A.pop()
        for t in (.36, .5, .56, .72, .78, .84): A.push(at(t)); A.port(0, 1.6, 0, 'z+', .16); A.pop()
        for t in (.395, .465, .865): A.push(at(t)); jbox(A, 0, 1.4, .0, 0, .24, .3, .6, 2); lamp_(A, .0, 1.95, .0, 0); A.pop()
        A.push(at(.95)); A.tube([(-.3, .55, .14), (.3, .55, .14), (.3, 1.45, .14), (-.3, 1.45, .14)], .05, 6, 'canvas', closed=True); A.pop()
        for h_ in (2.06, 2.14): A.tube([(s*(lerp(ax, bx, t)+nx*.05), Q(lerp(ax, bx, t), lerp(az, bz, t))+h_, lerp(az, bz, t)+nz*.05) for t in (.01, .5, .99)], .02, 5, 'grey')
        z = -40.8; x = across(WALL, z); A.push(T(s*(x+.02), Q(x, z), z) @ RY(s*(pi/2+.22))); A.port(-.7, 1.6, 0, 'z+', .16); A.port(.7, 1.6, 0, 'z+', .16); A.box(.8, .62, .26, 0, .4, .14, .02, 'grey'); A.pop()
        A.push(T(s*10.97, Q(10.9, -37), -37.0) @ RY(s*pi/2)); A.door(0, .1, 0, 'z+', .6, 1.6); A.pop()
    A.push(T(0, Q(0, ZT), ZT-.02) @ RY(pi)); A.door(0, .14, 0, 'z+', .8, 1.65); [A.port(q*1.02, 1.6, 0, 'z+', .15) for q in (-1, 1)]; A.pop()


# ---- the rings under her guns, the seats of the rest -----------------------------------------------------------------------------------------------------------------
def bays_cut(H):
    """Her side cut away over each bay, from her upper deck to her forecastle deck."""
    n = len(H.F)
    def gone(f): q = [H.V[k] for k in f]; z = sum(v[2] for v in q)/len(q); y = sum(v[1] for v in q)/len(q); return any(a < z < b for a, b, *_ in BAYS) and FM(z) < y < FC(z) and all(abs(v[0]) > 5 for v in q)
    keep = [i for i, f in enumerate(H.F) if not gone(f)]
    for name, v in list(vars(H).items()):
        if isinstance(v, list) and len(v) == n and name != 'V': setattr(H, name, [v[i] for i in keep])


def strip(A, s, p, q, mat='grey'):
    """Flat plates between two lines of places (port side), looking the way they are laid."""
    for (a, b), (c, d) in zip(zip(p, p[1:]), zip(q, q[1:])):
        f = [a, b, d, c]; f = [v for k, v in enumerate(f) if math.dist(v, f[k-1]) > 1e-4]
        if len(f) > 2: facet(A, [(s*x, y, z) for x, y, z in (f if s > 0 else f[::-1])], mat)


def casemates(out):
    """Her 6-inch battery. Each gun's drum stands at the after end of a bay cut a deck high in her side, the bay's back wall coming out to her
    side ahead of it, so that the gun lies along her; over the drum her deck's edge swells out in a curve, and under it a ledge does, carried
    down to her side on a curved plate and its frames. Two amidships share one long sponson with a straight front, a plated house between them;
    the after one looks aft. The sixth stands a deck higher, abreast her bridge, under the platform of a 4-inch."""
    A = P('Casemates'); out.append(A); A.crease = 24; hx = lambda z: L.half(z, 6.3); Y0 = FM; Y1 = lambda z: FC(z)-.2; DP = 1.0
    runs = [(C6[0]-2.6, C6[0]+2.6), (C6[1]-2.6, C6[1]+2.6), (XZ[0], XZ[3]), (C6[4]-2.6, C6[4]+2.6)]
    for s in (1, -1):
        X = 'x' if s > 0 else '-x'; W_ = lambda x, z, w: T(s*x, 0, z) @ RY(s*w)
        # the swells: her deck carried out, its thick edge, the ceiling under it, the ledge the gun stands on, the curved plate below
        for a, b in runs:
            long = b-a > 8; zs = sorted({a, b, *(XZ if long else ()), *[lerp(a, b, i/(26 if long else 18)) for i in range((26 if long else 18)+1)]}); o = lambda z, y, k=1.0, e=0.0: (hx(z)+swell(z)*k+e, y, z); w = lambda z: hx(z)-.12
            zu = sorted({ZB, *[z for z in zs if z > ZB]}) if a < ZB else zs; strip(A, s, [(w(z), FC(z)+.003, z) for z in zu], [o(z, FC(z)+.003) for z in zu], 'wood'); strip(A, s, [o(z, FC(z)+.003, 1, -.002) for z in zu], [o(z, Y1(z)) for z in zu])
            strip(A, s, [o(z, Y1(z)) for z in zu], [(w(z), Y1(z), z) for z in zu]); strip(A, s, [(w(z), Y0(z)+.004, z) for z in zs], [o(z, Y0(z)+.004) for z in zs])
            lv = [(0.004, 1.0), (-.3, 1.0), (-.62, .84), (-1.0, .52), (-1.36, .2), (-1.7, 0)]; R = [[o(z, Y0(z)+h, k, .0 if k else -.02) for z in zs] for h, k in lv]; [strip(A, s, p, q) for p, q in zip(R, R[1:])]
            for v, r_ in ((lambda z: Y1(z), .03), (lambda z: Y0(z)+.004, .034), (lambda z: Y0(z)-.3, .024)): A.tube([(s*(hx(z)+swell(z)+.004), v(z), z) for z in (zu if r_ == .03 else zs)], r_, 4, 'grey')
            n = round((b-a-1.6)/.95)
            for i in range(n+1):                                                        # the frames on the curved plate, the bolts of the two edges
                z = lerp(a+.8, b-.8, i/n); q = [(hx(z)+swell(z)*k+e, Y0(z)+h) for h, k, e in ((-.34, 1, -.01), (-.34, 1, .05), (-.64, .84, .06), (-1.0, .52, .07), (-1.36, .2, .06), (-1.7, 0, .02), (-1.7, 0, -.04))]
                for (x0, y0), (x1, y1) in zip(q[1:], q[2:]): A.beam((s*(x0-.03), y0, z), (s*(x1-.03), y1, z), .035, .1, 'grey')
            for z in [lerp(a+.5, b-.5, i/round((b-a)/.42)) for i in range(round((b-a)/.42)+1)]: [A.bolt(s*(hx(z)+swell(z)+.006), v, z, .022, ax=X, mat='grey') for v in ((FC(z)-.1, Y0(z)-.15) if z > ZB else (Y0(z)-.15,))]
        for (a, b, c, d) in BAYS:
            y0, y1 = Y0(c), Y1(c); zj = a if d > 0 else b; ze = b if d > 0 else a; h = hx(c); k0, k1 = c+d*1.75, ze-d*.02; dep = lambda z: DP if (z-k0)*d <= 0 else lerp(DP, .14, (z-k0)/(k1-k0)); at = lambda z: hx(z)-dep(z)
            zs = sorted({a, b, k0, *[lerp(a, b, i/12) for i in range(13)]})
            if c != C6[0]: strip(A, s, [(at(z), Y1(z), z) for z in zs], [(at(z), Y0(z), z) for z in zs])            # its back wall; its floor and its ceiling; its two ends
            if c != C6[0]: strip(A, s, [(at(z), Y0(z)+.002, z) for z in zs], [(L.half(z, Y0(z)), Y0(z)+.002, z) for z in zs]); strip(A, s, [(L.half(z, Y1(z)), Y1(z), z) for z in zs], [(at(z), Y1(z), z) for z in zs]); strip(A, s, [(L.half(z, FC(z)), FC(z), z) for z in zs], [(L.half(z, Y1(z)), Y1(z), z) for z in zs])
            for z, f in ((a, 1), (b, -1)) if c != C6[0] else (): v = [(at(z), Y0(z), z), (at(z), Y1(z), z)]+[(L.half(z, y)+.004, y, z) for y in [lerp(Y1(z), Y0(z), k/5) for k in range(6)]]; v = v if f > 0 else v[::-1]; facet(A, [(s*x, y, w) for x, y, w in (v if s < 0 else v[::-1])])
            # the drum's collar under the deck, its path on the floor, the armour jambs either side of it
            yb = y0+2.13; A.lathe([(1.77, y1+.01), (1.77, yb+.04), (1.7, yb), (1.665, yb), (1.6, y1+.01)], s*(h-C6X), 0, c, 'y', 56, 'grey'); A.lathe([(1.84, y0), (1.84, y0+.035), (1.7, y0+.05), (1.6, y0+.05)], s*(h-C6X), 0, c, 'y', 56, 'grey')
            for e in (-1, 1) if c != C6[0] else (1,):
                z = c+e*1.72; A.box(.34, y1-y0, .2, s*(h-DP+.14), (y0+y1)/2, z, .015, 'grey'); [A.bolt(s*(h-DP+.31), v, z, .026, ax=X, mat='grey') for v in [lerp(y0+.2, y1-.2, k/5) for k in range(6)]]
            # the cheek behind the gun: her side carried out round the drum to the edge of its port
            hc = c-d*1.36; zc = sorted(lerp(hc, c-d*2.6, i/8) for i in range(9)) if c not in C6[2:4] else ([XZ[0], XZ[1]-.95, hc] if c == C6[2] else [])
            if zc:
                o = lambda z, e=0: hx(z)+swell(z)+e; strip(A, s, [(o(z), Y1(z)+.01, z) for z in zc], [(o(z), Y0(z), z) for z in zc]); strip(A, s, [(o(z)-.07, Y0(z), z) for z in zc], [(o(z)-.07, Y1(z)+.01, z) for z in zc])
                A.beam((s*(o(hc)-.03), y0, hc), (s*(o(hc)-.03), y1, hc), .14, .1, 'grey'); [A.bolt(s*(o(hc-d*.16)+.004), v, hc-d*.16, .024, ax=X, mat='grey') for v in [lerp(y0+.16, y1-.14, k/7) for k in range(8)]]; A.tube([(s*(o(z)+.012), y0+1.12, z) for z in zc], .014, 4, 'grey')
                A.beam((s*(h-DP+.1), (y0+y1)/2, hc-d*.36), (s*(o(hc)-.05), (y0+y1)/2, hc-d*.02), .03, y1-y0, 'grey')
            if c == C6[0]: continue                                                  # the after gun stands at the corner of her forecastle, open aft: its bulkhead is break_'s
            # what is on its back wall: the frames, scuttles, a door, lockers for ready rounds, a rail to hold by, pipes and a lamp under the ceiling
            l = abs(k1-k0); w = pi/2+d*math.atan2(DP-.14, l); q = lambda t: lerp(k0, k1, t)
            for t in (.24, .5, .76): z = q(t); A.beam((s*(at(z)+.03), y0, z), (s*(at(z)+.03), y1, z), .07, .06, 'grey'); A.side([(z-.03, y1), (z+.03, y1), (z+.03, y1-.02), (z-.03, y1-.02)], .5, s*(at(z)+.25), mat='grey'); bracket(A, (s*(at(z)+.02), z), (s*(hx(z)-.04), z), y1, .3, .03)
            for t in (.37, .63) if l > 3.2 else (.37,): z = q(t); A.push(W_(at(z), z, w)); A.port(0, y0+1.55, .0, 'z+', .15); A.pop()
            z = q(.12); A.push(W_(at(z), z, w)); A.door(0, y0+.1, .0, 'z+', .6, 1.6); A.pop()
            z = q(.4); A.push(W_(at(z), z, w)); A.box(.8, .62, .26, 0, y0+.36, .15, .02, 'grey'); [A.box(.02, .5, .03, e, y0+.36, .29, .004, 'dark') for e in (-.2, 0, .2)]; A.pop()
            A.tube([(s*(at(z)+.07), y0+1.02, z) for z in (q(.27), q(.48))], .016, 5, 'rail'); [A.tube([(s*(at(z)+.08), y1-e, z) for z in (q(.04), q(.96))], .028, 5, 'grey') for e in (.16, .25)]
            z = q(.56); A.push(W_(at(z), z, w)); lamp_(A, 0, y0+1.95, .0, 0); jbox(A, .0, y0+1.0, .0, 0, .22, .28, .5, 1); A.pop()
        # the plated house between the two that share a sponson, its front flush with the sponson's edge
        a, b = BAYS[2][1], BAYS[3][0]; e = lambda z: hx(z)+X6-.012; zs = [lerp(a, b, i/4) for i in range(5)]; strip(A, s, [(e(z), Y1(z)+.01, z) for z in zs], [(e(z), Y0(z), z) for z in zs])
        for z, f in ((a, -1), (b, 1)): v = [(hx(z)-.002, Y0(z), z), (hx(z)-.002, Y1(z), z), (e(z), Y1(z), z), (e(z), Y0(z), z)]; v = v if f < 0 else v[::-1]; facet(A, [(s*x, y, w) for x, y, w in (v if s > 0 else v[::-1])]); A.beam((s*(e(z)-.02), Y0(z), z), (s*(e(z)-.02), Y1(z), z), .09, .09, 'grey')
        z = (a+b)/2; y = Y0(z); A.push(W_(e(z), z, pi/2)); [A.port(u, y+1.5, 0, 'z+', .16) for u in (-.95, .95)]; A.box(.94, 1.7, .035, 0, y+1.12, .012, .01, 'grey'); [A.bolt(u, y+v, .03, .024, mat='grey', ax='z') for u in (-.4, .4) for v in (.36, .72, 1.08, 1.44, 1.84)]; [A.tube([(u, y+.14, .012), (u, y+2.28, .012)], .013, 4, 'grey') for u in (-1.35, -.55, .55, 1.35)]; A.tube([(-1.42, y+.62, .012), (1.42, y+.62, .012)], .013, 4, 'grey'); A.pop()
        # the sixth gun's house, on her forecastle deck: a wall aft and a slanting one ahead, from her shelter house out to the drum
        x, zz = U6; y0 = lambda a, b: U(a, b)-.03; yt = SD-.12
        for n_, w_ in enumerate(([(6.85, 18.95), (10.5, 18.95), (10.98, 19.32)], [(10.72, 21.8), (8.0, 24.75)])):
            for (ax, az), (bx, bz) in zip(w_, w_[1:]):
                for f in (1, -1): v = [(ax, y0(ax, az), az), (bx, y0(bx, bz), bz), (bx, yt, bz), (ax, yt, az)]; facet(A, [(s*p, q, r_) for p, q, r_ in v[::f*s]])
                l = math.dist((ax, az), (bx, bz))
                if l > 1: m = lambda t: (lerp(ax, bx, t), lerp(az, bz, t)); aw = pi if n_ == 0 else math.atan2(2.95, 2.72)*1.0; [A.beam((s*m(t)[0], y0(*m(t)), m(t)[1]), (s*m(t)[0], yt, m(t)[1]), .07, .07, 'grey') for t in (.0, .33, .66, 1)]; [(A.push(T(s*m(t)[0], U(*m(t)), m(t)[1]) @ RY(s*aw)), (A.port(0, 1.55, .0, 'z+', .16) if k_ else A.door(0, .12, .0, 'z+', .66, 1.6)), A.pop()) for t, k_ in ((.8 if n_ == 0 else .18, 1), (.5 if n_ == 0 else .82, 0))]; A.tube([(s*lerp(ax, bx, t), U(*m(t))+.04, lerp(az, bz, t)) for t in (0, 1)], .06, 4, 'grey')
        yb = U(*U6)+2.13; A.lathe([(1.78, yt+.01), (1.78, yb+.04), (1.71, yb), (1.665, yb), (1.6, yt+.01)], s*x, 0, zz, 'y', 56, 'grey'); A.lathe([(1.84, U(*U6)-.05), (1.84, U(*U6)+.04), (1.7, U(*U6)+.055), (1.6, U(*U6)+.055)], s*x, 0, zz, 'y', 56, 'grey')
        o = [(s*a, b) for a, b in TUB][::s]; deck_plate(A, o, SD, .13); [A.beam((s*a, SD-.2, b), (s*c, SD-.2, d), .08, .14, 'grey') for a, b, c, d in ((8.5, 18.6, 13.3, 18.6), (8.5, 22.7, 13.1, 22.7), (12.9, 18.2, 12.9, 23.0))]
        e = [(s*a, b) for a, b in TUB[1:]]; shield(A, e if s > 0 else e, SD-.1, SD+1.0, every=.8); plated(A, e, SD-.05, SD+.96, 1.1); lines_on(A, [(s*8.65, 17.95), (s*9.5, 17.72)], SD, every=.9)


TUB = [(8.4, 17.95), (9.9, 17.6), (12.5, 17.6), (13.85, 18.9), (13.85, 22.3), (12.5, 23.6), (10.3, 23.6), (8.42, 22.75)]


def barbettes(out):
    A = P('Barbettes'); out.append(A); r = BR
    for i, (z, y1) in enumerate(TT):
        b = U(0, z)-.06; v1 = y1-.55; A.lathe([(r, b-.45), (r, v1-.12), (r+.07, v1-.09), (r+.07, v1-.02), (r-.12, v1), (0, v1)], 0, 0, z, 'y', 96, 'grey'); A.ring(r+.02, .05, 0, b+.08, z, 'y', 96, 5, 'grey'); A.lathe([(4.0, v1-.02), (4.0, v1+.1), (0, v1+.1)], 0, 0, z, 'y', 72, 'dark')
        [A.beam(((r+.005)*math.sin(a), b+.05, z+(r+.005)*math.cos(a)), ((r+.005)*math.sin(a), v1-.14, z+(r+.005)*math.cos(a)), .2, .02, 'grey') for a in [2*pi*(k+.5)/18 for k in range(18)]]
        with A.at(T(0, 0, z) @ RY(0 if i < 2 else pi)):
            for s in (1, -1):
                if i == 1:
                    for a in (.26, .62, .98): A.push(RY(s*a)); A.side([(r-.02, b+.05), (r+.34, b+.05), (r+.34, b+2.0), (r+.26, b+2.3), (r-.02, b+2.5)], .5, 0, mat='grey', c=.03); A.pop()       # the vent trunks up the front of it
                    A.push(RY(s*1.3)); A.rungs(0, b+.4, v1-.1, r, 'z+', .38, .33, .11); A.pop()
    G = P('Gun_Seats'); out.append(G)
    for s in (1, -1):
        for i, (x, z, a, *v) in enumerate(H4):
            y = v[0] if v else U(x, z); G.lathe([(2.0, y-.1), (2.0, y+.07), (1.9, y+.11), (0, y+.13)], s*x, 0, z, 'y', 60, 'grey'); G.bolts(24, 1.95, s*x, y+.09, z, r=.022)
            if v: [ready_box(G, s*q, SD, w, 1.1, .9, .46, r_) for q, w, r_ in ((9.0, 21.9, s*pi/2), (12.9, 23.0, 0))]; continue
            a0, a1 = ((.36, .86), (.16, .68), (.14, .72))[i]; o = ring_of(s*x, z, 2.5, *((a0*pi, a1*pi) if s > 0 else ((2-a1)*pi, (2-a0)*pi)), 26); shield(G, o, y-.05, y+1.0, every=.8); plated(G, o, y, y+.96, 1.1)
            for dz in ((-3.4, 3.2) if i == 0 else (3.6,)): ready_box(G, s*(x-1.55 if i else x-1.7), U(x, z+dz), z+dz, 1.2, .95, .5, -s*pi/2)
        for (x, y, z, a), dz in zip(PP, (1, -1)):                                        # her pom-poms' stages: an angular tray on a square house, its floor drawn out from it in flat plates
            tray = [(-2.55, -1.75), (-1.5, -2.85), (1.5, -2.85), (2.75, -1.6), (2.75, 1.6), (1.5, 2.85), (-1.5, 2.85), (-2.55, 1.75)]; box = [(-1.25, -1.05), (-1.05, -1.25), (1.05, -1.25), (1.25, -1.05), (1.25, 1.05), (1.05, 1.25), (-1.05, 1.25), (-1.25, 1.05)]
            o, foot = [[(s*(x+u), z+w) for u, w in l][::1 if s > 0 else -1] for l in (tray, box)]; N = len(o); G.prism(foot, SD-.02, y-1.0, 'grey', bottom=False, top=False)
            for i in range(N): j = (i+1) % N; f = [(foot[i][0], y-1.0, foot[i][1]), (o[i][0], y-.12, o[i][1]), (o[j][0], y-.12, o[j][1]), (foot[j][0], y-1.0, foot[j][1])]; facet(G, f, two=True); G.tube([f[0], f[1]], .03, 4, 'grey')
            G.prism(o, y-.12, y, 'grey', top=False); G.prism(o, y-.002, y+.002, 'deck', bottom=False); [G.tube([(u*1.0, v, w) for u, w in foot], .03, 4, 'grey', closed=True) for v in (SD+.06, y-1.0)]
            shield(G, o, y-.12, y+1.0, closed=True, every=.7); plated(G, o, y-.1, y+.96, 1.0, True); lip_ = [(s*(x+u), z+w) for u, w in (tray[2:6] if s > 0 else tray[2:6][::-1])]; lip(G, lip_, y+1.0, .26, .4, .6)
            for u, w in ((2.4, 1.5), (2.4, -1.5)):                                       # its struts, channel bars to the deck's edge
                if x+u*.5 < 9.7: G.beam((s*(x+1.2), SD+.05, z+w*.9), (s*(x+u), y-.16, z+w), .1, .1, 'grey')
            G.push(T(s*x, 0, z) @ RY(pi if dz > 0 else 0)); G.door(0, SD+.12, 1.25, 'z+', .62, min(1.5, y-SD-1.25)); G.pop(); G.push(T(s*x, 0, z) @ RY(s*pi/2)); [G.box(.7, .5, .03, 0, SD+v, 1.26, .008, 'grey') for v in ((1.2,) if y < 14 else (1.2, 2.4))]; G.pop()
            for u, w, q in ((-1.9, 2.0, .7), (-1.9, -2.0, pi-.7), (1.2, 2.45, 0), (1.2, -2.45, pi)): ready_box(G, s*(x+u), y, z+w, .85, .8, .4, s*q)
            q_ = z+dz*3.4; G.push(T(s*(x-1.0), y+.02, q_) @ RY(0 if dz > 0 else pi)); chest(G, 1.5, 1.2, .8); G.pop(); G.box(1.7, .07, 1.0, s*(x-1.0), y-.02, q_, .012, 'grey'); [bracket(G, (s*(x-1.0+e_), z+dz*2.7), (s*(x-1.0+e_), z+dz*3.85), y-.05, .85, .05) for e_ in (-.6, .6)]                                             # the big ready-use locker on its shelf at her end
        for x, v, z, a in O1[:2]: ready_box(G, s*(x-1.0), SD, z+1.35, .8, .8, .42, 0)
        for x, v, z, a in O1[3:]: y = U(x, z); o = ring_of(s*x, z, 1.35, 0, 2*pi, 32)[:32]; shield(G, o[3:], y-.02, y+.98, every=.9)
        for x, v, z, a in O2: y = U(x, z); o = ring_of(s*x, z, 1.5, 0, 2*pi, 36)[:36]; shield(G, o[3:-2], y-.02, y+.86, every=.95); ready_box(G, s*(x-2.1), y, z, .9, .8, .45, -s*pi/2)


# ---- the house her shelter deck lies on ---------------------------------------------------------------------------------------------------------------------------------------
def dsx(z): return lerp(8.53, 5.93, (z-22.4)/16.4)
HS = [(1.95, -14.75), (8.1, -4.9), (8.1, 14.6), (6.9, 14.6), (6.9, 20.2), (8.45, 20.2), (8.45, 22.4), (5.85, 38.8), (3.25, 39.4)]
DS = [(2.2, -14.98), (8.55, -4.8), (8.55, -1.9), (9.9, -1.0), (9.9, 14.7), (8.5, 16.2), (8.53, 20.1), (8.53, 22.4), (dsx(27.5), 27.5), (dsx(28.0)+.72, 28.0), (dsx(30.2)+.72, 30.2), (dsx(30.7), 30.7), (5.93, 38.85), (3.25, 39.5)]
FH = [(4.9, -1.35), (4.9, -.35), (6.3, -.35), (6.3, 3.6), (5.7, 3.6), (5.7, 6.8), (6.3, 6.8), (6.3, 14.2), (5.7, 14.2), (5.7, 15.0)]        # the house round her funnel's foot, her boats on its roof
Y1, Y2, Y3 = 12.6, 14.95, 17.25                                                          # her after superstructure's decks
AC, AR = -9.6, 2.05                                                                     # the middle of its round after end, and how far round that is
AE = [(AR*math.sin(q), AC-AR*math.cos(q)) for q in [pi/2*i/12 for i in range(13)]]; AH = AE+[(2.62, -9.35), (5.45, -2.75), (5.45, -1.35)]       # from her middle, round the end, out over a shoulder, along the slant to its fore wall
def edge_(D, z): return next((lerp(a[0], b[0], (z-a[1])/(b[1]-a[1])) for a, b in zip(D, D[1:]) if a[1] <= z <= b[1] and b[1] > a[1]), D[0][0])


def facet(p, pts, mat='grey', two=False):
    """One flat plate; its corners are its own, so that its edges stay hard. two: seen from both sides."""
    p.add(pts, [tuple(range(len(pts)))], mat)
    if two: n = (Vector(pts[1])-Vector(pts[0])).cross(Vector(pts[2])-Vector(pts[1])).normalized()*.006; p.add([tuple(Vector(v)-n) for v in pts[::-1]], [tuple(range(len(pts)))], mat)


def slat(p, V, mat='grey'):
    """A thin rib: eight corners in pairs across its thickness (four round its outline), every side its own flat plate."""
    a, b = V[::2], V[1::2]; c = sum((Vector(v) for v in V), Vector())/8
    for f in [a, b]+[[a[i], a[(i+1) % 4], b[(i+1) % 4], b[i]] for i in range(4)]: n = (Vector(f[1])-Vector(f[0])).cross(Vector(f[2])-Vector(f[1])); facet(p, f if n.dot(sum((Vector(v) for v in f), Vector())/4-c) > 0 else f[::-1], mat)


def heads(p, a, b, w, every=.3, r=.02):
    """A row of rivet heads along a wall from a to b, standing out on the bearing w."""
    l = math.dist(a, b); n = max(1, round(l/every)); m = RY(w)
    for i in range(n): p.push(T(*[lerp(a[k], b[k], (i+.5)/n) for k in range(3)]) @ m); p.lathe([(r, -.004), (r*.8, r*.7), (0, r*.9)], ax='z', seg=5, mat='grey'); p.pop()


def panels(p, a, b, y0, y1, w=1.5, seed=0, sides=(1, -1), gap=()):
    """The plating of a wall from a to b (port, aft to forward): sheets of steel lapped one over the next, course upon course, their edges standing
    proud, the rivets down every butt. gap: shares of the wall where something else stands, left bare."""
    l = math.dist(a, b); q = math.atan2(b[1]-a[1], -(b[0]-a[0])); nx, nz = math.sin(q), math.cos(q); rows = max(1, round((y1-y0)/2.3)); at = lambda t, y, o: (lerp(a[0], b[0], t)+nx*o, y, lerp(a[1], b[1], t)+nz*o)
    n = max(1, round(l/w))
    for s in sides:
        m = lambda c: (s*c[0], c[1], c[2])
        for j in range(rows):
            u, v = lerp(y0, y1, j/rows), lerp(y0, y1, (j+1)/rows); e = [0]+[(i+(.5 if (j+seed) % 2 else 0))/n for i in range(n+1) if 0 < (i+(.5 if (j+seed) % 2 else 0))/n < 1]+[1]
            for i, (t0, t1) in enumerate(zip(e, e[1:])):
                if (i+j+seed) % 2: continue
                g = .012/l; c = [at(t0+g, u+.02, 0), at(t1-g, u+.02, 0), at(t1-g, v-.02, 0), at(t0+g, v-.02, 0)]; d = [at(t0+g, u+.02, .022), at(t1-g, u+.02, .022), at(t1-g, v-.02, .022), at(t0+g, v-.02, .022)]; Fs = [d]+[[c[k], c[(k+1) % 4], d[(k+1) % 4], d[k]] for k in range(4)]
                for f in Fs: facet(p, [m(x) for x in (f if s > 0 else f[::-1])][::-1])
                for t in (t0, t1):
                    if .02 < t < .98 and not any(abs(t-h) < .4/l for h in gap): k = .06/l*(1 if t == t0 else -1); heads(p, m(at(t+k, u+.1, .021)), m(at(t+k, v-.1, .021)), s*q, .3, .016)


def faced(p, rows, mat='grey', two=False):
    """Flat plates between lines of corners, port half given (aft to forward), both sides laid; a line that starts or ends on her middle is joined across."""
    for lo, hi in zip(rows, rows[1:]):
        for i in range(len(lo)-1):
            f = [lo[i], hi[i], hi[i+1], lo[i+1]]; f = [c for k, c in enumerate(f) if math.dist(c, f[k-1]) > 1e-5]
            if len(f) > 2: facet(p, f, mat, two); facet(p, [(-x, y, z) for x, y, z in f[::-1]], mat, two)


def wall_float(p, s, x, y, z, a, b, r=.17, w=pi/2):
    """A Carley float lashed flat on a wall: its square-cornered copper tube in canvas, its slatted floor, the lashings, the two brackets it hangs on."""
    p.push(T(s*x, y, z) @ RY(s*w)); e = [(u, v, r+.05) for u, v in fil([(-a, -b), (a, -b), (a, b), (-a, b)], 0, .3, 4, 3)]; p.tube(e, r, 10, 'canvas', closed=True); n = max(3, round(2*b/.24)); [p.cube(2*a, .13, .03, 0, lerp(-b+.12, b-.12, k/(n-1)), .1, 'wood') for k in range(n)]
    [p.cube(.05, 2*b+2*r+.06, .025, u, 0, 2*r+.06, 'dark') for u in (-a*.62, 0, a*.62)]; [p.box(.09, .3, 2*r+.1, u, -b-r-.02, r+.04, .008, 'grey') for u in (-a*.7, a*.7)]; p.pop()


def chest(p, w, h, d):
    """A steel locker for ready rounds, its front to z+: on its feet, its lid falling to the front over a gutter, a pair of doors set proud of it on strap hinges, their clips,
    a grab rail, angle bars down its corners, a breather and its lifting eyes."""
    m = lambda s: 'grey'
    p.side([(-d/2, .09), (d/2, .09), (d/2, h-.1), (-d/2, h)], w, 0, mat='grey'); p.side([(-d/2-.03, h), (d/2+.07, h-.115), (d/2+.07, h-.075), (-d/2-.03, h+.045)], w+.1, 0, mat='grey'); [p.box(.09, .1, d-.04, u, .05, 0, .01, 'dark') for u in (-w/2+.12, w/2-.12)]
    [p.beam((q*(w/2+.002), .1, e*(d/2+.002)), (q*(w/2+.002), h-(.11 if e > 0 else .01), e*(d/2+.002)), .06, .06, 'grey') for q in (-1, 1) for e in (-1, 1)]; n = 2 if w < 1.6 else 3; g = (w-.14)/n
    for i in range(n):
        c = -w/2+.07+g*(i+.5); p.box(g-.06, h-.36, .035, c, h/2-.02, d/2+.014, .012, 'grey'); p.box(g-.24, h-.56, .02, c, h/2-.02, d/2+.034, .008, 'grey'); q = 1 if i % 2 else -1
        for v in (.27, h-.33): p.cube(g*.42, .05, .016, c+q*g*.23, v, d/2+.04, 'grey'); p.cyl(.022, .09, c+q*(g/2-.03), v, d/2+.045, 'y', 8, .004, 'dark'); p.box(.045, .11, .05, c-q*(g/2-.07), v, d/2+.05, .008, 'dark')
        p.rod((c-q*(g/2-.16), h/2-.1, d/2+.075), (c-q*(g/2-.16), h/2+.1, d/2+.075), .014, 5, 'dark')
    p.tube([(-w*.32, h+.0, -d*.2), (-w*.32, h+.09, -d*.2), (w*.32, h+.09, -d*.2), (w*.32, h+.0, -d*.2)], .015, 5, 'rail'); p.lathe([(.05, 0), (.05, .1), (.085, .12), (.08, .18), (0, .2)], w*.42, h-.03, 0, 'y', 14, 'grey')
    for q in (-1, 1): p.push(T(q*w/2, h*.5, 0) @ RY(q*pi/2)); p.box(d*.5, h*.42, .02, 0, 0, .008, .006, 'grey'); p.tube([(-.1, .0, .02), (-.1, .0, .07), (.1, .0, .07), (.1, .0, .02)], .013, 5, 'dark'); p.pop()


def shelter(out):
    A = P('Shelter_House'); out.append(A); A.crease = 25; rng = random.Random(16); w = lambda z: next(i for i, (a, b) in enumerate(zip(HS, HS[1:])) if a[1] <= z <= b[1] and b[1] > a[1])
    storey(A, HS, FC(0)-.02, SD-.13, {w(-10): (.2, .62), w(5): (.12, .5, .88), w(17): (.5,), w(21.3): (.5,)}, None, None, 1.8, .05, foot=FCD); deck_plate(A, mirror(DS), SD, .13)
    for z, n in ((-10, 7), (4, 11), (17, 3), (30, 8)): i = w(z); bport(A, HS[i], HS[i+1], 9.35, [t for t in [(k+.5)/n for k in range(n)] if min(abs(t-d) for d in {4: (.12, .5, .88), -10: (.2, .62)}.get(z, (9,))) > .055], .16)
    for i in range(len(HS)-1):
        a, b = HS[i], HS[i+1]
        if math.dist(a, b) > 1.1: panels(A, a, b, max(FCD(*a), FCD(*b))+.14, SD-.16, 1.7, i, gap=(.12, .5, .88) if i == w(5) else (.5,))
    W = P('Shelter_Rails'); out.append(W)
    for s in (1, -1):
        for z in (-.6, 1.8, 4.2, 6.6, 9.0, 11.4, 14.0):                                    # square stanchions under the gallery, their beams, their knees
            e = edge_(DS, z)-.3; A.box(.16, SD-.13-FCD(e, z), .16, s*e, (SD-.13+FCD(e, z))/2, z, .012, 'grey'); A.box(.36, .04, .36, s*e, FCD(e, z)+.02, z, .008, 'grey'); A.beam((s*8.0, SD-.24, z), (s*(e+.2), SD-.2, z), .1, .22, 'grey'); bracket(A, (s*8.08, z), (s*9.4, z), SD-.13, .85, .035); [A.side([(z, SD-.13), (z+q*.5, SD-.13), (z, SD-.75)], .03, s*e, mat='grey') for q in (1, -1)]
        A.beam((s*9.6, SD-.24, -1.1), (s*9.6, SD-.24, 14.6), .1, .22, 'grey')
        for z in [lerp(-14.0, -5.4, i/8) for i in range(9)]: x, q = edge_(HS, z), math.atan2(9.85, -6.15); A.push(T(s*x, SD-.13, z) @ RY(s*q)); A.side([(-.05, 0), (.4, 0), (.4, -.06), (-.05, -.7)], .035, 0, mat='grey'); A.pop()     # her deck's knees along the slant
        for z in (15.6, 17.2, 18.8): a, b = edge_(HS, z), edge_(DS, z); bracket(A, (s*(a-.02), z), (s*(b-.05), z), SD-.13, .9, .04)
        for z in (28.05, 29.1, 30.15): bracket(A, (s*(edge_(HS, z)-.02), z), (s*(dsx(z)+.66), z), SD-.13, 1.25, .05)
        for z, w_ in ((3.0, 1.7), (9.2, 1.7), (11.6, 1.5)): louvre(A, s, 8.13, 8.8, z, w_, .9)
        e = [(8.53, 22.75)]+[q for q in DS if q[1] >= 23]; e[-1] = (4.5, lerp(38.85, 39.5, (5.93-4.5)/(5.93-3.25))); shield(W, side(e, s), SD-.1, SD+1.06, every=.8); plated(W, side(e, s), SD-.05, SD+1.02, 1.2)             # the splinter screen before and beside her bridge
        lines_on(W, side([(x-.05, z) for x, z in DS if -15.2 < z < 17]+[(8.45, 17.6)], s), SD, every=1.5)
        A.stairs((s*9.35, FCD(9.4, 17.9), 17.9), (s*9.1, SD, 15.35), .8); [A.rungs(s*edge_(HS, z), FC(0)+.3, SD-.2, z, 'x+' if s > 0 else 'x-', .4, .33, .11) for z in (7.3,)]
        A.tube([(s*(edge_(HS, z)+.36), 8.55, z) for z in (31.4, 36.2)], .12, 12, 'wood'); [A.box(.4, .08, .14, s*(edge_(HS, z)+.2), 8.42, z, .01, 'dark') for z in (31.8, 33.8, 35.8)]
        for z in (1.0, 6.0): wall_float(A, s, edge_(HS, z), 8.8, z, 1.25, .62)
        for z0, z1 in ((23.0, 25.2), (32.4, 34.6)): a, b = edge_(DS, z0)+.18, edge_(DS, z1)+.18; A.tube([(s*a, SD+.45, z0), (s*b, SD+.45, z1)], .17, 12, 'canvas'); [A.ring(.18, .02, s*lerp(a, b, t), SD+.45, lerp(z0, z1, t), 'z', 12, 5, 'dark') for t in (.12, .4, .7, .92)]
        for x, z, r, h in ((7.6, 17.0, .3, .75), (7.5, 23.8, .3, .75), (7.6, -.6, .34, .8), (7.4, 7.0, .34, .8), (5.6, -9.0, .3, .7), (4.9, 36.6, .3, .7)): fungo(A, s*x, SD, z, r, h)
        hosereel(A, s*7.75, SD, 18.6, s*pi/2, .4, .6); [ready_box(A, s*7.0, SD, z, .9, .85, .45, -s*pi/2) for z in (5.6, 8.4)]; hatch(A, s*7.0, SD, 15.6, .9, 1.2)
        for x, z, a, w_, h, d in ((7.4, 21.4, s*pi/2, 1.7, 1.15, .7), (7.2, 25.6, s*1.73, 1.6, 1.1, .7), (4.5, 35.6, s*1.2, 1.2, 1.0, .8), (7.4, -4.4, s*pi/2, 2.1, 1.2, .9)):     # her deck lockers
            A.push(T(s*x, SD, z) @ RY(a)); chest(A, w_, h, d); A.pop()
    lines_on(W, [(-2.1, -14.9), (2.1, -14.9)], SD, every=1.4)
    # the house round her funnel, a deck higher; her after superstructure behind it
    C = P('Funnel_House'); out.append(C); C.crease = 25; slab(C, FH, SD, BD, 0, .015)
    for i in range(len(FH)-1):
        a, b = FH[i], FH[i+1]; l = math.dist(a, b)
        if l > 1.5: panels(C, a, b, SD+.1, BD-.12, 1.3, i); doors(C, a, b, SD+.12, (.5,), .68, 1.6); ports(C, a, b, SD+1.75, (.14, .3, .74, .9) if l > 5 else (.15, .85), .16)
    for s in (1, -1):
        lines_on(W, side([(x+.02, z) for x, z in FH if z < 14.1], s), BD, every=1.4); louvre(C, s, 6.33, SD+1.75, 1.0, 1.1, .8); C.rungs(s*5.7, SD+.2, BD+.9, 5.2, 'x+' if s > 0 else 'x-', .4, .33, .11)
        for x, z in ((5.75, 9.0), (5.7, 13.4), (2.9, .6)): C.lathe([(.24, 0), (.24, .5), (.32, .56), (.36, .68), (.32, .82), (.14, .9), (0, .91)], s*x, BD, z, 'y', 22, 'grey')
    after(out)


# ---- her after superstructure --------------------------------------------------------------------------------------------------------------------------------------------
# One tall house as the Warspite's after one is: broad behind her funnel, its long flat sides slanting in to a round end that carries the after director, on a shelter deck
# that draws in the same way under it. Its plan is off the drawing of her rebuilt; what stands on it is the Warspite's of 1943.
def flank(p, s, t, y, o=0.0):
    """Stood on its slanted side: t of the way forward along it, y up, o off the plating."""
    a, b = AH[-3], AH[-2]; x, z, w = wallspot(a, b, t); p.push(T(s*(x+o*math.sin(w)), y, z+o*math.cos(w)) @ RY(s*w))


def boom(p, s):
    """A boat derrick stowed along the slant: its heel in a gooseneck at the mast's foot, its head in a crutch off the round end, bands, blocks and falls."""
    a, b = Vector((s*4.98, 13.3, -4.95)), Vector((s*2.95, 16.3, -12.3)); at = lambda t: a+(b-a)*t
    p.tube([tuple(at(t)) for t in (0, .5, 1)], .135, 14, 'grey'); d = (b-a).normalized()
    for t in (.03, .3, .56, .8, .95): c = at(t); p.rod(tuple(c-d*.07), tuple(c+d*.07), .165, 14, 'grey')
    p.box(.5, .42, .4, s*4.72, 13.22, -4.95, .02, 'grey'); p.cyl(.16, .5, s*4.98, 13.22, -4.95, 'y', 16, .02, 'dark'); [p.box(.5, .05, .5, s*4.8, 13.22+q*.28, -4.95, .01, 'grey') for q in (-1, 1)]
    c = at(.62); p.beam((s*2.55, c.y-.85, -9.2), (c.x, c.y-.2, c.z), .1, .1, 'grey'); p.beam((s*2.55, c.y-.16, -9.25), (c.x, c.y-.16, c.z), .12, .1, 'grey'); p.tube([(c.x+.2*math.cos(q), c.y+.02+.2*math.sin(q), c.z) for q in [lerp(pi, 2*pi, i/8) for i in range(9)]], .03, 6, 'grey')     # the crutch
    h = at(.985); [p.lathe([(0, -.05), (.13, -.05), (.15, 0), (.13, .05), (0, .05)], h.x+e, h.y-.34, h.z, 'x', 16, 'dark') for e in (-.06, .06)]; p.rod((h.x, h.y-.1, h.z), (h.x, h.y-.36, h.z), .03, 6, 'dark')
    for e in (-.05, .05): p.rod((h.x+e, h.y-.44, h.z), (s*3.6+e, 12.0, -7.4), .012, 4, 'rail')                                                                    # its fall, made fast along the side
    p.box(.3, .08, .1, s*3.56, 11.98, -7.4, .015, 'dark')
    p.rod(tuple(at(.96)+Vector((0, .15, 0))), (s*.3, 28.4, MZ-.1), .014, 4, 'rail')                                                                                        # its topping lift


def after(out):
    E = P('After_Superstructure'); out.append(E); E.crease = 22; a, b, c = AH[-3:]; f = (0, -1.35)
    for y0, y1 in ((SD-.02, Y1), (Y1, Y2), (Y2, Y3-.08)): E.prism(AH+[(-x, z) for x, z in AH[:0:-1]], y0, y1, 'grey', bottom=False, top=False)
    ol = lambda d: [(x+d*(x/AR), z+d*((z-AC)/AR)) for x, z in AE]+[(2.62+d*.8, -9.35-d*.45), (5.45+d, -2.75-d*.3), (5.45+d, -1.35)]; loop = lambda d: [(x, z) for x, z in ol(d)]+[(-x, z) for x, z in ol(d)[:0:-1]]
    E.tube([(x, SD+.07, z) for x, z in loop(.0)], .055, 4, 'grey', closed=True)
    for y in (Y1, Y2): E.tube([(x, y, z) for x, z in loop(.0)], .036, 4, 'grey', closed=True)                                                                            # an angle bar round it at each of its decks
    for s in (1, -1):
        for x, z in (AH[-4], a, b): E.tube([(s*(x+.004), y, z) for y in (SD, Y3-.1)], .026, 4, 'grey')                                                                            # and down its corners
    # its plating, sheet lapped on sheet; the round end's in bent strakes, a butt every so often with its rivets
    dr = {0: (.3, .82), 1: (.6,), 2: (.18,)}; lv = ((SD+.12, Y1-.04), (Y1+.04, Y2-.04), (Y2+.04, Y3-.14))
    for j, (y0, y1) in enumerate(lv): panels(E, a, b, y0, y1, 1.35, j, gap=dr[j]); panels(E, b, c, y0, y1, 1.3, j); panels(E, c, f, y0, y1, 1.36, j, gap=(.55,), sides=(1, -1))
    for j, (y0, y1) in enumerate(lv):
        for s in (1, -1):
            for q in (.32, .9, 1.42): v = q+(.28 if j % 2 else 0); x, z = AR*math.sin(v), AC-AR*math.cos(v); (heads(E, (s*(x+.0), y0+.06, z), (s*(x+.0), y1-.06, z), pi-s*v, .2, .017), E.beam((s*x*1.004, y0+.03, z), (s*x*1.004, y1-.03, z), .02, .05, 'grey')) if v < 1.5 else None
        E.tube([(x*1.004, (y0+y1)/2, AC+(z-AC)*1.004) for x, z in AE[::-1]]+[(-x*1.004, (y0+y1)/2, AC+(z-AC)*1.004) for x, z in AE[1:]], .014, 4, 'grey')
    # scuttles in their brass, a row to a deck, closer aft; doors with their coamings; louvres
    for j, y in enumerate((SD+1.62, Y1+1.5, Y2+1.4)):
        bport(E, a, b, y, [(.1, .5, .66, .95), (.08, .22, .36, .82, .94), (.36, .5, .64, .78, .92)][j], .165); bport(E, b, c, y, (.5,), .165); bport(E, c, f, y, [(.18, .8), (.2, .8), (.16, .4, .8)][j], .16)
        doors(E, a, b, lv[j][0]+.02, dr[j], .72, 1.62)
        if j < 2:
            for s in (1, -1):
                for v in (.55, 1.12): E.push(T(s*AR*math.sin(v), y, AC-AR*math.cos(v)) @ RY(pi-s*v)); E.lathe([(.225, -.02), (.225, .03), (.2, .045), (.175, .06), (.145, .02), (.145, -.02)], ax='z', seg=22, mat='grey'); E.lathe([(.145, .01), (0, .01)], ax='z', seg=20, mat='glass'); E.pop()
    doors(E, c, f, SD+.14, (.55,), .72, 1.62); doors(E, c, f, BD+.12, (.55,), .72, 1.62); E.door(0, SD+.12, AC-AR-.0, 'z-', .7, 1.62)
    for s in (1, -1):
        flank(E, s, .56, Y1+1.5); E.box(2.9, 1.15, .12, 0, -.1, .03, .03, 'grey'); E.cube(2.72, .97, .03, 0, -.1, .085, 'black'); [E.cube(2.7, .055, .09, 0, -.1-.43+.86*k/8, .11, 'grey', RX(.5)) for k in range(9)]; [E.cube(.05, 1.0, .1, u, -.1, .11, 'grey') for u in (-.68, 0, .68)]; [E.bolt(u, v, .09, .022, ax='z', mat='grey') for u in (-1.4, -.7, 0, .7, 1.4) for v in (-.62, .42)]; E.pop()
        # a square vent trunk up it with its bands and its hood; a ladder; a bunch of pipes; a float lashed under them
        flank(E, s, .985, 0, .0); E.box(.5, Y3-SD-.7, .42, -.0, (SD+Y3)/2-.2, .2, .012, 'grey'); [E.box(.57, .05, .49, 0, v, .2, .006, 'grey') for v in (SD+.5, SD+2.0, SD+3.5, SD+5.0, Y3-.56)]; E.side([(.0, Y3-.56), (.42, Y3-.56), (.62, Y3-.3), (.62, Y3-.16), (.0, Y3-.16)], .5, 0, mat='grey'); E.pop()
        flank(E, s, .02, 0); E.rungs(0, SD+.25, Y3+.9, .0, 'z+', .4, .33, .12); E.pop()
        flank(E, s, .27, 0)
        for k, r_ in enumerate((.055, .035, .035, .05)): u = (k-1.5)*.15; E.tube([(u, SD+.05, .07), (u, Y3-.3, .07), (u, Y3-.2, .02)], r_, 8, 'grey')
        [E.box(.72, .06, .05, 0, v, .12, .008, 'dark') for v in (SD+.7, SD+1.9, SD+3.1, SD+4.3, SD+5.5)]; E.lathe([(.12, -.02), (.12, .02), (.1, .03), (0, .03)], .23, SD+1.25, .14, 'z', 14, 'red'); E.pop()
        x, z, w = wallspot(a, b, .56); wall_float(E, s, x, SD+1.18, z, 1.15, .5, .15, w)
        hosereel(E, s*5.4, SD, -6.35, s*1.98, .4, .6)
        boom(E, s)
    raft_flat(E, 0, SD+.2, -13.4, 1.4, 2.0, .15); raft_flat(E, 0, SD+.5, -13.4, 1.4, 2.0, .15)
    for s in (1, -1):
        hatch(E, s*3.9, SD, -10.4, .9, 1.2); E.push(T(s*1.75, SD, -14.3) @ RY(s*.2)); chest(E, .9, .85, .5); E.pop(); E.push(T(s*4.75, SD, -9.0) @ RY(s*2.13+pi)); chest(E, 1.3, .95, .6); E.pop(); cowl(E, s*2.55, SD, -12.2, s*2.4, .24, 1.35); bitt_(E, s*6.3, SD, -7.6)
        x, z, w = wallspot(HS[0], HS[1], .42); A_ = T(s*(x+.0), 0, z) @ RY(s*w); E.push(A_); E.rungs(0, FC(0)+.3, SD-.2, 0, 'z+', .4, .33, .11); E.pop(); x, z, w = wallspot(HS[0], HS[1], .8); wall_float(E, s, x, 8.75, z, 1.05, .5, .15, w); x, z, w = wallspot(HS[0], HS[1], .3); E.push(T(s*x, 8.7, z) @ RY(s*w)); louvre(E, 1, 0, 0, 0, 1.1, .8, yaw=0); E.pop()
    # ---- the roof: its edge thrown out on knees, a splinter screen round it turned out along its head like the bridge's
    F = P('After_Roof'); out.append(F); F.crease = 22; deck_plate(F, loop(.42), Y3, .09); pth = [(-x, z) for x, z in ol(.40)[:0:-1]]+ol(.40); knees(F, [(-x, z) for x, z in AH[:0:-1]]+AH, Y3-.09, .4, .62, .62, .035)
    shield(F, pth, Y3-.1, Y3+1.1, every=.75); plated(F, pth, Y3-.05, Y3+.72, 1.1); lip(F, pth, Y3+1.1, .3, .42, .55)
    shield(F, [(5.85, -1.35), (1.5, -1.35)], Y3-.1, Y3+1.1, every=.9); shield(F, [(-1.5, -1.35), (-5.85, -1.35)], Y3-.1, Y3+1.1, every=.9); lines_on(F, [(1.5, -1.38), (-1.5, -1.38)], Y3, every=.8)
    # the after director on its drum over the round end
    y = Y3+1.25; round_(F, 0, AC, [(1.36, Y3-.02), (1.36, Y3+.1), (1.24, Y3+.1), (1.24, y-.34), (1.52, y-.1), (1.52, y), (0, y)], 56, beads=((1.24, Y3+.6),)); [put(F, T(0, 0, AC) @ RY(2*pi*(k+.5)/14), lambda: F.side([(1.22, y-.62), (1.5, y-.12), (1.22, y-.3)], .03, 0, mat='grey')) for k in range(14)]; dct(F, 0, y, AC, pi, .86)
    # the emergency conning position before it: an oval tub raised on a house of its own, its screen, its instruments
    cz = -6.05; ov = lambda rx, rz, n=40: [(rx*math.copysign(abs(math.cos(t))**.8, math.cos(t)), cz+rz*math.copysign(abs(math.sin(t))**.8, math.sin(t))) for t in [2*pi*k/n for k in range(n)]]; yc = Y3+1.15
    F.prism(ov(1.35, .72), Y3-.01, yc-.45, 'grey', bottom=False, top=False); F.loft([[(x, yc-.45, z) for x, z in ov(1.35, .72)], [(x, yc-.08, z) for x, z in ov(1.98, 1.08)]], 'grey', caps=False); F.prism(ov(1.98, 1.08), yc-.08, yc, 'grey', bottom=False, top=False); F.prism(ov(1.98, 1.08), yc-.002, yc+.002, 'deck'); tb = ov(1.95, 1.05); shield(F, tb+tb[:1], yc-.06, yc+1.08, every=.55); F.tube([(x, yc+.55, z) for x, z in ov(1.985, 1.085)], .018, 5, 'grey', closed=True); F.tube([(x, yc-.06, z) for x, z in ov(1.985, 1.085)], .03, 5, 'grey', closed=True)
    af = tb[20:]+tb[:1]; windscreen(F, af[::-1], yc+1.08, .2, .3, .5); F.rungs(0, Y3+.1, yc+1.0, cz+1.08, 'z+', .36, .3, .1)
    pelorus(F, 0, yc, cz-.35); stand_box(F, .85, yc, cz-.4, pi, 0); stand_box(F, -.85, yc, cz-.4, pi, 1); voicepipes(F, 1.4, yc, cz+.1, 2.4, 2); voicepipes(F, -1.4, yc, cz+.1, -2.4, 2); duckboard(F, 0, yc, cz, 1.9, 1.3)
    for s in (1, -1):
        # the pom-poms' directors, one a side in a round tub thrown out from its flank on a cone
        x, z, y = s*6.45, -2.75, Y2+.1; o = side([(5.4, -4.1), (6.7, -4.1), (7.55, -3.3), (7.55, -2.2), (6.7, -1.4), (5.4, -1.4)], s); F.prism(o, y-.1, y, 'grey', top=False); F.prism(o, y-.002, y+.002, 'deck', bottom=False); F.tube([(a_, y-.05, b_) for a_, b_ in o], .04, 5, 'grey', closed=True)
        shield(F, o, y-.1, y+.62, every=.55); plated(F, o, y-.06, y+.58, .8); [bracket(F, (s*5.44, b_), (s*c_, b_), y-.1, 1.55, .05) for b_, c_ in ((-3.95, 6.6), (-2.75, 7.5), (-1.55, 6.6))]; F.beam((s*5.5, y-.2, z), (s*7.4, y-.2, z), .12, .14, 'grey')     # an angular tray on three knees
        pomdir(F, x, y, z, s*2.2)
        # what is kept up there: sights, glasses, a signalling lamp, lockers with their lids, mushroom heads, the aerials' trunks
        glasses(F, s*4.3, Y3, -5.6, s*2.0); sight(F, s*3.5, Y3, -7.0, s*2.1); glasses(F, s*1.95, Y3, -10.35, s*2.6); signal12(F, s*5.2, Y3, -2.5, s*pi/2, 1.35); flagbag(F, s*3.6, Y3, -1.95, 1.5)
        for x, z, yw, w_, h, d in ((3.35, -5.0, s*2.0, 1.0, .85, .5), (2.4, -8.0, s*1.98, .8, .7, .42)): F.push(T(s*x, Y3, z) @ RY(yw)); F.box(w_, h, d, 0, h/2+.04, 0, .012, 'grey'); F.box(w_+.07, .05, d+.07, 0, h+.05, 0, .008, 'grey'); [F.box(.09, .14, .04, u*w_, h-.03, d/2+.02, .008, 'dark') for u in (-.25, .25)]; F.pop()
        fungo(F, s*2.1, Y3, -3.7, .26, .75); fungo(F, s*4.5, Y3, -4.25, .22, .6); whip9(F, s*5.6, Y3+1.1, -1.9, 6.0)
        F.lathe([(.3, 0), (.3, .7), (.34, .74), (.34, .82), (.2, .86), (.1, .95), (.14, 1.05), (.09, 1.15), (.14, 1.25), (.09, 1.35), (.12, 1.45), (.03, 1.6), (0, 1.62)], s*1.25, Y3, -4.35, 'y', 22, 'grey')                      # her aerials' trunks and their insulators
        # her signalmen's semaphore on its post
        F.lathe([(.09, 0), (.06, .1), (.05, 2.4), (.09, 2.42), (.09, 2.6), (0, 2.64)], s*4.75, Y3, -3.3, 'y', 14, 'grey'); [put(F, T(s*4.75, Y3+2.35, -3.3) @ RY(s*.9) @ RZ(q), lambda: F.box(.14, 1.0, .03, 0, -.5, .06, .008, 'grey')) for q in (.5, -2.2)]
    # abaft her funnel at the mast's foot: a hatch's house, a skylight, a galley funnel with its cap
    F.box(1.7, .85, .8, 0, Y3+.42, -3.95, .02, 'grey'); F.box(1.78, .05, .88, 0, Y3+.87, -3.95, .01, 'grey'); [F.box(.55, .06, .55, q*.42, Y3+.92, -3.95, .02, 'glass') for q in (-1, 1)]; F.tube([(1.0, Y3, -1.75), (1.0, Y3+3.1, -1.75), (1.0, Y3+3.4, -1.95), (1.0, Y3+3.4, -2.2)], .12, 12, 'grey'); [F.ring(.13, .02, 1.0, Y3+v, -1.75, 'y', 14, 5, 'grey') for v in (.1, 1.2, 2.3)]


# ---- the Warspite's bridge ----------------------------------------------------------------------------------------------------------------------------------------------
# Every outline and height here is measured off the game's own Warspite (KojfDiscord's model, credited), set 5.8 m further forward and half a metre higher.
BK = [(5.7, 15.3), (5.7, 28.1), (2.3, 35.4)]; BK2 = [(5.7, 22.0), (5.7, 28.1), (2.3, 35.4)]                     # the great flat-sided block, sharp at its corners, up to the signal deck and on over it
TK = [(2.7, 20.15), (2.7, 22.0)]                                                         # the trunk behind it over the signal deck
SGO = [(6.5, 15.3), (7.1, 17.2), (6.85, 25.8), (5.75, 28.0)]
AG = [(4.5, 18.5), (4.5, 21.3)]; AO = [(6.3, 21.3), (6.9, 26.6), (6.9, 27.8), (3.2, 36.0), (2.4, 36.4)]; AI = [(5.7, 22.0), (5.7, 26.6), (5.7, 28.1), (2.42, 35.14), (2.3, 35.4)]     # the admiral's bridge: its after gallery, its edge, the line on the block its underside springs from
BT = [(2.3, 24.6), (2.3, 31.6), (1.5, 32.8), (1.5, 33.8), (2.0, 34.1), (1.9, 35.7)]; TR = [(1.4, 22.1), (1.4, 24.6)]                # the tower that stands on it, waisted; the trunk behind that
CP = [(2.5, 24.6), (2.5, 32.8), (2.95, 33.3), (2.95, 36.1), (1.9, 37.5)]; CB = [(1.6, 35.0), (1.6, 36.8)]               # the compass platform, the box under it, thrust out ahead of the tower
OP = [(2.28, 26.4), (3.4, 27.0), (3.4, 28.6), (4.35, 29.2), (4.35, 30.4), (3.4, 31.0), (2.28, 31.6)]                       # the light gun's stage on its flank
def bridge(out):
    B = P('Bridge_Block'); out.append(B); B.crease = 20; full = BK+[(0, 35.4)]; F_ = list(zip(full, full[1:])); q3 = lambda D, y: [(x, y, z) for x, z in D]
    [B.prism(mirror(BK), a, b, 'grey', bottom=False, top=False) for a, b in ((SD-.02, 12.8), (12.8, 15.4), (15.4, SG-.1))]; B.prism(mirror(BK2), SG-.12, L1-.05, 'grey', bottom=False, top=False); slab(B, TK, SG, L1-.06, 0, .01)
    B.tube([(x, SD+.06, z) for x, z in mirror([(x*1.002, z) for x, z in BK])], .05, 4, 'grey', closed=True)
    for y in (12.8, 15.4): B.tube([(x*1.003, y, z+(.015 if z > 30 else 0)) for x, z in mirror(BK)], .032, 4, 'grey', closed=True)                                          # its two inner decks, an angle bar round it at each
    for s in (1, -1):
        for x, z in BK[1:]: B.tube([(s*(x+.006), y, z+.004) for y in (SD, L1-.7)], .022, 4, 'grey')                                   # the corner bars
    for k in (0, 1, 2):
        for j, (y0, y1) in enumerate(((SD+.12, 12.76), (12.84, 15.36), (15.44, SG-.14))): panels(B, *F_[k], y0, y1, 1.55, k+j, gap=(.5, .85), sides=(1, -1) if k < 2 else (1, -1))
    panels(B, BK2[0], BK2[1], SG+.06, L1-.85, 1.5, 0); panels(B, BK2[1], BK2[2], SG+.06, L1-.85, 1.5, 1)
    for a, b, y0, y1 in (((0, 15.3), (5.7, 15.3), SD+.12, 12.76), ((0, 15.3), (5.7, 15.3), 12.84, 15.36), ((0, 15.3), (5.7, 15.3), 15.44, SG-.14), ((2.75, 22.0), (5.7, 22.0), SG+.06, L1-.9)): panels(B, a, b, y0, y1, 1.42, 1, gap=(.5,))
    doors(B, (0, 15.3), (5.7, 15.3), SD+.14, (.62,), .7, 1.6); [ports(B, (0, 15.3), (5.7, 15.3), y, (.2, .42, .84), .15) for y in (12.0, 14.5, 17.0)]; [louvre(B, s, 3.6, y, 15.28, 1.5, .8, yaw=pi) for s in (1, -1) for y in (13.6,)]; [B.box(.3, 6.8, .36, s*4.35, SD+3.6, 15.1, .01, 'grey') for s in (1, -1)]
    # her scuttles, a row to a deck, as the photographs have them: close-set forward, thinning out aft
    for y, a, b, c in ((11.9, (.1, .3, .62, .74, .9), (.12, .34, .56, .82), .5), (14.5, (.06, .22, .4, .62, .74, .86, .95), (.1, .3, .5, .7, .9), .5), (17.0, (.08, .24, .4, .66, .8, .93), (.1, .3, .5, .7, .9), .5), (19.0, (), (), None)):
        bport(B, *F_[0], y, a); bport(B, *F_[1], y, b)
        if c: bport(B, *F_[2], y, (.42,))
    for s in (1, -1):
        for z, y in ((22.0, SD+.14), (17.4, SD+.14), (20.4, 12.95)): B.push(T(s*5.7, y, z) @ RY(s*pi/2)); B.door(0, 0, 0, 'z+', .74, 1.7); B.pop()
        B.prism(side([(5.6, 19.4), (6.7, 19.4), (6.7, 21.6), (5.6, 21.6)], s), 12.78, 12.86, 'grey'); lines_on(B, side([(5.75, 19.42), (6.66, 19.42), (6.66, 21.56), (5.75, 21.56)], s), 12.86, every=.9); [bracket(B, (s*5.68, z), (s*6.66, z), 12.78, .7, .04) for z in (19.5, 20.5, 21.5)]; B.rungs(s*5.7, SD+.2, 13.9, 19.0, 'x+' if s > 0 else 'x-', .4, .33, .11)      # a landing at the first deck's door
        B.prism(side([(5.6, 23.4), (6.35, 23.4), (6.35, 26.9), (5.6, 26.9)], s), 15.36, 15.44, 'grey'); lines_on(B, side([(5.75, 23.42), (6.31, 23.42), (6.31, 26.88), (5.75, 26.88)], s), 15.44, every=.9); [bracket(B, (s*5.68, z), (s*6.3, z), 15.36, .6, .04) for z in (23.6, 24.7, 25.8, 26.8)]
        # the plotting-room sights' armoured box set round her fore corner under the collar, its slits
        x, z, q = wallspot(*F_[1], .56); o = [(x, z), BK[2], (.95, 35.4)]; o2 = outset(o, .22); sd = lambda l: [(s*a, b) for a, b in (l if s > 0 else l[::-1])]; B.prism(sd(o2+o[::-1]), 17.6, 19.35, 'grey')
        for a, b, ts in ((o2[0], o2[1], (.2, .52, .84)), (o2[1], o2[2], (.5,))):
            for t in ts: x, z, q = wallspot(a, b, t); B.push(T(s*x, 18.7, z) @ RY(s*q)); B.box(.92, .24, .04, 0, 0, .0, .008, 'grey'); B.box(.78, .11, .03, 0, 0, .02, .006, 'black'); B.box(.98, .03, .16, 0, .14, .07, .006, 'grey'); [B.cube(.03, .16, .14, e*.46, .06, .07, 'grey') for e in (-1, 1)]; B.pop()
            for y in (17.72, 19.2): x0, z0, q = wallspot(a, b, 0); x1, z1, _ = wallspot(a, b, 1); heads(B, (s*x0, y, z0), (s*x1, y, z1), s*q, .22, .02)
        # the great float lashed upright on her side; a vent trunk, square, with its cowl; rungs; an open shelf
        wall_float(B, s, 5.7, 12.0, 24.4, 1.45, .74); wall_float(B, s, 5.7, 14.1, 17.2, .74, 1.0)
        B.box(.42, 6.6, .55, s*5.93, SD+3.35, 18.75, .012, 'grey'); [B.box(.48, .05, .61, s*5.93, v, 18.75, .006, 'grey') for v in (SD+.6, SD+2.2, SD+3.9, SD+5.6, SD+6.6)]; louvre(B, s, 6.15, SD+6.2, 18.75, .5, .6, 5)
        B.rungs(s*5.7, 15.6, L1-1.1, 27.4, 'x+' if s > 0 else 'x-', .38, .33, .11)
    # ---- the signal deck round the back of the block: a straight-sided apron, its underside one flat plate falling in to the wall on ribs
    D = P('Signal_Deck'); out.append(D); D.crease = 20; deck_plate(D, mirror(SGO), SG, .1); at_ = lambda z: edge_(SGO, z); U_ = [(15.3, 1.3), (17.2, 1.3), (25.8, .75), (28.0, .12)]
    faced(D, [[(5.69, SG-d, z) for z, d in U_], [(at_(z), SG-.12, z) for z, d in U_]])
    for s in (1, -1):
        facet(D, [(s*5.69, SG-1.3, 15.3), (s*6.5, SG-.12, 15.3), (s*5.69, SG-.12, 15.3)], two=True)
        for z in [15.9+1.18*i for i in range(10)]:
            d = table([(a, b) for a, b in U_])(z); x = at_(z); slat(D, [(s*c, y, z+e) for c, y in ((5.66, SG-d-.16), (x-.02, SG-.2), (x-.02, SG-.1), (5.66, SG-d+.03)) for e in (-.022, .022)])
        e = side(SGO, s); shield(D, e, SG-.13, SG+1.1, every=.8); plated(D, e, SG-.1, SG+1.06, 1.15); D.stairs((s*3.5, SG, 16.2), (s*3.5, L1, 18.5), .62)
        flagbag(D, s*5.4, SG, 16.0, 1.5); signal12(D, s*6.4, SG, 20.4, s*pi/2); D.box(1.2, .9, .55, s*4.2, SG+.47, 21.68, .012, 'grey'); D.box(1.26, .05, .61, s*4.2, SG+.93, 21.68, .008, 'grey'); glasses(D, s*6.45, SG, 23.0, s*1.4); D.lathe([(.95, 0), (.95, .06), (.8, .1), (0, .12)], s*5.7, SG, 18.4, 'y', 36, 'grey'); D.box(.5, 1.2, .9, s*5.98, SG+.62, 25.2, .012, 'grey')
        D.push(T(s*4.4, 0, 22.0) @ RY(pi)); D.door(0, SG+.1, 0, 'z+', .7, 1.6); D.pop()
    lines_on(D, [(-6.4, 15.36), (6.4, 15.36)], SG, every=1.2)
    # ---- the admiral's bridge: a flat collar of plate thrown out of the block all round, the windows set along its front behind the screen under their own faceted roof
    A = P('Admirals_Bridge'); out.append(A); A.crease = 20; ED, HB = L1-.2, L1+1.2; mid = [(0, 21.3)]+AO+[(0, 36.4)]; inn = [(0, 22.0)]+AI+[(0, 35.4)]
    faced(A, [q3(inn, L1-.85), q3(mid, ED), q3(mid, L1)]); A.prism(mirror(AO), L1-.002, L1, 'deck', bottom=False); deck_plate(A, mirror(AG), L1, .12)
    for i in range(len(inn)-1):                                                            # ribs up the slope of it, close together
        a, b, c, d = inn[i], inn[i+1], mid[i], mid[i+1]; n = max(1, round(math.dist(c, d)/.62)); w = math.atan2(d[1]-c[1], -(d[0]-c[0]))
        if i == 0: continue
        for k in range(n):
            t = (k+.5)/n; u = (lerp(a[0], b[0], t), lerp(a[1], b[1], t)); v = (lerp(c[0], d[0], t), lerp(c[1], d[1], t)); g = Vector((d[0]-c[0], 0, d[1]-c[1])).normalized()*.018
            for s in (1, -1): V = [(s*(x+e*g.x), y, z+e*g.z) for (x, z), y in ((u, L1-1.0), (v, ED-.1), (v, ED+.02), (u, L1-.82)) for e in (-1, 1)]; slat(A, V)
    A.tube([(x, L1-.85, z) for x, z in mirror(AI)], .035, 4, 'grey', closed=True); A.tube([(x, ED, z) for x, z in mirror(AO)], .04, 4, 'grey', closed=True)
    k0 = (lerp(6.9, 3.2, (31.0-27.8)/8.2), 31.0); aft = AO[:3]+[(lerp(6.9, 3.2, .1), lerp(27.8, 36.0, .1))]; fore = [aft[-1]]+AO[3:]; path = fore+[(-x, z) for x, z in fore[::-1]]
    for s in (1, -1): e = side([(4.5, 21.35)]+aft, s); shield(A, e, ED, L1+1.08, every=.75); plated(A, e, ED+.05, L1+1.04, 1.1); e = side([(4.45, 18.56), (4.45, 21.3)], s); shield(A, e, L1-.1, L1+1.08, every=.7)
    shield(A, path, ED, HB, every=.7); plated(A, path, ED+.05, HB-.4, 1.0); lip(A, path, HB, .36, .5, .55); lines_on(A, [(-4.4, 18.56), (-3.0, 18.56)], L1, every=.7); lines_on(A, [(3.0, 18.56), (4.4, 18.56)], L1, every=.7); lines_on(A, [(-2.4, 18.56), (2.4, 18.56)], L1, every=.8)
    # the bridge house's glazed front, its flat roof plates laid back on to the tower
    WF = [k0]+AO[3:]; WW = outset(WF+[(-x, z) for x, z in WF[::-1]], -.52); wb = WW[:3]; hw = L1+2.05; RF = [q for q in outset(WF+[(-x, z) for x, z in WF[::-1]], -.2)][:3]; TI = [(2.29, 31.2), (2.0, 34.4), (1.7, 35.68)]
    A.wall(WW, L1+.9, hw, .05, 'grey'); windows(A, WW, L1+1.52, .72, .57, .6, .001); [A.tube([(x, v, z) for x, z in outset(WW, .01)], .03, 4, 'grey') for v in (L1+1.12, hw-.03)]; A.wall(WW, L1, L1+.92, .05, 'grey')
    faced(A, [[(x, hw-.06, z) for x, z in RF]+[(0, hw-.06, RF[2][1])], [(x, hw+.04, z) for x, z in RF]+[(0, hw+.04, RF[2][1])], [(x, L1+2.42, z) for x, z in TI]+[(0, L1+2.42, TI[2][1])]]); faced(A, [[(x, L1+2.36, z) for x, z in TI]+[(0, L1+2.36, TI[2][1])], [(x, hw-.06, z) for x, z in RF]+[(0, hw-.06, RF[2][1])]])
    for s in (1, -1):
        [A.tube([(s*a[0], hw+.05, a[1]), (s*b[0], L1+2.43, b[1])], .022, 4, 'grey') for a, b in zip(RF, TI)]; a, b = (k0[0]-.5, 31.0), (2.29, 31.2); facet(A, [(s*a[0], L1, a[1]), (s*b[0], L1, b[1]), (s*b[0], L1+2.42, b[1]), (s*a[0], hw+.04, a[1])], two=True); A.push(T(s*3.5, 0, 31.08) @ RY(pi)); A.door(0, L1+.1, .02, 'z+', .66, 1.6); A.pop()
    A.tube([(x, hw-.02, z) for x, z in RF+[(-x, z) for x, z in RF[::-1]]], .03, 4, 'grey')
    # ---- the tower on it, waisted, up to the compass platform
    C = P('Compass_Platform'); out.append(C); C.crease = 20; C.prism(mirror(BT), L1-.02, CD-.04, 'grey', bottom=False, top=False); slab(C, TR, L1, CD+.002, 0, .01, lip=.02); C.tube([(x*1.004, L1+.07, z) for x, z in mirror(BT)], .04, 4, 'grey', closed=True)
    panels(C, BT[0], BT[1], L1+.12, CD-.14, 1.4, 0, gap=(.2, .78)); doors(C, BT[0], BT[1], L1+.12, (.16,), .68, 1.6); bport(C, BT[0], BT[1], L1+1.85, (.04, .3), .15); bport(C, BT[0], BT[1], CD-.65, (.1, .3), .14); doors(C, *TR, L1+.12, (.5,), .62, 1.6)
    fb = [(0, 35.0)]+CB+[(0, 36.8)]; faced(C, [q3([(0, 35.0), (1.6, 35.0), (1.6, 35.75), (0, 35.75)], CD-1.45), q3(fb, CD-.95), q3(fb, CD-.09)]); C.prism(mirror([(1.6, 35.0), (1.6, 35.75)]), CD-1.46, CD-1.44, 'grey'); [C.tube([(x, y, z) for x, z in mirror([(1.61, 35.0), (1.61, 36.81)])], .026, 4, 'grey', closed=True) for y in (CD-.95, CD-.4)]; [C.port(x, CD-.62, 36.81, 'z+', .13) for x in (-1.0, 0, 1.0)]
    cp = [(0, 24.6)]+CP+[(0, 37.5)]; deck_plate(C, mirror(CP), CD, .1); hb = CD+1.25; pth = CP+[(-x, z) for x, z in CP[::-1]]; shield(C, pth, CD-.12, hb, every=.7); plated(C, pth, CD-.06, hb-.42, 1.0); pf = CP[1:]+[(-x, z) for x, z in CP[1:][::-1]]; lip(C, pf, hb, .4, .5, .5)
    for s in (1, -1):
        for z in (25.0, 26.2, 27.4, 28.6, 29.8, 31.0): bracket(C, (s*2.28, z), (s*2.49, z), CD-.1, .3, .035)
        for z in (32.9, 34.0, 35.2, 36.0): bracket(C, (s*(1.98 if z > 34 else 1.5), z), (s*2.92, z), CD-.1, .85, .045)
        # the light gun's stage on her flank: an angular tray on a square box that is her chart-room locker
        o = side(OP, s); y = L1+2.3; C.prism(o, y-.1, y, 'grey', top=False); C.prism(o, y-.002, y+.002, 'deck', bottom=False); shield(C, o, y-.12, y+1.0, every=.7); plated(C, o, y-.08, y+.96, 1.0)
        C.box(1.25, y-.1-L1, 2.4, s*2.93, (y-.1+L1)/2, 28.65, .012, 'grey'); [C.box(1.31, .05, 2.46, s*2.93, L1+v, 28.65, .008, 'grey') for v in (.08, 1.2)]; [facet(C, [(s*a, b, z) for a, b in ((3.55, y-.1), (4.3, y-.1), (3.55, y-.95))], two=True) for z in (29.3, 29.8)]; C.push(T(s*3.56, 0, 28.0) @ RY(s*pi/2)); C.door(0, L1+.12, 0, 'z+', .62, 1.55); C.pop(); C.rungs(s*3.4, L1+.2, y+.9, 27.4, 'x+' if s > 0 else 'x-', .34, .32, .1)
    lines_on(C, [(-2.45, 24.68), (-1.45, 24.68)], CD, every=.8); lines_on(C, [(1.45, 24.68), (2.45, 24.68)], CD, every=.8)
    # the aerial of her direction finder on its frame thrust out ahead
    zf = 36.8
    for s in (1, -1): C.beam((s*.52, 22.42, zf-.1), (s*.42, 22.52, zf+3.0), .09, .13, 'grey'); C.beam((s*.5, 21.9, zf+.0), (s*.44, 22.46, zf+1.9), .06, .06, 'grey')
    [C.beam((-.5, 22.42+.03*k, zf+.3+.65*k), (.5, 22.42+.03*k, zf+.3+.65*k), .07, .07, 'grey') for k in range(5)]; C.box(.8, .03, 2.7, 0, 22.5, zf+1.5, .01, 'dark'); C.lathe([(.12, 0), (.12, .1), (.05, .16), (.045, 2.0), (0, 2.04)], 0, 22.5, zf+2.7, 'y', 14, 'grey')
    for a in (0, pi/2): C.push(T(0, 23.65, zf+2.7) @ RY(a)); C.tube([(-.62, -.72, 0), (.62, -.72, 0), (.62, .72, 0), (-.62, .72, 0)], .022, 6, 'grey', closed=True); C.tube([(-.62, 0, 0), (.62, 0, 0)], .016, 5, 'grey'); C.pop()
    for s in (1, -1):
        X = 'x+' if s > 0 else 'x-'
        for k in range(5): v = CD-.24-.12*k; C.tube([(s*2.38, v, 31.5), (s*2.38, v, 25.6-.14*k), (s*2.38, L1+.35, 25.6-.14*k)], .035, 6, 'dark' if k % 2 else 'grey')              # the pipes and cables run in a bunch under the overhang
        # on the admiral's bridge: its after houses, square lockers, the navigation lamp's screen, sights and glasses

        A.push(T(s*3.4, 0, 0)); A.box(1.7, 1.9, 1.7, 0, L1+.95, 20.35, .012, 'grey'); A.box(1.78, .06, 1.78, 0, L1+1.93, 20.35, .008, 'grey'); [A.cube(.05, 1.8, .03, u, L1+.95, 19.49, 'grey') for u in (-.6, .6)]; A.push(RY(pi)); A.door(0, L1+.1, -19.5, 'z+', .6, 1.5); A.pop(); A.pop()
        A.box(1.0, 1.0, .8, s*4.6, L1+.52, 26.0, .012, 'grey'); A.box(1.06, .05, .86, s*4.6, L1+1.04, 26.0, .008, 'grey'); A.box(.7, .75, 1.3, s*4.5, L1+.4, 28.4, .012, 'grey'); [A.box(.75, .04, .05, s*4.5, L1+v, 29.06, .006, 'grey') for v in (.2, .62)]
        sight(A, s*5.4, L1, 28.9, s*1.0); glasses(A, s*6.35, L1, 24.3, s*1.5); glasses(A, s*6.4, L1, 27.6, s*1.35); glasses(A, s*4.9, L1, 30.2, s*1.1); voicepipes(A, s*2.45, L1, 30.6, s*pi/2, 3)
        A.box(.16, .8, .5, s*6.68, L1+.62, 23.0, .012, 'grey'); [A.box(.3, .05, .5, s*6.84, L1+.62+v, 23.0, .008, 'grey') for v in (-.36, .0, .36)]; [A.lathe([(.08, 0), (.08, .16), (0, .2)], s*6.86, L1+.31+v, 23.0, 'y', 14, 'red' if s > 0 else 'glass') for v in (0, .36)]
        # the high-angle directors on their trunks: a straight drum, a coned collar, bolted
        x, y, z = HF; round_(A, s*x, z, [(1.04, L1-.02), (1.04, L1+.1), (.9, L1+.1), (.9, y-.8), (1.3, y-.14), (1.34, y-.14), (1.34, y), (0, y)], 48, beads=((.9, L1+1.1), (.9, y-.8))); [put(A, T(s*x, 0, z) @ RY(2*pi*(k+.5)/10), lambda: A.side([(.89, y-1.2), (1.28, y-.16), (.89, y-.5)], .03, 0, mat='grey')) for k in range(10)]; hacs(A, s*x, y, z, s*.12); A.push(T(s*x, 0, z) @ RY(s*2.0)); A.door(0, L1+.16, .9, 'z+', .56, 1.35); A.pop()
        # on the compass platform: the watch's instruments
        glasses(C, s*2.5, CD, 34.6, s*1.4); glasses(C, s*2.15, CD, 36.3, s*.75); glasses(C, s*.9, CD, 36.95, s*.2); sight(C, s*2.1, CD, 31.5, s*1.5); glasses(C, s*2.0, CD, 29.6, s*1.57); voicepipes(C, s*1.6, CD, 36.8, 0, 2); stand_box(C, s*1.7, CD, 35.4, pi, 1); stand_box(C, s*2.2, CD, 33.6, pi, 2); signal12(C, s*2.05, CD, 30.8, s*pi/2)
        whip9(C, s*2.42, hb, 28.2, 5.5); whip9(A, s*6.2, L1+1.08, 21.6, 5.0)
    pelorus(C, 0, CD, 35.9); C.box(1.3, .92, .7, 0, CD+.46, 34.3, .02, 'wood'); C.cube(1.05, .02, .52, 0, CD+.935, 34.3, 'white'); C.lathe([(.26, 0), (.26, .06), (.2, .12), (.2, .75), (.27, .82), (.27, .98), (.2, 1.1), (0, 1.2)], .0, CD, 32.8, 'y', 26, 'brass'); stand_box(C, .9, CD, 33.0, pi, 0); stand_box(C, -.9, CD, 33.0, pi, 0); duckboard(C, 0, CD, 35.4, 3.0, 2.6)
    # the director's drum, the house abaft it against the mast
    round_(C, 0, DZ, [(1.5, CD-.02), (1.5, CD+.1), (1.4, CD+.1), (1.4, YD-.1), (1.62, YD-.1), (1.62, YD), (0, YD)], 56, beads=((1.41, CD+1.2),)); dct(C, 0, YD, DZ)
    KH = [(.85, 21.4), (.85, 22.4), (1.4, 22.4), (1.4, 25.4)]; slab(C, KH, CD, 25.7, 0, .01); C.prism(mirror([(.85, 21.4), (.85, 22.2)]), CD-.1, CD, 'grey'); panels(C, KH[2], KH[3], CD+.08, 25.5, 1.0, 0); C.rungs(1.4, CD+.2, 26.5, 23.0, 'x+', .36, .33, .11); doors(C, KH[2], KH[3], CD+.08, (.72,), .6, 1.5, sides=(-1,)); lines_on(C, [(1.35, 24.6), (1.35, 22.5)], 25.7, h=.9, every=1.0); lines_on(C, [(-1.35, 24.6), (-1.35, 22.5)], 25.7, h=.9, every=1.0)


# ---- her masts ------------------------------------------------------------------------------------------------------------------------------------------
def mast_top(M, y, z, w, l, cone=2.2):
    """A mast's platform, round at its ends: its plate, its rail, the plated cone under it."""
    o = [(w*math.copysign(abs(math.cos(t))**.75, math.cos(t)), z+l*math.copysign(abs(math.sin(t))**.75, math.sin(t))) for t in [2*pi*k/32 for k in range(32)]]; M.prism(o, y-.1, y, 'grey', top=False); M.prism(o, y-.001, y+.001, 'deck', bottom=False); M.tube([(a, y-.04, b) for a, b in o], .04, 5, 'grey', closed=True); lines_on(M, [(a*.96, z+(b-z)*.96) for a, b in o+o[:1]], y, h=.98, wires=3, every=.95)
    M.loft([[(a*.94, y-.09, z+(b-z)*.94) for a, b in o], [(a/w*.5, y-cone, z+(b-z)/l*.5) for a, b in o]], 'grey', caps=False); return o


def masts(out):
    M = P('Foremast'); out.append(M); M.crease = 34; z = MF; y = 32.6; M.lathe([(.78, SG), (.78, SG+.12), (.58, SG+.4)], 0, 0, z, 'y', 32, 'grey'); pole(M, (0, SG, z), (0, y+.2, z), lambda v: lerp(.56, .5, (v-SG)/15)); [M.ring(.57-.004*(v-20), .02, 0, v, z, 'y', 28, 5, 'grey') for v in (20.4, 23.6, 26.8, 29.6)]; M.rungs(0, SG+.3, y-.1, z-.54, 'z-', .4, .33, .12)
    # its starfish: a plate of four points, the plating folded down from them to the pole in ridges
    st = [(4.7, 0), (1.35, 1.0), (.0, 2.5), (-1.35, 1.0), (-4.7, 0), (-1.3, -.95), (0, -2.0), (1.3, -.95)]; so = [(x, z+w) for x, w in st]; pl = []
    for (ax, az), (bx, bz) in zip(so, so[1:]+so[:1]): pl += [(ax, az), (lerp(ax, bx, .5), lerp(az, bz, .5))]
    M.prism(so, y-.09, y, 'grey', top=False, bottom=False); M.prism(so, y-.001, y+.001, 'deck', bottom=False); M.tube([(x, y-.04, w) for x, w in so], .04, 5, 'grey', closed=True); M.loft([[(x*.99, y-.09, z+(w-z)*.99) for x, w in pl], [(.5*x/math.hypot(x, w-z), y-2.5, z+.5*(w-z)/math.hypot(x, w-z)) for x, w in pl]], 'grey', caps=False)
    [M.tube([(x*.99, y-.1, z+(w-z)*.99), (.51*x/math.hypot(x, w-z), y-2.5, z+.51*(w-z)/math.hypot(x, w-z))], .035, 5, 'grey') for x, w in so[::2]]; q = [(x*.95, z+(w-z)*.95) for x, w in so]; lines_on(M, q+q[:1], y, h=.95, wires=3, every=1.0)
    for s in (1, -1):
        M.tube([(s*1.4, y+.06, z-.2), (s*7.6, y+.42, z-.2)], .08, 10, 'grey'); [M.lathe([(.05, 0), (.04, .3), (.09, .34), (.09, .54), (0, .58)], s*x, y+.1+.058*(x-1.4), z-.2, 'y', 10, 'dark') for x in (5.4, 6.4, 7.4)]; [M.box(.07, .16, .07, s*x, y-.06+.058*(x-1.4), z-.2, .012, 'dark') for x in (5.0, 5.7, 6.4, 7.0)]; M.lathe([(.05, 0), (.05, 1.0), (.1, 1.05), (.1, 1.3), (0, 1.35)], s*4.35, y, z, 'y', 12, 'grey'); glasses(M, s*1.9, y, z+.1, s*1.4)
    # the round office over it, a gallery, the Type 273 in its lantern
    round_(M, 0, z, [(.98, y), (.98, y+.12), (.92, y+.2), (.92, 35.1), (1.3, 35.4), (1.36, 35.44), (1.36, 35.54), (0, 35.54)], 48, beads=((.93, y+1.0), (.93, y+1.9))); M.push(T(0, 0, z)); M.door(0, y+.1, .91, 'z+', .56, 1.5); M.pop(); [bport(M, (.92, z-.3), (.92, z+.3), v, (.5,), .12) for v in (y+1.75,)]; o = [(1.3*math.sin(a), z+1.3*math.cos(a)) for a in [2*pi*k/20 for k in range(20)]]; lines_on(M, o+o[:1], 35.54, h=.95, wires=3, every=.8); [M.beam((.92*math.sin(a), 34.8, z+.92*math.cos(a)), (1.3*math.sin(a), 35.42, z+1.3*math.cos(a)), .04, .1, 'grey') for a in [2*pi*(k+.5)/12 for k in range(12)]]
    lantern(M, 0, 35.54, z); [M.tube([(s*.45, 37.35, z), (s*.45, 38.0, z), (s*.51, 38.2, z), (s*.65, 38.2, z), (s*.71, 38.05, z)], .025, 6, 'rail') for s in (1, -1)]
    # the topmast abaft it, stepped on a knee of the pole
    t = z-1.72; M.side([(t-.24, 29.5), (t+.26, 29.5), (z-.4, 29.5), (z-.4, 27.6), (z-.55, 27.5), (t-.24, 29.2)], .3, 0, mat='grey', c=.02); M.beam((0, y-.05, z-.4), (0, y-.05, t), .24, .14, 'grey'); M.beam((0, 35.5, z-1.2), (0, 35.5, t), .16, .12, 'grey'); pole(M, (0, 29.4, t), (0, 48.4, t), lambda v: lerp(.2, .07, (v-29.4)/19)); M.rungs(0, y+.3, 45.6, t-.17, 'z-', .3, .4, .1)
    yard_on(M, 40.2, t, 3.4, .06, drops=(.4, .65, .92)); M.box(.34, .4, .34, .8, 40.4, t+.12, .04, 'grey'); [M.rod((s*2.0, 40.15, t), (0, 38.8, t+.1), .03, 6, 'grey') for s in (1, -1)]; M.beam((0, 42.8, t), (0, 42.8, t+1.0), .08, .08, 'grey'); [M.tube([(-.4, 42.8, t+u), (.4, 42.8, t+u), (.4, 43.7, t+u), (-.4, 43.7, t+u)], .02, 5, 'grey', closed=True) for u in (.55, 1.05)]; M.rod((0, 41.6, t), (0, 42.8, t+.9), .03, 6, 'grey'); M.tube([(0, 42.4, t-.1), (0, 44.6, t-2.3)], .045, 8, 'wood'); M.lathe([(.06, 0), (.06, .07), (0, .1)], 0, 44.6, t-2.3, 'y', 12, 'brass'); aerial281(M, 45.6, t, 1.6)
    # her mainmast through the fore part of her after house: a stout pole on two struts, a starfish at its head like the foremast's, her topmast abaft it
    z = MZ; b = Y3; pole(M, (0, b, z), (0, 31.4, z), lambda v: lerp(.42, .32, (v-b)/14)); M.lathe([(.68, b), (.68, b+.12), (.44, b+.35)], 0, 0, z, 'y', 28, 'grey'); M.rungs(0, b+.4, 30.6, z+.38, 'z+', .38, .33, .1); [M.ring(.43-.006*(v-17), .022, 0, v, z, 'y', 26, 5, 'grey') for v in (19.4, 22.5, 25.6, 28.4)]
    for s in (1, -1): M.tube([(s*2.75, b, z-1.85), (s*.3, 25.4, z-.12)], .14, 14, 'grey'); M.lathe([(.36, 0), (.36, .08), (.22, .16), (0, .16)], s*2.75, b, z-1.85, 'y', 20, 'grey'); [M.rod((s*lerp(2.75, .3, t), lerp(b, 25.4, t), lerp(z-1.85, z-.12, t)), (0, lerp(b, 25.4, t)+.1, z), .05, 7, 'grey') for t in (.36, .68)]
    M.lathe([(.5, 25.15), (.5, 25.65), (.36, 25.75)], 0, 0, z, 'y', 24, 'grey')
    y = 31.2; k = .66; st = [(x*k, w*k) for x, w in ((4.7, 0), (1.35, 1.0), (.0, 2.2), (-1.35, 1.0), (-4.7, 0), (-1.3, -.95), (0, -2.3), (1.3, -.95))]; so = [(x, z+w) for x, w in st]; pl = []
    for (ax, az), (bx, bz) in zip(so, so[1:]+so[:1]): pl += [(ax, az), (lerp(ax, bx, .5), lerp(az, bz, .5))]
    M.prism(so, y-.09, y, 'grey', top=False, bottom=False); M.prism(so, y-.001, y+.001, 'deck', bottom=False); M.tube([(x, y-.04, w) for x, w in so], .035, 5, 'grey', closed=True); M.loft([[(x*.99, y-.09, z+(w-z)*.99) for x, w in pl], [(.36*x/math.hypot(x, w-z), y-1.75, z+.36*(w-z)/math.hypot(x, w-z)) for x, w in pl]], 'grey', caps=False)
    [M.tube([(x*.99, y-.1, z+(w-z)*.99), (.37*x/math.hypot(x, w-z), y-1.75, z+.37*(w-z)/math.hypot(x, w-z))], .03, 5, 'grey') for x, w in so[::2]]; q = [(x*.94, z+(w-z)*.94) for x, w in so]; lines_on(M, q+q[:1], y, h=.95, wires=3, every=.95)
    u = z-.72; pole(M, (0, y-1.9, u), (0, 43.4, u), lambda v: lerp(.17, .07, (v-29.4)/14)); M.beam((0, y-1.7, z-.3), (0, y-1.7, u), .2, .14, 'grey'); yard_on(M, 35.4, u, 3.3, .055, drops=(.45, .9)); aerial281(M, 43.4, u, 1.35); M.rungs(0, y+.2, 42.0, u-.15, 'z-', .3, .4, .1)
    M.tube([(0, 33.6, u-.1), (0, 35.6, u-2.6)], .045, 8, 'wood'); M.lathe([(.06, 0), (.06, .07), (0, .1)], 0, 35.6, u-2.6, 'y', 12, 'brass'); M.rod((0, 36.6, u), (0, 35.62, u-2.55), .012, 4, 'rail')                                                  # her ensign's gaff
    M.beam((0, 27.2, z), (0, 27.2, z-1.35), .1, .12, 'grey'); M.beam((0, 26.3, z-.3), (0, 27.15, z-1.2), .06, .06, 'grey'); M.lathe([(.2, 0), (.2, .4), (.3, .46), (.3, .84), (.2, .98), (0, 1.02)], 0, 27.24, z-1.3, 'y', 18, 'dark')                                    # a lamp on its bracket
    for s in (1, -1): M.rod((s*5.7, Y3+.1, -1.7), (s*.25, 30.0, z+.1), .013, 4, 'rail'); M.rod((s*4.4, Y3+.1, -5.8), (s*.25, 30.0, z-.1), .013, 4, 'rail')


# ---- her one long funnel ----------------------------------------------------------------------------------------------------------------------
def funnels(out):
    A = P('Funnel'); out.append(A); A.crease = 36; z = FZ; N = 96; y0, yr = BD, YR; O = oval(FA, FB, N, FK); nn = norms([(x, q) for x, q in O]); ring = lambda y, e=0.0: [(x+nx*e, y, z+q+nz*e) for (x, q), (nx, nz) in zip(O, nn)]
    A.loft([ring(y0-.02, .34), ring(y0+1.5, .34), ring(y0+1.62, .28), ring(y0+1.86, 0)], 'grey', caps=False); A.tube(ring(y0+.05, .36), .035, 6, 'grey', closed=True); A.tube(ring(y0+1.5, .34), .03, 6, 'grey', closed=True)
    ybk = yr-.75; lv = [lerp(y0+1.86, ybk, i/6) for i in range(7)]; A.loft([ring(y) for y in lv], 'grey', caps=False); A.loft([ring(ybk), ring(yr)], 'black', caps=False); [A.tube(ring(y, .006), .02, 5, 'grey', closed=True) for y in lv[1:-1]]; [A.tube([ring(y0+1.86, .006)[i], ring(ybk, .006)[i]], .014, 4, 'grey') for i in range(0, N, 4)]
    # the black cap: its cornice, its hood, the rolled lip, the uptakes' divisions inside, the cage bowed over them
    C = [(yr-.1, .0), (yr-.02, .16), (yr+.06, .22), (yr+.16, .22), (yr+.24, .12), (yr+.95, .12), (yr+1.05, .2), (yr+1.17, .24), (yr+1.27, .2), (yr+1.31, .1), (yr+1.27, .0), (yr+1.0, -.05), (yr+.2, -.1), (yr-1.4, -.1)]
    A.loft([ring(y, e) for y, e in C], 'black', caps=False); A.prism([(x, q) for x, _, q in ring(0, -.09)], yr-1.4, yr-1.38, 'black', bottom=False); [A.beam((-FA+.1, yr+.15, z+e), (FA-.1, yr+.15, z+e), .06, 2.0, 'black') for e in (-3.2, 0, 3.2)]; wd = lambda q: FA*math.sqrt(max(0, 1-max(0, (abs(q)-FK*FB)/((1-FK)*FB))**2)); h_ = lambda x, q: yr+1.28+.62*math.sqrt(max(0, 1-(x/FA)**2))*math.sqrt(max(0, 1-(abs(q)/FB)**4))
    for q in [k*.78 for k in range(-7, 8)]: w = wd(q); A.tube([(w*math.sin(t), h_(w*math.sin(t), q), z+q) for t in [lerp(-pi/2, pi/2, i/14) for i in range(15)]], .026, 5, 'black')
    for x in (-1.65, -1.1, -.55, 0, .55, 1.1, 1.65): w = FB*(FK+(1-FK)*math.sqrt(1-(x/FA)**2)); A.tube([(x, h_(x, w*t), z+w*t) for t in [math.sin(lerp(-pi/2, pi/2, i/20)) for i in range(21)]], .026, 5, 'black')
    for i in range(0, N, 5): (x, y, q), (nx, nz) = ring(yr-.32, .02)[i], nn[i]; A.push(T(x, y, q) @ RY(math.atan2(nx, nz))); A.lathe([(.075, 0), (.075, .06), (.03, .1), (.03, .16), (0, .17)], ax='z', seg=10, mat='dark'); A.pop()                    # the eyes its guys are set up to
    for x, f, h, r in ((.62, 1, yr+1.35, .14), (-.62, 1, yr+1.35, .14), (0, 1, yr+.9, .11), (.33, 1, yr-2.6, .06), (.66, -1, yr+1.2, .15), (-.66, -1, yr+1.2, .15), (0, -1, yr-.4, .12), (-.34, -1, yr-2.2, .06)):                               # her steam and galley pipes, up its two ends
        e = FB*(FK+(1-FK)*math.sqrt(1-(x/FA)**2))+r+.07; zz = z+f*e; k = .3 if h > yr else 0
        A.tube([(x, y0+.1, zz+f*.36), (x, y0+1.7, zz+f*.36), (x, y0+2.2, zz), (x, yr-.75, zz)]+([(x, yr-.3, zz+f*k), (x, h, zz+f*k)] if k else [(x, h, zz)]), r, 14, 'grey'); A.lathe([(r*1.35, -.16), (r*1.35, 0), (r*.8, 0), (r*.8, -.12), (0, -.12)], x, h+.12, zz+f*k, 'y', 16, 'dark'); [A.box(r*2+.14, .06, .3, x, v, zz-f*.1, .01, 'grey') for v in (15.8, 17.8, 19.8, 21.8) if v < h-.4]
    for s in (1, -1):
        A.rungs(s*FA, y0+2.0, yr-.1, z-1.5, 'x+' if s > 0 else 'x-', .4, .33, .13); [A.tube([(s*(FA+.1), y0+1.7, z+e), (s*(FA+.1), yr-(.9 if e > 0 else 2.4), z+e)], .075, 10, 'grey') for e in (1.6, 2.0, -3.4)]; [louvre(A, s, FA+.35, y0+.85, z+e, 1.7, .8, 6) for e in (-3.6, 3.6)]
        A.tube(sorted([p for p in ring(yr-1.7, .34) if s*p[0] > .3 and abs(p[2]-z) < FB*.95], key=lambda p: p[2]), .02, 5, 'rail'); [A.rod(ring(yr-1.7, .0)[i], ring(yr-1.7, .34)[i], .014, 4, 'rail') for i in range(0, N, 6) if s*ring(0)[i][0] > .3 and abs(ring(0)[i][2]-z) < FB*.95]
    # the stage before it for her sirens and the after lookouts
    y, c = 20.9, z+FB+.75; o = fil([(1.9, c-1.5), (1.9, c+.1), (1.15, c+.75), (-1.15, c+.75), (-1.9, c+.1), (-1.9, c-1.5)], 0, .25, 4, 2); A.prism(o, y-.08, y, 'grey', top=False); A.prism(o, y-.002, y+.002, 'deck', bottom=False); lines_on(A, [q for q in o if q[1] > c-1.0], y, h=1.0, wires=3, every=.8); [A.rod((s*1.5, y-.08, c+.4), (s*.9, y-1.9, c-.72), .05, 8, 'grey') for s in (1, -1)]; [siren(A, s*1.45, y+.75, c-.35, s) for s in (1, -1)]; [A.beam((s*1.45, y, c-.3), (s*1.45, y+.75, c-.3), .08, .08, 'grey') for s in (1, -1)]


# ---- her boats and her cranes ------------------------------------------------------------------------------------------------------------------------------
def lattice(p, a, b, w0, w1, n):
    """A crane's jib: four long bars, drawn in to its two ends, laced across on every side."""
    A, B = Vector(a), Vector(b); d = (B-A).normalized(); u = d.cross(Vector((0, 1, 0))).normalized(); v = u.cross(d); W = lambda t: lerp(w0, w1, min(1, t*3.2)) if t < .5 else lerp(w1, w0*.7, max(0, (t-.55)/.45)); N = lambda t, i: tuple(A+(B-A)*t+u*W(t)*(1, 1, -1, -1)[i]*.5+v*W(t)*(1, -1, -1, 1)[i]*.5)
    [p.tube([N(k/n, i) for k in range(n+1)], .04, 5, 'grey') for i in range(4)]
    for k in range(n): [p.rod(N(k/n, i), N((k+1)/n, (i+1) % 4) if k % 2 else N((k+1)/n, i-1), .018, 4, 'grey') for i in range(4)]; [p.rod(N(k/n, i), N(k/n, (i+1) % 4), .018, 4, 'grey') for i in range(4)]


def pinnace(p, x, y, z, L, B, H):
    """A motor pinnace: her decked bow, two round-cornered cabins under cambered roofs, their windows and hand rails, the cockpit between, her screen, mast and lamps."""
    us.launch(p, x, y, z, L, B, H)
    with p.at(T(x, y+H+.0, z)):
        def cabin(z0, z1, w, h, n):
            o = rrect(-w/2, z0, w/2, z1, .26, 6); p.prism(o, -.35, h, 'grey', bottom=False, top=False); R = [[(a*k, h+c, (z0+z1)/2+(b-(z0+z1)/2)*k) for a, b in o] for k, c in ((1.05, -.02), (1.06, .03), (1.0, .08), (.8, .15), (.5, .2), (.2, .22))]; p.loft(R, 'grey', caps=False); p.prism([(a, c) for a, b, c in R[-1]], h+.1, h+.22, 'grey', bottom=False)
            for q in (-1, 1):
                for i in range(n): c = lerp(z0+.45, z1-.45, (i+.5)/n); p.push(T(q*w/2, h-.3, c) @ RY(q*pi/2)); p.box((z1-z0-.9)/n-.1, .3, .03, 0, 0, .0, .03, 'glass'); p.box((z1-z0-.9)/n-.02, .03, .06, 0, .18, .0, .01, 'wood'); p.pop()
                p.tube([(q*w*.36, h+.12, z0+.4), (q*w*.36, h+.27, z0+.5), (q*w*.36, h+.27, z1-.5), (q*w*.36, h+.12, z1-.4)], .018, 5, 'brass')
            for q in (-.3, .3): p.push(T(q*w, h-.3, z1)); p.box(.34*w, .3, .03, 0, 0, .0, .03, 'glass'); p.pop()
        cabin(L*.03, L*.26, B*.66, .82, 3); cabin(-L*.36, -L*.08, B*.7, .74, 4); fd = [(B*.5*k, L*u) for u, k in ((.27, .86), (.33, .74), (.4, .52), (.46, .26))]; p.prism(fd+[(-a, b) for a, b in reversed(fd)], -.12, -.02, 'wood')
        p.lathe([(.11, -.1), (.11, .95), (.14, 1.0), (.14, 1.06), (.09, 1.08), (0, 1.02)], 0, 0, -L*.03, 'y', 16, 'grey'); p.tube([(0, .9, L*.12), (0, 2.0, L*.1)], .03, 7, 'wood'); p.lathe([(.12, 0), (.14, .1), (.2, .26), (.18, .26), (.1, .1)], .3, .95, L*.2, 'z', 16, 'brass'); p.box(.5, .1, .12, 0, .02, L*.38, .03, 'dark')


def boats(out):
    B = P('Boats'); out.append(B)
    for s in (1, -1):
        cradle(B, s*4.0, BD, 7.0, 8.8, .4); us.launch(B, s*4.0, BD+.38, 7.0, 9.0, 2.25, 1.35, cover=True) if s < 0 else pinnace(B, s*4.0, BD+.38, 7.0, 9.0, 2.25, 1.35)                                                   # one either side of her funnel
        [raft_flat(B, s*5.7, U(5.7, -39.6)+.2+.34*k, -39.6, 1.6, 2.6, .17) for k in range(3)]
        # her crane, beside Q's guns and within reach of her catapult: a short stout post, its machinery house, the jib laid forward low along her deck
        x, z = s*8.55, -41.0; v = U(8.6, z); B.push(T(x, v, z) @ RY(pi)); B.lathe([(1.0, -.05), (1.0, .1), (.72, .2), (.62, .3), (.62, .8), (.95, .84), (.95, .95), (0, .97)], 0, 0, 0, 'y', 40, 'grey'); B.box(1.5, .8, 1.5, 0, 1.3, .35, .08, 'grey'); [B.side([(-.9, .95), (.5, .95), (-.1, 2.0), (-.3, 2.0)], .07, e, mat='grey') for e in (-.42, .42)]; B.lathe([(.18, -.55), (.18, .55), (0, .56)], 0, 1.92, -.2, 'x', 18, 'dark')
        a, b = (0, 1.15, -.75), (0, 1.0, -13.2); lattice(B, a, b, .34, .74, 18); B.lathe([(.26, -.1), (.26, .1), (0, .1)], 0, 1.0, -13.3, 'x', 20, 'dark'); [B.rod((e, 1.96, -.25), (e, 1.2, -13.2), .014, 4, 'rail') for e in (-.12, .12)]; B.box(.9, .75, .3, 0, .36, -11.0, .04, 'wood'); B.lathe([(0, 0), (.1, -.05), (.16, -.22), (.1, -.4), (0, -.5)], 0, .95, -13.5, 'y', 14, 'dark'); B.pop()


# ---- her catapult ---------------------------------------------------------------------------------------------------------------------------------------------
def catapult(out):
    """The double-ended catapult laid across her abaft Q turret: on the point of her forecastle deck, and past its two slants on trestles off her upper deck, its ends out over her side."""
    K = P('Catapult_Track'); out.append(K); y = U(0, CZ)-.02; cat_track(K, y, CZ, HC, 1.0); w = ME(CZ); e = across(AFT, CZ-1.3)-.15; X = (8.0, 10.2, 12.4)
    [K.beam((x, (y+U(x, CZ))/2-.05, CZ-1.25), (x, (y+U(x, CZ))/2-.05, CZ+1.25), .24, y-U(x, CZ)+.16, 'grey') for x in [lerp(-e+.2, e-.2, i/8) for i in range(9)]]        # its sleepers, down to her cambered deck
    for s in (1, -1):
        for q in (-1, 1):
            z = CZ+q; K.beam((s*(e-.3), y-.06, z), (s*HC, y-.06, z), .22, .2, 'grey'); K.beam((s*X[0], y-.75, z), (s*(HC-.5), y-.55, z), .1, .1, 'grey'); K.rod((s*(w-.35), Q(w-.4, z)+.1, z), (s*(HC-.25), y-.2, z), .085, 10, 'grey')       # a deeper girder where it bridges the gap, stayed off her side
            for i, x in enumerate(X):
                f = (s*x, Q(x, z)+.03, z+q*.55); K.beam(f, (s*x, y-.15, z), .16, .16, 'grey'); K.box(.42, .06, .42, *f, .01, 'grey'); [K.bolt(f[0]+u, f[1]+.03, f[2]+v, .028, ax='y', mat='grey') for u in (-.14, .14) for v in (-.14, .14)]
                if i: K.rod((s*X[i-1], Q(X[i-1], z)+.25, z+q*.5), (s*x, y-.3, z+q*.03), .04, 6, 'grey'); K.rod((s*x, Q(x, z)+.25, z+q*.5), (s*X[i-1], y-.3, z+q*.03), .04, 6, 'grey')
            n = 8
            for i in range(n): a, b = lerp(X[0], HC-.6, i/n), lerp(X[0], HC-.6, (i+1)/n); K.rod((s*a, y-.14 if i % 2 else y-.7, z), (s*b, y-.7 if i % 2 else y-.14, z), .032, 6, 'grey')
        for x in X: K.beam((s*x, y-1.35, CZ-1.27), (s*x, y-1.35, CZ+1.27), .1, .12, 'grey'); [K.rod((s*x, Q(x, CZ)+.3, CZ+q*1.45), (s*x, y-1.35, CZ-q*1.2), .035, 6, 'grey') for q in (-1, 1)]
        # the planks a man walks out on beside it, their rail and their knees
        K.box(HC-.9-e, .05, .55, s*(e+HC-.9)/2, y-.02, CZ-1.75, .01, 'deck'); [K.beam((s*x, y-.1, CZ-1.0), (s*x, y-.06, CZ-2.0), .07, .07, 'grey') for x in [lerp(e+.3, HC-1.0, i/5) for i in range(6)]]; lines_on(K, [(s*(e+.35), CZ-1.98), (s*(HC-.95), CZ-1.98), (s*(HC-.95), CZ-1.5)], y, h=.95, every=1.3)
        # its winch, the lockers of its cartridges
        K.box(1.3, .8, .9, s*5.6, U(5.6, CZ+2.6)+.4, CZ+2.6, .05, 'grey'); [K.cyl(.3, .28, s*5.6+q, U(5.6, CZ+2.6)+.66, CZ+2.6, 'x', 18, .02, 'grey') for q in (-.8, .8)]; ready_box(K, s*2.9, U(2.9, CZ-2.6), CZ-2.6, 1.1, .85, .5, 0); K.locker(s*9.6, Q(9.6, CZ-3.1)+.02, CZ-3.1, 1.3, .8, .6, 0, 'grey')


HC = 14.2


# ---- her quarterdeck -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    A = P('Quarterdeck'); out.append(A)
    for s in (1, -1):
        for x, z, r, h in ((8.6, -69.0, .38, .9), (9.2, -74.0, .36, .85), (7.8, -79.4, .38, .9), (3.4, -88.4, .36, .85), (3.0, -95.4, .34, .8), (1.7, -100.0, .3, .7), (4.6, -83.0, .36, .85)): fungo(A, s*x, Q(x, z), z, r, h)
        for x, z, w, l in ((8.8, -71.4, 1.0, 1.4), (7.2, -82.2, 1.0, 1.4), (4.2, -88.0, .95, 1.3)): hatch(A, s*x, Q(x, z), z, w, l)
        hosereel(A, s*8.6, Q(8.6, -77), -77.0, s*1.4, .42, .65); hosereel(A, s*4.9, Q(4.9, -94.6), -94.4, s*1.3, .42, .65); cable_drum(A, s*2.0, Q(2, -91.4), -91.4, 0, .6, .95); A.locker(s*6.4, Q(6.4, -80.6), -80.6, 1.3, .85, .6, s*pi/2, 'grey'); ready_box(A, s*4.6, Q(4.6, -86), -86.2, .8, .7, .4, 0)
        A.lathe([(a*.75, b*.75) for a, b in ((1.3, -.05), (1.3, .08), (1.0, .16), (.72, .4), (.64, .9), (.78, 1.25), (1.0, 1.38), (1.0, 1.7), (.85, 1.8), (0, 1.84))], s*2.0, Q(2, -97.0), -97.0, 'y', 36, 'grey')
        # the smoke floats and depth charge rack at her taffrail
        for k in range(3): A.lathe([(.28, 0), (.3, .05), (.3, .85), (.28, .9), (.12, .92), (.12, 1.0), (0, 1.0)], s*(1.0+.68*k), Q(1, -102), -101.9+.35*k, 'y', 22, 'grey')
    for z, w, l in ((-81.8, 1.5, 2.0), (-94.4, 1.2, 1.6), (-99.4, .9, 1.1)): hatch(A, 0, Q(0, z), z, w, l)
    cy = Q(0, -87.4); A.box(2.0, 1.1, 2.8, 0, cy+.48, -87.6, .1, 'grey'); A.box(2.1, .08, 2.9, 0, cy+1.08, -87.6, .03, 'grey'); [A.box(.52, .06, 1.05, q*.48, cy+1.14, -87.6+e, .02, 'glass') for q in (-1, 1) for e in (-.65, .65)]
    [lines_on(A, [(sg*(MM(z)-.12), z) for z in [lerp(a, b, i/6) for i in range(7)]], Q, h=h, every=1.75) for sg in (1, -1) for a, b, h in ((-37.0, -41.6, .5), (-41.8, -58, 1.0))]; K_.lines(A, fr(-58.1), fr(-103.4), 1.75); w = [(ME(z)-.12, z) for z in (-103.4, -104.6, -105.6, -106.2)]; stanchions(A, [(a, Q(a, z)-.01, z) for a, z in w+[(.7, -106.7), (-.7, -106.7)]+[(-a, z) for a, z in reversed(w)]], every=1.75); K_.gear(A, tuple(fr(z) for z in (-70.4, -84.0, -98.6)), tuple(fr(z) for z in (-79.0, -96.2)), (), nets=(), rafts=())
    v = Q(0, -104.8); A.tube([(.0, v, -104.8), (.0, v+5.8, -106.4)], .055, 10, 'wood'); A.lathe([(.09, 0), (.09, .1), (0, .15)], .0, v+5.8, -106.6, 'y', 12, 'brass'); [A.rod((q*.6, v, -103.8), (.0, v+2.4, -105.55), .03, 5, 'grey') for q in (-1, 1)]


def rigging(out):
    w = P('Rigging'); out.append(w); sag = .5; t = MF-1.72
    for s in (1, -1):
        for a, b in (((s*7.4, 32.95, MF-.2), (s*3.1, 35.4, MZ-.62)), ((s*6.2, 32.9, MF-.2), (s*2.2, 35.4, MZ-.62)), ((s*3.2, 40.2, t), (s*2.9, 35.5, MZ-.62)), ((s*3.1, 35.3, MZ-.62), (s*2.25, Y3+1.1, -9.9))):
            A, B = Vector(a), Vector(b); n = 14; w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], .012, 4, 'rail')
            for u in (.05, .95): c = A+(B-A)*u-Vector((0, 4*sag*u*(1-u), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.05, -.22), (.03, -.12), (.05, -.03), (.03, .05), (.05, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
        for x in (5.0, 5.7, 6.4, 7.0): w.rod((s*x, 32.45+.058*(x-1.4), MF-.2), (s*(4.0+.25*(x-5)), SG+1.0, 15.9), .007, 3, 'rail')                                                                                                       # her signal halyards
        w.rod((s*.3, 32.0, MF-.3), (s*6.6, SG+1.1, 15.3), .012, 4, 'rail')
    w.rod((0, 45.2, t), (0, 42.8, MZ-.62), .011, 4, 'rail')


PARTS = [underwater, on_side, forecastle, break_, casemates, barbettes, shelter, bridge, masts, funnels, boats, catapult, quarterdeck, rigging]
