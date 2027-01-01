"""Steel Currents: Naval Battles. What HMS Tiger carries in her refit: her 13.5-inch twins as the rebuilt ships' turrets were
opened up for thirty degrees, twin 4-inch Mk XIX, eight-barrelled Mk VI pom-poms, Oerlikons. The length and the stand of the big
gunhouse are measured off the side views of her drawn after Jutland, the rest is off published sizes and photographs of the
Royal Navy's mountings in the war. As in soviet.py: foot at the origin, laid along +Z, `b` trains, `g` elevates; outer shapes
for a game, nothing inside them drawn. Every rounded plate is drawn round."""
from common import *
from kriegsmarine import smooth, boot, barrel, slot
from usn_cruiser import raft_flat
from kitship import table


def norms(o):
    """The outward normals of a closed outline [(x, z)...] at its corners."""
    n = len(o); A = sum(o[i][0]*o[(i+1) % n][1]-o[(i+1) % n][0]*o[i][1] for i in range(n)); s = 1 if A > 0 else -1; N = []
    for i in range(n):
        (ax, az), (bx, bz), (cx, cz) = o[i-1], o[i], o[(i+1) % n]; u, v = (bx-ax, bz-az), (cx-bx, cz-bz); lu, lv = math.hypot(*u) or 1, math.hypot(*v) or 1
        q = (s*(u[1]/lu+v[1]/lv), -s*(u[0]/lu+v[0]/lv)); l = math.hypot(*q) or 1; N.append((q[0]/l, q[1]/l))
    return N


def smoothed(p, half, yf, roof, lean=.06, rad=.26, crown=.06, mat='grey', across=6):
    """A gunhouse with nothing square about it: `half` its port outline, face to back (both ends on her middle line); walls that lean in by
    `lean` to a rounded shoulder, a crowned roof at the height roof(z). Returns `at(i, t, off)`, a place on its wall."""
    o = half+[(-x, z) for x, z in reversed(half[1:-1])]; N = norms(o); n = len(o); rows = []
    prof = [(0, 0), (.5, lean*.5), (1, lean)]+[(1, lean, a) for a in [pi/2*k/6 for k in range(1, 7)]]
    for q in prof:
        r = []
        for (x, z), (nx, nz) in zip(o, N):
            h = roof(z)-rad; y, d = (lerp(yf, h, q[0]), q[1]) if len(q) == 2 else (h+rad*math.sin(q[2]), q[1]+rad*(1-math.cos(q[2]))); r.append((x-nx*d, y, z-nz*d))
        rows.append(r)
    p.loft(rows, mat, caps=False); top = rows[-1]; m = len(half); V, F = [], []
    for i in range(m):
        a = top[i]; b = top[(n-i) % n]; [V.append((lerp(a[0], b[0], k/across), lerp(a[1], b[1], k/across)+crown*(1-(2*k/across-1)**2)*min(1, abs(a[0])/.8), lerp(a[2], b[2], k/across))) for k in range(across+1)]
    w = across+1
    for i in range(m-1): F += [(i*w+k, i*w+k+1, (i+1)*w+k+1, (i+1)*w+k) for k in range(across)]
    p.add(V, F, mat); S = [0]
    for a, b in zip(half, half[1:]): S.append(S[-1]+math.dist(a, b))

    def at(s, y, off=0.0, q=1):
        i = next((i for i in range(m-1) if S[i+1] >= s), m-2); t = (s-S[i])/(S[i+1]-S[i]); x, z = lerp(half[i][0], half[i+1][0], t), lerp(half[i][1], half[i+1][1], t); nx, nz = lerp(N[i][0], N[i+1][0], t), lerp(N[i][1], N[i+1][1], t); l = math.hypot(nx, nz); nx, nz = nx/l, nz/l; d = lean*(y-yf)/(roof(z)-rad-yf)-off
        return T(q*(x-nx*d), y, z-nz*d) @ RY(q*math.atan2(nx, nz))
    at.L, at.S = S[-1], S; return at


def dome(p, x, y, z, w, l, h, mat='grey', n=26, rows=5, e=2.6):
    """A low cast hood: a rounded slab, its edge drawn round to its top."""
    R = []
    for k in range(rows+1):
        a = pi/2*k/rows; c = math.cos(a)**.55 if k < rows else .0; s = math.sin(a); f = lerp(.55, 1, c); R.append([(x+w/2*f*math.copysign(abs(math.cos(t))**(2/e), math.cos(t)), y+h*s, z+l/2*f*math.copysign(abs(math.sin(t))**(2/e), math.sin(t))) for t in [2*pi*j/n for j in range(n)]])
    p.loft([[(a, y-.12, c) for a, _, c in R[0]]]+R, mat, caps=False); p.add(R[-1], [tuple(range(n))], mat)


def facet(p, pts, mat='grey', back=False):
    """One flat plate, its corners its own, so its edges stay hard."""
    p.add(pts, [tuple(range(len(pts)))], mat); back and p.add(pts[::-1], [tuple(range(len(pts)))], mat)


def rivets(p, a, b, every=.24, r=.022, m=None, off=0.0):
    """A row of rivet heads from a to b, standing on the side `m` faces (a matrix, its z out of the plate)."""
    l = math.dist(a, b); n = max(1, round(l/every))
    for i in range(n): v = [lerp(a[k], b[k], (i+.5)/n) for k in range(3)]; p.push(T(*v) @ m); p.lathe([(r, off), (r*.8, off+r*.7), (0, off+r*.9)], ax='z', seg=6, mat='grey'); p.pop()


