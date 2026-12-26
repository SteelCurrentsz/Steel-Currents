"""Steel Currents: Naval Battles. What the Royal Sovereign carried when she was lent to the Soviet Navy: her 15-inch
twins, her 6-inch in their casemates, her 4-inch twins, eight-barrelled pom-poms and .5-inch quadruples. The big
turret's plan and height are off the plan of her in Warships To-day (1936), the rest off a photograph of her from the
air in the war and published sizes. As in soviet.py: foot at the origin, laid along +Z, `b` trains, `g` elevates; outer
shapes for a game, nothing inside them drawn."""
from soviet_big import *
from soviet_big import rung_row, peep, plate_frames, hood_
from soviet import facet, rivets_
import ijn as jn
from ijn import skin


def bag(b, x, y, z, r0, r1, l, n=20, m=9):
    """A canvas blast bag, gathered round a barrel where it leaves the face, sagging in folds."""
    rows = []
    for j in range(m+1):
        t = j/m; r = lerp(r0, r1, t**.8)+.06*math.sin(pi*t)*math.cos(13*t); rows.append([(x+r*math.sin(a)*(1+.03*math.cos(5*a)), y+(r*(1.12-.12*t))*math.cos(a)-.08*math.sin(pi*t), z+l*t) for a in [2*pi*i/n for i in range(n)]])
    b.loft(rows, 'canvas', caps=False); b.ring(r1+.02, .025, x, y, z+l, 'z', n, 5, 'dark')


def turret381(b, g):
    """Her Mark I turret: a faceted round front, long slab sides drawn in to a pointed back, a roof that falls away forward; canvas bags at
    the guns, the sighting hoods along the roof's front edge, the armoured box of the rangefinder on its after end."""
    ty, tz = 1.12, 1.1; GX = (-1.22, 1.22)
    pl = [(2.15, 3.95), (3.35, 3.05), (4.2, 1.45), (4.5, -.5), (4.3, -3.4), (4.0, -6.1), (.7, -7.25)]; rf = lambda z: 2.52 if z < -2.6 else lerp(2.52, 1.72, (z+2.6)/6.6)
    F = [(x, .1, z) for x, z in pl]; H = [(x-.12, rf(z)-(.0 if i else .02), z-(.28 if i == 0 else .16 if i == 1 else .05 if i < 4 else -.1)) for i, (x, z) in enumerate(pl)]
    F, H, hi = plates(b, F, H, (0, 1.2, -1.5), .05, .16); n = len(F)
    b.lathe([(0, -.55), (4.3, -.55), (4.3, -.1), (4.42, -.04), (4.42, .06), (4.3, .11), (0, .11)], ax='y', seg=76, mat='grey'); b.ring(4.44, .025, 0, .01, 0, 'y', 76, 5, 'grey')
    zf = F[0].z-.1
    for x in GX: b.tube([(x-.62, .35, zf), (x-.62, 1.55, zf-.13), (x+.62, 1.55, zf-.13), (x+.62, .35, zf)], .05, 6, 'grey', closed=True); b.add([(x-.6, .36, zf+.08), (x+.6, .36, zf+.08), (x+.6, 1.54, zf-.05), (x-.6, 1.54, zf-.05)], [(0, 1, 2, 3)], 'black'); bag(b, x, ty-.05, zf-.05, .64, .47, .85)
    for q in (-1, 1):
        at = plate_frames(F, H, q); sv = lambda v: (q*v.x, v.y, v.z)
        for i in range(n-1): o = Vector((.014, 0, 0)); [rivets_(b, sv(F[i].lerp(H[i], t)+o), sv(F[i+1].lerp(H[i+1], t)+o), max(4, int((F[i+1]-F[i]).length/.32)), 'x' if q > 0 else '-x', .022) for t in (.05, .95)]
        rung_row(b, at, 4, .3, .08, .94, .07, 8); rung_row(b, at, 3, .75, .08, .94, .055, 8); [b.tube([at(i, u, .02, .004), at(i, u, .985, .004)], .017, 4, 'grey') for i, u in ((3, .4), (4, .62))]
        for i, a, c in ((3, .06, .66), (4, .4, .94)): b.tube([at(i, a, .78), at(i, a+.01, .78, .11), at(i, c-.01, .78, .11), at(i, c, .78)], .018, 5, 'rail')
        for x, z in ((3.15, 1.35), (.42, 2.55)): b.box(.72, .34, .8, q*x, rf(z)+.14, z, .08, 'grey'); b.box(.5, .2, .12, q*x, rf(z)+.18, z+.42, .02, 'grey'); b.cube(.36, .09, .03, q*x, rf(z)+.19, z+.5, 'black')                      # the sighting hoods
        for x, z in ((2.6, -2.2), (1.4, -4.7)): b.box(.86, .1, .86, q*x, rf(z)+.09, z, .03, 'grey'); b.handwheel(.15, q*x, rf(z)+.18, z, ax='y', mat='dark', knob=False); b.cyl(.028, .6, q*x, rf(z)+.15, z-.45, 'x', 8, .006, 'dark'); [b.box(.12, .08, .13, q*(x+e*.47), rf(z)+.13, z, .012, 'dark') for e in (-1, 1)]
        for x, z in ((3.5, -1.0), (3.3, -4.4)): b.lathe([(.2, 0), (.2, .28), (.31, .31), (.31, .46), (.2, .57), (0, .6)], q*x, rf(z)+.03, z, 'y', 20, 'grey')
        w = math.atan2(4.0-.7, 7.25-6.1); b.push(T(q*2.35, .32, -6.7) @ RY(q*(pi-math.atan2(1.15, 3.3)))); b.door(0, 0, .02, 'z+', .7, 1.6); b.pop()
        b.lathe([(.12, 0), (.12, .06), (.055, .1), (.055, .18), (0, .19)], q*3.9, rf(-2.4)+.02, -2.4, 'y', 12, 'grey'); b.lathe([(.12, 0), (.12, .06), (.055, .1), (.055, .18), (0, .19)], q*3.6, rf(-5.4)+.02, -5.4, 'y', 12, 'grey')
    for z, w in ((-1.0, 4.1), (-3.2, 4.0), (-5.6, 3.7)): y = rf(z)+.062; b.box(2*w, .028, .24, 0, y, z, .008, 'grey', RX(.12) if z > -2.6 else None) if z < -2.6 else b.box(2*w, .028, .24, 0, y, z, .008, 'grey', RX(math.atan2(.8, 6.6))); [rivets_(b, (-w+.12, y+.018, z+e), (w-.12, y+.018, z+e), 23, 'y', .02) for e in (-.07, .07)] if z < -2.6 else None
    b.box(6.9, .82, 1.15, 0, 2.9, -5.05, .12, 'grey')                                                                                                    # the rangefinder's box across the back of the roof, a window in either end
    for q in (-1, 1): b.box(.62, .5, .14, q*3.02, 2.92, -4.44, .03, 'grey'); b.cube(.44, .32, .03, q*3.02, 2.92, -4.36, 'glass'); b.cube(.72, .05, .22, q*3.02, 3.22, -4.4, 'grey'); b.bolts(8, .3, q*3.46, 2.9, -5.05, 'x' if q > 0 else '-x', r=.02); b.beam((q*1.4, 2.56, -4.3), (q*1.4, 3.1, -4.5), .08, .2, 'grey')
    for x in GX:
        g.lathe([(0, 1.2), (.5, 1.2), (.5, 3.4), (.47, 3.5), (.47, 5.5), (.4, 5.62), (.37, 7.4), (.33, 7.52), (.29, 9.8), (.262, 12.1), (.262, 12.3), (.3, 12.46), (.3, 12.74), (.28, 12.82), (.19, 12.82), (.186, 12.5), (.186, 11.8), (0, 11.8)], x, ty, tz, 'z', 28, 'grey'); [g.ring(r+.004, .018, x, ty, tz+z, 'z', 28, 5, 'grey') for z, r in ((3.6, .47), (5.45, .47), (7.35, .372))]
    return ty, tz


