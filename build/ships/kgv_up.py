"""Steel Currents: Naval Battles. HMS King George V's upperworks, traced off the owner's five pictures of her (2 Jan 2027): one lens and a camera each were solved for them together off
where her guns, funnels, masts and ends stand, and the places and heights below were read through them. Plain flat plate all through: the tall tower drawn in to a flat front; the glazed
block hung out from its head with a hard corner down either side, the fluted wind screen and the low hooded compass platform over it; the long screens stepped down her sides to the two
round stands; the broad boat-shaped lamp platform; the armoured director with its trough, the two high-angle directors on their pierced pedestal; two smooth lipped funnels.
Outlines run up her port side. Metres: z from her middle, y from her waterline."""
from common import *
from usn_battleship import side
from usn_cruiser import pole, yard_on
from scharnhorst_up import at_, body, deck_, rail_, sweep, oval_, stack, hoop, ladder, steps, solid
from kurfurst_up import eye, along, arc, box_, louvre
from hood_up import plate_, both, S_, light, float_, post, lamp_, oval3
from warspite_up import panes_, line                                                           # (and with it her scuttles: a plain rim round dark glass)
import kitship
def _port(s, x, y, z, side_, r=.16):
    "her scuttles: a thin grey rim round dark glass, no more than the pictures show"
    with s.at(T(x, y, z) @ RY(kitship.SIDES[side_] if isinstance(side_, str) else side_)): s.lathe([(r+.05, -.03), (r+.05, .03), (r+.03, .045), (r, .045), (r, .012)], seg=24, mat='grey'); s.lathe([(r, .013), (0, .013)], seg=20, mat='black')
for c in [v for v in vars(kitship).values() if isinstance(v, type) and 'port' in vars(v)]: c.port = _port
def float_(p, m, w=3.1, h=1.45):
    "a Carley float: a fat grey ring bound with lashings, a slatted floor in it"
    with p.at(m):
        r = h/2-.2; o = [(s*(w/2-h/2)+r*math.cos(t), r*math.sin(t), .24) for s, t in [(1, lerp(-pi/2, pi/2, i/9)) for i in range(10)]+[(-1, lerp(pi/2, 3*pi/2, i/9)) for i in range(10)]]
        p.tube(o, .2, 12, 'grey', closed=True); n = len(o)
        for i in range(n): a, b = Vector(o[i]), Vector(o[(i+1) % n]); k = max(1, round((b-a).length/.3)); [p.tube([a+(b-a)*((j+.35)/k), a+(b-a)*((j+.62)/k)], .212, 10, 'rail') for j in range(k) if (b-a).length > .28 or i % 2]
        a, b = w-h*.72, h-.72; p.cube(a+.25, b+.1, .03, 0, 0, .12, 'dark'); [p.cube(a+.2, .06, .05, 0, lerp(-b/2, b/2, j/4), .17, 'wood') for j in range(5)]; [p.cube(.05, b, .05, lerp(-a/2, a/2, j/7), 0, .2, 'wood') for j in range(8)]
def catm(q, n=4):
    o = []
    for i in range(len(q)-1):
        a, b, c, d = q[max(0, i-1)], q[i], q[i+1], q[min(len(q)-1, i+2)]
        for j in range(n): t = j/n; o.append(tuple(.5*(2*b[k]+(c[k]-a[k])*t+(2*a[k]-5*b[k]+4*c[k]-d[k])*t*t+(3*b[k]-a[k]-3*c[k]+d[k])*t**3) for k in range(len(b))))
    return o+[q[-1]]
MD = ME = None                                                                              # her deck and its edge, lent by kgv.py
S, N1, HR, BD = 8.74, 11.85, 14.0, 11.38                                                     # the wings her upper 5.25-inch stand on; her lower house; her hangars' roof; her boat deck
HP, LB, UG, CP, DD, YP = 16.35, 18.75, 21.75, 22.2, 24.15, 26.95                               # lamp platform, lower bridge, upper gallery, compass platform, the director's deck, the high-angle directors' platform
ST, FTOP, MM = 32.2, 24.6, -43.3


def low(x, z): return MD(x, z)-.06
def scr(p, q, th=.08, lip=.045):
    "a screen along an outline whose foot and head go up and down with it: (x, z, foot, head), port and starboard; one plain plate with a rounded lip"
    n = len(q); N = []
    for i in range(n):
        a, b = q[max(0, i-1)], q[min(n-1, i+1)]; d = (b[0]-a[0], b[1]-a[1]); l = math.hypot(*d) or 1; k = (d[1]/l, -d[0]/l); N.append(k if k[0]*q[i][0]+k[1]*(q[i][1]-16) < 0 else (-k[0], -k[1]))
    for s in S_:
        p.loft([[(s*(x+e*th*k[0]), y, z+e*th*k[1]) for e, y in ((0, a), (0, b), (1, b), (1, a))] for (x, z, a, b), k in zip(q, N)], 'grey', caps=True)
        p.tube([(s*(x+.5*th*k[0]), b, z+.5*th*k[1]) for (x, z, a, b), k in zip(q, N)], lip, 6, 'grey')
def door_(p, x, y, z, w, b=.75, h=1.75):
    with p.at(T(x, y+h/2+.18, z) @ RY(w)): p.box(b, h, .07, 0, 0, .02, .1, 'grey'); p.tube([(-b/2, -h/2, .05), (b/2, -h/2, .05), (b/2, h/2, .05), (-b/2, h/2, .05)], .03, 5, 'grey', closed=True); p.cube(.05, .2, .06, b*.34, 0, .07, 'dark')
def twist(s, a): return a if s > 0 else -a
def wallm(s, a, b, t, y, off=.02):
    "a frame on a wall that runs from a to b, looking out from her, a share t along it"
    d = (b[0]-a[0], b[1]-a[1]); k = (-d[1], d[0]); m = (a[0]+b[0], (a[1]+b[1])/2-14); k = k if k[0]*m[0]+k[1]*.0 > 0 or (abs(k[0]) < 1e-6 and k[1]*m[1] > 0) else (-k[0], -k[1]); l = math.hypot(*k); k = (k[0]/l, k[1]/l)
    return T(s*(lerp(a[0], b[0], t)+k[0]*off), y, lerp(a[1], b[1], t)+k[1]*off) @ RY(math.atan2(s*k[0], k[1]))


# ---- the wings her upper 5.25-inch stand on, and her hangars -----------------------------------------------------------------------------
WF = [(8.3, -3.0), (10.7, -3.0), (13.6, -2.4), (15.0, -.9), (15.05, 2.3), (14.35, 4.7), (12.1, 7.5), (8.3, 9.6)]
WA = [(7.2, -31.6), (10.4, -31.0), (13.0, -28.2), (14.7, -24.9), (15.0, -22.4), (14.3, -20.1), (12.7, -19.6), (8.0, -19.95)]
HA = [(8.85, -3.1), (8.85, 5.0), (7.6, 9.5), (6.5, 11.9)]


def wings(out, S5):
    A = P('Shelter_Deck'); out.append(A); A.crease = 26
    for W, g in ((WF, S5[0]), (WA, S5[2])):
        for s in S_:
            o = side(W, s); A.prism(o, low, S-.1, 'grey', bottom=False, top=False); deck_(A, side([(x+(.1 if x > 9 else 0), z) for x, z in W], s), S, .12); A.lathe([(2.6, -.02), (2.6, .05), (0, .05)], s*g[0], S, g[1], 'y', 56, 'grey')
            rail_(A, [(s*(x+.0), z) for x, z in W[1:-1]], S)
    for s in S_:
        for x, z, _, a in (S5[1], S5[3]): b = MD(x, z); A.lathe([(2.6, b-.2), (2.6, b+.1), (0, b+.1)], s*x, 0, z, 'y', 56, 'grey')
        for e in (-.45, .2): A.tube([(s*(10.7+e), MD(11, 9)-.05, 9.6), (s*(10.7+e), MD(11, 9)+1.55, 9.6), (s*(10.8+e), MD(11, 9)+1.85, 9.75)], .2, 14, 'grey'); A.lathe([(.2, 0), (.36, .1), (.36, .3), (0, .46)], s*(10.8+e), MD(11, 9)+1.78, 9.8, 'y', 16, 'grey')
        steps(A, (s*11.4, MD(11, -6), -6.2), (s*10.9, S, -3.1), .75); steps(A, (s*9.6, MD(10, -16.6), -16.9), (s*9.4, S, -19.9), .75); steps(A, (s*9.7, S, 7.0), (s*9.0, 12.5, 4.6), .7)
        box_(A, s*9.5, S, -28.7, .8, .8, 1.5); box_(A, s*9.4, S, 2.4, .7, .8, 1.6)


