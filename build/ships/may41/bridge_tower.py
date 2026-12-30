"""The forward superstructure: armoured front, conning tower, bridge tower and foretop. Heights and outlines were
measured by solving the cameras of the owner's three pictures against known stations; the plating is built here."""
from utils import *; from specs import *
from superstructure_bridge import arc, rl, carley, searchlamp, lifering, flagbags
from hull import reel
S = lambda x, y, z: ((x, y, z), (0, 1, 0), (1, 0, 0))                     # frame on a wall facing outboard
def along(a, b, s, z):
    """frame at fraction s of the wall from a (aft) to b (forward), facing outboard"""
    dx, dy = b[0]-a[0], b[1]-a[1]; l = hypot(dx, dy); return ((a[0]+dx*s, a[1]+dy*s, z), (dx/l, dy/l, 0), (dy/l, -dx/l, 0))
LOW = [(6.2, 37.0), (6.2, 24.9), (7.8, 24.2), (7.8, 11.4)]
SKIRT = [(7.9, 37.0), (8.05, 25.4), (7.95, 24.0), (7.95, 11.4)]
MIDS = [(8.0, 11.5), (8.8, 11.0), (8.8, 1.4), (6.4, -7.4)]
UPPER = [(3.3, 36.3), (6.35, 34.6), (6.25, 33.2), (5.95, 33.0), (6.25, 31.0), (7.05, 25.0), (7.12, 18.0), (6.65, 11.4), (5.4, 10.4)]
CT = [(1.35, 35.25), (2.85, 34.3), (3.55, 31.7), (3.55, 27.4), (2.9, 25.6), (1.5, 24.8)]
HOUSE = [(4.25, 23.0), (4.75, 22.5), (4.75, 12.3), (4.1, 11.3)]
NAV = [(1.15, 22.4), (3.65, 20.85), (3.7, 16.9), (3.1, 16.0), (3.1, 12.6), (2.3, 11.8)]
TOP = [(.7, 21.45), (1.2, 21.1), (1.45, 20.5), (1.8, 19.85), (2.4, 19.15), (4.55, 16.95), (4.95, 16.3), (5.0, 12.4), (4.55, 11.5), (3.6, 11.1)]
FTH = [(.55, 19.7), (1.6, 18.7), (2.55, 16.4), (2.6, 13.4), (1.8, 11.9)]
def screen(line, z, tops, t=.07, mat="grey"):
    """a screen whose head rises and falls along its run"""
    n = len(line); v = [(x, y, z) for x, y in line]+[(x, y, h) for (x, y), h in zip(line, tops)]; w = [(x, y-t, q) for x, y, q in v]
    f = [(k, k+1, n+k+1, n+k) for k in range(n-1)]; B.add(v+w, [q[::-1] for q in f]+[tuple(2*n+i for i in q) for q in f], mat)
    tube([(x, y-t/2, h) for (x, y), h in zip(line, tops)], .06, mat, 4, False, pi/4)
