"""The Yumihari's funnel, traced off the owner's pictures: one upright stack, straight-sided and round-ended, whose lower half
runs down in a long round slope before it and a short one behind it to the roof of the uptakes' house; four pipes down each
flank that bend outward along the slopes at the joint, more down the after slope, a ladder down the fore one, the sirens'
platform and its hooded ledge at the fore end, a flat grille of crossed bars over a black rim. The Owari has the same one
(`at`: how far fore and aft it is moved; `foot`: the height of the roof it stands on)."""
from tosa_bridge import *
import musashi_bridge as mu, fine as fn
ZC, YJ, TOP = 6.65, 17.0, 23.76
FORE = [21.6]                                                                          # how far forward the long slope runs at its foot


def sect(y, foot=9.8):
    """Her outline at a height: half breadth, where its ends are."""
    if y >= YJ: t = (y-YJ)/(TOP-YJ); return lerp(3.46, 3.5, t), lerp(-.45, -.35, t), lerp(13.95, 13.65, t)
    t = (YJ-y)/(YJ-9.8); return lerp(3.46, 4.55, t**1.15), lerp(-.45, -4.5, t), lerp(13.95, FORE[0], t)
def ring_at(y, N=96, d=0.0, foot=9.8):
    w, a, b = sect(y); w += d; a -= d; b += d; r = min(w, 3.5)*1.0; n = N//4; P_ = []
    for i in range(n+1): t = pi/2*i/n; P_.append((w*math.sin(t), b-r+r*math.cos(t)))                          # the fore end, from ahead round to port
    for i in range(1, n): P_.append((w, lerp(b-r, a+r, i/n)))
    for i in range(n+1): t = pi/2*i/n; P_.append((w*math.cos(t), a+r-r*math.sin(t)))
    return P_+[(-x, z) for x, z in P_[-2:0:-1]]


