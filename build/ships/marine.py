"""Steel Currents: Naval Battles. What the French Navy's ships carry: her gunhouses, the light
guns, the tubes, the directors, the bridge's gear. Off photographs of the time and published
sizes. The same rules as usn_cruiser.py: foot at the origin, laid along +Z, what trains in `b`,
what elevates about (0, ty, tz) in `g`. Outer shapes for a game: nothing inside them is drawn."""
from common import *
from kriegsmarine import boot, bag, plates_, slate, sphere, tower_gear, wall_gear, plated, joists, windscreen, voicepipes, stand_box, duckboard, jbox, grille, seabee, cradle, valve, extinguisher, hosecoil, phone, lamp_, speaker, scuttle_lid, cowl, target_post
import usn_cruiser as us


def rivets_(b, a, c, n, ax, r=.021):
    """A row of rivet heads from a to c."""
    for i in range(n): t = i/max(1, n-1); b.lathe([(r, 0), (r*.8, r*.75), (0, r*.9)], *[lerp(u, v, t) for u, v in zip(a, c)], ax, 5, 'grey')


# ---- the 203 mm twin of 1931: four gunhouses of the Algérie ----------------------------------------------------------------------
def turret203(b, g, rf=False):
    """A flat-sided house of thick plate, its corners cut off forward, its face laid back over two guns close together; `rf`:
    the five-metre rangefinder across its rear."""
    ty, tz = 1.62, 1.15; GX = (-.94, .94); W = 3.3; H = 2.86; R0 = -4.75
    top = lambda z: lerp(3.02, 2.7, min(1, max(0, (z+4.75)/6.2)))                                        # her roof falls a little to her face
    Zf = lambda y: 3.36-1.72*max(0, y-.34)/(2.7-.34)                                                     # her face at a height
    def ring(y, o=0.0, roof=False):
        f = Zf(min(y, 2.7))-o; q = [(1.98-o*.5, f), (W-o, f-1.35), (W-o, -.9), (W-o, -4.1+o), (W-.28-o, R0+.1+o), (1.4, R0+o)]
        return [(x, (top(z)-(.045 if y < 2.8 else 0) if roof else y), z) for x, z in q+[(-x, z) for x, z in reversed(q)]]
    b.loft([ring(.05, .1), ring(.1), ring(.34), ring(1.6), ring(2.6), ring(2.69, 0, True), ring(2.8, .06, True), ring(2.8, .7, True)], 'grey')
    b.lathe([(0, -.06), (2.95, -.06), (2.95, .06), (2.82, .1), (0, .1)], ax='y', seg=60, mat='grey')
    b.tube([(x*1.002, .13, z) for x, _, z in ring(.1)], .032, 5, 'grey', closed=True); b.tube(ring(2.69, .015, True), .026, 5, 'grey', closed=True)
    s = math.atan2(1.72, 2.36); F = lambda x, v, out=0.0: (x, .34+v*math.cos(s)+out*math.sin(s), 3.36-v*math.sin(s)+out*math.cos(s))        # a place on her face, v metres up it
    # her ports: a tall slot for each gun in its bolted frame, the canvas boots drawn over the barrels
    for x in GX:
        w, v0, v1 = .5, .12, 2.72; o = [F(x+w*math.cos(t)*(1 if abs(math.cos(t)) > .7 else 1), lerp(v0, v1, .5+.5*math.sin(t)), .0) for t in []]
        fr = [F(x-w, v0, .02), F(x-w, v1, .02), F(x+w, v1, .02), F(x+w, v0, .02)]; b.tube(fr, .045, 6, 'grey', closed=True); b.add([F(x-w, v0, .006), F(x+w, v0, .006), F(x+w, v1, .006), F(x-w, v1, .006)], [(0, 1, 2, 3)], 'black')
        rows = []; n, m = 18, 16
        for j in range(n+1):
            t = j/n; v = lerp(v0+.03, v1-.03, t); hump = math.sin(pi*t)**.62; c = math.exp(-((t-.5)/.27)**2); fold = 1+.055*math.cos(9*pi*t)
            rows.append([F(x+(w-.03)*k, v, (.05+.42*hump*(1-abs(k)**2.4)*fold+.34*c*(1-abs(k)**2)*(1 if abs(k) < .98 else 0))) for k in [2*i/m-1 for i in range(m+1)]])
        V = [p for r in rows for p in r]; b.add(V, [(j*(m+1)+i, j*(m+1)+i+1, (j+1)*(m+1)+i+1, (j+1)*(m+1)+i) for j in range(n) for i in range(m)], 'canvas')
        for v in [lerp(v0+.15, v1-.15, i/7) for i in range(8)]:
            for q in (-1, 1): e = F(x+q*(w+.0), v, .05); b.cube(.05, .05, .05, *e, 'dark', RX(-s))
    for x in (0, -1.72, 1.72):                                                                             # rungs up her face between the ports
        for k in range(7): b.tube([F(x-.14, .3+.33*k, 0), F(x-.14, .3+.33*k, .1), F(x+.14, .3+.33*k, .1), F(x+.14, .3+.33*k, 0)], .014, 4, 'rail')
    b.beam(F(-1.95, 2.86, .03), F(1.95, 2.86, .03), .05, .1, 'grey')
    for q in (-1, 1):
        X = 'x' if q > 0 else '-x'
        # straps over the joints of her side plates, rivets down them; the angle along her foot
        for z in (-.55, -2.6): b.box(.035, 2.3, .3, q*(W+.008), 1.4, z, .01, 'grey'); [rivets_(b, (q*(W+.026), .36, z+e), (q*(W+.026), 2.42, z+e), 10, X) for e in (-.1, .1)]
        rivets_(b, (q*W, .3, 1.5), (q*W, .3, -4.0), 22, X); rivets_(b, (q*W, 2.5, .12), (q*W, 2.5, -4.0), 18, X)
        # the layer's sight: a shuttered port in her cheek, its brow; the trainer's lower
        for t, y, k in ((.45, 1.62, .4), (.75, .98, .26)):
            z0 = Zf(y); x, z = lerp(1.98, W, t), z0-1.35*t; b.push(T(q*x, y, z) @ RY(q*math.atan2(1.35, W-1.98)) @ RX(-s*.72)); b.box(k+.16, k*.62+.14, .09, 0, 0, .03, .025, 'grey'); b.cube(k, k*.5, .02, 0, 0, .085, 'black'); b.cube(k*.8, k*.34, .02, 0, 0, .092, 'glass'); b.cube(k+.26, .045, .24, 0, k*.31+.1, .1, 'grey'); b.pop()
        # a sighting hood in her side, abaft the cut corner
        b.lathe([(.27, 0), (.27, .1), (.22, .16), (.22, .26), (0, .28)], q*W, 1.7, .45, X, 20, 'grey'); b.lathe([(.13, 0), (0, .002)], q*(W+.285), 1.7, .45, X, 14, 'glass'); [b.lathe([(.022, 0), (0, .02)], q*(W+.1), 1.7+.245*math.sin(a), .45+.245*math.cos(a), X, 5, 'dark') for a in [2*pi*i/8 for i in range(8)]]
        b.box(.05, .34, .34, q*(W+.02), 1.95, -1.55, .015, 'grey'); b.cube(.03, .16, .16, q*(W+.045), 1.95, -1.55, 'black')
        # rungs and grab rails on her side
        for k in range(7): v = .42+.34*k; b.tube([(q*(W-.01), v, -3.2), (q*(W+.14), v, -3.2), (q*(W+.14), v, -3.56), (q*(W-.01), v, -3.56)], .015, 4, 'rail')
        for y in (1.1, 2.2): b.tube([(q*W, y, -.95), (q*(W+.1), y, -1.0), (q*(W+.1), y, -2.3), (q*W, y, -2.35)], .016, 5, 'rail')
        # behind: her doors, louvres over them, the ventilators' mushrooms on her roof
        b.push(T(q*1.85, .42, R0+.02) @ RY(pi)); b.door(0, 0, 0, 'z+', .66, 1.42); b.pop(); b.push(T(q*.7, 1.95, R0+.0) @ RY(pi)); b.box(.72, .5, .16, 0, 0, .06, .02, 'grey'); [b.cube(.62, .028, .04, 0, -.18+.09*k, .15, 'dark') for k in range(5)]; b.pop()
        for z in (.55, -3.95): b.lathe([(.24, 0), (.24, .26), (.31, .3), (.31, .42), (.22, .5), (0, .52)], q*2.45, top(z)-.04, z, 'y', 20, 'grey')
        b.lathe([(.1, 0), (.1, .05), (.045, .08), (.045, .16), (0, .17)], q*2.9, top(-1.6), -1.6, 'y', 10, 'grey')
        # hatches over the gun crews, their hinges and wheels; the periscopes ahead of them
        z = -2.3; b.box(.78, .12, .78, q*1.45, top(z)+.05, z, .035, 'grey'); b.cyl(.028, .56, q*1.45, top(z)+.12, z-.42, 'x', 8, .005, 'dark'); b.handwheel(.13, q*1.45, top(z)+.17, z, ax='y', mat='dark', knob=False)
        z = -.5; b.lathe([(.19, 0), (.19, .18), (.14, .24), (.14, .46), (.11, .5), (0, .51)], q*1.7, top(z)-.03, z, 'y', 16, 'grey'); b.cube(.16, .11, .03, q*1.7, top(z)+.37, z+.135, 'glass')
        b.rail([(q*(W-.12), top(-.1)-.02, -.1), (q*(W-.12), top(-1.7)-.02, -1.7), (q*(W-.12), top(-4.0)-.02, -4.0)], .75, 2, 1.6)
    for z in (.62, -1.35, -3.2): b.box(2*W-.36, .035, .24, 0, top(z)-.005, z, .01, 'grey', RX(.05)); [rivets_(b, (-W+.4, top(z+e)+.012, z+e), (W-.4, top(z+e)+.012, z+e), 16, 'y', .018) for e in (-.08, .08)]
    if rf:                                                                                                 # the long tube of her rangefinder on its saddles over her rear, an end glass each side
        y, z = 3.42, -3.55; b.lathe([(0, -2.95), (.2, -2.95), (.25, -2.88), (.25, -2.2), (.2, -2.12), (.2, 2.12), (.25, 2.2), (.25, 2.88), (.2, 2.95), (0, 2.95)], 0, y, z, 'x', 22, 'grey')
        for x in (-1.5, 0, 1.5): b.side([(z-.34, top(z)-.05), (z+.34, top(z)-.05), (z+.2, y), (z-.2, y)], .14, x, mat='grey'); b.ring(.235, .03, x, y, z, 'x', 20, 5, 'grey')
        for q in (-1, 1): b.cube(.3, .2, .03, q*2.56, y, z+.245, 'glass'); b.cube(.42, .04, .16, q*2.56, y+.15, z+.24, 'grey'); b.box(.1, .52, .5, q*2.0, y, z, .03, 'grey')
        b.box(.62, .6, .72, 0, y-.02, z-.35, .05, 'grey'); b.cube(.4, .12, .02, 0, y+.05, z-.72, 'glass')
    else: b.lathe([(.38, 0), (.38, .2), (.3, .27), (0, .3)], 0, top(-3.6)-.03, -3.6, 'y', 22, 'grey'); [b.cube(.16, .08, .02, .37*math.sin(a), top(-3.6)+.1, -3.6+.37*math.cos(a), 'glass', RY(a)) for a in (-.8, 0, .8)]
    for x in GX:                                                                                           # her sleeve, the long chase, the swell of the muzzle
        g.lathe([(0, .7), (.33, .7), (.33, 1.7), (.3, 1.76), (.3, 2.9), (.268, 2.98), (.262, 4.3), (.235, 4.4), (.21, 6.0), (.165, 8.25), (.165, 8.36), (.195, 8.56), (.195, 8.72), (.182, 8.76), (.107, 8.76), (.1015, 8.6), (.1015, 8.0), (0, 8.0)], x, ty, tz, 'z', 28, 'grey')
        for z in (2.94, 4.36): g.ring(.29 if z < 3 else .25, .018, x, ty, tz+z, 'z', 24, 5, 'grey')
    return ty, tz