def case152(b, g):
    """Her 6-inch: a round-faced shield turning in its embrasure, the long gun."""
    return jn.case14(b, g, 1.18, 2.3, 1.12, .46, 1.98, .34, [(0, .7), (.23, .7), (.23, 1.4), (.2, 1.46), (.2, 2.6), (.17, 2.68), (.15, 4.0), (.118, 5.2), (.118, 5.3), (.14, 5.42), (.14, 5.58), (.13, 5.62), (.076, 5.62), (.073, 5.4), (.073, 4.8), (0, 4.8)], ((1.44, .214), (2.55, .204)))


def twin102(b, g):
    """A twin 4-inch high-angle mounting: a tall round-shouldered shield open behind, the slot for the pair cut up into its brow, the crew's platform."""
    ty, tz = 1.6, .15
    b.lathe([(0, 0), (1.75, 0), (1.75, .08), (1.62, .14), (0, .14)], ax='y', seg=46, mat='grey'); b.bolts(26, 1.66, 0, .08, 0, r=.022); b.lathe([(.9, .14), (.8, .4), (.72, .8), (0, .8)], ax='y', seg=30, mat='grey')
    A = [lerp(.17, pi*.66, i/15) for i in range(16)]; R = lambda a: (1.62+.1*math.sin(a), 1.5); prof = [(.16, 1.0), (1.35, 1.0), (1.75, .97), (2.05, .88), (2.24, .72), (2.32, .54)]
    for q in (-1, 1):
        for k, f in ((1.0, 1), (.975, -1)):
            rows = [[(q*(max(.46, r_*k*(1.68)*math.sin(a)) if i else .46), y, r_*k*1.5*math.cos(a)+.12) for i, a in enumerate(A)] for y, r_ in prof]; m = len(A); V = [p for r in rows for p in r]; fs = [(j*m+i, j*m+i+1, (j+1)*m+i+1, (j+1)*m+i) for j in range(len(prof)-1) for i in range(m-1)]; b.add(V, fs if (q > 0) == (f > 0) else [t[::-1] for t in fs], 'grey')
        e = lambda i: [(q*max(.46, r_*1.68*math.sin(A[i])), y, r_*1.5*math.cos(A[i])+.12) for y, r_ in prof]; b.tube(e(0), .035, 6, 'grey'); b.tube(e(-1), .035, 6, 'grey'); b.tube([(q*max(.46, prof[-1][1]*1.68*math.sin(a)), 2.32, prof[-1][1]*1.5*math.cos(a)+.12) for a in A], .03, 5, 'grey'); b.tube([(q*max(.46, 1.004*1.68*math.sin(a)), 1.02, 1.004*1.5*math.cos(a)+.12) for a in A], .018, 4, 'grey')
        [b.tube([(q*max(.46, r_*1.005*1.68*math.sin(a)), y, r_*1.005*1.5*math.cos(a)+.12) for y, r_ in prof], .016, 4, 'grey') for a in (A[5], A[10])]
        with b.at(T(q*1.68*math.sin(.75), 1.62, 1.5*math.cos(.75)+.12) @ RY(q*.72)): b.box(.44, .32, .12, 0, 0, .03, .025, 'grey'); b.cube(.3, .15, .03, 0, 0, .1, 'glass'); b.cube(.52, .04, .18, 0, .2, .09, 'grey')
        b.beam((q*.5, .8, tz), (q*.5, ty+.16, tz), .12, .5, 'grey'); b.lathe([(.17, 0), (.17, .1), (0, .12)], q*.56, ty, tz, 'x' if q > 0 else '-x', 18, 'grey'); b.box(.36, .05, .34, q*1.1, .72, -.35, .02, 'dark'); b.box(.34, .32, .04, q*1.1, .93, -.53, .02, 'dark'); b.rod((q*1.1, .14, -.35), (q*1.1, .7, -.35), .045, 8, 'grey'); b.handwheel(.16, q*1.05, 1.15, .32, ax='z', mat='dark', knob=False); b.box(.3, .5, .3, q*1.05, .95, .55, .03, 'grey')
        b.tube([(q*1.2, .14, -1.1), (q*1.2, .95, -1.15), (q*.7, .95, -1.5), (q*.7, .14, -1.45)], .022, 5, 'rail'); b.box(.8, .5, .3, q*.75, .4, -1.25, .03, 'grey')
        x = q*.27; g.lathe([(0, .45), (.17, .45), (.17, 1.5), (.15, 1.56), (.15, 2.3), (.12, 2.38), (.096, 3.6), (.08, 4.4), (.095, 4.48), (.095, 4.64), (.088, 4.68), (.051, 4.68), (.049, 4.5), (.049, 4.2), (0, 4.2)], x, ty, tz, 'z', 18, 'grey'); g.box(.32, .4, 1.5, x, ty, tz-.3, .05, 'grey'); g.box(.2, .3, .3, x, ty+.02, tz-1.2, .03, 'gun'); g.ring(.158, .012, x, ty, tz+1.95, 'z', 18, 4, 'grey')
    g.box(1.0, .2, .5, 0, ty-.24, tz+.1, .04, 'grey'); g.lathe([(.09, .1), (.09, 1.5), (0, 1.52)], 0, ty+.2, tz-.4, 'z', 14, 'grey')
    return ty, tz


