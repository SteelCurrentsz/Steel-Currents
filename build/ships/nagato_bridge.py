"""Steel Currents: Naval Battles. The pagoda of the Nagato as she carried it in 1944, storey by storey. How high each deck
is, how far each runs and what shape it has are read off a kit maker's advertisement of her bridge (three small views, the
owner's; measured by solving for where each was seen from) and checked against her photograph in Brunei Bay that October and
others of 1945. Every plate, window and fitting is drawn here.

From below: the flat-faced stem with its rolled corners; the lower bridge, a shut room that stands out over it; the compass
bridge, windows on three sides, its open deck right aft; on its roof the light guns' wings behind one curved bulwark and
the fore tower, a rolled nose of plate with a double row of windows, a deep glazed band and an open look-out one over
another; behind it her seven legs in the open, a deck on rails, the lookouts' wings and the ring slung between them, a flat
screen of plate abaft; the ten-metre rangefinder; the foretop like a boat's bow, the director and the air search set on it.
A man can walk from her forecastle to the top of it: every two decks are joined by a ladder. Metres: x to port, z ahead of
midships, y over her waterline; outlines run up her port side, aft to forward."""
from ijn import *
from decks import *
from fine import *
from bearn import run_
import takao_bridge as tb
import mutsu_bridge as mb
import fine as fn
from mutsu_bridge import shut_sight, S_, rnd, deckp

HA, HR = 13.05, 15.05
B2, B3, B4, B5, B6, B7, BA = 17.0, 19.35, 22.05, 25.4, 28.55, 32.05, 35.15
RF = 37.7                                                                             # the foretop's roof
TZ = 32.6                                                                               # the tower's middle


# ---- how a storey is put together -----------------------------------------------------------------------------------------------------------
def ray(o, a, mid=TZ):
    """Where a ray from (0, mid) on the bearing `a` leaves a closed outline."""
    best = None; dx, dz = math.sin(a), math.cos(a)
    for (ax, az), (bx, bz) in zip(o, o[1:]+o[:1]):
        ex, ez = bx-ax, bz-az; det = ex*dz-dx*ez
        if abs(det) < 1e-9: continue
        t = (ex*(az-mid)-ax*ez)/det; v = (dx*(az-mid)-dz*ax)/det
        if t > 0 and -1e-6 <= v <= 1+1e-6: best = t if best is None else max(best, t)
    return (best or 0)*dx, mid+(best or 0)*dz


def on(o, s, t, y, off=0.0):
    """A frame on a wall drawn as a half outline: `t` metres along it from its after end, +z out of it."""
    L = Line(S_(o, s)); return L.frame(t if s > 0 else L.L-t, y, off)


def wall(B, o, y0, y1, ports_=(), doors_=(), laps=(), every=1.15, r=.15, rivet=.3, foot=True):
    """A deckhouse's wall both sides: its plates, their riveted butts and laps, an angle at its foot and its head; scuttles as (length along, height), doors as lengths."""
    f = whole(o); w = Line(S_(o, 1)); B.wall(f, y0, y1, .05)
    busy = [t for t, _ in ports_]+list(doors_)
    for s in (1, -1):
        L = Line(S_(o, s)); fn.seams(B, L, y0+.05, y1-.05, every, laps=laps, rivet=rivet, skip=lambda t, y: any(abs((t if s > 0 else L.L-t)-q) < .52 for q in busy))
        for t, y in ports_: B.push(on(o, s, t, y, .02)); B.port(0, 0, 0, 'z+', r); B.pop()
        for t in doors_: B.push(on(o, s, t, y0+.1, .01)); B.door(0, 0, 0, 'z+', .66, 1.58); B.pop()
    if foot: [B.tube([(x, y, z) for x, z in outset(f, .012)], .03, 5, 'grey') for y in (y0+.04, y1-.05)]


def shut_aft(B, o, y0, y1, xs=(), door=None):
    """The wall across a house's after end."""
    x, z = o[0]; B.wall([(-x, z), (x, z)], y0, y1, .05); B.push(T(0, 0, z) @ RY(pi)); [B.port(q, y0+1.5, .02, 'z+', .15) for q in xs]
    if door is not None: B.door(door, y0+.1, .01, 'z+', .66, 1.58)
    B.pop()


def knees(B, rim, y, inner, every=1.05, drop=.62, mid=TZ, skip=lambda x, z: False, th=.045):
    """Plate knees with holes through them, run in square from a platform's rim to the walls it stands round."""
    L = Line(rim); n = max(1, round(L.L/every))
    for i in range(n):
        x, z = L.at(L.L*(i+.5)/n)
        if skip(x, z): continue
        w = L.yaw(L.L*(i+.5)/n); u, v = math.sin(w), math.cos(w); e = 1 if u*x+v*(z-mid) < 0 else -1; best = None                       # straight in from the rim, whichever way it was drawn
        for (ax, az), (bx, bz) in zip(inner, inner[1:]+inner[:1]):
            ex, ez = bx-ax, bz-az; dx, dz = u*e, v*e; det = ex*dz-dx*ez
            if abs(det) < 1e-9: continue
            t = (ex*(az-z)-(ax-x)*ez)/det; k = (dx*(az-z)-dz*(ax-x))/det
            if t > .05 and -1e-6 <= k <= 1+1e-6: best = t if best is None else min(best, t)
        if best is None or not .3 < best < 4.5: continue
        q = (x+u*e*best, z+v*e*best); knee(B, (lerp(q[0], x, -.03), lerp(q[1], z, -.03)), (lerp(q[0], x, .985), lerp(q[1], z, .985)), y-.1, min(drop, .3+best*.45), th, True, .07)


def girder(B, rim, y, k, inner, mid=TZ, d=.3, closed=True):
    """The curved girder that ties the knees together, `k` of the way out from the walls."""
    q = [(lerp(a[0], x, k), lerp(a[1], z, k)) for x, z in rim for a in (ray(inner, math.atan2(x, z-mid), mid),)]; B.wall(q, y-.1-d, y-.1, .03, closed=closed); B.tube([(x, y-.1-d, z) for x, z in q], .04, 5, 'grey', closed=closed)


