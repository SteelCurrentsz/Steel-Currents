"""What the Kriegsmarine's destroyers have in common, drawn once: the 12.7 cm in its open-backed shield, the funnels with
their netted caps, the light directors, the boats in their davits, the depth charge rails, the guards over their screws, the
mine rails along their decks. Off photographs of the Type 1934 and Type 1936 boats. Metres: x to port, z ahead, y up."""
from common import *
from hullform import FT
from parts import bilge_keel, rudder
from usn_cruiser import pole, yard_on, raft_flat
from usn_battleship import side, light_shield
from decks import Deck
from kriegsmarine import *
import random, types
import kriegsmarine as km
import bismarck as bk
from bismarck import fit, footband, shield
import bearn as be, roma as ro
from grafzeppelin import house, lit_, signal_, bitts_
from hipper import raft, X_
from raiders import *
from beowulf import tub, lifebuoy_

run_ = be.run_


def gun127(b, g):
    """The 12.7 cm SK C/34 single: a tall shield open behind on its roller path, its gun in a slot from chin to roof between
    two shutters, the sights' ports either side, the hoist's trays and the crew's rails inside."""
    ty, tz, L_ = 1.62, .25, 4.75; W0, W1 = 1.22, 1.02
    pr = [(1.18, .42), (1.22, 1.05), (.98, 2.02), (.62, 2.3), (-1.75, 2.36), (-2.05, 2.2), (-2.05, .5)]                                        # the shield's side, (z, y)
    wx = lambda y: lerp(W0, W1, max(0, min(1, (y-.42)/1.9)))
    for q in (-1, 1):
        for d in (0, .035): V = [(q*(wx(y)-d), y, z) for z, y in pr]; f = tuple(range(len(V))); b.add(V, [f if (q < 0) == (not d) else f[::-1]], 'grey')
        b.tube([(q*wx(y), y, z) for z, y in pr], .022, 5, 'grey', closed=True); b.push(T(q*(wx(1.2)+.004), .62, -.9) @ RY(q*pi/2)); b.door(0, 0, 0, 'z+', .6, 1.3); b.pop()
        b.push(T(q*(wx(1.6)+.012), 0, -1.75) @ RY(q*pi/2)); b.rungs(0, .7, 2.1, 0, 'z+', .3, .3, .09); b.pop(); [b.beam((q*(wx(.5)+.006), .5, z), (q*(wx(2.2)+.006), 2.2, z), .012, .09, 'grey') for z in (.25, -.35)]
        for y in (.62, 1.0, 1.4, 1.8): [b.lathe([(.018, 0), (.014, .014), (0, .016)], q*wx(y), y, z, 'x' if q > 0 else '-x', 5, 'grey') for z in (.8, .45, .05, -.55, -1.3)]
    fr_ = pr[:5]; sl = .36                                                                                                          # her face and roof, either side of the slot
    for q in (-1, 1):
        for d in (0, .04):
            V = [(q*x, y-(d if z < .7 else 0), z-(d if z > .5 else 0)) for z, y in fr_ for x in (sl, wx(y))]; K = [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(3)]; b.add(V, K if (q > 0) == (not d) else [k[::-1] for k in K], 'grey')
        b.tube([(q*sl, y, z) for z, y in fr_[:4]], .025, 5, 'grey'); b.box(.4, .26, .08, q*.72, 1.62, 1.1, .02, 'grey', RX(-.24)); b.cube(.26, .13, .02, q*.72, 1.63, 1.15, 'black', RX(-.24)); b.beam((q*.5, 1.79, 1.1), (q*.94, 1.79, 1.1), .03, .1, 'grey')
    for d in (0, .04): V = [(x, y-d, z) for z, y in pr[3:6] for x in (-wx(y), wx(y))]; K = [(0, 1, 3, 2), (2, 3, 5, 4)]; b.add(V, K if not d else [k[::-1] for k in K], 'grey')
    b.box(.72, .05, .5, 0, 2.31, .62-.25, .01, 'grey'); b.box(.5, .1, .62, .5, 2.39, -.8, .03, 'grey'); b.lathe([(.16, 0), (.16, .14), (.1, .18), (0, .19)], -.5, 2.33, -.9, 'y', 16, 'grey'); [b.tube([(x, 2.36, -1.6), (x, 2.44, -1.55), (x, 2.44, -.4), (x, 2.36, -.35)], .012, 4, 'rail') for x in (-.95, .95)]
    b.beam((-W0, .46, 1.17), (W0, .46, 1.17), .07, .07, 'grey'); [b.beam((q*W0*.98, .45, 1.17), (q*W0*.98, .45, -2.05), .06, .07, 'grey') for q in (-1, 1)]
    # the platform and what stands on it
    b.lathe([(1.0, 0), (1.0, .1), (.86, .16), (.86, .36), (1.12, .4), (1.12, .46), (0, .46)], ax='y', seg=44, mat='grey'); b.bolts(24, .94, 0, .1, 0, r=.022); b.prism([(-1.15, -2.0), (1.15, -2.0), (1.15, .95), (-1.15, .95)][::-1], .42, .47, 'dark')
    for q in (-1, 1): b.side([(-.55, .46), (.62, .46), (.42, 1.45), (.36, ty+.2), (.12, ty+.24), (-.06, ty+.1), (-.2, 1.2)], .09, q*.44, mat='grey'); b.lathe([(.17, 0), (.17, .12), (.1, .15), (0, .15)], q*.48, ty, tz, 'x' if q > 0 else '-x', 18, 'dark'); b.box(.34, .4, .46, q*.78, 1.1, -.15, .04, 'grey'); b.lathe([(.13, 0), (.15, .03), (.15, .07), (0, .07)], q*.8, .78, -.8, 'y', 16, 'dark'); b.tube([(q*.8, .47, -.8), (q*.8, .8, -.8)], .035, 6, 'grey'); b.handwheel(.17, q*.62, 1.3, .1, ax='x', mat='dark', knob=True)
    b.box(.5, .34, .8, .72, .66, -1.55, .03, 'grey'); [b.lathe([(0, -.42), (.05, -.3), (.064, -.1), (.064, .4), (0, .4)], .6+.16*i, .9, -1.55, 'z', 10, 'brass') for i in range(3)]
    # the gun: its cradle, breech ring and block, the barrel in its jacket
    g.box(.46, .4, 1.5, 0, ty-.03, tz-.35, .06, 'grey'); g.box(.42, .46, .5, 0, ty, tz-1.15, .05, 'dark'); g.box(.14, .3, .16, .2, ty+.02, tz-1.4, .03, 'grey'); [g.cyl(.055, 1.7, x, ty+.24, tz+.15, 'z', 12, .01, 'grey') for x in (-.11, .11)]; g.box(.34, .06, .9, 0, ty-.26, tz-1.55, .02, 'dark')
    g.side([(tz+.52, ty-.62), (tz+.62, ty), (tz+.45, ty+.55), (tz+.38, ty+.5), (tz+.54, ty), (tz+.45, ty-.6)], .7, 0, mat='grey')
    barrel(g, 0, ty, tz, [(.2, .35), (.2, 1.15), (.165, 1.2), (.165, 1.95), (.14, 2.0), (.128, 3.2), (.112, 4.3), (.118, 4.45), (.118, 4.7)], .0635, L_, 26); return ty, tz