def turret203r(b, g): return turret203(b, g, True)


# ---- the 100 mm twin of 1931 ---------------------------------------------------------------------------------------------------
def twin100(b, g):
    """Two 100 mm guns two feet apart in one cradle, behind a boxed shield open at the back: its face laid back in two flats,
    a deep slot up the middle for the pair of them, its flanks cut away below."""
    ty, tz = 1.78, -.1; W, wf = 1.52, 1.18; ft = .26; w = .56
    b.lathe([(0, 0), (1.18, 0), (1.18, .07), (1.06, .11), (1.06, .2), (0, .2)], ax='y', seg=44, mat='grey'); b.bolts(28, 1.12, 0, .07, 0, r=.022)
    b.lathe([(.62, .18), (.5, .75), (.42, 1.3), (0, 1.3)], ax='y', seg=24, mat='dark')
    b.prism(mirror([(1.1, -1.5), (W-.04, -1.2), (W-.04, 1.2), (wf, 1.6)]), ft-.05, ft, 'dark')
    # the flank: a tall plate, its after edge raked, its foot cut up aft; the roof's edge falls forward
    fl = [(1.28, ft), (1.28, 1.2), (.62, 2.42), (-.5, 2.62), (-1.35, 2.62), (-1.62, 2.2), (-1.62, .9), (-1.2, ft)]
    for q in (-1, 1):
        b.side(fl, .035, q*W, mat='grey', c=.006); b.tube([(q*W, y, z) for z, y in fl], .022, 5, 'grey', closed=True); X = 'x' if q > 0 else '-x'
        rivets_(b, (q*(W+.017), ft+.1, 1.1), (q*(W+.017), ft+.1, -1.1), 12, X, .018); rivets_(b, (q*(W+.017), 2.5, -.55), (q*(W+.017), 2.5, -1.3), 5, X, .018); rivets_(b, (q*(W+.017), 1.25, 1.18), (q*(W+.017), 2.3, .6), 7, X, .018)
        b.box(.03, 2.1, .16, q*(W+.012), 1.36, -.42, .008, 'grey'); [rivets_(b, (q*(W+.028), .45, z), (q*(W+.028), 2.3, z), 9, X, .016) for z in (-.37, -.47)]
        b.push(T(q*(W+.01), 1.32, .32) @ RY(q*pi/2)); b.box(.5, .4, .05, 0, 0, .012, .015, 'grey'); b.cube(.34, .2, .02, 0, 0, .04, 'black'); b.cube(.56, .035, .15, 0, .22, .06, 'grey'); b.pop()               # the layer's window under its brow
        for k in range(6): v = .5+.33*k; b.tube([(q*(W-.01), v, -.86), (q*(W+.12), v, -.86), (q*(W+.12), v, -1.18), (q*(W-.01), v, -1.18)], .013, 4, 'rail')
        # the chamfer between flank and face, and the face itself: the lower flat, the upper laid back to the roof
        P0 = [(W, ft, 1.28), (W, 1.2, 1.28), (W, 2.42, .62), (W, 2.62, -.5), (W, 2.62, -1.35)]; P1 = [(wf, ft, 1.62), (wf, 1.2, 1.62), (wf, 2.5, .86), (wf, 2.76, -.5), (wf, 2.76, -1.3)]; P2 = [(w, ft, 1.62), (w, 1.2, 1.62), (w, 2.5, .86), (w, 2.76, -.5), (w, 2.76, -1.3)]
        def strip(A, B, d=.028):
            V = [(q*x, y, z) for r in (A, B) for x, y, z in r]; n = len(A); f = [(i, i+1, n+i+1, n+i) for i in range(n-1)]; f = f if q > 0 else [e[::-1] for e in f]; b.add(V, f, 'grey'); b.add([(x-q*d*.3, y-d*.7, z-d*.7) for x, y, z in V], [e[::-1] for e in f], 'grey')
        strip(P0, P1); strip(P1, P2)
        for A in (P1, P2): b.tube([(q*x, y, z) for x, y, z in A], .02 if A is P1 else .03, 5, 'grey')
        b.tube([(q*W, 1.2, 1.28), (q*wf, 1.2, 1.625), (q*w, 1.2, 1.625)], .016, 5, 'grey')
        rivets_(b, (q*(w+.1), ft+.12, 1.62), (q*(w+.1), 1.1, 1.62), 5, 'z', .018); rivets_(b, (q*(wf-.08), ft+.12, 1.62), (q*(wf-.08), 1.1, 1.62), 5, 'z', .018)
        b.box(.3, .24, .05, q*.86, .86, 1.625, .012, 'grey'); b.cube(.18, .08, .02, q*.86, .88, 1.655, 'black')
        b.box(.42, .06, .5, q*.92, 2.8, -.72, .02, 'grey'); b.cyl(.02, .34, q*.92, 2.83, -.98, 'x', 8, .004, 'dark')
        # behind it: the layer's and the trainer's stations, the fuze setters, the loaders' platform and its rail
        b.box(.3, .5, .36, q*1.12, 1.02, .35, .03, 'grey'); b.handwheel(.18, q*1.12, 1.1, .12, ax='z', mat='dark', knob=True); b.rod((q*1.12, 1.1, .3), (q*1.12, 1.1, .12), .02, 6, 'dark'); b.rod((q*1.12, .26, -.32), (q*1.12, .74, -.32), .035, 8, 'grey'); b.box(.32, .05, .3, q*1.12, .77, -.32, .02, 'canvas'); b.box(.3, .26, .04, q*1.12, .98, -.49, .015, 'canvas')
        b.cyl(.045, .5, q*1.12, 1.52, .6, 'z', 12, .008, 'dark'); b.tube([(q*1.12, 1.27, .4), (q*1.12, 1.46, .5)], .02, 6, 'grey')
        b.box(.34, .72, .46, q*1.1, .62, -1.08, .03, 'grey'); [b.lathe([(.075, 0), (.075, .05), (.055, .06), (0, .06)], q*(1.0+.2*k), .98, -1.08, 'y', 12, 'brass') for k in (0, 1)]
        b.tube([(q*1.1, ft, -1.62), (q*1.1, 1.22, -1.66), (q*.5, 1.22, -1.9), (q*.5, ft, -1.9)], .018, 5, 'rail'); b.tube([(q*1.1, .75, -1.64), (q*.5, .75, -1.9)], .014, 4, 'rail')
    b.prism(mirror([(.5, -1.95), (1.15, -1.62), (1.15, -1.3)]), ft-.05, ft, 'dark'); b.beam((-W, 2.66, -1.36), (W, 2.66, -1.36), .05, .07, 'grey')
    b.box(2*w+.04, .3, .04, 0, ft+.16, 1.6, .01, 'grey')
    for q in (-1, 1): b.side([(-.42, .9), (.46, .9), (.24, ty+.14), (-.2, ty+.14)], .07, q*.62, mat='grey'); b.cyl(.15, .1, q*.68, ty, tz, 'x', 18, .015, 'grey')
    # what elevates: one cradle for the two, the recuperators over them, the apron that fills the slot, the barrels
    g.box(.98, .4, 1.5, 0, ty, tz-.1, .05, 'grey'); g.box(.9, .34, .3, 0, ty, tz-.98, .04, 'dark'); [g.box(.24, .3, .42, x, ty, tz-1.1, .03, 'grey') for x in (-.3, .3)]; [g.lathe([(.07, 0), (.07, .03), (0, .03)], x, ty, tz-1.31, '-z', 12, 'brass') for x in (-.3, .3)]
    for x in (-.3, 0, .3): g.cyl(.075 if x else .09, 1.5, x, ty+.29, tz+.12, 'z', 16, .015, 'grey'); g.cyl(.05, .1, x, ty+.29, tz+.92, 'z', 12, .01, 'dark')
    V = [(e*.52, ty+r*math.sin(a), tz+r*math.cos(a)) for a in [lerp(-.62, 1.0, i/10) for i in range(11)] for e in (-1, 1) for r in (.86,)]; g.add(V, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(10)], 'grey'); g.add([(x, y-.0, z-.0) for x, y, z in V], [(2*i+2, 2*i+3, 2*i+1, 2*i) for i in range(10)], 'grey')
    for e in (-1, 1): g.add([(e*.52, ty, tz)]+[(e*.52, ty+.86*math.sin(a), tz+.86*math.cos(a)) for a in [lerp(-.62, 1.0, i/10) for i in range(11)]], [((0, i+1, i+2) if e < 0 else (0, i+2, i+1)) for i in range(10)], 'grey')
    for x in (-.3, .3):
        g.lathe([(0, .7), (.15, .7), (.15, 1.25), (.13, 1.3), (.13, 1.9), (.112, 1.96), (.098, 2.9), (.082, 3.72), (.094, 3.78), (.094, 3.92), (.084, 3.96), (.052, 3.96), (.05, 3.86), (.05, 3.2), (0, 3.2)], x, ty, tz, 'z', 20, 'gun'); g.ring(.137, .012, x, ty, tz+1.28, 'z', 18, 5, 'grey')
    g.beam((-.3, ty+.1, tz+1.1), (.3, ty+.1, tz+1.1), .1, .08, 'grey'); return ty, tz


