"""Steel Currents: Naval Battles. The pagoda of the Fusō as she wore it in 1944, the tallest and the most crooked of them all:
a plain block of a house, a round conning tower before it with an open gun platform on its crown, then level on level hung
round a tripod, every one of another shape, leaning out aft over nothing on two great struts; three glazed bridges one over
another down its face; a gun platform and the directors of her side guns out on the after end; and over all the drum of her
main director and the tall round tower of her air search set. Every level, outline and drum was drawn over two pictures of
the class the owner chose, each picture's camera worked out so that heights and places could be read off it in metres.
Metres: x to port, z ahead of her middle (as the pictures have her: DZ brings it to her own), y over her waterline."""
import kongo_bridge as kb
from kongo_bridge import *

DZ = -2.4
P_ = P
def P(n): B = P_(n); B.push(T(0, 0, DZ)); return B


FCY, DK, HA, CTC, CTP = 7.0, 9.6, 10.1, 14.35, 15.3                                       # her deck; the teak deckhouse; the side guns' tub; her conning tower's crown and the platform on it
L1, L2, L3, L4, L5, L6, L7, L8, L9 = 15.05, 17.35, 20.7, 23.3, 25.75, 29.4, 31.9, 33.45, 35.75
AAY = 23.75
MID = kb.MID = 28.0
TUB = (6.7, 27.9, 3.4)
AFT = (5.35, 22.3, 1.7); FORE = (4.65, 27.5, 1.05)                                       # the round ends of the third level


def glaze(B, o, y0, y1, step=.62, visor=.08, frame=.13, wipe=2):
    L_ = Line(o); framed(B, L_, y0, y1-y0, step, visor=visor, wipe=wipe, mull=frame)


def house(B, o, y0, y1, laps=(), every=1.3, roof=None, ports=(), door=None, floor=False):
    """A storey with its scuttles: (distance along a side, height) from its after end."""
    shell(B, o, y0, y1, laps, every, roof, floor)
    for s in (1, -1):
        L_ = Line(S_(o, s)); g = lambda t: t if s > 0 else L_.L-t
        for t, y in ports: B.push(L_.frame(g(t), y, .015)); B.port(0, 0, 0, 'z+', .18); B.pop()
        if door: B.push(L_.frame(g(door), y0+.1, .01)); B.door(0, 0, 0, 'z+', .64, 1.58); B.pop()


def knees(B, pts, y, drop=.55, holes=True):
    for s in (1, -1):
        for a, b in pts: knee(B, (s*a[0], a[1]), (s*b[0], b[1]), y, drop, .045, holes, .11)


def slots(B, x, y, z, R, a, w, prof, e=.012):
    """A dark slot cut up a round house's side and over its shoulder, its lips proud of the plate: `prof` as (radius, height)."""
    n = 6; p = lambda t, q, d: (x+(q[0]+d)*math.sin(t), y+q[1]+d*.6, z+(q[0]+d)*math.cos(t)); T_ = [lerp(a-w, a+w, i/n) for i in range(n+1)]; g = [[p(t, q, e) for t in T_] for q in prof]; grid(B, g, 'black'); grid(B, g, 'black', flip=True)
    for t in (a-w, a+w): B.tube([p(t, q, e) for q in prof], .035, 6, 'grey')
    for q in (prof[0], prof[-1]): B.tube([p(t, q, e) for t in T_], .03, 6, 'grey')


def mattress(B, x, y, z, w, h, d, n=6, m=5, r=.014):
    """The open box of rods of her air search set: two faces of crossed rods, held apart."""
    X = [x-w/2+w*i/n for i in range(n+1)]; Y = [y+h*j/m for j in range(m+1)]
    for q in (z, z+d):
        [B.tube([(a, Y[0], q), (a, Y[-1], q)], r*(1.7 if i in (0, n) else 1), 5, 'rail') for i, a in enumerate(X)]; [B.tube([(X[0], b, q), (X[-1], b, q)], r*(1.7 if j in (0, m) else 1), 5, 'rail') for j, b in enumerate(Y)]
    for a in X[::2]: [B.rod((a, b, z), (a, b, z+d), r, 4, 'rail') for b in Y]


def tilted(B, o, h, t=.05, mat='grey'):
    """A roof whose height goes with its place: `h(x, z)`."""
    f = mirror(o); B.loft([[(x, h(x, z)-t, z) for x, z in f], [(x, h(x, z), z) for x, z in f]], mat); B.tube([(x, h(x, z)-t/2, z) for x, z in f], .04, 5, 'grey', closed=True)


def arc(c, r, a0, a1, n=12): return [(c[0]+r*math.sin(a), c[1]+r*math.cos(a)) for a in [lerp(a0, a1, i/n) for i in range(n+1)]]


# ---- the teak deckhouse, the block, the conning tower and the side guns' tubs --------------------------------------------------------------
SH = [(3.0, 23.9), (7.5, 24.3), (9.75, 28.5), (10.0, 31.0), (9.9, 34.0), (12.8, 34.2), (13.0, 35.1), (10.7, 37.4), (3.0, 37.7)]
BL = [(3.4, 23.9), (3.4, 31.3), (2.5, 32.75), (1.2, 33.3), (0, 33.3)]
AN = [(3.3, 30.8), (5.0, 31.0), (5.15, 31.7), (2.85, 34.6), (2.4, 34.8)]
CZ, CR = 35.1, 3.0
PL = [(1.6, 32.6), (2.7, 32.9), (3.5, 36.2), (2.5, 38.4), (0, 38.7)]


