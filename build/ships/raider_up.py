"""Steel Currents: Naval Battles. What the Hagen and the Hildebrand carry alike (Remodeled), traced off the owner's pictures of the two: the long houses with white shoulders
and floats strapped up them, the ball directors on their stalks, the big funnels with a raked dark cap and its uptakes in it, the knee-jibbed cranes, the boats on a deck
of beams over the waist, the after control. Each ship gives the places. Metres: z from her middle, y from her waterline; `s` is +1 to port."""
from common import *
from scharnhorst_up import at_, deck_, plate_, rail_, oval_, stack, hoop, ladder, ringbuoy, boom
from kurfurst_up import grid, arc, eye, along, louvre
from hannover_up import both, X_, beads, M_, boxes, reel, chest, pane, motorboat
from traced import body
S2_ = (1, -1)


def dome(p, x, y0, yc, z, r, rs, arms=True):
    """a ball director: a stalk, a girdle, the ball with a deep notch cut in each side of its brow and the finder's tube standing out of it fore and aft"""
    s = 1 if x > 0 else -1; a0 = -math.acos((rs+.12)/r)
    p.lathe([(rs, y0), (rs, yc+r*math.sin(a0)-.3), (rs+.12, yc+r*math.sin(a0)-.2), (rs+.12, yc+r*math.sin(a0)+.04)], x, 0, z, 'y', 52, 'grey'); [p.ring(rs+.01, .028, x, lerp(y0, yc-r, t), z, 'y', 52, 5, 'grey') for t in (.3, .62)]
    n, m = 72, 36
    def pt(a, t):
        q = [r*math.cos(a)*math.sin(t), r*math.sin(a), r*math.cos(a)*math.cos(t)]
        if q[1] > .5 and abs(q[2]) > .55: k = min(1, (q[1]-.5)/.05)*min(1, max(0, (abs(q[2])-.55)/.12)); w = max(0, 1-(abs(q[0])/.72)**4)*(1 if q[1] < 1.3 else max(0, 1-(q[1]-1.3)/.4)); d = k*w*max(0, math.hypot(q[0], q[2])-1.12); h = math.hypot(q[0], q[2]); q[0] *= (h-d)/h; q[2] *= (h-d)/h
        return x+q[0], yc+q[1], z+q[2]
    A_ = [lerp(a0, pi/2-.02, i/m) for i in range(m+1)]; V = [pt(a, 2*pi*j/n) for a in A_ for j in range(n)]; p.add(V, [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j) for i in range(m) for j in range(n)]+[tuple(range(m*n, (m+1)*n))], 'grey')
    if arms:
        for e in S2_: p.lathe([(.27, .9), (.27, r-.25), (.31, r-.23), (.31, r+.2), (.25, r+.23), (0, r+.2)], x, yc+.92, z, 'z' if e > 0 else '-z', 26, 'grey'); p.lathe([(.13, -.03), (.13, .05), (0, .05)], x+s*.31, yc+.92, z+e*(r+.0), X_(s)[0] if s > 0 else '-x', 14, 'glass')
    p.lathe([(.13, 0), (.13, .22), (.07, .3), (.05, .62), (0, .62)], x, yc+r-.03, z, 'y', 12, 'grey')


def carley(p, M, l=2.85, w=1.45, r=.2):
    "an oval float flat on its back: a fat canvas tube, a net floor hung in it with its paddles and breaker, lashed down on the cross"
    a, b = w/2-r, l/2-r; c = a*.98; q = [(sx*(a-c)+c*math.sin(t0*pi/2+pi/2*k/7), sz*(b-c)+c*math.cos(t0*pi/2+pi/2*k/7)) for sx, sz, t0 in ((1, 1, 0), (1, -1, 1), (-1, -1, 2), (-1, 1, 3)) for k in range(8)]
    with p.at(M):
        p.tube([(x, r, z) for x, z in q], r, 12, 'canvas', closed=True); h = lambda z: a if abs(z) < b-c else a-c+math.sqrt(max(0, c*c-(abs(z)-b+c)**2))
        for i in range(1, 17): z = lerp(-b, b, i/17); p.beam((-h(z), .1, z), (h(z), .1, z), .025, .025, 'wood')
        for i in range(1, 8): x = lerp(-a, a, i/8); u = b-c+math.sqrt(max(0, c*c-max(0, abs(x)-a+c)**2)); p.beam((x, .1, -u), (x, .1, u), .025, .025, 'wood')
        p.prism([(x*.97, z*.97) for x, z in q], .02, .05, 'dark'); p.box(.3, .18, .46, .1, .2, -.25, .05, 'wood'); p.beam((-.22, .16, -.7), (-.16, .16, .75), .07, .05, 'wood')
        for e in (-.5, .5): z = e*l*.56; u = h(z)+r+.02; p.tube([(-u, .0, z), (-u+.05, .32, z), (-u+.32, .42, z), (u-.32, .42, z), (u-.05, .32, z), (u, .0, z)], .024, 5, 'lino')
        p.tube([(-a*.6, .41, -l*.28), (a*.6, .41, l*.28)], .024, 5, 'lino')


