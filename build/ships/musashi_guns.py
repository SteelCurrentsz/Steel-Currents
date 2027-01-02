"""The Musashi's own gunhouses and shields, their outlines read off her pictures: her 15.5 cm triples, the hoods over her light triples and her 12.7 cm
domes, the ears of her great turrets' rangefinders, the cowls over her night glasses. Metres; z ahead, y over a mounting's floor."""
import math
from math import pi
from mathutils import Matrix, Vector
from hullform import lerp
from hullform import table
from common import *
from ijn_fine import big_glasses, apron
import ijn as jn
import fine as fn

T, RX, RY = lambda x, y, z: Matrix.Translation((x, y, z)), lambda a: Matrix.Rotation(a, 4, 'X'), lambda a: Matrix.Rotation(a, 4, 'Y')
RSQ = lambda z0, z1, y0, y1, R, n=6: [(cz+R*math.sin(a), cy+R*math.cos(a)) for cz, cy, a0 in ((z1-R, y1-R, 0), (z1-R, y0+R, pi/2), (z0+R, y0+R, pi), (z0+R, y1-R, 1.5*pi)) for a in [a0+pi/2*k/n for k in range(n+1)]]

# down her middle and along the top of her side: the same fifteen places on each, front foot to back foot
MID = [(3.3, .15), (3.42, .75), (3.25, 1.45), (2.8, 2.0), (2.0, 2.32), (.8, 2.5), (-.55, 2.68), (-1.35, 3.45), (-1.9, 3.82), (-3.05, 3.8), (-3.5, 3.45), (-4.5, 2.6), (-5.3, 2.2), (-5.66, 1.8), (-5.72, .15)]
SID = [(2.95, .15), (2.95, .6), (2.8, 1.05), (2.45, 1.42), (1.8, 1.62), (.6, 1.74), (-.5, 1.84), (-1.3, 2.55), (-1.75, 2.8), (-3.15, 2.8), (-3.4, 2.62), (-4.3, 2.05), (-4.95, 1.82), (-5.12, 1.5), (-5.15, .15)]
def roof155(x, i, W=2.9): k = min(1, abs(x)/W)**2.4; (a, b), (c, d) = MID[i], SID[i]; return lerp(a, c, k), lerp(b, d, k)
def turret155(b, g, stay=False):
    """The 15.5 cm triple: plumb sides under a long black joint, the roof carried up over the rangefinder that lies across it, its ends standing out of her sides in rounded ears; the canvas humped over each gun."""
    W = 2.9; ty, tz = 1.42, 1.0; b.lathe([(0, -.6), (2.62, -.6), (2.62, .02), (2.5, .1), (0, .1)], ax='y', seg=64, mat='grey'); b.ring(2.64, .03, 0, -.02, 0, 'y', 64, 5, 'grey')
    X = [W*q*u for q, us in ((-1, (1, .97, .9, .8, .66, .45, .22)), (1, (0, .22, .45, .66, .8, .9, .97, 1))) for u in us]; b.loft([[(x, roof155(x, i)[1], roof155(x, i)[0]) for i in range(15)] for x in X], 'grey', caps=True); at = lambda x, z: (lambda r: next((lerp(r[i][1], r[i+1][1], (r[i][0]-z)/(r[i][0]-r[i+1][0])) for i in range(3, 14) if r[i][0] >= z >= r[i+1][0]), 2.4))([roof155(x, i) for i in range(15)])
    for q in (-1, 1):
        b.tube([(q*(W+.012), y, z) for z, y in SID[:-1]], .036, 6, 'black'); b.tube([(q*W, .2, 2.95), (q*W, .2, -5.1)], .03, 5, 'grey'); [b.tube([(q*(W+.004), .2, z), (q*(W+.004), y, z)], .014, 4, 'grey') for z, y in ((1.7, 1.6), (-.4, 1.8), (-4.0, 2.1))]
        # the ear: a rounded box out of her side, its glass looking ahead under a flap
        e = lambda x, d: [(q*x, y, z) for z, y in RSQ(-3.2+d, -1.72-d, 1.86+d, 2.86-d, .26)]; b.loft([e(W-.3, 0), e(W+.26, 0), e(W+.34, .04), e(W+.38, .12)], 'grey', caps=True); b.tube(e(W+.02, -.02), .03, 5, 'black', closed=True); b.box(.62, 1.1, .34, q*(W+.18), 2.4, -1.5, .05, 'grey'); b.cube(.46, .92, .03, q*(W+.18), 2.4, -1.32, 'grey'); [b.cube(.02, .92, .02, q*(W+.18)+u, 2.4, -1.3, 'dark') for u in (-.12, .0, .12)]; [b.cube(.46, .02, .02, q*(W+.18), 2.4+v, -1.3, 'dark') for v in (-.3, -.1, .1, .3)]
        for k in range(6): y = .35+.23*k; [b.tube([(q*W, y, z), (q*(W+.12), y, z), (q*(W+.12), y, z-.32), (q*W, y, z-.32)], .014, 4, 'rail') for z in (-.6,)]
        for z in (.35, -4.5): b.push(T(q*W, 1.0, z) @ RY(q*pi/2)); b.box(.36, .26, .1, 0, 0, .02, .03, 'grey'); b.cube(.24, .1, .02, 0, .02, .08, 'black'); b.pop()
        P_ = [(q*2.5, 2.1), (q*2.6, .5), (q*2.62, -.7), (q*2.5, -1.6), (q*2.45, -3.3), (q*2.45, -4.6), (q*1.5, -5.1)]; r = [(x, at(x, z), z) for x, z in P_]; [b.tube([p, (p[0], p[1]+.75, p[2])], .015, 4, 'rail') for p in r]; [b.tube([(x, y+v, z) for x, y, z in r], .012, 4, 'rail') for v in (.4, .75)]
        for x, z, h in ((q*1.5, .1, .16), (q*.8, -4.6, .14)): b.lathe([(.3, -.1), (.3, h), (.36, h+.04), (.36, h+.12), (.25, h+.2), (0, h+.22)], x, at(x, z), z, 'y', 22, 'grey')
        b.push(T(q*.9, .2, -5.72) @ RY(pi)); b.door(0, 0, 0, 'z+', .64, 1.45); b.pop()
        for k in range(5): z = -.75-.2*k; y = at(q*1.9, z); b.tube([(q*1.72, y, z), (q*1.72, y+.09, z+.06), (q*2.08, y+.09, z+.06), (q*2.08, y, z)], .013, 4, 'rail')
    for i in (4, 6, 10): b.tube([(x, roof155(x, i)[1]+.004, roof155(x, i)[0]) for x in [W*(k/14-.5)*2*.96 for k in range(15)]], .016, 4, 'grey')
    b.lathe([(.42, -.1), (.42, .14), (.5, .2), (.5, .34), (.36, .44), (0, .47)], .2, 2.48, .6, 'y', 26, 'grey'); b.box(.5, .34, .6, -.75, 2.62, .15, .1, 'grey'); b.cube(.32, .12, .02, -.75, 2.68, .46, 'glass'); b.box(.6, .16, .5, .1, 3.86, -2.4, .05, 'grey')
    for x in (-1.32, 0, 1.32):
        p = [(x, 2.0, 1.75), (x, 2.12, 2.2), (x, 2.02, 2.72), (x, 1.7, 3.12), (x, 1.25, 3.3)]; b.tube(fn.bend(p, .3, 4), .4, 18, 'grey'); [b.tube([(x+d, y+.33, z+.05) for _, y, z in p[:3]]+[(x+d, 1.82, 3.42)], .028, 5, 'grey') for d in (-.27, .27)]; b.box(.98, 1.1, .3, x, .75, 3.22, .08, 'grey')
        apron(g, x, .36, ty, tz, 2.32, -.5, .6, 10, 'grey'); g.lathe([(0, 2.1), (.44, 2.1), (.46, 2.4), (.4, 2.8), (.32, 3.3), (.27, 3.8), (.235, 4.15), (.2, 4.2), (0, 4.2)], x, ty, tz, 'z', 24, 'grey'); [g.ring(r, .018, x, ty, tz+z, 'z', 22, 4, 'grey') for z, r in ((2.75, .41), (3.35, .315), (4.18, .235))]
        g.lathe([(0, 3.6), (.19, 3.6), (.185, 5.3), (.16, 5.36), (.13, 7.55), (.13, 7.6), (.155, 7.7), (.155, 7.86), (.14, 7.9), (.0925, 7.9), (.09, 7.6), (.09, 7.0), (0, 7.0)], x, ty, tz, 'z', 22, 'grey')
    if stay:                                                                             # the low stay of three legs on her fore and after ones, the barred spreader that trains across its head
        top = (0, 5.35, 1.05); y0 = 2.45; L = [(-.95, at(.95, 1.6), 1.6), (.95, at(.95, 1.6), 1.6), (0, at(0, .1), .1)]
        for p in L: b.tube([p, top], .045, 7, 'grey'); b.lathe([(.12, 0), (.12, .05), (.06, .1)], *p, 'y', 12, 'grey')
        q = lambda p, v: tuple(lerp(p[k], top[k], (v-p[1])/(top[1]-p[1])) for k in range(3))
        for v in (3.4, 4.3): r = [q(p, v) for p in L]; b.tube(r, .03, 5, 'grey', closed=True)
        b.rod((0, 5.3, 1.05), (0, 5.75, 1.05), .06, 8, 'grey'); [b.tube([(-2.1, 5.75+v, 1.05), (2.1, 5.75+v, 1.05)], .03, 6, 'grey') for v in (0, .3)]; [b.rod((x, 5.75, 1.05), (x+.35, 6.05, 1.05), .016, 4, 'rail') for x in [-2.1+.35*k for k in range(12)]]; [b.rod((x, 5.74, 1.05), (x, 6.06, 1.05), .016, 4, 'rail') for x in [-2.1+.35*k for k in range(13)]]
    return ty, tz