def bowl(B, rim, y, inner, drop, mid=TZ, ribs=1.15, k=.985, seam=.5):
    """The plating that closes a platform in underneath, one flat plate to each side of its outline with a crisp fold between:
    straight from its rim in to the walls, a flat bar down every seam, a lap across, the angle at its foot, handholes."""
    L = Line(rim); at = [0.0]; [at.append(at[-1]+math.dist(p, q)) for p, q in zip(rim, rim[1:])]; ts = [0.0]
    for i, (a, b) in enumerate(zip(at, at[1:])): n = max(1, round((b-a)/ribs)); m = [lerp(a, b, j/n) for j in range(1, n)]; ts += ([a+.05] if i else [])+m+([b-.05] if i < len(at)-2 else [b])
    foot = {}
    for i, t in enumerate(at): x, z = L.at(t); foot[i] = ray(inner, math.atan2(x, z-mid), mid)
    def low(t): i = max(0, min(len(at)-2, sum(q <= t+1e-9 for q in at)-1)); u = (t-at[i])/(at[i+1]-at[i]); return tuple(lerp(p, q, u) for p, q in zip(foot[i], foot[i+1]))
    hi, lo = [], []
    for t in ts: x, z = L.at(t); a = low(t); hi.append((x*k, y-.1, mid+(z-mid)*k)); lo.append((a[0], y-drop, a[1]))
    m = [tuple(lerp(p, q, seam) for p, q in zip(a, b)) for a, b in zip(hi, lo)]; grid(B, [hi, lo], 'grey', flip=False); grid(B, [[(x, v-.03, z) for x, v, z in r] for r in (hi, lo)], 'grey', flip=True)
    for a, b in ((hi[0], lo[0]), (hi[-1], lo[-1])): B.add([a, b, (b[0], a[1], b[2])], [(0, 1, 2), (2, 1, 0)], 'grey')               # its ends shut
    for i, t in enumerate(ts):
        if any(abs(t-q) < .09 for q in at[1:-1]): continue
        B.beam(hi[i], lo[i], .09, .05, 'grey')
    [B.beam(p, q, .04, .05, 'grey') for p, q in zip(m, m[1:])]; B.tube(lo, .045, 5, 'grey'); B.tube(hi, .03, 5, 'grey')
    for i in range(len(ts)-1):                                                           # a handhole's cover on every other plate
        if ts[i+1]-ts[i] < .7 or i % 2: continue
        a, b = (Vector(hi[i])+Vector(hi[i+1]))/2, (Vector(lo[i])+Vector(lo[i+1]))/2; c = a.lerp(b, .28); d = (b-a).normalized(); e = (Vector(hi[i+1])-Vector(hi[i])).normalized(); N = e.cross(d).normalized(); N = -N if N.y > 0 else N
        if (b-a).length > .8: X = d.cross(N); B.push(Matrix(((X.x, d.x, N.x, c.x), (X.y, d.y, N.y, c.y), (X.z, d.z, N.z, c.z), (0, 0, 0, 1)))); B.box(.24, .34, .03, 0, 0, .01, .01, 'grey'); [stud(B, u*.09, v*.14, .024, .014, .012) for u in (-1, 1) for v in (-1, 0, 1)]; B.pop()


def hatchway(B, x, z0, z1, y, w=.66, shut='aft'):
    """The hole a ladder comes up through: its coaming, dark below, rails on three sides."""
    a, b = min(z0, z1), max(z0, z1); B.add([(x-w/2, y+.004, a), (x+w/2, y+.004, a), (x+w/2, y+.004, b), (x-w/2, y+.004, b)], [(3, 2, 1, 0)], 'black'); [B.cube(w+.08, .09, .04, x, y+.045, z, 'grey') for z in (a, b)]; [B.cube(.04, .09, b-a, x+q*(w/2+.02), y+.045, (a+b)/2, 'grey') for q in (-1, 1)]
    q = w/2+.02; r = [(x-q, b), (x-q, a), (x+q, a), (x+q, b)] if shut == 'aft' else [(x-q, a), (x-q, b), (x+q, b), (x+q, a)]; lines_on(B, r, y, h=.95, wires=2, every=.8)


def stair(B, x, z0, y0, z1, y1, w=.56):
    """A ladder between two decks, and the hatch at its head."""
    ladderway(B, x, z0, y0, z1, y1, w); d = 1 if z1 > z0 else -1; hatchway(B, x, z1+.12*d, z1-1.05*d, y1, w+.1, 'aft' if d > 0 else 'fore')


def capped(B, x, y, z, yaw=0.0, R=.86):
    """A night sight's drum as the photographs show it: a stout round house, a wide lid like a mushroom's standing over it, the slot between them it looks through, its bowl on the platform's edge."""
    with B.at(T(x, y, z) @ RY(yaw)):
        N = 36; B.lathe([(0, -1.0), (.34, -.98), (.52, -.86), (R-.02, -.22), (R+.04, -.16), (R+.04, -.02), (R, .02), (R, 1.12), (R-.05, 1.14), (R-.05, .06), (0, .06)], ax='y', seg=N, mat='grey'); [B.ring(R+.012, .024, 0, v, 0, 'y', N, 5, 'grey') for v in (.06, .62, 1.12)]
        for i in range(14): B.push(RY(2*pi*(i+.5)/14)); strap(B, .07, 1.0, 0, .6, R-.01, .02); [stud(B, 0, .18+.21*j, R+.008, .012, .012) for j in range(5)]; B.pop()
        for i in range(8): B.push(RY(2*pi*i/8)); web(B, [(.46, -.9), (R+.02, -.2), (.6, -.3)], .03); B.pop()
        B.lathe([(R-.2, 1.42), (R+.17, 1.42), (R+.2, 1.46), (R+.2, 1.52), (R+.08, 1.6), (.4, 1.74), (.3, 1.8), (0, 1.81)], ax='y', seg=N, mat='grey'); [B.rod((R*.96*math.sin(a), 1.1, R*.96*math.cos(a)), (R*.96*math.sin(a), 1.44, R*.96*math.cos(a)), .025, 6, 'grey') for a in [2*pi*(i+.5)/10 for i in range(10)]]
        big_glasses(B, 0, .06, .1, 0, .06); B.push(RY(pi)); B.box(.56, .98, .05, 0, .56, R+.01, .02, 'grey'); [B.cube(.1, .05, .05, .24, .56+q*.34, R+.05, 'dark') for q in (-1, 1)]; B.pop()


# ---- the outlines, aft to forward up her port side ---------------------------------------------------------------------------------------------
def nose(w, zf, za, r, n=9, a1=1.25):
    """A house with a rolled nose: straight sides from `za`, a quarter round of radius r, a flat between the two."""
    return [(w, za)]+[(w-r+r*math.cos(a1*i/n), zf-r*math.sin(a1)+r*math.sin(a1*i/n)) for i in range(n+1)]


