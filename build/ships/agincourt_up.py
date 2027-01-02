"""Steel Currents: Naval Battles. (Remodeled) HMS Agincourt's upperworks, drawn afresh off the owner's own large pictures (2 Jan 2027): her tripods with their open tops on stars of pierced arms,
a wheelhouse of dark timber under canvas screens, two round funnels, the flying boat deck that joins her two superstructures over Tuesday and Wednesday, her nets on their shelf.
A camera was solved for each of the five pictures together and every place and height below was read through them. Metres: z from her middle, y from her waterline."""
from common import *
from usn_battleship import side
from usn_cruiser import pole
from kriegsmarine import *
from royalnavy import *
from bismarck import footband
from kgv_up import hull_, pulling
from ironduke_up import deck_, arc, walls, smooth, sl, flat, area_, ring2
from traced import glazed, body, post_, plate3, knee, body_, anchored
S_ = (1, -1)
S1, FL3, S2, SB = 10.05, 9.72, 12.0, 13.22             # her lower shelter deck, the floor of the 3-inch bays, the upper shelter deck, the bulwark round her fore funnel's foot
BRD, UPD, FD, AR, LP, CP = 16.45, 18.6, 13.75, 12.45, 14.45, 17.1   # the wheelhouse's deck, the compass platform, the flying deck, the after roof, the lamps' stage, the after compass stand
F1, F2, FZ, MZ, DZ = 26.1, -21.9, 34.75, -29.65, 2.07               # her funnels, her two tripods' masts, the derrick's pole
SEA = None                                             # her decks and side, lent by agincourt.py
fc = lambda x, z: SEA.fc(x, z)
qd = lambda x, z: SEA.qd(x, z)
on = lambda x, z: SEA.on(x, z)
S = lambda s, o: [(s*x, z) for x, z in o]
both = lambda o: list(o)+[(-x, z) for x, z in o[::-1]]
RZ_ = lambda t: Matrix.Rotation(t, 4, 'Z')


# ---- what she repeats --------------------------------------------------------------------------------------------------------------------------------------------
def dodger(p, line, y0, y1, bands=3, lace=True):
    "a canvas screen on its rail: three soft bellies between the lacings, a rolled hem, the stanchions inside it"
    q = [line[0]]
    for a, b in zip(line, line[1:]): k = max(1, round(math.dist(a, b)/.3)); q += [(lerp(a[0], b[0], (i+1)/k), lerp(a[1], b[1], (i+1)/k)) for i in range(k)]
    c = (sum(x for x, _ in q)/len(q), sum(z for _, z in q)/len(q)); N = []
    for i in range(len(q)):
        a, b = q[max(0, i-1)], q[min(len(q)-1, i+1)]; l = math.dist(a, b) or 1; N.append(((b[1]-a[1])/l, -(b[0]-a[0])/l))
    if sum(n[0]*(x-c[0])+n[1]*(z-c[1]) for n, (x, z) in zip(N, q)) < 0: N = [(-a, -b) for a, b in N]
    m = bands*5; prof = [(lerp(y0, y1, j/m), .015+.05*abs(math.sin(pi*j/5))) for j in range(m+1)]; n = len(q)
    for sgn, off in ((1, 0), (-1, -.05)):
        V = [(x+a*(e*(1 if sgn > 0 else .5)+off), y, z+b*(e*(1 if sgn > 0 else .5)+off)) for y, e in prof for (x, z), (a, b) in zip(q, N)]; F = [(j*n+i, j*n+i+1, (j+1)*n+i+1, (j+1)*n+i) for j in range(m) for i in range(n-1)]
        v = [Vector(V[k]) for k in F[0]]; f = (v[1]-v[0]).cross(v[2]-v[0]); good = (f.x*N[0][0]+f.z*N[0][1])*sgn > 0; p.add(V, F if good else [g[::-1] for g in F], 'sail')
    p.tube([(x, y1+.02, z) for x, z in q], .045, 6, 'canvas'); p.tube([(x, y0, z) for x, z in q], .035, 5, 'canvas')
    for (x, z), (a, b) in list(zip(q, N))[::3]: p.rod((x-a*.07, y0-.08, z-b*.07), (x-a*.07, y1, z-b*.07), .018, 5, 'grey'); p.cube(.03, .05, .03, x+a*.03, y1-.03, z+b*.03, 'canvas')


