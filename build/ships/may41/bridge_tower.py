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
HOUSE = [(2.5, 22.6), (3.35, 22.15), (4.3, 20.8), (4.75, 19.1), (4.75, 12.3), (4.1, 11.3)]
NAV = [(1.3, 20.9), (3.36, 20.65), (3.42, 15.9), (2.6, 15.2)]
TOP = [(.7, 21.45), (1.2, 21.1), (1.45, 20.5), (1.8, 19.85), (2.4, 19.15), (4.55, 16.95), (4.95, 16.3), (5.0, 12.4), (4.55, 11.5), (3.6, 11.1)]
FTH = [(.55, 19.7), (1.6, 18.7), (2.55, 16.4), (2.6, 13.4), (2.35, 13.7), (1.6, 13.3)]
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
        rail([(7.05, 18.5), (6.98, 25.0), (6.52, 28.5)], W3, 1.05); bulwark([(6.65, 11.4), (6.88, 14.5)], W3-.12, .98, .06, "canvas", 1.7); bulwark([(5.1, 18.5), (7.12, 18.5)], W3, .9, .06, "canvas", 0)
        for y in (): beam((7.18-(.08 if y < 25 else .32), y, W3-.7), (7.18-(.08 if y < 25 else .32), y, W3+.95), .12, .12, "grey", (1, 0, 0))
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
        for x, y in ((5.35, 32.1),):
            with at(x, y, W3, -.12): box(-.32, -.5, .05, .32, .5, .32, "grey", .04); [spindle((u, v, .3), (0, -.3, 1), [(0, .13), (.42, .13)], "gunmetal", 7, None, "dark") for u in (-.15, .15) for v in (-.2, .2)]
        box(5.7, 27.75, W3, 6.4, 28.5, W3+.95, "grey", .05); deck_locker(6.4, 19.4, W3, .7, 1.2, .8)
        deck_locker(2.2, 24.35, W3, .9, .6, .5)
        cowl(5.8, 12.8, W3, .28, 1.3, pi)
    both(slits); rl(UPPER, W3, 7, 9)