def rounded(x, z, r, n=40): return [(x+r*math.sin(t), z+r*math.cos(t)) for t in [2*pi*i/n for i in range(n)]]
def hangars(out):
    A = P('Hangars'); out.append(A); A.crease = 26; o = both(HA); A.prism(o, low, HR-.1, 'grey', bottom=False, top=False); deck_(A, both([(x+.06, z-(.06 if z < 0 else 0)) for x, z in HA]), HR, .14)
    for s in S_:
        # the two pom-poms' rounded platforms: the fore one low on its drum, hung out from her side; the after one on her hangar's roof
        x, z = s*6.6, 7.7; pl = [(s*3.9, 5.2)]+[(x+s*3.3*math.cos(t), z+3.3*math.sin(t)) for t in [lerp(-1.25, 1.45, i/26) for i in range(27)]]+[(s*4.6, 11.3)]
        A.prism(pl[::s], 13.1, 13.34, 'grey'); [A.loft([[(x+s*r*math.cos(t)*(1 if math.cos(t) > 0 else .9), v, z+r*math.sin(t)) for t in [lerp(-1.35, 1.5, i/24) for i in range(25)]]+[(s*4.4, v, z+1.6)] for v, r in R], 'grey', caps=False) for R in (((11.6, 2.35), (12.6, 2.75), (13.12, 3.3)),)]
        q = [(x+s*3.25*math.cos(t), z+3.25*math.sin(t)) for t in [lerp(-1.1, 1.35, i/24) for i in range(25)]]; A.tube(at_(q, 13.34), .07, 7, 'grey'); rail_(A, q[::3], 13.34, .95)
        A.lathe([(0, 7.3), (.9, 7.5), (1.6, 8.0), (1.95, 8.8), (2.0, 10.0), (2.0, 12.5), (0, 12.6)], s*6.75, 0, 9.3, 'y', 40, 'grey')                                     # the round-footed drum that carries it
        x, z = s*6.1, .15; R = lambda r: [(x+s*r*math.cos(t), z+r*1.05*math.sin(t)) for t in [2*pi*i/44 for i in range(44)]]
        A.loft([[(a, v, b) for a, b in R(r)] for v, r in ((HR-.9, 2.5), (14.6, 2.62), (14.95, 2.95), (15.25, 3.05))], 'grey', caps=False); deck_(A, R(3.05)[::s], 15.24, .1); rail_(A, [v for v in R(3.0) if abs(v[0]) > 4.2], 15.24, .95)
        # the long rolls along her roof's edge, her shutters
        for z0, z1, xr, v in ((-3.0, 1.5, 8.95, 13.5),): A.rod((s*xr, v, z0), (s*xr, v, z1), .26, 16, 'grey')
        A.rod((s*2.9, 13.75, -3.35), (s*8.3, 13.75, -3.35), .3, 18, 'grey'); A.cube(5.5, 6.6, .06, s*5.6, MD(5, -3)+3.55, -3.12, 'grey')
        for e in (2.7, 8.5): A.beam((s*e, MD(5, -3), -3.18), (s*e, 13.5, -3.18), .26, .2, 'grey')
        # a small platform with its lamp out from her side, the float under it, lockers
        A.prism([(s*8.8, -2.9), (s*10.3, -2.9), (s*10.3, -.5), (s*8.8, -.5)][::s], 12.3, 12.42, 'grey'); rail_(A, [(s*8.95, -2.85), (s*10.25, -2.85), (s*10.25, -.55), (s*8.95, -.55)], 12.42); lamp_(A, s*9.6, 12.42, -1.6, s*pi/2, .36); A.beam((s*8.85, 11.1, -1.7), (s*10.1, 12.3, -1.7), .1, .1, 'grey')
        float_(A, T(s*8.87, 11.1, -1.55) @ RY(s*pi/2), 2.9, 1.5); [A.box(.6, .8, 1.0, s*9.1, v, z, .12, 'grey') for v, z in ((11.4, 3.0), (10.4, 5.4) if 0 else (12.4, 3.4))]
        door_(A, s*8.85, MD(8.8, 4), 4.2, s*pi/2) if False else None
    # the rounded house abaft her fore funnel, twin guns and a round stand on it
    h = [(3.35, -4.6), (3.5, -1.4)]+[(3.5-.9*(1-math.cos(t)), -1.4+.9*math.sin(t)) for t in [pi/2*i/6 for i in range(1, 7)]]; A.prism(both(h), HR-.05, 18.05, 'grey', bottom=False, top=False); deck_(A, both(h), 18.15, .14); rail_(A, both([(3.3, -4.5), (3.4, -1.5), (2.7, -.7)])[::1], 18.15)
    A.loft([[(a, v, b) for a, b in rounded(-1.3, -4.2, r, 36)] for v, r in ((16.9, .5), (17.9, 1.5), (18.9, 1.62))], 'grey', caps=False); deck_(A, rounded(-1.3, -4.2, 1.6, 36)[::-1], 18.35, .1); A.tube(at_(rounded(-1.3, -4.2, 1.62, 36), 18.9), .05, 6, 'grey', closed=True)
    door_(A, 1.6, HR, -4.6, pi); ladder(A, 2.6, HR+.3, 18.1, -4.6, 'z-'); A.box(1.3, .9, .9, 1.9, 18.6, -4.0, .06, 'grey')


# ---- her tower, in plain plate -----------------------------------------------------------------------------------------------------------
LH = [(7.45, 11.4), (7.45, 17.0), (7.2, 19.3), (6.5, 20.9), (4.7, 23.2), (2.0, 26.3)]                    # her lower house: a flat front, long flat sides drawn in to it
TW = [(4.55, 10.7), (4.6, 20.8), (1.62, 26.2)]                                                          # the tower over it

TU = [(3.15, 10.7), (3.3, 20.0), (1.75, 25.6)]                                                         # and its head, narrower, the screens standing out from it


def tower(out):
    B = P('Tower'); out.append(B); B.crease = 24; B.prism(both(LH), low, N1-.1, 'grey', bottom=False, top=False); deck_(B, both(LH), N1, .13); B.prism(both(TW), N1-.03, 18.2, 'grey', bottom=False); B.prism(both(TU), 18.15, UG+.3, 'grey', bottom=False)
    scr(B, [(7.45, 11.6, N1-.1, N1+.95), (7.45, 15.6, N1-.1, N1+1.0), (7.35, 17.6, N1-.1, N1+1.05), (7.0, 19.9, N1-.1, N1+1.1), (6.0, 21.6, N1-.1, N1+1.1)]); scr(B, [(6.0, 21.6, N1-.1, N1+1.1), (5.2, 22.6, N1-.1, N1+.1)])
    rail_(B, both([(5.2, 22.5), (4.6, 23.2), (1.95, 26.2)]), N1)
    for s in S_:
        b, c = (6.5, 20.9), (2.0, 26.3)
        float_(B, wallm(s, (2.0, 26.3), (4.7, 23.2), .62, 9.9, .03), 2.9, 1.45); float_(B, T(s*7.47, 10.6, 14.7) @ RY(s*pi/2), 2.9, 1.5)
        with B.at(wallm(s, (2.0, 26.3), (4.7, 23.2), .6, 8.2, .05)): B.cyl(.34, 1.3, 0, 0, .4, 'x', 22, .03, 'dark'); [B.lathe([(.5, 0), (.5, .07), (0, .07)], e, 0, .4, 'x', 20, 'grey') for e in (-.7, .64)]
        with B.at(wallm(s, (4.7, 23.2), (6.5, 20.9), .12, 9.9, .05)): B.box(.62, .95, .34, 0, .4, .15, .1, 'grey'); B.box(.62, 1.3, .34, 0, -1.5, .15, .1, 'grey')
        B.tube([(s*2.35, N1+2.6, 26.15), (s*7.9, MD(8, 20)+.5, 19.9)], .11, 12, 'grey'); ladder(B, s*4.58, N1+.3, 15.3, 18.9, 'x+' if s > 0 else 'x-'); ladder(B, s*7.47, MD(7.4, 12)+.3, N1, 12.4, 'x+' if s > 0 else 'x-')
        B.lathe([(0, 13.2), (.5, 13.35), (.72, 13.8), (.75, 15.6), (0, 15.6)], s*4.75, 0, 20.3, 'y', 26, 'grey')                                          # the round-footed pod under her lamp platform
        for y, z in ((14.6, 21.4), (14.2, 17.0), (14.2, 14.0), (17.9, 15.2), (18.0, 12.6)): eye(B, s*(4.6 if z < 20.8 else 4.27), y, z, s*(pi/2 if z < 20.8 else 1.06), .17)
        for x in (.95,): eye(B, s*x, 15.0, 26.2, 0, .16)
        eye(B, *(wallm(s, TW[1], TW[2], .5, 15.0, .01).translation), twist(s, 1.066), .17); eye(B, *(wallm(s, LH[4], LH[5], .15, 11.0, .01).translation), twist(s, .855), .16)
        box_(B, s*6.55, N1, 13.0, .9, .9, 1.1); post(B, s*3.3, 24.6, N1, N1+3.6, .17); door_(B, s*4.6, N1, 15.6, s*pi/2)
    for s in S_:                                                                            # ready-use vents on her deck before the house
        for x, z, h in ((1.0, 28.0, 1.1), (2.6, 27.6, 1.3), (4.6, 26.6, 1.4)): b = MD(x, z); B.lathe([(.26, b-.05), (.26, b+h*.55), (.55, b+h*.8), (.6, b+h), (.5, b+h+.1), (0, b+h+.16)], s*x, 0, z, 'y', 22, 'grey')