def stack(A, at=0.0, foot=9.8, lamps=None, fore=21.6):
    FORE[0] = fore; fz = lambda y, z: min(z, sect(y)[2]-3.1)
    with A.at(T(0, 0, at)):
        R = lambda y, d=0.0: [(x, y, z) for x, z in ring_at(y, d=d)]; lo = [foot-.05]+[y for y in run_(foot+.4, YJ-.35, .9)]
        A.loft([R(y) for y in lo]+[R(YJ-.12)], 'grey', caps=False); A.loft([R(YJ-.14), R(YJ, .03), R(YJ+.02, .03), R(YJ+.14)], 'grey', caps=False); A.loft([R(y) for y in run_(YJ+.1, TOP-.75, 1.2)], 'grey', caps=False)
        A.loft([R(TOP-.78), R(TOP-.78, .05), R(TOP-.5, .07), R(TOP-.42, .16), R(TOP-.16, .2), R(TOP-.05, .16), R(TOP, .06), R(TOP, -.14), R(TOP-.1, -.2), R(TOP-3.2, -.24)], 'black', caps=False); A.prism(ring_at(TOP-3.2, d=-.2), TOP-3.2, TOP-3.15, 'black'); A.tube(R(TOP-.16, .2), .045, 6, 'black', closed=True); A.tube(R(TOP-.44, .17), .035, 5, 'black', closed=True)
        for y in (foot+.12, 11.9, 14.4): A.tube(R(y, .012), .02, 5, 'grey', closed=True)
        for y in (18.7, 20.4, 22.0): A.tube(R(y, .01), .018, 5, 'grey', closed=True)
        n = len(ring_at(20)); [A.tube([R(y, .006)[j] for y in (foot, 11.5, 13.5, 15.4, YJ-.1)], .015, 4, 'grey') for j in range(0, n, 8)]; [A.tube([R(y, .006)[j] for y in (YJ+.15, TOP-.8)], .015, 4, 'grey') for j in range(4, n, 8)]
        # the flat grille: ribs across, ribs along, each pair crossed by a diagonal
        w, a, b = sect(TOP); y = TOP+.02; hw = lambda z: w*math.sqrt(max(0, 1-(max(0, abs(z-(a+b)/2)-((b-a)/2-w))/w)**2)); zz = run_(a+.35, b-.35, 1.32)
        for z in zz: A.beam((-hw(z), y, z), (hw(z), y, z), .07, .12, 'black')
        for x in (-1.75, 0, 1.75): l = (b-a)/2-w+math.sqrt(w*w-x*x); m = (a+b)/2; A.beam((x, y, m-l), (x, y, m+l), .07, .12, 'black')
        for i, (p, q) in enumerate(zip(zz, zz[1:])):
            for x0, x1 in ((-1.75, 0), (1.75, 0)): A.rod((x0, y, p if i % 2 else q), (x1, y, q if i % 2 else p), .028, 5, 'black')
            for s in (1, -1): e = (q if i % 2 else p); A.rod((s*1.75, y, p if i % 2 else q), (s*min(hw(e), hw(p), hw(q)), y, e), .028, 5, 'black')
        for s in (1, -1):                                                                     # the pair of short posts at the middle of her rim
            for e in (-.16, .16): A.box(.16, 1.5, .16, s*(w+.1), TOP+.1, 6.9+e*1.5, .02, 'black')
        # the walk of rails under the rim
        q = R(TOP-1.0, .32); A.tube(q, .016, 4, 'rail', closed=True); [A.rod(c, d, .014, 4, 'rail') for c, d in zip(q[::4], R(TOP-1.0)[::4])]
        sd = lambda y, e: sect(y)[0]+e
        def pipe(s, pts, r):
            A_ = [(s*x, y, z) for x, y, z in pts]; steam(A, A_, r, .3, 1.9)
        for s in (1, -1):
            for zt, r, zb, yb in ((12.6, .15, 15.7, 16.95), (11.6, .13, 13.55, 16.4), (10.8, .15, 12.7, 15.6), (10.0, .12, 12.0, 14.8)):        # down her flank, out along the slope at the joint, down again to the roof
                zb = min(zb, fore-1.3-(15.7-zb)*.55); e = r+.07; ym = 13.1+(.0 if zb > 15 else .6); pipe(s, [(sd(TOP, e)-.0, TOP-1.15, zt), (sd(18, e), yb+.2, zt), (sd(ym, e), ym, zb), (sd(10.6, e+.05), foot+.02, zb+.05)], r); A.lathe([(r*1.25, 0), (r*1.25, .32), (r*.7, .36)], s*sd(TOP, e), TOP-1.2, zt, 'y', 16, 'dark')
            pipe(s, [(sd(TOP, .2), TOP-1.15, 13.0-.0), (sd(17.4, .2), 17.3, 13.05), (sd(11.7, .2), 11.9, max(fore-2.1, min(fore-.5, 14.1))), (sd(10.2, .25), foot+.02, max(fore-1.7, min(fore-.4, 14.2)))], .12)
            for zt, r, zb in ((2.4, .14, -1.3), (1.9-.1, .12, -2.1), (1.1, .14, -2.9)): e = r+.07; pipe(s, [(sd(TOP, e), TOP-1.15, zt), (sd(17, e), 16.7+(zt-1.1)*.2, zt), (sd(11, e), 10.6, zb), (sd(10, e+.05), foot+.02, zb)], r)
            for x, r in ((.5, .13), (1.3, .11), (2.0, .13)):                                      # and down the round of her after end
                zq = lambda y, x=x: sect(y)[1]+3.46-math.sqrt(max(0, 3.46**2-(x*3.46/sect(y)[0])**2))-r-.06; pipe(s, [(x, TOP-1.15, zq(TOP)), (x, YJ+.1, zq(YJ)), (x*1.05, 10.4, zq(10.4)), (x*1.05, foot, zq(10.1))], r)
            # the steps down her fore slope, a stringer either side
        p, q = sect(YJ+.2)[2]+.18, sect(10.0)[2]+.2; fl = mu.flight; fl(A, (1.1, YJ+.3, p-.15), (1.1, 10.0, q-.15), .7, 'grey', .8); A.rungs(1.1, YJ+.2, 20.4, sect(19)[2]-.12, 'z+', .42, .33, .15)
        for s in (1, -1): A.tube([(s*2.0, YJ+.1, p-.45), (s*2.0, 10.2, q-.45)], .12, 12, 'grey'); A.tube([(s*2.5, YJ+.1, p-.75), (s*2.6, 10.2, q-.7)], .09, 10, 'grey')
        # the sirens' stage at the fore end, the hooded ledge below it
        zf = sect(21)[2]; o = [(-2.3, zf-1.0), (2.3, zf-1.0), (2.1, zf+.5), (1.3, zf+1.15), (-1.3, zf+1.15), (-2.1, zf+.5)]; y = 20.9; A.prism(o, y-.07, y, 'deck'); A.tube([(x, y-.03, z) for x, z in o], .045, 5, 'grey', closed=True); lines_on(A, [o[2], o[3], o[4], o[5]], y, every=.7, h=1.0, wires=2); lines_on(A, [o[1], o[2]], y, every=.7, h=1.0, wires=2); [A.rod((e, y-.05, zf+.95), (e, y-1.3, zf-.1), .04, 6, 'grey') for e in (-1.2, 1.2)]
        for s in (1, -1): A.lathe([(.1, 0), (.1, .5), (.16, .7), (.19, 1.2), (.19, 1.28), (0, 1.3)], s*.7, y, zf+.6, 'y', 16, 'brass'); A.tube([(s*.7, y+.1, zf+.6), (s*.7, y+.2, zf+.1), (s*.7, y+.2, zf-.4)], .05, 7, 'grey'); A.lathe([(.1, 0), (.12, .2), (.2, .42), (.19, .42), (0, .2)], s*1.6, y+1.25, zf+.5, 'z', 14, 'brass'); A.rod((s*1.6, y, zf+.5), (s*1.6, y+1.25, zf+.5), .03, 5, 'grey')
        A.loft([[(x, v, z) for x, z in ((-2.5, zf-1.0), (2.5, zf-1.0), (2.3, zf+d), (1.4, zf+d+.5), (-1.4, zf+d+.5), (-2.3, zf+d))] for v, d in ((18.2, -.55), (18.9, .35), (19.0, .4), (19.62, .4), (19.7, .32))], 'grey', caps=True); A.cube(2.2, .3, .04, 0, 19.3, zf+.91, 'dark')