def conning():
    """armoured conning tower: upright rolled wall, narrow rounded shoulder, a raised apron on the roof under the director"""
    P = shrink(CT, 0, 1.7, 3); zr = CT_ROOF-.42
    rings([[(x, y, W3) for x, y in P], [(x, y, zr-.05) for x, y in P], [(x, y, zr) for x, y in offset(P, -.05)]], "grey", None, "steel"); band(P, W3, .2, .12)
    h = shrink([(.75, 33.9), (1.55, 32.6), (2.75, 29.0), (2.85, 26.6), (1.5, 25.35)], 0, .5, 2); o = lambda d: offset(h, d)
    rings([[(x, y, zr-.01) for x, y in o(.42)], [(x, y, CT_ROOF) for x, y in o(0)]], "grey"); B.add([(x, y, CT_ROOF) for x, y in h], [tuple(range(len(h)))], "steel")
    def one(sg):
        # small armoured sight hoods under the shoulder
        for x, y, tx, ty in ((1.05, 35.1, -1, .12), (2.72, 34.1, -.75, .7), (3.5, 32.2, -.1, 1), (3.57, 30.2, 0, 1), (3.57, 27.9, 0, 1)):
            l = hypot(tx, ty); tx, ty = tx/l, ty/l; fr = ((x-.03*ty, y+.03*tx, zr-.62), (tx, ty, 0), (ty, -tx, 0)); wbox(fr, -.3, -.1, 0, .3, .12, .16, "grey", .03); wbox(fr, -.22, -.05, .1, .22, .04, .165, "dark")
        wbox(S(3.56, 31.9, W3+.95), -.95, 0, 0, .95, 1.0, .06, "steel"); [wbox(S(3.56, 31.9-.72+i*.48, W3+.95), -.2, .04, 0, .2, .96, .16, "grey", .05) for i in range(4)]
        ladder(S(3.57, 28.7, W3), 2.9, .4); door(S(3.57, 30.2, W3), .7, 1.55) if 0 else None; wbox(S(3.56, 29.55, W3+.25), -.33, 0, 0, .33, 1.65, .09, "grey", .04)
        hexa([(3.5, 27.0, W3), (4.0, 27.0, W3), (4.0, 27.5, W3), (3.5, 27.5, W3), (3.5, 27.0, W3+1.9), (3.62, 27.0, W3+1.9), (3.62, 27.5, W3+1.9), (3.5, 27.5, W3+1.9)], "grey")
        for x, y in ((1.55, 34.35), (2.45, 33.2), (3.05, 31.6), (3.2, 29.9)): box(x-.17, y-.17, zr, x+.17, y+.17, zr+.36, "grey", .04); box(x-.21, y-.24, zr+.3, x+.21, y+.24, zr+.4, "grey", .03); wbox(((x, y+.17, zr+.2), (-1, 0, 0), (0, 1, 0)), -.1, -.07, 0, .1, .07, .02, "dark")
        spindle((.85, 31.2, CT_ROOF+.3), (.25, 1, .3), [(0, .12), (.05, .24), (.22, .26), (.26, .2)], "gunmetal", 8, "gunmetal", "lens"); lathe(.85, 31.1, CT_ROOF-.02, [(.12, 0), (.08, .37)], "gunmetal", 5)
        lathe(2.45, 29.4, CT_ROOF, [(.24, 0), (.24, .2), (.15, .34), (.04, .38)], "grey", 8)
    both(one)
    def bin_(sg):
        # the lookout's open box off her after quarter, on its post, and the screen from it to the house
        q = [(3.25, 27.7), (4.55, 27.3), (4.7, 25.9), (3.6, 25.4)]; prism(q[::-1], CT_ROOF-1.75, CT_ROOF-1.6, "grey", "steel", "grey"); bulwark([(3.25, 27.7), (4.55, 27.3), (4.7, 25.9), (3.6, 25.4)][::-1], CT_ROOF-1.65, 1.55, .06, "grey", 0); tube([(4.1, 26.6, W3), (4.1, 26.6, CT_ROOF-1.7)], .16, "grey", 8)
        bulwark([(3.3, 22.3), (3.6, 25.4)], CT_ROOF-1.2, 1.3, .06, "grey", 0)
    both(bin_)
    lathe(0, 30.7, CT_ROOF+.0, [(.24, 0), (.1, .14), (.09, .7), (.2, .76), (.2, .95), (.06, 1.05)], "gunmetal", 7)
    fr = ((0, 24.8, W3), (1, 0, 0), (0, -1, 0)); door(fr, .8, 1.7); port((W(fr, 1.0, 1.5, 0), fr[1], fr[2]), .16)
    lathe(0, 27.6, CT_ROOF-.02, [(2.05, 0), (2.05, .28), (1.75, .33)], "grey", 24, None, "steel")
def tower():
    house(); shaft(); gallery(); wheelhouse(); platform(); foretop(); outriggers()
    if SISTER: radar_stack()
def house():
    p = sym(HOUSE); prism(p, W3, D4-.1, "grey"); band(p, W3, .16, .09); slab(offset(p, .04), D4, .13, "steel"); band(p, D4-1.35, .05, .04)
    def one(sg):
        bulwark([(4.78, 12.4), (4.78, 19.1), (4.32, 20.85), (3.37, 22.2), (2.5, 22.45), (0, 22.45)], D4-.75, .8, .09, "grey", 0); rail([(4.7, 12.5), (4.7, 19.05), (4.25, 20.75), (3.3, 22.08), (2.45, 22.5), (0, 22.5)], D4+.03, 1.0)
        for y in (18.9, 14.2): door(S(4.75, y, W3))
        port(S(4.75, 17.4, W3+1.9)); lifering(S(4.75, 16.4, W3+1.3)); trunk(S(4.75, 13.2, W3+.15), 3.2, .06); trunk(S(4.75, 12.9, W3+.15), 3.2, .04); louver(S(4.75, 15.4, W3+2.3), 1.2, .8, 5); locker(S(4.75, 18.0, W3), .7, .7)
        fr = ((1.5, 22.6, W3), (-1, 0, 0), (0, 1, 0)); port((W(fr, 0, 1.9, 0), fr[1], fr[2])); port(along((4.3, 20.8), (3.35, 22.15), .5, W3+1.9)); 
        deck_locker(4.1, 17.6, D4, .6, 1.0, .75); trunk(along((3.35, 22.15), (2.5, 22.6), .5, W3+.1), 2.2)
        with at(2.5, 23.7, W3): hexa([(-.35, -.3, 0), (.35, -.3, 0), (.35, .3, 0), (-.35, .3, 0), (-.35, -.3, .95), (.35, -.3, .95), (.35, .3, .65), (-.35, .3, .65)], "grey")
    both(one); fr = ((0, 22.6, W3), (-1, 0, 0), (0, 1, 0)); door(fr)