def webbed(p, A, B, da, db, n=4, th=.07, mat='grey', lip=.16):
    "an arm of plate from A out to B, its upper edge straight, `da` deep at the root and `db` at the tip, lightened by round holes cut through it"
    A, B = Vector(A), Vector(B); L_ = (B-A).length; u = (B-A)/L_; up = Vector((0, 1, 0)); w = u.cross(up).normalized()*th/2; d = lambda t: lerp(da, db, t); P = lambda t, h: A+u*(t*L_)-up*h
    g = [0]; r = (db/da)**(1/(n+.6)) if db < da else 1; s = [r**i for i in range(n)]; k = .9/sum(s); [g.append(g[-1]+k*e) for e in s]; cells = [(a+.02, b+.02) for a, b in zip(g, g[1:])]; m = 24
    for i, (a, b) in enumerate(cells):
        if i == 0: a = 0
        mid = (a+b)/2+(.01 if i == 0 else 0); dm = d(mid); rad = min((b-a)*L_*.36, dm*.33); c = P(mid, dm*.52); ring = [c+u*rad*1.12*math.cos(t)+up*rad*math.sin(t) for t in [2*pi*j/m+pi/4 for j in range(m)]]
        C = [P(b, 0), P(a, 0), P(a, d(a)), P(b, d(b))]; rim = [C[j//6].lerp(C[(j//6+1) % 4], (j % 6)/6) for j in range(m)]
        for e in S_:
            V = [tuple(v+w*e) for v in rim+ring]; f = [(j, (j+1) % m, m+(j+1) % m, m+j) for j in range(m)]; v = [Vector(V[k]) for k in f[0]]; ok = (v[1]-v[0]).cross(v[2]-v[0]).dot(w*e) > 0; p.add(V, f if ok else [q[::-1] for q in f], mat)
        V = [tuple(v+w) for v in ring]+[tuple(v-w) for v in ring]; f = [(j, (j+1) % m, m+(j+1) % m, m+j) for j in range(m)]; v = [Vector(V[k]) for k in f[0]]; ok = (v[1]-v[0]).cross(v[2]-v[0]).dot(c-v[0]) > 0; p.add(V, f if ok else [q[::-1] for q in f], mat)
    e = cells[-1][1]; plate3(p, [P(e, 0), P(1, 0), P(1, db), P(e, d(e))], th, mat); p.beam(tuple(A), tuple(B), lip, .05, mat); p.beam(tuple(A-up*da), tuple(B-up*db), lip*.8, .05, mat)


def strips_on(p, o, y, zs=(), xs=(), edge=True):
    "the brass strips that hold the lino down, athwart at `zs` and fore and aft at `xs`, each run clipped to the deck's outline `o`"
    def runs_(f, k):
        c = []
        for a, b in zip(o, o[1:]+o[:1]):
            if (a[k]-f)*(b[k]-f) < 0: t = (f-a[k])/(b[k]-a[k]); c.append(lerp(a[1-k], b[1-k], t))
        c.sort(); return [(a, b) for a, b in zip(c[::2], c[1::2])]
    for z in zs: [p.cube(b-a-.1, .012, .05, (a+b)/2, y+.008, z, 'brass') for a, b in runs_(z, 1) if b-a > .3]
    for x in xs: [p.cube(.05, .012, b-a-.1, x, y+.008, (a+b)/2, 'brass') for a, b in runs_(x, 0) if b-a > .3]
    p.tube([(x, y+.01, z) for x, z in o], .03, 4, 'brass', closed=True) if edge else None


def brass_port(p, x, y, z, yaw, r=.17):
    with p.at(T(x, y, z) @ RY(yaw)): p.lathe([(r+.06, -.02), (r+.06, .035), (r+.01, .05), (r, .03)], ax='z', seg=18, mat='brass'); p.lathe([(r, .022), (0, .022)], ax='z', seg=18, mat='black')


def hullport(p, half, sg, y, z, r=.17):
    x = half(z, y); W = math.atan2(half(z-.5, y)-half(z+.5, y), 1.0); brass_port(p, sg*(x-.005), y, z, sg*(pi/2-W), r)


def lights(p, x, y, z, l=2.4, w=1.0, n=4, yaw=0.0):
    "a low hatch of sloped lights: brass-rimmed dark panes in a row each side"
    with p.at(T(x, y, z) @ RY(yaw)):
        o = lambda a, b: [(-a, -b), (a, -b), (a, b), (-a, b)]; body(p, [flat(o(w/2+.1, l/2+.1), -.03), flat(o(w/2+.1, l/2+.1), .1)]); body(p, [flat(o(w/2, l/2), .08), flat(o(w/2, l/2), .34), flat(o(w*.16, l/2-.05), .52)]); a = math.atan2(.18, w*.34)
        for s in S_:
            for i in range(n):
                with p.at(T(s*w*.33, .43, lerp(-l/2, l/2, (i+.5)/n)) @ RZ(-s*a)): k = min(w*.28, l/n*.62); p.box(k+.1, .03, k+.1, 0, .012, 0, .01, 'brass'); p.cube(k, .02, k, 0, .025, 0, 'black')


def hatchbox(p, x, y, z, l=2.6, w=1.8, h=.85, yaw=0.0, n=3, vent=True):
    "a companion's box: dark lights along it under a broad lid that hangs over"
    with p.at(T(x, y, z) @ RY(yaw)):
        o = lambda a, b: [(-a, -b), (a, -b), (a, b), (-a, b)]; body(p, [flat(o(w/2, l/2), -.03), flat(o(w/2, l/2), h*.72)]); body(p, [flat(o(w/2+.12, l/2+.12), h*.68), flat(o(w/2+.12, l/2+.12), h*.8), flat(o(w/2-.1, l/2-.1), h)])
        for s in S_:
            for i in range(n): k = l/n; p.cube(.03, h*.36, k*.78, s*(w/2+.005), h*.36, lerp(-l/2, l/2, (i+.5)/n), 'black'); p.cube(.06, h*.42, .05, s*(w/2+.01), h*.36, lerp(-l/2, l/2, i/n)+.02, 'grey')
            p.cube(w*.8, h*.34, .03, 0, h*.36, s*(l/2+.005), 'black'); p.cube(.06, h*.4, .05, 0, h*.36, s*(l/2+.01), 'grey')


def deckring(p, x, y, z, r=.3): p.lathe([(r, 0), (r, .018), (r*.68, .026), (r*.64, .012)], x, y, z, 'y', 22, 'brass'); p.lathe([(r*.64, .012), (0, .012)], x, y, z, 'y', 16, 'dark')
def lid(p, x, y, z, r=.42, h=.28): p.lathe([(r*.62, -.02), (r*.62, h*.6), (r, h*.66), (r, h*.9), (r*.86, h), (0, h*1.05)], x, y, z, 'y', 26, 'grey')
def cowl(p, x, y, z, yaw=0.0, h=1.1, r=.24, mat='grey'):
    with p.at(T(x, y, z) @ RY(yaw)): p.lathe([(r*1.2, 0), (r*1.2, .05), (r, .1)], ax='y', seg=20, mat=mat); p.tube([(0, 0, 0), (0, h*.72, 0), (0, h*.9, .05), (0, h, r*.9)], r, 16, mat); p.lathe([(r, 0), (r*1.35, r*.7), (r*1.38, r*.78), (r*1.25, r*.74), (0, r*.2)], 0, h, r*.9, 'z', 20, mat); p.lathe([(r*1.22, r*.72), (0, r*.5)], 0, h, r*.9, 'z', 18, 'black')
def scuttlebox(p, x, y, z, yaw=0.0):
    "a little mouth of a vent: a box on the deck, sloped back, its dark grille"
    with p.at(T(x, y, z) @ RY(yaw)): body(p, [[(-.3, -.02, .3), (.3, -.02, .3), (.3, -.02, -.3), (-.3, -.02, -.3)], [(-.3, .62, .12), (.3, .62, .12), (.3, .62, -.3), (-.3, .62, -.3)]]); p.push(T(0, .32, .215) @ RX(-.28)); p.cube(.44, .44, .02, 0, 0, .005, 'black'); [p.cube(.44, .02, .03, 0, v, .01, 'grey') for v in (-.12, 0, .12)]; p.pop()
def capped(p, x, y0, y1, z, r=.11, mat='lino', dx=0.0, dz=0.0):
    "a light spar with a diamond lantern at its head"
    p.tube([(x, y0, z), (x+dx, y1-.5, z+dz)], r, 10, mat); p.lathe([(r*1.25, 0), (r*1.25, .28), (.05, .32), (.05, .42), (.2, .58), (.03, .76), (0, .78)], x+dx, y1-.55, z+dz, 'y', 12, 'grey')
def compass(p, x, y, z):
    p.lathe([(.3, 0), (.3, .05), (.2, .1), (.17, .74), (.24, .8)], x, y, z, 'y', 20, 'lino'); p.lathe([(.25, .78), (.26, .95), (.2, 1.16), (.1, 1.28), (0, 1.3)], x, y, z, 'y', 20, 'brass'); [p.lathe([(0, -.11), (.08, -.08), (.11, 0), (.08, .08), (0, .11)], x+e*.35, y+.92, z, 'y', 12, 'brass') for e in S_]; p.beam((x-.35, y+.92, z), (x+.35, y+.92, z), .05, .05, 'brass')
def voice(p, x, y, z, yaw=0.0):
    with p.at(T(x, y, z) @ RY(yaw)): [(p.tube([(e, 0, 0), (e, 1.0, 0), (e, 1.1, .04), (e, 1.15, .12)], .035, 7, 'grey'), p.lathe([(.035, 0), (.1, .14), (.1, .16), (0, .05)], e, 1.15, .12, 'z', 12, 'brass')) for e in (-.13, .13)]
def telegraph(p, x, y, z, yaw=0.0):
    with p.at(T(x, y, z) @ RY(yaw)): p.lathe([(.2, 0), (.2, .05), (.09, .1), (.08, .85)], ax='y', seg=16, mat='grey'); p.lathe([(0, -.12), (.2, -.12), (.23, -.07), (.23, .07), (.2, .12), (0, .12)], 0, 1.02, 0, 'x', 20, 'brass'); p.lathe([(.16, .125), (0, .125)], 0, 1.02, 0, 'x', 18, 'white')
def sema(p, x, y, z, yaw=0.0):
    "a mechanical semaphore: a dark post, its white and dark arms thrown up"
    with p.at(T(x, y, z) @ RY(yaw)):
        p.rod((0, 0, 0), (0, 2.5, 0), .05, 8, 'dark'); p.lathe([(.14, 0), (.14, .06), (0, .1)], ax='y', seg=12, mat='dark'); p.box(.14, .26, .12, 0, 2.45, 0, .02, 'dark')
        for s in S_:
            a = Vector((s*.06, 2.45, .05*s)); d = Vector((s*.62, .78, 0)).normalized(); p.beam(tuple(a), tuple(a+d*.42), .1, .03, 'dark'); p.beam(tuple(a+d*.42), tuple(a+d*.85), .14, .03, 'white'); p.beam(tuple(a+d*.85), tuple(a+d*1.0), .14, .03, 'dark')
def bench(p, x, y, z, w, l, mat='wood'): p.box(w, .06, l, x, y+.45, z, .015, mat); [p.cube(w*.8, .42, .05, x, y+.21, z+e*l*.36, 'grey') for e in S_]


# ---- her fore superstructure ------------------------------------------------------------------------------------------------------------------------------------
LO = [(3.9, 48.05), (7.15, 45.1), (7.15, 39.3)]                                                     # the lower house of the 6-inch
RC = [(7.15, 39.3), (5.95, 38.5), (5.95, 36.1), (7.5, 33.95)]                                       # the recess abaft it, under the deck's edge
BG, AF = [(7.5, 33.95), (7.5, 27.0)], [(7.5, 27.0), (4.95, 22.25)]                                  # the 3-inch bay, the walls that close in about the funnel
U1 = [(3.9, 48.1), (7.2, 45.12), (7.2, 39.3), (7.5, 34.0), (3.4, 34.0), (3.4, 40.6), (1.0, 42.6)]   # the lower deck's planform, port half
U2 = [(2.0, 42.9), (2.75, 42.35), (3.65, 40.5), (7.5, 34.05), (7.5, 27.0), (4.95, 22.25)]           # the upper deck


def skin(p, s, line, y0, y1, th=.07):
    "a wall along port points fore to aft, its face outward whatever the side"
    f0, f1 = [q if callable(q) else (lambda x, z, q=q: q) for q in (y0, y1)]; q = S(s, line); [p.wall(r, f0, f1, th/2) for r in (q, q[::-1])]


def forward(out, holed):
    A = P('Shelter_Decks'); out.append(A); A.crease = 26; f0 = lambda x, z: fc(x, z)-.06
    # the 6-inch house, its port round the corner; the recess; the lower edge of the bay, flared out to its canvas
    holed(A, LO[1], LO[0], f0, S1-.06, [(.12, 2.5, 8.28, 9.62)]); holed(A, LO[2], LO[1], f0, S1-.06, [(4.55, 5.68, 8.28, 9.62)])
    for s in S_:
        skin(A, s, RC, f0, S1-.06); skin(A, s, [(3.65, 40.5), (7.5, 34.0)], S1-.05, S2-.05); skin(A, s, AF, f0, SB); skin(A, s, [(7.5, 27.0), (7.5, 26.99)], f0, SB)
        # posts and header of the open bay, its floor, back and ends
        skin(A, s, BG, 11.52, S2-.05); skin(A, s, BG, f0, FL3); skin(A, s, [(3.6, 33.9), (3.6, 27.05)], FL3, S2-.05); [A.slab(*sorted((s*3.6, s*7.48)), FL3-.02, S2-.05, z-.03, z+.03, 'grey') for z in (33.93, 27.03)]
        A.prism(side([(3.6, 27.0), (7.5, 27.0), (7.5, 33.95), (3.6, 33.95)], s), FL3-.06, FL3, 'deck', bottom=False); [A.beam((s*7.5, FL3, z), (s*7.5, S2, z), .16, .16, 'grey') for z in (33.9, 27.06)]; A.beam((s*7.5, 11.5, 33.9), (s*7.5, 11.5, 27.06), .14, .1, 'grey')
        o = [(7.5, f0(7.5, 33.9)), (7.5, 7.95), (8.35, 9.62), (8.35, 9.72), (7.52, 9.72)]; z0, z1 = 33.85, 27.15
        body(A, [[(s*x, y, z) for x, y in o] for z in (z0, z1)]); n = 9
        # the blown-up white canvas laced over its top
        V = [(s*lerp(8.4, 7.45, j/4), 9.74+.13*math.sin(pi*j/4)*(.6+.4*abs(math.sin(pi*i*n/36)))+.12*j/4, lerp(z0-.05, z1+.05, i/36)) for i in range(37) for j in range(5)]; A.add(V, [(i*5+j, i*5+j+1, (i+1)*5+j+1, (i+1)*5+j)[::-s] for i in range(36) for j in range(4)], 'white'); A.tube([V[i*5] for i in range(37)], .03, 5, 'canvas'); [A.cube(.16, .02, .05, s*lerp(8.1, 7.7, k % 2), 9.93, lerp(z0-.4, z1+.4, k/13), 'canvas') for k in range(14)]
        W = math.atan2(1.67, .85); [brass_port(A, s*(7.5+.85*(y-7.95)/1.67+.01), y, z, s*pi/2) for z, y in ((32.3, 9.0), (29.2, 9.0), (28.0, 9.0))]; A.push(T(s*8.0, 8.7, 28.0) @ RY(s*pi/2)); A.pop()
        A.lathe([(.28, 0), (.28, .3), (.2, .34), (0, .34)], s*7.75, 8.32, 28.2, 'x' if s > 0 else '-x', 20, 'grey'); A.tube([(s*8.37, 9.6, z0), (s*8.37, 9.6, z1)], .04, 6, 'grey')
        # the two strakes along the walls abaft, rolled mats and a pipe's mouth on them
        for h in (9.55, 12.0): A.tube([(s*(x+.03), h, z) for x, z in AF], .045, 6, 'grey')
        A.tube([(s*x, SB, z) for x, z in [(7.5, 27.05)]+AF], .05, 6, 'grey')
        for (x, z), W in (((6.55, 25.2), math.atan2(4.75, 2.55)), ((7.66, 34.7), None)): d = Vector((2.55, 0, 4.75)).normalized() if W else Vector((0, 0, 1)); c = Vector((s*(x+.2), 10.0 if W else 9.3, z)); d.x *= s; A.tube([c-d*.55, c+d*.55], .15, 14, 'canvas'); [A.tube([c+d*e-d*.02, c+d*e+d*.02], .158, 14, 'brass') for e in (-.3, .3)]
        # apron of white canvas hung under the 6-inch port
        for a, b in (((7.25, 44.9), (7.25, 43.5)), ((7.0, 45.35), (6.0, 46.25))):
            m = (.45, 0) if a[0] == b[0] else (.32, .34); V = [(s*lerp(a[0], b[0], i/6)+s*m[0]*t*(1+.25*math.sin(i*1.9)), 8.3-.42*t-.02*math.sin(i*2.3), lerp(a[1], b[1], i/6)+m[1]*t) for t in (0, .5, 1, 1.5) for i in range(7)]; f = [(j*7+i, j*7+i+1, (j+1)*7+i+1, (j+1)*7+i) for j in range(3) for i in range(6)]; A.add(V, f+[q[::-1] for q in f], 'white')
        A.push(T(s*7.2, 8.95, 42.6) @ RY(s*pi/2)); A.box(1.15, 1.2, .05, 0, 0, .02, .03, 'white'); [A.cube(.05, .05, .03, e*.5, v, .05, 'canvas') for e in S_ for v in (-.5, 0, .5)]; A.pop()
        A.push(T(s*7.19, 0, 40.2) @ RY(s*pi/2)); A.door(0, fc(7, 40)+.12, 0, 'z+', .72, 1.55); A.pop(); brass_port(A, s*7.19, 9.2, 41.3, s*pi/2)
        x, z, W = wallspot(LO[1], LO[0], .78); A.push(T(s*x, 0, z) @ RY(s*W)); brass_port(A, 0, 9.0, .03, 0); A.rungs(-s*.5 if 0 else .55, fc(4, 48)+.25, S1, 0, 'z+', .4, .3, .08); A.pop()
        A.rungs(0, 0, 0, 0, 'z+') if 0 else None
    H_ = S2
    A.wall([(-4.95, 22.25), (4.95, 22.25)], f0, SB, .05); A.wall([(4.95, 22.25), (-4.95, 22.25)], f0, SB, .05); A.tube([(-4.95, SB, 22.25), (4.95, SB, 22.25)], .05, 6, 'grey'); [A.door(s*3.9, fc(3, 22)+.1, 22.2, 'z-', .72, 1.62) for s in S_]; [A.port(s*2.6, 9.4, 22.2, 'z-', .17) for s in S_]
    d1 = both(U1[:3]+[(7.5, 34.0)]); deck_(A, d1, S1, 'lino', .1); strips_on(A, d1, S1, [46.6-2.05*k for k in range(7)], [-5.4, 5.4]); d2 = both(U2); deck_(A, d2, S2, 'lino', .1); strips_on(A, d2, S2, [38.9-2.05*k for k in range(8)], [-5.0, -2.5, 2.5, 5.0])
    footband(A, both([(3.9, 48.0), (7.18, 45.1), (7.18, 39.3)]), on) if 0 else None
    for s in S_:
        rails(A, S(s, [(4.1, 47.85), (7.05, 45.05), (7.05, 39.3), (7.4, 34.3)]), S1, closed=False, every=1.9); rails(A, S(s, [(3.75, 40.2), (7.3, 34.1), (7.42, 33.9), (7.42, 27.2)]), S2, closed=False, every=1.9)
        # the bulwark that runs in to the conning tower; a spar and a roll of white canvas along the slant wall
        skin(A, s, [(2.5, 42.3), (2.75, 42.35), (3.65, 40.5), (2.3, 39.7)], S2-.1, 12.95); A.tube([(s*x, 12.95, z) for x, z in ((2.5, 42.3), (2.75, 42.35), (3.65, 40.5), (2.3, 39.7))], .04, 6, 'grey')
        a, b = Vector((s*3.95, 11.6, 40.25)), Vector((s*7.3, 11.6, 34.55)); n = Vector((s*.86, 0, .5)); A.tube([a+n*.17, b+n*.17], .1, 10, 'lino'); c, d = a.lerp(b, .18)+n*.14-Vector((0, .62, 0)), a.lerp(b, .78)+n*.14-Vector((0, .62, 0)); A.tube([c, d], .1, 10, 'white'); [A.beam(tuple(a.lerp(b, t)+Vector((0, v, 0))), tuple(a.lerp(b, t)+n*.2+Vector((0, v, 0))), .08, .1, 'grey') for t, v in ((.1, -.02), (.5, -.02), (.9, -.02), (.3, -.64), (.68, -.64))]
        A.push(T(s*3.0, S1, 41.6) @ RY(s*.55)); A.box(1.7, .55, .6, 0, .28, .4, .03, 'grey'); A.pop()
        hosereel(A, s*3.95, S1, 45.2, s*.5, .42, .45); cowl(A, s*7.75, fc(7.7, 37.2), 37.2, s*pi/2, 1.25, .24); A.box(.7, .1, .9, s*7.75, fc(7.7, 37.2)+.05, 37.2, .02, 'grey')
        sl(A, s*4.0, S2, 37.25); telegraph(A, s*5.75, S2, 36.0, s*1.0); hatchbox(A, s*3.2, S2, 32.6, 1.3, 1.2, .55, 0, 2)
        # a pair of small guns' empty stands, ready racks, and a long louvred locker
        A.push(T(s*6.1, S2, 31.1)); A.lathe([(.5, 0), (.5, .05), (.34, .1), (.2, .55), (.26, .62), (0, .62)], ax='y', seg=26, mat='grey'); A.ring(.54, .03, 0, .03, 0, 'y', 26, 5, 'brass'); A.box(.4, .3, .6, 0, .78, 0, .04, 'grey'); A.cyl(.07, 2.1, s*.35, 1.0, .0, 'x', 12, .01, 'grey'); A.pop()
        A.box(.55, .85, 1.7, s*5.2, S2+.44, 34.0, .03, 'grey'); [A.cube(.03, .5, .1, s*5.49, S2+.5, 33.4+.2*i, 'dark') for i in range(7)]; ready_box(A, s*6.9, S2, 28.6, .9, .7, .45, s*pi/2)
        for x, z in ((1.9, 39.0), (6.3, 29.6)): lid(A, s*x, S2, z, .3, .4)
        A.stairs((s*3.4, S2, 23.9), (s*3.0, FD, 21.9), .62); [A.tube([(s*(3.2+e), S2+.9, 24.0), (s*(3.0+e), FD+1.0, 21.9)], .045, 7, 'lino') for e in (-.45, .45)]
    return A


# ---- the trestles abreast her bridge and the cutters on them -----------------------------------------------------------------------------------------------------------
def trestles(out):
    B = P('Trestles'); out.append(B)
    for s in S_:
        x = s*8.05; zz = (33.85, 27.0); pulling(B, s*8.15, 15.72, 30.5, 0, 10.0, 2.45, 1.25); B.tube([(s*8.15, 15.72+.5*(abs(k-6)/6)**4, lerp(25.9, 35.2, k/12)) for k in range(13)], .09, 7, 'dark')
        for z in zz:
            B.beam((x, 9.75, z), (x, 15.5, z), .2, .2, 'grey'); B.beam((s*7.45, 15.5, z), (s*9.1, 15.5, z), .16, .22, 'grey'); B.beam((s*7.5, 12.0, z), (x, 12.0, z), .12, .12, 'grey'); B.rod((s*7.5, 12.1, z), (s*9.0, 15.4, z), .05, 7, 'grey'); B.box(.5, .32, .24, s*8.15, 15.72, z, .04, 'wood')
            e = 1 if z > 30 else -1; h = [(x-s*.5, 15.5, z+e*.25), (x-s*.55, 17.5, z+e*.35), (x-s*.35, 18.25, z+e*.35), (x+s*.15, 18.5, z+e*.25), (s*8.5, 18.4, z+e*.05)]; B.tube(smooth(h, 5), .09, 9, 'grey'); [B.rod((s*(8.5+k), 18.35, z), (s*(8.3+k), 16.9, z-e*1.2), .02, 4, 'rail') for k in (-.06, .06)]; B.box(.16, .3, .16, s*8.5, 18.25, z, .03, 'dark')
        B.tube([(s*8.5, 18.42, zz[0]+.3), (s*8.5, 18.42, zz[1]-.3)], .075, 9, 'grey'); [(B.rod((s*8.5, 18.4, z), (s*8.5, 18.1, z), .02, 4, 'rail'), B.lathe([(0, 0), (.1, .05), (.13, .25), (.1, .45), (0, .5)], s*8.5, 17.65, z, 'y', 12, 'black')) for z in (32.6, 31.2, 29.8, 28.4)]
        for h in (12.05, 13.85, 15.4): B.beam((x, h, zz[0]), (x, h, zz[1]), .12, .14, 'grey')
        m = Vector((x, 13.72, 30.42)); [B.rod((x, h, z), tuple(m), .05, 7, 'grey') for h in (12.1, 15.35) for z in zz]; B.lathe([(0, -.03), (.34, -.03), (.34, .03), (0, .03)], *m, 'x', 18, 'grey')
        for (a, b), (c, d) in (((15.9, 35.3), (17.0, 33.4)), ((15.9, 25.8), (17.0, 27.6))): B.beam((s*9.45, a, lerp(b, 30.5, .35)), (s*8.4, 18.3, d), .08, .03, 'canvas')
        B.push(T(x, 0, 27.9) @ RY(s*pi/2)); [B.rod((e, 9.9, .1), (e, 15.4, .1), .025, 5, 'grey') for e in (-.2, .2)]; [B.rod((-.2, 10.1+.33*i, .1), (.2, 10.1+.33*i, .1), .018, 4, 'grey') for i in range(16)]; B.pop()


# ---- her conning tower ---------------------------------------------------------------------------------------------------------------------------------------
def conning(out):
    C = P('Conning_Tower'); out.append(C); C.crease = 30; z, R = 41.42, 2.58
    C.lathe([(R, S1-.1), (R, 12.72), (R+.03, 12.74), (R+.03, 12.84), (R, 12.86), (R, 14.66), (R+.05, 14.7), (R+.05, 14.84), (R-.02, 14.9), (R*.8, 15.2), (R*.5, 15.52), (R*.25, 15.66), (0, 15.7)], 0, 0, z, 'y', 72, 'grey'); C.ring(R+.02, .05, 0, S1+.03, z, 'y', 72, 5, 'brass'); C.ring(R+.01, .018, 0, 14.25, z, 'y', 64, 4, 'grey')
    for k in range(14): t = 2*pi*(k+.5)/14; C.push(T(0, 0, z) @ RY(t)); C.lathe([(.11, 0), (.11, .05), (.05, .08), (0, .08)], 0, 14.05, R, 'z', 14, 'brass'); C.cube(.5, .07, .03, 0, 14.42, R, 'black'); C.pop()
    for t in (.95, -.95): C.push(T(0, 0, z) @ RY(t)); C.rungs(0, S1+.3, 14.6, R, 'z+', .42, .32, .1); C.pop()
    for t in (1.2, -1.2, 2.0, -2.0): brass_port(C, R*math.sin(t), 11.35, z+R*math.cos(t), t)
    for s in S_: C.rod((s*1.5, 14.9, z+1.6), (s*1.5, 16.1, z+1.6), .03, 6, 'grey')
    with C.at(T(0, 0, 40.0)):          # the sights' house on its lid: a neck, a box with its corners well rounded
        o = lambda a, b, r: [(sx*(a-r)+r*math.cos(t), sz*(b-r)+r*math.sin(t)) for sx, sz, t0 in ((1, 1, 0), (-1, 1, pi/2), (-1, -1, pi), (1, -1, 1.5*pi)) for t in [t0+pi/2*i/5 for i in range(6)]]
        body(C, [flat(o(.72, .62, .3), 14.95), flat(o(.72, .62, .3), 15.62)]); body(C, [flat(o(.88, .8, .34), 15.62), flat(o(.96, .88, .36), 15.72), flat(o(.96, .88, .36), 16.28), flat(o(.84, .76, .3), 16.44)]); C.cube(1.2, .12, .04, 0, 16.0, .88, 'black'); C.box(1.3, .04, .14, 0, 16.1, .93, .01, 'grey')
    return C


# ---- her bridge -------------------------------------------------------------------------------------------------------------------------------------------------
NB = [(1.5, 39.55), (2.45, 36.5), (7.35, 38.15), (8.35, 37.85), (8.25, 36.8), (3.3, 35.1), (4.7, 31.15), (3.9, 29.4)]           # the navigating bridge, port half: its wings thrown out and forward, its tail round the mast's legs
WH = [(.55, 41.0), (1.1, 40.3), (1.5, 39.3), (1.95, 36.9), (1.95, 34.9)]                                                            # the wheelhouse
UB = [(0, 41.75), (.85, 41.5), (1.45, 40.7), (1.7, 39.6), (1.75, 37.7)]                                                             # the compass platform's round nose
UW = [(2.05, 37.75), (3.45, 34.5), (2.75, 33.2)]                                                                                    # and its after corners


def bridges(out):
    B = P('Bridge'); out.append(B); B.crease = 26
    nb = both([(.55, 41.05), (1.15, 40.35)]+NB); deck_(B, nb, BRD, 'wood', .1); fl = BRD
    for s in S_:
        dodger(B, S(s, NB[:4]), fl-.06, 17.6); dodger(B, S(s, NB[3:5]), fl-.06, 17.6); dodger(B, S(s, NB[4:7]), fl-.06, 17.6); rails(B, S(s, NB[6:]), fl, closed=False, every=.9)
        # the side lamp in its painted box under the wing's tip: red to port, green to starboard
        B.push(T(s*8.45, 16.35, 37.3)); c = 'red' if s > 0 else 'green' ; c = c if c == 'red' else GREEN; B.box(.08, .55, 1.15, s*-.18, 0, .1, .02, c); B.box(.42, .55, .06, s*.0, 0, -.42, .02, c); B.lathe([(.14, -.2), (.16, -.14), (.16, .14), (.12, .2), (0, .24)], 0, 0, -.15, 'y', 14, c); B.pop()
        # slim pillars to the shelter deck, each with its brass foot; braces
        for x, z, y1 in ((3.25, 39.35, 0), (7.6, 37.3, 0), (4.25, 31.6, 0), (2.6, 36.2, 0), (5.2, 36.9, 0)):
            y0 = S2 if x < 5 else (S1 if x > 7 else S2); xx = x if x != 3.25 else 1.95; B.tube([(s*xx, y0, z if x != 3.25 else 38.0), (s*xx, fl-.1, z if x != 3.25 else 38.0)], .075, 10, 'grey'); B.lathe([(.17, 0), (.17, .03), (.09, .05)], s*xx, y0, z if x != 3.25 else 38.0, 'y', 14, 'brass')
        for (a, b), (c_, d) in (((2.6, 36.2), (5.2, 36.9)), ((5.2, 36.9), (7.6, 37.3)), ((2.6, 36.2), (4.25, 31.6))): B.beam((s*a, fl-.2, b), (s*c_, fl-.2, d), .1, .18, 'grey')
        B.rod((s*5.2, 14.4, 36.9), (s*7.3, fl-.15, 37.3), .035, 6, 'grey'); B.rod((s*5.2, 14.4, 36.9), (s*3.2, fl-.15, 36.4), .035, 6, 'grey')
        # what stands on it: a dark binnacle, pelorus, a lit lamp, a locker of flags, lamps on posts
        voice(B, s*2.5, fl, 35.5, s*1.0); telegraph(B, s*3.0, fl, 36.0, s*.3); B.lathe([(.24, 0), (.24, .05), (.12, .1), (.1, .85), (.2, .9), (.24, 1.05), (.12, 1.2), (0, 1.22)], s*4.1, fl, 32.6, 'y', 18, 'grey'); flagbag(B, s*3.35, fl, 30.3, 1.2); [B.tube([(s*(2.35+e), fl, 33.9), (s*(2.9+e), UPD-.05, 35.2)], .05, 7, 'lino') for e in (0, .5)]; B.stairs((s*2.6, fl, 33.8), (s*2.9, UPD, 35.2), .5)
        B.stairs((s*3.3, S2, 27.6), (s*3.3, fl, 29.9), .6)
    # the wheelhouse of dark timber: drop lights cut through all round it, a grey foot on its stem, its white-barred doors; a room inside
    w = both(WH); c = (0, 37.5)
    for s in S_:
        q = S(s, WH); [glazed(B, [a, b], fl, 17.32, 18.06, UPD-.08, .78, c, th=.07, mull=.16, mat='lino') for a, b in zip(q[:-1], q[1:])]; B.tube([(s*(x+.02), 17.22, z) for x, z in WH], .03, 5, 'lino')
        for a, b in zip(WH, WH[1:]):
            l = math.dist(a, b); k = max(1, round(l/.16)); W = math.atan2(-(b[1]-a[1]), b[0]-a[0])
            for i in range(k): t = (i+.5)/k; n = Vector((-(b[1]-a[1])/l, 0, (b[0]-a[0])/l)); n = n if n.x > 0 or n.z > .9 else n; x, z = lerp(a[0], b[0], t), lerp(a[1], b[1], t); B.cube(.02, .84, .02, s*(x+n.x*.012), fl+.44, z+n.z*.012, 'black') if k > 1 else None
        x, z, W = wallspot((1.95, 34.9), (1.95, 36.9), .5); [B.lathe([(0, -.05), (.05, -.03), (.05, .03), (0, .05)], s*1.99, fl+.95, zz, 'y', 10, 'brass') for zz in (35.5, 36.3)]
    glazed(B, [(.55, 41.0), (-.55, 41.0)], fl, 17.32, 18.06, UPD-.08, .6, c, th=.07, mull=.16, mat='lino'); glazed(B, [(1.95, 34.9), (-1.95, 34.9)], fl, 17.32, 18.06, UPD-.08, .9, c, th=.07, mull=.14, mat='lino'); body(B, [flat([(x*.9, 37.6+(z-37.6)*.94) for x, z in w], 15.95), flat([(x*1.02, z) for x, z in w], 16.3), flat([(x*1.02, z) for x, z in w], fl-.06)]); B.tube([(x*1.03, fl+.02, z) for x, z in w], .05, 6, 'grey', closed=True)
    compass(B, 0, fl, 40.1); telegraph(B, .6, fl, 39.5, 0); telegraph(B, -.6, fl, 39.5, 0); B.lathe([(0, -.05), (.42, -.05), (.46, 0), (.42, .05), (0, .05)], 0, fl+.95, 38.9, 'z', 26, 'lino'); B.box(.24, .9, .3, 0, fl+.45, 38.6, .03, 'lino'); [bench(B, s*1.2, fl, 36.2, .6, 1.5) for s in S_]
    # the compass platform, planked; canvas round its nose and its after corners, hoops for an awning over them
    nose = both(UB[1:])[::-1]; nose = [(-x, z) for x, z in UB[::-1]]+UB[1:]; ub = both(UB[1:]+UW+[(1.3, 32.9)]); deck_(B, ub, UPD, 'wood', .1); dodger(B, nose, UPD-.14, 19.86); hp = [(x, UPD-.2, z) for x, z in nose]; B.tube(hp, .05, 6, 'grey')
    for s in S_:
        dodger(B, S(s, UW), UPD-.14, 19.7); B.tube([(s*1.95, fl, 37.4), (s*1.95, UPD-.1, 37.4)], .07, 10, 'grey'); B.tube([(s*3.2, fl, 34.7), (s*3.2, UPD-.1, 34.7)], .07, 10, 'grey'); [plate3(B, [(s*a*.55, UPD-.1, b-1.0), (s*a*.97, UPD-.1, b-.1), (s*a*.55, UPD-.75, b-1.05)], .06) for a, b in ((1.1, 41.2), (1.7, 39.8))]
        sl(B, s*2.35, UPD, 35.65); sema(B, s*1.25, UPD, 38.35, s*.35); voice(B, s*.95, UPD, 40.7, s*.4); telegraph(B, s*1.1, UPD, 39.7, s*.3); h = [(s*1.62, UPD, 40.0), (s*1.7, 20.6, 40.05), (s*1.5, 21.1, 40.2), (s*.75, 21.2, 41.35), (s*.62, 20.9, 41.55), (s*.6, 19.9, 41.6)]; B.tube(smooth(h, 5), .035, 7, 'grey'); B.tube([(s*.45, UPD, 37.6), (s*.45, 20.9, 37.6), (-s*.45, 20.9, 37.6)], .03, 6, 'grey')
        B.tube([(s*2.7, UPD, 33.6), (s*2.7, 20.9, 33.6), (s*.6, 20.95, 33.9)], .03, 6, 'grey')
    compass(B, 0, UPD, 40.45); B.box(1.25, .1, 1.1, 0, UPD+.75, 38.95, .03, 'lino'); [B.beam((a*.5, UPD, 38.95+b*.42), (a*.5, UPD+.72, 38.95+b*.42), .06, .06, 'grey') for a in S_ for b in S_]; B.lathe([(.16, 0), (.16, .9), (.24, .95), (.24, 1.1), (0, 1.15)], .9, UPD, 37.9, 'y', 16, 'grey')
    return B


# ---- a tripod, and the open top both carry --------------------------------------------------------------------------------------------------------------------
def top_(M, zc, f, lamps):
    "her spotting top, the same on both masts, `f` which way its lamp looks: the star, the box with its roof on posts, the lamp's stage, the small stage"
    Z = lambda d: zc+f*d; y = 33.28; W2, Zf, Za = 1.55, 2.05, -2.15
    for s in S_:
        for d in (4.0, -4.3): webbed(M, (s*.12, y, Z(.25 if d > 0 else -.25)), (s*2.02, y, Z(d)), 1.12, .1, 4); [M.rod((s*(2.0-.1*e), y, Z(d*(1-.03*e))), (s*(2.35+.1*e), y+1.45, Z(d*(1.05-.06*e))), .028, 6, 'grey') for e in (0, 1, 2)]
        webbed(M, (s*.3, y, Z(0)), (s*W2, y, Z(0)), 1.0, .3, 1, .06)
    for d in (4.0, -4.3):              # the netting spread between each pair
        k = math.copysign(1, d)
        for i in range(1, 12): t = i/11.0*.94; M.rod((-2.02*t, y+.03, Z(d*t)), (2.02*t, y+.03, Z(d*t)), .012, 4, 'grey')
        for e in (-.7, -.35, 0, .35, .7): M.rod((e*.4, y+.03, Z(d*.3)), (2.02*.94*e, y+.03, Z(d*.94)), .012, 4, 'grey')
    o = [(W2, Z(Zf)), (W2, Z(Za)), (-W2, Z(Za)), (-W2, Z(Zf))]; o = o if area_(o) > 0 else o[::-1]; deck_(M, o, 33.42, 'wood', .1)
    for a, b in zip(o, o[1:]+o[:1]): M.wall([a, b], lambda x, z: 33.36, lambda x, z: 34.62, .04); M.wall([b, a], lambda x, z: 33.36, lambda x, z: 34.62, .04)
    M.tube(flat(o, 34.63), .045, 6, 'grey', closed=True); M.tube(flat(o, 33.38), .03, 5, 'grey', closed=True); [M.cube(.05, 1.15, .05, x*.97, 34.0, zc+(z-zc)*.97, 'grey') for x, z in o]
    for x, z in [(s*W2, Z(q)) for s in S_ for q in (Zf, Za)]+[(s*W2, Z(-1.3)) for s in S_]: M.rod((x, 34.6, z), (x, 35.55, z), .045, 7, 'grey')
    [M.rod((W2, 34.75+.25*i, Z(-1.3)), (W2, 34.75+.25*i, Z(-1.75)), .02, 5, 'grey') for i in range(4)]; M.rod((W2, 34.6, Z(-1.75)), (W2, 35.55, Z(-1.75)), .025, 6, 'grey')
    # the roof: its edge turned down in a curve, a camber up to its after end
    q = lambda k, h, r=.28: [(x*k, h(d), Z(d*k)) for x, d in [(sx*(W2+.06-r)+r*math.cos(t), sz*(2.12-r)-.05+r*math.sin(t)) for sx, sz, t0 in ((1, 1, 0), (-1, 1, pi/2), (-1, -1, pi), (1, -1, 1.5*pi)) for t in [t0+pi/2*i/5 for i in range(6)]]]
    up = lambda e: (lambda d: 35.52+e+.1*max(0, .5-.35*d)); body(M, [q(1, up(-.06)), q(1.02, up(0)), q(1.0, up(.14)), q(.93, up(.24)), q(.8, up(.32)), q(.4, up(.4))]); body(M, [q(.96, up(-.1)), q(.96, up(-.05))])
    # inside: a rangefinder on its column, sights, voice pipes of brass
    M.lathe([(.3, 33.42), (.3, 33.5), (.14, 33.6), (.12, 34.5), (0, 34.5)], 0, 0, Z(.7), 'y', 18, 'grey'); M.cyl(.13, 2.4, 0, 34.72, Z(.7), 'x', 16, .02, 'dark'); [M.cyl(.15, .22, e*1.1, 34.72, Z(.7), 'x', 16, .02, 'grey') for e in S_]; telegraph(M, .95, 33.42, Z(-.5), .4); telegraph(M, -.95, 33.42, Z(1.3), .4)
    for x, d in ((1.1, 1.5), (-1.1, -1.0), (.4, 1.75), (-.5, -1.7)): M.tube([(x, 33.42, Z(d)), (x, 34.75, Z(d)), (x, 34.85, Z(d+.05))], .04, 7, 'brass'); M.lathe([(.04, 0), (.12, .16), (.12, .18), (0, .06)], x, 34.85, Z(d+.05), 'y', 12, 'brass')
    M.box(.5, .4, .5, 1.1, 34.8, Z(.9), .04, 'grey'); M.box(.34, .34, .34, -1.1, 34.75, Z(.2), .04, 'grey')
    # the lamp's stage: a round end before, square abaft, on deep knees; its rail leans out
    y = 30.28; n = 16; rim = [(1.45*math.cos(t), 2.05+1.45*math.sin(t)) for t in [pi*i/n for i in range(n+1)]]+[(-1.45, .2), (-.95, -2.6), (.95, -2.6), (1.45, .2)]; o = [(x, Z(d)) for x, d in rim]; o = o if area_(o) > 0 else o[::-1]; deck_(M, o, y, 'wood', .1); [M.tube(flat(o, v), r, 6, 'grey', closed=True) for v, r in ((y-.05, .06), (y-.26, .05))]; body(M, [flat([(x*.985, zc+(z-zc)*.99) for x, z in o], y-.26), flat([(x*.985, zc+(z-zc)*.99) for x, z in o], y-.1)])
    lean = [(x*1.09, Z(d*1.045 if d > 0 else d*1.02)) for x, d in rim]; base = [(x*.97, Z(d*.98)) for x, d in rim]
    for v in (.55, 1.05): t = v/1.05; M.tube([(lerp(a[0], b[0], t), y+v, lerp(a[1], b[1], t)) for a, b in zip(base, lean)], .028, 6, 'grey', closed=True)
    for i in list(range(0, n+1, 2))+[n+1, n+2, n+3, n+4]: a, b = base[i], lean[i]; M.rod((a[0], y, a[1]), (b[0], y+1.05, b[1]), .025, 5, 'grey')
    sl(M, 0, y, Z(2.35)); [knee(M, (s*.62, y-.28, Z(.5)), (s*.62, y-.28, Z(3.0)), 1.0, .06, False) for s in S_]; [knee(M, (s*.5, y-.28, Z(-.5)), (s*.5, y-.28, Z(-2.5)), .8, .06, True) for s in S_]; [M.box(.26, .5, .26, s*1.1, y+.25, Z(-1.9), .03, 'grey') for s in S_]; M.lathe([(.14, 0), (.14, .9), (.2, .95), (.2, 1.15), (0, 1.2)], 1.0, y, Z(-.6), 'y', 14, 'grey')
    lamps.append((0, y+.1, Z(2.35), f))
    # the small stage under it, between two pierced brackets
    y = 26.2; rim = [(.95*math.cos(t), 2.15+.95*math.sin(t)) for t in [pi*i/12 for i in range(13)]]; o = [(x, Z(d)) for x, d in rim+[(-.95, .2), (.95, .2)]]; o = o if area_(o) > 0 else o[::-1]; deck_(M, o, y, 'wood', .08); M.tube([(x, y-.05, Z(d)) for x, d in rim], .05, 6, 'grey')
    for s in S_: webbed(M, (s*.95, y-.08, Z(.3)), (s*.95, y-.08, Z(2.2)), .72, .2, 2, .06, lip=.08); body(M, [[(s*x, v, Z(d)) for x, v, d in ((0, y-.3, 3.05), (.95, y-.3, 2.2), (.95, y-.08, 2.2), (0, y-.08, 3.05))][:: 1], [(s*x, v, Z(d)) for x, v, d in ((0, y-.3, 3.0), (.9, y-.3, 2.15), (.9, y-.08, 2.15), (0, y-.08, 3.0))]]) if 0 else None
    r2 = [(.95, .3)]+rim+[(-.95, .3)]; [M.tube([(x*(1+.07*v), y+v, Z(d*(1+.03*v))) for x, d in r2], .025, 6, 'grey') for v in (.35, .7, 1.05)]; [M.rod((x, y, Z(d)), (x*1.07, y+1.05, Z(d*1.03)), .024, 5, 'grey') for x, d in r2[::2]]
    M.lathe([(.22, 0), (.22, .05), (.1, .1), (.08, 1.15), (.14, 1.2), (0, 1.25)], .2, y, Z(2.3), 'y', 16, 'grey'); M.rod((-.35, y+1.35, Z(2.3)), (.75, y+1.35, Z(2.3)), .04, 7, 'grey'); M.lathe([(0, -.14), (.1, -.1), (.1, .1), (0, .14)], .2, y+1.45, Z(2.3), 'z', 12, 'brass')
    [M.rod((e, y, Z(1.35)), (e, 30.2, Z(1.35)), .025, 5, 'grey') for e in (-.2, .2)]; [M.rod((-.2, y+.33*i, Z(1.35)), (.2, y+.33*i, Z(1.35)), .018, 4, 'grey') for i in range(1, 12)]


def spar(M, y, z, h, r=.1, foot=True):
    "a yard of bare timber: thick at its slings, its iron tips, the rope for men's feet under it"
    R = [(-h, r*.55), (-h*.55, r*.85), (-h*.15, r), (h*.15, r), (h*.55, r*.85), (h, r*.55)]; n = 12; M.loft([[(x, y+a*math.cos(2*pi*j/n), z+a*math.sin(2*pi*j/n)) for j in range(n)] for x, a in R], 'wood')
    for s in S_:
        M.lathe([(r*.62, -.12), (r*.62, .1), (r*.3, .14), (0, .14)], s*h, y, z, 'x' if s > 0 else '-x', 12, 'grey'); M.cyl(r*1.25, .34, 0, y, z, 'x', 14, .02, 'grey') if s > 0 else None
        if foot: M.tube([(s*.25, y-.1, z), (s*.5, y-.55, z), (s*h*.34, y-.62, z), (s*h*.4, y-.48, z), (s*h*.66, y-.62, z), (s*h*.72, y-.48, z), (s*h*.9, y-.5, z), (s*h*.98, y-.05, z)], .014, 4, 'canvas'); [M.rod((s*h*t, y, z), (s*h*t, y-.48, z), .012, 3, 'canvas') for t in (.4, .72)]


def tripod(M, zc, foot, legs, head=32.9, r=.6):
    M.crease = 34; M.tube([(0, foot, zc), (0, head, zc)], r, 40, 'grey'); M.lathe([(r+.3, 0), (r+.3, .05), (r+.1, .09), (r, .3)], 0, foot, zc, 'y', 36, 'brass'); [M.ring(r+.006, .02, 0, v, zc, 'y', 36, 4, 'grey') for v in (foot+4.2, foot+8.4, 25.0)]
    (x0, y0, z0), (x1, y1, z1) = legs
    for s in S_:
        d = Vector((s*(x1-x0), y1-y0, z1-z0)).normalized(); M.tube([(s*x0, y0, z0), (s*x1, y1, z1)], r*.97, 36, 'grey'); M.lathe([(r+.3, 0), (r+.3, .05), (r+.1, .09), (r, .12)], s*x0, y0, z0, 'y', 36, 'brass'); [M.beam(tuple(Vector((s*x0, y0, z0))+Vector((s*.0, 0, 0))), tuple(Vector((s*x0, y0, z0))+d*.01), .01, .01, 'grey')]
    M.loft([[(a*math.cos(t), v, lerp(zc, z1, .45)+b*math.sin(t)) for t in [2*pi*i/40 for i in range(40)]] for v, a, b in ((28.35, 1.12, 1.18), (28.4, 1.16, 1.22), (29.72, .98, 1.12), (30.0, .9, 1.06))], 'grey')


def foremast(out, lamps):
    M = P('Foremast'); out.append(M); tripod(M, FZ, S2, ((4.45, S2, 29.0), (.55, 29.1, 33.95))); top_(M, FZ, 1, lamps); z = 33.05
    timber(M, z, 29.3, 63.7, [(29, .2), (46, .17), (54, .11), (63.7, .05)])
    M.push(T(0, 0, FZ)); M.rungs(0, S2+.3, 26.0, .6, 'z+', .42, .33, .12); [M.tube([(e, S2+.3, .74), (e, 26.0, .74)], .02, 5, 'grey') for e in (-.21, .21)]; M.pop()
    spar(M, 28.73, 35.5, 8.67, .17); M.cyl(.24, .5, 0, 28.73, 35.5, 'x', 18, .03, 'grey')
    for y, h, r in ((38.43, 5.78, .12), (44.64, 3.88, .1), (54.78, 3.44, .09)): spar(M, y, z+.18, h, r)
    topmast(M, z); M.box(.3, .3, .3, 0, 47.6, z, .04, 'grey'); M.lathe([(0, 0), (.16, .02), (.16, .1), (0, .14)], 0, 63.65, z, 'y', 14, 'grey')
    return M


def timber(M, z, y0, y1, t):
    R = table(t); n = 16; M.loft([[(R(v)*math.cos(2*pi*j/n), v, z+R(v)*math.sin(2*pi*j/n)) for j in range(n)] for v in [lerp(y0, y1, i/14) for i in range(15)]], 'wood')


def topmast(M, z):
    "its timber, the iron bands, the long ladder up its after side"
    a = z-.42; [M.rod((e, 36.2, a), (e*.8, 53.8, a+.1), .018, 4, 'rail') for e in (-.19, .19)]; [M.rod((-.18, 36.4+.4*i, a), (.18, 36.4+.4*i, a), .014, 4, 'rail') for i in range(44)]; [M.ring(.19, .035, 0, v, z, 'y', 18, 5, 'grey') for v in (36.3, 42.0, 50.6)]; [M.beam((0, v, z), (0, v, a+.05), .06, .05, 'grey') for v in (38, 43, 48, 53)]


def mainmast(out, lamps):
    M = P('Mainmast'); out.append(M); tripod(M, MZ, AR, ((3.3, AR, -33.3), (.55, 29.1, -30.4))); top_(M, MZ, -1, lamps); z = -27.85
    timber(M, z, 29.3, 60.35, [(29, .2), (44, .17), (54, .1), (60.4, .05)]); topmast(M, z)
    for y, h, r in ((41.5, 5.71, .12), (54.25, 3.44, .09)): spar(M, y, z-.18, h, r)
    M.push(T(0, 0, MZ) @ RY(pi)); M.rungs(0, 15.2, 26.0, .6, 'z+', .42, .33, .12); M.pop(); M.lathe([(0, 0), (.16, .02), (.16, .1), (0, .14)], 0, 60.3, z, 'y', 14, 'grey')
    return M


# ---- her funnels ---------------------------------------------------------------------------------------------------------------------------------------------
def funnel(F, zc, hw, hl, y0, name):
    n = 80; C = lambda e, h: [((hw+e)*math.cos(2*pi*i/n), h, zc+(hl+e)*math.sin(2*pi*i/n)) for i in range(n)]; top = 21.15
    # the skirt and its ring of vents, the plain casing in lapped courses with a rusty band at each
    body(F, [C(.75, y0-.05), C(.75, y0+.5), C(.62, y0+.62), C(.06, y0+1.0)], caps=False); body(F, [C(.0, y0+.8), C(0, top)], caps=False); F.tube(C(.06, y0+1.0), .03, 5, 'grey', closed=True); F.tube(C(.76, y0+.5), .035, 5, 'grey', closed=True); F.tube(C(.78, y0+.02), .04, 5, 'brass', closed=True)
    for i in range(2, n, 2): a, b = C(.77, y0+.1)[i], C(.77, y0+.42)[i]; F.beam(a, b, .09, .1, 'grey')
    for h in (13.3, 15.35, 17.4, 19.4): (F.tube(C(.012, h), 1, mat='grey', closed=True, sq=(.16, .03)), F.tube(C(.02, h), .022, 5, 'dark', closed=True)) if h > y0+1 else None
    for i in range(0, n, 8): F.beam(C(.002, y0+1.0)[i], C(.002, top)[i], .05, .016, 'grey')
    # the black cap: a broad brim, a dark hollow over it, the raised lip, the wire cage
    body_(F, [C(.02, top-.05), C(.07, top+.02), C(.36, top+.44), C(.39, top+.5), C(.35, top+.56), C(.06, top+.56), C(.04, top+.92), C(.14, top+1.18), C(.18, top+1.26), C(.13, top+1.32), C(.1, top+1.3), C(-.1, top+.9), C(-.12, 17.0)], 'black'); m = C(-.1, 17.2); F.add(m, [tuple(range(n)), tuple(range(n))[::-1]], 'black')
    F.tube(C(.02, top-.06), .05, 6, 'white', closed=True); F.tube(C(.38, top+.5), .03, 5, 'dark', closed=True); F.tube(C(.17, top+1.27), .04, 6, 'dark', closed=True)
    F.beam((-hw+.1, 20.8, zc), (hw-.1, 20.8, zc), .1, .3, 'dark'); F.beam((0, 20.8, zc-hl+.1), (0, 20.8, zc+hl-.1), .1, .3, 'dark'); y = top+1.68
    F.tube(C(.34, y-.1), .035, 6, 'dark', closed=True); F.tube(C(-.9, y+.14), .028, 5, 'dark', closed=True)
    for i in range(0, n, 8): q = C(.34, 0)[i]; F.rod(C(.15, top+1.28)[i], C(.34, y-.1)[i], .028, 5, 'dark'); F.tube([(q[0]*t, y-.1+.34*(1-t*t), zc+(q[2]-zc)*t) for t in [j/8 for j in range(9)]], .022, 5, 'dark')
    return C


def funnels(out):
    F = P('Funnels'); out.append(F); F.crease = 30
    for zc, hw, hl, y0, nm in ((F1, 2.8, 3.02, S2, 'Fore'), (F2, 2.35, 2.82, AR, 'After')):
        C = funnel(F, zc, hw, hl, y0, nm); at = lambda a, d, h: ((hw+d)*math.sin(a), h, zc+(hl+d)*math.cos(a))
        pp = ((0.0, .2, 20.0), (pi, .24, 19.8), (pi-.42, .13, 19.5)) if zc > 0 else ((0.0, .2, 20.1), (pi, .28, 20.1), (pi+.45, .1, 19.0), (.5, .1, 18.6))
        for a, r, top in pp:
            x, _, z = at(a, r+.12, 0); F.tube([(x, y0, z), (x, top, z)], r, 18, 'grey'); F.lathe([(r, 0), (r*1.22, .05), (r*1.22, .4), (r*1.05, .48), (r*.8, .5), (r*.8, .2)], x, top-.05, z, 'y', 20, 'grey'); [F.beam((x, v, z), at(a, -.02, v), .12, .09, 'grey') for v in (14.3, 16.3, 18.4)]; [F.ring(r+.012, .02, x, v, z, 'y', 18, 4, 'grey') for v in (14.3, 16.3, 18.4)]
        for a in (.9, -.9, 2.3, -2.3): x, _, z = at(a, .03, 0); F.push(T(x, 0, z) @ RY(math.atan2(math.sin(a)/hw, math.cos(a)/hl))); F.rungs(0, y0+1.1, 20.9, 0, 'z+', .4, .38, .09) if abs(a) < 1 else None; F.pop()
        for s in S_: [F.rod(at(s*a, .05, 19.3), (s*(4.6 if zc > 0 else 3.9), y0+.05, zc+dz), .014, 4, 'rail') for a, dz in ((1.0, 2.6), (2.1, -2.7))]
        # broad box vents with sloped white lids at its foot; the fore one's stage before it with sirens
        for s, dz in ((1, -3.4), (-1, -3.4), (1, 2.7), (-1, 2.7)) if zc < 0 else ((1, 3.5), (-1, 3.5)):
            o = lambda a, b: [(s*2.15-a, zc+dz*1.0-b), (s*2.15+a, zc+dz-b), (s*2.15+a, zc+dz+b), (s*2.15-a, zc+dz+b)]; x = 2.15; body(F, [flat(o(.95, .8), y0-.02), flat(o(.95, .8), y0+.62)]); [F.cube(1.5, .3, .03, s*x, y0+.38, zc+dz+e*.81, 'black') for e in S_]; [F.cube(.03, .3, 1.2, s*(x+e*.96), y0+.38, zc+dz, 'black') for e in S_]; body(F, [flat(o(1.12, .97), y0+.6), flat(o(1.12, .97), y0+.72), flat(o(.72, .55), y0+.98)])
    # the sirens' perch over the fore funnel's brow
    z = F1+3.05; o = [(-1.1, z), (1.1, z), (1.1, z+.9), (-1.1, z+.9)]; deck_(F, o, 18.3, 'deck', .07); rails(F, o[1:]+o[:1], 18.3, closed=False, every=.8); [knee(F, (s*.85, 18.22, z), (s*.85, 18.22, z+.85), .7, .05, False) for s in S_]
    for s in S_: F.rod((s*.55, 18.3, z+.5), (s*.55, 19.5, z+.5), .07, 8, 'grey'); F.lathe([(.1, 0), (.13, .2), (.13, .6), (.2, .75), (.22, .8), (0, .7)], s*.55, 19.45, z+.5, 'y', 16, 'grey'); F.tube([(s*.4, 20.3, z-.05), (s*.4, 20.55, z+.5), (s*.1, 20.6, z+.9)], .05, 8, 'grey')
    return F


# ---- the flying deck over her two midship turrets, and all it carries --------------------------------------------------------------------------------------------------
HX, G0, G1 = 3.55, 22.3, -17.85
def flying(out):
    B = P('Flying_Deck'); out.append(B); B.crease = 28; o = [(HX, G1), (HX, G0), (-HX, G0), (-HX, G1)]; deck_(B, o, FD, 'lino', .08); strips_on(B, o, FD, [20.4-2.0*k for k in range(19) if k != 9], [-1.9, 1.9]); B.prism(o if area_(o) > 0 else o[::-1], 12.72, 12.78, 'grey')
    for s in S_:
        x = s*HX; B.slab(*sorted((x-.05, x+.05)), 11.72, 14.06, G1, G0, 'grey'); B.beam((x, 11.74, G1), (x, 11.74, G0), .34, .1, 'grey'); B.beam((x, 14.08, G1), (x, 14.08, G0), .22, .07, 'grey'); B.beam((x+s*.06, 13.62, G1), (x+s*.06, 13.62, G0), .1, .08, 'grey'); n = 46
        for i in range(n+1): z = lerp(G1+.2, G0-.2, i/n); B.beam((x+s*.07, 11.8, z), (x+s*.07, 13.6, z), .1, .06, 'grey'); i % 4 or B.beam((x-s*.07, 11.8, z), (x-s*.07, 12.7, z), .08, .1, 'grey')
        # struts from its foot to the two houses, slim pillars amidships
        B.tube([(s*3.6, 11.7, 18.6), (s*4.75, 9.3, 22.2)], .12, 9, 'grey'); B.tube([(s*3.6, 11.7, -12.7), (s*3.95, 9.3, -17.9)], .12, 9, 'grey'); B.tube([(s*3.35, 7.7, 1.9), (s*3.35, 11.7, 1.9)], .11, 12, 'grey'); B.lathe([(.26, 0), (.26, .05), (.13, .12)], s*3.35, fc(3.35, 1.9), 1.9, 'y', 16, 'grey'); [B.rod((s*3.35, 11.0, 1.9), (s*3.5, 11.7, 1.9+e), .05, 7, 'grey') for e in (-.8, .8)]
        rails(B, [(s*(HX-.02), z) for z in [lerp(G0-.3, G1+.3, i/30) for i in range(31)]], 14.1, closed=False, every=3.1)
    for z in [lerp(G1+1, G0-1, i/12) for i in range(13)]: B.beam((-HX, 12.6, z), (HX, 12.6, z), .12, .26, 'grey')
    for s in S_:
        # two steam boats forward of the pole, two great pulling launches abaft it, each on its chocks; a dinghy by the pole
        steamboat(B, s*2.05, 14.55, 14.15, 0, 15.5, 2.75, 1.55); pulling(B, s*1.95, 14.42, -11.15, 0, 13.9, 3.2, 1.7); pulling(B, s*2.9, 13.86, -1.75, 0, 4.9, 1.35, .68)
        for z in (19.0, 16.1, 11.9, 9.2): chock(B, s*2.05, z, .78, 1.2)
        for z in (-6.9, -9.6, -12.7, -15.4): chock(B, s*1.95, z, .68, 1.45)
        B.box(.9, .5, 1.0, s*2.7, FD+.25, 4.6, .03, 'grey'); [B.tube([(s*(1.2+e), FD, 5.3), (s*(1.2+e), FD+1.9, 3.3)], .05, 7, 'lino') for e in (0, .6)]; [B.tube([(s*(1.2+e), FD, -2.1), (s*(1.2+e), FD+1.9, -.1)], .05, 7, 'lino') for e in (0, .6)]
        B.box(1.0, .4, 2.6, s*2.9, FD+.2, .5+2.6, .03, 'grey') if 0 else None
        for z in (21.4, 7.3, -3.9): lid(B, s*3.2, FD, z, .2, .34)
    return B


def chock(B, x, z, h, w):
    for s in S_: plate3(B, [(x+s*.25, FD, z), (x+s*w, FD, z), (x+s*w, FD+h, z), (x+s*.35, FD+h*.55, z)], .12); B.box(.3, .1, .3, x+s*w*.9, FD+.05, z, .02, 'grey')


def steamboat(B, x, y, z, yaw, L_, W_, H_):
    "one of her steam picket boats: a domed cuddy forward, the long boiler casing with brass rails, her funnel laid down, a cowl, a square cabin aft"
    with B.at(T(x, y, z) @ RY(yaw)):
        R, hw, hy = hull_(B, 0, 0, 0, L_, W_, H_, 0, 'grey', full=.9); B.add([(s*r[-1][0]*.98, r[-1][1]-.03, r[-1][2]) for r in R for s in S_], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(R)-1)], 'wood'); u = lambda t: t*L_/2; D = H_-.05; k = W_/2
        B.add([(s*a*1.004, b, c) for r in R for s in S_ for a, b, c in [r[0], r[1], r[2]]], [q for i in range(len(R)-1) for j, e in ((0, 1), (1, 1), (3, -1), (4, -1)) for q in [((i*6+j, i*6+j+1, i*6+j+7, i*6+j+6) if e > 0 else (i*6+j, i*6+j+6, i*6+j+7, i*6+j+1))]], 'black')
        B.tube([(s*(hw(t)*.985), hy(t)-.3, u(t)) for s in (1,) for t in [lerp(-.95, .9, i/20) for i in range(21)]], .025, 5, 'brass'); B.tube([(-(hw(t)*.985), hy(t)-.3, u(t)) for t in [lerp(-.95, .9, i/20) for i in range(21)]], .025, 5, 'brass')
        dome = lambda a, l, h, m=14: [[(a*c*math.cos(t), D+h*c**.5*math.sin(t) if c > 0 else D, 0) for t in [pi*i/m for i in range(m+1)]] for c in (0,)]
        G = []
        for i in range(9): q = -1+2*i/8; c = max(.02, 1-q*q)**.42; G.append([(k*.62*c*math.cos(t), D+.78*c*math.sin(t), u(.56)+q*1.15) for t in [pi*j/14 for j in range(15)]])
        body(B, G); [brass_port(B, s*k*.58, D+.36, u(.56)+e, s*pi/2, .11) for s in S_ for e in (-.4, .35)]
        ca = lambda a, h, z0, z1, m='grey', e=.08: body(B, [[(x_, v, zz) for x_, v in ((-a, D-.05), (-a, D+h-e), (-a+e*1.5, D+h), (a-e*1.5, D+h), (a, D+h-e), (a, D-.05))] for zz in (z0, z1)], m)
        ca(k*.66, .85, u(-.34), u(.34)); ca(k*.72, 1.28, u(-.64), u(-.36)); ca(k*.6, .5, u(-.82), u(-.64)); B.box(k*1.55, .06, u(.3), 0, D+1.3, u(-.5), .02, 'grey')
        for s in S_:
            [brass_port(B, s*(k*.66+.005), D+.45, u(t), s*pi/2, .1) for t in (-.26, -.12, .1, .24)]; [(B.cube(.03, .36, .36, s*(k*.72+.005), D+.78, u(t), 'brass'), B.cube(.035, .28, .28, s*(k*.72+.01), D+.78, u(t), 'black')) for t in (-.42, -.5, -.58)]; h = [(s*k*.5, D+.85, u(-.3)), (s*k*.5, D+1.1, u(-.3)), (s*k*.5, D+1.1, u(.12)), (s*k*.5, D+.85, u(.12))]; B.tube(h, .022, 5, 'brass'); [B.rod((s*k*.5, D+.85, u(t)), (s*k*.5, D+1.1, u(t)), .016, 4, 'brass') for t in (-.2, -.1, 0)]; B.tube([(s*k*.6, D+1.34, u(-.62)), (s*k*.6, D+1.48, u(-.62)), (s*k*.6, D+1.48, u(-.38)), (s*k*.6, D+1.34, u(-.38))], .02, 5, 'brass')
        cowl(B, 0, D+.8, u(-.05), 0, .85, .2); cowl(B, k*.3, D+.8, u(-.24), pi, .6, .15); B.cyl(.24, 1.5, 0, D+1.1, u(.12), 'z', 18, .02, 'black'); B.lathe([(.3, 0), (.3, .2), (0, .2)], 0, D+.8, u(.24), 'y', 18, 'dark'); B.rod((0, D, u(.93)), (0, D+.9, u(.96)), .03, 5, 'lino'); B.rod((0, D, u(-.93)), (0, D+1.1, u(-1.0)), .03, 5, 'lino'); B.cube(k*1.2, .05, u(.12), 0, D+.06, u(-.9), 'wood')


