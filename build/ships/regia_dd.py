"""Steel Currents: Naval Battles. What the Regia Marina's ships carry, each piece in its
own frame: foot at the origin, laid level along +Z (usn.py says how a mounting is drawn).
Shapes off published drawings of the OTO and Breda mountings and photographs of them
aboard; every face is drawn here."""
from common import *


def slab_(p, q, mat='grey', c=.02):
    """A plate of armour between two outlines: [(x, y, z)...] its outer face, [...] its inner."""
    a, b = q; n = len(a); p.add([*a, *b], [tuple(range(n)), tuple(range(2*n-1, n-1, -1))]+[(i, n+i, n+(i+1) % n, (i+1) % n) for i in range(n)], mat)


def barrel(g, x, y, z0, L, r0, r1, bore, n=18, steps=((.0, 1.18), (.3, 1.0)), lip=1.18, mat='grey', z1=None):
    """A gun's tube from z0 out to L: its jacket, its chase, the swell at its muzzle, its bore."""
    Q = [(0, z0)]; T_ = L-z0
    for i, (t, k) in enumerate(steps):
        r = lerp(r0, r1, t); e = steps[i+1][0] if i+1 < len(steps) else .955; r_ = lerp(r0, r1, e)
        Q += [(r*k*.985, z0+T_*t+(.012 if i else 0)), (r*k, z0+T_*t+.03), (r_*k, z0+T_*e)]
    Q += [(r1, L-T_*.045), (r1*lip, L-.1), (r1*lip, L-.018), (r1*lip-.012, L), (bore+.006, L), (bore, L-.01), (bore, L-.5), (0, L-.5)]
    g.lathe(Q[:-3], x, y, 0, 'z', n, mat); g.lathe([(bore+.0005, L-.008), (bore, L-.5), (0, L-.5)], x, y, 0, 'z', max(10, n-4), 'black')


