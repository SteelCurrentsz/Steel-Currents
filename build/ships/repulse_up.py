"""Steel Currents: Naval Battles. HMS Repulse's upperworks, traced off the owner's five pictures of her (1 Jan 2027): one lens and a camera each were solved for them together off where her
guns, masts and ends stand, and every corner below was read through them, most in two or three pictures at once. Her wedge of a compass platform with its narrow flat front; the fluted
trunk and two legs of her foremast, the two bowls and the spotting top on it; the stepped conning tower; the pale canvas along her decks; two flared black funnel caps; the folded
lattice cranes; the one-sided house and the lobed platforms about her mainmast. Plain plate all through. Outlines run down her port side. Metres: z from her middle, y from her waterline."""
from common import *
from usn_battleship import side
from usn_cruiser import pole, yard_on
from scharnhorst_up import at_, body, deck_, rail_, oval_, stack, hoop, ladder, steps, solid
from scharnhorst_up import plate_ as _plate
from kurfurst_up import eye, along, arc, box_
from hood_up import light, post, launch_, both, sweep_
P.port_mat = 'grey'
MD = ME = None; LAMPS = []
S_ = (1, -1)
S, D2, SG, CP, BD, RA, RB = 9.95, 14.0, 16.72, 22.0, 13.7, 9.58, 12.6       # shelter deck, the deck over it, her signal deck, compass platform, boat deck, the two decks of her after house


def plate_(p, q, *a, **k): _plate(p, [v for i, v in enumerate(q) if i == 0 or math.dist(v, q[i-1]) > 1e-4], *a, **k)
def cloth(p, q, y0, y1, th=.07):
    "a bulwark under painted canvas: a pale plain band, a seam every few metres"
    f = lambda v: v if callable(v) else (lambda x, z: v); a, b = f(y0), f(y1); p.wall(q, a, b, th, 'canvas'); p.tube(at_(q, b), .06, 7, 'canvas'); p.tube(at_(q, a), .05, 6, 'canvas'); g = 0
    for (x0, z0), (x1, z1) in zip(q, q[1:]):
        l = math.dist((x0, z0), (x1, z1)); g += l
        if g > 2.6 and l > .8: g = 0; x, z = (x0+x1)/2, (z0+z1)/2; p.beam((x, a(x, z), z), (x, b(x, z), z), .05, .09, 'canvas')
def onw(a, b, t, y, s=1, c=(0, 0), off=0.0):
    "a place on a straight of wall, looking out from c"
    dx, dz = b[0]-a[0], b[1]-a[1]; x, z = lerp(a[0], b[0], t), lerp(a[1], b[1], t); n = (-dz, dx); n = n if n[0]*(x-c[0])+n[1]*(z-c[1]) > 0 else (dz, -dx)
    return T(s*x, y, z) @ RY(s*math.atan2(*n)) @ T(0, 0, off)
def lerp2(a, b, t): return (lerp(a[0], b[0], t), lerp(a[1], b[1], t))
def eyes(p, a, b, y, ts, r=.17, c=(0, 0)):
    for t in ts:
        for s in S_:
            with p.at(onw(a, b, t, y, s, c)): p.port(0, 0, 0, 'z+', r)
def float_(p, m, w, h, cross=True):
    "a Carley float on a wall: a fat ring of copper tube in canvas, its netting, the lashings over it"
    with p.at(m):
        r = .27; a, b = w/2-r, h/2-r; c = min(a, b); q = [((a-c)*x+c*math.cos(t), (b-c)*y+c*math.sin(t), .3) for x, y, t0 in ((1, 1, 0), (-1, 1, pi/2), (-1, -1, pi), (1, -1, 3*pi/2)) for t in [t0+pi/2*i/7 for i in range(8)]]
        q = [v for i, v in enumerate(q) if i == 0 or math.dist(v, q[i-1]) > 1e-4]; p.tube(q, r, 12, 'grey', closed=True); p.tube([(x*.8, y*.8, .2) for x, y, _ in q], .03, 5, 'dark', closed=True); e = [(x*.86, y*.86, .17) for x, y, _ in q]; p.add(e, [tuple(range(len(e)))], 'dark')
        for i in range(0, len(q), 3): p.push(T(*q[i])); p.pop()
        L_ = [((-a*.62, -h/2), (a*.62, h/2)), ((a*.62, -h/2), (-a*.62, h/2))] if cross else [((-w/2, y), (w/2, y)) for y in (-h*.22, h*.22)] if h > w else [((x, -h/2), (x, h/2)) for x in (-w*.2, w*.2)]
        for (x0, y0), (x1, y1) in L_: p.tube([(x0, y0, .1), (x0*.98, y0*.98, .58), (x1*.98, y1*.98, .58), (x1, y1, .1)], .035, 5, 'rail')
def vent_(p, x, y, z, r=.3, h=.9): p.lathe([(r*.7, 0), (r*.7, h*.55), (r, h*.6), (r, h*.94), (r*.8, h), (0, h)], x, y, z, 'y', 22, 'grey')
def bags(p, x, y, z, n, yaw=0):
    "a row of kit lockers under canvas"
    with p.at(T(x, y, z) @ RY(yaw)): [p.box(.9, .55, .75, (i-(n-1)/2)*1.0, .36, 0, .14, 'canvas') for i in range(n)]; p.box(n*1.0, .1, .6, 0, .05, 0, .02, 'grey')
def head_(p, x, y, z, r, h): p.lathe([(r*.55, 0), (r*.55, h*.3), (r*.8, h*.36), (r, h*.55), (r*.95, h*.78), (r*.6, h*.95), (0, h)], x, y, z, 'y', 24, 'grey')
def bench(p, x0, z0, x1, z1):
    L_ = math.hypot(x1-x0, z1-z0)
    with p.at(T((x0+x1)/2, S, (z0+z1)/2) @ RY(math.atan2(x1-x0, z1-z0))): [p.box(.09, .04, L_, -.24+.12*i, .48, 0, .01, 'wood') for i in range(5)]; [(p.beam((-.27, .44, e), (.27, .44, e), .05, .05, 'grey'), [p.beam((q*.25, 0, e), (q*.25, .44, e), .05, .05, 'grey') for q in S_]) for e in (-L_*.45, 0, L_*.45)]
def rod_(p, x, y, z, yaw, h=1.25, l=2.9):
    "a small rangefinder on its stand, a black tube with a knob at either end"
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.3, 0), (.3, .06), (.14, .16), (.12, h-.35), (.2, h-.3), (.2, h-.12), (0, h-.12)], ax='y', seg=18, mat='grey'); p.box(.5, .22, .34, 0, h-.12, 0, .04, 'grey'); p.lathe([(0, -l/2), (.11, -l/2), (.12, -l/2+.22), (.075, -l/2+.26), (.075, l/2-.26), (.12, l/2-.22), (.11, l/2), (0, l/2)], 0, h, .05, 'x', 16, 'gun'); p.cyl(.06, .35, 0, h, -.18, 'z', 12, .01, 'dark')
def lamp(p, x, y, z, yaw, r=.34):
    with p.at(T(x, y, z) @ RY(yaw)): p.lathe([(.2, 0), (.2, .06), (.08, .16), (.08, 1.0), (0, 1.0)], ax='y', seg=14, mat='grey'); p.lathe([(0, -.24), (r*.8, -.2), (r, 0), (r, .26), (r-.05, .28), (0, .24)], 0, 1.0+r*.8, 0, 'z', 22, 'dark')
def gooseneck(p, pts, r, w=None): p.tube(pts, r, 16, 'grey')
def cowl_(p, x, z, y0, y1, w, d, yaw, n=10):
    "one of her great square-mouthed ventilators: an oblong trunk bent over at its head, a dark mouth in a pale frame"
    with p.at(T(x, 0, z) @ RY(yaw)):
        R = []; r = d*.95
        for i in range(n+1): a = lerp(0, pi*.47, i/n); c = (y1-r*.55, d*.5+r*.35); k = 1+.18*i/n; R.append([(u*w/2*k, c[0]+v*math.sin(a)*1.0, c[1]-v*math.cos(a)) for u, v in ((-1, r*.35), (1, r*.35), (1, r*.35+d*k), (-1, r*.35+d*k))])
        R = [[(u*w/2, y0, q) for u, q in ((-1, d*.5), (1, d*.5), (1, -d*.5), (-1, -d*.5))]]+R; p.loft(R, 'grey'); e = R[-1]; c = [sum(v[k] for v in e)/4 for k in range(3)]; nrm = Vector(e[1])-Vector(e[0]); nrm = nrm.cross(Vector(e[2])-Vector(e[1])).normalized(); nrm = nrm if nrm.z > 0 else -nrm
        q = [tuple(Vector(c)+(Vector(v)-Vector(c))*.84+nrm*.02) for v in e]; p.add(q+q, [(0, 1, 2, 3), (7, 6, 5, 4)], 'dark'); p.tube([tuple(Vector(v)+nrm*.01) for v in e], .06, 6, 'grey', closed=True)
def davit_(p, s, x, y, z, h=2.6, o=1.2): p.lathe([(.24, 0), (.24, .1), (.16, .35), (.11, .9), (0, .9)], x, y, z, 'y', 16, 'grey'); p.tube([(x, y+.3, z), (x, y+h*.7, z), (x+s*o*.1, y+h*.9, z), (x+s*o*.4, y+h, z), (x+s*o*.75, y+h*.97, z), (x+s*o, y+h*.82, z)], .085, 10, 'grey')


# ---- her shelter deck: the plain wall on her forecastle, pale canvas flush along its edge ------------------------------------------------------------------------------------
SW = [(9.3, -2.5), (9.3, 1.0), (9.55, 11.0), (9.1, 19.1), (9.12, 38.5), (5.28, 44.8)]
SD = [(9.6, -4.3), (9.32, 1.1), (9.45, 4.0), (9.1, 6.3), (9.62, 11.7), (9.15, 19.1), (9.17, 38.52), (5.33, 44.86)]
GAL = [(9.6, -4.3), (10.1, -3.1), (11.1, -2.9), (12.6, -3.6), (13.5, -4.8), (13.85, -6.6), (13.95, -9.5), (13.9, -13.0)]                         # the gallery her lower boats hang over


def shelter(out):
    A = P('Shelter_Deck'); out.append(A); A.crease = 26; A.prism(both(SW), lambda x, z: MD(x, z)-.06, S-.06, 'grey', bottom=False, top=False); deck_(A, both(SD), S, .12, 'wood')
    A.prism(both([(8.9, 19.5), (8.9, 38.4), (5.2, 44.5)]), S+.003, S+.014, 'deck', bottom=False)
    for s in S_:
        cloth(A, side([(9.13, 19.1), (9.15, 30.0), (9.15, 38.53), (5.31, 44.84)], s), S-.02, S+1.08); rail_(A, side([(5.2, 44.9), (4.3, 45.6)], s), S) if False else None
        # the gallery under her boat deck: its pale bulwark, the thin posts it stands on
        A.prism(side(GAL+[(11.2, -13.0), (11.2, -4.0)], s), S-.1, S, 'deck'); cloth(A, side(GAL[1:], s), S-.05, S+1.0)
        for z in (-9.56, -12.7): post(A, s*13.35, z, MD(13, z)-.05, S-.1, .07)
        for x, z in ((12.3, -4.0),): post(A, s*x, z, MD(12, z)-.05, S-.1, .06)
        # scuttles in two rows, the ladder up her front corner, a spare topmast and boat booms stowed on the wall
        for z in (36.5, 33.1, 29.2, 25.5, 21.9, 18.7): eye(A, s*(9.12 if z > 19 else 9.13), 8.52, z, s*pi/2, .17)
        for t in (.15, .36, .62):
            with A.at(onw(SW[4], SW[5], t, 9.3, s)): A.port(0, 0, 0, 'z+', .17)
        with A.at(onw(SW[4], SW[5], .9, 0, s)): A.rungs(0, MD(6, 44.2)+.3, S-.1, .0, 'z+', .5, .33, .13)
        A.tube([(s*9.42, 9.35+.0*z, z) for z in (38.6, 28.2)], .13, 12, 'dark'); [A.box(.34, .12, .16, s*9.27, 9.35, z, .02, 'grey') for z in (36.8, 30.2)]; A.tube([(s*9.3, 8.0, z) for z in (23.4, 19.9)], .05, 8, 'grey')
        A.beam((s*9.2, 9.0, 20.4), (s*9.2, 9.0, 11.6), .05, .09, 'grey')
        # the tub of an Oerlikon on her shelter deck, lockers, bins and vents between it and her conning tower
        x, z = s*6.3, 34.3; A.lathe([(1.44, 0), (1.47, 1.02), (1.5, 1.05), (1.5, 1.1), (1.42, 1.1), (1.39, .02), (0, .02)], x, S, z, 'y', 44, 'grey'); bags(A, s*4.75, S, 36.3, 2, s*.5); A.box(.5, .5, .5, s*7.75, S+.75, 33.7, .1, 'grey')
        for x, z in ((2.05, 36.3), (2.5, 35.3), (2.85, 34.5), (5.2, 28.7), (8.6, 21.6)): head_(A, s*x, S, z, .38, .95)
        for (x0, z0), (x1, z1) in (((4.9, 38.9), (4.3, 37.3)), ((7.0, 37.8), (7.7, 36.1)), ((5.1, 42.1), (4.3, 40.6))): bench(A, s*x0, z0, s*x1, z1)
        A.loft([[(s*(6.8+u*w), y, 39.4+v) for u, v in ((-.5, -.45), (.5, -.45), (.5, .45), (-.5, .45))] for y, w in ((S, .95), (S+.6, .95))]+[[(s*(6.8+u), S+1.15, 39.4+v) for u, v in ((-.4, -.3), (.4, -.3), (.4, .75), (-.4, .75))]], 'grey'); A.cube(.7, .5, .04, s*6.8, S+.72, 39.99, 'dark')
        # a drill gun on a lattice stand, a drum of wire
        x, z = s*5.5, 30.6; [A.rod((x+a, S, z+b), (x+a*.25, S+.95, z+b*.25), .035, 5, 'grey') for a in (-.5, .5) for b in (-.7, .7)]; A.tube([(x-.5, S+.04, z-.7), (x+.5, S+.04, z-.7), (x+.5, S+.04, z+.7), (x-.5, S+.04, z+.7)], .035, 5, 'grey', closed=True); A.lathe([(0, -1.0), (.2, -.95), (.26, -.3), (.18, .2), (.15, 2.1), (.11, 2.12), (.11, 1.8)], x, S+1.1, z, 'z', 18, 'lit'); A.cyl(.2, .3, x, S+.85, z, 'y', 14, .03, 'lit')
        x, z = s*7.3, 25.7; A.cyl(.42, 1.1, x, S+.6, z, 'z', 26, .02, 'strip'); [A.lathe([(.1, -.03), (.55, -.03), (.55, .03), (.1, .03), (.1, -.03)], x, S+.6, z+e, 'z', 26, 'grey') for e in (-.58, .58)]; [A.beam((x+q*.4, S, z+e), (x, S+.6, z+e), .07, .06, 'grey') for q in S_ for e in (-.66, .66)]
        # the round trunks: the thick one before her pom-pom, flared at its head, the thinner that carries the platform's middle
        x, z = s*9.95, 16.5; A.lathe([(1.25, MD(10, z)-.05), (1.25, 11.9), (1.55, 13.1), (1.95, D2-.12)], x, 0, z, 'y', 40, 'grey', r=None); solid(A, [(s*8.9, 11.7, 17.5), (s*9.3, D2-.12, 18.9), (s*11.3, D2-.12, 17.05), (s*10.6, 11.9, 16.9), (s*9.0, D2-.12, 16.0)], [(0, 1, 2, 3), (0, 1, 4), (1, 2, 4), (2, 3, 4), (0, 3, 4)])
        x, z = s*12.35, 8.35; A.lathe([(.66, MD(12, z)-.05), (.66, 13.3), (.9, D2-.12)], x, 0, z, 'y', 32, 'grey'); hoop_(A, x, MD(12, z)+.12, z, .7)
        A.beam((s*9.5, 9.75, 11.6), (s*12.3, 9.55, 8.6), .5, .55, 'grey')
        for x, z, r in ((10.9, 14.1, .2), (10.4, 10.4, .2), (11.7, 11.6, .16)): post(A, s*x, z, MD(11, z)-.05, D2-.1, r)
        A.cyl(.3, .9, s*8.6, MD(9, 24)+.62, 47.6, 'x', 18, .03, 'dark') if False else None
def hoop_(p, x, y, z, r): p.ring(r, .05, x, y, z, 'y', 30, 6, 'grey')


# ---- the deck over it ----------------------------------------------------------------------------------------------------------------------------------------------------
HW = [(9.3, 5.0), (9.5, 12.0), (9.25, 18.9), (4.95, 28.4), (3.3, 30.3), (1.35, 35.9)]
POM = [(11.65, 12.3), (12.2, 12.15), (13.4, 11.6), (14.35, 10.7), (14.9, 9.5), (15.05, 8.2), (14.85, 6.7), (14.05, 5.22)]
DE = [(9.3, 5.0), (14.05, 5.2)]+POM[::-1][1:]+[(11.66, 16.4), (11.3, 17.05), (9.35, 18.9), (8.45, 21.7), (3.9, 30.35), (1.72, 36.5)]
CTZ = 32.42