# ---- her derrick: a bare thick pole between the turrets, two lamps' stages on it, a long boom stowed each way ----------------------------------------------------------------------
def derrick(out, lamps):
    D_ = P('Derrick'); out.append(D_); D_.crease = 32; z = DZ; R = table([(7, .88), (14, .84), (22, .76), (32.5, .66)])
    D_.loft([[(R(v)*math.cos(2*pi*j/40), v, z+R(v)*math.sin(2*pi*j/40)) for j in range(40)] for v in (7.5, 11, 14, 18, 22.5, 27, 32.6)], 'grey'); D_.lathe([(.66, 32.5), (.72, 32.62), (.72, 32.78), (.86, 32.86), (.95, 33.0), (.97, 33.3), (.9, 33.58), (.6, 33.72), (0, 33.76)], 0, 0, z, 'y', 44, 'grey')
    [D_.ring(R(v)+.01, .03, 0, v, z, 'y', 40, 5, 'grey') for v in (15.9, 19.2, 24.8, 27.9, 31.3)]; D_.lathe([(1.25, -.02), (1.25, .07), (1.0, .12), (.9, .3)], 0, FD, z, 'y', 40, 'brass'); D_.lathe([(1.2, -.02), (1.2, .1), (.9, .3)], 0, fc(0, z), z, 'y', 40, 'grey'); D_.box(1.7, 1.9, 1.9, 0, fc(0, 0)+.95, 3.9, .05, 'grey'); hatchbox(D_, 4.6, fc(4.6, 1.8), 1.8, 1.5, 1.4, 1.0); D_.box(1.1, 1.5, 1.1, 4.3, fc(4.3, .6)+.75, .2, .04, 'grey'); D_.box(1.1, 1.5, 1.1, -4.3, fc(4.3, .6)+.75, .2, .04, 'grey')
    for y, hx, hz, big in ((22.45, 3.05, 1.35, 1), (19.75, 2.3, 1.05, 0)):
        a = hx-hz; o = [(sx*a+hz*math.cos(t), z+hz*math.sin(t)) for sx, t0 in ((1, -pi/2), (-1, pi/2)) for t in [t0+pi*i/14 for i in range(15)]]; o = o if area_(o) > 0 else o[::-1]; deck_(D_, o, y, 'wood', .08); body(D_, [flat([(x*.86, z+(q-z)*.8) for x, q in o], y-.36), flat(o, y-.16), flat(o, y-.06)]); rails(D_, [(x*.985, z+(q-z)*.97) for x, q in o], y, closed=True, every=1.05)
        for s in S_:
            knee(D_, (s*.7, y-.2, z), (s*hx*.9, y-.2, z), 1.0, .07, False)
            if big: sl(D_, s*2.15, y, z); lamps.append((s*2.15, y+.1, z, 1)); D_.tube([(s*.9, y, z+.8), (s*.95, y+1.1, z+.85)], .05, 7, 'brass')
            else: D_.lathe([(.16, 0), (.16, .05), (.13, .08), (.12, .8)], s*1.55, y, z, 'y', 14, 'lino'); D_.lathe([(.14, .8), (.14, 1.1), (.26, 1.16), (.26, 1.24), (.08, 1.34), (0, 1.36)], s*1.55, y, z, 'y', 16, 'grey')
    D_.push(T(0, 0, z) @ RY(pi/2)); D_.rungs(0, 14.1, 32.0, .8, 'z+', .42, .36, .1); D_.pop()
    # the purchase's sheaves in brackets off the pole
    for y, yaw in ((27.6, .7), (27.6, .7+pi), (31.2, pi/2), (31.2, -pi/2), (30.0, 0.5), (26.4, pi)):
        with D_.at(T(0, y, z) @ RY(yaw)): [D_.beam((e*.2, v, .6), (e*.2, v*.4, 1.25), .06, .1, 'grey') for e in S_ for v in (.3, -.3)]; D_.cyl(.3, .22, 0, 0, 1.2, 'x', 22, .03, 'grey'); D_.cyl(.12, .5, 0, 0, 1.2, 'x', 14, .02, 'dark'); D_.rod((0, -.3, 1.25), (0, -.62, 1.3), .04, 6, 'dark')
    # the booms, each in its heel fork, its head a three-cornered frame with the block aloft
    for a, b, c, f in (((0, 16.65, 2.95), (-.45, 18.2, 20.3), (-.72, 20.0, 18.5), 1), ((.45, 16.15, 1.1), (.55, 17.5, -16.8), (.8, 19.5, -14.5), -1)):
        A, B, C = Vector(a), Vector(b), Vector(c); u = (B-A).normalized(); n = 20; w = u.cross(Vector((0, 1, 0))).normalized(); v = w.cross(u); D_.loft([[tuple(A.lerp(B, t)+(w*math.cos(q)+v*math.sin(q))*r) for q in [2*pi*j/n for j in range(n)]] for t, r in ((0, .15), (.08, .24), (.35, .31), (.65, .31), (.94, .24), (1, .18))], 'grey')
        D_.lathe([(0, -.34), (.3, -.34), (.34, -.28), (.34, .28), (.3, .34), (0, .34)], *B, 'x', 20, 'grey'); [D_.ring(.33, .03, *A.lerp(B, t), 'z', 20, 5, 'grey') for t in (.25, .5, .75)]
        for e in S_: D_.beam(tuple(B+w*e*.3), tuple(C+w*e*.12), .1, .08, 'grey'); D_.beam(tuple(A.lerp(B, .94)+w*e*.28), tuple(B.lerp(C, .55)+w*e*.2), .07, .06, 'grey')
        D_.lathe([(0, -.16), (.36, -.16), (.4, -.1), (.4, .1), (.36, .16), (0, .16)], *C, 'x', 20, 'grey'); D_.rod(tuple(C), (0, 31.2, z+f*1.0), .018, 4, 'rail'); [D_.beam((e*.24+a[0], a[1], z+f*.8), (e*.24+a[0], a[1]+.05, a[2]+f*.3), .1, .3, 'grey') for e in S_]; D_.cyl(.07, .7, a[0], a[1], a[2]+f*.1, 'x', 12, .01, 'dark')
        z1 = (18.8 if f > 0 else -15.6); y1 = lerp(a[1], b[1], (z1-a[2])/(b[2]-a[2]))-.3; x1 = lerp(a[0], b[0], (z1-a[2])/(b[2]-a[2])); [D_.beam((x1+e*.5, FD, z1), (x1+e*.12, y1, z1), .09, .09, 'grey') for e in S_]; D_.box(.6, .12, .24, x1, y1, z1, .03, 'grey')
    return D_


