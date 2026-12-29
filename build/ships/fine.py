"""Steel Currents: Naval Battles. The second pass's finer making: what stands on a warship's upperworks
drawn as it was built, part by part, off close photographs of such ships (the US Navy's of the Junyo's
island, October 1945, above all): framed windows with their visors and wipers, sloped splinter skirts and
the hooded inlets in them, steam pipes bent and clamped, lattice masts, cupolas, tubs ribbed inside with
their benches, treads and limit frames. Every maker here is the game's own."""
import random
from common import *
from kriegsmarine import windscreen, duckboard, voicepipes, stand_box, jbox, lamp_, valve
from kitship import P


def put(p, m, fn, *a, **k):
    """One maker's work set down in frame `m`."""
    with p.at(m): return fn(p, *a, **k)


def bend(pts, r, n=5):
    """Points with their corners rounded to about `r`."""
    q = [Vector(p) for p in pts]; out = [q[0]]
    for a, b, c in zip(q, q[1:], q[2:]):
        u, v = a-b, c-b; d = min(r, u.length*.48, v.length*.48); p0, p1 = b+u.normalized()*d, b+v.normalized()*d; out += [p0*(1-t)**2+b*(2*t*(1-t))+p1*t*t for t in [i/n for i in range(n+1)]]
    return [tuple(p) for p in out+[q[-1]]]


def stud(p, x, y, z, r=.012, h=.012):
    """A rivet's head at +z: four faces, no back."""
    p.add([(x-r, y-r, z), (x+r, y-r, z), (x+r, y+r, z), (x-r, y+r, z), (x, y, z+h)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], 'grey')


def strap(p, w, h, x, y, z, t=.014):
    """A butt strap at +z: its face and its edges, no back."""
    a, b = w/2, h/2; p.add([(x-a, y-b, z), (x+a, y-b, z), (x+a, y+b, z), (x-a, y+b, z)]+[(x-a+t*.5, y-b, z+t), (x+a-t*.5, y-b, z+t), (x+a-t*.5, y+b, z+t), (x-a+t*.5, y+b, z+t)], [(4, 5, 6, 7), (1, 2, 6, 5), (3, 0, 4, 7)], 'grey')


def plated(p, pts, y0, y1, every=1.45, closed=False, rivets=True):
    """The butt straps down the outside of a shield, their rivets, and the bead along its middle."""
    q = outset(pts, .02, closed); e = q+[q[0]] if closed else q; c = every*.5; p.tube([(x, y0+(y1-y0)*.5, z) for x, z in q], .012, 3, 'grey', closed=closed)
    for (ax, az), (bx, bz) in zip(e, e[1:]):
        l = math.dist((ax, az), (bx, bz))
        if l < 1e-6: continue
        W = math.atan2(bz-az, -(bx-ax)); t = c
        while t < l:
            with p.at(T(lerp(ax, bx, t/l), 0, lerp(az, bz, t/l)) @ RY(W)):
                strap(p, .1, y1-y0-.1, 0, (y0+y1)/2, -.012, .02); [stud(p, a, lerp(y0+.12, y1-.12, k/3), .007) for a in (-.03, .03) for k in range(4)] if rivets else None
            t += every
        c = t-l


class Line:
    """A line of (x, z) points walked by its length: where it is, which way its outside looks."""
    def __init__(s, o):
        s.o = list(o); s.l = [0.0]
        for a, b in zip(o, o[1:]): s.l.append(s.l[-1]+math.dist(a, b))
        s.L = s.l[-1]
    def at(s, t):
        t = max(0, min(s.L, t)); i = next((i for i in range(len(s.o)-1) if t <= s.l[i+1]+1e-9), len(s.o)-2); k = (t-s.l[i])/max(1e-9, s.l[i+1]-s.l[i]); (ax, az), (bx, bz) = s.o[i], s.o[i+1]
        return lerp(ax, bx, k), lerp(az, bz, k)
    def yaw(s, t, d=.05): a, b = s.at(t-d), s.at(t+d); return math.atan2(b[1]-a[1], -(b[0]-a[0]))
    def frame(s, t, y, off=0.0, d=.05): x, z = s.at(t); return T(x, y, z) @ RY(s.yaw(t, d)) @ T(0, 0, off)
    def where(s, f):
        """The first length along it at which f(x, z) holds."""
        return next((i*s.L/400 for i in range(401) if f(*s.at(i*s.L/400))), None)


# ---- plates ------------------------------------------------------------------------------------------------------------------
def grid(p, rows, mat='grey', flip=False):
    """A sheet through rows of points."""
    n = len(rows[0]); V = [q for r in rows for q in r]; F = [(i*n+j, i*n+j+1, (i+1)*n+j+1, (i+1)*n+j) for i in range(len(rows)-1) for j in range(n-1)]; p.add(V, [f[::-1] for f in F] if flip else F, mat)


def web(p, o, th):
    """A small plate knee (z, y) on a wall at z 0: its two sides and its free edge, nothing where it is welded."""
    n = len(o); V = [(q*th/2, y, z) for q in (1, -1) for z, y in o]; p.add(V, [tuple(range(n))[::-1], tuple(range(n, 2*n))]+[(i, i+1, n+i+1, n+i) for i in range(1, n-1)], 'grey')


def seams(p, L, y0, y1, every, r=.012, laps=(), skip=lambda t, y: False, rivet=.3):
    """The welted butts of a wall's plates, a double row of rivets down each, the laps between its strakes, broken where something stands."""
    n = max(1, round(L.L/every))
    for i in range(1, n):
        t = L.L*i/n; m = max(2, round((y1-y0)/rivet)); ys = [lerp(y0+.06, y1-.06, k/m) for k in range(m+1)]
        if any(skip(t, y) for y in ys): continue
        with p.at(L.frame(t, 0, .006)):
            strap(p, .13, y1-y0-.04, 0, (y0+y1)/2, -.012, .02); [stud(p, e, y, .007) for y in ys for e in (-.04, .04)]
    for y in laps: p.tube([(x, y, z) for x, z in outset(L.o, .012)], r, 4, 'grey')


def screen(p, o, y0, y1, every=.9, closed=False, gusset=.16, plates=True, deflect=False, cap=.038, rivets=True):
    """A splinter screen as it was made: the plate, its rolled rim, a foot angle, plate knees up its inside, a lap along its outside."""
    q = outset(o, .012, closed); p.wall(q, y0-.006, y1, .03, closed=closed); p.tube([(x, y1, z) for x, z in q], cap, 5, 'grey', closed=closed); p.tube([(x, y0+.03, z) for x, z in q], .028, 3, 'grey', closed=closed)
    L = Line(q+[q[0]] if closed else q); n = max(1, round(L.L/every))
    for i in range(n):
        with p.at(L.frame(L.L*(i+.5)/n, 0)): web(p, [(-.03, y0+.02), (-.03-gusset, y0+.02), (-.03-gusset*.9, y0+.12), (-.07, y1-.16), (-.03, y1-.05)], .025)
    if plates: plated(p, q, y0, y1-.02, every*1.45, closed, rivets)
    if deflect: windscreen(p, q, y1, .2, .3, .85)


def framed(p, L, y0, h, step, t0=0.0, t1=None, mull=.09, visor=.2, wipe=2, deep=.055):
    """A run of bridge windows along a line: each a glass sunk in its own frame, dogs down its sides, its visor on two knees, every `wipe`th with a wiper and its motor."""
    t1 = L.L if t1 is None else t1; n = max(1, round((t1-t0)/step)); s = (t1-t0)/n
    for i in range(n):
        a, b = L.at(t0+s*i+mull/2), L.at(t0+s*(i+1)-mull/2); w = math.dist(a, b); W = math.atan2(b[1]-a[1], -(b[0]-a[0]))
        with p.at(T((a[0]+b[0])/2, y0, (a[1]+b[1])/2) @ RY(W)):
            f = .05; p.cube(w-2*f, h-2*f, .02, 0, h/2, .0, 'glass')
            for q in (-1, 1): p.cube(f, h, deep*2, q*(w/2-f/2), h/2, 0, 'grey'); p.cube(.03, .06, .03, q*(w/2-f/2), h*.28, deep+.01, 'dark'); p.cube(.03, .06, .03, q*(w/2-f/2), h*.72, deep+.01, 'dark')
            p.cube(w-2*f, f, deep*2, 0, f/2, 0, 'grey'); p.cube(w-2*f, f, deep*2, 0, h-f/2, 0, 'grey'); p.cube(w+.05, .025, .09, 0, -.015, .04, 'grey')
            if visor: p.add([(-w/2-.02, h+.05, .02), (w/2+.02, h+.05, .02), (w/2+.02, h-.03, visor), (-w/2-.02, h-.03, visor)], [(0, 3, 2, 1), (0, 1, 2, 3)], 'grey'); [p.beam((q*(w/2-.03), h+.0, .03), (q*(w/2-.03), h-.045, visor-.02), .016, .03, 'grey') for q in (-1, 1)]
            if wipe and i % wipe == 0: p.box(.09, .06, .05, 0, h-.05, deep+.02, .01, 'dark'); p.beam((0, h-.07, deep+.03), (w*.2, h*.3, deep+.0), .014, .012, 'dark'); p.beam((w*.2-.03, h*.3-.13, deep-.015), (w*.2+.03, h*.3+.16, deep-.015), .014, .014, 'dark')
        with p.at(T(L.at(t0+s*i)[0], y0, L.at(t0+s*i)[1]) @ RY(L.yaw(t0+s*i+.001))): p.cube(mull*.7, h+.06, .05, 0, h/2, .03, 'grey')