def turret343(b, g, plat=False):
    """Her 13.5-inch twin as the Royal Navy built its gunhouses: flat armour plates, seven to a side, battered in to a roof of three thick
    strakes that falls away to the face, each lapped over the one before it; the guns' ports cut up through face and roof under canvas, the
    layers' angular hoods, the rangefinder in its armoured casing across the back with an arm out either side."""
    ty, tz = 1.3, 2.35; GX = (-1.16, 1.16)
    B = [(0, 4.68), (1.62, 4.6), (2.95, 3.7), (4.25, 1.9), (4.6, .3), (3.3, -5.85), (1.08, -6.57), (0, -6.57)]; C = [(0, 3.62), (1.5, 3.6), (2.55, 3.2), (3.72, 1.6), (3.98, .2), (2.6, -5.95), (1.05, -6.55), (0, -6.55)]; XC = 1.05
    hc = table([(-9, 2.78), (-3.7, 2.78), (3.62, 2.05), (5, 1.92)]); he = table([(-9, 2.78), (-6.55, 2.78), (-5.95, 2.47), (-2.6, 2.33), (1.6, 1.95), (3.2, 1.98), (3.62, 2.04), (5, 1.9)]); wt = table([(z, x) for x, z in sorted([(x, z) for x, z in C[1:-1]], key=lambda q: q[1])]); lift = lambda z: 0 if z > .15 else .065 if z > -3.3 else .13
    flat_ = lambda x, z: lerp(hc(z), he(z), min(1, max(0, (abs(x)-XC)/max(.05, wt(z)-XC)))); top = lambda x, z: flat_(x, z)+lift(z)-.004
    N = len(B); S = [0]
    for a, c in zip(B, B[1:]): S.append(S[-1]+math.dist(a, c))
    foot = lambda i: Vector((B[i][0], .1, B[i][1])); head = lambda i: Vector((C[i][0], flat_(*C[i]) if 0 < i < N-1 else hc(C[i][1]), C[i][1])); M = S[-1]

    def at(s, y, off=0.0, q=1, u=0.0):
        i = next((i for i in range(N-1) if S[i+1] >= s), N-2); t = (s-S[i])/(S[i+1]-S[i]); p0, p1 = foot(i).lerp(foot(i+1), t), head(i).lerp(head(i+1), t); P_ = p0.lerp(p1, (y-.1)/(p1.y-.1)); e = (foot(i+1)-foot(i)); n = e.cross(p1-p0); n = -n if n.dot(Vector((p0.x, 0, p0.z))) < 0 else n; n.normalize()
        P_ += n*off; up = (p1-p0).normalized(); P_.x *= q; n.x *= q; up.x *= q; up = (up-n*up.dot(n)).normalized(); r = up.cross(n); return Matrix(((r.x, up.x, n.x, P_.x), (r.y, up.y, n.y, P_.y), (r.z, up.z, n.z, P_.z), (0, 0, 0, 1))) @ T(u)
    pt = lambda s, y, off=0.0, q=1, u=0.0: tuple(at(s, y, off, q, u) @ Vector((0, 0, 0))); ht = lambda s: (lambda i, t: lerp(head(i).y, head(i+1).y, t))(*(lambda i: (i, (s-S[i])/(S[i+1]-S[i])))(next((i for i in range(N-1) if S[i+1] >= s), N-2)))
    # the roller path's skirt, the floor plate that stands out under the walls
    b.lathe([(0, -.5), (4.28, -.5), (4.28, -.12), (4.4, -.05), (4.4, .02), (0, .02)], ax='y', seg=96, mat='grey'); b.ring(4.42, .025, 0, -.02, 0, 'y', 96, 6, 'grey'); b.bolts(64, 4.34, 0, -.04, 0, r=.026)
    o = [(x*1.012, z*1.012) for x, z in B]; o = o+[(-x, z) for x, z in o[1:-1][::-1]]; b.prism(o[::-1], .0, .12, 'grey')
    for q in (1, -1):
        f = (lambda l: l) if q > 0 else (lambda l: l[::-1])
        for i in range(N-1):                                                             # the walls, plate by plate, the weld proud along each corner
            a, c, d, e = foot(i), foot(i+1), head(i+1), head(i); facet(b, f([(q*v.x, v.y, v.z) for v in (a, e, d, c)])[::-1]); m0 = at((S[i]+S[i+1])/2, 1.0, 0, q)
            if 0 < i: b.tube([pt(S[i], .1, .004, q), pt(S[i], ht(S[i])-.01, .004, q)], .017, 4, 'grey')
            b.tube([pt(S[i]+.01, ht(S[i])-.015, .0, q), pt(S[i+1]-.01, ht(S[i+1])-.015, .0, q)], .022, 4, 'grey')
            if i < N-2 and i != 0: rivets(b, pt(S[i]+.12, .24, 0, q), pt(S[i+1]-.12, .24, 0, q), .26, .024, m0.to_3x3().to_4x4()); rivets(b, pt(S[i]+.12, ht(S[i])-.13, 0, q), pt(S[i+1]-.12, ht(S[i+1])-.13, 0, q), .26, .02, m0.to_3x3().to_4x4())
        for s in (9.2, 11.3):                                                            # the long side plate's butt straps
            h = ht(s)-.24; b.push(at(s, .16, 0, q)); b.box(.24, h-.12, .03, 0, (h-.12)/2+.06, 0, .006, 'grey'); [b.lathe([(.021, .015), (.017, .028), (0, .032)], e_, .16+(h-.4)*k/8, 0, 'z', 6, 'grey') for e_ in (-.075, .075) for k in range(9)]; b.pop()
        for s0, s1, v in ((8.4, 10.6, 1.76),):                         # hand rails along her side
            b.tube([pt(s0, v, 0, q), pt(s0, v, .11, q), pt(s1, v, .11, q), pt(s1, v, 0, q)], .019, 6, 'rail'); b.rod(pt((s0+s1)/2, v, 0, q), pt((s0+s1)/2, v, .11, q), .014, 5, 'rail')
        for s in (8.0, 12.7):                                                            # her ladders: rungs let into the plate and on over its edge
            y = .42
            while y < ht(s)-.2: b.push(at(s, y, 0, q)); b.tube([(-.2, 0, -.02), (-.2, 0, .13), (.2, 0, .13), (.2, 0, -.02)], .016, 5, 'rail'); b.pop(); y += .3
            b.push(at(s, ht(s)-.05, 0, q)); [b.tube([(e_, -.1, .0), (e_, .1, .12), (e_, .42, .02), (e_, .42, -.3), (e_, .02, -.42)], .017, 5, 'rail') for e_ in (-.22, .22)]; b.pop()
        b.push(at(4.25, 1.22, 0, q)); b.box(.74, .5, .1, 0, 0, .02, .012, 'grey'); b.cube(.46, .2, .04, 0, 0, .075, 'black'); b.box(.82, .045, .22, 0, .28, .09, .008, 'grey', RX(.12)); [b.side([(0, .27), (.18, .27), (0, .02)], .03, e_*.39, mat='grey') for e_ in (-1, 1)]; [b.bolt(e_*.31, k*.19, .07, .022, ax='z', mat='grey') for e_ in (-1, 0, 1) for k in (-1, 1)]; b.pop()  # a sighting port through her shoulder plate
        b.push(at(14.3, .28, 0, q)); b.door(0, 0, 0, 'z+', .66, 1.45); b.pop()
        # her roof's side strakes, and what is bolted on them
        for z1, z0 in ((3.6, .15), (.15, -3.3), (-3.3, -6.55)):
            zs = sorted({z0, z1, *[z for x, z in C if z0 < z < z1]}, reverse=True); h = lift((z0+z1)/2)
            for u, w in zip(zs, zs[1:]):
                facet(b, f([(q*XC, hc(u)+h, u), (q*wt(u), he(u)+h, u), (q*wt(w), he(w)+h, w), (q*XC, hc(w)+h, w)])); q > 0 and facet(b, [(-XC, hc(u)+h, u), (XC, hc(u)+h, u), (XC, hc(w)+h, w), (-XC, hc(w)+h, w)])
                if h: facet(b, f([(q*wt(u), he(u), u), (q*wt(w), he(w), w), (q*wt(w), he(w)+h, w), (q*wt(u), he(u)+h, u)]))
                rivets(b, (q*(wt(u)-.12), flat_(wt(u)-.12, u)+h, u), (q*(wt(w)-.12), flat_(wt(w)-.12, w)+h, w), .3, .022, RX(-pi/2))
            if h: facet(b, f([(q*XC, hc(z1)+h-.066, z1), (q*wt(z1), he(z1)+h-.066, z1), (q*wt(z1), he(z1)+h, z1), (q*XC, hc(z1)+h, z1)])); q > 0 and facet(b, [(-XC, hc(z1)+h-.066, z1), (XC, hc(z1)+h-.066, z1), (XC, hc(z1)+h, z1), (-XC, hc(z1)+h, z1)])
            for e_ in ((-.1, -.24) if h else ()): rivets(b, (0, top(0, z1+e_), z1+e_), (q*(XC), top(XC, z1+e_), z1+e_), .2, .02, RX(-pi/2)); rivets(b, (q*(XC+.05), top(XC, z1+e_), z1+e_), (q*(wt(z1)-.1), top(wt(z1)-.1, z1+e_), z1+e_), .2, .02, RX(-pi/2))
            b.tube([(q*XC, hc(z1)+h+.004, z1), (q*XC, hc(z0)+h+.004, z0)], .013, 4, 'grey')
        for x, z in ((2.55, 2.1), (.0, 2.45))[:2 if q > 0 else 1]:                       # the layers' and the captain's hoods, wedges of plate with a slit
            y = top(x, z); b.push(T(q*x, y, z) @ RX(.1)); c_ = [(-.62, -.02), (.42, -.02), (.42, .2), (.3, .33), (-.12, .36)]; b.side(c_, .56, 0, mat='grey', c=.015); b.cube(.42, .1, .03, 0, .16, .425, 'black'); b.box(.62, .03, .12, 0, .235, .46, .006, 'grey'); [b.bolt(e_*.34, .0, v, .025, ax='y', mat='grey') for e_ in (-1, 1) for v in (-.4, -.1, .2)]; b.box(.76, .03, 1.16, 0, .0, -.1, .008, 'grey'); b.pop()
        for x, z in ((3.05, -.9), (2.75, -2.6)): y = top(x, z)-.03; b.lathe([(.21, 0), (.21, .06), (.15, .09), (.15, .24), (.28, .27), (.31, .33), (.28, .41), (.16, .46), (0, .47)], q*x, y, z, 'y', 22, 'grey')
        x, z = 1.7, -2.45; y = top(x, z)-.03; b.push(T(q*x, y, z) @ RZ(q*-.12)); b.box(.98, .12, .98, 0, .05, 0, .02, 'grey'); b.box(.84, .05, .84, 0, .13, 0, .02, 'grey'); b.handwheel(.14, 0, .22, 0, ax='y', mat='dark', knob=False); [b.cube(.1, .09, .06, q*.45, .14, e_, 'dark') for e_ in (-.28, .28)]; [b.box(.07, .06, .14, u*.3, .16, v*.42, .012, 'dark') for u in (-1, 1) for v in (-1, 1)]; b.pop()
        for x, z in ((2.35, 1.1), (3.45, -.3), (1.4, -5.9), (2.2, -5.2)): b.ring(.09, .022, q*x, top(x, z)+.09, z, 'x', 12, 6, 'dark'); b.box(.1, .03, .3, q*x, top(x, z)+.01, z, .008, 'grey')
        b.box(.5, .3, .42, q*.62, top(.62, -5.95)+.12, -5.95, .02, 'grey'); b.box(.56, .03, .48, q*.62, top(.62, -5.95)+.285, -5.95, .008, 'grey')
        # the rangefinder's arm out to its end box, its windows, the guard rails round it
        y, z = 3.2, -4.45; b.box(2.3, .5, .58, q*2.2, y, z, .03, 'grey'); [b.box(.07, .58, .66, q*v, y, z, .01, 'grey') for v in (1.62, 2.2, 2.78)]; [b.bolt(q*v, y+u*.2, z+.3, .018, ax='z', mat='grey') for v in (1.5, 1.74, 2.08, 2.32, 2.66, 2.9) for u in (-1, 0, 1)]
        b.box(.86, .68, .82, q*3.55, y, z+.02, .035, 'grey'); b.box(.6, .4, .05, q*3.55, y, z+.44, .012, 'grey'); b.cube(.44, .26, .03, q*3.55, y, z+.47, 'glass'); b.box(.92, .035, .3, q*3.55, y+.36, z+.5, .006, 'grey'); b.box(.03, .62, .3, q*3.97, y, z+.56, .006, 'grey', RY(q*.3)); [b.side([(z-.3, top(2.4, z)-.05), (z+.3, top(2.4, z)-.05), (z+.22, y-.22), (z-.22, y-.22)], .08, q*v, mat='grey') for v in (1.75, 2.62)]
        for v in (-.5, .5): b.tube([(q*3.06, y+.3, z+v*1.05), (q*3.06, y+.62, z+v*1.05), (q*4.1, y+.62, z+v*1.05), (q*4.1, y-.38, z+v*1.05), (q*3.1, y-.38, z+v*1.05)], .02, 5, 'rail')
        b.tube([(q*4.1, y+.62, z-.52), (q*4.1, y+.62, z+.52)], .02, 5, 'rail'); b.tube([(q*4.1, y-.38, z-.52), (q*4.1, y-.38, z+.52)], .02, 5, 'rail'); b.tube([(q*3.06, y+.62, z-.52), (q*3.06, y+.62, z+.52)], .02, 5, 'rail')
    facet(b, [(XC, 2.76, -6.55), (-XC, 2.76, -6.55), (-XC, 2.915, -6.55), (XC, 2.915, -6.55)])
    # the casing in the middle, its plates cut off at the corners
    z0, z1, w = -5.32, -3.55, 1.3; y0, y1 = 2.8, 3.62; ring = lambda x, k, y: [(x-k, y, z0+.16*0+k), (x, y, z0+k*0)]
    P0 = [(-w, z0+.3), (-w+.3, z0), (w-.3, z0), (w, z0+.3), (w, z1-.15), (w-.42, z1+.42), (-w+.42, z1+.42), (-w, z1-.15)]; P1 = [(x*.84, lerp(zz, -4.5, .16) if zz < -4 else zz-.42) for x, zz in P0]
    for i in range(8): a, c = P0[i], P0[(i+1) % 8]; d, e = P1[(i+1) % 8], P1[i]; facet(b, [(a[0], y0, a[1]), (e[0], y1, e[1]), (d[0], y1, d[1]), (c[0], y0, c[1])][::-1], back=False); b.tube([(a[0], y0, a[1]), (e[0], y1, e[1])], .016, 4, 'grey'); b.tube([(e[0], y1, e[1]), (d[0], y1, d[1])], .018, 4, 'grey')
    b.prism([(x, zz) for x, zz in P1][::-1], y1-.01, y1, 'grey', bottom=False); b.prism([(x*1.06, -4.5+(zz+4.5)*1.05) for x, zz in P0][::-1], 2.84, 2.92, 'grey', bottom=False); [b.bolt(x*1.03, 2.92, -4.5+(zz+4.5)*1.03, .026, ax='y', mat='grey') for (x, zz) in [tuple(lerp(P0[i][k], P0[(i+1) % 8][k], t) for k in (0, 1)) for i in range(8) for t in (.15, .5, .85)]]
    for x in (-.5, .5): b.box(.42, .1, .5, x, y1+.04, -4.55, .012, 'grey'); b.cube(.05, .07, .3, x, y1+.11, -4.55, 'dark')
    b.lathe([(.2, 0), (.2, .16), (.24, .2), (.24, .27), (0, .3)], 0, y1, -4.9, 'y', 18, 'grey')
    # her guns: the port cut up her face and back over her roof, the canvas over their roots, the barrel's steps
    zf = lambda y: lerp(4.65, 3.61, (y-.1)/1.94)
    for x in GX:
        slot(b, x, .66, [(.3, zf(.3)+.012), (1.95, zf(1.95)+.012), (2.03, 3.5), (hc(3.2)+.012, 3.2), (hc(2.5)+.012, 2.5)], .09, .2, .024)
        boot(g, x, ty, 3.05, 5.35, .47, [(0, .56, .7, .8), (.14, .62, .98, .84), (.32, .61, .96, .78), (.5, .57, .76, .68), (.68, .53, .6, .58), (.84, .49, .51, .5), (1, .475, .475, .475)], n=32)
        barrel(g, x, ty, tz, [(.45, 1.2), (.45, 4.7), (.44, 4.78), (.425, 6.4), (.395, 6.5), (.37, 8.4), (.345, 8.5), (.29, 10.9), (.268, 11.4)], .1715, 11.35+.35, 40)
        for v, r in ((4.0, .468), (4.74, .462), (6.45, .428), (8.45, .374)): g.ring(r, .013, x, ty, tz+v, 'z', 40, 5, 'grey')
        g.lathe([(.05, 0), (.05, .1), (0, .11)], x, ty+.41, tz+5.5, 'y', 10, 'dark')
    H = top
    if not plat: [b.rail([(q*(wt(z)-.06), top(wt(z)-.1, z)-.01, z) for z in (1.4, .3, -1.2, -2.9)], .62, 2, 1.3) for q in (1, -1)]
    if plat:
        # B's and X's: two deep round tubs side by side on the roof, a light gun in each, the lockers for its drums outside
        y = 3.12; c = -.65
        for q in (-1, 1):
            x = q*1.72; f = lambda a, b_: top(min(3.4, abs(a)), b_)-.03; o = ring_of(x, c, 1.22, 0, 2*pi, 40)[:40]
            b.lathe([(1.18, y), (0, y)], x, 0, c, 'y', 40, 'deck'); b.prism(o, f, y+1.06, 'grey', top=False, bottom=False); b.prism([(x+(u-x)*.965, v) for u, v in o][::-1], y, y+1.06, 'grey', top=False, bottom=False); b.tube([(u, y+1.06, v) for u, v in o], .032, 6, 'grey', closed=True); b.tube([(u, f(u, v)+.06, v) for u, v in o], .03, 5, 'grey', closed=True); b.ring(1.225, .014, x, y+.42, c, 'y', 40, 5, 'grey')
            for k in range(10): a = 2*pi*(k+.3)/10; b.push(T(x, 0, c) @ RY(a)); b.box(.14, 1.0, .024, 0, y+.5, 1.225, .006, 'grey'); [b.lathe([(.017, 0), (0, .015)], e, y+.1+.2*j, 1.236, 'z', 5, 'grey') for e in (-.045, .045) for j in range(5)]; b.pop()
            b.lathe([(.58, y), (.58, y+.05), (.5, y+.08), (0, y+.08)], x, 0, c, 'y', 28, 'grey')
            for u, v, w in ((q*2.7, 1.15, .1), (q*1.1, 1.3, -.05)): t = top(abs(u), v); b.box(.86, .74, .3, u, t+.36, v, .04, 'grey', RY(q*w)); b.box(.92, .05, .36, u, t+.75, v, .015, 'grey', RY(q*w))
            b.push(T(x, 0, c) @ RY(pi)); b.rungs(0, top(1.7, -1.9)+.15, y+1.1, 1.22, 'z+', .34, .3, .1); b.pop()
    else:
        for q in (-1, 1): raft_flat(b, q*2.0, H(2.0, -.9)+.14, -.7, 1.2, 2.1, .12)
    return ty, tz


