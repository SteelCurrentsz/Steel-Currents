"""(Remodeled) Steel Currents: Naval Battles. USS Missouri (BB-63) as in 1991: her superstructure, funnels, masts and missile decks, traced off the owner's five pictures of her, their cameras solved together
(every corner here was read in two or three of them): metres, x to port, y over her waterline, z forward of midships. Plain plate, as the pictures have it."""
from common import *
import math, fine, usn_modern as um, usn_cruiser as us
from usn_modern import slq32, wsc3, srboc, lifeboat
from usn_fine import mk37f
from fine import put, stay, wire

S1, S2, S3, S4, S5 = 7.9, 10.35, 12.55, 14.6, 16.85                                 # her first and second superstructure decks, the flag deck, the bridge's lower walk, the deck her Phalanx and directors stand on
TB, TW = 23.42, 31.1                                                               # the roof of her tower's base, the floor of her tower's head
M = lambda half: list(half)+[(-x, z) for x, z in reversed(half) if abs(x) > 1e-6]          # aft to forward down her port side, back down her starboard
def sd(o, s): return [(s*x, z) for x, z in (o if s > 0 else o[::-1])]
def arc(x, z, r, a, b, n=12, q=1.0): return [(x+r*math.sin(t), z+q*r*math.cos(t)) for t in [math.radians(lerp(a, b, i/n)) for i in range(n+1)]]
def box(p, o, y0, y1, dk='deck', lip=True): p.prism(o, y0, y1, 'grey', bottom=False, top=False); p.prism(o, y1, y1+.006, dk, bottom=False); lip and p.tube([(x, y1, z) for x, z in o], .035, 5, 'grey', closed=True)
def plate(p, o, y, th=.14, dk='deck'): p.prism(o, y-th, y, 'grey', top=False); p.prism(o, y, y+.006, dk, bottom=False)
def bul(p, q, y0, y1, closed=False, lip=.045, th=.07): p.wall(q, y0, y1, th, 'grey', closed=closed); p.tube([(x, y1, z) for x, z in q], lip, 6, 'grey', closed=closed)
def rail(p, q, y, h=1.05, every=1.5, heavy=False):
    """Her lifelines; `heavy` the thick ones round her Phalanx stages and missile decks."""
    if not heavy: return lines_on(p, q, y, h=h, every=every)
    for (a, b), (c, d) in zip(q, q[1:]):
        n = max(1, round(math.hypot(c-a, d-b)/2.4)); [p.beam((lerp(a, c, i/n), y, lerp(b, d, i/n)), (lerp(a, c, i/n), y+h, lerp(b, d, i/n)), .09, .09, 'grey') for i in range(n if (c, d) != tuple(q[-1]) else n+1)]
        for v in (.36, .7, h): p.rod((a, y+v, b), (c, y+v, d), .028 if v < h else .038, 5, 'grey')
def oval_(cx, hw, z0, z1, n=40, k=2.0):
    zc, hl = (z0+z1)/2, (z1-z0)/2; f = lambda v: math.copysign(abs(v)**(2/k), v); return [(cx+hw*f(math.cos(t)), zc+hl*f(math.sin(t))) for t in [-pi/2+2*pi*i/n for i in range(n)]]
def holes(p, x, y, zz, r=.17): [p.port(s*x, y, z, 'x+' if s > 0 else 'x-', r) for s in (1, -1) for z in zz]
def slot(p, x, y, z, a, w=.52, h=.26):
    """One of the small square lights in her tower, in its raised frame."""
    with p.at(T(x, y, z) @ RY(a)): p.box(w+.2, h+.34, .05, 0, -.04, .02, .03, 'grey'); p.cube(w, h, .05, 0, 0, .035, 'glass'); p.cube(w+.16, .04, .14, 0, h/2+.06, .07, 'grey')
def louvre(p, w, h, n=None, mat='grey', d=.07):
    """Slats in a frame before a dark hole, each a solid strip."""
    p.cube(w, h, .02, 0, 0, .004, 'dark'); n = n or 6
    for q in (-1, 1): p.cube(.06, h+.12, d, q*(w/2+.03), 0, d/2, 'grey'); p.cube(w, .06, d, 0, q*(h/2+.03), d/2, 'grey')
    for k in range(n): p.cube(w, h/n*.62, .03, 0, lerp(-h/2, h/2, (k+.5)/n), d*.6, 'grey')
def can(p, x, y, z, r, h): p.lathe([(0, -h/2), (r, -h/2), (r, h/2), (0, h/2)], x, y, z, 'y', 20, 'grey')
def glasses(p, x, y, z, a=0.0):
    with p.at(T(x, y, z) @ RY(a)): p.lathe([(.16, 0), (.16, .04), (.07, .1), (.07, .86), (.13, .9), (.13, 1.02), (0, 1.04)], ax='y', seg=12, mat='grey'); p.box(.34, .2, .44, 0, 1.15, .04, .04, 'grey')
def handling(p, x0, x1, za, zf, y0, y1, c=1.25):
    """The house a twin 5-inch stood on, its fore and outer corner cut off; `za` its square end."""
    d = 1 if zf > za else -1
    for s in (1, -1):
        o = [(x0, za), (x1, za), (x1, zf-d*c), (x1-.55, zf-d*.15), (x0, zf)]; o = o if d > 0 else o[::-1]; p.prism(sd(o, s), y0, y1, 'grey', bottom=False, top=False); p.prism(sd(o, s), y1, y1+.006, 'deck', bottom=False); p.tube([(a, y1, b) for a, b in sd(o, s)], .035, 5, 'grey', closed=True)


def cheeks(p, x, y, z, h=1.8):
    """The broad dark foot a Phalanx stands on, eight-sided, drawn in to its turning ring."""
    o = [(1.75, -.9), (1.75, .9), (.9, 1.75), (-.9, 1.75), (-1.75, .9), (-1.75, -.9), (-.9, -1.75), (.9, -1.75)]; p.loft([[(x+a*k, y+v, z+b*k) for a, b in o] for v, k in ((0, 1), (.35, 1), (.5, .86), (h-.25, .8), (h, .68))], 'dark')
def pane(p, v, th=.05, mat='dark'):
    """A flat sheet off its corners, its back closed."""
    v = [Vector(q) for q in v]; d = (v[1]-v[0]).cross(v[2]-v[0]).normalized()*th; n = len(v); p.add([tuple(q) for q in v]+[tuple(q-d) for q in v], [tuple(range(n)), tuple(range(2*n-1, n-1, -1))]+[(i, n+i, n+(i+1) % n, (i+1) % n) for i in range(n)], mat)
def grid(p, rows, r=.03, mat='grey'): [p.tube(q, r, 4, mat) for q in rows]
def lamp(p, x, y, z, a, r=.5):
    """A searchlight on its yoke."""
    with p.at(T(x, y, z) @ RY(a)):
        p.lathe([(.34, 0), (.34, .1), (.14, .16), (.14, .5), (0, .52)], ax='y', seg=18, mat='grey'); [p.beam((q*(r+.07), .5, 0), (q*(r+.07), 1.05, 0), .07, .2, 'grey') for q in (1, -1)]; p.beam((-r-.1, .5, 0), (r+.1, .5, 0), .2, .07, 'grey')
        with p.at(T(0, 1.05, 0)): p.lathe([(0, -.42), (r*.7, -.4), (r, -.2), (r, .42), (r-.05, .42), (r-.05, .34), (0, .34)], seg=26, mat='grey'); p.lathe([(r-.06, .345), (0, .35)], seg=26, mat='black')


def director(p, x, v, z, yaw=0.0, y0=None, r=1.36):
    """A Mk 37: its drum from `y0`, the house on it, the open dish of the Mk 25 on a lattice over the roof."""
    if y0 is not None:
        p.lathe([(r, y0), (r, v)], x, 0, z, 'y', 36, 'grey')
        for e in (.34, .72): p.ring(r+.02, .03, x, lerp(y0, v, e), z, 'y', 36, 5, 'grey')
    with p.at(T(x, v, z) @ RY(yaw)):
        mk37f(p, 0, 0, 0, 0); c = Vector((0, 3.72, -.25))
        for sx in (1, -1):
            for sz in (.35, -.85): p.rod((sx*.62, 1.96, sz), (sx*.16, 3.35, -.3), .035, 5, 'grey')
            p.rod((sx*.62, 1.96, .35), (sx*.3, 2.75, -.62), .025, 4, 'grey'); p.rod((sx*.62, 1.96, -.85), (sx*.28, 2.75, .02), .025, 4, 'grey')
        p.box(.4, .36, .5, 0, 3.45, -.36, .05, 'grey')
        with p.at(T(*c) @ RX(-.12)):
            R = .96; f = lambda q: .26*(q/R)**2; p.ring(R, .03, 0, 0, f(R), 'z', 30, 5, 'grey')
            p.lathe([(0, 0), (R*.3, f(R*.3)), (R*.62, f(R*.62)), (R, f(R)), (R, f(R)-.02), (R*.62, f(R*.62)-.03), (0, -.03)], seg=30, mat='grey')
            for i in range(12): a = 2*pi*i/12; p.rod((.1*math.cos(a), .1*math.sin(a), .0), (R*math.cos(a), R*math.sin(a), f(R)+.01), .014, 3, 'rail')
            p.rod((0, 0, 0), (0, 0, .6), .04, 6, 'grey'); p.cube(.16, .16, .1, 0, 0, .62, 'grey')


# ---- her houses, deck by deck ------------------------------------------------------------------------------------------------------------------------------------------------------
W0 = lambda z: 12.2+(z+36.75)*.525                                                 # her after end's side, one flush wall from her main deck to the flag deck
H0 = [(W0(-55.3), -55.3), (12.2, -36.75), (12.2, 15.2), (13.1, 18.5), (13.1, 30.6), (8.0, 40.1)]                      # the long low house all else stands on
FRONT = [(2.45, 27.7), (4.65, 20.2), (5.4, 18.5)]                                                           # her bridge's shoulder


