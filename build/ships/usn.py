"""Steel Currents: Naval Battles. What the United States Navy's ships carry, each
piece in its own frame: foot at the origin, laid level along +Z.

A mounting's function draws what trains into `b`, and what elevates about
(0, ty, tz) into `g`, and gives (ty, tz) -- as build/cve/guns.py's do. The
fittings draw into the part they are given, at (x, y, z).

From the Bureau of Ordnance's own outline drawings and the ships' booklets of
general plans. Outer shapes for a game: nothing inside them is drawn."""
from kitship import *


def facing(p, V, d, mat):
    """One flat face through V, wound to look along d."""
    n = Vector((0, 0, 0))
    for a, c in zip(V[1:], V[2:]): n += (Vector(a)-Vector(V[0])).cross(Vector(c)-Vector(V[0]))
    p.add(V, [tuple(range(len(V))) if n.dot(Vector(d)) > 0 else tuple(range(len(V)))[::-1]], mat)


# ---- 5"/38 Mk 12 in the enclosed base ring mount, Mk 30 ------------------------------------
def five38e(b, g):
    ty, tz = 2.03, .3
    # her base ring and the roller path's skirt
    b.lathe([(0, 0), (1.3, 0), (1.3, .07), (1.2, .1), (1.2, .3), (1.27, .33), (1.27, .4), (0, .4)], ax='y', seg=40, mat='grey')
    b.bolts(28, 1.25, 0, .07, 0, r=.026)
    # the gunhouse, section by section from her rear plate to her face: (z, half-breadth, foot, shoulder, half the roof, roof)
    S = [(-2.5, 1.04, .46, 2.84, .74, 2.94), (-2.45, 1.2, .4, 2.89, .86, 3.03), (-2.33, 1.33, .36, 2.92, .95, 3.09), (-2.14, 1.42, .33, 2.93, 1.01, 3.12), (-1.95, 1.45, .33, 2.93, 1.03, 3.12),
         (-.47, 1.46, .33, 2.87, 1.03, 3.05), (-.12, 1.46, .33, 2.69, 1.03, 2.862), (1.0, 1.43, .33, 2.08, .98, 2.261), (1.37, 1.41, .33, 1.41, .95, 1.547), (1.44, 1.35, .36, 1.3, .9, 1.412)]
    SL = .29
    V = []
    for z, w, yb, ys, r, yt in S:
        m = (w+r)/2+.05; ym = ys+(yt-ys)*.62
        V += [(w-.03, yb, z), (w, yb+.05, z), (w, ys, z), (m, ym, z), (r, yt, z), (SL, yt, z), (-SL, yt, z), (-r, yt, z), (-m, ym, z), (-w, ys, z), (-w, yb+.05, z), (-w+.03, yb, z)]
    F = []; n = len(S)
    for i in range(n-1):
        for j in range(12):
            if j == 5 and i >= 6: continue                              # her gun port
            a, c = i*12, (i+1)*12; k = (j+1) % 12; F.append((a+j, c+j, c+k, a+k))
    F.append(tuple(range(12))); e = (n-1)*12
    F += [(e+4, e+3, e+2, e+1, e+0), (e+11, e+10, e+9, e+8, e+7), (e+5, e+4, e+0, e+11, e+7, e+6)]
    b.add(V, F, 'grey'); b.solid_house = True
    for q in (-1, 1):                                                   # the port's cheeks, sill and head
        P_ = [(q*SL, 2.862, -.12), (q*SL, 2.261, 1.0), (q*SL, 1.547, 1.37), (q*SL, 1.412, 1.44), (q*SL, 1.412, .2), (q*SL, 2.0, -.25)]
        facing(b, P_, (-q, 0, 0), 'grey')
    facing(b, [(-SL, 1.412, 1.44), (SL, 1.412, 1.44), (SL, 1.412, .2), (-SL, 1.412, .2)], (0, 1, 0), 'grey')
    facing(b, [(-SL, 2.862, -.12), (SL, 2.862, -.12), (SL, 2.0, -.25), (-SL, 2.0, -.25)], (0, 0, 1), 'grey')
    # the rim round the port, a bolted strap
    for q in (-1, 1): b.tube([(q*(SL+.03), 2.875, -.14), (q*(SL+.03), 2.274, 1.01), (q*(SL+.03), 1.555, 1.385), (q*(SL+.03), 1.40, 1.45)], .022, 5, 'grey')
    b.tube([(-SL-.03, 2.875, -.14), (SL+.03, 2.875, -.14)], .022, 5, 'grey'); b.tube([(-SL-.03, 1.40, 1.45), (SL+.03, 1.40, 1.45)], .022, 5, 'grey')
    # her skirt's edge
    b.tube([(sg*w*1.0, yb+.03, z) for sg in (1,) for z, w, yb, *_ in S]+[(-w, yb+.03, z) for z, w, yb, *_ in reversed(S)], .028, 5, 'grey', closed=True)
    slope = math.atan2(2.862-2.261, 1.12); face = math.atan2(2.261-1.547, .37)
    for q in (-1, 1):
        # her side doors, on their hinges, their dogs and hand bars
        with b.at(T(q*1.455, .72, -1.05) @ RY(q*pi/2)):
            r = rrect(-.33, 0, .33, 1.42, .1, 3)
            b.plate(rrect(-.38, -.05, .38, 1.47, .13, 3), .03, m=T(0, 0, .008), c=.006, mat='grey'); b.plate(r, .04, m=T(0, 0, .035), c=.01, mat='grey')
            for y in (.25, .72, 1.18): b.cube(.1, .035, .05, .32, y, .055, 'dark'); b.cyl(.022, .12, -.345, y, .045, 'y', 8, .004, 'grey')
            b.tube([(.2, .6, .05), (.2, .6, .1), (.2, .85, .1), (.2, .85, .05)], .012, 5, 'dark')
        # hand rails along her side, a foot rail under
        for y0, z0, z1 in ((2.6, -2.0, -.5), (.62, -2.0, -1.55), (.62, -.55, 1.1)):
            x = q*(1.45+.075); b.tube([(q*1.43, y0, z0), (x, y0, z0+.03), (x, y0, z1-.03), (q*1.43, y0, z1)], .014, 5, 'rail')
            for k in (1, 2): z = lerp(z0, z1, k/3); b.rod((q*1.43, y0, z), (x, y0, z), .012, 4, 'rail')
        # her pointer's and her trainer's sight ports in her sloping face, each under its hood
        with b.at(T(q*.68, 1.93, 1.17) @ RX(-(pi/2-face))):
            b.cube(.36, .26, .05, 0, 0, .0, 'grey'); b.cube(.26, .16, .03, 0, 0, .022, 'glass'); b.cube(.4, .05, .15, 0, .15, .06, 'grey')
            for s_ in (-1, 1): b.side([(-.02, .15), (.13, .15), (-.02, -.05)], .02, s_*.19, mat='grey')
        # lifting eyes, vents in her shoulders
        for z in (-1.9, .3): b.ring(.05, .014, q*1.03, 3.1 if z < 0 else 2.66, z, 'x', 10, 5, 'dark')
        b.box(.1, .22, .5, q*1.47, 2.3, -.35, .02, 'grey')
        for k in range(4): b.cube(.03, .018, .42, q*1.525, 2.23+.045*k, -.35, 'dark')
        b.cube(.22, .05, .3, q*1.0, .4, 1.36, 'grey')
        for z in (-1.9, -1.2, -.5, .2, .9): b.cube(.03, .2, .05, q*1.32, .27, z, 'grey')
    # rungs up her rear plate, the port her empty cases come out of, its chute and flap; her fan's trunk
    b.push(T(.62, 0, -2.52) @ RY(pi))
    for k in range(7): b.tube([(-.17, .6+.32*k, -.03), (-.17, .6+.32*k, .1), (.17, .6+.32*k, .1), (.17, .6+.32*k, -.03)], .014, 5, 'rail')
    b.pop()
    b.box(.5, .62, .42, 0, 1.5, -2.68, .04, 'grey'); b.cube(.36, .44, .03, 0, 1.44, -2.9, 'dark'); b.cube(.56, .04, .5, 0, 1.83, -2.7, 'grey')
    b.box(.34, .8, .16, -.62, 1.9, -2.55, .03, 'grey')
    # on her roof: her captain's hatch and his blast hood, a second hatch, the ventilators, her periscope
    b.lathe([(.34, 3.08), (.34, 3.2), (.31, 3.23), (0, 3.25)], .6, 0, -1.35, 'y', 20, 'grey'); b.cube(.07, .05, .12, .6, 3.24, -1.7, 'dark'); b.tube([(.5, 3.23, -1.2), (.5, 3.29, -1.2), (.7, 3.29, -1.2), (.7, 3.23, -1.2)], .012, 5, 'dark')
    b.lathe([(.4, 3.04), (.4, 3.42), (.36, 3.45), (.36, 3.1)], .6, 0, -1.35, 'y', 16, 'grey', a0=D(200), a1=D(340))
    b.plate(rrect(-.3, -.36, .3, .36, .08, 3), .06, m=T(-.55, 3.12, -1.3) @ RX(-pi/2), c=.012, mat='grey')
    for z in (-1.55, -1.05): b.cyl(.025, .14, -.86, 3.14, z, 'z', 8, .004, 'dark')
    b.lathe([(.1, 3.05), (.1, 3.22), (.17, 3.23), (.17, 3.3), (.1, 3.35), (0, 3.36)], -.1, 0, -2.0, 'y', 14, 'grey')
    b.box(.16, .16, .22, -.62, 3.12, -.55, .02, 'grey'); b.cube(.11, .08, .02, -.62, 3.14, -.435, 'glass')
    # the seam straps of her plating
    for z in (-.47,):
        s = next(q for q in S if q[0] == z); w, yb, ys, r, yt = s[1:]; m = (w+r)/2+.05; ym = ys+(yt-ys)*.62
        for q in (-1, 1): b.tube([(q*(w+.002), yb+.05, z), (q*(w+.002), ys, z), (q*m, ym+.002, z), (q*r, yt+.003, z)], .014, 4, 'grey')
    # ---- what elevates: the drum that shuts her port, the slide, her two counter-recoil cylinders, the barrel
    g.lathe([(0, -.275), (.49, -.275), (.5, -.265), (.5, .265), (.49, .275), (0, .275)], 0, ty, tz, 'x', 36, 'grey')
    g.box(.44, .46, .62, 0, ty+.02, tz+.62, .05, 'grey'); g.box(.36, .36, .14, 0, ty, tz+.98, .04, 'grey')
    for q in (-1, 1): g.cyl(.07, .72, q*.13, ty+.27, tz+.62, 'z', 14, .015, 'grey'); g.cyl(.045, .1, q*.13, ty+.27, tz+1.01, 'z', 12, .008, 'dark')
    g.bolts(10, .19, 0, ty, tz+1.05, 'z', r=.016)
    g.lathe([(.0, .9), (.215, .9), (.215, 1.2), (.2, 1.24), (.2, 1.52), (.178, 1.6), (.158, 2.6), (.13, 4.0), (.128, 4.02), (.143, 4.09), (.143, 4.2), (.13, 4.24), (.068, 4.24), (.064, 4.2), (.0635, 3.3), (0, 3.3)], 0, ty, tz, 'z', 28, 'gun')
    return ty, tz