def foot(out):
    B = P('Bridge_House'); B.crease = 32; out.append(B); f = mirror(SH)
    B.prism(f, FCY-.15, DK-.1, 'grey', top=False, bottom=False); B.prism(f, DK-.1, DK, 'wood', bottom=False); B.prism(f, DK-.14, DK-.1, 'grey', top=False); [B.tube([(x*1.002, y, z) for x, z in f], r, 5, 'grey', closed=True) for y, r in ((DK-.04, .06), (FCY+.4, .04))]
    tx, tz, R = TUB
    for s in (1, -1):
        for a, b in zip(SH[1:], SH[2:]):
            L_ = Line(S_([a, b], s)); g = lambda t: t if s > 0 else L_.L-t; n = max(1, round(L_.L/1.6))
            for i in range(1, n): B.push(L_.frame(g(L_.L*i/n), 0, .006)); strap(B, .12, DK-FCY-.7, 0, (DK+FCY)/2+.15, 0, .018); B.pop()
            if a[0] < 10.1 and b[0] < 10.1:
                for i in range(n): B.push(L_.frame(g(L_.L*(i+.5)/n), FCY+1.55, .015)); B.port(0, 0, 0, 'z+', .17); B.pop()
        L_ = Line(S_([SH[6], SH[7]], s)); B.push(L_.frame(L_.L/2, FCY+1.35, .1)); B.tube([(-1.1, 0, 0), (1.1, 0, 0)], .06, 8, 'grey'); [B.lathe([(.09, 0), (.09, .2), (0, .2)], q, 0, -.12, 'z', 10, 'grey') for q in (-1.05, -.35, .35, 1.05)]; B.pop()
        L_ = Line(S_([SH[3], SH[2]][::-1], s)); g = lambda t: t if s > 0 else L_.L-t; B.push(L_.frame(g(1.9), 0, .02)); B.rungs(0, FCY+.3, DK+.1, 0, 'z+', .44, .33, .12); B.pop()
        lines_on(B, S_([(9.85, 31.4), (9.75, 34.15), (12.65, 34.35), (12.8, 35.05), (10.6, 37.25), (3.2, 37.5)], s), DK, every=1.35)
        B.stairs((s*7.0, FCY+.1, 21.6), (s*7.0, DK, 23.8), .7); mushroom(B, s*7.4, DK, 35.6, .34, .6); mushroom(B, s*8.7, DK, 32.0, .26, .5); B.locker(s*11.3, DK, 35.6, 1.1, .6, .5, s*.7, 'grey')
        # the round tub of the side guns, its wall going straight down into the deckhouse's side
        c = ring_of(s*tx, tz, R, 0, 2*pi, 56)[:-1]; B.lathe([(R, FCY+.1), (R, HA+.02), (R, HA+1.6)], s*tx, 0, tz, 'y', 64, 'grey'); B.lathe([(R-.05, HA+1.6), (R-.05, HA)], s*tx, 0, tz, 'y', 64, 'grey'); B.lathe([(R-.03, 0), (0, 0)], s*tx, HA, tz, 'y', 48, 'deck')
        [B.ring(R+e, r, s*tx, y, tz, 'y', 64, 6, 'grey') for e, r, y in ((-.02, .05, HA+1.6), (.0, .025, HA+.02), (.0, .03, DK+.05), (.0, .02, HA+.85))]
        for k in range(18):
            a = 2*pi*(k+.5)/18
            if s*(s*tx+R*math.sin(a)) > 3.6: B.push(T(s*tx, 0, tz) @ RY(a)); B.side([(-(R-.05), HA+1.5), (-(R-.05), HA+.05), (-(R-.32), HA+.05)], .03, 0, mat='grey'); strap(B, .1, 1.45, 0, HA+.8, R, .014); B.pop()
        for k in range(5): a = s*(2.2+k*.32); B.push(T(s*tx, HA, tz) @ RY(a)); B.box(.62, .6, .32, 0, .3, R-.35, .03, 'grey'); B.pop()
        B.tube([(s*tx+(R+.03)*math.sin(s*a), HA-.35, tz+(R+.03)*math.cos(a)) for a in [lerp(.4, 2.9, i/18) for i in range(19)]], .02, 5, 'rail')
    house(B, BL, DK-.1, L2, (12.4,), 1.45, None, ((7.75, 16.45), (8.8, 16.45), (6.3, 16.4), (2.2, 13.4), (4.8, 13.4)), 1.2)
    B.push(T(0, DK, 23.9) @ RY(pi)); B.door(0, .1, .01, 'z+', .72, 1.65); [B.port(q, y, .01, 'z+', .16) for q in (-2.2, 2.2) for y in (1.7, 4.4)]; B.rungs(1.2, .1, L2-DK, .02, 'z+', .42, .33, .12); B.pop()
    for s in (1, -1):                                                                       # the slab-sided annex between block and conning tower, under a roof that falls outboard
        q = S_(AN, s); top = lambda x, z: 13.75-.16*max(0, abs(x)-3.0); B.loft([[(x, DK-.1, z) for x, z in q], [(x, top(x, z), z) for x, z in q]], 'grey', caps=False); B.loft([[(x, top(x, z)-.02, z) for x, z in q], [(x, top(x, z)+.01, z) for x, z in q]], 'grey'); B.tube([(x, top(x, z), z) for x, z in q], .035, 5, 'grey')
        L_ = Line(S_([AN[2], AN[3]], s)); g = lambda t: t if s > 0 else L_.L-t; [(B.push(L_.frame(g(t), y, .015)), B.port(0, 0, 0, 'z+', .18), B.pop()) for t, y in ((.75, 12.7), (3.0, 10.9), (1.3, 11.2))]
        B.push(L_.frame(g(2.0), DK+.05, .02)); B.box(.9, 1.5, .3, 0, .78, 0, .03, 'grey'); B.pop(); B.push(L_.frame(g(.45), DK+.05, .02)); B.box(.75, 1.15, .22, 0, .58, .02, .02, 'grey'); B.cube(.6, 1.0, .02, 0, .56, .14, 'black'); [B.cube(.04, 1.0, .03, e, .56, .15, 'grey') for e in (-.1, .1)]; B.pop()
        B.push(L_.frame(g(0.02), 0, .0)); strap(B, .14, 3.2, 0, 11.4, 0, .02); B.pop()
    # her conning tower: a thick round tower, lapped twice, a broad ledge about its head and the open platform over it
    B.lathe([(CR, DK-.1), (CR, 11.35), (CR+.03, 11.4), (CR+.03, 11.5), (CR, 11.55), (CR, 12.85), (CR+.03, 12.9), (CR+.03, 13.0), (CR, 13.05), (CR, CTC-.32), (CR+.22, CTC-.22), (CR+.26, CTC-.1), (CR+.2, CTC-.02), (0, CTC)], 0, 0, CZ, 'y', 72, 'grey')
    for k in range(9):
        a = lerp(-1.35, 1.35, k/8); B.push(T(0, 0, CZ) @ RY(a)); B.cube(.62, .15, .03, 0, CTC-.75, CR+.005, 'black') if k % 2 == 0 else strap(B, .12, 1.1, 0, 12.2, CR+.02, .02); B.box(.74, .05, .12, 0, CTC-.63, CR+.03, .012, 'grey') if k % 2 == 0 else None; B.pop()
    B.lathe([(1.9, CTC-.02), (1.9, CTP-.1)], 0, 0, CZ, 'y', 44, 'grey'); f = mirror(PL); B.prism(f, CTP-.12, CTP-.09, 'grey', top=False); B.prism(f, CTP-.03, CTP, 'deck', bottom=False); tread(B, f, CTP, .7); screen(B, whole(PL[1:]), CTP-.12, CTP+.95, 1.05, plates=True)
    for k in range(10): a = 2*pi*k/10+.3; B.push(T(0, 0, CZ+.3) @ RY(a)); B.side([(-1.6, CTC+.05), (-1.6, CTP-.12), (-2.75, CTP-.12)], .05, 0, mat='grey'); B.pop()
    B.prism(mirror([(1.2, 33.2), (1.2, 32.4)]), CTP-.12, CTP, 'deck'); [B.locker(s*2.2, CTP, 34.0, .9, .6, .45, s*pi/2, 'grey') for s in (1, -1)]
    [B.rungs(s*(CR-.0)*math.sin(2.35), DK+.1, CTC, CZ+CR*math.cos(2.35), 'x+' if s > 0 else 'x-', .4, .33, .14) for s in (1, -1)]