def houses(out, MD):
    A = P('Deckhouse_Main'); A.crease = 30; out.append(A); o = M(H0); A.prism(o, lambda x, z: MD(x, z)-.06, S1, 'grey', top=False, bottom=False); A.prism(o, S1, S1+.006, 'deck', bottom=False); A.tube([(x, S1, z) for x, z in o], .04, 5, 'grey', closed=True)
    v = 6.75
    holes(A, 12.2, v, (13.4, 9.6, 6.0, -8.9, -12.2, -14.6, -17.6, -19.8, -29.0, -32.0, -34.6)); holes(A, 13.1, v, (28.6, 25.2, 21.6, 19.6))
    for s in (1, -1):
        X = 'x+' if s > 0 else 'x-'; [A.door(s*12.2, MD(12, z)+.16, z, X, .78, 1.6) for z in (8.4, -4.2, -11.4, -28.3, -33.6)]; A.door(s*13.1, MD(12, 23.4)+.16, 23.4, X, .78, 1.6)
        q = sd([(W0(-55.3), -55.3), (12.2, -36.75)], 1); w = math.atan2(q[1][1]-q[0][1], -(q[1][0]-q[0][0]))
        for t, y in ((.18, 6.95), (.55, 6.95), (.78, 6.95)): x, z = lerp(q[0][0], q[1][0], t), lerp(q[0][1], q[1][1], t); A.port(s*(x+.004*math.sin(w)), y, z+.004*math.cos(w), s*w, .17)
        x, z = lerp(W0(-55.3), 12.2, .3), lerp(-55.3, -36.75, .3); put(A, T(s*x, MD(x, z)+.16, z) @ RY(s*w), P.door, 0, 0, 0, 'z+', .78, 1.6)
        x, z = lerp(W0(-55.3), 12.2, .43), lerp(-55.3, -36.75, .43); put(A, T(s*(x+.01), 7.25, z) @ RY(s*w), louvre, 1.1, .7, 6)
        rail(A, [(s*a, b) for a, b in ((12.1, -36.6), (12.1, 8.6))], S1, every=2.2); rail(A, [(s*13.0, 15.9), (s*13.0, 30.5), (s*8.0, 39.95)], S1, every=2.2)
        A.stairs((s*12.75, MD(12, 7)+.02, 4.6), (s*12.75, S1, 7.0), .7); A.stairs((s*12.75, MD(12, -29)+.02, -32.4), (s*12.75, S1, -30.0), .7); A.rungs(s*12.24, 5.6, S1+.9, -36.4, X, .44, .33, .1)
        # the screened stage over her deck abreast the bridge, where a quad stood: its floor, bulwark, two posts, what is on it
        t = [(13.0, 8.6), (15.3, 9.5), (15.75, 10.6), (15.75, 14.0), (15.2, 15.2), (13.0, 16.0)]; plate(A, sd(t, s), S1+.02, .12); bul(A, sd(t[1:-1] if False else t, s), S1-.1, S1+1.05); [A.rod((s*15.3, MD(15, z), z), (s*15.3, S1-.1, z), .08, 8, 'grey') for z in (10.6, 13.6)]
        for z in (13.4, 10.9): A.rod((s*14.9, S1, z), (s*14.9, S1+.95, z), .07, 8, 'grey'); A.beam((s*14.3, S1+1.15, z-.2), (s*15.8, S1+1.32, z+.1), .09, .13, 'dark'); A.box(.3, .3, .3, s*14.5, S1+1.15, z-.16, .04, 'grey')
        A.box(.6, .7, 1.1, s*13.9, S1+.35, 12.2, .04, 'grey')
    F = P('House_Forward'); F.crease = 30; out.append(F); o = [(-3.3, 43.9), (-3.3, 47.2), (-2.6, 48.0), (2.6, 48.0), (3.3, 47.2), (3.3, 43.9)][::-1]; F.prism(o, lambda x, z: MD(x, z)-.05, 8.35, 'grey', bottom=False, top=False); F.prism(o, 8.35, 8.356, 'deck', bottom=False); F.tube([(x, 8.35, z) for x, z in o], .035, 5, 'grey'); rail(F, [(x*.98, z) for x, z in o[1:-1]], 8.35, h=.8)
    # the houses under her five 5-inch a side, three of them empty now but for the ring on their roofs
    handling(A, 11.9, 15.15, -1.95, 2.4, 5.2, S1, .9); handling(A, 11.9, 15.3, -21.4, -26.0, 5.2, S1, .9)
    B = P('Deckhouse_First'); B.crease = 30; out.append(B)
    # her first superstructure deck's house: its shoulder by the bridge, its long side, the slant aft
    h1 = [(8.5, -36.1), (8.5, 5.6), (8.5, 11.2), (9.0, 13.6), (9.1, 15.3), (7.45, 18.45), (3.0, 18.45)]; box(B, M(h1), S1, S2)
    handling(B, 8.2, 10.7, 5.05, 11.9, S1, S2, 1.2); handling(B, 8.2, 10.75, -10.1, -5.75, S1, S2, .3); handling(B, 8.2, 10.95, -34.95, -29.7, S1, S2, 1.0)
    for s in (1, -1):
        X = 'x+' if s > 0 else 'x-'; holes(B, 8.5, 9.15, (3.4, 1.2, -12.6, -22.6, -37.4)) if s > 0 else None; holes(B, 10.1, 9.15, (-37.5, -39.2)) if s > 0 else None; put(B, T(s*10.12, 9.1, -36.9) @ RY(s*pi/2), louvre, .9, 1.5, 9) if False else None
        put(B, T(s*8.52, 9.0, 2.4) @ RY(s*pi/2), louvre, .9, 1.1, 7); [B.door(s*8.5, S1+.14, z, X, .78, 1.6) for z in (-3.6, -11.2, -27.6)]
        w = math.pi/2+math.atan(.525)*0-math.atan(.525)+.0; w = math.atan2(1, -.525)      # the flush after wall: two rows of lights, its louvres, its ladders
        on = lambda z, y, fn, *a: put(B, T(s*(W0(z)+.012), y, z-.006) @ RY(s*w), fn, *a)
        for z in (-41.4, -43.9, -46.6, -51.2): on(z, 9.3, lambda p: p.port(0, 0, 0, 'z+', .17))
        on(-53.0, 9.0, louvre, 1.9, 1.5, 11); on(-53.0, 10.3, louvre, 1.5, .7, 6)
        for p_, q_, tt in (((9.1, 15.3), (7.45, 18.5), (.2, .75)), ((7.45, 18.5), (4.72, 23.4), ())):
            w = math.atan2(q_[1]-p_[1], -(q_[0]-p_[0]))
            for t in tt: x, z = lerp(p_[0], q_[0], t), lerp(p_[1], q_[1], t); B.port(s*(x+.004*math.sin(w)), 9.15, z+.004, s*w, .17)
        B.stairs((s*9.9, S1, 15.6), (s*9.9, S2, 12.9), .7); B.stairs((s*9.4, S1, -14.6), (s*9.4, S2, -11.9), .7) if s else None; B.stairs((s*9.6, S1, -28.7), (s*9.6, S2, -25.9), .7)
        rail(B, [(s*9.15, 15.2), (s*9.1, 13.9), (s*8.5, 12.0)], S2, every=1.6); rail(B, [(s*10.6, 11.0), (s*10.7, 5.1), (s*8.5, 4.9), (s*8.4, -5.5)], S2, every=1.8); rail(B, [(s*8.4, -10.3), (s*8.4, -12.3)], S2, every=1.8)
        B.tube([(s*(8.5+.1), S2-.3, -41.0+.0), (s*(8.5+.1), S2-.3, -41.0)], .04, 5, 'grey') if False else None
        B.rungs(s*(W0(-51.9)+.02), 5.9, 12.3, -51.9, 'x+' if s > 0 else 'x-', .42, .33, .12); B.rungs(s*(W0(-54.6)+.02), 5.9, 12.3, -54.6, 'x+' if s > 0 else 'x-', .42, .33, .12)
    # the after part, all one wall with the house below: solid to the shelf, over that set in abreast the gap before her director's stage
    B.prism(M([(W0(-55.3), -55.3), (10.1, -40.76), (10.1, -36.0), (8.4, -36.0)]), S1, 9.55, 'grey', bottom=False, top=False); B.prism(M([(W0(-55.3), -55.3), (W0(-47.6), -47.6), (3.0, -47.5)]), 9.55, 9.56, 'deck', bottom=False)
    B.prism(M([(2.9, -50.0), (2.9, -47.6), (W0(-47.6), -47.6), (10.1, -40.76), (10.1, -36.0), (8.4, -36.0)]), 9.55, S3-.19, 'grey', bottom=False, top=False)


