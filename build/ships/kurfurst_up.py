"""Steel Currents: Naval Battles. KMS Grosser Kurfuerst's upperworks, traced off the owner's four pictures of her (2 Jan 2027): one camera each was solved for
them together off where her guns, masts and directors stand, and the places and heights below were read through them. The tall wedge of a house behind Bruno with two
round tiers and the conning tower on it; the smooth oval tower, her bridge across it with a broad front, a hard corner each side and a short slanted face abaft that; the
foretop on its swept wings; the long director; two funnels under slanted caps, lamps in scoops at their sides; the after house; the mainmast. Plain plate all through.
Outlines run up her port side. Metres: z from her middle, y from her waterline."""
from common import *
from usn_battleship import side
from bismarck import ov, arc_in
from scharnhorst_up import at_, body, deck_, plate_, rail_, sweep, oval_, stack, hoop, ladder, steps, ringbuoy, finder, solid, boom, launch, spot
P.port_mat = 'grey'

L1, LA, L2, L3 = 9.55, 12.2, 17.2, 19.3                   # her 12.8 cm deck, the after house's, the boats' and first tier's, the deck about her tower
ZT, F1, F2, ZM = 11.5, (-4.5, 2.9, 4.95), (-26.2, 2.75, 5.0), -33.4    # her tower's middle; each funnel's, half broad, half long; her mainmast's
S2_ = (1, -1); LAMPS = []; MD = None; GUNS = {}           # (kurfurst.py hands over her weather deck and her guns)
def grid(p, x, y, z, w, h, nx, ny, way=0):
    "a radar mattress: two open lattices of thin rod, one before the other"
    with p.at(T(x, y, z) @ RY(way)):
        for d in (0, .3): [p.rod((lerp(-w/2, w/2, i/nx), -h/2, d), (lerp(-w/2, w/2, i/nx), h/2, d), .028, 5, 'dark') for i in range(nx+1)]; [p.rod((-w/2, lerp(-h/2, h/2, i/ny), d), (w/2, lerp(-h/2, h/2, i/ny), d), .034, 5, 'dark') for i in range(ny+1)]
        [p.rod((a*w/2, b*h/2, 0), (a*w/2, b*h/2, .3), .03, 5, 'dark') for a in (-1, 0, 1) for b in (-1, 1)]
def arc(x, z, r, a0, a1, n=24): return [(x+r*math.sin(t), z+r*math.cos(t)) for t in [lerp(a0, a1, i/n) for i in range(n+1)]]
def both(q): return q+[(-x, z) for x, z in q[::-1]]       # an open run from her port side round to her starboard
def eye(p, x, y, z, w, r=.2): p.push(T(x, y, z) @ RY(w)); p.port(0, 0, 0, 'z+', r); p.pop()
def along(p, q, y, ts, r=.19):
    "scuttles along an outline, at shares of its length, both sides"
    L_ = [0.0]; [L_.append(L_[-1]+math.dist(a, b)) for a, b in zip(q, q[1:])]
    for t in ts:
        d = t*L_[-1]; i = max(0, next((i for i in range(len(q)-1) if L_[i+1] >= d), len(q)-2)); a, b = q[i], q[i+1]; k = (d-L_[i])/max(1e-6, L_[i+1]-L_[i]); x, z = lerp(a[0], b[0], k), lerp(a[1], b[1], k); n = (-(b[1]-a[1]), b[0]-a[0]); l = math.hypot(*n); n = (n[0]/l, n[1]/l)
        n = n if n[0] > 0 or (abs(n[0]) < 1e-3 and n[1] > 0) else (-n[0], -n[1]); [eye(p, s*(x+.01*n[0]), y, z+.01*n[1], math.atan2(s*n[0], n[1]), r) for s in S2_]
def louvre(p, s, x, y0, y1, z0, z1):
    "a grating let into her wall: a pale frame and its bars"
    p.cube(.05, y1-y0, abs(z1-z0), s*(x+.0), (y0+y1)/2, (z0+z1)/2, 'grey'); n = int((y1-y0)/.24); [p.cube(.09, .1, abs(z1-z0)-.1, s*(x+.03), lerp(y0, y1, (i+.5)/n), (z0+z1)/2, 'grey') for i in range(n)]; p.tube([(s*(x+.04), a, b) for a, b in ((y0, z0), (y1, z0), (y1, z1), (y0, z1))], .05, 6, 'grey', closed=True)
def box_(p, x, y, z, w, h, l): p.box(w, h, l, x, y+h/2, z, .05, 'grey')


# ---- the 12.8 cm's deck, the house under it ---------------------------------------------------------------------------------------------------
WELL = arc(15.2, -.9, 4.15, math.radians(338), math.radians(204), 30)            # hollowed round her forward 15 cm
D1O = [(7.3, 15.7), (14.1, 11.95), (14.75, 9.6), (14.75, 4.4)]+WELL+[(15.5, -7.4), (15.55, -14.6), (14.9, -19.4), (13.2, -23.8), (10.9, -27.0), (7.5, -27.4)]
D1W = [(7.3, 15.3), (13.7, 11.8), (14.35, 9.5), (14.35, 7.6), (10.6, 6.2), (10.1, 3.6), (9.9, 0), (10.1, -4.6), (10.6, -7.0), (10.6, -27.0)]
def deck_one(out):
    A = P('Superstructure_Deck'); out.append(A); A.crease = 30; on = MD; w = mirror(D1W); A.prism(w, lambda x, z: on(x, z)-.06, L1-.1, 'grey', bottom=False, top=False); A.tube(at_(w, lambda x, z: on(x, z)+.05), .05, 6, 'grey', closed=True); deck_(A, mirror(D1O), L1, .18); S12, S15 = GUNS['dp128'], GUNS['s15c28']
    along(A, [(7.3, 15.3), (13.7, 11.8)], 8.3, (.3, .62)); along(A, [(10.6, -7.0), (10.6, -27.0)], 8.3, (.06, .3, .55, .7, .92)); along(A, [(10.1, 3.6), (9.9, 0), (10.1, -4.6)], 8.3, (.2, .8))
    for s in S2_:
        for x, z in [(a, b) for a, b, *_ in S12[1:4]]:
            A.lathe([(2.05, 0), (2.05, .2), (1.95, .28), (0, .28)], s*x, L1, z, 'y', 52, 'grey'); A.lathe([(2.0, on(x, z)-.05), (2.0, L1-.9), (2.35, L1-.18)], s*x, 0, z, 'y', 48, 'grey')
        q = [(s*(x-.14), z) for x, z in D1O[1:-1]]; rail_(A, q, L1, 1.0, 1.7); [A.rod((s*15.1, on(15, z), z), (s*15.1, L1-.15, z), .07, 8, 'grey') for z in (-7.9, -11.0, -14.4)]; A.rod((s*14.4, on(14, -18.9), -18.9), (s*14.4, L1-.15, -18.9), .07, 8, 'grey')
        # the ladder laid along her forward gun's stand, the raft by the rail, the doors under the deck
        x, z = 11.6, 13.35; A.push(T(s*x, 7.55, z) @ RY(s*math.atan2(13.7-7.3, -(11.8-15.3))-s*pi/2)); [A.beam((-2.3, v, -.0), (2.3, v, -.0), .07, .07, 'grey') for v in (0, .42)]; [A.beam((e, 0, 0), (e, .42, 0), .05, .05, 'grey') for e in [lerp(-2.2, 2.2, i/12) for i in range(13)]]; A.pop()
        for i in range(3): A.box(1.5, .3, 2.5, s*13.2, L1+.2+.33*i, -24.0+4.5, .1, 'white')
        doors(A, (10.6, -7.0), (10.6, -27.0), on(10, -12)+.05, (.2, .44, .8), .74, 1.7) if s > 0 else None
        A.stairs((s*11.7, on(12, -3.2)+.0, 5.2), (s*11.7, L1, 7.6), .8) if False else None