# ---- the two gallery levels round the block: an angular tub forward, a long round-ended one aft ----------------------------------------------
G1F = [(2.4, 33.0), (3.1, 32.75), (4.05, 32.35), (4.6, 31.5), (4.35, 30.3), (3.4, 30.2)]
G1A = [(3.4, 28.35)]+arc((3.75, 27.2), 1.0, .2, 1.45, 8)+arc((3.9, 24.7), 1.0, 1.65, 2.95, 8)+[(3.4, 23.75)]
G2F = [(2.6, 32.0), (3.2, 31.75), (3.95, 30.9), (3.95, 29.6), (3.4, 29.2)]
G2A = [(3.4, 28.1)]+arc((3.7, 27.0), 1.0, .2, 1.45, 8)+[(4.8, 24.6), (4.75, 22.6), (3.4, 22.4)]


def galleries(out):
    B = P('Lower_Bridge'); B.crease = 32; out.append(B)
    for s in (1, -1):
        wing(B, s, G1F, G1F, L1, 16.25, L1-.12, .95); wing(B, s, G1A, G1A, L1, 16.25, L1-.12, .95); q = [(3.4, 30.6), (3.95, 30.5), (3.95, 27.9), (3.4, 27.9)]; wing(B, s, q, q[1:3], L1, 15.95, L1-.1, .9)
        wing(B, s, G2F, G2F, L2, 18.5, L2-.1, .95); wing(B, s, G2A, G2A[:-1], L2, 18.55, L2-.12, .95); q = [(3.4, 29.7), (3.85, 29.7), (3.85, 27.6), (3.4, 27.6)]; wing(B, s, q, q[1:3], L2, 18.7, L2-.1, .9)
        big_glasses(B, s*4.0, L1, 26.9, s*1.6, .12); big_glasses(B, s*4.0, L1, 24.7, s*1.8, .12); B.lathe([(.4, 0), (.4, .85), (.3, .95), (0, 1.0)], s*3.95, L1, 25.8, 'y', 20, 'grey'); big_glasses(B, s*3.4, L2, 31.1, s*1.0, .12); glasses(B, s*4.1, L2, 25.4, s*1.6); big_glasses(B, s*4.1, L2, 23.6, s*1.9, .12)
        B.locker(s*3.75, L2, 26.6, .8, .5, .4, s*pi/2, 'grey'); hosecoil(B, s*3.46, L1+1.4, 29.2, s*1.5); B.tube([(s*4.35, L1+1.2, 24.6), (s*4.35, L2-.1, 24.4)], .06, 8, 'grey'); B.tube([(s*4.2, L2+1.1, 26.7), (s*4.1, L3-.1, 26.9)], .28, 18, 'grey')
        B.stairs((s*4.9, L1+.15, 22.9), (s*4.9, L2+.1, 24.6), .55); knees(B, (((3.35, 32.0), (3.9, 32.0)), ((3.35, 31.0), (4.3, 31.0)), ((3.35, 27.2), (4.6, 27.2)), ((3.35, 24.6), (4.7, 24.6))), L1-.12, .5) if s > 0 else None
        q = S_([(3.3, 32.0), (4.35, 31.7), (4.6, 30.5), (4.45, 29.6), (3.3, 29.5)], s); c = (s*3.6, 30.6); rr = lambda k, y: [(c[0]+(x-c[0])*k, y, c[1]+(z-c[1])*k) for x, z in (q if s > 0 else q[::-1])][::-1]; B.loft([rr(.72, DK), rr(.8, 11.6), rr(1.0, 12.9), rr(1.0, L1-.1)], 'grey', caps=False); B.tube(rr(1.004, 12.9), .025, 5, 'grey', closed=True); B.tube(rr(1.004, 14.0), .02, 5, 'grey', closed=True)
        # the great vee under the after end: one leg to the gallery, one right out to the bastion, a hooked bracket at its foot
        a, b, c = (s*3.35, 12.0, 25.2), (s*5.5, L3-.1, 21.7), (s*4.1, L1-.1, 26.9); B.tube([a, b], .24, 18, 'grey'); B.tube([a, c], .2, 16, 'grey'); B.lathe([(.55, -.1), (.55, .06), (.36, .12), (.3, .3)], s*3.34, 12.0, 25.2, 'x' if s > 0 else '-x', 22, 'grey')
        B.tube([(s*2.2, DK, 24.2), (s*4.4, L3-.1, 21.0)], .2, 16, 'grey'); B.rod((s*3.6, 13.2, 25.0), (s*3.7, 13.2, 26.0), .05, 6, 'grey'); B.beam((s*3.3, L1-.4, 24.4), (s*4.5, L1-.2, 23.6), .12, .24, 'grey')
        voicepipes(B, s*3.42, L2, 27.4, s*pi/2, 3, 1.4)


# ---- the first glazed bridge under its long sloped hood --------------------------------------------------------------------------------------
B1O = [(3.15, 23.9), (3.15, 29.3), (3.2, 31.45), (2.45, 33.2), (1.25, 33.95), (0, 34.05)]
HOOD = [(4.35, 29.6), (3.9, 31.5), (2.75, 33.85), (1.4, 34.55), (0, 34.7)]


def lower_glass(out):
    B = P('Compass_Bridge'); B.crease = 32; out.append(B); w0, w1 = 18.75, 19.5; w = B1O[1:]; f = whole(w); r = lambda k, y: [(x*k, y, 30+(z-30)*k) for x, z in f]
    house(B, [(3.15, 23.9), (3.15, 29.4)], L2-.1, L3-.05, (), 1.4, None, ((1.0, 19.0), (4.4, 19.0)), 2.7)
    grid(B, [r(.9, L2-.08), r(.94, L2+.3), r(1, w0-.02)], 'grey'); grid(B, [r(.95, w0-.02), r(.9, L2-.08)], 'grey'); grid(B, [r(1, w1+.02), r(1, L3-.1)], 'grey'); grid(B, [r(.98, L3-.1), r(.98, w1+.02)], 'grey'); glaze(B, f, w0, w1, .66, .1); [B.tube(r(1.002, y), .028, 5, 'grey') for y in (w0-.05, w1+.05)]
    B.prism([(x*.9, 30+(z-30)*.9) for x, z in mirror(w)], L2-.1, L2-.06, 'grey')
    h = lambda x, z: L3+.0-.82*max(0, min(1, (z-31.0)/3.6)); tilted(B, HOOD+[(0, 34.7)][:0] if False else [(4.35, 29.55)]+HOOD[1:], h, .1); f2 = whole(HOOD[1:]); e = [(x, h(x, z), z) for x, z in f2]
    grid(B, [[(x*1.0, y-.42, z*1.0-.03) for x, y, z in e], [(x, y-.05, z) for x, y, z in e]], 'grey'); grid(B, [[(x*.985, y-.05, z-.05) for x, y, z in e], [(x*.985, y-.42, z-.08) for x, y, z in e]], 'grey')
    for s in (1, -1):
        p = [(s*x, h(x, z), z) for x, z in ((3.75, 31.6), (2.65, 33.75), (1.35, 34.42), (0, 34.55))]; [B.tube([(a, y+v, b) for a, y, b in p], .018, 5, 'rail') for v in (.5, 1.0)]; [B.tube([(a, y, b), (a, y+1.0, b)], .02, 5, 'rail') for a, y, b in p]
        [B.side([(z0, h(0, z0)), (z0, h(0, z0)-.35), (z0-.6, h(0, z0)-.1)], .03, s*x, mat='grey') for x, z0 in ((1.0, 34.0), (2.2, 33.6))]


