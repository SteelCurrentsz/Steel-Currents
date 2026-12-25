"""Steel Currents: Naval Battles. Her guns, each in its own mounting's frame:
the foot of the mounting at the origin, laid level along +Z. Each function draws
what trains into `b` and what elevates, about (0, ty, tz), into `g` -- which is
drawn in the same frame -- and gives (ty, tz)."""
from ship import *


def five38(b, g):
    """5"/38 Mk 12 on the open Mk 30 mounting: 127 mm, 4.83 m of bore."""
    ty, tz = 1.72, 0.0
    b.lathe([(0, 0), (1.12, 0), (1.12, .12), (1.0, .16), (1.0, .3), (0, .3)], ax='y', seg=24, mat='grey')
    b.bolts(20, 1.06, 0, .12, 0, r=.035)
    b.lathe([(.92, .3), (.92, .42), (.0, .42)], ax='y', seg=24, mat='grey')
    # the carriage: two cheeks up to the trunnions, webbed, tied fore and aft
    for q in (-1, 1):
        b.side([(-.85, .4), (.8, .4), (.62, .95), (.3, ty+.2), (.12, ty+.3), (-.2, ty+.28), (-.42, ty), (-.72, 1.0)], .09, q*.52, mat='grey')
        b.side([(-.62, .55), (.58, .55), (.25, 1.3), (-.35, 1.3)], .05, q*.59, mat='grey')
        b.cyl(.2, .16, q*.62, ty, 0, 'x', 14, .02, 'grey'); b.cyl(.09, .1, q*.74, ty, 0, 'x', 10, .01, 'dark')
    b.cube(1.0, .5, .08, 0, .66, .72, 'grey'); b.cube(1.0, .4, .08, 0, .62, -.74, 'grey')
    # working platform, grating, its brackets and rail
    b.prism([(-1.75, .55), (-1.75, -1.2), (-1.35, -1.95), (1.35, -1.95), (1.75, -1.2), (1.75, .55), (.62, .55), (.62, -.85), (-.62, -.85), (-.62, .55)], .36, .42, 'dark')
    for q in (-1, 1):
        for z in (-1.0, -.3, .35): b.beam((q*.8, .18, z), (q*1.7, .36, z), .06, .1, 'grey')
        b.rail([(q*1.72, .42, .5), (q*1.72, .42, -1.18), (q*1.34, .42, -1.9)], .95, 2, 1.1)
        # pointer's and trainer's stations: gearbox, handwheels, seat, sight
        b.box(.34, .62, .42, q*.98, 1.0, .12, .03, 'grey'); b.cube(.12, .5, .12, q*.98, .62, .12, 'grey')
        b.handwheel(.2, q*.98, 1.1, -.2, ax='z', mat='dark', knob=False); b.handwheel(.2, q*1.24, 1.1, .12, ax='x', mat='dark', knob=False)
        b.cube(.36, .05, .34, q*1.1, .98, -.62, 'canvas'); b.cube(.34, .36, .05, q*1.1, 1.18, -.8, 'canvas'); b.rod((q*1.1, .42, -.62), (q*1.1, .96, -.62), .04, 6, 'grey')
        b.beam((q*.6, ty+.05, .1), (q*.96, ty+.18, .1), .07, .07, 'grey')
        b.cyl(.075, .72, q*.98, ty+.22, .16, 'z', 10, .01, 'dark'); b.cyl(.1, .1, q*.98, ty+.22, .54, 'z', 10, .01, 'grey'); b.cyl(.06, .12, q*.98, ty+.22, -.26, 'z', 8, .01, 'dark')
    # sight-setter's box, fuse setter with its three cups, ready shell
    b.box(.42, .4, .3, -.98, 1.45, -.28, .03, 'grey'); b.box(.5, .72, .4, 1.3, .8, -1.25, .03, 'grey')
    for k in range(3): b.cyl(.09, .1, 1.15+.15*k, 1.18, -1.25, 'y', 10, .01, 'dark')
    # ---- the gun: slide, housing, recoil cylinder, rammer, barrel
    m = 'gun'
    g.box(.62, .56, 1.5, 0, ty-.02, -.2, .04, 'grey'); g.box(.5, .5, .72, 0, ty+.02, -1.2, .04, 'grey')
    g.cyl(.12, 1.7, 0, ty+.38, -.3, 'z', 12, .02, 'grey'); g.cyl(.075, .5, 0, ty+.38, .75, 'z', 10, .01, 'dark')
    for q in (-1, 1): g.cyl(.085, 1.2, q*.22, ty+.34, -.35, 'z', 10, .02, 'grey'); g.cyl(.11, .2, q*.4, ty, 0, 'x', 12, .01, 'grey')
    g.cube(.16, .1, 1.5, .3, ty+.2, -1.35, 'grey'); g.cube(.4, .05, .95, 0, ty-.18, -1.72, 'dark'); g.cube(.05, .2, .9, .2, ty-.1, -1.72, 'dark')
    g.lathe([(0, .5), (.27, .5), (.27, .8), (.225, .9), (.225, 1.35), (.185, 1.55), (.165, 2.6), (.135, 4.0), (.13, 4.02), (.145, 4.1), (.145, 4.2), (.13, 4.24), (.066, 4.24), (.064, 3.7), (0, 3.7)], 0, ty, 0, 'z', 20, m)
    return ty, tz