# ---- her after superstructure ------------------------------------------------------------------------------------------------------------------------------------
E0, E1, E2, AW = (3.35, -35.25), (8.4, -23.75), (4.15, -17.85), 12.95          # its corners: aft, the knuckle, its fore end; the top of its bulwark
def after(out, holed, lamps):
    A = P('After_Superstructure'); out.append(A); A.crease = 26; f0 = lambda x, z: on(x, z)-.06; l = math.dist(E0, E1); U = lambda z: (z-E0[1])/(E1[1]-E0[1])*l; X = lambda z: lerp(E0[0], E1[0], (z-E0[1])/(E1[1]-E0[1]))
    a, b = U(-30.7), U(-24.25); c, d = U(-31.6), U(-27.3)
    holed(A, E0, E1, f0, 10.0, [(c, d, 7.95, 9.3)], back=2.3); holed(A, E0, E1, 10.0, AW, [(a, b, 10.52, 12.1)], back=3.0); holed(A, E1, E2, f0, AW, [])
    o = both([E2, E1, E0]); deck_(A, o, AR, 'lino', .1); strips_on(A, o, AR, [-19.4-2.05*k for k in range(8)], [-4.6, -2.3, 2.3, 4.6], False); [A.wall(q, lambda x, z: qd(x, z)-.06 if z < -23 else f0(x, z), AW, .05) for q in ([(-E0[0], E0[1]), E0], [E0, (-E0[0], E0[1])], [E2, (-E2[0], E2[1])], [(-E2[0], E2[1]), E2])]; A.tube([(x, AW, z) for x, z in o], .05, 6, 'grey', closed=True)
    n = Vector((E1[1]-E0[1], 0, -(E1[0]-E0[0]))).normalized(); W = math.atan2(n.x, n.z); W2 = wallspot(E1, E2, .5)[2]; P_ = lambda z, e=0: (X(z)+n.x*e, z+n.z*e)
    for s in S_:
        # strakes along its plates
        for h in (7.7, 10.0, 12.05): A.tube([(s*(x+.02), h, z) for x, z in (E0, P_(-31.9) if h < 11 else E0, )], .04, 6, 'grey') if h != 12.05 else None; A.tube([(s*x, h, z) for x, z in ((E1[0]+.02, E1[1]), (E2[0]+.02, E2[1]))], .04, 6, 'grey')
        A.tube([(s*(x), 12.1, z) for x, z in (P_(-35.2, .02), P_(-23.8, .02))], .045, 6, 'grey')
        # the bays within: the 3-inch's floor, white pillars, a back wall
        q = side([P_(-31.2, -.05), P_(-23.9, -.05), P_(-23.9, -2.9), P_(-31.2, -2.9)], s); deck_(A, q, 10.02, 'deck', .06); q = side([P_(-32.0, -.05), P_(-26.9, -.05), P_(-26.9, -2.2), P_(-32.0, -2.2)], s); deck_(A, q, 7.95, 'deck', .06); x, z = P_(-27.4, -.4); A.tube([(s*x, 10.0, z), (s*x, 12.3, z)], .2, 14, 'white')
        # white canvas laced below both openings, drawn in crosses; the lid's canvas on the end of the lower
        def sheet(z0, z1, y0, y1, k, e=.07):
            p0, p1 = P_(z0, e), P_(z1, e); m = 6*k; V = [(s*(lerp(p0[0], p1[0], i/m)+n.x*.05*abs(math.sin(pi*i/6))*math.sin(pi*j/4)), lerp(y0, y1, j/4)-.05*abs(math.sin(pi*i/6))*(j == 0), lerp(p0[1], p1[1], i/m)+n.z*.05*abs(math.sin(pi*i/6))*math.sin(pi*j/4)) for j in range(5) for i in range(m+1)]; f = [(j*(m+1)+i, j*(m+1)+i+1, (j+1)*(m+1)+i+1, (j+1)*(m+1)+i) for j in range(4) for i in range(m)]; A.add(V, f+[g[::-1] for g in f], 'white')
            for i in range(k): t0, t1 = i/k, (i+1)/k; r = lambda t, y: (s*(lerp(p0[0], p1[0], t)+n.x*.05), y, lerp(p0[1], p1[1], t)+n.z*.05); A.rod(r(t0, y0), r(t1, y1), .014, 4, 'canvas'); A.rod(r(t0, y1), r(t1, y0), .014, 4, 'canvas'); A.rod(r(t0, y0), r(t0, y1), .018, 4, 'canvas')
            A.tube([(s*(p[0]+n.x*.02), y1+.03, p[1]+n.z*.02) for p in (p0, p1)], .05, 6, 'grey')
        sheet(-30.6, -24.3, 9.62, 10.5, 5); sheet(-27.3, -25.2, 8.35, 9.4, 2); sheet(-31.3, -29.0, 6.75, 7.85, 2); A.tube([(s*x, 7.9, z) for x, z in (P_(-32.3, .05), P_(-27.0, .05))], .05, 6, 'grey')
        # ports with brass rims, a pipe's mouth, the grilles of her after face
        for z, y in ((-34.1, 8.6), (-32.4, 11.2)): brass_port(A, s*P_(z, .03)[0], y, P_(z, .03)[1], s*W, .18)
        for t, y in ((.2, 11.4), (.2, 8.95), (.42, 9.05)): x, z, _ = wallspot(E1, E2, t); brass_port(A, s*x, y, z, s*W2, .18)
        x, z, _ = wallspot(E1, E2, .35); A.push(T(s*x, 8.15, z) @ RY(s*W2)); A.lathe([(.28, 0), (.28, .3), (.2, .36), (0, .36)], ax='z', seg=20, mat='grey'); A.pop(); A.box(1.0, 1.1, .8, s*3.9, qd(4, -36)+.55, -35.8, .04, 'grey')
        # a signal spar at the knuckle's after side in its white tabernacle
        x, z = P_(-32.0, .22); A.push(T(s*x, 0, z)); A.box(.55, 1.0, .5, 0, 8.05, 0, .04, 'white'); A.pop(); capped(A, s*x, 7.55, 20.8, z, .13); [A.beam((s*P_(-32.0)[0], v, P_(-32.0)[1]), (s*x, v, z), .1, .12, 'grey') for v in (9.6, 12.2)]
        # on its roof: the high-angle gun's ring, a broad hatch, ready lockers, white lids, the stair up to the flying deck
        A.lathe([(.9, 0), (.9, .05), (0, .05)], s*5.9, AR, -26.3, 'y', 36, 'grey'); A.ring(.92, .03, s*5.9, AR+.04, -26.3, 'y', 36, 5, 'brass'); hatchbox(A, s*3.2, AR, -31.3, 1.5, 1.2, .7); A.box(1.7, .35, .7, s*5.6, AR+.5, -22.0, .05, 'grey', RY(s*W2)); ready_box(A, s*4.3, AR, -28.6, 1.0, .75, .46, s*.3); cowl(A, s*6.9, AR, -23.3, s*1.0, 1.2, .26, 'grey')
        A.stairs((s*3.2, AR, -19.6), (s*3.0, FD, -17.8), .6); [A.tube([(s*(3.1+e), AR+1.0, -19.6), (s*(3.0+e), FD+1.0, -17.8)], .045, 7, 'lino') for e in (-.42, .42)]
    # the grilles and hood on her after face
    A.cube(3.3, 1.75, .05, 0, 9.55, E0[1]-.03, 'black'); [A.cube(.05, 1.75, .08, lerp(-1.65, 1.65, i/12), 9.55, E0[1]-.05, 'grey') for i in range(13)]; [A.cube(3.3, .04, .07, 0, 8.75+.32*i, E0[1]-.05, 'dark') for i in range(6)]; A.box(3.9, .1, .55, 0, 10.52, E0[1]-.25, .02, 'grey', RX(-.25)); [A.box(.2, 2.1, .3, s*1.78, 9.5, E0[1]-.12, .03, 'grey') for s in S_]; A.cube(.2, 1.8, .14, .45, 9.55, E0[1]-.06, 'grey'); hatchbox(A, 2.1, qd(2, -37), -37.2, 2.3, 1.4, 1.1); hatchbox(A, -2.1, qd(2, -37), -37.2, 2.3, 1.4, 1.1)
    # the lamps' stage about her mainmast's feet, planked, its round after end on a drum
    n_ = 18; rim = [(3.95, -31.6)]+[(3.95*math.cos(t), -33.0-3.6*math.sin(t)) for t in [lerp(.05, pi-.05, i/n_) for i in range(n_+1)]]+[(-3.95, -31.6)]; fore = [(-3.95, -27.5), (3.95, -27.5)]; o = rim+fore; o = o if area_(o) > 0 else o[::-1]
    # its opening over the hatch amidships is left plated; the stage stands on slim posts
    deck_(A, o, LP, 'wood', .09); A.tube(flat(o, LP-.14), .05, 6, 'grey', closed=True); rails(A, [(x*.985, -32+(z+32)*.985) for x, z in rim], LP, closed=False, every=1.0); [rails(A, [(s*3.9, -31.6), (s*3.9, -27.6), (s*1.2, -27.6)], LP, closed=False, every=1.0) for s in S_]
    for s in S_:
        for x, z in ((3.8, -27.7), (3.85, -31.4), (2.5, -35.6)): A.tube([(s*x, AR, z), (s*x, LP-.1, z)], .075, 10, 'grey'); A.lathe([(.16, 0), (.16, .03), (.08, .05)], s*x, AR, z, 'y', 12, 'brass')
        for z in (-28.2, -31.2): A.beam((-3.9*(s > 0), LP-.18, z), (3.9*(s > 0), LP-.18, z), .1, .18, 'grey') if s > 0 else None
        sl(A, s*2.95, LP, -29.1); lamps.append((s*2.95, LP+.1, -29.1, s)); sl(A, s*2.95, LP, -34.3); lamps.append((s*2.95, LP+.1, -34.3, s)); cowl(A, s*1.3, LP, -28.0, 0, .9, .18)
    z = -33.6; A.lathe([(2.3, AR), (2.3, LP-.55), (2.2, LP-.35), (1.2, LP-.1)], 0, 0, z, 'y', 48, 'grey'); A.ring(2.31, .03, 0, 13.3, z, 'y', 48, 4, 'grey'); [(A.push(T(0, 13.7, z) @ RY(t)), A.cube(.6, .1, .05, 0, 0, 2.3, 'black'), A.pop()) for t in [2*pi*k/12 for k in range(12)]]
    # the compass stand over it: a canvas-screened box with a round after end, up on braced legs
    cp = [(-1.35, -34.0), (-1.55, -35.9)]+[(1.55*math.cos(t), -36.0-1.25*math.sin(t)) for t in [lerp(pi-.1, .1, i/10) for i in range(11)]]+[(1.55, -35.9), (1.35, -34.0)]; o = cp if area_(cp) > 0 else cp[::-1]; deck_(A, o, CP, 'wood', .08); dodger(A, cp, CP-.1, CP+.98, 2); dodger(A, [cp[-1], cp[0]], CP-.1, CP+.98, 2); legs = [(s*1.15, z) for s in S_ for z in (-34.15, -35.9)]
    for x, z in legs: A.tube([(x*1.0, LP, z), (x, CP-.08, z)], .07, 9, 'grey')
    for (a, b), (c, d) in ((legs[0], legs[1]), (legs[2], legs[3]), (legs[0], legs[2]), (legs[1], legs[3])): A.rod((a, LP+.05, b), (c, CP-.15, d), .04, 6, 'grey'); A.rod((c, LP+.05, d), (a, CP-.15, b), .04, 6, 'grey')
    for s in S_: A.rod((s*1.1, CP-.1, -37.0), (s*1.2, LP+.1, -35.6), .05, 7, 'grey'); A.tube(smooth([(s*1.3, CP, -34.4), (s*1.35, CP+1.6, -34.4), (s*1.2, CP+1.9, -34.5), (s*.9, CP+1.95, -34.8)], 4), .03, 6, 'grey'); A.rod((s*1.45, CP, -36.1), (s*1.45, CP+1.9, -36.1), .03, 6, 'grey'); voice(A, s*.9, CP, -36.5, pi)
    compass(A, 0, CP, -35.6); A.rod((.3, CP, -37.0), (.35, 21.2, -37.35), .05, 8, 'grey'); A.box(.16, .12, .16, .35, 21.2, -37.35, .03, 'grey'); A.stairs((0, LP, -31.9), (0, CP, -33.9), .55); [A.tube([(e*.34, LP+.9, -31.8), (e*.34, CP+.9, -33.8)], .04, 7, 'lino') for e in S_]; A.stairs((0, AR, -25.6), (0, LP, -27.5), .6)
    return A