# ---- the 120/50 OTO 1936 twin, in its gunhouse -----------------------------------------------------------
def twin120(b, g):
    ty, tz = 1.42, .2; W, R = 1.4, 2.2
    b.lathe([(0, 0), (1.34, 0), (1.34, .05), (1.27, .08), (1.27, .2), (0, .2)], ax='y', seg=44, mat='grey'); b.bolts(30, 1.3, 0, .05, 0, r=.022)
    SL = .5; zf, zb, zr = 1.82, .42, .2                         # her front, where her sides turn in, where her roof starts to fall
    yl = .86                                                    # her low front's top
    # her plan, port side from aft round forward
    back = [(0, -1.62), (.62, -1.62)]+[(W-.62+.62*math.sin(a), -1.0-.62*math.cos(a)) for a in [pi/2*k/6 for k in range(1, 7)]]+[(W, zb), (1.16, zf)]
    y_at = lambda z: R if z <= zr else lerp(R, yl, (z-zr)/(zf-zr))
    # walls, each with its thickness, chamfered at her roof
    for sg in (1, -1):
        q = [(sg*x, z) for x, z in back[1:]]
        for (x0, z0), (x1, z1) in zip(q, q[1:]):
            cut = [0, 1] if not z0 < zr < z1 else [0, (zr-z0)/(z1-z0), 1]
            for s, t in zip(cut, cut[1:]):
                A, B = (lerp(x0, x1, s), lerp(z0, z1, s)), (lerp(x0, x1, t), lerp(z0, z1, t))
                V = [(A[0], .14, A[1]), (B[0], .14, B[1]), (B[0], y_at(B[1]), B[1]), (A[0], y_at(A[1]), A[1])]; facing(b, V, (sg*(B[1]-A[1]), 0, -sg*(B[0]-A[0])), 'grey')
        # chamfer and roof edge
        e = [(x, y_at(z), z) for x, z in [(sg*x, z) for x, z in back[1:-2]+[(W, zr), (W, zb)]]+[(sg*1.16, zf)]]
        b.tube([(x*.992, y-.02, z*.995) for x, y, z in e], .03, 6, 'grey')
        b.tube([(x, .15, z) for x, z in q], .03, 6, 'grey')
        # the low front, either side of the slot
        facing(b, [(sg*SL, .14, zf), (sg*1.16, .14, zf), (sg*1.16, yl, zf), (sg*SL, yl, zf)], (0, 0, 1), 'grey')
        # the sloping face beside the slot, its bolted edge
        m = lerp(zr, zb, .5)
        facing(b, [(sg*SL, R, zr), (sg*W, R, zr), (sg*W, y_at(zb), zb), (sg*1.16, yl, zf), (sg*SL, yl, zf)], (0, 1, 1), 'grey')
        b.tube([(sg*(SL+.03), R+.012, zr-.55), (sg*(SL+.03), R+.012, zr), (sg*(SL+.03), yl+.012, zf+.012), (sg*(SL+.03), .2, zf+.012)], .024, 6, 'grey')
        for k in range(7): t = (k+.5)/7; b.bolt(sg*(SL+.1), lerp(R, yl, t)+.004, lerp(zr, zf, t)+.004, .018, ax='y')
        # the slot's cheeks
        facing(b, [(sg*SL, R, zr-.5), (sg*SL, R, zr), (sg*SL, yl, zf), (sg*SL, .14, zf), (sg*SL, .14, -.3), (sg*SL, R, -.3)], (-sg, 0, 0), 'grey')
    roof = [(x, z) for x, z in back if z <= zb-.01 or z < 0]; roof = [(x, z) for x, z in back[1:-2]]+[(W, zr)]; rf = roof+[(-x, z) for x, z in reversed(roof)]
    # her roof, with the slot run back into it
    RF = [(W, zr), (SL, zr), (SL, zr-.5), (-SL, zr-.5), (-SL, zr), (-W, zr)]+[(-x, z) for x, z in reversed(back[1:-2])]+[(x, z) for x, z in back[1:-2]]
    facing(b, [(x, R, z) for x, z in RF], (0, 1, 0), 'grey')
    facing(b, [(-.62, .14, -1.62), (.62, .14, -1.62), (.62, R, -1.62), (-.62, R, -1.62)], (0, 0, -1), 'grey'); b.tube([(-.62, R-.02, -1.612), (.62, R-.02, -1.612)], .03, 6, 'grey')
    facing(b, [(-SL, .14, -.3), (SL, .14, -.3), (SL, R, -.3), (-SL, R, -.3)], (0, 0, 1), 'dark'); facing(b, [(-SL, .2, -.3), (SL, .2, -.3), (SL, .2, zf), (-SL, .2, zf)], (0, 1, 0), 'dark')
    facing(b, [(x, .141, z) for x, z in mirror(back[1:])], (0, -1, 0), 'grey')
    # the blast screens before the slot's foot, one each side of the guns' dip
    for q in (-.36, 0, .36): b.side([(zf-.25, .2), (zf+.34, .2), (zf+.3, .5), (zf-.05, .98), (zf-.25, .98)], .045, q, mat='grey', c=.01)
    b.beam((-SL, .62, zf+.02), (SL, .62, zf+.02), .05, .08, 'grey')
    # seams and rivets down her sides, her doors, handrails, the rungs up her quarter
    for sg in (1, -1):
        X = W+.004
        for z in (-.75, .05): b.cube(.014, R-.36, .09, sg*X, (R+.14)/2, z, 'grey'); [b.bolt(sg*(X+.006), .3+.22*k, z+e, .012, ax='x' if sg > 0 else '-x') for k in range(8) for e in (-.03, .03)]
        b.tube([(sg*(W+.01), 1.55, -.6), (sg*(W+.1), 1.55, -.6), (sg*(W+.1), 1.55, .25), (sg*(W+.01), 1.55, .25)], .016, 6, 'rail')
        with b.at(T(sg*1.12, 0, -1.42) @ RY(pi-sg*.62)):
            for k in range(7): b.tube([(-.2, .34+.26*k, 0), (-.2, .34+.26*k, .11), (.2, .34+.26*k, .11), (.2, .34+.26*k, 0)], .012, 5, 'rail')
        b.push(T(sg*.46, .2, -1.622) @ RY(pi)); b.door(0, 0, 0, 'z+', .6, 1.4); b.pop()
        # the layers' ports in the slope, hooded
        for x, t in ((.95, .3),):
            y, z = lerp(R, yl, t), lerp(zr, zf, t); a = math.atan2(R-yl, zf-zr)
            with b.at(T(sg*x, y, z) @ RX(a)): b.box(.3, .1, .26, 0, .05, 0, .02, 'grey'); b.cube(.2, .05, .02, 0, .055, .135, 'glass'); b.box(.36, .03, .36, 0, .115, .03, .008, 'grey')
        b.port(sg*(W+.0), 1.25, .22, 'x+' if sg > 0 else 'x-', .09)
    # on her roof: the captain's hood, a vent, the float on its chocks
    b.box(.5, .2, .42, -.72, R+.1, -.95, .04, 'grey'); b.cube(.34, .07, .02, -.72, R+.12, -.735, 'glass'); b.box(.56, .03, .5, -.72, R+.215, -.93, .01, 'grey')
    b.lathe([(.1, 0), (.1, .14), (.17, .15), (.18, .2), (.12, .26), (0, .27)], .95, R, -1.18, 'y', 14, 'grey')
    for z in (-.95, -.15): b.beam((-.78, R+.16, z), (.78, R+.16, z), .08, .07, 'wood'); [b.beam((q, R, z), (q, R+.16, z), .06, .06, 'grey') for q in (-.7, .7)]
    raft(b, 0, R+.35, -.55, RY(pi/2), 1.4, 2.1, .15)
    for z in (-.95, -.15): b.tube([(-1.02, R+.2, z), (-1.02, R+.5, z), (-.8, R+.55, z)], .012, 4, 'rail'); b.tube([(1.02, R+.2, z), (1.02, R+.5, z), (.8, R+.55, z)], .012, 4, 'rail')
    # the guns in one cradle: the curved shield that closes the slot, the slides, the recuperators over them
    n = 8; A = [D(-38+17.5*k) for k in range(n+1)]; r = .62
    g.add([(sg*(SL-.02), ty+r*math.sin(a), tz+r*math.cos(a)) for a in A for sg in (-1, 1)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n)], 'grey')
    for sg in (-1, 1): g.add([(sg*(SL-.02), ty, tz)]+[(sg*(SL-.02), ty+r*math.sin(a), tz+r*math.cos(a)) for a in A], [tuple(range(n+2)) if sg < 0 else tuple(range(n+2))[::-1]], 'grey')
    for q in (-.255, .255):
        g.lathe([(.2, .56), (.2, 1.02), (.17, 1.06), (.17, 1.22), (.15, 1.25), (.11, 1.25)], q, ty, tz, 'z', 20, 'grey'); g.bolts(8, .185, q, ty, tz+1.06, 'z', r=.013)
        barrel(g, q, ty, tz+.5, tz+4.05, .125, .082, .06, 20, steps=((0, 1.12), (.33, 1.0)), lip=1.2)
        g.cyl(.06, .62, q, ty+.24, tz+.78, 'z', 12, .012, 'grey'); g.cube(.1, .08, .12, q, ty+.16, tz+.95, 'dark')
    g.beam((-.46, ty+.1, tz+.64), (.46, ty+.1, tz+.64), .08, .12, 'grey')
    return ty, tz


