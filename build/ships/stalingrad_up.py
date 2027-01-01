"""Steel Currents: Naval Battles. The Stalingrad's upperworks, traced off the owner's picture of her (1 Jan 2027): a camera was solved for it off where her guns
stand, and the heights and places below were read through it. Her long house in steps with the two 130s before it on tall drums; the narrow bridge tower under its
round-fronted open bridge, a prow of plate beneath that, one plain band of bulwark below; two funnels with ducts swept up before them; the director balls abreast;
the pole foremast and the three-legged mainmast. Plain plate all through, as the picture has it. Outlines run from aft up her port side. Metres."""
import ushakov_up as uu
from ushakov_up import *

A1, B2, CD, D1, D2, AD, N1, N2 = 8.1, 10.0, 11.8, 11.8, 14.3, 12.5, 9.6, 10.75       # her decks: the low gallery, the upper forties', the funnels', before, the tower's foot, aft; the twenty-fives' two floors
LAMPS = []
MD = SIDE = None                                                                         # her weather deck and her side, handed over by stalingrad.py
ZA, ZB = 32.7, 26.0                                                                      # the two 130s before her tower
HX = 3.6                                                                                 # her house's half breadth forward


def parapet(p, q, y0, y1, closed=False):
    "her bulwarks: one plain plate with an eased lip, nothing on it"
    q = outset(q, .045, closed); p.wall(q, lambda x, z: y0, lambda x, z: y1, .05, closed=closed); p.tube([(x, y1, z) for x, z in q], .05, 7, 'grey', closed=closed); p.tube([(x, y0+.02, z) for x, z in q], .03, 5, 'grey', closed=closed)
def deck_(p, q, y, th=.14, mat='deck'): p.prism(q, y-th, y-.008, 'grey'); p.prism(q, y-.01, y, mat, bottom=False)
def arc(r, a0, a1, z, n=18, x=0.0): return [(x+r*math.sin(lerp(a0, a1, i/n)), z+r*math.cos(lerp(a0, a1, i/n))) for i in range(n+1)]
def drum(p, r, y0, y1, z, x=0): p.lathe([(r+.07, y0-.05), (r+.07, y0+.06), (r, y0+.1), (r, y1-.1), (r+.07, y1-.05), (r+.07, y1), (0, y1)], x, 0, z, 'y', 64, 'grey')


def stanch(p, pts, h=1.05, every=1.3, **k):
    "her railings: four bars on stout posts, as plain to see as they are in the picture"
    q = [Vector(a) for a in pts]; [p.tube([a+Vector((0, h*(w+1)/4, 0)) for a in q], .027, 4, 'grey') for w in range(4)]
    for i, (a, c) in enumerate(zip(q, q[1:])):
        n = max(1, round((c-a).length/every)); [p.rod(tuple(a+(c-a)*(j/n)), tuple(a+(c-a)*(j/n)+Vector((0, h+.02, 0))),   .036, 6, 'grey') for j in range(n+(1 if i == len(q)-2 else 0))]
def lines_on(p, pts, y, **k): stanch(p, [(x, y(x, z) if callable(y) else y, z) for x, z in pts], **k)
def rail1(p, q, y, **k): [lines_on(p, side(q, s), y, **k) for s in S2]
def ball(p, x, y, z, yaw, R=1.9, base=True):
    "her director balls as the picture has them: a plain ball in a collar, a short round eye on each side, a stub of a periscope at its back, a small dish before"
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(R*.66, -R*1.25), (R*.58, -R*1.1), (R*.58, -R*.8), (R*.84, -R*.72), (R*.84, -R*.62), (0, -R*.62)], 0, 0, 0, 'y', 44, 'grey'); p.lathe([(R*math.cos(a), R*math.sin(a)) for a in [lerp(-.8, pi/2-.001, i/26) for i in range(27)]], 0, 0, 0, 'y', 72, 'grey')
        for s in S2:
            with p.at(RY(s*1.25) @ RX(-.12)): p.lathe([(R*.34, R*.9), (R*.34, R*.99), (R*.27, R*1.03), (R*.22, R*1.05), (R*.22, R*1.24), (R*.19, R*1.27), (0, R*1.27)], 0, 0, 0, 'z', 30, 'grey')
        with p.at(RX(-.3)): p.lathe([(R*.2, R*.9), (R*.2, R*1.15), (0, R*1.16)], 0, 0, 0, 'z', 24, 'grey'); p.loft([[(R*.5*a, R*(.1+.34*k), R*(1.14+.2*(k-.3)**2+.1*a*a)+o) for k, o in ((-1, 0), (-.3, 0), (.4, 0), (1, 0), (1, .05), (.4, .05), (-.3, .05), (-1, .05))] for a in (-1, -.5, 0, .5, 1)], 'grey', caps=True)
        with p.at(RX(.5)): p.lathe([(R*.19, R*.9), (R*.19, R*1.22), (R*.22, R*1.24), (R*.22, R*1.34), (R*.12, R*1.4), (0, R*1.4)], R*.1, 0, -R*.1, 'y', 20, 'grey') if False else None
        p.lathe([(R*.19, R*.8), (R*.19, R*1.14), (R*.22, R*1.16), (R*.22, R*1.26), (R*.12, R*1.32), (0, R*1.32)], R*.12, 0, -R*.42, 'y', 22, 'grey')