def turret343p(b, g): return turret343(b, g, True)


def twin102(b, g):
    """The twin 4-inch Mark XIX, off the plates of its handbook (BR 257, side elevation and plan) and photographs of the mounting: a shield bent
    out of one sheet from its foot over to its brow, its flat sides splayed out aft and leaning in at the head, open behind; a port cut up
    through it for the pair with a rib between, a tall sighting port either side with its flaps thrown back; the guns close together in one cradle,
    their square breech rings behind it, the layers' seats, a fuze-setting tray on its box at either hand."""
    ty, tz = 1.81, -.12; PF = .4
    # the racer, its rollers' path, the platform the crew stand on
    b.lathe([(0, 0), (1.16, 0), (1.16, .05), (1.08, .09), (1.08, .2), (1.14, .22), (1.14, .3), (1.02, .33), (1.02, PF-.06), (0, PF-.06)], ax='y', seg=52, mat='grey'); b.bolts(30, 1.12, 0, .05, 0, r=.022)
    pf = [(1.12, 1.6), (1.88, .08), (1.88, -.98), (1.46, -1.0), (1.46, -1.52), (.74, -1.52), (.74, -.92)]; o = pf+[(-x, z) for x, z in reversed(pf)]; b.prism(o, PF-.08, PF, 'grey', top=False); b.prism(o, PF-.001, PF+.002, 'deck', bottom=False); b.tube([(x, PF-.04, z) for x, z in o], .035, 5, 'grey', closed=True)
    for q in (-1, 1): [b.side([(z0, PF-.08), (z1, PF-.08), (z1*.62, .16), (z0*.62, .16)], .05, q*e, mat='grey') for e, z0, z1 in ((.9, -.9, 1.1), (1.45, -.8, .4))]
    PR = [(1.616, PF), (1.61, .7), (1.595, .95), (1.56, 1.18), (1.51, 1.38), (1.43, 1.57), (1.32, 1.74), (1.19, 1.91), (1.04, 2.06), (.88, 2.19), (.71, 2.3), (.5, 2.39), (.28, 2.45), (.06, 2.485), (-.16, 2.5), (-.42, 2.505), (-.7, 2.505)]
    lean = lambda y: .30*max(0, (y-1.62)/.885)**1.15; XS = lambda z, y: (1.12+(1.616-max(z, .08))/1.536*.76)-lean(y); SILL, BACK = 3, 15; OP = .62; th = .03
    n = len(PR); N_ = []
    for i in range(n): a, c = PR[max(0, i-1)], PR[min(n-1, i+1)]; l = math.hypot(c[0]-a[0], c[1]-a[1]); N_.append(((c[1]-a[1])/l, -(c[0]-a[0])/l))
    for q in (-1, 1):
        # the bent sheet: below the port right across, beside it from the port's edge to the shield's corner
        for d in (0, th):
            f = (lambda t: t) if (q > 0) == (not d) else (lambda t: t[::-1]); cols = [0, .5, 1]
            V = [(q*(lerp(0 if i <= SILL else OP, XS(*PR[i]), c)-(d if c == 1 else 0)), PR[i][1]-N_[i][1]*d, PR[i][0]-N_[i][0]*d) for i in range(n) for c in cols]; F = []
            for i in range(n-1):
                if i == SILL: continue
                for c in range(2): F.append(f((3*i+c, 3*i+c+1, 3*i+c+4, 3*i+c+3)))
            k = len(V); i = SILL; V += [(q*OP, PR[i][1]-N_[i][1]*d, PR[i][0]-N_[i][0]*d), (q*lerp(OP, XS(*PR[i]), .5), PR[i][1]-N_[i][1]*d, PR[i][0]-N_[i][0]*d), (q*(XS(*PR[i])-(d and th)), PR[i][1]-N_[i][1]*d, PR[i][0]-N_[i][0]*d)]; F += [f((k+c, k+c+1, 3*(i+1)+c+1, 3*(i+1)+c)) for c in range(2)]
            k = len(V); V += [(q*x, PR[i][1]-d*N_[i][1], PR[i][0]-d*N_[i][0]) for i in (BACK, BACK+1) for x in (0, OP)]; F.append(f((k, k+1, k+3, k+2))); b.add(V, F, 'grey')
            # her flat side, cut away behind for the loaders
            ys = [PF, .7, .95, 1.18, 1.38, 1.5, 1.62, 1.74, 1.82, 1.89, 1.93, 1.96, 2.06, 2.19, 2.3, 2.39, 2.45, 2.485, 2.505]; zf = table([(y, z) for z, y in PR[:15]]+[(2.505, -.42)]); zr = lambda y: .13 if y <= 1.5 else -.7 if y >= 1.96 else .13-.83*(1-math.sqrt(max(0, 1-((y-1.5)/.46)**2)))
            R = [[(q*(XS(z_, y)-d), y, z_) for z_ in sorted({zf(y), *([.08] if zr(y) < .08 < zf(y) else []), zr(y), lerp(zf(y), max(.08, zr(y)), .5)}, reverse=True)] for y in ys]
            for A, B in zip(R, R[1:]):                                                   # a strip of triangles from one level to the next
                i = j = 0; k = len(b.V); V = A+B; F = []; la = len(A)
                while i < len(A)-1 or j < len(B)-1:
                    if j == len(B)-1 or (i < len(A)-1 and A[i+1][2] >= B[j+1][2]): t = (i, i+1, la+j); i += 1
                    else: t = (i, la+j+1, la+j); j += 1
                    F.append(t if (q > 0) != (not d) else t[::-1])
                b.add(V, F, 'grey')
        e = [(q*XS(*p), p[1], p[0]) for p in PR]; b.tube(e, .02, 6, 'grey'); re_ = [(q*(XS(zr(y), y)-.012), y, zr(y)) for y in ys]; b.tube(re_, .026, 6, 'grey'); b.tube([(q*(XS(z, PF)-.01), PF+.01, z) for z in (1.616, .08, .13)], .024, 6, 'grey')
        # the port's edge bars, rivets along the plates' laps
        b.tube([(q*(OP+.02), y+.008, z+.008) for z, y in PR[SILL:BACK+1]], 1, mat='grey', sq=(.1, .03))
        for i in range(0, n-1):
            for t in ((.25, .75) if i else (.15, .5, .85)):
                z, y = lerp(PR[i][0], PR[i+1][0], t), lerp(PR[i][1], PR[i+1][1], t); u = RX(-math.atan2(N_[i][1], N_[i][0])); b.push(T(q*(XS(z, y)-.07), y, z) @ u); b.lathe([(.017, 0), (0, .015)], ax='z', seg=5, mat='grey'); b.pop(); b.push(T(q*(XS(z, y)), y, z-.07 if z > 0 else z-.03) @ RY(q*(pi/2-.46 if z > .1 else pi/2))); b.lathe([(.017, 0), (0, .015)], ax='z', seg=5, mat='grey'); b.pop()
        for z in (.72, .2):
            for k in range(8 if z > .5 else 6): y = .52+.2*k; b.push(T(q*XS(z, y), y, z) @ RY(q*(pi/2-.46))); b.lathe([(.017, 0), (0, .015)], ax='z', seg=5, mat='grey'); b.pop()
        # the sighting port, a tall slot up the bend, its flaps on their hinges; the grab rail, the treads up her face
        x = q*.86; pr = [p for p in PR if 1.3 < p[1] < 2.25]; b.tube([(x, y+.006, z+.006) for z, y in pr], 1, mat='black', sq=(.2, .02)); [b.tube([(x+u*.125, y+.014, z+.014) for z, y in pr], 1, mat='grey', sq=(.035, .035)) for u in (-1, 1)]
        for (z, y), a, h in ((pr[0], .12, .36), (pr[-1], -.95, .3)): b.push(T(x, y, z+.03) @ RX(a if a > 0 else -1.15)); b.box(.29, h, .03, 0, -h/2 if a > 0 else h/2, .03, .012, 'grey'); b.box(.2, h-.1, .02, 0, -h/2 if a > 0 else h/2, .052, .008, 'grey'); b.cyl(.018, .3, 0, 0, .03, 'x', 7, .004, 'dark'); b.pop()
        b.tube([(q*1.06, 1.42, 1.5), (q*1.06, 1.45, 1.59), (q*1.06, 1.62, 1.5), (q*1.06, 1.6, 1.41)], .016, 5, 'dark')
        for y in (.58, 1.0): z = 1.612 if y < .9 else 1.59; b.box(.24, .03, .13, q*1.0, y, z+.06, .01, 'dark'); b.side([(z, y-.08), (z+.1, y), (z, y)], .02, q*1.09, mat='dark')
        # frames bent to the shield inside it
        for x_ in (.68, 1.16): b.tube([(q*min(x_, XS(*p)-.06), p[1]-N_[i][1]*.07, p[0]-N_[i][0]*.07) for i, p in enumerate(PR)], 1, mat='grey', sq=(.03, .08))
        b.tube([(q*(XS(z, 1.98)-.04), 1.98, z) for z in (.9, .3, -.2, -.68)], .022, 5, 'grey')
        # the carriage's side: a tall frame narrowing to its trunnion, the bearing's cap over it
        b.side([(tz-.62, PF), (tz+.62, PF), (tz+.34, ty-.12), (tz+.2, ty+.13), (tz-.2, ty+.13), (tz-.36, ty-.12)], .09, q*.64, holes=[[(tz+.17*math.cos(t), .82+.2*math.sin(t)) for t in [2*pi*k/14 for k in range(14)]]], mat='grey', c=.012); b.lathe([(.17, 0), (.17, .05), (.12, .08), (.12, .13), (0, .14)], q*.68, ty, tz, 'x' if q > 0 else '-x', 22, 'grey'); b.bolts(6, .14, q*.73, ty, tz, 'x' if q > 0 else '-x', r=.014)
        [b.tube([(q*.69, PF+.02, tz+u*.6), (q*.69, ty-.14, tz+u*.34)], 1, mat='grey', sq=(.05, .06)) for u in (-1, 1)]; b.box(.24, .5, .34, q*.84, .92, tz+.06, .04, 'grey')
        # the layer's (or trainer's) place: his seat on its post, his handles, the receiver before him, the telescope on its arm
        b.tube([(q*.98, PF, .62), (q*.98, .86, .62)], .045, 9, 'grey'); b.lathe([(0, 0), (.1, 0), (.19, .05), (.2, .08), (.13, .1), (0, .085)], q*.98, .86, .62, 'y', 18, 'dark'); b.beam((q*.98, PF, 1.24), (q*.98, 1.2, 1.38), .09, .1, 'grey'); b.box(.3, .42, .28, q*.98, 1.3, 1.36, .05, 'grey', RX(.22)); b.lathe([(.1, 0), (.1, .02), (0, .024)], q*.98, 1.33, 1.2, '-z', 14, 'white'); b.lathe([(.15, 0), (.15, .1), (.05, .12), (0, .12)], q*.8, 1.18, 1.02, 'x' if q > 0 else '-x', 16, 'grey'); [b.tube([(q*.92, 1.18, 1.02), (q*.95, 1.18+u*.15, 1.02+u*.05), (q*1.07, 1.18+u*.15, 1.02+u*.05)], .018, 6, 'dark') for u in (-1, 1)]
        b.tube([(q*.72, ty-.02, tz+.25), (q*.86, ty-.06, .5), (q*.86, ty-.1, .78)], .04, 8, 'grey'); b.lathe([(.05, -.24), (.05, .12), (.066, .16), (.066, .24), (0, .24)], q*.86, ty-.02, .84, 'z', 14, 'dark')
        # the fuze setter's box and tray out behind, its roller, his seat
        b.box(.62, .34, .72, q*1.1, PF+.17, -1.1, .03, 'grey'); b.box(.4, .24, .016, q*1.1, PF+.17, -1.466, .006, 'grey'); [b.cube(.05, .06, .02, q*1.1+e*.2, PF+.22, -1.475, 'dark') for e in (-1, 1)]; b.box(.34, .06, 1.02, q*1.1, PF+.38, -1.16, .02, 'grey')
        for z in (-.8, -1.06, -1.34): b.box(.26, .13, .06, q*1.1, PF+.47, z, .015, 'grey'); b.lathe([(.08, -.05), (.05, 0), (.08, .05)], q*1.1, PF+.56, z, 'x', 12, 'brass')
        b.lathe([(.17, -.12), (.17, .1), (.09, .16), (0, .16)], q*1.1, PF+.62, -.62, 'z', 18, 'grey'); b.handwheel(.13, q*1.32, PF+.62, -.62, ax='x', mat='dark'); b.tube([(q*1.52, PF, .02), (q*1.52, .84, .02)], .04, 8, 'grey'); b.lathe([(0, 0), (.1, 0), (.18, .05), (.19, .08), (0, .085)], q*1.52, .84, .02, 'y', 16, 'dark')
        # the gun
        x = q*.275
        g.lathe([(0, -.6), (.14, -.6), (.15, -.5), (.152, .74), (.146, .78), (.146, 2.02), (.14, 2.06), (.122, 2.075), (.119, 2.12), (.094, 3.4), (.089, 3.5), (.089, 3.66), (.082, 3.675), (.0525, 3.675), (.051, 3.6), (.05, 3.1), (0, 3.1)], x, ty, tz, 'z', 28, 'grey'); [g.ring(r, .009, x, ty, tz+z, 'z', 26, 5, 'grey') for z, r in ((.95, .149), (1.98, .149), (2.12, .121))]
        # its breech ring, square at the corners cut off, the loading way open in its back; the lever, the cylinders over and under
        w, h0, h1 = .235, -.36, .24; c = [(-w, h0), (w, h0), (w, h1-.09), (w-.08, h1), (.09, h1), (.09, -.02)]+[(.09*math.cos(t), -.02-.09*math.sin(t)) for t in [pi*k/8 for k in range(1, 8)]]+[(-.09, -.02), (-.09, h1), (-w+.08, h1), (-w, h1-.09)]
        g.plate(c, .34, m=T(x, ty, tz-.99), c=.012, mat='gun'); g.plate(rrect(-w, h0, w, h1, .07, 3), .3, m=T(x, ty, tz-.68), c=.01, mat='gun'); g.lathe([(.088, 0), (0, .0)], x, ty-.02, tz-.835, '-z', 16, 'dark')
        g.tube([(x+q*.15, ty+.12, tz-1.17), (x+q*.15, ty+.12, tz-1.24), (x+q*.15, ty-.12, tz-1.24), (x+q*.15, ty-.12, tz-1.17)], .014, 6, 'brass'); g.box(.09, .34, .14, x+q*.29, ty-.02, tz-.92, .02, 'gun'); g.lathe([(.06, -.09), (.06, .09), (0, .1)], x+q*.3, ty-.22, tz-1.0, 'z', 12, 'brass')
        g.lathe([(0, -.98), (.075, -.96), (.085, -.92), (.085, -.3), (.07, -.26), (.06, .52), (0, .54)], x, ty+.34, tz, 'z', 16, 'grey'); g.lathe([(0, -.66), (.09, -.64), (.1, -.6), (.1, .5), (.08, .58), (0, .59)], x, ty-.3, tz, 'z', 16, 'grey')
        g.box(.1, .5, .5, q*.53, ty+.02, tz-.1, .03, 'grey'); g.lathe([(.12, 0), (.12, .06), (0, .07)], q*.58, ty, tz, 'x' if q > 0 else '-x', 18, 'grey'); g.tube([(q*.5, ty+.3, tz-.5), (q*.5, ty+.44, tz-.75), (q*.42, ty+.46, tz-.98)], .02, 6, 'dark'); [g.lathe([(.055, 0), (.055, .02), (0, .025)], q*.585, ty+u, tz-.24, 'x' if q > 0 else '-x', 12, 'dark') for u in (-.16, .18)]
    # the cradle about the pair, its guard over the rams, the toothed arc under it, the rib between them over the port
    g.box(1.0, .4, 1.16, 0, ty, tz+.12, .08, 'grey'); g.box(.92, .2, .96, 0, ty+.27, tz+.02, .06, 'grey'); [g.box(1.04, .44, .06, 0, ty, tz+z, .02, 'grey') for z in (-.36, .66)]; g.box(.5, .05, .7, 0, ty+.4, tz-.1, .02, 'grey'); [g.lathe([(.04, 0), (.04, .02), (0, .025)], u*.16, ty+.42, tz+v, 'y', 10, 'grey') for u in (-1, 1) for v in (-.36, .16)]
    g.side([(tz+.3*math.cos(t)+(0), ty-.1-.62*math.sin(t)) for t in [lerp(.35, pi-.35, k/10) for k in range(11)]], .07, 0, mat='dark')
    b.tube([(0, y+.006, z+.006) for z, y in PR[SILL:BACK+1]], 1, mat='grey', sq=(.09, .05)); b.box(OP*2+.1, .05, .06, 0, PR[SILL][1], PR[SILL][0]+.02, .012, 'grey')
    b.box(1.18, .12, 1.1, 0, PF+.06, tz, .03, 'grey'); b.box(.5, .5, .34, 0, .74, tz+.42, .06, 'grey'); b.box(.56, .3, .3, 0, .6, tz-.44, .05, 'grey'); b.tube([(.2, .5, tz-.6), (.34, .7, tz-.72), (.5, .72, tz-.7), (.62, .6, tz-.6)], .025, 6, 'dark')
    return ty, tz


