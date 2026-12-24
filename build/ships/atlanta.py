"""Steel Currents: Naval Battles. USS Atlanta (CL-51) as she lay in the South Pacific in
October 1942, three weeks before she was lost off Guadalcanal: sixteen 5-inch/38 in eight
twin mounts, eight torpedo tubes, four quadruple 1.1-inch and eight Oerlikons.

Off the Navy's booklet of general plans for her class (Reno, 1946: her decks, bridges and
profile; what was changed on her sister after 1942 left out) and the photographs of her of
September 1941 to October 1942 (see atlanta_lines.py). Positions are read off the plans:
frames (Z), feet of half-breadth, feet over her base line (y). Her searchlights are the
game's own (shared/lampSeats.js)."""
from common import *
from hullform import number, FT
from atlanta_lines import L, STATIONS, STERN
from parts import anchor, bilge_keel, rudder
import usn_cruiser as us
import guns as light
import usn
from usn_cruiser import *

Z, y = L.z, L.y
P.port_seg = 12
CAM = .024
MD = lambda x, z: L.deck(x, z, CAM)                            # her main deck
ME = L.edge
_sd = table([(28, 45.9), (33, 45.7), (38, 44.9), (44, 43.5), (50, 42.3), (56, 41.7), (64, 41.4), (77, 41.2)])
SD = lambda x, z: y(_sd(L.f(z)))                               # her superstructure deck, with her sheer in it
CP, NB, PT = y(52), y(59.8), y(68)                             # communications platform, navigating bridge, her pilothouse's top
G5, G4, Q0, A1, A2, SL = y(38.6), y(43.9), y(40.9), y(48.7), y(55.5), y(67.1)      # aft: under No.5 and No.4, the loading machine's deck, two levels, the searchlights' platform
DF, DA = y(77.4), y(66.4)                                      # her directors' roller paths
TUB = y(50.0)                                                  # floor of the 1.1-inch tubs abreast her bridge
QA = y(52.2)                                                   # and of the one over her after deckhouse


def O(half): return [(w*FT, Z(f)) for w, f in half]
def M(half): return mirror(O(half))
def nose(w, f0, f1, n=9, k=1.0):
    """The port half of a rounded end, from (w, f0) round to her centreline at f1."""
    return [(w*math.cos(t)**k if i < n else 0.0, lerp(f0, f1, math.sin(t))) for i, t in enumerate([pi/2*i/n for i in range(n+1)])]


RISE = .45                                                     # her mounts' stands over the deck under them
KINDS = {**{k: us.KINDS[k] for k in ('m38r', 'm38t', 'aa11')}, 'tt4s': usn.KINDS['tt4s'], 'aa1': light.KINDS['aa1']}
FIVE = [('No1', 0, 23.1, MD(0, Z(23.1)), 0), ('No2', 0, 30.15, y(45.9), 0), ('No3', 0, 37.2, CP, 0), ('No4', 0, 94.0, G4, pi), ('No5', 0, 100.9, G5, pi), ('No6', 0, 107.9, MD(0, Z(107.9)), pi)]
WAIST = (18.2, 86.2); TT = (19.3, 79.6)
OE = [(11.6, 43.1, CP, .8), (14.8, 60.3, None, 1.4), (19.2, 69.4, None, pi/2), (11.4, 122.4, None, 2.3)]
SEATS = [('m38t' if n in ('No3', 'No4') else 'm38r', n, 0, v+RISE, Z(f), a) for n, _, f, v, a in FIVE]
for sg, s in ((1, 'P'), (-1, 'S')):
    x = sg*WAIST[0]*FT; SEATS.append(('m38t', f'Waist_{s}', x, MD(x, Z(WAIST[1]))+.16, Z(WAIST[1]), sg*pi/2))
for sg, s in ((1, 'P'), (-1, 'S')):
    x = sg*TT[0]*FT; SEATS.append(('tt4s', f'Tubes_{s}', x, MD(x, Z(TT[1]))+.14, Z(TT[1]), 0))
    SEATS.append(('aa11', f'Quad_{s}', sg*19.6*FT, TUB+.03, Z(50.15), sg*1.2))
    for i, (w, f, v, a) in enumerate(OE): x = sg*w*FT; SEATS.append(('aa1', f'Oerlikon_{s}{i+1}', x, (v if v is not None else MD(x, Z(f)) if f > 100 else SD(x, Z(f)))+.03, Z(f), sg*a))
SEATS += [('aa11', 'Quad_A', 0, QA+.03, Z(88.3), pi), ('aa11', 'Quad_Q', 0, MD(0, Z(127.4))+.2, Z(127.4), pi)]

SHEET = {'main': ['m38r', 'm38t'], 'train': 2.62, 'names': ['No.1', 'No.2', 'No.3', 'No.4', 'No.5', 'No.6', 'No.7', 'No.8'], 'aa': [
    ('aa11', '1.1"/75 quad', 28, .4, 2800, 'quad', (-.26, 1.57), ['Four quads: a tub either side of her bridge, one over her after deckhouse,', 'one on her quarterdeck.']),
    ('aa1', '20mm Oerlikon', 20, .12, 1800, 'oer', None, ['Eight single Oerlikons: before her bridge, on her superstructure deck, on her quarterdeck.'])]}
FIT = dict(seed=51, dense=1.4, bridges=('Bridge', 'Bridge_House'))
VIEWS = {'bow': ((56, 22, 122), (0, 6, 20), 32), 'quarter': ((-58, 24, -122), (0, 6, -20), 32), 'port': ((214, 12, 0), (0, 9, 0), 43), 'stbd': ((-214, 12, 0), (0, 9, 0), 43), 'top': ((0, 224, 0), (0, 0, .01), 42),
         'bridge': ((26, 22, 58), (0, 13, 20), 34), 'bridgeaft': ((-30, 27, -10), (0, 13, 14), 38), 'fcsl': ((15, 14, 86), (0, 6, 58), 40), 'waist': ((26, 17, -20), (0, 7, -6), 46), 'waist2': ((-30, 18, 22), (0, 8, -4), 44),
         'after': ((24, 20, -52), (0, 9, -24), 38), 'quarterdeck': ((-20, 18, -74), (0, 5, -52), 42), 'stern': ((16, 11, -104), (0, 3, -76), 38), 'under': ((26, -12, -98), (0, -3, -62), 34), 'mast': ((24, 32, 36), (0, 24, 12), 38), 'no2': ((14, 13, 74), (0, 8, 46), 44),
         'bow2': ((14, 4, 104), (0, 4, 76), 34), 'funnels': ((34, 17, 4), (0, 13, 2), 40)}


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=30, camber=CAM, paint=lambda z: 'deck'); H.crease = 40; out.append(H)
    underwater(out); sides(out); forecastle(out); deckhouse(out); bridge(out); foremast(out); funnels(out); waist(out); after(out); mainmast(out); quarterdeck(out); rigging(out)
    return out, stand(out, SEATS, KINDS, crease_by={'m38t': 30, 'm38r': 30})


# ---- below her waterline ---------------------------------------------------------------------------
def underwater(out):
    K = P('Keel'); out.append(K)
    # her skeg: the deadwood standing down under the rise of her after body to its heel at frame 114
    a = [(Z(f), y(L.k(f)+1.0)) for f in (93, 97, 101, 105, 109, 112, 115.6)]; prof = [(Z(93), y(.0)), (Z(113.0), y(-.02)), (Z(113.9), y(.4)), (Z(114.6), y(3.0)), (Z(115.2), y(6.2)), (Z(115.8), y(9.0))]
    K.side(prof+a[::-1][1:-1], .4, 0, mat='hull', c=.12)
    bilge_keel(K, L, Z(86), Z(48), y=lambda z: y(5.4+1.0*((z-Z(67))/(Z(48)-Z(67)))**2), d=.8)
    for sg in (1, -1):
        x0, f0, x1, h0, f1, h1 = 11.8, 97.5, 12.9, 6.2, 121.4, 3.0
        A, B = Vector((sg*x0*FT, y(h0), Z(f0))), Vector((sg*x1*FT, y(h1), Z(f1))); d = B-A; u = d.normalized(); at = lambda f: A+d*((f-f0)/(f1-f0))
        K.tube([A, B], .25, 16, 'hull'); K.tube([at(f0)+Vector((0, .1, 0)), at(103.2), at(104.6), at(105.4)], .43, 18, 'hull')
        for f, i, o in ((119.0, 4.6, 15.6), (111.2, 5.2, 17.4)):
            c = at(f); K.tube([c-u*.85, c-u*.68, c+u*.68, c+u*.85], .42, 18, 'hull')
            for X in (i, o):
                e = Vector((sg*X*FT, 0, c.z+.1)); e.y = next((v for v in [c.y+.02*k for k in range(500)] if L.half(e.z, v) > X*FT), c.y+2.5)+.2; foil(K, c, e, .95, .14)
    rudder(K, [(y(-1.0), Z(123.6)), (y(5), Z(123.35)), (y(12.2), Z(123.1))], [(y(-1.0), Z(127.5)), (y(1), Z(127.6)), (y(13.7), Z(127.6))], .66)
    K.lathe([(.42, y(11.5)), (.42, y(14.6))], 0, 0, Z(124.9), 'y', 20, 'hull')