# ---- her house -----------------------------------------------------------------------------------------------------------------------------------------------------------
SIDE_ = [(7.9, -39.5), (8.45, -34.5), (8.5, -14.9), (8.72, -13.4), (8.75, 10.0), (9.1, 12.8), (4.9, 15.7), (4.9, 23.4), (HX, 24.3), (HX, 33.0), (1.4, 33.6)]
def house(out):
    H = P('House'); H.crease = 28; out.append(H); foot = lambda x, z: MD(x, z)
    # the low step all along her, with the bay that comes out to the foremost forty-five
    tier(H, SIDE_, foot, A1); rail1(H, [(8.95, 10.6), (9.0, 12.7), (4.82, 15.6), (4.82, 23.3), (HX+.05, 24.0)], A1, every=1.3)
    # before: the house between the two drums, then the block her tower stands on
    f = [(HX, 24.0), (HX, 33.0), (1.4, 33.6)]; H.prism(mirror(f), A1-.05, D1-.02, 'grey', top=False, bottom=False); H.prism(mirror([(HX+.06, 24.1), (HX+.06, 33.06), (1.42, 33.66)]), D1-.12, D1, 'deck'); rail1(H, [(HX-.02, 24.3), (HX-.02, 33.0), (2.4, 33.35)], D1, every=1.3)
    f = [(HX, 9.0), (HX, 24.0)]; H.prism(mirror(f), A1-.05, D2-.02, 'grey', top=False, bottom=False); H.prism(mirror([(3.5, 5.2), (HX+.06, 9.0), (HX+.06, 24.08)]), D2-.12, D2, 'deck')
    for s in S2: H.loft([[(s*(HX-.05)+e, D2-.14, 8.95), (s*(HX-.05)+e, D2-.14, 5.6), (s*(HX-.05)+e, 12.2, 8.95)] for e in (-.05, .05)], 'grey', caps=True)
    for s in S2:
        w = [(HX, 13.3), (4.4, 13.5), (4.4, 15.6), (HX, 15.9)]; plate_(H, s, w, D2, .13); lines_on(H, side(w[1:3], s), D2, every=1.1); lines_on(H, side([(HX, 15.9), (HX, 23.9), (2.2, 24.0)], s), D2, every=1.3)
        ladder_(H, s*(8.95), MD(8.9, 11.9), A1, 11.2, s*pi/2)
        H.box(1.0, 1.25, 2.3, s*5.5, A1+.62, 14.2, .05, 'grey'); H.box(.6, .8, 3.4, s*5.9, A1+.4, 10.2, .05, 'grey'); H.box(.8, .9, 1.0, s*6.1, A1+.45, 7.6, .05, 'grey')        # the big locker at the bend and the low ones by the gun
        for z0, l in ((30.6, 3.4), (26.9, 3.6)): H.box(.7, .6, l, s*(HX+.5), MD(4, z0)+.34, z0, .05, 'grey')                                                                         # long lockers along its foot
        H.box(.8, .8, .8, s*(HX+.5), MD(4, 33)+.42, 33.0, .05, 'grey')
        # rafts stood up against her: one on the low step's wall, one higher, one lying in the bay
        raft(H, T(s*4.98, 6.9, 22.9) @ RY(s*pi/2) @ RX(pi/2), 1.75, 2.7); raft(H, T(s*(HX+.12), 10.2, 12.3) @ RY(s*pi/2) @ RX(pi/2), 1.5, 2.7); raft(H, T(s*6.9, A1+.2, 11.6) @ RY(s*.5), 1.5, 3.0)
        sc(H, s*2.95, D1, s*2.95, D2, 25.6, 23.9)
    # the drums: the lower 130's up from the weather deck through its railed gallery, the upper's between two decks
    D = P('Gun_Drums'); D.crease = 30; out.append(D); drum(D, 2.1, MD(0, ZA), 13.0, ZA); drum(D, 2.05, D1, 14.6, ZB)
    g = [(HX-.1, 29.9), (4.2, 31.4)]+arc(4.25, 1.75, .02, ZA, 14); deck_(D, mirror(g), A1+.02, .16); lines_on(D, [(x*.985, z) for x, z in mirror(g)], A1+.02, every=1.15); D.tube([(x, A1-.06, z) for x, z in mirror(g)], .05, 6, 'grey')
    D.lathe([(2.0, D2-.5), (2.5, D2-.16), (2.55, D2-.1), (2.55, D2), (2.0, D2)], 0, 0, ZB, 'y', 60, 'grey'); D.door(1.0, MD(0, 34.7)+.1, ZA+1.86, 'z+', .62, 1.5); D.rungs(-.9, MD(0, 34)+.2, A1, ZA+1.9, 'z+', .42, .3, .1)
def raft(p, m, w, l):
    "a float: a fat ring in red with its ends and lashings in yellow, a slatted floor in it"
    q = uu.rrect(w/2-.2, l/2-.2, min(.5, w/2-.23), 0, 7); q = [a for i, a in enumerate(q) if math.dist(a, q[i-1]) > 1e-3]; n = len(q)
    with p.at(m):
        p.tube([(x, 0, z) for x, z in q], .2, 9, 'red', closed=True); p.prism([(x*.86, z*.92) for x, z in q], -.05, .04, 'red')
        for i in range(0, n, 3): a, b = q[i], q[(i+1) % n]; d = Vector((b[0]-a[0], 0, b[1]-a[1])); k = .5 if d.length < .5 else .24; p.tube([(lerp(a[0], b[0], t), 0, lerp(a[1], b[1], t)) for t in (0, k, min(1, 2*k))], .215, 9, 'yellow')
def sc(p, x0, y0, x1, y1, z0, z1):
    "a ladder with treads and handrails, x0 y0 z0 at its foot"
    for e in (-.35, .35): p.beam((x0+e, y0, z0), (x1+e, y1, z1), .05, .2, 'grey'); p.tube([(x0+e, y0+.9, z0), (x1+e, y1+.9, z1)], .02, 5, 'rail'); p.rod((x0+e, y0, z0), (x0+e, y0+.9, z0), .02, 5, 'rail')
    n = max(3, round((y1-y0)/.25)); [p.cube(.66, .03, .2, x0, lerp(y0, y1, (i+.5)/n), lerp(z0, z1, (i+.5)/n), 'grey') for i in range(n)]