# ---- 21-inch quintuple tubes ------------------------------------------------------------------
def quint(b, g, shield=False, tubes=5):
    """The 21-inch trainable mount, five tubes (or `tubes` of them) side by side, spoons at their mouths,
    the captain's and the trainer's stations over them; `shield`: the hood over them that keeps
    off the blast of a gun close abaft."""
    h, d, r = .98, .592, .284; mid = (tubes-1)/2; w_ = (mid-2)*d
    b.lathe([(0, 0), (1.12, 0), (1.12, .08), (.98, .12), (.98, .3), (1.05, .34), (1.05, .42), (0, .42)], ax='y', seg=40, mat='grey'); b.bolts(24, 1.05, 0, .08, 0, r=.024)
    for z in (-.62, .62):                                                     # her saddles
        b.front([(-1.56-w_, h-.02), (-1.5-w_, .62), (-.9, .4), (.9, .4), (1.5+w_, .62), (1.56+w_, h-.02)], .16, z, mat='grey')
        b.front([(-1.56-w_, h+.1), (-1.56-w_, h-.04), (1.56+w_, h-.04), (1.56+w_, h+.1)], .1, z, mat='grey')
    for q in (-1, 1): b.beam((q*(1.02+w_*.8), .52, -2.6), (q*(1.02+w_*.8), .56, 2.6), .1, .16, 'grey'); b.beam((q*(1.02+w_*.8), .56, 2.6), (q*(1.02+w_*.8), .72, 3.0), .09, .1, 'grey')
    for z in (-2.5, -1.6, 1.5, 2.4): b.beam((-1.2-w_, .62, z), (1.2+w_, .62, z), .07, .09, 'grey')
    for i in range(tubes):
        x = (i-mid)*d
        # the tube in one piece, from her breech door to her mouth, hollow at the fore end
        b.lathe([(0, -3.2), (.12, -3.19), (.22, -3.13), (.27, -3.03), (.305, -3.0), (.305, -2.88), (r, -2.86), (r, -.72), (.3, -.7), (.3, -.6), (r, -.58), (r, .58), (.3, .6), (.3, .7), (r, .72), (r, 1.24), (.292, 1.26), (.292, 1.42), (r, 1.44),
                 (r-.004, 3.36), (.298, 3.38), (.298, 3.46), (.274, 3.46), (.27, 2.5), (.27, 1.4), (0, 1.4)], x, h, 0, 'z', 18, 'grey')
        b.lathe([(.265, 1.6), (0, 1.62)], x, h, 0, 'z', 16, 'black')
        # her spoon: the upper half of the tube run on, drawing in to its lip
        n, m = 5, 8; V = []; W = lambda t: r*(1-.34*t*t)
        for k in range(n+1):
            t = k/n; z = 3.44+1.26*t; w = W(t); A = lerp(pi*.5, pi*.33, t)
            for j in range(m+1): a = pi/2-A+2*A*j/m; V.append((x+w*math.cos(a), h+r*math.sin(a), z))
            for j in range(m+1): a = pi/2-A+2*A*j/m; V.append((x+(w-.018)*math.cos(a), h+(r-.018)*math.sin(a), z))
        M = 2*(m+1); F = []
        for k in range(n):
            for j in range(m):
                F.append((k*M+j, k*M+j+1, (k+1)*M+j+1, (k+1)*M+j)); F.append(((k)*M+m+1+j, (k+1)*M+m+1+j, (k+1)*M+m+2+j, k*M+m+2+j))
            F.append((k*M, (k+1)*M, (k+1)*M+m+1, k*M+m+1)); F.append((k*M+m, k*M+2*m+1, (k+1)*M+2*m+1, (k+1)*M+m))
        e = n*M
        for j in range(m): F.append((e+j, e+j+1, e+m+2+j, e+m+1+j))
        b.add(V, F, 'grey')
        # breech door: its hinge, wheel and locking ring; the impulse chamber lying on the tube
        b.handwheel(.13, x, h, -3.27, ax='z', mat='dark', knob=False); b.box(.1, .14, .16, x, h+.31, -2.95, .015, 'dark')
        for k in range(6): a = 2*pi*k/6+.3; b.cube(.05, .05, .1, x+.29*math.cos(a), h+.29*math.sin(a), -2.95, 'dark')
        b.lathe([(0, -2.62), (.07, -2.6), (.1, -2.54), (.1, -1.82), (.07, -1.76), (0, -1.74)], x, h+.37, 0, 'z', 14, 'grey')
        b.tube([(x, h+.37, -2.6), (x, h+.4, -2.74), (x, h+.3, -2.84)], .03, 6, 'dark'); b.cube(.18, .08, .05, x, h+.3, -2.4, 'grey'); b.cube(.18, .08, .05, x, h+.3, -1.95, 'grey')
        # the stop and depth-setting covers, the peep over her middle
        b.box(.16, .07, .22, x, h+.3, .16, .012, 'grey'); b.cyl(.05, .05, x, h+.32, -.35, 'y', 10, .008, 'dark'); b.box(.12, .05, .3, x, h+.29, 2.2, .01, 'grey')
        for z in (-.65, .65, 1.34): b.cube(.06, .06, .12, x+d/2 if i < tubes-1 else x-d/2+.0, h+.2, z, 'dark')
    # straps across all five
    for z in (-.65, .65):
        b.tube([(-mid*d-.31, h, z)]+[(sum([(i-mid)*d])+.31*math.cos(a), h+.31*math.sin(a), z) for i in range(tubes) for a in (D(125), D(90), D(55))]+[(mid*d+.31, h, z)], .03, 5, 'grey')
    # the gyro-setting shafting along her front, its gear boxes
    b.cyl(.035, 2.6+2*w_, 0, h+.42, .16, 'x', 8, .005, 'dark')
    # the stations: the mount captain's and the trainer's seats abreast, their columns, sight and the footplate
    top = h+.34
    b.cube(2.3+w_, .035, 1.0, 0, top, -1.05, 'dark')
    for x in (-1.1-w_*.5, 0, 1.1+w_*.5): b.beam((x, h+.2, -1.05), (x, top, -1.05), .06, .8, 'grey')
    for q in (-1, 1):
        b.lathe([(.17, 0), (.17, .04), (.1, .08), (.09, .5), (.14, .54), (.14, .66), (0, .68)], q*.55, top, -.72, 'y', 14, 'grey'); b.handwheel(.19, q*.55, top+.62, -.92, ax='z', mat='dark', knob=False)
        b.box(.3, .22, .24, q*.55, top+.78, -.68, .03, 'grey'); b.lathe([(.1, 0), (.1, .02), (0, .02)], q*.55, top+.9, -.68, 'y', 12, 'glass')
        b.rod((q*.55, top, -1.32), (q*.55, top+.4, -1.32), .035, 8, 'grey'); b.box(.38, .06, .34, q*.55, top+.43, -1.32, .02, 'canvas'); b.box(.36, .28, .05, q*.55, top+.64, -1.5, .02, 'canvas')
        b.beam((q*.55, top+.9, -.62), (q*.55, top+1.05, -.6), .04, .04, 'grey'); b.cyl(.04, .42, q*.55, top+1.08, -.56, 'z', 10, .006, 'dark')
    b.box(.34, .5, .3, 0, top+.28, -.78, .03, 'grey')
    if shield:
        # the blast hood: a drum over both stations, its roof and its slot
        c = -1.05; R = 1.12
        b.lathe([(R, top), (R, top+1.05), (R-.05, top+1.15), (R-.25, top+1.24), (0, top+1.3), (0, top+1.27), (R-.26, top+1.21), (R-.08, top+1.11), (R-.03, top+1.05), (R-.03, top)], 0, 0, c, 'y', 32, 'grey')
        for y in (top+.03, top+1.05): b.ring(R+.005, .025, 0, y, c, 'y', 32, 5, 'grey')
        for k in range(12): a = 2*pi*(k+.5)/12; b.beam((R*math.cos(a), top, c+R*math.sin(a)), (R*math.cos(a), top+1.04, c+R*math.sin(a)), .03, .04, 'grey')
        for a in (-60, -30, 0, 30, 60):       # sight ports round her front
            with b.at(T(0, top+.85, c) @ RY(D(a)) @ T(0, 0, R)): b.cube(.4, .13, .04, 0, 0, .0, 'glass'); b.cube(.46, .03, .07, 0, .085, .01, 'grey'); b.cube(.46, .03, .07, 0, -.085, .01, 'grey')
        with b.at(T(0, top, c) @ RY(pi) @ T(0, 0, R)): b.plate(rrect(-.3, .05, .3, .95, .08, 3), .04, m=T(0, 0, .0), c=.01, mat='grey'); b.cube(.08, .04, .05, .22, .5, .03, 'dark')
        b.lathe([(.27, top+1.27), (.27, top+1.36), (.24, top+1.39), (0, top+1.4)], .4, 0, c-.2, 'y', 16, 'grey')
    return h, 0.0