def side_house(A, s, za, zf, roof, x0=9.1, ye=9.45, x1=7.3, yr=11.45, rafts=(), lash=.42, y0=5.55, rake=0.0):
    "one side of a long house: an upright wall, a pale shoulder laid back from it to the flat roof, the floats strapped up the shoulder"
    R = [[(s*1.0, y0, z), (s*x0, y0, z), (s*x0, ye, z+d*.3), (s*x1, yr, z+d), (s*1.0, yr, z+d)] for z, d in ((za, rake), (zf, 0))]; body(A, R); A.tube([(s*(x0+.01), ye, za+rake*.3), (s*(x0+.01), ye, zf)], .05, 6, 'grey'); A.tube([(s*x1, yr, za+rake), (s*x1, yr, zf)], .05, 6, 'grey')
    [A.tube([(s*(x0+.005), v, za), (s*(x0+.005), v, zf)], .024, 4, 'grey') for v in (y0+1.7, ye-.85)]; A.tube([(s*(x0+.01), y0+.3, za), (s*(x0+.01), y0+.3, zf)], .05, 5, 'dark')
    g = math.atan2(yr-ye, x0-x1); c = Vector((s*(x0+x1)/2, (ye+yr)/2, 0)); nrm = Vector((s*math.sin(g), math.cos(g), 0))
    for z in rafts: carley(A, T(*(c+nrm*.03+Vector((0, 0, z)))) @ RZ(-s*g) @ RY(s*(pi/2+lash*1.9)))