SH = ccw([(2.45*cos(a), 17.2+2.45*sin(a)) for a in [pi*i/18 for i in range(19)]]+[(-2.45, 14.5), (-1.9, 13.7), (1.9, 13.7), (2.45, 14.5)])
def lip(line, z, out=.34, h=.3, mat="canvas", close=False):
    """a wind deflector: a strip leaning out from the head of a screen"""
    n = len(line); N = []
    for i in range(n):
        a, b = line[(i-1) % n if close else max(0, i-1)], line[(i+1) % n if close else min(n-1, i+1)]; l = hypot(b[0]-a[0], b[1]-a[1]) or 1; N.append(((b[1]-a[1])/l, -(b[0]-a[0])/l))
    v = [(x, y, z) for x, y in line]+[(x+p*out, y+q*out, z+h) for (x, y), (p, q) in zip(line, N)]; w = [(x-p*.05, y-q*.05, c+.02) for (x, y, c), (p, q) in zip(v, N+N)]; k = n if close else n-1
    f = [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(k)]; B.add(v+w, f+[tuple(2*n+j for j in q[::-1]) for q in f], mat); e = [v[n+i] for i in range(n)]; tube(e+[e[0]] if close else e, .045, mat, 4, False)
    for i in range(k):
        a, b = v[i], v[(i+1) % n]; m = max(1, round(math.dist(a, b)/1.1))
        for j in range(m): t = (j+.5)/m; p = tuple(a[c]+(b[c]-a[c])*t for c in range(3)); q = tuple(v[n+i][c]+(v[n+(i+1) % n][c]-v[n+i][c])*t for c in range(3)); beam((p[0], p[1], p[2]-.02), (q[0], q[1], q[2]-.03), .04, .05, mat)
def shaft():
    """the tower itself: one round-fronted trunk from the house's roof to the foretop"""
    prism(SH, D4, TB-.3, "grey"); band(SH, D4, .14, .08); [band(SH, z, .05, .035) for z in (D4+1.25, 25.0, 27.6)]
    c = lambda a, z, r=2.45: ((r*sin(a), 17.2+r*cos(a), z), (-cos(a), sin(a), 0), (sin(a), cos(a), 0))
    def one(sg):
        for a in (.5, 1.25): port(c(a, D4+1.55), .2)
        door(S(2.45, 15.6, D4)); port(S(2.45, 14.9, 27.7), .2); port(c(1.1, 28.1), .18); door(S(2.45, 16.2, MB), .7, 1.6); trunk(S(2.45, 14.75, 25.0), 3.4, .05); locker(c(.95, D4), .7, .6)
        wbox(c(1.35, 28.45), -.16, 0, 0, .16, .24, .2, "grey", .03); [beam((3.3, y, D4+1.7), (2.45, y, D4+.6), .06, .09, "grey") for y in (14.9, 16.5)]; slab([(2.6, 14.7), (3.6, 14.7), (3.6, 16.7), (2.6, 16.7)], D4+1.78, .08, "steel"); rail([(3.55, 16.65), (3.55, 14.75)], D4+1.78, .9)
    both(one); fr = ((0, 13.7, 0), (1, 0, 0), (0, -1, 0)); ladder(((-.5, 13.7, 24.5), (1, 0, 0), (0, -1, 0)), 4.3, .42, True)
