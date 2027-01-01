"""The Sovetsky Soyuz's own guns and directors: her 406 mm triple, her 152 mm and 100 mm twins, the 37 mm quadruple
in its round house with a slanting roof; her main directors with a rangefinder before and another behind, her square
directors, her drums. None of it was finished for her: how each looks and how big it is was worked out off three
pictures of a model of her, and every face is drawn new. Foot at the origin, laid along +Z; outer shapes for a game."""
from soviet_big import *
from soviet_big import face_, plate_frames, rung_row, peep, hood_, twin_house
from soviet import facet, on_plate, side_, rivets_


def soft(p, w, h, d, x, y, z, r=.2, mat='grey', seg=4):
    """A box with every edge well rounded."""
    R = []
    for t in [pi/2*i/3 for i in range(4)]+[pi/2+pi/2*i/3 for i in range(4)]:
        up = t > pi/2+1e-6 or abs(t-pi/2) < 1e-6 and len(R) > 3; k = r*(1-math.sin(t)); v = (-h/2+r*(1-math.cos(t))) if not up else (h/2-r*(1+math.cos(t))); R.append([(x+a, y+v, z+c) for a, c in rrect(-w/2+k, -d/2+k, w/2-k, d/2-k, max(.02, r-k*.5), seg)])
    p.loft(R, mat)


def canvas(b, Q, x, w, L, back, roof, gun, r0, N=22, m=12):
    """The canvas over a gun's slot: up her face, over its edge and back along her roof in one soft fold, creased across, gathered in to the gun."""
    rows = []
    for j in range(N+1):
        t = j/N; l = t*(L+back); s = math.sin(pi*t)**.45 if 0 < t < 1 else 0; R_ = []
        for i in range(m+1):
            k = 2*i/m-1; puff = (.34*s*(1-abs(k)**2.6)**.8)*(1+.07*math.cos(23*t+1.5*k)); u = x+k*(w-.0)*(1-.05*s)
            if l <= L: q = Vector(Q(u, l, .03+puff))
            else: a = Q(u, L, .03); q = Vector((u, a[1]+roof*(l-L)+.03+puff*.8, a[2]-(l-L)))
            R_.append(tuple(q))
        rows.append(R_)
    b.add([p for q in rows for p in q], [(j*(m+1)+i, j*(m+1)+i+1, (j+1)*(m+1)+i+1, (j+1)*(m+1)+i) for j in range(N) for i in range(m)], 'dark')
    e = [q[0] for q in rows], [q[-1] for q in rows]; [b.tube([(a+q*.02, v, c) for a, v, c in k], .045, 6, 'grey') for q, k in zip((-1, 1), e)]; b.tube([(a, v+.01, c) for a, v, c in rows[-1]], .045, 6, 'grey')