# ---- the light guns --------------------------------------------------------------------------------------------------------------
def twin37(b, g):
    """The 37 mm twin of 1933: two barrels close together in a trunnioned cradle on a waisted pedestal, a seat and a wheel each side, the ring sights."""
    ty, tz = 1.36, .0
    b.lathe([(0, 0), (.62, 0), (.62, .05), (.54, .08), (.36, .28), (.27, .55), (.27, .72), (.4, .78), (.4, .88), (0, .88)], ax='y', seg=28, mat='grey'); b.bolts(14, .57, 0, .05, 0, r=.02)
    for a in range(6): b.push(RY(pi/3*a)); b.side([(.3, .06), (.55, .06), (.3, .42)], .024, 0, mat='grey'); b.pop()
    for q in (-1, 1):
        o = [(-.3, .84), (.3, .84), (.17, ty+.1), (-.14, ty+.1)]; b.side(o, .05, q*.3, mat='grey'); b.tube([(q*.3, y, z) for z, y in o], .016, 5, 'grey', closed=True); b.cyl(.09, .09, q*.34, ty, tz, 'x', 16, .012, 'grey')
        b.box(.16, .26, .26, q*.44, 1.0, .1, .025, 'grey'); b.rod((q*.44, 1.02, 0), (q*.44, 1.02, -.2), .016, 6, 'dark'); b.handwheel(.15, q*.44, 1.02, -.2, ax='z', mat='dark', knob=True)
        b.tube([(q*.34, .82, -.1), (q*.55, .62, -.36), (q*.58, .62, -.6)], .028, 7, 'grey'); b.lathe([(0, 0), (.15, 0), (.19, .04), (.17, .055), (0, .03)], q*.58, .66, -.62, 'y', 16, 'dark'); b.box(.3, .2, .035, q*.58, .92, -.82, .012, 'canvas'); b.tube([(q*.5, .68, -.76), (q*.5, .92, -.84)], .013, 4, 'dark'); b.tube([(q*.66, .68, -.76), (q*.66, .92, -.84)], .013, 4, 'dark')
        b.tube([(q*.4, .8, .15), (q*.56, .42, .3)], .018, 5, 'grey'); b.box(.3, .02, .26, q*.56, .4, .32, .006, 'dark')
        b.tube([(q*.34, 1.44, .02), (q*.46, 1.66, .1)], .016, 5, 'grey'); [b.ring(r, .006, q*.46, 1.74, .1, 'z', 14, 3, 'dark') for r in (.11, .06)]; b.rod((q*.46, 1.62, .1), (q*.46, 1.86, .1), .005, 4, 'dark'); b.rod((q*.35, 1.74, .1), (q*.57, 1.74, .1), .005, 4, 'dark')
    g.box(.44, .2, .62, 0, ty, tz-.05, .03, 'grey'); g.cyl(.05, .6, 0, ty, tz, 'x', 14, .006, 'grey')
    for x in (-.12, .12):
        g.box(.15, .2, .34, x, ty, tz-.5, .02, 'grey'); g.box(.12, .09, .3, x, ty-.1, tz-.72, .01, 'dark'); g.cyl(.035, .9, x, ty+.13, tz+.05, 'z', 12, .008, 'grey')
        for k in range(3): g.lathe([(.026, 0), (.026, .16), (.012, .24), (0, .25)], x, ty+.12+.055*k, tz-.62, 'z', 8, 'brass')
        g.lathe([(0, .26), (.062, .26), (.062, .5), (.05, .54), (.045, 1.0), (.034, 1.62), (.04, 1.64), (.052, 1.72), (.052, 1.9), (.045, 1.92), (.021, 1.92), (.019, 1.8), (.019, 1.5), (0, 1.5)], x, ty, tz, 'z', 14, 'gun'); g.ring(.056, .008, x, ty, tz+.78, 'z', 12, 4, 'gun')
    return ty, tz