TUB = (5.2, 16.75, 1.58)
def gallery():
    """the walk round her wheelhouse: open and railed ahead, a round flak tub on each side, screened aft"""
    x, y, r = TUB; t = arc(x, y, r-.06, 48, -122, 11); g = [(2.0, 20.75), (5.0, 20.95), (5.75, 20.2), (6.05, 18.1)]+t+[(4.1, 13.0), (3.7, 11.2), (2.9, 10.55)]
    slab(sym(g), AB, .24, "steel", "grey", "grey", .04); w = arc(x, y, r, 150, -150, 22)
    def one(sg):
        c = circ(x, y, r-.05, 24); prism(c, AB-.36, AB-.03, "grey", None, "grey"); bulwark(w[::-1], AB-.36, 1.06, .06, "grey", 0, cap=False); lip(w[::-1], AB+.68, .24, .2)
        rail([(3.45, 20.88), (4.97, 20.9), (5.7, 20.17), (5.98, 18.15)], AB, 1.0); bulwark([(2.9, 10.6), (3.72, 11.25), (4.06, 13.0), (4.2, 15.5)], AB-.05, 1.65, .06, "grey", 1.2)
        for a, b in (((5.4, 19.6, AB-.24), (2.55, 18.0, AB-1.6)), ((6.1, 17.4, AB-.36), (2.45, 17.0, 20.2)), ((5.6, 15.7, AB-.36), (2.45, 15.4, 20.2)), ((3.5, 11.6, AB-.3), (2.0, 13.8, AB-1.4))): beam(a, b, .1, .14, "grey")
        # the round post that carries the platform over it, its head opening out into a cone
        lathe(4.35, 20.3, AB, [(.38, 0), (.38, .08), (.29, .13), (.29, 2.1), (.33, 2.4), (.46, MB-.4-AB)], "grey", 14)
        searchlamp(5.2, 19.7, AB, -1.0, .34); deck_locker(3.2, 12.2, AB, .6, .9, .8); stair((3.0, 11.6, D4), (3.0, 14.0, AB), .6) if 0 else ladder(((3.3, 10.75, D4), (1, 0, 0), (0, -1, 0)), 2.1, .42, False)
    both(one)