def pompom8(b, g):
    """The eight-barrelled pom-pom: two rows of four in their water jackets with their coned muzzles, the broad magazines either side, open to the sky."""
    ty, tz = 1.7, 0
    b.lathe([(0, 0), (1.75, 0), (1.75, .1), (1.6, .16), (0, .16)], ax='y', seg=46, mat='grey'); b.bolts(28, 1.66, 0, .1, 0, r=.022)
    for q in (-1, 1):
        b.side([(-.85, .16), (.85, .16), (.42, ty+.28), (-.42, ty+.28)], .1, q*1.32, mat='grey'); b.lathe([(.24, 0), (.24, .1), (.14, .16), (0, .17)], q*1.37, ty, 0, 'x' if q > 0 else '-x', 20, 'grey'); b.tube([(q*1.32, .3, -.7), (q*1.32, ty, 0), (q*1.32, .3, .7)], .045, 6, 'grey')
        b.box(.5, .06, .5, q*1.62, .75, -.5, .02, 'dark'); b.box(.44, .36, .04, q*1.62, 1.0, -.74, .02, 'dark'); b.beam((q*1.6, .16, -.5), (q*1.6, .73, -.5), .1, .1, 'grey'); b.handwheel(.17, q*1.62, 1.2, .1, ax='z', mat='dark', knob=False); b.box(.28, .6, .3, q*1.62, .95, .32, .03, 'grey'); b.rod((q*1.6, 1.2, .35), (q*1.6, 1.95, .35), .02, 5, 'dark'); [b.ring(r, .01, q*1.6, 2.1, .35, 'z', 18, 4, 'dark') for r in (.07, .17)]
        b.tube([(q*1.9, .16, -1.0), (q*1.9, 1.05, -1.0), (q*.8, 1.05, -1.5), (q*.8, .16, -1.5)], .024, 5, 'rail'); g.box(.46, .62, 1.05, q*1.0, ty+.02, tz-.12, .05, 'grey'); [g.cube(.02, .5, .05, q*1.24, ty+.02, tz-.12+.17*k, 'dark') for k in (-2, -1, 0, 1, 2)]
        for x in (.17, .51):
            for y in (-.2, .2): g.lathe([(0, .45), (.095, .45), (.105, .52), (.105, 1.75), (.085, 1.82), (.05, 1.86), (.043, 2.1), (.06, 2.16), (.092, 2.5), (.075, 2.5), (.03, 2.2), (0, 2.2)], q*x, ty+y, tz, 'z', 14, 'grey'); g.ring(.108, .01, q*x, ty+y, tz+1.2, 'z', 14, 4, 'grey'); g.box(.24, .3, .5, q*x, ty+y, tz-.62, .03, 'gun')
    g.box(1.5, .92, .96, 0, ty, tz+.02, .06, 'grey'); g.box(1.6, .07, 1.0, 0, ty+.5, tz-.05, .02, 'grey'); [g.tube([(-.75, ty+y, tz+.5), (.75, ty+y, tz+.5)], .04, 6, 'grey') for y in (-.38, 0, .38)]; b.box(1.5, .5, .5, 0, .42, -.9, .05, 'grey')
    return ty, tz