def quad13(b, g):
    """Four 13.2 mm Hotchkiss, two over two: ribbed barrels, curved magazines standing on them, the gunner's seat behind a small shield."""
    ty, tz = 1.3, .06
    b.lathe([(0, 0), (.6, 0), (.6, .05), (.5, .08), (.34, .24), (.3, .56), (.42, .62), (.42, .72), (0, .72)], ax='y', seg=28, mat='grey'); b.bolts(12, .55, 0, .05, 0, r=.018)
    for q in (-1, 1):
        o = [(-.34, .7), (.3, .7), (.16, ty+.12), (-.12, ty+.12)]; b.side(o, .045, q*.42, mat='grey'); b.tube([(q*.42, y, z) for z, y in o], .015, 5, 'grey', closed=True); b.cyl(.08, .08, q*.46, ty, tz, 'x', 14, .01, 'grey')
        b.handwheel(.14, q*.3, .92, -.36, ax='z', mat='dark', knob=True); b.rod((q*.3, .92, -.36), (q*.3, .92, -.1), .015, 5, 'dark')
        s = [(.1, .82), (.62, .82), (.66, 1.2), (.52, 1.72), (.1, 1.72)]; b.push(T(0, 0, .4) @ RX(-.12)); b.plate([(q*x, y) for x, y in s][::q], .014, holes=[[(q*x, y) for x, y in ((.2, 1.12), (.42, 1.12), (.42, 1.5), (.2, 1.5))][::q]], c=0, mat='grey'); b.tube([(q*x, y, .01) for x, y in s], .013, 5, 'grey', closed=True); b.pop(); b.rod((q*.42, 1.0, .1), (q*.5, 1.05, .38), .016, 5, 'grey')
    b.rod((0, .3, -.5), (0, .56, -.72), .035, 8, 'grey'); b.box(.4, .06, .34, 0, .6, -.78, .02, 'canvas'); b.box(.36, .3, .045, 0, .84, -.98, .015, 'canvas'); b.box(.5, .02, .3, 0, .22, -.42, .006, 'dark'); b.tube([(0, .24, -.4), (0, .24, 0)], .03, 6, 'grey')
    b.tube([(0, 1.36, -.15), (0, 1.66, -.12)], .014, 5, 'dark'); [b.ring(r, .006, 0, 1.76, -.1, 'z', 14, 3, 'dark') for r in (.12, .06)]
    g.cyl(.055, .86, 0, ty, tz, 'x', 14, .006, 'grey')
    for x in (-.24, .24):
        g.box(.1, .44, .3, x, ty, tz, .015, 'grey')
        for e in (-.12, .12):
            X = x+(.075 if x > 0 else -.075); g.box(.075, .11, .62, X, ty+e, tz-.12, .012, 'gun'); g.cyl(.02, .1, X, ty+e, tz-.47, 'z', 8, .004, 'dark')
            g.lathe([(0, .19), (.036, .19)]+[(r, .2+.05*k+d) for k in range(9) for r, d in ((.036, 0), (.036, .022), (.024, .026), (.024, .046))]+[(.02, .66), (.017, 1.0), (.021, 1.01), (.034, 1.14), (.03, 1.14), (.01, 1.02), (0, 1.02)], X, ty+e, tz, 'z', 9, 'gun')
            q_ = [(tz-.02+.3*math.sin(a)-.26*0, ty+e+.05+.34*(1-math.cos(a))+.3*math.sin(a)*.9) for a in (0, .35, .7, 1.0)]
            if e > 0: g.tube([(X, ty+e+.05, tz-.02), (X, ty+e+.2, tz+.01), (X, ty+e+.34, tz+.07), (X, ty+e+.45, tz+.16)], .04, 4, 'dark', sq=(.04, .1))
            else: g.tube([(X*1.12, ty+e+.02, tz-.02), (X*1.12+(.12 if x > 0 else -.12), ty+e+.1, tz+.0), (X*1.12+(.22 if x > 0 else -.22), ty+e+.22, tz+.04)], .04, 4, 'dark', sq=(.04, .1))
    return ty, tz