# ---- the great house: a wedge before, two round tiers and her conning tower on it -----------------------------------------------------------------
NOSE = [(7.3, 25.1), (7.4, 26.2), (2.15, 34.15), (0, 34.2)]                                           # flat-faced: one hard corner each side of her front
CORE = [(2.2, -6.6), (4.2, -5.9), (5.9, -4.0), (6.9, -.6), (7.3, 5.0)]
CUT = [(7.3, 15.6), (6.4, 16.9), (5.35, 18.6), (5.0, 20.6), (5.35, 22.6), (6.4, 24.4)]                     # drawn in under it for her foremost 12.8 cm
def house(out):
    B = P('Bridge'); out.append(B); B.crease = 24; on = MD; lo = mirror(CORE+CUT+NOSE); up = mirror(CORE+NOSE); foot = lambda x, z: on(x, z)-.06
    B.prism(lo, foot, 11.45, 'grey', bottom=False, top=False); B.tube(at_(lo, lambda x, z: on(x, z)+.05), .05, 6, 'grey', closed=True); B.prism(up, 11.44, 17.0, 'grey', bottom=True, top=True)
    # its top slopes up from the wedge's edge to the first tier's foot
    zc, R = 24.3, 7.42; t1 = arc(0, zc, R, math.radians(76), 0, 30)
    top = both(t1[:-1]+[(0, zc+R)]); n = len(top); q = []
    for x, z in top: d = Vector((x, 0, z-zc)).normalized(); q.append(min((1.0+.02*i for i in range(120)), key=lambda k: abs(edge_out(x*k, zc+(z-zc)*k))))
    ring = [(x*k, 17.0, zc+(z-zc)*k) for (x, z), k in zip(top, q)]; B.add(ring+[(x, 17.5, z) for x, z in top], [(i+1, i, n+i, n+i+1) for i in range(n-1)], 'grey')
    along(B, NOSE[1:3], 15.6, (.14, .56, .88)); along(B, NOSE[1:3], 13.2, (.28, .6, .92)); along(B, NOSE[1:3], 9.9, (.1, .36, .62, .9)); along(B, CUT[::-1], 10.0, (.3, .5, .7), .15)
    for v in (10.9, 13.3, 15.9): B.tube(at_(both(NOSE), v), .022, 4, 'grey')
    along(B, [(7.3, 5.0), (7.3, 24.6)], 15.0, (.1, .3, .46, .62)); along(B, [(7.3, 5.0), (7.3, 24.6)], 12.9, (.2, .42, .5)); along(B, [(6.9, -.6), (7.3, 5.0)], 15.2, (.2, .5, .8)); along(B, [(6.9, -.6), (7.3, 5.0)], 11.8, (.1, .4, .7))
    for s in S2_:
        ladder(B, s*5.55, on(5, 31)+.3, 17.0, 31.0, 'x+' if s > 0 else 'x-') if False else None; a, b = NOSE[1], NOSE[2]; x, z, w_ = wallspot(a, b, .42); B.push(T(s*x, 0, z) @ RY(s*w_)); B.rungs(0, on(5, 31)+.3, 17.3, 0, 'z+', .5, .33, .12); B.pop()
        louvre(B, s, 7.32, 11.9, 14.3, 21.6, 18.2); louvre(B, s, 7.32, 12.0, 14.6, 16.2, 13.4); louvre(B, s, 7.32, 9.9, 11.9, 15.5, 13.4); louvre(B, s, 7.12, 11.9, 13.4, .6, 3.4)
        B.push(T(s*7.33, 10.5, 12.2)); B.cube(.12, 1.7, 1.5, 0, 0, 0, 'white'); B.cube(.16, 1.2, 1.0, 0, 0, 0, 'black'); [B.cube(.2, .08, 1.1, 0, e, 0, 'white') for e in (-.3, .05, .4)]; B.pop()
        B.lathe([(.2, 0), (.3, .12), (.3, .5), (.2, .62), (0, .62)], s*7.62, 15.6, 26.9, 'y', 18, 'grey'); B.beam((s*7.3, 15.9, 26.9), (s*7.6, 15.9, 26.9), .1, .1, 'grey')
    # the first tier: its deck, a round bulwark about it that comes aft along her side to the 5.5 cm's tub
    rim = [(7.35, 25.2), (7.42, 26.1)]+arc(0, zc, R+.08, math.radians(75), 0, 34); deck_(B, mirror([(2.2, -6.7), (4.25, -6.0), (6.0, -4.1), (7.0, -.6), (7.4, 5.0), (7.4, 25.2), (7.42, 26.1)]+arc(0, zc, R, math.radians(75), 0, 30)), L2, .2); plate_(B, both(rim), L2-.05, L2+1.35, th=.08)
    x5, z5 = GUNS['aa55'][1][:2]; sd = [(7.4, 9.0), (7.42, 8.0)]
    for s in S2_:
        tb = arc(x5, z5, 2.15, math.radians(-38), math.radians(212), 40); B.lathe([(0, L2-.62), (1.7, L2-.6), (2.08, L2-.42), (2.15, L2-.2), (2.15, L2-.02), (0, L2)], s*x5, 0, z5, 'y', 52, 'grey'); plate_(B, [(s*x, z) for x, z in tb], L2-.1, L2+1.15, th=.08); B.lathe([(1.35, 0), (1.35, .05), (0, .05)], s*x5, L2, z5, 'y', 36, 'grey')
        rail_(B, [(s*7.32, 25.0), (s*7.32, 16.8)], L2, 1.05, 1.0); plate_(B, [(s*7.45, 16.7), (s*7.45, z5+2.1)], L2-.05, L2+1.25, th=.08)
        # the sheet of plate that leans out over it, on its stays
        V = [(s*7.5, L2+1.25, 24.4), (s*7.5, L2+1.25, 16.4), (s*9.2, L2+.55, 16.4), (s*9.2, L2+.55, 24.4)]; B.add([(a, b, c) for a, b, c in V]+[(a, b-.07, c) for a, b, c in V], [(0, 1, 2, 3), (3, 2, 1, 0), (4, 5, 6, 7), (7, 6, 5, 4)], 'grey') if False else None
        b_ = [(s*7.5, 24.2), (s*8.5, 24.0), (s*8.5, 16.9), (s*7.5, 16.6)]; plate_(B, b_, L2-.05, L2+1.25, th=.07); B.prism(b_ if s > 0 else b_[::-1], L2+.1, L2+.22, 'grey'); [B.tube([(s*7.35, L2-2.6, z), (s*8.4, L2+.1, z)], .07, 8, 'grey') for z in (23.0, 18.0)]; B.tube([(s*8.4, L2, 23.3), (s*7.5, 12.6, 23.3)], .07, 8, 'grey'); B.tube([(s*7.5, 12.6, 23.3), (s*8.4, L2, 18.2)], .06, 8, 'grey'); [B.lathe([(.28, 0), (.34, .1), (.34, .5), (.28, .6), (0, .6)], s*8.6, L2+.4, 24.3, 'y', 18, 'grey')]
        for z in (29.6, 27.0, 22.8): a = 6.9 if z < 26 else math.sqrt(max(.1, 6.9**2-(z-zc)**2)); box_(B, s*a, L2, z, .5, .95, .5)
        along(B, arc(0, 24.4, 5.67, math.radians(84), 0, 60), L2+1.3, (.12, .3, .48, .66, .86)) if s > 0 else None
    # the second tier, drawn in, that runs aft round her tower as the deck of planking the directors and boats stand by
    C = [(5.55, 23.3), (5.64, 24.0)]+arc(0, 24.4, 5.66, math.radians(84), 0, 30); base = [(2.4, 3.2), (6.3, 3.2), (6.5, 8.0), (6.5, 14.0), (5.2, 18.6), (4.75, 20.4), (4.75, 23.25), (5.5, 23.3)]+C; body(B, mirror(base), L2-.02, L3-.08, lid=False); deck_(B, mirror(base), L3, .14, 'wood'); plate_(B, both([(4.75, 23.25)]+C), L3-.1, L3+1.1, th=.08)
    x3, z3 = GUNS['aa37d'][0][:2]
    for s in S2_:
        plate_(B, [(s*4.75, 23.2), (s*4.75, 20.4), (s*5.2, 18.6), (s*(x3+.1), z3+1.55)], L3-.1, L3+1.1, th=.08); tb = arc(x3, z3, 1.6, math.radians(-6), math.radians(196), 34); B.lathe([(0, L3-.42), (1.3, L3-.4), (1.55, L3-.28), (1.6, L3-.14), (1.6, L3-.02), (0, L3)], s*x3, 0, z3, 'y', 44, 'grey'); plate_(B, [(s*x, z) for x, z in tb], L3-.1, L3+1.05, th=.08); B.lathe([(.95, 0), (.95, .06), (0, .06)], s*x3, L3, z3, 'y', 32, 'grey')
        b_ = [(s*5.3, z3-2.3), (s*6.55, z3-2.0), (s*6.55, 7.0), (s*6.35, 3.3)]; plate_(B, b_, L3-.1, lambda x, z: L3+(1.9 if z > 12 else 1.15), th=.09); plate_(B, [(s*6.35, 3.3), (s*2.9, 3.3)], L3-.1, L3+1.1, th=.08)
        B.tube([(s*(x3+.3), L3-1.1, z3), (s*6.4, L2+.1, z3)], .09, 8, 'grey') if False else None; steps(B, (s*3.4, L3, 19.6), (s*2.2, L3+2.0, 19.9), .7) if False else None; box_(B, s*4.3, L3, 20.6, .6, .9, 1.0); box_(B, s*4.3, L3, 27.6, .5, .9, .5); box_(B, s*5.0, L3, 24.0, .45, .9, .45); box_(B, s*2.2, L3, 29.3, .5, .95, .5)
        along(B, [(6.5, 8.0), (6.5, 14.0)], L2+1.1, (.3, .75)) if s > 0 else None
    # her conning tower: a round front, straight sides, a flat roof with the pale wedge laid on it
    c = [(2.5, 20.1), (3.0, 20.5), (3.45, 22.0), (3.6, 25.2)]+arc(0, 25.3, 3.6, pi/2, 0, 26); m = mirror(c); y1 = 21.55; B.prism(m, L3-.01, y1, 'grey', bottom=False, top=False); k = lambda f, v: [(x*f, v, 25+(z-25)*f) for x, z in m]; B.loft([k(1, y1), k(.985, y1+.07), k(.5, y1+.1)], 'deck', caps=True); B.tube(k(1, y1-.02), .05, 7, 'grey', closed=True)
    w = [(1.9, 20.9), (2.9, 23.6), (2.6, 26.2), (1.2, 28.2), (0, 28.5)]; B.loft([[(x, y1+.06, z) for x, z in mirror(w)], [(x*.93, y1+.42, 24.4+(z-24.4)*.93) for x, z in mirror(w)]], 'grey', caps=True)
    for s in S2_: ladder(B, s*3.42, L3+.2, y1-.05, 22.4, 'x+' if s > 0 else 'x-'); [B.box(.5, .22, .42, s*x, y1+.17, z, .05, 'grey') for x, z in ((3.1, 25.8), (2.35, 27.6), (.9, 28.45))]; B.box(1.0, 1.9, 1.5, s*3.3, L3+.95, 20.2, .05, 'grey')
    # the finder on it: a square-shouldered drum, flat at its sides, a lug at each root
    z = 23.1; y = y1+.4; B.lathe([(1.55, 0), (1.55, .35), (1.45, .42), (1.45, .6)], 0, y, z, 'y', 52, 'grey'); o = [(1.0, z-1.75), (1.45, z-1.5), (1.62, z-1.1), (1.65, z+.9), (1.5, z+1.35), (1.05, z+1.68), (.5, z+1.8), (0, z+1.82)]; f = lambda v, e: [(x*e, v, z+(c-z)*e) for x, c in mirror(o)]; B.loft([f(y+.55, .96), f(y+.65, 1), f(y+2.5, 1), f(y+2.66, .95), f(y+2.7, .5)], 'grey', caps=True); finder(B, 0, y+1.55, z+.35, 5.3, .24, (1.0, 1.15, 1.2), 1.8, .42)
    B.rod((0, y+2.7, z-.4), (0, y+4.0, z-.4), .05, 7, 'grey'); [B.rod((e, y+2.7, z-.4+f_), (0, y+3.7, z-.4), .025, 5, 'grey') for e, f_ in ((-.5, .3), (.5, .3), (0, -.6))]; B.lathe([(.1, 0), (.14, .1), (.1, .25), (0, .3)], 0, y+3.9, z-.4, 'y', 12, 'grey')
    for s in S2_: [B.tube([(s*a, y+v, z+.35) for a, v in ((3.2, 1.9), (5.3, 1.9), (5.3, .95), (3.2, .95))], .03, 5, 'rail')]