def front(out):
    """The front of her: the splayed trunk up from the first deck, the box of her bridge on it, its long walks aft either side, the conning tower's head, the forward director."""
    A = P('Bridge_Front'); A.crease = 30; out.append(A)
    a = M([(4.72, 23.3), (4.68, 23.45), (3.4, 27.25)]); b = M([(3.4, 22.6), (3.0, 24.15), (2.1, 26.7)]); c = M([(3.4, 22.6), (3.0, 24.15), (2.1, 26.55)])
    A.loft([[(x, y, z) for x, z in o] for o, y in ((a, S1), (b, 11.5), (c, S4-.3))], 'grey', caps=False)
    # the house behind it, second deck to the walk's floor; its curved bulwark
    i = M([(4.95, 4.6), (4.95, 15.0), (3.9, 17.6), (3.3, 22.9)]); A.prism(i, S2, S4-.1, 'grey', bottom=False, top=False); holes(A, 4.95, 13.3, (12.9, 9.2))
    # the flag deck's house, its side carried up flush from the one below, a low bulwark round its deck that curves in to the trunk
    j = [(5.1, 11.6), (7.9, 11.6), (8.16, 13.6), (7.53, 16.15), (7.2, 18.4)]; A.prism(M(j), S2, 12.2, 'grey', bottom=False, top=False); j += [(5.45, 20.9), (3.06, 24.3)]; A.prism(M(j), 12.2, 12.206, 'deck', bottom=False); [A.tube([(s*x, 12.2, z) for x, z in j[2:]], .035, 5, 'grey') for s in (1, -1)]
    k0, k1 = M([(7.3, 17.9), (7.47, 18.45), (6.1, 20.95), (4.7, 23.46)]), M([(7.25, 17.9), (7.2, 18.4), (5.45, 20.9), (3.04, 24.3)]); A.loft([[(x, S1, z) for x, z in k0], [(x, 12.2, z) for x, z in k1]], 'grey', caps=False)
    for s in (1, -1):
        q = [(8.1, 12.4), (8.12, 13.6), (7.48, 16.15), (6.5, 17.1), (5.6, 18.2), (5.0, 19.3)]; bul(A, sd(q, s) if s > 0 else sd(q, s), 12.19, 13.1); [A.rod((s*x, 12.2 if z > 11.6 else S2, z), (s*x, S4-.1, z), .08, 8, 'grey') for x, z in ((6.3, 15.0), (6.35, 12.3), (6.9, 9.4))]
        for t in (.14, .32): x, z = lerp(7.2, 5.45, t*2.2), lerp(18.4, 20.9, t*2.2); A.port(s*(x+.03), 11.6, z+.02, s*.96, .17); A.port(s*(x+.16), 9.8, z+.06, s*1.0, .17)
        A.port(s*7.79, 11.45, 15.2, s*1.33, .17); A.port(s*7.38, 11.5, 17.3, s*1.43, .17); put(A, T(s*6.0, 12.2, 19.55) @ RY(s*.96) , lambda p: p.box(2.6, .55, .6, 0, .3, 0, .03, 'dark'))
        put(A, T(s*5.02, S2+.14, 11.4) @ RY(s*pi/2), P.door, 0, 0, 0, 'z+', .78, 1.6); A.stairs((s*5.9, 12.2, 12.2), (s*5.9, S4, 14.3), .66); A.box(.5, .7, 2.6, s*5.35, 12.9, 14.4, .05, 'grey')
    # the walk's floor, a deep edge all round it: her shoulder forward, the long wing, the tub at its end
    w = FRONT[:1]+[(4.55, 20.5), (5.4, 18.5), (6.65, 15.2), (6.55, 11.7), (7.2, 11.0), (7.25, 8.8), (5.0, 6.4)]; o = M(w[::-1]); A.prism(o, S4-.3, S4, 'grey', top=False); A.prism(o, S4, S4+.006, 'deck', bottom=False)
    for s in (1, -1): bul(A, [(s*x, z) for x, z in w[2:]], S4-.3, 15.88, th=.09)
    # her bridge: plate to its rail, higher at the sides, its front open over a wind screen, a shelf along its face
    f = [(5.35, 18.5), (4.65, 20.2), (2.45, 27.72)]; bf = M([(3.6, 18.5)]+f); A.prism(bf, S4-.3, S5, 'grey', top=False); k_ = [(x*.985, z-.05*(z > 19)) for x, z in bf]; A.prism(k_, S5, S5+.006, 'deck', bottom=False); bul(A, M(f), S5-.02, 18.02, th=.09)
    for s in (1, -1):
        bul(A, [(s*5.35, 18.5), (s*3.9, 18.5)], S4, 18.02); A.box(1.5, .7, 1.7, s*4.75, 17.75, 19.3, .04, 'grey') if False else None; A.tube([(s*(x+.06), 15.9, z) for x, z in f], .05, 5, 'grey')
        w_ = math.atan2(27.72-20.2, -(2.45-4.65)); A.port(s*(3.9), 17.4, 22.9, s*w_, .17) if False else None
    g = [(3.0, 25.9), (2.45, 27.78)]; q = M(g); A.loft([[(x*1.0, 18.05, z) for x, z in q], [(x*1.05, 18.62, 20+(z-20)*1.045) for x, z in q], [(x*1.05-.0, 18.62, 20+(z-20)*1.045-.06) for x, z in q], [(x*.98, 18.05, z-.07) for x, z in q]], 'dark', caps=False) if False else None
    for (x0, z0), (x1, z1) in zip(q, q[1:]):                                          # the wind screen's dark panes in their frames, tipped outward
        n = max(2, round(math.hypot(x1-x0, z1-z0)/.75)); k = lambda x, z: (x*1.03, 18.5, z+.16 if z > 27 else z+.06)
        for j in range(n):
            a_, b_ = [(lerp(x0, x1, t), lerp(z0, z1, t)) for t in ((j+.06)/n, (j+.94)/n)]; v = [(a_[0], 18.06, a_[1]), (b_[0], 18.06, b_[1]), k(*b_), k(*a_)]; pane(A, v, .04); A.beam((x0+(x1-x0)*j/n, 18.02, z0+(z1-z0)*j/n), k(x0+(x1-x0)*j/n, z0+(z1-z0)*j/n), .05, .06, 'grey')
        A.rod(k(x0, z0), k(x1, z1), .03, 5, 'grey')
    A.prism([(-2.5, 27.7), (-2.7, 28.35), (2.7, 28.35), (2.5, 27.7)], 16.62, 16.74, 'grey')
    for s in (1, -1): A.tube([(s*2.1, 16.75, 28.2), (s*2.0, 27.1, 30.7)], .085, 9, 'grey'); A.lathe([(.16, 0), (.16, .3), (.1, .34)], s*2.1, 16.74, 28.2, 'y', 12, 'grey'); A.port(s*1.2, 17.35, 27.73, 'z+', .17) if s < 0 else A.port(1.5, 17.35, 27.73, 'z+', .17)
    # the head of her conning tower in it: a plain drum, what stands on its roof
    zc = 24.25; A.lathe([(2.5, S5), (2.5, 18.72), (2.44, 18.78), (0, 18.78)], 0, 0, zc, 'y', 44, 'grey'); A.lathe([(2.4, 18.785), (0, 18.79)], 0, 0, zc, 'y', 44, 'deck'); A.box(1.5, .9, 1.5, .5, 19.24, 22.9, .03, 'grey')
    for x, z, h in ((1.6, 25.3, .5), (-1.5, 25.3, .5), (-.2, 26.1, .55), (.5, 25.9, .5), (-1.9, 23.6, .6), (1.9, 23.6, .5)): A.lathe([(.26, 0), (.26, .1), (.2, .16), (.2, h), (0, h+.02)], x, 18.78, z, 'y', 14, 'grey')
    A.lathe([(.55, 0), (.55, .22), (0, .24)], -.3, 18.78, 25.0, 'y', 22, 'grey'); A.rod((.2, 19.7, 22.9), (.2, 20.5, 22.9), .05, 6, 'grey'); put(A, T(.2, 20.9, 22.9) @ RX(-.2), um.dish25, 0, -.4, 0, 0.0, .42) if False else A.box(.5, .8, .1, .2, 20.85, 22.95, .04, 'grey'); A.rungs(2.52, S5, 18.8, zc, 'x+', .4, .33, .08)
    lamp(A, 0, 18.35, 20.9, .5, .62); A.lathe([(.8, S5), (.85, 17.6), (1.15, 18.3), (1.15, 18.85), (1.09, 18.85), (1.09, 18.35), (0, 18.35)], 0, 0, 20.9, 'y', 28, 'grey')
    for s in (1, -1):                                                                  # square tubs on the shoulder's after corners, a pelorus in each, and the whips of her forward stage
        A.box(1.1, .1, 1.2, s*4.8, 17.0, 17.7, .02, 'grey') if False else None; glasses(A, s*4.0, S5, 22.0, s*1.0); glasses(A, s*4.5, S5, 19.6, s*1.4); A.rod((s*4.6, S5, 18.9), (s*4.9, S5+8.4, 18.7), .025, 5, 'rail')
    # the deck aft of the box: a house under it with stairs up either side; the director on its tall drum, the lesser house behind with a round tub before it
    o = M([(3.6, 9.6), (3.6, 18.5)]); A.prism(o, S4, S5, 'grey', bottom=False, top=False); plate(A, M([(3.9, 9.6), (3.9, 18.5)]), S5, .12); holes(A, 3.6, 15.9, (13.0,))
    for s in (1, -1): rail(A, [(s*3.8, 18.4), (s*3.8, 10.2)], S5, every=1.6); A.stairs((s*4.5, S4, 14.4), (s*4.5, S5, 17.2), .66); A.box(.9, .75, 1.0, s*6.2, 15.95, 12.9, .05, 'grey')
    director(A, 0, 19.55, 17.65, 0.0, S5); h = [(-.95, 11.3), (.95, 11.3), (1.15, 11.6), (1.15, 13.6), (-1.15, 13.6), (-1.15, 11.6)]; box(A, h[::-1], S5, 19.0, 'grey')
    A.lathe([(1.25, S5), (1.25, 17.6), (1.5, 18.0), (1.5, 19.25), (1.43, 19.25), (1.43, 18.3), (0, 18.3)], 0, 0, 14.0, 'y', 14, 'grey'); [glasses(A, x, 18.3, z, a) for x, z, a in ((-.6, 14.2, -.6), (.6, 14.2, .6))]; A.box(.8, .5, .8, 0, 18.7, 13.9, .05, 'grey')
    for s in (1, -1): A.ring(.42, .05, s*.9, 19.9, 12.0, 'z', 20, 6, 'grey'); A.rod((s*.9, 19.0, 12.0), (s*.9, 19.5, 12.0), .05, 6, 'grey')


def stages(out):
    """The deck round her tower's foot and her forward funnel: the Phalanx stages, those of her side directors on their lattice legs, the walk round abaft the funnel."""
    A = P('Phalanx_Stage'); A.crease = 30; out.append(A)
    mid = M([(4.9, -7.3), (4.9, 4.6), (3.6, 9.6)]); A.prism(M([(2.4, -7.2), (4.95, -7.2), (4.95, 4.6), (2.4, 4.6)]) if False else M([(4.95, -7.2), (4.95, 4.6)]), S3, S5+.05, 'grey', bottom=False, top=False)
    w = [(4.6, -9.25), (7.55, -6.05), (7.55, 2.1), (5.0, 4.4), (6.3, 5.3), (6.3, 9.75), (3.6, 12.0)]; o = M(w); plate(A, o, S5+.25, .22)
    for s in (1, -1):
        rail(A, [(s*(x-.06 if x > 4 else x), z) for x, z in w], S5+.25, heavy=True); x, za, zf = s*6.55, -3.1, -.75
        for a in (5.6, 7.1):
            for z in (za, zf): A.rod((s*a, S3-.0, z), (s*a, S5+.05, z), .09, 8, 'grey')
            A.rod((s*a, 14.7, za), (s*a, S5+.05, zf), .05, 6, 'grey'); A.rod((s*a, 14.7, zf), (s*a, S5+.05, za), .05, 6, 'grey')
        A.box(1.9, 2.1, 2.6, s*6.25, S3+1.0, -1.9, .04, 'grey'); A.rod((s*6.3, S3+2, -1.9), (s*6.3, S5+.1, -1.9), .42, 14, 'grey'); [A.box(.52, 1.3, .05, s*7.22, 13.45, z, .02, 'grey') if False else put(A, T(s*7.21, 13.5, z) @ RY(s*pi/2), lambda p: (p.box(.66, 1.4, .05, 0, 0, 0, .2, 'grey'), p.box(.5, 1.2, .05, 0, 0, .012, .18, 'dark'))) for z in (-1.3, -2.6)]
        for z in (6.1, 8.9): A.prism([(s*3.6, z-.05), (s*3.6, z+.05), (s*6.1, z+.05), (s*6.1, z-.05)][::s], S5-.25, S5+.03, 'grey')
        director(A, s*5.6, 19.6, -1.95, s*1.45, S5+.25); cheeks(A, s*5.2, S5+.25, 7.55); A.tube([(s*7.3, S5, -6.2), (s*7.3, 14.8, -6.2)], .07, 8, 'grey')
        # the round tub that hangs on her tower's side between the two
        A.lathe([(.3, 18.5), (.98, 18.95), (.98, 20.0), (.92, 20.0), (.92, 19.05), (0, 19.05)], s*3.05, 0, 5.9, 'y', 28, 'grey'); glasses(A, s*3.15, 19.05, 5.9, s*1.5); A.box(.5, .2, .7, s*3.3, 20.25, 5.9, .04, 'dark')
        # the walk below, abaft the funnel, and its stairs
    o = M([(3.3, -9.75), (4.9, -6.6)]); plate(A, o, 15.0, .14); q = [(4.8, -6.6), (3.25, -9.65), (-3.25, -9.65), (-4.8, -6.6)]; rail(A, q, 15.0)
    o = [(4.0, -10.3), (4.95, -7.2)]; A.prism(M([(4.0, -10.3), (4.0, -7.2)]), S2, S3, 'grey', bottom=False, top=False); plate(A, M([(4.1, -10.4), (4.1, -7.2)]), S3, .1); rail(A, [(4.0, -7.2), (4.0, -10.3), (-4.0, -10.3), (-4.0, -7.2)], S3)
    for s in (1, -1): A.rod((s*3.1, S3, -9.5), (s*3.1, S5, -9.0), .07, 8, 'grey'); A.stairs((s*3.6, S2, -12.6), (s*3.6, S3, -10.3), .66); A.stairs((s*3.9, S3, -9.9), (s*3.9, 15.0, -7.6), .62); A.stairs((s*4.9, 15.0, -7.4), (s*5.3, S5+.2, -4.9), .6)
    # the casing between them, second deck to this one, with its big louvre; the long bulwarked gallery that sweeps aft from the 5-inch
    B = P('Flag_Deck_House'); B.crease = 30; out.append(B); o = [(4.9, -7.2), (4.9, 4.7), (4.4, 9.6)]; B.prism(M(o), S2, S5+.05, 'grey', bottom=False, top=False); d = [(8.3, -7.15), (8.45, -5.2), (8.45, 5.0)]; 
    o = M([(8.0, -5.75), (8.5, -5.0), (8.5, 4.8), (7.2, 5.8)]); B.prism(o, S2, S3-.11, 'grey', bottom=False, top=False); plate(B, o, S3, .12); holes(B, 8.5, 11.75, (3.9, 2.0, -1.2, -3.6))
    for s in (1, -1):
        q = [(8.55, 1.9), (8.75, .6), (8.8, -1.0), (8.75, -4.2), (8.3, -5.3), (7.4, -5.8)]; top = lambda x, z: lerp(13.1, 13.35, min(1, max(0, (1.9-z)/5))); bul(B, [(s*x, z) for x, z in q], S3-.5, 13.45); rail(B, [(s*8.45, 4.7), (s*8.45, 2.0)], S3); put(B, T(s*4.93, 14.0, 1.7) @ RY(s*pi/2), louvre, 1.2, 1.7, 10)
        B.door(s*4.9, S3+.14, 7.4, 'x+' if s > 0 else 'x-', .8, 1.7); B.box(.9, 1.5, 1.9, s*6.9, S3+.7, 3.6, .05, 'grey') if False else B.prism([(s*a, z) for a, z in ((6.2, 2.6), (7.4, 2.6), (7.4, 4.3), (6.2, 4.3))][::s], S3, lambda x, z: S3+1.2+(4.3-z)*.45, 'grey', bottom=False)
        B.rod((s*9.0, S3-.15, -1.6), (s*8.95, S3+.65, -2.6), .08, 8, 'grey')