# ---- the 550 mm tubes ------------------------------------------------------------------------------------------------------------------
def tubes550(b, g, n=3):
    """A triple bank of 1929: three long tubes side by side on a turntable, spoons at their mouths, the layer's post over them under its hood."""
    h, d, r = 1.02, .72, .315; W = (n-3)*d/2
    b.lathe([(0, 0), (1.05, 0), (1.05, .08), (.92, .12), (.92, .3), (1.0, .34), (1.0, .44), (0, .44)], ax='y', seg=40, mat='grey'); b.bolts(24, .98, 0, .08, 0, r=.024)
    for z in (-1.3, 0, 1.3): b.front([(-1.12-W, h-.02), (-1.06-W, .62), (-.7-W, .42), (.7+W, .42), (1.06+W, .62), (1.12+W, h-.02)], .16, z, mat='grey')
    for q in (-1, 1): b.beam((q*(.82+W), .52, -2.7), (q*(.82+W), .56, 2.8), .1, .16, 'grey')
    for z in (-2.6, 2.6): b.beam((-1.02-W, .64, z), (1.02+W, .64, z), .08, .1, 'grey')
    for i in range(n):
        x = (i-(n-1)/2)*d
        b.lathe([(0, -3.72), (.14, -3.71), (.25, -3.64), (.3, -3.53), (.34, -3.5), (.34, -3.36), (r, -3.34), (r, -1.38), (.332, -1.36), (.332, -1.22), (r, -1.2), (r, -.08), (.332, -.06), (.332, .08), (r, .1), (r, 1.2), (.332, 1.22), (.332, 1.36), (r, 1.38), (r, 2.9), (.33, 2.92), (.33, 3.04), (.303, 3.04), (.298, 2.2), (.298, 1.4), (0, 1.4)], x, h, 0, 'z', 22, 'grey'); b.lathe([(.29, 1.5), (0, 1.52)], x, h, 0, 'z', 16, 'black')
        N, m = 6, 8; V = []; F = []; M = 2*(m+1)
        for k in range(N+1):
            t = k/N; z = 3.02+1.5*t; w = r*(1-.3*t*t); A = lerp(pi*.52, pi*.34, t)
            for j in range(m+1): a = pi/2-A+2*A*j/m; V.append((x+w*math.cos(a), h+r*math.sin(a), z))
            for j in range(m+1): a = pi/2-A+2*A*j/m; V.append((x+(w-.02)*math.cos(a), h+(r-.02)*math.sin(a), z))
        for k in range(N):
            for j in range(m): F += [(k*M+j, k*M+j+1, (k+1)*M+j+1, (k+1)*M+j), (k*M+m+1+j, (k+1)*M+m+1+j, (k+1)*M+m+2+j, k*M+m+2+j)]
            F += [(k*M, (k+1)*M, (k+1)*M+m+1, k*M+m+1), (k*M+m, k*M+2*m+1, (k+1)*M+2*m+1, (k+1)*M+m)]
        F += [(N*M+j, N*M+j+1, N*M+m+2+j, N*M+m+1+j) for j in range(m)]; b.add(V, F, 'grey')
        b.handwheel(.15, x, h, -3.8, ax='z', mat='dark', knob=False); b.box(.12, .15, .18, x, h+.34, -3.43, .015, 'dark'); [b.cube(.05, .05, .1, x+.325*math.cos(a), h+.325*math.sin(a), -3.43, 'dark') for a in [2*pi*k/6+.3 for k in range(6)]]
        b.lathe([(0, -3.0), (.08, -2.98), (.115, -2.9), (.115, -1.95), (.08, -1.88), (0, -1.86)], x, h+.42, 0, 'z', 14, 'grey'); b.tube([(x, h+.42, -2.98), (x, h+.45, -3.16), (x, h+.33, -3.28)], .03, 6, 'dark'); [b.cube(.2, .1, .05, x, h+.34, z, 'grey') for z in (-2.7, -2.15)]
        b.box(.18, .08, .26, x, h+.33, .75, .012, 'grey'); b.box(.14, .06, .34, x, h+.33, 2.1, .01, 'grey'); b.cyl(.05, .05, x, h+.35, 1.7, 'y', 10, .008, 'dark')
    for z in (-1.3, 1.3): b.tube([(-(n-1)/2*d-.345, h, z)]+[((i-(n-1)/2)*d+.345*math.cos(a), h+.345*math.sin(a), z) for i in range(n) for a in (D(130), D(90), D(50))]+[((n-1)/2*d+.345, h, z)], .032, 5, 'grey')
    top = h+.36; b.cube(1.5, .035, 1.5, 0, top, -.35, 'dark'); [b.beam((x, h+.24, -.35), (x, top, -.35), .06, 1.2, 'grey') for x in (-.62, 0, .62)]
    q_ = [(.62, -1.0), (.72, -.6), (.72, .1), (.4, .42)]; o = mirror(q_); b.prism(o, top+.01, top+.88, 'grey', top=False); b.prism(o, top+.88, top+.92, 'grey'); b.tube([(x, top+.9, z) for x, z in o], .02, 5, 'grey', closed=True)              # the layer's hood
    for x in (-.24, .24): b.cube(.34, .14, .02, x, top+.66, .435, 'glass'); b.cube(.4, .03, .1, x, top+.76, .47, 'grey')
    for q in (-1, 1): b.push(T(q*.725, top+.64, -.25) @ RY(q*pi/2)); b.cube(.34, .14, .02, 0, 0, .01, 'glass'); b.cube(.4, .03, .1, 0, .1, .04, 'grey'); b.pop()
    b.push(T(0, top+.05, -1.0) @ RY(pi)); b.door(0, 0, 0, 'z+', .5, .76); b.pop(); return h, 0.0


# ---- the Béarn's: the 155 mm of 1920 in its drum of a shield, the 75 mm, the light singles ---------------------------------------
def drum155(b, g):
    """A single gun in a round, flat-roofed shield of plate, banded at its head and foot, cut open up its face for the barrel under
    a boxed hood, plated flat across its rear."""
    ty, tz = 1.42, .35; R, H = 2.12, 2.36; ZB = -1.5; a0 = math.acos(ZB/R)                                # its rear is cut off flat
    arc = lambda r, n=44: [(r*math.sin(a), r*math.cos(a)) for a in [lerp(-a0, a0, i/n) for i in range(n+1)]]
    O = [(x, z) for x, z in arc(R)]; ring = lambda y, k=1.0: [(x*k, y, z*k) for x, z in O]
    b.lathe([(0, -.04), (1.98, -.04), (1.98, .05), (1.9, .1), (0, .1)], ax='y', seg=56, mat='grey')
    b.loft([ring(.06, .97), ring(.1, 1.0), ring(H-.03), ring(H, .985), ring(H, .5)], 'grey', caps=False); b.prism([(x*.985, z*.985) for x, z in O], H-.02, H+.002, 'grey', bottom=False)
    for y, w in ((.2, .13), (H-.1, .13)):                                                                    # the bands round it, their rivets
        b.loft([ring(y-w, 1.002), ring(y-w, 1.02), ring(y+w, 1.02), ring(y+w, 1.002)], 'grey', caps=False)
        for i in range(1, 44): x, z = O[i]; a = math.atan2(x, z); b.push(T(x*1.02, y, z*1.02) @ RY(a)); b.lathe([(.022, 0), (.018, .016), (0, .02)], ax='z', seg=5, mat='grey'); b.pop()
    for a in (-2.0, -1.25, 1.25, 2.0): b.push(RY(a)); b.box(.24, H-.62, .03, 0, H/2+.05, R+.004, .008, 'grey'); [b.lathe([(.02, 0), (0, .018)], e, .55+.21*k, R+.018, 'z', 5, 'grey') for k in range(7) for e in (-.08, .08)]; b.pop()
    # its port: a tall dark slot, its frame, the hood over it, the canvas boot round the barrel
    w, y0, y1 = .42, .62, 2.3; f = lambda x: math.sqrt(R*R-x*x); b.add([(-w, y0, f(w)+.012), (w, y0, f(w)+.012), (w, y1, f(w)+.012), (0, y1, R+.012), (-w, y1, f(w)+.012), (0, y0, R+.012)], [(0, 5, 3, 4), (5, 1, 2, 3)], 'black')
    for q in (-1, 1): b.box(.09, y1-y0+.16, .2, q*(w+.04), (y0+y1)/2, f(w)+.05, .02, 'grey')
    b.box(2*w+.18, .09, .2, 0, y0-.05, R+.0, .02, 'grey'); b.box(2*w+.34, .1, .62, 0, y1+.05, R-.16, .025, 'grey'); b.box(2*w+.12, .3, .8, 0, H+.12, R-.75, .04, 'grey')
    rows = []; n, m = 14, 14
    for j in range(n+1):
        t = j/n; v = lerp(y0+.05, y1-.05, t); hump = math.sin(pi*t)**.6; c = math.exp(-((t-.48)/.24)**2); fold = 1+.05*math.cos(9*pi*t)
        rows.append([((w-.03)*k, v, f(w)+.03+(R-f(w))*(1-k*k)+.3*hump*(1-abs(k)**2.4)*fold+.26*c*(1-abs(k)**2)) for k in [2*i/m-1 for i in range(m+1)]])
    b.add([p for r in rows for p in r], [(j*(m+1)+i, j*(m+1)+i+1, (j+1)*(m+1)+i+1, (j+1)*(m+1)+i) for j in range(n) for i in range(m)], 'canvas')
    # behind: the flat plate with its two doors and their lamps, louvres, rungs to the roof
    xb = O[0][0]; b.front([(-abs(xb), .08), (abs(xb), .08), (abs(xb), H), (-abs(xb), H)], .05, ZB+.02, mat='grey')
    for q in (-1, 1): b.push(T(q*.72, .16, ZB-.01) @ RY(pi)); b.door(0, 0, 0, 'z+', .7, 1.62); b.pop(); b.push(T(q*.72, 2.1, ZB-.01) @ RY(pi)); b.lathe([(.07, 0), (.07, .08), (.04, .12), (0, .13)], ax='z', seg=10, mat='glass'); b.pop()
    for k in range(7): b.tube([(-.16, .3+.31*k, ZB), (-.16, .3+.31*k, ZB-.13), (.16, .3+.31*k, ZB-.13), (.16, .3+.31*k, ZB)], .014, 4, 'rail')
    # on its roof: hatch, ventilators, the sight's low hood each side; a shuttered port in each cheek
    b.box(.72, .11, .72, -.62, H+.05, -.72, .03, 'grey'); b.cyl(.026, .5, -.62, H+.11, -1.1, 'x', 8, .005, 'dark'); b.handwheel(.12, -.62, H+.15, -.72, ax='y', mat='dark', knob=False); b.box(.62, .035, .22, .0, H, -.02, .008, 'grey')
    for x, z, r in ((.66, -.72, .2), (1.18, .1, .15), (-1.3, .06, .15)): b.lathe([(r*.75, 0), (r*.75, .22), (r, .25), (r, .34), (r*.7, .42), (0, .43)], x, H-.01, z, 'y', 16, 'grey')
    for q in (-1, 1):
        b.push(T(q*.86, H, .88) @ RY(q*.2)); b.box(.38, .24, .5, 0, .1, 0, .04, 'grey'); b.cube(.24, .09, .02, 0, .13, .255, 'glass'); b.cube(.34, .03, .1, 0, .21, .28, 'grey'); b.pop()
        b.push(RY(q*.52)); b.box(.4, .3, .06, 0, 1.5, R+.01, .018, 'grey'); b.cube(.28, .12, .02, 0, 1.5, R+.05, 'black'); b.cube(.46, .035, .14, 0, 1.68, R+.05, 'grey'); b.pop()
    g.lathe([(0, .9), (.27, .9), (.27, 1.9), (.25, 1.96), (.25, 2.9), (.215, 2.98), (.2, 4.3), (.17, 5.6), (.142, 7.2), (.142, 7.3), (.168, 7.42), (.168, 7.6), (.155, 7.64), (.0815, 7.64), (.0775, 7.5), (.0775, 6.9), (0, 6.9)], 0, ty, tz-.6, 'z', 26, 'grey'); [g.ring(r, .016, 0, ty, tz+z, 'z', 22, 5, 'grey') for z, r in ((1.34, .27), (2.34, .24), (3.7, .205))]
    return ty, tz