# ---- a triple bank of 533 mm tubes -------------------------------------------------------------------------------
def triple533(b, g):
    h, d, r = .62, .71, .3
    b.lathe([(0, 0), (1.0, 0), (1.0, .07), (.86, .09), (.86, .13), (.6, .16), (.6, .24), (0, .24)], ax='y', seg=40, mat='grey'); b.bolts(22, .93, 0, .07, 0, r=.022)
    for z in (-1.0, 0, 1.0):
        b.front([(-1.02, h-.02), (-.95, h-.28), (-.5, .18), (.5, .18), (.95, h-.28), (1.02, h-.02)], .1, z, mat='grey')
        b.tube([(-d-.33, h-.05, z)]+[((i-1)*d+.33*math.cos(a), h+.33*math.sin(a), z) for i in range(3) for a in (D(150), D(120), D(90), D(60), D(30))]+[(d+.33, h-.05, z)], .032, 6, 'grey', sq=(.11, .035))
    for q in (-.62, .62): b.beam((q, .28, -2.4), (q, .28, 2.4), .09, .13, 'grey')
    for z in (-2.3, -1.6, 1.6, 2.3): b.beam((-.98, h-.31, z), (.98, h-.31, z), .07, .08, 'grey')
    for i in range(3):
        x = (i-1)*d
        b.lathe([(0, -3.52), (.1, -3.515), (.2, -3.47), (.265, -3.39), (.29, -3.3), (.33, -3.28), (.33, -3.14), (r, -3.12), (r, -2.1), (.325, -2.09), (.325, -2.0), (r, -1.99), (r, 1.55), (.325, 1.56), (.325, 1.65), (r, 1.66), (r-.004, 2.72), (.32, 2.73), (.32, 2.81), (.276, 2.81), (.272, 2.0), (.27, 1.2), (0, 1.2)], x, h, 0, 'z', 20, 'grey')
        b.lathe([(.268, 1.3), (0, 1.31)], x, h, 0, 'z', 16, 'black')
        # the spoon: the upper half of the tube carried on past her mouth to a point
        n, m = 7, 10; V = []
        for k in range(n+1):
            t = k/n; z = 2.79+1.02*t; w = r*(1-.55*t**2.2)
            for rr in (w, w-.02):
                for j in range(m+1): a = pi*j/m; V.append((x+rr*math.cos(a), h+(r*(1-.1*t*t)-(w-rr))*math.sin(a)+.0, z))
        M = 2*(m+1); F = []
        for k in range(n):
            for j in range(m): F += [(k*M+j, k*M+j+1, (k+1)*M+j+1, (k+1)*M+j), (k*M+m+1+j, (k+1)*M+m+1+j, (k+1)*M+m+2+j, k*M+m+2+j)]
            F += [(k*M, (k+1)*M, (k+1)*M+m+1, k*M+m+1), (k*M+m, k*M+2*m+1, (k+1)*M+2*m+1, (k+1)*M+m)]
        F += [(n*M+j, n*M+j+1, n*M+m+2+j, n*M+m+1+j) for j in range(m)]; b.add(V, F, 'grey')
        for k in range(8): a = 2*pi*k/8+.2; b.cube(.05, .05, .11, x+.325*math.cos(a), h+.325*math.sin(a), -3.21, 'dark')
        b.handwheel(.13, x, h, -3.58, ax='z', mat='dark', knob=False); b.box(.1, .12, .2, x, h+.33, -3.05, .015, 'dark')
        b.lathe([(0, -1.9), (.07, -1.88), (.1, -1.82), (.1, -1.18), (.07, -1.12), (0, -1.1)], x, h+.4, 0, 'z', 14, 'grey'); b.tube([(x, h+.4, -1.9), (x, h+.42, -2.1), (x, h+.3, -2.4)], .03, 6, 'dark')
        for z in (-1.7, -1.3): b.cube(.2, .1, .05, x, h+.32, z, 'grey')
        b.box(.16, .08, .24, x, h+.32, .5, .012, 'grey'); b.lathe([(.08, 0), (.08, .05), (.05, .07), (.05, .2), (.09, .22), (.09, .25), (0, .26)], x, h+.29, -2.72, 'y', 12, 'grey'); b.cyl(.04, .1, x+.14, h+.3, 2.2, 'y', 8, .006, 'dark')
    b.cyl(.03, 1.9, 0, h+.42, .5, 'x', 8, .004, 'dark')
    # the trainer's and the layer's stand over her middle: its plate, seat, sight and wheels, a splinter screen before them
    top = h+.38; b.cube(1.5, .03, .95, 0, top, -.45, 'dark'); [b.beam((q, h+.2, -.45), (q, top, -.45), .05, .8, 'grey') for q in (-.36, .36)]
    for q in (-.42, .42):
        b.lathe([(.13, 0), (.13, .04), (.07, .07), (.065, .5), (.1, .53), (.1, .62), (0, .63)], q, top, -.15, 'y', 14, 'grey'); b.handwheel(.16, q, top+.5, -.32, ax='z', mat='dark', knob=False); b.box(.2, .16, .22, q, top+.7, -.12, .025, 'grey'); b.cyl(.03, .3, q, top+.84, -.08, 'z', 10, .005, 'dark')
        b.rod((q, top, -.7), (q, top+.36, -.7), .03, 8, 'grey'); b.box(.32, .05, .3, q, top+.39, -.7, .018, 'canvas'); b.box(.3, .24, .045, q, top+.58, -.86, .018, 'canvas')
    b.wall([(.82, -.55), (.82, .12), (-.82, .12), (-.82, -.55)], top, top+.6, .02, 'grey')
    return h, 0.0