def tower(out):
    """Her tower: the long flat-sided base that runs aft into the forward funnel, the shaft over it with its after edge raked forward, the round head; the walks on it, each with its bulwark."""
    A = P('Tower'); A.crease = 32; out.append(A)
    nose = lambda hw, zf, zs, n=12: [(hw*math.cos(t), zs+(zf-zs)*math.sin(t)) for t in [pi/2*i/n for i in range(n+1)]]
    b = M([(2.3, -7.35), (2.46, -6.4), (2.46, 6.6)]+nose(2.46, 9.5, 6.75)); box(A, b, S3, TB)
    holes(A, 2.46, 22.85, (2.2, -1.7)); holes(A, 2.46, 20.63, (2.2, -1.7)); holes(A, 2.46, 18.3, (2.2,)); [A.door(s*2.46, S5+.38, 4.0, 'x+' if s > 0 else 'x-', .8, 1.7) for s in (1, -1)]
    for s in (1, -1): A.rungs(s*2.5, S5+.3, TB+.9, 1.2, 'x+' if s > 0 else 'x-', .42, .33, .1); A.rungs(s*2.5, S5+.3, TB+.3, .1, 'x+' if s > 0 else 'x-', .42, .33, .1) if False else None; A.rod((s*2.52, 18.5, -6.4), (s*2.52, 22.6, -6.4), .04, 5, 'grey')
    sh = lambda y: (lambda za, hw: M([(hw*.55, za), (hw*.93, za+.5), (hw, za+1.3), (hw, 6.9)]+nose(hw, lerp(9.5, 9.25, (y-TB)/7.7), 7.0)))(lerp(1.5, 3.05, (y-TB)/6.9), lerp(2.24, 2.1, (y-TB)/7.7))
    L = [TB, 25.9, 28.1, 30.3, TW]; A.loft([[(x, y, z) for x, z in sh(y)] for y in L], 'grey')
    for y in (25.55, 29.2): A.tube([(x*1.005, y, z) for x, z in sh(y)], .025, 4, 'grey', closed=True)
    # lights: five a side round her shaft at the upper walk, slits below it, one high up
    hw = 2.16
    for s in (1, -1):
        for z in (7.2, 5.9): slot(A, s*hw, 27.57, z, s*pi/2)
        for t in (.44, .93): slot(A, s*hw*math.cos(pi/2-t+.0) if False else s*hw*math.sin(t), 27.57, 7.0+2.38*math.cos(t), s*t)
        slot(A, s*hw*math.sin(1.2), 30.45, 7.0+2.3*math.cos(1.2), s*1.25); [A.cube(.5, .08, .05, s*2.24*math.sin(t), 24.95, 7.0+2.5*math.cos(t), 'dark') if False else put(A, T(s*2.22*math.sin(t), 24.95, 7.0+2.47*math.cos(t)) @ RY(s*t), P.cube, .46, .1, .05, 0, 0, .0, 'dark') for t in (.35, .8, 1.2)]
    A.tube([(2.24, TB, 5.6), (2.2, 28.2, 5.6), (2.2, 28.3, 5.4), (2.2, 28.3, 3.9)], .045, 6, 'grey')
    # the walk round her base's roof: a bulwark that comes to a blunt nose, dying into the casing's side aft
    w = [(2.38, .6), (2.9, 3.0), (3.05, 5.0), (3.05, 7.6), (2.35, 10.2), (1.2, 12.3)]; o = M(w); plate(A, o, TB, .27); bul(A, o, 23.15, 24.55, th=.08); A.prism(M([(1.5, 9.0), (1.9, 9.6), (1.7, 10.9), (1.0, 11.9)]), 22.9, 23.2, 'grey', top=False)
    pane(A, [(-1.15, 24.58, 12.32), (1.15, 24.58, 12.32), (1.15, 25.15, 12.6), (-1.15, 25.15, 12.6)]); [A.rod((x, 24.5, 12.28), (x, 25.2, 12.6), .03, 5, 'grey') for x in (-1.15, 0, 1.15)]
    for s in (1, -1): glasses(A, s*1.3, TB, 11.0, s*.5); A.box(.5, .7, .4, s*2.45, 23.85, 8.9, .05, 'grey'); A.lathe([(.05, 0), (.05, .9), (.17, 1.0), (.2, 1.2), (.1, 1.36), (0, 1.38)], s*2.75, TB+.25, 7.2, 'y', 14, 'grey')
    A.lathe([(.05, .95), (.05, .85), (.24, .8), (.27, .5), (.3, .2), (.4, .03), (.42, 0), (.36, 0), (0, .3)], 0, 21.75, 10.05, 'y', 24, 'brass'); A.rod((0, 22.7, 10.05), (0, 23.3, 10.05), .04, 6, 'grey')
    # a small balcony on her face, its rails
    o = M([(1.6, 8.6), (1.5, 9.9), (.9, 10.4)]); plate(A, o, 26.1, .5, 'grey'); rail(A, o[1:-1], 26.1, h=1.1, every=.8); A.lathe([(.05, 0), (.05, 1.0), (.3, 1.2), (.34, 1.3), (0, 1.3)], 0, 26.1, 10.1, 'y', 14, 'grey')
    # the long boom forward with the white dome in its railed cup
    A.loft([[(-w_, y0, z), (w_, y0, z), (w_, 29.35, z), (-w_, 29.35, z)] for w_, y0, z in ((.75, 28.1, 9.1), (.62, 28.55, 11.0), (.55, 28.9, 12.7))], 'grey'); A.lathe([(.5, 28.55), (1.15, 28.72), (1.42, 28.95), (1.45, 29.3), (1.38, 29.32), (0, 29.32)], 0, 0, 14.05, 'y', 36, 'grey')
    A.lathe([(.95, 29.3), (.95, 29.75)]+[(1.4*math.cos(t), 30.45+1.4*math.sin(t)) for t in [-.5+(pi/2+.5)*i/16 for i in range(17)]], 0, 0, 14.05, 'y', 40, 'grey'); rail(A, arc(0, 14.05, 1.42, -152, 152, 18), 29.3, h=.75, every=.9)
    for s in (1, -1): [A.rod((s*.56, y, 9.2), (s*.56, y, 12.8), .025, 4, 'grey') for y in (29.65, 29.95, 30.25, 30.5)]; [A.rod((s*.56, 29.3, z), (s*.56, 30.5, z), .03, 5, 'grey') for z in (10.3, 11.6, 12.8)]
    # the upper walk: dark wind screens round its blunt nose, its tail aft
    w = [(1.5, 1.9), (2.5, 2.9), (2.75, 5.4), (2.75, 7.9), (2.25, 10.6), (1.65, 11.9)]; o = M(w); plate(A, o, TW+.05, .2, 'deck'); bul(A, o, TW-.16, 32.28, closed=False, th=.07); q = [(2.75, 8.0), (2.25, 10.6), (1.65, 11.9), (-1.65, 11.9), (-2.25, 10.6), (-2.75, 8.0)]
    for (x0, z0), (x1, z1) in zip(q, q[1:]):                                          # the dark screen along it, clear of the bulwark, a post at each corner
        d = Vector((z0-z1, 0, x1-x0)).normalized()*-.07; (x0, z0), (x1, z1) = (x0+d.x, z0+d.z), (x1+d.x, z1+d.z); pane(A, [(x0, 31.62, z0), (x0, 32.24, z0), (x1, 32.24, z1), (x1, 31.62, z1)][::-1], .04); A.beam((x0, 31.3, z0), (x0, 32.34, z0), .07, .07, 'grey')
    A.box(1.5, .12, .9, 0, 31.05, 12.35, .03, 'grey'); [A.box(.3, .3, .3, s*.45, 31.26, 12.5, .06, 'grey') for s in (1, -1)]
    for s in (1, -1): glasses(A, s*1.5, TW+.05, 10.2, s*.5); glasses(A, s*2.55, TW+.05, 8.3, s*1.1); glasses(A, s*2.5, TW+.05, 3.6, s*2.2); A.rod((s*.55, TW, 10.6), (s*.3, TW+1.2, 10.4), .04, 5, 'grey')
    A.box(2.3, 2.3, 2.1, 0, 32.55, 3.3, .12, 'grey'); A.box(1.2, 1.9, 1.0, -1.9, 32.1, 8.4, .1, 'grey') if False else None
    # the boxes that listen, dark, on their stages
    for s in (1, -1):
        o = [(2.0, 3.4), (4.15, 3.9), (4.15, 7.0), (3.5, 7.7), (2.0, 7.9)]; plate(A, sd(o, s), TW+.08, .24); A.lathe([(.95, 0), (.9, .08), (.45, .12), (.45, .7), (0, .7)], s*3.2, TW+.09, 5.8, 'y', 24, 'dark'); bracket(A, (s*2.0, 5.8), (s*4.0, 5.8), TW-.16, 1.3, .1)
        e = [(2.55, 4.55), (3.3, 4.45), (3.85, 4.9), (3.85, 6.7), (3.3, 7.15), (2.55, 7.05)]; A.prism(sd(e, s), 31.8, 33.52, 'dark'); [A.tube([(a*1.0+s*.01, y, b) for a, b in sd(e, s)], .03, 4, 'dark', closed=True) for y in (31.84, 32.65, 33.48)]; [A.rod((s*a, 31.8, b), (s*a, 33.52, b), .03, 4, 'dark') for a, b in e[1:-1]]
        # the signal yards, rising aft from the walk; the horn
        A.beam((s*3.0, 31.95, 2.5), (s*7.0, 32.35, 2.3), .2, .13, 'grey'); [A.rod((s*lerp(3.0, 7, t), 32+.4*t, 2.45), (s*lerp(3.0, 7, t), 33.0+.1*t, 2.45), .03, 5, 'grey') for t in (.1, .42, .78)]; A.rod((s*3.3, 33.0, 2.45), (s*6.2, 33.1, 2.45), .02, 4, 'rail'); A.lathe([(.03, 0), (.03, 1.5), (0, 1.5)], s*5.0, 32.2, 2.4, 'y', 6, 'grey'); A.lathe([(.5, 0), (.52, .05), (0, .08)], s*5.0, 32.9, 2.4, 'y', 14, 'grey'); A.rod((s*6.8, 32.2, 2.4), (s*6.8, 33.1, 2.4), .09, 7, 'grey')
        A.lathe([(.24, .2), (.46, 0), (.48, 0), (.3, .25), (.17, .6), (.15, 1.0), (.2, 1.02), (.2, 2.5), (0, 2.5)], s*2.7, 29.02, 6.5, '-z', 16, 'grey'); A.beam((s*2.1, 29.0, 4.9), (s*2.7, 29.0, 4.9), .1, .2, 'grey')
        [wire(A, (s*x, 32.05, 2.4), (s*(x+.6), 15.0, -.4+.3*k), .2, .012) for k, x in enumerate((4.3, 5.1, 5.9))]
        [wire(A, (s*x, 31.0, 12.0), (s*(x*1.6), 18.3, 20.6+x), .25, .014) for x in (.5, 1.5)]
    o = [(.95, .3), (1.1, 3.2)]; plate(A, M(o), 29.05, .24, 'grey'); rail(A, [(1.05, 2.9), (.9, .4), (-.9, .4), (-1.05, 2.9)], 29.05, h=.95); A.beam((0, 27.9, 2.6), (0, 28.85, .9), .3, .1, 'grey'); A.beam((.8, 31.0, 2.4), (.8, 31.0, .7), .24, .22, 'grey'); A.beam((-.8, 31.0, 2.4), (-.8, 31.0, .7), .24, .22, 'grey')
    # her round head, narrowing, its two hoops and steps, the long box of the fire director across it under the open-work dish
    A.box(1.3, 1.9, 1.1, -1.95, 32.15, 8.3, .1, 'grey')
    C = P('Tower_Head'); C.crease = 32; out.append(C); ring = lambda y: (lerp(1.95, 1.62, (y-31.1)/5.3), lerp(7.28, 7.45, (y-31.1)/5.3))
    C.loft([[(r*math.cos(t), y, z+r*math.sin(t)) for t in [2*pi*i/40 for i in range(40)]] for y, (r, z) in [(y, ring(y)) for y in (31.1, 33.9, 35.2)]], 'grey', caps=False); [C.ring(ring(y)[0]+.02, .035, 0, y, ring(y)[1], 'y', 40, 5, 'grey') for y in (32.65, 34.0)]; [C.port(s*1.72, 35.0, 7.6, 'x+' if s > 0 else 'x-', .13) for s in (1, -1)]
    main_director(C, 0, 35.1, 7.45, 1)