# ---- her lamp platform, like the bow of a boat each side of the tower ---------------------------------------------------------------------
LP = [(2.95, 24.0, 16.5, 17.7), (4.9, 23.8, 16.2, 17.5), (6.2, 23.25, 15.85, 17.3), (7.4, 22.3, 15.6, 17.2), (8.0, 21.0, 15.55, 17.18), (7.95, 19.5, 15.6, 17.2), (7.35, 18.1, 15.75, 17.3), (7.1, 17.55, 15.9, 18.0), (6.25, 13.9, 16.1, 18.0), (6.75, 13.1, 16.1, 18.02), (6.0, 12.3, 16.15, 18.05), (5.5, 9.4, 16.2, 18.1), (4.9, 8.3, 16.2, 18.1), (3.9, 7.9, 16.2, 18.1)]

LP = catm(LP[:8], 4)[:-1]+LP[7:]


def bridge(out):
    B = P('Bridge'); out.append(B); B.crease = 24
    for s in S_:
        q = [(x-.1, z-.03) for x, z, a, b in LP]; B.prism(side([(3.0, 10.6), (3.0, 24.4)]+q+[(4.4, 9.6)], s) if False else side(q+[(3.0, 8.0), (3.0, 20.9), (2.5, 23.9)], s), HP-.1, HP, 'grey')
        r0 = [(s*x, a, z) for x, z, a, b in LP[:28]]; r1 = [(s*max(lerp(4.6, 1.7, (z-20.8)/5.4) if z > 20.8 else 4.55, x-2.6), 14.5+.5*abs(i-14)/14, min(z, 24)*.92+1.5) for i, (x, z, a, b) in enumerate(LP[:28])]; n = len(r0)
        F = [f for i in range(n-1) for f in ((i, i+1, n+i+1, n+i),)]; B.add(r0+r1, F if s < 0 else [f[::-1] for f in F], 'grey'); None     # its belly, run in to her tower
        B.lathe([(.5, HP), (.5, HP+1.3), (0, HP+1.3)], s*6.1, 0, 13.1, 'y', 20, 'grey'); lamp_(B, s*4.3, HP+.1, 23.5, twist(s, .5), .32)
        B.box(1.7, 2.1, .12, s*5.6, HP+1.0, 22.35, .05, 'grey'); [box_(B, s*5.2, HP, z, .8, .95, 1.3) for z in (16.2, 10.4)]
    scr(B, LP)
    # the block hung out before her tower's head: flat front, flat sides, a hard corner down either side, windows right round, drawn in to its foot
    F0, F1, FZ = 1.93, 3.2, 27.8; cf = lambda y: table([(18, .02), (19.1, .02), (20.6, .24), (21.35, .27), (22, .12)])(y); w2 = lambda z: lerp(F0, F1, (FZ-z)/3.9)
    def R(k, y, zf, y1=None): c = cf(y); h = [(F1-k, 23.9, y1 or y), (w2(zf-c*1.1)-k, zf-c*1.1, y), (F0-k-c*.5, zf-c*.75, y), (F0-k-c*.8, zf, y)]; return [(x, v, z) for x, z, v in h]+[(-x, v, z) for x, z, v in h[::-1]]
    B.loft([R(.12, 18.95, FZ-.06, 18.6), R(.02, 19.1, FZ), R(0, 20.6, FZ), R(0, 21.35, FZ), R(.1, 21.95, FZ-.05)], 'grey', caps=True)
    for k in range(5): B.push(T(lerp(-1.36, 1.36, k/4), 20.95, FZ)); light(B, .53, .6); B.pop()
    panes_(B, (w2(27.4)+.02, 27.4), (w2(24.3)+.02, 24.3), 20.95, 4, .6, .6)
    # the lower bridge's screens: a closed box end, a step down, then out round the fore stand
    LG = [(2.55, 25.55, 18.95, 20.55), (3.1, 25.35, 18.95, 20.52), (3.95, 22.6, 19.0, 20.6), (4.05, 21.2, 19.0, 20.66), (4.12, 20.5, 19.0, 20.36), (4.5, 18.0, 19.05, 20.34)]; scr(B, LG)
    for s in S_:
        B.prism(side([(x-.03, z) for x, z, *_ in LG]+[(3.0, 17.5), (3.0, 20.8), (1.8, 25.3)][::1], s), 19.2, 19.3, 'grey'); B.prism(side([(4.3, 10.9), (5.3, 15.4), (5.2, 18.4), (4.0, 19.6), (3.4, 20.9)], s), 19.2, 19.3, 'grey') if 0 else None
        B.beam((s*2.76, 19.8, 25.35), (s*1.9, 19.8, 25.6), 1.6, .08, 'grey') if 0 else None
        for x, z, v0, v1, r in ((5.35, 16.85, 18.95, 20.33, 1.18), (4.95, 14.15, 20.3, 21.66, 1.22)):          # the two round stands
            B.lathe([(r*.93, v0), (r, v0+.06), (r, v1), (r-.07, v1+.03), (r-.08, v0+.3), (0, v0+.3)], s*x, 0, z, 'y', 44, 'grey'); B.lathe([(0, v0-.28), (r*.55, v0-.16), (r*.93, v0)], s*x, 0, z, 'y', 44, 'grey'); B.prism(side([(3.0, z-.8), (x, z-r*.9), (x, z+r*.9), (3.0, z+.8)], s), v0+.02, v0+.3, 'grey')
        B.lathe([(.28, HP), (.28, 20.1)], s*5.15, 0, 14.2, 'y', 20, 'grey'); B.lathe([(.26, HP), (.26, 18.8)], s*5.4, 0, 16.9, 'y', 20, 'grey')
        with B.at(T(s*3.0, 20.15, 23.2) @ RY(twist(s, 1.2))): B.cyl(.09, 2.3, 0, 1.0, 0, 'x', 12, .01, 'dark'); B.box(.5, .7, .4, 0, .55, 0, .05, 'grey')                                # a sight on its stand
        steps(B, (s*4.9, HP, 9.2), (s*4.2, 18.75, 10.9), .65); steps(B, (s*4.3, 19.3, 12.2), (s*4.0, 21.8, 10.9), .6); [box_(B, s*4.25, 19.3, z, .5, .8, .9) for z in (19.6,)]
        for y, z in ((20.6, 19.4), (20.7, 21.0)): eye(B, s*(3.3 if z < 20 else 3.05), y, z, s*pi/2, .17)
    def athw(q, y0, y1, fl): deck_(B, q, fl, .1); [plate_(B, [a, b], y0, y1) for a, b in zip(q, q[1:]+q[:1]) if min(a[1], b[1]) < 11.5]
    athw(both([(3.9, 10.3), (3.9, 12.9)]), 18.6, 20.45, 18.9)
    # the long screens of her upper bridge, a shelf for its sights half way
    U = lambda z: lerp(2.95, 4.75, (24.15-z)/12.9); Y1 = lambda z: lerp(23.15, 23.4, (24.15-z)/12.9); Y0 = lambda z: lerp(21.62, 22.0, (24.15-z)/12.9); za, zb = 19.9, 14.8
    UGs = [(2.45, 24.32, 21.62, 23.15)]+[(U(z), z, Y0(z), Y1(z)) for z in (24.15, za)]; scr(B, UGs); scr(B, [(U(z), z, Y0(z), Y1(z)-.5) for z in (za, zb)]); scr(B, [(U(z), z, Y0(z), Y1(z)) for z in (zb, 11.2)])
    scr(B, [(U(za), za, Y1(za)-.55, Y1(za)), (U(za-.35)-.5, za-.35, Y1(za)-.55, Y1(za)), (U(zb+.35)-.5, zb+.35, Y1(zb)-.55, Y1(zb)), (U(zb), zb, Y1(zb)-.55, Y1(zb))]); UGs += [(U(z), z, 0, 0) for z in (zb, 11.2)]
    for s in S_:
        V = [(s*(U(z)-e), Y1(z)-.5, z) for z in (za, za-.35, zb+.35, zb) for e in ((.02, .5) if za > z > zb else (.02,))]; B.add([(s*(U(za)-.03), Y1(za)-.52, za), (s*(U(zb)-.03), Y1(zb)-.52, zb), (s*(U(zb+.35)-.52), Y1(zb)-.52, zb+.35), (s*(U(za-.35)-.52), Y1(za)-.52, za-.35)], [(0, 3, 2, 1)[::s]], 'grey')
        for z in (18.6, 17.3, 16.0): B.lathe([(.13, 0), (.13, .1), (.07, .18), (.07, .42), (.14, .46), (.14, .66), (0, .7)], s*(U(z)-.25), Y1(z)-.52, z, 'y', 14, 'grey')
        for z in (22.6, 21.2, 13.6): B.cyl(.06, .75, s*(U(z)-.35), Y1(z)+.16, z, 'z', 10, .01, 'dark'); B.lathe([(.17, 0), (.17, .5), (0, .62)], s*(U(z)-.45), Y1(z)-.35, z-.35, 'y', 14, 'grey')
    deck_(B, both([(x-.04, z) for x, z, *_ in UGs[::-1]]), UG+.28, .12); plate_(B, [(4.5, 11.2), (-4.5, 11.2)], 22.0, 23.45)
    # the compass platform: a flanged shelf, tall flutes that throw the wind up, a flared coaming, a low hood with a glazed front on posts
    G = lambda k, y, zf=27.75, za=23.7: [(s*x, y, z) for s, x, z in ((1, 2.1+k, za), (1, 2.05+k, zf+k), (-1, 2.05+k, zf+k), (-1, 2.1+k, za))]; H_ = lambda k, y: [(s*x, y, z) for s, x, z in ((1, 2.55+k, 23.9), (1, 2.05+k, 27.75+k), (-1, 2.05+k, 27.75+k), (-1, 2.55+k, 23.9))]
    B.loft([H_(-.22, 21.9), H_(.1, 22.3), H_(.1, 22.4)], 'grey', caps=True); B.loft([H_(-.14, 22.35), G(-.12, 23.2)], 'grey', caps=False)
    B.loft([G(.0, 23.02), G(.02, 23.4), G(.08, 23.6), G(.15, 23.74), G(.08, 23.78)], 'grey', caps=True); B.tube(G(.13, 23.74), .05, 6, 'grey')
    fl = [((lerp(-2.0, 2.0, i/9), 27.7), 0, .0) for i in range(10)]+[((s*lerp(2.07, 2.5, i/8), lerp(27.45, 24.2, i/8)), s*pi/2, i/8) for s in S_ for i in range(9)]
    for (x, z), w, t in fl: B.push(T(x, 0, z) @ RY(w)); u = -.36*t; B.add([(e, v, d) for e in (-.03, .03) for v, d in ((22.38, -.2), (22.38, .13), (22.48, .1), (22.75, -.02+.4*u), (23.06, .02+u), (23.06, -.2+u))], [(0, 1, 2, 3, 4, 5), (11, 10, 9, 8, 7, 6), (7, 8, 2, 1), (8, 9, 3, 2), (9, 10, 4, 3)], 'grey'); B.pop()
    B.tube([(2.72, 22.85, 24.3), (2.28, 22.85, 28.02), (-2.28, 22.85, 28.02), (-2.72, 22.85, 24.3)], .025, 5, 'rail')
    gz = [(1.86, 23.1), (1.72, 26.9)]; B.prism(both([(x-.06, z-.05) for x, z in gz]), 23.7, 24.34, 'glass', bottom=False, top=False)
    for x, z in [(lerp(-1.72, 1.72, i/5), 26.92) for i in range(6)]+[(s*lerp(1.72, 1.86, i/4), lerp(26.9, 23.7, i/4)) for s in S_ for i in range(1, 5)]: B.beam((x, 23.72, z), (x*.985, 24.4, z-.02), .12, .12, 'grey')
    B.loft([[(x, 24.34, z), (x, 24.4, z), (c, h, z), (-c, h, z), (-x, 24.4, z), (-x, 24.34, z)] for z, x, c, h in ((27.05, 1.82, 1.6, 24.42), (26.35, 1.84, 1.1, 24.64), (23.7, 1.94, 1.25, 24.94), (22.95, 1.95, 1.3, 24.88))], 'grey', caps=True)
    B.prism(both([(1.9, 22.95), (1.88, 23.75)]), UG+.2, 24.4, 'grey', bottom=False, top=False)
    [B.beam((s*1.9, 23.0, 28.0), (s*2.9, 23.0, 28.0), .04, .04, 'grey') if s < 0 else None for s in S_]
    # the house abaft it, its roof a shelf, the director's round pedestal through it
    h = [(1.75, 20.9), (1.9, 23.0)]; B.prism(both(h), UG+.2, DD-.05, 'grey', bottom=False); deck_(B, both([(1.3, 17.2), (2.3, 18.4), (2.35, 21.4), (2.1, 23.0)]), DD, .1); B.lathe([(1.72, UG+.2), (1.72, DD-.02), (1.95, DD+.1), (1.95, DD+.38), (0, DD+.38)], 0, 0, 19.4, 'y', 52, 'grey')
    for s in S_:
        [B.add([(s*1.7, DD-.12, z), (s*2.3, DD-.12, z), (s*1.7, DD-.6, z)], [(0, 1, 2), (2, 1, 0)], 'grey') for z in (19.0,)]; door_(B, s*2.02, UG+.25, 21.9, s*pi/2) if 0 else ladder(B, s*1.9, UG+.5, DD, 22.4, 'x+' if s > 0 else 'x-')
        B.prism(side([(.5, 13.2), (2.1, 13.2), (2.35, 13.6), (2.35, 15.6), (2.0, 16.1), (.5, 16.1)], s), UG+.2, 24.45, 'grey', bottom=False); B.lathe([(.34, 22.0), (.34, 24.1), (.2, 24.3), (0, 24.35)], s*2.9, 0, 16.6, 'y', 18, 'grey'); [box_(B, s*3.4, UG+.28, z, .6, .9, 1.0) for z in (13.4,)]