KINDS = {**km.KINDS, 'g127k': (gun127, 1), 't128z': (km.turret128, 2)}


def funnel_(A, z, hl, hw, y0, y1, rake, tilt, pipes=((.9, .11, .7), (-.9, .11, .7), (2.5, .09, .9), (-2.5, .09, .9)), cap=1.5, uptakes=((-.42, 0), (.42, 0)), n=48):
    """One funnel: its casing raked aft on a flared foot, the hoops round it, a cap of plate stood off its lip on brackets, the bars
    across its mouth over the uptakes. `rake`: metres aft a metre up; `tilt`: how much higher its fore lip stands."""
    ov = [(hw*math.copysign(abs(math.cos(t))**.8, math.cos(t)), hl*math.copysign(abs(math.sin(t))**.86, math.sin(t))) for t in [2*pi*i/n for i in range(n)]]
    R = lambda k, y, ti=0.0: [(x*k, y+ti*(q/hl)*.5, z+q*(1+(k-1)*hw/hl)-(y-y0)*rake) for x, q in ov]
    A.loft([R(1.2, y0-.03), R(1.17, y0+.18), R(1.06, y0+.45), R(1.0, y0+.8), R(1.0, y1-cap-.3, tilt*.4), R(1.0, y1-cap+.1, tilt*.7)], 'grey', caps=False)
    A.loft([R(1.0, y1-cap+.05, tilt*.7), R(1.07, y1-cap+.12, tilt*.72), R(1.07, y1-.16, tilt), R(1.09, y1-.12, tilt), R(1.09, y1, tilt), R(1.03, y1+.01, tilt), R(1.0, y1-.1, tilt), R(.97, y1-1.3, tilt)], 'black', caps=False); inn = R(.98, y1-1.28, tilt); A.add(inn, [tuple(range(n)), tuple(range(n))[::-1]], 'black')
    for t in (.2, .42, .64, .84): A.tube(R(1.005, lerp(y0+.7, y1-cap, t), tilt*.4*t), .022, 5, 'grey', closed=True)
    for i in range(0, n, 4): a, b = R(1.004, y0+.8)[i], R(1.004, y1-cap, tilt*.6)[i]; A.beam(a, b, .05, .012, 'grey')
    for t in (.3, .74):                                                                                                     # the grab rails round it
        r = R(1.0+.13/hw, lerp(y0+.8, y1-cap, t), tilt*.4*t); [A.tube(r[i:i+6], .014, 4, 'rail') for i in range(1, n-5, 8)]
    yy = lambda q: y1-.06+tilt*q*.5; c = lambda q: z+q*hl-(y1-y0)*rake; wd = lambda q: hw*max(.02, 1-abs(q)**2.3)**(1/2.3)
    for q in (-.78, -.4, 0, .4, .78): A.tube([(-wd(q), yy(q), c(q)), (-wd(q)*.5, yy(q)+.13, c(q)), (0, yy(q)+.18, c(q)), (wd(q)*.5, yy(q)+.13, c(q)), (wd(q), yy(q), c(q))], .032, 6, 'black')
    for x in (-.45, .45): A.tube([(x*hw, yy(q)+.13*(1-abs(q)), c(q)) for q in (-.9, -.45, 0, .45, .9)], .026, 5, 'black')
    for q, x in uptakes: [A.lathe([(hw*.4, -1.3), (hw*.4, -.35), (hw*.34, -.35), (hw*.34, -1.2), (0, -1.2)], s*hw*.42, yy(q), c(q), 'y', 22, 'dark') for s in (1, -1)]
    for a, r, t in pipes:                                                                                                   # steam pipes up its flanks, their hoods
        i = min(range(n), key=lambda i: abs((math.atan2(ov[i][0]/hw, ov[i][1]/hl)-a+pi) % (2*pi)-pi)); P_ = lambda y, e=0.0: tuple(Vector(R(1.0, y)[i])+Vector((math.sin(a), 0, math.cos(a)))*(r+.05+e)); yt = lerp(y0, y1, t)+.4
        A.tube([P_(y0+.6), P_(lerp(y0, yt, .5)), P_(y1-cap-.15 if yt > y1-cap else yt-.3), P_(y1-cap+.2, .16) if yt > y1-cap else P_(yt-.2), P_(yt, .16 if yt > y1-cap else 0)], r, 10, 'grey'); [A.box(r*2+.1, .05, r*2+.14, *P_(lerp(y0, y1, e)), .01, 'grey', RY(a)) for e in (.3, .55)]
    v = y0+.9; f = lambda y: z+hl-(y-y0)*rake
    while v < y1-cap: A.tube([(-.17, v, f(v)-.02), (-.17, v, f(v)+.13), (.17, v, f(v)+.13), (.17, v, f(v)-.02)], .013, 4, 'rail'); v += .34
    v = y0+1.0; f = lambda y: z-hl-(y-y0)*rake
    A.tube([(0, y0+.6, f(y0+.6)-.16), (0, y1-cap-.4, f(y1-cap-.4)-.16)], .09, 9, 'grey')
    return R