LEGS = [((2.45, 35.1), (1.6, 34.0)), ((4.45, 31.0), (2.45, 31.4)), ((2.9, 26.8), (1.6, 29.7))]      # her six raking legs: a foot on the house's deck, a head under the ring
CZ = 31.2                                                                               # the thick leg up her middle
ST = [(2.95, 37.2), (2.95, 38.5)]+[(1.75+1.2*math.cos(a), 38.9+1.2*math.sin(a)) for a in [pi/2*i/8 for i in range(9)]]     # the stem the lower bridge stands on
C2 = [(1.7, 28.4), (2.8, 29.5), (2.8, 33.4), (2.2, 34.4)]                               # the house among her legs
LB = [(2.95, 35.9), (2.95, 41.0), (2.85, 41.3), (2.6, 41.5)]                            # the lower bridge
W3 = [(3.75, 33.2), (3.75, 35.75), (2.95, 36.2), (2.95, 41.36), (2.82, 41.5)]           # the compass bridge
O3 = rnd([(1.7, 26.5), (3.6, 26.7), (5.0, 28.1), (5.35, 30.2), (4.7, 32.2), (3.8, 33.0), (3.77, 33.8)], 2)+[(3.77, 35.78), (2.97, 36.23), (2.97, 41.4), (2.84, 41.53)]
O4 = rnd([(1.6, 26.3), (3.6, 26.5), (4.95, 27.8), (5.4, 29.8), (5.0, 31.8), (4.2, 33.1), (4.3, 34.1), (4.8, 35.2), (4.3, 36.5), (3.1, 37.1)], 2)+[(3.1, 41.55), (2.95, 41.68)]
TN = nose(1.95, 38.3, 33.9, 1.55)                                                       # her fore tower, three rows of windows round its nose
O5 = rnd([(1.3, 28.05), (3.0, 28.1), (4.2, 28.8), (4.45, 30.6), (3.9, 32.4), (3.9, 33.6), (3.3, 34.7), (1.98, 35.0)], 2)
C5 = [(1.35, 29.8), (1.85, 30.4), (1.85, 32.6), (1.4, 33.2)]
O6 = rnd([(1.6, 27.0), (3.3, 27.0), (4.45, 28.0), (4.7, 29.9), (4.0, 31.6), (3.45, 32.7), (3.8, 33.7), (4.45, 34.6), (4.15, 35.8), (3.0, 36.4), (1.99, 36.6)], 2)
O7 = rnd([(1.4, 28.3), (2.6, 27.7), (3.3, 26.7), (4.7, 26.7), (4.8, 27.9), (3.9, 29.3), (3.55, 31.5), (3.9, 33.5), (4.15, 35.3), (3.7, 37.2), (2.4, 38.5), (1.2, 38.75)], 2)
FO = rnd([(2.3, 26.0), (3.1, 26.6), (3.6, 28.4), (3.6, 30.4), (3.2, 31.7), (2.75, 32.5)], 1)+[(2.05, 36.75), (1.9, 36.92)]
RM = [(2.25, 31.9), (2.55, 32.4), (1.68, 36.05), (1.56, 36.17)]
RR = [(2.4, 31.4), (2.78, 32.3), (1.9, 36.25), (1.74, 36.4)]
QB = [(2.35, 27.3), (2.45, 27.42), (2.45, 27.9)]                                        # the flat screen of plate abaft her after legs
rim = lambda o: S_(o, 1)


def leg(i, y): (a, b), (c, d) = LEGS[i]; t = (y-HR)/(B7-HR); return lerp(a, c, t), lerp(b, d, t)


def legs(B, y0, y1):
    """All six between two heights: their butts, a collar where each comes through a deck, cables and rungs up the after pair; the middle leg that holds the lift."""
    for i in range(3):
        r = (.4, .42, .42)[i]
        for q in (-1, 1):
            c = lambda y: (q*leg(i, y)[0], y, leg(i, y)[1]); B.tube([c(y0), c(y1)], r, 26, 'grey'); [B.tube([c(y-.08), c(y+.08)], r+.024, 22, 'grey') for y in run_(y0+.75, y1-.55, 1.7)]; B.tube([c(y0), c(y0+.1)], r+.12, 24, 'grey')
            if i == 2:
                for e, w in ((.6, .035), (.9, .025), (1.15, .025)): B.tube([(c(y)[0]+q*(r+.03)*math.sin(e), y, c(y)[2]-(r+.03)*math.cos(e)) for y in (y0, (y0+y1)/2, y1)], w, 6, 'dark')
            if i == 1:
                for y in run_(y0+.4, y1-.3, .36): p = c(y); B.tube([(p[0]+q*(r-.02), y, p[2]-.17), (p[0]+q*(r+.13), y, p[2]-.17), (p[0]+q*(r+.13), y, p[2]+.17), (p[0]+q*(r-.02), y, p[2]+.17)], .014, 4, 'rail')
    B.lathe([(.92, y0), (.92, y0+.08), (.78, y0+.12), (.78, y1)], 0, 0, CZ, 'y', 40, 'grey'); [B.ring(.79, .022, 0, y, CZ, 'y', 40, 5, 'grey') for y in run_(y0+.9, y1-.3, 1.3)]


def pat(B, M, f):
    """`f` drawn at M, and the place put back whatever it answers."""
    B.push(M); f(); B.pop()


def knee_in(B, o, y, inner, every=1.05, drop=.55, mid=32.0, skip=lambda x, z: False, aft=True):
    """What carries a platform: pierced knees in to what stands under it, a girder that ties them, the after edge's too."""
    knees(B, whole(o), y, inner, every, drop, mid, skip); girder(B, mirror(o), y, .6, inner, mid, .26)
    if aft: knees(B, [(-o[0][0], o[0][1]), (o[0][0], o[0][1])], y, inner, every, drop, mid)


def core(k=1.0): return mirror([(1.2*k, 29.4), (2.4*k, 30.2), (2.6*k, 32.4), (1.8*k, 34.0)])


def glasses_(B, y, pts, el=.12):
    for x, z, a in pts:
        for q in (-1, 1): big_glasses(B, q*x, y, z, q*a, el)


def props(B, y0, y1, pts, r=.06):
    for x, z in pts: [(B.tube([(q*x, y0, z), (q*x, y1, z)], r, 9, 'grey'), B.lathe([(r+.08, 0), (r+.08, .03), (r+.01, .08)], q*x, y0, z, 'y', 12, 'grey')) for q in (-1, 1)]