def louvre(p, w, h, n=None, mat='grey', d=.09):
    """A louvred panel in a frame, at +z: slats set slanting before a dark hole."""
    p.cube(w, h, .01, 0, 0, .004, 'black'); n = n or max(3, round(h/.12))
    for q in (-1, 1): p.cube(.05, h+.1, d, q*(w/2+.025), 0, d/2, mat); p.cube(w, .05, d, 0, q*(h/2+.025), d/2, mat)
    for k in range(n): y = lerp(-h/2, h/2, (k+.5)/n); p.add([(-w/2, y+h/n*.42, .02), (w/2, y+h/n*.42, .02), (w/2, y-h/n*.36, d-.01), (-w/2, y-h/n*.36, d-.01)], [(0, 3, 2, 1), (0, 1, 2, 3)], mat)
    if w > 1.0: p.cube(.03, h, d*.6, 0, 0, d*.4, mat)


def skirt(p, L, t0, t1, y=0.0, h=.95, out=.38, every=1.2):
    """A splinter skirt sloping up from the deck to a wall's foot between two lengths along it; its ends shut, its plates' straps."""
    n = max(1, round((t1-t0)/.8)); ts = [lerp(t0, t1, i/n) for i in range(n+1)]; F = [L.frame(t, y) for t in ts]; g = lambda m, y, z: tuple(m @ Vector((0, y, z)))
    grid(p, [[g(m, .0, out) for m in F], [g(m, .06, out) for m in F], [g(m, h, .015) for m in F], [g(m, h+.02, .0) for m in F]], 'grey')
    for m in (F[0], F[-1]): e = [Vector(g(m, *q)) for q in ((0, -.02), (0, out), (.06, out), (h, .015), (h, -.02))]; d = (m.to_3x3() @ Vector((1, 0, 0)))*(.012 if m is F[0] else -.012); p.add([tuple(v) for v in e]+[tuple(v+d) for v in e], [(0, 1, 2, 3, 4), (9, 8, 7, 6, 5)]+[(i, (i+1) % 5, (i+1) % 5+5, i+5) for i in range(5)], 'grey')
    p.tube([g(m, h, .02) for m in F], .022, 5, 'grey'); p.tube([g(m, .03, out+.01) for m in F], .03, 5, 'grey'); k = max(1, round((t1-t0)/every))
    for i in range(1, k): m = L.frame(lerp(t0, t1, i/k), y); p.beam(g(m, .08, out+.004), g(m, h-.02, .024), .1, .012, 'grey'); [p.beam(g(m, .08, out+.008), g(m, .1, out+.008), .02, .02, 'grey')]


def inlet(p, w=.5, h=.46, d=.34):
    """A hooded air inlet at +z, its mouth down and out: two cheeks, a round back over them, a dark throat with a grating."""
    o = [(-.1, 0), (d*.35, -.04), (d*.95, h*.1), (d, h*.3)]+[(d*math.cos(a)*.98, h*.3+(h*.7)*math.sin(a)) for a in [pi/2*k/6 for k in range(1, 7)]]+[(-.1, h)]
    for q in (-1, 1): p.side(o, .025, q*w/2, mat='grey')
    a = o[3:]; V = [(x, y, z) for z, y in a for x in (-w/2, w/2)]; F = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(a)-1)]; p.add(V, F, 'grey'); p.add([(x, y-.02, z-.02) for x, y, z in V], [f[::-1] for f in F], 'grey')
    p.cube(w-.02, h*.72, .02, 0, h*.4, .02, 'black'); [p.cube(.014, h*.55, .014, lerp(-w/2, w/2, k/5), h*.32, .1, 'dark') for k in range(1, 5)]; p.tube([(-w/2, h*.3, d), (w/2, h*.3, d)], .018, 5, 'grey')


def grating(p, x0, x1, z0, z1, y, step=.28, along='z', mat='dark', d=.05):
    """Bars laid under a platform or over a well."""
    if along == 'z': [p.cube(.03, d, abs(z1-z0), x, y, (z0+z1)/2, mat) for x in [lerp(x0, x1, (i+.5)/max(1, round(abs(x1-x0)/step))) for i in range(max(1, round(abs(x1-x0)/step)))]]
    else: [p.cube(abs(x1-x0), d, .03, (x0+x1)/2, y, z, mat) for z in [lerp(z0, z1, (i+.5)/max(1, round(abs(z1-z0)/step))) for i in range(max(1, round(abs(z1-z0)/step)))]]


def ridge(p, x, y, z, k, s):
    """One raised bar of a tread plate: its two slopes."""
    a, b = k*.354, .012*.72; c, d = a, a*s; e = (b, -b*s); p.add([(x-c-e[0], y, z-d-e[1]), (x+c-e[0], y, z+d-e[1]), (x+c, y+.013, z+d), (x-c, y+.013, z-d), (x+c+e[0], y, z+d+e[1]), (x-c+e[0], y, z-d+e[1])], [(0, 1, 2, 3), (3, 2, 4, 5)] if s < 0 else [(3, 2, 1, 0), (5, 4, 2, 3)], 'dark')


def tread(p, o, y, step=.5, k=.15, seed=3, inside=None):
    """Raised treads on a steel floor, laid in herring-bone as such platforms have them."""
    xs, zs = [a for a, _ in o], [b for _, b in o]; n = len(o); i = 0
    def in_(x, z):
        c = False
        for (ax, az), (bx, bz) in zip(o, o[1:]+o[:1]):
            if (az > z) != (bz > z) and x < (bx-ax)*(z-az)/(bz-az)+ax: c = not c
        return c
    z = min(zs)+step/2; r = 0
    while z < max(zs):
        x = min(xs)+step*(.5 if r % 2 else 1)
        while x < max(xs):
            if in_(x, z) and in_(x+k*.8, z+k*.8) and in_(x-k*.8, z-k*.8) and (inside is None or inside(x, z)): ridge(p, x, y, z, k, 1 if (r+i) % 2 else -1)
            x += step; i += 1
        z += step*.62; r += 1


def cage(p, m, h0, h1, w=.42, off=.16, hoops=True, step=.3):
    """A ladder with its safety hoops, in frame `m` (+z off the wall, +y up)."""
    with p.at(m):
        for q in (-1, 1): p.beam((q*w/2, h0, off), (q*w/2, h1, off), .05, .014, 'grey')
        for i in range(int((h1-h0)/step)): y = h0+step*(i+.5); p.tube([(-w/2, y, off), (w/2, y, off)], .013, 4, 'rail')
        for i in range(int((h1-h0)/1.6)+1): y = lerp(h0+.2, h1-.2, i/max(1, int((h1-h0)/1.6))); [p.beam((q*w/2, y, 0), (q*w/2, y, off), .04, .012, 'grey') for q in (-1, 1)]
        if hoops:
            a = [lerp(-.35, pi+.35, k/9) for k in range(10)]; ys = [h0+2.2+.9*i for i in range(max(0, int((h1-h0-2.2)/.9)+1))]
            for y in ys: p.tube([(.36*math.cos(t), y, off+.36*math.sin(t)+.1) for t in a], .012, 4, 'rail')
            if len(ys) > 1: [p.tube([(.36*math.cos(t), ys[0], off+.36*math.sin(t)+.1), (.36*math.cos(t), ys[-1], off+.36*math.sin(t)+.1)], .01, 4, 'rail') for t in (.3, pi/2, pi-.3)]


def steam(p, pts, r, br=.5, every=1.7, mat='grey', lag=True, sec=12, flange=True):
    """A pipe bent through points, its flanged joints with their bolts, a strap at each."""
    q = bend(pts, br); p.tube(q, r, sec, mat); L_ = [0]
    for a, b in zip(q, q[1:]): L_.append(L_[-1]+(Vector(b)-Vector(a)).length)
    n = max(1, int(L_[-1]/every))
    for i in range(n+1):
        t = lerp(.12, L_[-1]-.12, i/n); j = next((j for j in range(len(q)-1) if t <= L_[j+1]+1e-9), len(q)-2); a, b = Vector(q[j]), Vector(q[j+1]); d = (b-a).normalized(); c = a.lerp(b, (t-L_[j])/max(1e-9, L_[j+1]-L_[j]))
        if flange or i in (0, n): p.tube([tuple(c-d*.035), tuple(c+d*.035)], r*1.32, sec, mat); p.tube([tuple(c-d*.008), tuple(c+d*.008)], r*1.36, sec, 'dark')


def knee(p, a, b, y, drop, th=.05, holes=True, d=.12):
    """A plate knee under a platform with a flange along its free edge and lightening holes through it: from the wall at a (x, z) out to b."""
    v = Vector((b[0]-a[0], 0, b[1]-a[1])); l = v.length; w = math.atan2(v.x, v.z); H = []
    if holes and l > .55 and drop > .5:
        k = min(l, drop); H = [[(l*.27+k*.13*math.cos(t), -drop*.24+k*.13*math.sin(t)) for t in [2*pi*i/9 for i in range(9)]]]
        if l > 1.0: H.append([(l*.62+k*.085*math.cos(t), -drop*.17+k*.085*math.sin(t)) for t in [2*pi*i/7 for i in range(7)]])
    with p.at(T(a[0], y, a[1]) @ RY(w)): p.side([(0, 0), (l, 0), (l, -d), (0, -drop)], th, 0, H, mat='grey'); p.beam((0, -drop, 0), (0, -d, l), th+.09, .02, 'grey')