def siren_(A, x, y, z): A.lathe([(.07, 0), (.07, .2), (.13, .28), (.13, .72), (.09, .84), (0, .86)], x, y, z, 'y', 16, 'brass'); A.box(.34, .05, .34, x, y-.02, z, .01, 'grey')


def davits_(A, sg, x, z, half, U, reach=1.15, h=2.7, turn=1):
    """A pair of davits: their steps, the bent arms, blocks and falls."""
    for e in (-half, half):
        v = U(x, z+e); A.lathe([(.22, 0), (.22, .06), (.13, .16), (.12, .7), (.16, .74), (.16, .8)], sg*x, v, z+e, 'y', 14, 'grey'); q = [(0, .3), (0, h*.6), (.1, h*.84), (.4, h), (reach*.75, h+.1), (reach, h+.04)]; A.tube([(sg*(x-turn*a), v+b, z+e) for a, b in q], .075, 9, 'grey')
        A.box(.12, .2, .1, sg*(x-turn*reach), v+h-.08, z+e, .02, 'dark'); [A.rod((sg*(x-turn*reach)+d, v+h-.2, z+e), (sg*(x-turn*reach)+d, v+1.65, z+e), .012, 4, 'dark') for d in (-.04, .04)]; A.box(.1, .18, .22, sg*(x+.06*turn), v+1.0, z+e, .02, 'grey')