def turret155s(b, g): return turret155(b, g, True)


ROWS = [(.12, 1.62), (.3, 1.7), (.6, 1.74), (1.0, 1.72), (1.35, 1.63), (1.65, 1.46), (1.85, 1.24), (1.98, .95), (2.05, .6), (2.08, .25)]
def shield25(b, g):
    """The hood over a light triple: a squat rolled cap of plate, its face cut by three slots with stout hoops bent up between them and back over the crown, a bar across, the layers' cut corners either side."""
    ty, tz = 1.05, .1; n = 3.0; Z = .97; se = lambda r, t: (r*math.copysign(abs(math.sin(t))**(2/n), math.sin(t)), r*Z*math.copysign(abs(math.cos(t))**(2/n), math.cos(t))); an = [2*pi*i/64 for i in range(64)]
    b.lathe([(0, 0), (1.66, 0), (1.66, .1), (1.5, .14), (0, .14)], ax='y', seg=56, mat='grey'); b.loft([[(se(r, t)[0], y, se(r, t)[1]) for t in an] for y, r in ROWS], 'grey', caps=True); [b.tube([(se(r, t)[0]*1.003, y, se(r, t)[1]*1.003) for t in an], .018, 4, 'grey', closed=True) for y, r in (ROWS[0], ROWS[4])]
    def path(x, e, y0=.34, zb=-.75):                                                     # up her face and over the crown at x off the middle, e outside the plate
        P = []
        for k in range(40):
            y = lerp(y0, 2.0, k/39); r = table([(a, c) for a, c in ROWS])(y)
            if r > abs(x)*1.12: P.append((x, y, r*Z*(1-(abs(x)/r)**n)**(1/n)))
        last = P[-1]; P += [(x, lerp(last[1], 2.08, min(1, k/2)), lerp(last[2], zb, k/5)) for k in range(1, 6)]; Q = []
        for i, p in enumerate(P): a, c = P[max(0, i-1)], P[min(len(P)-1, i+1)]; dy, dz = c[1]-a[1], c[2]-a[2]; l = math.hypot(dy, dz) or 1; Q.append((p[0], p[1]-dz/l*e, p[2]+dy/l*e))
        return Q
    for x in (-.4, 0, .4): fn.grid(b, [[p for p in path(x+d, .012, .4, -.2)] for d in (-.11, .11)], 'black', flip=True); fn.grid(b, [[p for p in path(x+d, .012, .4, -.2)] for d in (-.11, .11)], 'black')
    for x in (-.62, -.2, .2, .62): p = path(x, .05); b.tube(p[::2]+[p[-1]], .085, 9, 'grey')
    for q in (-1, 1): p = path(q*.98, .0, .5, .2); b.tube(p[::2], .05, 7, 'grey'); p = [r for r in path(q*.8, .015, .75, .5)]; w = [r for r in path(q*.93, .012, .75, .5)]; m = min(len(p), len(w)); fn.grid(b, [p[:m], w[:m]], 'dark'); fn.grid(b, [p[:m], w[:m]], 'dark', flip=True); b.push(RY(q*pi/2)); b.box(.4, .3, .08, 0, 1.2, 1.66, .02, 'grey'); b.cube(.26, .13, .02, 0, 1.22, 1.71, 'black'); b.pop(); b.lathe([(.2, 0), (.2, .1), (.12, .16), (0, .17)], q*.75, 1.97, -.55, 'y', 16, 'grey')
    b.tube([(x, 1.02, (1.72*Z+.17)-abs(x)**3*.1) for x in [-.7+.14*k for k in range(11)]], .03, 6, 'dark'); b.push(RY(pi)); b.door(0, .16, 1.68, 'z+', .7, 1.25); b.pop(); b.box(.34, .1, .4, 0, 2.1, -.5, .03, 'grey')
    for x in (-.4, 0, .4): g.lathe([(0, 1.35), (.055, 1.35), (.05, 1.7), (.034, 1.75), (.03, 2.15), (.05, 2.32), (.044, 2.32), (.016, 2.2), (0, 2.2)], x, ty, tz, 'z', 12, 'gun')
    return ty, tz