# ---- masts and aerials -----------------------------------------------------------------------------------------------------------
def lattice(p, a, b, w0, w1, bays, r0=.065, r1=.04, faces=4, ladder=True, rng=None):
    """A lattice mast on four legs from a (the middle of its foot) up to b: legs, a girt at every bay, crossed bracing, gussets, a ladder and a cable run up it."""
    A, B = Vector(a), Vector(b); c = lambda t, i: A.lerp(B, t)+Vector(((-1, 1, 1, -1)[i], 0, (-1, -1, 1, 1)[i]))*lerp(w0, w1, t)/2
    for i in range(4): p.tube([tuple(c(t, i)) for t in (0, .5, 1)], lerp(r0, r1, .4), 8, 'grey'); p.box(.3, .05, .3, *(c(0, i)+Vector((0, .025, 0))), .01, 'grey'); [p.bolt(c(0, i).x+dx, c(0, i).y+.05, c(0, i).z+dz, .018) for dx in (-.11, .11) for dz in (-.11, .11)]
    ts = [1-(1-k/bays)**1.12 for k in range(bays+1)]
    for k in range(bays):
        s, t = ts[k], ts[k+1]; r = lerp(.03, .02, s)
        for i in range(4):
            j = (i+1) % 4; p.rod(tuple(c(t, i)), tuple(c(t, j)), r, 5, 'grey'); p.rod(tuple(c(s, i)), tuple(c(t, j)), r*.8, 4, 'grey'); p.rod(tuple(c(s, j)), tuple(c(t, i)), r*.8, 4, 'grey')
            m = (c(s, i)+c(t, j))/2; m2 = (c(s, j)+c(t, i))/2; p.box(.11, .11, .03, *((m+m2)/2), .005, 'grey', RY((i % 2)*pi/2))
        if k % 2: p.rod(tuple(c(t, 0)), tuple(c(t, 2)), r*.7, 4, 'grey')
    if ladder:
        f = lambda t, q: (c(t, 0)+c(t, 1))/2+Vector((q*.17, 0, -.05)); [p.tube([tuple(f(t, q)) for t in (0, .5, 1)], .014, 4, 'rail') for q in (-1, 1)]; n = int((B-A).length/.33); [p.rod(tuple(f(i/n, -1)), tuple(f(i/n, 1)), .011, 4, 'rail') for i in range(1, n)]
    g = lambda t, d: c(t, 2).lerp(c(t, 3), .3+d); [p.tube([tuple(g(t, d)+Vector((0, 0, .03))) for t in (0, .3, .6, 1)], .022, 5, 'dark') for d in (0, .08, .16)]
    return c


def egg(p, a, b, n=3, r=.055, l=.16, w=.006):
    """Egg insulators strung at the end of an aerial from a toward b; the wire goes on from what this returns."""
    A, B = Vector(a), Vector(b); d = (B-A).normalized(); c = A+d*.25; p.rod(a, tuple(c), .012, 3, 'rail')
    for i in range(n): q = c+d*(l*1.35*i); p.tube([tuple(q), tuple(q+d*l*.25), tuple(q+d*l*.75), tuple(q+d*l)], r, 6, 'white') if False else p.tube([tuple(q+d*l*.1), tuple(q+d*l*.9)], r, 6, 'dark'); p.tube([tuple(q+d*l*.35), tuple(q+d*l*.65)], r*1.25, 6, 'dark')
    return tuple(c+d*(l*1.35*n))


def wire(p, a, b, sag=.0, r=.011, n=8, mat='rail', sec=3):
    """A wire from a to b hanging `sag` in the middle."""
    A, B = Vector(a), Vector(b); n = n if sag else 1; p.tube([tuple(A.lerp(B, i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0))) for i in range(n+1)], r, sec, mat)


def stay(p, a, b, r=.013):
    """A standing stay: a shackle at its head, a bottle screw at its foot (a)."""
    A, B = Vector(a), Vector(b); d = (B-A).normalized(); p.rod(a, b, r, 4, 'rail'); p.tube([tuple(A+d*.25), tuple(A+d*.75)], .032, 6, 'dark'); [p.tube([tuple(A+d*k), tuple(A+d*(k+.05))], .045, 6, 'dark') for k in (.24, .72)]; p.tube([tuple(A), tuple(A+d*.1)], .04, 5, 'grey')


def radar21(p, x, y, z, w=3.6, h=2.0, yaw=0.0, trunk=True):
    """The Type 21 air search aerial off the Junyo's: seven panels by four, a pair of dipoles on stand-offs in each, the wire screen behind, the whole on pierced girders and a trussed back, turning on its pedestal."""
    with p.at(T(x, y, z) @ RY(yaw)):
        if trunk: p.lathe([(.46, 0), (.46, .06), (.34, .1), (.3, .34), (.42, .4), (.42, .5), (0, .5)], ax='y', seg=20, mat='grey'); p.bolts(12, .4, 0, .06, 0, r=.018); p.box(.5, .4, .4, 0, .68, 0, .03, 'grey')
        with p.at(T(0, .55, .32)):
            for v in (0, h):                                             # the two girders, their lightening holes
                p.box(w+.12, .14, .06, 0, v, 0, .008, 'grey'); [p.lathe([(.042, .002), (0, .002)], -w/2+w*(i+.5)/14, v, s*.03, 'z' if s > 0 else '-z', 8, 'black') for i in range(14) for s in (1, -1)]
            for i in range(8): u = -w/2+w*i/7; p.rod((u, 0, 0), (u, h, 0), .03 if i in (0, 7) else .018, 5, 'grey')
            for k in (1, 2, 3): p.rod((-w/2, h*k/4, 0), (w/2, h*k/4, 0), .018, 5, 'grey')
            for k in range(4):
                v = h*(k+.5)/4; p.rod((-w/2+.1, v, .2), (w/2-.1, v, .2), .013, 4, 'dark')
                for i in range(7): u = -w/2+w*(i+.5)/7; p.rod((u, v, 0), (u, v, .24), .015, 4, 'grey'); [p.rod((u+q*.05, v, .24), (u+q*.05, v+s*h/9, .24), .014, 4, 'dark') for q in (-1, 1) for s in (-1, 1)]; p.box(.07, .07, .05, u, v, .24, .008, 'dark')
            for i in range(1, 26): p.rod((-w/2, h*i/26, -.03), (w/2, h*i/26, -.03), .0045, 3, 'rail')
            for q in (-1, 1):
                for u in (.16, .42): p.rod((q*w*u, h, 0), (q*w*u, h*.45, -.62), .02, 5, 'grey'); p.rod((q*w*u, 0, 0), (q*w*u, h*.45, -.62), .02, 5, 'grey')
                p.rod((q*w*.42, h*.45, -.62), (0, .05, -.42), .02, 5, 'grey')
            p.rod((-w*.42, h*.45, -.62), (w*.42, h*.45, -.62), .03, 6, 'grey'); p.tube(bend([(.2, -.1, -.3), (.2, .3, -.62), (.35, h*.45, -.68), (w*.3, h*.5, -.1)], .2, 4), .02, 5, 'dark')


def radar13(p, x, y, z, h=3.9, yaw=0.0):
    """The Type 13 set's aerial: a ladder of eight dipoles before eight reflectors on two rails, its feeder down the middle, the brackets that hold it to a mast."""
    with p.at(T(x, y, z) @ RY(yaw)):
        for q in (-1, 1): p.beam((q*.14, 0, .1), (q*.14, h, .1), .05, .05, 'grey'); p.beam((q*.14, 0, .42), (q*.14, h, .42), .03, .03, 'grey')
        for i in range(8):
            v = .2+(h-.4)*i/7; p.rod((-.52, v, .1), (.52, v, .1), .02, 5, 'dark'); [p.rod((q*.05, v, .42), (q*.46, v, .42), .018, 5, 'dark') for q in (-1, 1)]; [p.rod((q*.14, v, .1), (q*.14, v, .42), .014, 4, 'grey') for q in (-1, 1)]; p.box(.09, .06, .06, 0, v, .42, .008, 'dark')
            if i < 7: w = v+(h-.4)/7; p.rod((-.14, v, .42), (.14, w, .42), .009, 3, 'rail')
        for v in (.25, h*.5, h-.25): [p.rod((q*.14, v, .1), (q*.1, v, -.3), .024, 5, 'grey') for q in (-1, 1)]