def level2():
    # lower house: a dark recess abreast the forward 15 cm turrets, the walkway's deep skirt standing out over it
    p = sym(LOW); prism(p, D1, 10.95, "slate"); band(p, D1, .16, .09, "slate"); q = sym(SKIRT); prism(q, 10.9, W2-.12, "grey", None, "grey"); band(q, 10.9, .1, .05); slab(q, W2, .14, "teak", "grey", "grey"); B.add([(-7.7, 34.3, W2+.012), (7.7, 34.3, W2+.012), (7.7, 37.0, W2+.012), (-7.7, 37.0, W2+.012)], [(0, 1, 2, 3)], "steel"); band(q, W2-.2, .07, .06)
    m = sym(MIDS); prism(m, D1, D2-.12, "grey"); band(m, D1, .16, .09); slab(offset(m, .12), D2, .14, "teak")
    # the armoured front: eight-sided, dark foot, long sloping roof up to the walkway screen
    g = [(-7.85, 34.9), (-7.85, 37.4), (-3.9, 44.0), (3.9, 44.0), (7.85, 37.4), (7.85, 34.9)]; n = len(g); hz = [14.3, 14.2, 13.3, 13.3, 14.2, 14.3]
    ring = lambda k, z: [(x*k, 36-(36-y)*(1 if y < 37 else 1-(1-k)*.8), zz) for (x, y), zz in zip(g, z)]
    rs = [ring(1, [D1]*6), ring(1, [10.45]*6), ring(1, [a-.22 for a in hz]), ring(.992, [a-.06 for a in hz]), ring(.975, hz)]
    for a, b, mt in ((0, 1, "slate"), (1, 2, "grey"), (2, 3, "grey"), (3, 4, "grey")): B.add(rs[a]+rs[b], [(i+1, i, i+n, i+n+1) for i in range(n-1)], mt)
    X = [-7.65, -5.2, -2.7, 0, 2.7, 5.2, 7.65]; Z = lambda x: 13.62+.62*(abs(x)/7.65)**1.5; r = rs[4]; e = [(x, 37.1, Z(x)) for x in X]
    B.add([r[1], r[2], r[3], r[4]]+e, [f[::-1] for f in [(0, 1, 5, 4), (1, 6, 5), (1, 7, 6), (1, 2, 7), (2, 8, 7), (2, 9, 8), (2, 3, 10, 9)]], "grey", )
    band([(x, y) for x, y in g], D1, .15, .09, "slate"); band([(x, y) for x, y in g], 10.42, .06, .04)
    screen([(x*1.02, 37.1) for x in X], W2-.1, [Z(x)+.42 for x in X])
    for x in (-6.4, -4.4, -2.4, 0, 2.4, 4.4, 6.4): B.add([(x+s*.025, y, z) for s in (1, -1) for y, z in ((37.03, W2), (36.72, W2), (37.03, Z(x)+.3))], [(0, 1, 2), (5, 4, 3), (1, 4, 5, 2)], "grey")
    front = ((0, 44.0, D1), (-1, 0, 0), (0, 1, 0)); door(front, .8, 1.6)
    for s in (-2.4, 2.4): port((W(front, s, 3.0, 0), front[1], front[2]), .19); port((W(front, s*.75, 1.35, 0), front[1], front[2]), .19)
    def sides(sg):
        a, b = (7.85, 37.4), (3.9, 44.0)
        for s, z in ((.16, 11.55), (.5, 11.5), (.84, 11.5), (.3, 9.75), (.7, 9.75)): port(along(a, b, s, z), .19)
        door(along(a, b, .5, D1), .75, 1.55); f = along(a, b, .24, 10.62); wbox(f, -1.4, 0, 0, 1.4, .05, .22, "grey"); trunk(along(a, b, .1, D1+.2), 4.2, .05)
        ladder(along(a, b, .9, D1+.1), 4.6, .4, False)
        # signal lamp boxes at the ends of the walkway screen
        for x, y in ((6.7, 36.6),): box(x-.32, y-.3, W2, x+.32, y+.3, W2+1.55, "grey", .05); wbox(((x, y+.3, W2+1.2), (-1, 0, 0), (0, 1, 0)), -.2, -.12, 0, .2, .14, .03, "lens"); lathe(x-1.1, y, W2, [(.22, 0), (.22, .7), (.3, .74), (.3, .86)], "gunmetal", 8, None, "gunmetal")
        screen([(7.9, 37.15), (7.9, 37.14)], W2, [W2+1, W2+1]) if 0 else None
        bulwark([(7.88, 34.6), (7.88, 37.1)], W2-.1, 1.2, .07, "grey", 1.2)
        for y in (33.6, 31.6, 26.9): port(S(7.92+(37-y)*.0130, y, 12.45), .19)
        hexa([(7.98, 29.9, 12.35), (8.45, 29.9, 12.35), (8.45, 30.8, 12.35), (7.98, 30.8, 12.35), (7.98, 29.9, 12.95), (8.35, 29.9, 12.75), (8.35, 30.8, 12.75), (7.98, 30.8, 12.95)], "grey"); trunk(S(8.0, 28.0, 11.0), 2.2)
        for y in (35.4, 32.8, 30.2): port(S(6.2, y, 9.9), .17)
        door(S(6.2, 28.2, D1)); locker(S(6.2, 26.6, D1), 1.1, .7)
        # the blockhouse at the bend with its railed landing, then the great banks of intake slats
        box(7.8, 23.3, D1, 9.35, 25.2, 10.65, "slate"); box(7.85, 23.2, 10.6, 9.65, 25.35, W2-.04, "grey", .07)
        hexa([(7.9, 25.3, W2-.1), (9.75, 25.3, W2-.1), (9.75, 27.0, W2-.1), (7.9, 27.6, W2-.1), (7.9, 25.3, W2), (9.75, 25.3, W2), (9.75, 27.0, W2), (7.9, 27.6, W2)], "grey"); rail([(8.05, 27.5), (9.68, 26.95), (9.68, 23.3), (8.1, 23.3)], W2)
        louver(S(7.96, 22.3, 12.15), 1.5, 1.9, 9); louver(S(7.96, 19.95, 12.15), 2.7, 1.9, 9); louver(S(7.82, 19.95, 9.95), 2.7, 1.25, 6)
        rail([(8.0, 34.4), (8.0, 27.6)], W2); rail([(7.9, 23.2), (7.9, 18.2)], W2); rail([(7.85, 14.4), (7.85, 11.5), (5.6, 11.5)], W2)
        door(S(7.96, 13.2, 10.9), .75, 1.6); port(S(7.96, 12.1, 12.4)); [wbox(S(7.96, y, 12.5), -.16, 0, 0, .16, .22, .16, "grey", .03) for y in (14.0, 14.5)]; deck_locker(7.1, 12.6, W2, .8, 1.4, 1.0)
        # after half: boat deck level
        for y in (8.4, 6.6, 3.4): port(S(8.8, y, 9.75))
        door(S(8.8, 9.8, D1)); door(S(8.8, 5.0, D1)); louver(S(8.8, 2.3, 9.4), 1.2, 1.2, 7); rail([(8.85, 1.2), (6.5, -7.4)], D2); vent(8.6, 2.6, D2, .28, .8); stair((6.2, 8.4, D2), (6.2, 11.2, W2), .7)
        # docking bridge wings: a canvas-sided trough run out over the turret
        x0, x1, y0, y1 = 7.9, 14.75, 34.55, 35.95; z = W2-.12
        slab([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], z, .14, "steel"); bulwark([(x0+.1, y0), (x1, y0), (x1, y1), (x0+.1, y1)], z, 1.08, .06, "canvas", 0)
        for y in (y0-.01, y1+.01): beam((x0+.1, y, z+.36), (x1, y, z+.36), .05, .05, "grey"); beam((x0+.1, y, z+.72), (x1, y, z+.72), .05, .05, "grey")
        for y in (34.9, 35.6): beam((11.6, y, z-.1), (7.9, y, z-1.9), .08, .12, "grey")
        bin_lamp(14.1, 35.25, z); lathe(14.85, 35.25, z+.5, [(.12, 0), (.16, .1), (.16, .3), (.05, .38)], "gunmetal", 6)
        reel(7.0, 38.9+1.6, D1) if 0 else None
    both(sides)