def quint_shield(b, g): return quint(b, g, True)


def quad(b, g): return quint(b, g, True, 4)


# ---- anti-submarine gear --------------------------------------------------------------------------
def charge(p, x, y, z, ax='x', L=.70, r=.225):
    """A Mk 6 or Mk 7 depth charge: a drum with its hoops and the pistol in its end."""
    p.lathe([(0, -L/2+.025), (r-.02, -L/2+.025), (r-.006, -L/2), (r, -L*.19), (r+.01, -L*.165), (r, -L*.14), (r, L*.14), (r+.01, L*.165), (r, L*.19), (r-.006, L/2), (r-.02, L/2-.025), (0, L/2-.025)], x, y, z, ax, 13, 'dark')
    for q in (-1, 1): p.lathe([(.075, -.03), (.075, .03), (0, .03)], *[(x+q*(L/2-.02) if ax == 'x' else x), y, (z+q*(L/2-.02) if ax == 'z' else z)], ax if q > 0 else '-'+ax, 8, 'grey')


def k_gun(p, x, y, z, sg):
    """A Mk 6 projector at her side, throwing to `sg` (+1 port), its charge on its arbor."""
    with p.at(T(x, y, z) @ RY(sg*pi/2)):
        p.plate([(-.42, -.42), (.42, -.42), (.42, .42), (-.42, .42)], .05, m=T(0, .03, 0) @ RX(-pi/2), c=.01, mat='grey'); p.bolts(4, .5, 0, .055, 0, r=.024, a0=pi/4, a1=2*pi+pi/4)
        p.lathe([(.3, .05), (.3, .1), (.2, .16), (.18, .34), (0, .36)], 0, 0, -.08, 'y', 18, 'grey')
        with p.at(T(0, .36, -.02) @ RX(-D(50))):
            p.lathe([(0, -.26), (.15, -.24), (.2, -.16), (.2, .1), (.15, .16), (.128, .2), (.128, .52), (.145, .54), (.145, .62), (0, .62)], ax='z', seg=18, mat='grey')
            p.cyl(.05, .3, 0, .68-.44, -.02, 'z', 10, .008, 'dark')
            p.lathe([(.06, .62), (.06, .76), (.1, .78), (.1, .82), (0, .82)], ax='z', seg=12, mat='dark')
            # the cradle and the charge athwart it
            for q in (-.2, .2): p.tube([(q, .24*math.sin(a), 1.055-.24*math.cos(a)) for a in (D(-80), D(-50), D(-20), D(0), D(20), D(50), D(80))], .02, 5, 'grey')
            p.cube(.5, .1, .05, 0, 0, .82, 'grey'); charge(p, 0, 0, 1.06)
        for q in (-1, 1): p.side([(-.28, .06), (.1, .06), (.06, .4), (-.06, .4)], .04, q*.21, mat='grey')
        p.box(.12, .16, .12, .3, .5, -.2, .02, 'dark')