def lower_bridge(out):
    B = P('Lower_Bridge'); B.crease = 34; out.append(B)
    # the stem: a flat-faced trunk with rolled corners up from the shelter deck, the seam round it, rungs up its face, scuttles
    f = whole(ST); L = Line(f); B.wall(f, 8.95, B2-.12, .05); [B.tube([(x, y, z) for x, z in outset(f, .012)], r, 5, 'grey') for y, r in ((9.06, .04), (B2-.16, .035), (14.3, .024), (11.6, .016))]
    fn.seams(B, L, 9.1, B2-.2, 1.05, laps=(), rivet=.3)
    with B.at(T(0, 0, 40.1)): [B.rungs(q*1.25, 9.4, B2-.2, .02, 'z+', .4, .34, .12) for q in (-1,)]; [B.port(x, y, .02, 'z+', .15) for x, y in ((0, 12.6), (.9, 12.6), (0, 15.2), (.9, 15.2))]
    for s in (1, -1): [pat(B, T(s*2.95, y, 38.2) @ RY(s*pi/2), lambda: B.port(0, 0, .02, 'z+', .15)) for y in (12.6, 15.2)]
    # the bridge itself: a shut room that stands out over the stem all round, its floor's edge, the knees that carry it
    g = whole(LB); G = Line(g); fl = mirror(LB); B.prism(fl, B2-.1, B2-.004, 'grey', top=False); B.tube([(x, B2-.05, z) for x, z in fl], .055, 6, 'grey', closed=True); knees(B, g, B2, mirror([(2.8, 36.2)]+ST[1:]), .8, .85, 37.6)
    sl, h = B2+1.22, .86; a = G.where(lambda x, z: z > 36.0); b = G.where(lambda x, z: z > 40.9); B.wall(g, B2-.02, sl, .05); B.wall(g, sl+h, B3-.1, .05)
    nz = [q for q in g if q[1] > G.at(b-.3)[1]+.01]; e = G.at(b-.3); B.wall([e]+nz+[(-e[0], e[1])], sl, sl+h, .05)
    for p0, p1 in ((.06, b-.3), (G.L-b+.3, G.L-.06)): framed(B, G, sl, h, .6, p0, p1, visor=.16, wipe=3)
    [B.tube([(x, y, z) for x, z in outset(g, d)], r, 5, 'grey') for y, d, r in ((B2+.05, .014, .035), (sl-.03, .016, .03), (sl+h+.03, .016, .028), (B2+.62, .01, .014))]; fn.seams(B, G, B2+.06, sl-.06, .95, rivet=.24)
    B.wall([(-2.95, 35.9), (2.95, 35.9)], B2-.02, B3-.1, .05)
    with B.at(T(0, 0, 41.5)): [B.port(x, B2+1.5, .03, 'z+', .16) for x in (-1.9, -.65, .65, 1.9)]; [B.port(x, B2+.55, .03, 'z+', .1) for x in (-1.3, 1.3)]
    with B.at(T(0, 0, 35.9) @ RY(pi)): B.door(0, B2+.04, .02, 'z+', .62, 1.55); [B.port(x, B2+1.45, .02, 'z+', .15) for x in (-1.3, 1.3)]
    B.prism(mirror([(1.1, 34.35), (1.1, 35.92)]), B2-.08, B2-.004, 'grey')
    for s in (1, -1): lines_on(B, S_([(1.06, 34.4), (1.06, 35.85)], s), B2, every=.75); B.push(T(s*2.97, B2+.62, 38.4) @ RY(s*pi/2)); jbox(B, 1.2, 0, .02, 0, .26, .34, .5); B.pop()
    # the house among her legs, two storeys, shut by flat plates; ports in two rows, doors out on the deck; her legs outside it
    wall(B, C2, HR, B3-.1, ports_=[(t, v) for v in (HR+1.35, B2+1.35) for t in (.75, 2.6, 4.6)], doors_=(3.6,), laps=(HR+.95, B2+.1), every=1.05); shut_aft(B, C2, HR, B3-.1, (-1.1, 1.1), 0.0); B.wall([(-2.2, 34.4), (2.2, 34.4)], HR, B3-.1, .05); [B.port(x, B2+1.35, 28.38, 'z-', .15) for x in (-1.0, 1.0)]
    legs(B, HR, B3-.1)
    for s in (1, -1):
        steam(B, [(s*2.87, HR+.1, 32.9), (s*2.87, B3-.2, 32.9)], .06, .1, .8, sec=8); phone(B, s*2.83, HR+1.25, 30.3, s*pi/2); extinguisher(B, s*2.83, HR+.8, 32.0, s*pi/2); jbox(B, s*2.83, HR+1.0, 31.3, s*pi/2)
        for i, y in ((1, HR+2.0), (2, HR+2.3)): x, z = leg(i, y); B.beam((s*x, y, z), (s*(2.8 if i == 1 else 2.2), y, z if i == 1 else 28.9), .12, .16, 'grey')
    # up to the compass bridge's after deck on the open side, port and starboard
    for s in (1, -1): stair(B, s*3.62, 24.1, HR, 26.75, B3, .6)


def compass_bridge(out):
    """The compass bridge: windows round three sides, wings standing out abaft them, the open deck right aft behind a curved bulwark."""
    B = P('Compass_Bridge'); B.crease = 34; out.append(B); deckp(B, O3, B3); f = whole(W3); L = Line(f); sl, h = B3+1.18, 1.04
    knee_in(B, O3[:-3], B3, mirror([(1.7, 28.4), (2.8, 29.5), (2.8, 33.4), (2.9, 36.0)]), 1.0, .62, 31.5, skip=lambda x, z: z > 35.6)
    B.wall(f, B3-.02, sl, .05); B.wall(f, sl+h, B4-.09, .05); [B.tube([(x, y, z) for x, z in outset(f, d)], r, 5, 'grey') for y, d, r in ((B3+.05, .015, .035), (sl-.02, .02, .036), (sl+h+.03, .02, .03), (B3+.6, .012, .015))]
    fn.seams(B, L, B3+.04, sl-.06, .95, rivet=.24); framed(B, L, sl, h, .56, .06, L.L-.06, visor=.14, wipe=3)
    nz = [q for q in f if q[1] > 39.0]; w = outset(nz, .3); u = outset(nz, .16); V = [[(x, B3+.45, z) for x, z in u], [(x, B3+.75, z) for x, z in outset(nz, .2)], [(x, B3+1.1, z) for x, z in w]]; grid(B, V, 'grey'); grid(B, [[(x*.996, y, z-.025) for x, y, z in r] for r in V], 'grey', flip=True); [B.tube(r, .022, 5, 'grey') for r in (V[0], V[2])]; Q = Line(nz)
    for t in run_(.12, Q.L-.12, .62): B.push(Q.frame(t, 0)); B.side([(.02, B3+.47), (.14, B3+.49), (.27, B3+1.06), (.02, B3+1.06)], .028, 0, mat='grey'); B.pop()
    B.wall([(-3.75, 33.2), (3.75, 33.2)], B3, B4-.09, .05)
    with B.at(T(0, 0, 33.2) @ RY(pi)): [B.door(x, B3+.1, .02, 'z+', .64, 1.6) for x in (-2.1, 2.1)]; [B.port(x, B3+1.6, .02, 'z+', .15) for x in (-3.1, -1.2, 1.2, 3.1)]
    r = [(x-.02, z) for x, z in O3 if z < 33.3]; w_ = Line(S_(r, 1)); u = [w_.at(t) for t in run_(0, w_.L, w_.L/40)]
    for s in (1, -1): [screen(B, S_(q, s), B3-.1, sl, .8) for q in ([x for x in u if x[0] < 3.24], [x for x in u if x[0] > 4.0 or x[1] > 29])]                 # its bulwark, open where her after ladders come up
    screen(B, [(-O3[0][0], O3[0][1]+.02), (O3[0][0], O3[0][1]+.02)], B3-.1, sl, .8)
    legs(B, B3, B4-.1)
    for s in (1, -1):
        B.push(T(s*3.78, B3+.6, 34.9) @ RY(s*pi/2)); B.box(.95, .06, .3, 0, -.3, .15, .01, 'grey'); B.cube(.95, .56, .02, 0, 0, .012, 'black'); B.box(.95, .05, .3, 0, .3, .15, .01, 'grey'); B.lathe([(.11, 0), (.13, .04), (.13, .2), (.08, .24), (.08, .3), (0, .31)], s*.1, -.27, .16, 'y', 14, 'grey'); B.lathe([(.134, .05), (.134, .18)], s*.1, -.27, .16, 'y', 14, 'red' if s > 0 else 'blue'); B.pop()
        rf15(B, s*4.6, B3, 30.6, s*1.5, 1.7); glasses(B, s*4.4, B3, 28.6, s*2.1); stand_box(B, s*4.2, B3, 31.9, s*pi/2, 1); B.locker(s*2.6, B3, 32.8, .8, .7, .4, pi, 'grey'); hosereel(B, s*2.9, B3, 27.3, pi, .34, .5)
    props(B, B3, B4-.1, ((4.5, 27.9), (4.75, 31.7)))
    tb.compass_stand_(B, 0, B3, 40.3); [voicepipes(B, s*.9, B3, 41.1, 0, 3, 1.0) for s in (1, -1)]; [stand_box(B, s*1.9, B3, 40.7, s*.4, 1) for s in (1, -1)]
    # the signal lamps' frame hung out astern: a cage of bar with a lamp in each bay
    z = O3[0][1]-.02; [B.beam((x, B3+v, z), (x, B3+v, z-1.5), .06, .06, 'grey') for x in (-1.5, 1.5) for v in (.1, .75, 1.4)]; [B.beam((x, B3+.1, z-1.5+e), (x, B3+1.4, z-1.5+e), .05, .05, 'grey') for x in (-1.5, -.5, .5, 1.5) for e in (0, .75)]; [B.beam((-1.5, B3+v, z-1.5), (1.5, B3+v, z-1.5), .05, .05, 'grey') for v in (.1, .75, 1.4)]
    [B.lathe([(0, -.13), (.13, -.1), (.19, 0), (.17, .02), (0, .02)], x, B3+v, z-1.46, '-z', 16, 'grey') for x in (-1.0, 0, 1.0) for v in (.43, 1.08)]
    stair(B, 1.7, 30.0, B3, 28.3, B4)