# ---- on her side ----------------------------------------------------------------------------------------
def at_edge(f): z = Z(f); return ME(z), math.atan2(ME(z-.5)-ME(z+.5), 1.0)
def bul(f): return .64 if f < 4.6 else lerp(.64, .02, ((f-4.6)/1.3)**1.4)         # her bow's bulwark, cut down at frame 5


def sides(out):
    F = P('Hull_Fittings'); out.append(F)
    F.tube([(0, y(h), L.z(L.stem(h))+.015) for h in (2, 4, 6, 9, 13, 18, 22, 27, 33, 38, 42, 46.2)], .065, 8, 'hull')
    fs = [5.9, 5.6, 5.3, 5.0, 4.6, 4, 3.4, 2.7, 2, 1.3, .7, .2, -.3, -.7, -1.0, -1.3, -1.5]
    q = [(ME(Z(f))+.01, L.sheer(Z(f)), Z(f), bul(f)) for f in fs]; z1 = Z(-1.66)
    for th in (0, .04):
        lo = [(x-th, v-.02, z) for x, v, z, b in q]+[(0, L.sheer(z1)-.02, z1-th)]; hi = [(x+.16*b-th, v+b, z+.05*b) for x, v, z, b in q]+[(0, L.sheer(z1)+.64, z1+.12-th)]
        lo += [(-a, b, c) for a, b, c in lo[-2::-1]]; hi += [(-a, b, c) for a, b, c in hi[-2::-1]]; n = len(lo); G = [(i, i+1, n+i+1, n+i) for i in range(n-1)]; F.add(lo+hi, G if th else [g[::-1] for g in G], 'grey')
        if not th: F.tube(hi, .055, 7, 'grey')
    for x, v, z, b in q[4:-3]:
        for sg in (1, -1): F.front([(sg*(x-.03), v), (sg*(x-.45), v+.02), (sg*(x+.16*b-.09), v+b-.1), (sg*(x+.16*b-.03), v+b-.1)], .03, z, mat='grey')
    for sg in (1, -1):
        F.tube([(sg*(ME(z)+.012), L.sheer(z)+.012, z) for z in [lerp(Z(132), Z(5.7), i/64) for i in range(65)]], .045, 6, 'grey')                              # her waterway bar
        # rungs up her side, boat booms, scupper pipes, her accommodation ladder housed on its rack, refuse chutes
        for f in (57.6, 74.6, 106.0):
            z = Z(f); v = y(23); h1 = y(L.d(f)-1.7)
            while v < h1: x = L.half(z, v); F.tube([(sg*(x-.02), v, z-.2), (sg*(x+.11), v, z-.2), (sg*(x+.11), v, z+.2), (sg*(x-.02), v, z+.2)], .016, 4, 'rail'); v += .36
        for f0, f1 in ((49.0, 42.4), (77.2, 71.2)):
            v = lambda z: y(L.d(L.f(z))-1.5); q_ = [(sg*(L.half(z, v(z))+.16), v(z), z) for z in [lerp(Z(f0), Z(f1), i/6) for i in range(7)]]; F.tube(q_, .1, 9, 'wood'); [F.cube(.3, .1, .14, q_[k][0]-sg*.1, q_[k][1]-.12, q_[k][2], 'grey') for k in (0, 3, 6)]
        for f in (20, 31, 40.4, 55, 66.4, 80.4, 91.2, 103.4, 116.6): z = Z(f); h = L.d(f); F.tube([(sg*(L.half(z, y(h-1.6))-.05), y(h-1.6), z), (sg*(L.half(z, y(h-1.6))+.1), y(h-1.8), z), (sg*(L.half(z, y(h-4.2))+.09), y(h-4.2), z)], .05, 6, 'grey')
        z0, z1_, x, v = Z(63.4), Z(58.6), sg*(ME(Z(61))+.4), y(34.2); F.stairs((x, v-.05, z0), (x, v+.02, z1_), .7); [F.beam((sg*(ME(Z(61))-.3), v-.18, z), (x+sg*.38, v-.14, z), .08, .1, 'grey') for z in (z0+.3, (z0+z1_)/2, z1_-.3)]; F.box(.95, .07, 1.0, x, v, z1_+.56, .02, 'grey')
        # propeller guards, at the edge of her quarter over the screws
        g = [(o, f) for f, o in ((117.0, -.1), (118.0, .55), (119.6, 1.0), (121.4, 1.1), (123.0, .7), (124.2, -.1))]; v = y(27.0); q_ = [(sg*(L.half(Z(f), v)+o), v, Z(f)) for o, f in g]; F.tube(q_, .09, 8, 'grey')
        for f in (119.0, 120.8, 122.4): z = Z(f); F.rod((sg*(L.half(z, v+1.1)-.05), v+1.1, z), (sg*(L.half(z, v)+.86), v, z), .045, 6, 'grey'); F.rod((sg*(L.half(z, v)-.05), v, z), (sg*(L.half(z, v)+.86), v, z), .045, 6, 'grey')
        # the degaussing cable's run along her sheer strake
        F.tube([(sg*(L.half(z, y(L.d(L.f(z))-1.9))+.02), y(L.d(L.f(z))-1.9), z) for z in [lerp(Z(130), Z(6), i/56) for i in range(57)]], .04, 5, 'grey')
        for f in (13.5, 16.5, 19.5, 25.5, 28.5, 34, 37, 110, 113, 116, 125, 128): z = Z(f); v = y(L.d(f)-5.4); F.port(sg*(L.half(z, v)+.012), v, z, sg*(pi/2-at_edge(f)[1]), .15)
    N_ = P('Hull_Number'); N_.solid = True; out.append(N_); number(N_, L, '51', Z(10.2), y(33.5), .82)


def edge_lines(F, f0, f1, step=1.6, **k):
    """Her lifelines along her deck's edge, frames f0 to f1."""
    n = max(2, round(abs(Z(f0)-Z(f1))/step/4)); zz = [lerp(Z(f0), Z(f1), i/n) for i in range(n+1)]
    for sg in (1, -1): lines_on(F, [(sg*(ME(z)-.12), z) for z in zz], lambda x, z: MD(x, z)-.01, every=step+.4, **k)


def deck_gear(F, chocks, bitts, vents):
    for sg in (1, -1):
        for f in chocks: e, a = at_edge(f); chock(F, sg*(e-.24), MD(e-.2, Z(f)), Z(f), -sg*a, 1.0, .4)
        for f in bitts: e, a = at_edge(f); bitt(F, sg*(e-.95), MD(e-1, Z(f)), Z(f), -sg*a, .16, .58, .84)
        for f, w, r, hh in vents: mushroom(F, sg*w*FT, MD(w*FT, Z(f)), Z(f), r, hh)


def stand5(p, f, v, x=0.0, h=RISE):
    """The low ring one of her five-inch mounts stands on."""
    z = Z(f); p.lathe([(2.06, -.14), (2.06, .05), (1.94, .1), (1.94, h-.1), (2.1, h-.05), (2.1, h), (0, h)], x, v, z, 'y', 44, 'grey')
    for k in range(12): a = 2*pi*k/12; p.beam((x+1.95*math.cos(a), v+.04, z+1.95*math.sin(a)), (x+1.95*math.cos(a), v+h-.06, z+1.95*math.sin(a)), .1, .05, 'grey') if h > .3 else None


def oerlikon_seat(p, x, v, z): p.lathe([(.55, -.08), (.55, .03), (0, .03)], x, v, z, 'y', 28, 'grey')


def openings(p, a, b, y0, y1, cols, rows, sides=(1, -1)):
    """Banks of screened intake openings along a casing's wall."""
    l = math.dist(a, b)
    for sg in sides:
        for i in range(cols):
            for j in range(rows):
                x, z, w = wallspot(a, b, (i+.5)/cols); hh = (y1-y0)/rows; p.push(T(sg*x, y0+hh*(j+.5), z) @ RY(sg*w)); W = l/cols*.62; p.cube(W, hh*.74, .03, 0, 0, .005, 'dark'); [p.cube(.03, hh*.74, .03, lerp(-W/2, W/2, k/3), 0, .025, 'grey') for k in range(4)]; p.cube(W+.06, .05, .05, 0, hh*.39, .02, 'grey'); p.cube(W+.06, .05, .05, 0, -hh*.39, .02, 'grey'); p.pop()