def k_rack(p, x, y, z, sg, n=2):
    """The roller loader inboard of a K-gun: a stand of angle bar, its charges on two shelves."""
    W, L, H = .86, 1.15, 1.35
    with p.at(T(x, y, z) @ RY(sg*pi/2)):
        for a in (-1, 1):
            for c in (-1, 1): p.beam((a*W/2, 0, c*L/2), (a*W/2, H, c*L/2), .055, .055, 'grey'); p.cube(.16, .02, .16, a*W/2, .01, c*L/2, 'grey')
            for h in (.22, .8): p.beam((a*W/2, h, -L/2), (a*W/2, h-.04, L/2), .05, .06, 'grey')
            p.beam((a*W/2, H, -L/2), (a*W/2, H, L/2), .05, .05, 'grey'); p.rod((a*W/2, .05, -L/2), (a*W/2, H-.05, L/2), .016, 4, 'grey'); p.rod((a*W/2, H-.05, -L/2), (a*W/2, .05, L/2), .016, 4, 'grey')
        for c in (-1, 1):
            for h in (.22, .8, H): p.beam((-W/2, h, c*L/2), (W/2, h, c*L/2), .05, .05, 'grey')
        for h in (.26, .82):
            for k in range(n): charge(p, 0, h+.24, -L/2+.29+.52*k)
        # the parbuckle davit on her corner
        p.tube([(W/2+.05, 0, L/2-.05), (W/2+.05, 1.75, L/2-.05), (W/2-.02, 1.98, L/2+.06), (W/2-.2, 2.05, L/2+.3), (W/2-.3, 2.0, L/2+.52)], .035, 7, 'grey'); p.rod((W/2-.3, 2.0, L/2+.52), (W/2-.3, 1.7, L/2+.52), .01, 3, 'dark')


def dc_track(p, x, y, z, L=4.75, n=9, tip=.09):
    """A Mk 3 release track, run aft to `z` (its after end) from a fore end `L` ahead of it: charges
    lying athwart between their guide rails, the escapement and its hand gear at the end."""
    W = .98
    def Y(t): return y+.24+tip*t                 # tilted down aft; t from 0 aft to 1 forward
    for q in (-1, 1):
        for h, w in ((0, .09), (.3, .05), (.56, .05)): p.beam((x+q*W/2, Y(0)+h, z), (x+q*W/2, Y(1)+h, z+L), .05, w, 'grey')
        p.beam((x+q*.2, Y(0)-.0, z-.25), (x+q*.2, Y(1), z+L), .06, .07, 'grey')
        k = max(4, round(L/.8))
        for i in range(k+1): t = i/k; p.beam((x+q*W/2, y, z+L*t), (x+q*W/2, Y(t)+.6, z+L*t), .055, .05, 'grey'); p.cube(.16, .02, .13, x+q*W/2, y+.01, z+L*t, 'grey')
        p.beam((x+q*W/2, Y(0)+.58, z), (x+q*W/2, Y(0)+.2, z-.34), .05, .05, 'grey'); p.beam((x+q*W/2, Y(0), z), (x+q*W/2, Y(0)+.2, z-.34), .05, .05, 'grey')
        # the escapement's detents
        p.side([(z+.02, Y(0)+.0), (z+.12, Y(0)+.0), (z+.18, Y(0)+.42), (z+.06, Y(0)+.42)], .04, x+q*.38, mat='dark')
    k = max(4, round(L/.8))
    for i in range(k+1): t = i/k; p.beam((x-W/2, Y(t)-.06, z+L*t), (x+W/2, Y(t)-.06, z+L*t), .05, .06, 'grey')
    for i in range(n): t = (.32+i*(L-.6)/(n-.5))/L; charge(p, x, Y(t)+.26, z+L*t)
    p.beam((x-W/2, Y(1)+.58, z+L), (x+W/2, Y(1)+.58, z+L), .05, .05, 'grey')
    # her hand release: the pump, its lever and gauge
    p.box(.24, .34, .24, x+W/2+.18, Y(.12)+.42, z+.55, .03, 'grey'); p.rod((x+W/2+.18, Y(.12)+.55, z+.55), (x+W/2+.18, Y(.12)+1.0, z+.75), .018, 5, 'dark'); p.rod((x+W/2+.18, y, z+.55), (x+W/2+.18, Y(.12)+.3, z+.55), .04, 8, 'grey')