def dc_rail(A, sg, x0, x1, z0, z1, U, n):
    """A depth charge rail over her stern: two channels on trestles, its charges end to end in it, the stop at its lip."""
    X = lambda z: lerp(x0, x1, (z-z0)/(z1-z0))
    for e in (-.32, .32): A.beam((sg*(X(z0)+e), U(x0, z0)+.42, z0), (sg*(X(z1)+e), U(x1, z1)+.34, z1), .06, .1, 'grey'); A.beam((sg*(X(z0)+e), U(x0, z0)+.86, z0), (sg*(X(z1)+e), U(x1, z1)+.78, z1), .04, .05, 'grey')
    for i in range(n):
        z = lerp(z0, z1, (i+.6)/n); v = U(X(z), z)+.68; A.lathe([(0, -.42), (.24, -.42), (.27, -.38), (.27, -.02), (.285, 0), (.27, .02), (.27, .38), (.24, .42), (0, .42)], sg*X(z), v, z, 'x', 18, 'dark')
        for e in (-.32, .32): A.beam((sg*(X(z)+e), U(X(z), z), z+.3*(z0-z1)/n/2), (sg*(X(z)+e), v+.1, z+.3*(z0-z1)/n/2), .05, .05, 'grey')
    A.box(.7, .12, .08, sg*x1, U(x1, z1)+.95, z1, .02, 'grey')


def mine_rails(A, x, z0, z1, U, gap=.62, step=2.0):
    """Her mine rails, down either side of her deck."""
    for sg in (1, -1):
        X = x if callable(x) else (lambda z: x)
        for e in (0, gap): q = [(sg*(X(z)+e), U(X(z)+e, z)+.05, z) for z in run_(z0, z1, step)]; [A.beam(a, b, .06, .09, 'grey') for a, b in zip(q, q[1:])]


def guard(A, sg, z, y, half, reach, L, U):
    """The guard that keeps a quay off her screw: a bow of tube on struts from her side."""
    q = [(sg*(L.half(z+e, y)-.03), y, z+e) for e in (half, -half)]; o = [q[0], (sg*(L.half(z, y)+reach*.8), y, z+half*.45), (sg*(L.half(z, y)+reach), y, z), (sg*(L.half(z, y)+reach*.8), y, z-half*.45), q[1]]; A.tube(o, .07, 8, 'grey')
    for (a, b, c), e in zip(o[1:4], (half*.45, 0, -half*.45)): A.tube([(a, b, c), (sg*(L.half(z+e, y-1.1)-.02), y-1.1, z+e)], .05, 7, 'grey'); A.tube([(a, b, c), (sg*(L.half(z+e, y)-.02), y, z+e)], .04, 6, 'grey')