# ---- her forecastle ---------------------------------------------------------------------------------------------
def forecastle(out):
    F = P('Forecastle'); out.append(F); anchor(F, L, Z(3.9), y(40.4), .95)
    for sg in (1, -1):
        h, w = (sg*1.55, Z(5.2)), (sg*.86, Z(11.2)); n = 11
        F.cable([(lerp(h[0], w[0], i/n), MD(lerp(h[0], w[0], i/n), lerp(h[1], w[1], i/n))+.09, lerp(h[1], w[1], i/n)) for i in range(n+1)]+[(sg*.78, MD(0, Z(12.0))+.32, Z(11.85))], .058)
        F.lathe([(.42, 0), (.42, .12), (.28, .22), (.18, .22), (.18, .02), (0, .02)], sg*1.62, MD(1.6, Z(4.85)), Z(4.85), 'y', 22, 'grey')
        for f in (7.2, 9.2): z = Z(f); xx = lerp(h[0], w[0], (h[1]-z)/(h[1]-w[1])); F.box(.34, .25, .7, xx, MD(1, z)+.14, z, .04, 'grey'); F.beam((xx, MD(1, z)+.25, z), (xx, MD(1, z)+.48, z-.28), .06, .06, 'dark'); F.beam((xx, MD(1, z)+.03, z-.35), (xx*.95, MD(1, z)+.03, z-1.4), .1, .045, 'dark')
        for x, z, k in ((sg*.9, Z(11.55), .9), (sg*2.2, Z(11.6), .58)):
            v = MD(x, z); s = k; F.lathe([(a*s, b*(.55+.45*s)) for a, b in ((.82, -.03), (.82, .07), (.66, .12), (.56, .22), (.4, .34), (.36, .68), (.42, .92), (.6, 1.04), (.6, 1.16), (.48, 1.26), (0, 1.28))], x, v, z, 'y', 30, 'grey')
            for i in range(8): a = 2*pi*i/8; F.beam((x+.39*s*math.cos(a), v+.3*s, z+.39*s*math.sin(a)), (x+.44*s*math.cos(a), v+.9*s, z+.44*s*math.sin(a)), .06, .06, 'grey')
        F.lathe([(.11, 0), (.09, .68), (0, .7)], sg*.36, MD(.4, Z(13.0)), Z(13.0), 'y', 12, 'grey'); F.handwheel(.23, sg*.36, MD(.4, Z(13.0))+.8, Z(13.0), ax='y', mat='dark', knob=False)
        # rolled nets in their baskets along her side, her paravanes on their chocks beside the superfiring mount, reels
        z = Z(18.2); e, a = at_edge(18.2); netbasket(F, sg*(e-.72), MD(e-.7, z), z, 2.8, .7, .66, -sg*a); z = Z(26.2); e, a = at_edge(26.2); netbasket(F, sg*(e-.72), MD(e-.7, z), z, 2.8, .7, .66, -sg*a)
        paravane(F, sg*(ME(Z(31.4))-1.35), MD(4.6, Z(31.4)), Z(31.4), sg*.07); hosereel(F, sg*1.7, MD(1.7, Z(27.3)), Z(27.1), sg*.3, .4, .62); vent_goose(F, sg*3.4, MD(3.4, Z(20.6)), Z(20.6), .8, .13, pi)
        for f in (14.8, 16.2): e, a = at_edge(f); F.push(T(sg*(e-1.35), MD(e-1.3, Z(f))+.2, Z(f)) @ RY(-sg*a)); raft_flat(F, 0, 0, 0, 1.4, 1.5, .16); F.pop()
    edge_lines(F, 33.0, 6.2, 1.6); deck_gear(F, (7.2, 13.4, 21.6, 32.6), (8.6, 22.9, 31.0), ((16.9, 8.6, .26, .8), (24.9, 13.4, .22, .7)))
    bitt(F, 0, MD(0, Z(3.0)), Z(3.0), pi/2, .15, .58, .8); chock(F, 0, MD(0, Z(-.9)), Z(-.95), pi/2, .9, .4)
    for x, f, w, l in ((0, 1.0, .75, .95), (0, 14.4, .95, 1.3), (1.3, 18.8, .85, 1.1), (-1.3, 18.8, .85, 1.1), (0, 26.6, .9, 1.2)): hatch(F, x, MD(x, Z(f)), Z(f), w, l)
    mushroom(F, 0, MD(0, Z(16.4)), Z(16.4), .42, 1.0); hosereel(F, 0, MD(0, Z(17.9)), Z(17.9), 0, .46, .8)
    a, b = Z(-1.45), MD(0, Z(-1.4)); F.tube([(0, b, a-.3), (0, b+5.0, a+.1)], .045, 8, 'grey'); F.lathe([(.08, 0), (.08, .08), (0, .12)], 0, b+5.0, a+.1, 'y', 10, 'grey'); [F.rod((q*.55, b+.1, a-1.2), (0, b+2.8, a-.08), .03, 5, 'grey') for q in (-1, 1)]
    stand5(F, 23.1, FIVE[0][3]); stand5(F, 107.9, FIVE[5][3])


# ---- the long deckhouse, the superstructure deck over it --------------------------------------------------------------
H0 = [(7.0, 78.0), (11.4, 76.4), (11.4, 52.2), (16.9, 51.2), (16.9, 45.0), (7.9, 30.6), (7.0, 29.2), (4.2, 28.3)]
SDK = [(7.0, 78.0), (11.7, 76.6), (17.0, 74.7), (17.0, 59.5), (12.9, 59.1), (12.9, 51.9), (22.6, 51.5), (24.4, 50.7), (24.4, 46.2), (22.6, 45.3), (17.7, 44.9), (8.4, 30.6), (7.5, 28.9), (4.6, 27.9)]
H1 = nose(11.2, 53.6, 59.5, 9)[::-1]+[(11.2, 39.6), (7.4, 35.5), (5.4, 34.9)]


def deckhouse(out):
    A = P('Deckhouse'); out.append(A); lo = lambda x, z: MD(x, z)-.06; q = O(H0)
    A.prism(M(H0), lo, lambda x, z: SD(x, z)-.02, 'grey', top=False, bottom=False); A.tube([(x*1.003, MD(x, z)+.04, z) for x, z in M(H0)], .045, 5, 'grey', closed=True); deck_plate(A, M(SDK), SD, .12)
    up = lambda f, d: SD(0, Z(f))-d
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'
        for f in (75.2, 72.6, 70.6, 66.6, 64.4, 60.2, 56.6, 54.2): A.port(sg*(11.4*FT+.01), up(f, .95), Z(f), X, .16)
        for f in (74.0, 68.6, 62.4, 58.2): A.door(sg*11.4*FT, MD(3.4, Z(f))+.22, Z(f), X, .7, 1.55)
        for f in (50.2, 48.0, 46.2): A.port(sg*(16.9*FT+.01), up(f, .95), Z(f), X, .16)
        A.door(sg*16.9*FT, MD(5.2, Z(49.1))+.22, Z(49.1), X, .7, 1.6); A.door(sg*14.2*FT, MD(4.4, Z(51.7))+.22, Z(51.7), 'z-', .7, 1.6)
        for t in (.08, .2, .34, .46, .6, .74, .88): x, z, w = wallspot(q[4], q[5], t); A.port(sg*x, SD(0, z)-.95, z, sg*w, .16)
        for t in (.14, .53): x, z, w = wallspot(q[4], q[5], t); A.push(T(sg*x, MD(x, z)+.22, z) @ RY(sg*w)); A.door(0, 0, 0, 'z+', .7, 1.6); A.pop()
        # Carley floats on edge along the fore part of her house, as she carried them; nets under the wing
        for t in (.27, .67, .9): x, z, w = wallspot(q[4], q[5], t); raft_rack(A, sg*x, MD(x, z), z, sg*w, 1.2, 1.35, 2.3, nest=1)
        # the pillars and knees her superstructure deck stands on, outboard of the house
        for f in (74.4, 71.4, 68.4, 65.4, 62.4, 59.9): pillar(A, sg*16.4*FT, MD(5, Z(f)), SD(5, Z(f))-.12, Z(f), .065); bracket(A, (sg*11.4*FT, Z(f)), (sg*16.4*FT, Z(f)), SD(5, Z(f))-.12, .35, .05)
        for f in (50.8, 48.5, 46.2): pillar(A, sg*23.4*FT, MD(7, Z(f)), SD(7, Z(f))-.12, Z(f), .075); bracket(A, (sg*16.9*FT, Z(f)), (sg*23.8*FT, Z(f)), SD(6, Z(f))-.12, .7, .06)
        A.rungs(sg*11.4*FT, MD(3.4, Z(75.8))+.3, SD(4, Z(75.8))+.1, Z(75.8), X, .42, .33, .11); A.stairs((sg*20.4*FT, MD(6.2, Z(42.6)), Z(42.5)), (sg*20.4*FT, SD(6.2, Z(45.2)), Z(45.2)), .7)
        ready_box(A, sg*13.6*FT, SD(4, Z(41.4)), Z(41.4), 1.2, .8, .5, sg*pi/2); mushroom(A, sg*12.6*FT, SD(3.8, Z(37.0)), Z(37.0), .3, .8); netbasket(A, sg*15.6*FT, SD(4.8, Z(43.2)), Z(43.2), 2.4, .55, .6, -sg*.16)
        for f in (54.0, 66.0): hosereel(A, sg*(11.4 if f > 60 else 11.4)*FT+sg*.42, MD(3.6, Z(f)), Z(f+1.0), sg*pi/2, .34, .5)
    A.door(0, MD(0, Z(28.3))+.22, Z(28.3), 'z+', .7, 1.6); [A.port(s*.85, up(28.3, .95), Z(28.3)+.01, 'z+', .16) for s in (-1, 1)]
    rails(A, [(x*.985, z) for x, z in M(SDK)], SD, holes=[(0, Z(78.4), 10.6*FT), (0, Z(30.15), 12.4*FT)]+[(sg*20.4*FT, Z(45.0), .62) for sg in (1, -1)]+[(sg*w*FT, Z(f), r) for sg in (1, -1) for w, f, r in ((14.8, 60.3, 1.5), (19.2, 69.4, 1.8))], every=1.7)
    stand5(A, 30.15, y(45.9))
    # the house over it: round her fore uptakes, flat-sided, drawn in to the handling room under No.3
    B = P('Bridge_House'); out.append(B); B.prism(M(H1), lambda x, z: SD(x, z)-.05, CP-.1, 'grey', top=False, bottom=False); p = O(H1); n = len(p); B.tube([(x*1.003, SD(x, z)+.04, z) for x, z in M(H1)], .04, 5, 'grey', closed=True)
    v = CP-1.0; a, b = p[n-4], p[n-3]
    ports(B, a, b, v, (.08, .2, .3, .46, .58, .74, .9), .16); [doors(B, a, b, SD(0, Z(f))+.14, ((Z(f)-a[1])/(b[1]-a[1]),), .7, 1.55) for f in (52.6, 45.6)]; ports(B, b, p[n-2], v, (.3, .7), .16)
    for i in (3, 5, 7): openings(B, p[i], p[i+1], CP-1.75, CP-.35, 1, 1)
    for sg in (1, -1):
        raft_rack(B, sg*11.2*FT, SD(3.6, Z(42.4)), Z(42.4), sg*pi/2, 1.2, 1.35, 2.3, nest=1); B.rungs(sg*11.2*FT, SD(3.6, Z(47))+.3, CP+.1, Z(47.2), 'x+' if sg > 0 else 'x-', .42, .33, .11)
        B.beam((sg*(11.2*FT+.06), SD(3.4, Z(55))+.1, Z(56.0)), (sg*(11.2*FT+.06), CP-.1, Z(56.0)), .1, .12, 'grey')