# ---- the 20/65 Breda twin, one barrel over and beside the other ---------------------------------------------------------
def breda20(b, g):
    ty, tz = 1.38, 0.0
    b.lathe([(.5, 0), (.5, .04), (.42, .07), (.3, .1), (.24, .45), (.2, .8), (.27, .86), (.27, .94), (0, .94)], ax='y', seg=24, mat='grey'); b.bolts(10, .46, 0, .04, 0, r=.018)
    for q in (-1, 1): b.side([(-.16, .9), (.16, .9), (.09, ty+.08), (-.09, ty+.08)], .05, q*.3, mat='grey', c=.01); b.lathe([(.07, -.05), (.07, .05), (0, .05)], q*.33, ty, 0, 'x', 12, 'dark')
    b.beam((-.3, .93, 0), (.3, .93, 0), .1, .24, 'grey')
    # the layer's seat on its arm, the foot rest, the training wheel, the loader's step
    b.tube([(.1, .82, -.16), (.18, .7, -.5), (.18, .7, -.82)], .035, 8, 'grey'); b.box(.36, .06, .34, .18, .76, -.86, .02, 'canvas'); b.box(.34, .26, .05, .18, .94, -1.04, .02, 'canvas'); b.tube([(.1, .4, -.2), (.15, .22, -.5), (-.15, .22, -.5), (-.1, .4, -.2)], .02, 6, 'grey')
    b.handwheel(.15, .44, 1.08, -.18, ax='x', mat='dark', knob=False); b.box(.12, .14, .14, .36, 1.08, -.12, .015, 'dark')
    # two small shields, as they are drawn on her: one before the layer, one before the loader
    for q in (-1, 1): b.plate([(-.24, -.3), (.24, -.3), (.24, .2), (.14, .36), (-.14, .36), (-.24, .2)], .016, m=T(q*.52, ty+.12, .36) @ RX(-.22), mat='grey'); b.beam((q*.3, ty-.12, .1), (q*.5, ty-.05, .34), .035, .035, 'grey')
    for q, dy in ((-.11, .0), (.11, .07)):
        g.box(.13, .19, .82, q, ty+dy, -.16, .02, 'gun'); g.lathe([(.05, .22), (.055, .26), (.055, .62), (.036, .66), (.03, .9), (.022, 1.66), (.034, 1.68), (.034, 1.84), (.02, 1.85), (.011, 1.85), (.011, 1.7), (0, 1.7)], q, ty+dy, 0, 'z', 14, 'gun')
        for k in range(5): g.lathe([(.06, 0), (.06, .02), (.05, .02)], q, ty+dy, .3+.065*k, 'z', 12, 'gun')
        g.box(.4, .045, .22, q+(.26 if q > 0 else -.26), ty+dy+.02, -.1, .008, 'dark'); g.box(.09, .13, .16, q, ty+dy-.01, -.62, .015, 'dark')
    g.cyl(.045, .56, 0, ty, 0, 'x', 12, .006, 'grey'); g.beam((0, ty+.16, -.3), (0, ty+.34, -.3), .03, .05, 'grey'); g.ring(.11, .007, 0, ty+.4, .1, 'z', 20, 5, 'dark'); g.ring(.055, .006, 0, ty+.4, .1, 'z', 14, 5, 'dark'); g.beam((-.11, ty+.4, .1), (.11, ty+.4, .1), .008, .008, 'dark'); g.beam((0, ty+.29, .1), (0, ty+.51, .1), .008, .008, 'dark'); g.beam((0, ty+.3, -.3), (0, ty+.3, .1), .02, .02, 'grey')
    return ty, tz