def single75(b, g):
    """The 75 mm of 1924 on its high-angle mounting: a coned pedestal, the round working platform with its rail, one long barrel over a
    slim cradle, a seat and a wheel each side, the fuze setter."""
    ty, tz = 1.62, .0
    b.lathe([(0, 0), (.86, 0), (.86, .06), (.76, .1), (.52, .36), (.4, .8), (.4, 1.0), (.52, 1.06), (.52, 1.16), (0, 1.16)], ax='y', seg=34, mat='grey'); b.bolts(20, .8, 0, .06, 0, r=.022)
    for a in range(8): b.push(RY(pi/4*a)); b.side([(.42, .08), (.78, .08), (.42, .62)], .028, 0, mat='grey'); b.pop()
    b.lathe([(1.5, .3), (1.5, .34), (0, .34)], ax='y', seg=40, mat='dark'); b.lathe([(1.5, .3), (.5, .3)], ax='y', seg=40, mat='grey'); b.ring(1.5, .028, 0, .32, 0, 'y', 40, 5, 'grey')
    A_ = [lerp(pi*.36, pi*1.64, i/16) for i in range(17)]; [b.tube([(1.47*math.sin(a), v, 1.47*math.cos(a)) for a in A_], .018, 5, 'rail') for v in (.82, 1.24)]; [b.rod((1.47*math.sin(a), .34, 1.47*math.cos(a)), (1.47*math.sin(a), 1.24, 1.47*math.cos(a)), .018, 5, 'rail') for a in A_[::2]]
    for q in (-1, 1):
        o = [(-.42, 1.12), (.42, 1.12), (.22, ty+.16), (-.18, ty+.16)]; b.side(o, .07, q*.38, mat='grey'); b.tube([(q*.38, y, z) for z, y in o], .02, 5, 'grey', closed=True); b.cyl(.13, .1, q*.44, ty, tz, 'x', 18, .014, 'grey')
        b.box(.22, .38, .34, q*.62, 1.24, .12, .03, 'grey'); b.rod((q*.62, 1.26, 0), (q*.62, 1.26, -.24), .02, 6, 'dark'); b.handwheel(.2, q*.62, 1.26, -.24, ax='z', mat='dark', knob=True)
        b.tube([(q*.45, 1.08, -.1), (q*.7, .8, -.46), (q*.72, .78, -.72)], .032, 7, 'grey'); b.lathe([(0, 0), (.16, 0), (.2, .04), (.18, .06), (0, .03)], q*.72, .82, -.74, 'y', 16, 'dark'); b.box(.32, .22, .035, q*.72, 1.1, -.94, .012, 'canvas'); [b.tube([(q*(.72+e), .84, -.88), (q*(.72+e), 1.08, -.95)], .013, 4, 'dark') for e in (-.09, .09)]
        b.cyl(.042, .46, q*.66, ty+.2, .2, 'z', 12, .008, 'dark'); b.tube([(q*.62, 1.42, .14), (q*.66, ty+.16, .16)], .02, 6, 'grey')
        b.tube([(q*.5, .36, .62), (q*.5, .62, .68)], .02, 5, 'grey'); b.box(.3, .03, .26, q*.5, .63, .72, .008, 'dark')
    b.box(.4, .62, .42, 1.02, .66, -.86, .03, 'grey'); [b.lathe([(.065, 0), (.065, .05), (.05, .06), (0, .06)], .94+.17*k, .97, -.86, 'y', 12, 'brass') for k in (0, 1)]                        # the fuze setter
    g.box(.42, .34, 1.3, 0, ty, tz+.02, .04, 'grey'); g.box(.36, .32, .34, 0, ty+.02, tz-.78, .03, 'dark'); g.lathe([(.075, 0), (.075, .03), (0, .03)], 0, ty+.02, tz-.95, '-z', 12, 'brass'); g.cyl(.07, .8, 0, ty, tz, 'x', 14, .008, 'grey')
    for x in (-.12, .12): g.cyl(.06, 1.5, x, ty+.24, tz+.2, 'z', 14, .012, 'grey'); g.cyl(.042, .1, x, ty+.24, tz+1.0, 'z', 10, .008, 'dark')
    g.cyl(.07, 1.3, 0, ty-.24, tz+.12, 'z', 14, .012, 'grey'); g.tube([(-.24, ty+.0, tz-.5), (-.34, ty, tz-1.1), (0, ty-.02, tz-1.34), (.34, ty, tz-1.1), (.24, ty, tz-.5)], .02, 5, 'rail')
    g.lathe([(0, .6), (.135, .6), (.135, 1.1), (.115, 1.16), (.115, 1.7), (.095, 1.76), (.08, 2.5), (.062, 3.05), (.074, 3.1), (.074, 3.24), (.066, 3.28), (.041, 3.28), (.0375, 3.2), (.0375, 2.8), (0, 2.8)], 0, ty, tz, 'z', 20, 'gun'); g.ring(.12, .01, 0, ty, tz+1.13, 'z', 18, 5, 'grey')
    return ty, tz