def boat_(A, sg, x, z, L_, B, U, h=.8, cover=False, motor=False):
    """A boat in its chocks inboard of its davits."""
    v = U(x, z)
    if motor: seabee(A, sg*x, v+h, z, L_, B, 1.25, 0.0); cradle(A, sg*x, v+h-.5, z, L_, .5) if h > .5 else None
    else: A.whaleboat(sg*x, v+h, z, L_, B, .95, yaw=0, cover=cover, gripes=(-L_*.28, L_*.28))
    [A.side([(z+e-.08, v-.02), (z+e+.08, v-.02), (z+e+.06, v+h+.18), (z+e-.06, v+h+.18)], B*.7, sg*x, mat='grey') for e in (-L_*.26, L_*.26)]


def director_dd(p, x, y, z, yaw, dish=True):
    """The gyro-steadied director of the last destroyers: a faceted hood with its rangefinder's arms and a dish aerial on its face."""
    with p.at(T(x, y, z) @ RY(yaw)):
        o = [(.62, -1.35), (1.12, -.8), (1.12, .45), (.7, 1.05), (-.7, 1.05), (-1.12, .45), (-1.12, -.8), (-.62, -1.35)]; r = lambda k, v, d=0.0: [(a*k, v, c*k+d) for a, c in o]
        p.lathe([(.95, 0), (.95, .1), (.8, .16), (.8, .34), (0, .34)], ax='y', seg=36, mat='smooth'); p.loft([r(.8, .26), r(1, .46), r(1, 1.42), r(.84, 1.86, -.04), r(.4, 2.06, -.08)], 'smooth'); [p.tube(r(1.004, v), .02, 4, 'grey', closed=True) for v in (.46, 1.42)]
        for q in (-1, 1): p.lathe([(.27, 0), (.27, .3), (.2, .36), (.2, .7), (.25, .74), (.25, .98), (0, 1.0)], q*1.05, 1.12, -.1, 'x' if q > 0 else '-x', 20, 'smooth'); p.cube(.16, .18, .03, q*1.9, 1.12, .16, 'glass'); p.box(.34, .3, .1, q*.62, 1.5, .98, .03, 'grey'); p.cube(.2, .15, .02, q*.62, 1.5, 1.04, 'glass')
        for i in range(12): a = o[i % 8]; 
        p.push(T(0, .5, -1.36) @ RY(pi)); p.door(0, 0, 0, 'z+', .56, .9); p.pop(); p.lathe([(.22, 0), (.22, .1), (.13, .2), (0, .22)], 0, 2.04, -.35, 'y', 18, 'grey'); p.rungs(.9, .5, 1.5, -1.05, 'z-', .3, .3, .08)
        if dish: p.lathe([(0, 0), (.2, .02), (.45, .1), (.68, .24), (.7, .25), (.68, .28), (.45, .15), (.2, .07), (0, .05)], 0, 1.0, 1.16, 'z', 30, 'grey'); p.lathe([(.12, 0), (.12, .14)], 0, 1.0, 1.04, 'z', 14, 'dark'); [p.rod((.5*math.cos(a), 1.0+.5*math.sin(a), 1.36), (0, 1.0, 1.72), .012, 4, 'dark') for a in (.5, 2.6, 4.7)]; p.lathe([(.05, 0), (.05, .1), (0, .1)], 0, 1.0, 1.68, 'z', 10, 'dark')