def case152(b, g):
    """The 6-inch Mark VII in its casemate: a round armoured shield that trains with the gun, its lap plates and rivets, the gun's
    port cut up it, a sighting port either side with its shutter thrown open, the long built-up barrel."""
    ty, tz = 1.12, .55; R = 1.62; H = 2.16
    b.lathe([(0, 0), (R+.03, 0), (R+.03, .07), (R, .09), (R, H-.1), (R+.03, H-.08), (R+.03, H), (0, H+.03)], ax='y', seg=72, mat='grey')
    for v in (.34, H-.3): b.ring(R+.004, .013, 0, v, 0, 'y', 72, 5, 'grey')
    for a in (-1.5, -1.02, 1.02, 1.5): b.push(RY(a)); b.box(.2, H-.26, .03, 0, H/2, R+.005, .008, 'grey'); [b.lathe([(.02, 0), (0, .018)], e, .28+.2*k, R+.02, 'z', 6, 'grey') for e in (-.065, .065) for k in range(9)]; b.pop()
    # the port and its thick frame, black inside, the shutters of the sights
    b.box(.62, 1.28, .12, 0, ty+.12, R-.01, .05, 'grey'); b.box(.46, 1.1, .04, 0, ty+.12, R+.045, .03, 'black'); b.box(.74, .06, .26, 0, ty+.8, R+.06, .02, 'grey')
    for q in (-1, 1):
        b.push(RY(q*.52)); b.box(.4, .34, .09, 0, ty+.28, R+.0, .03, 'grey'); b.box(.27, .2, .03, 0, ty+.28, R+.045, .02, 'black'); b.box(.42, .035, .28, 0, ty+.49, R+.12, .01, 'grey', RX(-.35)); b.pop()
        b.push(RY(q*.98)); [b.tube([(-.16, ty-.5+.42*k, R-.02), (-.16, ty-.5+.42*k, R+.1), (.16, ty-.5+.42*k, R+.1), (.16, ty-.5+.42*k, R-.02)], .016, 5, 'rail') for k in range(3)]; b.pop()
    g.lathe([(0, .3), (.3, .3), (.3, .98), (.285, 1.04), (.262, 1.06), (.258, 1.9), (.242, 1.94), (.205, 2.0), (.2, 3.0), (.166, 4.4), (.146, 5.0), (.152, 5.1), (.152, 5.26), (.142, 5.28), (.079, 5.28), (.077, 5.15), (.076, 4.4), (0, 4.4)], 0, ty, tz, 'z', 32, 'grey'); [g.ring(r, .012, 0, ty, tz+z, 'z', 30, 5, 'grey') for z, r in ((1.5, .262), (2.02, .206), (3.02, .201))]
    g.lathe([(.36, .92), (.38, 1.0), (.38, 1.1), (.3, 1.14)], 0, ty, tz, 'z', 28, 'grey')
    return ty, tz