def single37(b, g):
    """The 37 mm of 1925, one barrel: a slim pedestal, the yoke, the layer's shoulder rests, the sights on their arm."""
    ty, tz = 1.34, .0
    b.lathe([(0, 0), (.48, 0), (.48, .05), (.4, .08), (.24, .3), (.17, .7), (.17, .9), (.26, .95), (.26, 1.03), (0, 1.03)], ax='y', seg=24, mat='grey'); b.bolts(10, .43, 0, .05, 0, r=.02)
    for a in range(4): b.push(RY(pi/2*a+pi/4)); b.side([(.18, .06), (.43, .06), (.18, .44)], .022, 0, mat='grey'); b.pop()
    for q in (-1, 1): o = [(-.2, 1.0), (.2, 1.0), (.1, ty+.08), (-.1, ty+.08)]; b.side(o, .04, q*.17, mat='grey'); b.tube([(q*.17, y, z) for z, y in o], .013, 4, 'grey', closed=True); b.cyl(.065, .06, q*.2, ty, tz, 'x', 14, .01, 'grey'); b.box(.12, .2, .2, q*.28, 1.04, .06, .02, 'grey'); b.rod((q*.28, 1.04, 0), (q*.28, 1.04, -.18), .014, 5, 'dark'); b.handwheel(.13, q*.28, 1.04, -.18, ax='z', mat='dark', knob=True)
    g.box(.2, .18, .66, 0, ty, tz-.06, .025, 'grey'); g.box(.17, .22, .32, 0, ty+.01, tz-.52, .02, 'dark'); g.cyl(.036, .8, 0, ty-.13, tz+.12, 'z', 12, .008, 'grey'); g.cyl(.04, .36, 0, ty, tz, 'x', 12, .006, 'grey')
    g.tube([(-.1, ty, tz-.6), (-.2, ty-.04, tz-.86), (-.2, ty-.1, tz-1.06), (-.2, ty+.12, tz-1.12)], .02, 6, 'dark'); g.tube([(.1, ty, tz-.6), (.2, ty-.04, tz-.86), (.2, ty-.1, tz-1.06), (.2, ty+.12, tz-1.12)], .02, 6, 'dark')
    g.tube([(-.1, ty+.06, tz+.02), (-.2, ty+.26, tz+.04)], .014, 5, 'grey'); [g.ring(r, .006, -.2, ty+.35, tz+.04, 'z', 14, 3, 'dark') for r in (.1, .055)]; g.rod((-.2, ty+.25, tz-.4), (-.2, ty+.36, tz-.4), .008, 4, 'dark')
    for k in range(3): g.lathe([(.026, 0), (.026, .16), (.012, .24), (0, .25)], .0, ty+.13+.055*k, tz-.62, 'z', 8, 'brass')
    g.lathe([(0, .28), (.062, .28), (.062, .56), (.05, .6), (.044, 1.05), (.033, 1.66), (.05, 1.72), (.05, 1.86), (.043, 1.88), (.021, 1.88), (.019, 1.78), (.019, 1.5), (0, 1.5)], 0, ty, tz, 'z', 14, 'gun'); g.ring(.055, .008, 0, ty, tz+.82, 'z', 12, 4, 'gun')
    return ty, tz


def twin13(b, g):
    """Two 13.2 mm Hotchkiss side by side on a post: ribbed barrels, a curved magazine standing on each, the ring sight, the gunner's back rest."""
    ty, tz = 1.38, .04
    b.lathe([(0, 0), (.42, 0), (.42, .05), (.34, .08), (.18, .3), (.13, .7), (.13, 1.0), (.2, 1.04), (.2, 1.12), (0, 1.12)], ax='y', seg=22, mat='grey'); b.bolts(8, .375, 0, .05, 0, r=.018)
    for q in (-1, 1): o = [(-.16, 1.1), (.16, 1.1), (.08, ty+.07), (-.08, ty+.07)]; b.side(o, .035, q*.24, mat='grey'); b.tube([(q*.24, y, z) for z, y in o], .012, 4, 'grey', closed=True); b.cyl(.055, .05, q*.27, ty, tz, 'x', 12, .008, 'grey')
    b.beam((-.24, 1.145, 0), (.24, 1.145, 0), .2, .04, 'grey'); b.tube([(0, .62, -.1), (0, .5, -.6), (0, .8, -.82)], .03, 6, 'grey'); b.box(.36, .3, .045, 0, .98, -.86, .015, 'canvas')
    g.cyl(.04, .5, 0, ty, tz, 'x', 12, .006, 'grey'); g.box(.32, .1, .3, 0, ty-.02, tz-.02, .015, 'grey')
    g.tube([(0, ty+.05, tz-.1), (0, ty+.28, tz-.08)], .013, 5, 'dark'); [g.ring(r, .006, 0, ty+.38, tz-.06, 'z', 14, 3, 'dark') for r in (.11, .06)]; g.tube([(-.2, ty-.04, tz-.5), (-.2, ty-.16, tz-.66), (.2, ty-.16, tz-.66), (.2, ty-.04, tz-.5)], .015, 5, 'dark')
    for x in (-.13, .13):
        g.box(.08, .12, .66, x, ty, tz-.14, .012, 'gun'); g.cyl(.02, .1, x, ty, tz-.51, 'z', 8, .004, 'dark'); g.tube([(x, ty+.05, tz-.02), (x, ty+.2, tz+.01), (x, ty+.34, tz+.07), (x, ty+.45, tz+.16)], .04, 4, 'dark', sq=(.04, .1))
        g.lathe([(0, .19), (.036, .19)]+[(r, .2+.05*k+d) for k in range(9) for r, d in ((.036, 0), (.036, .022), (.024, .026), (.024, .046))]+[(.02, .66), (.017, 1.0), (.021, 1.01), (.034, 1.14), (.03, 1.14), (.01, 1.02), (0, 1.02)], x, ty, tz, 'z', 9, 'gun')
    return ty, tz


KINDS = {'t203f': (turret203, 2), 't203fr': (turret203r, 2), 's100f': (twin100, 2), 'aa37f': (twin37, 2), 'aa13q': (quad13, 4), 'tt3f': (tubes550, 3),
         'd155f': (drum155, 1), 'h75f': (single75, 1), 'aa37s': (single37, 1), 'aa13t': (twin13, 2)}


def windows(B, F_, v, step=.74, wmax=.58, h=.56, brow=.16):
    """A row of square windows close together round a wall, each under its visor."""
    for (ax, az), (bx, bz) in zip(F_, F_[1:]):
        l = math.dist((ax, az), (bx, bz)); n = max(1, round(l/step)); w = math.atan2(bz-az, -(bx-ax))
        for i in range(n): t = (i+.5)/n; B.push(T(lerp(ax, bx, t), v, lerp(az, bz, t)) @ RY(w)); W = min(wmax, l/n-.12); B.cube(W+.1, h+.12, .04, 0, 0, .012, 'grey'); B.cube(W, h, .03, 0, 0, .026, 'glass'); B.cube(W+.12, .035, brow, 0, h/2+.09, .07, 'grey'); B.beam((-W*.2, -.2, .05), (W*.16, .16, .05), .015, .012, 'dark'); B.pop()