def second(out):
    B = P('Flag_Deck'); out.append(B); B.crease = 26; B.prism(both(HW), S-.01, D2-.1, 'grey', bottom=False, top=False); deck_(B, both(DE), D2, .13, 'deck')
    for s in S_:
        cloth(B, side([(11.5, 12.2), (11.62, 16.4), (11.28, 17.03), (9.33, 18.88), (8.43, 21.7), (3.88, 30.33), (1.7, 36.48)], s), D2-.06, lambda x, z: D2+(1.05 if x > 2 else 1.02)+.1*max(0, (z-30)/6))
        for t in (.2, .5, .8): x, z = lerp(1.7, 3.88, t), lerp(36.48, 30.33, t); B.push(T(s*(x-.1), D2-.1, z) @ RY(s*(pi/2-.33))); B.side([(-.5, 0), (.1, 0), (-.5, -.55)], .05, 0, mat='grey'); B.pop()
        # the pom-pom's platform: a shallow bowl beyond her wall, its rim a hand higher than a man's belt
        plate_(B, side(POM, s), D2-.1, D2+.93); R = POM+[(9.6, 5.3), (9.6, 12.2)]; c = (12.0, 8.7)
        B.loft([[(s*(c[0]+(x-c[0])*k), v, c[1]+(z-c[1])*k) for x, z in R] for v, k in ((D2-.1, .985), (D2-.38, .9), (D2-.62, .66))], 'grey'); B.lathe([(2.35, -.01), (2.35, .03), (0, .03)], s*12.0, D2, 8.7, 'y', 44, 'grey')
        B.lathe([(1.9, -.01), (1.9, .05), (0, .05)], s*8.75, D2, 16.9, 'y', 40, 'grey')
        # floats on her walls: one laid, one stood on end, one under the pom-poms, one abaft it
        float_(B, onw(HW[3], HW[2], .27, 12.85, s), 3.6, 1.95); float_(B, onw(HW[3], HW[2], .84, 12.7, s), 1.75, 3.0, False); float_(B, onw(HW[1], HW[0], .05, 11.5, s), 3.2, 1.95); float_(B, onw(HW[1], HW[0], .76, 11.25, s), 1.55, 1.8)
        eyes(B, HW[2], HW[3], 11.9, (.26, .5, .74)) if s > 0 else None
        for z, y in ((27.0, 13.1), (24.2, 13.1)): B.cyl(.17, 2.4, s*(lerp(8.43, 3.88, (z-21.7)/8.63)+.2), y+.9, z, 'y', 14, .02, 'grey')                 # two booms' heads hung through the canvas
        cloth(B, side([(5.0, 5.05), (9.0, 5.05)], s), D2, D2+.9) if False else rail_(B, side([(4.4, 5.1), (9.2, 5.1)], s), D2)
        for x, z, r, h in ((6.9, 12.6, .3, .9), (10.7, 13.2, .26, .8), (6.3, 24.9, .3, .8), (4.6, 9.4, .26, .8)): vent_(B, s*x, D2, z, r, h)
        box_(B, s*13.3, D2, 6.1, .8, .9, .5); box_(B, s*10.7, D2, 10.9, .8, .9, .5); bags(B, s*3.05, D2, 23.4, 3, s*pi/2); rod_(B, s*9.8, D2, 14.0, s*1.3, 1.1, 1.8) if False else None
        steps(B, (s*9.9, S, 9.0), (s*9.9, S, 9.0), .6) if False else None
        # on her D deck abreast the trunk: a sounding machine, a boat's derrick post
        lamp(B, s*6.6, D2, 21.6, s*1.2)


# ---- her conning tower: an oval with a fat rounded lip, the revolving hood on it with its long finder and two radar screens ------------------------------------------------------------
def conning(out):
    B = P('Conning_Tower'); out.append(B); B.crease = 30
    stack(B, [(S-.02, 1.62, 2.95, 0), (D2-.1, 1.62, 2.95, 0), (D2, 1.68, 3.02, 0), (15.3, 1.68, 3.02, 0), (15.34, 1.8, 3.12, 0), (15.5, 1.9, 3.22, 0), (15.75, 1.94, 3.26, 0), (15.98, 1.86, 3.18, 0), (16.1, 1.66, 2.98, 0), (16.13, 1.45, 2.75, 0)], CTZ, n=72, sq=.1)
    for s in S_:
        for a, w in ((.35, .9), (1.0, .55), (1.75, .8)):                                     # the plates let into its wall
            V = [(s*1.72*math.sin(t), v, CTZ+3.06*math.cos(t)) for v in (D2+.05, 15.3) for t in (a-w/6, a+w/6)]; B.tube([V[0], V[2], V[3], V[1]], .03, 5, 'grey')
        a = 2.45; x, z = s*1.7*math.sin(a), CTZ+3.0*math.cos(a); B.push(T(x, D2, z) @ RY(s*a)); B.box(.95, 1.75, .5, 0, .9, .15, .05, 'grey'); B.pop()
    with B.at(T(0, 0, 31.2) @ RY(.12)):
        B.lathe([(1.5, 16.08), (1.5, 16.3), (0, 16.3)], 0, 0, .1, 'y', 56, 'dark')
        H = [(16.28, 1.5, 1.62, .12), (16.6, 1.62, 1.74, .12), (16.85, 1.62, 1.74, .11), (17.4, 1.48, 1.54, .04), (17.95, 1.3, 1.32, -.06), (18.3, 1.14, 1.15, -.12), (18.55, .9, .9, -.15), (18.7, .6, .6, -.16), (18.74, .25, .25, -.16)]; B.loft([[(x, y, z) for x, z in oval_(a, b, c, .12, 48)] for y, a, b, c in H], 'grey'); hoop_2(B, 1.64, 1.76, .12, 16.6)
        for s in S_:                                                                          # a sight in a stub each side of the hood
            B.lathe([(.5, .9), (.5, 2.1), (.44, 2.35), (.44, 2.45), (0, 2.45)], 0, 17.95, -.95, 'x' if s > 0 else '-x', 26, 'grey'); B.port(s*2.0, 17.95, -.44, 'z+', .14)
        y, z = 19.1, -1.15                                                                  # the finder: a box across the hood, arms that spread into flat square ends
        B.box(3.3, 1.05, 1.15, 0, y, z, .07, 'grey'); B.box(.7, .1, .5, -.8, y+.56, z+.3, .02, 'grey'); [B.cube(1.9, .03, .03, .1, y+v, z+.59, 'dark') for v in (-.18, .2)]
        for s in S_:
            B.loft([[(s*x, y+v, z+w) for v, w in ((-h, -d), (-h, d), (h, d), (h, -d))] for x, h, d in ((1.6, .4, .42), (3.3, .3, .42), (3.6, .32, .78), (4.5, .28, .82))], 'grey'); B.lathe([(.2, 1.6), (.2, 3.35), (.27, 3.41), (.27, 4.55), (0, 4.55)], 0, y-.02, z+.42, 'x' if s > 0 else '-x', 20, 'grey')
            B.cyl(.17, .05, s*4.05, y-.02, z+.7, 'z', 16, .01, 'glass'); [B.rod((s*2.2, 18.05, -.95+e), (s*3.55, y-.3, z+e), .045, 6, 'grey') for e in (-.2, .2)]; B.tube([(s*4.2, y-.3, z+.4), (s*4.0, y-.85, z+.4), (s*2.3, 17.75, -.7)], .025, 5, 'rail')
            [B.rod((s*a, y+.5, z+.2), (s*b, 20.3, z+.05), .05, 6, 'grey') for a, b in ((.4, .2), (.4, .9), (1.4, 1.1), (1.4, 1.7))]
        def screen(y, z, half, h, c=0.0):
            "a radar screen: a shallow trough of dark slats in two lengths"
            B.loft([[(x, y+v, z+w) for v, w in ((-h/2, .22), (-h/2, .28), (0, .06), (h/2, .28), (h/2, .22), (0, -.02))] for x in (c-half, c+half)], 'grey')
            n = int(half*2/.24)
            for i in range(n+1): x = c+lerp(-half+.05, half-.05, i/n); B.tube([(x, y-h/2, z+.27), (x, y, z+.09), (x, y+h/2, z+.27)], .022, 4, 'grey')
            for x in (c-half, c, c+half): B.box(.07, h+.08, .42, x, y, z+.12, .01, 'grey')
        screen(20.6, z+.1, 2.45, .82, .28); screen(17.5, 2.0, 1.65, .74, -.05); [B.rod((s*a, v, .9), (s*a, 17.5, 2.05), .045, 6, 'grey') for s in S_ for a, v in ((.5, 17.5), (.8, 16.9))]
def hoop_2(p, a, b, z, y): p.tube([(x, y, c) for x, c in oval_(a, b, z, .12, 48)], .035, 5, 'grey', closed=True)


# ---- her bridge: the house at its foot, the signal deck in canvas, the trunk of her tower, the wedge of the compass platform ----------------------------------------------------------------
HF = [(2.55, 15.9), (2.55, 24.9), (2.4, 25.2), (1.2, 27.12)]
SGD = [(5.7, 11.6), (5.3, 15.9), (6.3, 17.0), (6.95, 19.4), (6.97, 21.12), (5.35, 21.2), (1.3, 27.1)]
TR = [(2.5, 15.9), (3.05, 17.6), (3.05, 23.3), (2.63, 24.04), (2.03, 24.93), (1.35, 25.5), (.8, 25.76), (.3, 25.84)]


def bridge(out):
    B = P('Bridge'); out.append(B); B.crease = 22
    B.prism(both(HF), D2-.01, SG-.1, 'grey', bottom=False, top=False); deck_(B, both(SGD), SG, .12, 'deck')
    eyes(B, HF[2], HF[3], 15.65, (.25, .75)); [eye(B, s*2.56, 15.65, z, s*pi/2, .17) for s in S_ for z in (23.1, 20.4)]; B.port(0, 15.65, 27.12, 'z+', .17)
    B.prism(both([(1.9, 12.9), (3.4, 15.9)]), D2-.01, SG-.1, 'grey', bottom=False, top=False) if False else None
    for s in S_:
        cloth(B, side(SGD[1:2]+[(5.42, 16.6)], s), SG-.02, SG+1.1) if False else None
        cloth(B, side([(5.35, 21.2), (1.3, 27.1)], s), SG-.03, SG+1.08); cloth(B, side([(5.35, 21.2), (6.97, 21.12)], s), SG-.03, SG+1.08); B.wall([(x*s, 27.12) for x in (0, 1.3)], SG-.03, SG+1.08, .07, 'canvas'); B.tube([(0, SG+1.08, 27.12), (s*1.3, SG+1.08, 27.12)], .06, 7, 'canvas')
        B.box(.5, 1.15, 1.15, s*7.0, SG+.55, 20.5, .04, 'red' if s > 0 else 'dark'); B.cube(.05, .8, .5, s*7.26, SG+.55, 20.5, 'black')
        cloth(B, side([(6.9, 19.9), (6.88, 19.35), (6.28, 16.96)], s), SG-.02, 19.37); cloth(B, side([(5.62, 11.57), (5.3, 15.85)], s), SG-.06, 17.84); cloth(B, side([(6.28, 16.9), (5.3, 15.9)], s), SG-.02, SG+1.1)
        post(B, s*3.63, 23.5, D2, SG-.1, .07); B.lathe([(.26, 0), (.1, .22), (0, .22)], s*3.63, D2, 23.5, 'y', 12, 'grey')
        for x, z in ((6.5, 20.4), (5.9, 17.2), (5.2, 12.4)): post(B, s*x, z, D2, SG-.1, .09)
        # the higher platform in canvas abreast the trunk with its small finder, the searchlight's bowl before it
        q = [(3.0, 21.25), (4.34, 21.19), (7.02, 21.14), (7.01, 19.43), (3.0, 19.2)]; o = side(q, s); B.prism(o, 18.96, 19.06, 'deck'); cloth(B, side(q[1:], s), 18.96, 20.0); rod_(B, s*6.0, 19.06, 20.3, s*.5)
        for x, z in ((6.6, 20.8), (6.6, 19.7)): post(B, s*x, z, SG, 18.96, .07)
        x, z = s*4.1, 22.2; B.lathe([(0, 18.35), (.8, 18.42), (1.28, 18.75), (1.42, 19.38), (1.47, 19.4), (1.4, 19.44), (1.32, 19.38), (1.22, 18.86), (0, 18.84)], x, 0, z, 'y', 44, 'grey'); solid(B, [(s*3.0, 18.5, 23.1), (s*3.0, 18.5, 21.4), (s*3.0, 17.3, 22.9), (s*3.0, 17.3, 21.6), (s*4.3, 18.45, 23.1), (s*4.3, 18.45, 21.3)], [(0, 1, 5, 4), (2, 3, 1, 0), (2, 0, 4), (3, 5, 1), (2, 4, 5, 3)]); B.tube([(s*(4.1+1.44*math.cos(t)), 19.9, 22.2+1.44*math.sin(t)) for t in [lerp(-1.2, 1.9, i/16) for i in range(17)]], .025, 5, 'rail')
        ladder(B, s*2.62, D2+.3, SG, 18.0, 'x+' if s > 0 else 'x-')
        flag = [(3.4, 17.6), (4.7, 17.6)]; B.box(1.5, 1.2, .5, s*4.3, SG+.62, 16.9, .04, 'grey'); [B.cube(.2, .2, .03, s*(3.75+.28*i), SG+.35+.28*j, 16.63, 'dark') for i in range(5) for j in range(3)]
        vent_(B, s*3.1, SG, 23.2, .3, .9); lamp(B, s*5.9, SG, 18.4, s*1.5)
    # the trunk of her tower, rounded before, scuttles in two heights
    B.prism(both(TR), SG-.01, 21.2, 'grey', bottom=False, top=True)
    for s in S_: eye(B, s*1.5, 18.35, 25.62, s*.55, .17); eye(B, s*2.6, 18.5, 24.28, s*1.0, .17); eye(B, s*3.06, 18.4, 18.9, s*pi/2, .17)
    compass(B)