# ---- the 13.2 mm Breda twin --------------------------------------------------------------------------------------------
def breda13(b, g):
    ty, tz = 1.3, 0.0
    b.lathe([(.38, 0), (.38, .035), (.3, .06), (.17, .1), (.13, .9), (.19, .95), (.19, 1.02), (0, 1.02)], ax='y', seg=20, mat='grey'); b.bolts(8, .34, 0, .035, 0, r=.016)
    for q in (-1, 1): b.side([(-.11, .98), (.11, .98), (.07, ty+.06), (-.07, ty+.06)], .04, q*.24, mat='grey', c=.008)
    b.beam((-.25, 1.0, 0), (.25, 1.0, 0), .08, .18, 'grey')
    b.tube([(-.12, .98, -.1), (-.2, .92, -.5), (.2, .92, -.5), (.12, .98, -.1)], .02, 6, 'grey')
    for q in (-.1, .1):
        g.box(.09, .14, .66, q, ty, -.2, .015, 'gun'); g.lathe([(.034, .1), (.04, .14), (.04, .74), (.03, .78), (.019, .82), (.017, 1.16), (.026, 1.18), (.026, 1.28), (.008, 1.28), (.008, 1.15), (0, 1.15)], q, ty, 0, 'z', 12, 'gun')
        for k in range(7): g.lathe([(.046, 0), (.046, .016), (.038, .016)], q, ty, .18+.075*k, 'z', 10, 'gun')
        g.tube([(q, ty+.06, -.08), (q, ty+.2, -.11), (q, ty+.33, -.17)], .03, 6, 'dark', sq=(.05, .12)); g.tube([(q, ty-.02, -.53), (q, ty-.07, -.66)], .022, 6, 'dark')
    g.cyl(.04, .46, 0, ty, 0, 'x', 10, .005, 'grey'); g.ring(.09, .006, 0, ty+.27, .2, 'z', 18, 5, 'dark'); g.beam((0, ty+.05, .2), (0, ty+.36, .2), .01, .01, 'dark'); g.beam((-.09, ty+.27, .2), (.09, ty+.27, .2), .008, .008, 'dark')
    return ty, tz