def cap_ring(z0, a, b, yl, n, k=1.0, dx=0.0, sq=.08): return [(x, yl(z), z) for x, z in oval_(a*k+dx, b*k+dx, z0, sq, n)]
def funnel(A, F, y0, yr, cap, pipes, ribs=False, sq=.08, n=92, bands=(), skirt=None):
    """a big oval funnel. F: its middle, half its breadth, half its length; y0 its foot, yr its pale ring; cap = (height at the front lip, at the after lip, half breadth, half
    length, middle) of the raked mouth; pipes: (x, z, r) of the uptakes standing in it, one as long as it is broad if r is a pair"""
    z, a, b = F; yf, ya, ca, cb, cz = cap; S = lambda rows, mat='grey': stack(A, rows, z, mat, sq=sq, n=n, caps=False)
    if skirt: S([(y0, a+skirt, b+skirt, 0), (y0+.32, a+skirt*.35, b+skirt*.35, 0), (y0+.5, a, b, 0)])
    S([(y0+(.5 if skirt else 0), a, b, 0)]+[(lerp(y0+.5, yr-.34, i/6), a, b, 0) for i in range(1, 7)]); S([(yr-.34, a, b, 0), (yr-.3, a+.16, b+.16, 0), (yr-.24, a+.2, b+.2, 0), (yr+.18, a+.2, b+.2, 0), (yr+.24, a+.14, b+.14, 0), (yr+.27, a-.02, b-.02, 0)], 'canvas')
    yb = yr+1.1; S([(yr+.25, a-.02, b-.02, 0), (yb-.2, a-.02, b-.02, 0), (yb-.14, a+.1, b+.1, 0), (yb+.06, a+.12, b+.12, 0), (yb+.12, a+.02, b+.02, 0)]); [hoop(A, a+.01, b+.01, z, v, .026, sq) for v in bands]
    o = lambda c: lerp(ya, yf, min(1, max(0, (c-(cz-cb))/(2*cb)))); N = n
    def ring_(t, da=0.0, dy=0.0):
        P0, P1 = oval_(a+.02+da, b+.02+da, z, sq, N), oval_(ca+da, cb+da, cz, sq, N); return [(lerp(x0, x1, t), lerp(yb+.1, o(c1)+dy, t), lerp(c0, c1, t)) for (x0, c0), (x1, c1) in zip(P0, P1)]
    A.loft([ring_(0), ring_(.3), ring_(.62), ring_(1), ring_(1, -.07), ring_(1, -.1, -.25), ring_(.55, -.14)], 'dark', caps=False); A.tube(ring_(1, .0), .06, 7, 'dark', closed=True); A.tube(ring_(.88, .03), .03, 5, 'dark', closed=True); A.tube(ring_(.45, .02), .025, 5, 'dark', closed=True)
    d = .95; lid = [(x, o(c)-d, c) for x, c in oval_(ca-.05, cb-.05, cz, sq, N)]; A.loft([lid, [(x, v-.12, c) for x, v, c in lid]], 'dark', caps=True)
    sl = (yf-ya)/(2*cb)
    for x, c, r in pipes:
        rx, rz = r if isinstance(r, tuple) else (r, r); m = 34; w = [(x+rx*math.sin(t), c+rz*math.cos(t)) for t in [2*pi*j/m for j in range(m)]]; h = lambda q, v, k=1.0: [(x+(a_-x)*k, o(c)-d+v-(c_-c)*(-.42 if rx == rz else -sl)*(1 if v > .05 else 0)+(sl*(c_-c) if v <= .05 else 0), c+(c_-c)*k) for a_, c_ in q]
        A.loft([h(w, -.02), h(w, .55), h(w, .58, .9), h(w, .06, .9)], 'dark', caps=False); A.add([(a_, v+.02, c_) for a_, v, c_ in h(w, .04, .92)], [tuple(range(m))], 'black')
    if ribs:
        for i, (x, c) in enumerate(oval_(a+.1, b+.1, z, sq, 64)):
            if i % 2 == 0: q = math.atan2(x/a**2, (c-z)/b**2); A.push(T(x, yr+.75, c) @ RY(q)); A.box(.09, .85, .22, 0, 0, 0, .02, 'grey'); A.pop()
    return o