# ---- what men work with -----------------------------------------------------------------------------------------------------------
def big_glasses(p, x, y, z, yaw=0.0, el=.12, chair=False):
    """The twelve-centimetre glasses: a ribbed pedestal, a fork, two fat barrels with their hoods, the bent eyepieces, headrest, grips and a bearing ring."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.24, 0), (.24, .04), (.13, .08), (.085, .3), (.08, .82), (.15, .86), (.15, .93), (.2, .94), (.2, .97), (0, .97)], ax='y', seg=14, mat='grey'); p.bolts(6, .2, 0, .04, 0, r=.016); [p.side([(.08, .05), (.21, .05), (.085, .34)], .016, 0, mat='grey') if a == 0 else None for a in (0,)]
        for a in range(3): p.push(RY(2*pi*a/3+.5)); p.side([(.08, .05), (.21, .05), (.085, .34)], .016, 0, mat='grey'); p.pop()
        for q in (-1, 1): p.beam((q*.09, .97, 0), (q*.2, 1.16, 0), .06, .03, 'grey'); p.box(.03, .2, .1, q*.21, 1.24, 0, .008, 'grey')
        with p.at(T(0, 1.27, 0) @ RX(-el)):
            for q in (-1, 1): p.lathe([(0, -.26), (.05, -.26), (.055, -.1), (.075, .0), (.085, .22), (.09, .24), (.09, .42), (.078, .42), (.07, .3), (0, .3)], q*.1, 0, 0, 'z', 12, 'dark'); p.lathe([(.07, .305), (0, .31)], q*.1, 0, 0, 'z', 10, 'glass'); p.tube([(q*.1, -.0, -.24), (q*.09, .07, -.3), (q*.08, .1, -.37)], .03, 7, 'dark'); p.tube([(q*.12, -.04, -.1), (q*.24, -.08, -.18), (q*.24, -.08, -.3)], .014, 5, 'dark')
            p.box(.16, .07, .3, 0, .02, 0, .015, 'dark'); p.box(.2, .05, .03, 0, .19, -.31, .01, 'canvas'); p.cyl(.015, .24, 0, .1, .02, 'z', 6, .003, 'dark')
    if chair: lookout(p, x-math.sin(yaw)*.62, y, z-math.cos(yaw)*.62, yaw)


def lamp110(p, x, y, z, yaw=0.0, el=.1):
    """The big searchlight in its fork: a drum ribbed round, its domed back with the fan's hood, shutters before the glass, trunnion boxes, a training stand with wheels."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.72, 0), (.72, .06), (.62, .1), (.5, .16), (.46, .5), (.58, .56), (.58, .66), (0, .66)], ax='y', seg=28, mat='grey'); p.bolts(16, .67, 0, .06, 0, r=.02); p.box(1.56, .12, .5, 0, .72, 0, .02, 'grey')
        for q in (-1, 1): p.side([(-.24, .74), (.24, .74), (.12, 1.72), (-.12, 1.72)], .06, q*.76, [[(.09*math.cos(t), 1.1+.12*math.sin(t)) for t in [2*pi*i/10 for i in range(10)]]], mat='grey'); p.cyl(.13, .12, q*.82, 1.62, 0, 'x', 14, .015, 'grey'); p.box(.12, .26, .22, q*.86, 1.3, .02, .02, 'grey'); p.handwheel(.13, q*.94, 1.3, .02, ax='x', mat='dark', knob=True)
        with p.at(T(0, 1.62, 0) @ RX(-el)):
            p.lathe([(0, -.72), (.24, -.7), (.44, -.58), (.58, -.4), (.63, -.2), (.63, .42), (.67, .43), (.67, .54), (.62, .54), (.6, .46), (0, .46)], ax='z', seg=30, mat='grey'); [p.ring(.64, .018, 0, 0, k, 'z', 30, 5, 'grey') for k in (-.16, .06, .28)]; p.lathe([(.6, .465), (0, .47)], ax='z', seg=26, mat='glass')
            for k in range(9): v = -.52+.13*k; c = math.sqrt(max(.01, .6**2-v*v)); p.add([(-c, v+.045, .5), (c, v+.045, .5), (c, v-.045, .545), (-c, v-.045, .545)], [(0, 3, 2, 1), (0, 1, 2, 3)], 'dark')
            p.lathe([(.13, 0), (.13, .12), (.2, .16), (.2, .28), (.12, .34), (0, .35)], 0, .6, -.12, 'y', 14, 'grey'); p.box(.3, .2, .34, 0, -.7, .0, .02, 'grey'); [p.beam((q*.3, .55, -.35), (q*.3, .67, -.1), .03, .03, 'grey') for q in (-1, 1)]; p.cyl(.03, .5, .4, .5, .1, 'z', 8, .005, 'dark')
        p.tube(bend([(.3, .1, -.6), (.3, .5, -.7), (.2, 1.0, -.62), (.1, 1.2, -.5)], .2, 4), .03, 6, 'dark')


def horns(p, x, y, z, yaw=0.0):
    """The Type 22 surface search set: a ribbed cabinet on its turning ring, two horns with rolled lips one over the other on their throats, the waveguides and cable bent round behind, a door, vents, lifting eyes."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.46, 0), (.46, .06), (.36, .1), (.32, .22), (.42, .26), (.42, .34), (0, .34)], ax='y', seg=26, mat='grey'); p.bolts(12, .41, 0, .06, 0, r=.016)
        p.prism([(a, b) for a, b in rrect(-.3, -.4, .3, .16, .07, 3)], .34, 1.72, 'grey'); [p.tube([(a*1.02, v, (b+.12)*1.02-.12) for a, b in rrect(-.3, -.4, .3, .16, .07, 3)], .016, 5, 'grey', closed=True) for v in (.42, .98, 1.62)]; p.box(.66, .05, .62, 0, 1.74, -.12, .02, 'grey')
        for v in (.68, 1.3):
            p.lathe([(.12, .14), (.12, .2), (.09, .22), (.095, .34), (.13, .42), (.2, .56), (.28, .78), (.31, .82), (.33, .82), (.325, .85), (.3, .84), (.19, .58), (.1, .4), (0, .38)], 0, v, 0, 'z', 24, 'grey'); p.bolts(8, .105, 0, v, .2, ax='z', r=.012); [p.side([(.2, v-.09), (.52, v-.19), (.2, v-.19)], .014, 0, mat='grey')]
            p.tube(bend([(.3, v, -.1), (.42, v, -.1), (.42, v-.3, -.12), (.31, v-.36, -.12)], .1, 3), .028, 6, 'dark')
        p.push(T(0, .5, -.4) @ RY(pi)); p.door(0, 0, 0, 'z+', .38, .9); p.push(T(0, 1.08, 0)); louvre(p, .36, .14, 3, d=.04); p.pop(); p.pop(); [p.tube([(q*.2, 1.76, -.12), (q*.2, 1.83, -.12), (q*.12, 1.83, -.12), (q*.12, 1.76, -.12)], .014, 5, 'dark') for q in (-1, 1)]
        p.tube(bend([(-.31, .9, -.2), (-.42, .9, -.25), (-.42, .1, -.3), (-.5, .03, -.5)], .12, 4), .026, 6, 'dark'); p.box(.12, .26, .2, -.34, 1.36, -.14, .015, 'grey')


def cupola(p, x, y, z, yaw=0.0, arms=True, trunk=0.0, seed=1):
    """A high-angle director's cupola: the roller path on its bolted ring; a round house with its face cut flat and sloped back; three hooded sights in the slope, two slits below; the
    rangefinder's arms out through canvas boots; ribs, rungs, a hand rail, hatches, periscopes and the cable loop under it."""
    r = random.Random(seed); R = 1.46
    with p.at(T(x, y, z) @ RY(yaw)):
        if trunk:
            p.lathe([(1.3, -trunk), (1.3, -.42), (1.55, -.16), (1.66, -.1), (1.66, 0), (0, 0)], ax='y', seg=44, mat='grey'); [p.ring(1.31, .02, 0, -trunk+k, 0, 'y', 44, 5, 'grey') for k in (.06, trunk*.5)]
            for i in range(14): a = 2*pi*i/14; p.push(RY(a)); p.side([(1.29, -.95), (1.62, -.12), (1.3, -.12)], .03, 0, mat='grey') if trunk > 1.1 else p.side([(1.29, -min(.95, trunk*.8)), (1.6, -.12), (1.3, -.12)], .03, 0, mat='grey'); p.pop()
        p.lathe([(1.6, 0), (1.6, .07), (1.42, .12), (1.36, .3), (0, .3)], ax='y', seg=48, mat='grey'); p.bolts(32, 1.52, 0, .07, 0, r=.024); [p.cyl(.05, .1, 1.41*math.sin(a), .21, 1.41*math.cos(a), 'y', 6, .01, 'dark') for a in [2*pi*(i+.5)/20 for i in range(20)]]
        n = 56; an = [2*pi*i/n for i in range(n)]
        def ring(k, zf, v): return [(R*k*math.sin(a), v, min(R*k*math.cos(a), zf)) for a in an]
        zf = lambda v: 1.2 if v < 1.32 else lerp(1.2, .72, (v-1.32)/.62)
        B = [ring(1.0, 1.2, .3), ring(1.03, 1.23, .32), ring(1.03, 1.23, .4), ring(1, 1.2, .42), ring(1, 1.2, .9), ring(1, 1.2, 1.32), ring(1, zf(1.94), 1.94), ring(.97, zf(1.94)-.05, 2.02), ring(.86, .58, 2.1)]; p.loft(B[::-1] if False else B, 'grey', caps=True)
        p.tube(ring(1.004, 1.206, 1.32), .02, 5, 'grey', closed=True); p.tube(ring(1.0, zf(1.94)+.01, 1.95), .03, 5, 'grey', closed=True)
        fx = math.sqrt(R*R-1.2*1.2)
        for i in range(18):                                                        # its ribs, with their rivets
            a = 2*pi*(i+.5)/18
            if math.cos(a)*R > 1.02 or abs(abs(math.sin(a))-1) < .06: continue
            p.push(RY(a)); strap(p, .08, 1.48, 0, 1.16, R-.01, .036); [stud(p, q*.056, .52+.2*k, R+.002, .011) for k in range(7) for q in (-1, 1)]; p.pop()
        # the flat of its face: two sighting slits with sliding lids, a hooded lamp, and up the slope the three sights
        for q in (-1, 1):
            p.box(.2, .54, .05, q*.5, .92, 1.215, .012, 'grey'); p.cube(.1, .42, .02, q*.5, .92, 1.245, 'glass'); p.box(.13, .2, .03, q*.5, .74, 1.262, .006, 'grey'); [p.beam((q*.5+e*.1, .62, 1.25), (q*.5+e*.1, 1.24, 1.25), .02, .03, 'grey') for e in (-1, 1)]
        s = math.atan2(.48, .62)
        for q, w in ((-.72, .34), (0, .46), (.72, .34)):
            with p.at(T(q, 1.63, .96) @ RX(-s)): p.box(w, .34, .1, 0, 0, .03, .02, 'grey'); p.cube(w-.1, .2, .02, 0, -.01, .085, 'glass'); p.add([(-w/2, .18, .04), (w/2, .18, .04), (w/2, .12, .26), (-w/2, .12, .26)], [(0, 3, 2, 1), (0, 1, 2, 3)], 'grey'); [p.side([(.04, .18), (.26, .12), (.04, -.1)], .014, e*w/2, mat='grey') for e in (-1, 1)]
        if arms:
            for q in (-1, 1):
                X = 'x' if q > 0 else '-x'; p.lathe([(.5, 1.3), (.5, 1.44), (.44, 1.5), (0, 1.5)], 0, 1.3, .05, X, 24, 'grey'); p.bolts(12, .46, q*1.45, 1.3, .05, ax='x', r=.018)
                p.lathe([(.36, 1.48)]+[(r_, 1.52+.05*k) for k in range(6) for r_ in ((.36 if k % 2 == 0 else .31),)]+[(.25, 1.8)], 0, 1.3, .05, X, 20, 'canvas'); p.lathe([(.25, 1.75), (.25, 2.12), (.33, 2.15), (.33, 2.62), (.27, 2.66), (0, 2.66)], 0, 1.3, .05, X, 24, 'grey'); [p.ring(.34, .014, q*k, 1.3, .05, 'x', 24, 4, 'grey') for k in (2.2, 2.56)]
                p.box(.32, .28, .1, q*2.38, 1.3, .4, .015, 'grey'); p.cube(.2, .17, .02, q*2.38, 1.3, .455, 'glass'); p.box(.34, .05, .16, q*2.38, 1.46, .43, .01, 'grey'); p.tube([(q*2.26, 1.62, .05), (q*2.26, 1.7, .05), (q*2.5, 1.7, .05), (q*2.5, 1.62, .05)], .016, 5, 'dark')
                p.beam((q*1.4, .72, .05), (q*2.05, 1.08, .05), .05, .05, 'grey')
        # its roof
        for q in (-1, 1): p.lathe([(.3, 0), (.3, .1), (.33, .11), (.33, .16), (.26, .2), (0, .21)], q*.52, 2.08, -.32, 'y', 20, 'grey'); p.box(.1, .05, .16, q*.52, 2.22, -.64, .01, 'dark'); p.tube([(q*.52-.1, 2.28, -.2), (q*.52-.1, 2.33, -.2), (q*.52+.1, 2.33, -.2), (q*.52+.1, 2.28, -.2)], .012, 5, 'dark')
        for q, h, a in ((-.95, .34, .4), (.95, .34, -.4), (0, .5, 0)): p.lathe([(.1, 0), (.1, h), (0, h+.02)], q*.8, 2.06, .28 if q else .12, 'y', 12, 'grey'); p.push(T(q*.8, 2.06+h, .28 if q else .12) @ RY(a)); p.box(.2, .16, .22, 0, .04, .03, .02, 'grey'); p.cube(.13, .09, .02, 0, .05, .145, 'glass'); p.pop()
        p.lathe([(.09, 0), (.09, .18), (.17, .2), (.17, .28), (.08, .34), (0, .35)], .2, 2.09, -.86, 'y', 12, 'grey'); hr = [(1.1*math.sin(a), 2.42, 1.1*math.cos(a)-.05) for a in [lerp(1.15, 2*pi-1.15, i/18) for i in range(19)]]; p.tube(hr, .015, 5, 'rail'); [p.rod((a*1.12, 2.02, (b+.05)*1.12-.05), (a, 2.42, b), .013, 4, 'rail') for a, _, b in hr[::3]]
        p.push(RY(pi)); p.door(0, .42, R-.0, 'z+', .56, 1.28); p.pop()
        for a in (pi-.62, pi+.72): p.push(RY(a)); [p.tube([(-.16, .5+.29*k, R-.01), (-.16, .5+.29*k, R+.13), (.16, .5+.29*k, R+.13), (.16, .5+.29*k, R-.01)], .013, 4, 'rail') for k in range(6)]; p.pop()
        p.push(RY(pi+1.15)); p.box(.36, .46, .14, 0, 1.05, R+.05, .02, 'grey'); p.box(.22, .3, .1, .4, .95, R-.0, .015, 'grey'); p.tube(bend([(0, .82, R+.06), (0, .5, R+.1), (.5, .36, R+.12), (.9, .2, R+.02)], .15, 4), .028, 6, 'dark'); p.pop()
        p.push(RY(1.95)); p.box(.3, .3, .12, 0, 1.5, R+.04, .02, 'grey'); p.tube([(0, 1.35, R+.05), (0, .4, R+.05)], .02, 5, 'dark'); p.pop()