def wheelhouse():
    """her windowed bridge: a square-fronted box carried forward of the tower on struts, tall separate windows, a railed roof"""
    P = sym(NAV); z0, z1 = 21.85, 24.36; v0, v1 = 1.3, 2.13
    for i in range(len(P)):
        a, b = P[i], P[(i+1) % len(P)]; l = hypot(b[0]-a[0], b[1]-a[1]); front = (a[1]+b[1])/2 > 20; flank = abs(a[0]-b[0]) < .1 and l > 3; m = max(2, round(l/.89)) if front else 1; w = l/m
        us = [w*(j+.5) for j in range(m)] if front else [abs(a[1]-y) for y in (19.1, 18.35, 17.6)] if flank else []
        holes = [(u-.23, v0, u+.23, v1) for u in sorted(us)]
        holed(P, i, z0, z1, holes, .1, None, "grey", bool(holes))
        for h in holes:
            fr = edge(P, i, 0, z0)
            with node("Bridge_Glass", "glass"): B.add([W(fr, u, v, -.07) for u, v in ((h[0], h[1]), (h[2], h[1]), (h[2], h[3]), (h[0], h[3]))], [(0, 1, 2, 3)], "glass")
            wbox(fr, h[0]-.05, h[3], 0, h[2]+.05, h[3]+.05, .06, "grey"); wbox(fr, h[0]-.05, h[1]-.05, 0, h[2]+.05, h[1], .06, "grey"); [wbox(fr, u-.03, h[1], 0, u+.03, h[3], .045, "grey") for u in (h[0]-.03, h[2]+.03)]
    B.add([(x, y, z0) for x, y in P], [tuple(range(len(P)))[::-1]], "grey"); band(P, z0, .1, .05); band(P, z0+1.3, .04, .03); band(P, z1-.14, .05, .04); slab(offset(P, .12), z1+.1, .13, "steel", "grey", "grey", .04)
    q = [v for v in offset(P, -.24) if v[1] > 17]; q = sym(sorted([v for v in q if v[0] > 0], key=lambda v: -v[1])+[(3.16, 16.9)]); B.add([(x, y, z0+.45) for x, y in q], [tuple(range(len(q)))], "dark"); B.add([(x, y, z1-.05) for x, y in q], [tuple(range(len(q)))[::-1]], "dark"); B.add([(-3.16, 16.9, z0), (3.16, 16.9, z0), (3.16, 16.9, z1), (-3.16, 16.9, z1)], [(3, 2, 1, 0)], "dark")
    # the deckhouse abaft the tower
    A = [(2.05, 13.9), (2.05, 11.5)]; prism(sym(A), AB, z1-.05, "grey"); slab(offset(sym(A), .12), z1+.04, .1, "steel"); band(sym(A), AB, .12, .07)
    def one(sg):
        for y, x in ((20.05, 3.0),): tube([(x, y, z0), (x+.5, y+.15, D4)], .13, "grey", 8); lathe(x+.5, y+.15, D4, [(.2, 0), (.2, .06), (.1, .1)], "grey", 8)
        beam((3.15, 20.45, z0-.05), (2.2, 18.9, z0-.05), .08, .1, "grey"); beam((1.2, 20.75, z0-.05), (1.0, 19.8, z0-.05), .08, .1, "grey")
        r = [(0, 20.88), (1.29, 20.88), (3.32, 20.62), (3.38, 15.95)]; rail(r, z1+.1, 1.05); rail([(2.05, 13.7), (2.05, 11.5), (0, 11.5)], z1+.04, 1.0)
        door(S(3.42, 16.45, z0-.3), .65, 1.6); wbox(S(3.42, 17.05, z0+1.6), -.12, 0, 0, .12, .24, .12, "brass", .02); wbox(S(3.42, 20.35, z0+1.55), -.13, 0, 0, .13, .27, .12, "brass", .02); lathe(3.1, 20.4, z1+.1, [(.1, 0), (.1, .22), (.03, .28)], "brass", 6)
        port(S(2.05, 12.7, AB+1.9), .17); door(S(2.05, 12.0, AB), .6, 1.5) if 0 else None; trunk(S(3.42, 16.05, z0), 2.5, .045)
        # cable trays and the signal bins hung under the platform's front edge
        for k in range(4): beam((1.7+.28*k, 21.3, z1+.15), (1.7+.28*k, 21.35, MB-.4), .05, .07, "grey", (0, 1, 0))
        beam((1.55, 21.32, z1+.2), (2.75, 21.32, z1+.2), .06, .12, "grey"); beam((1.55, 21.32, z1+.2), (1.55, 20.6, z1+.12), .06, .08, "grey"); beam((2.75, 21.32, z1+.2), (2.75, 20.45, z1+.12), .06, .08, "grey")
    both(one)