# ---- her directors -----------------------------------------------------------------------------------------------------------------------
def dct_(p, y, z, fd=1, radar=True):
    "her armoured director: a round skirt, a slab-fronted house with its slits before a tall round-fronted cab, a pierced sight rack on it, the finder's fat arms out of slanted housings, the trough of her radar over all"
    with p.at(T(0, y, z) @ RY(0 if fd > 0 else pi)):
        p.lathe([(2.0, 0), (2.08, .05), (2.08, 1.0), (2.0, 1.06), (0, 1.06)], ax='y', seg=56, mat='grey')
        f = [(1.5, .6), (1.48, 2.75)]; p.loft([[(x*.98, .12, c-.0) for x, c in both(f)], [(x, .5, c) for x, c in both(f)], [(x, 1.82 if c > 1 else 2.1, c-.1*(c > 1)) for x, c in both(f)], [(x*.94, 1.92 if c > 1 else 2.25, c-.3*(c > 1)) for x, c in both(f)]], 'grey', caps=True)
        k = [(1.3, -2.0), (1.55, -1.4), (1.58, .35), (1.4, .85), (1.0, 1.15)]; p.loft([[(x*q, v, c*q) for x, c in both(k)] for v, q in ((1.0, 1), (2.95, .97), (3.06, .9))], 'grey', caps=True); p.lathe([(.42, 3.0), (.42, 3.25), (0, 3.32)], .55, 0, .2, 'y', 22, 'grey')
        for x in (-.95, -.5, .5, .95): p.cube(.2, .95, .04, x, 1.25, 2.72, 'black'); p.tube([(x-.13, .76, 2.75), (x+.13, .76, 2.75), (x+.13, 1.74, 2.68), (x-.13, 1.74, 2.68)], .03, 5, 'grey', closed=True)
        for q, a, b, v0, v1 in ((1.75, -.85, .95, 2.0, 2.75), (1.35, -.35, .7, 2.0, 3.15)):                    # the rack
            p.cube(b-a, v1-v0, .07, (a+b)/2, (v0+v1)/2, q, 'grey'); n = int((b-a)/.42); [p.cube(.2, .16, .02, a+(b-a)*(i+.5)/n, v1-.22-.32*j, q+.045, 'black') for i in range(n) for j in range(2)]; [p.cube(.06, v1-v0, .5, e, (v0+v1)/2, q-.25, 'grey') for e in (a, b)]
        for s in S_:
            p.loft([[(s*x, v, c) for v, c in ((.18, -.55), (.18, .75), (1.02, .75), (1.02, -.55))] for x in (1.3, 2.2)]+[[(s*2.75, v, c) for v, c in ((.4, -.25), (.4, .6), (.98, .6), (.98, -.25))]], 'grey', caps=True)
            p.lathe([(.33, 0), (.33, .75), (.38, .8), (.38, 1.2), (.3, 1.33), (0, 1.36)], s*2.6, .62, .2, 'x' if s > 0 else '-x', 30, 'grey'); p.push(T(s*3.6, .62, .56)); p.cube(.28, .28, .02, 0, 0, .03, 'black'); p.pop(); p.rungs(s*2.06, .1, 1.0, -.3, 'x+' if s > 0 else 'x-', .4, .3, .06); p.rungs(s*1.5, .7, 1.95, 1.9, 'x+' if s > 0 else 'x-', .4, .3, .08)
        if radar:
            tr = [(.5*math.cos(t)-.1, .44*math.sin(t)) for t in [lerp(pi/2, 3*pi/2, i/12) for i in range(13)]]+[(.15, -.44), (.15, .44)]; p.loft([[(x, 3.85+b, .6+a) for a, b in tr] for x in (-2.85, 2.85)], 'grey', caps=True); p.cube(5.5, .74, .03, 0, 3.85, .77, 'grey'); [p.beam((x, 3.4, .78), (x, 4.3, .78), .06, .05, 'grey') for x in (-2.8, -1.4, 0, 1.4, 2.8)]
            for e in (-.35, .35): p.tube([(e, 3.0, .2), (e*.3, 3.45, .55)], .05, 8, 'grey'); p.tube([(e, 3.0, .8), (e*.3, 3.45, .6)], .045, 8, 'grey')