# ---- her bridge -------------------------------------------------------------------------------------------------------
CPD = nose(11.7, 53.2, 59.8, 9)[::-1]+[(11.7, 38.2), (10.7, 36.6), (8.4, 35.5), (5.4, 34.9)]
FRONT = [(11.4, 45.5), (10.2, 44.75), (8.2, 44.1), (5.7, 43.62), (2.9, 43.32)]                              # her bridge's face, one curve from the platform to her pilothouse's top
H2 = nose(11.4, 53.2, 59.6, 9)[::-1]+FRONT
NAV = [(0, 60.0), (3.2, 59.7), (7.3, 58.3), (15.6, 55.2), (15.6, 51.7), (13.2, 51.4), (13.2, 49.7), (15.6, 49.4), (15.6, 46.6), (13.6, 45.6), (11.4, 45.5)]+[(x*.997, f+.02) for x, f in FRONT[1:]]
PIL = nose(5.9, 55.4, 60.2, 7)[::-1]+[(5.9, 49.0), (10.2, 48.3), (10.2, 44.75)]+FRONT[2:]
TOP = [(0, 61.0), (3.4, 60.7), (5.6, 59.4), (6.2, 56.4), (6.2, 52.0), (10.6, 51.6), (10.6, 44.8), (8.5, 43.95), (5.9, 43.45), (3.0, 43.12)]