# ---- directors, lights, instruments --------------------------------------------------------------------
def mk37(p, x, y, z, fd=True):
    """The Mk 37 director on its barbette's roller path, laid ahead, its rangefinder's ears out abeam;
    `fd` the Mk 4 radar's twin troughs over it. y: the roller path."""
    with p.at(T(x, y, z)):
        p.lathe([(1.5, -.08), (1.58, -.06), (1.58, .02), (1.5, .05), (0, .05)], ax='y', seg=36, mat='grey')
        # her shield: outline in plan (x, z), roof sloping to the front
        A = [(1.02, 1.5), (1.4, 1.1), (1.46, .6), (1.46, -1.1), (1.2, -1.6), (.5, -1.72)]
        out = A+[(-a, c) for a, c in reversed(A)]
        rf = lambda xx, zz: 1.98 if zz < .35 else 1.98-(zz-.35)*.72
        p.prism(out, .05, rf, 'grey', bottom=False, top=False)
        p.tube([(a, .09, c) for a, c in out], .03, 5, 'grey', closed=True)
        # her roof in its two plates, with a strap along the break; the sides' upper corner by the break
        R = [(1.46, 1.98, .35), (1.46, 1.98, -1.1), (1.2, 1.98, -1.6), (.5, 1.98, -1.72)]; p.add(R+[(-a, b_, c) for a, b_, c in reversed(R)], [tuple(range(8))], 'grey')
        G = [(1.46, 1.98, .35), (1.46, rf(0, .6), .6), (1.4, rf(0, 1.1), 1.1), (1.02, rf(0, 1.5), 1.5)]; facing(p, G+[(-a, b_, c) for a, b_, c in reversed(G)], (0, 1, 0), 'grey')
        for q in (-1, 1): p.add([(q*1.46, 1.98, -1.1), (q*1.46, 1.98, .35), (q*1.46, rf(0, .6), .6)], [(0, 1, 2), (2, 1, 0)] if False else [(0, 1, 2) if q > 0 else (2, 1, 0)], 'grey')
        p.beam((-1.46, 1.98, .35), (1.46, 1.98, .35), .06, .02, 'grey')
        # rangefinder: 15 feet across, its ears and their windows
        for q in (-1, 1):
            p.lathe([(.36, 1.4), (.36, 1.52), (.27, 1.56), (.25, 2.0), (.24, 2.32), (.29, 2.34), (.29, 2.6), (.24, 2.64), (0, 2.64)], 0, 1.2, .18, 'x' if q > 0 else '-x', 20, 'grey')
            p.cube(.2, .16, .04, q*2.47, 1.2, .46, 'glass'); p.cube(.26, .22, .03, q*2.47, 1.2, .445, 'grey')
            # her layers' ports and their doors in the sloping front, side door and rungs
            with p.at(T(q*.55, 1.36, 1.26) @ RX(-.0)): p.cube(.34, .22, .5, 0, .0, .1, 'grey'); p.cube(.24, .13, .03, 0, 0, .36, 'glass')
            with p.at(T(q*1.46, .25, -.55) @ RY(q*pi/2)):
                p.plate(rrect(-.28, 0, .28, 1.3, .09, 3), .05, m=T(0, 0, .015), c=.012, mat='grey')
                for h in (.25, 1.0): p.cube(.09, .035, .05, .25, h, .05, 'dark')
            p.rungs(q*1.46, .15, 1.95, -.0, 'x+' if q > 0 else 'x-', .34, .3, .09)
            p.tube([(q*1.3, 1.99, .3), (q*1.3, 2.35, .3), (q*1.3, 2.35, -1.2), (q*1.3, 1.99, -1.2)], .016, 5, 'rail')
        p.plate(rrect(-.32, -.32, .32, .32, .08, 3), .08, m=T(.62, 2.02, -.5) @ RX(-pi/2), c=.02, mat='grey'); p.lathe([(.3, 1.98), (.3, 2.28), (.26, 2.31), (0, 2.33)], -.62, 0, -.45, 'y', 18, 'grey')
        for a in (-50, 0, 50): m = T(-.62, 2.2, -.45) @ RY(D(a)); p.push(m); p.cube(.16, .08, .03, 0, 0, .295, 'glass'); p.pop()
        p.box(.5, .5, .3, 0, .9, -1.82, .03, 'grey')
        if fd:
            # the lattice stand and the Mk 4's two half-cylinder troughs, laid a little up
            for q in (-1, 1):
                p.tube([(q*.62, 1.98, .0), (q*.34, 3.4, -.3)], .045, 6, 'grey'); p.tube([(q*.62, 1.98, -1.1), (q*.34, 3.4, -.62)], .045, 6, 'grey'); p.rod((q*.62, 1.98, .0), (q*.34, 3.4, -.62), .025, 5, 'grey'); p.rod((q*.62, 1.98, -1.1), (q*.34, 3.4, -.3), .025, 5, 'grey')
            for zz in (.0, -1.1): p.rod((-.62, 1.98, zz), (.34, 3.4, -.3 if zz == 0 else -.62), .025, 5, 'grey'); p.rod((.62, 1.98, zz), (-.34, 3.4, -.3 if zz == 0 else -.62), .025, 5, 'grey')
            p.box(.86, .12, .5, 0, 3.43, -.46, .02, 'grey')
            for q in (-1, 1): p.beam((q*.32, 3.45, -.46), (q*.32, 3.97, -.38), .1, .14, 'grey')
            p.cyl(.11, 1.0, 0, 3.97, -.38, 'x', 14, .015, 'grey')
            with p.at(T(0, 3.97, -.38) @ RX(-D(12))):
                for s_ in (-1, 1):
                    n, m = 6, 10; V = []; hw = .98
                    for k, off in ((0, 0), (1, -.025)):
                        for i in range(n+1):
                            for j in range(m+1): a = lerp(-1.25, 1.25, j/m); V.append((lerp(-hw, hw, i/n), s_*.47+.44*math.sin(a), .62-(.5+off)*math.cos(a)+(0 if k == 0 else 0)))
                    M = m+1; o = (n+1)*M; F = []
                    for i in range(n):
                        for j in range(m): q = (i*M+j, (i+1)*M+j, (i+1)*M+j+1, i*M+j+1); F += [q, tuple(o+t for t in q[::-1])]
                    rim = [i*M for i in range(n+1)]+[n*M+j for j in range(1, M)]+[i*M+m for i in range(n-1, -1, -1)]+[j for j in range(m-1, 0, -1)]
                    p.add(V, F+[(a, o+a, o+c, c) for a, c in zip(rim, rim[1:]+rim[:1])], 'grey')
                    for i in range(n+1): p.tube([(lerp(-hw, hw, i/n), s_*.47+.45*math.sin(a), .62-.52*math.cos(a)) for a in [lerp(-1.25, 1.25, j/8) for j in range(9)]], .018, 4, 'grey')
                    for j in (-1.25, 0, 1.25): p.tube([(-hw, s_*.47+.45*math.sin(j), .62-.52*math.cos(j)), (hw, s_*.47+.45*math.sin(j), .62-.52*math.cos(j))], .022, 5, 'grey')
                    for q in (-1, 1):
                        E = [(s_*.47+.43*math.sin(lerp(-1.25, 1.25, j/m)), .62-.51*math.cos(lerp(-1.25, 1.25, j/m))) for j in range(m+1)]; k_ = m+1
                        p.add([(q*hw+d, a, c) for d in (.012, -.012) for a, c in E], [tuple(range(k_)), tuple(range(2*k_-1, k_-1, -1))]+[(j, k_+j, k_+(j+1) % k_, (j+1) % k_) for j in range(k_)], 'grey')
                    p.beam((-hw+.06, s_*.47, .5), (hw-.06, s_*.47, .5), .05, .05, 'dark')
                    for i in range(12): p.cube(.018, .3, .018, lerp(-hw+.12, hw-.12, i/11), s_*.47, .54, 'dark')
                for q in (-1, 1): p.beam((q*.4, -.9, .1), (q*.4, .9, .1), .06, .08, 'grey'); p.beam((q*.4, 0, 0), (q*.4, 0, .12), .08, .1, 'grey')
                p.beam((-.98, .0, .42), (.98, .0, .42), .04, .06, 'grey')


