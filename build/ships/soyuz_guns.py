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
    c = [(.3*math.cos(a), .3*math.sin(a)) for a in [2*pi*i/20 for i in range(20)]]; [g.lathe([(0, -.05), (.52, -.05), (.52, .05), (0, .05)], e, ty+.2, tz-.42, 'x', 26, 'dark') for e in (-.33, -.05, .2)]; g.box(.78, .5, .14, 0, ty, tz+.12, .03, 'grey')
    return ty, tz


# ---- her directors --------------------------------------------------------------------------------------------------------------------------
def eye(p, q, x, y, z, r, l, root=True, out=.55):
    """A rangefinder's tube standing out of a box: the web at its root, its turned end with the window's square hood before it."""
    d = 'x' if q > 0 else '-x'; p.lathe([(r*1.06, 0), (r*1.06, .12), (r, .16), (r*.96, l-r*1.2), (r*1.05, l-r*1.15), (r*1.08, l-r*.9)], q*x, y, z, d, 26, 'grey'); p.lathe([(r*1.1*math.cos(a), r*1.1*math.sin(a)) for a in [lerp(-.2, pi/2, i/7) for i in range(8)]], q*(x+l-r*1.1), y, z, d, 24, 'grey')
    X = q*(x+l-r*1.0); p.box(r*1.6, r*1.55, r*1.9, X, y, z+r*1.25, .04, 'grey'); p.cube(r*1.15, r*1.1, .03, X, y, z+r*2.21, 'glass'); p.ring(r*1.02, .018, q*(x+l-r*2.3), y, z, 'x', 26, 5, 'grey')
    if root:
        for s in (1, -1): p.add([(q*(x+u), y+s*v, z+e*.03) for e in (-1, 1) for u, v in ((-.05, r*.8), (-.05, r*1.9), (.75, r*.85))], [(0, 1, 2), (5, 4, 3), (1, 4, 5, 2)] if s*q > 0 else [(2, 1, 0), (3, 4, 5), (2, 5, 4, 1)], 'grey')