# ---- along her side: the net shelf, the nets rolled on it, the booms, ports and anchors ------------------------------------------------------------------------------------------
BOOMS = [(70.8, 67.4), (64.0, 56.2), (55.4, 47.8), (46.4, 39.6), (40.9, 34.6), (33.2, 26.6), (24.4, 17.9), (15.1, 8.3), (5.9, -.8), (-3.2, -10.0), (-12.2, -18.9), (-21.2, -28.0), (-30.4, -37.2), (-39.6, -46.5), (-48.7, -55.6), (-57.8, -64.7), (-66.9, -73.7), (-75.2, -81.9)]
def nets(out, half, sheer, cs):
    N = P('Nets'); out.append(N); z0, z1 = 68.0, -88.3; e = lambda z, y: half(z, y); n = 200; zz = [lerp(z0, z1, i/n) for i in range(n+1)]; Y_ = lambda z: sheer(z)-.3; gap = [(z-.72, z+.72) for _, z, _ in cs[:6]]
    for s in S_:
        r = [[(s*(e(z, Y_(z))+d), Y_(z)+h, z) for d, h in ((-.1, 0), (.52, 0), (.52, -.07), (-.1, -.07))] for z in zz]; body(N, r); N.tube([(s*(e(z, Y_(z))+.52), Y_(z)+.01, z) for z in zz], .045, 6, 'grey')
        for i in range(0, n+1, 4): z = zz[i]; x = e(z, Y_(z)); xx = e(z, Y_(z)-.45); plate3(N, [(s*(x-.03), Y_(z)-.07, z), (s*(x+.48), Y_(z)-.07, z), (s*(xx-.03), Y_(z)-.47, z)], .04)
        # the nets, rolled: dark, a little uneven, tied at every fathom, drawn aside where a casemate's apron comes down
        runs_, cur = [], []
        for z in [lerp(z0-.5, z1+.9, i/420) for i in range(421)]:
            if any(a < z < b for a, b in gap): runs_.append(cur) if len(cur) > 1 else None; cur = []
            else: cur.append(z)
        runs_.append(cur)
        for q in runs_:
            m = 9; R = [[(s*(e(z, Y_(z))+.27+(.25+.025*math.sin(z*5.1))*math.cos(t)), Y_(z)+.21+(.22+.025*math.sin(z*7.3+1))*math.sin(t), z) for t in [2*pi*j/m for j in range(m)]] for z in q]; body(N, R, 'black'); [N.tube([(s*(e(z, Y_(z))+.27+.275*math.cos(t)), Y_(z)+.21+.245*math.sin(t), z) for t in [2*pi*j/8 for j in range(8)]], .018, 4, 'canvas', closed=True) for z in q[3::7]]
        for a, b in BOOMS:                 # the heel low and forward, the head under the shelf; its slings and brace
            p, q = (s*(e(a, 2.6)+.16), 2.25 if a < 60 else 3.45, a), (s*(e(b, 4.0)+.3), Y_(b)-.28, b); N.tube([p, tuple(lerp(u, v, .5) for u, v in zip(p, q)), q], .1, 10, 'grey'); N.lathe([(.16, -.1), (.16, .1), (0, .12)], *p, 'x' if s > 0 else '-x', 12, 'grey'); [N.tube([tuple(lerp(u, v, t) for u, v in zip(p, q)), tuple(lerp(u, v, t+.012) for u, v in zip(p, q))], .125, 10, 'grey') for t in (.03, .5, .95)]
            w = min(b-1.6, b-1.6); N.rod(q, (s*(e(a+1.9, 3.9)+.05), Y_(a+1.9)-.15, a+1.9), .012, 4, 'rail') if a < 66 else None; N.rod(p, (s*(e(a+1.6, 4.0)+.04), Y_(a+1.6)-.2, a+1.6), .012, 4, 'rail') if a < 66 else None
    return N