def cowl(B, x, y, z, yaw, R=.72, h=1.55, twin=True):
    """A round cowl over a pair of night glasses: rolled at the crown, one tall slot down its face with a coaming, the glasses on their pedestal in the dark of it."""
    B.push(T(x, y, z) @ RY(yaw)); g = .46; A0, A1 = math.asin(g*.62/R), 2*pi; n = 40; pr = [(R*1.05, 0), (R*1.05, .07), (R, .1), (R, h-.34), (R*.985, h-.2), (R*.93, h-.1), (R*.8, h-.03), (R*.5, h), (0, h)]; lo, hi = .5, h-.16
    ring = lambda r, v: [(r*math.sin(a), v, r*math.cos(a)) for a in [lerp(A0, 2*pi-A0, i/n) for i in range(n+1)]]
    fn.grid(B, [ring(r, v) for r, v in pr], 'grey'); fn.grid(B, [ring(r*.93, v*.985) for r, v in pr[2:]], 'dark', flip=True); fa = [lerp(-A0, A0, i/5) for i in range(6)]; P_ = lambda a, r, v: (r*math.sin(a), v, r*math.cos(a))
    fn.grid(B, [[P_(a, r, v) for a in fa] for r, v in ((R*1.05, 0), (R*1.05, .07), (R, .1), (R, lo))], 'grey'); fn.grid(B, [[P_(a, R*.93, v) for a in fa] for v in (.1, lo)], 'dark', flip=True); fn.grid(B, [[P_(a, r, v) for a in fa] for r, v in ((R*.965, h-.15), (R*.93, h-.1), (R*.8, h-.03), (R*.5, h), (0, h))], 'grey'); fn.grid(B, [[P_(a, r, v) for a in fa] for r, v in ((R*.9, h-.17), (0, h-.04))], 'dark', flip=True)
    c = [P_(-A0, R*1.0, v) for v in (lo, lerp(lo, hi, .35), lerp(lo, hi, .7), hi)]+[P_(a, R*.965, hi+.02) for a in fa[1:-1]]+[P_(A0, R, v) for v in (hi, lerp(lo, hi, .7), lerp(lo, hi, .35), lo)]; B.tube(c, .05, 7, 'grey', closed=True); B.ring(R*1.01, .02, 0, .3, 0, 'y', 40, 5, 'grey')
    big_glasses(B, 0, -.12, .12, 0, .1); B.pop()