def compass(B):
    "a narrow flat front, long oblique sides, glass all round over a wind deflector; undercut below to her trunk; railed roof and two wings abaft"
    F_, G_ = (.61, 27.39), (2.89, 23.5); H_ = (1.58, 22.64)
    K = [(.61, 27.39), (2.89, 23.5), (3.1, 23.35)]                                          # its wall
    SK = [((.61, 23.1, 27.39), (.5, 21.7, 27.3)), ((1.75, 23.1, 25.45), (1.82, 21.37, 25.47)), ((2.89, 23.1, 23.5), (3.14, 21.05, 23.63)), ((3.05, 23.06, 23.05), (3.22, 21.07, 23.05)), ((3.32, 22.6, 22.38), (3.3, 21.1, 22.38))]
    for s in S_:
        a = [(s*x, y, z) for (x, y, z), _ in SK]; b = [(s*x, y, z) for _, (x, y, z) in SK]; n = len(a); f = [(i, i+1, n+i+1, n+i) for i in range(n-1)]; B.add(b+a, [q if s < 0 else q[::-1] for q in f], 'grey'); B.add([(x*.985, y, 22+(z-22)*.985) for x, y, z in b+a], [q[::-1] if s < 0 else q for q in f], 'grey')
        # the facets under it: one that faces ahead, the long pale one that runs in to her trunk, the one that faces aft
        b_, c_, e_, g_ = (s*2.03, 20.03, 24.93), (s*2.63, 20.03, 24.04), (s*.3, 19.98, 25.84), (s*3.05, 20.03, 22.9); V = [b[0], b[1], b[2], b[3], b_, c_, e_, g_, (s*1.35, 20.0, 25.5), (s*3.05, 21.08, 22.4), b[4]]
        for q in ((0, 1, 4), (1, 2, 5), (1, 5, 4), (0, 4, 8), (0, 8, 6), (2, 7, 5), (2, 3, 7), (3, 9, 7), (3, 10, 9)): B.add([V[i] for i in q], [(0, 1, 2), (2, 1, 0)], 'grey')
    B.add([(-.5, 21.7, 27.3), (.5, 21.7, 27.3), (.3, 19.98, 25.84), (-.3, 19.98, 25.84)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey'); B.add([(-.61, 23.1, 27.39), (.61, 23.1, 27.39), (.5, 21.7, 27.3), (-.5, 21.7, 27.3)], [(0, 1, 2, 3), (3, 2, 1, 0)], 'grey'); B.prism(both([(2.9, 22.5), (2.75, 23.3), (.35, 27.0)]), 22.0, 22.05, 'wood')
    # the deflector: a lip carried out round the front on brackets, hollow under the sill
    f = lambda o, k: [(.61+o*.26, 27.39+o), (2.89+o*.87, 23.5+o*.5), (2.89+o*.87, 23.15)]
    for s in S_:
        a, b, c = side(f(0, 0), s), side(f(.28, 0), s), side(f(.42, 0), s); V = at_(a, 23.05)+at_(c, 23.22)+at_(b, 23.6)+at_(a, 23.62); n = 3; B.add(V, [q if s > 0 else q[::-1] for j in range(3) for i in range(n-1) for q in ((j*n+i, j*n+i+1, j*n+n+i+1, j*n+n+i),)], 'grey'); B.add(V, [q[::-1] if s > 0 else q for j in range(3) for i in range(n-1) for q in ((j*n+i, j*n+i+1, j*n+n+i+1, j*n+n+i),)], 'grey')
        B.tube(at_(c, 23.22), .035, 6, 'grey'); B.tube(at_(b, 23.6), .03, 6, 'grey'); B.cube(.06, .5, .45, s*2.95, 23.36, 23.15, 'grey')
        for t in (.03, .3, .6, .93): x, z = lerp(.61, 2.89, t), lerp(27.39, 23.5, t); B.push(T(s*x, 23.15, z) @ RY(s*math.atan2(3.89, 2.28))); B.side([(0, .02), (.38, .08), (0, -.55)], .05, 0, mat='grey'); B.pop()
        B.add([(s*.61, 23.62, 27.39), (s*.87, 23.22, 27.81), (s*.61, 23.05, 27.39)], [(0, 1, 2), (2, 1, 0)], 'grey')
    w0, w1 = side(f(0, 0), 1)[0], f(.42, 0)[0]; V = [(-.61, 23.05, 27.39), (.61, 23.05, 27.39), (w1[0], 23.22, w1[1]), (-w1[0], 23.22, w1[1]), (.683, 23.6, 27.67), (-.683, 23.6, 27.67), (.61, 23.62, 27.39), (-.61, 23.62, 27.39)]; B.add(V, [(0, 1, 2, 3), (3, 2, 4, 5), (5, 4, 6, 7)], 'grey'); B.add(V, [(3, 2, 1, 0), (5, 4, 2, 3), (7, 6, 4, 5)], 'grey'); B.tube([V[3], V[2]], .035, 6, 'grey'); B.tube([V[5], V[4]], .03, 6, 'grey')
    # its glass between slim posts: three before, six a side, one that looks aft
    y0, y1 = 23.62, 24.22
    def glazing(a, b, n, s, i0, i1=None):
        dx, dz = b[0]-a[0], b[1]-a[1]; V = [(s*a[0], y0, a[1]), (s*b[0], y0, b[1]), (s*b[0], y1, b[1]), (s*a[0], y1, a[1])]; B.add([(x*.992, y, 22+(z-22)*.996) for x, y, z in V]*2, [(0, 1, 2, 3), (7, 6, 5, 4)], 'glass')
        for i in range(i0, n+1 if i1 is None else i1): x, z = lerp(a[0], b[0], i/n), lerp(a[1], b[1], i/n); B.beam((s*x, y0-.02, z), (s*x, y1+.02, z), .07, .07, 'grey')
        [B.beam((s*a[0], y, a[1]), (s*b[0], y, b[1]), .08, .07, 'grey') for y in (y0, y1)]
    for s in S_: glazing(F_, G_, 6, s, 0); glazing(G_, (1.75, 22.66), 1, s, 1)
    glazing((.61, 27.39), (-.61, 27.39), 3, 1, 1, 3)
    # its roof, a low hip
    R = [(.66, 24.25, 27.48), (3.0, 24.25, 23.52), (1.55, 24.36, 22.5)]; r = [(.2, 24.47, 26.2), (.75, 24.56, 23.4), (.75, 24.55, 22.5)]
    for s in S_: a = [(s*x, y, z) for x, y, z in R]; b = [(s*x, y, z) for x, y, z in r]; solid(B, a+b+[(s*.66, 24.15, 27.48), (s*3.0, 24.15, 23.52), (s*1.7, 24.3, 22.5)], [(0, 1, 4, 3), (1, 2, 5, 4), (0, 1, 7, 6), (1, 2, 8, 7)]); B.tube([a[0], a[1], a[2]], .04, 6, 'grey')
    a, b = R[0], r[0]; B.add([(-a[0], a[1], a[2]), a, b, (-b[0], b[1], b[2])], [(0, 1, 2, 3)], 'grey'); B.add([(-a[0], 24.15, a[2]), (a[0], 24.15, a[2]), a, (-a[0], a[1], a[2])], [(0, 1, 2, 3)], 'grey'); B.add([(x, y, z) for x, y, z in r]+[(-x, y, z) for x, y, z in r[::-1]], [(0, 1, 2, 3, 4, 5)], 'grey')
    # the chart house abaft it under a dark railed deck, drawn in to a hanging lobe at its after corners
    CH = [(3.0, 15.35), (3.05, 16.75), (1.85, 17.5), (1.85, 22.7)]; B.prism(both(CH), 21.9, 23.52, 'grey', bottom=False, top=False); deck_(B, both([(x+.06, z) for x, z in CH]), 23.64, .13, 'deck'); [rail_(B, side([(.3, 15.45), (2.95, 15.45), (3.0, 16.72), (1.8, 17.48), (1.78, 22.4)], s), 23.64, 1.0, 1.2) for s in S_]; B.box(.8, .5, .8, .75, 23.9, 18.4, .04, 'grey')
    for s in S_:
        # the wing: a deep bulwark that swells out abaft the glass, a flat floor under it, its after end rounded up in the lobe
        W = [(3.32, 22.38), (4.1, 21.75), (4.84, 20.94), (5.3, 19.9), (5.66, 18.3), (5.85, 17.23), (5.55, 16.35), (4.8, 15.9), (3.1, 15.6)]; top = lambda x, z: table([(15.6, 23.0), (17.2, 22.8), (21, 22.63), (22.5, 22.6)])(z)
        o = side(W, s); c = (4.0, 19.0); n = len(o); lo = [(s*(x-(.14 if x > 3.4 else 0)), 21.1, z) for x, z in W]; up = [(x, top(x, z), z) for x, z in o]
        B.add(lo+up, [(i, i+1, n+i+1, n+i) if s < 0 else (i, n+i, n+i+1, i+1) for i in range(n-1)], 'grey'); q = [(s*(x-.07), z) for x, z in W]; B.add(lo+up, [(i, n+i, n+i+1, i+1) if s < 0 else (i, i+1, n+i+1, n+i) for i in range(n-1)], 'grey'); B.tube(up, .05, 6, 'grey'); B.tube(lo, .05, 6, 'grey')
        B.add([(s*1.8, 21.1, 22.4)]+lo+[(s*1.8, 21.1, 15.6)], [tuple(range(n+2)) if s < 0 else tuple(range(n+2))[::-1]], 'grey'); B.add([(s*1.8, 21.96, 22.6)]+[(x*.985, 21.96, z) for x, z in o[1:]]+[(s*1.8, 21.96, 15.6)], [tuple(range(n+1))[::-1] if s < 0 else tuple(range(n+1))], 'deck')
        rod_(B, s*3.95, 21.98, 18.55, s*.55, 1.48); [(B.box(.5, .55, .4, s*x, 22.3, z, .05, 'grey'), B.box(.24, .26, .3, s*x, 22.7, z, .03, 'grey')) for x, z in ((4.5, 20.3), (5.0, 17.9), (4.6, 16.7))]; B.push(T(s*3.02, 23.12, 24.0) @ RY(-s*.53)); B.box(.42, .58, .8, 0, 0, 0, .1, 'grey'); B.lathe([(0, -.42), (.28, -.4), (.3, -.34), (.3, .3), (0, .3)], .04, .26, -.95, 'z', 22, 'grey'); B.tube([(.04, .26, -1.3), (-.1, .1, -1.6), (-.25, -.4, -1.7)], .22, 14, 'grey'); B.pop()
        B.box(.55, .42, .3, s*3.02, 23.0, 21.3, .05, 'blue') if False else None; eye(B, s*1.87, 23.0, 21.6, s*pi/2, .16); ladder(B, s*1.9, 22.1, 23.6, 19.6, 'x+' if s > 0 else 'x-')
        B.loft([[(s*(4.1+(x-4.1)*k), y, 16.5+(z-16.5)*k) for x, z in ((5.8, 17.3), (5.5, 16.3), (4.8, 15.85), (3.2, 15.6), (2.6, 16.4), (3.2, 17.6), (4.8, 18.0))] for y, k in ((20.25, .35), (20.5, .62), (21.1, 1.0))], 'grey')
        steps(B, (s*4.0, D2+.05, 15.5), (s*4.0, 18.9, 18.5), .7) if False else None
        # the ladder up the side of her legs, the lookout's stand on it
        x, z = 1.75, 21.3
    B.prism(both([(1.0, 15.6), (2.2, 15.9), (2.2, 16.0)]), 21.1, 21.95, 'grey', bottom=True) if False else None


# ---- her foremast: a fluted trunk with two raked legs, two round tops, the spotting top ---------------------------------------------------------------------------------------------------
FM = 22.3
def leg(s, y): t = (30.3-y)/8.3; return (s*lerp(.55, 2.34, t), y, lerp(22.2, 20.98, t))


def foremast(out):
    M = P('Foremast'); out.append(M); M.crease = 24
    for y0, y1, za in ((23.6, 30.0, 22.62), (29.9, 34.2, 21.55)):
        M.prism(both([(.56, za), (.56, 23.0), (.46, 23.12)]), y0, y1, 'grey')
        for s in S_: [M.tube([(s*.58, y0+.4, z), (s*.58, y1-.1, z)], .05, 7, 'grey') for z in ([22.74, 22.9] if za > 22 else [21.7, 22.0, 22.7])]
    for x in (-.4, -.2, .2, .4): M.tube([(x, 24.6, 22.6), (x, 30.0, 22.6)], .045, 6, 'grey')
    for s in S_: M.tube([leg(s, 23.55), leg(s, 30.9)], .33, 22, 'grey'); M.lathe([(.5, 0), (.5, .07), (.36, .12), (0, .12)], leg(s, 23.64)[0], 23.64, leg(s, 23.64)[2], 'y', 20, 'grey')
    M.rungs(0, 24.6, 30.0, 22.55, 'z-', .42, .33, .12)
    def bowl(y0, y1, c0, r0, c1, r1, corner0, corner1, zc, keel):
        "a round-fronted top: floor, bulwark that flares from foot to lip, the keel under it that runs in to her trunk"
        n = 24; a = [(r0*math.sin(t), c0+r0*math.cos(t)) for t in [lerp(pi/2, 0, i/n) for i in range(n+1)]]; b = [(r1*math.sin(t), c1+r1*math.cos(t)) for t in [lerp(pi/2, 0, i/n) for i in range(n+1)]]; a, b = mirror([corner0]+a), mirror([corner1]+b); m = len(a)
        V = at_(a, y0)+at_(b, y1); f = [(i, (i+1) % m, m+(i+1) % m, m+i) for i in range(m)]; M.add(V, f, 'grey'); M.add(V, [g[::-1] for g in f], 'grey'); M.tube(at_(b, y1), .07, 8, 'grey', closed=True); M.tube(at_(a, y0), .05, 6, 'grey', closed=True); M.prism(a, y0, y0+.06, 'deck')
        m2 = lambda k, y, z0: [(x*k if abs(x)*k > .5 else x, y(z), z0+(z-z0)*k) for x, z in a]
        if keel: solid(M, [(q*.5, y0+.01, 26.0) for q in (-1, 1)]+[(q*.5, y0-1.2, 23.1) for q in (-1, 1)]+[(q*.5, y0+.01, 22.7) for q in (-1, 1)], [(0, 1, 3, 2), (0, 2, 4), (1, 3, 5)]); [M.rod((q*1.35, y0-.02, 24.9), (q*.5, y0-.55, 23.6), .05, 6, 'grey') for q in S_]
        else:
            o = [(max(-.56, min(.56, x*.6)), y0-.35-.9*max(0, min(1, (z-21.9)/3.0)), max(21.55, min(23.1, zc+(z-zc)*.35))) for x, z in a]; M.loft([[(x, y0+.01, z) for x, z in a], o], 'grey')
    bowl(30.96, 32.05, 25.0, 1.7, 25.0, 1.78, (1.62, 21.95), (1.74, 21.88), 23.0, False); bowl(28.0, 29.3, 24.74, 1.81, 24.9, 2.23, (1.29, 22.24), (1.5, 21.9), 23.0, True)
    for y in (30.96, 28.0):                                                                     # the small finder in its hood on each
        t = y+1.35; M.lathe([(.95, y+.05), (.95, t+.02), (0, t+.02)], 0, 0, 24.95, 'y', 36, 'grey'); o = [(x, z) for x, z in oval_(.95, .88, 25.02, .3, 36)]
        M.loft([[(x*k, t+v, 25.0+(z-25.0)*k) for x, z in o] for v, k in ((0, 1.0), (.62, 1.0), (.74, .93), (.8, .7))], 'grey'); M.box(1.3, .5, .1, 0, t+.34, 25.9, .03, 'dark'); M.cube(1.5, .05, .5, 0, t+.04, 26.0, 'grey'); [M.box(.07, .62, .24, s*.68, t+.33, 25.86, .01, 'grey') for s in S_]
    M.box(.5, .46, .5, 0, 32.1, 27.15, .06, 'grey'); [M.beam((q*.18, 31.5, 26.75), (q*.18, 31.86, 27.15), .05, .05, 'grey') for q in S_]
    M.box(.7, .05, .7, 0, 31.02, 27.0, .01, 'grey'); M.lathe([(.2, 31.04), (.2, 31.1), (.16, 31.12), (.16, 31.46), (.22, 31.48), (.22, 31.56), (0, 31.6)], 0, 0, 27.15, 'y', 18, 'lit')
    # her spotting top: the lower body cut square, a ledge, a row of small square windows, the blind upper box that leans out a little
    LB = [(1.0, 19.95), (1.82, 20.85), (1.79, 25.48)]; LT = [(1.05, 19.9), (1.86, 20.79), (1.86, 25.57)]; U0 = [(1.05, 19.98), (2.0, 20.75), (2.02, 25.66)]; U1 = [(1.05, 19.9), (1.99, 20.6), (2.06, 25.7)]
    M.loft([[(x, 34.06, z) for x, z in both(LB)], [(x, 34.98, z) for x, z in both(LT)]], 'grey'); M.prism(both([(x+.1, z+(.1 if z > 23 else -.1)) for x, z in LT]), 34.98, 35.06, 'grey')
    o = both([(.95, 20.3), (1.72, 21.0), (1.7, 25.2)]); M.loft([[(x, 34.07, z) for x, z in o], [(max(-.56, min(.56, x*.5)), 33.7-.85*max(0, min(1, (z-21)/3.0)), max(21.55, min(23.1, 23+(z-23)*.4))) for x, z in o]], 'grey')
    wn = [(x*.9, 23+(z-23)*.95) for x, z in LT]; M.prism(both(wn), 35.05, 35.95, 'glass', bottom=False, top=False)
    def posts(a, b, n, m=True):
        for i in range(0 if m else 1, n+1 if m else n):
            for s in (S_ if m else (1,)): x, z = lerp(a[0], b[0], i/n), lerp(a[1], b[1], i/n); M.beam((s*x, 35.05, z), (s*x, 35.95, z), .09, .09, 'grey')
    a, b, c = LT; k = lambda p: (p[0]*.93, 23+(p[1]-23)*.965); posts(k(b), k(c), 10); posts(k(c), (-k(c)[0], k(c)[1]), 8, False); posts(k(a), lerp2(k(a), k(b), .5), 1); [M.tube(at_(both([k(a), k(b), k(c)]), y), .045, 6, 'grey', closed=True) for y in (35.55,)]; M.prism(both([k(a), k(b), k(c)]), 35.55, 35.96, 'grey', bottom=False, top=False)
    M.loft([[(x, 35.92, z) for x, z in both(U0)], [(x, 37.36, z) for x, z in both(U1)]], 'grey'); M.tube([(x, 37.36, z) for x, z in both(U1)], .05, 6, 'grey', closed=True); M.prism(both([(x*.97, 23+(z-23)*.97) for x, z in U1]), 37.3, 37.4, 'deck')
    # the director on its roof: a flat front with two eyes, a round back; its pipe abaft it
    M.lathe([(.62, 37.38), (.62, 37.62), (0, 37.62)], 0, 0, 23.4, 'y', 30, 'grey')
    def dirc(w, a, r, zc): return [(-w, a), (-w-.06, zc+.7)]+[(-r*math.cos(t), zc-r*1.0*math.sin(t)) for t in [pi*i/18 for i in range(19)]]+[(w+.06, zc+.7), (w, a)]
    M.loft([[(x, y, z) for x, z in dirc(.76, 24.8, .98, 22.85)] for y in (37.6, 38.74)], 'grey'); M.loft([[(x, y, z) for x, z in dirc(.88, 24.97, 1.16, 22.8)] for y in (38.74, 38.84)], 'grey')
    M.box(.16, .5, .06, 0, 38.35, 24.81, .01, 'black'); M.lathe([(.28, -.16), (.3, -.05), (.3, .1), (.2, .2), (0, .22)], 0, 37.95, 24.85, 'y', 20, 'grey'); M.tube([(.2, 38.84, 23.4), (.2, 39.05, 23.3), (.2, 39.2, 23.0), (.2, 39.22, 22.8)], .1, 10, 'grey')
    for s in S_: M.lathe([(.2, .8), (.24, .95), (.2, 1.15), (.13, 1.25), (.13, 2.1), (.17, 2.14), (.17, 2.48), (0, 2.5)], 0, 38.28, 24.0, 'x' if s > 0 else '-x', 20, 'dark'); [M.tube([(s*1.02, y, 23.6), (s*1.08, y, 22.9), (s*.95, y, 22.3)], .025, 5, 'grey') for y in (37.95, 38.35)]
    M.lathe([(.36, 37.35), (.36, 38.42), (.3, 38.42), (.3, 37.9), (0, 37.9)], 0, 0, 20.68, 'y', 28, 'grey'); M.tube([(-.4, 37.35, 20.95), (-.4, 38.1, 20.95)], .07, 8, 'grey')
    for s in S_:                                                                                # lookouts' glasses on brackets round the rail, two trunks up her after side
        for x, z in ((1.45, 24.9), (1.45, 23.6), (1.45, 22.2)): M.tube([(s*x, 37.35, z), (s*x, 37.62, z)], .07, 8, 'grey'); M.box(.34, .13, .22, s*x, 37.7, z, .03, 'dark')
        M.tube([(s*.28, 34.3, 19.95), (s*.28, 36.1, 19.9)], .12, 10, 'grey'); M.lathe([(0, 36.75), (.2, 36.85), (.26, 37.25), (.2, 37.3), (0, 37.3)], s*2.12, 0, 21.4, 'y', 18, 'grey')
    # her yards: two swept back from under her top, two long ones from the upper bowl, a short spar before her
    for s in S_:
        r = table([(0, .13), (1, .06)]); a, b = Vector((s*.55, 33.76, 22.0)), Vector((s*8.2, 33.9, 19.56)); M.tube([tuple(a+(b-a)*t) for t in (0, .25, .5, .75, 1)], .085, 10, 'grey'); M.tube([(s*.6, 33.0, 21.9), tuple(a+(b-a)*.62)], .05, 8, 'grey'); M.tube([(s*.6, 33.8, 20.6), tuple(a+(b-a)*.55)], .07, 8, 'grey'); M.tube([(s*.58, 32.4, 22.6), tuple(a+(b-a)*.62)], .05, 8, 'grey'); M.beam((s*2.4, 33.7, 21.42), (s*2.4, 34.3, 21.42), .06, .06, 'grey')
        x, y, z = tuple(a+(b-a)*.605); M.tube([(x, y-1.5, z), (x, y+1.5, z)], .045, 8, 'grey'); [M.box(.1, .26, .12, x+.08, y+e, z, .02, 'grey') for e in (-1.5, 1.5)]; M.lathe([(.05, -.2), (.16, 0), (.05, .2)], x, y, z, 'y', 12, 'grey'); M.rod((s*8.0, 33.9, 19.6), (s*8.0, 34.25, 19.6), .03, 5, 'grey')
        c, d = Vector((s*1.72, 31.05, 21.9)), Vector((s*9.97, 31.0, 15.96)); M.tube([tuple(c+(d-c)*t) for t in (0, .5, 1)], .1, 12, 'grey'); M.rod(tuple(c+(d-c)*.63), tuple(c+(d-c)*.63+Vector((0, .3, 0))), .03, 5, 'grey')
        for t in (.38, .48, .58, .68, .78, .88, .97):                                                # her signal halyards down to the signal deck
            e = c+(d-c)*t; M.rod(tuple(e), (s*lerp(5.0, 6.2, (t-.38)/.6), SG+1.1, lerp(19.2, 16.6, (t-.38)/.6)), .009, 3, 'rail')
    M.tube([(-.5, 34.15, 25.2), (-.47, 34.4, 28.3)], .09, 10, 'grey'); M.rungs(.46, 24.0, 27.8, 22.6, 'z-', .4, .33, .1)
    for s in S_:                                                                                # a small railed stand abaft each leg, a light on a post by it, rings and a ladder on the leg
        x, y, z = leg(s, 26.42); M.box(.9, .05, 1.0, s*2.15, 26.4, 21.05, .01, 'grey'); M.beam((x, 26.1, z), (s*2.2, 26.38, 21.2), .08, .08, 'grey'); rail_(M, [(s*1.75, 21.5), (s*1.75, 20.6), (s*2.55, 20.6), (s*2.55, 21.5)], 26.42, 1.0, .5); M.tube([(s*2.0, 26.4, 21.45), (s*2.0, 26.9, 21.6), (s*2.0, 28.0, 21.6)], .05, 7, 'grey'); M.cyl(.09, .5, s*2.0, 28.05, 21.6, 'x', 12, .01, 'grey')
        M.push(T(0, 0, 0)); [M.rod((leg(s, y)[0]-.2, y, leg(s, y)[2]-.42), (leg(s, y)[0]+.2, y, leg(s, y)[2]-.42), .018, 4, 'rail') for y in [24.0+.33*i for i in range(19)]]; [M.rod((leg(s, 24.0)[0]+e, 23.8, leg(s, 24.0)[2]-.42), (leg(s, 30.2)[0]+e, 30.2, leg(s, 30.2)[2]-.42), .022, 4, 'rail') for e in (-.2, .2)]; M.pop()


# ---- her funnels, and what stands about them -----------------------------------------------------------------------------------------------------------------------------------------
FU = [(3.21, 3.92, 11.6, D2, 25.06), (2.8, 3.43, -7.4, BD, 23.12)]


def funnels(out):
    B = P('Funnels'); out.append(B); B.crease = 34
    for k, (w, l, zc, y0, top) in enumerate(FU):
        n = 64; O = lambda d, v: [(x, v, z) for x, z in oval_(w+d, l+d, zc, .06, n)]; B.loft([O(.14, y0-.02), O(.14, y0+.35), O(0, y0+.5), O(0, top)], 'grey', caps=False)
        B.loft([O(.0, top-.06), O(.12, top+.02), O(.3, top+.16), O(.42, top+.34), O(.36, top+.46), O(.05, top+.6), O(-.1, top+.62), O(-.16, top+.5), O(-.18, top-.9)], 'dark', caps=False); B.add(O(-.17, top-.85), [tuple(range(n))[::-1]], 'black'); B.add(O(-.17, top-.95), [tuple(range(n))], 'black')
        hoop(B, w+.0, l+.0, zc, top-2.75, .035, .06); hoop(B, w+.0, l+.0, zc, lerp(y0, top, .42), .025, .06)
        for i in range(2, n, 5): q = O(.02, top-.12)[i]; B.box(.12, .16, .12, *q, .02, 'dark')
        # the cage over it: low wire ribs to a ridge, a hoop round them
        for i in range(0, n, 4): q = O(-.08, 0)[i]; e = max(-(l-w*.7), min(l-w*.7, q[2]-zc))*.7; B.tube([(q[0]*(1-t), top+.6+.55*math.sin(t*pi/2), zc+lerp(q[2]-zc, e, t)) for t in [j/5 for j in range(6)]], .022, 4, 'rail')
        for t in (.02, .45): B.tube([(x*(1-t), top+.62+.55*math.sin(t*pi/2), zc+lerp(z-zc, max(-(l-w*.7), min(l-w*.7, z-zc))*.7, t)) for x, _, z in O(-.08, 0)], .022, 4, 'rail', closed=True)
        for s in S_:
            for e in (-1, 1): i = min(range(n), key=lambda i: abs(O(0, 0)[i][2]-(zc+e*l*.55))+(9 if O(0, 0)[i][0]*s < 0 else 0)); q = O(0, top-2.75)[i]; B.rod(q, (s*(w+2.2), y0+.05 if k else SG+.05, q[2]+e*.9), .014, 4, 'rail')
    # the three pipes abaft the fore one, led out to her side at their foot; two up the face of the after one
    for x, r, h in ((-1.2, .2, 24.6), (-.4, .16, 24.8), (.45, .2, 24.35)): z = 11.6-3.92*math.sqrt(1-(x/3.21)**2)-.24; B.tube([(x, BD+.3, z), (x, h-.4, z), (x+.03, h, z-.14)], r, 14, 'grey'); [B.beam((x, v, z), (x, v, z+.3), .08, .08, 'grey') for v in (17.6, 21.2, 23.6)]
    for s in S_: B.tube([(s*.75, 17.5, 7.55), (s*.85, 16.9, 7.35), (s*1.6, 17.0, 7.25), (s*5.4, 17.45, 7.4), (s*5.6, 17.4, 7.5), (s*5.65, 16.4, 7.7)], .17, 12, 'grey')
    for s in S_:
        for z in (-6.2, -7.35): x = s*(2.8*math.sqrt(1-((z+7.4)/3.43)**2)+.2); B.tube([(x, BD+.1, z), (x, 22.55, z)], .21, 16, 'grey'); B.lathe([(.21, 0), (.24, .05), (.24, .4), (.17, .42), (.17, .1), (0, .1)], x, 22.5, z, 'y', 18, 'grey'); [B.beam((x, v, z), (x-s*.3, v, z), .08, .08, 'grey') for v in (16.5, 20)]
    # the house between them, its dark railed roof with eight paravanes in two rows, the bulwarked stand before it
    PH = [(3.3, -.95), (3.3, 6.0), (2.9, 6.55)]; o = both(PH); B.prism(o, BD-.05, 16.5, 'grey', bottom=False, top=False); deck_(B, both([(3.75, -1.05), (3.9, 5.5), (3.5, 6.7)]), 16.6, .12, 'deck')
    for s in S_:
        plate_(B, side([(3.8, 4.9), (3.88, 5.5), (3.48, 6.68), (1.9, 6.7)], s), 16.5, 17.5); [eye(B, s*3.31, 15.5, z, s*pi/2, .18) for z in (3.9, 2.3)]; ladder(B, s*3.32, BD+.2, 16.5, 3.1, 'x+' if s > 0 else 'x-')
        for z in (3.75, 2.42, .95, -.48): pv_(B, .5 if s > 0 else -2.1, 16.6, z, -1)
        solid(B, [(s*4.0, BD-.02, -.96), (s*4.0, BD-.02, -3.1), (0, BD-.02, -3.9), (0, BD-.02, -.96), (s*2.5, 15.7, -.96), (s*2.5, 15.7, -3.1), (0, 15.7, -3.9), (0, 15.7, -.96)], [(0, 1, 5, 4), (4, 5, 6, 7), (1, 2, 6, 5), (0, 3, 7, 4)])                                       # the low trunk that joins it to her after funnel
        B.box(1.1, 1.25, .7, s*4.6, BD+.62, -1.0, .1, 'grey'); [B.tube([(s*(4.1+.12*i), BD+.35+.9*math.sin(t*pi/2), 3.2-5.2*t) for t in [j/8 for j in range(9)]], .035, 5, 'rail') for i in (0, 5)] if False else None
        # the quadruple half-inch gun's round tub on its stalk
        x, z = s*7.3, 8.75; B.lathe([(.62, D2-.01), (.58, 15.6), (1.2, 16.15), (1.3, 16.32), (1.3, 16.4), (2.15, 16.98), (2.15, 17.04), (2.08, 17.04), (1.3, 16.5), (0, 16.5)], x, 0, z, 'y', 48, 'grey'); B.push(T(x, 0, z)); B.rungs(0, D2+.3, 15.8, .56, 'z-', .4, .33, .12); B.pop(); B.tube([(x+2.1*math.cos(t), 17.6, z+2.1*math.sin(t)) for t in [2*pi*i/36 for i in range(36)]], .022, 4, 'rail', closed=True); [B.rod((x+2.1*math.cos(t), 17.0, z+2.1*math.sin(t)), (x+2.1*math.cos(t), 17.62, z+2.1*math.sin(t)), .025, 4, 'rail') for t in [2*pi*i/12 for i in range(12)]]
        # a lobe of the searchlights' bridge, on a round tower and a thin post
        c = (3.95, -4.35); r = 1.9; q = [(.0, -2.9), (2.1, -2.35)]+[(c[0]+r*math.cos(t), c[1]+r*math.sin(t)) for t in [lerp(1.9, -1.6, i/22) for i in range(23)]]+[(2.9, -5.2), (0, -3.9)]; o = side(q, s); B.prism(o, 18.06, 18.16, 'deck'); plate_(B, side(q[:-2], s), 18.06, 18.55); B.loft([[(x*.97, 18.07, z) for x, z in o], [(x*.8+s*.3, 17.8, -4.0+(z+4.0)*.72) for x, z in o]], 'grey')
        B.cyl(1.15, 18.0-BD+.1, s*2.75, (BD+18.0)/2, -4.55, 'y', 40, .02, 'grey'); post(B, s*4.05, -3.55, BD, 18.0, .1); B.tube([(s*(c[0]+1.85*math.cos(t)), 19.1, c[1]+1.85*math.sin(t)) for t in [lerp(1.8, -1.6, i/16) for i in range(17)]], .024, 4, 'rail'); [B.rod((s*(c[0]+1.85*math.cos(t)), 18.5, c[1]+1.85*math.sin(t)), (s*(c[0]+1.85*math.cos(t)), 19.1, c[1]+1.85*math.sin(t)), .025, 4, 'rail') for t in (1.8, 1.1, .4, -.3, -1.0, -1.6)]
    LAMPS[:] = [(3.95, 18.18, -4.35, 1)]


def pv_(p, x, y, z, s):
    "a paravane laid athwart her on a white block, nose up, blue, two bands round it"
    with p.at(T(x, y, z) @ RY(s*pi/2)): p.box(.78, .52, .62, 0, .26, -.78, .05, 'lit'); p.box(.5, .3, .4, 0, .15, .2, .04, 'lit')
    with p.at(T(x, y+.58, z) @ RY(s*pi/2) @ RX(-.2)): p.lathe([(0, 1.0), (.12, .93), (.3, .62), (.41, .2), (.43, -.15), (.4, -.6), (.3, -.95), (0, -1.0)], 0, 0, 0, 'z', 26, 'blue'); [p.ring(.43, .028, 0, 0, e, 'z', 26, 5, 'lit') for e in (.1, -.3)]


# ---- her hangars with the boat deck over them, its guns' lobes -----------------------------------------------------------------------------------------------------------------------
HG = [(11.2, -20.0), (11.2, -2.6), (5.4, -2.6), (5.4, 5.0)]
LOB = [(11.7, 4.3), (11.62, -.8), (12.1, -1.9), (12.85, -2.8), (13.45, -3.95), (13.75, -5.3), (13.72, -6.55)]
RND = [(12.1+1.65*math.cos(t), -17.35+1.65*math.sin(t)) for t in [lerp(1.35, -1.2, i/16) for i in range(17)]]
BK = [(9.4, 5.0), (11.7, 4.9)]+LOB+[(12.75, -6.6), (11.95, -10.55), (11.85, -15.0)]+RND+[(7.1, -19.7), (1.9, -24.85)]


def hangars(out):
    B = P('Hangars'); out.append(B); B.crease = 26; B.prism(both(HG), lambda x, z: MD(x, z)-.06, BD-.1, 'grey', bottom=False, top=False); deck_(B, both(BK), BD, .14, 'deck')
    y = MD(5, -20)-.02
    for s in S_:
        cloth(B, side(LOB, s), BD-.06, lambda x, z: table([(-6.6, 14.62), (-3, 14.72), (0, 15.0), (4.4, 15.22)])(z)); plate_(B, side([(13.7, -6.6), (12.75, -6.75), (12.0, -10.5)], s), BD-.06, BD+.72); cloth(B, side([(11.95, -10.58), (11.85, -14.98)], s), BD-.1, 14.58)
        for i, x in enumerate((-.9, .9)):                                                        # two small floats laid on the sloping plate
            with B.at(T(s*12.3, BD+.5, -8.6) @ RY(s*(pi/2+.2)) @ RX(-.5)): B.box(1.5, .16, 1.0, x, .1, .2, .07, 'lit')
        rail_(B, side([(11.9, -15.1), RND[3]], s), BD); rail_(B, side(RND[3:]+[(7.1, -19.65), (2.0, -24.7)], s), BD)
        # round trunks under the guns' lobe and the crane, the corner windows before them
        x = s*11.6; B.lathe([(.88, MD(12, -5)-.05), (.88, 12.7), (1.35, BD-.12)], x, 0, -5.02, 'y', 36, 'grey'); hoop_(B, x, MD(12, -5)+.12, -5.02, .92); B.lathe([(.46, MD(12, -17)-.05), (.46, BD-.12)], s*12.15, 0, -17.35, 'y', 36, 'grey'); hoop_(B, s*12.15, MD(12, -17)+.1, -17.35, .5)
        B.box(1.9, .8, .06, s*9.6, 12.4, -2.57, .02, 'dark'); [B.beam((s*(8.7+.45*i), 12.0, -2.54), (s*(8.7+.45*i), 12.8, -2.54), .05, .05, 'grey') for i in range(5)]
        for z in (-18.35, -15.0, -11.6, -9.0): eye(B, s*11.21, 8.75, z, s*pi/2, .18)
        eye(B, s*11.21, 11.93, -18.35, s*pi/2, .18); [B.box(.3, .5, .5, s*11.3, 12.3, z, .05, 'grey') for z in (-8.8, -16.0)]
        B.door(s*11.2, MD(11, -15)+.08, -6.4, 'x+' if s > 0 else 'x-', .72, 1.7); [B.tube([(s*11.21, v, -2.7), (s*11.21, v, -19.9)], .024, 4, 'grey') for v in (9.9, 11.9)]
        # the after face: ribbed hangar door, the plain bay between with its two windows
        x0, x1 = 4.2, 11.0; B.box(x1-x0, 5.7, .1, s*(x0+x1)/2, y+2.95, -19.96, .02, 'grey'); [B.beam((s*(x0+.08), y+.25+.27*i, -20.02), (s*(x1-.08), y+.25+.27*i, -20.02), .07, .03, 'grey') for i in range(21)]; [B.beam((s*x, y, -20.0), (s*x, y+5.85, -20.0), .16, .08, 'grey') for x in (x0, x1)]; B.box(x1-x0+.4, .24, .24, s*(x0+x1)/2, y+5.95, -19.94, .03, 'grey')
        B.push(T(s*2.0, 11.6, -20.02) @ RY(pi)); light(B, 1.5, .75, 'glass'); [B.beam((e, -.37, .04), (e, .37, .04), .05, .05, 'grey') for e in (-.3, .3)]; B.pop(); B.beam((s*.5, 11.0, -20.08), (s*3.6, 11.0, -20.08), .07, .07, 'grey'); solid(B, [(s*4.1, y, -20.05), (s*4.1, y, -22.0), (s*3.0, y, -22.0), (s*3.0, y, -20.05), (s*4.1, y+1.6, -20.05), (s*3.0, y+1.6, -20.05)], [(0, 1, 2, 3), (1, 2, 5, 4), (0, 1, 4), (3, 2, 5)])
        B.prism(side([(5.1, -25.7), (9.95, -25.7), (9.95, -20.1), (5.1, -20.1)], s), y-.0, y+.03, 'deck', bottom=False); [B.beam((s*x, y+.05, -20.1), (s*x, y+.05, -25.6), .12, .1, 'grey') for x in (5.05, 10.0)]
        V = [(11.35, 7.0, -20.0), (13.45, 7.0, -23.0), (11.25, 9.2, -20.0), (13.3, 7.95, -23.2), (14.0, 7.0, -25.3), (14.0, 7.75, -25.3)]; V = [(s*a, MD(a, c) if b == 7.0 else b, c) for a, b, c in V]; B.add(V, [(0, 1, 3, 2), (2, 3, 1, 0), (1, 4, 5, 3), (3, 5, 4, 1)], 'grey'); B.tube([V[2], V[3], V[5]], .07, 8, 'grey')
        # her kedge anchor and a dinghy's tank against that face
        for x, z, r, h in ((6.4, -2.6, .3, .9), (10.4, -18.2, .3, .9), (5.3, -22.0, .28, .8), (10.9, -12.4, .55, 1.5), (9.7, -1.0, .3, .9)): vent_(B, s*x, BD, z, r, h)
        cowl_(B, s*8.9, -19.1, BD-.02, BD+2.5, 1.0, .95, pi)
        box_(B, s*9.2, BD, -2.4, 1.3, 1.0, .9); box_(B, s*12.3, BD, -3.0, 1.0, .9, .6); B.lathe([(1.3, -.01), (1.3, .05), (0, .05)], s*11.1, BD, -4.9, 'y', 36, 'grey')
        for q in ([(4.66, 1.41), (6.33, .88), (7.5, .2), (8.32, -.51), (9.0, -1.9), (9.31, -3.68)], [(4.46, .39), (5.93, .27), (6.9, -.3), (7.55, -.92), (8.4, -2.4), (8.75, -4.0)]): B.tube([(s*x, BD+.28, z) for x, z in q], .07, 8, 'lit'); [B.beam((s*x, BD, z), (s*x, BD+.28, z), .07, .07, 'grey') for x, z in q]
        B.lathe([(.66, 0), (.7, .05), (.7, .5), (.62, .58), (0, .58)], s*9.95, BD, -9.7, 'y', 28, 'grey')
        # two pulling boats in nests: one inside another on the gallery, one on swung davits by her deck's edge before it
        boat(B, s*12.35, S+.95, -11.3, 8.4, 2.0, 1.0); boat(B, s*12.3, S+1.5, -10.5, 7.9, 1.6, .8); [B.beam((s*(12.35+e), S, z), (s*(12.35+e*.8), S+1.05, z), .1, .1, 'grey') for z in (-8.6, -12.9) for e in (-.7, .7)]
        boat(B, s*12.45, 8.05, 2.0, 9.1, 2.15, 1.15)
        for z in (-.6, 4.7): a = s*(ME(z)-.35); g = MD(12, z); [B.beam((s*12.1, g+.02, z+e), (s*12.45, g+1.3, z), .12, .12, 'grey') for e in (-.9, .9)]; B.tube([(s*11.2, g, z), (s*11.15, g+2.1, z), (s*11.5, g+2.75, z), (s*12.2, g+2.9, z)], .09, 10, 'grey'); B.box(1.1, .2, .26, s*12.45, g+1.25, z, .03, 'wood')
        steps(B, (s*10.1, MD(10, 2)+.02, 3.4), (s*10.1, S, .6), .7)
        for z in (-12.75, -14.0): B.lathe([(.3, 0), (.3, .7), (.37, .75), (.37, .88), (.3, .93), (0, .93)], s*12.15, MD(12, z)+.05, z, 'y', 24, 'dark')
        B.box(1.0, .1, 2.6, s*12.15, MD(12, -13.4)+.05, -13.4, .03, 'dark'); B.box(.95, .07, 9.5, s*13.1, MD(13, -12.4)+.05, -12.6, .01, 'wood'); [B.beam((s*12.65, MD(13, z)+.1, z), (s*13.55, MD(13, z)+.1, z), .1, .05, 'grey') for z in [-8.0-.45*i for i in range(21)]]
        for z in (-7.3, -18.5): a = s*12.95; g = MD(13, z); B.lathe([(.26, 0), (.26, .1), (.12, .5), (.1, 1.0), (0, 1.0)], a, g, z, 'y', 16, 'grey'); B.tube([(a, g+.95, z), (a, g+1.1, z+.5), (a, g+1.1, z+2.0), (a-s*.5, g+1.0, z+2.3)], .09, 9, 'grey')
    B.tube([(.0, y+.35, -21.5), (.0, y+1.9, -21.0)], .09, 10, 'dark'); B.tube([(-.75, y+1.0, -21.45), (-.62, y+.4, -21.6), (0, y+.2, -21.65), (.62, y+.4, -21.6), (.75, y+1.0, -21.45)], .12, 10, 'dark'); B.beam((-.5, y+1.95, -21.0), (.5, y+1.95, -21.0), .09, .09, 'dark')
    B.lathe([(0, -.9), (.38, -.82), (.42, -.7), (.42, .7), (.38, .82), (0, .9)], 2.9, y+.75, -22.6, 'x', 24, 'grey'); [B.box(.14, .4, .6, 2.9+e, y+.2, -22.6, .02, 'grey') for e in (-.5, .5)]


def boat(p, x, y, z, L_, W_, H_, yaw=0.0):
    "an open pulling boat: grey strakes, a red gunwale, thwarts and bottom boards"
    n, m = 20, 6
    def at(t, u): k = abs(t); return W_/2*(1-.95*k**2.6)*(math.sin(pi/2*min(1, 1.05*u))**.6 if u else .04), lerp(.45*k**4*H_, H_*(1+.2*k*k), u), t*L_/2-math.copysign(.04*L_*(1-u)*k**3, t)
    with p.at(T(x, y, z) @ RY(yaw)):
        R = [[at(-1+2*i/n, j/m) for j in range(m+1)] for i in range(n+1)]; w = m+1
        for s in S_:
            F = [(i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j) for i in range(n) for j in range(m)]; V = [(s*a, b, c) for r in R for a, b, c in r]; p.add(V, [f if s > 0 else f[::-1] for f in F], 'grey'); p.add([(a*.97, b+.015, c*.995) for a, b, c in V], [f[::-1] if s > 0 else f for f in F], 'strip'); p.tube([(s*r[-1][0], r[-1][1], r[-1][2]) for r in R], .055, 6, 'strip'); p.tube([(s*(r[-2][0]+.01), r[-2][1], r[-2][2]) for r in R], .02, 4, 'grey')
        for t in (-.62, -.34, -.06, .22, .5): a, b, c = at(t, .78); p.box(2*a-.06, .05, .26, 0, b, c, .01, 'strip')
        a, b, c = at(0, .3); p.cube(a*1.3, .04, L_*.66, 0, b-.02, 0, 'strip'); p.tube([(0, at(t, 0)[1]-.02, at(t, 0)[2]) for t in [-1+2*i/12 for i in range(13)]], .045, 6, 'grey')


# ---- her boats on the boat deck --------------------------------------------------------------------------------------------------------------------------------------------------------
def boats(out):
    B = P('Boats'); out.append(B); D = BD
    for x, y, z, L_, W_, yaw in ((7.95, 14.15, -10.2, 11.8, 2.7, pi-.24), (4.75, 15.0, -13.0, 11.8, 2.7, pi-.24), (-7.95, 14.15, -10.2, 11.8, 2.7, pi+.24)):
        picket(B, x, y, z, L_, W_, 1.45, yaw+pi)
        for e in (-.3, .02, .32): c, d = math.cos(yaw), math.sin(yaw); X, Z = x+d*L_*e, z+c*L_*e; B.push(T(X, 0, Z) @ RY(yaw)); B.box(1.9, .18, .24, 0, y+.06, 0, .02, 'wood'); [B.beam((q*.55, D, 0), (q*.6, y+.1, 0), .2, .2, 'grey') for q in S_]; B.pop()
    boat(B, -4.3, D+.75, -15.7, 11.6, 3.0, 1.5, .1); boat(B, -4.5, D+1.55, -15.0, 8.2, 2.1, 1.1, .1); boat(B, -4.6, D+2.15, -14.3, 5.0, 1.55, .8, .1)
    for z in (-12.4, -15.7, -19.0): B.box(2.4, .22, .26, -4.3, D+.72, z, .02, 'wood'); [B.beam((-4.3+q*.8, D, z), (-4.3+q*.8, D+.7, z), .18, .18, 'grey') for q in S_]


def picket(p, x, y, z, L_, W_, H_, yaw):
    "one of her two white motor boats: a grey hull under a wood deck, a low white cabin, the wheelhouse with its dark windows, yellow rails about her cockpits"
    n, m = 24, 7
    def at(t, u): k = max(0, t); j = max(0, -t); return W_/2*(1-.97*k**2.5)*(1-.3*j**3)*(math.sin(pi/2*min(1, 1.08*u))**.6 if u else .05), lerp(.5*k**4*H_, H_*(1+.2*k*k), u), t*L_/2-.05*L_*(1-u)*k**3
    with p.at(T(x, y, z) @ RY(yaw)):
        R = [[at(-1+2*i/n, j/m) for j in range(m+1)] for i in range(n+1)]; w = m+1
        for s in S_: p.add([(s*a, b, c) for r in R for a, b, c in r], [((i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j) if s > 0 else (i*w+j, (i+1)*w+j, (i+1)*w+j+1, i*w+j+1)) for i in range(n) for j in range(m)], 'grey'); p.tube([(s*r[-1][0], r[-1][1], r[-1][2]) for r in R], .06, 6, 'strip'); p.tube([(s*(r[-3][0]+.01), r[-3][1], r[-3][2]) for r in R], .03, 5, 'grey')
        p.add(list(R[0])+[(-a, b, c) for a, b, c in R[0]], [(j+1, j, w+j, w+j+1) for j in range(m)], 'grey')
        d = [(r[-1][0]-.02, r[-1][1]-.03, r[-1][2]) for r in R]; p.add([(a, b, c) for a, b, c in d]+[(-a, b, c) for a, b, c in d], [(i, n+1+i, n+2+i, i+1) for i in range(n)], 'strip')
        def cab(z0, z1, h0, h1, k=.78, mat='white', nose=0.0):
            q = [(lerp(z0, z1, i/8)) for i in range(9)]; W = [at(2*c/L_, 1)[0]*k for c in q]; Y = [at(2*c/L_, 1)[1]-.05 for c in q]; h = [lerp(h0, h1, i/8) for i in range(9)]
            p.loft([[(a, b, c), (a*.9, b+g-.08, c), (a*.74, b+g, c), (-a*.74, b+g, c), (-a*.9, b+g-.08, c), (-a, b, c)] for a, b, c, g in zip(W, Y, q, h)], mat)
            return lambda c: (at(2*c/L_, 1)[0]*k*.96, at(2*c/L_, 1)[1]-.05)
        f = cab(-L_*.42, -L_*.14, .5, .62); g = cab(-L_*.1, L_*.27, .5, .6); cab(L_*.27, L_*.36, .6, .28, .8); cab(L_*.13, L_*.26, 1.05, 1.15, .66)
        for s in S_:
            for c in (-L_*.37, -L_*.25): a, b = f(c); p.push(T(s*(a+.0), b+.33, c) @ RY(s*pi/2) @ RX(-.15)); light(p, .8, .22, 'black', .02); p.pop()
            for c in (L_*.03, L_*.12, L_*.3): a, b = g(c); p.push(T(s*(a+.0), b+.33, c) @ RY(s*pi/2) @ RX(-.15)); light(p, .75, .22, 'black', .02); p.pop()
            a, b = g(L_*.2); p.push(T(s*a*.78, b+.98, L_*.195) @ RY(s*pi/2) @ RX(-.12)); light(p, .8, .36, 'black', .02); p.pop()
            for c in (-L_*.12, -L_*.05, -L_*.44): a, b, _ = at(2*c/L_, 1); p.tube([(s*a*.8, b, c), (s*a*.8, b+.85, c), (s*a*.8, b+.85, c+.75), (s*a*.8, b, c+.75)], .025, 5, 'yellow')
        b = at(.5, 1)[1]; p.box(1.1, .3, .04, 0, b+.95, L_*.252, .01, 'black'); p.rod((0, b+1.2, L_*.2), (0, b+2.0, L_*.19), .025, 5, 'rail'); p.cyl(.14, .22, 0, b+1.2, L_*.21, 'z', 14, .02, 'white'); [p.cyl(.16, .14, e, b+.46, c, 'y', 14, .02, 'wood') for e, c in ((.3, -L_*.34), (-.3, -L_*.34), (.3, -L_*.2), (-.3, -L_*.2))]; p.rod((0, at(.92, 1)[1], L_*.46), (0, at(.92, 1)[1]+1.0, L_*.46), .025, 5, 'rail'); p.rod((0, H_, -L_*.48), (0, H_+1.3, -L_*.52), .025, 5, 'rail')


# ---- her cranes: an open frame on the corner of the boat deck, the jib folded over her middle ---------------------------------------------------------------------------------------------
def cranes(out):
    for s, nm in ((1, 'Port'), (-1, 'Starboard')):
        C = P(f'Crane_{nm}'); out.append(C); C.crease = 28; V = lambda x, y, z: Vector((s*x, y, z)); d = Vector((s*-.82, 0, -.57)); y0 = BD+.02
        A, B, c, e = V(11.96, 19.3, -15.62), V(12.88, 19.3, -17.47), V(12.06, y0, -15.68), V(13.02, y0, -17.4); h, i = c+d*2.5, e+d*2.5; C.lathe([(1.6, 0), (1.6, .12), (1.45, .22), (0, .22)], s*11.6, BD, -17.1, 'y', 48, 'grey')
        beam = lambda a, b, w=.2, k=.2: C.beam(tuple(a), tuple(b), w, k, 'grey'); lp = lambda a, b, t: a+(b-a)*t
        for a, b in ((A, c), (B, e), (A, h), (B, i)): beam(a, b)
        for t in (.0, .22, .55, .78, .98): beam(lp(c, A, t), lp(e, B, t), .14, .14)
        for a, b in ((lp(c, A, .22), lp(e, B, .0)), (lp(c, A, .0), lp(e, B, .22)), (lp(c, A, .22), lp(e, B, .55)), (lp(c, A, .55), lp(e, B, .78)), (c, h), (e, i), (h, i), (lp(c, A, .5), lp(h, A, .5)), (lp(e, B, .5), lp(i, B, .5)), (lp(h, A, .5), lp(i, B, .5)), (c, lp(h, A, .5)), (e, lp(i, B, .5))): beam(a, b, .11, .11)
        M4 = lambda o, ax: T(*o) @ (Matrix(((1, 0, 0), (0, 1, 0), (0, 0, 1))).to_4x4()) @ RY(math.atan2(ax.x, ax.z)); ax = (B-A).normalized()
        with C.at(M4((A+B)/2, ax)):                                                              # the sheaves at its head and the drum between
            C.cyl(.3, 1.2, 0, 0, 0, 'z', 26, .02, 'gun'); [C.lathe([(.12, -.07), (.38, -.07), (.38, .07), (.12, .07), (.12, -.07)], 0, 0, q, 'z', 30, 'grey') for q in (-1.05, -.78, .78, 1.05)]; C.cyl(.1, 2.5, 0, .05, 0, 'z', 12, .01, 'dark')
        m = (c+e+h+i)/4
        with C.at(M4((m.x, 0, m.z), ax)):                                                        # its engine: a round casing, a dished lid with two stubs, winch drums below
            C.lathe([(.95, BD+.2), (.95, 15.9), (1.1, 16.0), (1.1, 16.12), (.0, 16.12)], ax='y', seg=36, mat='grey'); C.lathe([(.55, -.75), (.55, .75), (.4, .85), (0, .85)], 0, 17.0, 0, 'z', 26, 'grey'); C.lathe([(0, -.85), (.4, -.85), (.55, -.75)], 0, 17.0, 0, 'z', 26, 'grey'); [C.cyl(.14, .6, 0, 16.35, q, 'y', 12, .01, 'grey') for q in (-.45, .45)]
            for q in S_: C.lathe([(.14, -.08), (.5, -.08), (.5, .08), (.14, .08), (.14, -.08)], .0, 15.0, q*1.25, 'z', 26, 'grey')
        # the jib: shallow at its heel, deep at its elbow, then down to a tapered head
        lo = 1.0 if s < 0 else 0.0; J = [(m+d*.9+Vector((0, 15.0-m.y, 0)), .7, .45), (V(7.6, 16.15, -20.0), .72, .85), (V(3.95, 17.1-lo*.15, -22.2), .62, .78), (V(1.0, 16.35-lo*.75, -24.4), .5, .42), (V(-2.1, 15.15-lo*1.0, -26.6), .28, .2)]
        seg = [3, 3, 2, 2]; N = []
        for (a, wa, ha), (b, wb, hb), k in zip(J, J[1:], seg):
            for j in range(k): N.append((lp(a, b, j/k), lerp(wa, wb, j/k), lerp(ha, hb, j/k)))
        N.append(J[-1]); rt = d.cross(Vector((0, 1, 0))).normalized(); q_ = lambda j, q, f: N[j][0]+rt*(q*N[j][1])+Vector((0, f*N[j][2], 0)); n = len(N)-1
        for q in S_:
            for f in S_: C.tube([tuple(q_(j, q, f)) for j in range(n+1)], .095, 10, 'grey')
            for j in range(n+1): beam(q_(j, q, -1), q_(j, q, 1), .09, .09); beam(q_(j, q, 1 if j % 2 else -1), q_(j+1, q, -1 if j % 2 else 1), .085, .085) if j < n else None
        for j in range(n+1): [beam(q_(j, 1, f), q_(j, -1, f), .08, .08) for f in S_]; beam(q_(j, 1 if j % 2 else -1, 1), q_(j+1, -1 if j % 2 else 1, 1), .07, .07) if j < n else None
        for j, h_ in ((6, .9), (n, .0), (1, -.3)):                                                # its sheaves
            o = N[j][0]+Vector((0, h_*N[j][2], 0))
            with C.at(M4(o, rt)): C.lathe([(.1, -.07), (.44, -.07), (.44, .07), (.1, .07), (.1, -.07)], 0, 0, 0, 'z', 26, 'dark'); C.cyl(.06, N[j][1]*2, 0, 0, 0, 'z', 10, .01, 'grey')
        for q in (-.25, .25): C.rod(tuple((A+B)/2+ax*q+Vector((0, .4, 0))), tuple(N[6][0]+rt*q+Vector((0, .75, 0))), .018, 5, 'rail')
        ladder(C, s*12.7, BD+.3, 15.2, -18.7, 'z-') if False else None


# ---- her after house: one plain block on her quarterdeck, a second on it, side houses with their guns -----------------------------------------------------------------------------------------
H1 = [(5.42, -35.5), (5.27, -38.5), (5.27, -59.8), (5.22, -63.65), (3.85, -66.15), (1.6, -70.35)]
H2 = [(3.5, -37.7), (4.2, -38.0), (4.2, -54.4), (.35, -60.3)]
SH = [(5.2, -39.25), (10.72, -39.25), (10.75, -49.5), (5.2, -49.6)]
VV = [(ME_, z) for ME_, z in ()]


def after(out, ZB, lines):
    B = P('After_Superstructure'); out.append(B); B.crease = 26; low = lambda x, z: lines(x, z, z < ZB-.02)-.06; FY = MD(0, -50)
    # the slant bulkhead under it where her forecastle deck ends, the deck over that
    e = ME(ZB)-.03; W0 = [(e, ZB+.3), (e, ZB-.25), (5.3, -63.9), (3.9, -66.35), (1.62, -70.5)]; B.prism(both(W0), lambda x, z: lines(x, z, True)-.06, FY-.05, 'grey', bottom=False, top=False); deck_(B, both([(x+.03, z-.03) for x, z in W0]), FY+.0, .1, 'wood')
    B.prism(both(H1), FY-.1, RA-.06, 'grey', bottom=False, top=False); deck_(B, both(H1), RA, .12, 'wood')
    a, b = W0[1], W0[2]
    for s in S_:
        for t, y in ((.1, 5.7), (.16, 5.7), (.52, 5.9), (.72, 5.9)):
            with B.at(onw(a, b, t, y, s, (0, -50))): B.port(0, 0, 0, 'z+', .17)
        with B.at(onw(H1[4], H1[5], .6, 0, s, (0, -50))): B.door(0, low(2, -69)+.15, 0, 'z+', .74, 1.75); B.port(-.9, 7.6, 0, 'z+', .17)
        with B.at(onw(H1[3], H1[4], .45, 8.9, s, (0, -50))): B.port(0, 0, 0, 'z+', .17); B.port(0, -2.3, 0, 'z+', .17)
        for z in (-50.7, -53.3, -54.4, -58.0): eye(B, s*5.28, 8.8, z, s*pi/2, .17)
        # her wall's canvas: up at the mast, down along her side, gapped for the ladder, round her after end
        cloth(B, side([(5.44, -35.48), (5.3, -38.0)], s), 10.42, 11.4); cloth(B, [(s*5.44, -35.47), (0, -35.47)], 10.42, 11.4); B.prism(side([(0, -35.5), (5.42, -35.5), (5.28, -38.1), (0, -38.1)], s), RA-.05, 10.42, 'grey', bottom=False); B.prism(side([(0, -35.55), (5.38, -35.55), (5.25, -38.05), (0, -38.05)], s), 10.42, 10.43, 'deck', bottom=False)
        cloth(B, side([(5.3, -49.6), (5.3, -58.9)], s), RA-.04, RA+.94); cloth(B, side([(5.3, -59.95), (5.25, -63.67), (3.87, -66.17), (1.58, -70.4)], s), RA-.04, RA+.94); steps(B, (s*6.3, FY+.02, -61.0), (s*5.45, RA, -59.4), .75) if False else steps(B, (s*5.75, FY+.02, -62.2), (s*5.75, RA, -59.5), .75)
        cloth(B, [(s*1.58, -70.42), (0, -70.42)], RA-.04, RA+.94)
        # the side house: her single 4-inch stands on it in a canvas box
        o = side(SH, s); B.prism(o, FY-.05, RA-.06, 'grey', bottom=False, top=False); deck_(B, side([(x+(.05 if x > 6 else 0), z) for x, z in SH], s), RA, .12, 'deck'); k = lambda x, z: RA+.93 if x > 7.6 else lerp(11.4, RA+.93, max(0, min(1, (x-5.3)/2.2)))
        cloth(B, side([(5.42, -37.95), (5.36, -39.22), (10.76, -39.22)], s), RA-.04, RA+.93); cloth(B, side([(10.76, -39.22), (10.79, -49.54), (5.3, -49.64)], s), RA-.04, RA+.93)
        for z in (-40.35, -42.2, -43.5, -44.3, -45.1, -46.5, -47.6, -49.0): eye(B, s*10.8, 8.36, z, s*pi/2, .18)
        B.box(1.5, 2.15, 1.6, s*6.1, RA+1.07, -48.7, .16, 'grey'); B.lathe([(1.25, -.01), (1.25, .06), (0, .06)], s*8.0, RA, -44.9, 'y', 36, 'grey')
        # four boat booms stood on end against the corner, a mushroom vent's bent neck by them
        for z in (-35.7, -37.25, -38.1, -39.0): B.tube([(s*(5.95 if z > -37 else 6.0), FY, z), (s*6.22, 13.6, z+.1)], .085, 10, 'grey'); B.lathe([(0, -.14), (.14, 0), (0, .14)], s*6.22, 13.7, z+.1, 'y', 12, 'grey')
        B.tube([(s*7.0, FY, -37.2), (s*7.0, FY+1.0, -37.1), (s*6.9, FY+1.6, -36.7), (s*6.9, FY+2.2, -36.7)], .24, 14, 'grey'); B.lathe([(.34, 0), (.34, .3), (0, .36)], s*6.9, FY+2.2, -36.7, 'y', 16, 'grey')
        # the pipe down from her upper deck's point, the small tanks, a cable reel, the tub of an Oerlikon at the break, bags on a pallet
        B.tube([(s*7.1, FY+.0, -65.0), (s*7.1, FY+.0, -65.0+.01)], .01, 4, 'grey') if False else None; B.lathe([(.55, 0), (.6, .1), (.6, 1.6), (.5, 1.75), (0, 1.78)], s*3.5, RA, -57.6, 'y', 26, 'grey')
        x, z = s*9.0, -52.35; B.lathe([(1.68, FY), (1.68, FY+.85), (1.73, FY+.88), (1.63, FY+.9), (1.78, FY+.02), (0, FY+.02)], x, 0, z, 'y', 48, 'grey'); bags(B, s*6.45, FY, -55.5, 3, s*pi/2); B.lathe([(.16, -.55), (.52, -.55), (.52, -.48), (.34, -.46), (.34, .46), (.52, .48), (.52, .55), (.16, .55)], s*6.1, FY+.75, -51.2, 'z', 22, 'dark'); [B.beam((s*6.1-.4, FY, -51.2+e), (s*6.1, FY+.75, -51.2+e), .07, .07, 'grey') for e in (-.6, .6)]; B.box(1.1, .4, 1.9, s*6.35, FY+.2, -53.0, .07, 'grey')
        vent_(B, s*3.9, RA, -64.2, .3, .8); rail_(B, side([(e-.1, ZB+.1), (5.6, -63.5)], s), FY)
        with B.at(onw(a, b, .8, 0, s, (0, -50), .35)): B.tube([(-1.5, 6.6, 0), (4.6, 6.75, 0)], .12, 10, 'dark'); [B.box(.16, .14, .4, e_, 6.66, -.15, .02, 'grey') for e_ in (-.9, 3.2)]
    # the upper house: plain sides in canvas at their head, a long point aft hung with pipes
    B.prism(both(H2), RA-.01, RB-.06, 'grey', bottom=False, top=False); deck_(B, both([(x+.03, z) for x, z in H2]), RB, .12, 'deck')
    for s in S_:
        cloth(B, side([(3.2, -37.68), (4.24, -37.98), (4.24, -40.9)], s), RB-.05, RB+.98); cloth(B, side([(4.24, -41.65), (4.24, -48.0), (4.24, -54.4)], s), RB-.05, RB+.95); rail_(B, side([(4.15, -54.5), (.5, -60.2)], s), RB)
        float_(B, T(s*4.2, 11.3, -42.85) @ RY(s*pi/2), 2.0, 3.0, False); float_(B, T(s*4.2, 11.35, -50.75) @ RY(s*pi/2), 3.1, 1.95, False); ladder(B, s*4.21, RA+.2, RB, -41.3, 'x+' if s > 0 else 'x-'); [eye(B, s*4.21, 11.0, z, s*pi/2, .17) for z in (-38.7, -40.3, -53.0)]
        a, b = H2[2], H2[3]; eyes(B, a, b, 11.1, (.14, .42, .72), c=(0, -50)) if s > 0 else None
        with B.at(onw(a, b, .5, RB-.12, s, (0, -50), .16)): B.tube([(-3.4, 0, 0), (3.5, 0, 0)], .15, 12, 'grey'); B.tube([(-3.0, .32, .0), (1.0, .32, 0)], .08, 10, 'grey')
        with B.at(onw(a, b, .2, 0, s, (0, -50), .55)): B.lathe([(.6, 0), (.66, .1), (.66, 1.7), (.55, 1.85), (0, 1.88)], 0, RA, 0, 'y', 26, 'grey')
        for z, y1, x, yw in ((-42.1, 16.75, 1.5, pi), (-43.3, 15.75, 1.5, pi)): cowl_(B, s*x, z, RB-.02, y1, .95, .72, yw-s*.35)
        vent_(B, s*3.4, RB, -52.6, .3, .8); bags(B, s*3.5, RB, -48.2, 3, s*pi/2); box_(B, s*3.2, RB, -39.2, .9, .5, .6)
    for z, y1 in ((-50.3, 16.2), (-51.6, 15.7)): cowl_(B, -3.45, z, RB-.02, y1, .95, .72, pi+.6)
    B.tube([(.2, RA-.0, -61.4), (.2, RA+1.9, -61.4), (.2, RA+2.3, -61.25), (.2, RA+2.75, -60.9), (.2, RA+3.3, -60.9)], .36, 18, 'grey'); B.lathe([(.3, 0), (.56, 0), (.56, .3), (.5, .7), (.25, .95), (0, 1.0)], .2, RA+3.2, -60.9, 'y', 26, 'grey'); hoop_(B, .2, RA+1.9, -61.4, .42); B.tube([(-.9, RB, -60.0), (-.9, 14.0, -60.2), (-.8, 15.0, -60.6)], .07, 8, 'grey')
    # the low house of her after director, cut to a point each way, the stayed pillar and the director on it
    DH = [(1.55, -44.25), (2.68, -47.7), (.3, -50.5)]; B.prism(both(DH), RB-.01, 14.1, 'grey', bottom=False, top=False); deck_(B, both(DH), 14.15, .06, 'deck')
    z = -46.95; B.lathe([(.56, 14.1), (.56, 17.5), (.66, 17.55), (.66, 18.15), (0, 18.15)], 0, 0, z, 'y', 36, 'grey')
    for i in range(4): t = pi/4+i*pi/2; c = (math.sin(t), math.cos(t)); B.push(T(0, 0, z) @ RY(t)); B.side([(.52, 14.15), (1.25, 14.15), (.54, 15.4)], .07, 0, mat='grey'); B.pop(); B.tube([(c[0]*.66, 17.3, z+c[1]*.66), (c[0]*2.25, 14.2, z+c[1]*2.45)], .07, 8, 'grey')
    with B.at(T(0, 18.15, z) @ RY(pi-.35) @ Matrix.Scale(.87, 4)):
        o = lambda w, l, c: [(-w+c, -l), (w-c, -l), (w, -l+c), (w, l-c), (w-c, l), (-w+c, l), (-w, l-c), (-w, -l+c)]; B.loft([[(a, v, b) for a, b in o(*k)] for v, k in ((0, (.95, 1.0, .4)), (.35, (1.12, 1.2, .42)), (1.4, (1.22, 1.3, .42)))], 'grey')
        B.loft([[(a, v, b) for a, b in oval_(w, l, c, .3, 32)] for v, w, l, c in ((1.38, 1.18, .95, -.45), (1.7, 1.14, .92, -.47), (2.05, .9, .74, -.5), (2.24, .5, .4, -.52), (2.28, .1, .1, -.52))], 'grey')
        for s in S_: B.lathe([(.14, 1.1), (.14, 1.75), (.22, 1.8), (.22, 2.15), (0, 2.15)], 0, 1.05, .45, 'x' if s > 0 else '-x', 18, 'grey'); B.box(.06, .62, .62, s*1.2, .85, -.55, .02, 'grey'); [B.cyl(.13, .5, s*a, 1.62, .75, 'z', 14, .02, 'grey') for a in (.35, .8)]; B.tube([(s*1.9, 1.05, .45), (s*1.5, .55, .9), (s*.9, .4, 1.1)], .025, 5, 'rail')
    # her after pom-pom's ring; the shelter and the screen before the whole house; what stands on the deck there
    B.lathe([(2.35, RB-.01), (2.35, RB+.08), (0, RB+.08)], 0, 0, -52.9, 'y', 52, 'grey'); B.lathe([(1.85, RA-.01), (1.85, RA+.06), (0, RA+.06)], 0, 0, -65.2, 'y', 44, 'grey')
    B.box(3.7, 1.75, 1.8, 1.45, FY+.87, -34.35, .05, 'grey'); B.box(4.15, .1, 2.35, 1.55, 9.2, -33.95, .02, 'grey'); B.cube(1.2, 1.2, .05, 2.3, FY+.95, -33.43, 'dark'); B.lathe([(.5, 0), (.5, 1.35), (.44, 1.4), (.44, .1), (0, .1)], 3.95, FY, -34.4, 'y', 24, 'grey')
    B.box(7.3, 1.15, .1, 1.6, FY+.85, -32.5, .02, 'wood'); [B.beam((1.6+e, FY, -32.5), (1.6+e, FY+1.0, -32.5), .09, .09, 'grey') for e in (-3.2, 0, 3.2)]


# ---- her mainmast: a thick pole and two legs to a collar, its starfish, and the lobed platforms about its house ------------------------------------------------------------------------------------
MM = -36.05
def leg2(s, y): return (s*(1.73-(y-19.3)*.186), y, -38.0+(y-19.3)*.157)


def mainmast(out):
    M = P('Mainmast'); out.append(M); M.crease = 30; M.tube([(0, 10.4, MM), (0, 29.0, MM)], .43, 28, 'grey')
    for s in S_: M.tube([leg2(s, RB), (s*.52, 24.75, -36.75)], .3, 20, 'grey'); M.lathe([(.5, 0), (.5, .08), (.34, .14), (0, .14)], leg2(s, RB)[0], RB, leg2(s, RB)[2], 'y', 20, 'grey')
    M.loft([[(x, y, z) for x, z in oval_(w, l, zc, .15, 36)] for y, w, l, zc in ((24.25, .95, .82, -36.45), (25.35, .95, .84, -36.45), (25.68, 1.05, 1.3, -36.85))], 'grey'); o = oval_(1.12, 1.4, -36.88, .15, 30); M.prism(o, 25.68, 25.76, 'grey'); rail_(M, [v for v in o if v[1] < -36.3][::-1] if False else [(1.08*math.cos(t), -36.9-1.34*math.sin(t)) for t in [lerp(-.3, pi+.3, i/14) for i in range(15)]], 25.76, 1.0, .7); ladder(M, 0, 11.0, 24.2, MM+.43, 'z+')
    # the house up her, oval and blind but for a scuttle or two
    h = [(.42, -36.25), (1.5, -37.0), (1.8, -38.0), (1.8, -39.9)]+[(1.8*math.cos(t), -39.9-1.8*math.sin(t)) for t in [lerp(.1, pi/2, i/12) for i in range(13)]]; M.prism(both([(x, z) for x, z in h[:-1]]+[(.001, h[-1][1])]), 15.1, 18.97, 'grey', bottom=True, top=False)
    for s in S_: eye(M, s*1.3, 16.9, -36.85, s*.95, .16); eye(M, s*1.5, 17.2, -41.0, s*2.3, .16)
    # the lower platform, for her searchlights: a fat lobe each side, a narrow walk round her after end
    c = (3.68, -40.05); r = 1.52; lob = [(.5, -36.3), (2.55, -37.9)]+[(c[0]+r*math.cos(t), c[1]+r*math.sin(t)) for t in [lerp(.95, -1.9, i/20) for i in range(21)]]+[(2.4, -41.9), (1.5, -42.5), (.001, -42.75)]
    o = both(lob); M.prism(o, 15.08, 15.2, 'deck'); M.wall([(x, z) for x, z in lob[1:]]+[(-x, z) for x, z in lob[1:][::-1]], 15.05, 15.9, .07, 'grey'); [M.tube(at_([(s*x, z) for x, z in lob[1:]], y), .06, 7, 'grey') for s in S_ for y in (15.08, 15.9)]; [M.tube([(s*x, 16.4, z) for x, z in lob[2:]], .022, 4, 'rail') for s in S_]; [M.rod((s*x, 15.85, z), (s*x, 16.42, z), .024, 4, 'rail') for s in S_ for x, z in lob[3::3]]
    for s in S_: M.beam((s*2.9, 13.4, -39.0), (s*4.0, 15.08, -40.0), .14, .14, 'grey'); M.beam((s*.6, 15.0, -36.7), (s*2.6, 15.0, -38.4), .16, .18, 'grey')
    # the upper one: a round curb about each half-inch mounting, canvas by the mast and round the lookout's hood aft
    c = (3.0, -38.5); r = 1.55; up = [(.55, -36.1), (1.8, -37.1)]+[(c[0]+r*math.cos(t), c[1]+r*math.sin(t)) for t in [lerp(1.5, -2.0, i/22) for i in range(23)]]+[(1.55, -40.2)]; t2 = [(1.62*math.cos(t), -41.15-1.62*math.sin(t)) for t in [lerp(-.45, pi/2, i/16) for i in range(17)]]; o = both(up+t2[:-1]+[(.001, -42.77)]); M.prism(o, 18.97, 19.1, 'deck')
    for s in S_:
        plate_(M, side(up[1:-1], s), 18.95, 19.68); cloth(M, side(up[:2], s), 18.95, 20.15); cloth(M, side([(1.5, -40.3)]+t2, s), 18.97, 20.2)
        M.loft([[(s*(c[0]+(x-c[0])*k), y, c[1]+(z-c[1])*k) for x, z in oval_(1.5, 1.5, c[1], 0, 28) for x in (x+c[0],)] for y, k in ((18.98, .98), (18.75, .8))], 'grey')
        x, z = s*2.9, -38.5; M.lathe([(0, 17.05), (.45, 17.12), (.68, 17.4), (.7, 18.3), (.62, 18.32), (.62, 18.72), (.7, 18.75), (.7, 18.95)], x, 0, z, 'y', 32, 'grey'); M.lathe([(.635, 18.34), (.635, 18.7)], x, 0, z, 'y', 32, 'dark'); M.cyl(.5, 1.95, x-s*.15, 16.1, z, 'y', 26, .02, 'grey'); M.beam((s*1.7, 17.7, z), (s*2.4, 17.7, z), .5, .4, 'grey')
    M.lathe([(.82, 19.05), (.82, 20.5), (0, 20.5)], 0, 0, -41.15, 'y', 32, 'grey'); M.loft([[(x*k, y, -41.15+(z+41.15)*k) for x, z in oval_(.86, .86, -41.15, .3, 32)] for y, k in ((20.48, 1.0), (21.1, 1.0), (21.24, .9), (21.28, .6))], 'grey'); M.box(1.2, .46, .1, 0, 20.82, -42.0, .03, 'dark'); M.cube(1.4, .05, .4, 0, 20.52, -42.15, 'grey'); M.tube([(-.6, 19.1, -40.3), (-.6, 22.2, -40.3), (.2, 22.25, -40.6)], .03, 6, 'rail')
    # the star over it: a plated hub, six tapering arms each on a strut from the collar, a round house and a railed deck on them
    hz = -36.2; M.loft([[(w*math.cos(t), y, MM-.15+w*math.sin(t)) for t in [2*pi*i/36 for i in range(36)]] for y, w in ((28.6, .5), (29.0, .95), (29.62, 1.5))], 'grey')
    for (x, z), k in (((2.95, -33.6), .72), ((4.4, -36.85), .78), ((2.75, -40.35), .8)):
        for s in S_:
            a, b = Vector((0, 29.64, hz)), Vector((s*x, 29.78, z)); d = (b-a).normalized(); n = d.cross(Vector((0, 1, 0))).normalized(); M.loft([[tuple(a+(b-a)*t+n*(q*w)+Vector((0, v, 0))) for q, v in ((-1, 0), (1, 0), (.35, -h), (-.35, -h))] for t, w, h in ((.05, .75, 1.0), (.5, .42, .58), (.97, .16, .18), (1.0, .14, .16))], 'grey'); M.lathe([(0, -.12), (.14, 0), (0, .12)], *tuple(b+Vector((0, -.06, 0))), 'y', 10, 'grey')
            e = a+(b-a)*k-Vector((0, .35, 0)); M.rod((s*.95*abs(d.x)+.0, 25.75, -36.9+1.1*d.z), tuple(e), .055, 7, 'grey')
    y = 29.66; rd = [(1.5*math.cos(t), -35.25-1.35*math.sin(t)) for t in [2*pi*i/40 for i in range(40)]]; dk = both([(1.0, -33.55), (1.7, -34.3), (1.7, -38.3), (1.1, -38.8)]); M.prism(dk, y-.06, y, 'deck'); rail_(M, [(-1.0, -33.55), (-1.7, -34.3), (-1.7, -38.3), (-1.1, -38.8), (1.1, -38.8), (1.7, -38.3), (1.7, -34.3), (1.0, -33.55), (-1.0, -33.55)], y, 1.1, .9)
    M.prism(rd, y, 31.76, 'grey', bottom=False); M.tube(at_(rd, 31.76), .035, 6, 'grey', closed=True); rail_(M, [(.93*a, -35.25+(b+35.25)*.93) for a, b in rd[::5]]+[(.93*rd[0][0], rd[0][1])], 31.76, 1.12, .8); M.cyl(.17, .55, -.4, 32.05, -34.6, 'y', 16, .02, 'lit'); M.tube([(.5, 31.7, -35.3), (.5, 33.6, -35.3)], .04, 6, 'grey'); M.box(.7, .06, .06, .5, 33.62, -35.3, .01, 'grey'); M.tube([(-.3, 31.7, -35.2), (-.3, 34.0, -35.2), (-.3, 34.0, -35.6)], .035, 6, 'grey')
    # her topmast in two lengths, its yard, the crosstrees with a cage, the gaff
    z, u = -37.42, -37.8; M.tube([(0, 29.6, z), (0, 39.1, z)], .21, 18, 'grey'); pole(M, (0, 36.9, u), (0, 52.2, u), table([(36.9, .17), (46, .11), (52.4, .05)])); M.box(.5, .24, .95, 0, 37.45, -37.6, .08, 'grey'); M.box(.44, .2, .8, 0, 39.0, -37.6, .05, 'grey'); [M.rod((.55 if False else .32, 29.8+.33*i, z-.35), (.72, 29.8+.33*i, z-.35), .016, 4, 'rail') for i in range(22)]; [M.rod((e, 29.7, z-.35), (e, 37.0, z-.35), .02, 4, 'rail') for e in (.32, .72)]
    for s in S_:
        M.tube([(0, 37.0, -37.2), (s*5.25, 37.0, -37.2)], .07, 10, 'grey'); M.rod((s*5.0, 37.02, -37.2), (0, 39.0, -37.5), .012, 3, 'rail'); M.beam((s*1.82, 39.12, -40.0), (-s*1.7, 39.12, -35.45), .12, .1, 'grey'); [M.rod((s*.75, 39.05, -37.6+q*1.0), (s*.1, 37.5, -37.6+q*.25), .045, 6, 'grey') for q in S_]
    c = [(-.8, -36.85), (.8, -36.85), (.8, -38.6), (-.8, -38.6), (-.8, -36.85)]; [M.beam((a[0], 39.16, a[1]), (b[0], 39.16, b[1]), .1, .07, 'grey') for a, b in zip(c, c[1:])]; rail_(M, c, 39.16, 1.1, .8); M.tube([(-.45, 46.2, u), (.45, 46.2, u)], .03, 6, 'grey')
    M.tube([(0, 29.72, -38.5), (0, 33.68, -43.12)], .08, 10, 'grey'); M.rod((0, 33.6, -43.05), (0, 33.7, z), .014, 4, 'rail'); M.lathe([(0, -.35), (.3, 0), (0, .35)], 0, 52.4, u, 'y', 4, 'grey')
    for s in S_:
        for q in S_: M.rod((s*.4, 46.2, u), (s*1.7, 39.15, -37.7+q*2.2), .011, 3, 'rail')
        for x, z_, w in ((2.9, -33.7, .5), (4.3, -36.85, .75), (2.7, -40.2, .5)): M.rod((s*w, 39.1, -37.6), (s*x, 29.8, z_), .012, 3, 'rail')


# ---- on her forecastle and her sides --------------------------------------------------------------------------------------------------------------------------------------------------
def sponsons(out):
    "her foremost high-angle guns, each in a bowl let out from her side, the great bent ash shoot behind it; the rows of scuttles; the heads' pipes in their dips"
    F = P('Sponsons'); out.append(F); F.crease = 34; c = (11.9, 13.15); n = 48
    for s in S_:
        y = MD(12, 13)
        def ring(k, v, dx=0.0): return [(s*(c[0]-dx+(3.05*math.cos(t))*k), v, c[1]+3.45*math.sin(t)*k) for t in [2*pi*i/n for i in range(n)]]
        F.loft([ring(.1, 5.15, 1.1), ring(.42, 5.45, .95), ring(.68, 6.0, .65), ring(.88, 6.7, .3), ring(.98, y-.1, .03), ring(1.0, y+.05)], 'grey'); F.prism([(x, z) for x, _, z in ring(.99, 0)], y+.03, y+.06, 'deck', bottom=False)
        q = [(c[0]+3.03*math.cos(t), c[1]+3.43*math.sin(t)) for t in [lerp(2.05, -1.95, i/34) for i in range(35)]]; plate_(F, side(q, s), y-.05, lambda x, z: y+lerp(.55, 1.05, max(0, min(1, (z-9.7)/6)))); F.lathe([(1.3, 0), (1.3, .08), (0, .08)], s*12.95, y+.04, 13.5, 'y', 36, 'grey')
        # the shoot: a fat bent pipe from her deck's edge down to her paint line
        z = 8.55; e = ME(z); hx = lambda v: L_.half(z, v); F.lathe([(.38, 6.3), (.38, 7.85), (.44, 7.9), (.44, 8.1), (0, 8.1)], s*(e+.35), 0, z, 'y', 26, 'grey'); R = []
        for v, w, d, zz in ((6.6, .42, .42, 8.5), (4.1, .62, .58, 8.4), (4.0, .7, .64, 8.4), (3.7, .68, .6, 8.45), (1.65, .95, .5, 8.9)): x = hx(v)+d*.3; R.append([(s*(x+d*math.cos(t)), v, zz+w*math.sin(t)) for t in [2*pi*i/24 for i in range(24)]])
        F.loft(R, 'grey'); F.tube([(s*(hx(4.05)+.2+.66*math.cos(t)), 4.05, 8.4+.72*math.sin(t)) for t in [2*pi*i/24 for i in range(24)]], .05, 6, 'grey', closed=True)


L_ = None
def sides(out, L, SH, ZB):
    F = P('Hull_Fittings'); out.append(F); up = [lerp(ZB, 120.4, i/130) for i in range(131)]; lo = [lerp(-120.4, ZB-.05, i/60) for i in range(61)]; hf = lambda z, v: L.half(z, v)
    for s in S_:
        for zz in (up, lo): F.tube([(s*(ME(z)+.015), SH(z)-.02, z) for z in zz], .09, 8, 'grey'); F.tube([(s*(ME(z)-.3), MD(ME(z)-.3, z)+.05, z) for z in zz[2:-2]], 1, mat='grey', sq=(.06, .1))
        # the strake along the head of her bulge, its dips under the heads' pipes
        def strake(z): return 3.3 if -17.94 <= z <= -14.18 or -52.91 <= z <= -48.46 else lerp(4.32, 3.3, (z+13.39)/-.79) if -14.18 < z < -13.39 else lerp(3.3, 4.32, (-17.94-z)/1.98) if -19.92 < z < -17.94 else 4.31
        zz = sorted([lerp(-52.9, 60, i/110) for i in range(111)]+[-13.39, -14.18, -17.94, -19.92, -48.03, -48.46]); q = [(s*(hf(z, strake(z))+.02), strake(z), z) for z in zz]; q = [v for i, v in enumerate(q) if i == 0 or math.dist(v, q[i-1]) > .02]; F.tube(q, 1, mat='grey', sq=(.11, .12))
        zz = [lerp(-119, ZB-1.4, i/50) for i in range(51)]; F.tube([(s*(hf(z, 3.9)+.01), 3.9, z) for z in zz], 1, mat='grey', sq=(.04, .07)) if False else None
        for z in (-15.07, -16.86, -49.4, -51.2):
            x = hf(z, 5.0); F.lathe([(0, -.1), (.2, 0), (.24, .55), (.2, 1.05), (0, 1.15)], s*(x+.22), 4.0, z, 'y', 18, 'grey'); F.tube([(s*(x+.22), 5.0, z), (s*(x+.3), 5.55, z+.1), (s*(x+.28), 5.9, z+.15)], .09, 10, 'grey'); F.lathe([(.06, 0), (.2, .06), (.2, .22), (0, .26)], s*(x+.28), 5.85, z+.15, 'y', 14, 'grey'); F.tube([(s*x, 4.9, z-.1), (s*(x+.3), 4.9, z-.1)], .05, 6, 'grey')
        row = lambda zs, v: [side_port(F, L, s, z, v(z) if callable(v) else v, .17) for z in zs]
        row([41.2, 38.9, 36.6, 34.1, 29.0, 27.7, 25.2, 22.7, 19.2, 7.2, 5.1, 1.7, -.7, -3.2, -5.5, -7.7, -10.0, -12.5, -18.3, -22.0, -24.3, -26.7, -29.3, -31.35, -33.8, -36.2, -38.5, -39.2, -41.4, -43.6, -46.0], 5.85)
        row([112, 105.4, 103.3, 101.0, 98.9, 96.7, 94.4, 93.4, 91.0, 86.5, 84.2, 81.8, 77.0, 73.5, 68.0, 65.5, 61.0, 57.2, 54.0, 48.8, 46.2], table([(44, 5.9), (82, 6.15), (94, 6.6), (105, 7.2), (113, 7.75)])); row([105.5, 98.8, 95.7, 92.1, 88.7, 83.0, 81.8, 75.0], table([(74, 3.3), (88, 3.45), (106, 3.95)]))
        row([-57.5, -60.0, -66.0, -71.0, -74.0, -80.2, -81.3, -86.5, -91.0, -97.0, -103.5, -109.0], 4.55)
        for z in (-104, -92, -80, -66, -40, -28, 2, 20, 34, 50, 66, 82): h = 1.75; F.tube([(s*(hf(z, h+.6)-.03), h+.6, z), (s*(hf(z, h+.55)+.1), h+.5, z), (s*(hf(z, h)+.1), h, z)], .045, 6, 'grey')
        # a boat boom stowed along her side, a swinging one abaft it
        for z0, z1, v in ((32.5, 20.2, 6.35), (-62, -62, 0)):
            if z0 != z1: F.tube([(s*(hf(z, v)+.22), v, z) for z in [lerp(z0, z1, i/8) for i in range(9)]], .14, 12, 'dark'); [F.box(.3, .12, .16, s*(hf(z, v)+.1), v, z, .02, 'grey') for z in (z0-1.5, (z0+z1)/2, z1+1.5)]
        # her bower anchor, hove up to its hawse under the flare; a fairlead's shackle each side of it
        z, v = 110.6, 7.15; x = hf(z, v); nx = math.atan2(hf(z, v+1)-hf(z, v-1), 2)
        with F.at(T(s*(x+.1), v, z) @ RZ(-s*nx) @ RY(s*pi/2)):
            F.lathe([(.95, -.05), (1.0, .03), (.85, .12), (.62, .1), (.55, -.1), (0, -.1)], .3, .55, 0, 'z', 30, 'grey'); F.tube([(.35, .6, .15), (-.5, -.75, .32)], .17, 10, 'grey')
            for q in S_: F.tube([(-.35-q*.9*.5, -.72+q*.9*.34, .3), (-.35-q*.9*.5+.55, -.72+q*.9*.34+.95, .36)], .16, 10, 'grey'); F.lathe([(0, -.3), (.24, -.1), (.2, .3), (0, .45)], -.35-q*.45+.6, -.72+q*.3+1.0, .36, 'y', 10, 'grey')
            F.tube([(-1.0, -.45, .3), (.3, -1.15, .3)], .2, 12, 'grey')


def forecastle(out, L, cap):
    "her bows: the bare steel deck with two cables led from its hawses to the capstans, her bollards, hatches, breakwater and the gear about A turret"
    F = P('Forecastle'); out.append(F); on = MD
    for s in S_:
        # the hawse in her deck: a long pale lip that rises abaft it, the cable over that to its capstan
        h, w = (s*3.55, 107.6), (s*2.3, 87.4); n = 44; F.loft([[(s*(x0+d*math.cos(t)), on(x0, z)+v, z+l*math.sin(t)) for t in [2*pi*i/28 for i in range(28)]] for v, x0, z, d, l in ((-.05, 4.0, 109.0, .95, 2.3), (.16, 4.0, 109.0, .9, 2.2), (.2, 3.95, 108.9, .72, 1.95), (.02, 3.9, 109.0, .5, 1.5), (.0, 3.9, 109.0, .02, .02))], 'grey')
        solid(F, [(s*3.0, on(3, 106.9)-.05, 106.9), (s*4.4, on(4.4, 106.9)-.05, 106.9), (s*4.3, on(4, 105)-.05, 105.3), (s*3.0, on(3, 105)-.05, 105.3), (s*3.3, on(3, 107)+.5, 107.3), (s*4.0, on(4, 107)+.5, 107.3)], [(0, 1, 2, 3), (4, 5, 2, 3), (0, 1, 5, 4), (0, 3, 4), (1, 2, 5)]); F.tube([(s*4.05, on(4, 110)-.3, 110.0), (s*3.6, on(3.6, 107.6)+.5, 107.7)], .12, 10, 'canvas')
        F.cable([(lerp(h[0], w[0], i/n), on(2.6, lerp(h[1], w[1], i/n))+(.15 if i > 2 else .55-.2*i), lerp(h[1], w[1], i/n)) for i in range(n+1)]+[(s*2.3, on(2, 86.6)+.62, 86.5), (s*2.35, on(2, 86)+.6, 85.4), (s*2.4, on(2, 84)+.16, 84.2)], .12)
        # at the edge of her steel deck each cable runs over a low drum on a pale bed and down its pipe; one capstan stands between them
        for zz, l, w_ in ((85.7, 2.5, .95),): F.loft([[(s*(2.35+a*w_*k*(1.0 if b < 0 else .8)), on(2.3, zz+b*l*k)+v, zz+b*l*k) for a, b in [(math.cos(t), math.sin(t)) for t in [2*pi*i/28 for i in range(28)]]] for v, k in ((-.05, 1), (.14, 1), (.22, .92), (.22, .05))], 'grey')
        F.lathe([(.62, .15), (.62, .3), (.42, .36), (.4, .52), (.62, .6), (.62, .76), (.3, .84), (0, .84)], s*2.35, on(2.3, 85.9), 85.9, 'y', 30, 'grey'); F.lathe([(.5, .1), (.48, .34), (.32, .42), (.26, .3), (.26, .14), (0, .14)], s*2.4, on(2.4, 84.2), 84.2, 'y', 24, 'grey')
        if s > 0: cap(F, 0, 90.4, .95); F.box(2.9, .12, 2.9, 0, on(0, 90.4)+.05, 90.4, .05, 'grey')
        def boll(x, z, r=.3, g=1.15, b=True):
            y = on(x, z); F.box(1.1*r/.3, .1, g*2.1, s*x, y+.05, z, .03, 'dark') if b else None
            for e in (-g/2, g/2): F.lathe([(r*.9, 0), (r*.9, r*2.1), (r*1.12, r*2.2), (r*1.12, r*2.6), (r*.9, r*2.75), (0, r*2.75)], s*x, y+.05, z+e, 'y', 24, 'dark')
        boll(3.63, 111.8, .2, .7, False); boll(8.46, 85.8); boll(9.85, 56.6, .34, 1.5); boll(11.2, 41.8, .22, .8, False); boll(0, 102.8, .3, 1.15) if s > 0 else None
        for x, z in ((1.75, 105.4), (3.2, 101.0), (4.3, 97.4), (3.5, 94.6)): F.beam((s*x-.25, on(x, z), z-.2), (s*x+.1, on(x, z)+.42, z+.2), .12, .3, 'dark')
        # fairleads at her very bow and abreast the cables, rollers on shelves let into the deck's edge
        for z, l in ((117.0, 1.5), (118.6, .9)): x = ME(z)-.25; y = on(x, z); F.box(.55, .3, l, s*x, y+.16, z, .05, 'grey'); [F.tube([(s*x, y+.3, z+e*l*.45), (s*x, y+.55, z+e*l*.42), (s*x, y+.58, z+e*l*.14)], .1, 8, 'grey') for e in S_]
        for z in (115.0, 103.9): x = ME(z)-.1; F.lathe([(.26, -.3), (.34, -.2), (.34, .2), (.26, .3), (0, .3)], s*x, on(x, z)+.22, z, 'z', 18, 'grey'); F.tube([(s*(x+.15), on(x, z), z+.25), (s*(x+.3), on(x, z)-.5, z+.1), (s*(x+.28), on(x, z)-.5, z-.1), (s*(x+.15), on(x, z), z-.25)], .05, 6, 'dark')
        for x, z, r, h_ in ((3.9, 77.4, .42, .95), (8.3, 55.3, .3, .8), (10.6, 47.6, .3, .8)): vent_(F, s*x, on(x, z), z, r, h_)
        box_(F, s*3.6, on(3.6, 81.2), 81.2, 1.0, .3, 1.5)
        # her breakwater: a long V, its ends turned square
        q = sweep_([(ME(66.3)-.5, 66.3), (7.0, 70.7), (2.2, 73.3), (0, 73.5)], .9); k = table([(0, 1.15), (6.6, .95), (9.0, .85), (11, .5)]); F.wall([(s*x, z) for x, z in q], lambda x, z: on(x, z)-.05, lambda x, z: on(x, z)+k(abs(x)), .07, 'grey'); F.tube([(s*x, on(x, z)+k(x), z) for x, z in q], .05, 6, 'grey')
        for x, z in q[1::2]: F.push(T(s*x, on(x, z), z) @ RY(pi)); F.side([(0, 0), (.75, 0), (0, k(x)*.85)], .05, 0, mat='grey'); F.pop()
        # between A and B: the small finders on posts, a cable reel, sacks, buckets, davits over her side; her paravane on its bed
        x, z = s*6.0, 53.6; y = on(6, z); F.cyl(.45, 2.6, x, y+1.3, z, 'y', 28, .03, 'grey'); F.box(1.3, .1, .8, x, y+2.65, z, .02, 'grey'); F.lathe([(0, -1.25), (.3, -1.2), (.3, 1.2), (0, 1.25)], x, y+3.0, z+.1, 'x', 20, 'grey'); F.cyl(.3, .7, x, y+3.1, z-.35, 'y', 20, .04, 'grey')
        x, z = s*7.2, 57.0; y = on(7, z); F.lathe([(.14, -.55), (.55, -.55), (.55, -.48), (.32, -.46), (.32, .46), (.55, .48), (.55, .55), (.14, .55)], x, y+.8, z, 'x', 24, 'dark'); [F.beam((x+e, y, z-.45), (x+e, y+.8, z), .07, .07, 'grey') for e in (-.6, .6)]; [F.beam((x+e, y, z+.45), (x+e, y+.8, z), .07, .07, 'grey') for e in (-.6, .6)]; bags(F, s*8.6, on(8.6, 52.4), 52.4, 3, s*.3)
        for z, o_ in ((64.0, 1.0), (50.2, 1.0), (24.4, .9)): davit_(F, s, s*(ME(z)-.45), on(ME(z)-.4, z), z, 2.2, 1.7)
        F.lathe([(0, 41.2), (.38, 41.1), (.46, 40.8), (.46, 37.6), (.3, 36.6), (.1, 36.0), (0, 36.0)], s*10.55, on(10.5, 38.5)+.62, 0, 'z', 26, 'grey'); [F.box(1.1, .35, .22, s*10.55, on(10.5, z)+.14, z, .03, 'wood') for z in (40.2, 37.9)]
        x, z = s*10.6, 25.4; F.lathe([(.62, 0), (.66, .05), (.66, .72), (.58, .78), (.58, .1), (0, .1)], x, on(10.6, z), z, 'y', 26, 'lit'); boll2(F, s*11.9, on(11.9, 34.6), 34.6); F.cyl(.3, .55, s*10.0, on(10, 29.5)+.28, 29.5, 'x', 18, .03, 'grey')
        rail_(F, [(s*(ME(z)-.14), z) for z in [lerp(34, 120.2, i/60) for i in range(61)]], lambda x, z: MD(x, z)-.01, 1.0, 2.1); [rail_(F, [(s*(ME(z)-.14), z) for z in [lerp(u, v, i/18) for i in range(19)]], lambda x, z: MD(x, z)-.01, 1.0, 2.1) for u, v in ((-51.2, -29.4), (-24.6, 9.2))]; rail_(F, [(s*(ME(z)-.14), z) for z in [lerp(17.0, 34, i/12) for i in range(13)]], lambda x, z: MD(x, z)-.01, 1.0, 2.1)
    box_(F, 0, on(0, 95.0), 95.0, 1.3, .4, 1.6); F.box(1.04, .1, 1.28, 0, on(0, 95)+.45, 95.0, .03, 'grey'); F.lathe([(.3, 0), (.3, .1), (.14, .6), (.12, .9), (0, .95)], 0, on(0, 93.1), 93.1, 'y', 18, 'grey'); F.lathe([(.26, 0), (.26, .5), (.34, .55), (.34, .8), (0, .84)], .5, on(0, 96.8), 96.8, 'y', 18, 'grey')
    a, b = 120.7, on(0, 120.7); F.tube([(0, b-.05, a), (0, b+7.3, a-.1)], .07, 10, 'grey'); [F.rod((q*.75, b-.1, a-1.9), (0, b+2.3, a-.03), .045, 6, 'grey') for q in S_]; F.lathe([(.06, 0), (.12, .08), (0, .2)], 0, b+7.3, a-.1, 'y', 10, 'grey')


def boll2(F, x, y, z):
    "a dark fairlead of three rollers by her deck's edge"
    F.box(.8, .25, 1.9, x, y+.12, z, .06, 'dark'); [F.lathe([(.25, 0), (.25, .5), (.3, .55), (.3, .65), (0, .68)], x, y+.2, z+e, 'y', 18, 'dark') for e in (-.5, .5)]


def quarterdeck(out, lines, SHEER, ZB):
    Q = P('Quarterdeck'); out.append(Q); on = MD
    for s in S_:
        for x, z in ((4.75, -103.0), (9.95, -74.9)):
            y = on(x, z); Q.box(1.1, .1, 2.5, s*x, y+.05, z, .03, 'dark'); [Q.lathe([(.3, 0), (.3, .7), (.37, .75), (.37, .88), (.3, .93), (0, .93)], s*x, y+.05, z+e, 'y', 24, 'dark') for e in (-.6, .6)]
        for x, z in ((6.3, -69.6), (5.2, -71.9)): box_(Q, s*x, on(x, z), z, 1.0, .3, .9); Q.box(.8, .12, .7, s*x, on(x, z)+.35, z, .04, 'grey')
        for x, z, r, h in ((1.45, -98.6, .2, .6), (3.8, -83.6, .15, .6), (2.75, -84.4, .15, .6), (1.1, -106.7, .2, .6)): vent_(Q, s*x, on(x, z), z, r, h)
        for x, z in ((11.1, -65.0), (2.5, -108.4)): boll2(Q, s*x, on(x, z), z)
        for z in (-80.5, -87.6): a = s*(ME(z)-.45); g = on(ME(z)-.4, z); Q.lathe([(.24, 0), (.24, .1), (.14, .4), (.12, 1.0), (0, 1.02)], a, g, z, 'y', 16, 'grey'); Q.tube([(a, g+.9, z), (a, g+1.12, z-.4), (a-s*.2, g+1.12, z-2.0), (a-s*.5, g+.9, z-2.3)], .08, 9, 'grey')
        # a ladder down from her forecastle deck, its stand let out over the slant bulkhead
        steps(Q, (s*9.7, on(9.7, -62.6)+.02, -62.6), (s*9.4, 7.2, -59.6), .8); Q.prism(side([(9.0, -56.9), (10.5, -56.9), (10.1, -59.7), (8.6, -59.7)], s), 7.1, 7.2, 'deck')
        rail_(Q, [(s*(ME(z)-.14), z) for z in [lerp(-120.0, ZB-1.4, i/50) for i in range(51)]], lambda x, z: on(x, z)-.01, 1.0, 2.1)
    rail_(Q, [(-2.0, -120.2), (-.9, -120.75), (0, -120.9), (.9, -120.75), (2.0, -120.2)], lambda x, z: on(0, -119.5), 1.0, 1.1)
    a, b = -119.6, on(0, -119.6); Q.tube([(0, b, a), (0, b+8.7, a-1.7)], .085, 10, 'grey'); [Q.tube([(q*.85, b, a+1.7), (0, b+4.6, a-.85)], .055, 8, 'grey') for q in S_]; Q.lathe([(.07, 0), (.14, .1), (0, .22)], 0, b+8.7, a-1.7, 'y', 10, 'grey'); vent_(Q, 1.6, on(1.6, -99.5), -99.5, .42, .95); box_(Q, 3.0, on(3, -89.1), -89.1, 1.5, .45, 2.7); [Q.cube(.9, .03, .9, 3.0, on(3, -89.1)+.5, -89.1+e, 'dark') for e in (-.65, .65)]; Q.box(1.3, .12, 1.3, 1.5, on(1.5, -91.2)+.06, -91.2, .03, 'grey'); Q.lathe([(.5, 0), (.42, .3), (.3, .35), (.3, .9), (.75, 1.0), (.75, 1.1), (0, 1.12)], 1.5, on(1.5, -91.2)+.1, -91.2, 'y', 24, 'grey')


def rigging(out):
    w = P('Rigging'); out.append(w)
    def span(A, B, sag=.5, r=.012, n=10): A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], r, 4, 'rail')
    z = -37.2
    for s in S_:
        span((s*7.6, 33.92, 19.7), (s*4.7, 37.02, z), .9); span((s*1.9, 36.5, 20.7), (s*3.0, 37.02, z), 1.0); span((s*4.9, 34.0, 20.6), (s*9.0, 31.0, 16.7), .1)
        w.rod((s*2.9, 29.7, -33.6), (s*10.9, MD(11, -34)+.05, -35.0), .016, 4, 'rail'); w.rod((s*2.7, 29.7, -40.3), (s*4.0, RB+.9, -54.2), .012, 4, 'rail')
    span((0, 50.5, -37.8), (0, MD(0, -112)+.1, -112.0), 1.4); span((0, 36.9, 25.6), (0, MD(0, 95)+.1, 95.0), 1.2)