def hacs_(p, x, y, z, yaw=0.0, fd=1):
    "her high-angle director: a long deep tub, high round its crew aft, a lower drum forward, open under hoops, the finder's arms through its head, five fishbones over all"
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(1.25, -.2), (1.25, .02), (0, .02)], ax='y', seg=40, mat='grey')
        def rr(w, a, b, c, v, n=7): return [(sx*(w-c)+c*math.cos(t), v, (b-c if sz > 0 else a+c)+c*math.sin(t)) for sx, sz, t0 in ((1, 1, 0), (-1, 1, pi/2), (-1, -1, pi), (1, -1, 3*pi/2)) for t in [t0+pi/2*i/n for i in range(n+1)]]
        K = lambda q, v: rr(1.5*q, -2.3*q, .95*q, .75*q, v); p.loft([K(.96, 0), K(1, .12), K(.99, 2.2), K(.95, 2.38), K(.9, 2.4), K(.88, 2.0)], 'grey', caps=True)
        J = lambda q, v: rr(1.32*q, .2, .9+1.55*q, .9*q, v); p.loft([J(.95, 0), J(1, .12), J(1.02, 1.28), J(.97, 1.36), J(.93, 1.36), J(.9, 1.1)], 'grey', caps=True)
        for s in S_: p.lathe([(.3, 0), (.3, .3), (.17, .42), (.17, 1.0), (.24, 1.05), (.24, 1.3), (0, 1.33)], s*1.4, 1.6, .55, 'x' if s > 0 else '-x', 22, 'grey')
        p.box(1.6, .55, .8, 0, 1.45, 1.1, .08, 'grey'); [p.box(.34, .34, .3, e, 1.75, 1.45, .05, 'grey') for e in (-.55, .1, .6)]; p.cyl(.2, 2.2, 0, 1.62, .55, 'x', 18, .02, 'grey')
        for e in (-1.0, -.35, .35, 1.0): p.tube([(e, 1.32+1.25*math.sin(t)**.8, .9-1.35*math.cos(t)) for t in [pi*i/12 for i in range(1, 12)]], .045, 6, 'grey')
        for c, v in ((.55, 2.55), (1.5, 2.4)): p.rod((-1.0, v, c), (1.0, v, c), .035, 6, 'grey')
        for e in (-1.0, -.5, 0, .5, 1.0): p.rod((e, 3.25, -1.5), (e, 3.25, 1.9), .03, 5, 'grey'); [p.rod((e, 3.25-.28*k, c), (e, 3.25+.28*k, c), .018, 4, 'grey') for c, k in ((1.8, .7), (1.35, .8), (.9, .85), (.45, .95), (0, 1.0), (-.5, 1.05), (-1.0, 1.1))]
        [p.rod((-1.3, 3.02, c), (1.3, 3.02, c), .032, 5, 'grey') for c in (-1.2, .5)]; [p.rod((a*1.0, 2.35, -1.2+.9*(c > 0)), (a*(1.1 if c < 0 else .5), 3.05, c), .035, 5, 'grey') for a in S_ for c in (-1.2, .5)]


def tops(out):
    B = P('Directors'); out.append(B); B.crease = 28; dct_(B, DD+.36, 19.4)
    # the pierced pedestal, flared fore, aft and to both sides into the platform her high-angle directors stand on
    # two legs either side of a tall oval opening on her middle line, drawn together over it and flared out to both sides, fore and aft
    PL = [(0, 15.5), (2.4, 15.3), (4.6, 14.9), (5.75, 13.4), (5.75, 11.6), (4.6, 10.0), (1.5, 7.8), (0, 7.8)]; lo = [(0, 13.25), (1.3, 13.25), (2.0, 13.1), (2.1, 12.8), (2.1, 11.7), (2.0, 11.35), (1.3, 11.2), (0, 11.2)]
    hx = lambda v: .72*math.sqrt(max(0, 1-((v-25.1)/1.25)**2)); Y_ = [UG+.2, 23.6]+[25.1-1.25*math.cos(pi*i/20) for i in range(21)]+[26.66, YP-.02]; kf = lambda v: table([(0, 0), (24.0, 0), (24.8, .1), (25.3, .24), (25.8, .46), (26.35, .8), (26.66, .97), (27, 1)])(v)
    for s in S_: R_ = [[(s*max(hx(v), lerp(a, c, kf(v))), v, lerp(b, d, kf(v))) for (a, b), (c, d) in zip(lo, PL)] for v in Y_]; B.loft(R_ if s > 0 else [q[::-1] for q in R_], 'grey', caps=True)
    PL = PL[1:-1][::-1]; deck_(B, both(PL), YP, .1)
    for s in S_: hacs_(B, s*3.95, YP+.15, 12.9, twist(s, .22)); rail_(B, [(s*1.6, 7.9), (s*3.6, 9.5)], YP)
    B.lathe([(1.0, YP), (.66, YP+1.7), (.66, 29.0)], 0, 0, 12.2, 'y', 30, 'grey'); B.lathe([(.7, 28.85), (1.32, 29.0), (1.45, 30.3), (1.38, 30.34), (1.3, 29.2), (0, 29.2)], 0, 0, 12.3, 'y', 44, 'grey'); ladder(B, 0, YP+.2, 30.1, 11.45, 'z-'); lamp_(B, 0, 29.3, 12.3, 0, .3)
    ladder(B, 0, UG+.4, 26.3, 12.2, 'z+')