def hood(B, x, y, z, yaw, R=.7, h=1.35):
    """A lookout's helmet: a round-crowned cap of plate, its face open from the breast right up over the crown between two rolled edges, the twin glasses standing in the dark of it."""
    B.push(T(x, y, z) @ RY(yaw)); g = .4; n = 32; c = h-R*.92; pr = [(R*1.06, 0), (R*1.06, .07), (R, .1), (R, c*.6), (R, c)]+[(R*math.cos(a), c+R*.92*math.sin(a)) for a in [pi/2*k/11 for k in range(1, 11)]]+[(.02, h)]; lo = .42
    def ring(r, v, k=1.0): a0 = 0 if v < lo else math.asin(min(1, g/max(r, g+1e-6))) if r > g else pi/2; a0 = max(a0, 1e-4); return [(k*r*math.sin(a), v, k*r*math.cos(a)) for a in [lerp(a0, 2*pi-a0, i/n) for i in range(n+1)]]
    P_ = [q for q in pr if q[1] < lo]+[(R, lo-.001), (R, lo+.001)]+[q for q in pr if q[1] > lo+.001]; fn.grid(B, [ring(r, v) for r, v in P_], 'grey'); fn.grid(B, [ring(r*.93, v*.985+.004) for r, v in P_], 'dark', flip=True)
    e = [[(q*g, v, math.sqrt(max(0, r*r-g*g))) for r, v in P_ if v >= lo and r > g] for q in (1, -1)]; edge = e[0]+[(g, e[0][-1][1]+.02, 0), (-g, e[0][-1][1]+.02, 0)]+e[1][::-1]; B.tube(edge, .045, 7, 'grey', closed=True); B.ring(R*1.02, .025, 0, .2, 0, 'y', 36, 5, 'grey')
    B.lathe([(.3, .02), (.16, .1), (.1, .3), (.1, .55), (0, .6)], 0, 0, .1, 'y', 14, 'grey'); [(B.lathe([(.06, -.2), (.07, .05), (.1, .2), (.1, .32), (.085, .32)], q, .8, .1, 'z', 14, 'grey'), B.lathe([(.085, .3), (0, .3)], q, .8, .1, 'z', 14, 'dark')) for q in (-.13, .13)]; B.box(.5, .1, .16, 0, .64, .08, .03, 'grey'); [B.lathe([(.06, -.1), (.075, .16), (0, .13)], q, .56, .2, 'z', 10, 'dark') for q in (-.1, .1)]; B.pop()