class Ship:
    """What stands on any of them: `L` her lines, `U` her deck, given once and used by all of the below."""
    def __init__(s, L, U, ME, F0): s.L, s.U, s.ME, s.F0 = L, U, ME, F0
    def scuttle(s, F, sg, z, v, r=.15):
        L = s.L; x = L.half(z, v); dz = L.half(z+.2, v)-L.half(z-.2, v); dy = L.half(z, v+.15)-L.half(z, v-.15); F.push(T(sg*x, v, z) @ RY(sg*(pi/2-math.atan2(dz, .4))) @ RX(math.atan2(dy, .3))); F.port(0, 0, 0, 'z+', r); F.pop()
    def strake(s, F, z0, z1, v, r=.03, out=.0, mat='grey', step=1.6):
        for sg in (1, -1): F.tube([(sg*(s.L.half(z, v(z) if callable(v) else v)+out), v(z) if callable(v) else v, z) for z in run_(z0, z1, step)], r, 6, mat)
    def seams(s, F, z0, z1, top, low, step=4.0):
        for sg in (1, -1):
            for z in run_(z0, z1, step): F.tube([(sg*(s.L.half(z, v)+.001), v, z) for v in run_(top(z)-.06, low, .5)], .012, 4, 'grey')
    def ladder(s, F, z, v0, v1):
        for sg in (1, -1):
            for v in run_(v0, v1, .34): x = s.L.half(z, v); F.tube([(sg*(x-.02), v, z-.18), (sg*(x+.1), v, z-.18), (sg*(x+.1), v, z+.18), (sg*(x-.02), v, z+.18)], .014, 4, 'rail')
    def anchor(s, F, z, v, size=.75):
        f = types.FunctionType(ro.one_anchor.__code__, {**ro.one_anchor.__globals__, 'L': s.L}); [f(F, sg, z, v, size) for sg in (1, -1)]
    def capstan(s, F, x, z, k=.6):
        f = types.FunctionType(bk.capstan.__code__, {**bk.capstan.__globals__, 'on': lambda a, b: s.U(x, z)}, 'c', bk.capstan.__defaults__); f(F, x, z, k)
    def tackle(s, F, zh, zw, xh, xw, k=.6):
        """Her anchor gear: the cables from the hawse to the capstans and down their pipes, the stoppers, the breakwater's pipes."""
        U = s.U
        for sg in (1, -1):
            n = 18; f = lambda t: (sg*lerp(xh, xw, t), lerp(zh, zw+.5, t)); F.cable([(sg*(s.ME(zh+.5)-.1), U(1, zh+.5)+.1, zh+.5)]+[(f(i/n)[0], U(*f(i/n))+.09, f(i/n)[1]) for i in range(n+1)], .055); s.capstan(F, sg*xw, zw, k)
            F.lathe([(.36, 0), (.36, .1), (.26, .18), (.17, .18), (.17, .02), (0, .02)], sg*(xw+.1), U(xw, zw-1.6), zw-1.6, 'y', 20, 'grey'); x, z = f(.42); F.box(.32, .2, .62, x, U(x, z)+.12, z, .03, 'grey'); F.beam((x, U(x, z)+.2, z), (x, U(x, z)+.44, z-.26), .05, .05, 'dark')
    def staff(s, F, z, h, d): b = s.U(0, z); F.tube([(0, b, z), (0, b+h, z+d)], .035, 8, 'grey'); F.lathe([(.06, 0), (.06, .05), (0, .09)], 0, b+h, z+d, 'y', 10, 'grey'); [F.rod((q*.35, b, z-.6*math.copysign(1, d)), (0, b+h*.55, z+d*.55), .02, 5, 'grey') for q in (-1, 1)]


def shaft(K, L, x0, y0, z0, x1, y1, z1, zs, r=.14):
    """A destroyer's shaft either side: it runs out of her bottom through a bossing to a bracket on two thin arms."""
    from common import foil
    for sg in (1, -1):
        A, B = Vector((sg*x0, y0, z0)), Vector((sg*x1, y1, z1)); u = (B-A).normalized(); at = lambda z: A+(B-A)*((z-z0)/(z1-z0)); K.tube([A, B], r, 14, 'hull'); K.tube([at(z0), at(z0-1.6), at(z0-3.6), at(z0-4.4)], .23, 16, 'hull'); c = at(zs); K.tube([c-u*.55, c-u*.42, c+u*.42, c+u*.55], .25, 16, 'hull')
        for X in (.35, x1+.75):
            e = Vector((sg*X, 0, c.z+.08)); e.y = next((v for v in [c.y+.02*k for k in range(400)] if L.half(e.z, v) > X), c.y+1.6)+.12; foil(K, c, e, .55, .09)


def smoke_(A, x, y, z): A.lathe([(.23, 0), (.25, .05), (.25, .95), (.17, 1.08), (.08, 1.12), (.08, 1.22), (0, 1.22)], x, y, z, 'y', 18, 'grey'); [A.ring(.255, .02, x, y+v, z, 'y', 18, 4, 'dark') for v in (.3, .72)]


def reel_(A, x, y, z, yaw=0.0): cable_drum(A, x, y, z, yaw, .46, .7)