# ---- tubs -----------------------------------------------------------------------------------------------------------------------
def gun_tub(p, sg, x, y, z, R, h, wall, gap=.62, bench=True, frame=True, depth=1.25, n=26, holes=True, hatch_=True):
    """A light gun's tub at a deck's edge (x its middle off her centreline on side `sg`): the floor on radial beams, a dished skirt under it, knees back to her side; the screen with its ribs
    inside; ring plate, treads, a bench locker round the after side with its lids, a voice pipe, and the bent-pipe frame that keeps the guns off the ship."""
    nq = 24 if R > 1.4 else 14; X = sg*x; c = [(X+R*math.sin(2*pi*i/n), z-R*math.cos(2*pi*i/n)) for i in range(n)]; p.prism(c, y-.107, y-.002, 'grey', top=False); p.prism(c, y-.002, y, 'deck', bottom=False)
    p.tube([(a, y-.09, b) for a, b in c], .045, 5, 'grey', closed=True)
    m8 = 8 if R > 1.4 else 5
    for i in range(m8): a = 2*pi*(i+.5)/m8; e = (X+(R-.05)*math.sin(a), z-(R-.05)*math.cos(a)); knee(p, (X+.14*math.sin(a), z-.14*math.cos(a)), e, y-.119, depth*.42, .03, False, .08)
    p.lathe([(.2, -.1), (.2, -depth*.5), (.12, -depth*.56), (0, -depth*.56)], X, y, z, 'y', 14, 'grey')
    for e in (-R*.52, R*.52): knee(p, (sg*(wall-.05), z+e), (sg*(x+R*.7), z+e), y-.119, depth, .05, holes)
    q = [(X+sg*R*math.cos(a), z+R*math.sin(a)) for a in [lerp(-pi+gap, pi-gap, i/nq) for i in range(nq+1)]]; q = q if sg > 0 else q[::-1]; screen(p, q, y-.05, y+h, .56, gusset=.13, rivets=R > 1.1)
    p.lathe([(.98, 0), (.98, .028), (.86, .036), (.86, .02), (0, .02)], X, y, z, 'y', 32, 'grey') if R > 1.4 else p.lathe([(.5, 0), (.5, .028), (0, .03)], X, y, z, 'y', 22, 'grey')
    tread(p, [(a*1.0+(X-a)*.12, b+(z-b)*.12) for a, b in c], y, .5, .16, inside=lambda a, b: (a-X)**2+(b-z)**2 > (1.02 if R > 1.4 else .54)**2)
    if bench:                                                              # a bench locker with its lids, against the screen either side of the way in
        for s in (-1, 1):
            a0, a1 = (pi-gap)*s-.05*s, (pi-gap-.95)*s; m = 4
            for i in range(m):
                a, b = lerp(a0, a1, i/m), lerp(a0, a1, (i+1)/m); ro, ri = R-.08, R-.42; k = [(X+sg*r*math.cos(t), z+r*math.sin(t)) for r, t in ((ro, a), (ro, b), (ri, b), (ri, a))]; p.prism(k, y, y+.4, 'grey', bottom=False, top=False); u, v = sum(t[0] for t in k)/4, sum(t[1] for t in k)/4; p.prism([(u+(e-u)*.985, v+(f-v)*.985) for e, f in k], y+.4, y+.44, 'grey')
                p.cube(.05, .06, .03, u+(X-u)/max(.01, math.dist((X, z), (u, v)))*.19, y+.34, v+(z-v)/max(.01, math.dist((X, z), (u, v)))*.19, 'dark')
    if frame:
        f = [(X-sg*R*.66, z+e*R*.7) for e in (-1, 1)]; t = y+h+.56; p.tube(bend([(f[0][0], y, f[0][1]), (f[0][0], t, f[0][1]), (f[1][0], t, f[1][1]), (f[1][0], y, f[1][1])], .2, 4), .03, 6, 'grey'); p.rod((f[0][0], y+h+.24, f[0][1]), (f[1][0], y+h+.24, f[1][1]), .02, 5, 'grey')
        for fx, fz in f: p.rod((fx, y+h*.8, fz), (fx-sg*.02, y+.02, fz+(z-fz)*.42), .02, 5, 'grey'); p.box(.16, .03, .16, fx, y+.015, fz, .005, 'grey')