def underwater(out, L, K_, DR, FIN, rudder, bilge_keel, FR, F_):
    "her shafts in fat bossings on broad streamlined arms, as her picture has them; the blade of her deadwood, her rudder, her bilge keels"
    K = P('Keel'); K.crease = 40; out.append(K); Y = lambda h: h-DR
    for s in S_:
        for (x0, z0, y0), (x1, z1, y1), za, l in (((5.2, -61.0, Y(6.5)+.02), (6.5, -93.9, -5.25), -91.2, 3.4), ((2.2, -79.6, Y(2.75)), (2.75, -104.9, -5.85), -102.2, 2.8)):
            a, b = Vector((s*x0, y0, z0)), Vector((s*x1, y1, z1)); u = (b-a).normalized(); at = lambda z: a+u*((z-z0)/u.z); K.tube([a, b], .27, 18, 'hull')
            K.tube([tuple(at(z0+.5)), tuple(at(z0-5.0)), tuple(at(z0-8.5)), tuple(at(z0-10.0))], .44, 20, 'hull')
            c = at(za); K.loft([[tuple(c+u*q+Vector((math.cos(t)*r, math.sin(t)*r, 0))) for t in [2*pi*i/22 for i in range(22)]] for q, r in ((-3.3, .28), (-2.4, .42), (-.6, .58), (.9, .58), (1.7, .5), (2.2, .42))], 'hull', caps=True)
            for dx in ((-1.75, .9) if x1 > 3 else (-1.6, .5)):
                X = x1+dx; top = next((v for v in [c.y+.04*k for k in range(200)] if L.half(c.z, v) > X), c.y+2.5)+.25
                def ring(x, y, w, h): return [(s*x+q*h, y, c.z+e*w/2) for q, e in ((0, 1), (.5, .72), (.5, .1), (.22, -.6), (0, -1), (-.22, -.6), (-.5, .1), (-.5, .72))]
                K.loft([ring(x1, c.y, 1.9, .42), ring(lerp(x1, X, .35), lerp(c.y, top, .35), 1.45, .3), ring(lerp(x1, X, .7), lerp(c.y, top, .7), 1.5, .28), ring(X, top, 2.1, .32)], 'hull')
    m = len(FIN); hi = [(z, F_(z)) for z in (-108.4, -105, -101, -97, -92, -87, -82, -77)]; o = [(z, Y(h)) for z, h in FIN+hi]
    for q in S_: K.add([(q*(.03 if j < m else .4), y, z) for j, (z, y) in enumerate(o)], [tuple(range(len(o)))[::1 if q < 0 else -1]], 'hull')
    K.tube([(0, Y(h), z) for z, h in FIN], .07, 8, 'hull')
    rudder(K, [(-7.75, -105.9), (-6.2, -106.0), (-3.0, -107.4)], [(-7.75, -112.6), (-5.6, -113.4), (-2.35, -113.6)], .62, x=0); K.lathe([(.42, -3.4), (.42, -2.0)], 0, 0, -109.0, 'y', 22, 'hull')
    bilge_keel(K, L, -42, 38, y=lambda z: -6.3+.0011*abs(z)**1.6, d=.75)