MID = [(3.05, 22.95), (4.35, 21.3), (4.8, 19.2), (4.8, 16.9), (3.5, 16.35), (2.6, 16.3)]
def platform():
    """the platform over it: open and railed ahead, high solid screens abreast, the lookouts' house with its sloping roof"""
    L = sym(MID); slab(offset(L, -.075), MB, .4, "steel", "grey", "grey", .04); band(L, MB-.4, .06, .04); zt = 26.92
    def one(sg):
        ln = (MID[:5] if sg < 0 else [(3.9, 21.85)]+MID[1:5])[::-1]; rail([(3.0, 22.92), (3.85, 21.85)], MB, 1.02) if sg > 0 else None; bulwark(ln, MB-.38, zt-MB+.38, .07, "grey", 1.3, cap=True)
        # its front rail leans out over the edge
        for z in (.36, .68, 1.02): tube([(0, 22.95+z*.12, MB+z), (3.05, 22.95+z*.12, MB+z)], .022, "grey", 3, False)
        for x in (0, 1.05, 2.1, 3.02): tube([(x, 22.92, MB), (x, 22.95+.13, MB+1.03)], .028, "grey", 4)
        V = [(1.5, 21.95), (2.5, 18.9)]; a, b = V; lo = 27.05; rl_ = (1.0, 18.9, 28.3)
        B.add([(*a, MB), (*b, MB), (*b, lo+.12), (*a, lo)], [(0, 1, 2, 3)[::-1]], "grey"); B.add([(*a, lo), (*b, lo+.12), rl_], [(0, 1, 2)[::-1]], "steel"); B.add([(*b, lo+.12), (*b, MB), (1.0, 18.9, MB), rl_], [(0, 1, 2, 3)[::-1]], "grey")
        B.add([(0, 21.95, MB), (1.5, 21.95, MB), (1.5, 21.95, lo), (0, 21.95, lo)], [(0, 1, 2, 3)[::-1]], "grey"); B.add([(0, 21.95, lo), (1.5, 21.95, lo), rl_, (0, 18.9, 28.3)], [(0, 1, 2, 3)], "steel")
        tube([(1.0, 18.95, 28.3), (1.55, 22.0, lo+.02), (2.55, 18.9, lo+.14)], .035, "grey", 4, False); tube([(0, 22.0, lo+.02), (1.55, 22.0, lo+.02)], .035, "grey", 4, False)
        fr = ((.75, 21.95, MB), (-1, 0, 0), (0, 1, 0)); wbox(fr, -.4, .78, 0, .4, 1.12, .05, "grey"); wbox(fr, -.33, .83, .02, .33, 1.07, .055, "dark"); door(along(b, a, .45, MB), .6, 1.25)
        searchlamp(3.35, 19.9, MB, -1.2, .42); bin_lamp(2.3, 22.3, MB, -.4); deck_locker(3.5, 17.4, MB, .6, 1.0, .8)
        for p, q in (((3.9, 20.4, MB-.4), (2.3, 18.6, MB-1.7)), ((4.6, 17.3, MB-.4), (2.45, 17.0, MB-1.7)), ((2.2, 22.5, MB-.4), (1.7, 19.2, MB-1.3))): beam(p, q, .09, .14, "grey")
    both(one)