def five51(b, g):
    """5"/51 Mk 7 on the Mk 15 pedestal, with its open sights: the merchantman's and early escort carrier's gun."""
    ty, tz = 1.62, 0.0
    b.lathe([(0, 0), (.85, 0), (.85, .1), (.74, .16), (.5, .45), (.42, .8), (.5, .92), (0, .92)], ax='y', seg=24, mat='grey')
    b.bolts(16, .79, 0, .1, 0, r=.035)
    for a in range(8): b.push(RY(pi/4*a)); b.side([(.4, .14), (.72, .14), (.42, .7)], .04, 0, mat='grey'); b.pop()
    b.lathe([(.56, .92), (.56, 1.04), (0, 1.04)], ax='y', seg=20, mat='grey')
    for q in (-1, 1):
        b.side([(-.42, 1.0), (.42, 1.0), (.24, ty+.16), (.1, ty+.24), (-.14, ty+.24), (-.26, ty+.12)], .1, q*.4, mat='grey')
        b.cyl(.16, .1, q*.5, ty, 0, 'x', 14, .015, 'grey')
        b.beam((q*.45, 1.1, 0), (q*1.0, 1.1, -.1), .1, .1, 'grey'); b.box(.26, .3, .3, q*.95, 1.16, .05, .03, 'grey')
        b.handwheel(.24, q*.95, 1.2, -.22, ax='z', mat='dark', knob=False)
        b.beam((q*.5, 1.0, -.2), (q*1.0, .62, -.75), .06, .1, 'grey'); b.cube(.34, .05, .34, q*1.0, .66, -.8, 'canvas')
        b.beam((q*.45, ty+.1, .05), (q*.62, ty+.3, .05), .06, .06, 'grey'); b.cyl(.045, .95, q*.64, ty+.32, .1, 'z', 8, .005, 'dark'); b.cyl(.07, .1, q*.64, ty+.32, .55, 'z', 8, .005, 'grey')
    # training platform round her
    b.prism([(x, z) for x, z in arc(1.55, pi*1.05, pi*1.95, 12)] + [(x, z) for x, z in reversed(arc(.7, pi*1.05, pi*1.95, 12))], .38, .44, 'dark')
    for a in (1.1, 1.3, 1.5, 1.7, 1.9): b.beam((.4*math.cos(pi*a), .3, .4*math.sin(pi*a)), (1.5*math.cos(pi*a), .38, 1.5*math.sin(pi*a)), .06, .09, 'grey')
    g.lathe([(.34, -.55), (.34, .55), (.3, .62), (.24, .62)], 0, ty, 0, 'z', 18, 'grey')
    g.cyl(.12, 1.25, 0, ty+.4, .05, 'z', 12, .02, 'grey'); g.cyl(.1, 1.15, 0, ty-.4, .05, 'z', 12, .02, 'grey')
    for q in (-1, 1): g.cyl(.1, .12, q*.36, ty, 0, 'x', 10, .01, 'grey')
    g.lathe([(0, -1.28), (.2, -1.28), (.25, -1.2), (.25, -.55), (.235, .6), (.2, 1.3), (.16, 2.8), (.115, 4.95), (.11, 5.0), (.13, 5.12), (.13, 5.2), (.115, 5.24), (.066, 5.24), (.064, 4.7), (0, 4.7)], 0, ty, 0, 'z', 20, 'gun')
    g.cube(.2, .2, .12, .16, ty, -1.34, 'dark'); g.rod((.2, ty, -1.34), (.52, ty+.05, -1.3), .03, 6, 'dark')
    return ty, tz