def turret46(b, g):
    """The great triple's house as the Yamatos' is, with the Musashi's own rounded ears for the fifteen-metre rangefinder and the canvas at the roots of her guns."""
    S = dict(jn.H46); r = jn.gunhouse(b, g, S, False); y, zc = 2.15, -8.4
    for q in (-1, 1):
        e = lambda x, dy, dz, R, o=0.0: [(q*x, v, z) for z, v in RSQ(zc-dz+o, zc+dz+o, y-dy, y+dy, R)]; b.loft([e(3.9, .75, 1.25, .3), e(5.4, .74, 1.24, .3), e(7.5, .66, 1.16, .28), e(8.0, .64, 1.14, .28), e(8.12, .58, 1.08, .24), e(8.16, .48, .98, .2)], 'grey', caps=True); b.tube(e(7.1, .7, 1.2, .3), .025, 5, 'grey', closed=True); b.box(.85, .8, .14, q*7.45, y, zc+1.2, .05, 'grey'); b.cube(.62, .56, .03, q*7.45, y, zc+1.285, 'black'); b.cube(.5, .4, .03, q*7.45, y, zc+1.295, 'glass'); b.tube(e(5.35, .8, 1.3, .32), .04, 5, 'grey', closed=True)
    for x in S['guns']: g.lathe([(0, 3.4), (.9, 3.4), (1.0, 3.75), (1.02, 4.2), (.93, 4.7), (.86, 5.2), (.83, 5.5), (.78, 5.52), (0, 5.52)], x, S['ty'], S['tz']-1.2, 'z', 32, 'grey'); [g.ring(k, .03, x, S['ty'], S['tz']-1.2+z, 'z', 32, 5, 'grey') for z, k in ((3.95, 1.03), (4.5, .98), (5.0, .89))]
    return r