def turret406(b, g):
    """A long house of flat plates on a foot that falls a little aft, its narrow roof rising to its back, its sides leaning far out; three
    slots cut out of the meeting of face and roof, a rangefinder's armoured arm high on either flank."""
    ty, tz = 2.02, .9; GX = (-2.67, 0, 2.67)
    F, H, hi = plates(b, [(4.0, .78, 7.5), (5.95, .2, 1.6), (6.45, .05, -3.2), (6.2, .22, -6.3), (3.9, .4, -9.25), (1.4, .45, -9.6)], [(3.5, 3.35, 5.75), (3.72, 3.75, .5), (3.85, 4.1, -3.9), (3.9, 4.28, -6.6), (3.55, 4.42, -9.0), (1.3, 4.45, -9.3)], (0, 2, -2), .05, .14)
    b.add([(q*v.x, v.y, v.z) for q in (1, -1) for v in F], [(i, i+1, 6+i+1, 6+i) for i in range(5)], 'grey'); b.add([(q*v.x, v.y, v.z) for q in (1, -1) for v in F], [(i, i+1, 6+i+1, 6+i)[::-1] for i in range(5)], 'grey')
    b.lathe([(6.2, -.62), (6.2, .18), (6.05, .3), (5.5, .5), (0, .5)], ax='y', seg=84, mat='grey'); b.ring(6.22, .035, 0, .0, 0, 'y', 84, 5, 'grey')
    Q, LF = face_(F, H)
    for x in GX: canvas(b, Q, x, .74, LF, 1.9, .105, None, .5)
    for x in (-1.33, 1.33): b.beam(Q(x, .12, .03), Q(x, LF-.05, .03), .3, .05, 'grey'); [b.tube([Q(x-.16, v, 0), Q(x-.16, v, .15), Q(x+.16, v, .15), Q(x+.16, v, 0)], .018, 4, 'rail') for v in [.4+.36*k for k in range(7)]]
    for v in (.12, LF-.06): [rivets_(b, Q(x-.45, v, .0), Q(x+.45, v, .0), 5, 'z', .028) for x in (-1.33, 1.33)]
    for q in (-1, 1):
        at = plate_frames(F, H, q); sv = lambda v: (q*v.x, v.y, v.z)
        for i, n in ((0, 20), (1, 16), (2, 10), (3, 12)): o = Vector((.016, 0, 0)); [rivets_(b, sv(F[i].lerp(H[i], t)+o), sv(F[i+1].lerp(H[i+1], t)+o), n, 'x' if q > 0 else '-x', .028) for t in (.05, .95)]
        for i, U in ((0, (.34, .7)), (1, (.5,)), (2, (.5,))): [b.tube([at(i, u, .02, .004), at(i, u, .985, .004)], .018, 4, 'grey') for u in U]
        rung_row(b, at, 2, .82, .06, .95, .07, 11); rung_row(b, at, 0, .17, .08, .92, .045, 9)
        # the layer's port under its brow, a little box on her side
        c = Vector(at(0, .93, .52)); n_ = (Vector(at(0, .93, .52, 1))-c)
        with b.at(T(*c) @ RY(math.atan2(n_.x, n_.z)) @ RX(-math.asin(max(-1, min(1, n_.y))))): b.box(.5, .95, .34, 0, 0, .1, .07, 'grey'); b.cube(.3, .34, .03, 0, .16, .28, 'glass'); b.box(.62, .08, .46, 0, .52, .16, .02, 'grey')
        b.tube([at(1, .1, .72), at(1, .1, .72, .12), at(1, .5, .72, .12), at(1, .9, .72, .12), at(1, .9, .72)], .02, 5, 'rail')
        # her rangefinder's arm: a block of armour high on her flank, its window boxed in between two cheeks
        y, z = 3.72, -6.0; b.box(3.2, 1.45, 1.55, q*5.15, y, z-.35, .07, 'grey'); b.box(.42, 1.4, .8, q*6.5, y, z+.8, .05, 'grey'); b.box(2.1, .2, .95, q*5.5, y+.61, z+.8, .05, 'grey'); b.box(2.1, .2, .95, q*5.5, y-.6, z+.8, .05, 'grey'); b.cube(2.0, 1.05, .05, q*5.35, y, z+.5, 'dark'); b.lathe([(.42, 0), (.42, .22), (.34, .26), (.34, .2), (0, .2)], q*5.75, y, z+.5, 'z', 24, 'grey'); b.cyl(.33, .02, q*5.75, y, z+.72, 'z', 22, .004, 'glass'); b.bolts(10, .52, q*6.76, y, z-.3, 'x' if q > 0 else '-x', r=.024)
        hood_(b, q*2.95, 3.98, 1.2, .42, .9)
        for x, z_ in ((2.5, -2.6), (1.5, -6.6)): v = lerp(3.85, 4.45, (1.0-z_)/10); b.box(.95, .12, .95, q*x, v+.1, z_, .035, 'grey'); b.handwheel(.17, q*x, v+.2, z_, ax='y', mat='dark', knob=False); b.cyl(.03, .62, q*x, v+.17, z_-.48, 'x', 8, .006, 'dark')
        for x, z_ in ((3.0, -4.6), (2.6, -8.2)): v = lerp(3.85, 4.45, (1.0-z_)/10); b.lathe([(.22, 0), (.22, .22), (.33, .26), (.33, .4), (.22, .5), (0, .53)], q*x, v, z_, 'y', 18, 'grey')
        b.push(T(q*2.7, .55, -9.42) @ RY(q*(pi-.14))); b.door(0, 0, .05, 'z+', .75, 1.7); b.pop()
    for z_, w in ((2.9, 3.35), (-.4, 3.5), (-3.9, 3.6), (-7.2, 3.6)):
        v = lerp(3.5, 4.47, (4.6-z_)/13.6)+.045; b.box(2*w, .03, .28, 0, v, z_, .008, 'grey', RX(.06)) if z_ < 2 else None
        [rivets_(b, (-w+.12, v+.02-e*.06, z_+e), (w-.12, v+.02-e*.06, z_+e), 21, 'y', .026) for e in (-.09, .09)] if z_ < 2 else None
    b.lathe([(.42, 0), (.42, .1), (.3, .16), (.14, .2), (.14, .3), (0, .32)], 0, 3.78, .6, 'y', 22, 'grey'); b.box(1.5, .42, 1.2, 0, 4.62, -7.9, .07, 'grey'); b.cube(.9, .18, .03, 0, 4.66, -7.29, 'glass'); b.cube(1.1, .05, .22, 0, 4.84, -7.22, 'grey')
    for x in GX:
        # a sleeve broad at her face, a collar, two more steps, a muzzle blackened
        g.lathe([(0, 2.2), (.78, 2.2), (.78, 5.3), (.72, 6.6), (.66, 8.9), (.66, 9.02), (.6, 9.06), (.53, 9.2), (.5, 12.7), (.46, 12.8), (.42, 15.4), (.38, 17.2)], x, ty, tz, 'z', 30, 'grey'); g.lathe([(.38, 17.2), (.355, 18.3), (.355, 18.55), (.39, 18.7), (.39, 19.05), (.37, 19.1), (.215, 19.1), (.205, 18.8), (.205, 17.6), (0, 17.6)], x, ty, tz, 'z', 30, 'dark')
        [g.ring(r_+.006, .028, x, ty, tz+z_, 'z', 30, 5, 'grey') for z_, r_ in ((8.95, .66), (12.72, .49), (6.6, .72))]; g.lathe([(.86, 3.2), (.95, 4.0), (.92, 4.9), (.82, 5.5), (.77, 5.75)], x, ty, tz, 'z', 26, 'dark')
    return ty, tz