# ---- her foremast ------------------------------------------------------------------------------------------------------------------------
def fm(y): return lerp(8.45, 7.55, (y-13)/17) if y < 30 else lerp(7.55, 6.65, (y-30)/12.3)
def foremast(out):
    M_ = P('Foremast'); out.append(M_); M_.crease = 28; M_.tube([(0, HR-.1, fm(13)), (0, 29.9, fm(30))], .48, 28, 'grey'); M_.tube([(0, 29.8, fm(30)), (0, ST, fm(ST)), (0, 42.2, fm(42.2))], [.5, .46, .32] if 0 else .42, 26, 'grey')
    M_.lathe([(.55, 27.5), (1.1, 27.75), (1.18, 29.6), (1.3, 29.66), (1.3, 29.78), (0, 29.78)], 0, 0, fm(29)-.35, 'y', 36, 'grey')
    for s in S_:
        M_.tube([(s*3.75, HR-.1, 4.5), (s*3.43, 16.1, 4.75), (s*.6, 28.6, fm(28)-.7)], .36, 22, 'grey'); M_.tube([(s*.5, 29.2, 6.2), (s*1.25, ST+.15, 3.6), (s*.25, 39.4, fm(39)-.2)], .15, 14, 'grey'); M_.tube([(s*.9, 29.0, 8.0), (s*2.4, YP, 9.0)], .14, 10, 'grey')
        M_.tube([(s*1.25, ST+.15, 3.6), (s*1.2, ST-.1, 6.6)], .09, 8, 'grey'); M_.tube([(s*.72, 36.0, 5.2), (0, 36.0, fm(36))], .08, 8, 'grey')
    M_.lathe([(.66, 18.3), (.66, 20.05), (.6, 20.08), (.58, 18.5), (0, 18.5)], 0, 0, fm(19)+.95, 'y', 26, 'grey')
    # the star its office stands on: long tapered brackets off the mast, a railed floor over them
    zc = 8.55; o = [(r*math.sin(t), zc+r*math.cos(t)) for t, r in [(2*pi*i/8+pi/8, 2.05 if i not in (1, 6) else 2.35) for i in range(8)]]; deck_(M_, o, ST, .1)
    for i in range(8): x, z = o[i]; r = math.dist((x, z), (0, fm(31))); M_.push(T(0, ST-.1, fm(31)) @ RY(math.atan2(x, z-fm(31)))); M_.side([(.25, 0), (r+.35, 0), (r+.35, -.12), (.25, -1.75)], .09, 0, mat='grey'); M_.pop(); a, b = o[i], o[(i+1) % 8]; None
    mid = lambda i: ((o[i][0]+o[(i+1) % 8][0])*.33, zc+(o[i][1]+o[(i+1) % 8][1]-2*zc)*.33); M_.loft([[(.34*math.sin(2*pi*(j+1)/16), ST-1.75, fm(31)+.34*math.cos(2*pi*(j+1)/16)) for j in range(16)], [(q[0]*.98, ST-.13, q[1]) for i in range(8) for q in (o[i], mid(i))]], 'grey', caps=True); rail_(M_, o, ST, 1.0, 1.1, closed=True)
    M_.lathe([(1.42, ST), (1.42, 34.25), (1.95, 34.3), (1.95, 34.4), (0, 34.4)], 0, 0, 9.25, 'y', 40, 'grey'); M_.lathe([(1.2, 34.4), (1.2, 36.95), (1.24, 37.0), (0, 37.15)], 0, 0, 9.25, 'y', 40, 'grey'); M_.lathe([(1.22, 35.5), (1.22, 36.75)], 0, 0, 9.25, 'y', 40, 'dark')
    for i in range(12): a = 2*pi*i/12; M_.beam((1.24*math.cos(a), 34.5, 9.25+1.24*math.sin(a)), (1.24*math.cos(a), 36.95, 9.25+1.24*math.sin(a)), .05, .05, 'grey')
    [M_.ring(1.245, .035, 0, v, 9.25, 'y', 36, 5, 'grey') for v in (35.5, 36.75)]; rail_(M_, [(1.9*math.sin(t), 9.25+1.9*math.cos(t)) for t in [2*pi*i/10 for i in range(10)] if 9.25+1.9*math.cos(t) > 8.0 or abs(math.sin(t)) > .6], 34.4, .95, 1.1); ladder(M_, .6, ST+.3, 34.3, 10.52, 'z+') if 0 else None
    yard_on(M_, 33.9, 7.0, 5.9, .1); yard_on(M_, 40.2, fm(40)-.2, 2.7, .13); M_.rod((-4.3, 40.2, fm(40)-.2), (4.3, 40.2, fm(40)-.2), .045, 6, 'grey'); [M_.rod((s*4.3, 39.3, fm(40)-.2), (s*4.3, 41.1, fm(40)-.2), .035, 5, 'grey') for s in S_]; [M_.box(.14, .26, .14, s*5.75, 34.15, 7.0, .03, 'white') for s in S_]
    for v, r in ((38.9, .8), (37.9, .7)): M_.rod((0, v, fm(v)), (0, v+.15, fm(v)+r+.3), .07, 8, 'grey')
    # the frame at its head, the two poles her aerials stand on
    a, b = fm(41), 8.75
    for s in S_: M_.tube([(s*.3, 41.9, a), (s*.3, 42.2, b), (s*.3, 41.0, b), (s*.3, 40.9, a)], .07, 8, 'grey'); M_.rod((s*.3, 41.0, (a+b)/2), (s*.3, 42.1, (a+b)/2), .06, 8, 'grey')
    pole(M_, (0, 41.0, b), (0, 46.4, b), table([(41, .09), (44, .07), (46.4, .035)])); M_.box(.5, .5, .5, 0, 43.9, b, .05, 'grey'); M_.rod((-.8, 45.4, b), (.8, 45.4, b), .03, 5, 'grey'); [M_.rod((e, 44.9, b), (e, 45.9, b), .025, 4, 'grey') for e in (-.25, .25)]
    M_.lathe([(0, 41.0), (.45, 41.1), (.5, 41.4), (.85, 41.5), (.85, 41.58), (0, 41.58)], 0, 0, 5.75, 'y', 24, 'grey'); M_.tube([(0, 41.3, fm(41)), (0, 41.3, 5.8)], .14, 10, 'grey'); pole(M_, (0, 41.5, 5.75), (0, 47.4, 5.75), table([(41.5, .09), (44, .08), (47.4, .04)])); M_.box(.4, .6, .4, 0, 42.9, 5.75, .08, 'grey')
    for v in (44.3, 46.7): [M_.rod((-1.5, v+e, 5.75+d), (1.5, v+e, 5.75+d), .025, 4, 'grey') for d, e in ((-.45, 0), (.45, 0))]; M_.rod((0, v, 5.2), (0, v, 6.3), .03, 5, 'grey')


# ---- her funnels: smooth, a heavy rolled lip, a low cage ------------------------------------------------------------------------------------
def caps(w, l, z, y, n=14): r = w; return [(c[0], y, c[1]) for c in [(r*math.cos(t), z+(l-r)+r*math.sin(t)) for t in [pi*i/n for i in range(n+1)]]+[(r*math.cos(t), z-(l-r)+r*math.sin(t)) for t in [pi+pi*i/n for i in range(n+1)]]]
def funnels(out, LAMPS):
    B = P('Funnels'); out.append(B); B.crease = 30
    for k, (z, w, l, y0) in enumerate(((.5, 1.74, 3.1, HR), (-23.45, 1.76, 3.3, BD))):
        O = lambda d, v, dz=0.0: caps(w+d, l+d, z+dz, v)
        B.loft([O(0, y0-.05), O(0, FTOP-.62), O(.07, FTOP-.6), O(.24, FTOP-.52), O(.3, FTOP-.36), O(.28, FTOP-.18), O(.16, FTOP-.04), O(.02, FTOP), O(-.1, FTOP-.08), O(-.12, FTOP-2.4)], 'grey', caps=False); q = O(-.11, FTOP-1.5); m = len(q); B.add(q, [tuple(range(m)), tuple(range(m))[::-1]], 'black'); B.loft([O(.245, FTOP-.53), O(.31, FTOP-.36), O(.285, FTOP-.17)], 'dark', caps=False)
        o = O(.06, FTOP+.62); B.tube(o, .03, 5, 'grey', closed=True); [B.rod(O(.06, FTOP-.05)[i], o[i], .026, 5, 'grey') for i in range(0, m, 4)]                   # the low rail of her cage
        for a, h in ((-.5, 1.25), (.75, 1.2)): B.cyl(.2, 2.6, -.5, FTOP+h-1.3, z+a, 'y', 20, .01, 'grey'); B.lathe([(.16, 0), (0, 0)], -.5, FTOP+h+.006, z+a, 'y', 16, 'black')
        for s in S_: [eye(B, s*w, 22.3, z-.5+e, s*pi/2, .27) for e in ((0,) if k else (-.35, .35))]; ladder(B, s*1.3, y0+.3, FTOP-.9, z-l-.0+.35, 'z-') if s > 0 else None
        for s in S_: [B.tube([(s*(w-.02), FTOP-.7, z+e), (s*(w+.16), FTOP-.78, z+e)], .05, 6, 'grey') for e in (-2.1, 0, 2.1) if abs(e) < l-w+1]
        if k:
            # a boat-shaped half platform either side with its great lamp, a fat bent pipe under it, a railed walk round abaft
            v = 18.55
            for s in S_:
                q = [(1.6, -19.9), (2.9, -20.3), (4.1, -21.4), (4.75, -23.0), (4.7, -24.6), (3.9, -25.3), (2.0, -25.4)]; u = [(s*x, c) for x, c in q]; B.prism(side(q+[(1.9, -22.5)], s), v-.1, v, 'grey')
                hh = [1.75, 1.7, .75, .55, .5, .45, .4]; B.loft([[(x, v-.5, c), (x, v+h, c), (x*.985, v+h, c-.0*s+.06), (x*.985, v-.5, c+.06)] for (x, c), h in zip(u, hh)], 'grey', caps=True); B.add([(x, v-.5, c) for x, c in u]+[(s*lerp(1.95, 2.0, i/6), v-1.55, lerp(-20.9, -24.6, i/6)) for i in range(7)], [f for i in range(6) for f in ((i, i+1, 8+i, 7+i), (7+i, 8+i, i+1, i))], 'grey')
                LAMPS.append((3.45, v, -23.3, 1)) if s > 0 else None
                B.tube([(s*2.75, v-.4, -23.0), (s*2.75, 16.6, -23.0), (s*2.35, 14.2, -24.4), (s*2.3, BD, -24.45)], .34, 18, 'grey'); B.tube([(s*2.15, v, -24.9), (s*2.3, 20.8, -24.95), (s*2.5, 21.5, -25.2), (s*2.35, 21.75, -25.9), (s*1.9, 21.75, -26.4)], .09, 9, 'grey')
            w_ = [(1.95, -25.3), (2.75, -25.9), (2.6, -27.0), (1.5, -27.9)]; deck_(B, both([(1.5, -25.0)]+w_[1:]) if 0 else both(w_[::-1]), v, .1); rail_(B, both([(2.7, -25.6), (2.6, -27.0), (1.45, -27.85)][::-1])[::1], v) if 0 else rail_(B, [(2.7, -25.7), (2.55, -27.0), (1.45, -27.85), (-1.45, -27.85), (-2.55, -27.0), (-2.7, -25.7)], v)
        else:
            for s in S_: B.tube([(s*(w+.18), HR, z+1.7), (s*(w+.18), 21.0, z+1.7)], .14, 12, 'grey')