# ---- the third level: right aft on the struts, the side guns' directors on its round ends, a second small glazed bridge on its fore end -------
L3P = [(3.0, 32.6), (3.6, 31.9), (4.7, 30.2), (5.1, 28.75)]+arc(FORE[:2], FORE[2], .35, 1.5, 7)+[(5.85, 25.9), (6.4, 24.2)]+arc(AFT[:2], AFT[2], .95, 3.0, 12)+[(3.6, 20.65), (0, 20.6)]
B2O = [(2.15, 27.0), (2.2, 31.0), (1.45, 32.35), (.7, 32.75), (0, 32.8)]
AT = [(0, 20.95), (1.6, 21.0), (2.25, 21.7), (2.25, 27.0), (1.8, 28.4), (0, 28.4)]
AAP = [(2.0, 24.35), (3.1, 23.5), (3.25, 21.5), (1.95, 19.95), (0, 19.9)]


def third(out):
    B = P('Director_Deck'); B.crease = 32; out.append(B); lip = 21.85; o = L3P[::-1]; f = mirror(o); B.prism(f, L3-.12, L3-.09, 'grey', top=False); B.prism(f, L3-.03, L3, 'deck', bottom=False); tread(B, f, L3, .7)
    for s in (1, -1): screen(B, S_(o[1:], s), L3-.12, lip, 1.0, plates=True)
    screen(B, [(-3.6, 20.65), (3.6, 20.65)], L3-.12, lip, 1.0)
    house(B, AT, L3-.05, AAY-.05, (), 1.3, 'deck', ((3.6, 22.5), (5.4, 22.5), (8.0, 22.5)), 7.0)
    w0, w1 = 22.05, 22.85; w = whole(B2O[1:]); L_ = Line(w); B.wall(w, L3, w0, .05); B.wall(w, w1, L4+.02, .05); glaze(B, w, w0, w1, .55, .08); [B.tube([(x, y, z) for x, z in outset(w, .012)], .026, 5, 'grey') for y in (w0-.05, w1+.05)]; house(B, B2O[:2], L3, L4, (), 1.3, None, (), 2.2)
    h = lambda x, z: 23.35-.5*max(0, min(1, (z-31.2)/2.4)); tilted(B, [(2.4, 30.6), (1.75, 32.6), (.9, 33.4), (0, 33.5)], h, .08)
    for s in (1, -1):
        x, z, R = AFT; y = L3; B.lathe([(R-.12, y+.95), (R-.12, y+1.05), (1.32, y+1.12)], s*x, 0, z, 'y', 48, 'grey')
        # the after director: a round house with a rolled shoulder, two arms out of it fore and aft, a shuttered port either side of the crown
        B.lathe([(1.2, y+1.1), (1.24, y+1.15), (1.24, y+1.85), (1.16, y+2.1), (.95, y+2.28), (.5, y+2.34), (0, y+2.35)], s*x, 0, z, 'y', 56, 'grey'); [B.ring(1.245, .022, s*x, y+v, z, 'y', 56, 5, 'grey') for v in (1.2, 1.85)]
        for t in (pi/2-.42, pi/2+.42, pi/2-pi-.42, pi/2-pi+.42): slots(B, s*x, y, z, 1.24, t, .2, ((1.24, 1.32), (1.24, 1.84), (1.16, 2.1), (.95, 2.28), (.62, 2.33)))
        B.box(.7, .5, 1.5, s*x, y+2.2, z, .08, 'grey')
        for d in (1, -1): B.lathe([(.33, 1.05), (.33, 1.35), (.24, 1.42), (.22, 1.46), (.22, 2.45), (.27, 2.5), (.27, 2.85), (.19, 2.9), (0, 2.9)], s*x, y+1.6, z, 'z' if d > 0 else '-z', 20, 'grey')
        # the forward one: a deep round tub, a hooded sight in it with two great square eyes
        x, z, R = FORE; B.lathe([(R, L3-.12), (R, y+1.15), (R+.02, y+1.2), (R+.02, y+1.3), (0, y+1.3)], s*x, 0, z, 'y', 44, 'grey'); B.lathe([(.66, y+1.3), (.66, y+2.0), (.4, y+2.3), (0, y+2.35)], s*x, 0, z, 'y', 30, 'black')
        for k in range(8): t = 2*pi*(k+.5)/8; q = lambda r_, v, e: (s*x+r_*math.sin(t+e), y+v, z+r_*math.cos(t+e)); pr_ = [(.98, 1.28), (1.02, 1.5), (1.0, 1.95), (.86, 2.28), (.55, 2.48)]; g = [[q(r_, v, e) for e in (-.13, .13)] for r_, v in pr_]; grid(B, g, 'grey'); grid(B, g, 'grey', flip=True); [B.tube([q(r_, v, e) for r_, v in pr_], .03, 5, 'grey') for e in (-.13, .13)]
        B.ring(1.0, .045, s*x, y+1.42, z, 'y', 44, 6, 'grey'); B.lathe([(.62, y+2.42), (.62, y+2.52), (0, y+2.6)], s*x, 0, z, 'y', 34, 'grey'); big_glasses(B, s*x, y+.9, z, s*pi/2, .1)
        # the red life ring's rack on her side, white straps on it
        L_ = Line(S_([(5.1, 28.75), (4.7, 30.2)], s)); B.push(L_.frame(L_.L*(.45 if s > 0 else .55), L3+.55, .03)); B.box(.95, .62, .07, 0, 0, 0, .03, 'red'); [B.box(.12, .16, .09, -.62, q, 0, .01, 'white') for q in (-.18, .18)]; B.pop()
        # her night signal lamp in its basket on a post, ahead of the sight
        B.lathe([(.45, 0), (.45, .06), (.26, .14), (.24, .85), (.6, 1.05), (.62, 1.12), (0, 1.12)], s*3.35, L3, 29.4, 'y', 24, 'grey'); [B.ring(.72, .018, s*3.35, L3+v, 29.4, 'y', 24, 5, 'rail') for v in (1.55, 1.95)]; [B.rod((s*3.35+.62*math.sin(a), L3+1.1, 29.4+.62*math.cos(a)), (s*3.35+.72*math.sin(a), L3+1.95, 29.4+.72*math.cos(a)), .015, 4, 'rail') for a in [2*pi*k/8 for k in range(8)]]
        B.stairs((s*2.75, L3+.05, 22.3), (s*2.75, AAY+.0, 24.6), .55); B.locker(s*2.7, L3, 25.6, .9, .6, .45, s*pi/2, 'grey'); knees(B, (((3.3, 26.0), (5.6, 26.0)), ((3.3, 28.0), (5.2, 28.0)), ((3.3, 30.0), (4.5, 30.0))), L3-.12, .8) if s > 0 else None
        for z_, x_ in ((23.9, 6.0), (22.3, 6.6), (21.0, 4.6)): B.beam((0, L3-.24, z_), (s*x_, L3-.2, z_), .1, .22, 'grey')
    # the light guns' platform on the after block: six-sided, a deep plate about it
    f = mirror(AAP[::-1]); B.prism(f, AAY-.3, AAY-.27, 'grey', top=False); B.prism(f, AAY-.03, AAY, 'deck', bottom=False); tread(B, f, AAY, .7); screen(B, [(x, z) for x, z in AAP]+[(-x, z) for x, z in AAP[:-1]][::-1], AAY-.3, 24.65, .95, plates=True)
    for s in (1, -1): B.box(1.1, .8, .12, s*3.3, AAY+.05, 22.6, .02, 'grey') if False else None; knees(B, (((2.1, 23.0), (3.0, 23.0)), ((2.1, 21.8), (3.0, 21.8))), AAY-.3, .5) if s > 0 else None; B.locker(s*.7, AAY, 20.7, .9, .6, .45, 0, 'grey')