def pompom8(b, g):
    """The Mark VI pom-pom: eight barrels in two rows, flash guards on their muzzles, the guns' bodies side by side in their great cradle, the
    magazines' curved cheeks outboard with the belts in them, the crew's platform and rails, open to the sky."""
    ty, tz = 1.78, .06
    b.lathe([(0, 0), (1.95, 0), (1.95, .08), (1.86, .13), (0, .13)], ax='y', seg=64, mat='grey'); b.bolts(36, 1.88, 0, .1, 0, r=.02); b.lathe([(1.35, .13), (1.32, .24), (1.18, .3), (0, .3)], ax='y', seg=48, mat='grey'); [b.box(.4, .02, 1.1, q*1.62, .14, 0, .008, 'dark') for q in (-1, 1)]
    circ_ = lambda z, y, r, n=18: [(z+r*math.cos(t), y+r*math.sin(t)) for t in [2*pi*k/n for k in range(n)]]
    for q in (-1, 1):
        o = [(-.98, .3), (.98, .3), (.92, .5)]+[(.38*math.sin(t)+.02, ty+.38*math.cos(t)) for t in [1.9, 1.5, 1.1, .7, .35, 0, -.35, -.7, -1.1, -1.5, -1.9]]+[(-.92, .5)]
        b.side(o, .09, q*1.36, holes=[circ_(.0, .92, .24), circ_(.5, .62, .13), circ_(-.5, .62, .13)], mat='grey', c=.012); b.tube([(q*1.41, y, z) for z, y in o], .022, 6, 'grey', closed=True); b.lathe([(.26, 0), (.26, .06), (.19, .12), (.12, .15), (.12, .2), (0, .21)], q*1.4, ty, tz-.04, 'x' if q > 0 else '-x', 28, 'grey'); b.bolts(8, .22, q*1.46, ty, tz-.04, 'x' if q > 0 else '-x', r=.017)
        # the layer's place: seat, footrest, handwheels, the open ring sight on its post
        b.tube([(q*1.45, .3, -.45), (q*1.68, .42, -.5), (q*1.72, .74, -.5)], .045, 8, 'grey'); b.box(.42, .07, .4, q*1.74, .78, -.5, .032, 'dark'); b.box(.4, .32, .055, q*1.74, 1.05, -.72, .025, 'dark'); b.box(.3, .6, .32, q*1.7, .98, .36, .06, 'grey'); b.handwheel(.18, q*1.7, 1.12, .14, ax='z', mat='dark'); b.handwheel(.14, q*1.9, .98, .36, ax='x', mat='dark'); b.lathe([(.08, 0), (.08, .015), (0, .02)], q*1.7, 1.22, .195, '-z', 14, 'white')
        b.tube([(q*1.7, 1.26, .4), (q*1.7, 2.0, .42), (q*1.62, 2.14, .42)], .022, 7, 'dark'); [b.ring(r, .009, q*1.62, 2.3, .42, 'z', 26, 5, 'dark') for r in (.06, .12, .18)]; [b.rod((q*1.62+.18*math.cos(a), 2.3+.18*math.sin(a), .42), (q*1.62-.18*math.cos(a), 2.3-.18*math.sin(a), .42), .006, 4, 'dark') for a in (0, pi/2)]
        b.tube([(q*1.88, .1, -.95), (q*1.9, 1.05, -.98), (q*1.6, 1.08, -1.4), (q*1.0, 1.08, -1.72), (q*.45, 1.08, -1.82), (q*.45, .1, -1.8)], .023, 6, 'rail'); b.tube([(q*1.89, .6, -.96), (q*1.6, .62, -1.4), (q*1.0, .62, -1.72), (q*.45, .62, -1.82)], .016, 5, 'rail'); [b.rod((q*x, .1, z), (q*x, 1.08, z), .02, 5, 'rail') for x, z in ((1.6, -1.4), (1.0, -1.72))]
        # the magazine: a curved cheek, its belts of rounds showing over the lip
        C = [(tz-.62, ty-.36), (tz-.68, ty+.16), (tz-.6, ty+.4), (tz-.4, ty+.52), (tz+.24, ty+.52), (tz+.42, ty+.42), (tz+.48, ty+.2), (tz+.44, ty-.36)]; g.side(C, .42, q*1.04, mat='grey', c=.03); g.tube([(q*1.262, y, z) for z, y in C], .018, 5, 'grey', closed=True); [g.box(.02, .62, .05, q*1.262, ty+.04, tz-.1+e, .006, 'grey') for e in (-.36, -.12, .12, .36)]
        for k in range(9): z = tz-.42+.085*k; g.lathe([(0, 0), (.026, .01), (.026, .2), (.018, .24), (0, .31)], q*.9, ty+.56, z, 'x' if q > 0 else '-x', 8, 'brass')
        for x in (.19, .545):
            for y in (-.21, .21):
                X, Y, e = q*x, ty+y, .3 if x < .3 else 0; g.box(.25, .32, .95+e, X, Y, tz-.22+e/2, .06, 'gun'); g.box(.16, .2, .3, X, Y, tz-.8, .05, 'gun'); g.lathe([(.05, 0), (.05, .06), (0, .07)], X, Y, tz-.94, '-z', 12, 'dark')
                g.lathe([(.12, .26), (.12, .36), (.105, .38), (.105, 1.42), (.118, 1.44), (.118, 1.58), (.1, 1.6), (.062, 1.62)], X, Y, tz+e, 'z', 22, 'black'); g.lathe([(.056, 1.6), (.052, 2.0)], X, Y, tz+e, 'z', 16, 'gun'); g.lathe([(.054, 1.94), (.062, 1.95), (.062, 2.08), (.124, 2.5), (.128, 2.52), (.118, 2.52), (.05, 2.12), (.024, 2.1), (0, 2.1)], X, Y, tz+e, 'z', 22, 'black'); g.bolts(8, .085, X, Y, tz+1.6+e, 'z', r=.011)
                g.tube([(X, Y+.1, tz+1.5+e), (X, Y+.15, tz+1.44+e), (X, Y+.15, tz+.7), (X, Y+.1, tz+.6)], .013, 5, 'dark')                      # its cooling water's pipe
    # the cradle's round-cornered frames, before and behind the guns, and the cover over their bodies
    for z, d in ((tz+.3, .12), (tz-.28, .08)): g.plate(rrect(-.84, -.5, .84, .5, .16, 6), d, m=T(0, ty, z), c=.02, mat='grey')
    g.box(1.46, .06, .84, 0, ty+.5, tz-.08, .028, 'grey'); [g.cyl(.028, 1.4, 0, ty+.545, tz+e, 'x', 8, .006, 'dark') for e in (-.3, .18)]; g.lathe([(0, -.86), (.13, -.86), (.15, -.8), (.15, .8), (.13, .86), (0, .86)], 0, ty-.56, tz+.04, 'x', 20, 'grey')
    b.box(1.5, .5, .5, 0, .54, -1.0, .09, 'grey'); b.lathe([(.2, -.5), (.23, -.46), (.23, .46), (.2, .5), (0, .5)], 0, .58, .82, 'x', 22, 'grey'); b.tube([(.6, .58, .82), (.9, .58, .7), (1.2, .7, .4)], .04, 8, 'dark')
    return ty, tz