def aprons(F, cs, FE, sheer):
    "about each gun of her battery: slanting cheeks that close its port up to the shield, a round sill standing out from her side and the apron from it down over the nets"
    for s in S_:
        for w, z, _ in cs[:6]:
            y0, y1 = sheer(z)+.02, 7.18
            for e in S_: a, b = (FE(z+e*2.14)-.02, z+e*2.14), (w+.5, z+e*1.1); plate3(F, [(s*a[0], y0, a[1]), (s*b[0], y0, b[1]), (s*b[0], y1, b[1]), (s*a[0], y1, a[1])], .06)
            q = [(w+1.12*math.cos(t), z+1.12*math.sin(t)) for t in [lerp(-1.9, 1.9, i/20) for i in range(21)]]; [F.wall(k, lambda x, zz: y0, lambda x, zz: y1, .02) for k in (S(s, q), S(s, q)[::-1])]
            f = lambda t: FE(z+t)+.02; o = [(f(1.95), z+1.95), (f(1.3)+.42, z+1.3), (f(.72)+.72, z+.72), (f(-.72)+.72, z-.72), (f(-1.3)+.42, z-1.3), (f(-1.95), z-1.95), (w, z-1.9), (w, z+1.9)]; h = sheer(z)+.32; q = S(s, o); body(F, [flat([(s*(f(0)-.3+(abs(x)-f(0)+.3)*.5), zz) for x, zz in q], h-.3), flat(q, h-.06), flat(q, h)])
            V = [(s*(f(0)+.72+.34*t**.7), h-.02-.95*t, z+k*(.74+.08*t)) for t in (0, .33, .66, 1) for k in (-1, -.33, .33, 1)]; g = [(j*4+i, j*4+i+1, (j+1)*4+i+1, (j+1)*4+i) for j in range(3) for i in range(3)]; F.add(V, g+[c[::-1] for c in g], 'smooth')


def quarter_anchor(F, half, s):
    "the anchor hung against her quarter: shank up, stock-less, its two arms curled"
    z, y = -92.1, 2.6; x = half(z, 3.0); W = math.atan2(half(z-.6, 3)-half(z+.6, 3), 1.2); B = math.atan2(half(z, 4.2)-half(z, 1.6), 2.6)
    with F.at(T(s*(x+.14), y, z) @ RY(s*(pi/2-W)) @ RX(B)):
        F.beam((0, -.5, .05), (0, 1.55, .05), .24, .2, 'grey'); F.ring(.2, .05, 0, 1.75, .05, 'z', 20, 7, 'grey'); F.box(1.7, .3, .42, 0, -.62, .08, .08, 'grey')
        for e in S_: F.tube(smooth([(e*.3, -.6, .1), (e*.68, -.45, .12), (e*.78, .1, .14), (e*.62, .62, .14)], 5), .1, 9, 'grey'); plate3(F, [(e*.45, .35, .16), (e*.98, .3, .16), (e*.62, .95, .16)], .07)