def house(A, at=0.0, y0=6.5, top=9.8, z0=-7.87, z1=21.0):
    """The long low house over her uptakes, railed along its roof."""
    o = [(0, z0+at), (4.3, z0+at), (4.7, z0+.5+at), (5.1, 8+at), (5.5, min(16, z1-1)+at), (5.5, z1+at), (0, z1+at)]; f = mirror(bev(o, .15)); A.prism(f, y0-.1, top-.02, 'grey', top=False, bottom=False); A.prism(f, top-.06, top, 'deck', bottom=False); A.tube([(x, top-.03, z) for x, z in f], .05, 6, 'grey', closed=True); A.tube([(x*1.003, y0+.08, z) for x, z in f], .045, 5, 'grey', closed=True); seamed(A, o[1:-1], y0+.1, top-.1, 1.7, (8.1,))
    return o


def lamp_tower(A, s, at=0.0, y0=6.5, top=18.85, lamps=None, guns=True):
    """One of the open frames her great searchlights stand on: four corner posts leaning together, two stages, crossed bars in every bay, ladders within."""
    F_ = [(6.3, 7.4), (4.6, 7.7), (2.9, 4.8), (6.2, 4.2)]; F_ = [(6.35, 7.9), (4.5, 7.9), (4.5, 4.2), (6.35, 4.2)]; T_ = [(6.25, 7.45), (4.75, 7.45), (4.75, 4.75), (6.25, 4.75)]; c = lambda i, t: Vector((s*lerp(F_[i][0], T_[i][0], t), lerp(y0, top-.1, t), lerp(F_[i][1], T_[i][1], t)+at)); lv = [0, .29, .5, .67, 1.0]
    for i in range(4):
        a, b = c(i, 0), c(i, 1); A.beam(tuple(a), tuple(b), .24, .24, 'grey'); A.box(.55, .08, .55, a.x, y0+.04, a.z, .01, 'grey'); j = (i+1) % 4
        for t in lv[1:]: A.beam(tuple(c(i, t)), tuple(c(j, t)), .14, .18, 'grey')
        for p, q in zip(lv, lv[1:]): A.rod(tuple(c(i, p)), tuple(c(j, q)), .05, 6, 'grey'); A.rod(tuple(c(j, p)), tuple(c(i, q)), .05, 6, 'grey')
        for t in lv[1:-1]: k = c(i, t); A.cube(.34, .34, .34, k.x, k.y, k.z, 'grey')
    for t in (lv[1], lv[3]): q = [(c(i, t).x, c(i, t).z) for i in range(4)]; y = c(0, t).y; A.prism(q if s < 0 else q[::-1], y-.03, y+.02, 'deck')
    A.rungs(s*5.5, y0+.2, top-.2, 5.9+at, 'x+' if s > 0 else 'x-', .42, .33, .08); [A.rod((s*5.5, y0, 5.9+at+e), (s*5.5, top, 5.9+at+e), .03, 5, 'grey') for e in (-.24, .24)]
    o = [(3.9, 4.0), (4.3, 2.9), (6.8, 2.7), (7.5, 3.8), (7.5, 8.2), (6.6, 9.3), (4.5, 9.3), (3.9, 8.3)]; q = [(s*a, b+at) for a, b in o]; q = q if s < 0 else q[::-1]; A.prism(q, top-.1, top, 'deck'); A.tube([(a, top-.05, b) for a, b in q], .06, 6, 'grey', closed=True); lines_on(A, q+[q[0]], top, every=.8, h=1.0, wires=2)
    [A.rod((s*a, top-.08, b+at), tuple(c(i, .93)), .05, 6, 'grey') for a, b, i in ((7.3, 8.0, 0), (4.1, 8.1, 1), (4.1, 4.1, 2), (7.3, 3.9, 3))]
    from yumihari_bridge import cut_hood
    A.lathe([(.62, 0), (.62, .1), (.46, .18), (.44, .6), (.56, .66), (.56, .72), (0, .72)], s*6.5, top, 7.9+at, 'y', 30, 'grey')
    if lamps is not None: lamps.append(('sl_jpn110', s*6.5, top+.72, 7.9+at, s))
    A.lathe([(.9, 0), (.9, .12), (.98, .16), (.98, 1.1)], s*6.4, top, 3.9+at, 'y', 34, 'grey'); cut_hood(A, s*6.4, top+1.05, 3.9+at, s*1.2, 1.05, 1.7, .75); cut_hood(A, s*4.95, top, 6.0+at, s*1.0, .95, 3.1, 2.1)