def light36(p, x, y, z, yaw=0, pitch=0, r=.5):
    """A 36-inch searchlight: its pedestal, yoke, drum, shuttered front and lamp house."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.4, 0), (.4, .05), (.26, .1), (.2, .3), (.3, .36), (.3, .46), (0, .46)], ax='y', seg=20, mat='grey'); p.bolts(10, .35, 0, .05, 0, r=.018)
        c = .46+r+.16
        for q in (-1, 1): p.side([(-.16, .42), (.16, .42), (.09, c+.08), (-.09, c+.08)], .05, q*(r+.1), mat='grey'); p.cyl(.09, .12, q*(r+.09), c, 0, 'x', 14, .012, 'dark')
        p.cube(2*r+.24, .06, .34, 0, .44, 0, 'grey')
        with p.at(T(0, c, 0) @ RX(-pitch)):
            p.lathe([(0, -.44), (r*.5, -.42), (r*.86, -.34), (r, -.22), (r, .3), (r+.03, .31), (r+.03, .37), (r-.03, .37), (r-.03, .33), (0, .33)], ax='z', seg=30, mat='grey')
            p.lathe([(r-.03, .345), (0, .35)], ax='z', seg=30, mat='glass')
            for k in range(-4, 5): w = 2*math.sqrt(max(0, (r-.03)**2-(k*.105)**2)); p.cube(w, .012, .05, 0, k*.105, .37, 'dark')
            p.box(.3, .22, .44, 0, r+.08, .02, .03, 'grey'); p.lathe([(.1, 0), (.1, .1), (.13, .11), (.13, .16), (0, .18)], 0, r+.16, .02, 'y', 12, 'grey'); p.box(.34, .24, .4, 0, -r-.06, .0, .03, 'grey')
            for q in (-1, 1): p.tube([(q*.36, r*.55, -.36), (q*.4, r*.55, -.62), (q*.4, -r*.2, -.62), (q*.36, -r*.2, -.36)], .016, 5, 'dark')


def signal12(p, x, y, z, yaw=0, h=1.25):
    """A 12-inch signal light on its post."""
    p.lathe([(.12, 0), (.12, .03), (.05, .06), (.045, h), (0, h)], x, y, z, 'y', 10, 'grey')
    with p.at(T(x, y+h, z) @ RY(yaw)):
        for q in (-1, 1): p.beam((0, 0, 0), (q*.23, .08, 0), .03, .03, 'grey'); p.beam((q*.23, .06, 0), (q*.23, .3, 0), .03, .05, 'grey')
        p.lathe([(0, -.2), (.13, -.18), (.19, -.08), (.19, .16), (.21, .17), (.21, .2), (.18, .2), (.18, .18), (0, .18)], 0, .28, 0, 'z', 20, 'grey'); p.lathe([(.18, .185), (0, .19)], 0, .28, 0, 'z', 16, 'glass')
        for k in range(-3, 4): p.cube(.35*math.sqrt(1-(k/4)**2), .01, .02, 0, .28+k*.045, .2, 'dark')
        p.box(.1, .08, .16, 0, .5, 0, .01, 'grey')


def pelorus(p, x, y, z):
    p.lathe([(.2, 0), (.2, .04), (.12, .08), (.1, .9), (.19, 1.0), (.2, 1.12), (.17, 1.16), (0, 1.16)], x, y, z, 'y', 18, 'grey'); p.lathe([(.15, 1.165), (0, 1.17)], x, y, z, 'y', 14, 'glass'); p.beam((x-.14, y+1.2, z), (x+.14, y+1.2, z), .02, .05, 'brass')


def torp_director(p, x, y, z, yaw=0):
    """A Mk 27 torpedo director on its stand."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.26, 0), (.26, .05), (.14, .1), (.13, .85), (.24, .92), (.24, 1.0), (0, 1.0)], ax='y', seg=16, mat='grey'); p.box(.62, .22, .44, 0, 1.12, 0, .03, 'grey'); p.lathe([(.16, 1.23), (.16, 1.26), (0, 1.26)], -.12, 0, 0, 'y', 14, 'glass')
        p.cyl(.05, .62, .16, 1.33, 0, 'z', 12, .008, 'dark'); p.cube(.06, .1, .06, .16, 1.26, 0, 'grey')
        for q in (-1, 1): p.handwheel(.09, q*.34, 1.1, 0, ax='x', mat='dark', knob=False)


def mk51(p, x, y, z, yaw=0):
    """A Mk 51 director: pedestal, the gunner's back ring and the Mk 14 sight between his handlebars."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.28, 0), (.28, .05), (.13, .11), (.11, .82), (.17, .88), (.17, .98), (0, .98)], ax='y', seg=16, mat='grey'); p.bolts(8, .235, 0, .05, 0, r=.016)
        for q in (-1, 1): p.side([(-.09, .96), (.09, .96), (.05, 1.32), (-.05, 1.32)], .03, q*.16, mat='grey')
        p.box(.26, .24, .36, 0, 1.26, .05, .03, 'grey'); p.box(.2, .16, .2, 0, 1.46, .1, .02, 'dark'); p.cube(.14, .1, .02, 0, 1.46, .21, 'glass')
        for q in (-1, 1): p.tube([(q*.13, 1.22, -.1), (q*.25, 1.23, -.34), (q*.27, 1.32, -.55), (q*.2, 1.36, -.72)], .02, 6, 'dark')


# ---- radars and aerials ----------------------------------------------------------------------------------------
def radar_sg(p, x, y, z, yaw=0):
    """The SG's cut paraboloid, 48 inches by 15, on its housing."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.27, 0), (.27, .05), (.22, .07), (.22, .46), (.17, .54), (.1, .56), (.1, .74), (0, .74)], ax='y', seg=18, mat='grey')
        n, m = 12, 4; V = []
        for k in (0, .02):
            for i in range(n+1):
                for j in range(m+1): a = lerp(-.61, .61, i/n); c = lerp(-.19, .19, j/m); V.append((a, .95+c, -.24+(a*a+c*c)*.62-k))
        M = m+1; o = (n+1)*M; F = []
        for i in range(n):
            for j in range(m): q = (i*M+j, (i+1)*M+j, (i+1)*M+j+1, i*M+j+1); F += [q, tuple(o+t for t in q[::-1])]
        rim = [i*M for i in range(n+1)]+[n*M+j for j in range(1, M)]+[i*M+m for i in range(n-1, -1, -1)]+[j for j in range(m-1, 0, -1)]
        for a, c in zip(rim, rim[1:]+rim[:1]): F.append((a, o+a, o+c, c))
        p.add(V, F, 'grey')
        for q in (-.35, 0, .35): p.beam((q, .74, -.27+q*q*.62), (q, 1.16, -.27+q*q*.62), .03, .04, 'grey')
        p.beam((0, .7, 0), (0, .95, -.28), .12, .08, 'grey'); p.tube([(0, .74, 0), (0, .76, .24), (0, .84, .36), (0, .93, .36)], .026, 8, 'grey'); p.box(.13, .1, .1, 0, .95, .33, .015, 'dark')


def radar_sc(p, x, y, z, yaw=0, w=4.57, h=1.37):
    """The SC-2's bedspring, 15 feet by 4 and a half: its frame, the reflecting mesh, two rows of dipoles, the IFF row over it."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(.27, 0), (.27, .06), (.2, .1), (.2, .3), (.13, .38), (.1, .4), (.1, 1.75), (0, 1.76)], ax='y', seg=16, mat='grey')
        y0 = .62; Z = -.14
        for yy in (y0, y0+h/2, y0+h): p.tube([(-w/2, yy, Z), (w/2, yy, Z)], .035, 6, 'grey')
        for i in range(9): X = lerp(-w/2, w/2, i/8); p.tube([(X, y0, Z), (X, y0+h, Z)], .028, 5, 'grey')
        for i in range(33): X = lerp(-w/2, w/2, i/32); p.rod((X, y0, Z+.03), (X, y0+h, Z+.03), .007, 3, 'rail')
        for j in range(12): yy = lerp(y0, y0+h, j/11); p.rod((-w/2, yy, Z+.03), (w/2, yy, Z+.03), .007, 3, 'rail')
        for i in range(8):
            for j in range(2):
                X = lerp(-w/2, w/2, (i+.5)/8); yy = lerp(y0, y0+h, (j+.5)/2); p.rod((X, yy, Z), (X, yy, .26), .018, 5, 'grey'); p.rod((X-.04, yy-.26, .26), (X-.04, yy+.26, .26), .02, 5, 'dark'); p.rod((X+.04, yy-.26, .26), (X+.04, yy+.26, .26), .012, 4, 'dark')
        for q in (-1, 1):       # its back truss
            p.tube([(0, .5, -.02), (q*w*.44, y0+.1, Z-.02)], .025, 5, 'grey'); p.tube([(0, 1.7, -.02), (q*w*.44, y0+h-.1, Z-.02)], .025, 5, 'grey'); p.tube([(q*.1, 1.0, 0), (q*w*.25, y0+h/2, Z)], .03, 5, 'grey')
            p.tube([(q*w*.25, y0, Z), (q*w*.25, y0+h/2, Z-.28), (q*w*.25, y0+h, Z)], .02, 5, 'grey')
        p.tube([(-w*.25, y0+h/2, Z-.28), (w*.25, y0+h/2, Z-.28)], .025, 5, 'grey')
        t = y0+h
        for i in range(8): X = lerp(-w/2+.5, w/2-.5, i/7); p.rod((X, t, Z), (X, t+.42, .06), .014, 4, 'grey'); p.rod((X, t+.42, -.1), (X, t+.42, .26), .014, 4, 'dark')
        p.tube([(-w/2+.5, t+.42, .06), (w/2-.5, t+.42, .06)], .02, 5, 'grey')


# ---- her upperworks' furniture ---------------------------------------------------------------------------------------
def oval(hw, hl, n=36, sq=.5, z=0):
    """A stack's outline: straight sides, round ends (`sq` how much of the length is straight)."""
    out = []
    for i in range(n):
        a = 2*pi*i/n; c, s = math.cos(a), math.sin(a); L = hl*sq
        out.append((hw*c, z+(L if s >= 0 else -L)*(1 if abs(s) > 1e-9 else 0)+(hl-L)*s))
    return out


