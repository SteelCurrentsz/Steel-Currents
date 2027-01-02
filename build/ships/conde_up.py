"""Steel Currents: Naval Battles. The Conde's upperworks, traced off the owner's three pictures of her (1 Jan 2027): a camera was solved for each, and the
heights and places below were read through two of them at least. The long house with the closed bridge across its head and the round conning tower on that,
the slab-sided tower with its glazed head thrown out forward, the great director and the pole mast on it; two flat funnels thrown apart off one trunk, their
mouths raked; the boats in her open waist between two raised decks; the after tower in drums. Outlines run from aft up her port side. Metres."""
from lorraine_up import *
import os

RD, HR, BK = 10.0, 14.0, 11.65                                                          # the raised decks; the long house's roof; the bridge's floor
LAMPS = []
S2 = (1, -1)
def plate_(p, s, pts, y, th=.15, mat='deck'):
    "a flat on one side: pts go round so for the port one"
    q = [(s*x, z) for x, z in pts]; q = q if s > 0 else q[::-1]; p.prism(q, y-th, y-.008, 'grey'); p.prism(q, y-.01, y, mat, bottom=False)
def bulw(p, q, y0, y1, every=1.2, closed=False):
    "a smooth bulwark with a flat coping, as hers are; stiffeners inside, small straps without"
    p.wall(q, lambda x, z: y0, lambda x, z: y1, .05, closed=closed); p.tube([(x, y1, z) for x, z in q], .05, 6, 'grey', closed=closed); p.tube([(x, y0+.02, z) for x, z in outset(q, .03, closed)], .035, 5, 'grey', closed=closed)
    L_ = Line(list(q)+[q[0]] if closed else list(q)); n = max(1, round(L_.L/every))
    for i in range(n):
        with p.at(L_.frame(L_.L*(i+.5)/n, 0)): p.cube(.05, y1-y0-.1, .016, 0, (y0+y1)/2, .012, 'grey')
def horn(p, x, y, z, yaw): p.push(T(x, y, z) @ RY(yaw)); p.lathe([(.03, -.08), (.03, .08), (.055, .16), (.105, .25), (.11, .26), (.09, .25), (0, .08)], 0, 0, 0, 'z', 12, 'brass'); p.rod((0, 0, 0), (0, -.25, -.1), .02, 5, 'brass'); p.pop()
def window(p, w, h, clear=False):
    p.cube(w, h, .02, 0, 0, .012, 'glass'); p.tube([(-w/2, -h/2, .03), (w/2, -h/2, .03), (w/2, h/2, .03), (-w/2, h/2, .03)], .03, 5, 'grey', closed=True)
    if clear: p.ring(h*.33, .025, 0, 0, .035, 'z', 22, 5, 'grey'); p.lathe([(.05, 0), (.04, .03), (0, .035)], 0, 0, .03, 'z', 10, 'dark')


def projector(p, x, y, z, yaw):
    "a searchlight in its fork, for looking at her here only (LAMPS=1): in the game her lights are the lamp kit's, stood on shared/lampSeats.js"
    if not os.environ.get('LAMPS'): return
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.6, 0), (.6, .1), (.42, .16), (.34, .34), (0, .34)], 0, 0, 0, 'y', 28, 'grey'); [(p.box(.1, 1.3, .34, s*.72, .85, 0, .03, 'grey'), p.lathe([(.14, 0), (.14, .1), (0, .12)], s*.76, 1.3, 0, 'x' if s > 0 else '-x', 14, 'grey')) for s in S2]; p.box(1.55, .12, .4, 0, .3, 0, .03, 'grey')
        p.lathe([(0, -.62), (.4, -.56), (.58, -.38), (.62, -.1), (.62, .34), (.66, .36), (.66, .46), (.58, .48), (.56, .4), (0, .36)], 0, 1.3, 0, 'z', 34, 'grey'); p.lathe([(.56, .4), (0, .37)], 0, 1.3, .01, 'z', 30, 'glass'); [p.cube(.03, 1.12, .03, e, 1.3, .44, 'dark') for e in (-.28, 0, .28)]; p.cube(1.12, .03, .03, 0, 1.3, .44, 'dark'); p.box(.34, .22, .5, 0, 1.98, 0, .04, 'grey'); p.lathe([(.07, 0), (.07, .2), (0, .24)], 0, 2.08, -.05, 'y', 10, 'grey')