def bridge(out):
    B = P('Bridge'); out.append(B); n = len(H2)
    deck_plate(B, M(CPD), CP, .1); rails(B, [(x*.985, z) for x, z in M(CPD)], CP, holes=[(0, Z(52), 13.0*FT), (0, Z(37.2), 3.55)]+[(sg*11.6*FT, Z(43.1), 1.75) for sg in (1, -1)], every=1.7); stand5(B, 37.2, CP)
    h = O(H2); B.prism(M(H2), CP, NB, 'grey', top=False, bottom=False); B.tube([(x*1.003, CP+.04, z) for x, z in M(H2)], .035, 5, 'grey', closed=True); v = CP+1.5; a, b = h[n-6], h[n-5]
    ports(B, a, b, v, (.06, .26, .5, .72, .9), .16); doors(B, a, b, CP+.14, (.62,), .68, 1.55); [ports(B, h[i], h[i+1], v, (.5,), .16) for i in range(n-5, n-1)]
    for i in (3, 5, 7): openings(B, h[i], h[i+1], CP+.45, NB-.4, 1, 2)
    for sg in (1, -1):
        # the light guns' tubs before her bridge, let into the platform's edge
        x, z = sg*11.6*FT, Z(43.1); tub(B, x, CP+.02, z, 1.62, 1.12, *((-pi/2+.62, 1.5*pi-.62) if sg > 0 else (pi/2+.62, 2.5*pi-.62)), 26, .1, .9); oerlikon_seat(B, x, CP, z); ready_box(B, sg*7.6*FT, CP, Z(42.6), 1.0, .75, .45, 0)
        # the 1.1-inch tubs abreast her bridge: floor, shield, the ready room they stand on
        x, z, r = sg*19.6*FT, Z(50.15), 7.4*FT; c = ring_of(x, z, r, n=40); B.prism(c, TUB-.12, TUB, 'grey', top=False); B.prism(c, TUB-.001, TUB+.001, 'deck', bottom=False); g = D(44); a0 = (-pi/2+g/2 if sg > 0 else pi/2+g/2); shield(B, ring_of(x, z, r, a0, a0+2*pi-g, 40), TUB-.42, TUB+1.16, every=1.4)
        B.lathe([(1.2, SD(6, z)-.05), (1.2, TUB-.72), (r-.12, TUB-.13)], x, 0, z, 'y', 32, 'grey'); B.tube([(x+1.21*math.sin(t), SD(6, z)+.03, z+1.21*math.cos(t)) for t in [2*pi*k/28 for k in range(28)]], .035, 5, 'grey', closed=True)
        B.push(T(x, SD(6, z)+.12, z) @ RY(-sg*1.9)); B.door(0, 0, 1.18, 'z+', .6, 1.42); B.pop()
        o = [(sg*11.3*FT, z-1.0), (x-sg*(r-.35), z-1.0), (x-sg*(r-.35), z+1.0), (sg*11.3*FT, z+1.0)]; B.prism(o, TUB-.105, TUB+.002, 'grey'); [lines_on(B, [(sg*11.5*FT, z+e), (x-sg*(r-.3), z+e)], TUB, every=1.2) for e in (-.94, .94)]
        for e in (-1.5, 1.5): B.rod((x-sg*.9, TUB-.14, z+e), (sg*11.3*FT, TUB-1.35, z+e*.9), .055, 7, 'grey')
        for i in range(9): a = a0+(i+.8)*(2*pi-g)/10; B.locker(x+(r-.2)*math.sin(a), TUB+.6, z-(r-.2)*math.cos(a), .62, .62, .2, math.atan2(-math.sin(a), math.cos(a)), 'grey')
        # the 12-inch lights, telescopes and peloruses out on her wings, her flag bags on their slant aft
        signal12(B, sg*14.5*FT, NB, Z(52.6), sg*pi/2); signal12(B, sg*14.5*FT, NB, Z(47.4), sg*1.2); pelorus(B, sg*14.2*FT, NB, Z(46.2)); lookout(B, sg*14.0*FT, NB, Z(48.7), sg*pi/2); torp_director(B, sg*13.6*FT, NB, Z(54.4), sg*pi/2)
        X, F_, w = wallspot((7.3*FT, Z(58.3)), (15.6*FT, Z(55.2)), .52); B.push(T(sg*(X-.52*math.sin(w)), NB, F_-.52*math.cos(w)) @ RY(sg*w+pi)); flagbag(B, 0, 0, 0, 3.0); B.pop()
        for f, b_ in ((54.6, 15.0), (52.4, 15.2), (50.5, 13.0), (48.6, 15.2), (46.9, 15.2)): bracket(B, (sg*11.4*FT, Z(f)), (sg*b_*FT, Z(f)), NB-.1, .7, .05)
        s = sg*(15.6*FT+.12); [B.box(.24, .3, .5, s, NB+q, Z(50.5+(1 if q > .6 else 0)*0)-0*q, .02, 'dark') for q in ()]; B.box(.26, .42, .6, sg*(13.2*FT+.14), NB+.55, Z(50.55), .02, 'dark'); B.lathe([(.08, 0), (.08, .16), (0, .2)], sg*(13.2*FT+.17), NB+.48, Z(50.55)+.2, 'y', 12, 'glass')
        B.stairs((sg*8.2*FT, NB, Z(50.2)), (sg*8.2*FT, PT, Z(52.6)), .6); B.rungs(sg*11.4*FT, CP+.3, NB+.1, Z(52.6), 'x+' if sg > 0 else 'x-', .42, .33, .11)
    nv = M(NAV); deck_plate(B, nv, NB, .1); shields(B, nv, NB-.1, NB+1.22, holes=[(0, Z(43.6), 11.15*FT), (0, Z(61.4), 11.0*FT)], every=1.35)
    # her pilothouse: its face the same curve as the house under it, with round windows, and the chart house and uptakes behind
    k = len(PIL); w3 = O(PIL); B.prism(M(PIL), NB, PT-.1, 'grey', top=False, bottom=False); B.tube([(x*1.003, NB+.04, z) for x, z in M(PIL)], .035, 5, 'grey', closed=True); v = NB+1.62
    for i in range(k-3, k):
        a = w3[i-1]; b = w3[i]
        for t in ((.28, .76) if math.dist(a, b) > .7 else (.5,)): ports(B, a, b, v, (t,), .2)
    a, b = w3[k-1], (-w3[k-1][0], w3[k-1][1]); [B.port(x, v, a[1]+.005, 'z+', .2) for x in (-.55, 0, .55)]; ports(B, w3[k-5], w3[k-4], v, (.18, .84), .2); doors(B, w3[k-5], w3[k-4], NB+.14, (.52,), .66, 1.6); ports(B, w3[k-7], w3[k-6], v-.1, (.1, .3, .72), .16); doors(B, w3[k-7], w3[k-6], NB+.14, (.52,), .66, 1.6)
    f_ = O(FRONT); e = [(x*1.0, z+.05) for x, z in f_[1:]]; e = e+[(-x, z) for x, z in e[::-1]]; B.tube([(x*1.006, v+.32, z+.02) for x, z in e], .03, 5, 'grey')
    # its top: her open conning station forward, the sky lookouts, the platform run aft round the funnel
    tp = M(TOP); deck_plate(B, tp, PT, .1); lamps = [(sg*8.1*FT, Z(59.7)) for sg in (1, -1)]; shields(B, tp, PT-.1, PT+1.12, holes=[(0, Z(57.6), 7.2)], every=1.3); rails(B, [(x*.985, z) for x, z in tp], PT, holes=[(0, Z(47.2), 7.25)]+[(x, z, 1.5) for x, z in lamps], every=1.4)
    # the wind deflector round her conning station's front
    c = O(TOP)[6:]; c = c+[(-x, z) for x, z in c[::-1]]; hood = [(x*1.04, z+.12) for x, z in c]; B.wall(hood, PT+.94, PT+1.4, .025); B.tube([(x, PT+1.4, z) for x, z in hood], .03, 5, 'grey'); [B.beam((a[0], PT+1.06, a[1]), (b[0], PT+1.06, b[1]), .02, .2, 'grey') for a, b in zip(c, hood)]
    for sg in (1, -1):
        pelorus(B, sg*7.6*FT, PT, Z(45.6)); lookout(B, sg*8.8*FT, PT, Z(50.2), sg*pi/2); lookout(B, sg*8.6*FT, PT, Z(47.6), sg*1.2); mk51(B, sg*8.4*FT, PT, Z(49.0), sg*pi/2) if False else None; whip9(B, sg*10.0*FT, PT, Z(51.3), 5.0) if sg > 0 else None
        for f in (51.2, 48.6, 45.8): bracket(B, (sg*(10.2 if f < 48.5 else 5.9)*FT, Z(f)), (sg*10.5*FT, Z(f)), PT-.1, .3 if f < 48.5 else .8, .05)
    B.box(1.6, 1.0, .7, 0, PT+.5, Z(46.2), .05, 'grey'); B.lathe([(.22, 0), (.22, .05), (.16, .1), (.15, .95), (.25, 1.05), (.27, 1.2), (.17, 1.38), (0, 1.42)], 0, PT, Z(55.5), 'y', 20, 'grey'); [B.lathe([(0, -.13), (.1, -.09), (.13, 0), (.1, .09), (0, .13)], s*.37, PT+1.12, Z(55.5), 'y', 12, 'dark') for s in (-1, 1)]
    drum(B, 50.35, PT, DF, 5.0*FT); mk37(B, 0, DF, Z(50.35))
    for x, z in lamps: light_tub(B, x, PT+.014, z, 1.32, 3.6*FT, 1.5)


def drum(p, f, v0, v1, r):
    """The round lookout station under one of her heavy directors: its slits, ports, door and ladder."""
    z = Z(f); H = v1-v0; p.lathe([(r, 0), (r, H-.5), (r+.22, H-.3), (r+.22, H-.02), (0, H-.02)], 0, v0, z, 'y', 48, 'grey')
    for q in (1.15, H-.62): p.tube([((r+.01)*math.sin(t), v0+q, z+(r+.01)*math.cos(t)) for t in [2*pi*k/44 for k in range(44)]], .022, 4, 'grey', closed=True)
    for k in range(10):
        a = 2*pi*(k+.5)/10; p.push(T(0, 0, z) @ RY(a)); p.cube(.5, .12, .03, 0, v0+1.62, r+.004, 'glass'); p.cube(.62, .04, .1, 0, v0+1.72, r+.03, 'grey'); p.cube(.62, .03, .07, 0, v0+1.52, r+.02, 'grey'); p.pop()
    p.push(T(0, v0+.14, z) @ RY(2.6)); p.door(0, 0, r-.005, 'z+', .58, 1.2); p.pop(); p.push(T(0, 0, z) @ RY(-2.2)); p.rungs(0, v0+.3, v1-.3, r, 'z+', .4, .33, .1); p.pop()


LAMPS = []                                                    # where her big searchlights stand: x, y, z, the bearing each looks along


def light_tub(p, x, v, z, r, back, fore=0.0):
    """A searchlight's round platform off a funnel's side: its pan, its screen, the web that ties it in, its struts."""
    sg = 1 if x > 0 else -1; o = ring_of(x, z, r, n=28); p.prism(o, v-.09, v, 'grey', top=False); p.prism(o, v-.001, v+.001, 'deck', bottom=False); shield(p, o, v-.09, v+.62, closed=True, every=1.1); p.lathe([(r*.97, -.1), (.42, -.75), (0, -.78)], x, v, z, 'y', 26, 'grey')
    p.prism([(sg*back, z-.9), (sg*back, z+.9), (x-sg*.4, z+1.1), (x-sg*.4, z-1.1)], v-.085, v-.02, 'grey')
    for e in (-.6, .6): p.rod((x+sg*.35, v-.32, z+e), (sg*back, v-1.5, z+e+fore), .05, 6, 'grey')
    LAMPS.append((x, v+.02, z, sg))


# ---- her masts ------------------------------------------------------------------------------------------------------------------
def mast(M_, a, h1, rake, r0, r1, yards, zz, hy):
    """A raked pole with a round platform at its head: a = (foot y, foot z); yards [(ft, half-length m)]. Returns its place at a height."""
    Y = y(h1); f = lambda v: a[1]-rake*(v-a[0]); r = table([(a[0], r0), (lerp(a[0], Y, .55), lerp(r0, r1, .3)), (Y, r1)]); at = pole(M_, (0, a[0], a[1]), (0, Y, f(Y)), r); c = at(Y)
    o = ring_of(0, c.z, hy, n=20); deck_plate(M_, o, Y+.05, .06, 'dark'); lines_on(M_, o+o[:1], Y+.05, h=.85, wires=2, every=1.1); M_.lathe([(r1+.02, -.7), (hy*.72, -.03), (0, -.03)], 0, Y, c.z, 'y', 18, 'grey')
    for h, w in yards: q = at(y(h)); yard_on(M_, q.y, q.z+zz*(r(q.y)+.06), w)
    M_.lathe([(r0+.26, 0), (r0+.26, .06), (r0+.1, .1), (r0+.1, .22), (0, .22)], 0, a[0], a[1], 'y', 24, 'grey'); v = a[0]+.5
    while v < Y-.7: q = at(v); R = r(v); M_.tube([(-.18, v, q.z+zz*R*.6), (-.18, v, q.z+zz*(R+.13)), (.18, v, q.z+zz*(R+.13)), (.18, v, q.z+zz*R*.6)], .013, 4, 'rail'); v += .36
    for t in (.3, .5, .7, .88): v = lerp(a[0], Y, t); q = at(v); M_.lathe([(r(v)+.03, -.1), (r(v)+.035, .1), (0, .1)], *q, 'y', 18, 'grey')
    return at, c, Y