# ---- her after superstructure ------------------------------------------------------------------------------------------------------------
AF = [(1.0, -51.1), (6.55, -44.0), (8.3, -27.5), (8.7, -19.9)]


def after(out):
    B = P('After_Superstructure'); out.append(B); B.crease = 26; o = both(AF); B.prism(o, low, BD-.1, 'grey', bottom=False, top=False); deck_(B, o, BD, .13)
    for s in S_:
        for (a, b), t, y in (((AF[1], AF[0]), .23, 9.3), ((AF[1], AF[0]), .68, 9.3), ((AF[1], AF[2]), .17, 9.3)): float_(B, wallm(s, a, b, t, y, .03), 2.9, 1.5)
        with B.at(wallm(s, AF[1], AF[0], .3, 7.3, .05)): B.cyl(.34, 1.2, .9, .4, .4, 'x', 22, .03, 'dark'); [B.lathe([(.5, 0), (.5, .07), (0, .07)], .9+e, .4, .4, 'x', 20, 'grey') for e in (-.66, .6)]
        for (x, z), a in (((4.6, -44.9), .9), ((2.9, -47.2), .9)):                            # her floats laid flat on the edge of its deck
            with B.at(T(s*x, BD+.02, z) @ RY(twist(s, a)) @ RX(-pi/2)): float_(B, T(0, 0, 0), 3.0, 1.45)
            with B.at(T(s*x, BD+.42, z) @ RY(twist(s, a)) @ RX(-pi/2)): float_(B, T(0, 0, 0), 3.0, 1.45)
        rail_(B, [(s*8.65, -20.1), (s*8.25, -27.5), (s*6.5, -43.9), (s*5.8, -44.9)], BD); ladder(B, s*6.72, MD(6.7, -42)+.3, BD, -42.3, 'x+' if s > 0 else 'x-')
        for t in (.06, .5, .72, .88): eye(B, *(wallm(s, AF[2], AF[1], t, 9.7, .01).translation), s*1.48, .17)
        for z in (-36.5, -38.6, -40.2): x = lerp(8.3, 6.55, (-27.5-z)/16.5)+.45; b = MD(x, z); B.tube([(s*x, b, z), (s*x, b+1.7, z), (s*(x+.1), b+2.0, z)], .18, 12, 'grey'); B.lathe([(.18, 0), (.3, .08), (.3, .26), (0, .36)], s*(x+.1), b+1.95, z, 'y', 14, 'grey')
        door_(B, s*2.6, MD(3, -20), -19.9, 0); [eye(B, s*x, 9.8, -19.9, 0, .17) for x in (4.2, 6.6)]; box_(B, s*5.0, BD, -21.0, 1.5, .9, .9)
    # the tall block under her after high-angle directors, one either side of it; the round lookout tower abaft them
    h = [(1.15, -46.4), (2.95, -41.9), (2.95, -41.2)]; B.prism(both(h), BD-.02, 16.0, 'grey', bottom=False); deck_(B, both([(1.25, -46.5), (3.05, -42.0), (3.05, -41.1)]), 16.05, .1)
    for s in S_: float_(B, T(s*2.08, 14.5, -44.15) @ RY(twist(s, 1.95)), 2.7, 1.35); door_(B, s*1.9, BD, -44.55, twist(s, 1.95)); eye(B, s*2.78, 14.6, -42.35, twist(s, 1.95), .15)
    for s in S_: B.loft([[(s*2.8+s*a*math.cos(t)*1.2, v, -42.8+1.5*a*math.sin(t)) for t in [pi*i/12-pi/2 for i in range(13)]] for v, a in ((15.0, .35), (15.5, .85), (15.95, 1.0))], 'grey', caps=True); hacs_(B, s*3.3, 16.1, -42.8, pi-twist(s, .75))
    B.lathe([(1.2, 15.0), (1.42, 15.9), (1.46, 16.4), (1.46, 18.1), (1.65, 18.4), (1.65, 19.55), (1.59, 19.6), (1.54, 18.7), (0, 18.7)], 0, 0, -45.3, 'y', 48, 'grey')
    solid(B, [(s*x, v, z) for v, x, z in ((18.6, 1.1, -46.4), (18.85, 1.2, -47.9), (19.55, 1.1, -46.4), (19.55, 1.3, -48.1)) for s in S_], [(0, 1, 3, 2), (4, 5, 7, 6), (2, 3, 7, 6), (0, 2, 6, 4), (1, 3, 7, 5)])
    with B.at(T(0, 18.85, -45.3) @ RY(pi)): B.box(1.6, .9, .9, 0, .5, 0, .08, 'grey'); [B.tube([(e, .9+1.1*math.sin(t), 1.0*math.cos(t)) for t in [pi*i/10 for i in range(11)]], .045, 6, 'grey') for e in (-.8, 0, .8)]; [B.rod((e, 2.2, -1.0), (e, 2.9, 1.0), .03, 5, 'grey') for e in (-.8, -.4, 0, .4, .8)]; [B.rod((-1.0, 2.2+.35*(c+1), c), (1.0, 2.2+.35*(c+1), c), .02, 4, 'grey') for c in (-.9, -.5, -.1, .3, .7)]
    B.lathe([(1.95, BD-.02), (1.95, 13.0), (0, 13.0)], 0, 0, -48.6, 'y', 48, 'grey') if 0 else B.lathe([(1.62, BD-.02), (1.66, 12.2), (1.72, 13.55), (1.6, 13.62), (0, 13.62)], 0, 0, -48.6, 'y', 48, 'grey')
    with B.at(T(0, 13.62, -48.6) @ Matrix.Diagonal((.74, .92, .74, 1))): dct_(B, 0, 0, -1, False)


def hull_(B, x, y, z, L_, W_, H_, yaw, mat='grey', top='wood', full=0.0):
    "a boat's hull of plain strakes, her gunwale, her deck; `full` how square her stern is"
    n, m = 24, 7
    def at(t, u): k = max(0, t); j = max(0, -t); return W_/2*(1-.97*k**2.5)*(1-(.34-.2*full)*j**3)*(math.sin(pi/2*min(1, 1.08*u))**.6 if u else .05), lerp(.5*k**4*H_, H_*(1+.2*k*k), u), t*L_/2-.05*L_*(1-u)*k**3
    R = [[at(-1+2*i/n, j/m) for j in range(m+1)] for i in range(n+1)]; w = m+1
    for s in S_: B.add([(s*a, b, c) for r in R for a, b, c in r], [((i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j) if s > 0 else (i*w+j, (i+1)*w+j, (i+1)*w+j+1, i*w+j+1)) for i in range(n) for j in range(m)], mat); B.tube([(s*r[-1][0], r[-1][1], r[-1][2]) for r in R], .06, 6, 'wood'); B.tube([(s*(r[-3][0]+.01), r[-3][1], r[-3][2]) for r in R], .03, 5, 'white')
    B.add(list(R[0])+[(-a, b, c) for a, b, c in R[0]], [(j+1, j, w+j, w+j+1) for j in range(m)], mat); return R, (lambda t: at(t, 1)[0]), (lambda t: at(t, 1)[1])
def cabin(B, hw, hy, L_, t0, t1, h, k=.8, rake=.3, win=2, mat='white'):
    "a white cabin with a cambered roof between two shares of her length, dark lights along it"
    z0, z1 = t0*L_/2, t1*L_/2; a, b = hw(t0)*k, hw(t1)*k; y = min(hy(t0), hy(t1))-.1; R = []
    for z, w, e in ((z0, a, 0), (z0+.05, a, h), (z1-rake, b*.95, h), (z1, b, 0)): R.append((z, w, e))
    sec = lambda w, e: [(-w, y), (-w*.94, y+e*.82), (-w*.6, y+e*.97), (0, y+e*1.03), (w*.6, y+e*.97), (w*.94, y+e*.82), (w, y)]
    B.loft([[(x, v, z) for x, v in sec(w, max(e, .12))] for z, w, e in R], mat, caps=True)
    for s in S_:
        for i in range(win): t = (i+.5)/win; z = lerp(z0+.3, z1-rake-.25, t); w = lerp(a, b*.95, (z-z0)/(z1-rake-z0))*.975; B.push(T(s*(w+.0), y+h*.48+.06, z) @ RY(s*(pi/2+math.atan2(a-b*.95, z1-rake-z0)*-1))); B.cube(min(.95, (z1-z0)/win*.62), .34, .05, 0, 0, .02, 'black'); B.pop()
    for e in (-.5, .5): B.push(T(e*b*.85, y+h*.55+.05, z1-rake*.52) @ RX(-math.atan2(rake, h)*1.0)); B.cube(b*.66, h*.42, .06, 0, 0, .04, 'black'); B.pop()