def sights_deck(B):
    """The deck over it: the bridge's flat roof with its treads forward; abaft it the light guns' wings in one curved bulwark, the lookout's pill box at the tower's foot."""
    deckp(B, O4, B4); inn = core(1.05); knee_in(B, [q for q in O4 if q[1] < 33.0], B4, inn, 1.0, .75, 31.0)
    a = [q for q in O4 if q[1] < 37.2]; [screen(B, S_([(x-.02, z) for x, z in a], s), B4-.1, B4+1.32, .8) for s in (1, -1)]; screen(B, [(-O4[0][0], O4[0][1]+.02), (O4[0][0], O4[0][1]+.02)], B4-.1, B4+1.32, .8)
    # the bridge's own roof: bare plate, folded up in shallow hips from its eaves to the tower's foot, treads on it
    e = [(3.02, 36.95), (3.02, 41.45), (2.9, 41.6)]; u = [(2.02, 36.95), (2.02, 37.6), (1.1, 39.15)]; h = .3; E_, U_ = whole(e), whole(u); V = [[(x, B4+.01, z) for x, z in E_], [(x, B4+h, z) for x, z in U_]]; grid(B, V, 'grey'); B.add([(x, B4+h, z) for x, z in U_], [tuple(range(len(U_)))], 'grey'); B.add([(x, B4+h, z) for x, z in U_], [tuple(range(len(U_)))[::-1]], 'grey') if False else None
    for i in range(len(E_)-1): B.tube([V[0][i], V[1][i]], .02, 4, 'grey')
    B.tube(V[0], .04, 5, 'grey'); n_ = 15
    for i, j in ((0, 1), (2, 3), (4, 5)):
        a, b, c, d = V[0][i], V[0][j], V[1][j], V[1][i]
        if math.dist(a, b) < .5: continue
        for f in run_(.06, .94, .055 if i != 2 else .045):
            for g in (.14, .32, .5, .68, .86): q = [lerp(lerp(a[k], b[k], f), lerp(d[k], c[k], f), g) for k in range(3)]; B.cube(.12, .02, .035, q[0], q[1]+.008, q[2], 'grey')
    k = [(1.05, 38.2), (1.05, 38.95), (.85, 39.15)]; B.wall(whole(k), B4, B4+1.0, .05); B.prism(mirror([(x+.07, z+(.07 if z > 38.5 else 0)) for x, z in k]), B4+.98, B4+1.05, 'grey')
    with B.at(T(0, 0, 39.15)): [(B.box(.46, .2, .06, x, B4+.68, .02, .012, 'grey'), B.cube(.36, .1, .02, x, B4+.68, .055, 'black')) for x in (-.55, 0, .55)]
    for s in (1, -1):
        B.lathe([(.95, 0), (.95, .05), (.8, .07)], s*4.1, B4, 29.6, 'y', 30, 'grey'); sight95(B, s*4.1, B4, 34.6, s*1.35); B.locker(s*4.75, B4, 31.4, .85, .72, .42, s*1.7, 'grey'); B.locker(s*3.0, B4, 27.0, .85, .72, .42, pi, 'grey'); voicepipes(B, s*3.4, B4, 36.4, s*.5, 3, 1.0); None
    glasses_(B, B4, ((3.85, 35.9, .9), (4.5, 27.9, 2.3)))