# ---- the tripod, and the levels hung on it ---------------------------------------------------------------------------------------------------
L4P = [(2.45, 26.9), (2.55, 29.2), (2.35, 30.7), (1.3, 31.75), (0, 31.95)]
L5P = [(1.8, 23.7), (2.75, 24.1), (3.1, 25.9), (3.0, 27.35), (2.25, 27.6), (2.0, 28.7), (2.45, 30.0), (2.2, 31.2), (1.3, 32.15), (0, 32.4)]
B3O = [(2.0, 28.9), (2.1, 30.6), (1.35, 31.9), (.7, 32.15), (0, 32.2)]
L6P = [(1.2, 25.0), (2.7, 25.2), (2.95, 27.0), (3.35, 28.6), (3.45, 30.2), (3.3, 31.5), (2.7, 32.5), (1.55, 33.05), (0, 33.2)]
L7P = [(1.6, 24.7), (3.3, 24.8), (3.45, 27.0), (3.55, 28.9), (3.3, 31.0), (2.75, 32.45), (1.65, 33.2), (0, 33.45)]
R7 = [(0, 24.6), (1.9, 24.7), (2.3, 25.6), (2.4, 31.1), (1.55, 32.55), (0, 32.85)]
L8P = [(2.55, 31.25), (3.0, 30.0), (3.05, 28.3), (2.9, 26.6), (2.8, 24.4), (2.55, 23.35), (1.9, 23.0), (0, 23.0)]
L9P = [(0, 22.7), (2.0, 22.8), (2.6, 23.6), (2.6, 30.7), (2.05, 31.1), (1.65, 32.6), (1.1, 33.2), (0, 33.45)]
LEGA = lambda y: (lerp(2.3, 1.75, (y-L3)/(L7-L3)), lerp(23.5, 25.4, (y-L3)/(L7-L3)))                      # her two after legs, her two forward
LEGF = lambda y: (lerp(2.35, 1.8, (y-L3)/(L7-L3)), lerp(27.4, 29.6, (y-L3)/(L7-L3)))