def level3():
    P = sym(UPPER); w = offset(P, -.04); prism(w, W2, W3-.02, "grey"); band(w, W2, .14, .08)
    f = [p for p in UPPER if p[1] > 28.6]+[(6.53, 28.6)]; slab(offset(sym(f), -.09), W3, .13, "steel"); slab(sym([(6.53, 28.6)]+[p for p in UPPER if p[1] < 28.6]) if 0 else [(x*.988, y) for x, y in sym([(6.53, 28.7)]+[p for p in UPPER if p[1] < 28.6])], W3-.004, .13, "teak")
    # vision slits in the angled front, each sunk in a frame
    F = [along((3.3, 36.3), (0, 36.3), s, W2+1.45) for s in (.12, .55)]+[along((6.35, 34.6), (3.3, 36.3), s, W2+1.45) for s in (.3, .72)]
    def slits(sg):
        for fr in F: rings([[W(fr, u*k, v*k, d) for u, v in ((-.34, -.14), (.34, -.14), (.34, .14), (-.34, .14))] for k, d in ((1.16, -.05), (1.12, .05), (1, .05), (1, -.02))], "grey", None, "dark"); wbox(fr, -.42, .17, 0, .42, .21, .14, "grey")
        # stepped shoulder at the corner, one half of the wall standing proud
        hexa([(5.9, 34.0, W2), (6.5, 33.05, W2), (6.62, 34.62, W2), (5.45, 35.27, W2), (5.9, 34.0, W2+1.3), (6.5, 33.05, W2+1.3), (6.62, 34.62, W2+1.3), (5.45, 35.27, W2+1.3)], "grey")
        L = [(5.95, 33.0), (6.25, 33.2), (6.35, 34.6), (3.3, 36.3), (0, 36.3)]; bulwark(L, W3-.12, 1.25, .08, "grey", 1.2); bulwark([(6.58, 28.6), (6.25, 31.0), (5.95, 33.0)], W3-.12, 1.15, .07, "grey", 1.3)
        bulwark([(7.12, 18.5), (7.05, 25.0), (6.58, 28.6)], W3-.12, .98, .06, "canvas", 1.7); bulwark([(6.65, 11.4), (6.88, 14.5)], W3-.12, .98, .06, "canvas", 1.7); bulwark([(5.1, 18.5), (7.12, 18.5)], W3, .9, .06, "canvas", 0)
        for y in (20.6, 26.8): beam((7.18-(.08 if y < 25 else .32), y, W3-.7), (7.18-(.08 if y < 25 else .32), y, W3+.95), .12, .12, "grey", (1, 0, 0))
        a, b = (7.025, 25.05), (6.225, 31.05)
        for s in (.16, .8): port(along(a, b, s, W2+1.5))
        door(along(a, b, .97, W2), .75, 1.6); carley(along(a, b, .48, W2+.95), 1.9, 1.35); port(along(a, b, .3, W2+1.5), .17)
        a, b = (7.095, 18.0), (7.025, 25.0)
        door(along(a, b, .74, W2)); lifering(along(a, b, .9, W2+1.5)); lifering(along(a, b, .36, W2+1.5)); 
        for s in (.52, .28): port(along(a, b, s, W2+1.6))
        trunk(along(a, b, .62, W2+.1), 2.4)
        a, b = (6.63, 11.4), (7.1, 18.0)
        for s in (.15, .4): port(along(a, b, s, W2+1.5))
        # deck gear: sights and repeaters behind the front screen, smoke-float racks, lockers
        for x, y, r in ((5.4, 33.6, -.5), (4.4, 34.9, -.4), (1.7, 35.7, 0)): bin_lamp(x, y, W3, r)
        for x, y in ((5.35, 31.4), (5.65, 29.5)):
            with at(x, y, W3, -.12): box(-.32, -.5, .05, .32, .5, .32, "grey", .04); [spindle((u, v, .3), (0, -.3, 1), [(0, .13), (.42, .13)], "gunmetal", 7, None, "dark") for u in (-.15, .15) for v in (-.2, .2)]
        box(5.7, 27.75, W3, 6.4, 28.5, W3+.95, "grey", .05); deck_locker(6.4, 19.4, W3, .7, 1.2, .8)
        slab([(4.0, 24.4), (5.1, 24.4), (5.1, 25.4), (4.0, 25.4)], W3+.35, .06, "white"); rail([(4.0, 24.4), (4.0, 25.4), (5.1, 25.4), (5.1, 24.4)], W3+.35, .9)
        rail([(4.9, 28.6), (5.0, 32.6)], W3); cowl(5.8, 12.8, W3, .28, 1.3, pi)
    both(slits); rl(UPPER, W3, 7, 9)