def fore_tower(B):
    """The tower that stands on the bridge's roof ahead of her legs: a rolled nose of plate, and round it a double row of windows, then a deep glazed band, then an open look-out."""
    f = whole(TN); L = Line(f); lp = [q for q in f if q[1] < 37.3]; a = L.where(lambda x, z: z > 37.0); b = L.L-a
    bands = [(B4, B4+.92), (B4+2.66, 27.12), (28.46, 30.3)]
    for y0, y1 in bands: B.wall(f, y0-.02, y1, .05); [B.tube([(x, y, z) for x, z in outset(f, .014)], r, 5, 'grey') for y, r in ((y0+.04, .034), (y1-.02, .034), (lerp(y0, y1, .5), .014))]; fn.seams(B, L, y0+.06, y1-.08, .8, rivet=.22)
    framed(B, L, B4+.94, .82, .52, .05, a, visor=0, wipe=4); framed(B, L, B4+.94, .82, .52, b, L.L-.05, visor=0, wipe=4); framed(B, L, B4+1.82, .84, .52, .05, L.L-.05, visor=.14, wipe=3)          # two rows down her sides, the upper one right round
    n = [L.at(t) for t in run_(a, b, .3)]; B.wall(n, B4+.9, B4+1.82, .05); [B.tube([(x, B4+1.79, z) for x, z in outset(f, .012)], .026, 5, 'grey')]
    framed(B, L, 27.14, 1.3, .5, .05, L.L-.05, visor=.12, wipe=0); [B.prism([(x*.96, 34.5+(z-34.5)*.97) for x, z in mirror(TN)], y, y+.05, 'grey') for y in (25.3, 28.48)]
    for t in run_(.06, L.L-.06, .56): x, z = L.at(t); B.beam((x, 30.28, z), (x, B7-.1, z), .06, .06, 'grey')
    [B.tube([(x, y, z) for x, z in f], .03, 5, 'grey') for y in (30.32, B7-.16)]
    B.wall([(-1.95, 33.9), (1.95, 33.9)], B4, 30.3, .05)
    with B.at(T(0, 0, 33.9) @ RY(pi)): [B.door(q, y+.08, .02, 'z+', .6, 1.55) for q, y in ((.9, B4), (-.9, B5), (.9, B6))]; [B.port(q, y+1.5, .02, 'z+', .15) for q, y in ((-.9, B4), (.9, B5), (-.9, B6), (0, B4+2.2))]
    for a_ in (-.9, .9): B.push(T(a_*2.0, 26.2, 37.1) @ RY(a_*1.4)); B.port(0, 0, .04, 'z+', .15); B.pop()
    for s in (1, -1): [B.tube([(s*(1.99+.05*i), v, 34.3+.13*i) for v in (B4+.1, 26.9, 28.6, B7-.2)], .03, 6, 'dark') for i in (0, 1)]


def pagoda(out):
    B = P('Pagoda'); B.crease = 34; out.append(B); sights_deck(B); fore_tower(B); legs(B, B4, B5-.1); legs(B, B5, B6-.1); legs(B, B6, B7-.1)
    # cross ties between the legs under each deck, a gusset at each end
    for y in (B4+1.9, B5+1.9, B6+2.4):
        for i, j in ((0, 1), (1, 2)): [B.beam((s*leg(i, y)[0], y, leg(i, y)[1]), (s*leg(j, y)[0], y, leg(j, y)[1]), .1, .16, 'grey') for s in (1, -1)]
        for i in (0, 1, 2): x, z = leg(i, y); [B.beam((s*x, y, z), (s*.7, y, CZ+(z-CZ)*.2), .1, .16, 'grey') for s in (1, -1)]
    # the deck on rails round the middle of the tower, a room on it
    deckp(B, O5, B5); knee_in(B, O5, B5, core(.9), 1.0, .55); lines_on(B, [(x-.05, z) for x, z in O5], B5, every=.9, wires=3); lines_on(B, [(-x+.05, z) for x, z in O5], B5, every=.9, wires=3)
    wall(B, C5, B5, B6-.1, ports_=[(1.9, B5+1.45), (2.9, B5+1.45)], doors_=(.95,) if False else (), laps=(B5+.95,)); shut_aft(B, C5, B5, B6-.1, (), 0.0); B.wall([(-1.4, 33.2), (1.4, 33.2)], B5, B6-.1, .05)
    # the lookouts' deck: wings that wave in and out round the sights, their bulwark dropping aft from the tower's
    deckp(B, O6, B6); knee_in(B, O6, B6, core(.95), .95, .7); [screen(B, S_([(x-.02, z) for x, z in O6], s), B6-.1, B6+1.08, .78) for s in (1, -1)]; screen(B, [(-O6[0][0], 27.02), (O6[0][0], 27.02)], B6-.1, B6+1.08, .78); [windscreen(B, S_([q for q in O6 if 33.6 < q[1] < 36.3], s), B6+1.08, .16, .26, .8) for s in (1, -1)]
    # the ring under her ten-metre rangefinder: its flared bulwark ahead, rails aft, a box each side for the signal yards' roots
    deckp(B, O7, B7); knee_in(B, O7, B7, core(1.0), .9, .85, 32.5); q = [p for p in O7 if p[1] > 31.4]; up = whole(q); lo = [(x*.95, 33+(z-33)*.95) for x, z in up]
    V = [[(x, B7+.72, z) for x, z in outset(up, .16)], [(x, B7-.08, z) for x, z in up], [(x, B7-.62, z) for x, z in lo]]; grid(B, V[:2], 'grey'); grid(B, [[(x*.99, y, 33+(z-33)*.99) for x, y, z in r] for r in V[:2]], 'grey', flip=True); grid(B, V[1:], 'grey'); grid(B, [[(x*.99, y, 33+(z-33)*.99) for x, y, z in r] for r in V[1:]], 'grey', flip=True); [B.tube(r, w, 5, 'grey') for r, w in zip(V, (.038, .04, .03))]
    U = Line(up); [pat(B, U.frame(t, 0), lambda: B.beam((0, B7-.6, -.1), (0, B7+.7, .15), .05, .06, 'grey')) for t in run_(.2, U.L-.2, .62)]
    bx = [p for p in O7 if p[1] < 28.6 and p[0] > 2.5]; md = [p for p in O7 if 28.4 < p[1] < 31.6]
    for s in (1, -1): screen(B, S_([(x-.02, z) for x, z in bx], s), B7-.1, B7+1.0, .7); lines_on(B, S_([(x-.05, z) for x, z in md], s), B7, every=.8, wires=3)
    lines_on(B, [(-1.4, 28.35), (1.4, 28.35)], B7, every=.8, wires=3)
    # the after screen
    B.wall([(2.45, 27.9), (2.45, 27.42), (2.35, 27.3), (-2.35, 27.3), (-2.45, 27.42), (-2.45, 27.9)], 23.75, B6-.12, .05); w = Line([(2.35, 27.3), (-2.35, 27.3)]); fn.seams(B, w, 23.8, B6-.16, 1.15, laps=(25.3, 26.9), rivet=.26); [B.tube([(2.46, y, 27.9), (2.46, y, 27.41), (2.36, y, 27.29), (-2.36, y, 27.29), (-2.46, y, 27.41), (-2.46, y, 27.9)], .035, 5, 'grey') for y in (23.77, B6-.14)]
    with B.at(T(0, 0, 27.3) @ RY(pi)): [B.port(x, y, .03, 'z+', .16) for x in (-1.6, 0, 1.6) for y in (24.5, 26.1, 27.7)]
    for y in (24.2, 26.2, 28.0): x, z = leg(2, y); [B.beam((s*x, y, z), (s*x, y, 27.33), .1, .14, 'grey') for s in (1, -1)]
    # what her lookouts stood to
    glasses_(B, B5, ((3.9, 29.4, 1.8), (4.0, 31.4, 1.5))); glasses_(B, B6, ((4.0, 28.2, 2.2), (4.25, 30.0, 1.6), (3.6, 31.8, 1.4), (3.1, 35.9, .5))); glasses_(B, B7, ((3.45, 30.6, 1.5), (3.75, 34.2, 1.4), (3.2, 37.0, .8), (1.2, 38.2, .15)))
    for s in (1, -1):
        x, z, v = 3.5, 36.3, B5-.35; B.lathe([(0, -1.0), (.35, -.98), (.86, -.3), (.95, -.24), (.95, .62), (.9, .62), (.9, .02), (0, .02)], s*x, v, z, 'y', 36, 'grey'); [B.ring(.962, .022, s*x, v+q, z, 'y', 36, 5, 'grey') for q in (-.2, .6)]; shut_sight(B, s*x, v+.02, z, s*.6, .78); knee(B, (s*1.95, 36.0), (s*3.2, 36.25), B5-.6, .8, .05, True, .1); B.beam((s*2.0, B5-1.6, 35.2), (s*3.2, B5-.9, 36.2), .1, .12, 'grey')                   # her night sights in their capped drums, off the tower's shoulders
        x, z = 3.75, 33.35; B.lathe([(0, -1.1), (.3, -1.08), (.62, -.5), (.66, -.44), (.66, 1.0), (.62, 1.0), (.62, .04), (0, .04)], s*x, B5, z, 'y', 34, 'grey'); [B.ring(.672, .022, s*x, B5+v, z, 'y', 34, 5, 'grey') for v in (-.4, .3, .98)]; sight95(B, s*x, B5+.04, z, s*1.3)
        sight95(B, s*3.85, B6, 34.7, s*1.1); voicepipes(B, s*2.6, B6, 36.0, s*.2, 3, 1.1); B.locker(s*2.7, B6, 27.45, .8, .7, .42, pi, 'grey'); voicepipes(B, s*2.6, B7, 37.6, s*.5, 2, 1.1); fn.horns(B, s*3.2, B7, 32.4, s*.9) if False else None; lamp60(B, s*2.6, B5, 28.8, s*2.6)
        # the signal yard: a pierced girder raking out and aft with a footway on it, its lantern two thirds along, the hoists' blocks
        a, b = Vector((s*4.35, B7+.18, 27.0)), Vector((s*8.9, B7+.95, 22.3)); d = (b-a).normalized(); n = Vector((d.z, 0, -d.x)).normalized(); c = lambda t, u=0.0, v=0.0: tuple(a.lerp(b, t)+Vector((0, u, 0))+n*v)
        for v in (-.24, .24): B.beam(c(0, 0, v), c(1, 0, v*.45), .05, .16, 'grey'); B.beam(c(0, -.42, v*.4), c(.55, -.1, v*.4), .05, .06, 'grey')
        for t in run_(.03, .97, .058): k = lerp(.24, .11, t); B.beam(c(t, .07, -k), c(t, .07, k), .16, .025, 'grey')
        for v in (-1, 1): B.tube([c(t, .85, v*lerp(.24, .11, t)) for t in (0, .5, 1)], .016, 4, 'rail'); B.tube([c(t, .46, v*lerp(.24, .11, t)) for t in (0, .5, 1)], .011, 4, 'rail'); [B.rod(c(t, 0, v*lerp(.24, .11, t)), c(t, .86, v*lerp(.24, .11, t)), .014, 4, 'rail') for t in (.02, .22, .42, .62, .82, 1)]
        B.lathe([(.16, 0), (.16, .3), (.1, .36), (.1, .62), (.14, .66), (.05, .78), (0, .8)], *c(.66, .08), 'y', 14, 'dark'); [block(B, *c(t, -.2), .07) for t in (.3, .42, .54, .78, .88, .97)]; B.rod((s*2.7, B7+3.4, 28.6), c(.84, .06), .014, 4, 'rail')
    stair(B, -1.75, 30.3, B4, 28.75, B5); stair(B, 3.35, 30.15, B5, 28.75, B6); stair(B, -3.2, 30.4, B6, 28.75, B7); stair(B, -1.0, 29.2, B7, 27.6, BA)