def motorboat(B, x, y, z, yaw, L_=13.7, W_=3.5, H_=1.75):
    "one of her big cabin boats: grey strakes, scrubbed decks, a wheelhouse and long cabin forward, a well, a second cabin aft"
    with B.at(T(x, y, z) @ RY(yaw)):
        R, hw, hy = hull_(B, 0, 0, 0, L_, W_, H_, 0, 'grey', full=1.0); n = len(R); B.add([(s*r[-1][0]*.98, r[-1][1]-.03, r[-1][2]) for r in R for s in S_], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n-1)], 'wood')
        cabin(B, hw, hy, L_, .3, .64, 1.1, .82, .9, 1); cabin(B, hw, hy, L_, .18, .44, 1.85, .8, .6, 1); cabin(B, hw, hy, L_, -.22, .2, 1.2, .84, .1, 2); cabin(B, hw, hy, L_, -.76, -.36, 1.05, .8, .3, 2)
        for t in (-.29,): B.cube(2*hw(t)*.78, .04, .1*L_/2, 0, H_-.3, t*L_/2, 'wood')
        for s in S_: [B.tube([(s*hw(t)*.8, H_, t*L_/2), (s*hw(t)*.8, H_+.85, t*L_/2), (s*hw(t)*.8, H_+.85, (t-.09)*L_/2), (s*hw(t)*.8, H_, (t-.09)*L_/2)], .03, 5, 'brass') for t in (-.25,)]
        B.rod((0, H_, L_*.42), (0, H_+1.5, L_*.44), .03, 5, 'white'); B.lathe([(.16, 0), (.16, .28), (0, .34)], 0, H_+1.45, .28*L_/2, 'y', 14, 'white')
def picket(B, x, y, z, yaw, L_=8.4, W_=2.3, H_=1.15):
    with B.at(T(x, y, z) @ RY(yaw)):
        R, hw, hy = hull_(B, 0, 0, 0, L_, W_, H_, 0, 'grey', full=.6); n = len(R); B.add([(s*r[-1][0]*.98, r[-1][1]-.03, r[-1][2]) for r in R for s in S_], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n-1)], 'wood')
        cabin(B, hw, hy, L_, .12, .52, .7, .78, .45, 1); cabin(B, hw, hy, L_, -.18, .2, 1.05, .74, .35, 1); cabin(B, hw, hy, L_, -.78, -.42, .8, .7, .1, 1)
def pulling(B, x, y, z, yaw, L_, W_, H_, mat='grey'):
    "one of her open boats: thwarts, stringers, oars laid along them"
    with B.at(T(x, y, z) @ RY(yaw)):
        R, hw, hy = hull_(B, 0, 0, 0, L_, W_, H_, 0, mat); n = len(R); q = [(s*r[2][0]*.9, r[2][1]+.06, r[2][2]) for r in R for s in S_]; B.add(q, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(n-1)], 'wood'); w = len(R[0])
        for s in S_: B.add([(s*a*.97, b+.01, c*.99) for r in R for a, b, c in r], [((i*w+j, (i+1)*w+j, (i+1)*w+j+1, i*w+j+1) if s > 0 else (i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j)) for i in range(n-1) for j in range(2, w-1)], 'wood')
        for t in [-.72+.24*i for i in range(7)]: B.box(2*hw(t)*.95, .06, .26, 0, H_*.82, t*L_/2, .01, 'wood')


def boats(out):
    B = P('Boats'); out.append(B); D = BD
    def crib(x, z, l, b, h, yw):
        with B.at(T(x, 0, z) @ RY(yw)):
            for e in (-.3, .02, .32): B.box(b*.8, .36, .22, 0, D+.18, l*e, .02, 'grey'); [B.beam((s*b*.36, D+.05, l*e), (s*b*.47, D+h*.72, l*e), .12, .12, 'grey') for s in S_]
    for x, z, yw in ((6.15, -32.6, .03), (2.55, -31.4, .03), (-3.2, -32.0, -.02)): motorboat(B, x, D+.42, z, yw); crib(x, z, 13.7, 3.5, 1.75, yw)
    pulling(B, -6.75, D+.45, -32.6, -.06, 13.2, 3.4, 1.7); crib(-6.75, -32.6, 13.2, 3.4, 1.7, -.06); pulling(B, -6.7, D+1.95, -32.6, -.06, 9.6, 2.3, .95)                        # her launch with a cutter in it
    picket(B, 5.1, D+.45, -40.75, 1.28, 7.8); crib(5.1, -40.75, 7.8, 2.3, 1.1, 1.28); picket(B, -5.0, D+.45, -40.7, -1.5, 7.8); crib(-5.0, -40.7, 7.8, 2.3, 1.1, -1.5); pulling(B, -.25, D+.4, -38.2, .0, 5.2, 1.7, .7) if 0 else None
    # the hooded trunk amid them
    B.box(2.0, 2.5, 2.2, -.3, D+1.2, -35.6, .3, 'grey'); B.cube(1.5, 1.3, .05, -.3, D+1.0, -34.48, 'dark'); pulling(B, -.3, D+.35, -30.9, 0, 6.6, 1.8, .8, 'wood')


def mainmast(out):
    M_ = P('Mainmast'); out.append(M_); M_.crease = 28; zt = MM+.9; M_.tube([(0, 16.0, zt), (0, 28.9, zt)], .36, 24, 'grey')
    for s in S_: M_.tube([(s*2.45, BD, -38.6), (s*.3, 27.2, zt+.35)], .25, 20, 'grey'); M_.tube([(s*1.55, 18.1, -39.75), (0, 18.6, zt)], .13, 10, 'grey')
    M_.tube([(1.55, 18.1, -39.75), (-1.55, 18.1, -39.75)], .13, 10, 'grey')
    M_.lathe([(.4, 26.6), (.55, 26.9), (.55, 27.9), (.4, 28.2)], 0, 0, zt+.1, 'y', 24, 'dark')
    for i in range(6): a = pi/3*i+pi/6; c = (2.0*math.sin(a), zt+2.0*math.cos(a)); M_.tube([(0, 27.6, zt), (c[0], 28.75, c[1])], .12, 10, 'dark'); M_.box(.3, .5, .3, c[0], 28.7, c[1], .04, 'dark'); M_.tube([(0, 28.8, zt), (c[0], 28.8, c[1])], .09, 8, 'dark')
    M_.tube([(2.0*math.sin(pi/3*i+pi/6), 28.85, zt+2.0*math.cos(pi/3*i+pi/6)) for i in range(6)], .08, 8, 'dark', closed=True); pole(M_, (0, 28.5, zt), (0, 41.6, zt), table([(28.5, .2), (35, .14), (41.6, .06)]))
    for v, h in ((34.8, 3.1), (37.0, 1.7)): yard_on(M_, v, zt-.1, h, .07)
    M_.lathe([(.14, 0), (.5, .1), (.5, .18), (0, .18)], 0, 30.9, zt, 'y', 20, 'dark'); M_.lathe([(0, 0), (.3, .1), (.3, .5), (0, .6)], .0, 31.1, zt+.45, 'y', 16, 'dark'); M_.box(.5, .8, .5, 0, 36.0, zt, .08, 'grey')
    M_.rod((0, 24.4, zt-.3), (0, 28.3, -48.6), .07, 8, 'grey')


def guntub(p, x, z, R=1.42, h=1.12):
    "one of the round stands her single guns have on her decks: a plain ring, its scuppers, lockers against it"
    b = MD(x, z); p.lathe([(R+.12, b-.1), (R+.12, b+.05), (R, b+.07), (R, b+h), (R-.05, b+h+.03), (R-.08, b+h), (R-.08, b+.05), (0, b+.05)], x, 0, z, 'y', 44, 'grey')
    for i in range(8): a = 2*pi*i/8+.2; p.push(T(x, b+.3, z) @ RY(a)); p.cube(.42, .16, .03, 0, 0, R+.005, 'dark'); p.pop()
    for a in (.9, -2.1): p.push(T(x, b+.5, z) @ RY(a)); p.box(.62, .5, .34, 0, 0, R+.16, .06, 'grey'); p.pop()
TUBS = [(s*x, z) for s in (1, -1) for x, z in ((2.2, 76.6), (5.6, 69.7), (1.95, -88.5))]+[(0, -99.2), (0, -103.3), (0, -107.4)]