def foretop():
    """the foretop: a deep plated screen, higher ahead than aft, with its wind deflector; the ring house and the director's seat"""
    P = sym(TOP); slab(offset(P, -.075), TB, .32, "teak", "grey", "grey", .03); band(P, TB-.3, .06, .04); zt = 31.4; hi, lo_ = 1.16, .9
    F = TOP[:7]; A = TOP[7:]                                              # its fore part, and the lower run aft
    def one(sg):
        f = [(0, TOP[0][1])]+F[:5]; st = [(2.4, 19.15), (3.05, 18.48)]; a = [(3.05, 18.48)]+TOP[5:]+[(0, 11.1)]
        bulwark(f[::-1], TB-.32, hi+.32, .07, "grey", 1.2, cap=False); screen(st[::-1], TB-.32, [TB+lo_, TB+hi]); bulwark(a[::-1], TB-.32, lo_+.32, .07, "grey", 1.2, cap=False)
        lip(f[::-1], TB+hi); lip(a[::-1], TB+lo_); n = (.707, .707); q = [(x, y, z) for (x, y), z in zip(st, (TB+hi, TB+lo_))]; q2 = [(x+.24, y+.24, z+.3) for x, y, z in q]; B.add(q+q2, [(0, 1, 3, 2), (2, 3, 1, 0)], "canvas"); tube(q2, .045, "canvas", 4, False)
        for a_, b_ in (((3.6, 17.5, TB-.3), (2.55, 17.5, TB-.95)), ((4.2, 15.9, TB-.3), (2.6, 15.9, TB-.95))): beam(a_, b_, .07, .1, "grey")
        # the sloped casing under its after end
        B.add([(2.44, 15.6, TB-.3), (4.85, 14.9, TB-.3), (4.8, 12.4, TB-.3), (4.4, 11.65, TB-.3), (3.5, 11.3, TB-.3), (0, 11.3, TB-.3), (2.44, 14.5, TB-1.25), (1.9, 13.72, TB-1.25), (0, 13.72, TB-1.25)], [q for f in [(0, 1, 6), (1, 2, 6), (2, 3, 6), (3, 7, 6), (3, 4, 7), (4, 5, 8, 7)] for q in (f, f[::-1])], "grey")
        door(S(2.585, 15.0, TB), .7, 1.6); port(S(2.6, 14.3, TB+1.5)); port(along((2.55, 16.4), (1.6, 18.7), .5, TB+1.5))
        bin_lamp(3.6, 17.2, TB, -.9); bin_lamp(4.3, 14.8, TB, -pi/2); bin_lamp(1.0, 20.5, TB, -.3); deck_locker(3.7, 12.5, TB, .9, .6, .85); searchlamp(4.4, 13.3, TB, -pi/2, .25)
        for x, y in ((1.5, 18.2), (2.0, 14.1)): spindle((x, y, zt+.36), (.3, 1 if y > 15 else -1, .15), [(0, .12), (.05, .25), (.3, .27), (.34, .2)], "gunmetal", 8, "gunmetal", "lens"); lathe(x, y, zt-.02, [(.1, 0), (.08, .28)], "gunmetal", 5)
        lathe(3.3, 11.9, TB, [(.12, 0), (.12, .8), (.34, .9), (.36, 1.5), (.1, 1.62)], "grey", 10)
    both(one); searchlamp(0, 20.6, TB, 0, .74)
    H = rnd(sym(FTH), .4, 3); rings([[(x, y, z) for x, y in offset(H, -d)] for d, z in ((0, TB), (0, zt-.06), (.06, zt))], "grey", None, "steel"); band(H, TB, .13, .07); band(H, zt-.2, .05, .035)
    for a in (-1, 1): fr = along((2.55, 16.4), (1.6, 18.7), .5, TB+2.05)
    for x in (-.55, .55): fr = ((x, 19.72, TB+2.0), (-1, 0, 0), (0, 1, 0)); wbox(fr, -.34, -.06, -.1, .34, .1, .07, "grey", .03)
    lathe(0, 16.4, zt-.02, [(1.75, 0), (1.75, .3), (1.55, .36)], "grey", 22, None, "steel"); ladder(((-.8, 13.3, TB), (1, 0, 0), (0, -1, 0)), 2.5, .4)
def outriggers():
    """her aerial spreaders: a boom on each side under the platform, and one ahead of the foretop, with the wires between them"""
    tip = (0, 24.3, 30.5)
    def one(sg):
        for z, d in ((MB-.08, 0), (MB-.42, .12)): tube([(3.3+d, 21.95, z), (8.9, 21.75, z-.06*(d == 0))], .055, "grey", 6)
        for k in (.35, .68, 1): x = 3.5+5.4*k; beam((x, 21.9-.15*k, MB-.1), (x, 21.9-.15*k, MB-.45), .035, .035, "grey", (0, 1, 0))
        t = (8.9, 21.75, MB-.2); tube([tip, (1.15, 21.15, TB+.55)], .07, "grey", 6); lathe(8.92, 21.75, MB-.55, [(.05, 0), (.07, .1), (.07, .5), (.04, .6)], "gunmetal", 6)
        wire([tip, t], .014); wire([t, (4.6, 16.95, TB-.3)], .014); wire([t, (3.6, 20.4, 21.7)], .014); wire([t, (2.4, 19.2, TB-.3)], .014); wire([(6.9, 21.8, MB-.4), (4.4, 23.0, W3+1.2)], .014); wire([(7.2, 21.8, MB-.4), (4.6, 22.8, W3+1.2)], .014)
    both(one); wire([tip, (.4, 18.0, 31.4)], .014); spindle((0, 24.25, 30.5), (0, 1, 0), [(0, .1), (.2, .1)], "gunmetal", 6, None, "gunmetal")