def conning():
    """armoured conning tower: upright rolled wall, narrow rounded shoulder, a raised apron on the roof under the director"""
    P = shrink(CT, 0, 1.7, 3); o = lambda d: offset(P, -d); zr = CT_ROOF-.12
    rings([[(x, y, W3) for x, y in P]]+[[(x, y, z) for x, y in o(d)] for d, z in ((.02, zr-.42), (.05, zr-.2), (.14, zr-.07), (.3, zr), (1.1, zr+.06))], "grey", None, "grey"); band(P, W3, .2, .12)
    h = rnd(sym([(.9, 33.5), (1.75, 32.4), (2.9, 29.3), (3.0, 26.6), (1.6, 25.3)]), .35, 2); rings([[(x, y, z) for x, y in offset(h, -d)] for d, z in ((0, zr), (.0, CT_ROOF+.06), (.09, CT_ROOF+.17), (.22, CT_ROOF+.2))], "grey", None, "grey")
    def one(sg):
        # small armoured sight hoods under the shoulder
        for x, y, tx, ty in ((1.05, 35.1, -1, .12), (2.72, 34.1, -.75, .7), (3.5, 32.2, -.1, 1), (3.57, 30.2, 0, 1), (3.57, 27.9, 0, 1)):
            l = hypot(tx, ty); tx, ty = tx/l, ty/l; fr = ((x-.03*ty, y+.03*tx, zr-.62), (tx, ty, 0), (ty, -tx, 0)); wbox(fr, -.3, -.1, 0, .3, .12, .16, "grey", .03); wbox(fr, -.22, -.05, .1, .22, .04, .165, "dark")
        wbox(S(3.56, 31.9, W3+.95), -.95, 0, 0, .95, 1.0, .06, "steel"); [wbox(S(3.56, 31.9-.72+i*.48, W3+.95), -.2, .04, 0, .2, .96, .16, "grey", .05) for i in range(4)]
        ladder(S(3.57, 28.7, W3), 2.9, .4); door(S(3.57, 30.2, W3), .7, 1.55) if 0 else None; wbox(S(3.56, 29.55, W3+.25), -.33, 0, 0, .33, 1.65, .09, "grey", .04)
        hexa([(3.5, 27.0, W3), (4.0, 27.0, W3), (4.0, 27.5, W3), (3.5, 27.5, W3), (3.5, 27.0, W3+1.9), (3.62, 27.0, W3+1.9), (3.62, 27.5, W3+1.9), (3.5, 27.5, W3+1.9)], "grey")
        for x, y in ((1.7, 34.0), (2.5, 32.9), (2.95, 31.6)): lathe(x, y, zr, [(.25, 0), (.24, .3), (.16, .46), (.04, .5)], "grey", 8)
        spindle((.85, 31.2, CT_ROOF+.3), (.25, 1, .3), [(0, .12), (.05, .24), (.22, .26), (.26, .2)], "gunmetal", 8, "gunmetal", "lens"); lathe(.85, 31.1, CT_ROOF+.15, [(.1, 0), (.08, .2)], "gunmetal", 5)
        lathe(2.45, 29.4, CT_ROOF+.18, [(.24, 0), (.24, .2), (.15, .34), (.04, .38)], "grey", 8)
    both(one)
    lathe(0, 30.7, CT_ROOF+.18, [(.24, 0), (.1, .14), (.09, .7), (.2, .76), (.2, .95), (.06, 1.05)], "gunmetal", 7)
    fr = ((0, 24.8, W3), (1, 0, 0), (0, -1, 0)); door(fr, .8, 1.7); port((W(fr, 1.0, 1.5, 0), fr[1], fr[2]), .16)
    lathe(0, 27.6, CT_ROOF+.1, [(2.0, 0), (2.0, .12), (1.75, .2)], "grey", 24, None, "steel")