def sideworks(F, half, sheer, face, FE, FH):
    "what else her side shows: brass-rimmed scuttles in their rows, pads over her discharges, brass stays, the scroll at her stem, her anchors"
    up_ = (89.4, 88.2, 87.0, 85.7, 82.2, 79.7, 76.2, 74.7, 72.7, 71.5, 70.3, 69.2, 66.9, 65.6, 63.0, 59.1, 58.1, 57.1, 54.8, 53.6, 52.4, 50.0); low = (87.8, 85.2, 82.8, 81.7, 79.4, 77.9, 76.6, 73.95, 71.5, 69.1, 66.5, 65.1, 62.6, 60.4, 57.9, 55.4, 52.8, 51.5, 49.2, 46.4); q3 = (-48.0, -50.5, -52.3, -53.2, -54.1, -56.6, -57.8, -58.9, -60.1, -62.6, -64.8, -67.1, -69.3, -70.8, -72.7, -74.9, -77.0, -79.2, -81.4, -83.9, -86.4, -87.6, -88.8, -90.1, -91.3, -93.7, -94.9, -96.1); ql = (-81.9, -82.9, -85.4, -86.5, -87.7, -90.1, -94.4)
    fw = lambda z, y: face(z, y) if z > -23 else half(z, y)
    for s in S_:
        for z in up_: hullport(F, fw, s, 6.35, z)
        for z in low: hullport(F, half, s, 3.55, z)
        for z in q3: hullport(F, half, s, 3.85, z)
        for z in ql: hullport(F, half, s, 2.2, z)
        for z in (38.6, 24.6, 12.3, .3): hullport(F, fw, s, 6.75, z)
        for z, y in ((88.6, 1.5), (72.6, 1.7), (50.2, 1.9), (47.4, 1.6), (-36.4, 1.7), (-55.9, 1.7), (-80.8, 1.6)): x = max(half(z, v) for v in (.4, 1.6, 2.7)); W = math.atan2(half(z-.5, y)-half(z+.5, y), 1); F.push(T(s*(x+.07), y, z) @ RY(s*(pi/2-W))); F.box(.7, 2.3, .26, 0, 0, 0, .05, 'grey'); F.pop()
        for z0, z1 in ((66.4, 49.6), (39.6, 32.6), (26.2, 21.6), (15.2, 9.2), (2.6, -2.6)): zz = [lerp(z0, z1, i/16) for i in range(17)]; yy = 6.0 if z0 > 60 else 6.15; F.tube([(s*(fw(z, yy)+.09), yy, z) for z in zz], .028, 5, 'brass'); [F.rod((s*fw(z, yy), yy, z), (s*(fw(z, yy)+.11), yy, z), .03, 5, 'brass') for z in zz[::3]]
        # the gold scroll curling aft from the shield on her stem
        g = lambda z, y: (s*(face(z, y)+.02), y, z)
        for pts, r in (([(100.5, 7.1), (99.9, 6.95), (99.0, 7.0), (98.3, 6.85), (97.6, 6.95)], .06), ([(100.5, 6.0), (99.9, 5.95), (99.2, 6.2), (98.6, 6.45), (98.0, 6.5), (97.4, 6.75)], .06), ([(100.3, 6.7), (99.6, 6.55), (99.0, 6.7), (98.4, 6.55)], .05), ([(100.2, 6.3), (99.7, 6.35), (99.3, 6.5)], .05)): F.tube([g(z, y) for z, y in smooth(pts, 6)], r, 6, 'brass')
        for z, y, r in ((99.5, 6.78, .16), (98.9, 6.35, .15), (98.5, 6.75, .14), (99.9, 6.15, .13), (98.0, 6.72, .11), (99.2, 6.9, .12), (97.55, 6.85, .09)): F.tube([g(z+r*(1-t*.8)*math.cos(t*7), y+r*(1-t*.8)*math.sin(t*7)) for t in [i/14 for i in range(15)]], .035, 5, 'brass')
        # two stockless anchors a side home in their hawses, one hung on her quarter
        for z, y in ((96.9, 5.75), (93.1, 5.7)): x = face(z, y); W = math.atan2(face(z-.6, y)-face(z+.6, y), 1.2); B = math.atan2(face(z, y+.5)-face(z, y-.5), 1.0); anchored(F, T(s*(x+.02), y, z) @ RY(s*(pi/2-W)) @ RX(B) @ Matrix.Diagonal((.92, .92, .92, 1)), s*-.85)
        for z in (90.4, 88.9): W = math.atan2(face(z-.5, 6.3)-face(z+.5, 6.3), 1); F.push(T(s*(face(z, 6.9)+.01), 6.9, z) @ RY(s*(pi/2-W))); F.pop()
    F.lathe([(.44, 0), (.44, .08), (.34, .16), (0, .22)], 0, 6.6, 100.5, 'z', 26, 'grey'); F.ring(.44, .05, 0, 6.6, 100.56, 'z', 26, 6, 'brass')


# ---- her stern walk --------------------------------------------------------------------------------------------------------------------------------------
def sternwalk(out, half, ME):
    "the admiral's walk: a planked gallery round her stern, a curved white canopy over it, openwork of gilt in its rail"
    W = P('Stern_Walk'); out.append(W); W.crease = 34; h = lambda z: max(0, half(max(z, -100.05), 3.6)) if z > -100.1 else 0
    O = smooth([(3.35, 2.2, -97.4), (3.75, 2.15, -98.6), (3.3, 2.1, -100.3), (2.2, 2.08, -101.6), (1.1, 2.08, -102.2), (0, 2.08, -102.38)], 6); R = smooth([(2.95, 5.15, -96.9), (3.6, 4.85, -97.9), (3.6, 4.6, -99.6), (2.7, 4.55, -101.4), (1.35, 4.6, -102.3), (0, 4.62, -102.55)], 6); n = len(O)
    ins = [(max(0, h(lerp(-97.3, -100.0, (i/(n-1))**.8))-.08) if i < n-1 else 0, lerp(-97.3, -100.0, (i/(n-1))**.8)) for i in range(n)]; inr = [(max(0, ME(lerp(-96.8, -100.15, (i/(n-1))**.8))) if i < n-1 else 0, lerp(-96.8, -100.15, (i/(n-1))**.8)) for i in range(n)]
    for s in S_:
        for (A, B_, t, mt) in ((O, [(x, o[1], z) for (x, z), o in zip(ins, O)], .12, 'wood'), (R, [(x, qd(x, z)-.02, z) for x, z in inr], .07, 'grey')):
            k = 5; rows = [[tuple(lerp(a[j], b[j], i/k)+(.16*math.sin(pi*i/k)*(mt == 'grey') if j == 1 else 0) for j in range(3)) for a, b in zip(A, B_)] for i in range(k+1)]
            for up_, e, mm in ((1, 0, mt), (-1, -t, 'grey')):
                V = [(s*p[0], p[1]+e, p[2]) for r in rows for p in r]; F = [(j*n+i, j*n+i+1, (j+1)*n+i+1, (j+1)*n+i) for j in range(k) for i in range(n-1)]; v = [Vector(V[q]) for q in F[3]]; f = (v[1]-v[0]).cross(v[2]-v[0]).y*up_ > 0; W.add(V, F if f else [q[::-1] for q in F], mm)
            W.tube([(s*p[0], p[1]-t/2, p[2]) for p in A], t*.62, 8, 'grey')
        rl = [(s*(p[0]+.03), p[1]+1.08, p[2]-.02) for p in O]; W.tube(rl, .055, 8, 'bronze'); ft = [(a, b-.92, c) for a, b, c in rl]; W.tube(ft, .028, 5, 'brass'); md = [(a, b-.1, c) for a, b, c in rl]; W.tube(md, .02, 5, 'brass')
        L_ = [0]
        for a, b in zip(rl, rl[1:]): L_.append(L_[-1]+math.dist(a, b))
        def at(v, w):
            j = max(0, min(n-2, sum(1 for q in L_ if q <= v)-1)); t = (v-L_[j])/(L_[j+1]-L_[j]); a, b = rl[j], rl[j+1]; return Vector((lerp(a[0], b[0], t), lerp(a[1], b[1], t)-w, lerp(a[2], b[2], t)))
        k = round(L_[-1]/.36)
        for i in range(k):
            u0, u1 = L_[-1]*i/k, L_[-1]*(i+1)/k*.99999; W.rod(at(u0, .1), at(u1, .92), .018, 5, 'brass'); W.rod(at(u1, .1), at(u0, .92), .018, 5, 'brass'); m = at((u0+u1)/2, .51); d = (at(u1, .5)-at(u0, .5)).normalized(); W.tube([tuple(m+d*.09*math.cos(t)+Vector((0, .09*math.sin(t), 0))) for t in [2*pi*j/10 for j in range(10)]], .018, 5, 'brass', closed=True)
        for i in range(0, n-1, 5): r = min(range(n), key=lambda q: (R[q][2]-O[i][2])**2+(R[q][0]-O[i][0])**2); W.rod((s*O[i][0], O[i][1], O[i][2]), (s*R[r][0]*.99, R[r][1], R[r][2]+.03), .035, 8, 'grey'); W.lathe([(0, -.08), (.09, -.04), (.09, .04), (0, .08)], *rl[i], 'y', 12, 'brass')
        for z, x in ((-98.0, 3.2), (-99.6, 3.1), (-100.4, 2.0)): zi = max(z, -99.9); W.tube([(s*x, 2.05, z-.3), (s*max(.1, half(zi, 1.2)-.05), 1.1, zi)], .07, 8, 'grey')
        W.push(T(s*(half(-98.4, 3.0)+.01), 2.22, -98.4) @ RY(s*(pi/2+.35))); W.door(0, 0, .0, 'z+', .72, 1.6); W.pop()
    return W


# ---- her decks' fittings --------------------------------------------------------------------------------------------------------------------------------------
def bollards(p, x, z, yaw=0.0):
    "a pair of stout dark bollards"
    with p.at(T(x, on(x, z), z) @ RY(yaw)): [p.lathe([(.42, -.02), (.42, .05), (.3, .1), (.27, .62), (.36, .7), (.36, .84), (.3, .9), (0, .92)], 0, 0, e*.62, 'y', 26, 'dark') for e in S_]
def chock_(p, x, z, yaw):
    "a closed fairlead at her deck's edge: two horns curled over the gap"
    with p.at(T(x, on(x, z)-.02, z) @ RY(yaw)): p.box(.5, .12, 1.7, 0, .06, 0, .03, 'grey'); [p.tube(smooth([(0, .1, e*.75), (0, .42, e*.72), (0, .6, e*.45), (0, .55, e*.16)], 4), .13, 10, 'grey') for e in S_]
def davit_(p, sg, x, z, l=3.0):
    "a curved davit turned in and laid along the deck's edge"
    y = on(x, z); p.lathe([(.2, 0), (.2, .1), (.14, .2), (.13, .75), (0, .8)], sg*x, y, z, 'y', 16, 'grey'); p.tube(smooth([(sg*x, y+.5, z), (sg*x, y+1.15, z-.25), (sg*(x-.05), y+1.35, z-l*.4), (sg*(x-.1), y+1.1, z-l*.8), (sg*(x-.12), y+.55, z-l)], 5), .08, 9, 'grey')
def planks(p, x, z, l, w, n=5):
    y = on(x, z); [p.beam((x+e*w/2, y+.06, z-l/2), (x+e*w/2, y+.06, z+l/2), .08, .12, 'grey') for e in S_]; [p.cube(w, .05, .1, x, y+.09, lerp(z-l/2, z+l/2, (i+.5)/n), 'grey') for i in range(n)]