def gun20(g, x, ty, tz, side=1):
    """An Oerlikon: its body, its recoil spring in coils round the barrel, the drum on top, the trigger's grips."""
    g.box(.13, .17, .82, x, ty, tz-.12, .035, 'gun'); g.box(.1, .12, .26, x, ty, tz-.62, .03, 'gun'); g.lathe([(0, .26), (.07, .28), (.07, .36), (.045, .38), (.045, .92), (.036, .95), (.032, 1.55), (.026, 1.95), (.04, 1.99), (.044, 2.1), (.036, 2.14), (.016, 2.14), (.015, 2.0), (0, 2.0)], x, ty, tz, 'z', 18, 'gun')
    g.tube([(x+.062*math.cos(t), ty+.062*math.sin(t), tz+.39+.5*t/(2*pi*9)) for t in [2*pi*9*k/108 for k in range(109)]], .011, 4, 'dark')
    g.lathe([(0, -.13), (.17, -.13), (.195, -.11), (.2, -.06), (.2, .1), (.185, .13), (.12, .14), (.12, .16), (0, .165)], x, ty+.29, tz-.02, 'z', 30, 'gun'); [g.lathe([(.202, z-.012), (.208, z), (.202, z+.012)], x, ty+.29, tz-.02, 'z', 30, 'gun') for z in (-.03, .06)]; g.tube([(x-.09, ty+.29, tz+.15), (x, ty+.33, tz+.19), (x+.09, ty+.29, tz+.15)], .014, 6, 'dark')
    g.tube([(x+side*.07, ty+.06, tz+.3), (x+side*.13, ty+.12, tz+.32), (x+side*.13, ty+.34, tz+.34)], .012, 5, 'dark'); g.ring(.09, .006, x+side*.13, ty+.44, tz+.34, 'z', 20, 4, 'dark'); g.ring(.045, .005, x+side*.13, ty+.44, tz+.34, 'z', 14, 4, 'dark'); g.rod((x+side*.13, ty+.35, tz+.34), (x+side*.13, ty+.53, tz+.34), .004, 4, 'dark')