KINDS = {'t120i': (twin120, 2), 'tt3i': (triple533, 3), 'aa20d': (breda20, 2), 'mg13i': (breda13, 2)}


# ---- Italian fittings ------------------------------------------------------------------------------------------------------
def raft(p, x, y, z, m=Matrix.Identity(4), w=1.4, l=2.1, r=.15):
    """A life raft of the square pattern: a round float bent to a frame, its net of slats, its lashings. Lies flat, its length along z, before m turns it."""
    with p.at(T(x, y, z) @ m):
        o = rrect(-w/2+r, -l/2+r, w/2-r, l/2-r, .3, 5); p.tube([(a, 0, b) for a, b in o], r, 12, 'canvas', closed=True)
        for k in range(7): q = lerp(-l/2+.34, l/2-.34, k/6); p.beam((-w/2+r, -.03, q), (w/2-r, -.03, q), .07, .025, 'wood')
        for q in (-w*.2, w*.2): p.beam((q, -.05, -l/2+r), (q, -.05, l/2-r), .05, .03, 'wood')
        for sg in (1, -1):
            for q in (-l*.28, 0, l*.28): p.lathe([(r+.012, -.045), (r+.012, .045)], sg*(w/2-r), 0, q, 'z', 12, 'grey')
            p.lathe([(r+.012, -.045), (r+.012, .045)], 0, 0, sg*(l/2-r), 'x', 12, 'grey')
        u = rrect(-w/2-.02, -l/2-.02, w/2+.02, l/2+.02, .42, 5); p.tube([(a, -.02+.03*math.sin(i*1.9), b) for i, (a, b) in enumerate(u)], .014, 4, 'rail', closed=True)