def tower():
    house(); shaft(); admiral(); wheelhouse(); platform(); foretop()
def house():
    p = sym(HOUSE); prism(p, W3, D4-.1, "grey"); band(p, W3, .16, .09); slab(offset(p, .04), D4, .13, "steel"); band(p, D4-1.35, .05, .04)
    def one(sg):
        # a small tub bulging from each front shoulder, low screens on the roof's edge
        c = arc(4.35, 21.2, .98, 88, -88, 10); q = lambda k, z: [(4.35+(x-4.35)*k, 21.2+(y-21.2)*k, z) for x, y in c[::-1]]
        rings([q(.55, D4-1.05), q(.93, D4-.88), q(1, D4-.7), q(1, D4)], "grey", None, None, False); B.add(q(1, D4), [tuple(range(len(c)))], "steel"); B.add(q(.55, D4-1.05), [tuple(range(len(c)))[::-1]], "grey")
        bulwark(c[::-1], D4-.03, .62, .06, "grey", 0); bulwark([(4.78, 12.4), (4.78, 20.2)], D4-.03, .62, .06, "grey", 1.6)
        for y in (18.9, 14.2): door(S(4.75, y, W3))
        port(S(4.75, 17.4, W3+1.9)); port(S(4.75, 20.4, W3+1.9)); lifering(S(4.75, 16.4, W3+1.3)); trunk(S(4.75, 21.7, W3+.15), 2.2); trunk(S(4.75, 13.2, W3+.15), 3.2, .06); trunk(S(4.75, 12.9, W3+.15), 3.2, .04); louver(S(4.75, 15.4, W3+2.3), 1.2, .8, 5); locker(S(4.75, 19.9, W3), .7, .7)
        fr = ((3.2, 23.0, W3), (-1, 0, 0), (0, 1, 0)); port((W(fr, -.1, 1.9, 0), fr[1], fr[2])); 
        # landing before the roof, hung on the front face
        slab([(1.5, 23.0), (3.3, 23.0), (3.3, 24.1), (1.5, 24.1)], D4-.75, .5, "steel", "grey", "grey", .05); rail([(1.55, 23.05), (1.55, 24.05), (3.25, 24.05), (3.25, 23.05)], D4-.75); ladder(((2.4, 24.1, W3), (-1, 0, 0), (0, 1, 0)), 2.6, .4)
        rail([(4.2, 22.9), (3.4, 22.9)], D4); rail([(1.4, 22.9), (0, 22.9)], D4); deck_locker(1.6, 21.9, D4, .9, .5, .7, .2)
    both(one); fr = ((0, 23.0, W3), (-1, 0, 0), (0, 1, 0)); door(fr)
SH = rnd(sym([(1.9, 20.4), (3.45, 19.2), (3.55, 13.0), (2.6, 11.9)]), .9, 3)
def shaft():
    prism(SH, D4, AB-.5, "grey"); band(SH, D4, .14, .08); band(SH, D4+1.2, .05, .04)
    def one(sg):
        door(S(3.52, 17.4, D4)); port(S(3.53, 15.6, D4+1.5)); trunk(S(3.52, 14.4, D4+.1), 1.7, .06); fr = along((3.45, 19.2), (1.9, 20.4), .5, D4+1.45); port(fr)
        beam((5.9, 18.6, AB-.55), (4.1, 17.9, D4+.03), .09, .09, "grey"); beam((5.2, 13.0, AB-.55), (3.55, 13.0, AB-1.8), .08, .12, "grey"); beam((5.2, 15.0, AB-.55), (3.55, 15.0, AB-1.8), .08, .12, "grey"); flagbags(4.35, 14.0)
        # railed landing slung under the after wing
        slab([(3.7, 11.6), (5.0, 11.6), (5.0, 13.2), (3.7, 13.2)], AB-1.35, .06, "steel") if 0 else None
        stair((4.25, 12.6, D4), (4.25, 15.2, AB), .55) if 0 else None
    both(one)