def crane(C, s, x, z, y0, yd, knee, tip, out=True):
    "a boat crane: a plated column with a stage round its head, the winch house and its drums on that, a short king post; the jib two plated cheeks that climb to a knee and fall to the tip"
    X = s*x; r = .66; o = lambda k, v: [(X+k*a, v, z+k*b) for a, b in ((.55, 1), (1, .55), (1, -.55), (.55, -1), (-.55, -1), (-1, -.55), (-1, .55), (-.55, 1))]
    body(C, [o(r+.28, y0), o(r+.24, y0+.2), o(r, y0+.55), o(r, yd-1.0), o(r+.22, yd-.3), o(r+.55, yd)]); ladder(C, X, y0+.4, yd-.6, z-r, 'z-'); C.bolts(16, r+.2, X, y0+.2, z, r=.035)
    C.lathe([(1.35, 0), (1.42, .05), (1.42, .22), (1.35, .27), (0, .27)], X, yd, z, 'y', 44, 'grey'); y = yd+.27; fw = -1                                          # (her jib lies aft)
    C.box(1.35, 1.05, 1.7, X, y+.55, z-.1, .06, 'grey'); C.box(.9, .5, 1.1, X, y+1.25, z-.2, .06, 'grey'); [C.box(.12, .9, 1.1, X+e*.74, y+.6, z-.1, .03, 'grey') for e in S2_]
    for e, zz, rr in ((1, .78, .42), (-1, .78, .42), (1, -.2, .3)):
        C.lathe([(rr+.1, 0), (rr+.1, .06), (rr*.72, .08), (rr*.72, .5), (rr+.1, .52), (rr+.1, .58), (0, .58)], X+(.1 if e > 0 else -.1)+(e*.0), y+.62, z+zz, 'x' if e > 0 else '-x', 30, 'grey'); [C.beam((X+e*(.72), y+.62, z+zz), (X+e*.72, y+.62+rr*.95*math.cos(t), z+zz+rr*.95*math.sin(t)), .05, .06, 'grey') for t in [2*pi*i/6 for i in range(6)]]
    C.lathe([(.48, 0), (.44, .1), (.4, 3.9), (.5, 3.95), (.5, 4.2), (.36, 4.25), (0, 4.25)], X, y+1.0, z, 'y', 30, 'grey'); yt = y+5.25; [C.cyl(.42, .16, X+e*.2, yt+.2, z, 'x', 28, .03, 'grey') for e in S2_]; C.box(.62, .5, .3, X, yt, z, .05, 'grey'); C.rungs(X, y+1.9, yt-.4, z+.42, 'z+', .36, .33, .1)
    rail_(C, [(X+s*.3, z+1.25), (X+s*1.2, z+.6), (X+s*1.25, z-.5)], yd+.27, .95, .8)
    # a walk with a handwheel behind the post
    C.box(1.1, .08, .9, X, y+1.9, z-.95, .02, 'grey'); C.beam((X, y+1.1, z-.5), (X, y+1.86, z-1.2), .1, .12, 'grey'); rail_(C, [(X-.5, z-.6), (X-.5, z-1.35), (X+.5, z-1.35), (X+.5, z-.6)], y+1.94, .9, .6); C.handwheel(.26, X, y+2.6, z-1.1, 'z')
    H = Vector((X, y+.5, z-.9)); K = Vector((s*knee[0], knee[1], knee[2])); E = Vector((s*tip[0], tip[1], tip[2])); pts = [H, H.lerp(K, .3), H.lerp(K, .66), H.lerp(K, .93), K, K.lerp(E, .07), K.lerp(E, .5), E]; hs = [.2, .34, .44, .5, .5, .5, .4, .2]; w = .8; F = []
    n = len(pts)
    for i in range(n): a, b = pts[max(0, i-1)], pts[min(n-1, i+1)]; d = (b-a).normalized(); rt = d.cross(Vector((0, 1, 0))).normalized(); F.append((pts[i], rt, rt.cross(d).normalized(), hs[i]))
    for e in S2_: body(C, [[tuple(c+rt*(e*w/2+q*.05)+up*(v*h)) for q, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for c, rt, up, h in F])
    body(C, [[tuple(c+rt*(q*w/2)+up*(-h*.82+v*.03)) for q, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for c, rt, up, h in F])
    for a, b, m in ((H, K, 7), (K, E, 5)):
        for i in range(1, m): c = a.lerp(b, i/m); d = (b-a).normalized(); rt = d.cross(Vector((0, 1, 0))).normalized(); up = rt.cross(d).normalized(); h = .36; C.beam(tuple(c-rt*w*.5+up*h*.5), tuple(c+rt*w*.5+up*h*.5), .1, .14, 'grey')
    for c in (K, E): rt = F[4][1]; C.lathe([(.3, -.36), (.3, .36)], *tuple(c), 'x', 22, 'grey')
    for e in (-.22, .22): C.tube([(X+e, yt+.5, z), (K.x+e, K.y+.62, K.z+.2)], .022, 5, 'rail'); C.tube([(X+e, yt+.2, z-.2), (lerp(H.x, K.x, .9)+e, lerp(H.y, K.y, .9)+.55, lerp(H.z, K.z, .9))], .02, 5, 'rail'); C.tube([(K.x+e, K.y+.6, K.z), (E.x+e*.6, E.y+.3, E.z)], .022, 5, 'rail')
    q = K.lerp(E, .38); C.rod((q.x, q.y-.3, q.z), (q.x, q.y-.9, q.z), .03, 6, 'rail'); C.lathe([(.26, -.16), (.34, -.08), (.34, .08), (.26, .16), (0, .16)], q.x, q.y-1.1, q.z, 'x', 22, 'grey'); C.lathe([(0, -.16), (.26, -.16)], q.x, q.y-1.1, q.z, 'x', 22, 'grey'); C.tube([(q.x, q.y-1.4, q.z), (q.x, q.y-1.6, q.z+.02), (q.x, q.y-1.75, q.z+.14), (q.x, q.y-1.66, q.z+.26)], .05, 7, 'dark')
    # the folding gear housed on the column's outer face
    g = [(X+s*.1, yd-.5, z+r+.1), (X+s*.1, yd-.9, z+1.75), (X+s*.1, yd-3.0, z+1.0), (X+s*.1, yd-3.2, z+r)]
    for e in (-.35, .35): C.tube([(a+e, b, c) for a, b, c in g], .05, 7, 'grey')
    for (a, b, c) in (g[1], g[2], tuple(Vector(g[1]).lerp(Vector(g[2]), .5))): C.rod((a-.35, b, c), (a+.35, b, c), .035, 6, 'grey')


def boat_deck(A, x, y, za, zf, mat='deck', gap=None):
    "the deck her boats lie on across the waist: a thin plated deck on deep beams; `gap` is where a scout's fin stands on the catapult under its edge, and its edge beams stop short of that"
    o = [(-x, za), (x, za), (x, zf), (-x, zf)]; deck_(A, o, y, .12, mat)
    for e in (-1, -.5, 0, .5, 1):
        for a, b in (((za, gap-.55), (gap+.55, zf)) if gap is not None and abs(e) == 1 else ((za, zf),)): A.beam((e*(x-.12), y-.34, a), (e*(x-.12), y-.34, b), .14, .46, 'grey'); A.beam((e*(x-.12), y-.56, a), (e*(x-.12), y-.56, b), .32, .05, 'grey')
    n = 7
    for i in range(n+1): z = lerp(za+.1, zf-.1, i/n); k = x*.5-.1 if gap is not None and abs(z-gap) < .5 else x-.1; A.beam((-k, y-.27, z), (k, y-.27, z), .1, .32, 'grey')
    for s in S2_:
        [A.tube([(s*(x-.3), y-.5, z+f*1.1), (s*(x-.3), y-1.7, z+f*.05)], .09, 10, 'grey') for z, f in ((za, 1), (zf, -1))]


def gig(p, x, y, z, l=8.4, b=2.1, h=.95, yaw=0.0):
    "a pulling boat, keel at y: clinkered white outside and in, a brown gunwale and thwarts, a grey rudder hung on her"
    n, m = 30, 7; t_ = [lerp(-1, 1, i/n) for i in range(n+1)]; us = [j/m for j in range(m+1)]
    def at(t, u, k=1.0): f = max(0, t); a = max(0, -t); w = b/2*(1-f**2.6*.98)*(1-a**3.2*.5); return max(.012, w*math.sin(pi/2*min(1, u*1.02))**.68*k if u else .02), lerp(.3*abs(t)**4*h, h*(1+.28*abs(t)**2.4), u), t*l/2-.05*l*(1-u)*f**3
    with p.at(T(x, y, z) @ RY(yaw)):
        for s in S2_:
            for k, d in ((1.0, 1), (.93, -1)): V = [(s*a*1, c+(0 if d > 0 else .05), e) for t in t_ for a, c, e in (at(t, u, k) for u in us)]; w = m+1; F = [(i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j) for i in range(n) for j in range(m)]; p.add(V, F if (s > 0) == (d > 0) else [f[::-1] for f in F], 'canvas' if d > 0 else 'canvas')
            g = [at(t, 1) for t in t_]; p.tube([(s*(a-.01), c+.02, e) for a, c, e in g], .055, 7, 'lino'); p.tube([(s*(at(t, .84)[0]+.01), at(t, .84)[1], at(t, .84)[2]) for t in t_], .022, 5, 'canvas'); p.tube([(s*(a-.16), c-.2, e) for a, c, e in g[2:-3]], .04, 5, 'lino')
        q = [at(-1, u) for u in us]; p.add(q+[(-a, c, e) for a, c, e in q], [(j+1, j, m+1+j, m+2+j) for j in range(m)], 'canvas'); p.add([(a, c, e+.06) for a, c, e in q]+[(-a, c, e+.06) for a, c, e in q], [(j, j+1, m+2+j, m+1+j) for j in range(m)], 'canvas')
        for t in (-.56, -.28, 0, .28, .56): a, c, e = at(t, .8); p.cube(2*a-.08, .05, .26, 0, c, e, 'lino')
        a, c, e = at(-.86, .8); p.prism([(-a+.05, e-.5), (a-.05, e-.5), (a, e+.45), (-a, e+.45)], c-.03, c+.02, 'lino'); a, c, e = at(.8, .86); p.prism([(-a+.03, e-.35), (a-.03, e-.35), (.05, e+.55), (-.05, e+.55)], c-.03, c+.02, 'lino'); p.cube(.3, .03, l*.72, 0, h*.3, 0, 'wood'); p.cube(.06, h*.9, .42, 0, h*.52, -l/2-.2, 'canvas'); [p.beam((s*.35, h*.9, -l*.3), (s*.28, h*.95, l*.32), .07, .07, 'wood') for s in S2_]
def chocks(p, x, y, z, l, b, h=.45):
    for f in (-.28, .0, .26): p.side([(z+f*l-.1, y), (z+f*l+.1, y), (z+f*l+.08, y+h+.34), (z+f*l-.08, y+h+.34)], b*.62, x, mat='grey'); p.cube(b*.8, .12, .5, x, y+.06, z+f*l, 'grey')


def davits(p, s, x, z0, z1, y, top, head):
    "a pair of tall round davits bent in over a boat"
    for z in (z0, z1):
        X = s*x; q = [(X, y-.1, z), (X, lerp(y, top, .55), z)]+[(X-s*(x-head)*(1-math.cos(t)), lerp(y, top, .55)+(top-lerp(y, top, .55))*math.sin(t), z) for t in [pi/2*i/12 for i in range(1, 13)]]; p.tube(q, .15, 12, 'grey'); p.lathe([(.36, -.05), (.36, .12), (.2, .3), (.17, .5)], X, y, z, 'y', 22, 'grey'); p.lathe([(.17, -.08), (.17, .08)], q[-1][0], q[-1][1]-.16, z, 'x', 14, 'dark')
        for e in (-.06, .06): p.rod((q[-1][0], q[-1][1]-.2, z+e), (q[-1][0], y+1.9, z+e), .015, 4, 'rail')
    p.tube([(s*head, top, z0), (s*head, top-.05, (z0+z1)/2), (s*head, top, z1)], .02, 5, 'rail')


def stalk(p, x, y0, y1, z, r=1.68):
    "a covered finder on a fat round stalk that hangs off a long house's side: a band at its middle, a flat lid with a mushroom on it, an arm out fore and aft"
    s = 1 if x > 0 else -1; h = y1-y0; p.lathe([(0, y0), (r-.5, y0), (r-.15, y0+.2), (r, y0+.6), (r, y0+h*.52), (r+.08, y0+h*.53), (r+.08, y0+h*.56), (r-.02, y0+h*.57), (r-.02, y1-.1), (r-.1, y1), (0, y1+.06)], x, 0, z, 'y', 60, 'grey'); p.ring(r-.01, .05, x, y1-.06, z, 'y', 60, 6, 'grey')
    p.lathe([(.22, 0), (.22, .5), (.42, .58), (.42, .82), (.3, .95), (0, 1.0)], x+s*.5, y1, z+.4, 'y', 26, 'grey'); p.rod((x-s*.5, y1, z-.5), (x-s*.5, y1+1.1, z-.5), .035, 6, 'grey')
    for e in S2_:
        a = 'z' if e > 0 else '-z'; v = y0+h*.72; p.lathe([(.42, r-.2), (.42, r+.1), (.27, r+.16), (.27, r+1.0), (.36, r+1.05), (.36, r+1.55), (.27, r+1.6), (.27, r+2.1), (.33, r+2.12), (.33, r+2.6), (0, r+2.6)], x, v, z, a, 26, 'grey'); p.box(.66, .6, .5, x, v, z+e*(r+2.2), .05, 'grey'); p.lathe([(.15, 0), (.15, .05), (0, .05)], x+s*.34, v, z+e*(r+2.2), 'x' if s > 0 else '-x', 16, 'glass')
    ladder(p, x+s*.0, y0+h*.6, y1-.1, z+r, 'z+')


def finder(B, y, z, mat_z, pole=False, lattice=True, half=5.45, fwd=1):
    "her main director, its front `fwd`: a drum, a many-sided box with an arm run out each side to the finder's ends, railed; over it a narrower tower with cross-barred windows, and the lookout's round head"
    f = fwd; g = lambda w, a, b, c: [(w-c, b), (w, b-f*c), (w, a+f*c), (w-c, a), (-w+c, a), (-w, a+f*c), (-w, b-f*c), (-w+c, b)]                # (a outline eight-sided, from its back a to its front b)
    lv = lambda q, v, k=1.0: [(x*k, v, z+(c-z)*k) for x, c in q]
    B.lathe([(1.55, 0), (1.55, .35), (1.48, .42), (1.42, .42), (1.42, .8)], 0, y, z, 'y', 56, 'grey')
    lo = g(1.55, z-f*1.75, z+f*1.6, .5); body(B, [lv(lo, y+.66, .88), lv(lo, y+.95), lv(lo, y+2.5), lv(lo, y+2.58, .98)]); [B.tube(lv(lo, v, 1.005), .028, 5, 'grey', closed=True) for v in (y+.98, y+2.46)]
    for s in S2_:
        B.box(.75, 1.15, 1.35, s*1.72, y+1.75, z-f*.05, .08, 'grey'); B.box(.85, .16, 1.45, s*1.74, y+2.34, z-f*.05, .05, 'grey'); B.lathe([(.36, 0), (.36, .15), (.25, .22), (.25, half-3.05), (.33, half-3.0), (.33, half-2.2), (.27, half-2.15), (0, half-2.1)], s*2.05, y+1.6, z, 'x' if s > 0 else '-x', 28, 'grey'); [B.lathe([(.16, 0), (.16, .07), (0, .07)], s*(half-.35), y+1.6, z+e*.32, 'z' if e > 0 else '-z', 16, 'dark') for e in S2_]
        v0, v1 = y+1.1, y+2.25; q = [(2.1, v1), (half-.5, v1-.15), (half+.1, v1-.3), (half+.14, v0+.1), (half-.9, v0-.2), (2.1, v0-.25)]; [B.tube([(s*a, b, z+e*.48) for a, b in q], .026, 5, 'rail') for e in S2_]; [B.rod((s*a, b, z-.48), (s*a, b, z+.48), .026, 5, 'rail') for a, b in q[1:5]]; [B.rod((s*a, v0-.2, z+e*.48), (s*a, v1-.1, z+e*.48), .022, 5, 'rail') for a in (2.9, 3.8, half-.9) for e in S2_]; B.cube(half-2.6, .04, .8, s*(half+1.3)/2, v0-.22, z, 'deck')
    ytop = y+2.58
    if not pole:
        up = g(1.2, z-f*1.35, z+f*1.72, .42); body(B, [lv(up, y+2.56), lv(up, y+4.6), lv(up, y+4.7, .97)]); B.tube(lv(up, y+4.6, 1.004), .04, 6, 'grey', closed=True); ytop = y+4.7; v = y+3.7
        for x_, z_, w_ in ((1.21, z+f*.1, pi/2), (-1.21, z+f*.1, -pi/2), (0, z-f*1.36, pi if f > 0 else 0)):
            with B.at(T(x_, v, z_) @ RY(w_)): B.box(1.25, 1.25, .1, 0, 0, .0, .03, 'dark'); B.cube(.86, .86, .04, 0, 0, .05, 'grey'); B.cube(.9, .09, .07, 0, .0, .07, 'dark'); B.cube(.09, .9, .07, 0, 0, .07, 'dark')
        B.lathe([(.78, 0), (.78, .9), (.84, .92), (.84, .98), (.76, 1.0), (.76, 1.5), (.86, 1.52), (.86, 1.6), (.5, 1.74), (0, 1.8)], 0, ytop, z-f*.05, 'y', 44, 'grey')
        for t in [2*pi*i/8 for i in range(8)]: B.push(T(.77*math.sin(t), ytop+1.26, z-f*.05+.77*math.cos(t)) @ RY(t)); B.cube(.36, .36, .04, 0, 0, 0, 'glass'); B.tube([(a*.19, b*.19, .02) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .022, 5, 'grey', closed=True); B.pop()
        B.lathe([(.17, 0), (.17, .7), (.23, .74), (.23, .88), (0, .92)], -.85, ytop, z+f*.75, 'y', 18, 'grey'); B.rod((0, ytop+1.7, z+f*.75), (0, ytop+2.9, z+f*.75), .035, 6, 'grey')
        with B.at(T(.28, ytop+2.55, z+f*.75)): [B.rod((lerp(-.4, .4, i/5), -.4, 0), (lerp(-.4, .4, i/5), .65, 0), .016, 4, 'dark') for i in range(6)]; [B.rod((-.4, lerp(-.4, .65, i/5), 0), (.4, lerp(-.4, .65, i/5), 0), .016, 4, 'dark') for i in range(6)]
        B.rungs(.62, y+2.7, y+4.6, z+f*1.72, 'z+' if f > 0 else 'z-', .34, .33, .09)
        mattress(B, mat_z+f*.0, y+3.0, y+5.08, 2.17, 10, 6, f); mattress(B, mat_z+f*.25, y+.95, y+2.86, 2.17, 10, 1, f, True)
        for s in S2_: [B.beam((s*.85, v, z+f*1.7), (s*.85, v, mat_z-f*.3), .07, .09, 'grey') for v in (y+3.35, y+4.3)]; [B.beam((s*1.0, v, z+f*1.55), (s*1.0, v, mat_z), .07, .09, 'grey') for v in (y+1.3, y+2.3)]
    else:
        mattress(B, mat_z, y+.95, y+3.0, 2.3, 9, 1, f, True); [B.beam((s*.9, v, z+f*1.5), (s*.9, v, mat_z-f*.2), .08, .1, 'grey') for s in S2_ for v in (y+1.3, y+2.3)]; B.box(.9, .18, .9, 0, ytop+.02, z+f*.9, .04, 'grey')
    for s in S2_: [B.cube(.03, .06, .5, s*1.56, y+.98+.22*i, z-f*.95, 'canvas') for i in range(6)]; eye(B, s*1.56, y+2.1, z+f*1.0, s*pi/2, .1)
    return ytop
def mattress(B, z, y0, y1, w, nx, ny, f, slats=False):
    "a radar mattress: a dark frame of bays before a lattice of thin rods, stiffened at its back"
    V = lambda x, y, d: (x, y, z+f*d)
    for d in (0, .42): B.tube([V(a*w, b, d) for a, b in ((-1, y0), (1, y0), (1, y1), (-1, y1))], .035, 6, 'dark', closed=True)
    for i in range(nx+1): x = lerp(-w, w, i/nx); [B.rod(V(x, y0, d), V(x, y1, d), .022, 4, 'dark') for d in (0, .42)]; [B.rod(V(x, y, 0), V(x, y, .42), .018, 4, 'dark') for y in (y0, (y0+y1)/2, y1)]
    k = max(ny, 4)
    for j in range(1, k): y = lerp(y0, y1, j/k); [B.rod(V(-w, y, d), V(w, y, d), .018, 4, 'dark') for d in (0, .42)]
    for i in range(nx): a, b = lerp(-w, w, i/nx), lerp(-w, w, (i+1)/nx); c = V((a+b)/2, (y0+y1)/2, .36); B.cube(b-a-.07, y1-y0-.08, .05, *c, 'deck')
    for x in (-w*.55, 0, w*.55): B.beam(V(x, y0, -.06), V(x, y1, -.06), .07, .08, 'grey')


def framed(p, a, b, drop=.75, r=.085, n=6):
    "a signal yard: a spar with a lighter one hung under it on short struts, tapered in at its ends"
    a, b = Vector(a), Vector(b); d = Vector((0, -drop, 0)); u = (b-a); p.tube([a, a.lerp(b, .5), b], r, 10, 'grey'); c, e = a+u*.05+d, b-u*.05+d; p.tube([a, c, e, b], r*.55, 7, 'grey')
    for i in range(1, n): t = i/n; p.rod(tuple(a+u*t), tuple(a+u*t+d), r*.45, 6, 'grey')