def stack(p, z, hl, hw, y0, y1, rake, sheer, cap=.95, sq=.35):
    """A raked funnel: casing, its hoops, the cap round its mouth with its rim, the uptakes' mouth black within.
    z its middle at y0; `rake` metres aft a metre up; `sheer` how far its after lip lies under its fore lip."""
    n = 40; O = oval(hw, hl, n, sq)
    zc = lambda y: z-rake*(y-y0)
    def ring(k, y, tilt=0.0): return [(x*k, y+tilt*(q/hl), zc(y+tilt*(q/hl))+q*k) for x, q in O]
    s = sheer/2; ym = y1-s
    rings = [ring(1, y0)]+[ring(1, lerp(y0, ym-cap, t)) for t in (.33, .66, 1)]
    # the cap flares a hand's breadth outside the casing
    p.loft(rings+[ring(1, ym-.05, s)], 'grey', caps=False)
    p.loft([ring(1.0, ym-cap-.04, s*.6), ring(1.045, ym-cap, s*.6), ring(1.05, ym-.06, s), ring(1.035, ym, s), ring(.985, ym, s), ring(.97, ym-.08, s), ring(.95, ym-.9, s)], 'grey', caps=False)
    inn = ring(.95, ym-.9, s); p.add(inn, [tuple(range(n))[::-1]], 'black')
    # the uptakes' dividing plate and the grating over the mouth
    for q in (-.45, 0, .45): a = ym+s*q-.12; p.beam((-hw*.93, a, zc(a)+q*hl), (hw*.93, a, zc(a)+q*hl), .05, .16, 'dark')
    p.beam((0, ym+s*.93-.14, zc(ym)+hl*.93), (0, ym-s*.93-.14, zc(ym)-hl*.93), .05, .16, 'dark')
    for y in (lerp(y0, ym-cap, .2), lerp(y0, ym-cap, .5), lerp(y0, ym-cap, .8)): p.tube(ring(1.004, y), .024, 5, 'grey', closed=True)
    p.tube(ring(1.045, ym-.02, s), .035, 6, 'grey', closed=True)
    # rungs up one side of its after face and hand rail round under the cap
    for k in range(int((ym-cap-y0-.4)/.34)):
        y = y0+.4+.34*k; q = -hl*.98; Z = zc(y)+q; p.tube([(-.2, y, Z+.03), (-.2, y, Z-.12), (.2, y, Z-.12), (.2, y, Z+.03)], .013, 4, 'rail')
    p.tube([(x*1.07+.0, y, q) for x, y, q in ring(1.02, ym-cap-.28, s*.5)], .015, 5, 'rail', closed=True)
    return zc


def louvre(p, x, y, z, side, w, h, n=9, d=.1):
    """A louvred air intake let into a wall."""
    a = {'z+': 0, 'z-': pi, 'x+': pi/2, 'x-': -pi/2}[side] if isinstance(side, str) else side
    with p.at(T(x, y, z) @ RY(a)):
        for (cx, cy, ww, hh) in ((0, h/2, w+.1, .07), (0, -h/2, w+.1, .07), (w/2, 0, .07, h-.07), (-w/2, 0, .07, h-.07)): p.cube(ww, hh, d+.04, cx, cy, d/2, 'grey')
        p.cube(w, h, .02, 0, 0, .01, 'black')
        for k in range(n): p.cube(w-.05, .015, d*1.1, 0, -h/2+h*(k+.5)/n, d*.55, 'grey', RX(.7))


def torp_crane(p, x, y0, y1, z, yaw, back=2.7, fore=1.9):
    """A torpedo handling crane: a post and the beam it swings, its trolley and tackle."""
    p.lathe([(.32, 0), (.32, .05), (.2, .12), (.17, .3), (.15, y1-y0-.2), (.2, y1-y0-.15), (.2, y1-y0+.02), (0, y1-y0+.02)], x, y0, z, 'y', 18, 'grey')
    with p.at(T(x, y1, z) @ RY(yaw)):
        p.cube(.2, .03, back+fore, 0, .2, (fore-back)/2, 'grey'); p.cube(.2, .03, back+fore, 0, -.04, (fore-back)/2, 'grey'); p.cube(.04, .24, back+fore, 0, .08, (fore-back)/2, 'grey')
        for q in (1, -1): L = fore if q > 0 else back; p.beam((0, -.75, q*.14), (0, -.05, q*L*.62), .07, .08, 'grey')
        zt = -back*.86; p.box(.3, .2, .34, 0, -.16, zt, .03, 'dark')
        for q in (-1, 1): p.cyl(.05, .04, q*.12, -.0, zt+.1, 'x', 10, .005, 'dark'); p.cyl(.05, .04, q*.12, -.0, zt-.1, 'x', 10, .005, 'dark')
        p.rod((0, -.2, zt), (0, -.62, zt), .012, 4, 'dark'); p.lathe([(0, 0), (.06, .03), (.06, .16), (0, .2)], 0, -.8, zt, 'y', 10, 'dark')
        p.box(.24, .3, .3, 0, -.45, -.28, .03, 'grey'); p.handwheel(.16, .2, -.45, -.28, ax='x', mat='dark', knob=False)


def carley(p, x, y, z, m, w=1.55, l=3.05, r=.2, nest=1):
    """Carley floats on edge or flat, one in another: a fat ring in canvas, its becketed line, net and grating. `m` turns it from lying flat."""
    for k in range(nest):
        with p.at(T(x, y, z) @ m @ T(0, k*r*1.9, 0)):
            a, c = w/2-r, l/2-r; e = a*.98; pts = []
            for cx, cz, a0 in ((a-e, c-e, 0), (-(a-e), c-e, pi/2), (-(a-e), -(c-e), pi), (a-e, -(c-e), 1.5*pi)):
                for j in range(6): t = a0+pi/2*j/5; pts.append((cx+e*math.cos(t), 0, cz+e*math.sin(t)))
            p.tube(pts, r, 10, 'canvas', closed=True)
            o = [(q[0]*(1+(r+.035)/math.hypot(q[0], q[2])), 0, q[2]*(1+(r+.035)/math.hypot(q[0], q[2]))) for q in pts]; p.tube(o, .013, 4, 'rail', closed=True)
            for j in range(0, len(pts), 2): u = Vector(pts[j]); p.lathe([(r+.012, -.035), (r+.012, .035)], *u, 'z', 10, 'grey', r=RY(math.atan2(pts[(j+1) % len(pts)][0]-pts[j-1][0], pts[(j+1) % len(pts)][2]-pts[j-1][2])))
            W, L = w-2*r, l-2*r
            for j in range(9): p.cube(W+.06, .03, .1, 0, -.09, (j-4)*L/9.6, 'wood')
            for q in (-1, 0, 1): p.cube(.07, .03, L, q*W*.36, -.12, 0, 'wood')
            for q in (-1, 1): p.tube([(q*(w/2-r*.4), .07, -l*.28), (q*(w/2-r*.7), .1, 0), (q*(w/2-r*.4), .07, l*.28)], .02, 5, 'wood')