def foremast(out):
    M_ = P('Foremast'); out.append(M_); at, c, Y = mast(M_, (PT, Z(54.4)), 116.8, .05, .36, .17, [(112.3, 6.7)], 1, 1.05)
    M_.lathe([(.26, 0), (.26, .3), (.16, .4), (.13, .95), (0, .95)], 0, Y+.05, c.z, 'y', 18, 'grey'); radar_sc(M_, 0, Y+.95, c.z, .25)
    # the masthead lights, her siren and whistle on their brackets, the lookout's platform halfway
    for h, w in ((92.5, .9), (88.5, .7)): q = at(y(h)); M_.box(.8, .06, .7, 0, q.y, q.z+.55, .015, 'grey'); M_.rod((0, q.y-.7, q.z+.2), (0, q.y-.04, q.z+.75), .035, 6, 'grey'); M_.lathe([(.1, 0), (.1, .3), (.17, .5), (.17, .56), (0, .56)], .12, q.y+.03, q.z+.62, 'y', 14, 'brass' if h < 90 else 'glass')
    q = at(y(101)); o = ring_of(0, q.z+.25, .8, n=16); deck_plate(M_, o, q.y, .05, 'dark'); lines_on(M_, o+o[:1], q.y, h=.9, wires=2, every=1.0); M_.box(.34, .3, .3, 0, q.y+.75, q.z+.95, .03, 'dark')


def mainmast(out):
    M_ = P('Mainmast'); out.append(M_); at, c, Y = mast(M_, (SL, Z(74.2)), 108.5, .085, .3, .15, [(101, 3.9)], -1, .85)
    M_.lathe([(.1, 0), (.08, 1.5), (0, 1.52)], 0, Y+.05, c.z, 'y', 12, 'grey'); M_.box(.3, .3, .3, 0, Y+1.7, c.z, .04, 'dark'); [M_.box(.24, .3, .24, s*.6, Y+.2, c.z, .03, 'glass') for s in (-1, 1)]
    q = at(y(93)); M_.rod((0, q.y, q.z), (0, q.y+2.2, q.z-2.6), .045, 7, 'grey')
    for s in (-1, 1): e = at(y(88)); M_.rod((s*.05, e.y, e.z), (s*1.5, SL+.05, Z(74.7)), .05, 8, 'grey')


# ---- her funnels ----------------------------------------------------------------------------------------------------------
EGG = [(0, 75.15), (1.9, 74.95), (3.4, 74.3), (4.9, 73.3), (5.9, 72.2), (5.9, 71.4), (4.9, 70.75), (2.7, 70.3), (0, 70.18)]


def pipes(p, zc, hl, y0, y1, xs):
    for x, r, t in xs:
        q = [(x, v, zc(v)-hl-r-.02) for v in (y0-.1, lerp(y0, y1, .5), y1)]; p.tube(q+[(x, q[-1][1]+t*.6, q[-1][2]-.03), (x, q[-1][1]+t*.6+.22, q[-1][2]-.2)], r, 10, 'grey'); [p.cube(.08, .06, r+.24, x, v, zc(v)-hl-r*.4, 'grey') for v in (lerp(y0, y1, .3), lerp(y0, y1, .8))]


def funnels(out):
    A = P('Funnel_Forward'); out.append(A); zc = stack(A, Z(58.65), 1.86, 1.03, PT-.1, y(88.0), .13, 1.3, cap=1.35, sq=.42); pipes(A, zc, 1.86, PT, y(83), ((.38, .13, 1.2), (-.4, .1, .6))); v = y(80); A.box(.8, .06, .5, 0, v, zc(v)+2.08, .015, 'grey'); A.lathe([(.08, 0), (.08, .28), (.14, .46), (.14, .52), (0, .52)], .18, v+.03, zc(v)+2.12, 'y', 14, 'brass'); A.lathe([(.06, 0), (.06, .42), (.09, .43), (.09, .66), (0, .68)], -.18, v+.03, zc(v)+2.12, 'y', 12, 'brass')
    B = P('Funnel_After'); out.append(B)
    # the after uptakes: the house at their foot, the egg-shaped casing up from it, the searchlights' platform round its head
    h = [(7.0, 77.15), (7.0, 75.4), (10.6, 75.2), (10.6, 69.0), (9.8, 68.2), (7.8, 67.7)]; q = O(h); B.prism(M(h), lambda x, z: SD(x, z)-.05, A1-.1, 'grey', top=False, bottom=False); B.tube([(x*1.003, SD(x, z)+.04, z) for x, z in M(h)], .04, 5, 'grey', closed=True); d = [(6.95, 77.1), (7.2, 75.5), (11.0, 75.3), (11.0, 68.9), (10.0, 67.9), (7.9, 67.4)]; deck_plate(B, M(d), A1, .1); rails(B, [(x*.98, z) for x, z in M(d)], A1, holes=[(0, Z(77.9), 7.4*FT)], every=1.6)
    ports(B, q[2], q[3], A1-1.0, (.12, .36, .84), .16); doors(B, q[2], q[3], SD(0, Z(72))+.14, (.6,), .7, 1.55); B.door(0, SD(0, Z(67.7))+.14, Z(67.7), 'z+', .7, 1.55); [B.port(s*1.5, A1-1.0, Z(67.7)+.01, 'z+', .16) for s in (-1, 1)]
    e = O(EGG); R = lambda v, t, k=1.0: [(x*k, v, z-t) for x, z in mirror(e)]
    B.loft([R(A1, 0), R(lerp(A1, SL, .5), .03), R(SL-.1, .06)], 'grey', caps=False); [B.tube(R(v, .06*(v-A1)/(SL-A1), 1.004), .03, 5, 'grey', closed=True) for v in (A1+.04, lerp(A1, SL, .36), lerp(A1, SL, .7))]
    for i in (2, 3, 4): openings(B, e[i], e[i+1], A1+1.9, SL-1.0, 1 if i == 4 else 2, 2)
    B.door(0, A1+.12, e[-1][1]-.02, 'z+', .64, 1.55)
    for sg in (1, -1): B.push(T(sg*4.3*FT, 0, Z(73.7)) @ RY(sg*2.2)); B.rungs(0, A1+.3, SL+.1, .04, 'z+', .42, .33, .11); B.pop()
    o = [(x*1.0+(.12 if x else 0), f) for x, f in EGG]; o = [(0, 75.6), (2.2, 75.35)]+EGG[2:-2]+[(3.0, 70.1), (0, 69.95)]; deck_plate(B, M(o), SL, .1); lamps = [(sg*8.6*FT, Z(72.4)) for sg in (1, -1)]; rails(B, [(x*.98, z) for x, z in M(o)], SL, holes=[(x, z, 1.62) for x, z in lamps], every=1.3)
    for x, z in lamps: light_tub(B, x, SL+.014, z, 1.42, 5.2*FT)
    zc = stack(B, Z(72.05), 1.62, 1.08, SL-.05, y(83.4), .06, 1.5, cap=1.3, sq=.36); pipes(B, zc, 1.62, SL, y(78.6), ((.36, .12, .9), (-.42, .09, .5)))