def twin152(b, g): return twin_house(b, g, [(1.75, .05, 2.95), (2.5, .05, 1.2), (2.6, .05, -2.2), (2.35, .7, -4.75)], [(1.62, 2.4, 1.95), (2.0, 2.52, .95), (2.1, 2.52, -2.2), (1.95, 2.46, -4.6)], 1.62, 1.1, .68, 2.72, .4, (.2, 7.1), .36, None)
def twin100(b, g): return twin_house(b, g, [(1.35, .05, 2.1), (2.0, .05, 1.2), (2.05, .05, -1.8), (1.7, .45, -3.05)], [(1.3, 2.28, 1.35), (1.75, 2.38, .8), (1.8, 2.38, -1.8), (1.6, 2.33, -2.95)], 1.5, .4, .54, 2.0, .36, (.135, 5.0), .32, None)


def quad37r(b, g):
    """A drum of plate with its roof cut away on a slant before the guns, a slot down the middle for them and their magazines."""
    ty, tz = 1.12, .35; R, H_, z0, zf = 1.55, 2.12, .05, 1.46; n = 15; pf = lambda z: H_ if z <= z0 else lerp(H_, .34, (z-z0)/(zf-z0)); S_ = .44
    b.lathe([(0, -.05), (2.12, -.05), (2.12, .1), (2.04, .16), (1.72, .16), (1.72, .26), (0, .26)], ax='y', seg=56, mat='grey'); b.bolts(30, 1.9, 0, .16, 0, r=.018)
    b.tube([(2.06*math.sin(a), .78, 2.06*math.cos(a)) for a in [2*pi*i/48 for i in range(48)]], .024, 5, 'rail', closed=True); [b.rod((2.06*math.sin(a), .12, 2.06*math.cos(a)), (2.06*math.sin(a), .78, 2.06*math.cos(a)), .018, 5, 'rail') for a in [2*pi*(i+.5)/12 for i in range(12)]]
    for q in (-1, 1):
        # its wall: from the slot round to the back, each head cut by the slant
        A = [lerp(math.asin(S_/R), pi, i/30) for i in range(31)]; V = [(q*R*math.sin(a), y, R*math.cos(a)) for a in A for y in (.2, pf(R*math.cos(a)))]; F = [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(30)]; b.add(V, F if q > 0 else [f[::-1] for f in F], 'grey'); b.tube([V[2*i+1] for i in range(31)], .03, 5, 'grey')
        X = [lerp(S_, R*.999, i/8) for i in range(9)]; row = lambda x: [(q*x, pf(z), z) for z in sorted([math.sqrt(R*R-x*x), z0 if math.sqrt(R*R-x*x) > z0 else 0, -math.sqrt(R*R-x*x)], reverse=True)]
        V = [p for x in X for p in row(x)]; F = [(3*i+k, 3*(i+1)+k, 3*(i+1)+k+1, 3*i+k+1) for i in range(8) for k in (0, 1)]; b.add(V, F if q > 0 else [f[::-1] for f in F], 'grey')
        zz = math.sqrt(R*R-S_*S_); V = [(q*S_, y, z) for z, y in ((zz, .2), (zz, pf(zz)), (z0, H_), (-.75, H_), (-.75, .2))]; b.add(V, [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], 'dark'); b.tube([V[1], V[2], V[3]], .03, 5, 'grey')
        with b.at(T(q*.98, pf(.72)+.02, .72) @ RX(math.atan2(H_-.34, zf-z0))): b.box(.42, .4, .2, 0, .02, .0, .04, 'grey'); b.cube(.26, .2, .03, 0, .04, .1, 'glass'); b.lathe([(.16, 0), (.16, .12), (0, .15)], 0, -.34, .05, 'z', 14, 'grey')
        b.box(.5, .08, .6, q*.95, H_+.03, -.5, .02, 'grey'); b.push(RY(q*1.75)); b.rungs(0, .4, H_, R, 'z+', .34, .32, .1); b.pop(); b.push(RY(q*2.6)); b.door(0, .32, R-.03, 'z+', .5, 1.3); b.pop()
        for y in (-.15, .15): g.lathe([(0, .2), (.075, .2), (.085, .25), (.085, 1.25), (.07, 1.32), (.04, 1.34), (.032, 1.9), (.032, 2.1), (.054, 2.16), (.06, 2.32), (.044, 2.34), (.022, 2.34), (.02, 2.2), (0, 2.2)], q*.2, ty+y, tz, 'z', 14, 'gun'); g.box(.18, .22, 1.0, q*.2, ty+y, tz-.3, .03, 'gun')
    b.add([(x, H_, z) for x, z in ((-S_, -.75), (S_, -.75), (S_, -math.sqrt(R*R-S_*S_)), (0, -R), (-S_, -math.sqrt(R*R-S_*S_)))], [(0, 1, 2, 3, 4)], 'grey'); b.add([(-S_, .2, -.75), (S_, .2, -.75), (S_, H_, -.75), (-S_, H_, -.75)], [(0, 1, 2, 3)], 'dark'); b.lathe([(.2, 0), (.2, .12), (0, .15)], .0, H_, -1.1, 'y', 14, 'grey')
    c = [(.3*math.cos(a), .3*math.sin(a)) for a in [2*pi*i/20 for i in range(20)]]; [g.lathe([(0, -.05), (.52, -.05), (.52, .05), (0, .05)], e, ty+.2, tz-.42, 'x', 26, 'rust' if False else 'dark') for e in (-.33, -.05, .2)]; g.box(.78, .5, .14, 0, ty, tz+.12, .03, 'grey')
    return ty, tz