def netbasket(p, x, y, z, l, w=.6, h=.62, yaw=0, curve=None):
    """A floater net in its basket: bent bar and mesh, the net's floats heaped in it."""
    with p.at(T(x, y, z) @ RY(yaw)):
        n = max(3, round(l/.45)); U = [(-w/2, h), (-w/2, h*.35), (-w*.3, .04), (w*.3, .04), (w/2, h*.35), (w/2, h)]
        for i in range(n+1): Z = lerp(-l/2, l/2, i/n); p.tube([(a, c, Z) for a, c in U], .018, 4, 'rail')
        for a, c in U: p.tube([(a, c, -l/2), (a, c, l/2)], .018, 4, 'rail')
        for e in (-1, 1): p.tube([(-w/2, h, e*l/2), (w/2, h, e*l/2)], .018, 4, 'rail'); p.tube([(-w/2, h*.5, e*l/2), (w/2, h*.5, e*l/2)], .014, 4, 'rail')
        rnd = [math.sin(17.3*i+3.1)*.5+.5 for i in range(200)]; k = 0
        rows = max(3, int(l/.2))
        for i in range(rows):
            for j in range(3):
                X = (j-1)*w*.27+(rnd[k]-.5)*.05; Z = lerp(-l/2+.14, l/2-.14, i/(rows-1)); Y = h*(.62+.22*rnd[k+1 if k < 198 else 0])-abs(j-1)*.05; k = (k+2) % 198
                p.lathe([(0, -.075), (.08, -.03), (.08, .03), (0, .075)], X, Y, Z, 'x', 5, 'dark')
        p.cube(w*.82, h*.5, l-.1, 0, h*.36, 0, 'canvas')


def vent_goose(p, x, y, z, h=1.0, r=.14, yaw=0):
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(r*1.6, 0), (r*1.6, .04), (r, .06), (r, .1)], ax='y', seg=12, mat='grey')
        p.tube([(0, .05, 0), (0, h, 0), (0, h+r*1.1, r*.45), (0, h+r*1.55, r*1.6), (0, h+r*1.1, r*2.75), (0, h-.02, r*3.2)], r, 12, 'grey')


def mushroom(p, x, y, z, r=.26, h=.75):
    p.lathe([(r*1.1, 0), (r*1.1, .04), (r*.72, .06), (r*.72, h*.62), (r*1.25, h*.64), (r*1.35, h*.72), (r*1.3, h*.84), (r*.85, h*.96), (0, h)], x, y, z, 'y', 15, 'grey')
    p.cyl(.03, .1, x, y+h+.03, z, 'y', 8, .004, 'dark')


def hatch(p, x, y, z, w=.8, l=1.1, yaw=0, coam=.24, open_=False):
    with p.at(T(x, y, z) @ RY(yaw)):
        p.prism(rrect(-w/2, -l/2, w/2, l/2, .12, 4), 0, coam, 'grey', bottom=False); p.prism(rrect(-w/2-.04, -l/2-.04, w/2+.04, l/2+.04, .14, 4), coam, coam+.05, 'grey')
        for q in (-1, 1):
            for k in (-.3, .3): p.cube(.05, .07, .1, q*(w/2+.05), coam+.03, k*l, 'dark')
        p.beam((-w*.3, coam+.07, 0), (w*.3, coam+.07, 0), .05, .04, 'grey'); p.lathe([(.12, coam+.05), (.12, coam+.09), (0, coam+.1)], 0, 0, l*.2, 'y', 12, 'dark')


def hosereel(p, x, y, z, yaw=0, r=.34, w=.5):
    with p.at(T(x, y, z) @ RY(yaw)):
        c = r+.2
        for q in (-1, 1):
            p.lathe([(r, -.015), (r, .015), (r-.03, .015), (r-.03, -.015), (r, -.015)], q*w/2, c, 0, 'x', 16, 'grey')
            for k in range(3): a = pi*k/3; p.beam((q*w/2, c+(r-.02)*math.cos(a), (r-.02)*math.sin(a)), (q*w/2, c-(r-.02)*math.cos(a), -(r-.02)*math.sin(a)), .03, .02, 'grey')
            for e in (-1, 1): p.beam((q*(w/2+.05), 0, e*.24), (q*(w/2+.05), c, 0), .045, .045, 'grey')
        for k in range(4): p.ring(r*.62, .066, (k-1.5)*w*.235, c, 0, 'x', 14, 4, 'canvas')
        p.cyl(.05, w+.16, 0, c, 0, 'x', 10, .006, 'dark'); p.cyl(r*.56, w-.02, 0, c, 0, 'x', 16, .0, 'grey')


def ready_box(p, x, y, z, w=1.0, h=.75, d=.5, yaw=0):
    with p.at(T(x, y, z) @ RY(yaw)):
        p.box(w, h-.08, d, 0, h/2+.03, 0, .02, 'grey'); p.box(w+.05, .06, d+.05, 0, h+.02, 0, .015, 'grey')
        for q in (-1, 1): p.cube(.05, .12, .03, q*w*.32, h-.06, d/2+.02, 'dark'); p.cube(.06, .06, d, q*(w/2-.1), .03, 0, 'dark')


def bitt(p, x, y, z, yaw=0, r=.13, h=.5, gap=.62):
    with p.at(T(x, y, z) @ RY(yaw)):
        p.plate(rrect(-.22, -gap/2-.24, .22, gap/2+.24, .1, 3), .05, m=T(0, .025, 0) @ RX(-pi/2), c=.01, mat='grey')
        for q in (-1, 1): p.lathe([(r*1.25, .04), (r, .1), (r*.96, h-.12), (r*1.05, h-.08), (r*1.25, h-.05), (r*1.25, h-.01), (r*1.05, h+.02), (0, h+.03)], 0, 0, q*gap/2, 'y', 14, 'grey')


def chock(p, x, y, z, yaw=0, L=.86, h=.34):
    """A closed chock at her deck edge: an oval ring of cast steel on its foot."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.plate(rrect(-.13, -L/2, .13, L/2, .06, 3), .05, m=T(0, .025, 0) @ RX(-pi/2), c=.01, mat='grey'); w = L*.36
        pts = [(0, h/2+.05+(h/2-.03)*math.sin(a), w*math.copysign(abs(math.cos(a))**.7, math.cos(a))) for a in [2*pi*k/16 for k in range(16)]]
        p.tube(pts, .062, 8, 'grey', closed=True)


def stanchions(p, pts, h=1.0, wires=3, every=1.75, brace=0):
    """Lifelines on their stanchions along points at their feet, each stanchion's foot and, every `brace`, its stay."""
    q = [Vector(a) for a in pts]; k = 0
    for w in range(wires): y = h*(.36, .68, 1)[w] if wires == 3 else h*(w+1)/wires; p.tube([a+Vector((0, y, 0)) for a in q], .0135, 3, 'rail')
    for i, (a, c) in enumerate(zip(q, q[1:])):
        n = max(1, round((c-a).length/every))
        for j in range(n+(1 if i == len(q)-2 else 0)): s = a+(c-a)*(j/n); p.tube([s, s+Vector((0, h+.02, 0))], .021, 5, 'rail'); p.lathe([(.05, 0), (.022, .08)], *s, 'y', 5, 'rail')


KINDS = {'dp30': (five38e, 1), 'tt5': (quint, 5), 'tt5s': (quint_shield, 5), 'tt4s': (quad, 4)}