# ---- her boats, and what works them ------------------------------------------------------------------------------------------------
def open_boat(p, x, y, z, L=9.0, B=2.3, H=.85, yaw=0.0, power=False, nested=None, mat='grey', oars=True, cover=False, n=17, m=7, inside=True):
    """A pulling cutter, or a launch with her engine (`power`): keel at y, lapstrake planked, her transom aft; ribs, stringer, bottom boards, thwarts on their knees, stern sheets, oars and
    boat hooks lashed down, a breaker, rowlocks, lifting eyes, a life line in loops, rudder and tiller. `nested`: (L, B, H) of a cutter stowed inside her on her own chocks."""
    def at(t, u):
        a = max(0, t); b = max(0, -t); w = B/2*(1-.985*a**2.7)*(1-.34*b**2.4); f = lerp(.55, 1.3, a)+.35*b; k = .32*a**5*H/.85+.13*b**4; sh = H*(1+.3*a*a+.14*b*b)
        return max(.025, w*math.sin(pi/2*min(1, 1.1*u))**f if u else .035), lerp(k, sh, u**1.25), t*L/2-.1*L*(1-u)*a**4*.7
    T_ = [math.sin(pi/2*(-1+2*i/n)*.9)/math.sin(pi/2*.9) for i in range(n+1)]; g = [at(t, 1) for t in T_]; q_ = lambda t, u, d=0.0: (lambda r: (max(0.0, r[0]-d), r[1], r[2]))(at(t, u))
    with p.at(T(x, y, z) @ RY(yaw)):
        us_ = [q for k in range(m) for q in ((k/m, .016), ((k+1)/m, 0.0))]; w = len(us_)
        for sg in (1, -1):
            V = [(sg*(at(t, u)[0]+(o if u else 0)), at(t, u)[1], at(t, u)[2]) for t in T_ for u, o in us_]; p.add(V, [(i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j)[::1 if sg > 0 else -1] for i in range(n) for j in range(w-1)], mat)
            k = 5; V = [(sg*max(.01, at(t, u/k)[0]-.03), at(t, u/k)[1]+(.035 if u < 2 else 0), at(t, u/k)[2]) for t in T_ for u in range(k+1)]; p.add(V, [(i*(k+1)+j, i*(k+1)+j+1, (i+1)*(k+1)+j+1, (i+1)*(k+1)+j)[::-1 if sg > 0 else 1] for i in range(n) for j in range(k)], 'wood')
            p.tube([(sg*a, b, c) for a, b, c in g], .042, 6, 'wood'); p.tube([(sg*(a+.03), b-.13, c) for a, b, c in g], .022, 5, 'wood')
            v = [T_[i] for i in range(1, n-1, 1)]; ln = []                                                   # her life line, in loops along her side
            for i, t in enumerate(v): a, b, c = at(t, 1); ln.append((sg*(a+.05), b-(.16 if i % 2 == 0 else .3), c))
            p.tube(ln, .011, 3, 'rail')
        s = [at(-1, u/8) for u in range(9)]; o = [(-a, b, c) for a, b, c in s]+[s_ for s_ in s[::-1]]; p.add([(a, b, c-.02) for a, b, c in o], [tuple(range(len(o)))[::-1]], mat); p.add([(a, b, c+.02) for a, b, c in o], [tuple(range(len(o)))], 'wood'); p.tube([(-g[0][0], g[0][1], g[0][2]), (g[0][0], g[0][1], g[0][2])], .045, 6, 'wood')
        p.tube([(0, at(t, 0)[1]-.04, at(t, 0)[2]) for t in T_], .045, 5, mat); p.tube([(0, *at(1, u)[1:]) for u in (0, .15, .35, .6, 1)]+[(0, g[-1][1]+.12, g[-1][2]+.02)], .045, 6, mat)
        zb = g[0][2]-.05; p.side([(zb, .16), (zb, H*1.18), (zb-.22, H*1.1), (zb-.4, .22)], .045, 0, mat='wood'); [p.cube(.09, .05, .1, 0, v_, zb-.02, 'dark') for v_ in (.32, H*.95)]
        if cover:
            k = 7; C = []; ts = [t for t in T_ if t > -.99 and t < .985]
            for t in ts: a, b, c = at(t, 1); C += [((a+.03)*math.sin(q), b+.04+(.34*(1-.5*abs(t)**3))*max(0, math.cos(q))**.8, c) for q in [lerp(-pi/2, pi/2, j/k) for j in range(k+1)]]
            p.add(C, [(i*(k+1)+j, (i+1)*(k+1)+j, (i+1)*(k+1)+j+1, i*(k+1)+j+1) for i in range(len(ts)-1) for j in range(k)]+[tuple(range(k+1)), tuple(range((len(ts)-1)*(k+1), len(ts)*(k+1)))[::-1]], 'canvas')
            for t in ts[1:-1:3]: a, b, c = at(t, 1); p.tube([((a+.045)*math.sin(q), b+.05+(.35*(1-.5*abs(t)**3))*max(0, math.cos(q))**.8, c) for q in [lerp(-pi/2, pi/2, j/8) for j in range(9)]], .014, 4, 'rail')
        elif inside:
            for t in [lerp(-.86, .84, i/12) for i in range(13)]:                                                 # her ribs
                [p.tube([(sg*max(.02, at(t, u)[0]-.045), at(t, u)[1]+.04, at(t, u)[2]) for u in (.12, .35, .6, .8, .97)], .018, 3, 'wood') for sg in (1, -1)]
            for i in range(5): e = -.42+.21*i; p.cube(.17, .025, L*.6, e*B/2.3, H*.2, -.02*L, 'wood')
            for sg in (1, -1): p.tube([(sg*(at(t, .66)[0]-.06), at(t, .66)[1], at(t, .66)[2]) for t in T_[1:-1]], .025, 4, 'wood')
            th = (-.44, -.18, .08, .34, .6) if not nested and not power else (-.62, .5, .7) if nested else (.3, .56)
            for t in th:
                a, b, c = at(t, .7); p.box(2*a-.06, .04, .26, 0, b+.02, c, .008, 'wood'); [p.front([(sg*(at(t, .72)[0]-.05), b+.04), (sg*(at(t, .98)[0]-.05), at(t, .97)[1]), (sg*(at(t, .72)[0]-.34), b+.04)][::sg], .035, c, mat='wood') for sg in (1, -1)]; p.cube(.05, b-.1, .05, 0, b/2+.05, c, 'wood')
            for sg in (1, -1): a0, a1 = at(-.94, .7), at(-.58, .7); p.add([(sg*(a0[0]-.05), a0[1], a0[2]+.05), (sg*(a1[0]-.05), a1[1], a1[2]), (sg*(a1[0]-.4), a1[1], a1[2]), (sg*(a0[0]-.34), a0[1], a0[2]+.05)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'wood')
            p.cube(2*at(-.93, .7)[0]-.1, .035, .3, 0, at(-.93, .7)[1], at(-.93, .7)[2]+.14, 'wood')
            for t in (-.8, .8): a, b, c = at(t, 0); p.rod((0, b+.05, c), (0, H*.92, c), .022, 5, 'dark'); p.ring(.07, .016, 0, H*.92+.06, c, 'x', 10, 5, 'dark')                 # the eyes she is lifted by
            for t in ((-.3, -.05, .2, .46) if not power else ()): [p.tube([(sg*(at(t, 1)[0]), at(t, 1)[1]+.02, at(t, 1)[2]+e) for e in (0,)]+[(sg*at(t, 1)[0], at(t, 1)[1]+.12, at(t, 1)[2]+.06)], .014, 4, 'dark') for sg in (1, -1)]
            if oars and not nested:
                r = random.Random(int(L*10+z)); b = at(.08, .7)[1]+.08
                for i in range(8): sg = 1 if i % 2 else -1; e = .2+.09*(i//2); d = r.uniform(-.12, .12); p.rod((sg*e, b+.03*(i % 3 == 0), -L*.36+d), (sg*(e*.8), b+.02, L*.22+d), .022, 5, 'wood'); p.box(.11, .02, .62, sg*(e*.8), b+.02, L*.22+d+.3, .006, 'wood')
                [p.tube([(-.55, b-.02, k), (-.5, b+.09, k), (.5, b+.09, k), (.55, b-.02, k)], .014, 4, 'rail') for k in (-L*.2, L*.1)]; p.lathe([(.12, -.24), (.155, -.1), (.155, .1), (.12, .24), (0, .24)], .0, at(-.3, .3)[1]+.12, -L*.3, 'x', 12, 'wood'); p.lathe([(0, -.24), (.12, -.24)], .0, at(-.3, .3)[1]+.12, -L*.3, 'x', 12, 'wood')
            if power:                                                    # her engine under its casing, the wheel, a short fore deck, the hoops for her awning
                p.box(.86, .62, 1.7, 0, H*.2+.32, -.1*L, .05, 'grey'); p.box(.94, .05, 1.78, 0, H*.2+.66, -.1*L, .015, 'wood'); [p.cube(.6, .03, .02, 0, H*.2+.2+.08*k, -.1*L+.86, 'dark') for k in range(4)]; p.tube(bend([(.3, H*.5, -.1*L-.5), (.3, H+.5, -.1*L-.5), (.3, H+.56, -.1*L-.7)], .1, 3), .05, 8, 'dark')
                fz = [t for t in T_ if t > .66]; p.add([(sg*(at(t, 1)[0]-.01), at(t, 1)[1]-.02, at(t, 1)[2]) for t in fz for sg in (1, -1)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(fz)-1)], 'wood'); a = at(fz[0], 1); p.cube(2*a[0]-.06, .16, .04, 0, a[1]+.03, a[2], 'wood'); p.box(.12, .16, .12, 0, at(.86, 1)[1]+.05, at(.86, 1)[2], .015, 'dark')
                p.handwheel(.2, 0, H*.95, -.32*L, ax='z', mat='dark'); p.cyl(.05, .5, 0, H*.62, -.32*L, 'y', 8, .006, 'grey'); [p.lathe([(.0, 0), (.05, .02)], 0, 0, 0, 'z', 6, 'dark') if False else None]
                for t in ((-.72, -.44, -.16) if not nested else ()): a, b, c = at(t, 1); p.tube([((a-.02)*math.sin(q), b+.0+1.05*max(0, math.cos(q))**.5, c) for q in [lerp(-pi/2, pi/2, j/10) for j in range(11)]], .018, 5, 'grey')
                if not nested: a, b, c = at(-.44, 1); p.tube([(0, b+1.05, at(-.72, 1)[2]), (0, b+1.05, at(-.16, 1)[2])], .016, 4, 'grey')
        if power: p.tube([(0, .3, -L*.3), (0, .12, -L*.44)], .035, 6, 'dark'); [p.beam((0, .12, -L*.45), (.2*math.cos(q), .12+.2*math.sin(q), -L*.45), .09, .02, 'brass') for q in (.5, .5+2*pi/3, .5+4*pi/3)]
        if nested:
            for e in (-.24, .24): p.box(B*.62, .1, .16, 0, .42, e*nested[0], .02, 'wood'); [p.side([(e*nested[0]-.08, .42), (e*nested[0]+.08, .42), (e*nested[0]+.06, .78), (e*nested[0]-.06, .78)], .08, sg*nested[1]*.36, mat='wood') for sg in (1, -1)]
    if nested: open_boat(p, x, y+.47, z, *nested, yaw=yaw, n=15, m=6)
    return at


def chocks(p, x, y, z, L, B, H, yaw=0.0, h=.45, grip=True):
    """What a boat stands on: two bearers with their shaped pads and tie rods, a keel block under her middle, the gripes over her with their bottle screws."""
    with p.at(T(x, y, z) @ RY(yaw)):
        for e in (-.27, .27):
            c = e*L; p.beam((-B*.46, .05, c), (B*.46, .05, c), .2, .1, 'grey'); p.beam((-B*.42, h*.62, c), (B*.42, h*.62, c), .14, .08, 'grey')
            for q in (-1, 1): p.front([(q*B*.1, .1), (q*B*.38, .1), (q*B*.36, h+.3), (q*B*.24, h+.1), (q*B*.1, h-.0)][::q], .1, c, mat='wood'); p.beam((q*B*.44, .08, c), (q*B*.36, h*.6, c), .05, .05, 'grey'); p.rod((q*B*.42, h*.3, -.27*L), (q*B*.42, h*.3, .27*L), .022, 5, 'grey') if e > 0 else None
            if grip: [p.rod((q*B*.5, .06, c+.2), (q*(B*.5+.03), h+H*.98, c+.2), .016, 4, 'rail') or p.tube([(q*B*.5, .3, c+.2), (q*B*.505, .62, c+.2)], .035, 6, 'dark') for q in (-1, 1)]; p.tube([(-B*.5-.03, h+H*.98, c+.2), (-B*.3, h+H*1.1, c+.2), (B*.3, h+H*1.1, c+.2), (B*.5+.03, h+H*.98, c+.2)], .02, 5, 'canvas')
        p.box(.24, h, .4, 0, h/2, 0, .02, 'wood')


def block(p, x, y, z, r=.12, ax='x', shackle=1):
    """A pulley block: its two cheeks, the sheave between them, the strap and shackle."""
    m = T(x, y, z) @ (RY(0) if ax == 'x' else RY(pi/2))
    with p.at(m):
        for q in (-1, 1): p.lathe([(r, 0), (r*.92, .02), (0, .03)], q*r*.4, 0, 0, 'x' if q > 0 else '-x', 12, 'dark')
        p.cyl(r*.78, r*.66, 0, 0, 0, 'x', 12, .01, 'grey'); p.beam((0, -r*1.1, 0), (0, r*1.1, 0), r*1.05, .035, 'dark'); p.ring(r*.34, .016, 0, shackle*r*1.45, 0, 'z', 10, 5, 'dark')


def fall(p, a, b, parts=2, r=.012, br=.11):
    """A boat's or a crane's fall from a down to b: a block at each end, the parts of the wire between."""
    A, B = Vector(a), Vector(b); block(p, *A, br, 'x', 1); block(p, *B, br, 'x', -1); [p.rod((A.x+e, A.y-br*.4, A.z), (B.x+e, B.y+br*.4, B.z), r, 3, 'rail') for e in [((k+.5)/parts-.5)*br*1.5 for k in range(parts)]]


def davit(p, sg, x, y, z, reach, h, foot=None, turn=0.0):
    """A round-bar davit: its pot and heel step on her side, the bar up and bent over outboard, its head with the eye and the guy's lug, a cleat with its line made up, a ladder of steps."""
    f = y if foot is None else foot
    with p.at(T(x, 0, z) @ RY(0 if sg > 0 else pi) @ RY(turn)):
        b = bend([(0, f, 0), (0, y+h-reach*.72, 0), (reach*.16, y+h-.12, 0), (reach, y+h, 0)], reach*.7, 10); n = len(b); p.tube(b, .095, 12, 'grey'); p.lathe([(.18, 0), (.18, .16), (.13, .2)], 0, f-.02, 0, 'y', 16, 'grey')
        for v in (f+.06, y+h*.42): p.box(.36, .1, .34, -.14, v, 0, .02, 'grey'); p.bolts(4, .15, -.1, v+.05, 0, r=.016)
        p.lathe([(.12, -.08), (.13, 0), (.12, .12), (0, .15)], reach, y+h, 0, 'x', 12, 'grey'); p.ring(.06, .018, reach, y+h-.15, 0, 'x', 10, 5, 'dark'); p.beam((0, y+h*.28, .1), (0, y+h*.28, .26), .05, .05, 'dark'); p.beam((-.02, y+h*.28-.14, .24), (-.02, y+h*.28+.14, .24), .04, .04, 'dark'); p.ring(.085, .03, .0, y+h*.28, .25, 'z', 10, 5, 'canvas')
    return x+sg*reach*math.cos(turn), y+h-.2


def hook(p, x, y, z, s=1.0):
    """A crane's hook on its swivel under a weighted block."""
    block(p, x, y, z, .2*s, 'x', 1); p.lathe([(.07*s, 0), (.13*s, -.06*s), (.13*s, -.24*s), (.05*s, -.3*s)], x, y-.2*s, z, 'y', 12, 'dark'); p.tube([(x, y-.46*s, z)]+[(x, y-.68*s+.16*s*math.cos(a), z+.16*s*math.sin(a)) for a in [lerp(0, 1.45*pi, i/12) for i in range(13)]], .036*s, 7, 'dark')


def float_rack(p, w=2.5, n=2):
    """Life floats stowed on a wall in frame (+z off it): two sloping rails with their feet, the floats one before the other, straps, a slip and its lever."""
    from usn_cruiser import raft_flat
    for q in (-1, 1): p.beam((q*w*.34, -.76, .0), (q*w*.34, -.76, .2+.26*n), .06, .08, 'grey'); p.beam((q*w*.34, -1.12, .0), (q*w*.34, -.8, .16+.26*n), .05, .05, 'grey'); p.beam((q*w*.34, .72, 0), (q*w*.34, .72, .12+.26*n), .05, .06, 'grey'); p.rod((q*w*.34, .72, .1+.26*n), (q*w*.34, -.72, .16+.26*n), .02, 5, 'rail'); p.box(.08, .16, .05, q*w*.34, -.1, .15+.26*n, .01, 'dark')
    for k in range(n): p.push(T(0, 0, .17+.27*k) @ RX(pi/2)); raft_flat(p, 0, 0, 0, w, 1.3, .12); p.pop()


def wire_reel(p, x, y, z, yaw=0.0):
    """A reel of wire on its stand: two flanges pierced, the drum with its turns, a crank, a brake band, feet."""
    with p.at(T(x, y, z) @ RY(yaw)):
        for q in (-1, 1):
            p.lathe([(.4, 0), (.4, .025), (.36, .03), (.36, .012), (0, .012)], q*.4, .5, 0, 'x' if q > 0 else '-x', 20, 'grey'); [p.lathe([(.07, .014), (0, .014)], q*.4, .5+.22*math.cos(a), .22*math.sin(a), 'x' if q > 0 else '-x', 8, 'black') for a in [2*pi*k/6 for k in range(6)]]
            p.side([(-.3, 0), (.3, 0), (.06, .56), (-.06, .56)], .04, q*.49, mat='grey'); p.box(.14, .03, .7, q*.49, .015, 0, .006, 'grey')
        p.cyl(.26, .78, 0, .5, 0, 'x', 14, .01, 'wood'); [p.ring(.27, .016, -.36+.08*k, .5, 0, 'x', 14, 4, 'rail') for k in range(10)]; p.rod((.5, .5, 0), (.62, .5, 0), .025, 6, 'dark'); p.beam((.62, .5, 0), (.62, .74, 0), .04, .02, 'dark'); p.rod((.62, .74, 0), (.74, .74, 0), .018, 5, 'wood'); p.rod((-.49, .06, 0), (.49, .06, 0), .02, 5, 'grey')


def motor_boat(p, x, y, z, yaw=0.0, L=11.6, B=2.9, H=1.5):
    """A cabin motor boat: the service boat with what makes her one: rails, framed windows, cleats, fenders, a searchlight, horn and compass, the screw in its aperture, handrails, hand pump, her fast lines."""
    from kriegsmarine import seabee
    seabee(p, x, y, z, L, B, H, yaw)
    with p.at(T(x, y, z) @ RY(yaw)):
        W = lambda t: B/2*(1-.985*max(0, t)**2.5)*(1-.16*max(0, -t)**2); G = lambda t: H*(1+.28*max(0, t)**2+.06*max(0, -t))
        for sg in (1, -1):
            p.tube([(sg*(W(t)+.03), G(t)-.18, t*L/2) for t in [lerp(-1, .93, i/18) for i in range(19)]], .04, 6, 'canvas'); r = [(sg*(W(t)-.12), G(t)+.42, t*L/2) for t in (.56, .68, .8, .9, .97)]; p.tube(r, .016, 5, 'rail'); [p.rod((a, G(t), c), (a, b, c), .014, 4, 'rail') for (a, b, c), t in zip(r, (.56, .68, .8, .9, .97))]
            for t in (-.9, -.35, .58): p.box(.05, .05, .24, sg*(W(t)-.12), G(t)+.06, t*L/2, .01, 'dark')
            for t in (-.6, -.05, .35): p.lathe([(0, -.3), (.08, -.24), (.09, 0), (.08, .24), (0, .3)], sg*(W(t)+.12), G(t)-.5, t*L/2, 'y', 10, 'canvas'); p.rod((sg*(W(t)+.1), G(t)-.22, t*L/2), (sg*(W(t)-.02), G(t)+.02, t*L/2), .01, 3, 'rail')
            p.tube([(sg*W(.3)*.66, H+.62, .02*L), (sg*W(.3)*.66, H+.62, .22*L)], .014, 4, 'rail'); [p.rod((sg*W(.3)*.66, H+.55, k*L), (sg*W(.3)*.66, H+.62, k*L), .012, 4, 'rail') for k in (.02, .12, .22)]
            for t in (.2, .3, .42): c = W(t)*.76; p.ring(.1, .016, sg*(c+.0), H+.26, t*L/2, 'x', 12, 4, 'brass')
        p.lathe([(.05, 0), (.05, .1), (.12, .12), (.13, .28), (0, .3)], 0, H+1.31, .03*L, 'y', 12, 'grey'); p.cyl(.11, .2, 0, H+1.5, .035*L, 'z', 14, .015, 'grey'); p.lathe([(.09, .1), (0, .11)], 0, H+1.5, .035*L, 'z', 12, 'glass'); p.lathe([(.02, 0), (.03, .16), (.06, .24)], .35, H+1.36, .05*L, 'z', 10, 'brass')
        p.box(.14, .18, .14, 0, G(.88)+.09, .44*L, .02, 'dark'); [p.ring(.2-.05*k, .022, .0, G(.72)+.04+.04*k, .36*L, 'y', 14, 5, 'wood') for k in range(3)]; p.tube([(0, .34, -L*.3), (0, .2, -L*.45)], .035, 6, 'dark'); [p.beam((0, .2, -L*.46), (.22*math.cos(q), .2+.22*math.sin(q), -L*.46), .1, .02, 'brass') for q in (.3, .3+2*pi/3, .3+4*pi/3)]


# ---- shields bent from plate ----------------------------------------------------------------------------------------------------
class Bent:
    """The outline of a plate bent one way, seen from the side: points (z, y) from the foot of its face, up and over. Frames on it look outward, +y the way it runs."""
    def __init__(s, o):
        s.o = [tuple(q) for q in o]; s.c = [0.0]
        for a, b in zip(o, o[1:]): s.c.append(s.c[-1]+math.hypot(b[0]-a[0], b[1]-a[1]))
        s.L = s.c[-1]
    def at(s, t):
        i = max(0, min(len(s.o)-2, next((k-1 for k, c in enumerate(s.c) if c >= t and k), len(s.o)-2))); a, b = s.o[i], s.o[i+1]; l = s.c[i+1]-s.c[i] or 1; k = (t-s.c[i])/l
        return a[0]+(b[0]-a[0])*k, a[1]+(b[1]-a[1])*k, (b[0]-a[0])/l, (b[1]-a[1])/l
    def frame(s, t, x=0.0, off=0.0):
        z, y, dz, dy = s.at(t); return Matrix(((1, 0, 0, x), (0, dy, -dz, y-dz*off), (0, dz, dy, z+dy*off), (0, 0, 0, 1)))
    def inset(s, d): return [(z-dy*d, y+dz*d) for z, y, dz, dy in [s.at(c) for c in s.c]]
    def span(s, t0, t1): return [t0]+[c for c in s.c if t0+.02 < c < t1-.02]+[t1]


def bent_strap(p, B, x, w, t0, t1, every=.17, th=.024, rows=2, r=.016):
    """A butt strap run along a bent plate, both its edges showing, a row of rivets down each side of the joint."""
    T_ = B.span(t0, t1); a = w/2; n = len(T_); V = []
    for e, o in ((-a, 0), (-a+th*.4, th), (a-th*.4, th), (a, 0)):
        for t in T_: z, y, dz, dy = B.at(t); V.append((x+e, y-dz*o, z+dy*o))
    p.add(V, [(j*n+i, (j+1)*n+i, (j+1)*n+i+1, j*n+i+1) for j in range(3) for i in range(n-1)], 'grey')
    m = max(2, round((t1-t0)/every))
    for k in range(m+1):
        with p.at(B.frame(lerp(t0+.05, t1-.05, k/m), x, th)): [stud(p, e, 0, -.002, r, r) for e in ((-a*.55, a*.55) if rows == 2 else (0,))]


def cross_strap(p, B, t, x0, x1, w=.13, every=.15, th=.024, r=.016):
    """The same, across it."""
    with p.at(B.frame(t, (x0+x1)/2, 0)): strap(p, x1-x0, w, 0, 0, -.003, th); m = max(2, round((x1-x0)/every)); [stud(p, lerp(x0, x1, (k+.5)/m)-(x0+x1)/2, e*w*.28, th-.005, r, r) for k in range(m) for e in (-1, 1)]


def flat_strap(p, w, h, every=.17, th=.024, r=.016, rows=2):
    """The same on a flat, standing, at the middle of the frame it is called in."""
    strap(p, w, h, 0, 0, -.003, th); m = max(1, round((h-.1)/every)); [stud(p, e, lerp(-h/2+.05, h/2-.05, k/m), th-.005, r, r) for k in range(m+1) for e in ((-w*.28, w*.28) if rows == 2 else (0,))]


def step_iron(p, w=.36, h=.2, out=.1, r=.014):
    """One of the framed steps up a shield: its backing plate, the bar bent out over it, a stay either side."""
    strap(p, w+.06, h, 0, 0, -.003, .012); p.tube([(-w/2, -h*.3, .004), (-w/2, -h*.3, out), (w/2, -h*.3, out), (w/2, -h*.3, .004)], r, 5, 'rail'); [p.tube([(q*w/2, h*.36, .004), (q*w/2, -h*.3, out)], r*.75, 4, 'rail') for q in (-1, 1)]


def port_frame(p, w, h, shut=.45, slide=1, hood=True):
    """What stands round an opening in a flat plate, at +z: its riveted frame, the runners over and under it, the shutter part drawn across, a drip strip."""
    for q in (-1, 1): p.cube(.07, h+.16, .022, q*(w/2+.035), 0, .009, 'grey'); p.cube(w+.0, .07, .022, 0, q*(h/2+.035), .009, 'grey'); [stud(p, q*(w/2+.035), lerp(-h/2, h/2, k/4), .02, .011, .01) for k in range(5)]
    L = w*1.9; c = slide*w*.42
    for q in (-1, 1): p.cube(L, .03, .05, c, q*(h/2+.095), .035, 'grey')
    x = slide*(w*(1-shut)); p.cube(w+.02, h+.14, .02, x, 0, .04, 'grey'); p.cube(.03, h*.8, .012, x-slide*w*.3, 0, .055, 'grey'); p.tube([(x-slide*w*.12, -.1, .05), (x-slide*w*.12, -.1, .1), (x-slide*w*.12, .1, .1), (x-slide*w*.12, .1, .05)], .011, 4, 'rail')
    if hood: p.add([(-w/2-.08, h/2+.13, .01), (w/2+.08, h/2+.13, .01), (w/2+.08, h/2+.1, .12), (-w/2-.08, h/2+.1, .12)], [(0, 3, 2, 1), (0, 1, 2, 3)], 'grey')


def dress_hood(p, W, pr, S1, ft, skip, cols, laps, s=1.0, steps=(), top=None):
    """The plates of a closed smoke hood made to show: straps along its bent sheet at `cols` (x, where from, where to along it), across it at `laps` (how far along, x from, x to),
    framed steps at `steps` (x, how far along); the rows of rivets round either end, the straps and the sill on it. `skip` (z, y, half breadth, half height) are what stands on an end."""
    B = Bent(pr); clear = lambda z, y, m=.05: all(abs(z-a) > w+m or abs(y-c) > h+m for a, c, w, h in skip)
    for x, t0, t1 in cols: bent_strap(p, B, x, .13*s, t0, min(t1, B.L-.04), .19*s, .024, 2 if abs(x) > .05 else 1, .016*s)
    for t, x0, x1 in laps: cross_strap(p, B, t, x0, x1, .13*s, .17*s, .024, .016*s)
    for x, t in steps:
        with p.at(B.frame(t, x, .012)): step_iron(p, .34*s, .19*s, .1*s)
    E = Bent(S1); I = Bent(E.inset(.07*s)); zs = [z for z, y in S1]
    def roof(z): return max((y for (a, ya), (b, yb) in zip(S1, S1[1:]) if min(a, b)-1e-6 <= z <= max(a, b)+1e-6 for y in [lerp(ya, yb, (z-a)/((b-a) or 1))]), default=ft)
    for q in (-1, 1):
        with p.at(T(q*W, 0, 0) @ RY(q*pi/2)):
            m = round(I.L/(.17*s)); [stud(p, -q*z, y, .001, .014*s, .014*s) for z, y, *_ in [I.at(I.L*(k+.5)/m) for k in range(m)] if y > ft+.08]
            for z in (top or ()):
                y1 = roof(z)-.12*s; ys = [ft+.05]; hit = [(c-h-.05, c+h+.05) for a, c, w, h in skip if abs(z-a) < w+.1*s]
                for lo, hi in sorted(hit)+[(y1, y1)]:
                    if lo-ys[-1] > .25*s: p.push(T(-q*z, (ys[-1]+min(lo, y1))/2, 0)); flat_strap(p, .13*s, min(lo, y1)-ys[-1], .18*s, .024, .016*s); p.pop()
                    ys.append(max(ys[-1], hi))
            p.cube(max(zs)-min(zs)-.12, .07, .05, -q*(max(zs)+min(zs))/2, ft+.02, .02, 'grey')


def spar(p, a, b, r0, r1, n=10, k=5, mat='grey', bulge=0.0):
    """A yard, boom or staff, tapering from r0 at a to r1 at b (`bulge`: that much stouter a third of the way), its ends rounded off."""
    A, B = Vector(a), Vector(b); d = (B-A).normalized(); u = d.cross(Vector((0, 1, 0)) if abs(d.y) < .9 else Vector((1, 0, 0))).normalized(); v = d.cross(u); R = []
    for i in range(k+1): t = i/k; r = lerp(r0, r1, t)*(1+bulge*math.sin(pi*min(1, t*1.5))); c = A.lerp(B, t); R.append([tuple(c+u*(r*math.cos(2*pi*j/n))+v*(r*math.sin(2*pi*j/n))) for j in range(n)])
    e = B+d*r1*.7; R.append([tuple(e+u*(r1*.5*math.cos(2*pi*j/n))+v*(r1*.5*math.sin(2*pi*j/n))) for j in range(n)]); p.loft(R, mat)