# ---- her directors --------------------------------------------------------------------------------------------------------------------------
def eye(p, q, x, y, z, r, l, root=True, out=.55):
    """A rangefinder's tube standing out of a box: the web at its root, its turned end with the window's square hood before it."""
    d = 'x' if q > 0 else '-x'; p.lathe([(r*1.06, 0), (r*1.06, .12), (r, .16), (r*.96, l-r*1.2), (r*1.05, l-r*1.15), (r*1.08, l-r*.9)], q*x, y, z, d, 26, 'grey'); p.lathe([(r*1.1*math.cos(a), r*1.1*math.sin(a)) for a in [lerp(-.2, pi/2, i/7) for i in range(8)]], q*(x+l-r*1.1), y, z, d, 24, 'grey')
    X = q*(x+l-r*1.0); p.box(r*1.6, r*1.55, r*1.9, X, y, z+r*1.25, .04, 'grey'); p.cube(r*1.15, r*1.1, .03, X, y, z+r*2.21, 'glass'); p.ring(r*1.02, .018, q*(x+l-r*2.3), y, z, 'x', 26, 5, 'grey')
    if root:
        for s in (1, -1): p.add([(q*(x+u), y+s*v, z+e*.03) for e in (-1, 1) for u, v in ((-.05, r*.8), (-.05, r*1.9), (.75, r*.85))], [(0, 1, 2), (5, 4, 3), (1, 4, 5, 2)] if s*q > 0 else [(2, 1, 0), (3, 4, 5), (2, 5, 4, 1)], 'grey')