def foretop(out):
    """The head of her: the ten-metre rangefinder before the middle leg, the foretop and its long after platform over it, her main director in its own bulwark on the roof, the air search set on its house aft."""
    B = P('Foretop'); B.crease = 34; out.append(B); z = 34.5; y = RF
    B.lathe([(1.6, 0), (1.6, .1), (1.48, .14), (1.3, .2), (1.3, .42), (1.42, .5), (1.42, .6), (0, .6)], 0, B7, z, 'y', 44, 'grey'); B.bolts(26, 1.54, 0, B7+.1, z, r=.022); [B.cyl(.05, .1, 1.36*math.sin(a), B7+.46, z+1.36*math.cos(a), 'y', 6, .01, 'dark') for a in [2*pi*i/18 for i in range(18)]]
    v = 33.45; B.box(1.7, .4, 1.4, 0, B7+.8, z, .06, 'grey'); arm_rf(B, 0, v, z+.15, 10.4, .38); B.box(1.6, .86, 1.0, 0, v, z-.32, .1, 'grey'); [B.tube([(x-.06, v, z+.15), (x+.06, v, z+.15)], .45, 24, 'grey') for x in (-3.7, -2.3, 2.3, 3.7)]; [B.beam((s*.8, B7+.75, z+.1), (s*2.3, v-.36, z+.15), .09, .12, 'grey') for s in (1, -1)]; [B.box(.3, .24, .1, x, v+.17, z+.62, .02, 'grey') or B.cube(.2, .14, .02, x, v+.17, z+.68, 'glass') for x in (-.5, .5)]
    # the middle leg grown to a drum that carries the foretop, bands and doors round it, two struts forward
    B.lathe([(1.72, B7), (1.72, B7+.1), (1.6, B7+.14), (1.6, BA-1.1), (1.68, BA-1.0), (1.68, BA-.5)], 0, 0, CZ, 'y', 48, 'grey'); [B.ring(1.615, .024, 0, v_, CZ, 'y', 48, 5, 'grey') for v_ in (B7+.8, B7+1.5)]; [(B.push(T(0, 0, CZ) @ RY(2*pi*(i+.5)/14)), strap(B, .08, 1.7, 0, B7+1.05, 1.59, .022), B.pop()) for i in range(14)]; B.push(T(0, B7+.1, CZ) @ RY(pi*.86)); B.door(0, 0, 1.58, 'z+', .56, 1.45); B.pop()
    # its hull: drawn in underneath like a boat's bow, ribs down the outside, a rolled lip
    mid = 31.6; k = lambda o, q, v_: [(x*q, v_, mid+(z_-mid)*q) for x, z_ in o]; m = mirror(FO); lip, kn, ft = 36.29, 35.02, BA-.72; M = m+[m[0]]
    for e, fl in ((0.0, False), (.02, True)): grid(B, [k(M, 1-e, lip), k(M, .965-e, kn), k(M, .44, ft+(.02 if fl else 0))], 'grey', flip=fl)
    B.prism([(x, z_) for x, _, z_ in k(m, .44, 0)], ft-.03, ft, 'grey'); [B.tube(k(m, q, v_), r, 5, 'grey', closed=True) for q, v_, r in ((1, lip, .045), (1.0, lip-.16, .02), (.968, kn, .035), (.44, ft, .035))]
    W = Line(whole(FO))
    for i in range(int(W.L/.56)):
        t = (i+.5)*W.L/int(W.L/.56); x, z_ = W.at(t); p = lambda q, v_: (x*q, v_, mid+(z_-mid)*q); B.beam(p(1.012, lip-.05), p(.98, kn), .05, .08, 'grey'); B.beam(p(.98, kn), p(.46, ft-.02), .05, .1, 'grey')
    deckp(B, [(x*.96, mid+(z_-mid)*.96) for x, z_ in FO], BA)
    # the shut look-out at its fore end: windows round it, visors, the flat roof over with a deep edge; doors aft
    r_ = whole(RM); L = Line(r_); B.wall(r_, BA, 36.5, .05); framed(B, L, 36.5, .92, .5, .05, L.L-.05, visor=.16, wipe=3); B.wall(r_, 37.42, y-.08, .05); B.wall([(-RM[0][0], RM[0][1]), (RM[0][0], RM[0][1])], BA, y-.08, .05); deckp(B, RR, y, .14); B.tube([(x, 36.47, z_) for x, z_ in outset(r_, .015)], .03, 5, 'grey')
    with B.at(T(0, 0, RM[0][1]) @ RY(pi)): [B.door(q, BA+.06, .02, 'z+', .56, 1.5) for q in (-1.9, 1.9)]
    # the director on its drum, its bulwark round it on the roof
    B.lathe([(1.5, BA), (1.5, BA+.08), (1.4, BA+.12), (1.4, y-.02)], 0, 0, CZ, 'y', 44, 'grey'); j = rnd([(1.0, 29.35), (2.05, 29.9), (2.25, 31.6), (2.2, 33.0), (1.8, 34.3), (.9, 34.9)], 2); B.prism(mirror(j), y-.1, y+.004, 'grey', top=False); B.prism(mirror(j), y+.004, y+.01, 'deck', bottom=False); screen(B, whole(j), y-.08, y+.98, .7); lines_on(B, [(-1.0, 29.4), (1.0, 29.4)], y, every=.7); knees(B, [q for q in whole(j) if q[1] < 31.3], y-.02, ring_of(0, CZ, 1.4, 0, 2*pi, 24)[:-1], .8, .7, CZ); tb.director(B, 0, y+.04, CZ)
    B.tube([(-.95, y+2.0, CZ+.5), (-.95, y+2.7, CZ+.3), (-.3, y+2.95, CZ), (.3, y+2.95, CZ), (.95, y+2.7, CZ+.3), (.95, y+2.0, CZ+.5)], .028, 6, 'grey')
    # the air search set's house on the after platform
    q = [(.75, 27.1), (.75, 28.6)]; B.wall(whole(q)+[(.75, 27.1)], BA, 38.3, .05); B.prism(mirror([(.82, 27.03), (.82, 28.67)]), 38.28, 38.36, 'grey'); [B.port(x, 37.6, 28.62, 'z+', .13) for x in (-.35, .35)]
    for s in (1, -1): [pat(B, T(s*.77, v_, zz) @ RY(s*pi/2), lambda: B.port(0, 0, .01, 'z+', .13)) for v_, zz in ((37.6, 27.5), (37.6, 28.2))]; big_glasses(B, s*2.6, BA, 27.4, s*2.3, .12); big_glasses(B, s*3.1, BA, 29.0, s*1.7, .12); big_glasses(B, s*2.9, BA, 30.6, s*1.4, .12); big_glasses(B, s*1.7, BA, 26.6, s*2.9, .12)
    with B.at(T(0, 0, 27.1) @ RY(pi)): B.door(0, BA+.05, .02, 'z+', .56, 1.5)
    B.lathe([(.3, 0), (.3, .06), (.17, .1), (.15, 1.6), (.22, 1.66), (.22, 1.74), (0, 1.74)], 0, 38.36, 27.9, 'y', 22, 'grey'); [B.beam((0, 39.2, 27.9), (.55*math.sin(a), 38.38, 27.9+.55*math.cos(a)), .04, .05, 'grey') for a in (pi/4, 3*pi/4, 5*pi/4, 7*pi/4)]; fn.radar21(B, 0, 40.05, 27.75, 3.5, 1.9)
    # the direction finder's loop on its staff, her pennant's yard and staff
    B.tube([(0, y, 35.7), (0, y+2.7, 35.7)], .045, 9, 'grey'); B.lathe([(.16, 0), (.16, .06), (.07, .14)], 0, y, 35.7, 'y', 14, 'grey'); B.ring(.44, .032, 0, y+3.12, 35.7, 'x', 30, 7, 'grey'); [B.rod((q*.5, y, 35.4), (0, y+1.1, 35.7), .012, 4, 'rail') for q in (-1, 1)]
    for s in (1, -1):
        fn.spar(B, (s*2.2, y-.35, 32.2), (s*7.0, y-.05, 31.2), .07, .032, 9); B.lathe([(.1, 0), (.1, .2), (0, .26)], s*2.35, y-.45, 32.2, 'y', 10, 'grey'); [block(B, s*x, y-.42+.05*x, 32.2-.2*(x-2.2), .055) for x in (3.8, 5.2, 6.6)]; B.rod((s*1.9, y+.95, 32.2), (s*5.6, y-.1, 31.5), .012, 4, 'rail'); big_glasses(B, s*1.35, y+.14-.14, 35.3, s*.6, .15)
    voicepipes(B, 0, BA, 29.2, pi, 3, 1.1)


def tower(out):
    for f in (lower_bridge, compass_bridge, pagoda, foretop): f(out)


KINDS, SEATS, SHEET, LAMPS, FIT, CRISP = {}, [], {}, [], {}, .07
VIEWS = {'kit': ((-150.6, 95.6, 206.3), (0, 27, 33), 6.9), 'kitlow': ((-62, 8, 150), (0, 27, 33), 12.5), 'photo44': ((34, 19, 104), (0, 26.5, 33), 18), 'photo45': ((-60, 30, 104), (0, 26.5, 33), 15), 'front': ((0, 27, 100), (0, 27, 33), 18), 'side': ((90, 27, 33), (0, 27, 33), 20), 'aft': ((24, 34, 0), (0, 27, 32), 40), 'low': ((-13, 15, 58), (0, 24, 34), 48), 'mid': ((15, 23, 56), (0, 21, 37), 40), 'head': ((-14, 40, 54), (0, 35.5, 33), 38), 'under': ((12, 22.5, 50), (0, 28, 34), 44)}


def build():
    out = []; tower(out); return out, {}