def bofors2(b, g):
    """Twin 40 mm Mk 1: two water-jacketed Mk 1 barrels 246 mm apart."""
    ty, tz = 1.12, -.12
    b.lathe([(0, 0), (.78, 0), (.78, .08), (.66, .12), (.66, .24), (0, .24)], ax='y', seg=20, mat='grey')
    b.bolts(14, .72, 0, .08, 0, r=.028)
    b.prism([(-.95, .62), (-1.32, .3), (-1.32, -1.0), (-.8, -1.62), (.8, -1.62), (1.32, -1.0), (1.32, .3), (.95, .62)], .24, .3, 'dark')
    for q in (-1, 1):
        b.side([(-.75, .28), (.5, .28), (.3, .7), (.08, ty+.12), (-.3, ty+.12), (-.5, .75)], .07, q*.42, mat='grey')
        b.cyl(.13, .12, q*.47, ty, tz, 'x', 12, .01, 'grey')
        # gear cases, layer's handwheels, seat, foot rests and ring sight
        b.box(.3, .42, .46, q*.76, .62, .2, .03, 'grey'); b.handwheel(.17, q*.86, .84, -.1, ax='z', mat='dark', knob=False)
        b.rod((q*.92, .3, -.42), (q*.92, .72, -.48), .035, 6, 'grey'); b.cube(.34, .05, .32, q*.92, .74, -.5, 'canvas'); b.cube(.32, .26, .05, q*.92, .9, -.68, 'canvas')
        b.beam((q*.76, .8, .3), (q*.92, 1.55, .28), .04, .04, 'grey'); b.ring(.15, .012, q*.92, 1.62, .28, 'z', 14, 4, 'dark'); b.ring(.07, .01, q*.92, 1.62, .28, 'z', 10, 4, 'dark')
        for k in (0, 1): b.beam((q*.92-.15+.3*k, 1.62, .28), (q*.92+.15-.3*k, 1.62, .28), .008, .008, 'dark') if k == 0 else b.beam((q*.92, 1.47, .28), (q*.92, 1.77, .28), .008, .008, 'dark')
        b.beam((q*.7, .36, .5), (q*1.1, .44, .55), .08, .05, 'dark')
    b.box(.5, .34, .5, .0, .5, -.95, .03, 'grey')                              # power drive
    b.rail([(-1.28, .3, -.2), (-1.28, .3, -1.0), (-.78, .3, -1.58), (.78, .3, -1.58), (1.28, .3, -1.0), (1.28, .3, -.2)], .9, 2, 1.0)
    b.cube(.6, .28, .1, 0, .7, .5, 'grey')
    for x in (-.123, .123):
        q = 1 if x > 0 else -1
        g.box(.2, .3, 1.05, x, ty, -.42, .02, 'grey'); g.box(.17, .22, .4, x, ty-.02, -1.12, .02, 'grey')
        g.box(.2, .36, .36, x+q*.02, ty+.3, -.42, .02, 'grey')                  # autoloader
        for k in range(4): g.lathe([(0, -.2), (.032, -.2), (.032, .06), (.02, .1), (.02, .16), (0, .22)], x+q*.02, ty+.5, -.55+.085*k, 'y', 6, 'brass')
        g.lathe([(0, .1), (.095, .1), (.095, .3), (.075, .34), (.075, 1.5), (.06, 1.56), (.045, 1.6), (.038, 2.0), (.038, 2.02), (.075, 2.3), (.068, 2.3), (.02, 2.05), (0, 2.05)], x, ty, tz+.05, 'z', 14, 'gun')
        g.cyl(.045, .75, x, ty-.14, tz+.5, 'z', 8, .005, 'grey')
        g.tube([(x+q*.03, ty+.07, tz+.4), (x+q*.09, ty+.1, tz+1.0), (x+q*.04, ty+.06, tz+1.45)], .014, 4, 'dark')
    g.cube(.7, .16, .24, 0, ty, tz, 'grey'); g.cube(.42, .06, .5, 0, ty-.16, -.35, 'grey')
    return ty, tz