def pagoda(out):
    B = P('Pagoda'); B.crease = 30; out.append(B)
    for s in (1, -1):
        for g in (LEGA, LEGF):
            a, b = g(L3), g(L7-.1); B.tube([(s*a[0], L3, a[1]), (s*b[0], L7-.1, b[1])], .27, 18, 'grey'); B.lathe([(.5, 0), (.5, .05), (.36, .12), (.29, .3)], s*a[0], L3, a[1], 'y', 20, 'grey')
            for y in (22.4, 24.9, 27.4, 28.7, 30.9): q = g(y); B.tube([(s*q[0], y-.06, q[1]), (s*q[0], y+.06, q[1])], .295, 18, 'grey')
        for y0, y1 in ((L4+1.2, L5-.2), (L5+1.2, L6-.2)): a, b = LEGA(y0), LEGF(y1); B.rod((s*a[0], y0, a[1]), (s*b[0], y1, b[1]), .05, 7, 'grey'); a, b = LEGF(y0), LEGA(y1); B.rod((s*a[0], y0, a[1]), (s*b[0], y1, b[1]), .05, 7, 'grey')
    B.lathe([(.95, L3), (.95, L6)], 0, 0, 28.2, 'y', 36, 'grey'); [B.ring(.965, .025, 0, y, 28.2, 'y', 36, 5, 'grey') for y in (24.6, 26.9, 28.3)]
    # the fourth: a lookouts' walk round its fore side, a round shelter on either bow
    tray(B, L4P, L4, 24.5, L4-.1, lambda x, z: True, .9); house(B, [(1.35, 28.9), (1.35, 30.2), (0, 30.6)], L4, L5-.05, (), 1.0)
    # its after block: a tall narrow trunk with an open doorway, carrying the fifth
    TR = [(0, 24.2), (1.35, 24.25), (1.55, 24.6), (1.55, 26.9), (0, 26.95)]; shell(B, TR, AAY-.05, L5-.02, (), 1.1)
    for s in (1, -1):
        x, z = 1.65, 30.65; B.lathe([(.55, 0), (.6, .06), (.6, 1.35), (.52, 1.55), (.3, 1.65), (0, 1.67)], s*x, L4+.1, z, 'y', 30, 'grey'); B.push(T(s*x, L4+1.05, z) @ RY(s*.8)); B.box(.42, .55, .1, 0, 0, .57, .04, 'grey'); B.cube(.3, .42, .03, 0, 0, .625, 'black'); B.pop(); big_glasses(B, s*2.0, L4, 28.6, s*1.5, .12)
        B.push(T(s*1.56, AAY+.02, 25.7) @ RY(s*pi/2)); B.cube(.75, 1.75, .03, 0, .92, 0, 'black'); [B.box(.08, 1.85, .1, q, .94, .02, .01, 'grey') for q in (-.42, .42)]; B.box(.92, .08, .1, 0, 1.86, .02, .01, 'grey'); lines_on(B, [(-.4, .25), (.4, .25)], .0, every=.4); B.pop()
        B.side([(27.0, L5-.1), (24.3, L5-.1), (24.3, AAY+.4)], .05, s*2.2, mat='grey') if False else None
    knees(B, (((1.3, 29.3), (2.5, 29.3)), ((1.3, 30.4), (2.2, 30.5))), L4-.1, .45); knees(B, (((1.2, 31.0), (1.0, 31.8)),), L4-.1, .4, False)
    # the fifth: her third glazed bridge, shut in forward, open galleries down either flank
    tray(B, L5P, L5, 26.85, L5-.12, lambda x, z: x > 2.6 or z > 27, .95); screen(B, [(-2.7, 24.0), (2.7, 24.0)], L5-.12, 26.85, .95); w = whole(B3O); w0, w1 = 27.05, 27.8; L_ = Line(w); B.wall(w, L5, w0, .05); glaze(B, w, w0, w1, .52, .08); [B.tube([(x, y, z) for x, z in outset(w, .012)], .026, 5, 'grey') for y in (w0-.05, w1+.05)]
    U = [(2.0, 28.9), (2.5, 29.4), (2.55, 30.9), (1.75, 32.35), (.8, 32.75), (0, 32.8)]; B.loft([[(x, w1+.02, z) for x, z in mirror(B3O)], [(lerp(a[0], b[0], .5), 28.2, lerp(a[1], b[1], .5)) for a, b in zip(mirror(B3O), mirror(B3O))], [(x, L6-.1, z) for x, z in mirror(B3O)]], 'grey', caps=False)
    for s in (1, -1):
        # the wind throw over its windows, drawn out to a beak on either bow; the shoulder of the level above
        q = S_([(2.12, 30.4), (1.38, 31.95), (.05, 32.25)], s); p = S_([(2.75, 30.3), (1.75, 32.75), (.05, 33.05)], s); grid(B, [[(x, 27.95, z) for x, z in p], [(x, 28.75, z) for x, z in q]], 'grey'); grid(B, [[(x, 27.86, z) for x, z in q], [(x, 27.95, z) for x, z in p]], 'grey'); B.tube([(x, 27.95, z) for x, z in p], .03, 5, 'grey')
        B.side([(28.9, L6-.1), (28.9, 27.9), (29.9, L6-.1)][::-1], .06, s*2.3, mat='grey'); B.lathe([(.3, 0), (.3, .05), (.13, .12), (.13, .75), (.3, .85), (.34, 1.2), (.2, 1.35), (0, 1.36)], s*1.7, L5, 28.4 if False else 28.1, 'y', 18, 'grey')
        big_glasses(B, s*2.55, L5, 26.6, s*1.5, .12); big_glasses(B, s*2.4, L5, 24.9, s*2.2, .12); B.box(.34, .5, .3, s*1.9, L5+.25, 25.9, .03, 'brass'); B.lathe([(.12, 0), (.12, .7), (.25, .78), (.25, .95), (0, 1.0)], s*2.0, L5, 27.0, 'y', 14, 'grey'); lamp60(B, s*2.0, L5, 29.2, s*1.4)
        B.wall(S_([(1.5, 24.9), (1.5, 27.6)], s), L5, L6-.1, .05); B.push(T(s*1.53, L5+.05, 26.2) @ RY(s*pi/2)); B.door(0, 0, .02, 'z+', .62, 1.55); B.pop()
    B.wall([(1.5, 24.9), (-1.5, 24.9)], L5, L6-.1, .05); knees(B, (((1.5, 26.8), (2.9, 26.8)), ((1.5, 25.2), (2.9, 25.2)), ((1.6, 30.6), (2.3, 30.8))), L5-.12, .5)
    # the sixth: the broadest walk, a round gun tub under its after half either side, a shut round shelter hung off its back
    tray(B, L6P, L6, 30.55, L6-.12, lambda x, z: x > 2.6 or z > 28, .95); R6 = [(1.6, 25.4), (1.75, 27.2), (1.8, 29.2), (2.5, 30.6), (2.35, 31.5), (1.4, 32.35), (0, 32.55)]; shell(B, R6, L6, L7-.08, (), 1.1)
    B.lathe([(0, 28.35), (.85, 28.4), (1.25, 28.95), (1.38, 29.3), (1.38, 30.5), (1.1, 31.1), (.7, 31.45), (0, 31.5)], 0, 0, 24.55, 'y', 44, 'grey'); [B.ring(r, .025, 0, y, 24.55, 'y', 44, 5, 'grey') for r, y in ((1.39, 29.3), (1.39, 30.5))]
    for s in (1, -1):
        c, R = (3.05, 27.05), 1.2; B.lathe([(0, 28.3), (R*.75, 28.32), (R, 28.55), (R, 29.4)], s*c[0], 0, c[1], 'y', 40, 'grey'); B.lathe([(R-.04, 29.4), (R-.04, 28.6), (0, 28.6)], s*c[0], 0, c[1], 'y', 40, 'grey'); B.ring(R, .035, s*c[0], 29.4, c[1], 'y', 40, 6, 'grey'); q = LEGA(28.0); B.beam((s*q[0], 27.0, q[1]), (s*3.0, 28.35, 26.9), .12, .2, 'grey')
        B.lathe([(.5, 0), (.5, .06), (.2, .12), (.18, .85), (.32, .9), (.36, 1.15), (.2, 1.3), (0, 1.3)], s*2.6, L6, 29.7, 'y', 20, 'grey'); B.lathe([(.2, -.95), (.24, -.9), (.24, .9), (.2, .95), (0, .95)], s*2.6, L6+1.15, 29.7, 'z', 16, 'grey'); [B.lathe([(.3, 0), (.3, .3), (0, .3)], s*2.6, L6+1.15, 29.7+d*.65, 'z' if d > 0 else '-z', 16, 'grey') for d in (1, -1)]
        big_glasses(B, s*2.75, L6, 31.5, s*.9, .12); big_glasses(B, s*2.4, L6, 26.1, s*2.0, .12); B.push(T(s*1.68, L6+.06, 26.4) @ RY(s*(pi/2+.08))); B.cube(.62, 1.5, .03, 0, .8, .02, 'black'); [B.box(.07, 1.6, .1, e, .8, .03, .01, 'grey') for e in (-.35, .35)]; B.pop()
        B.tube([(s*1.75, L6+.1, 28.4), (s*2.5, L7-.1, 28.9)], .3, 18, 'grey'); B.side([(33.1, L6+.2), (34.0, L6+.05), (33.1, L6-.12)], .05, s*.35, mat='grey') if s > 0 else None
    knees(B, (((1.7, 28.0), (3.3, 28.2)), ((1.7, 29.8), (3.4, 30.0)), ((1.6, 31.6), (2.9, 32.0)), ((1.6, 26.0), (2.8, 26.0))), L6-.12, .5)
    # the seventh, its deep plate stepped, the long signal yards off its after ends
    tray(B, L7P, L7, 32.95, L7-.1, lambda x, z: x > 3.0 or z > 28, .95); screen(B, [(-3.3, 24.8), (3.3, 24.8)], L7-.1, 32.95, .95); shell(B, R7, L7, L8, (), 1.2)
    for s in (1, -1):
        for x, z, a in ((2.85, 31.2, 1.1), (3.0, 28.9, 1.5), (2.85, 26.4, 1.7), (2.7, 25.4, 2.2)): big_glasses(B, s*x, L7, z, s*a, .1)
        a, b = (s*2.9, 32.35, 25.0), (s*8.2, 32.75, 20.4); B.tube([a, b], .11, 10, 'grey'); B.lathe([(.12, 0), (.12, .4), (.05, .5), (.13, .55), (.13, .75), (0, .8)], *(lerp(p, q, .42) for p, q in zip(a, b)), 'y', 12, 'dark'); B.lathe([(.07, 0), (.07, .3), (0, .34)], *(lerp(p, q, .97) for p, q in zip(a, b)), 'y', 10, 'dark')
        for t in (.42, .62, .76, .9): p = [lerp(m, n, t) for m, n in zip(a, b)]; B.lathe([(.03, 0), (.06, -.05), (.06, -.15), (0, -.2)], p[0], p[1]-.1, p[2], 'y', 8, 'dark')
        B.tube([tuple(lerp(p, q, t)+(v if i == 1 else 0) for i, (p, q) in enumerate(zip(a, b))) for t, v in ((.02, 1.0), (.55, .75), (1, .7))], .014, 4, 'rail'); [B.rod(*(tuple(lerp(p, q, t)+(v if i == 1 else 0) for i, (p, q) in enumerate(zip(a, b))) for v in (0, .75)), .014, 4, 'rail') for t in (.55, 1)]
        web(B, [(0, 0)], 0) if False else B.beam((s*2.9, L7+.1, 25.0), (s*5.2, L7+.35, 23.0), .1, .24, 'grey')
        B.tube([(s*3.0, L7+1.0, 30.0), (s*3.02, L8+1.4, 30.0)], .012, 4, 'rail'); B.box(.5, .7, .55, s*2.55, L7+.36, 32.05, .04, 'grey') if s > 0 else None; B.side([(33.4, L7+.15), (34.2, L7+.05), (33.4, L7-.1)], .05, 0, mat='grey') if s > 0 else None
    knees(B, (((1.7, 27.0), (3.3, 27.0)), ((2.0, 29.0), (3.5, 29.0)), ((2.3, 31.0), (3.2, 31.2)), ((1.7, 25.3), (3.2, 25.3))), L7-.1, .5)