def boxdir(p, x, y, z, yaw):
    """Her boxed fire director: a tall flat-sided house leaning back before, a shutter in it, lights each side, an arm each side, a lattice dish at its shoulder. Looks +z."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(1.15, 0), (1.15, .1), (.95, .2), (.82, .75), (.95, .84), (0, .84)], 0, 0, 0, 'y', 40, 'grey'); [(p.push(RY(pi/4*i)), p.loft([[(k, .1, .9), (k, .7, .8), (k, .1, 1.13)] for k in (-.03, .03)], 'grey', caps=True), p.pop()) for i in range(8)]
        A = [(1.05, 1.75), (1.5, 1.15), (1.5, -1.3), (.95, -1.75)]; R = [[(a*e, v, b*e-c) for a, b in mirror(A)] for v, e, c in ((.84, .97, 0), (2.1, 1.0, 0), (2.3, 1.0, .05), (3.7, .93, .32), (3.95, .84, .34))]; p.loft(R, 'grey', caps=True); [p.tube(r, .024, 5, 'grey', closed=True) for r in (R[1], R[3])]
        for v in (1.25, 1.65): p.tube([(a*1.003, v, b*1.003) for a, b in mirror(A)], .015, 4, 'grey', closed=True)
        for s in S2:
            p.lathe([(.16, 0), (.16, .12), (.11, .16), (.1, 1.3), (.13, 1.32), (.13, 1.5), (0, 1.52)], s*1.4, 2.95, -.3, 'x' if s > 0 else '-x', 16, 'white'); p.box(.14, .5, .6, s*1.44, 2.95, -.3, .04, 'grey')
            for v, zz in ((3.1, .55), (3.1, -1.0), (1.55, .5)): p.cube(.03, .42, .44, s*(1.5 if v < 2 else 1.445), v, zz, 'glass'); p.tube([(s*(1.52 if v < 2 else 1.46), v+a, zz+c) for a, c in ((-.22, -.23), (.22, -.23), (.22, .23), (-.22, .23))], .024, 4, 'grey', closed=True)
            p.box(.62, .06, .7, s*1.3, 2.3, .95, .02, 'white', RX(.1)); p.cube(.4, .42, .04, s*.72, 3.05, 1.37, 'glass', RX(-.16)); p.rungs(0, 0, 0, 0, 'z+', .3, .3) if False else None
        p.box(.52, 1.9, .05, 0, 2.5, 1.62, .03, 'grey', RX(-.17)); p.door(0, .95, -1.75, 'z-', .6, 1.4); p.box(1.3, .1, 1.2, 0, 3.98, -.4, .03, 'grey'); p.lathe([(.16, 0), (.12, .2), (0, .24)], .7, 4.0, -.8, 'y', 12, 'grey')
        p.tube([(-1.3, 2.9, .5), (-1.75, 3.1, 1.0), (-1.75, 3.35, 1.25)], .06, 7, 'grey'); p.push(T(-1.75, 3.4, 1.35) @ RX(-.2)); dish(p, .72); p.pop()


def dish(p, R, lit='grey'):
    "a lattice dish: rims, spokes, the feed on three stays"
    f = lambda q: .36*q*q/R
    for k in (1, .68, .36): p.ring(R*k, .022 if k < 1 else .032, 0, 0, f(R*k), 'z', 34, 5, lit)
    for i in range(14): a = 2*pi*i/14; p.tube([(q*math.cos(a), q*math.sin(a), f(q)) for q in (R*.1, R*.36, R*.68, R)], .014, 4, lit)
    for a in (.4, 2.5, 4.6): p.rod((R*.8*math.cos(a), R*.8*math.sin(a), f(R*.8)), (0, 0, R*.85), .014, 4, lit)
    p.lathe([(.09, R*.72), (.09, R*.95), (0, R*.97)], 0, 0, 0, 'z', 10, 'dark'); p.lathe([(.12, -.1), (.12, .05), (0, .08)], 0, 0, 0, 'z', 12, lit)


def podd(p, x, y, z, yaw, k=1.22):
    "her small director: an eight-sided house of flat plates under a stepped lid, lights round its brow, a fat eye on each bow"
    with p.at(T(x, y, z) @ RY(yaw) @ Matrix.Scale(k, 4)):
        p.lathe([(.85, 0), (.85, .08), (.62, .16), (.62, .42), (0, .42)], 0, 0, 0, 'y', 32, 'grey'); A = [(.5, 1.18), (1.0, .7), (1.05, -.5), (.55, -1.05)]
        R = [[(a*e, v, b*e-c) for a, b in mirror(A)] for v, e, c in ((.38, .82, 0), (.62, 1.0, 0), (1.2, 1.02, 0), (1.72, .96, .1), (1.95, .8, .14))]; p.loft(R, 'grey', caps=True); [p.tube(r, .016, 4, 'grey', closed=True) for r in R[1:4]]; p.prism([(a*.5, b*.5-.1) for a, b in mirror(A)], 1.94, 2.06, 'grey')
        for a, b in zip(A, A[1:]):
            for s in S2:
                m, n_, w = wallspot(a, b, .5); l = math.dist(a, b); [(p.push(T(s*(m+e*math.cos(w)), 1.47, n_-e*math.sin(w)-.05) @ RY(s*w)), p.cube(.24, .3, .05, 0, 0, .0, 'black'), p.tube([(-.14, -.17, .03), (.14, -.17, .03), (.14, .17, .03), (-.14, .17, .03)], .014, 4, 'grey', closed=True), p.pop()) for e in ((0,) if l < 1 else (-.3, .3))]
        for s in S2: p.lathe([(.3, -.3), (.34, .1), (.34, .3), (.37, .34), (.37, .52), (.31, .56), (.27, .46), (0, .46)], s*.72, .92, .95, 'z', 24, 'grey'); p.lathe([(.26, .47), (0, .48)], s*.72, .92, .95, 'z', 20, 'dark')
        p.loft([[(k_, .5, 1.1), (k_, 1.15, 1.15), (k_, .8, 1.55), (k_, .5, 1.5)] for k_ in (-.24, .24)], 'grey', caps=True); p.door(0, .5, -1.04, 'z-', .46, 1.0)


# ---- the low deck her bridge stands in; the long house ------------------------------------------------------------------------------------------------------------------------
LD = 7.65
BD = [(5.1, 13.2), (5.1, 28.9), (6.9, 29.5), (6.9, 30.9), (4.15, 31.9), (4.0, 38.4)]
BH = [(3.1, 7.2), (3.1, 30.2), (2.6, 31.6), (1.5, 32.6), (.01, 32.95)]
BW = [(3.95, 30.1), (3.9, 32.75), (2.2, 34.1), (.9, 34.6), (.01, 34.7)]                        # the closed bridge across its head
def house(out, MD):
    A = P('Bridge_House'); A.crease = 28; out.append(A); o = mirror(BD); A.prism(o, lambda x, z: MD(x, z)-.15, LD-.01, 'grey', bottom=False, top=False); A.prism(o, LD-.1, LD, 'deck', bottom=False); A.tube([(x, LD-.03, z) for x, z in outset(o, .02, True)], .06, 5, 'grey', closed=True); walls(A, BD, 5.2, LD-.1, 3.0, .07)
    for s in S2:
        for i, ts in ((0, (.15, .32, .5, .68)), (4, (.3, .7))): [scut(A, BD[i], BD[i+1], t, 6.75, .17, (s,)) for t in ts]
        doors(A, BD[0], BD[1], MD(5, 24)+.08, (.42, .86), .7, 1.6, (s,)); lines_on(A, side([(5.0, 14.6), (5.0, 28.9), (6.8, 29.6), (6.8, 30.8), (4.1, 31.8), (3.95, 37.2)], s), LD, every=1.25)
        for v in (6.15, 7.0): slats(A, T(s*4.1, v, 36.6) @ RY(s*pi/2), 2.6, .34, 9)                     # two long vents one over another by her barbette, as the picture has them
        A.stairs((s*6.9, MD(6.9, 27.4), 26.9), (s*5.7, LD, 29.4), .7); A.push(T(s*5.12, 0, 22.0) @ RY(s*pi/2)); A.rungs(0, 5.3, LD, 0, 'z+', .42, .3, .18); A.pop()
        up_crate(A, s*4.6, LD, 33.2+.4, .2) if False else [A.box(1.5, .28, .9, s*3.6, LD+.16+.3*k, 33.9-.6, .02, 'wood') for k in range(0)]
        hosereel(A, s*3.8, LD, 26.6, s*.4, .42, .6); ready_box(A, s*3.75, LD, 18.4, 1.0, .75, .5, s*pi/2); mushroom(A, s*4.3, LD, 21.0, .28, .5)
        for z in (31.0, 30.2): A.lathe([(.22, 0), (.25, .1), (.25, .78), (.17, .9), (.06, .96), (0, 1.0)], s*7.5, MD(7.5, z), z, 'y', 18, 'canvas')   # two fat canvas-hooded ventilators on the planks beside it
    H = A; o = mirror(BH); H.prism(o, LD-.05, BK-.05, 'grey', bottom=False, top=False); H.prism([(3.1, 7.2), (3.1, 29.7), (-3.1, 29.7), (-3.1, 7.2)][::-1], BK-.1, HR-.05, 'grey', bottom=False, top=False); walls(H, BH[:3], LD, HR-.1, 3.4, .07); H.tube([(x*1.002, v, z*1.0005) for v in (11.5,) for x, z in o], .025, 4, 'grey', closed=True)
    for s in S2:
        for t, v in ((.1, 9.1), (.24, 10.6), (.3, 8.9), (.42, 9.9), (.55, 9.0), (.66, 10.6), (.78, 9.2), (.12, 12.3), (.33, 13.2), (.5, 13.2), (.62, 12.9), (.2, 13.3), (.06, 13.2), (.86, 8.9)): scut(H, BH[0], BH[1], t, v, .18, (s,))
        for t, w in ((.84, .9), (.9, .9)): x, z, a = wallspot(BH[0], BH[1], t); slats(H, T(s*(x+.01), 10.9, z) @ RY(s*a), w, .85, 6)
        doors(H, BH[0], BH[1], LD+.08, (.36, .94), .7, 1.65, (s,)); doors(H, BH[0], BH[1], BK+.15, (.56,), .7, 1.6, (s,)); H.box(.12, 2.7, 1.1, s*3.13, 9.4, 28.9, .02, 'grey'); H.tube([(s*3.2, LD, 15.4), (s*3.2, HR-.8, 15.4)], .07, 7, 'grey'); H.tube([(s*3.2, LD, 24.9), (s*3.2, 11.6, 24.9)], .05, 7, 'grey')
    # the bridge: a broad flat-faced front standing out over the house, rolled in under at its foot; its lights in a band, two to a bay with a clear-view one among them
    B = P('Bridge'); B.crease = 24; out.append(B); w = mirror(BW); ft = lambda e, v, d=0.0: [(x*e, v, 30.1+(z-30.1)*e-d) for x, z in w]; B.loft([ft(.8, BK-.25, .25), ft(.985, BK+.1), ft(1, BK+.35), ft(1, HR-.12)], 'grey', caps=False); B.prism([(x*.985, 30.1+(z-30.1)*.985) for x, z in w], BK-.12, BK, 'deck'); B.prism([(x*.97, 30.1+(z-30.1)*.97) for x, z in w], HR-.2, HR-.12, 'grey', top=False)
    for y in (12.72, 13.52): B.tube([(x*1.004, y, z*1.0006) for x, z in w], .03, 4, 'grey')
    for s in S2:
        for i, n in ((0, 5), (1, 3), (2, 2)):
            L_ = Line(side([BW[i], BW[i+1]] if i else [(3.95, 30.15), BW[1]], s))
            for k in range(n):
                with B.at(L_.frame(L_.L*(k+.5)/n, 0) @ T(0, 13.12, 0)): window(B, min(.66, L_.L/n-.14), .6, k % 2 == 1 or (i == 0 and k == 4))
        B.cube(.1, 2.2, .1, s*3.92, 12.8, 32.77, 'grey'); doors(B, BH[0], BH[1], BK+.15, (.97,), .6, 1.6, (s,)) if False else None; horn(B, s*2.9, 12.3, 33.75, s*.6)
        B.cube(.06, .3, .9, s*4.0, 12.1, 31.5, 'grey')
    # the roof all along, its rim carried over the bridge's face; the two galleries down each side, ribbed, one under the other
    R = P('Bridge_Roof'); R.crease = 26; out.append(R); rf = mirror([(3.5, 6.9), (4.5, 8.6), (3.95, 21.0), (3.85, 29.4), (4.05, 30.1), (4.0, 32.85), (2.25, 34.25), (.92, 34.78), (.01, 34.88)]); R.prism(rf, HR-.14, HR-.01, 'grey'); R.prism(rf, HR-.012, HR, 'deck', bottom=False); R.tube([(x, HR-.06, z) for x, z in rf], .07, 6, 'grey', closed=True)
    lines_on(R, side([(3.95, 29.6), (3.95, 32.8), (2.2, 34.15), (.9, 34.68)], 1)+side([(3.95, 29.6), (3.95, 32.8), (2.2, 34.15), (.9, 34.68)], -1), HR, every=.95)
    for s in S2:
        q = side([(4.5, 8.7), (3.95, 21.0), (3.85, 29.4), (3.2, 29.45)], s); ribbed(R, q, HR-.14, 14.9, .5, .15); q2 = [(3.1, 9.2), (4.35, 9.4), (4.25, 17.0), (4.0, 23.6), (4.35, 25.2), (4.35, 29.6), (3.1, 29.9)]; plate_(R, s, q2, BK+.1, .16); bulw(R, side(q2[1:6]+[(3.4, 29.9)], s), BK-.05, 12.72, .62)
        for i in range(12): z = 10.2+1.7*i; R.loft([[(s*3.08, BK-.06, z+k), (s*4.1, BK-.06, z+k), (s*3.08, BK-.75, z+k)] for k in (-.03, .03)], 'grey', caps=True); R.loft([[(s*3.08, HR-.14, z+.4+k), (s*3.85, HR-.14, z+.4+k), (s*3.08, HR-.7, z+.4+k)] for k in (-.03, .03)], 'grey', caps=True)
        fn.big_glasses(R, s*3.75, BK+.1, 26.6, s*1.3); target_post(R, s*3.7, BK+.1, 28.3, s*1.2); horn(R, s*4.3, 12.95, 28.9, s*1.4); horn(R, s*4.3, 12.95, 24.8, s*1.4); [stand_box(R, s*3.5, BK+.1, z, s*1.4) for z in (21.6, 13.6)]; R.box(.07, .66, 1.1, s*4.44, 12.2, 26.1, .02, 'red' if s > 0 else 'glass')
        fn.big_glasses(R, s*3.3, HR, 27.6, s*1.2); pelorus(R, s*3.2, HR, 29.9); horn(R, s*3.8, 15.15, 25.9, s*1.5); flagbag(R, s*3.1, HR, 23.0, 1.5) if False else ready_box(R, s*3.1, HR, 22.9, .9, .6, .45, s*pi/2); R.stairs((s*3.6, BK+.1, 18.4), (s*3.6, HR, 20.4), .55); [R.rod((s*3.5, HR, z), (s*3.5, HR+1.0, z), .02, 5, 'rail') for z in (24.4,)]
    # the conning tower: a low round one of thick plate with slits, a smaller drum on it, periscopes in armoured stools round both
    C_ = P('Conning_Tower'); C_.crease = 30; out.append(C_); z = 30.55; r = 2.24; C_.lathe([(r+.06, HR), (r+.06, HR+.12), (r, HR+.18), (r, 15.74), (r-.03, 15.8), (r-.1, 15.83), (0, 15.84)], 0, 0, z, 'y', 88, 'grey'); C_.lathe([(1.16, 15.8), (1.16, 16.2), (1.1, 16.26), (0, 16.28)], -.3, 0, z-.85, 'y', 52, 'grey')
    for a in [2*pi*i/10 for i in range(10)]: C_.push(T(0, 0, z) @ RY(a)); C_.box(.5, .15, .06, 0, 15.15, r, .03, 'black'); C_.tube([(-.28, 15.06, r+.02), (.28, 15.06, r+.02), (.28, 15.25, r+.02), (-.28, 15.25, r+.02)], .018, 4, 'grey', closed=True); C_.pop()
    for a, q, v in ((.35, 1.7, 15.82), (-.35, 1.7, 15.82), (1.1, 1.75, 15.82), (-1.2, 1.75, 15.82), (-2.0, 1.1, 16.24), (2.9, .9, 16.24), (-2.9, 1.5, 16.24)): x, zz = q*math.sin(a), z+q*math.cos(a); C_.lathe([(.2, 0), (.2, .1), (.15, .16), (.15, .3), (.2, .34), (.2, .5), (.14, .58), (0, .6)], x, v, zz, 'y', 18, 'grey'); C_.push(T(x, v+.42, zz) @ RY(a)); C_.cube(.2, .12, .06, 0, 0, .19, 'black'); C_.pop()
    C_.lathe([(.42, 0), (.42, .05), (.32, .08), (0, .08)], .9, 15.83, z+.4, 'y', 22, 'grey'); C_.push(T(0, 0, z)); C_.door(0, HR+.1, -r, 'z-', .62, 1.3); C_.pop(); lines_on(C_, [(.9*math.sin(a), z+.9*math.cos(a)) for a in [lerp(-1, 1, i/5) for i in range(6)]], 16.1, every=.6) if False else None
    boxdir(C_, -.15, HR, 24.9, .25)


# ---- her tower ---------------------------------------------------------------------------------------------------------------------------------------------------------------
TW = [(2.75, 7.0), (2.95, 9.0), (2.95, 16.2), (2.45, 17.2), (1.5, 17.75), (.01, 17.9)]
WN = [(2.7, 6.9), (3.3, 11.6), (3.98, 16.9), (3.7, 17.55), (2.0, 18.1), (.01, 18.25)]                        # the glazed band of its head
BM = [(3.36, 6.45), (3.42, 11.6), (4.05, 17.1), (3.5, 17.9), (1.9, 18.45), (.01, 18.6)]                        # the bulwark over it
GA = [(2.6, 5.0), (4.85, 4.9), (4.75, 12.5), (5.3, 14.0), (4.6, 16.2), (3.5, 17.3)]                         # the big gallery half way up
def tower(out):
    A = P('Tower'); A.crease = 22; out.append(A); o = mirror(TW); A.prism(o, HR, 24.9, 'grey', bottom=False, top=False); walls(A, TW, HR, 24.8, 3.1, .07)
    for v in (17.0, 20.6): A.tube([(x*1.003, v, 12+(z-12)*1.003) for x, z in o], .022, 4, 'grey', closed=True)
    for s in S2:
        for i, t, v in ((1, .15, 15.4), (1, .5, 15.3), (1, .8, 15.9), (1, .3, 17.1), (1, .62, 17.2), (1, .12, 17.2), (1, .75, 19.9), (1, .34, 20.0), (1, .52, 21.4), (1, .9, 21.5), (1, .1, 21.0), (1, .7, 23.2), (1, .3, 23.9), (1, .9, 23.6), (0, .5, 15.6), (0, .5, 20.6), (0, .5, 24.0), (3, .5, 19.9), (3, .5, 22.6)): scut(A, TW[i], TW[i+1], t, v, .18, (s,))
        for v, t, w, h in ((20.9, .22, 1.1, 1.3), (17.0, .5, .9, 1.1)): x, z, a = wallspot(TW[1], TW[2], t); slats(A, T(s*(x+.01), v, z) @ RY(s*a), w, h, 7)
        doors(A, TW[1], TW[2], HR+.08, (.86,), .7, 1.65, (s,)); doors(A, TW[1], TW[2], 18.15, (.68,), .68, 1.6, (s,)); doors(A, TW[1], TW[2], 22.35, (.1,), .68, 1.6, (s,)); [A.tube([(s*3.05, HR, z), (s*3.05, 24.8, z)], r, 7, 'grey') for z, r in ((12.9, .06), (15.7, .05), (9.3, .07))]; A.push(T(s*2.97, 0, 10.6) @ RY(s*pi/2)); A.rungs(0, HR, 17.8, 0, 'z+', .42, .3, .2); A.rungs(0, 19.2, 21.9, 0, 'z+', .42, .3, .2); A.pop()
    for x, v in ((-1.9, 15.6), (1.3, 15.4), (-.6, 17.0), (1.9, 17.3), (-1.6, 20.4), (.8, 20.3), (-.4, 22.6), (1.7, 23.4), (-1.9, 23.9)): A.port(x, v, 7.0, 'z-', .18)
    A.door(.2, HR+.1, 7.0, 'z-', .74, 1.7); A.door(-.9, 18.1, 7.0, 'z-', .7, 1.7); A.tube([(1.2, HR, 6.88), (1.2, 24.6, 6.88)], .1, 8, 'grey'); A.tube([(1.5, HR, 6.9), (1.5, 24.6, 6.9)], .05, 7, 'dark'); ladder_(A, -2.2, HR, 26.0, 6.98, pi); [A.cube(.1, 10.6, .1, s*x, 19.4, z, 'grey') for s in S2 for x, z in ((2.75, 7.0), (2.95, 16.2))]
    # the deckhouse at its foot with a railed stage on it
    bx = [(3.02, 15.8), (3.1, 18.6), (2.9, 21.3), (2.1, 21.95), (.01, 22.05)]; q = mirror(bx); A.prism(q, HR-.02, 16.35, 'grey', bottom=False, top=False); A.prism(outset(q, .06, True), 16.3, 16.42, 'deck'); walls(A, bx[:3], HR, 16.3, 1.3); lines_on(A, [(x, z) for x, z in side(bx[1:], 1)]+side(bx[1:], -1)[::1] if False else side([(3.0, 18.2), (2.85, 21.2), (2.05, 21.85)], 1)+side([(3.0, 18.2), (2.85, 21.2), (2.05, 21.85)], -1), 16.42, every=.9)
    for s in S2: scut(A, bx[1], bx[2], .5, 15.3, .18, (s,)); doors(A, bx[0], bx[1], HR+.08, (.6,), .62, 1.6, (s,)); A.stairs((s*3.7, HR, 17.2), (s*3.7, 16.4, 18.9), .55) if False else None
    A.lathe([(.16, 0), (.12, .1), (.1, .9), (.15, .95), (.15, 1.0), (.24, 1.05), (.22, 1.3), (.1, 1.42), (0, 1.44)], -.8, 16.42, 21.0, 'y', 14, 'brass'); mushroom(A, 1.3, 16.42, 20.8, .26, .5); A.port(0, 15.3, 22.04, 'z+', .18)
    # the big gallery: its deep bulwark flares from her sides, steps in and runs back round her after side; its round forward stage carries the eye-like director
    G = P('Tower_Gallery'); G.crease = 24; out.append(G); g = mirror([(2.75, 4.95), (4.85, 5.1), (4.75, 12.5), (5.3, 14.0), (4.6, 16.2), (3.45, 17.35), (2.3, 17.6)]); G.prism(g, 17.95, 18.1, 'grey'); G.prism(g, 18.09, 18.11, 'deck', bottom=False); bulw(G, side([(4.85, 5.05), (4.75, 12.5), (5.3, 14.0), (4.6, 16.2), (3.45, 17.35), (2.5, 17.45)], 1), 17.95, 19.1, 1.2); bulw(G, side([(4.85, 5.05), (4.75, 12.5), (5.3, 14.0), (4.6, 16.2), (3.45, 17.35), (2.5, 17.45)], -1), 17.95, 19.1, 1.2); bulw(G, [(-4.85, 5.05), (-2.7, 4.9), (2.7, 4.9), (4.85, 5.05)][::1], 17.95, 19.1, 1.2)
    for s in S2:
        for z in (6.4, 9.0, 11.4, 14.2): x = 4.6 if z < 13 else 4.9; G.loft([[(s*2.9, 17.96, z+k), (s*x, 17.96, z+k), (s*2.9, 16.5, z+k)] for k in (-.035, .035)], 'grey', caps=True)
        G.loft([[(s*2.9, 17.94, 12.7), (s*4.8, 17.94, 12.6), (s*5.25, 17.94, 14.0), (s*4.5, 17.94, 16.1), (s*2.9, 17.94, 17.0)], [(s*2.94, 16.9, 13.1), (s*3.2, 17.0, 13.1), (s*3.4, 17.0, 14.0), (s*3.2, 17.0, 15.5), (s*2.94, 16.9, 16.0)]], 'grey', caps=False)
        fn.big_glasses(G, s*4.2, 18.11, 14.3, s*1.2); target_post(G, s*4.0, 18.11, 8.0, s*1.6); fn.big_glasses(G, s*4.1, 18.11, 6.2, s*2.2); horn(G, s*4.75, 19.35, 12.9, s*1.5); horn(G, s*4.8, 19.35, 7.1, s*1.6); G.box(.75, .8, .5, s*3.5, 18.55, 10.4, .05, 'grey', RY(s*pi/2)); [G.lathe([(.28, -.1), (.28, .16), (.2, .2), (0, .2)], s*x, 19.0, z, ax, 22, 'dark') for x, z, ax in ((3.35, 16.9, 'z'),)]
    r, z = 2.75, 18.2; G.lathe([(1.3, 16.5), (1.6, 17.3), (r-.3, 17.85), (r, 17.95), (r, 18.1), (0, 18.1)], 0, 0, z, 'y', 64, 'grey'); G.lathe([(r-.03, 18.105), (0, 18.11)], 0, 0, z, 'y', 64, 'deck'); lines_on(G, [(r*.97*math.sin(a), z+r*.97*math.cos(a)) for a in [lerp(-1.75, 1.75, i/14) for i in range(15)]], 18.11, every=.75); podd(G, 0, 18.11, 18.95, 0, 1.5)
    for s in S2: G.lathe([(.07, 0), (.05, .6), (.05, 1.0), (.2, 1.05), (.22, 1.35), (.12, 1.5), (0, 1.52)], s*2.2, 18.11, 18.9, 'y', 12, 'grey')
    # the searchlight's round stage before her over it
    r, z = 1.68, 18.15; G.lathe([(.5, 21.9), (r-.35, 22.1), (r-.08, 22.22), (r, 22.3), (r, 23.0), (r-.05, 23.05), (r-.1, 23.0), (r-.1, 22.38), (0, 22.38)], 0, 0, z, 'y', 56, 'grey'); G.loft([[(s*1.4, v, zz) for s, v, zz in ((-1, 22.34, 17.0), (1, 22.34, 17.0), (1, 22.34, 18.2), (-1, 22.34, 18.2))], [(s*1.2, v, zz) for s, v, zz in ((-1, 21.2, 17.0), (1, 21.2, 17.0), (1, 21.9, 18.1), (-1, 21.9, 18.1))]], 'grey', caps=True); projector(G, 0, 22.38, z+.35, 0); LAMPS.append((0, 22.38, z+.35, 0))
    # the upper walk: a deep bulwark from half along each side round the after end
    q = [(2.9, 12.0), (3.5, 11.9), (3.75, 7.4), (3.6, 6.1), (2.2, 5.5)]; G.prism(mirror(q), 22.1, 22.26, 'grey'); G.prism(mirror(q), 22.25, 22.27, 'deck', bottom=False); bulw(G, side(q, 1)+[(-x, z) for x, z in side(q[::-1], 1)], 22.1, 23.3, 1.1)
    for s in S2: fn.big_glasses(G, s*3.3, 22.27, 8.4, s*1.6); target_post(G, s*3.2, 22.27, 6.7, s*2.3); horn(G, s*3.6, 23.55, 9.6, s*1.6); horn(G, s*3.55, 23.55, 11.4, s*1.6); [G.loft([[(s*2.8, 22.11, z+k), (s*3.5, 22.11, z+k), (s*2.8, 21.2, z+k)] for k in (-.03, .03)], 'grey', caps=True) for z in (7.0, 9.2, 11.3)]
    # her head: thrown out forward and to each bow, its foot rolled under, a band of square lights, a smooth bulwark standing out over it
    H = P('Tower_Head'); H.crease = 22; out.append(H); w = mirror(WN); k_ = lambda e, v, d=0.0: [(x*e, v, 8+(z-8)*(1+(e-1)*.35)-d) for x, z in w]; H.loft([[(x, 24.3, z-.2) for x, z in mirror([(2.76, 7.0), (2.95, 11.4), (2.96, 16.1), (2.5, 17.1), (1.5, 17.7), (.01, 17.85)])], k_(.985, 24.8), k_(1, 25.0), k_(1, 26.6)], 'grey', caps=False); H.prism(k_(.96, 0) and [(a, c) for a, _, c in k_(.96, 0)], 24.75, 24.85, 'grey')
    for v in (25.46, 26.26): H.tube([(x*1.005, v, z+.01) for x, z in w], .028, 4, 'grey', closed=True)
    for s in S2:
        L_ = Line(side([WN[1], WN[2]], s))
        for d, c in ((L_.L-.45, 1), (L_.L-1.35, 0), (L_.L-2.1, 1), (L_.L-2.9, 0), (L_.L-4.0, 1), (L_.L-4.75, 0)): dd = d if s > 0 else L_.L-d; H.push(L_.frame(dd, 0) @ T(0, 25.86, 0)); window(H, .62, .62, bool(c)); H.pop()
        L_ = Line(side([WN[0], WN[1]], s)); [(H.push(L_.frame(L_.L*t if s > 0 else L_.L*(1-t), 0) @ T(0, 25.86, 0)), window(H, .54, .62), H.pop()) for t in (.72, .86)]; scut(H, WN[0], WN[1], .25, 25.9, .17, (s,))
        L_ = Line(side([WN[3], WN[4]], s)); [(H.push(L_.frame(L_.L*t, 0) @ T(0, 25.86, 0)), window(H, .5, .62, k == 1), H.pop()) for k, t in enumerate((.2, .55, .86))]; pass
    [(H.push(T(x, 25.86, 18.25)), window(H, .5, .62, x == 0), H.pop()) for x in (-1.2, -.6, 0, .6, 1.2)]
    b = mirror(BM); H.prism(b, 26.5, 26.64, 'grey'); H.prism(b, 26.635, 26.65, 'wood', bottom=False); bulw(H, b, 26.5, 27.72, 1.3, True)
    for s in S2:
        for x, z, a in ((3.1, 16.7, .5), (3.0, 13.9, 1.2), (2.9, 10.3, 1.7)): fn.big_glasses(H, s*x, 26.65, z, s*a)
        for x, z, a in ((1.9, 17.5, .2), (3.4, 15.4, 1.0), (2.9, 8.4, 2.1)): target_post(H, s*x, 26.65, z, s*a)
        pelorus(H, s*1.0, 26.65, 17.6); stand_box(H, s*3.0, 26.65, 12.2, s*1.5); [horn(H, s*x, 27.95, z, s*a) for x, z, a in ((3.95, 16.1, 1.3), (3.9, 15.5, 1.3), (3.3, 7.6, 1.7), (1.4, 18.5, .2))]; H.box(.5, 1.4, .1, s*2.4, 27.1, 7.0, .03, 'grey')
        # the small projectors standing over the bulwark at each corner
        for x, z, a in ((3.3, 7.6, 1.9), (3.4, 16.9, .6)): H.push(T(s*x, 26.65, z) @ RY(s*a)); H.lathe([(.2, 0), (.1, .1), (.08, 1.3), (.16, 1.35), (0, 1.4)], 0, 0, 0, 'y', 14, 'grey'); H.lathe([(0, -.3), (.26, -.22), (.3, 0), (.3, .24), (.26, .28), (0, .24)], 0, 1.72, 0, 'z', 22, 'grey'); H.lathe([(.25, .25), (0, .27)], 0, 1.72, .01, 'z', 20, 'glass'); [H.cube(.04, .5, .14, e*.33, 1.6, 0, 'grey') for e in S2]; H.pop()
        # the four signal booms: one thrown forward and out from each bow of the head, a long one aft and out from each after corner; a short one under
        boom(H, (s*3.7, 26.5, 17.3), (s*7.05, 26.55, 21.3), .1, whip=2.9); boom(H, (s*3.3, 26.5, 7.2), (s*12.75, 26.5, 1.85), .13, whip=0); boom(H, (s*1.5, 26.15, 18.2), (s*2.1, 26.2, 21.6), .06, whip=0) if s < 0 else None
        for t in (.25, .42, .6, .78): stay(H, (s*lerp(3.3, 12.75, t), 26.4, lerp(7.2, 1.85, t)), (s*(5.2+.5*t), RD+.9, 5.4-2.4*t))
        stay(H, (s*7.0, 26.5, 21.2), (s*3.0, 19.1, 17.8)); stay(H, (s*12.6, 26.6, 1.9), (s*.3, 36.3, 6.2))


def boom(p, a, b, r, whip=0.0):
    "a signal boom: a tapering spar with a railed footway along its back, the lights and glasses on its outer half, looped footropes under"
    a, b = Vector(a), Vector(b); d = b-a; f = lambda t, v=0.0: tuple(a+d*t+Vector((0, v, 0))); n = max(3, round(d.length/1.35)); p.tube([f(0), f(.5)], r, 10, 'grey'); p.tube([f(.5), f(1)], r*.8, 10, 'grey'); p.lathe([(.13, 0), (.13, .2), (0, .22)], *f(1, -.1), 'y', 12, 'grey')
    for i in range(1, n): p.rod(f(i/n), f(i/n, .86), .018, 5, 'rail')
    p.tube([f(i/n, .86) for i in range(n)]+[f(1, .1)], .014, 4, 'rail'); p.tube([f(i/n, .46) for i in range(n)], .012, 4, 'rail')
    for i in range(n): p.tube([f((i+t)/n, -.1-.34*math.sin(pi*t)) for t in (0, .25, .5, .75, 1)], .012, 4, 'rail')
    for t in (.72, .84, .95): p.lathe([(.06, 0), (.06, .14), (.1, .18), (.1, .36), (0, .4)], *f(t, r*.8), 'y', 10, 'grey')
    if whip: p.lathe([(.1, 0), (.1, .22), (.035, .32), (.02, whip), (0, whip)], *f(.97, .08), 'y', 10, 'grey')


def tower_top(out):
    D = P('Tower_Top'); D.crease = 20; out.append(D); z0 = 11.7; r = 2.5
    D.lathe([(r+.08, 26.6), (r+.08, 28.2), (r, 28.3), (r, 28.42), (2.2, 28.5), (2.2, 28.62), (0, 28.62)], 0, 0, z0, 'y', 88, 'grey'); [(D.push(T(0, 0, z0) @ RY(2*pi*i/30)), D.cube(.06, 1.4, .025, 0, 27.4, r+.08, 'grey'), D.pop()) for i in range(30)]
    o = mirror([(1.45, z0-2.35), (2.05, z0-1.7), (2.2, z0-.2), (2.0, z0+1.0), (1.35, z0+1.85)]); front_(D, o, 28.75, 30.75, .95, z0, .2)
    # the box on it: wider than its neck, stepped down before, lights across its brow; its roof with the scanner on a stool
    bx = mirror([(1.3, z0-2.75), (1.95, z0-2.3), (1.95, z0+.6), (1.9, z0+1.1)]); D.prism(bx, 30.75, 32.5, 'grey'); D.prism([(x*1.03, z0+(z-z0)*1.03) for x, z in bx], 32.47, 32.56, 'grey'); D.loft([[(s*1.9, v, zz) for s, v, zz in ((-1, 30.75, z0+1.1), (1, 30.75, z0+1.1), (1, 31.75, z0+1.1), (-1, 31.75, z0+1.1))], [(s*1.8, v, zz) for s, v, zz in ((-1, 30.75, z0+2.0), (1, 30.75, z0+2.0), (1, 31.45, z0+1.85), (-1, 31.45, z0+1.85))]], 'grey', caps=True)
    for v in (31.6,): D.tube([(x*1.005, v, z0+(z-z0)*1.005) for x, z in bx], .02, 4, 'grey', closed=True)
    for x in (-1.35, -.45, .45, 1.35): D.push(T(x, 32.1, z0+1.11)); window(D, .6, .52); D.pop()
    for s in S2:
        D.cube(.5, .34, .04, s*1.97, 32.15, z0-.7, 'black') if False else D.cube(.03, .26, .6, s*1.96, 32.2, z0-.9, 'black'); D.box(.1, .5, .9, s*1.98, 32.18, z0-.9, .02, 'grey'); D.cube(.03, .26, .6, s*2.04, 32.2, z0-.9, 'black')
        D.lathe([(.3, -.1), (.3, .2), (.24, .26), (.24, 1.35), (.28, 1.38), (.28, 1.5), (0, 1.5)], s*1.95, 29.75, z0-1.0, 'x' if s > 0 else '-x', 26, 'white'); D.lathe([(.22, 1.505), (0, 1.51)], s*1.95, 29.75, z0-1.0, 'x' if s > 0 else '-x', 20, 'dark'); D.port(0, 0, 0, 'z+', .01) if False else None; D.lathe([(.12, 0), (.12, .05), (0, .06)], s*2.15, 30.1, z0+.4, 'x' if s > 0 else '-x', 14, 'dark')
        lines_on(D, side([(1.2, z0-2.9), (2.75, z0-2.2), (2.85, z0+.9), (2.1, z0+1.7)], s), 30.85, every=.8); plate_(D, s, [(1.9, z0-2.7), (2.3, z0-2.5), (2.9, z0-1.9), (2.95, z0+1.0), (1.9, z0+1.4)], 30.85, .1); ladder_(D, s*2.0, 28.6, 31.0, z0-2.0, s*pi/2, .36); D.tube([(s*2.0, 28.7, z0+1.1), (s*2.45, 29.1, z0+1.1), (s*2.45, 30.7, z0+1.0)], .025, 5, 'rail')
    D.door(0, 28.85, z0-2.35, 'z-', .6, 1.5); lines_on(D, [(1.2, z0-2.6), (1.8, z0-2.2), (1.8, z0-.2)], 32.56, every=.7); lines_on(D, [(-1.8, z0-.2), (-1.8, z0-2.2), (-1.2, z0-2.6)], 32.56, every=.7)
    # the slatted box of its radar across the face, two rolled reflectors one over another beside it
    zf = z0+2.35; D.box(1.7, 2.3, .5, -1.15, 29.7, zf+.25, .03, 'grey'); [D.beam((-2.02, v, zf+.58), (-.28, v, zf+.58), .08, .16, 'grey') for v in (28.6, 28.95, 29.3, 29.65, 30.0, 30.35, 30.75)]; [D.cube(1.6, .2, .03, -1.15, v, zf+.53, 'black') for v in (28.78, 29.12, 29.48, 29.82, 30.18, 30.55)]; D.lathe([(.3, 0), (.3, .2), (0, .24)], -1.15, 30.85, zf+.2, 'y', 18, 'grey')
    for v in (29.9, 30.35): q = [(v+.3*math.sin(a), zf+.05+.42*math.cos(a)) for a in [lerp(-1.2, 1.4, i/10) for i in range(11)]]; D.add([(x, yy, zz) for yy, zz in q for x in (.05, 1.75)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(10)], 'grey'); D.add([(x, yy, zz-.01) for yy, zz in q for x in (.05, 1.75)], [(2*i+1, 2*i, 2*i+2, 2*i+3) for i in range(10)], 'grey'); [D.tube([(x, yy, zz) for yy, zz in q], .03, 5, 'grey') for x in (.05, .9, 1.75)]
    D.box(1.5, .3, .7, .9, 29.35, zf-.2, .04, 'grey')
    Q = P('Radar'); Q.crease = 26; out.append(Q); z = z0-.6; Q.lathe([(.75, 32.5), (.75, 32.95), (.66, 33.0), (.3, 33.05), (.2, 33.3), (.16, 34.3), (.26, 34.36), (.26, 34.6), (0, 34.64)], 0, 0, z, 'y', 30, 'grey'); [Q.cube(.26, .2, .03, .74*math.sin(a), 32.75, z+.74*math.cos(a), 'black', RY(a)) for a in (.35, 1.0, -.35)]
    Q.tube([(0, 34.5, z), (0, 35.0, z-.25), (0, 35.15, z-.05)], .07, 8, 'grey'); Q.push(T(0, 35.15, z+.05) @ RY(.15) @ RX(-.2)); dish(Q, .92); Q.pop()
    # the pole mast at her after edge: a stout foot, the pole, its ladder; the yard, the curved lattice aerial on its head, the wheels of its feeders
    M = P('Foremast'); M.crease = 40; out.append(M); zm = 6.15; M.lathe([(.62, 26.5), (.62, 27.0), (.52, 27.1), (.5, 28.6), (.4, 28.75), (.32, 33.5), (.27, 36.8), (.2, 37.2), (.15, 40.0), (.1, 40.15), (0, 40.2)], 0, 0, zm, 'y', 24, 'grey'); [M.tube([(-.17, v, zm-.36), (-.17, v, zm-.54), (.17, v, zm-.54), (.17, v, zm-.36)], .013, 4, 'rail') for v in [27.3+.34*i for i in range(28)]]
    M.beam((-4.4, 36.65, zm-.75), (4.4, 36.65, zm-.75), .13, .15, 'grey'); M.box(.5, .3, .6, 0, 36.62, zm-.45, .05, 'grey')
    for s in S2: stay(M, (s*4.3, 36.7, zm-.75), (0, 39.6, zm)); M.tube([(s*lerp(.2, 4.3, t/6), 36.55-.3*math.sin(pi*(t % 1.0001)), zm-.75) for t in [i/3 for i in range(19)]], .012, 4, 'rail'); M.lathe([(.06, 0), (.06, .16), (.11, .2), (.11, .42), (0, .46)], s*4.25, 36.72, zm-.75, 'y', 10, 'grey'); M.lathe([(.06, 0), (.06, .5), (.03, .6), (.02, 1.9), (0, 1.9)], s*2.4, 36.72, zm-.75, 'y', 8, 'grey')
    truss(M, (0, 36.45, zm+.1), (0, 36.6, 9.75), .55, .5); M.prism([(x, z) for x, z in mirror([(.42, zm+2.0), (.42, zm+3.4)])], 36.66, 36.74, 'grey'); M.lathe([(.12, 36.7), (.12, 37.0), (.42, 37.05), (.42, 37.55), (.36, 37.62), (.48, 37.68), (.48, 37.76), (0, 37.8)], 0, 0, zm+2.7, 'y', 24, 'grey'); M.lathe([(.05, 0), (.05, .14), (.1, .18), (.1, .36), (0, .4)], 0, 36.65, 9.65, 'y', 10, 'grey')
    truss(M, (0, 39.35, zm-.1), (0, 39.55, 3.45), .34, .4); M.lathe([(.06, 39.5), (.05, 40.4), (.03, 40.5), (.02, 42.6), (.09, 42.64), (0, 42.7)], 0, 0, 3.75, 'y', 10, 'grey'); M.box(.3, .34, .3, 0, 39.5, zm+.55, .04, 'grey'); truss(M, (0, 38.1, zm-.1), (0, 38.15, 4.4), .2, .3); M.rod((0, 34.5, zm-.1), (0, 36.5, 3.3), .07, 8, 'grey'); [M.rod((s*1.7, 36.7, zm-.75), (s*1.7, 39.4, zm-.75), .018, 5, 'rail') for s in S2]; [M.rod((s*1.7+a*.9, 38.2, zm-.75+b*.9), (s*1.7-a*.9, 38.2, zm-.75-b*.9), .012, 4, 'rail') for s in S2 for a, b in ((1, 0), (0, 1))]
    M.lathe([(.22, 39.9), (.3, 40.05), (.3, 40.35), (.12, 40.75), (0, 40.8)], 0, 0, zm, 'y', 18, 'grey'); W_, n, m = 1.62, 12, 10; f = lambda t, v: (W_*t, 41.95+1.3*v, zm-.35+1.15*v*v)
    for i in range(n+1): M.tube([f(2*i/n-1, 2*k/m-1) for k in range(m+1)], .03 if i % 4 else .05, 5, 'grey')
    for k in range(0, m+1): M.tube([f(-1, 2*k/m-1), f(1, 2*k/m-1)], .02 if k % 5 else .045, 5, 'grey')
    [M.rod(f(a*.5, b*.62), (0, 41.3+(.9 if b > 0 else 0), zm-.45), .035, 5, 'grey') for a in S2 for b in S2]; M.lathe([(.07, 40.7), (.07, 42.3), (0, 42.32)], 0, 0, zm-.45, 'y', 10, 'grey'); M.rod((0, 41.0, zm), (0, 41.9, zm+.9), .03, 5, 'grey')


def truss(p, a, b, h, w):
    "a light lattice arm: two top chords a hand apart, one below that runs up to them at the end, diagonals"
    a, b = Vector(a), Vector(b); n = max(4, round((b-a).length/.5)); t_ = lambda t, s: tuple(a+(b-a)*t+Vector((s*w/2, 0, 0))); l_ = lambda t: tuple(a+(b-a)*t+Vector((0, -h*(1-t)-.04, 0))); [p.rod(t_(0, s), t_(1, s), .04, 6, 'grey') for s in S2]; p.rod(l_(0), l_(1), .035, 6, 'grey')
    for i in range(n): [(p.rod(t_(i/n, s), l_((i+.5)/n), .018, 4, 'grey'), p.rod(l_((i+.5)/n), t_((i+1)/n, s), .018, 4, 'grey')) for s in S2]; p.rod(t_(i/n, 1), t_(i/n, -1), .018, 4, 'grey')
    p.rod(t_(1, 1), t_(1, -1), .03, 5, 'grey')


# ---- the two funnels off one trunk ------------------------------------------------------------------------------------------------------------------------------------------------
def quadr(c, r=.34, n=4):
    "a ring through four corners in space, each corner eased"
    c = [Vector(v) for v in c]; out = []
    for i in range(4):
        a, b, d = c[i-1], c[i], c[(i+1) % 4]; u, v = (a-b), (d-b); e = min(r, u.length*.4, v.length*.4); u.normalize(); v.normalize()
        for k in range(n+1): t = k/n; p, q = b+u*e*(1-t), b+v*e*t; out.append(tuple(p+q-b))
    return out
def funnel(out):
    A = P('Funnel'); A.crease = 30; out.append(A); hw, zf, za = 2.3, -9.4, -19.9
    tr = mirror([(1.5, za-.35), (2.15, za), (hw, za+.8), (hw, zf-.35), (hw-.3, zf)]); A.loft([[(x*(1+e*.34), v, z-(e*1.5 if z < -15 else 0)) for x, z in tr] for v, e in ((RD-.02, 1), (RD+.4, .72), (11.0, .42), (11.9, .18), (13.0, .05), (14.0, 0), (16.7, 0))], 'grey', caps=True); A.tube([(x*1.34, RD+.03, z-(1.5 if z < -15 else 0)) for x, z in tr], .05, 6, 'grey', closed=True)
    for v in (14.4, 16.6): A.tube([(x*1.003, v, -14.6+(z+14.6)*1.001) for x, z in tr], .022, 4, 'grey', closed=True)
    for s in S2:
        for i in range(15): A.cube(.03, 2.9, .05, s*(hw+.01), 15.2, lerp(zf-.7, za+1.0, i/14), 'grey')
        ladder_(A, s*(hw+.03), RD, 17.0, -11.6, s*pi/2); ladder_(A, s*(hw+.03), RD, 17.0, -12.5, s*pi/2); A.box(.5, 1.5, .7, s*(hw+.2), 16.0, -12.0, .05, 'grey'); A.push(T(s*(hw+.02), 12.4, -17.0) @ RY(s*pi/2)); A.rod((-1.2, -.4, .1), (1.2, .5, .1), .05, 6, 'dark'); A.pop(); A.door(s*hw, RD+.1, -18.2, 'x+' if s > 0 else 'x-', .68, 1.65)
    for i in range(9): A.cube(.05, 2.9, .03, lerp(-1.6, 1.6, i/8), 15.2, za-.34, 'grey')
    # its fore face runs out at the foot in a long slope: a flat casing each side of the middle and the pipes that climb them
    for s in S2:
        for x0, w in ((.5, .36), (1.75, .5)): A.loft([[(s*x0+e*w, y, z) for e, y, z in ((-1, v, zz-.5), (1, v, zz-.5), (1, v, zz), (-1, v, zz))] for v, zz in ((RD-.02, -5.5), (RD+.35, -5.7), (13.3, -8.9), (14.0, -9.25), (17.4, -9.3))], 'grey', caps=True)
        for x, r in ((1.15, .12), (1.38, .09)): A.tube([(s*x, RD, -5.9), (s*x, RD+.5, -6.1), (s*x, 13.3, -9.0), (s*x, 14.0, -9.28), (s*x, 17.5, -9.35)], r, 9, 'grey')
        for v in (11.0, 12.2, 15.0, 16.3): zz = -9.3 if v > 14 else lerp(-5.9, -9.0, (v-RD-.3)/3.0); A.cube(.62, .06, .12, s*1.26, v, zz+.14, 'grey')
    # the funnels: flat plates, edges eased. Each ring: outer fore, outer aft, inner aft, inner fore
    K = [((2.3, 16.5, -9.4), (2.3, 16.3, -20.1), (.03, 16.9, -20.1), (.03, 17.3, -9.4)),
         ((3.0, 18.5, -9.45), (2.75, 17.55, -19.5), (.55, 18.5, -19.3), (.85, 19.5, -9.45)),
         ((4.85, 21.0, -9.75), (3.6, 18.85, -18.95), (1.8, 19.85, -18.85), (3.05, 22.2, -9.7)),
         ((6.95, 24.38, -12.0), (4.28, 19.85, -18.35), (2.68, 20.85, -18.2), (5.35, 25.5, -11.9)),
         ((7.45, 25.2, -12.35), (4.75, 20.65, -18.7), (3.15, 21.65, -18.55), (5.85, 26.32, -12.25))]
    A.loft([[(-.6, 16.4, z), (.6, 16.4, z), (.6, y, z), (-.6, y, z)] for z, y in ((-20.0, 17.8), (-9.5, 19.1))], 'grey', caps=True)
    for s in S2:
        R = [quadr([(s*x, y, z) for x, y, z in (k if s > 0 else k[::-1])]) for k in K]; A.loft(R[:4], 'grey', caps=True); [A.tube(r, .026, 5, 'grey', closed=True) for r in R[1:4]]
        C = P(f'Funnel_Cap_{"P" if s > 0 else "S"}'); C.crease = 30; out.append(C); cap = lambda k, e, n_=.34: quadr([tuple(Vector((s*x, y, z))+(Vector((s*x, y, z))-sum((Vector((s*a, b, c)) for a, b, c in K[k]), Vector())/4).normalized()*e) for x, y, z in (K[k] if s > 0 else K[k][::-1])], n_)
        C.loft([cap(3, .06), cap(4, .06)], 'black', caps=False); C.loft([cap(4, .06), cap(4, .16), cap(4, .16)[:0] or cap(4, -.02)], 'black', caps=False); C.loft([cap(4, -.02), [tuple(Vector(p)+Vector((-s*.9, -1.45, .6))) for p in cap(4, -.1)]], 'black', caps=True); C.tube(cap(3, .08), .05, 6, 'black', closed=True); C.tube(cap(4, .16), .07, 7, 'black', closed=True)
        of, oa, ia, if_ = [Vector((s*x, y, z)) for x, y, z in K[4]]; up_ = Vector((s*.53, .85, 0)).normalized()
        for t in (.2, .4, .6, .8): C.beam(tuple(of.lerp(oa, t)), tuple(if_.lerp(ia, t)), .09, .2, 'black'); C.rod(tuple(of.lerp(oa, t-.1)), tuple(if_.lerp(ia, t+.1)), .03, 5, 'dark')                  # the grating in her mouth
        C.beam(tuple(of.lerp(if_, .5)), tuple(oa.lerp(ia, .5)), .09, .2, 'black'); C.rail([tuple(of.lerp(oa, t)+up_*.05) for t in [i/6 for i in range(7)]], .72, 2, 1.3); C.rail([tuple(if_.lerp(ia, t)+up_*.05) for t in [i/6 for i in range(7)]], .72, 2, 1.3)
        # a stage for hands at its after end, steps up to the lip
        oc = oa.lerp(ia, .5); C.prism([(oc.x+a*s, oc.z+b) for a, b in ((-1.0, -.1), (.9, -.1), (.9, -.95), (-1.0, -.95))][::(1 if s < 0 else -1)], oc.y-.35, oc.y-.27, 'dark'); C.rail([(oc.x-s*1.0, oc.y-.27, oc.z-.9), (oc.x+s*.9, oc.y-.27, oc.z-.9)], .8, 2, .9)
        # the steam pipe up her fore face to its black pot over the lip; a second pair up her outer side; pegs in rows
        f = lambda x, y, z, o=.16: (s*x, y, z+o); A.tube([f(1.75, 15.2, -9.3, .2), f(1.8, 16.9, -9.4, .2), f(3.95, 21.55, -9.7), f(5.3, 23.9, -11.05), f(5.95, 24.9, -11.75), f(6.0, 25.4, -11.9)], .15, 11, 'grey'); C.lathe([(.16, 25.2), (.17, 26.3), (.4, 26.4), (.4, 27.2), (.48, 27.24), (.48, 27.36), (.34, 27.4), (0, 27.3)], s*6.0, 0, -11.74, 'y', 26, 'black'); [A.cube(.5, .07, .24, *f(x, y, z, .1), 'grey', Matrix.Rotation(-s*.55, 4, 'Z')) for x, y, z in ((2.35, 18.1, -9.45), (3.3, 20.15, -9.6), (4.6, 22.7, -10.4), (5.3, 23.9, -11.05))]
        for k in range(2): zz = -14.9-.34*k; e = .14; A.tube([(s*(hw+e), 14.6, zz+.5), (s*(hw+e), 16.3, zz+.5), (s*(2.98+e), 17.85, zz+.3), (s*(3.95+e), 19.35, zz+.15), (s*(4.85+e), 20.9, zz), (s*(5.55+e), 22.1, zz-.1), (s*(6.3+e), 23.0, zz-.2)], .085, 9, 'grey')
        for i in range(13): t = i/12; [A.cube(.05, .05, .09, s*(lerp(2.8, 4.6, t*2) if t < .5 else lerp(4.6, 6.6, t*2-1)), lerp(18.3, 21.0, t*2) if t < .5 else lerp(21.0, 24.1, t*2-1), (-9.52 if t < .5 else lerp(-9.75, -11.9, t*2-1))+.04, 'grey') for _ in (0,)]
        [A.cube(.05, .05, .09, s*lerp(1.3, 4.0, t), lerp(19.5, 23.0, t), lerp(-15.1, -15.2, t), 'grey') for t in [i/12 for i in range(13)]]
        A.lathe([(.16, 0), (.16, .2), (.04, .3), (.022, 4.4), (0, 4.4)], s*4.9, 20.9, -9.9, 'y', 8, 'grey'); A.rod((s*4.3, 20.6, -10.6), (s*4.9, 20.9, -9.9), .05, 6, 'grey')
        # the lamps' stages: a round tub out on a knee from each fore corner, a broader flat one either side aft
        x, y, z = s*3.95, 17.25, -8.55; r = 1.5; A.lathe([(.5, y-1.0), (r-.25, y-.16), (r, y-.05), (r, y+.85), (r-.04, y+.9), (r-.09, y+.85), (r-.09, y+.06), (0, y+.06)], x, 0, z, 'y', 52, 'grey'); A.loft([[(s*2.0, y-.05, z-1.6), (s*4.4, y-.05, z-1.2), (s*4.4, y-.05, z+1.0), (s*2.0, y-.05, z-.5)], [(s*2.0, y-1.5, z-1.3), (s*2.5, y-1.4, z-1.2), (s*2.5, y-1.4, z-.9), (s*2.0, y-1.5, z-.9)]], 'grey', caps=True); projector(A, x, y+.06, z, s*.9); LAMPS.append((x, y+.06, z, s*.9)); A.tube([(x, y-.8, z), (x, y-1.7, z), (s*2.4, y-2.9, z-.9)], .09, 8, 'grey')
        y, z = 15.85, -17.9; pl = [(2.25, z-2.1), (4.5, z-1.9), (5.0, z-.8), (5.0, z+.9), (4.4, z+2.1), (2.25, z+3.6)]; plate_(A, s, pl, y, .3); bulw(A, side(pl[1:5]+[(2.5, z+3.5)], s), y-.3, y+.28, 1.0); [A.loft([[(s*2.28, y-.3, z+k+e), (s*4.3, y-.3, z+k+e), (s*2.28, y-1.5, z+k+e)] for e in (-.035, .035)], 'grey', caps=True) for k in (-1.2, .2, 1.6)]; projector(A, s*3.9, y, z-.6, s*1.7); LAMPS.append((s*3.9, y, z-.6, s*1.7)); horn(A, s*2.9, y+.9, z+1.4, s*1.5); lines_on(A, side(pl[1:3], s), y, every=.8); ready_box(A, s*2.9, y, z+2.1, .8, .6, .4, s*pi/2)
    # the crotch's own stage between the knees, railed, a horn and a seat in it
    A.prism([(-3.1, -11.3), (3.1, -11.3), (3.1, -9.8), (-3.1, -9.8)][::-1], 21.15, 21.27, 'grey'); A.beam((-2.9, 21.0, -9.85), (2.9, 21.0, -9.85), .12, .32, 'grey'); A.rail([(a, 21.27, -9.85) for a in (-2.9, -1.0, 1.0, 2.9)], .85, 2, 1.0); horn(A, -.6, 22.3, -9.8, 0); A.lathe([(.09, 0), (.09, .5), (.15, .56), (.15, .95), (0, 1.0)], .5, 21.27, -10.2, 'y', 12, 'dark')
    A.beam((-2.7, 21.0, -14.5), (2.7, 21.0, -14.5), .14, .36, 'grey'); A.beam((-1.8, 19.95, -17.6), (1.8, 19.95, -17.6), .14, .3, 'grey')


# ---- the raised decks either end of her waist, the house along its middle, her boats --------------------------------------------------------------------------------------------------
def rdeck(out, ME, MD):
    A = P('Raised_Decks'); A.crease = 30; out.append(A); E = lambda z: ME(z)-.015
    # forward: flush with her side from its shoulders to the waist, a recess for her torpedo tubes cut in each side; aft: the same without
    FW = [(E(-2.55), -2.55), (E(3), 3.0), (E(8), 8.0), (E(12), 12.0), (10.0, 13.9), (8.9, 14.6), (7.2, 15.5), (5.1, 15.2)]; AW = [(4.35, -49.0), (4.9, -44.2), (4.4, -40.2), (5.0, -37.2), (6.9, -35.0), (8.6, -34.3), (E(-33), -33.4), (E(-29), -29.0), (E(-24), -24.0), (E(-18.6), -18.6)]
    AE = [(3.2, -50.6), (1.7, -51.4), (.01, -51.6)]; f = mirror(FW); a = mirror(AE[::-1][:0]+[(1.7, -51.4), (3.2, -50.6)]+AW); a = [(0.0, -51.6)]+a
    for o, W in ((f, FW), (a, AW)): A.prism(outset(o, .0, True), RD-.14, RD-.01, 'grey', bottom=True); A.prism(o, RD-.012, RD, 'deck', bottom=False); A.tube([(x, RD-.05, z) for x, z in outset(o, .02, True)], .07, 6, 'grey', closed=True)
    wl = lambda q, s, y0, y1: A.wall(side(q, s), y0 if callable(y0) else (lambda x, z: y0), lambda x, z: y1, .06); dk = lambda x, z: MD(min(abs(x), ME(z)-.05), z)-.1
    R0, R1 = -1.3, 11.4; rc = lambda x, z: 8.3
    for s in S2:
        wl([(E(-2.55), -2.55), (E(-1.9), -1.9), (E(R0), R0)], s, dk, RD-.1); wl([(E(R1), R1), (E(12), 12.0)]+FW[4:], s, dk, RD-.1); wl([(E(z), z) for z in (R0, 1.0, 4.0, 7.0, 9.5, R1)], s, rc, RD-.1); walls(A, FW[3:], 5.3, RD-.15, 1.2, s=(s,))
        q = [(E(R0), R0), (7.3, R0), (7.3, R1), (E(R1), R1)]; wl(q, s, dk, 8.45); plate_(A, s, [(7.3, R0), (E(R0), R0), (E(3), 3.0), (E(7), 7.0), (E(R1), R1), (7.3, R1)][::-1], 8.46, .14, 'grey')
        A.tube([(s*(E(z)+.01), 8.32, z) for z in (R0, 1.0, 4.0, 7.0, 9.5, R1)], .07, 6, 'grey'); [A.tube([(s*(E(z)+.0), 5.2, z), (s*E(z), 8.3, z)], .07, 6, 'grey') for z in (R0, R1)]; [A.beam((s*(ME(z)-.3), 5.25, z), (s*(ME(z)-.3), 8.3, z), .1, .1, 'grey') for z in (4.9,)]
        # the swelling at her shoulder: a flared plate below the corner with a heavy rim
        K_ = [[(s*(E(z)+o), v, z) for z, v, o in r] for r in ([(15.2, 5.3, 0), (13.4, 5.3, .02), (11.6, 5.35, .02)], [(14.6, 6.3, .02), (13.2, 6.5, .35), (11.5, 6.9, .6)], [(13.9, 7.1, .0), (12.9, 7.4, .4), (11.5, 7.7, .62)])]; A.loft(K_, 'grey', caps=False, closed=False) if 'closed' in P.loft.__code__.co_varnames else A.add([v for r in K_ for v in r], [q_ for j in range(2) for i in range(2) for q_ in ((j*3+i, j*3+i+1, j*3+i+4, j*3+i+3), (j*3+i+3, j*3+i+4, j*3+i+1, j*3+i))], 'grey'); A.tube(K_[1], .09, 7, 'grey'); A.tube([K_[0][0], K_[1][0], K_[2][0]], .06, 6, 'grey'); A.tube([K_[1][2], K_[2][2]], .09, 7, 'grey')
        # the tubes lying fore and aft in the recess: four long barrels on their turntable, a cradle, the breeches aft
        x = s*9.45; v = MD(9.4, 5)+.02; A.lathe([(1.25, 0), (1.25, .12), (1.1, .2), (1.1, .34), (0, .34)], x, v, 5.2, 'y', 44, 'dark')
        for k in (-.96, -.32, .32, .96): A.lathe([(0, -3.9), (.24, -3.9), (.3, -3.8), (.3, -3.3), (.27, -3.25), (.27, 3.2), (.3, 3.25), (.3, 3.4), (.24, 3.4), (.24, 3.0), (0, 3.0)], x+k*.62/.64, v+.82, 5.2, 'z', 22, 'grey'); [A.ring(.285, .018, x+k*.62/.64, v+.82, 5.2+q, 'z', 20, 5, 'grey') for q in (-2.4, -1.2, .6, 2.0)]; A.lathe([(.12, 0), (.12, .14), (0, .16)], x+k*.62/.64, v+.82, 1.2, '-z' if False else 'z', 12, 'dark')
        for q in (-1.5, 0, 1.5): A.box(2.66, .3, .22, x, v+.5, 5.2+q, .03, 'grey'); A.box(2.6, .1, .2, x, v+1.14, 5.2+q, .03, 'grey')
        A.box(.8, .62, 1.0, x, v+1.45, 4.3, .08, 'grey'); A.box(.5, .3, .5, x, v+1.9, 4.4, .05, 'grey'); [A.cube(1.0, .04, .5, x, v+.1+.34*i, 9.9+.2*i, 'grey') for i in range(0)]
        for i, (z, y) in enumerate(((2.2, 9.35), (5.1, 9.3), (8.8, 9.35), (-.6, 7.0), (12.6-.8, 9.3))): x_ = E(z); A.port(0, 0, 0, 'z+', .01) if False else (A.push(T(s*x_, y, z) @ RY(s*pi/2)), A.port(0, 0, 0, 'z+', .18), A.pop())
        x_, z_, w_ = wallspot(FW[3], FW[4], .5); slats(A, T(s*(x_+.02), 8.9, z_-.0) @ RY(s*w_), .9, .9, 6); doors(A, FW[5], FW[6], MD(8, 15)+.08, (.5,), .7, 1.65, (s,)); scut(A, FW[6], FW[7], .5, 8.0, .18, (s,)); A.stairs((s*6.4, MD(6.4, 17.6), 18.3), (s*6.1, LD, 16.2), .7) if False else A.stairs((s*6.2, LD-.0, 17.8), (s*6.2, RD, 15.5), .7); plate_(A, s, [(5.0, 15.0), (5.0, 18.6), (6.9, 18.6), (7.1, 15.4)][::-1], LD, .12); [A.rod((s*6.7, MD(6.7, z), z), (s*6.7, LD-.1, z), .06, 7, 'grey') for z in (16.4, 18.3)]
        lines_on(A, side([(E(z)-.1, z) for z in (-2.45, 0, 3, 6, 9, 12)]+[(9.95, 13.8), (8.85, 14.5), (7.2, 15.35)], s), RD, every=1.25); bulw(A, side([(E(11.9)+.02, 11.9), (10.02, 13.93), (8.92, 14.65), (7.22, 15.55)], s), RD-.1, RD+.42, 1.2)
        # aft
        wl([(E(-33), -33.4), (E(-29), -29.0), (E(-24), -24.0), (E(-18.6), -18.6)], s, dk, RD-.1); wl([(4.35, -49.0)]+AW[1:7], s, dk, RD-.1); walls(A, AW[:7], 5.3, RD-.15, 1.3, s=(s,)); walls(A, AW[6:], 5.3, RD-.15, 2.2, s=(s,))
        for z, y in ((-20.4, 8.6), (-24.6, 8.9), (-25.4, 8.9), (-22.5, 7.6), (-26.3, 7.3), (-28.5, 8.3), (-30.8, 7.5), (-23.6, 6.2), (-29.8, 6.1)): A.push(T(s*E(z), y, z) @ RY(s*pi/2)); A.port(0, 0, 0, 'z+', .18); A.pop()
        for z in (-20.8, -21.9): slats(A, T(s*(E(z)+.01), 9.1, z) @ RY(s*pi/2), .8, .85, 6)
        for v in (6.25, 7.0): x_, z_, w_ = wallspot(AW[5], AW[6], .5); slats(A, T(s*(x_+.02), v, z_) @ RY(s*w_), 1.4, .3, 9)
        for i, t, y in ((0, .5, 8.6), (1, .6, 7.6), (2, .5, 8.7), (3, .4, 7.6), (4, .5, 8.7)): scut(A, AW[i], AW[i+1], t, y, .18, (s,))
        doors(A, AW[1], AW[2], MD(4, -42)+.08, (.5,), .7, 1.65, (s,)); doors(A, AW[3], AW[4], MD(6, -36)+.08, (.5,), .7, 1.65, (s,)); x_, z_, w_ = wallspot(AW[3], AW[4], .12); A.push(T(s*x_, 0, z_) @ RY(s*w_)); A.rungs(0, 5.3, RD, 0, 'z+', .42, .3, .2); A.pop(); lines_on(A, side([(3.1, -50.5), (4.25, -49.0), (4.8, -44.2), (4.3, -40.2), (4.9, -37.3), (6.85, -35.1), (8.55, -34.4)]+[(E(z)-.1, z) for z in (-33.3, -29, -24, -18.8)], s), RD, every=1.25)
        for z, y in ((-38.9, 1.0),): hosereel(A, s*5.6, MD(5.6, z), z, s*1.4, .5, .7)
    A.wall([(3.2, -50.6), (1.7, -51.4), (0, -51.6), (-1.7, -51.4), (-3.2, -50.6)][::-1], lambda x, z: 7.3, lambda x, z: RD-.1, .06); [A.wall(side([(3.2, -50.6), (4.35, -49.0)], s), lambda x, z: 5.2, lambda x, z: RD-.1, .06) for s in S2]
    # across the waist's two ends; her middle house with its step for the second boat
    for z, d in ((-2.55, -1), (-18.6, 1)):
        A.add([(x, MD(min(abs(x), ME(z)-.05), z)-.1 if k == 0 else RD-.1, z) for k in (0, 1) for x in (-E(z), E(z))], [(0, 1, 3, 2) if d > 0 else (1, 0, 2, 3)], 'grey'); A.add([(x, MD(min(abs(x), ME(z)-.05), z)-.1 if k == 0 else RD-.1, z-d*.06) for k in (0, 1) for x in (-E(z), E(z))], [(1, 0, 2, 3) if d > 0 else (0, 1, 3, 2)], 'grey')
        for s in S2: A.door(s*8.3, MD(8.3, z)+.08, z, 'z+' if d > 0 else 'z-', .7, 1.65); A.port(s*9.8, 8.6, z, 'z+' if d > 0 else 'z-', .18); A.port(s*6.4, 8.9, z, 'z+' if d > 0 else 'z-', .18); [A.cube(.09, 4.4, .03, s*x, 7.6, z+d*.01, 'grey') for x in (5.0, 7.0, 9.1)]; lines_on(A, [(s*(E(z)-.1), z-d*.1), (s*3.9, z-d*.1)], RD, every=1.25); A.stairs((s*6.6, MD(6.6, z+d*3), z+d*3.3), (s*6.6, RD, z), .7) if d < 0 else None
    H = [(3.3, -18.6), (3.3, -2.5)]; W = P('Waist_House'); W.crease = 30; out.append(W); W.prism(mirror(H), 5.1, RD-.01, 'grey', bottom=False, top=False); W.prism(mirror([(3.55, -18.6), (3.55, -2.5)]), RD-.12, RD, 'deck'); W.prism(mirror([(5.6, -18.58), (5.6, -2.56)]), 5.1, 7.25, 'grey', bottom=False, top=False); W.prism(mirror([(5.65, -18.58), (5.65, -2.56)]), 7.16, 7.28, 'deck')
    for s in S2:
        for t, y in ((.12, 8.9), (.3, 8.9), (.5, 8.9), (.7, 8.9), (.88, 8.9)): scut(W, H[0], H[1], t, y, .18, (s,))
        doors(W, H[0], H[1], 7.33, (.2, .62), .7, 1.65, (s,)); walls(W, H, 7.3, RD-.1, 1.7, s=(s,)); walls(W, [(5.6, -18.5), (5.6, -2.6)], 5.2, 7.2, 1.7, s=(s,)); [scut(W, (5.6, -18.5), (5.6, -2.6), t, 6.3, .17, (s,)) for t in (.15, .4, .85)]; lines_on(W, side([(3.5, -18.4), (3.5, -2.7)], s), RD, every=1.3); W.stairs((s*6.2, MD(6.2, -17.6), -15.6) if False else (s*4.6, 7.28, -15.2), (s*3.7, RD, -17.0) if False else (s*4.4, RD, -18.3), .62)
    return A


def gear(out):
    "what stands on her raised decks: directors, the drums on posts, huts, girders over the boats"
    A = P('Deck_Gear'); A.crease = 28; out.append(A); G = P('Gantries'); G.crease = 30; out.append(G); B = P('Boats'); B.crease = 40; out.append(B)
    for s in S2:
        boxdir(A, s*9.1, RD, -.25, s*pi/2)
        # the small round director on its tall stool abreast the tower's after end, its tub on a pale post
        x, z = s*5.55, 7.9; r = 1.9; A.lathe([(.26, RD), (.26, RD+.1), (.17, RD+.2), (.17, 12.7), (.45, 13.05), (r-.1, 13.32), (r, 13.4), (r, 13.58), (0, 13.58)], x, 0, z, 'y', 44, 'grey'); lines_on(A, [(x+r*.95*math.sin(a), z+r*.95*math.cos(a)) for a in [lerp(0, 2*pi, i/16) for i in range(17)]], 13.58, every=.75); podd(A, x, 13.59, z, s*.9, 1.3); A.beam((x-s*1.2, 13.45, z), (s*3.1, 13.45, z), .5, .14, 'grey')
        # open-sided shelters with pale roofs
        for hx, hz, hw, hl in ((6.05, .2, 1.1, 1.35), (3.75, 2.2, 1.15, 1.35)) if True else (): hut(A, s*hx, RD, hz, hw, hl, 2.25)
        hut(A, s*5.6, RD, -27.6, 1.45, 2.1, 2.35)
        for z in (-5.0, -16.6): G.beam((s*6.2, 12.5, z), (s*10.55, 5.35, z+(.25 if z > -9 else -.0)), .3, .42, 'grey'); G.box(.7, .4, .8, s*10.5, 5.45, z, .05, 'grey'); G.beam((s*6.2, 13.0, z), (s*3.7, RD, z), .22, .34, 'grey') if False else G.loft([[(s*6.3, 12.4, z+k), (s*6.0, 12.8, z+k), (s*3.4, 12.6, z+k), (s*3.4, 12.25, z+k)] for k in (-.13, .13)], 'grey', caps=True)
        # the girder itself: deep in its middle, drawn in to each end, its lightening holes showing white
        n = 12; up = lambda t: 12.92; dn = lambda t: 12.5-.5*min(1, 5*min(t, 1-t)); zz = lambda t: lerp(-4.5, -17.1, t); q = [(up(0), zz(0))]+[(up(1), zz(1))]+[(dn(1-i/10), zz(1-i/10)) for i in range(11)]; G.loft([[(s*6.2+k, v, z) for v, z in q] for k in (-.15, .15)], 'grey', caps=True)
        for i in range(8): z = zz((i+1)/9); [(G.lathe([(.19, .155), (0, .156)], s*6.2, 12.48, z, 'x' if k > 0 else '-x', 22, 'white'), G.ring(.2, .022, s*6.2+k*.16, 12.48, z, 'x', 22, 5, 'grey')) for k in S2]
        for z in (-7.4, -13.9): G.box(.5, .3, .6, s*6.2, 11.84, z, .04, 'grey'); G.lathe([(.16, -.1), (.16, .1)], s*6.2, 11.6, z, 'x', 16, 'dark'); [G.rod((s*6.2+k, 11.55, z), (s*8.3, 8.4, z), .014, 4, 'rail') for k in (-.06, .06)]; G.rod((s*3.4, 12.4, -5.0 if z > -9 else -16.6), (s*3.1, RD, -5.0 if z > -9 else -16.6), .1, 8, 'grey')
        # the jibs of two light derricks, latticed, from the funnel's foot
        a, b = Vector((s*3.0, RD+.4, -21.3)), Vector((s*3.5, 17.9, -18.3+.2)); lattice(G, a, b, .22)
        # her launches: the cabin boat on her deck, one on the step inboard, two pulling boats nested on the roof
        v = 5.25; cabin_boat(B, s*8.15, v, -10.6, 10.0, 2.7, 0, True); cabin_boat(B, s*4.55, 7.28, -10.2, 9.0, 2.05, 0, False); B.whaleboat(s*4.9, RD+.45, -23.0+.2, 7.0, 1.9, .9, .3) if False else None
        for z in (-3.9+.0,): B.whaleboat(s*2.5, RD+.5, -4.6+1.2, 5.2, 1.6, .8, 0) if False else None
        B.whaleboat(s*4.75, RD+.45, -22.2, 6.2, 1.9, .9, s*.15); [B.box(1.5, .4, .2, s*4.75, RD+.2, z, .03, 'grey') for z in (-20.8, -23.6)]
        [B.box(.3, .1, 3.0, s*(3.9+.42*k), RD+.12, 5.1, .02, 'wood') for k in range(3)]; [B.box(.3, .1, 3.0, s*(4.1+.42*k), RD+.24, 5.3, .02, 'wood') for k in range(2)]; [B.box(1.6, .08, .2, s*4.4, RD+.05, 5.2+k, .01, 'dark') for k in (-1, 1)]
        for x, z in ((8.2, 9.6), (6.0, 11.4), (9.6, 3.0), (7.2, -29.0), (7.6, -21.3), (9.5, -20.4)): A.box(1.0, .32, .6, s*x, RD+.16, z, .05, 'grey'); A.cube(.9, .03, .5, s*x, RD+.34, z, 'white')
        for x, z in ((6.2, -36.3+1.2), (4.0, -45.6)): mushroom(A, s*x, RD, z, .28, .5)
        ready_box(A, s*6.0, RD, 9.9, 1.0, .75, .5, 0); ready_box(A, s*3.3, RD, -28.6, 1.0, .75, .5, s*pi/2); hosereel(A, s*3.9, RD, -46.8, s*1.2, .42, .6)
    for s in S2: B.whaleboat(s*1.15, RD+.35, -3.0+.1, 4.6, 1.5, .75, 0) if False else None


def cabin_boat(B, x, y, z, L_, W, yaw, fine_):
    "a launch: her hull in frames with a wooden rubbing band, a wooden deck, a white fore cabin and an after one with lights, a well between, chocks"
    H_ = 1.35; y0 = y+.5; N = 22; sec = lambda t: (W/2*(1-.99*max(0, (t-.45)/.55)**2.2)*(1-.28*max(0, (-t-.3)/.7)**2), H_*(1+.3*max(0, t)**2), .32*max(0, (t-.55)/.45)**1.6)
    R = []
    for i in range(N+1):
        t = lerp(-1, 1, i/N); w, h, k = sec(t); w = max(w, .03); e = [(0, k), (.5, k+.1), (.82, k+.38), (.97, lerp(k, h, .6)), (1.0, h)]; R.append([(x+w*a, y0+b, z+t*L_/2) for a, b in e]+[(x-w*a, y0+b, z+t*L_/2) for a, b in e[:0:-1]])
    m = 'blue' if fine_ else 'grey'; B.loft(R, m, caps=True); g = lambda s, t, o=.02, v=0.0: (x+s*(max(sec(t)[0], .03)+o), y0+sec(t)[1]+v, z+t*L_/2); T_ = [lerp(-1, 1, i/N) for i in range(N+1)]; [B.tube([g(s, t, .02, -.05) for t in T_], .05, 6, 'wood') for s in S2]
    V = [(x+e*max(sec(t)[0]-.04, .02), y0+sec(t)[1]-.02, z+t*L_/2) for t in T_ for e in (1, -1)]; B.add(V, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(N)], 'wood')
    def cab(a, b, w, h, mat, roof):
        G_ = lambda t: y0+sec(t)[1]-.04; B.loft([[(x+e*w*k, G_(t)*1.0+v, z+t*L_/2) for e, k, v in ((1, 1, 0), (1, .95, h*.7), (1, .6, h), (-1, .6, h), (-1, .95, h*.7), (-1, 1, 0))] for t in (a, b)], mat, caps=True); B.loft([[(x+e*w*k, G_(t)+v, z+t*L_/2) for e, k, v in ((1, 1.02, h*.7), (1, .62, h+.04), (-1, .62, h+.04), (-1, 1.02, h*.7))] for t in (a-.01, b+.01)], roof, caps=True)
        n = max(2, round((b-a)*L_/2/.75)); [B.cube(.03, h*.34, .42, x+s*w*.985, G_((a+b)/2)+h*.4, z+lerp(a, b, (i+.5)/n)*L_/2, 'glass') for s in S2 for i in range(n)]
    cab(.1, .58, W*.33, .62, 'white', 'white'); cab(-.66, -.12, W*.38, .85, 'lino' if fine_ else 'white', 'white'); v = y0+H_; B.box(W*.6, .5, .1, x, v+.35, z+.06*L_/2, .03, 'lino'); B.push(T(x, v+.78, z+.02*L_/2) @ RX(-.3)); B.cube(W*.56, .34, .04, 0, 0, 0, 'glass'); B.pop(); B.ring(.24, .055, x, v+.7, z+.3*L_/2, 'y', 18, 7, 'red')
    for s in S2: B.rail([(x+s*W*.3, v+.05, z-.7*L_/2), (x+s*W*.26, v+.05, z-.93*L_/2)], .55, 2, .6); B.tube([(x+s*W*.34, v+.02, z+.62*L_/2), (x+s*W*.3, v+.4, z+.64*L_/2), (x+s*.1, v+.55, z+.92*L_/2)], .016, 5, 'rail')
    for t in (-.55, -.18, .18, .55): zz = z+L_/2*t; w = W*.5*(1 if abs(t) < .4 else .8); [B.loft([[(x+e*w*.9, y, zz+k), (x+e*w*.95, y+.95, zz+k), (x+e*w*.72, y+.72, zz+k), (x+e*w*.3, y+.52, zz+k), (x+e*w*.3, y, zz+k)] for k in (-.05, .05)], 'grey', caps=True) for e in S2]; B.box(W*.9, .14, .2, x, y+.07, zz, .02, 'grey')


def hut(p, x, y, z, w, l, h):
    "a small shelter: three plated sides, its front open over a breast-high wall, a pale flat roof standing out all round"
    o = [(x-w, z-l), (x+w, z-l), (x+w, z+l), (x-w, z+l)][::-1]; p.prism(o, y-.02, y+h, 'grey', bottom=False, top=False); p.prism([(x-w-.18, z-l-.18), (x+w+.18, z-l-.18), (x+w+.18, z+l+.18), (x-w-.18, z+l+.18)][::-1], y+h-.02, y+h+.1, 'grey')
    for s in S2: p.cube(.03, h*.3, l*.9, x+s*(w+.01), y+h*.74, z+l*.35, 'black'); p.cube(w*1.5, h*.32, .03, x, y+h*.72, z+s*(l+.01), 'black') if s > 0 else p.door(x, y+.08, z-l, 'z-', .62, 1.5); [p.cube(.09, h, .09, x+s*w, y+h/2, z+e*l, 'grey') for e in S2]


def lattice(p, a, b, w):
    d = (b-a).normalized(); u = d.cross(Vector((0, 0, 1))).normalized(); v = d.cross(u); n = round((b-a).length/.62); c = [(1, 1), (1, -1), (-1, -1), (-1, 1)]; f = lambda t, e, g: tuple(a+(b-a)*t+u*(w*e*(1-.35*t))+v*(w*g*(1-.35*t)))
    [p.rod(f(0, *q), f(1, *q), .035, 5, 'grey') for q in c]
    for i in range(n): [p.rod(f(i/n, *c[k]), f((i+1)/n, *c[(k+1) % 4]), .018, 4, 'grey') for k in range(4)]


# ---- her after tower ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------
ZA = -38.0
def after(out, MD):
    A = P('After_Control'); A.crease = 24; out.append(A); S3 = (1, -1)
    T1 = [(2.6, -33.0), (3.1, -34.0), (3.35, -36.0), (3.35, -42.4), (3.0, -44.6), (2.2, -46.2), (1.1, -47.1), (.01, -47.35)][::-1]; o = mirror([p for p in T1 if p[0] > .1]); A.prism([(0.0, -47.35)]+o, RD-.02, 13.5, 'grey', bottom=False, top=False); A.prism([(0.0, -47.38)]+[(x*1.02, ZA+(z-ZA)*1.01) for x, z in o], 13.42, 13.56, 'deck'); walls(A, T1[1:], RD, 13.4, 2.4, .07)
    A.wall([(-2.2, -46.25), (-1.1, -47.15), (0, -47.4), (1.1, -47.15), (2.2, -46.25), (3.0, -44.6)], lambda x, z: 13.45, lambda x, z: 13.9, .05)
    for s in S3:
        for i, t, v in ((1, .5, 12.9), (2, .6, 12.9), (3, .5, 12.9)): x, z, w = wallspot(T1[i], T1[i+1], t); A.push(T(s*x, v, z) @ RY(s*w)); A.box(.62, .16, .05, 0, 0, .02, .03, 'black'); A.tube([(-.34, -.1, .05), (.34, -.1, .05), (.34, .1, .05), (-.34, .1, .05)], .018, 4, 'grey', closed=True); A.pop()
        for i, t, v in ((4, .2, 12.0), (4, .7, 11.4), (4, .45, 11.2), (3, .5, 11.5), (5, .5, 12.2), (1, .5, 11.5)): scut(A, T1[i], T1[i+1], t, v, .18, (s,))
        doors(A, T1[4], T1[5], RD+.08, (.86,), .7, 1.65, (s,)); doors(A, T1[3], T1[4], RD+.08, (.4,), .66, 1.65, (s,)); [A.tube([(s*3.45, RD, z), (s*3.45, 12.0, z)], .06, 7, 'grey') for z in (-40.9, -37.3)]
        # the walk round it, its bulwark square shouldered, stepped out abreast; a stair up to it
        q = [(1.0, -44.9), (3.9, -44.2), (4.55, -42.2), (4.55, -35.0), (4.2, -33.6), (2.9, -32.6)]; q0 = [(3.3, -43.6), (4.0, -43.4), (4.6, -42.0), (4.6, -35.2), (3.9, -33.4), (2.8, -32.9)]; plate_(A, s, q0, 12.15, .15); bulw(A, side(q0, s), 12.0, 13.05, 1.1); [A.loft([[(s*3.3, 12.02, z+k), (s*4.5, 12.02, z+k), (s*3.3, 11.0, z+k)] for k in (-.03, .03)], 'grey', caps=True) for z in (-41.8, -39.6, -37.4, -35.4)]
        [horn(A, s*4.5, 13.3, z, s*1.6) for z in (-41.2, -38.2, -36.0)]; fn.big_glasses(A, s*4.1, 12.15, -40.6, s*1.8); target_post(A, s*4.0, 12.15, -36.2, s*1.4); slats(A, T(s*3.37, 13.4, -39.0) @ RY(s*pi/2), .8, .8, 6); A.lathe([(.14, 0), (.1, .05), (.2, .3), (.24, .5), (0, .55)], s*2.2, 11.2, -46.45, 'y', 14, 'brass')
        # the wings forward: a raked pair of cheeks under a railed flat, each with its round director
        x, z = s*3.35, -32.7; r = 1.85; A.lathe([(r-.12, 13.3), (r, 13.4), (r, 13.62), (0, 13.62)], x, 0, z, 'y', 52, 'grey'); lines_on(A, [(x+s*r*.96*math.sin(a), z+r*.96*math.cos(a)) for a in [lerp(-.7, 2.7, i/14) for i in range(15)]], 13.62, every=.8); podd(A, x, 13.64, z, s*.75)
        A.loft([[(s*1.2, 13.4, -34.0), (s*4.9, 13.4, -33.9), (s*4.9, 13.4, -31.6), (s*1.2, 13.4, -31.2)], [(s*1.5, RD+.6, -34.0), (s*3.0, RD+.9, -34.0), (s*3.0, RD+.9, -33.4), (s*1.5, RD+.6, -33.3)]], 'grey', caps=True); [A.rod((s*x_, RD, z_), (s*x_, 13.4, z_), .11, 9, 'grey') for x_, z_ in ((4.7, -31.7), (2.3, -31.4))]; A.cube(1.9, 1.5, .03, s*3.2, 12.4, -31.9, 'grey') if False else None
    A.prism(mirror([(3.4, -34.3), (3.4, -31.4)]), 13.45, 13.6, 'grey'); lines_on(A, [(-1.7, -31.5), (1.7, -31.5)], 13.6, every=.85)
    # the second drum and the walk over it
    w = mirror([(1.1, -44.2), (2.6, -43.6), (3.55, -42.0), (3.75, -39.4), (3.1, -37.2)]); wall_ = [(3.75, -39.3), (3.55, -42.0), (2.6, -43.6), (1.1, -44.2), (-1.1, -44.2), (-2.6, -43.6), (-3.55, -42.0), (-3.75, -39.3)]; A.prism([(x*.9, ZA+(z-ZA)*.9) for x, z in w], 13.5, 14.3, 'grey'); A.prism(w, 14.22, 14.36, 'deck'); bulw(A, wall_[::-1], 14.15, 15.25, 1.4); A.lathe([(3.0, 13.5), (3.0, 16.1), (3.3, 16.25), (3.42, 16.36), (3.42, 16.5), (0, 16.5)], 0, 0, ZA, 'y', 84, 'grey'); A.lathe([(3.39, 16.505), (0, 16.51)], 0, 0, ZA, 'y', 84, 'deck'); lines_on(A, [(3.3*math.sin(a), ZA+3.3*math.cos(a)) for a in [2*pi*i/26 for i in range(27)]], 16.51, every=.85)
    for s in S3: fn.big_glasses(A, s*2.5, 14.36, -42.5, s*2.5); target_post(A, s*1.0, 14.36, -43.3, s*3.0); [horn(A, s*x, 15.5, z, s*2.2) for x, z in ((3.5, -41.2), (2.4, -43.5))]; A.push(T(0, 0, ZA) @ RY(s*1.2)); A.door(0, 14.45, 3.0, 'z+', .62, 1.2); A.pop(); scut(A, (3.0, ZA-.5), (3.0, ZA+.5), .5, 15.6, .16, (s,)) if False else None
    # the director: a round neck, the faceted house with the long pale eyes, the box on it, the slatted aerial aft
    D = P('After_Director'); D.crease = 20; out.append(D); z = ZA; D.lathe([(2.5, 16.5), (2.5, 17.1), (2.4, 17.2), (2.3, 17.25), (2.3, 17.4), (0, 17.4)], 0, 0, z, 'y', 72, 'grey'); o = mirror([(1.35, z-1.95), (2.05, z-1.1), (2.2, z+.2), (2.0, z+1.35), (1.1, z+2.05)]); front_(D, o, 17.5, 19.25, .96, z, .16); g = mirror([(1.4, z-2.1), (1.85, z-1.8), (1.9, z+1.5), (1.6, z+1.95)]); D.prism(g, 19.25, 21.2, 'grey'); D.prism([(x*1.03, z+(c-z)*1.03) for x, c in g], 21.17, 21.27, 'deck'); D.loft([[(s*1.5, v, c) for s, v, c in ((-1, 19.3, z-2.0), (1, 19.3, z-2.0), (1, 20.3, z-2.0), (-1, 20.3, z-2.0))], [(s*1.45, v, c) for s, v, c in ((-1, 19.3, z-2.9), (1, 19.3, z-2.9), (1, 20.0, z-2.75), (-1, 20.0, z-2.75))]], 'grey', caps=True)
    for x in (-1.0, -.33, .33, 1.0): D.push(T(x, 20.75, z-2.11) @ RY(pi)); window(D, .46, .48); D.pop()
    for s in S3:
        D.lathe([(.28, -.1), (.28, .2), (.22, .26), (.22, 1.9), (.26, 1.94), (.26, 2.1), (0, 2.1)], s*2.0, 18.5, z+.6, 'x' if s > 0 else '-x', 24, 'white'); D.cube(.03, .26, .5, s*1.9, 20.85, z+.6, 'black'); D.lathe([(.12, 0), (.12, .05), (0, .06)], s*2.15, 18.9, z-.5, 'x' if s > 0 else '-x', 14, 'dark'); plate_(D, s, [(1.85, z-2.0), (2.75, z-1.5), (2.8, z+1.3), (1.85, z+2.0)], 19.35, .1); lines_on(D, side([(1.5, z-2.5), (2.7, z-1.5), (2.75, z+1.3), (1.5, z+2.35)], s), 19.35, every=.8); ladder_(D, s*2.15, 17.3, 19.4, z-.9, s*pi/2, .36)
    lines_on(D, [(1.4, z-1.9), (1.75, z-1.7), (1.75, z+1.4), (1.5, z+1.8)], 21.27, every=.75); lines_on(D, [(-1.4, z-1.9), (-1.75, z-1.7), (-1.75, z+1.4), (-1.5, z+1.8)][::-1], 21.27, every=.75)
    zz = z-3.05; D.box(3.1, 1.95, .5, .1, 18.3, zz+.1, .03, 'dark'); [D.beam((-1.5, v, zz-.22), (1.7, v, zz-.22), .09, .14, 'grey') for v in (17.35, 17.68, 18.0, 18.33, 18.66, 19.0, 19.28)]; [D.beam((x, 17.3, zz-.22), (x, 19.32, zz-.22), .09, .12, 'grey') for x in (-1.5, .1, 1.7)]; [D.beam((x, v, zz+.3), (x, v, z-1.6), .1, .1, 'grey') for x in (-.9, .9) for v in (17.7, 18.9)]; D.lathe([(.16, 0), (.16, .24), (0, .28)], .3, 19.3, zz-.1, 'y', 14, 'grey')
    # her after mast: the pole, its ladder, the dish on an arm, the heavy yard with its knees, the topmast beside the head, the ring aerial
    K = P('Mainmast'); K.crease = 36; out.append(K); zm = -38.15; K.lathe([(.5, 21.2), (.5, 21.8), (.42, 21.9), (.4, 24.5), (.33, 28.4), (.26, 29.2), (.2, 29.4), (0, 29.45)], 0, 0, zm, 'y', 26, 'grey'); [K.tube([(-.17, v, zm+.36), (-.17, v, zm+.56), (.17, v, zm+.56), (.17, v, zm+.36)], .013, 4, 'rail') for v in [21.9+.34*i for i in range(21)]]
    K.loft([[(x, v, zm+.75) for x, v in ((-5.15, 29.12), (0, 28.85), (5.15, 29.12), (5.15, 29.24), (0, 29.2), (-5.15, 29.24))], [(x, v, zm+.95) for x, v in ((-5.15, 29.12), (0, 28.85), (5.15, 29.12), (5.15, 29.24), (0, 29.2), (-5.15, 29.24))]], 'grey', caps=True); K.loft([[(x, v, zm-.1+c) for x, v, c in ((-.35, 29.0, 1.1), (.35, 29.0, 1.1), (.12, 29.05, -3.1), (-.12, 29.05, -3.1))], [(x, v, zm-.1+c) for x, v, c in ((-.35, 29.2, 1.1), (.35, 29.2, 1.1), (.12, 29.18, -3.1), (-.12, 29.18, -3.1))]], 'grey', caps=True); K.rod((0, 27.3, zm-.3), (0, 29.05, zm-2.5), .08, 8, 'grey'); K.loft([[(k, 29.0, zm-.25), (k, 29.0, zm-1.2), (k, 28.0, zm-.3)] for k in (-.12, .12)], 'grey', caps=True)
    K.lathe([(.12, 28.3), (.12, 31.5), (.09, 34.4), (.07, 36.1), (0, 36.15)], 0, 0, zm-.62, 'y', 14, 'grey'); K.lathe([(.09, 29.0), (.07, 32.4), (0, 32.5)], 0, 0, zm+.15, 'y', 12, 'grey'); K.lathe([(.05, 29.0), (.05, 30.0)], 0, 0, zm+.5, 'y', 8, 'grey'); K.ring(.62, .05, 0, 30.5, zm+.3, 'z', 30, 7, 'grey'); K.beam((0, 32.3, zm+.15), (0, 32.3, zm-.62), .06, .06, 'grey')
    lattice(K, Vector((0, 25.0, zm-.3)), Vector((0, 25.25, zm-2.5)), .2); K.prism([(-.35, zm-.3), (.35, zm-.3), (.3, zm-2.6), (-.3, zm-2.6)], 25.42, 25.5, 'grey'); K.lathe([(.24, 25.5), (.24, 25.8), (.12, 25.9), (.1, 26.5), (.18, 26.55), (0, 26.6)], 0, 0, zm-1.9, 'y', 16, 'grey'); K.push(T(0, 27.2, zm-2.05) @ RY(2.7) @ RX(-.1)); dish(K, .85); K.pop()
    for v, a in ((26.6, 1.3), (24.0, 1.3), (23.3, -1.4)): K.push(T(0, v, zm) @ RY(a)); K.box(.24, .3, .3, 0, 0, .48, .04, 'grey'); K.pop()
    for s in S3: stay(K, (s*5.0, 29.2, zm+.85), (0, 35.4, zm-.62)); K.lathe([(.05, 0), (.05, .2), (.09, .24), (.09, .42), (0, .45)], s*5.05, 29.24, zm+.85, 'y', 8, 'grey'); K.tube([(s*lerp(.4, 5.0, i/18), 28.95-.26*abs(math.sin(pi*i/6)), zm+.85) for i in range(19)], .012, 4, 'rail'); [stay(K, (s*x, 29.0, zm+.85), (s*(2.0+x*.3), 16.6, zm+2.6)) for x in (2.2, 4.2)]
    # the lower house right aft: a round-ended flat with the second boxed director; the third round one on its tapering pillar between
    L = P('After_Flat'); L.crease = 28; out.append(L); FD = 7.55; o = [(4.35, -48.9), (3.9, -52.6), (2.9, -54.7), (1.5, -55.9), (.01, -56.2)]; q = mirror(o); L.prism(q[::-1] if False else [(-x, z) for x, z in q], lambda x, z: MD(x, z)-.12, FD-.01, 'grey', bottom=False, top=False); L.prism([(-x, z) for x, z in q], FD-.12, FD, 'deck'); L.tube([(x, FD-.04, z) for x, z in q], .07, 6, 'grey', closed=True); walls(L, o[::-1], 5.3, FD-.1, 1.5)
    for s in S3:
        [scut(L, o[i+1], o[i], t, 6.6, .18, (s,)) for i, t in ((0, .3), (0, .7), (1, .5), (2, .5))]; lines_on(L, side(o[:4], s), FD, every=1.1); doors(L, o[1], o[0], MD(4, -50)+.08, (.6,), .66, 1.5, (s,)) if False else None; L.stairs((s*3.9, FD, -51.9) if False else (s*2.9, FD, -52.9), (s*2.9, RD, -50.9), .62); L.box(.9, .5, .7, s*5.3, MD(5.3, -50.2)+.25, -50.2, .05, 'grey'); L.lathe([(.34, 0), (.34, .72), (0, .72)], s*2.2, 8.9, -51.3, 'x', 20, 'canvas'); hatch(L, s*5.5, MD(5.5, -53.6), -53.6, 1.0, 1.2)
    boxdir(L, .2, FD, -54.4, pi-.35)
    z = -48.9; L.lathe([(1.35, RD), (1.35, RD+.1), (1.25, RD+.16), (.98, 11.75), (1.38, 11.86), (1.38, 12.0), (0, 12.0)], 0, 0, z, 'y', 48, 'grey'); lines_on(L, [(1.3*math.sin(a), z+1.3*math.cos(a)) for a in [2*pi*i/14 for i in range(15)]], 12.0, every=.75); podd(L, 0, 12.02, z, pi); L.push(T(0, 0, z) @ RY(1.5)); L.rungs(0, RD, 11.9, 1.2, 'z+', .36, .3, .2); L.pop()


# ---- her rigging ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def rigging(out, MD):
    R = P('Rigging'); out.append(R); zf, za = 5.4, -37.3
    for s in S2:                                                                     # the long aerials from yard to yard, held open by little hoops
        a, b = Vector((s*3.9, 36.6, zf)), Vector((s*4.7, 29.1, za)); d = b-a; f = lambda t, o=Vector(): tuple(a+d*t+Vector((0, -.3*4*t*(1-t), 0))+o); u = Vector((1, 0, 0)); N = 8; w = .3
        for e, g in ((-1, -1), (1, -1), (1, 1), (-1, 1)): R.tube([f(t, Vector((e*w*.4, g*w*.55, 0))) for t in [lerp(.05, .95, i/20) for i in range(21)]], .009, 4, 'rail')
        for i in range(N): R.tube([f(lerp(.06, .94, i/(N-1)), Vector((e*w*.66, g*w, 0))) for e, g in ((-1, -.7), (-.6, -1), (.6, -1), (1, -.7), (1, .7), (.6, 1), (-.6, 1), (-1, .7))], .034, 6, 'grey', closed=True)
        for t0, t1, sg in ((0, .05, 1), (1, .95, 1)): [stay(R, f(t0), f(t1, Vector((e*w*.6, g*w, 0)))) for e, g in ((-1, -1), (1, 1))]
        stay(R, (s*4.3, 36.6, 5.4), (s*3.2, 27.7, 6.7)); stay(R, (s*4.9, 29.1, -37.3), (s*3.3, RD, -26.4)); stay(R, (0, 35.9, -38.8), (s*5.0, MD(5, -60), -60.0)); stay(R, (0, 35.4, -38.7), (s*2.9, 15.6, -44.8))
    stay(R, (0, 36.0, -38.8), (0, MD(0, -58), -58.2)) if False else None