def vickers4(b, g):
    """The .5-inch quadruple: a curved shield behind four barrels stood one over the other, the four drums out to a side."""
    ty, tz = 1.25, .05
    b.lathe([(0, 0), (.62, 0), (.62, .07), (.5, .12), (.3, .2), (.24, .8), (0, .8)], ax='y', seg=28, mat='grey'); b.bolts(12, .56, 0, .07, 0, r=.018)
    for q in (-1, 1): b.beam((q*.3, .7, .05), (q*.3, 1.42, .05), .07, .26, 'grey'); b.lathe([(.1, 0), (.1, .06), (0, .08)], q*.34, ty, tz, 'x' if q > 0 else '-x', 14, 'grey')
    b.box(.34, .05, .3, .5, .66, -.55, .02, 'dark'); b.box(.32, .28, .04, .5, .84, -.7, .02, 'dark'); b.tube([(.2, .4, -.1), (.45, .45, -.4), (.5, .64, -.5)], .03, 6, 'grey'); b.handwheel(.12, .42, 1.0, -.2, ax='z', mat='dark', knob=False)
    n = 12; A = [lerp(-1.1, 1.1, i/n) for i in range(n+1)]
    for k, f in ((.95, 1), (.93, -1)): V = [(k*math.sin(a), y, k*math.cos(a)-.45) for y in (.55, 1.85) for a in A]; fs = [(i, i+1, n+2+i, n+1+i) for i in range(n)]; b.add(V, fs if f > 0 else [t[::-1] for t in fs], 'grey')
    b.tube([(.95*math.sin(a), 1.85, .95*math.cos(a)-.45) for a in A], .02, 5, 'grey'); b.tube([(.95*math.sin(a), .55, .95*math.cos(a)-.45) for a in A], .02, 5, 'grey'); b.cube(.24, 1.0, .03, 0, 1.25, .51, 'black')
    for k in range(4): y = ty-.33+.22*k; g.lathe([(0, .2), (.055, .2), (.06, .24), (.06, 1.0), (.03, 1.03), (.022, 1.2), (.045, 1.24), (.05, 1.4), (.03, 1.42), (0, 1.36)], 0, y, tz+.2, 'z', 12, 'gun'); g.box(.12, .15, .7, 0, y, tz+.05, .02, 'gun'); g.lathe([(.2, -.05), (.2, .05), (0, .06)], -.3 if k % 2 else .3, y, tz-.05, 'y', 18, 'gun')
    return ty, tz


KINDS = {'t381r': (turret381, 2), 'c152r': (case152, 1), 'h102r': (twin102, 2), 'pp8r': (pompom8, 8), 'mg12r': (vickers4, 4)}