def admiral():
    """admiral's bridge: the front flush with the wheelhouse, canvas-screened shoulders sweeping out to round sight tubs, then square wings aft"""
    tub = arc(6.45, 17.6, 1.38, 78, -112, 11); d = [(1.2, 22.5), (3.75, 20.95), (6.3, 19.1)]+tub[1:]+[(5.35, 15.9), (5.6, 15.3), (5.6, 11.9), (4.9, 10.8), (3.0, 10.3)]; D = sym(d)
    slab(D, AB, .55, "steel", "grey", "grey", .04); band(D, AB-.57, .07, .05)
    n = len(tub)
    def one(sg):
        bulwark([d[2], d[1]], AB-.03, .92, .06, "canvas", 0); bulwark(d[2:2+n][::-1], AB-.03, .95, .07, "grey", 0); bulwark([(3.0, 10.3), (4.9, 10.8), (5.6, 11.9), (5.6, 15.3), (5.35, 15.9), tub[-1]], AB-.03, 1.3, .07, "grey", 1.2)
        beam((3.72, 20.99, AB-.55), (6.27, 19.14, AB-.55), .06, .06, "grey"); beam((3.72, 20.99, AB+.18), (6.27, 19.14, AB+.18), .05, .05, "grey")
        searchlamp(6.5, 17.6, AB, -1.0, .34); bin_lamp(5.6, 18.9, AB, -.8); bin_lamp(4.9, 14.4, AB, -pi/2); searchlamp(4.7, 12.4, AB, -pi/2, .4)
        for y in (16.1, 16.4): tube([(5.1, y, AB), (5.1, y, AB+.95), (4.95, y, AB+1.05)], .035, "brass", 5)
        tube([(5.72, 11.7, AB-1.2), (5.72, 11.7, AB+1.2)], .13, "grey", 7); wbox(S(5.6, 13.4, AB+.3), -.5, 0, 0, .5, .5, .05, "grey", .02)
        # light aerial outrigger frame off the shoulder
        for z in (0, .55): tube([(5.5, 19.9, AB+1.3+z*.2), (8.2, 21.2, AB+1.1+z)], .03, "grey", 4)
        for k in (.35, .65, 1): beam((5.5+2.7*k, 19.9+1.3*k, AB+1.3-.2*k), (5.5+2.7*k, 19.9+1.3*k, AB+1.41+.24*k), .04, .04, "grey", (0, 1, 0))
        port(S(3.1, 14.6, AB+1.5)); door(S(3.1, 13.4, AB))
    both(one)
def wheelhouse():
    """wheelhouse with separate deep-set windows, real openings with a room behind"""
    P = sym(NAV); z0, z1 = AB, AB+2.35; v0, v1 = .82, 1.5
    for i in range(len(P)):
        a, b = P[i], P[(i+1) % len(P)]; l = hypot(b[0]-a[0], b[1]-a[1]); front = (a[1]+b[1])/2 > 18; m = max(2, round(l/1.02)); w = l/m
        holes = [(w*(j+.5)-.19, v0, w*(j+.5)+.19, v1) for j in range(m) if a[1]+(b[1]-a[1])*(j+.5)/m > 18.2] if front else []
        holed(P, i, z0-.02, z1, holes, .22, None, "grey", front)
        for h in holes:
            fr = edge(P, i, 0, z0-.02)
            with node("Bridge_Glass", "glass"): B.add([W(fr, u, v, -.15) for u, v in ((h[0], h[1]), (h[2], h[1]), (h[2], h[3]), (h[0], h[3]))], [(0, 1, 2, 3)], "glass")
            wbox(fr, h[0]-.06, h[3]+.03, 0, h[2]+.06, h[3]+.09, .13, "grey"); wbox(fr, h[0]-.04, h[1]-.08, 0, h[2]+.04, h[1]-.03, .07, "grey")
    # stepped eaves over the windows and a flat roof
    for k, z in ((.1, 1.85), (.17, 2.1)): q = offset(P, k); rings([[(x, y, z0+z) for x, y in P], [(x, y, z0+z+.03) for x, y in q], [(x, y, z0+z+.09) for x, y in q], [(x, y, z0+z+.12) for x, y in P]], "grey")
    slab(offset(P, .08), z1+.12, .14, "steel")
    q = sorted([v for v in offset(P, -.26) if v[1] > 17.2 and v[0] >= 0], key=lambda v: -v[1]); q = sym(q+[(3.4, 17.2)]); B.add([(x, y, z0+.05) for x, y in q], [tuple(range(len(q)))], "dark"); B.add([(x, y, z1-.05) for x, y in q], [tuple(range(len(q)))[::-1]], "dark"); B.add([(-3.4, 17.2, z0), (3.4, 17.2, z0), (3.4, 17.2, z1), (-3.4, 17.2, z1)], [(3, 2, 1, 0)], "dark")
    lathe(0, 21.4, z0+.05, [(.2, 0), (.16, .95), (.24, 1.05), (.05, 1.35)], "brass", 7); box(-.25, 20.0, z0, .25, 20.35, z0+1.1, "gunmetal", .04)
    for s in (-1, 1): box(s*1.9-.6, 18.6, z0, s*1.9+.6, 19.4, z0+.95, "wood", .03)
    def one(sg): door(S(3.7, 17.45, AB), .65, 1.6); trunk(S(3.1, 15.6, AB+.1), 2.1)
    both(one)