def kdp(p, x, y, z, yaw=0.0):
    """A main director: a broad low box across her front with one rangefinder in it, the house behind it and higher with the other, three
    windows in the slope between, a cupola over that and its officer's round cap with a glass beside it."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(1.95, 0), (1.95, .14), (1.75, .2), (1.3, .24), (1.3, 1.1), (0, 1.1)], ax='y', seg=48, mat='grey'); p.bolts(30, 1.6, 0, .22, 0, r=.022)
        soft(p, 4.6, 2.0, 1.6, 0, 2.15, 1.2, .32); soft(p, 3.6, 2.7, 3.6, 0, 2.45, -.95, .18)                # the front box; the house behind
        for q in (-1, 1): soft(p, .75, 1.75, 2.15, q*2.05, 3.55, -1.3, .26); eye(p, q, 2.28, 2.3, 1.35, .42, 3.15); eye(p, q, 2.4, 3.78, -1.3, .4, 2.35)
        # the slope before her layers, its windows; the cupola
        a, b = (3.1, 1.6), (3.92, .68); V = [(s*w, v, c) for s in (-1, 1) for w, (v, c) in ((1.72, a), (1.5, b))]; p.add(V, [(0, 2, 3, 1)], 'grey'); [p.add([(s*1.72, *a), (s*1.5, *b), (s*1.5, 3.8, .2), (s*1.79, 3.0, .2)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey') for s in (-1, 1)]; p.add([(-1.5, *b), (1.5, *b), (1.5, 3.94, -.3), (-1.5, 3.94, -.3)], [(0, 1, 2, 3)], 'grey'); t = math.atan2(a[1]-b[1], b[0]-a[0])
        for u, w in ((-.98, .34), (-.45, .44), (.3, .44), (1.0, .34)):
            with p.at(T(u, (a[0]+b[0])/2, (a[1]+b[1])/2) @ RX(-t)): p.box(w+.12, .86, .07, 0, 0, .02, .02, 'grey'); p.cube(w, .7, .03, 0, 0, .065, 'glass'); p.cube(.05, 1.0, .1, w/2+.1, 0, .05, 'grey')
        o = [(.62, .75), (1.3, .3), (1.4, -1.0), (.7, -1.5)]; r_ = lambda k, v: [(s*a*k, v, -.05+(c+.05)*k) for s, h in ((1, o), (-1, o[::-1])) for a, c in h]; p.loft([r_(1.04, 3.78), r_(1, 3.9), r_(.9, 4.5), r_(.8, 4.6)], 'grey'); f = r_(.95, 4.22); k = len(f)
        for i in (0, 1, 5, 6, 7):
            a_, c_ = f[i], f[(i+1) % k]; yw = math.atan2(-(c_[2]-a_[2]), c_[0]-a_[0]); l = math.dist(a_, c_); mid = [(u+v)/2 for u, v in zip(a_, c_)]
            if mid[0]*math.sin(yw)+(mid[2]+.05)*math.cos(yw) < 0: yw += pi
            with p.at(T(*mid) @ RY(yw) @ RX(-.14)): p.box(min(.62, l-.2), .46, .07, 0, 0, .02, .02, 'grey'); p.cube(min(.5, l-.32), .34, .03, 0, 0, .065, 'glass')
        p.lathe([(.62, 0), (.62, .36), (.55, .52), (.36, .62), (0, .67)], .1, 4.55, -.3, 'y', 28, 'grey'); p.lathe([(.3, 0), (.3, .7), (0, .7)], -.55, 4.9, -.45, 'z', 18, 'grey'); p.box(.44, .44, .5, -.55, 4.9, .42, .03, 'grey'); p.cube(.32, .32, .03, -.55, 4.9, .68, 'glass')
        for q in (-1, 1):
            p.push(T(q*1.86, 1.75, -.35) @ RY(q*pi/2)); p.box(.78, 1.35, .1, 0, 0, .0, .05, 'grey'); p.ring(.15, .02, .1, 0, .07, 'z', 16, 5, 'grey'); [p.cube(.12, .05, .05, -.38, e, .05, 'dark') for e in (-.45, .45)]; p.pop()
            p.tube([(q*1.3, 3.75, -1.9), (q*1.35, 4.2, -2.1), (q*1.4, 4.2, -2.55), (q*1.45, 3.7, -2.68)], .022, 5, 'rail'); p.rungs(q*1.3, 1.3, 3.7, -2.78, 'z-', .34, .33, .11) if q > 0 else None


def boxed(p, x, y, z, yaw=0.0):
    """One of her square directors: a box with soft corners on a stout pedestal, windows in the slope of its brow, two short hooded eyes one
    over the other out of either side, a cupola with its cap."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(1.15, 0), (1.15, .14), (1.0, .2), (.86, .24), (.86, .95), (0, .95)], ax='y', seg=36, mat='grey'); p.bolts(20, 1.0, 0, .2, 0, r=.02)
        soft(p, 2.9, 1.9, 2.8, 0, 1.7, 0, .24); a, b = (2.45, 1.32), (3.05, .78); V = [(s*w, v, c) for s in (-1, 1) for w, (v, c) in ((1.34, a), (1.18, b))]; p.add(V, [(0, 2, 3, 1)], 'grey')
        for s in (-1, 1): p.add([(s*1.34, *a), (s*1.18, *b), (s*1.18, 3.0, -1.2), (s*1.34, 2.45, -1.36)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey')
        p.add([(-1.18, *b), (1.18, *b), (1.18, 3.0, -1.2), (-1.18, 3.0, -1.2)], [(0, 1, 2, 3)], 'grey'); p.add([(-1.18, 3.0, -1.2), (1.18, 3.0, -1.2), (1.34, 2.45, -1.36), (-1.34, 2.45, -1.36)], [(0, 1, 2, 3)], 'grey'); t = math.atan2(a[1]-b[1], b[0]-a[0])
        for u, w in ((-.78, .26), (-.3, .36), (.3, .24), (.76, .24)):
            with p.at(T(u, (a[0]+b[0])/2, (a[1]+b[1])/2) @ RX(-t)): p.box(w+.1, .62, .06, 0, 0, .015, .02, 'grey'); p.cube(w, .5, .03, 0, 0, .055, 'glass')
        o = [(.45, .55), (.82, .2), (.82, -.6), (.45, -.9)]; r_ = lambda k, v: [(s*c*k, v, -.15+(e+.15)*k) for s, h in ((1, o), (-1, o[::-1])) for c, e in h]; p.loft([r_(1.05, 2.96), r_(1, 3.06), r_(.86, 3.5), r_(.76, 3.56)], 'grey')
        for d in (-1.0, -.5, 0, .5, 1.0): p.push(T(0, 3.28, -.15) @ RY(d*1.25)); p.cube(.3, .28, .05, 0, 0, .66 if abs(d) != .5 else .68, 'glass'); p.pop()
        p.lathe([(.42, 0), (.42, .35), (.36, .48), (.2, .56), (0, .58)], .1, 3.52, -.25, 'y', 24, 'grey'); p.lathe([(.16, 0), (.16, .4), (0, .4)], -.3, 3.78, -.2, 'z', 14, 'grey')
        for q in (-1, 1):
            for v in (1.45, 2.45): p.box(.16, .84, .86, q*1.5, v, -.55, .05, 'grey'); eye(p, q, 1.56, v, -.55, .2, .78, root=False); p.beam((q*1.58, v+.34, -.55), (q*1.92, v+.17, -.55), .04, .05, 'grey')
        p.push(T(0, .9, -1.4) @ RY(pi)); p.door(0, 0, .0, 'z+', .6, 1.45); p.pop()


def drum(p, x, y, z, yaw=0.0, r=1.24):
    """A light director: a low drum with its lid and hoods, a short rangefinder through it, a second over that."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(r+.3, 0), (r+.3, .12), (r+.06, .2), (r+.06, .42), (r+.12, .5), (r+.12, .58), (r, .66), (r, 1.38), (r-.1, 1.5), (0, 1.56)], ax='y', seg=44, mat='grey'); p.ring(r+.01, .025, 0, 1.0, 0, 'y', 44, 5, 'grey')
        for q in (-1, 1):
            d = 'x' if q > 0 else '-x'; p.lathe([(.25, 0), (.25, .14), (.19, .18), (.19, .6), (.23, .64), (.23, .8), (.18, .86), (0, .86)], q*(r-.1), 1.0, .2, d, 20, 'grey'); p.box(.28, .28, .3, q*(r+.58), 1.0, .42, .03, 'grey'); p.cube(.19, .19, .03, q*(r+.58), 1.0, .58, 'glass')
            p.lathe([(.2, 0), (.2, .3), (.15, .36), (0, .36)], q*(r-.05), .86, -.45, d, 18, 'grey'); p.box(.3, .24, .3, q*.5, 1.56, .55, .04, 'grey'); p.cube(.2, .12, .03, q*.5, 1.58, .71, 'glass'); p.tube([(q*.85, 1.42, -.3), (q*.85, 1.68, -.3), (q*.45, 1.7, -.85), (q*.45, 1.42, -.9)], .016, 5, 'rail')
        p.lathe([(.42, 0), (.42, .12), (.34, .2), (0, .24)], 0, 1.52, -.2, 'y', 22, 'grey');
        for a in (-.5, 0, .5): p.push(RY(a)); p.cube(.3, .1, .03, 0, .82, r, 'black'); p.pop()


KINDS = {**KINDS, 't406s': (turret406, 3), 's152z': (twin152, 2), 'd100z': (twin100, 2), 'q37r': (quad37r, 4)}