def main_director(C, x, y, z, fd):
    """Her Mk 38: a round house on the tower's head, the rangefinder's box out through it either side, the half-drum of its aerial on four splayed legs over the roof."""
    with C.at(T(x, y, z) @ RY(0 if fd > 0 else pi)):
        o = M([(1.15, -1.75), (1.65, -1.2), (1.7, .5), (1.35, 1.5), (.7, 1.75)]); c_ = lambda r, y: [(r*math.cos(2*pi*i/40), y, r*math.sin(2*pi*i/40)) for i in range(40)]; C.loft([c_(1.66, 0), c_(1.58, 1.3)], 'grey', caps=False); C.prism([(a, b) for a, _, b in c_(1.6, 0)][::-1], 1.28, 1.34, 'grey', bottom=False); C.beam((0, .95, .8), (0, .95, 1.72), 1.0, .8, 'grey')
        C.beam((-4.7, 1.05, .05), (4.7, 1.05, .05), 1.02, .98, 'grey'); [C.box(.05, .7, .7, s*4.72, 1.05, .05, .02, 'grey') for s in (1, -1)]; [C.cube(.34, .44, .04, s*4.35, 1.05, .565, 'dark') for s in (1, -1)]; [C.box(.5, .5, .2, s*a, .95, 1.72 if a < .5 else 1.3, .05, 'grey') for s in (1, -1) for a in (1.35,)]; C.cube(.3, .4, .05, 0, .95, 1.78, 'dark')
        rail(C, [(s_*4.6, .5) for s_ in (-1, -.36)], 1.56, h=.22, every=.8); rail(C, [(s_*4.6, .5) for s_ in (.36, 1)], 1.56, h=.22, every=.8)
        q = [(a, b) for a, b in o[1:] if b < 1]+[]; rail(C, [(1.5, -1.1), (.9, -1.65), (-.9, -1.65), (-1.5, -1.1)], 1.45, h=.9, every=.9)
        for s in (1, -1):
            for a, b in ((1.2, .9), (1.2, -.6), (.55, .3)): C.rod((s*a, 1.45, b), (s*1.25, 2.55, .25), .05, 6, 'grey')
            C.box(.35, .5, .5, s*1.35, 2.7, .1, .05, 'grey')
        n = 14; L = 1.78; c0 = 2.98                                                        # a leaf in section, blunt at its fore edge: the closed half-drum on its frames
        sec = [(c0+.52*math.sin(t)+.1*math.cos(t), .1+1.22*math.cos(t)) for t in [pi*i/n for i in range(n+1)]]+[(c0-.5*math.sin(t)*(1 if math.cos(t) > -.2 else .55)+.1*math.cos(t), .1+1.22*math.cos(t)) for t in [pi-pi*i/n for i in range(1, n)]]
        C.loft([[(x, a, b) for a, b in sec] for x in (-L, L)], 'grey')
        for k in range(0, 7): C.tube([(lerp(-L, L, k/6), a, b) for a, b in sec[:n+1]], .03, 4, 'grey')
        C.rungs(0, 1.45, 2.3, -1.75, 'z-', .9, .4, .05)


# ---- her funnels ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def funnel(p, hw, zf, za, y0, yc, top, low, zt, zq):
    """The hood of a funnel: an oval pipe rounded over forward, its dark mouth raked down aft. `zf`, `za` its ends; `yc` where its walls end, `top` its crown at z `zt`, `low` the lip's after end at `zq`."""
    n = 44; o = oval_(0, 1, -1, 1, n, 2.35); zc, hl = (zf+za)/2, (zf-za)/2
    lid = lambda z: yc+(low-yc)*math.sqrt(max(0, 1-((zq-z)/(zq-za))**2)) if z < zq else lerp(low, top, max(0, min(1, (z-zq)/(zt-zq)))) if z <= zt else yc+(top-yc)*math.sqrt(max(0, 1-((z-zt)/(zf-zt))**2))
    rows = []
    for k in (0, .22, .42, .58, .72, .83, .91, .965, 1.0):                           # walls that turn over into the lid, ring by ring
        s = math.cos(k*pi/2)**.62 if k < 1 else 0; R = []
        for x, z in o:
            f = lerp(.0, 1, k); g = 1 if k < .42 else max(.02, math.sqrt(max(0, 1-((k-.42)/.58)**2.4))); zz = zc+z*hl*g; R.append((x*hw*g, min(lid(zz), yc+(lid(zz)-yc)*min(1, k/.42)**.9 if k < .42 else lid(zz)-.0), zz))
        rows.append(R)
    p.loft([[(x, y0, z) for x, _, z in rows[0]]]+rows[:1]+rows[1:], 'grey', caps=False)
    a = math.atan2(top-low, zt-zq); zm = lerp(zq, zt, .5); ym = lid(zm); hl2 = (zt-zq)/2/math.cos(a)
    with p.at(T(0, ym, zm) @ RX(-a)):
        e = [(x*(hw*.84), z*hl2) for x, z in o]; k_ = lambda f, y: [(x*f, y, z*f) for x, z in e]; p.loft([k_(1.05, -.25), k_(1.05, .04), k_(1.0, .1), k_(1.0, .46), k_(1.03, .48), k_(1.03, .56), k_(.95, .56), k_(.95, .1)], 'dark', caps=False); p.add(k_(.96, .2), [tuple(range(n))[::-1]], 'black'); p.add(k_(.96, .19), [tuple(range(n))], 'black')
        for t in (-.6, -.3, 0, .3, .6): x = hw*.84*math.sqrt(1-t*t)*.95; p.beam((-x, .42, hl2*t), (x, .42, hl2*t), .07, .14, 'dark')
        p.beam((0, .42, -hl2*.93), (0, .42, hl2*.93), .07, .16, 'dark')
    return lid