def foredeck(out, FE, strips):
    F = P('Forecastle'); out.append(F); u = lambda x, z, h=0.0: (x, fc(x, z)+h, z)
    lk = [(1.35, 94.9, .45, 76.9, 0), (1.35, 94.9, .45, 76.9, 0)]
    # three cables: out of their pans, aft over their strips to three holders, the capstan between
    for x0, z0, x1, z1 in ((-.95, 94.9, -.45, 77.6), (.55, 94.8, 2.95, 77.2), (2.5, 94.2, 4.35, 77.2)):
        at = lambda t: (lerp(x0, x1, t), lerp(z0, z1, t)); F.cable([u(*at(i/60), .15) for i in range(61)], .115); q = [u(*at(i/24), .02) for i in range(25)]; F.add([(x+.34, y, z) for x, y, z in q]+[(x-.34, y, z) for x, y, z in q[::-1]], [tuple(range(50))[::-1]], 'deck')
        g = [(.5*math.sin(t)*(1-.2*math.cos(t)), 1.5*math.cos(t)) for t in [2*pi*i/40 for i in range(40)]]; x, y, z = u(x0, z0+.5); F.tube([(x+a, fc(x, z)+.1, z+b) for a, b in g], .11, 9, 'grey', closed=True); F.add([(x+a, fc(x, z)+.07, z+b) for a, b in g], [tuple(range(40)), tuple(range(40))[::-1]], 'grey'); F.lathe([(.26, .06), (.34, .14), (.24, .2), (0, .1)], x, y, z-.4, 'y', 24, 'dark')
        F.box(.8, .62, 1.1, *u(at(.06)[0], at(.06)[1], .31), .2, 'grey'); F.box(.62, .3, 1.5, *u(at(.35)[0]+.55, at(.35)[1], .15), .05, 'grey')
        x, y, z = u(x1, z1); a = math.atan2(x1-x0, z1-z0); F.push(T(x, y, z) @ RY(a)); pl = [(1.15*math.cos(t), 1.5*math.sin(t)) for t in [2*pi*i/36 for i in range(36)]]; body(F, [flat(pl, -.06), flat([(p*.95, q*.95) for p, q in pl], .2)]); F.lathe([(.66, .18), (.6, .3), (.44, .4), (.42, .62), (.58, .76), (.8, .82), (.82, .9), (.7, 1.0), (.2, 1.04), (0, 1.04)], ax='y', seg=40, mat='grey'); F.pop()
        F.lathe([(.5, -.02), (.52, .08), (.44, .26), (.3, .34), (0, .36)], *u(x1+.1, z1-2.3), 'y', 26, 'grey'); F.cable([(lerp(x1, x1+.1, i/6), lerp(y+.55, fc(x1, z1-2.3)+.3, i/6), lerp(z1+.6, z1-2.1, i/6)) for i in range(7)], .115)
    x, y, z = u(1.9, 82.3); F.lathe([(1.0, -.02), (1.0, .08), (.8, .14), (.62, .24), (.5, .5), (.56, .78), (1.0, .88), (1.04, .96), (.9, 1.08), (.2, 1.16), (0, 1.16)], x, y, z, 'y', 44, 'grey'); [F.beam((x+.52*math.cos(t), y+.25, z+.52*math.sin(t)), (x+.6*math.cos(t), y+.82, z+.6*math.sin(t)), .08, .08, 'grey') for t in [2*pi*i/8 for i in range(8)]]
    for a, b in ((3.3, 83.6), (.5, 83.9), (3.4, 81.1), (.3, 80.6), (2.5, 74.8), (-1.2, 79.6)): F.lathe([(.2, 0), (.2, .08), (.12, .14), (.11, .5), (.2, .56), (.2, .66), (0, .7)], *u(a, b), 'y', 18, 'grey')
    F.box(.7, .5, 1.9, *u(-1.5, 85.4, .25), .04, 'grey'); cowl(F, 6.1, fc(6.1, 82.7), 82.7, .2, 1.05, .32); cowl(F, -5.0, fc(5, 84.4), 84.4, .2, 1.05, .32); cowl(F, 1.5, fc(1.5, 88.3), 88.3, 0, .9, .26); F.lathe([(.1, 0), (.1, .4), (.17, .45), (.17, .55), (0, .6)], *u(.9, 86.1), 'y', 14, 'red')
    # the breakwater: a broad vee before Sunday, its knees abaft; a locker and a drum behind it
    for s in S_:
        q = [(0, 73.0), (4.8, 71.9), (8.4, 69.2)]; p = S(s, q); top = lambda x, z: fc(x, z)+lerp(.95, .55, abs(x)/8.4); [F.wall(k, lambda x, z: fc(x, z)-.05, top, .06) for k in (p, p[::-1])]; F.tube([(x, top(x, z), z) for x, z in p], .05, 7, 'grey')
        for a, b in zip(q, q[1:]):
            for i in range(5): t = (i+.5)/5; x, z = lerp(a[0], b[0], t), lerp(a[1], b[1], t); plate3(F, [(s*x, top(x, z)-.08, z), (s*(x-.2), fc(x, z), z-.62), (s*x, fc(x, z), z)], .05)
        F.box(1.9, .8, .75, s*3.1, fc(3, 73.2)+.4, 73.45, .04, 'grey', RY(s*-.22)); F.box(1.3, .5, .9, s*2.2, fc(2, 70.8)+.25, 70.8, .04, 'grey'); F.box(1.3, .35, .8, s*3.9, fc(3, 70.3)+.18, 70.3, .04, 'grey')
        cable_drum(F, s*4.2, fc(4.2, 69.6), 69.7, s*.3, .32, .55); paravane_(F, s*5.9, fc(5.9, 68.0)+.5, 67.9, s*-.25)
        # bollards, chocks, vents and hatches along both her sides
        for x, z in ((6.85, 85.0), (10.05, 53.0)): bollards(F, s*min(x, FE(z)-1.0), z, s*math.atan2(FE(z-.5)-FE(z+.5), 1))
        for z in (91.0, 64.2, 31.0, -8.0): chock_(F, s*(FE(z)-.34), z, s*math.atan2(FE(z-.5)-FE(z+.5), 1))
        lights(F, s*min(8.04, FE(59)-1.3), fc(7.5, 59), 59.0, 4.6, 1.1, 6); hosereel(F, s*3.4, fc(3.4, 57.4), 57.4, s*.2, .34, .5); F.box(1.5, 1.0, 1.3, s*5.4, fc(5.4, 54.4)+.5, 54.4, .04, 'grey'); F.box(1.7, .7, 1.1, s*6.2, fc(6.2, 53.2)+.35, 53.2, .04, 'grey')
        for t in range(7): a = lerp(.55, 2.6, t/6); lid(F, s*5.0*math.sin(a), fc(4, 62), 61.91-5.0*math.cos(a)*-1 if 0 else 61.91+5.0*math.cos(a), .42, .26) if 5.0*math.sin(a) < FE(61)-.6 else None
        for x, z in ((6.9, 77.4), (7.3, 74.4), (7.9, 72.6), (8.0, 47.6)): cowl(F, s*min(x, FE(z)-.5), fc(x, z), z, s*pi/2, .6, .12)
        # the long gratings, boxes, sloped lights and lids round Tuesday and Wednesday
        planks(F, s*9.4, 24.9, 3.9, 1.0, 9); planks(F, s*10.3, 22.8, 3.6, .8, 9); F.box(1.5, .1, 3.0, s*8.6, fc(8.6, 23.5)+.08, 22.4, .03, 'grey', RY(s*.5)); F.box(1.0, .5, 2.2, s*6.1, fc(6, 20.6)+.25, 20.6, .04, 'grey')
        lights(F, s*3.3, fc(3.3, 19.2), 18.4, 2.2, 1.0, 3, s*.35); hatchbox(F, s*6.6, fc(6.6, 14.4), 14.4, 2.9, 2.0, 1.0); F.box(1.1, .95, 2.0, s*7.2, fc(7.2, 7.6)+.48, 7.6, .04, 'grey'); F.box(.9, .4, 1.5, s*7.4, fc(7.4, -3.2)+.2, -3.2, .04, 'grey'); hatchbox(F, s*6.6, fc(6.6, -11.5), -11.4, 2.5, 1.7, 1.0); lights(F, s*3.0, fc(3, -14.2), -14.2, 2.2, 1.0, 3, s*-.3); F.box(.9, .6, 1.6, s*4.3, fc(4.3, -14.4)+.3, -14.6, .04, 'grey')
        for zc, dirn in ((10.54, 1), (-5.19, -1)):
            for t in range(8): a = lerp(.35, 2.5, t/7); x, z = 5.15*math.sin(a), zc+dirn*5.15*math.cos(a); lid(F, s*x, fc(x, z), z, (.45, .3, .5, .5, .3, .3, .5, .42)[t], .26)
            for a in (.5, .85): x, z = 5.7*math.sin(a), zc+dirn*5.7*math.cos(a); scuttlebox(F, s*x, fc(x, z), z, s*a if dirn > 0 else s*(pi-a))
        for x, z in ((10.46, 35.9), (11.5, 30.5), (11.55, 23.5), (11.65, 16.0), (11.67, 14.8), (12.3, 14.3), (12.4, 8.8), (11.33, 7.4), (11.26, 4.2), (12.47, 1.5), (11.33, -.7), (11.38, -4.3), (12.4, -5.4), (12.3, -9.8), (10.69, -12.8), (9.3, 16.5), (8.2, 46.9), (9.2, -1.2), (9.3, 11.2)): deckring(F, s*min(x, FE(z)-.5), fc(min(x, FE(z)-.5), z), z)
        for z in (12.6, 10.0, 6.4, 2.6, -2.0, -6.2): F.box(.34, .03, 1.5, s*10.1, fc(10, z)+.015, z, .01, 'deck', RY(s*.12))
        for z in (36.6, 44.2, 50.4): davit_(F, s, FE(z)-.35, z, 2.7)
        for z0, z1 in ((37.6, 31.8), (26.4, 18.9), (15.8, 9.4)): zz = [lerp(z0, z1, i/6) for i in range(7)]; F.tube([(s*(FE(z)-.02), fc(FE(z), z)+.17, z) for z in zz], .09, 9, 'lino'); [F.cube(.2, .16, .1, s*(FE(z)-.03), fc(FE(z), z)+.06, z, 'grey') for z in zz[::2]]
        for z in (28.0, 16.6, 5.4): [F.lathe([(.11, 0), (.11, .34), (.16, .4), (.16, .46), (0, .5)], s*(FE(z)-.35), fc(FE(z), z), z+e, 'y', 12, 'black') for e in (-.2, .2)]
        for z in (59.5, 12.4, -4.4): F.push(T(s*(FE(z)-.13), fc(FE(z), z)+.62, z) @ RY(s*pi/2)); F.lathe([(.32+.07*math.cos(2*pi*k/8), .07+.07*math.sin(2*pi*k/8)) for k in range(9)], ax='z', seg=22, mat='canvas'); F.pop()
        zz = [lerp(99.4, -19.6, i/120) for i in range(121)]; rails(F, [(s*(FE(z)-.13), z) for z in zz], lambda x, z: fc(x, z)-.01, closed=False, every=2.3)
        for z in (72.0, 47.0): F.box(.06, 1.1, .8, s*(FE(z)-.2), fc(FE(z), z)+.75, z, .02, 'white')
        # the steps down to her quarterdeck, brown-railed, side by side
        x0 = FE(-21.6)
        for e in (0, 1.15): zz0 = -21.0-e*.8; xa = FE(zz0); F.stairs((s*(xa+1.9), qd(9, zz0-2.0), zz0-2.1), (s*(xa+.1), fc(xa, zz0), zz0-.2), .75); [F.tube([(s*(xa+1.9), qd(9, zz0-2)+.95, zz0-2.1+k), (s*(xa+.1), fc(xa, zz0)+.95, zz0-.2+k)], .045, 7, 'lino') for k in (-.4, .4)]
    a, b = 100.15, fc(0, 99.9); F.tube([(0, b, a), (0, 15.1, a+.45)], .065, 9, 'lino'); F.lathe([(.06, -.5), (.1, -.45), (.1, 0), (.16, .1), (.05, .25), (0, .26)], 0, 15.1, a+.45, 'y', 12, 'grey'); [F.rod((q*.45, b, a-1.9), (0, b+2.2, a+.1), .03, 5, 'grey') for q in S_]; F.rod((0, b, a+.1), (0, b+2.3, a+.14), .05, 7, 'grey')
    for x, z in ((1.0, 95.2),): [F.tube([(x-.3, fc(x, z), z), (x-.55, 10.1, z)], .04, 6, 'grey')]; F.tube([(x, fc(x, z), z), (x-.05, 9.9, z)], .045, 6, 'lino')
    return F


def quarter(out, ME):
    F = P('Quarterdeck'); out.append(F); y = qd
    for s in S_:
        e = lambda z: ME(z)-.16; zz = [lerp(-23.2, -96.6, i/80) for i in range(81)]; rails(F, [(s*e(z), z) for z in zz], lambda x, z: qd(x, z)-.01, closed=False, every=2.3)
        # sloped lights in rows, boxes and lids, as the pictures lay them
        for x, z, l, n, yaw in ((7.4, -28.6, 1.3, 2, 0), (7.4, -32.3, 1.3, 2, 0), (4.3, -38.6, 2.7, 4, 0), (4.2, -36.0, 1.1, 2, 0), (8.0, -42.0, 3.9, 6, 0), (6.9, -46.6, 0, 0, 0), (9.2, -49.8, 2.8, 4, 0), (6.3, -63.5, 2.7, 4, 0), (3.1, -75.6, 1.8, 3, s*.5)): lights(F, s*x, y(x, z), z, l, 1.0, n, yaw) if l else None
        for x, z, w, l, h in ((6.9, -40.9, 1.3, 1.7, .55), (7.0, -44.7, 1.5, 1.5, .9), (7.4, -43.3, 1.0, 1.0, .7), (5.0, -56.0, 1.5, 1.7, 1.0), (5.5, -69.0, 1.2, 2.1, .4), (7.6, -47.0, 1.2, 1.5, .8)): hatchbox(F, s*x, y(x, z), z, l, w, h, 0, 2) if h > .8 else F.box(w, h, l, s*x, y(x, z)+h/2, z, .05, 'grey')
        planks(F, s*6.5, -57.6, 4.2, 1.6, 9); F.box(.9, .1, 2.6, s*8.0, y(8, -59.2)+.1, -59.4, .03, 'grey', RY(s*.5)); F.box(1.0, .1, 1.6, s*6.2, y(6, -60.9)+.1, -60.9, .03, 'grey')
        F.cyl(.3, 1.5, s*4.2, y(4.2, -55.4)+.34, -54.3, 'z', 18, .1, 'grey'); cowl(F, s*9.1, y(9.1, -52.0), -52.0, s*pi/2, .9, .24); cowl(F, s*8.6, y(8.6, -30.8), -30.8, 0, .9, .2)
        for zc, dirn in ((-47.29, 1), (-69.21, -1), (-58.0, 1)):
            for t in range(6 if zc != -58 else 3): a = lerp(.7, 2.3, t/5); x, z = 5.2*math.sin(a), zc+dirn*5.2*math.cos(a); lid(F, s*x, y(x, z), z, (.3, .42, .3, .34, .3, .4)[t], .26)
            for a in (.75, 1.1): x, z = 5.75*math.sin(a), zc+dirn*5.75*math.cos(a); scuttlebox(F, s*x, y(x, z), z, s*a if dirn > 0 else s*(pi-a)) if zc != -58 else None
        for z, k in ((-35.8, .95), (-81.8, .95)): bollards(F, s*(ME(z)-1.25), z, s*math.atan2(ME(z-.5)-ME(z+.5), 1))
        for z in (-54.0, -96.0): chock_(F, s*(ME(z)-.32), z, s*math.atan2(ME(z-.5)-ME(z+.5), 1))
        for x, z in ((12.0, -24.6), (12.2, -27.3), (12.0, -33.0), (12.3, -20.6), (11.4, -38.4), (11.3, -41.0), (10.9, -46.0), (10.4, -55.0), (8.05, -69.5), (8.6, -70.3), (8.1, -74.2), (3.7, -74.3), (7.4, -78.6), (6.5, -82.9), (2.55, -85.3), (5.0, -86.8), (3.9, -93.4), (2.2, -93.5), (5.9, -78.6)): deckring(F, s*x, y(x, z), z, .26)
        for z in (-66.0, -69.8): davit_(F, s, ME(z)-.4, z, 2.8)
        davit_(F, s, ME(-94.3)-.3, -94.3, 2.4); [F.rod((s*(ME(z)-.5), y(ME(z)-.5, z), z), (s*(ME(z)-.75), y(ME(z), z)+2.4, z+.8), .035, 6, 'rail') for z in (-39, -42.2, -45.6, -60.4)]
        for z in [lerp(-45, -95, i/17) for i in range(18)]: lid(F, s*(ME(z)-.42), y(ME(z)-.4, z), z, .16, .24)
        for z in (-50.2, -89.6): F.push(T(s*(ME(z)-.2), y(ME(z), z)+.62, z) @ RY(s*pi/2)); F.lathe([(.32+.07*math.cos(2*pi*k/8), .07+.07*math.sin(2*pi*k/8)) for k in range(9)], ax='z', seg=22, mat='canvas'); F.pop()
        F.tube([(s*(ME(-94.2)-.35), y(3, -94), -94.2), (s*(ME(-94.2)-.1), y(3, -94)+3.4, -94.4)], .045, 7, 'lino')
    cable_drum(F, 1.8, y(2, -74.2), -74.3, .2, .32, .55); cable_drum(F, 0, y(0, -93.8), -93.8, 0, .4, .6)
    v = y(0, -78.2); F.lathe([(.85, -.03), (.85, .06), (.66, .16), (.6, .4), (.62, .8), (.82, .9)], 0, v, -78.2, 'y', 36, 'dark'); F.lathe([(.82, .88), (.86, .94), (.86, 1.04), (.7, 1.12), (0, 1.14)], 0, v, -78.2, 'y', 36, 'grey'); [F.beam((.6*math.cos(t), v+.25, -78.2+.6*math.sin(t)), (.7*math.cos(t), v+.86, -78.2+.7*math.sin(t)), .09, .09, 'dark') for t in [2*pi*i/8 for i in range(8)]]
    F.box(1.3, .6, 2.0, 0, y(0, -82.4)+.3, -82.6, .05, 'grey'); F.box(1.1, .8, 1.5, 0, y(0, -80.9)+.4, -80.9, .08, 'grey'); F.tube(smooth([(.7, v, -80.3), (.7, v+1.3, -80.3), (.5, v+1.6, -80.3), (.1, v+1.65, -80.3)], 4), .09, 9, 'grey')
    lights(F, 0, y(0, -87.0), -87.0, 2.8, 1.1, 4); lights(F, 0, y(0, -95.3), -95.3, 2.2, 1.0, 4); cowl(F, 0, y(0, -89.2), -89.2, pi, 1.1, .3); cowl(F, 1.0, y(1, -92.6), -92.6, 0, 1.0, .24); cowl(F, -1.0, y(1, -92.6), -92.6, 0, 1.0, .24)
    b = y(0, -99.6); F.tube([(0, b, -99.5), (0, 14.8, -101.6)], .07, 9, 'lino'); F.lathe([(.07, -.3), (.12, -.25), (.12, 0), (.18, .1), (0, .2)], 0, 14.8, -101.6, 'y', 12, 'grey'); F.tube([(0, b, -99.85), (0, 10.7, -100.1)], .1, 10, 'grey'); [F.rod((q*.9, b, -98.7), (0, b+1.9, -99.8), .05, 7, 'lino') for q in S_]; F.lathe([(.1, .3), (.2, .25), (.24, -.1), (.2, -.2), (0, -.22)], 0, 7.6, -100.55, 'y', 16, 'grey'); F.rod((0, 7.95, -100.1), (0, 7.95, -100.55), .03, 5, 'grey')
    ends = [(s*(ME(z)-.16), z) for s, q in ((1, (-96.8, -98.2, -99.4)), (-1, (-99.4, -98.2, -96.8))) for z in q]; lines_on(F, ends, lambda x, z: qd(x, z)-.01, every=1.6)
    return F


def dark_(kind):
    "a mounting in her own light grey, its blast bags dark, as the pictures show them"
    def made(b, g):
        r = kind(b, g)
        for p in (b, g): p.mats[:] = [{'slate': 'grey', 'canvas': 'black'}.get(m, m) for m in p.mats]
        return r
    return made


GREEN = 'green'