# ---- directors -----------------------------------------------------------------------------------------------------------------------------
def big_director(p, x, y, z):
    """The main battery's director on the head of her tower: a turning house with the five-metre rangefinder through it, the open lookout's ring on top with its windows."""
    with p.at(T(x, y, z)):
        p.lathe([(1.78, 0), (1.78, .12), (1.62, .2), (1.62, .3), (1.74, .34), (1.74, 2.02), (1.86, 2.1), (1.86, 2.2), (0, 2.2)], ax='y', seg=44, mat='grey'); p.bolts(28, 1.7, 0, .12, 0, r=.026)
        for v in (.42, 1.2, 1.94): p.ring(1.755, .024, 0, v, 0, 'y', 44, 5, 'grey')
        for i in range(12): a = 2*pi*(i+.5)/12; p.beam((1.75*math.sin(a), .42, 1.75*math.cos(a)), (1.75*math.sin(a), 1.94, 1.75*math.cos(a)), .1, .025, 'grey')
        for q in (-1, 1):
            p.lathe([(.44, 0), (.44, .14), (.34, .2), (.3, .55), (.23, .6), (.23, 1.0), (.3, 1.04), (.3, 1.42), (.22, 1.46), (0, 1.46)], q*1.5, 1.42, .35, 'x' if q > 0 else '-x', 22, 'grey'); p.cube(.28, .2, .03, q*2.72, 1.42, .655, 'glass'); p.cube(.4, .04, .18, q*2.72, 1.58, .65, 'grey')
            p.push(RY(q*.62)); p.box(.6, .42, .14, 0, 1.36, 1.74, .03, 'grey'); p.cube(.44, .22, .02, 0, 1.36, 1.82, 'glass'); p.cube(.68, .04, .22, 0, 1.6, 1.84, 'grey'); p.pop()
        p.push(RY(pi)); p.door(0, .32, 1.73, 'z+', .6, 1.4); p.pop(); p.push(RY(0)); p.box(.8, .3, .12, 0, 1.36, 1.73, .03, 'grey'); p.cube(.64, .16, .02, 0, 1.36, 1.8, 'glass'); p.pop()
        # over it: the ring of windows, a post between each, the roof's lip
        R = 1.62; p.lathe([(R, 2.2), (R, 2.62), (R-.03, 2.64), (R-.04, 2.62), (R-.04, 2.21)], ax='y', seg=44, mat='grey'); n = 16
        for i in range(n):
            a = 2*pi*i/n; p.push(RY(a)); p.beam((0, 2.6, R-.03), (0, 3.22, R-.03), .07, .06, 'grey'); p.pop()
            if i not in (n//2, n//2-1): p.push(RY(a+pi/n)); p.cube(2*R*math.sin(pi/n)-.08, .5, .018, 0, 2.9, R*math.cos(pi/n)-.03, 'glass'); p.pop()
        p.lathe([(R-.12, 3.2), (R+.1, 3.2), (R+.12, 3.24), (R+.1, 3.3), (R-.2, 3.36), (0, 3.42)], ax='y', seg=44, mat='grey'); p.lathe([(0, 3.19), (R-.12, 3.2)], ax='y', seg=44, mat='grey')
        p.lathe([(.34, 3.38), (.34, 3.6), (.4, 3.64), (.4, 3.74), (.28, 3.82), (0, 3.84)], 0, 0, -.55, 'y', 20, 'grey'); [p.box(.3, .22, .3, q*.75, 3.46, .3, .03, 'grey') for q in (-1, 1)]


def small_director(p, x, y, z, yaw=0.0):
    """A 100 mm battery's director: a round turning house, its three-metre rangefinder across it, its roof open over the crew."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(1.18, 0), (1.18, .1), (1.04, .16), (1.04, .24), (1.14, .28), (1.14, 1.12), (1.2, 1.16), (1.2, 1.22), (1.12, 1.24), (1.1, 1.18), (1.1, .5), (0, .5)], ax='y', seg=36, mat='grey'); p.bolts(20, 1.11, 0, .1, 0, r=.022); p.lathe([(1.09, .505), (0, .505)], ax='y', seg=30, mat='dark'); p.ring(1.15, .02, 0, .7, 0, 'y', 36, 5, 'grey')
        for q in (-1, 1):
            p.lathe([(.26, 0), (.26, .1), (.19, .14), (.19, .5), (.24, .53), (.24, .84), (0, .85)], q*.95, .98, .1, 'x' if q > 0 else '-x', 18, 'grey'); p.cube(.2, .15, .03, q*1.6, .98, .345, 'glass')
            p.box(.32, .05, .3, q*.5, .86, -.45, .02, 'canvas'); p.rod((q*.5, .5, -.45), (q*.5, .84, -.45), .03, 6, 'grey'); p.box(.3, .28, .04, q*.5, 1.05, -.62, .015, 'canvas'); p.cyl(.045, .5, q*.42, 1.42, .35, 'z', 12, .008, 'dark'); p.rod((q*.42, .9, .3), (q*.42, 1.4, .3), .025, 6, 'grey')
        p.lathe([(.2, -.95), (.2, .95)], 0, .98, .1, 'x', 16, 'grey'); p.box(.7, .5, .5, 0, .86, .3, .04, 'grey'); p.tube([(1.08*math.sin(a), 1.62, 1.08*math.cos(a)) for a in [lerp(pi*.42, pi*1.58, i/16) for i in range(17)]], .018, 5, 'rail'); [p.rod((1.1*math.sin(a), 1.2, 1.1*math.cos(a)), (1.08*math.sin(a), 1.62, 1.08*math.cos(a)), .016, 4, 'rail') for a in [lerp(pi*.42, pi*1.58, i/6) for i in range(7)]]
        a0 = pi*.4; V = [(R*math.sin(a), v, R*math.cos(a)) for a in [lerp(-a0, a0, i/12) for i in range(13)] for R, v in ((1.16, 1.22), (.98, 1.72))]; F = [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(12)]; p.add(V, F, 'grey'); p.add([(x_*.98, y_, z_*.98) for x_, y_, z_ in V], [f[::-1] for f in F], 'grey'); p.tube([V[2*i+1] for i in range(13)], .022, 5, 'grey')


# ---- a goosenecked derrick, pierced for lightness -------------------------------------------------------------------------------------------
def derrick(p, heel, pts, w0=.62, w1=.34, holes=.55):
    """Her boat crane's jib: a box of plate through `pts` (y, z) from its heel, bent at its elbow, holes punched along its cheeks."""
    P_ = [Vector((heel[0], y, z)) for y, z in pts]; L_ = [0]
    for a, c in zip(P_, P_[1:]): L_.append(L_[-1]+(c-a).length)
    T_ = L_[-1]; dep = lambda s: lerp(w0, w1, max(0, (s/T_)*1.1-.1))
    def at(s):
        i = next((i for i in range(len(P_)-1) if s <= L_[i+1]+1e-6), len(P_)-2); u = (P_[i+1]-P_[i]).normalized(); return P_[i]+u*(s-L_[i]), u
    N = []
    for i, c in enumerate(P_):
        us_ = [(P_[j+1]-P_[j]).normalized() for j in (i-1, i) if 0 <= j < len(P_)-1]; u = sum(us_, Vector((0, 0, 0))).normalized(); k = 1/max(.5, u.dot(us_[0])); N.append((c, Vector((0, -u.z, u.y))*(1 if u.z < 0 else -1)*k, dep(L_[i])))
    hw = .17; p.loft([[tuple(c+n*d*b+Vector((a*hw, 0, 0))) for a, b in ((-1, -.5), (1, -.5), (1, .5), (-1, .5))] for c, n, d in N], 'grey')
    for q in (-1, 1):
        for b in (-.5, .5): p.tube([tuple(c+n*d*b+Vector((q*hw, 0, 0))) for c, n, d in N], .03, 5, 'grey')
    s = .7
    while s < T_-.4:
        c, u = at(s); r = dep(s)*.27
        if min(abs(s-l) for l in L_[1:-1] or [99]) > .3:
            for q in (-1, 1): p.lathe([(r, 0), (0, .004)], c.x+q*(hw+.004), c.y, c.z, 'x' if q > 0 else '-x', 14, 'black'); p.ring(r+.012, .018, c.x+q*(hw+.006), c.y, c.z, 'x', 14, 4, 'grey')
        s += holes+dep(s)*.5
    c, u = at(T_); p.box(.5, .5, .5, c.x, c.y, c.z, .05, 'grey'); [p.lathe([(.27, -.03), (.27, .03), (.22, .025), (.22, -.025), (.27, -.03)], c.x+q*.12, c.y+.12, c.z, 'x', 18, 'dark') for q in (-1, 1)]; return [q[0] for q in N], at