def curved_shield(p, x, y, z, w, h, r, notch, th=.018):
    """A light gun's shield: two leaves of bent plate either side of the slot the barrel works in, their corners round."""
    for q in (-1, 1):
        n, m = 10, 8; a0, a1 = notch/r, w/r
        def at_(i, j, k): a = lerp(a0, a1, i/n); t = i/n; hi = h*(1-.16*max(0, (t-.45)/.55)**2.2); lo = -h*.9*(1-.24*max(0, (t-.45)/.55)**2.2); return (x+q*k*math.sin(a), y+lerp(lo, hi, j/m), z+k*math.cos(a)-r)
        for k, f in ((r, 1), (r-th, -1)): V = [at_(i, j, k) for j in range(m+1) for i in range(n+1)]; F = [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(m) for i in range(n)]; p.add(V, F if (q > 0) == (f > 0) else [t[::-1] for t in F], 'grey')
        p.tube([at_(i, 0, r-th/2) for i in range(n+1)]+[at_(n, j, r-th/2) for j in range(1, m)]+[at_(i, m, r-th/2) for i in range(n, -1, -1)]+[at_(0, j, r-th/2) for j in range(m-1, 0, -1)], .014, 5, 'grey', closed=True); [p.lathe([(.014, 0), (0, .012)], *at_(i, j, r), 'z', 6, 'grey') for i in (3, 7) for j in (2, 6)]