def cage(x0, x1, z0, z1, y, n, m, d=.0, mat="gunmetal", r=.03):
    """a radar mattress: an open frame of rods, a second one behind it by d"""
    for yy in ((y, y-d) if d else (y,)):
        tube([(x0, yy, z0), (x1, yy, z0), (x1, yy, z1), (x0, yy, z1), (x0, yy, z0)], r*1.35, mat, 4, False)
        for i in range(1, n): x = x0+(x1-x0)*i/n; tube([(x, yy, z0), (x, yy, z1)], r*.7, mat, 3, False)
        for i in range(1, m): z = z0+(z1-z0)*i/m; tube([(x0, yy, z), (x1, yy, z)], r*.8, mat, 3, False)
    if d: [tube([(x, y, z), (x, y-d, z)], r, mat, 3, False) for x in (x0, (x0+x1)/2, x1) for z in (z0, (z0+z1)/2, z1)]
def radar_stack():
    """what the Tirpitz carried over her foretop's director by 1944: the radar's tall cabin, its two mattresses, the round lookout on top"""
    Z = 34.1; Y = 16.1
    with node("Radar_Cabin", "bridge"):
        q = shrink([(.75, Y+1.3), (1.12, Y+.9), (1.12, Y-.85), (.75, Y-1.2)], 0, .35, 3); rings([[(x, y, z) for x, y in offset(q, -d)] for d, z in ((0, Z-.1), (0, 36.95), (.12, 37.05))], "grey", None, "steel"); [band(q, z, .05, .035) for z in (Z+.05, 35.4, 36.8)]
        lathe(0, Y, 37.0, [(.76, 0), (.76, .3), (.8, .33), (.8, .92), (.7, 1.03)], "grey", 18, None, "grey")
        for i in range(10): a = 2*pi*i/10+.31; fr = ((.8*sin(a), Y+.8*cos(a), 37.63), (-cos(a), sin(a), 0), (sin(a), cos(a), 0)); wbox(fr, -.17, -.17, -.05, .17, .17, .03, "grey", .02); wbox(fr, -.13, -.13, 0, .13, .13, .04, "dark")
        cage(-2.45, 2.45, 34.5, 36.75, Y+2.1, 9, 4, .5); cage(-2.3, 2.3, 32.35, 34.3, Y+2.45, 12, 1, .22)
        for x in (-1.0, 1.0):
            for z in (34.9, 36.4): beam((x*.6, Y+1.2, z), (x*.6, Y+1.7, z), .1, .1, "grey")
            for z in (32.7, 34.0): beam((x, Y+1.9, z), (x, Y+2.45, z), .1, .1, "grey")
        [beam((x, Y+2.54, 32.4), (x+1.15*s, Y+2.54, 34.28), .035, .035, "gunmetal") for x, s in ((-2.3, 1), (-1.15, -1), (-1.15, 1), (0, -1), (0, 1), (1.15, -1), (1.15, 1), (2.3, -1))]
        def one(sg):
            ladder(S(1.12, Y+.5, Z), 2.8, .34, False)
            fr = S(1.12, Y-.3, 35.95); [tube([W(fr, u, v, .3) for u, v in ((-.42, -.42), (.42, -.42), (.42, .42), (-.42, .42), (-.42, -.42))], .03, "gunmetal", 4, False), tube([W(fr, 0, -.42, .3), W(fr, 0, .42, .3)], .02, "gunmetal", 3), tube([W(fr, -.42, 0, .3), W(fr, .42, 0, .3)], .02, "gunmetal", 3)]; [beam(W(fr, u, v, 0), W(fr, u, v, .3), .03, .03, "gunmetal") for u, v in ((-.35, -.35), (.35, .35))]
            lathe(.8, Y-.7, 37.02, [(.09, 0), (.09, .3), (.03, .36)], "brass", 6)
        both(one); tube([(0, Y, 38.0), (0, Y, 38.75)], .03, "grey", 5)
        for y in (Y,): tube([(-.42, y, 38.75), (.42, y, 38.75), (.42, y, 39.75), (-.42, y, 39.75), (-.42, y, 38.75)], .03, "gunmetal", 4, False); tube([(0, y, 38.75), (0, y, 39.75)], .022, "gunmetal", 3); tube([(-.42, y, 39.25), (.42, y, 39.25)], .022, "gunmetal", 3)
def build(): level2(); level3(); conning(); tower()