def gallery(p, hw, zf, za, y, d=.42, n=44, legs=18):
    """The narrow walk round a funnel: its plate on webs, a light rail."""
    o = oval_(0, hw, za, zf, n, 2.35); q = oval_(0, hw+d, za-d, zf+d, n, 2.35); p.loft([[(x, y-.08, z) for x, z in o], [(x, y-.08, z) for x, z in q], [(x, y, z) for x, z in q], [(x, y, z) for x, z in o]], 'grey', caps=False)
    for i in range(0, n, max(1, n//legs)): (a, b), (c, e) = o[i], q[i]; p.add([(a, y-.08, b), (c, y-.08, e), (a, y-1.0, b)], [(0, 1, 2), (2, 1, 0)], 'grey')
    lines_on(p, [(x*.99, z) for x, z in q]+[(q[0][0]*.99, q[0][1])], y, h=1.0, every=1.1)


def funnels(out):
    A = P('Funnel_Forward'); A.crease = 34; out.append(A); hw, zf, za = 2.05, .55, -7.2
    A.prism(oval_(0, hw, za, zf, 44, 2.35), TB, 24.6, 'grey', bottom=False, top=False); funnel(A, hw, zf, za, 24.5, 24.9, 28.2, 26.55, -1.3, -5.7); gallery(A, hw, zf, za, 24.25, .36); A.prism(oval_(0, hw+.2, za-.2, zf+.2, 44, 2.35), TB, 24.18, 'grey', bottom=False); A.rod((0, 25.2, -6.9), (0, 26.1, -7.5), .2, 12, 'dark')
    o = [(2.3, -7.3), (2.45, 1.0)]; [rail(A, [(s*2.36, -6.3), (s*2.36, 1.2)], TB, every=1.6) for s in (1, -1)]
    # the two long outriggers on its after corners, a tall whip on each
    for s in (1, -1):
        A.beam((s*2.1, 23.42, -6.8), (s*3.1, 23.42, -11.6), .5, .16, 'grey'); [A.rod((s*2.1, 21.8, -7.2), (s*(2.7+e), 23.35, -9.9), .07, 6, 'grey') for e in (-.15, .1)]; A.lathe([(.12, 0), (.12, .6), (.05, .7), (.03, 7.6), (0, 7.6)], s*2.75, 23.5, -9.6, 'y', 10, 'grey'); A.rod((s*2.2, 25.4, -7.1), (s*2.75, 24.1, -9.6), .02, 4, 'rail')
        A.rod((s*2.52, TB-.6, -3.9), (s*2.52, 23.2, -2.9), .08, 7, 'grey')
    C = P('Funnel_After'); C.crease = 34; out.append(C); h2, z1, z0 = 2.5, -23.72, -33.1
    C.prism(oval_(0, h2, z0, z1, 48, 2.5), S3-.05, 22.95, 'grey', bottom=False, top=False); C.prism(oval_(0, h2, z0, z1, 48, 2.5), 22.95, 22.96, 'grey', bottom=False); gallery(C, h2-.02, z1, z0, 22.95, .22, 44, 0 or 1)
    h3, f3, a3 = 2.1, -24.15, -32.5; C.prism(oval_(0, h3, a3, f3, 44, 2.35), 22.9, 24.35, 'grey', bottom=False, top=False); funnel(C, h3, f3, a3, 24.3, 24.5, 27.35, 25.2, -26.0, -31.2); gallery(C, h3, f3, a3, 24.0, .32)
    for s in (1, -1):
        C.rungs(s*1.2, S3+.3, 22.9, z0+.05, 'z-', .42, .33, .12) if s > 0 else None; put(C, T(s*2.4, 13.4, -32.2) @ RY(s*2.0), louvre, 1.1, 1.4, 9); C.rungs(s*1.7, S3+.3, 23.0, z1-.2, 'z+', .42, .33, .12) if s > 0 else None
        C.tube([(s*2.54, 14.0, -28.8), (s*2.54, 20.5, -28.8)], .03, 5, 'grey'); C.box(.3, .5, .5, s*2.6, 19.4, -30.6, .05, 'grey')
    # the round hoop low on it
    C.tube([(x*1.006, 17.4, -28.41+(z+28.41)*1.003) for x, z in oval_(0, h2, z0, z1, 48, 2.5)], .03, 4, 'grey', closed=True)
    # the bar across its shoulders ahead of the cap, the white dome in the middle, a whip on each end
    z, y = -22.85, 27.6; C.beam((-4.7, y, z), (4.75, y, z), .85, .62, 'grey'); rail(C, [(-4.6, z+.36), (4.65, z+.36)], y+.3, h=1.0, every=1.5); rail(C, [(-4.6, z-.36), (4.65, z-.36)], y+.3, h=1.0, every=1.5)
    for s in (1, -1):
        C.lathe([(.16, 0), (.16, 1.0), (.06, 1.1), (.05, 6.0), (.14, 6.05), (.14, 6.3), (0, 6.35)], s*4.35, y+.3, z, 'y', 10, 'grey'); C.rod((s*3.2, y-.3, z), (s*2.0, 23.0, z-1.3), .09, 7, 'grey'); C.rod((s*1.5, y-.3, z), (s*1.9, 23.0, z-1.3), .07, 7, 'grey'); C.rod((s*.9, y-.3, z), (s*.9, 25.4, z-1.9), .06, 6, 'grey')
    C.beam((0, y, z), (0, y, z+.9), 1.4, .5, 'grey'); zd = -22.2; C.lathe([(.7, y-.75), (1.3, y-.45), (1.34, y+.3), (1.26, y+.34), (.95, y+.36), (.95, y+.7)]+[(1.36*math.cos(t), y+1.55+1.36*math.sin(t)) for t in [-.5+(pi/2+.5)*i/16 for i in range(17)]], 0, 0, zd, 'y', 40, 'grey'); C.lathe([(0, y-.75), (.7, y-.75)], 0, 0, zd, 'y', 40, 'grey'); rail(C, arc(0, zd, 1.34, -130, 130, 16), y+.3, h=.7, every=.9)


# ---- her masts ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def foremast(out):
    """Four legs, dark, over her forward funnel: two near upright behind the tower, two raked aft astride the funnel; the broad platform on them, its radars, the tall pole."""
    A = P('Foremast'); A.crease = 34; out.append(A); D = 'dark'; Y = 39.15
    F = lambda y: (0, y, lerp(1.45, 1.75, (Y-y)/10)); R = lambda s, y: (s*lerp(2.35, 3.1, (Y-y)/15.4), y, lerp(-1.6, -4.1, (Y-y)/15.4)); E = (36.05, 32.55, 29.05); A.rod(F(28.8), F(Y), .27, 14, D)
    for s in (1, -1):
        A.rod(R(s, 23.45), R(s, Y), .22, 12, D); b = (s*2.35, Y-.1, -6.2); A.rod(b, R(s, 32.6), .14, 9, D); A.rod((s*2.35, Y-.1, -4.2), R(s, 36.05), .11, 8, D); q = tuple(lerp(u, v, (Y-.1-36.05)/(Y-.1-32.6)) for u, v in zip(b, R(s, 32.6))); A.rod(R(s, 36.05), q, .1, 8, D); A.rod(q, (q[0], Y, q[2]), .08, 7, D); A.rod(q, (s*5.4, Y-.05, -3.9), .08, 7, D)
        for y in E: A.rod(F(y), R(s, y), .1, 8, D); A.rod(F(y), R(s, y+3.35), .1, 8, D)
        A.rod(F(36.3), (s*2.1, Y-.15, 4.3), .09, 7, D); A.rod(R(s, 36.2), (s*.4, Y-.1, .6), .08, 7, D); A.beam((s*2.4, 23.35, -4.1), (s*3.6, 23.35, -4.1), .7, .12, 'grey')
    for y in E: A.rod(R(1, y), R(-1, y), .1, 8, D)
    for a, b in ((Y, 36.05), (36.05, 32.55), (32.55, 29.05)): A.rod(R(1, a), R(-1, b), .07, 7, D); A.rod(R(-1, a), R(1, b), .07, 7, D)
    A.rungs(0, 24.0, 29.0, 1.15, 'z-', .42, .36, .1); A.rungs(0, 29.0, Y, 1.25, 'z-', .4, .36, .1)
    # the platform: open beams, pointed forward, its arms out on either side, each with its stub aerial
    for s in (1, -1):
        for a, b in (((s*.4, 6.4), (s*2.4, 3.0)), ((s*2.4, 3.0), (s*2.45, -6.35)), ((s*.9, 5.4), (s*.9, -6.2))): A.beam((a[0], Y+.1, a[1]), (b[0], Y+.1, b[1]), .2, .28, D)
        A.beam((s*1.0, Y+.12, 2.25), (s*7.1, Y+.05, 2.25), .2, .2, D); A.beam((s*1.0, Y+.12, -3.9), (s*8.55, Y+.02, -3.9), .22, .22, D); A.rod((0, 36.9, 1.5), (s*4.9, Y, 2.25), .09, 7, D)
        for x, z, h in ((6.6, 2.25, 2.6), (3.2, 2.25, 1.6), (8.0, -3.9, 1.6), (5.2, -3.9, 4.4)): A.rod((s*x, Y+.1, z), (s*x, Y+h, z), .08, 7, D)
    for z in (4.3, 2.6, 1.0, -.9, -2.6, -4.4, -6.3): w = 2.4 if z < 3 else 1.5; A.beam((-w, Y+.1, z), (w, Y+.1, z), .16, .22, D)
    A.prism(M([(.9, -6.2), (.9, 4.4), (.35, 6.2)]), Y+.2, Y+.25, D)
    # the big air-search aerial on its tapered post, the lesser one before it
    A.lathe([(1.15, 0), (1.15, .1), (.5, .12), (.62, .14), (.4, 1.7), (0, 1.7)], 0, Y+.28, -.95, 'y', 24, D); sps49(A, 0, 41.05, -.95, -.2)
    A.lathe([(.7, 0), (.7, .1), (0, .1)], 0, Y+.28, 2.3, 'y', 22, D); A.lathe([(.2, .1), (.2, .6), (.36, .65), (.36, .95), (.2, 1.0), (.2, 1.2), (0, 1.2)], 0, Y+.28, 2.3, 'y', 18, 'grey')
    with A.at(T(0, 40.75, 2.2) @ RY(.5)):
        n = 8; C_ = [(-.35+1.5*t, -.15-.34*math.sin(pi*t*.8)) for t in [i/n for i in range(n+1)]]; wd = lambda t: .3+.75*math.sin(pi*min(1, .18+t*.66)); g = lambda u, t: (u*wd(t), -.35+1.5*t, -.15-.34*math.sin(pi*t*.8)+.22*u*u)
        v = [g(u, i/n) for i in range(n+1) for u in (-1, -.5, 0, .5, 1)]; fs = [(5*i+k, 5*i+k+1, 5*i+k+6, 5*i+k+5) for i in range(n) for k in range(4)]; A.add(v, fs, 'grey'); A.add([(x, y, z-.05) for x, y, z in v], [q[::-1] for q in fs], 'grey'); A.tube([g(1, i/n) for i in range(n+1)]+[g(-1, 1-i/n) for i in range(n+1)], .035, 5, 'grey', closed=True)
        A.beam((0, -.3, -.3), (0, -.25, 1.0), .2, .16, 'grey'); A.box(.6, .42, .24, 0, .0, 1.0, .06, 'grey'); A.rod((0, -.6, 0), (0, -.2, 0), .18, 10, 'grey')
    # the pole right aft
    z = -4.75; A.rod((0, Y, z), (0, 50.0, z), .11, 9, D); [A.rod((s*1.6, Y+.2, -6.1), (0, 43.3, z), .07, 6, D) for s in (1, -1)]; A.rod((0, 49.95, z-.7), (0, 49.95, z+.7), .09, 7, D); [A.lathe([(.11, 0), (.19, .1), (.19, .9), (.11, 1.0)], 0, v, z, 'y', 12, D) for v in (42.6, 44.3, 46.6, 48.2)]


def sps49(p, x, y, z, yaw=0.0):
    """Her SPS-49: a curved frame of close bars, cut off at its lower corners, hard over a box of a head; the feed out ahead on its arm, a weight out behind."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.3, -.1), (.3, .28), (.42, .3), (.42, .5), (0, .52)], ax='y', seg=20, mat='grey'); p.box(.75, .5, .9, 0, .72, 0, .06, 'grey'); p.box(1.1, .8, 1.5, 0, .72, -1.7, .08, 'grey'); p.beam((0, .72, 0), (0, .72, -1.2), .4, .3, 'grey'); W, H = 3.65, 3.1; f = lambda u, v: -.75+u*u*.05+.07*(v-1.2)**2; g = lambda u, v: (u, .35+v, f(u, v))
        o = [(-W, 1.15), (-W, H), (W, H), (W, 1.15), (1.7, 0), (-1.7, 0)]; ed = []
        for (a, b), (c, d) in zip(o, o[1:]+o[:1]): ed += [g(lerp(a, c, i/8), lerp(b, d, i/8)) for i in range(8)]
        p.tube(ed, .055, 6, 'grey', closed=True); w = lambda v: W if v > 1.15 else lerp(1.7, W, v/1.15); [p.tube([g(w(v)*(2*i/8-1), v) for i in range(9)], .034, 4, 'grey') for v in [H*k/19 for k in range(1, 19)]]
        for u in (-2.9, -1.75, -.6, .6, 1.75, 2.9): lo = max(0, (abs(u)-1.7)/1.95*1.15); p.tube([(a, b, c-.09) for a, b, c in [g(u, lerp(lo, H, k/5)) for k in range(6)]], .065, 5, 'grey')
        p.tube([(a, b, c-.12) for a, b, c in [g(-W+2*W*i/8, 1.55) for i in range(9)]], .06, 5, 'grey'); [p.rod((s*.3, .9, -.4), g(s*1.75, 1.5), .06, 6, 'grey') for s in (1, -1)]
        p.beam((0, .6, .3), (0, .72, 2.5), .3, .22, 'grey'); p.box(.5, .35, .5, 0, .5, 2.4, .05, 'grey'); v = [(-.62, .6, 2.5), (.62, .6, 2.5), (.45, 1.9, 2.05), (-.45, 1.9, 2.05)]; p.tube(v, .05, 5, 'grey', closed=True); [p.rod(tuple(lerp(a, b, t) for a, b in zip(v[0], v[3])), tuple(lerp(a, b, t) for a, b in zip(v[1], v[2])), .03, 4, 'grey') for t in (.15, .3, .45, .6, .75, .9)]


def mainmast(out):
    """A pole that stands on a strut raked down from the after funnel and is stayed by two legs up off its shoulders: its crow's nest and dish, the yard, the gaff."""
    A = P('Mainmast'); A.crease = 34; out.append(A); h = (0, 34.0, -38.5); e = (0, 23.3, -39.4); [None]
    A.tube([e, (0, 28.4, -39.2), (0, 33.6, -38.9)], .17, 12, 'grey')
    for s in (1, -1):
        A.tube([(s*2.9, 23.1, -30.6), (s*.12, 33.6, -38.3)], .17, 12, 'grey'); A.rod(e, (s*2.9, 23.1, -30.7), .08, 7, 'grey'); A.rod(e, (s*.75, 13.0, -33.2), .15, 11, 'grey') if False else None; A.rod((s*2.0, 26.4, -33.1), (0, 28.0, -39.2), .07, 7, 'grey'); A.rod((s*2.0, 26.4, -33.1), e, .07, 7, 'grey'); A.rod((s*1.15, 29.7, -35.7), (0, 30.4, -39.1), .07, 7, 'grey')
        A.rod((s*1.15, 29.7, -35.7), (0, 32.2, -39.0), .05, 6, 'grey'); A.beam((s*2.2, 23.05, -30.6), (s*3.5, 23.05, -30.6), .5, .14, 'grey')
    A.rod((0, 15.9, -33.15), e, .17, 12, 'grey'); A.beam((-2.0, 26.4, -33.1), (2.0, 26.4, -33.1), .1, .1, 'grey'); A.rod((-1.15, 29.7, -35.7), (1.15, 29.7, -35.7), .07, 7, 'grey'); [A.rod((s*.2, 23.3, -39.55), (s*.2, 33.6, -39.1), .03, 4, 'grey') for s in (1, -1)]; [A.rod((-.2, y, lerp(-39.55, -39.1, (y-23.3)/10.3)), (.2, y, lerp(-39.55, -39.1, (y-23.3)/10.3)), .016, 3, 'grey') for y in [23.6+.36*i for i in range(28)]]
    o = M([(1.0, -42.0), (1.05, -41.0), (.8, -37.0)]); plate(A, o, 34.0, .2, 'dark'); rail(A, o+o[:1], 34.0, h=.9, every=1.0); A.beam((0, 33.7, -36.8), (0, 33.7, -42.2), .24, .4, 'grey')
    # the yard, its stubs; the halyards down to the deck; the gaff
    y, z = 34.25, -38.6; A.rod((-4.75, y, z), (5.0, y, z), .11, 9, 'grey')
    for s in (1, -1): A.rod((s*4.75, y, z), (s*4.75, y+.9, z), .05, 6, 'grey'); A.lathe([(.28, 0), (.3, .05), (0, .08)], s*4.75, y+.55, z, 'y', 14, 'grey'); A.rod((s*2.9, y-.05, z), (0, 32.6, -38.7), .06, 6, 'grey'); [wire(A, (s*x, y, z), (s*(x*.45+1.2), 13.4, -37.6), .25, .012) for x in (2.6, 3.4, 4.2)]; A.rod((s*.15, 28.4, -39.1), (s*.4, 31.3, -43.2), .05, 6, 'grey')
    A.rod((0, 28.6, -39.3), (0, 31.3, -43.2), .06, 7, 'grey'); A.rod((0, 30.4, -36.2), (0, 30.35, -42.0), .05, 6, 'grey'); A.rod((0, 31.3, -43.2), (.0, 13.0, -45.0), .012, 4, 'rail')
    # the topmast with its little nest, the two lights; the cross-armed aerials on their pole
    z = -37.4; A.rod((0, 33.9, z-.2), (0, 37.0, z-.1), .16, 10, 'grey'); A.lathe([(.25, 36.5), (.7, 36.95), (.7, 37.0), (0, 37.0)], 0, 0, z, 'y', 20, 'grey'); [A.rod((.68*math.cos(a), 37.0, z+.68*math.sin(a)), (1.0*math.cos(a), 38.2, z+1.0*math.sin(a)), .03, 5, 'grey') for a in [2*pi*i/6 for i in range(6)]]; A.ring(1.0, .035, 0, 38.2, z, 'y', 24, 5, 'grey')
    A.lathe([(.14, 37.0), (.14, 38.6), (.3, 38.7), (.3, 39.2), (.2, 39.25), (.2, 39.35), (.36, 39.4), (.36, 39.95), (0, 40.0)], 0, 0, z, 'y', 18, 'grey'); A.tube([(0, 37.2, -38.3), (0, 41.3, -38.6)], .07, 8, 'grey')
    for v in (41.2, 40.1): A.rod((0, v, -39.6), (0, v, -37.5), .04, 6, 'grey'); [A.rod((0, v-.35, q), (0, v+.35, q), .035, 5, 'grey') for q in (-39.6, -39.0, -38.0, -37.5)]; [A.rod((-.35, v, q), (.35, v, q), .035, 5, 'grey') for q in (-39.6, -37.5)]
    # the round dish abaft it that talks to her drones
    A.lathe([(.6, 34.0), (.34, 35.0), (.3, 35.5), (0, 35.5)], 0, 0, -40.4, 'y', 20, 'grey'); A.box(.7, .8, .9, 0, 35.9, -40.4, .1, 'grey'); A.beam((0, 36.1, -40.4), (0, 36.6, -41.2), .5, .4, 'grey')
    with A.at(T(0, 36.5, -41.5) @ RY(pi) @ RX(-.06)):
        R = 1.36; f = lambda q: .42*(q/R)**2; A.lathe([(0, -.03)]+[(R*t, f(R*t)-.03) for t in (.3, .6, .85, 1)]+[(R*t, f(R*t)) for t in (1, .85, .6, .3, 0)], seg=36, mat='grey'); A.ring(R, .035, 0, 0, f(R), 'z', 36, 5, 'grey'); A.rod((0, 0, 0), (0, 0, .9), .04, 6, 'grey'); A.cube(.16, .16, .12, 0, 0, .92, 'grey'); [A.rod((R*math.cos(a), R*math.sin(a), f(R)), (0, 0, .9), .018, 4, 'grey') for a in (.5, 2.6, 4.7)]


# ---- her missile decks, and what is abaft them ------------------------------------------------------------------------------------------------------------------------------------------------
QP, HD, TH = 14.15, 13.55, 17.8                                                  # the deck her forward Tomahawks lie on, the Harpoons' one step lower, the roof her after Phalanx stand on
BOX = [(5.55, QP+.02, -13.3, pi/2), (5.55, QP+.02, -16.35, pi/2), (6.3, S3+.02, -38.75, .5), (6.35, S3+.02, -43.55, .5)]
PX = [(5.2, S5+2.05, 7.55), (5.05, TH+1.2, -20.75)]
HARPOONS = []


def missiles(out):
    A = P('Missile_Deck'); A.crease = 30; out.append(A)
    w = 12.95; o = M([(3.6, -19.1), (w, -19.1), (w, -11.1), (3.6, -11.1)]) if False else [(-w, -19.05), (-w, -11.1), (w, -11.1), (w, -19.05)][::-1]; plate(A, o, QP, .2); [A.tube([(s*(w+.02), QP-.02, -19.05), (s*(w+.02), QP-.02, -11.1)], .07, 6, 'grey') for s in (1, -1)]
    for z in (-11.1, -19.05): A.beam((-w, QP-.2, z), (w, QP-.2, z), .14, .4, 'grey')
    A.prism(M([(8.5, -30.0), (8.5, -12.0)]), S2, HD-.1, 'grey', bottom=False, top=False); A.prism(M([(8.3, -20.0), (8.3, -12.0)]), HD-.2, QP-.15, 'grey', bottom=False, top=False)
    d = [(4.6, -31.2), (9.1, -29.75), (9.1, -19.0)]; plate(A, M(d), HD, .16); HARPOONS.clear()
    for s in (1, -1):
        rail(A, [(s*9.0, -19.2), (s*9.0, -29.7), (s*5.0, -31.0)], HD, heavy=True); rail(A, [(s*(w-.4), -11.2), (s*7.4, -11.2)], QP, every=1.6); rail(A, [(s*12.0, -11.2), (s*3.4, -11.2)], QP, every=1.8) if False else None
        for i in range(8): z = lerp(-11.6, -18.6, i/7); A.beam((s*8.4, QP-.34, z), (s*(w-.08), QP-.34, z), .12, .3, 'grey'); A.prism([(s*8.5, z-.04), (s*8.5, z+.04), (s*11.6, z+.04), (s*11.6, z-.04)][::s], lambda x, _: QP-.5-max(0, (11.6-abs(x))*.25), QP-.48, 'grey') if False else None
        for x, v, z, a in BOX[:2]: um.abl_bed(A, s*x, QP, z, s*a)
        for x, v, z, a in BOX[2:]: um.abl_bed(A, s*x, S3, z, s*a)
        for z in (-25.05, -27.95): HARPOONS.extend(um.harpoon(A, s*5.9, HD, z, s*pi/2, .5, 2, .78, 5.2, 2.15)); A.box(1.5, 1.3, 1.3, s*5.9, HD+.65, z, .12, 'grey')
        A.box(.12, 2.4, 2.0, s*3.1, HD+1.2, -25.0, .04, 'grey'); A.stairs((s*6.6, S3, -33.0), (s*6.6, HD, -31.0), .66) if False else None
        holes(A, 8.5, 12.1, (-21.9,)) if s > 0 else None; [put(A, T(s*8.52, 11.9, z) @ RY(s*pi/2), louvre, .9, .34, 3, 'dark') for z in (-23.2, -24.6)]; A.door(s*8.5, S2+.14, -19.6, 'x+' if s > 0 else 'x-', .8, 1.7); A.box(.3, .6, .7, s*8.65, 12.8, -25.6, .04, 'grey')
        A.stairs((s*3.9, HD, -28.6), (s*3.4, TH-1.9, -25.4), .6) if False else None
        # the screened gallery under the missile deck's edge, posts under it
        g = [(8.5, -11.9), (11.0, -12.4), (13.4, -12.95), (13.55, -13.4), (13.55, -18.6), (13.4, -19.1), (11.0, -20.0), (8.5, -20.6)][::-1]; g = [(8.5, -20.4), (11.6, -19.7), (11.9, -19.0), (11.9, -13.2), (11.3, -12.5), (8.5, -12.3)]; plate(A, sd(g, s), 11.2, .12); bul(A, sd(g, s), 11.1, 12.3); [A.rod((s*11.5, S1, z), (s*11.5, 11.1, z), .07, 8, 'grey') for z in (-14.0, -18.2)]
        [A.box(.7, .35, 1.9, s*8.9, 12.0, z, .04, 'grey') for z in (-14.4, -17.0)]; A.door(s*8.5, 11.3, -15.7, 'x+' if s > 0 else 'x-', .8, 1.7) if False else None; A.rod((s*11.98, 11.3, -16.9), (s*12.0, 12.2, -18.1), .08, 7, 'grey')
    H = P('Phalanx_House'); H.crease = 30; out.append(H); o = [(-8.2, -23.2), (-8.2, -18.15), (8.2, -18.15), (8.2, -23.2)][::-1]; box(H, o, HD-.05, TH); q = o+o[:1]; rail(H, [(x*.99, lerp(-20.7, z, .985)) for x, z in q], TH, every=1.7)
    for s in (1, -1): cheeks(H, s*5.05, TH, -20.75, 1.18); H.door(s*3.0, QP+.1, -18.15, 'z+', .8, 1.7); H.stairs((s*3.6, S3+.95, -28.0), (s*3.6, TH, -23.4), .66) if False else None
    # the long after deck on its side houses, set in under it
    D = P('After_Missile_House'); D.crease = 30; out.append(D); o = M([(8.4, -36.1), (8.4, -30.0)]); D.prism(o, S2, S3-.19, 'grey', bottom=False, top=False)
    o = M([(W0(-53.0)+.06, -53.0), (11.05, -38.94), (11.05, -29.0)]); plate(D, o, S3, .2)
    for s in (1, -1): rail(D, [(s*9.3, -29.1), (s*10.97, -29.1), (s*10.97, -38.95), (s*(W0(-51.2)), -51.2)], S3, heavy=True); D.beam((s*8.4, S3-.3, -32.5), (s*10.9, S3-.3, -32.5), .12, .24, 'grey'); D.beam((s*8.4, S3-.3, -30.0), (s*10.9, S3-.3, -30.0), .12, .24, 'grey'); rail(D, [(s*3.2, -29.9), (s*3.2, -36.0)], S3) if False else None


def after(out):
    """Her after control: the raked house and round tower of the main director, the two tall cans before it, the last of her Mk 37s in its round stage right aft."""
    A = P('After_Control'); A.crease = 32; out.append(A)
    f = lambda y: lerp(0, 1, (y-S3)/6.0)
    ring = lambda y: [(x*lerp(1, .72, f(y)), lerp(-43.9, -44.25, f(y))+z*lerp(1, .74, f(y))) for x, z in M([(1.55, -2.7), (2.35, -1.75), (2.45, -.4), (2.4, 1.3), (1.5, 2.55), (.6, 2.8)])]
    L = [S3, 14.8, 17.2, 18.6]; rr = [[(x, y, z) for x, z in ring(y)] for y in L]; A.loft(rr, 'grey', caps=False)
    R0, zc = 1.62, -44.15; n = 40; A.lathe([(1.75, 18.4), (R0, 20.2)], 0, 0, zc, 'y', 40, 'grey'); [A.ring(r+.02, .035, 0, y, zc, 'y', 40, 5, 'grey') for y, r in ((18.75, 1.74), (17.0, 1.92))]
    A.box(1.5, 1.45, 1.5, 0, 17.1, -46.6, .08, 'grey'); main_director(A, 0, 19.55, zc, -1)
    for s in (1, -1): slot(A, s*1.45, 17.35, -45.35, s*2.35); slot(A, s*.62, 17.35, -46.05, s*2.85); A.rungs(s*1.2, S3+.2, 20.0, -46.3, 'z-', .4, .33, .12) if s > 0 else None; A.box(.2, 1.0, 3.7, s*2.45, 14.1, -44.1, .03, 'dark'); [A.box(.04, .9, .05, s*2.57, 14.1, z, .01, 'grey') for z in (-45.9, -44.7, -43.5, -42.3)]
    # the railed cup off its after side with a little drum of an aerial in it
    A.beam((0, 19.1, -45.6), (0, 19.1, -46.6), .5, .16, 'grey'); A.lathe([(1.0, 19.0), (1.05, 19.1), (0, 19.1)], 0, 0, -47.3, 'y', 26, 'dark'); rail(A, ring_of(0, -47.3, 1.0, 0, 2*pi-.01, 20), 19.1, h=1.1, every=.8); A.lathe([(.12, 19.1), (.12, 20.1), (.3, 20.2), (.3, 20.9)]+[(.55*math.cos(t), 20.75+.55*math.sin(t)) for t in [-.6+(pi/2+.6)*i/8 for i in range(9)]], 0, 0, -47.3, 'y', 22, 'grey')
    # two round tubs on its fore shoulders, the cans that stand before it
    for s in (1, -1): A.lathe([(.5, 15.0), (1.15, 15.6), (1.15, 16.75), (1.08, 16.75), (1.08, 15.75), (0, 15.75)], s*3.0, 0, -41.45, 'y', 30, 'grey'); A.beam((s*1.8, 15.2, -42.0), (s*3.0, 15.2, -41.6), .5, .6, 'grey'); glasses(A, s*3.0, 15.75, -41.4, s*1.5); A.box(.7, .5, .7, s*3.0, 16.6, -41.5, .12, 'grey')
    for s, z, y0, y1 in ((-1, -38.9, S3, 19.6), (1, -40.5, S3, 18.6)): A.lathe([(.62, y0), (.62, y1-2.6), (.86, y1-2.5), (.86, y1), (.8, y1+.06), (0, y1+.06)], s*1.0, 0, z, 'y', 28, 'grey'); [A.ring(.88, .025, s*1.0, v, z, 'y', 28, 4, 'grey') for v in (y1-.5, y1-1.4)]; A.box(.5, .4, .6, s*1.9, y1-.4, z+.2, .06, 'grey'); A.cube(.7, .5, .06, s*1.0, y1-3.2, z-.62, 'dark')
    for s in (1, -1): [A.rod((s*x, S3, z), (s*x, S3+h, z), .16, 10, 'grey') for x, z, h in ((3.0, -37.1, 3.3), (3.0, -38.3, 2.6))]; A.box(1.1, 1.5, .8, s*4.0, S3+.75, -34.4, .05, 'grey'); [A.lathe([(.05, S3+1.2), (.3, S3+1.25), (.3, S3+1.5), (.05, S3+1.55)], s*(2.4+.4*k), 0, -39.0-.4*k, 'y', 12, 'grey') for k in range(3)]; A.tube([(s*2.2, S3, -39.2), (s*2.2, S3+1.9, -39.2), (s*3.2, S3+1.9, -40.2), (s*3.2, S3, -40.2)], .05, 6, 'grey')
    # the round stage: a bulwark that opens forward into her missile deck, the director's short drum in it; the house under it, its lower wings
    z0 = -52.35; q = [(3.3, -48.4), (3.55, -50.4)]+[(3.5*math.cos(t), z0+3.35*math.sin(t)) for t in [-.05-(pi/2-.05)*i/10 for i in range(11)]]; o = M(q[::-1]); plate(A, o, S3+.03, .18); bul(A, [(-x, z) for x, z in q]+[(x, z) for x, z in q[::-1]][1:], S3-.16, 13.5)
    director(A, 0, 14.5, z0, pi, S3, 1.5); [glasses(A, s*x, S3, z, s*a) for s in (1, -1) for x, z, a in ((2.6, -50.0, 1.2), (2.9, -52.2, 1.6), (1.9, -54.4, 2.5))]
    o = M([(W0(-55.3), -55.3), (W0(-52.9), -52.9), (2.9, -52.8), (2.9, -50.0)]); A.prism(o, 9.55, S3-.17, 'grey', bottom=False, top=False); A.prism(M([(W0(-55.3), -55.3), (W0(-52.9), -52.9), (2.9, -52.9)]), S3-.17, S3-.16, 'grey', bottom=False); A.lathe([(2.4, S1), (2.4, S3-.1)], 0, 0, -53.0, 'y', 36, 'grey')
    o = M([(1.0, -57.1), (2.25, -57.0), (3.0, -54.8), (2.3, -53.6)]); plate(A, o, 10.75, .2); rail(A, [(3.0-.06, -54.8), (2.2, -56.95), (-2.2, -56.95), (-2.94, -54.8)], 10.75, heavy=True); [bracket(A, (s*1.9, -53.4), (s*2.1, -56.6), 10.55, 1.8, .07) for s in (1, -1)]
    for s in (1, -1): A.rod((s*3.3, S3, -47.6), (s*3.7, S3+8.6, -48.2), .025, 5, 'rail')


def carley(p, x, y, z, a, l=3.4, w=2.1):
    """A Carley float lashed down: a canvas ring in its lashings, a slatted floor."""
    with p.at(T(x, y+.42, z) @ RY(a)):
        r = .3; q = [((l/2-r)*math.copysign(abs(math.cos(t))**.6, math.cos(t)), (w/2-r+.1)*math.copysign(abs(math.sin(t))**.6, math.sin(t))) for t in [2*pi*i/28 for i in range(28)]]; p.tube([(b, 0, c) for c, b in q], r, 9, 'canvas', closed=True)
        for i in range(0, 28, 2): (c, b), (c2, b2) = q[i], q[i+1]; p.tube([(b, 0, c), (b2*.6+b*.4, 0, c2*.6+c*.4)], r+.02, 9, 'grey')
        for k in range(7): u = lerp(-l/2+.55, l/2-.55, k/6); p.beam((-w/2+.35, -.1, u), (w/2-.35, -.1, u), .16, .05, 'wood')


def along(out, MD):
    """Her boats and what stands on her deck beside her houses."""
    A = P('Deck_Gear'); out.append(A)
    for s in (1, -1):
        fine.open_boat(A, s*14.4, 6.75, -11.6, 7.6, 2.0, .85)
        for z in (-8.5, -14.7): A.tube([(s*15.4, MD(15, z), z), (s*15.4, 8.3, z), (s*15.1, 8.75, z), (s*14.4, 8.8, z)], .09, 8, 'grey'); A.rod((s*15.4, 6.2, z), (s*15.9, MD(15, z), z), .05, 6, 'grey'); A.rod((s*14.4, 8.8, z), (s*14.4, 7.6, z), .02, 4, 'rail')
        for z in (-10, -13): A.beam((s*13.5, 6.1, z), (s*15.3, 6.1, z), .14, 1.0, 'grey')
        for z in (4.0, -20.1, -21.0): A.lathe([(.42, 0), (.44, .08), (.44, 1.15), (.34, 1.42), (.1, 1.5), (0, 1.5)], s*12.8, MD(12.8, z), z, 'y', 20, 'canvas')
        for k in range(6): A.lathe([(.11, 0), (.11, 1.15), (.05, 1.3), (0, 1.32)], s*8.68, S1+.1, -1.8-.28*k, 'y', 10, 'grey')
        for k in range(6): A.lathe([(.1, 0), (.1, .95), (.05, 1.08), (0, 1.1)], s*12.36, MD(12, -12)+.5, -10.3-.26*k, 'y', 10, 'grey')
        for x, z, a in ((10.3, 25.1, .25), (10.3, 17.6, .05)): carley(A, s*x, S1, z, s*a)
        for x, z in ((8.8, 23.6), (9.4, 29.6)): A.lathe([(.85, 0), (1.0, .12), (1.0, .5), (.75, .85), (.3, 1.0), (0, 1.02)], s*x, S1, z, 'y', 24, 'grey')
        with A.at(T(s*6.3, S1+.85, 25.6) @ RY(s*.5)): A.lathe([(0, -.55), (.8, -.55), (.8, -.45), (.3, -.45), (.3, .45), (.8, .45), (.8, .55), (0, .55)], ax='x', seg=24, mat='dark'); A.lathe([(.31, -.44), (.68, -.44), (.68, .44), (.31, .44)], ax='x', seg=24, mat='canvas'); [A.beam((q*.62, -.85, 0), (q*.62, .0, 0), .1, .8, 'grey') for q in (1, -1)]
        for x, z in ((13.15, 18.9),): A.box(.5, .5, 2.9, s*(x+.2), S1+.2, z-1.1, .04, 'dark')
        A.box(.45, .6, 3.3, s*7.2, S2+1.1, 18.1, .04, 'dark') if False else None