def oerlikon(b, g):
    """The 20 mm Oerlikon, Mark IIA: a cone of a pedestal with its rising head, the bent shield, the gunner's shoulder pieces and strap."""
    ty, tz = 1.42, .06
    b.lathe([(0, 0), (.42, 0), (.42, .035), (.36, .05), (.27, .12), (.2, .5), (.17, .82), (.2, .85), (.2, .93), (.13, .96), (.12, 1.18), (0, 1.18)], ax='y', seg=36, mat='grey'); b.bolts(10, .385, 0, .035, 0, r=.018); b.handwheel(.13, .27, .78, 0, ax='x', mat='dark'); b.rod((.1, .78, 0), (.27, .78, 0), .02, 7, 'dark')
    for q in (-1, 1): b.side([(-.1, 1.1), (.18, 1.1), (.16, ty+.02), (.1, ty+.09), (.02, ty+.09), (-.04, ty+.02)], .035, q*.12, mat='grey', c=.008); b.lathe([(.05, 0), (.05, .035), (0, .04)], q*.135, ty, tz, 'x' if q > 0 else '-x', 14, 'dark')
    b.lathe([(.14, 0), (.14, .04), (0, .04)], 0, 1.1, 0, 'y', 20, 'grey'); gun20(g, 0, ty, tz); curved_shield(g, 0, ty+.06, tz+.5, .62, .52, 1.3, .1)
    for q in (-1, 1):
        g.tube([(q*.05, ty-.04, tz-.5), (q*.17, ty-.05, tz-.66), (q*.2, ty-.06, tz-.95), (q*.2, ty+.02, tz-1.05)], .022, 7, 'dark'); g.tube([(q*.2, ty-.16, tz-1.02), (q*.21, ty-.02, tz-1.09), (q*.2, ty+.12, tz-1.0), (q*.19, ty+.17, tz-.88)], 1, mat='dark', sq=(.09, .035)); g.rod((q*.09, ty+.02, tz+.1), (q*.42, ty+.12, tz+.4), .013, 5, 'grey'); g.rod((q*.09, ty-.05, tz+.1), (q*.42, ty-.26, tz+.38), .013, 5, 'grey')
    g.tube([(-.2, ty-.1, tz-1.05), (0, ty-.14, tz-1.24), (.2, ty-.1, tz-1.05)], 1, mat='canvas', sq=(.012, .06))
    return ty, tz


def oerlikon2(b, g):
    """The twin Oerlikon, Mark V, worked by power: a pedestal with its gunner sat in the middle behind a tall curved shield, a gun at either hand."""
    ty, tz = 1.5, .12
    b.lathe([(0, 0), (.86, 0), (.86, .05), (.8, .09), (0, .09)], ax='y', seg=44, mat='grey'); b.bolts(18, .82, 0, .07, 0, r=.018); b.lathe([(.5, .09), (.46, .2), (.42, .5), (.46, .56), (0, .56)], ax='y', seg=36, mat='grey'); b.box(.5, .4, .46, 0, .72, .18, .08, 'grey')
    for q in (-1, 1): b.side([(-.2, .5), (.42, .5), (.3, ty+.02), (.22, ty+.1), (.02, ty+.1), (-.06, ty+.02)], .06, q*.3, holes=[[(.12+.1*math.cos(t), .86+.1*math.sin(t)) for t in [2*pi*k/12 for k in range(12)]]], mat='grey', c=.01); b.lathe([(.09, 0), (.09, .05), (.05, .07), (0, .08)], q*.33, ty, tz, 'x' if q > 0 else '-x', 20, 'grey'); b.box(.16, .04, .34, q*.2, .16, .62, .015, 'dark'); b.box(.3, .3, .24, q*.62, .3, -.3, .05, 'grey')
    b.box(.42, .07, .4, 0, .92, -.42, .03, 'dark'); b.box(.42, .42, .06, 0, 1.18, -.66, .028, 'dark'); b.tube([(0, .5, -.2), (0, .86, -.4)], .05, 9, 'grey'); b.tube([(-.16, 1.06, -.05), (-.16, 1.2, -.12), (.16, 1.2, -.12), (.16, 1.06, -.05)], .018, 6, 'dark')
    for q in (-1, 1): gun20(g, q*.52, ty, tz, -q)
    g.lathe([(.055, -.6), (.055, .6), (0, .6)], 0, ty, tz, 'x', 16, 'grey') ; curved_shield(b, 0, 1.36, .82, .44, .66, 1.05, .0); b.box(.34, .2, .03, 0, 1.58, .835, .01, 'glass'); [b.rod((q*.3, .9, .3), (q*.32, 1.2, .72), .018, 6, 'grey') for q in (-1, 1)]
    return ty, tz


KINDS = {'c152n': (case152, 1), 't343r': (turret343, 2), 't343p': (turret343p, 2), 'h102n': (twin102, 2), 'pp8n': (pompom8, 8), 'aa1n': (oerlikon, 1), 'aa2n': (oerlikon2, 2)}