def director(p, x, y, z, yaw=0.0, deep=0.0, glass=True):
    """A main director. One long box lies across her front with a rangefinder's arm out of either end, a second across her back and higher; between them her
    house, straight sided, a slope before it with a pair of windows to each layer, and on that a narrow cab with windows round its nose and a round cap.
    The arms: a plain tube, a ball at its end, a square eye looking ahead; four webs at each root. Sizes off three pictures, which agree to a few centimetres."""
    def block(w, pr, r=.16):
        """A box right across her of the section `pr` (height, ahead), its ends' edges eased."""
        n = len(pr); cy, cz = sum(a for a, b in pr)/n, sum(b for a, b in pr)/n; R = []
        for u, k in ((-w, .95), (-w+r*.3, .985), (-w+r, 1), (w-r, 1), (w-r*.3, .985), (w, .95)): R.append([(u, cy+(a-cy)*k, cz+(b-cz)*k) for a, b in pr])
        p.loft(R, 'grey')
        for q in (-1, 1): p.add([(q*(w-.05), cy+(a-cy)*.74, cz+(b-cz)*.74) for a, b in pr], [tuple(range(n)), tuple(range(n))[::-1]], 'grey')
    def soften(pr, r=.2, m=4):
        o = []; n = len(pr)
        for i in range(n):
            a, b, c = Vector(pr[i-1]), Vector(pr[i]), Vector(pr[(i+1) % n]); u, v = (a-b), (c-b); k = min(r, u.length*.45, v.length*.45); A, C = b+u.normalized()*k, b+v.normalized()*k
            o += [tuple(A*(1-t)**2+b*2*t*(1-t)+C*t*t) for t in [j/m for j in range(m+1)]]
        return o
    def arm(q, x0, y0, z0, xc, r=.365):
        d = 'x' if q > 0 else '-x'; l = xc-x0; R = .385; p.lathe([(r, -.1), (r, l-.42), (R, l-.4), (R, l)]+[(R*math.cos(a), l+R*math.sin(a)) for a in [pi/2*i/9 for i in range(1, 10)]], q*x0, y0, z0, d, 28, 'grey')
        X = q*(xc-.1); p.box(.44, .5, .78, X, y0, z0+.4, .03, 'grey'); p.cube(.33, .39, .03, X, y0, z0+.785, 'dark'); [p.box(.47, .05, .05, X, y0+e*.235, z0+.77, .01, 'grey') for e in (-1, 1)]; [p.box(.05, .52, .05, X+e*.21, y0, z0+.77, .01, 'grey') for e in (-1, 1)]
        for a in (pi/4, 3*pi/4, 5*pi/4, 7*pi/4):
            c, s_ = math.cos(a), math.sin(a); V = [(q*(x0+u), y0+v*c-e*.02*s_, z0+v*s_+e*.02*c) for e in (-1, 1) for u, v in ((-.04, r*.9), (-.04, r*1.95), (.62, r*.95))]; p.add(V, [(0, 1, 2), (2, 1, 0), (3, 4, 5), (5, 4, 3), (1, 4, 5, 2), (2, 5, 4, 1)], 'grey')
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(1.56, -deep), (1.56, .1), (1.5, .15), (0, .15)], 0, 0, .45, ax='y', seg=48, mat='grey'); p.lathe([(1.12, .1), (1.12, 1.0), (0, 1.0)], 0, 0, .1, ax='y', seg=40, mat='grey')
        # her house: its sides, its back with the corners cut off, the slope before her layers
        h, hb = 1.55, .95-deep; S = [(h, 1.3), (h, -1.2), (1.1, -1.76)]; w = [(s*a, b) for s, o in ((1, S[::-1]), (-1, S)) for a, b in o]; p.prism(w, hb, 3.86, 'grey', top=False)
        foot, head = [(1.36, 2.93, 2.25), (h, 2.9, 1.3)], [(1.36, 3.87, 1.56), (h, 3.86, 1.3)]
        p.add([(-1.36, 2.7, 2.3), (1.36, 2.7, 2.3), (1.36, 2.93, 2.26), (-1.36, 2.93, 2.26), (1.36, 3.87, 1.58), (-1.36, 3.87, 1.58)], [(0, 1, 2, 3), (3, 2, 4, 5)], 'grey')
        for s in (-1, 1): p.add([(s*1.36, 2.7, 2.3), (s*1.36, 2.93, 2.26), (s*1.36, 3.87, 1.58), (s*h, 3.86, 1.28), (s*h, 2.7, 1.28)], [(0, 1, 2, 3, 4), (4, 3, 2, 1, 0)], 'grey')
        p.add([(a, 3.86, b) for a, b in ((-1.36, 1.58), (1.36, 1.58), (h, 1.28), (h, -1.2), (1.1, -1.76), (-1.1, -1.76), (-h, -1.2), (-h, 1.28))], [tuple(range(8))], 'grey'); t = math.atan2(2.26-1.58, 3.87-2.93); at = lambda u, k: T(u, lerp(2.93, 3.87, k), lerp(2.26, 1.58, k)) @ RX(-t)
        for u, k, a, b in ((-1.13, .31, .24, .64), (-.57, .43, .68, .4), (.4, .31, .26, .62), (1.03, .31, .26, .62)):
            with p.at(at(u, k)): p.box(a+.09, b+.09, .05, 0, 0, .01, .015, 'grey'); p.cube(a, b, .03, 0, 0, .03, 'glass')
        # the two boxes across her and their arms
        block(1.7, soften([(1.36, 2.62), (2.84, 2.62), (2.84, 1.16), (1.36, 1.16)], .17), .17); block(1.8, soften([(2.55, -.55), (2.8, -.1), (4.3, -.28), (4.12, -2.1), (2.98, -2.42), (2.5, -1.7)], .3), .3)
        for q in (-1, 1):
            arm(q, 1.68, 2.09, 1.97, 5.14); arm(q, 1.78, 3.42, -1.27, 5.09)
            p.push(T(q*h, 2.03, .6) @ RY(q*pi/2)); p.front(rrect(-.31, 0, .31, .9, .08, 3), .07, .02, mat='grey'); p.ring(.16, .022, .0, .5, .12, 'z', 18, 5, 'grey'); [p.rod((-.16*math.cos(a), .5-.16*math.sin(a), .12), (.16*math.cos(a), .5+.16*math.sin(a), .12), .012, 4, 'grey') for a in (.5, 2.1)]; [p.box(.1, .06, .06, -.33, e*.85, .05, .01, 'brass') for e in (.18, .9)]; p.pop()
            p.tube([(q*h+q*.03, 1.05, -.2), (q*h+q*.03, 1.05, -1.1)], .014, 4, 'grey')
        # the cab: a nose of five windows, its roof running aft between the boxes' ends
        C = [(0, 1.25), (.74, 1.0), (1.35, .15), (1.38, -1.45)]; C2 = [(0, .9), (.58, .72), (1.1, .05), (1.14, -1.4)]; full = lambda c, v: [(a, v, b) for a, b in c[::-1]]+[(-a, v, b) for a, b in c[1:]]; lo, hi = full(C, 3.85), full(C2, 4.42); p.loft([lo, hi], 'grey', caps=False); n = len(lo); p.prism([(u, w_) for u, _, w_ in hi], 4.36, 4.425, 'grey'); p.tube(hi, .022, 5, 'grey', closed=True)
        p.add([(-1.06, 4.4, -1.27), (1.06, 4.4, -1.27), (1.5, 4.12, -2.0), (-1.5, 4.12, -2.0)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey')
        for i, t0, t1 in ((1, .28, .86), (2, .17, .86), (3, .14, .83), (4, .14, .72)):                           # a window to each of its four fore faces
            a, b, c, d = (Vector(v) for v in (lo[i], lo[i+1], hi[i], hi[i+1])); u = (b-a).normalized(); nn = u.cross(((c+d)/2-(a+b)/2).normalized()); m = (a+b+c+d)/4; nn = -nn if nn.dot(Vector((m.x, 0, m.z))) < 0 else nn
            f = lambda t_, v_, o: tuple(a.lerp(b, t_).lerp(c.lerp(d, t_), v_)+nn*o)
            for g_, mat, o in ((.05, 'grey', .012), (0, 'glass', .028)): p.add([f(t, v, o) for t, v in ((t0-g_, .1-g_), (t1+g_, .1-g_), (t1+g_, .76+g_), (t0-g_, .76+g_))], [(0, 1, 2, 3), (3, 2, 1, 0)], mat)
        # her officer's cap, the glass beside it, a rail abaft
        p.lathe([(.42, 0), (.42, .5), (.38, .62), (.28, .7), (.14, .74), (0, .75)], 0, 4.4, 0, 'y', 28, 'grey'); (p.lathe([(.23, -.2), (.23, .1), (.17, .16)], -.62, 4.78, 0, 'z', 18, 'grey'), p.lathe([(0, -.4), (.15, -.36), (.23, -.2)], -.62, 4.78, 0, 'z', 18, 'grey'), p.box(.4, .42, .5, -.62, 4.78, .36, .03, 'grey'), p.cube(.3, .32, .03, -.62, 4.78, .605, 'dark'), p.box(.3, .2, .3, -.48, 4.72, -.05, .03, 'grey')) if glass else None; p.box(.34, .07, .22, -.42, 4.44, .5, .02, 'lino')
        for s in (1,): [p.tube([(s*.5+e, 4.25, -1.55), (s*.5+e, 4.6, -1.65), (s*.5+e, 4.58, -2.05), (s*.5+e, 4.15, -2.2)], .022, 5, 'rail') for e in (.25, .5, .75)]; [p.rod((.75, a, b), (1.25, a, b), .018, 4, 'rail') for a, b in ((4.6, -1.65), (4.58, -2.05), (4.38, -2.13))]


def kdp(p, x, y, z, yaw=0.0): director(p, x, y, z, yaw)


def boxed(p, x, y, z, yaw=0.0):
    """One of her square directors: a box with soft corners on a stout pedestal, windows in the slope of its brow, two short hooded eyes one
    over the other out of either side, a cupola with its cap."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(1.45, 0), (1.45, .12), (1.38, .17), (1.06, .17), (1.06, .95), (0, .95)], ax='y', seg=40, mat='grey')
        q_ = lambda x0, x1, z0, z1, v, k=0.0: [(a*(1-k)+(x0+x1)/2*k, v, b*(1-k)+(z0+z1)/2*k) for a, b in rrect(x0, z0, x1, z1, .14, 3)]; p.loft([q_(-1.24, 1.24, -1.64, 1.86, .9, .06), q_(-1.24, 1.24, -1.64, 1.86, .99), q_(-1.24, 1.24, -1.64, 1.86, 2.62)], 'grey'); a, b = (2.62, 1.84), (3.56, 1.34)
        V = [(s*w, v, c) for s in (-1, 1) for w, (v, c) in ((1.16, a), (1.2, b))]; p.add(V, [(0, 2, 3, 1)], 'grey')
        for s in (-1, 1): p.add([(s*1.16, *a), (s*1.2, *b), (s*1.24, 3.54, 1.1), (s*1.24, 3.5, -1.5), (s*1.24, 2.6, -1.64), (s*1.24, 2.6, 1.7)], [(0, 1, 2, 3, 4, 5), (5, 4, 3, 2, 1, 0)], 'grey')
        p.add([(-1.2, *b), (1.2, *b), (1.24, 3.54, 1.1), (1.24, 3.5, -1.5), (-1.24, 3.5, -1.5), (-1.24, 3.54, 1.1)], [(0, 1, 2, 3, 4, 5)], 'grey'); p.add([(-1.24, 3.5, -1.5), (1.24, 3.5, -1.5), (1.24, 2.6, -1.64), (-1.24, 2.6, -1.64)], [(0, 1, 2, 3)], 'grey'); t = math.atan2(a[1]-b[1], b[0]-a[0])
        for u, w, k, l in ((-.98, .2, .42, .7), (-.35, .6, .6, .38), (.3, .24, .38, .66), (.86, .24, .38, .66)):
            with p.at(T(u, lerp(a[0], b[0], k), lerp(a[1], b[1], k)) @ RX(-t)): p.box(w+.09, l+.09, .05, 0, 0, .01, .015, 'grey'); p.cube(w, l, .03, 0, 0, .03, 'glass')
        o = [(.45, .55), (.82, .2), (.82, -.6), (.45, -.9)]; r_ = lambda k, v: [(s*c*k, v, -.15+(e+.15)*k) for s, h in ((1, o), (-1, o[::-1])) for c, e in h]; p.loft([r_(1.02, 3.5), r_(1, 3.54), r_(.82, 4.0), r_(.74, 4.04)], 'grey')
        for d in (-1.0, -.5, 0, .5, 1.0): p.push(T(0, 3.76, -.15) @ RY(d*1.25)); p.cube(.3, .26, .05, 0, 0, .64 if abs(d) != .5 else .66, 'glass'); p.pop()
        p.lathe([(.42, 0), (.42, .35), (.36, .48), (.2, .56), (0, .58)], 0, 3.99, -.2, 'y', 24, 'grey'); p.lathe([(.16, 0), (.16, .4), (0, .4)], -.45, 4.2, -.2, 'z', 14, 'grey')
        for q in (-1, 1):
            for v in (1.9, 3.2): p.box(.14, 1.0, .9, q*1.27, v, -1.16, .05, 'grey'); eye(p, q, 1.3, v, -1.16, .2, .74, root=False); p.beam((q*1.34, v+.34, -1.16), (q*1.68, v+.17, -1.16), .04, .05, 'grey')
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