def oerlikon(b, g, shield=True):
    """20 mm Oerlikon on the Mk 4 pedestal: raising column, split shield, sixty-round drum. A submarine's has no shield."""
    ty, tz = 1.38, 0.0
    b.lathe([(0, 0), (.42, 0), (.42, .05), (.3, .09), (.2, .3), (.17, .75), (.21, .8), (.21, .92), (.13, .95), (.13, 1.12), (0, 1.12)], ax='y', seg=14, mat='grey')
    b.bolts(8, .36, 0, .05, 0, r=.024)
    b.handwheel(.13, .24, .85, 0, ax='x', mat='dark', knob=False)
    for q in (-1, 1):
        b.beam((q*.06, 1.08, 0), (q*.15, 1.2, 0), .06, .1, 'grey'); b.beam((q*.15, 1.18, 0), (q*.15, ty+.06, 0), .05, .1, 'grey')
        # the shield's halves, laid back a little, on their stays
        if not shield: continue
        b.plate([(q*.12, -.62), (q*.62, -.62), (q*.7, -.3), (q*.7, .28), (q*.42, .5), (q*.12, .5)][::q], .012, m=T(0, ty-.02, .42) @ RX(-.12), c=0, mat='grey')
        b.rod((q*.15, 1.24, .02), (q*.3, 1.1, .42), .02, 4, 'grey'); b.rod((q*.15, 1.3, .02), (q*.3, 1.62, .38), .02, 4, 'grey')
    g.box(.13, .16, .95, 0, ty, -.1, .015, 'gun'); g.cyl(.055, .55, 0, ty, .6, 'z', 10, .01, 'gun')
    g.lathe([(0, .5), (.036, .5), (.03, .9), (.024, 1.36), (.034, 1.4), (.034, 1.5), (.018, 1.5), (.016, 1.4), (0, 1.4)], 0, ty, 0, 'z', 10, 'gun')
    for k in range(5): g.cyl(.062, .03, 0, ty, .42+.09*k, 'z', 10, .004, 'gun')
    g.lathe([(0, -.095), (.15, -.095), (.155, -.07), (.155, .07), (.15, .095), (.05, .095), (.05, .12), (0, .12)], 0, ty+.2, -.05, 'z', 16, 'dark')
    for q in (-1, 1): g.tube([(q*.07, ty-.02, -.5), (q*.16, ty-.03, -.62), (q*.21, ty-.02, -.85), (q*.21, ty+.12, -1.0)], .024, 5, 'dark'); g.cyl(.045, .09, q*.1, ty, 0, 'x', 8, .005, 'grey')
    g.rod((0, ty+.08, -.5), (0, ty+.2, -.5), .012, 4, 'dark'); g.ring(.09, .008, 0, ty+.42, .22, 'z', 12, 4, 'dark'); g.rod((0, ty+.08, .22), (0, ty+.33, .22), .012, 4, 'dark')
    return ty, tz


KINDS = {'dp': (five38, 1), 'sg51': (five51, 1), 'aa2': (bofors2, 2), 'aa1': (oerlikon, 1)}