# ---- the foretop: the eighth and the ninth, the director's drum and the tower of her air search set -----------------------------------------------
def foretop(out):
    B = P('Foretop'); B.crease = 30; out.append(B); lip = 34.55
    f = mirror(L8P[::-1]); B.prism(f, L8-.1, L8-.07, 'grey', top=False); B.prism(f, L8-.03, L8, 'deck', bottom=False)
    for s in (1, -1): screen(B, S_(L8P[:-1], s), L8-.1, lip, 1.0, plates=True)
    screen(B, [(-1.9, 23.0), (1.9, 23.0)], L8-.1, lip, 1.0)
    # its fore end is shut in, a row of open square lights round its head
    F8 = [(2.4, 31.1), (1.6, 32.55), (.8, 32.9), (0, 32.95)]; w = whole(F8); L_ = Line(w); y0, y1 = 34.85, 35.45; B.wall(w, L8-.05, y0, .05); [B.tube([(x, y, z) for x, z in w], .035, 6, 'grey') for y in (y0, y1, L8)]; B.wall(w, y1, L9-.08, .05); seamed(B, F8, L8, y0-.05, .9)
    n = 9
    for i in range(n+1): B.push(L_.frame(L_.L*i/n, 0, 0)); B.box(.09, y1-y0+.06, .07, 0, (y0+y1)/2, 0, .01, 'grey'); B.pop()
    U = [(0, 23.7), (1.8, 23.8), (2.15, 24.4), (2.2, 29.7), (0, 29.8)]; shell(B, U, L8, L9-.08, (), 1.2)
    for s in (1, -1):
        for z in (24.7, 26.2): B.push(T(s*(2.18), L8+.06, z) @ RY(s*pi/2)); B.box(.78, 1.66, .06, 0, .84, .0, .02, 'grey'); B.cube(.6, 1.45, .03, 0, .8, .03, 'black'); B.pop()
        B.push(T(s*2.2, L8+.05, 28.2) @ RY(s*pi/2)); B.door(0, 0, .01, 'z+', .62, 1.55); B.pop(); glasses(B, s*2.6, L8, 28.9, s*1.5); [B.tube([(s*2.24, L8, z), (s*2.24, L9-.1, z)], .05, 6, 'grey') for z in (27.4, 29.3)]; B.tube([(s*2.7, 34.5, 24.0), (s*2.65, L9-.05, 23.7)], .05, 7, 'grey')
        B.push(T(s*2.75, L8+.65, 23.75) @ RY(s*2.2)); B.box(.42, .42, .3, 0, 0, .12, .03, 'grey'); B.cube(.3, .3, .02, 0, 0, .28, 'black'); B.pop(); B.tube([(s*1.6, 34.75, 23.0), (s*2.6, 34.9, 20.6)], .04, 6, 'grey')
        B.rod((s*1.3, 34.4, 32.8), (s*.9, L9-.05, 33.6), .05, 6, 'grey')
    knees(B, (((2.0, 29.0), (3.0, 29.0)), ((2.0, 27.0), (2.9, 27.0)), ((2.0, 25.0), (2.8, 25.0))), L8-.1, .4)
    # the top: a deep plate all round it, flared out ahead over a beak
    f = mirror(L9P); lip = 36.8; B.prism(f, L9-.07, L9-.04, 'grey', top=False); B.prism(f, L9-.03, L9, 'deck', bottom=False); tread(B, f, L9, .7); screen(B, whole(L9P[1:4]+[(2.6, 30.7)]) if False else [(-x, z) for x, z in L9P[1:4]][::-1]+L9P[1:4], L9-.07, lip, 1.05, plates=True)
    q = whole(L9P[3:]); B.wall([(x, z) for x, z in q], L9-.05, lip-.45, .05); hi = outset(q, .22); grid(B, [[(x, lip-.5, z) for x, z in outset(q, .03)], [(x, lip-.12, z) for x, z in hi], [(x, lip, z) for x, z in hi]], 'grey'); grid(B, [[(x, lip, z) for x, z in outset(q, .16)], [(x, lip-.5, z) for x, z in outset(q, -.03)]], 'grey'); B.tube([(x, lip, z) for x, z in outset(q, .19)], .035, 6, 'grey'); L_ = Line(q)
    for i in range(1, 12): B.push(L_.frame(L_.L*i/12, 0, .03)); B.side([(0, L9), (-.24, lip-.15), (-.24, lip-.3)][::1], .03, 0, mat='grey') if False else B.box(.05, .55, .06, 0, L9+.3, 0, .01, 'grey'); B.pop()
    B.loft([[(.5, L9-.05, 33.2), (.5, 36.35, 33.3), (-.5, 36.35, 33.3), (-.5, L9-.05, 33.2)], [(.05, 35.95, 34.75), (.05, 36.35, 34.8), (-.05, 36.35, 34.8), (-.05, 35.95, 34.75)]], 'grey'); B.tube([(0, 36.35, 34.6), (.05, 38.3, 34.8)], .022, 5, 'grey'); B.ring(.36, .02, 0, 36.95, 34.62, 'x', 20, 5, 'grey')
    # the drum of her main director: a base ring, a flat-sided shut house, a rolled crown with two hatches
    z = 29.1; B.lathe([(1.55, L9), (1.55, 36.75), (1.85, 36.8), (1.87, 36.9), (1.87, 37.12), (1.7, 37.18)], 0, 0, z, 'y', 52, 'grey'); N = 48; k_ = lambda R, a: (max(-1.42, min(1.42, R*math.sin(a))), z+R*1.02*math.cos(a)); r = lambda R, y: [(k_(R, 2*pi*i/N)[0], y, k_(R, 2*pi*i/N)[1]) for i in range(N)]
    B.loft([r(1.68, 37.14), r(1.72, 37.2), r(1.72, 38.2), r(1.66, 38.34), r(1.5, 38.42)], 'grey', caps=False); B.prism([(x, q) for x, _, q in r(1.5, 0)], 38.41, 38.43, 'grey'); [B.tube(r(1.725, y), .022, 5, 'grey', closed=True) for y in (37.2, 38.2)]; [B.lathe([(.2, 0), (.2, .07), (.14, .1), (0, .1)], x, 38.42, z+d, 'y', 16, 'dark') for x, d in ((.3, .7), (-.4, -.5))]
    B.box(1.9, .82, .3, 0, 37.75, z+1.72, .04, 'grey'); B.cube(1.5, .4, .03, 0, 37.8, z+1.88, 'glass'); [B.box(.3, .5, .42, x, 37.7, z+1.95, .03, 'dark') for x in (-.72, .72)]; [B.lathe([(.24, 1.35), (.24, 1.9), (.18, 1.95), (0, 1.95)], 0, 37.7, z-.4, a, 18, 'grey') for a in ('x', '-x')]
    # the tower of her air search set: a square foot, a round eight-sided head, the mattress ahead of it, the sweep's rangefinder in its waist
    ft = [(1.05, 25.25), (1.28, 25.6), (1.28, 27.25), (1.05, 27.6)]; B.loft([[(x*1.12, L9, 26.4+(q-26.4)*1.12) for x, q in mirror(ft)], [(x, 36.9, q) for x, q in mirror(ft)], [(x, 38.4, q) for x, q in mirror(ft)]], 'grey', caps=False); B.prism([(x*1.06, 26.4+(q-26.4)*1.06) for x, q in mirror(ft)], 38.38, 38.5, 'grey')
    B.lathe([(1.06, 38.5), (1.0, 39.7), (.98, 39.8), (.98, 41.45), (.9, 41.55), (.45, 41.72), (0, 41.76)], 0, 0, 26.45, 'y', 40, 'grey'); [B.ring(R, .022, 0, y, 26.45, 'y', 40, 5, 'grey') for R, y in ((1.03, 39.15), (.99, 39.8), (.99, 40.6), (.99, 41.4))]; [(B.push(T(0, 0, 26.45) @ RY(a)), strap(B, .08, 1.5, 0, 40.6, .98, .014), B.pop()) for a in [2*pi*k/8 for k in range(8)]]
    B.tube([(0, 41.7, 26.4), (0, 42.75, 26.35)], .045, 8, 'grey'); B.lathe([(.12, 0), (.12, .25), (.05, .32)], 0, 41.72, 26.4, 'y', 12, 'grey'); B.tube([(.95, 39.9, 25.5), (.95, 41.35, 25.4)], .03, 6, 'grey'); [B.rod((.8, y, 25.8), (.95, y, 25.5), .02, 5, 'grey') for y in (40.0, 41.2)]
    mattress(B, 0, 39.85, 27.55, 2.7, 1.95, .85); [B.rod((x, y, 27.0), (x, y, 27.55), .035, 6, 'grey') for x in (-.6, .6) for y in (40.05, 41.45)]
    B.push(T(0, 39.2, 26.45) @ RY(-.9)); [B.lathe([(.3, .85), (.3, 1.2), (.22, 1.26), (.22, 1.5), (.34, 1.56), (.34, 2.05), (.27, 2.12), (0, 2.12)], 0, 0, 0, a, 22, 'grey') for a in ('x', '-x')]; B.pop()
    B.loft([[(1.0, L9, 25.3), (1.0, 38.0, 25.3), (-1.0, 38.0, 25.3), (-1.0, L9, 25.3)], [(.85, L9, 23.7), (.85, 37.55, 23.75), (-.85, 37.55, 23.75), (-.85, L9, 23.7)]], 'grey'); [B.tube([(x, 38.3, 25.3), (x*1.1, 38.25, 23.9)], .045, 7, 'grey') for x in (-.5, .5)]; B.lathe([(.12, 0), (.12, .2), (0, .22)], .55, 38.2, 23.9, 'y', 12, 'grey')
    for s in (1, -1):
        for x, q, a in ((1.0, 32.6, .2), (1.45, 31.7, .9), (2.2, 30.0, 1.4), (2.2, 28.4, 1.5), (2.25, 24.6, 1.8), (1.6, 23.4, 2.6)): big_glasses(B, s*x, L9, q, s*a, .14)
        B.tube([(s*2.7, L9+.1, 30.4), (s*2.7, 37.9, 30.45)], .03, 6, 'grey'); B.rod((s*2.7, L9+1.9, 30.45), (s*2.62, lip, 30.0), .02, 5, 'grey'); B.box(.12, .28, .5, s*2.68, L9+.15, 30.3, .02, 'grey'); B.side([(23.7, lip-.25), (25.0, lip-.4), (23.7, lip-.6)], .3, s*2.6, mat='grey'); B.lathe([(.22, 0), (.22, .5), (.16, .55), (0, .55)], s*2.35, L9+.75, 22.9, '-z', 16, 'grey')
    knees(B, (((2.1, 30.0), (2.6, 30.0)), ((2.1, 28.0), (2.6, 28.0)), ((2.1, 26.0), (2.6, 26.0)), ((2.0, 24.2), (2.5, 24.2))), L9-.07, .3, False)


LAMPS = [('sl_jpn60', 3.35, L3+1.12, 29.4+DZ, 1)]
def tower(out):
    for f in (foot, galleries, lower_glass, third, pagoda, foretop):
        n = len(out); f(out); [B.pop() for B in out[n:]]


KINDS, SEATS, SHEET, FIT = {}, [], {}, {}
VIEWS = {'all': ((-34, 32, 72), (0, 24, 27), 40), 'port': ((92, 26, 26), (0, 25, 26), 26), 'aft': ((24, 32, -8), (0, 25, 26), 46), 'front': ((0, 27, 90), (0, 25, 28), 24)}


def build():
    out = []; tower(out); return out, {}