# ---- her bridge tower ----------------------------------------------------------------------------------------------------------------------------------------------------
ZT = 18.5
def bridge(out):
    A = P('Bridge_Tower'); A.crease = 26; out.append(A)
    lo = [(3.3, 8.9), (3.35, 17.2)]+arc(3.3, 1.45, .0, ZT, 16); A.prism(mirror(lo[:-1]+[(.01, ZT+3.3)]), D2-.05, 21.9, 'grey', bottom=False)
    b = [(3.3, 5.9), (3.3, 9.0)]; A.prism(mirror(b), 17.5, 21.9, 'grey')                                                       # its after part hangs out over the funnel's foot
    hi = [(2.55, 12.2), (2.65, 17.0)]+arc(2.7, 1.45, .0, ZT, 16); A.prism(mirror(hi[:-1]+[(.01, ZT+2.7)]), 21.8, 24.1, 'grey', bottom=False, top=False)
    deck_(A, mirror([(3.95, 6.1), (3.95, 11.0), (3.4, 11.3), (3.4, 16.5), (2.0, 20.2)]), 21.95, .16); rail1(A, [(.01, 6.15), (3.88, 6.15), (3.88, 10.9)], 21.95, every=1.1)
    for s in S2:
        doors(A, (2.6, 12.2), (2.65, 17), 22.0, (.35,), .7, 1.65, (s,))
    # the closed bridge's band: one plain bulwark from a flat face forward, back along her and out to a small box at its end
    B = P('Bridge'); B.crease = 22; out.append(B); y0, y1 = 19.25, 20.75; w = [(3.3, 9.7), (4.75, 9.9), (4.75, 11.7), (4.35, 11.75), (4.05, 19.8), (1.0, 23.8)]; deck_(B, mirror(w), y0+.12, .14); q = side(w, 1); parapet(B, mirror(w)[0:2*len(w)], y0, y1)
    # its lights: a low upright row across her front, raked panes running up from that to the tower
    w = .98; pf = [(23.74, y1-.05), (23.74, 21.35), (21.75, 22.75), (21.3, 22.75), (21.3, y1-.05)]                           # a narrow hood over the flat of her front: its face, its raked top in slats, dark glass in its sides
    B.loft([[(x, v, z) for z, v in pf] for x in (-w, w)], 'glass', caps=True); [B.tube([(s*w, v, z) for z, v in pf], .05, 6, 'grey', closed=True) for s in S2]
    for i in range(7): t = i/6; B.beam((-w, lerp(21.35, 22.75, t)+.03, lerp(23.74, 21.75, t)), (w, lerp(21.35, 22.75, t)+.03, lerp(23.74, 21.75, t)), .05, .13, 'grey')
    [B.beam((x, y1, 23.77), (x, 21.35, 23.77), .07, .06, 'grey') for x in (-w, -.5, 0, .5, w)]; [B.beam((s*(w+.01), y1, z), (s*(w+.01), lerp(21.35, 22.75, min(1, (23.74-z)/2)), z), .05, .08, 'grey') for s in S2 for z in (23.0, 22.3, 21.6)]
    # the prow of plate under the open bridge
    B.loft([[(e, 24.25, 24.0), (e, 24.25, 20.9), (e, 21.0, 20.9), (e, 21.0, 21.25)] for e in (-.28, .28)], 'grey', caps=True)
    # the wings half way up, plain plate, open abaft
    O = P('Open_Bridge'); O.crease = 24; out.append(O)
    for s in S2:
        w = [(3.3, 11.2), (4.15, 11.3), (4.3, 15.5), (2.4, 18.9)]; plate_(O, s, w, 21.5, .14); parapet(O, side(w, s), 21.35, 22.85); fn.big_glasses(O, s*3.6, 21.5, 14.2, s*1.4)
    # the open bridge: round before, straight down her sides, the ball in its well; abaft it the roof with the great director
    op = [(3.35, 16.9), (3.35, 20.8)]+[(3.35*math.sin(a), 20.8+3.4*math.cos(a)) for a in [lerp(pi/2, 0, i/14) for i in range(1, 15)]]; o = mirror(op[:-1]+[(.01, 24.2)]); deck_(O, o, 24.42, .225); parapet(O, o, 24.2, 26.55); O.prism(mirror([(3.2, 16.9), (3.2, 19.2)]), 24.5, 26.46, 'grey')
    r = [(2.3, 7.0), (2.95, 9.6), (2.95, 16.9), (3.35, 17.0), (3.35, 19.3)]; O.prism(mirror([(2.3, 5.2), (2.95, 8.8), (2.95, 17.0)]), 24.0, 26.45, 'grey'); deck_(O, mirror(r), 26.58, .14); rail1(O, [(2.2, 9.7), (2.88, 9.9), (2.88, 16.9), (3.28, 17.1), (3.28, 19.25)], 26.58, every=1.1); lines_on(O, [(3.2, 19.25), (1.9, 19.3)], 26.58, every=1); lines_on(O, [(-3.2, 19.25), (-1.9, 19.3)], 26.58, every=1)
    for s in S2:
        w = [(2.3, 6.3), (3.6, 7.6), (4.15, 8.4), (4.15, 16.0), (3.3, 16.7)]; plate_(O, s, w, 24.15, .14); parapet(O, side(w, s), 24.0, 25.8); [fn.big_glasses(O, s*3.55, 24.15, z, s*1.5) for z in (14.8, 10.4)]; [fn.big_glasses(O, s*2.7, 24.43, z, s*a) for z, a in ((21.6, .9), (19.9, 1.3))]
        g = [(3.3, 6.4), (5.6, 6.3), (6.2, 7.1), (5.9, 9.3), (4.5, 11.0), (3.3, 11.1)]; plate_(O, s, g, 17.35, .16); lines_on(O, side(g[:-1], s), 17.35, every=1.0); O.loft([[(s*3.3, 17.1, 7.0), (s*5.2, 17.1, 7.2), (s*5.0, 17.1, 9.0), (s*3.3, 17.1, 10.4)], [(s*3.28, 15.7, 8.3), (s*3.5, 15.7, 8.3), (s*3.5, 15.7, 9.3), (s*3.28, 15.7, 9.3)]], 'grey', caps=True); LAMPS.append((s*5.1, 17.35, 7.6, s*pi/2)); projector(O, s*5.1, 17.35, 7.6, s*pi/2)
    D = P('Directors_Fore'); D.crease = 30; out.append(D); ball(D, 0, 27.1, 21.5, .1, 1.95); great(D, 0, 26.58, 12.5, .06)
    # the trunk the foremast rises out of, a plain box at the roof's after end, a post of it carried down behind
    C = P('Mast_House'); C.crease = 26; out.append(C); m = [(1.5, 4.7), (1.5, 9.2)]; C.prism(mirror(m), 26.4, 29.2, 'grey', bottom=False); C.tube([(x, 29.18, z) for x, z in mirror(m)], .05, 6, 'grey', closed=True); C.prism(mirror([(.85, 4.8), (.85, 6.5)]), 21.9, 26.5, 'grey', top=False, bottom=False); C.door(-.5, 26.65, 9.22, 'z+', .7, 1.6)