# ---- her waist -----------------------------------------------------------------------------------------------------------------
def waist(out):
    A = P('Waist'); out.append(A)
    # the boat crane on her centreline, its boom stowed forward against the fore funnel's platform
    king_crane(A, 0, SD(0, Z(66.6)), Z(66.6), H=8.9, L=9.6, yaw=0.0, elev=D(41), foot=2.6)
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'
        # boats: a motor launch on her superstructure deck, a whaleboat at its davits in the bay abreast her fore uptakes
        x, z = sg*11.2*FT, Z(63.6); v = SD(3.4, z); launch(A, x, v+.42, z, L=7.6, B=2.45, H=1.35, cover=sg < 0, cabin=False); [A.beam((x-.95, v+.2, z+e), (x+.95, v+.2, z+e), .16, .42, 'wood') for e in (-2.0, 1.7)]; [A.rod((x+q*1.24, v+1.7, z+e), (x+q*1.4, v, z+e), .014, 4, 'rail') for q in (-1, 1) for e in (-1.6, 1.4)]
        z = Z(55.45); xb = sg*19.9*FT; v = SD(4, z)-.35; A.whaleboat(xb, v, z, yaw=0, cover=sg > 0, gripes=(-2.2, 2.2))
        for e in (-2.9, 2.9):
            a = sg*(ME(z)-1.1); a = sg*15.0*FT; A.lathe([(.24, 0), (.24, .1), (.15, .3), (.14, .9), (0, .9)], a, MD(4.6, z+e), z+e, 'y', 14, 'grey'); A.tube([(a, MD(4.6, z+e)+.2, z+e), (a, v+1.5, z+e), (a+sg*.14, v+2.05, z+e), (a+sg*.5, v+2.45, z+e), (xb, v+2.6, z+e)], .095, 10, 'grey'); A.cube(.14, .26, .14, xb, v+2.44, z+e, 'dark'); [A.rod((xb+o_, v+2.4, z+e), (xb+o_, v+1.1, z+e), .014, 4, 'rail') for o_ in (-.05, .05)]
            A.beam((a, v+.1, z+e*.72), (xb+sg*.2, v-.04, z+e*.72), .12, .14, 'wood'); A.beam((a, MD(4.6, z), z+e*.72), (a, v+.16, z+e*.72), .1, .1, 'grey')
        # the light guns on her superstructure deck: a tub at the bay's after corner, one out on a bracket abreast her after uptakes
        x, z = sg*14.8*FT, Z(60.3); v = SD(4, z); tub(A, x, v+.02, z, 1.4, 1.1, *((-pi/2+.55, 1.5*pi-.55) if sg > 0 else (pi/2+.55, 2.5*pi-.55)), 26, .1); oerlikon_seat(A, x, v, z)
        x, z = sg*19.2*FT, Z(69.4); v = SD(5, z); tub(A, x, v+.02, z, 1.6, 1.12, *((-pi/2+.75, 1.5*pi-.75) if sg > 0 else (pi/2+.75, 2.5*pi-.75)), 28, .12); oerlikon_seat(A, x, v, z); [A.rod((x+sg*.7, v-.12, z+e), (sg*(16.4*FT), v-1.7, z+e*1.2), .055, 7, 'grey') for e in (-.8, .8)]; ready_box(A, sg*13.2*FT, v, z, 1.1, .8, .45, sg*pi/2)
        for f, w in ((71.6, 13.8), (62.0, 5.2)): A.locker(sg*w*FT, SD(3, Z(f))+.42, Z(f), 1.4, .84, .55, pi/2, 'grey')
        mushroom(A, sg*6.0*FT, SD(2, Z(60.6)), Z(60.6), .34, .95); mushroom(A, sg*4.6*FT, SD(2, Z(64.2)), Z(64.2), .3, .8)
        # her passages on the main deck: lockers, vents, reels
        for f, w, l, hh in ((65.0, 20.6, 1.5, .9), (57.6, 21.0, 1.4, .9), (72.0, 21.8, 1.4, .9)): z = Z(f); A.locker(sg*w*FT, MD(w*FT, z)+hh/2, z, l, hh, .55, pi/2, 'grey') if f < 60 else None
        for f, w, r, hh in ((61.4, 23.6, .24, .7), (67.4, 23.6, .24, .7), (90.6, 21.6, .28, .8), (73.0, 22.8, .24, .7)): mushroom(A, sg*w*FT, MD(w*FT, Z(f)), Z(f), r, hh)
        # her tubes' roller path let into the deck, the stand under each waist mount, the loading davit between
        x, z = sg*TT[0]*FT, Z(TT[1]); A.lathe([(1.42, -.08), (1.42, .06), (1.3, .1), (1.2, .1), (1.2, .14), (0, .14)], x, MD(x, z), z, 'y', 40, 'grey'); A.lathe([(3.5, .012), (3.44, .02), (3.38, .012)], x, MD(x, z)+.02, z, 'y', 48, 'grey') if False else None
        stand5(A, WAIST[1], MD(sg*WAIST[0]*FT, Z(WAIST[1])), sg*WAIST[0]*FT, .16)
        torp_crane(A, sg*(ME(Z(82.9))-.55), MD(7, Z(82.9)), MD(7, Z(82.9))+3.1, Z(82.95), sg*.3) if False else None
    hatch(A, 0, SD(0, Z(61.4)), Z(61.4), .95, 1.3); A.box(2.2, 1.0, 1.2, 0, SD(0, Z(69.0))+.5, Z(68.9)+1.7, .04, 'grey') if False else None
    edge_lines(A, 74.6, 33.4, 1.7); edge_lines(A, 104.6, 89.4, 1.7)


# ---- her after deckhouse -------------------------------------------------------------------------------------------------------
def after(out):
    A = P('Deckhouse_After'); out.append(A); lo = lambda x, z: MD(x, z)-.06
    # stepped up from under No.5: its platform, No.4's handling room, the loading machine's deck, the tall house
    def block(h, v, lip=.0): A.prism(M(h), lo, v-.08, 'grey', top=False, bottom=False); A.tube([(x*1.003, MD(x, z)+.04, z) for x, z in M(h)], .04, 5, 'grey', closed=True); deck_plate(A, M([(w+lip, f) for w, f in h]), v, .08); return O(h)
    q5 = block([(4.4, 102.9), (5.9, 102.4), (5.9, 96.1)], G5, .25); q4 = block([(4.8, 96.1), (6.1, 95.7), (6.1, 92.5), (4.8, 92.1)], G4, .3); q0 = block([(6.6, 92.1), (7.6, 91.6), (7.6, 88.0)], Q0, .2); H = [(7.0, 88.0), (7.0, 77.2)]; w = O(H)
    A.prism(M([(7.0, 85.6), (7.0, 77.2)]), lo, A2-.1, 'grey', top=False, bottom=False); A.prism(M([(7.0, 88.0), (7.0, 85.6)]), lo, QA-.12, 'grey', bottom=False); A.tube([(x*1.003, MD(x, z)+.04, z) for x, z in M(H)], .04, 5, 'grey', closed=True); [A.tube([(x*1.003, v, z) for x, z in M(H)], .03, 5, 'grey', closed=True) for v in (SD(0, Z(82)), A1)]
    A.door(0, QA+.14, Z(85.6), 'z-', .66, 1.0) if False else None; stand5(A, 100.9, G5); stand5(A, 94.0, G4)
    for v, ts in ((SD(0, Z(82))-.95, (.16, .5, .84)), (A1-.95, (.12, .3, .55, .8)), (A2-1.05, (.36, .5, .66, .86))): ports(A, w[0], w[1], v, ts, .16)
    doors(A, w[0], w[1], MD(2, Z(82))+.22, (.33, .67), .7, 1.55); doors(A, q5[1], q5[2], MD(2, Z(99))+.22, (.72,), .66, 1.3); doors(A, q4[1], q4[2], MD(2, Z(94))+.22, (.5,), .7, 1.55); ports(A, q0[1], q0[2], Q0-.9, (.3, .7), .16); A.door(0, Q0+.14, w[0][1], 'z-', .7, 1.55); [A.port(s*1.35, Q0+1.5, w[0][1]-.01, 'z-', .16) for s in (-1, 1)]
    rails(A, [(x*.97, z) for x, z in M([(6.6, 92.0), (7.7, 91.5), (7.7, 88.1)])], Q0, holes=[(0, Z(88.0), 1.9), (0, Z(92.4), 1.9)], every=1.3)
    for sg in (1, -1):
        X = 'x+' if sg > 0 else 'x-'; A.rungs(sg*7.0*FT, MD(2.2, Z(84.4))+.3, A2+.1, Z(84.4), X, .42, .33, .11); A.rungs(sg*7.0*FT, MD(2.2, Z(78.4))+.3, A2+.1, Z(78.4), X, .42, .33, .11); A.rungs(sg*6.1*FT, MD(1.9, Z(93))+.3, G4, Z(92.9), X, .42, .33, .11)
        A.stairs((sg*4.6*FT, MD(1.4, Z(98.3)), Z(97.9)), (sg*4.6*FT, G5, Z(96.6)), .5) if False else None
        raft_rack(A, sg*6.1*FT, MD(1.9, Z(94.6)), Z(94.5), sg*pi/2, 1.2, 1.35, 2.0, nest=1); netbasket(A, sg*(5.9*FT+.42), MD(2.3, Z(98.4)), Z(98.4), 2.2, .55, .62); ready_box(A, sg*(7.6*FT+.34), MD(2.6, Z(89.7)), Z(89.7), 1.3, .85, .5, sg*pi/2)
        hosereel(A, sg*(7.0*FT+.5), MD(2.4, Z(87.2)), Z(87.3), sg*pi/2, .36, .5) if False else None; A.box(.42, .9, 1.4, sg*(7.0*FT+.22), A1+1.2, Z(80.6), .04, 'grey')
    A.lathe([(.3, 0), (.3, .5), (.24, .56), (0, .6)], 0, Q0, Z(91.0), 'y', 16, 'grey'); A.box(1.3, .8, 2.0, 0, Q0+.42, Z(89.6), .06, 'grey'); A.lathe([(0, .9), (.1, .9), (.09, 2.2), (0, 2.2)], 0, Q0+.98, Z(89.4), 'z', 12, 'dark', r=RY(pi)) if False else None
    # the 1.1-inch tub standing out over it on its curved web
    z, r = Z(88.3), 8.6*FT; c = ring_of(0, z, r, n=44); A.prism(c, QA-.12, QA, 'grey', top=False); A.prism(c, QA-.001, QA+.001, 'deck', bottom=False); g = D(50); shield(A, ring_of(0, z, r, pi+g/2, 3*pi-g/2, 44), QA-.3, QA+1.12, every=1.4)
    for x in (-1.5, 0, 1.5):
        n = 8; pts = [(w[0][1]+.05, QA-.12)]+[(w[0][1]-(r*.8)*math.cos(t), QA-.12-3.0*math.sin(t)) for t in [pi/2*k/n for k in range(n+1)]]; A.side([(a, b) for a, b in pts], .07, x, mat='grey')
    for i in range(9): a = pi+g/2+(i+.8)*(2*pi-g)/10; A.locker((r-.2)*math.sin(a), QA+.58, z-(r-.2)*math.cos(a), .62, .62, .2, math.atan2(-math.sin(a), math.cos(a)), 'grey')
    # its top: the sky lookouts' station standing out over its sides, the drum of her after director
    t2 = [(6.9, 85.75), (10.4, 84.6), (10.4, 82.6), (7.9, 81.9), (7.9, 77.1)]; deck_plate(A, M(t2), A2, .1); shields(A, M(t2), A2-.1, A2+1.36, holes=[(0, Z(86.0), 1.4)], every=1.3)
    for sg in (1, -1):
        for f in (84.4, 82.8): bracket(A, (sg*7.0*FT, Z(f)), (sg*10.2*FT, Z(f)), A2-.1, .9, .05)
        lookout(A, sg*7.9*FT, A2, Z(83.6), sg*2.0); lookout(A, sg*6.0*FT, A2, Z(80.4), sg*1.4); signal12(A, sg*6.2*FT, A2, Z(78.0), sg*1.2)
    pelorus(A, 0, A2, Z(78.9)); drum(A, 82.0, A2, DA, 4.6*FT); A.push(T(0, DA, Z(82.0)) @ RY(pi)); mk37(A, 0, 0, 0); A.pop()