def edge_out(x, z):
    "how far a place lies outside her wedge (negative within)"
    q = [(7.4, 24.0)]+NOSE[1:-1]+[(0, 34.18)]; x = abs(x); best = -1e9
    for a, b in zip(q, q[1:]): n = (b[1]-a[1], -(b[0]-a[0])); l = math.hypot(*n); best = max(best, ((x-a[0])*n[0]+(z-a[1])*n[1])/l)
    return best


# ---- her tower and her bridge -----------------------------------------------------------------------------------------------------------------------------
def pill(r, za, zf, n=26): return mirror([(x, z) for x, z in arc(0, za, r, pi, pi/2, n)][:-1]+arc(0, zf, r, pi/2, 0, n)) if False else [(x, z) for x, z in arc(0, zf, r, -pi/2, pi/2, 2*n)]+[(x, z) for x, z in arc(0, za, r, pi/2, 3*pi/2, 2*n)]
FRONT = [(5.4, 15.75), (3.95, 17.0), (3.8, 17.06), (2.6, 17.24), (1.3, 17.37), (0, 17.42)]                   # her bridge: a broad front scarcely bowed, its corner, the short slanted face
def tower_(out):
    B = P('Tower'); out.append(B); B.crease = 26; R = 3.52; za, zf = 9.85, 13.1; lo = pill(R, za, zf); B.prism(lo, L3-.02, 29.0, 'grey', bottom=False, top=False); B.tube(at_(lo, L3+.05), .05, 6, 'grey', closed=True)
    for s in S2_:
        for v, z in ((23.4, 12.6), (23.2, 10.2), (21.2, 13.8), (20.9, 11.8), (20.9, 11.0), (21.1, 9.6)): eye(B, s*(R+.01), v, z, s*pi/2, .17)
        B.door(s*(R+.01), L3+.1, 10.4, 'x+' if s > 0 else 'x-', .74, 1.75); ladder(B, s*R, L3+2.3, 24.2, 8.9+.2, 'x+' if s > 0 else 'x-'); steps(B, (s*4.4, L3, 16.6), (s*3.75, L3+2.4, 14.6), .65)
    ladder(B, .9, L3+.4, 24.3, za-R*.965, 'z-')
    # the bridge itself: one wall up to the rim of the lamp's stage over it, its windows let in deep
    Y0, Y1, YT = 24.85, 26.2, 29.95; wall = FRONT; w = both(wall); cap = mirror([(3.3, 12.4), (5.4, 15.75)]+wall[1:])
    def fz(x): x = abs(x); return next(lerp(a[1], b[1], (a[0]-x)/(a[0]-b[0])) for a, b in zip(wall[1:], wall[2:]) if b[0] <= x <= a[0])
    B.prism(mirror([(3.2, 12.4), (5.4, 15.75)]+wall[1:]), Y0, YT-1.05, 'grey', bottom=False, top=True); hem = lambda f, v: [(x*f, v, 13.6+(z-13.6)*f) for x, z in mirror([(3.2, 12.4), (5.4, 15.75)]+wall[1:])]; B.loft([hem(.9, Y0-.42), hem(.97, Y0-.2), hem(1, Y0)], 'grey', caps=True)
    plate_(B, w, YT-1.1, YT, th=.09); B.tube(at_(w, 28.55), .025, 5, 'grey')
    def light(x, z, way, W, h=1.42):
        "one of her windows: a tall dark slot in the plate, a thin rim round it"
        with B.at(T(x, 27.05, z) @ RY(way)): B.cube(W, h, .05, 0, 0, .0, 'black'); B.tube([(a*W/2, b*h/2, .02) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .03, 6, 'grey', closed=True)
    for i in range(11): x = (i-5)*.68; light(x, fz(x)+.02, math.atan2(fz(abs(x)-.05)-fz(abs(x)+.05), .1)*(1 if x > 0 else -1) if x else 0, .36)
    a, b = wall[1], wall[0]; way = math.atan2(a[1]-b[1], b[0]-a[0])
    for s in S2_:
        for t in (.14, .36, .6, .85): light(s*(lerp(a[0], b[0], t)+.02*math.sin(way)), lerp(a[1], b[1], t)+.02*math.cos(way), s*way, .3 if t < .5 else .4)
        # the walk outside the slanted face, its bulwark carried from her front corner out to the round stand of the covered lookout
        px, pz, pr = 5.35, 12.75, 1.4; g = [(3.9, 17.02), (5.75, 15.6)]+arc(px, pz, pr, math.radians(62), math.radians(186), 26)+[(3.3, 10.6)]; fl = [(3.3, 10.6), (3.3, 16.8)]+g[:-1]; q = [(s*x, z) for x, z in fl]; B.prism(q if s < 0 else q[::-1], Y0-.1, Y0+.02, 'deck'); k = lambda f, v: [(s*(4.0+(x-4.0)*f), v, 13.6+(z-13.6)*f) for x, z in fl]; B.loft([k(.7, Y0-.55), k(.95, Y0-.3), k(1, Y0-.08)], 'grey', caps=True); plate_(B, [(s*x, z) for x, z in g], Y0-.1, Y1, th=.09)
        q = arc(px, pz, pr-.05, 0, 2*pi, 36)[:-1]; q = [(s*x, z) for x, z in q]; B.prism(q, Y0, Y1-.1, 'grey', bottom=False); h = [(pz-1.0, Y1-.1), (pz-1.02, Y1+.55), (pz-.85, Y1+.95), (pz-.5, Y1+1.12), (pz+.5, Y1+1.12), (pz+.85, Y1+.95), (pz+1.02, Y1+.55), (pz+1.0, Y1-.1)]
        B.side(h, 1.5, s*px, mat='grey'); [B.side([(pz+(a_-pz)*1.03, Y1+(b_-Y1)*1.03) for a_, b_ in h], .09, s*px+e, mat='grey') for e in (-.72, -.1, .55)]; B.cube(.06, .42, .5, s*(px+.76), Y1+.45, pz+.05, 'black'); [B.cube(.42, .36, .06, s*px-.0+e, Y1+.45, pz+1.03, 'black') for e in (-.38, .38)]; box_(B, s*(px-.2), Y1-.1, pz-1.55, .35, .8, .35) if False else None
        ringbuoy(B, s*3.55, 23.0, 11.6, 'x') if False else None
    # the block behind it, and the gallery that runs aft round her tower
    mid = [(2.0, 6.9), (2.75, 7.6), (3.2, 8.9), (3.55, 10.2), (3.55, 15.0)]; m = mirror([(0, 6.55)]+mid+[(0, 15.0)]); B.prism(m, 24.4, YT-.1, 'grey', bottom=True, top=True); B.tube(at_(m, YT-.1), .06, 7, 'grey', closed=True); ladder(B, 1.3, 26.6, YT-.2, 6.75, 'z-')
    for s in S2_: eye(B, s*3.56, 27.7, 12.0, s*pi/2, .17); eye(B, s*3.56, 26.9, 10.6, s*pi/2, .17); B.door(s*3.56, 25.0, 10.9+.9, 'x+' if s > 0 else 'x-', .7, 1.7)
    g = [(3.5, 10.8), (4.35, 10.2), (4.7, 7.6), (3.9, 4.6), (2.4, 3.4), (0, 3.2)]; deck_(B, mirror([(0, 3.2)]+g[:-1][::-1]), 25.35, .14); plate_(B, both(g), 25.2, 26.5, th=.09); [B.tube([(s*2.4, 23.3, 6.9), (s*3.3, 25.2, 4.4)], .07, 8, 'grey') for s in S2_]
    # the lamp's stage over her bridge, the 3.7 cm's round tubs at its sides
    deck_(B, mirror([(3.2, 12.4), (5.3, 15.75), (3.85, 16.95), (0, 17.35)]), YT-1.02, .1); x3, z3 = GUNS['aa37d'][1][:2]; fl = GUNS['aa37d'][1][2]; zl = 16.35; B.lathe([(0, 29.0), (1.0, 29.0), (1.05, 29.1), (1.05, 29.6), (0, 29.6)], 0, 0, zl, 'y', 36, 'grey'); LAMPS.append((0, 29.6, zl))
    for s in S2_:
        tb = arc(x3, z3, 1.62, 0, 2*pi, 48)[:-1]; B.lathe([(0, fl-.3), (1.4, fl-.28), (1.57, fl-.2), (1.62, fl-.08), (1.62, fl), (0, fl)], s*x3, 0, z3, 'y', 48, 'grey'); plate_(B, [(s*x, z) for x, z in tb], fl-.1, fl+.88, True, .08); B.lathe([(.95, 0), (.95, .06), (0, .06)], s*x3, fl, z3, 'y', 32, 'grey')
    # the trunk over it, drawn in a little, up to her foretop
    up = pill(3.25, 11.15, 12.15); B.prism(up, YT-.12, 32.6, 'grey', bottom=False, top=False); B.tube(at_(up, YT-.05), .05, 6, 'grey', closed=True); B.tube(at_(up, 31.3), .022, 4, 'grey', closed=True)
    for s in S2_:
        for a, v in ((.5, 31.6), (.95, 30.9), (1.9, 31.9)): eye(B, s*3.26*math.sin(a), v, (12.15 if a < pi/2 else 11.15)+3.26*math.cos(a), s*a, .17)
        steps(B, (s*3.75, YT-.1, 12.9), (s*3.45, 32.4, 10.6), .6); ladder(B, s*.9, YT+.1, 32.3, 11.15-3.14, 'z-') if s > 0 else None
    # her foretop: a deep plain band, round before, its wings swept out and aft
    G = [(5.1, 7.8), (5.1, 9.2), (4.1, 11.3), (3.75, 13.2)]+arc(0, 13.55, 3.72, math.radians(88), 0, 26); m = mirror([(0, 7.8)]+G); k = lambda f, v: [(x*f, v, 11.4+(z-11.4)*f) for x, z in m]; B.loft([k(.86, 32.3), k(.95, 32.36), k(.99, 32.5), k(1, 32.75), k(1.005, 33.75), k(1.02, 33.8), k(1.02, 33.92), k(.985, 33.92), k(.98, 32.95)], 'grey', caps=False); B.add(k(.86, 32.3), [tuple(range(len(m)))[::-1]], 'grey'); deck_(B, [(x*.985, 11.4+(z-11.4)*.985) for x, z in m], 33.0, .1); B.tube(k(1.015, 33.9), .055, 6, 'dark', closed=True)
    hs = pill(3.3, 11.45, 12.1); B.prism(hs, 32.95, 35.05, 'grey', bottom=False, top=False); B.loft([at_(hs, 35.05), [(x*.985, 35.15, 11.8+(z-11.8)*.985) for x, z in hs], [(x*.5, 35.2, 11.8+(z-11.8)*.5) for x, z in hs]], 'deck', caps=True); B.tube(at_(hs, 35.04), .05, 6, 'grey', closed=True); ladder(B, .6, 33.2, 35.0, 11.45-3.24, 'z-')
    for s in S2_:
        eye(B, s*3.31*math.sin(.7), 34.2, 12.1+3.31*math.cos(.7), s*.7, .17); [box_(B, s*x, 33.0, z, .6, 1.15, .6) for x, z in ((4.45, 8.6), (4.1, 10.6), (2.2, 16.0))]; [B.box(.5, .9, .45, s*x, 33.25, z, .05, 'grey') for x, z in ((5.28, 8.5),)]; B.rod((s*2.6, 33.7, 16.2), (s*3.6, 34.3, 20.0), .07, 8, 'grey') if s < 0 else None
        B.lathe([(.3, 0), (.26, .5), (.34, .55), (.3, .75), (0, .78)], s*2.3, 35.15, 12.6, 'y', 16, 'grey'); box_(B, s*1.5, 35.1, 14.0, .4, .5, .4); [B.beam((s*x, 32.34, 13.6), (s*x*.8, 31.7, 13.2), .07, .1, 'grey') for x in (3.4,)]
    for a in (-.55, -.18, .18, .55): B.push(T(0, 0, 13.0) @ RY(a)); B.side([(2.3, 31.85), (2.3, 32.36), (3.55, 32.36)], .06, 0, mat='grey'); B.pop()
    director(B, 0, 35.15, 9.9)
    # the pole foremast, raked, on its seat at the back of the block
    a, b = Vector((0, 27.6, 5.2)), Vector((0, 45.2, -1.7)); d = (b-a).normalized(); at = lambda y: a+(b-a)*((y-a.y)/(b.y-a.y)); n = 14; B.loft([[tuple(at(lerp(27.0, 45.2, i/n))+Vector((lerp(.26, .13, i/n)*math.cos(t), 0, lerp(.26, .13, i/n)*math.sin(t)))) for t in [-2*pi*j/18 for j in range(18)]] for i in range(n+1)], 'grey', caps=True); B.lathe([(.5, 0), (.5, .4), (.36, .6), (0, .6)], 0, 26.5-1.1, 5.9, 'y', 22, 'grey'); B.box(1.1, 1.1, .8, 0, 27.0, 5.9, .06, 'grey')
    for v, w_, r in ((33.8, 2.15, .09), (39.1, 2.3, .09), (43.2, 1.6, .06)):
        c = at(v); B.tube([(-w_, v, c.z-.18), (w_, v, c.z-.18)], r, 9, 'grey'); [B.rod((s*w_*.97, v, c.z-.18), (s*w_*.86, v-.75, c.z-.18), .022, 5, 'rail') for s in S2_]; B.rod((-w_*.86, v-.75, c.z-.18), (w_*.86, v-.75, c.z-.18), .022, 5, 'rail')
    for e in (-.17, .17): B.tube([tuple(at(v)+Vector((e, 0, -.34))) for v in (30.0, 44.6)], .022, 5, 'rail')
    for i in range(44): c = at(30.1+.33*i)+Vector((0, 0, -.34)); B.rod((c.x-.17, c.y, c.z), (c.x+.17, c.y, c.z), .018, 4, 'rail')
def director(B, x, y, z):
    "her main director: a neck, the long body of the finder tapered to its arms, a square tower on it with the round hood on that, the radar's mattresses before"
    B.lathe([(1.62, 0), (1.62, .5), (1.75, .9), (1.75, 1.0)], x, y-.1, z, 'y', 52, 'grey'); s_ = [(1.55, -1.6, 1.6), (2.0, -1.55, 1.55), (4.0, -1.0, 1.0), (4.95, -.55, .55)]; R = []
    for a, lo, hi in [(-q[0], q[1], q[2]) for q in s_[::-1]]+s_:
        h0, h1 = (y+.85, y+2.75) if abs(a) < 2.1 else ((y+1.1, y+2.55) if abs(a) < 4.5 else (y+1.4, y+2.35)); R.append([(x+a, h0, z+lo*.8), (x+a, h0+.35, z+lo), (x+a, h1-.2, z+lo), (x+a, h1, z+lo*.8), (x+a, h1, z+hi*.8), (x+a, h1-.2, z+hi), (x+a, h0+.35, z+hi), (x+a, h0, z+hi*.8)])
    B.loft(R[::-1], 'grey', caps=True)
    for s in S2_: B.lathe([(.5, 0), (.34, .25), (.34, 2.3), (.4, 2.35), (.4, 2.7), (.3, 2.78), (0, 2.78)], x+s*4.8, y+1.9, z, 'x' if s > 0 else '-x', 24, 'grey'); [B.lathe([(.2, 0), (.2, .07), (.13, .08), (0, .08)], x+s*a, y+1.75, z+f, 'z', 16, 'dark') for a, f in ((2.5, 1.38), (3.1, 1.22), (3.7, 1.07))]; B.tube([(x+s*a, y+v, z) for a, v in ((4.9, 2.55), (7.6, 2.5), (7.6, 1.15), (4.9, 1.15))], .03, 5, 'rail'); B.rod((x+s*6.2, y+1.6, z), (x+s*6.0, y+1.15, z), .025, 5, 'rail')
    for s in S2_: [B.lathe([(.2, 0), (.2, .07), (.13, .08), (0, .08)], x+s*a, y+1.75, z-f, '-z', 16, 'dark') for a, f in ((2.5, 1.38), (3.1, 1.22), (3.7, 1.07))]
    o = lambda k, v: [(x+a*k, v, z+b*k) for a, b in ((1.5, -1.7), (1.5, 1.35), (1.1, 1.75), (-1.1, 1.75), (-1.5, 1.35), (-1.5, -1.7))]; B.loft([o(1.08, y+2.6), o(1.08, y+3.05), o(1, y+3.1), o(.94, y+4.95), o(.9, y+5.03)], 'grey', caps=True); B.lathe([(1.02, 0), (1.0, 1.0), (1.1, 1.02), (1.1, 1.12), (0, 1.12)], x, y+5.0, z-.2, 'y', 44, 'grey'); [B.beam((x+1.0*math.sin(t), y+6.1, z-.2+1.0*math.cos(t)), (x+1.0*math.sin(t), y+6.72, z-.2+1.0*math.cos(t)), .14, .14, 'grey') for t in [2*pi*i/7+.2 for i in range(7)]]; B.lathe([(1.08, 0), (1.12, .05), (1.0, .2), (.3, .42), (0, .44)], x, y+6.7, z-.2, 'y', 40, 'grey')
    grid(B, x, y+4.35, z+2.25, 4.3, 2.0, 9, 5); grid(B, x, y+2.35, z+2.05, 3.5, 1.7, 9, 3); [B.beam((x+s*.9, v, z+1.6), (x+s*.9, v, z+2.2), .1, .12, 'grey') for s in S2_ for v in (y+3.7, y+4.7, y+2.7)]
    for s in S2_: grid(B, x+s*1.5, y+4.0, z-.2, .95, 1.1, 3, 3, s*pi/2)
    grid(B, x, y+3.95, z-1.72, 1.0, 1.1, 3, 3, pi); B.rod((x, y+7.1, z-.1), (x, y+7.35, z-.1), .04, 6, 'grey'); [B.beam((x-.4, y+v, z), (x+.4, y+v, z), .045, .045, 'dark') for v in (7.35, 7.65, 7.95, 8.2)]; [B.beam((x+e, y+7.35, z), (x+e, y+8.2, z), .045, .045, 'dark') for e in (-.4, 0, .4)]


# ---- her directors on their stalks, the boats and cranes ----------------------------------------------------------------------------------------------
def dome(p, x, y0, yt, z):
    "a smooth round head on a plain stalk, a wide shallow dish held out from it"
    s = 1 if x > 0 else -1; p.lathe([(1.72, y0), (1.72, y0+.12), (1.6, y0+.25), (1.55, yt-3.3), (1.62, yt-3.0), (1.88, yt-2.68), (2.0, yt-2.58), (2.04, yt-2.4), (2.05, yt-1.9), (1.98, yt-1.35), (1.78, yt-.85), (1.42, yt-.42), (.95, yt-.15), (.45, yt-.03), (0, yt)], x, 0, z, 'y', 60, 'grey'); p.tube([(x+2.03*math.sin(2*pi*k/52), yt-2.5, z+2.03*math.cos(2*pi*k/52)) for k in range(52)], .06, 7, 'grey', closed=True)
    for e in (1, -1): p.lathe([(.27, 0), (.27, .75), (.31, .78), (.31, 1.05), (0, 1.05)], x+e*1.0, yt-.95, z+.6, 'z', 20, 'grey'); p.lathe([(.27, 0), (.27, .75), (.31, .78), (.31, 1.05), (0, 1.05)], x+e*1.0, yt-.95, z-.6, '-z', 20, 'grey')
    p.box(.9, .95, .9, x+s*1.85, yt-1.3, z, .08, 'grey'); R, c = 1.5, .45; q = [(R*math.sin(t), c*(1-math.cos(t))/(1-math.cos(1.0))*1.0) for t in [1.0*i/9 for i in range(10)]]; f = R/math.sin(1.0)/R; n = [(r*f, h) for r, h in q]; X = x+s*2.35; p.lathe(n+[(R+.03, c+.03), (R-.05, c+.05)]+[(r*.97, h+.06) for r, h in n[:-1][::-1]], X, yt-1.3, z, 'x' if s > 0 else '-x', 48, 'grey'); p.rod((X+s*.1, yt-1.3, z), (X+s*.75, yt-1.3, z), .045, 7, 'grey'); p.beam((X+s*.7, yt-1.3, z-.3), (X+s*.7, yt-1.3, z+.3), .05, .05, 'grey'); p.rungs(x, y0+.3, yt-3.2, z-1.57, 'z-', .42, .33, .12)
def boats(out):
    A = P('Boats'); out.append(A); A.crease = 32; on = MD
    def bed(x, y, z, w, e): [(A.beam((x-w, y-.12, z+f), (x+w, y-.12, z+f), .2, .22, 'grey'), [A.side([(z+f-.1, y-.05), (z+f+.1, y-.05), (z+f+.08, y+.75), (z+f-.08, y+.75)], .12, x+g*w*.72, mat='grey') for g in (-1, 1)]) for f in (-e, e)]
    for s in S2_:
        dome(A, s*6.5, L2, 23.85, 5.0); dome(A, s*6.15, LA, 21.7, -27.4)
        launch(A, s*7.5, 18.05, -2.9, 9.8, 2.6, 1.55); bed(s*7.5, 18.1, -2.9, 1.25, 2.6); launch(A, s*4.75, 18.25, -4.6, 8.6, 2.2, 1.4) if False else None; A.rod((s*6.6, L2, -.3), (s*6.6, 18.0, -.3), .08, 8, 'grey'); [A.tube([(s*(6.6 if f > 0 else 3.6), 15.4, -2.9+f), (s*8.6, 17.95, -2.9+f)], .1, 8, 'grey') for f in (-2.6, 2.6)]; A.beam((s*2.8, 17.98, -5.5), (s*8.7, 17.98, -5.5), .2, .2, 'grey')
        launch(A, s*8.95, 12.25, .7, 10.0, 2.7, 1.6); bed(s*8.95, 12.3, .7, 1.3, 2.9); [(A.tube([(s*7.1, 10.6, .7+f), (s*9.9, 12.15, .7+f)], .09, 8, 'grey'), A.rod((s*9.9, L1, .7+f) if f > 0 else (s*9.6, L1, .7+f), (s*9.9, 12.1, .7+f), .08, 8, 'grey')) for f in (-2.9, 2.9)]
        launch(A, s*6.2, 10.35, -20.2, 8.4, 2.5, 1.5); bed(s*6.2, 10.4, -20.2, 1.15, 2.2); [A.rod((s*(6.2+q), L1, -20.2+f), (s*(6.2+q), 10.3, -20.2+f), .08, 8, 'grey') for f in (-2.2, 2.2) for q in (-.9, .9)]
        A.whaleboat(s*3.0, L1+.75, -14.4, 6.6, 1.9, .9, yaw=0, cover=False, mat='wood'); [A.side([(-14.4+e-.1, L1), (-14.4+e+.1, L1), (-14.4+e+.08, L1+.9), (-14.4+e-.08, L1+.9)], 1.5, s*3.0, mat='grey') for e in (-1.9, 1.9)]
        # her pulling boats in pairs along the deck's edge
        for z in (-20.3, -10.4): x = 17.1; v = on(x, z); A.whaleboat(s*x, v+.85, z, 8.8, 2.2, 1.05, yaw=0, cover=False, gripes=(-2.6, 2.6), mat='white'); [A.side([(z+e-.1, v), (z+e+.1, v), (z+e+.08, v+1.0), (z+e-.08, v+1.0)], 1.7, s*x, mat='grey') for e in (-2.5, 2.5)]
def cranes(out):
    C = P('Cranes'); out.append(C); C.crease = 30
    for s in S2_:
        x, z = 7.7, -13.3; C.lathe([(1.35, L1), (1.35, L1+.35), (1.2, L1+.45), (1.2, L1+.75), (0, L1+.75)], s*x, 0, z, 'y', 40, 'grey'); C.box(1.9, 1.5, 2.1, s*x, L1+1.45, z-.15, .08, 'grey'); [C.lathe([(.5, 0), (.5, .3), (.36, .32), (.36, .5), (0, .5)], s*x+e*.95, L1+1.5, z-.3, 'x' if e > 0 else '-x', 22, 'grey') for e in (-1, 1)]
        t = Vector((s*x, L1+4.3, z-2.1)); [C.beam((s*x+e*.75, L1+2.1, z+f), (t.x+e*.35, t.y, t.z+.2), .17, .2, 'grey') for e in (-1, 1) for f in (-1.0, .7)]; C.beam((t.x-.5, t.y, t.z+.2), (t.x+.5, t.y, t.z+.2), .2, .22, 'grey'); [C.lathe([(.38, -.08), (.38, .08), (0, .08)], t.x+e, t.y+.1, t.z+.2, 'x', 20, 'grey') for e in (-.2, .2)]
        pts = [Vector((s*x, L1+2.2, z+.8)), Vector((s*8.3, 13.9, -6.4)), Vector((s*9.5, 15.9, 1.6)), Vector((s*9.9, 16.45, 5.9))]; boom(C, pts, (.36, .42, .32, .2), .72, 3.2); C.lathe([(.42, -.1), (.42, .1), (0, .1)], s*9.9, 16.3, 6.2, 'x', 22, 'grey'); [C.tube([tuple(t+Vector((e, .2, 0))), (s*9.8+e, 16.75, 5.4)], .028, 5, 'rail') for e in (-.12, .12)]


# ---- her funnels, and the lamps and light guns in the scoops at their sides --------------------------------------------------------------------------------
def scoop(p, s, x, y, z, r, turn, hood=True):
    "a deep round bowl with its rim at y; over it half a shell, open outboard, that grows out of the funnel"
    n = 12; p.lathe([(0, y-1.02*r-.12)]+[(r*math.sin(t)**.85, y-.12-(1.02*r)*math.cos(t)) for t in [pi/2*(i+.5)/n for i in range(n)]]+[(r, y-.1), (r+.05, y), (r-.05, y+.02), (r-.1, y-.05), (r-.12, y-.75), (0, y-.75)], s*x, 0, z, 'y', 52, 'grey')
    if hood:
        h = r*.98; q = [(h*math.sin(t), -h*1.12*math.cos(t)) for t in [pi/2*i/12 for i in range(1, 13)]]; p.push(T(s*(x-.42*r), y+.5, z) @ RY(s*turn)); p.lathe([(.01, -h*1.12)]+q+[(h+.05, .08), (h-.03, .1)]+[(a-.07 if a > .1 else .01, b+.03) for a, b in q[::-1]]+[(.01, -h*1.12+.07)], 0, 0, 0, 'x' if s > 0 else '-x', 48, 'grey'); p.pop()
def smokes(A, F, y0, yl, yc0, yc1, skirt):
    "one of them: a plain oval trunk, its foot spread on the deck; a pale lip, the row of short vents on that, and the slanted cap inside them under its grating"
    z, a, b = F; n = 84; sq = .12; stack(A, [(y0, a*(1+skirt*.12), b*(1+skirt), b*skirt*.4)]+[(y0+v, a*(1+skirt*.12*k), b*(1+skirt*k), b*skirt*.4*k) for v, k in ((.8, .72), (1.8, .42), (3.0, .16), (4.4, 0))]+[(yl-.55, a, b, 0)], z, sq=sq, n=n, caps=False); [hoop(A, a+.01, b+.01, z, v, .03, sq) for v in (lerp(y0, yl, .42), lerp(y0, yl, .7))]
    stack(A, [(yl-.6, a, b, 0), (yl-.42, a+.12, b+.12, 0), (yl-.25, a+.3, b+.34, 0), (yl, a+.38, b+.42, 0), (yl+.1, a+.34, b+.38, 0), (yl+.14, a-.7, b-.9, 0)], z, sq=sq, n=n, caps=False); hoop(A, a+.37, b+.41, z, yl+.04, .05, sq)
    o = oval_(a+.02, b+.02, z, sq, 44)
    for i, (x, c) in enumerate(o): d = math.atan2(x/a**2, (c-z)/b**2); A.push(T(x, yl+.1, c) @ RY(d)); A.box(.3, .66, .26, 0, .3, -.1, .03, 'dark'); A.pop()
    stack(A, [(yl+.1, a-.22, b-.24, 0), (yl+.5, a-.22, b-.24, 0), (yl+.56, a-.4, b-.4, 0)], z, 'dark', sq=sq, n=n, caps=False)
    ca, cb, zc = a-.5, b-.72, z-.15; top = lambda c: lerp(yc1, yc0, (c-(zc-cb))/(2*cb)); q = oval_(ca, cb, zc, sq, n); i_ = oval_(ca-.1, cb-.1, zc, sq, n); A.loft([at_(q, yl+.12), [(x, top(c), c) for x, c in q], [(x, top(c)+.02, c) for x, c in i_], at_(i_, yl-.4)], 'dark', caps=False); A.tube([(x, top(c), c) for x, c in q], .07, 7, 'dark', closed=True); A.tube([(x, lerp(yl+.5, top(c), .55), c) for x, c in oval_(ca+.01, cb+.01, zc, sq, n)], .03, 5, 'dark', closed=True); A.add([(x, top(c)-.3, c) for x, c in i_], [tuple(range(len(i_)))], 'black')
    for k in range(1, 30): c = lerp(zc-cb, zc+cb, k/30); w = ca*max(0, 1-abs((c-zc)/cb)**2.2)**.5-.03; A.beam((-w, top(c)-.03, c), (w, top(c)-.03, c), .05, .09, 'dark')
    for x in (-1.3, -.45, .45, 1.3): h = cb*max(0, 1-abs(x/ca)**2.2)**.5-.05; A.beam((x, top(zc-h)-.05, zc-h), (x, top(zc+h)-.05, zc+h), .07, .1, 'dark')
def funnels(out):
    A = P('Funnel_Fore'); out.append(A); A.crease = 34; z, a, b = F1; smokes(A, F1, L1-.02, 25.85, 28.55, 27.05, .05); ladder(A, .7, L1+.4, 25.2, z-b-.02, 'z-'); sg = GUNS['aa37d'][2]; qd = GUNS['aa20q'][0]
    for s in S2_:
        scoop(A, s, 4.15, 21.8, -2.3, 1.75, -.25); LAMPS.append((s*4.3, 21.06, -2.3)); x, z_ = sg[0], sg[1]; scoop(A, s, x, 21.7, z_, 1.65, .1); A.lathe([(.9, 0), (.9, .06), (0, .06)], s*x, 20.93, z_, 'y', 32, 'grey')
        x, z_ = qd[0], qd[1]; f = qd[2]; A.lathe([(0, f-.62), (1.1, f-.58), (1.5, f-.34), (1.62, f-.1), (1.62, f), (0, f)], s*x, 0, z_, 'y', 44, 'grey'); plate_(A, [(s*(x+c), z_+d) for c, d in arc(0, 0, 1.62, 0, 2*pi, 44)[:-1]], f-.1, f+1.0, True, .08); A.lathe([(.9, 0), (.9, .06), (0, .06)], s*x, f, z_, 'y', 32, 'grey')
        A.prism(side([(.6, -9.2), (x+.2, -9.6), (x+1.2, z_+.4), (x-.6, z_-.9), (.6, z_-.6)], s), f-.35, f-.02, 'grey'); solid(A, [(s*1.2, f-.3, -9.2), (s*3.6, f-.3, -9.6), (s*3.8, f-.3, -12.2), (s*1.6, f-.3, -12.9), (s*1.4, f-3.2, -9.3), (s*2.0, f-3.2, -9.2)], [(0, 1, 2, 3), (0, 1, 5, 4), (1, 2, 5), (2, 3, 4, 5), (3, 0, 4)])
        for c, v in ((-.6, 23.4), (-5.6, 19.2), (-7.2, 15.2)): X, c_, w_ = spot(a, b, z, .12, (c-z)/b); eye(A, s*X, v, c_, s*w_, .14)
        ladder(A, s*(a-.0), 15.0 if False else L2+.3, 25.0, -4.9, 'x+' if s > 0 else 'x-'); louvre(A, s, a-.14, 12.4, 14.4, -6.3, -7.6) if False else None
    A.box(1.5, 1.3, .7, 0, 24.2, z-b-.3, .05, 'grey'); plate_(A, both([(1.0, -12.9), (0, -13.0)]), 20.8, 21.9, th=.08)
    A = P('Funnel_After'); out.append(A); A.crease = 34; z, a, b = F2; smokes(A, F2, L1-.02, 24.95, 27.75, 26.35, .2); ladder(A, .7, L1+1.2, 24.4, z+b+.1, 'z+') if False else None; qd = GUNS['aa20q'][1]; f = qd[2]
    for s in S2_:
        scoop(A, s, 3.95, 21.75, -23.8, 1.75, -.35); LAMPS.append((s*4.1, 21.0, -23.8)); x, z_ = qd[0], qd[1]
        plate_(A, [(s*(x+c), z_+d) for c, d in arc(0, 0, 1.75, math.radians(-15), math.radians(230), 40)], f-.1, f+1.0, th=.08); A.lathe([(0, f-.75), (1.2, f-.7), (1.6, f-.45), (1.75, f-.1), (1.75, f), (0, f)], s*x, 0, z_, 'y', 48, 'grey'); A.lathe([(.9, 0), (.9, .06), (0, .06)], s*x, f, z_, 'y', 32, 'grey'); g = [(2.3, -26.0), (3.3, -26.2), (3.5, -32.0)]; q = [(s*c, d) for c, d in g+[(3.3, -34.0), (1.0, -35.2), (.4, -35.2), (.4, -30.6)]]; A.prism(q if s > 0 else q[::-1], f-.16, f-.02, 'grey'); plate_(A, [(s*c, d) for c, d in g[1:]], f-.1, f+1.0, th=.08)
        # the box-sided walk over it, from the funnel's side aft round her mainmast
        g = [(2.55, -27.3), (3.35, -27.5), (3.35, -31.5), (2.0, -34.4), (.95, -35.1), (0, -35.15)]; q = [(s*c, d) for c, d in g+[(0, -30.8), (1.9, -30.0), (2.4, -28.6)]]; A.prism(q if s > 0 else q[::-1], 22.85, 22.98, 'grey'); plate_(A, [(s*c, d) for c, d in g], 22.85, 24.1, th=.09); A.box(.75, 1.2, .8, s*2.9, 23.4, -26.9, .05, 'grey'); [A.rod((s*3.1, 21.8, d), (s*3.1, 22.9, d), .07, 8, 'grey') for d in (-28.4, -31.2)]; A.box(1.1, 1.4, 1.2, s*3.0, 21.5, -30.6, .05, 'grey')
        for c, v in ((-22.2, 20.4), (-24.6, 17.0), (-27.6, 20.0)): X, c_, w_ = spot(a, b, z, .12, (c-z)/b); eye(A, s*X, v, c_, s*w_, .14)
        for d in (-34.6,): A.rod((s*3.9, 16.2, d), (s*3.9, f-.3, d), .1, 10, 'grey')


# ---- the after house ----------------------------------------------------------------------------------------------------------------------------
W3 = [(10.55+.0, -27.0)]+arc(15.2, -30.2, 4.75, math.radians(296), math.radians(236), 14)
AHO = [(7.6, -25.4), (9.8, -25.7), (10.7, -26.6)]+W3[1:]+[(12.75, -34.6), (12.75, -38.0), (11.75, -53.9), (6.9, -57.2)]
U2 = [(2.4, -27.5), (4.6, -28.6), (5.2, -30.2), (5.2, -35.0), (4.7, -38.5), (4.7, -44.9), (3.9, -46.0), (0, -46.4)]
def after_house(out):
    A = P('After_House'); out.append(A); A.crease = 26; on = MD; o = [(x, z) for x, z in AHO]; m = o+[(-x, z) for x, z in o[::-1]]; A.prism(m, lambda x, z: on(x, z)-.06, LA-.1, 'grey', bottom=False, top=False); A.tube(at_(m, lambda x, z: on(x, z)+.05), .05, 6, 'grey', closed=True); deck_(A, m, LA, .16, 'wood'); S12, S55 = GUNS['dp128'], GUNS['aa55']
    wl = [(12.75, -38.0), (11.75, -53.9)]; along(A, wl, 10.6, (.04, .14, .4, .56, .78, .9)); along(A, wl, 9.2, (.1, .2, .62, .7)); along(A, W3[2:], 9.4, (.5,)); doors(A, wl[0], wl[1], on(12, -44)+.05, (.28, .48), .76, 1.75)
    for s in S2_:
        rail_(A, [(s*(x-.12), z) for x, z in AHO[3:-1]], LA, 1.0, 1.7); x, z = S12[4][:2]; A.lathe([(2.05, 0), (2.05, .2), (1.95, .28), (0, .28)], s*x, LA, z, 'y', 52, 'grey')
        # two stacks of white floats, the spare barrels, the long spar down her side and its post
        for i in range(4): A.box(2.2, .32, 2.6, s*10.9, LA+.2+.35*i, -39.3, .12, 'white'); A.box(2.1, .32, 2.3, s*10.9, LA+.2+.35*i, -42.1, .12, 'white') if i < 3 else None
        [A.lathe([(.28, 0), (.28, 4.4), (.22, 4.5), (0, 4.5)], s*(6.7+.62*i), LA+.34, -50.4+.5*i, 'z', 20, 'grey') for i in range(2)]; y = on(12.6, -54.2); A.lathe([(.5, 0), (.5, 1.1), (.4, 1.2), (.2, 1.3), (.16, 4.6), (0, 4.62)], s*12.55, y-.05, -54.3, 'y', 26, 'grey'); A.tube([(s*12.6, y+1.3, -53.9), (s*12.75, lerp(y+1.3, 11.3, .5), -46.0), (s*13.15, 11.3, -38.0)], .2, 16, 'grey'); A.beam((s*12.7, 11.0, -38.2), (s*13.2, 11.0, -38.2), .14, .2, 'grey')
        x, z = 14.2, -39.9; v = on(x, z); A.lathe([(.95, -.5), (.95, -.44), (.5, -.42), (.5, .42), (.95, .44), (.95, .5), (0, .5)], s*x, v+1.15, z, 'x', 30, 'grey'); A.lathe([(.8, -.4), (.8, .4)], s*x, v+1.15, z, 'x', 30, 'wood'); [A.beam((s*x+e*.55, v, z+f), (s*x+e*.55, v+1.15, z), .08, .08, 'grey') for e in (-1, 1) for f in (-.7, .7)]
        A.beam((s*12.95, on(12, -47)+.75, -45.2), (s*12.45, on(12, -47)+.75, -52.0), .1, .1, 'grey'); A.beam((s*12.95, on(12, -47)+1.3, -45.2), (s*12.45, on(12, -47)+1.3, -52.0), .1, .1, 'grey'); [A.beam((s*lerp(12.95, 12.45, i/16), on(12, -47)+.75, lerp(-45.2, -52.0, i/16)), (s*lerp(12.95, 12.45, i/16), on(12, -47)+1.3, lerp(-45.2, -52.0, i/16)), .06, .06, 'grey') for i in range(17)]; ringbuoy(A, s*12.55, 8.6, -43.2, 'x')
        for z in (-36.6, -41.9): box_(A, s*13.9 if z < -40 else s*13.6, on(13, z), z, .9, .8, .9)
    # the upper house: its wall, the planked deck round on it, a bulwark aft and a round tub each side
    u = U2; m = mirror([(0, -27.5)]+u[:-1]+[(0, -46.4)]); m = u[:-1]+[(-x, z) for x, z in u[:-1][::-1]]; A.prism(m, LA-.02, 16.1, 'grey', bottom=False, top=False); A.tube(at_(m, LA+.05), .05, 6, 'grey', closed=True); y = 16.2; aft = arc(0, -43.6, 5.15, math.radians(103), pi, 24); dk = [(2.4, -27.5), (4.7, -28.6), (5.3, -30.2), (5.3, -35.0), (4.9, -38.5), (4.95, -44.6)]+aft; deck_(A, dk[:-1]+[(-x, z) for x, z in dk[::-1]], y, .18, 'wood'); plate_(A, both(aft), y-.5, y+1.15, th=.09); A.prism(both([(4.9, -44.4)]+aft), y-.5, y-.2, 'grey')
    for s in S2_:
        x, z = S55[2][:2]; A.lathe([(0, y-.6), (1.7, y-.58), (2.08, y-.4), (2.15, y-.18), (2.15, y-.01), (0, y-.01)], s*x, 0, z, 'y', 52, 'grey'); plate_(A, [(s*a, b) for a, b in arc(x, z, 2.15, math.radians(-22), math.radians(202), 40)], y-.2, y+1.1, th=.09); A.lathe([(1.35, 0), (1.35, .05), (0, .05)], s*x, y, z, 'y', 36, 'grey'); A.rod((s*(x+.9), LA, z), (s*(x+.9), y-.5, z), .2, 14, 'grey')
        plate_(A, [(s*4.95, -39.4), (s*4.95, -44.4)], y-.1, y+.5, th=.08); plate_(A, [(s*4.7, -28.7), (s*5.25, -30.2), (s*5.25, -34.9)], y-.1, y+1.1, th=.08); louvre(A, s, 5.2, 13.0, 15.6, -34.7, -31.4); louvre(A, s, 4.72, 13.9, 15.5, -44.6, -42.0); A.push(T(s*4.74, 13.2, -43.6)); A.cube(.12, 1.2, 1.5, 0, 0, 0, 'white'); A.cube(.16, .8, 1.0, 0, 0, 0, 'black'); [A.cube(.2, .07, 1.1, 0, e, 0, 'white') for e in (-.2, .2)]; A.pop(); along(A, [(4.7, -38.5), (4.7, -44.9)], 13.5, (.16, .4)) if s > 0 else None; A.door(s*4.72, LA+.05, -40.4, 'x+' if s > 0 else 'x-', .74, 1.75)
        for a in (1.95, 2.4, 2.85): box_(A, s*4.5*math.sin(a), y, -43.6+4.5*math.cos(a), .5, 1.15, .5)
    # the after finder's stand and the finder on it with its mattress aft, the pole rising through it
    o = [(0, -46.0), (1.5, -45.8), (1.95, -45.2), (1.95, -41.6), (1.4, -40.4), (0, -40.1)]; body(A, mirror(o), y-.02, y+2.55); A.tube(at_(mirror(o), y+2.55), .05, 6, 'grey', closed=True); eye(A, 1.96, y+1.5, -43.6, pi/2, .17); eye(A, -1.96, y+1.5, -43.6, -pi/2, .17)
    z = -42.0; y += 2.55; A.lathe([(1.5, 0), (1.5, .3), (1.42, .35), (1.42, .5)], 0, y, z, 'y', 48, 'grey'); q = lambda k, v: [(x*k, v, z+c*k) for x, c in ((1.55, -1.3), (1.55, 1.2), (1.1, 1.7), (-1.1, 1.7), (-1.55, 1.2), (-1.55, -1.3), (-1.2, -1.6), (1.2, -1.6))]; A.loft([q(1, y+.45), q(1, y+2.35), q(.95, y+2.5)], 'grey', caps=True); finder(A, 0, y+1.35, z+.1, 4.6, .22, (.95, 1.15, 1.25), 1.75); grid(A, 0, y+1.6, z-2.3, 3.6, 2.0, 9, 4, pi); [A.beam((s*.9, y+v, z-1.5), (s*.9, y+v, z-2.25), .1, .12, 'grey') for s in S2_ for v in (1.0, 2.1)]
    A.lathe([(.26, 0), (.26, 1.0), (.16, 1.05), (.1, 6.55), (0, 6.6)], 0, y+2.45, z-.1, 'y', 16, 'grey'); A.tube([(-1.35, y+6.9, z-.1), (1.35, y+6.9, z-.1)], .05, 7, 'grey'); [A.rod((s*1.3, y+6.9, z-.1), (s*1.15, y+6.2, z-.1), .02, 5, 'rail') for s in S2_]; A.rod((-1.15, y+6.2, z-.1), (1.15, y+6.2, z-.1), .02, 5, 'rail')


# ---- her mainmast --------------------------------------------------------------------------------------------------------------------------------
def mainmast(out):
    N = P('Mainmast'); out.append(N); N.crease = 34; z = ZM; h = [(1.9, -35.9), (2.1, -35.5), (2.1, -31.0), (1.7, -30.6)]; body(N, mirror(h), 16.18, 18.75); q = [(-2.0, -31.2), (-2.0, -35.5), (-1.8, -35.8), (1.8, -35.8), (2.0, -35.5), (2.0, -31.2)]; rail_(N, q, 18.75, 1.0, 1.1); N.tube(at_(mirror(h), 18.75), .06, 7, 'dark', closed=True)
    N.lathe([(.62, 18.7), (.72, 18.9), (.62, 19.0), (.58, 33.0), (.48, 39.0), (.36, 43.0), (.26, 47.5), (.12, 52.8), (0, 52.9)], 0, 0, z, 'y', 30, 'grey'); N.rungs(0, 19.2, 44.6, z-.42, 'z-', .4, .34, .15)
    N.lathe([(.44, 37.9), (.95, 38.5), (1.05, 38.7), (1.15, 39.7), (1.08, 39.72), (1.0, 38.75), (.42, 38.7)], 0, 0, z, 'y', 36, 'grey')
    # the star's platform under the great yard, the yard out abaft on its struts, the gaff
    V = [(-2.25, 33.95, z-1.3), (2.25, 33.95, z-1.3), (1.0, 33.95, z+.8), (-1.0, 33.95, z+.8), (-.3, 33.1, z-.4), (.3, 33.1, z-.4), (.3, 33.1, z+.3), (-.3, 33.1, z+.3)]; solid(N, V, [(0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]); N.tube([V[i] for i in range(4)], .06, 7, 'grey', closed=True); rail_(N, [(-.95, z+.7), (-2.1, z-1.25), (2.1, z-1.25), (.95, z+.7)], 33.95, 1.0, 1.0)
    yz, yy = z-3.6, 37.45; N.tube([(-6.3, yy, yz), (-3.2, yy, yz), (0, yy, yz), (3.2, yy, yz), (6.3, yy, yz)], .15, 12, 'grey'); [N.lathe([(.15, -.05), (.24, -.04), (.24, .04), (.15, .05)], e, yy, yz, 'x', 14, 'grey') for e in (-6.2, -3.3, 0, 3.3, 6.2)]
    for s in S2_: N.tube([(s*2.1, 34.0, z-1.2), (s*3.3, yy-.1, yz)], .1, 9, 'grey'); N.tube([(s*.3, 38.5, z-.3), (s*3.3, yy+.05, yz)], .05, 7, 'grey'); N.tube([(s*.35, yy-.1, z-.3), (s*.5, yy, yz)], .09, 9, 'grey'); N.rod((s*6.2, yy, yz), (s*5.9, yy-1.15, yz), .025, 5, 'rail')
    N.rod((-5.9, yy-1.15, yz), (5.9, yy-1.15, yz), .025, 5, 'rail'); N.tube([(0, 34.1, z-.5), (0, 41.1, z-8.1)], .11, 10, 'grey'); N.rod((0, 39.0, z-.4), (0, 41.0, z-7.9), .025, 5, 'rail'); N.lathe([(.5, -.06), (.56, 0), (.5, .06)], 0, 34.5, z, 'y', 24, 'grey')
    for v, w in ((45.35, 3.85), (50.5, 2.5)): N.tube([(-w, v, z+.3), (w, v, z+.3)], .08 if v < 48 else .05, 9, 'grey'); [(N.rod((s*w*.98, v, z+.3), (s*w*.94, v-.85, z+.3), .022, 5, 'rail'), N.lathe([(.1, 0), (.13, .2), (.08, .45), (0, .5)], s*w*.55, v+.05, z+.3, 'y', 10, 'grey')) for s in S2_]; N.rod((-w*.94, v-.85, z+.3), (w*.94, v-.85, z+.3), .022, 5, 'rail')
    N.ring(.55, .06, 0, 31.4, z-.95, 'x', 26, 7, 'grey'); N.ring(.55, .05, 0, 31.4, z-.95, 'z', 26, 7, 'grey'); N.box(.3, .5, .5, 0, 30.5, z-.8, .04, 'grey'); N.beam((0, 30.6, z), (0, 30.6, z-1.0), .1, .1, 'grey')


# ---- forward of her wedge, and her decks' plain gear ------------------------------------------------------------------------------------------------
def fore_stand(out):
    "the low planked stand between Bruno and her wedge, the foremost 5.5 cm in a round tub at each side of it"
    A = P('Fore_Stand'); out.append(A); A.crease = 28; on = MD; x5, z5 = GUNS['aa55'][0][:2]; y = 8.75; o = [(4.0, 32.6), (5.6, 34.4), (6.6, 38.0), (6.6, 42.4), (5.0, 45.2)]; m = o+[(-x, z) for x, z in o[::-1]]; A.prism(m, lambda x, z: on(x, z)-.06, y-.1, 'grey', bottom=False, top=False); deck_(A, m, y, .14, 'wood'); A.tube(at_(m, lambda x, z: on(x, z)+.05), .05, 6, 'grey', closed=True)
    for s in S2_:
        A.lathe([(1.75, on(x5, z5)-.1), (1.75, y-.9), (2.1, y-.3), (2.15, y-.02), (0, y)], s*x5, 0, z5, 'y', 52, 'grey'); plate_(A, [(s*a, b) for a, b in arc(x5, z5, 2.15, math.radians(-8), math.radians(196), 40)], y-.15, y+1.05, th=.09); A.lathe([(1.35, 0), (1.35, .05), (0, .05)], s*x5, y, z5, 'y', 36, 'grey'); plate_(A, [(s*6.5, z5+2.1), (s*6.55, 42.4), (s*5.0, 45.2)], y-.1, y+1.0, th=.08); plate_(A, [(s*5.9, z5-2.1), (s*5.6, 34.6)], y-.1, y+1.0, th=.08); eye(A, s*(x5+1.76), 7.9, z5, s*pi/2, .19); ladder(A, s*6.62, on(6, 41)+.2, y-.1, 40.4, 'x+' if s > 0 else 'x-')
        box_(A, s*3.0, y, 35.2, .9, .9, .9); x, z = 10.6, 33.6; v = on(x, z); A.lathe([(.95, -.5), (.95, -.44), (.5, -.42), (.5, .42), (.95, .44), (.95, .5), (0, .5)], s*x, v+1.15, z, 'x', 30, 'grey'); A.lathe([(.8, -.4), (.8, .4)], s*x, v+1.15, z, 'x', 30, 'wood'); [A.beam((s*x+e*.55, v, z+f), (s*x+e*.55, v+1.15, z), .08, .08, 'grey') for e in (-1, 1) for f in (-.7, .7)]