def great(p, x, y, z, yaw):
    """Her great director as the picture has it: a plain pillar; a slab-sided house with a box each end, a fat tube run out of a splayed port at either end of each,
    the roof stepped, a tall hooded head on it. y: the deck it stands on."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(1.15, 0), (1.15, .08), (1.02, .14), (1.02, 2.05), (1.2, 2.12), (0, 2.12)], 0, 0, 0, 'y', 48, 'grey'); y0 = 2.1
        p.loft([[(a*e, v, b*e) for a, b in mirror([(1.45, -2.1), (1.45, 2.1)])] for v, e in ((y0, .9), (y0+.35, 1), (y0+1.9, 1), (y0+2.15, .9))], 'grey', caps=True)
        for s in S2:
            for zz in (1.35, -1.35): p.loft([[(s*a, v, zz+b*f) for a, b in ((1.0, -1.02), (1.0, 1.02), (2.75, .95), (2.75, -.95))][::s] for v, f in ((y0+.25, .9), (y0+.45, 1), (y0+1.6, 1), (y0+1.78, .93))], 'grey', caps=True)
            for zz, l in ((1.35, 5.0), (-1.35, 5.0)):
                p.loft([[(s*u, y0+1.02+a*h, zz+b*h) for a, b in ((-1, -1), (-1, 1), (1, 1), (1, -1))][::s] for u, h in ((2.6, .78), (3.05, .74), (3.05, .6), (2.72, .36))], 'grey', caps=True); p.lathe([(0, 2.6), (.3, 2.6), (.3, l-.25), (.34, l-.2), (.34, l), (.3, l+.04), (0, l+.04)], 0, y0+1.02, zz, 'x' if s > 0 else '-x', 26, 'grey'); p.box(.3, .34, .3, s*(l-.45), y0+1.02, zz+.36, .03, 'grey'); p.lathe([(.26, l+.045), (0, l+.05)], 0, y0+1.02, zz, 'x' if s > 0 else '-x', 22, 'dark')
        p.loft([[(a*e, v, b*e) for a, b in mirror([(1.15, -1.7), (1.15, 1.2)])] for v, e in ((y0+2.12, 1), (y0+2.38, .86))], 'grey', caps=True)
        p.loft([[(a, v, b+o) for a, b in mirror([(.34, -.42), (.34, .36)])] for v, o in ((y0+2.35, 0), (y0+3.1, .04), (y0+3.55, -.12))], 'grey', caps=True); p.cube(.44, .4, .03, 0, y0+3.0, .41, 'glass'); [p.lathe([(.2, 0), (.2, .25), (.14, .42), (0, .46)], s*.85, y0+2.12, .7, 'y', 18, 'grey') for s in S2]


# ---- her funnels ---------------------------------------------------------------------------------------------------------------------------------------------------------
def funnels(out):
    for nm, FW, za, zf, duct in (('Funnel_Fore', 2.85, -7.0, 4.2, True), ('Funnel_After', 2.62, -35.1, -24.7, False)):
        A = P(nm); A.crease = 30; out.append(A); z0, hl = (za+zf)/2, (zf-za)/2; r = 1.8; q = lambda e=0.0: uu.rrect(FW+e, hl+e, r+e, z0, 9); R = lambda o, v: [(x, v(z) if callable(v) else v, z) for x, z in o]; ys = 21.75
        A.loft([R(q(), B2-.2 if duct else CD-.05), R(q(), ys-.5), R(q(-.1), ys+.05), R(q(-.38), ys+.5), R(q(-.75), ys+.72)], 'grey', caps=True)
        for v in (17.2, 19.4): A.tube([(x, v, z) for x, z in q(.004)], .014, 4, 'grey', closed=True)
        C = P(nm+'_Cap'); C.crease = 30; out.append(C); c0 = z0-(.75 if duct else -.1); cq = lambda e: uu.rrect(FW-.95+e, hl-(1.45 if duct else 1.15)+e, 1.35+e, c0, 9); tp = lambda o=0.0: (lambda z: lerp(22.45, 25.35, (z-(c0-hl+1.1))/(2*hl-2.2))+o)                 # the black cap, high before and drawn down aft
        C.loft([R(cq(0), ys+.66), R(cq(.05), tp(-.08)), R(cq(.1), tp(-.04)), R(cq(.1), tp(.03)), R(cq(-.08), tp(.03)), R(cq(-.14), lambda z: max(ys+.75, tp()(z)-1.4))], 'black', caps=False); C.prism(cq(-.12), ys+.68, ys+.8, 'black')
        for x in (-.9, .9): C.tube([(x*(1-.0*t), tp()(lerp(c0+hl-1.5, c0-hl+1.5, t))+1.15*math.sin(pi*t)**.7, lerp(c0+hl-1.5, c0-hl+1.5, t)) for t in [i/14 for i in range(15)]], .05, 6, 'dark')                                       # the hoops her cover is hung on
        for t in (.3, .62): z = lerp(c0+hl-1.5, c0-hl+1.5, t); C.tube([((FW-.95)*math.cos(a), tp()(z)+1.15*math.sin(pi*t)**.7*math.sin(a), z) for a in [pi*i/14 for i in range(15)]], .05, 6, 'dark')
        for s in S2:
            for i, zz in enumerate((2.35, .4, -1.55, -3.5) if duct else (2.9, .95, -1.0, -2.95)):
                z = z0+zz; A.push(T(s*(FW+.004), 0, z) @ RY(s*pi/2)); A.cube(.5, .5, .02, 0, 16.5, .004, 'dark'); A.tube([(a, 16.5+b, .03) for a, b in ((-.27, -.27), (.27, -.27), (.27, .27), (-.27, .27))], .045, 5, 'grey', closed=True); A.cube(1.5, 1.9, .02, 0, 14.85, .004, 'dark'); [A.beam((-.75, 14.85+e, .03), (.75, 14.85+e, .03), .03, .08, 'grey') for e in (-.75, -.5, -.25, 0, .25, .5, .75)]; A.tube([(a, 14.85+b, .035) for a, b in ((-.8, -.99), (.8, -.99), (.8, .99), (-.8, .99))], .05, 5, 'grey', closed=True); A.pop()
            ladder_(A, s*(FW-.25), CD, 22.0, z0-hl+.75, s*2.4)
        # the duct that sweeps up into her from before
        if duct:                                                                                                       # a broad flank of plate leaning aft, wide at her low deck and drawn in to her casing
            pr = [(A1-.05, 8.9, 4.35), (10.2, 7.6, 4.0), (12.6, 5.9, 3.55), (15.0, 4.2, 3.15), (17.2, 2.6, 2.86), (18.6, 1.5, 2.6)]
            bk = lambda v: lerp(-1.2, 1.9, min(1, (v-A1)/7)); F_ = FW-.03
            A.loft([[(-F_, v, bk(v)-.6), (-h, v, bk(v)), (-h, v, o-.35), (-h+.35, v, o), (h-.35, v, o), (h, v, o-.35), (h, v, bk(v)), (F_, v, bk(v)-.6)] for v, o, h in pr], 'grey', caps=True)
        else:                                                                                                          # one sheet drawn down in a long curve to a low hump on the deck, flaring as it goes
            pr = [(17.9, -25.3, 1.9), (16.9, -24.8, 2.1), (15.6, -24.0, 2.35), (14.5, -22.9, 2.6), (13.9, -21.6, 2.75), (13.65, -20.4, 2.8)]
            A.loft([[(-h, CD-.03, z), (-h*.99, v-.05*(v-CD), z), (-h*.93, v, z), (h*.93, v, z), (h*.99, v-.05*(v-CD), z), (h, CD-.03, z)] for v, z, h in pr], 'grey', caps=True)
            pr = [(CD-.03, -22.2), (13.5, -21.9), (13.72, -21.2), (13.74, -19.6), (13.5, -18.7), (12.9, -17.6), (CD-.03, -16.4)]; A.loft([[(x, v, z) for v, z in pr] for x in (-4.5, 4.5)], 'grey', caps=True)
        if duct:
            for s in S2:
                w = [(2.6, 1.9), (3.95, 1.7), (4.0, 3.8), (2.0, 5.2)]; plate_(A, s, w, 18.1, .12); lines_on(A, side(w, s), 18.1, every=.9)                                                 # the small stage at its shoulder
                A.push(T(s*3.98, 10.2, 6.4) @ RY(s*pi/2)); A.lathe([(.62, 0), (.62, .12), (.5, .16), (0, .16)], 0, 0, 0, 'z', 26, 'grey'); A.pop()


# ---- amidships and aft ---------------------------------------------------------------------------------------------------------------------------------------------------
NESTS = [(9.0, N1, -12.3, 0), (9.0, N2, -18.2, 0), (7.3, N2, -27.9, pi), (7.3, N1+.0, -33.2, pi), (6.6, N1, -39.6, pi)]
def after(out):
    M = P('Midships_House'); M.crease = 28; out.append(M)
    u = [(8.47, -31.0), (8.5, -14.9), (8.72, -13.4), (8.75, .9), (3.2, 1.5)]; M.prism(mirror(u), A1-.05, B2-.02, 'grey', top=False, bottom=False); M.prism(outset(mirror(u), .05, True), B2-.12, B2, 'deck'); rail1(M, [(8.65, -1.4+2.2), (3.3, 1.42)], B2, every=1.2)
    c = [(7.0, -31.4), (8.0, -31.0), (8.0, -10.9), (8.2, -8.6), (3.0, -5.1)]; M.prism(mirror(c), B2-.05, CD-.02, 'grey', top=False, bottom=False); M.prism(outset(mirror(c), .05, True), CD-.12, CD, 'deck'); rail1(M, [(7.95, -15.2), (7.95, -10.9), (8.13, -8.6), (3.1, -5.1)], CD, every=1.2)
    for s in S2:
        # the forties' two bays: a half-round of plain bulwark, swept up at its after end
        for yc, zc, x0 in ((A1, 4.07, 8.26), (B2, -4.0, 8.26)):
            a = [(x0+2.75*math.sin(t), zc+2.75*math.cos(t)) for t in [lerp(.35, pi-.1, i/18) for i in range(19)]]; fl = [(8.0, zc-2.9)]+a[::-1]+[(8.0, zc+2.75)]; plate_(M, s, fl, yc+.02, .3); wq = [(8.72, zc-3.1)]+a[::-1][1:]; top = table([(-pi, yc+2.1), (-2.2, yc+1.05), (4, yc+.95)])
            Q = side(wq, s); M.wall(Q, lambda x, z: yc-.3, lambda x, z: yc+(.95 if z > zc-1.6 else lerp(.95, 1.9, min(1, (zc-1.6-z)/1.3))), .06); M.tube([(x, yc+(.95 if z > zc-1.6 else lerp(.95, 1.9, min(1, (zc-1.6-z)/1.3))), z) for x, z in Q], .05, 7, 'grey')
        M.box(.8, .95, 3.0, s*5.2, B2+.48, .1, .05, 'grey'); M.box(.7, .85, 1.0, s*5.0, B2+.43, -2.4, .05, 'grey'); M.box(.45, .55, 3.6, s*6.6, B2+.3, -.9+.4, .04, 'grey') ; ladder_(M, s*4.4, B2, CD+.9, -5.85, s*.5)
        # the twenty-fives' bays on their knees, then the long bulwark that steps down aft
        for y, w, kn in ((N1, [(8.5, -15.2), (10.25, -14.7), (10.4, -11.2), (8.4, -9.0)], (-11.6, -14.2)), (N2, [(8.5, -21.6), (9.25, -21.2), (10.3, -17.2), (8.3, -15.3)], (-16.8, -19.6))):
            plate_(M, s, w, y, .2); parapet(M, side(w[1:] if y == N2 else w, s), y-.2, y+1.0+(.15 if y == N2 else 0)); [M.loft([[(s*8.45, y-.2, z+e), (s*10.0, y-.2, z+e), (s*9.5, y-1.3, z+e), (s*8.45, y-3.3, z+e)] for e in (-.6, .6)], 'grey', caps=True) for z in kn]
        w = [(7.9, -31.2), (9.0, -30.8), (9.2, -21.3)]; plate_(M, s, [(7.9, -31.0), (8.98, -30.8), (9.18, -21.3), (7.9, -21.3)], N2, .2); parapet(M, side(w, s), N2-.25, N2+1.15); M.prism(side([(7.8, -31.0), (8.9, -30.8), (9.1, -21.4), (7.8, -21.4)], s), B2-.1, N2-.15, 'grey')
        w = [(5.6, -44.0), (7.5, -43.8), (8.85, -36.4), (8.85, -31.0)]; plate_(M, s, [(3.0, -44.0)]+w[1:]+[(3.0, -31.0)], N1, .2); parapet(M, side(w, s), N1-.5, N1+1.0); M.prism(side([(3.0, -43.6), (7.2, -43.5), (8.45, -36.4), (8.45, -31.0), (3.0, -31.0)], s), A1-.1, N1-.15, 'grey'); M.box(.5, .8, 1.6, s*8.0, N2+.4, -23.0-3.2, .05, 'grey')
        dishset(M, s*6.9, CD, -9.3, s*1.1, .8); raft(M, T(s*5.1, CD+.22, -9.3) @ RY(s*1.2), 1.5, 3.1); raft(M, T(s*8.0, 7.6, -42.0) @ RY(s*pi/2) @ RX(pi/2), 1.3, 3.0)
    # the low trunk the after duct comes down to, sloped before, a long locker across its foot
    M.box(7.6, .55, .5, 0, CD+.28, -12.9, .04, 'grey')
    # after house: tall steps round the mainmast's foot, then the two after forties' platforms one over the other
    A = P('After_House'); A.crease = 28; out.append(A); t0 = [(2.6, -63.2), (4.2, -61.6), (4.6, -51.0), (6.6, -46.4), (7.9, -39.4), (7.9, -36.0)]; A.prism(mirror(t0), lambda x, z: MD(x, z)-.1, N1-.02, 'grey', top=False, bottom=False); A.prism(outset(mirror(t0), .04, True), N1-.14, N1-.02, 'deck')
    t1 = [(3.4, -57.6), (4.5, -55.0), (4.6, -37.1), (4.6, -36.0)]; A.prism(mirror(t1), N1-.05, AD-.02, 'grey', top=False, bottom=False); A.prism(outset(mirror(t1), .05, True), AD-.12, AD, 'deck'); rail1(A, [(4.5, -51.6), (4.52, -36.2)], AD, every=1.2); rail1(A, [(7.2, -44.6), (5.0, -50.4), (4.5, -52.0)], N1, every=1.2)
    for z, y, r, a0 in ((-54.94, AD, 3.35, 1.1), (-61.05, 10.42, 3.1, 1.15)):                                                       # each in a round of plain bulwark open before
        q = [(r*math.sin(a), z-r*math.cos(a)) for a in [lerp(-pi+a0, pi-a0, i/28) for i in range(29)]]; A.lathe([(r+.02, y-.22), (r+.02, y-.01), (0, y-.01)], 0, 0, z, 'y', 64, 'grey'); A.lathe([(r, y), (0, y+.004)], 0, 0, z, 'y', 64, 'deck'); parapet(A, q[::-1], y-.3, y+1.35)
    A.lathe([(2.1, MD(0, -61)-.1), (2.1, 10.3), (0, 10.3)], 0, 0, -61.05, 'y', 56, 'grey')
    a = [(1.7, -41.4), (3.1, -40.9), (3.1, -37.4), (1.9, -33.9+.0)]; w = mirror([(3.1, -41.3), (3.1, -36.8)]+[(2.2, -37.0+.0)][:0]); A.prism(mirror([(2.4, -47.9), (2.6, -38.0)]), AD-.05, 14.75, 'grey'); deck_(A, mirror([(2.5, -48.6), (3.15, -47.6), (3.15, -38.4), (2.6, -37.9)]), 14.9, .16); parapet(A, mirror([(3.15, -42.0), (3.15, -38.4), (2.6, -37.9)]), 14.75, 16.2); rail1(A, [(.01, -48.5), (2.4, -48.5), (3.08, -47.5), (3.08, -42.0)], 14.9, every=1.1)
    A.lathe([(1.7, 14.85), (1.7, 15.0), (1.55, 15.1), (1.55, 19.8), (1.66, 19.9), (1.66, 20.0), (0, 20.0)], 0, 0, -46.1, 'y', 56, 'grey'); A.lathe([(1.62, 20.005), (0, 20.01)], 0, 0, -46.1, 'y', 48, 'deck'); lines_on(A, [(1.6*math.sin(v), -46.1+1.6*math.cos(v)) for v in [2*pi*i/14 for i in range(15)]], 20.0, every=.8, h=.9); A.door(0, 15.0, -44.52, 'z+', .66, 1.6)
    A.box(1.4, 1.1, .9, 0, 15.45, -39.4, .05, 'grey'); ready_box(A, 2.2, 14.9, -44.6, 1.0, .8, .5, pi/2); dishset(A, 0, AD+.0, -50.4, pi, .8)
    for s in S2: sc(A, s*4.0, N1, s*4.0, AD, -34.0+.2, -36.3); doors(A, (4.6, -51), (4.6, -37), N1+.05, (.45,), .7, 1.65, (s,)); A.box(.6, .5, 4.6, s*3.9, AD+.27, -43.2, .05, 'grey')
    # the director balls abreast of her, each on a plain pillar with a small railed stage
    D = P('Directors_After'); D.crease = 30; out.append(D)
    for s in S2:
        x, z = s*7.9, -23.4; drum(D, 1.3, CD-.1, 14.0, z, x); D.lathe([(1.25, 13.95), (1.75, 14.1), (1.75, 14.18), (0, 14.18)], x, 0, z, 'y', 48, 'grey'); lines_on(D, [(x+1.7*math.sin(a), z+1.7*math.cos(a)) for a in [lerp(-2.2, 2.2, i/12)+(0 if s > 0 else pi)*0+pi*(1 if s < 0 else 1) for i in range(13)]], 14.18, every=.8, h=.8); ball(D, x, 16.2, z, pi-s*.5 if s > 0 else pi+.5, 1.9, False); D.lathe([(1.1, 14.1), (1.1, 14.9), (0, 14.9)], x, 0, z, 'y', 40, 'grey'); ladder_(D, x+s*1.33, CD, 14.9, z, s*pi/2)
    boats(out)
def boats(out):
    B = P('Boats'); B.crease = 30; out.append(B)
    for s in S2:
        for zc, x, l in ((29.5, 12.1, 8.2), (-22.3, 13.1, 7.6), (-43.6, 12.7, 8.6)):                                             # open pulling boats, lying along her edge on low chocks
            v = MD(x, zc); a = math.atan2(SIDE(zc-2)-SIDE(zc+2), 4); B.whaleboat(s*x, v+.45, zc, l, 2.1, 1.05, -s*a, False, 'wood', ()); [B.box(1.5, .5, .3, s*x, v+.23, zc+e, .04, 'grey') for e in (-2.3, -.8, .8, 2.3)]
        x, z = 11.9, -56.4; v = MD(x, z)
        with B.at(T(s*x, v, z)): cutter(B); [B.loft([[(a, h, e+k) for a, h in ((-1.5, 0), (1.5, 0), (1.5, 1.2), (.5, .55), (-.5, .55), (-1.5, 1.2))] for k in (-.12, .12)], 'grey', caps=True) for e in (-2.9, 2.9)]
        # the crane by her after house: a post, a lattice jib laid aft, its blocks
        a, b = s*7.3, -46.2; v = MD(7.3, b); B.lathe([(1.0, v-.05), (1.0, v+.08), (.5, v+.14), (.42, v+3.4), (.6, v+3.5), (.6, v+3.7), (.34, v+3.8), (.27, v+6.9), (.4, v+7.0), (.4, v+7.3), (.2, v+7.5), (0, v+7.5)], a, 0, b, 'y', 32, 'grey'); h, tip = (a, v+3.1, b-.7), (s*8.6, v+4.0, b-11.4); J = lambda t, u, w: (lerp(h[0], tip[0], t)+u*lerp(.55, .18, t), lerp(h[1], tip[1], t)+w, lerp(h[2], tip[2], t)); n = 12
        for u in S2: B.beam(J(0, u, 0), J(1, u, 0), .1, .14, 'grey'); B.beam(J(0, u, .75), J(1, u, .2), .08, .1, 'grey'); [B.rod(J(i/n, u, 0 if i % 2 else lerp(.75, .2, i/n)), J((i+1)/n, u, lerp(.75, .2, (i+1)/n) if i % 2 else 0), .03, 5, 'grey') for i in range(n)]
        [B.rod(J(i/n, -1, 0), J(i/n, 1, 0), .03, 5, 'grey') for i in range(n+1)]; B.tube([(a, v+7.3, b), J(1, 0, .2)], .025, 5, 'rail'); B.box(1.2, .9, 1.0, a-s*.1, v+4.25, b+.9, .05, 'grey'); B.lathe([(.16, -.35), (.22, -.1), (.1, .2), (0, .22)], tip[0], tip[1]-.3, tip[2], 'y', 14, 'dark')
def cutter(p):
    "the motor cutter in her chocks: red below, a grey side, a red deck, a low grey cabin with a wheelhouse and rails aft"
    L_, W_, H_ = 11.0, 2.9, 1.35; n = 16; R = []
    for i in range(n+1):
        t = i/n; w = W_/2*(min(1, (1-t)*2.0+.02)**.6); sh = H_*(1+.25*t*t); k = .6*max(0, t-.7)**1.5*2.4; R.append([(a*w, .45+(k*H_ if b == 0 else b*sh), L_/2*(2*t-1)) for a, b in ((.05, 0), (.7*(1-t*.3), .25), (.94, .5), (1, 1), (-1, 1), (-.94, .5), (-.7*(1-t*.3), .25), (-.05, 0))])
    p.loft(R, 'grey', caps=True); [p.add([v for r in R for v in ((r[j][0]*1.012, r[j][1], r[j][2]), (r[j+1][0]*1.012, r[j+1][1]-.02, r[j+1][2]))], [((2*i, 2*i+2, 2*i+3, 2*i+1) if j < 3 else (2*i+1, 2*i+3, 2*i+2, 2*i))[::-1] for i in range(n)], 'red') for j in (0, 1)]; [p.add([v for r in R for v in ((r[j][0]*1.012, r[j][1], r[j][2]), (r[j+1][0]*1.012, r[j+1][1]-.02, r[j+1][2]))], [(2*i, 2*i+2, 2*i+3, 2*i+1)[::-1] for i in range(n)], 'red') for j in (5, 6)]
    p.add([v for r in R for v in ((r[3][0], r[3][1]+.015, r[3][2]), (r[4][0], r[4][1]+.015, r[4][2]))], [(2*i, 2*i+1, 2*i+3, 2*i+2)[::-1] for i in range(n)], 'red'); [p.tube([(r[j][0], r[j][1]+.02, r[j][2]) for r in R], .06, 6, 'grey') for j in (3, 4)]
    v = .45+H_
    for w, a, b, h0, h1 in ((1.05, -2.2, 3.0, 0, .75), (.9, -1.6, 1.3, .72, 1.5)): p.loft([[(x, v+h0, z) for x, z in ((-w, a), (-w, b), (w, b), (w, a))], [(x*.88, v+h1, z*.94) for x, z in ((-w, a), (-w, b), (w, b), (w, a))]], 'grey', caps=True); [p.cube(.02, .3, .55, s*(w*.93+.012), v+lerp(h0, h1, .58), lerp(a, b, t), 'glass') for s in S2 for t in (.25, .5, .75)]
    p.cube(1.1, .36, .02, 0, v+1.16, 1.27, 'glass'); p.rail([(-1.25, v, -2.4), (-1.35, v, -5.3), (1.35, v, -5.3), (1.25, v, -2.4)], .8, 2, .9); p.rod((0, v+1.5, 0), (0, v+2.7, 0), .05, 6, 'grey'); p.beam((-.3, v+2.4, 0), (.3, v+2.4, 0), .05, .06, 'grey')


# ---- her masts ----------------------------------------------------------------------------------------------------------------------------------------------------------
def bare_yard(p, y, z, w, r=.14):
    for s in S2: p.tube([(0, y, z), (s*w*.55, y-.02, z), (s*w, y-.06, z)], 1, mat='grey', r=r) if False else p.tube([(0, y, z), (s*w, y-.05, z)], r, 9, 'grey')
def masts(out):
    F = P('Foremast'); F.crease = 36; out.append(F); zf = 5.7; F.lathe([(.95, 29.15), (.95, 29.3), (.68, 29.4), (.6, 33.0), (.56, 38.0), (.54, 40.0), (.54, 41.2), (.3, 41.3), (.26, 42.0), (0, 42.0)], 0, 0, zf, 'y', 34, 'grey'); uu.cagelad(F, 0, 29.3, 39.8, zf-.7)
    stage(F, [(.8, zf-1.5), (1.25, zf-.6), (1.25, zf+.9), (.95, zf+3.2), (.6, zf+4.0)], 33.2); F.loft([[(a, v, z) for a, v in ((-.5, 33.1), (.5, 33.1), (.4, h), (-.4, h))] for z, h in ((zf+.6, 32.2), (zf+3.6, 32.75))], 'grey', caps=True); barradar(F, 0, 33.2, zf+3.0, .5, 1.5)
    bare_yard(F, 37.6, zf+.6, 9.2, .13); F.tube([(0, 37.55, zf+3.4), (0, 37.6, zf-3.8)], .15, 9, 'grey'); stage(F, [(.95, zf-1.0), (1.1, zf), (.95, zf+1.0)], 37.9, e=.7)
    stage(F, [(.8, zf-3.1), (1.35, zf-2.3), (1.35, zf+1.3), (.75, zf+3.7), (.4, zf+4.0)], 40.1); [F.beam((s*.5, 39.0, zf), (s*1.0, 40.0, zf+e), .12, .16, 'grey') for s in S2 for e in (1.5, -1.5)]
    for s in S2: F.tube([(s*.4, 39.9, zf+.72), (s*3.6, 37.65, zf+.6)], .08, 7, 'grey')
    F.tube([(.0, 39.9, zf+.6), (0, 37.65, zf+2.9)], .08, 7, 'grey'); F.tube([(0, 39.9, zf-.6), (0, 37.65, zf-2.9)], .08, 7, 'grey'); F.tube([(0, 40.1, zf-2.6), (0, 44.1, zf-3.1)], .1, 8, 'grey'); F.lathe([(.14, 0), (.14, .5), (.26, .55), (.26, .7), (0, .75)], 0, 40.1, zf+3.2, 'y', 14, 'grey'); F.box(1.0, .2, .4, 0, 40.9, zf+3.2, .04, 'grey')
    with F.at(T(0, 42.1, zf) @ RY(.35)):                                                                                                                          # the searching radar on its head: two curved leaves of plate on a beam
        F.box(1.0, .4, .5, 0, 0, 0, .05, 'grey')
        for a, b, h0, h1 in ((.35, 2.6, .5, .42), (-.35, -2.6, .5, .42)): F.loft([[(lerp(a, b, t), v, e-.35*t*t+k) for v, e, k in ((-h, .1, 0), (0, -.06, 0), (h, .1, 0), (h, .1, .06), (0, -.06, .06), (-h, .1, .06))] for t, h in ((0, h0), (.35, h0+.1), (.7, h0+.08), (1, h1))][::1 if b > 0 else -1], 'grey', caps=True)
    M = P('Main_Mast'); M.crease = 36; out.append(M); zm = -46.1; M.lathe([(.62, 20.0), (.62, 20.2), (.5, 20.3), (.44, 31.0), (.4, 38.6), (.3, 38.9), (0, 38.9)], 0, 0, zm, 'y', 28, 'grey'); uu.cagelad(M, 0, 20.2, 38.6, zm-.55)
    for s in S2: M.tube([(s*.3, 31.2, zm+.5), (s*2.2, 15.0, zm+7.4)], .3, 18, 'grey'); M.lathe([(.5, 14.9), (.5, 15.15), (.34, 15.35)], s*2.2, 0, zm+7.3, 'y', 22, 'grey')
    M.beam((-1.15, 23.9, zm+3.6), (1.15, 23.9, zm+3.6), .18, .24, 'grey'); stage(M, [(.8, zm-3.3), (.95, zm-2.4), (.95, zm-.4), (.7, zm+.3)], 24.0); stage(M, [(.85, zm-2.9), (1.25, zm-1.6), (1.25, zm+1.2), (.85, zm+2.0)], 31.7); [M.beam((0, a, zm-.4), (0, a+1.0, zm-2.6), .12, .16, 'grey') for a in (22.9, 30.6)]; barradar(M, 0, 24.0, zm-2.5, 2.6, 1.3)
    M.lathe([(.22, 0), (.22, .1), (.14, .2), (.14, 1.0), (0, 1.05)], 0, 31.7, zm-2.0, 'y', 16, 'grey'); q = lambda a, v: (1.15*a, 33.35+.62*math.sin(v), zm-2.3-.5*math.cos(v)+.35); M.loft([[q(a, lerp(-1.35, 1.35, k/8)) for k in range(9)]+[tuple(Vector(q(a, lerp(1.35, -1.35, k/8)))+Vector((0, 0, .05))) for k in range(9)] for a in (-1, 1)], 'grey', caps=True)
    bare_yard(M, 36.25, zm+.5, 7.4, .12); M.tube([(0, 36.2, zm+2.4), (0, 36.2, zm-2.4)], .11, 8, 'grey'); stage(M, [(.8, zm-1.1), (1.05, zm), (.8, zm+1.1)], 36.6, e=.7); stage(M, [(.9, zm-3.2), (1.15, zm-1.8), (1.15, zm+1.4), (.9, zm+2.0)], 39.05); M.beam((0, 38.3, zm-.3), (0, 38.95, zm-2.2), .2, .2, 'grey')


def rigging(out):
    "few and thin: an aerial pair from mast to mast, the halyards, a stay each side"
    R = P('Rigging'); R.crease = 40; out.append(R); st = lambda a, b: stay(R, a, b); zf, zm = 6.3, -45.6
    for s in S2:
        st((s*8.6, 37.5, zf), (s*5.7, 36.2, zm)); [st((s*(1.6+1.1*k), 37.5, zf), (s*(1.3+.25*k), 29.2, 5.4-.2*k)) for k in range(3)]; [st((s*(1.6+1.2*k), 36.2, zm), (s*(2.0+.3*k), 16.0, -42.5-.6*k)) for k in range(3)]