# ---- her quarterdeck ----------------------------------------------------------------------------------------------------------
def quarterdeck(out):
    F = P('Quarterdeck'); out.append(F); lay = lambda x, z: MD(x, z)
    z = Z(127.4); v = MD(0, z); r = 7.2*FT; F.lathe([(1.25, -.1), (1.25, .17), (0, .17)], 0, v, z, 'y', 40, 'grey'); g = D(44); c = ring_of(0, z, r, pi+g/2, 3*pi-g/2, 40); F.wall(c, lambda a, b: MD(a, b)-.03, lambda a, b: v+1.12, .035); F.tube([(a, v+1.12, b) for a, b in c], .042, 5, 'grey'); F.tube([(a, MD(a, b)+.03, b) for a, b in c], .03, 4, 'grey')
    for i in range(10): a = pi+g/2+(i+.5)*(2*pi-g)/10; F.locker((r-.2)*math.sin(a), v+.58, z-(r-.2)*math.cos(a), .6, .62, .2, math.atan2(-math.sin(a), math.cos(a)), 'grey')
    for sg in (1, -1):
        x, z = sg*OE[3][0]*FT, Z(OE[3][1]); v = MD(x, z); oerlikon_seat(F, x, v, z); c = ring_of(x, z, 1.55, *((-pi/2+.6, 1.5*pi-.6) if sg > 0 else (pi/2+.6, 2.5*pi-.6)), 24); F.wall(c, lambda a, b: MD(a, b)-.03, lambda a, b: v+1.12, .035); F.tube([(a, v+1.12, b) for a, b in c], .042, 5, 'grey'); ready_box(F, sg*4.4*FT, MD(1.3, Z(122.4)), Z(122.4), 1.0, .75, .45, sg*pi/2)
        # her depth charges: a track either side of her stern, throwers and their racks along her quarter
        dc_track(F, sg*1.85, MD(1.85, Z(131.5))+.02, Z(130.6), 4.4, 8); [k_gun(F, sg*(ME(Z(f))-1.5), MD(4, Z(f)), Z(f), sg) for f in (113.4, 116.0, 118.6)]; [k_rack(F, sg*(ME(Z(f))-3.1), MD(2.6, Z(f)), Z(f), sg) for f in (113.4, 116.0, 118.6)]
        # rafts flat on their skids, nets, smoke generators, reels
        for f in (111.0,): F.push(T(sg*2.3, MD(2.3, Z(f))+.2, Z(f-.4))); raft_flat(F, 0, 0, 0, 1.5, 2.6, .17); F.pop()
        e, a = at_edge(109.6); netbasket(F, sg*(e-.72), MD(e-.7, Z(109.6)), Z(109.6), 2.6, .7, .66, -sg*a); F.cyl(.3, 1.4, sg*3.45, MD(3.45, Z(131.4))+.42, Z(130.9), 'z', 16, .06, 'grey'); [F.box(.7, .14, .14, sg*3.45, MD(3.4, Z(131.4))+.07, Z(130.9)+q, .02, 'grey') for q in (-.45, .45)]
        hatch(F, sg*1.9, MD(1.9, Z(118.0)), Z(118.0), .9, 1.25); vent_goose(F, sg*2.4, MD(2.4, Z(124.9)), Z(124.9), .8, .13, 0)
    for x, f, w, l in ((0, 113.6, 1.0, 1.4), (0, 121.0, .95, 1.3)): hatch(F, x, MD(x, Z(f)), Z(f), w, l)
    F.lathe([(a*.62, b*.84) for a, b in ((.82, -.03), (.82, .07), (.66, .12), (.56, .22), (.4, .34), (.36, .68), (.42, .92), (.6, 1.04), (.6, 1.16), (.48, 1.26), (0, 1.28))], 0, MD(0, Z(119.4)), Z(119.4), 'y', 26, 'grey'); hosereel(F, 0, MD(0, Z(116.4)), Z(116.4), 0, .46, .8); mushroom(F, 0, MD(0, Z(111.0)), Z(111.0), .34, .95)
    edge_lines(F, 130.6, 111.0, 1.6); o = [(ME(Z(f))-.12, Z(f)) for f in (130.6, 131.8, 132.8, 133.4)]; o = o+[(o[-1][0]*.5, o[-1][1])]
    for sg in (1, -1): lines_on(F, [(sg*a, b) for a, b in o[:4]], lambda x, z: MD(x, z)-.01, every=1.6)
    deck_gear(F, (112.0, 121.0, 130.2), (105.6, 120.0, 129.4), ((106.6, 16.0, .28, .8), (125.4, 13.0, .24, .7)))
    zz = Z(133.4); F.tube([(0, MD(0, zz), zz), (0, MD(0, zz)+4.6, zz-1.2)], .045, 8, 'grey'); F.lathe([(.08, 0), (.08, .08), (0, .12)], 0, MD(0, zz)+4.6, zz-1.2, 'y', 10, 'grey'); chock(F, 1.1, MD(1, zz), zz-.05, pi/2, 1.0, .4)


def rigging(out):
    w = P('Rigging'); out.append(w); yf, ym = y(112.3), y(101); zf, zm = Z(54.4)-.05*(yf-PT)+.24, Z(74.2)-.085*(ym-SL)-.24
    for q in (-1, 1):
        for x0, x1 in ((5.2, 3.3), (2.8, 1.8)):
            A, B = Vector((q*x0, yf, zf)), Vector((q*x1, ym, zm)); n = 14; w.tube([A+(B-A)*(i/n)-Vector((0, 4*.6*(i/n)*(1-i/n), 0)) for i in range(n+1)], .012, 4, 'rail')
            for t in (.05, .95): c = A+(B-A)*t-Vector((0, 4*.6*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.05, -.22), (.03, -.12), (.05, -.03), (.03, .05), (.05, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
        w.rod((q*.12, y(110), zf-.4), (q*2.0, PT+.1, Z(57.2)), .015, 4, 'rail') if False else None; w.rod((q*.12, y(108), Z(54.4)-.05*(y(108)-PT)), (q*10.0*FT, PT+.05, Z(51.9)), .015, 4, 'rail'); w.rod((q*.1, y(98), Z(74.2)-.085*(y(98)-SL)), (q*7.4*FT, A2+.05, Z(77.4)), .015, 4, 'rail')
        for t in (.36, .5, .64, .78): w.rod((q*6.7*t, yf-.06, zf), (q*lerp(4.4, 5.9, (t-.36)/.42)*.62, NB+1.0, Z(56.6)), .008, 3, 'rail')
    A, B = Vector((0, y(114), Z(54.4)-.05*(y(114)-PT)+.2)), Vector((0, MD(0, Z(1))+2.6, Z(-1.3))); w.tube([A+(B-A)*(i/16)-Vector((0, 4*1.6*(i/16)*(1-i/16), 0)) for i in range(17)], .012, 4, 'rail') if False else None