def coil(p, x, y, z, yaw=0, s=1.0):
    """Hawsers flaked on a stowage reel: the humped pairs on her decks."""
    with p.at(T(x, y, z) @ RY(yaw)):
        for q in (-.34*s, .34*s):
            p.lathe([(.4*s, -.24*s), (.42*s, -.2*s), (.42*s, .2*s), (.4*s, .24*s)], q*0, .12, q*1.5, 'z', 18, 'canvas', 0, pi); [p.lathe([(.47*s, k*.24*s-.018), (.47*s, k*.24*s+.018), (.05, k*.24*s+.018), (.05, k*.24*s-.018)], 0, .12, q*1.5, 'z', 18, 'grey', 0, pi) for k in (-1.05, 1.05)]
        p.cube(.98*s, .1, 1.5*s, 0, .05, 0, 'grey')


def yard_e(p, v, z, hy, r=.05):
    """A signal yard with the two-armed wireless spreaders at its ends."""
    p.tube([(-hy, v, z), (hy, v, z)], r, 9, 'grey')
    for q in (-1, 1):
        p.beam((q*hy, v-.36, z), (q*hy, v+.3, z), .05, .05, 'grey'); [p.tube([(q*hy, v+o, z), (q*(hy+.5), v+o+(.02 if o > 0 else -.02), z)], .03, 6, 'grey') for o in (-.33, .27)]
        for t in (.35, .6, .85): p.lathe([(0, -.24), (.03, -.2), (.018, -.16), (.03, -.12), (.018, -.08), (.03, -.04), (0, 0)], q*hy*t, v-.05, z, 'y', 8, 'dark')


def windows(p, a, b, y0, y1, n, gap=.14, sides=(1, -1), visor=True):
    """A row of wheelhouse windows let into a wall from a to b (port side, aft to forward): frames, glass set back, mullions' bolts, a visor over them."""
    L_ = math.hypot(b[0]-a[0], b[1]-a[1]); w = (L_-gap)/n-gap
    for sg in sides:
        for k in range(n):
            x, z, t = wallspot(a, b, ((k+.5)*(w+gap)+gap/2)/L_)
            with p.at(T(sg*x, (y0+y1)/2, z) @ RY(sg*t)):
                h = y1-y0; o = rrect(-w/2, -h/2, w/2, h/2, .05, 3); u = rrect(-w/2-.045, -h/2-.045, w/2+.045, h/2+.045, .08, 3); m = len(o)
                p.add([(*q, .05) for q in u]+[(*q, .05) for q in o]+[(*q, .0) for q in u]+[(*q, .006) for q in o], [f for i in range(m) for j in ((i+1) % m,) for f in ((i, j, m+j, m+i), (2*m+i, 2*m+j, j, i), (m+i, m+j, 3*m+j, 3*m+i))], 'grey'); p.add([(*q, .008) for q in o], [tuple(range(m))], 'glass')
                p.beam((-w*.3, h/2-.03, .03), (-w*.05, h*.05, .03), .02, .02, 'dark')
        if visor:
            x0, z0, t = wallspot(a, b, .5)
            with p.at(T(sg*x0, y1+.12, z0) @ RY(sg*t)): p.box(L_*.985, .03, .3, 0, .04, .15, .008, 'grey', RX(.16)); [p.side([(0, -.02), (.26, .0), (0, -.16)], .025, -L_*.45+L_*.9*j/max(1, n), mat='grey') for j in range(n+1)]