FS = lambda k=1: oval(0, 16.0, 2.75*k, 3.6*k, 20, 3.0)
def platform():
    """searchlight and flak platform: one round lobe ahead and two long rounded lobes abreast, canvas to the screens' upper half"""
    z0 = AB+2.4; rings([[(x, y, z0) for x, y in FS(1.03)], [(x, y, z0+.2) for x, y in FS(1)], [(x, y, TB-.3) for x, y in FS(.97)]], "grey"); [band(FS(k), z, .06, .04) for k, z in ((.995, MB+1.1), (.985, MB+2.0))]
    c = arc(0, 23.0, 1.6, 90, -38, 9); L = c+[(1.65, 21.65), (2.1, 21.55), (3.7, 21.6), (4.8, 21.45), (5.65, 21.0), (6.25, 20.3), (6.5, 19.4), (6.45, 18.5), (6.1, 17.7), (5.5, 17.15), (4.7, 16.9), (3.6, 17.0), (2.7, 17.3)]
    slab(sym([p if p[0] > 1e-6 else (0, p[1]) for p in L]), MB, .36, "steel", "grey", "grey", .05)
    def one(sg):
        ln = L[:-1][::-1]; bulwark(ln, MB-.04, .5, .07, "grey", 1.1, cap=False); bulwark(ln, MB+.46, .5, .09, "canvas", 0); [beam((x, y, MB+.2), (x, y, MB+.9), .05, .05, "grey", (1, 0, 0)) for x, y in ()]
        for a, b in (((5.6, 19.9, MB-.36), (3.6, 18.6, MB-1.0)), ((5.6, 18.0, MB-.36), (3.6, 17.6, MB-1.0)), ((1.2, 23.2, MB-.36), (1.0, 22.2, MB-.95)), ((3.6, 21.2, MB-.36), (3.0, 20.6, MB-.75))): beam(a, b, .08, .1, "grey")
        box(3.35, 19.9, MB, 4.15, 20.6, MB+.72, "grey", .04); box(3.3, 18.9, MB, 3.9, 19.6, MB+.85, "grey", .04)
        for z in (.55, 2.0): port(S(2.74, 15.4, MB+z)); 
        port(S(2.74, 13.9, MB+1.3)); door(S(2.72, 16.5, MB), .7, 1.6); stair((3.2, 17.4, MB), (3.2, 15.0, TB-.4), .5) if 0 else ladder(along((2.72, 17.6), (2.3, 18.9), .5, MB), TB-MB-.5, .42, False)
        # instrument boxes and sights at the lobe's edge
        for y in (21.4, 21.0): wbox(((1.9, 21.62, MB-1.0+(21.4-y)*1.5), (-1, 0, 0), (0, 1, 0)), -.2, 0, 0, .2, .3, .4, "slate", .03) if 0 else None
    both(one)
    # sloping casing from the searchlight lobe up to the shaft's face
    B.add([(-1.75, 19.0, MB), (1.75, 19.0, MB), (.55, 22.2, MB), (-.55, 22.2, MB), (-1.25, 19.2, TB-.75), (1.25, 19.2, TB-.75), (.42, 22.1, MB+.42), (-.42, 22.1, MB+.42)], [(1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], "grey"); beam((0, 19.3, TB-.72), (0, 22.0, MB+.44), .1, .08, "grey")
    searchlamp(0, 23.05, MB, 0, .74)
    # the after face: casing, ladder up the back, pipes, landing
    box(-1.7, 11.2, AB, 1.7, 12.9, MB+1.6, "grey", .08); ladder(((-.9, 11.2, AB), (1, 0, 0), (0, -1, 0)), 4.6, .44, True, True); ladder(((1.0, 12.5, MB+1.6), (1, 0, 0), (0, -1, 0)), 1.6, .4, False); [tube([(x, 11.1, AB+.1), (x, 11.1, MB+1.5)], .07, "grey", 5) for x in (.7, .95)]; band(sym([(1.7, 12.9), (1.7, 11.2)]), MB-.2, .06, .04)
    rail([(1.65, 12.6), (1.65, 11.25), (-1.65, 11.25), (-1.65, 12.6)], MB+1.6)
def foretop():
    P = sym(TOP); slab(P, TB, .36, "teak", "grey", "grey", .03); band(P, TB-.36, .08, .05); bulwark(P, TB-.03, 1.17, .08, "grey", 1.25, True, True, .06)
    m = 20; O = []; sh = FS(.97)
    for i in range(m):
        x, y = sh[i]; dx, dy = x, y-16.0; best = None
        for j in range(len(P)):
            a, b = P[j], P[(j+1) % len(P)]; ex, ey = b[0]-a[0], b[1]-a[1]; det = dx*(-ey)+ex*dy
            if abs(det) < 1e-9: continue
            s = (a[0]*(-ey)+ex*(a[1]-16.0))/det; u = (dx*(a[1]-16.0)-dy*a[0])/det
            if s > 0 and -.001 <= u <= 1.001: best = min(best or 9e9, s)
        O.append((dx*(1+(best-1)*.45), 16.0+dy*(1+(best-1)*.45)))
    rings([[(x, y, TB-.95) for x, y in sh], [(x, y, TB-.34) for x, y in O]], "grey"); gussets(sh, TB-.34, 1.6, .9, 1.9)
    def one(sg):
        # paired draught channels low along the straight sides, on brackets
        for z in (TB-.42, TB+.08): beam((5.22, 16.4, z), (5.24, 11.9, z), .3, .24, "slate", (0, 0, 1), True); wbox(S(5.38, 14.15, z), -2.2, -.05, 0, 2.2, .06, .01, "dark")
        for y in (12.5, 13.6, 14.7, 15.8): beam((5.06, y, TB-.58), (5.06, y, TB+.55), .05, .14, "grey", (1, 0, 0))
        door(S(2.585, 15.0, TB), .7, 1.6); port(S(2.6, 13.8, TB+1.5)); port(along((2.55, 16.4), (1.6, 18.7), .5, TB+1.5)); lifering(along((2.55, 16.4), (1.6, 18.7), .75, TB+1.1)) if 0 else None
        bin_lamp(3.6, 17.2, TB, -.9); bin_lamp(4.3, 14.8, TB, -pi/2); bin_lamp(1.0, 20.5, TB, -.3); deck_locker(3.7, 12.5, TB, .9, .6, .85); searchlamp(4.4, 13.3, TB, -pi/2, .25); rail([(2.9, 15.7), (3.4, 15.7), (3.4, 14.4), (2.9, 14.4)], TB, .9)
        for x, y in ((1.35, 17.9), (1.75, 13.0)): spindle((x, y, 31.0), (.3, 1 if y > 15 else -1, .15), [(0, .12), (.05, .25), (.3, .27), (.34, .2)], "gunmetal", 8, "gunmetal", "lens"); lathe(x, y, 30.65, [(.1, 0), (.08, .25)], "gunmetal", 5)
        beam((.3, 21.4, TB+1.12), (.02, 25.6, TB+1.75), .05, .06, "grey"); beam((.3, 24.5, MB+.9), (.02, 25.6, TB-1.3), .05, .06, "grey")
        a, b = (1.1, 25.3), (3.0, 24.2)                                    # small spreader frame on the whisker aerial
        for z in (26.0, 26.7): tube([(a[0], a[1], z-.1), (b[0], b[1], z-.35)], .025, "grey", 4)
        for k in (0, .33, .66, 1): x, y = a[0]+(b[0]-a[0])*k, a[1]+(b[1]-a[1])*k; beam((x, y, 25.9-.25*k), (x, y, 26.6-.25*k), .035, .035, "grey", (0, 1, 0))
        beam((1.0, 24.2, MB+.7), (a[0], a[1], 25.9), .04, .04, "grey")
    both(one)
    H = rnd(sym(FTH), .4, 3); rings([[(x, y, z) for x, y in offset(H, -d)] for d, z in ((0, TB), (.03, 30.3), (.09, 30.52), (.24, 30.62))], "grey", None, "grey"); band(H, TB, .13, .07)
    fr = ((0, 19.7, TB+1.75), (-1, 0, 0), (0, 1, 0)); wbox(fr, -.42, -.12, -.1, .42, .12, .1, "grey", .03); wbox(fr, -.34, -.05, .05, .34, .05, .105, "dark")
    lathe(0, 16.4, 30.6, [(1.7, 0), (1.7, .14), (1.5, .22)], "grey", 20, None, "steel"); ladder(((-.8, 11.9, TB), (1, 0, 0), (0, -1, 0)), 2.4, .4)
def build(): level2(); level3(); conning(); tower()