def rf_house(p, x, v, z, w, h, l, glass=1.0, n=5):
    """A rangefinder and fire-control cabin: canted front roof, its instrument's ears either side, sights, a door."""
    o = [(w/2, -l/2), (w/2, l/2-.06), (w/2-.1, l/2), ]; q = [(x+a, z+b) for a, b in mirror([(w/2-.06, -l/2), (w/2, -l/2+.06), (w/2, l/2-.25), (w/2-.18, l/2)])]
    p.prism(q, v, v+h, 'grey', bottom=False, top=False); f = lambda a, b: v+h+.07*max(0, 1-((a-x)/(w/2))**2); p.prism(outset(q, .05, True), lambda a, b: f(a, b)-.03, lambda a, b: f(a, b)+.03, 'grey')
    for sg in (1, -1):
        p.lathe([(.16, 0), (.16, .2), (.2, .22), (.2, .4), (.17, .43), (0, .43)], x+sg*(w/2-.01), v+h*.72, z+l*.12, 'x' if sg > 0 else '-x', 18, 'grey'); p.cube(.03, .12, .16, x+sg*(w/2+.43), v+h*.72, z+l*.12, 'glass')
        p.lathe([(.3, 0), (.3, .04), (.26, .06), (0, .06)], x+sg*w/2, v+h*.4, z-l*.1, 'x' if sg > 0 else '-x', 22, 'grey')
    p.box(.34, .2, .22, x-w*.22, v+h+.12, z+l*.28, .03, 'grey'); p.cube(.24, .08, .02, x-w*.22, v+h+.13, z+l*.28+.112, 'glass'); p.box(w*.5, .16, .05, x, v+h*.74, z+l/2+.01, .01, 'grey'); p.cube(w*.42, .08, .02, x, v+h*.74, z+l/2+.035, 'glass')
    p.push(T(x, v+.06, z-l/2) @ RY(pi)); p.door(0, 0, 0, 'z+', .62, 1.5); p.pop()


def dc_thrower(p, x, y, z, sg):
    """A depth charge thrower of the Italian pattern, its charge in the cup, and the davit that loads it."""
    with p.at(T(x, y, z) @ RY(sg*pi/2)):
        p.lathe([(.42, 0), (.42, .05), (.3, .09), (.26, .24), (0, .24)], ax='y', seg=20, mat='grey'); p.tube([(0, .1, -.16), (0, .95, .32)], .12, 14, 'grey'); p.tube([(0, .9, .3), (0, 1.0, .36)], .16, 14, 'grey')
        with p.at(T(0, 1.2, .48) @ RX(.5)): p.cyl(.23, .66, 0, 0, 0, 'x', 20, .02, 'dark'); [p.lathe([(.24, -.02), (.24, .02)], q, 0, 0, 'x', 20, 'dark') for q in (-.2, .2)]
        for q in (-.24, .24): p.beam((q, .05, -.4), (q*.6, .5, .0), .05, .05, 'grey')


def dc_stand(p, x, y, z, yaw=0):
    """Two ready charges one over the other in their frame."""
    with p.at(T(x, y, z) @ RY(yaw)):
        for a in (-.42, .42):
            for c in (-.34, .34): p.beam((a, 0, c), (a, 1.55, c), .05, .05, 'grey')
        for v in (.12, .82, 1.53): [p.beam((-.42, v, c), (.42, v, c), .045, .045, 'grey') for c in (-.34, .34)]; [p.beam((a, v, -.34), (a, v, .34), .045, .045, 'grey') for a in (-.42, .42)]
        for v in (.4, 1.1): p.cyl(.25, .74, 0, v, 0, 'x', 22, .025, 'dark'); [p.lathe([(.258, -.02), (.258, .02)], q, v, 0, 'x', 22, 'dark') for q in (-.24, 0, .24)]
