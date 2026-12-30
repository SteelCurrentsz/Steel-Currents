"""Mountings and directors. Outside shapes only, for a game model: gunhouses are closed shells and every barrel is a solid
tapered rod with a dark-painted end; nothing inside is modelled."""
from utils import *; from specs import *
def facets(rs, mat, cap=None, ch=.05):
    """armoured shell through 3D rings, each slope break given a narrow chamfer strip"""
    out = [rs[0]]
    for k in range(1, len(rs)-1):
        a, b, c = rs[k-1], rs[k], rs[k+1]
        out.append([tuple(q+(p-q)*min(.3, ch/max(.05, math.dist(p_, q_))) for p, q in zip(p_, q_)) for p_, q_ in zip(a, b)]); out.append([tuple(q+(p-q)*min(.3, ch/max(.05, math.dist(p_, q_))) for p, q in zip(p_, q_)) for p_, q_ in zip(c, b)])
    out.append(rs[-1]); rings(out, mat, None, cap)
def chm(h, c=.12):
    """half outline -> full outline with every corner cut by a small chamfer"""
    return rnd(sym(h), c, 1)
def bag(x, y, z, r0, r1, l, seg=12):
    """blast bag: pleated canvas between port and barrel"""
    p = []; n = 4
    for i in range(n*2+1): t = i/(n*2); p.append((l*t, (r0+(r1-r0)*t)*(1.05 if i % 2 else .94)))
    spindle((x, y, z), (0, 1, 0), p, "canvas", seg)
def barrel(x, y, z, prof, seg=14, mat="slate"):
    spindle((x, y, z), (0, 1, 0), prof, mat, seg, None, None); a, r = prof[-1]
    spindle((x, y+a, z), (0, 1, 0), [(0, r), (-.015, r*.62)], "gunmetal", seg, None, "dark")
def turret38():
    with node("proto:Turret38", "prop"):
        g = [chm(h) for h in ([(2.9, 6.1), (4.55, 3.3), (4.75, 1.0), (4.75, -4.2), (3.9, -7.0), (2.2, -8.1)], [(2.75, 5.5), (4.3, 3.0), (4.5, .9), (4.5, -4.2), (3.7, -6.9), (2.1, -7.95)], [(2.0, 3.0), (3.0, 1.8), (3.25, .6), (3.25, -4.0), (2.7, -6.2), (1.6, -7.05)])]
        lathe(0, 0, 0, [(4.75, 0), (4.75, .3)], "steel", 28)
        bz = lambda P, z: [(x, y, z) for x, y in P]
        facets([bz(offset(g[0], -.12), .3), bz(g[0], .36), bz(g[1], 2.05), [(x, y, 3.22+.1*max(0, 1-abs(x)/3.3)) for x, y in g[2]]], "slate", "slate", .07)
        B.add(bz(offset(g[0], -.12), .3), [tuple(range(len(g[0])))[::-1]], "steel")
        # face plate, gun ports and hoods
        fy = lambda z: 6.1-.36*(z-.36)*1.0 if z < 2.05 else 5.5-(z-2.05)*2.0
        for s in (-1, 1):
            x = s*MAIN_GUN_X; fr = ((x, 5.72, 1.5), (-1, 0, 0), (0, .96, .28)); 
            rings([[W(fr, u*k, v*k2, d) for u, v in ((-.62, -.72), (.62, -.72), (.72, -.5), (.72, .6), (.55, .78), (-.55, .78), (-.72, .6), (-.72, -.5))] for k, k2, d in ((1.18, 1.14, -.1), (1.12, 1.1, .16), (.98, .98, .16), (.94, .94, -.05))], "slate", None, "dark")
        # rangefinder arms, armoured hoods with sunk panes (Bruno, Caesar, Dora; Anton's were landed)
        with node("proto:Turret38_Ears", "prop"):
            for s in (-1, 1):
                with mirror(s < 0):
                    rings([[(x, -3.9+a*.92*k, 2.0+b*.66*k) for a, b in ((-1, -.55), (-.55, -1), (.55, -1), (1, -.55), (1, .55), (.55, 1), (-.55, 1), (-1, .55))] for x, k in ((3.4, 1), (5.45, 1), (5.62, .86))], "slate", None, "slate")
                    wbox(((5.62, -3.9, 2.0), (0, 1, 0), (1, 0, 0)), -.42, -.24, 0, .42, .24, .07, "gunmetal", .02); wbox(((5.0, -2.98, 2.05), (-1, 0, 0), (0, 1, 0)), -.36, -.26, -.05, .36, .26, .09, "slate", .03); wbox(((5.0, -2.98, 2.05), (-1, 0, 0), (0, 1, 0)), -.27, -.17, 0, .27, .17, .1, "lens")
        for s in (-1, 1):
            with mirror(s < 0):
                hexa([(1.75, .3, 3.2), (2.6, .3, 3.12), (2.6, 1.5, 3.1), (1.75, 1.5, 3.18), (1.85, .4, 3.62), (2.45, .4, 3.56), (2.45, 1.3, 3.5), (1.85, 1.3, 3.56)], "slate"); wbox(((2.15, 1.42, 3.34), (-1, 0, 0), (0, .95, .2)), -.24, -.07, 0, .24, .07, .04, "lens")      # sight hoods
                lathe(1.5, -2.6, 3.22, [(.42, 0), (.42, .12), (.34, .2), (.1, .24)], "slate", 10); lathe(1.1, -5.4, 3.2, [(.26, 0), (.26, .3), (.36, .32), (.34, .46), (.1, .52)], "slate", 8)
                f = ((4.62, -1.4, .5), (0, 1, 0), (.99, 0, .14)); door((f[0], f[1], f[2]), .72, 1.15); ladder(((4.66, .6, .4), (0, 1, 0), (.99, 0, .14)), 1.6, .4, False)
                for y in (-2.6, -4.0): beam((3.25+.03, y, 3.2), (4.4, y, 2.2), .06, .05, "slate")
                wbox(((2.9, -7.52, 1.0), (.88, .48, 0), (.48, -.88, 0)), -.5, -.4, -.1, .5, .5, .3, "slate", .05)
        for y in (-.9, -4.7): beam((-3.2, y, 3.27), (0, y, 3.36), .08, .06, "slate"); beam((0, y, 3.36), (3.2, y, 3.27), .08, .06, "slate")
        for i in range(7): beam((-1.5+i*.5, 2.75, 3.29), (-1.5+i*.5, 3.05, 3.24), .05, .1, "slate")
        box(-.7, -8.35, .7, .7, -7.9, 1.5, "slate", .06)
    with node("proto:Barrels38", "prop"):
        for s in (-1, 1):
            x = s*MAIN_GUN_X; bag(x, 2.55, 0, .74, .5, 1.35)
            barrel(x, 2.4, 0, [(0, .5), (2.4, .5), (2.46, .45), (5.2, .43), (5.28, .37), (14.2, .27), (14.32, .3), (14.75, .29)], 14)
def turret15():
    with node("proto:Turret15", "prop"):
        g = [chm(h, .09) for h in ([(1.5, 3.0), (2.25, 1.9), (2.4, .6), (2.4, -2.0), (1.95, -3.1), (1.1, -3.5)], [(1.42, 2.65), (2.1, 1.7), (2.24, .55), (2.24, -2.0), (1.82, -3.0), (1.05, -3.38)], [(1.2, 1.3), (1.65, .8), (1.75, .2), (1.75, -1.9), (1.4, -2.7), (.8, -3.0)])]
        lathe(0, 0, 0, [(2.35, 0), (2.35, .22)], "steel", 20); bz = lambda P, z: [(x, y, z) for x, y in P]
        facets([bz(offset(g[0], -.08), .22), bz(g[0], .27), bz(g[1], 1.6), bz(g[2], 2.62)], "slate", "slate", .05); B.add(bz(offset(g[0], -.08), .22), [tuple(range(len(g[0])))[::-1]], "steel")
        for s in (-1, 1):
            fr = ((s*SEC_GUN_X, 2.72, 1.3), (-1, 0, 0), (0, .96, .27)); rings([[W(fr, u*k, v*k, d) for u, v in ((-.34, -.42), (.34, -.42), (.34, .42), (-.34, .42))] for k, d in ((1.22, -.06), (1.14, .1), (.98, .1), (.95, -.03))], "slate", None, "dark")
            with mirror(s < 0):
                hexa([(1.0, -.2, 2.6), (1.5, -.2, 2.6), (1.5, .5, 2.6), (1.0, .5, 2.6), (1.05, -.15, 2.9), (1.42, -.15, 2.9), (1.42, .35, 2.86), (1.05, .35, 2.86)], "slate"); wbox(((1.24, .42, 2.73), (-1, 0, 0), (0, 1, .2)), -.14, -.05, 0, .14, .05, .03, "lens")
                door(((2.33, -1.0, .25), (0, 1, 0), (.99, 0, .12)), .6, 1.0); ladder(((2.32, .4, .3), (0, 1, 0), (.99, 0, .12)), 1.2, .36, False); lathe(.7, -1.8, 2.6, [(.2, 0), (.2, .22), (.28, .24), (.26, .34), (.06, .38)], "slate", 8); beam((1.76, -1.1, 2.62), (2.2, -1.1, 1.68), .05, .05, "slate")
        beam((-1.7, -.6, 2.63), (1.7, -.6, 2.63), .07, .05, "slate"); box(-.45, -3.72, .5, .45, -3.36, 1.2, "slate", .05)
    with node("proto:Barrels15", "prop"):
        for s in (-1, 1): x = s*SEC_GUN_X; bag(x, 1.15, 0, .36, .22, .65, 10); barrel(x, 1.0, 0, [(0, .22), (1.2, .22), (1.24, .185), (3.4, .16), (6.9, .11), (7.0, .13), (7.25, .13)], 10)
def ha105():
    with node("proto:Mount105", "prop"):
        lathe(0, 0, 0, [(1.45, 0), (1.45, .1), (1.15, .16), (.95, .75), (1.1, .8)], "slate", 16, None, "steel")
        # open-backed shield: folded plate with real thickness
        def one(sg):
            o = [(.42, 1.75, .55), (1.25, 1.55, .55), (1.62, .5, .55), (1.62, -1.35, .55)]; t = [(.42, 1.15, 2.35), (1.1, .98, 2.35), (1.4, .1, 2.3), (1.4, -.95, 2.0)]; r = [(.42, .2, 2.62), (1.0, .1, 2.62), (1.15, -.3, 2.55), (1.15, -.75, 2.3)]
            i = lambda P, d=.06: [(x-d, y-d, z) for x, y, z in P]
            rings([q[::-1] for q in (i(o), o, t, r, i(r), i(t), i(o))], "slate", None, None, False)
            for k in (0, 3):                                             # the plate's own thickness at its open edges
                a, b, c, a1, b1, c1 = o[k], t[k], r[k], i(o)[k], i(t)[k], i(r)[k]; f = [(0, 1, 4, 3), (1, 2, 5, 4)]; B.add([a, b, c, a1, b1, c1], [q if k else q[::-1] for q in f], "slate")
            wbox(((1.55, -.2, 1.55), (0, 1, 0), (1, 0, .1)), -.34, -.24, 0, .3, .24, .13, "slate", .03); wbox(((1.55, -.2, 1.55), (0, 1, 0), (1, 0, .1)), -.22, -.12, .05, .2, .12, .14, "lens")
            box(.85, -1.5, .75, 1.3, -.95, 1.5, "gunmetal", .04); spindle((1.0, -1.1, 1.75), (1, 0, 0), [(0, .24), (.05, .24)], "gunmetal", 8, "gunmetal", "gunmetal"); box(.8, -1.95, .62, 1.35, -1.45, .7, "steel"); hexa([(.55, -.55, .8), (.75, -.55, .8), (.75, .5, .8), (.55, .5, .8), (.55, -.25, 1.95), (.75, -.25, 1.95), (.75, .3, 1.95), (.55, .3, 1.95)], "slate")
        both(one)
        rings([[(x, y, z) for x, y, z in ((-.42, 1.75, .55), (.42, 1.75, .55), (.42, 1.52, 1.25), (-.42, 1.52, 1.25))], [(x, y-.06, z) for x, y, z in ((-.42, 1.75, .55), (.42, 1.75, .55), (.42, 1.52, 1.25), (-.42, 1.52, 1.25))]], "slate", "slate", "slate")
    with node("proto:Barrels105", "prop"):
        box(-.5, -1.3, -.24, .5, .6, .22, "slate", .06)
        for s in (-1, 1): x = s*.27; box(x-.2, -1.75, -.2, x+.2, -1.2, .2, "gunmetal", .05); spindle((x, .5, .2), (0, 1, 0), [(0, .09), (1.3, .09)], "gunmetal", 6, None, "gunmetal"); barrel(x, .5, 0, [(0, .18), (1.4, .17), (1.44, .14), (3.2, .11), (5.0, .075), (5.1, .1), (5.3, .1)], 10)
def light():
    with node("proto:Flak37", "prop"):
        lathe(0, 0, 0, [(.62, 0), (.62, .06), (.4, .12), (.32, .55), (.5, .6)], "slate", 10, None, "steel")
        for s in (-1, 1): hexa([(s*.44-.05, -.45, .55), (s*.44+.05, -.45, .55), (s*.44+.05, .4, .55), (s*.44-.05, .4, .55), (s*.44-.05, -.15, 1.25), (s*.44+.05, -.15, 1.25), (s*.44+.05, .15, 1.25), (s*.44-.05, .15, 1.25)], "slate"); box(s*.8-.2, -.75, .5, s*.8+.2, -.4, .56, "steel"); spindle((s*.55, -.3, .95), (s, 0, 0), [(0, .17), (.04, .17)], "gunmetal", 8, None, "gunmetal")
        box(-.75, -1.0, .32, .75, -.35, .38, "steel")
    with node("proto:Barrels37", "prop"):
        box(-.3, -.65, -.16, .3, .4, .14, "slate", .04)
        for s in (-1, 1): barrel(s*.16, .4, 0, [(0, .07), (.5, .065), (.52, .045), (2.3, .032), (2.32, .055), (2.5, .055)], 8, "gunmetal")
        beam((.42, .1, .3), (.42, -.4, .3), .03, .03, "gunmetal"); spindle((.42, .12, .3), (0, 1, 0), [(0, .13), (.02, .13)], "gunmetal", 8, "gunmetal", "gunmetal")
    with node("proto:Flak20", "prop"):
        lathe(0, 0, 0, [(.42, 0), (.42, .05), (.16, .2), (.13, .95), (.2, 1.0), (.2, 1.1)], "slate", 8, None, "slate")
        for s in (-1, 1):
            with mirror(s < 0): hexa([(.1, .3, .95), (.62, .22, .95), (.62, .26, .95), (.1, .34, .95), (.1, .2, 1.75), (.5, .12, 1.7), (.5, .16, 1.7), (.1, .24, 1.75)], "slate")
    with node("proto:Barrel20", "prop"):
        box(-.07, -.6, -.08, .07, .4, .08, "gunmetal", .02); barrel(0, .4, 0, [(0, .04), (.9, .026), (.92, .04), (1.05, .04)], 6, "gunmetal"); lathe(0, -.05, .06, [(.13, 0), (.13, .1)], "gunmetal", 8, None, "gunmetal")
        for s in (-1, 1): tube([(s*.05, -.55, 0), (s*.18, -.8, .02), (s*.18, -.95, -.12)], .025, "gunmetal", 4)
    with node("proto:Flak20Quad", "prop"):
        lathe(0, 0, 0, [(.8, 0), (.8, .07), (.45, .14), (.4, .45), (.6, .5)], "slate", 10, None, "steel")
        for s in (-1, 1):
            with mirror(s < 0): hexa([(.3, -.4, .45), (.4, -.4, .45), (.4, .4, .45), (.3, .4, .45), (.3, -.15, 1.3), (.4, -.15, 1.3), (.4, .15, 1.3), (.3, .15, 1.3)], "slate"); hexa([(.14, .62, .4), (.95, .45, .4), (.95, .5, .4), (.14, .67, .4), (.14, .4, 1.8), (.8, .22, 1.75), (.8, .27, 1.75), (.14, .45, 1.8)], "slate"); box(.42, -.7, .55, .72, -.35, .62, "canvas", .02)
        box(-.25, -.95, .5, .25, -.6, .58, "canvas", .02); beam((0, -.8, .15), (0, -.8, .5), .08, .08, "gunmetal")
    with node("proto:Barrels20Quad", "prop"):
        for s in (-1, 1):
            for z in (-.17, .17): box(s*.42-.07, -.5, z-.08, s*.42+.07, .45, z+.08, "gunmetal", .02); barrel(s*.42, .45, z, [(0, .04), (.9, .026), (.92, .04), (1.05, .04)], 6, "gunmetal")
            box(s*.62-.1, -.2, -.28, s*.62+.1, .1, .28, "gunmetal", .02)
        beam((-.55, 0, 0), (.55, 0, 0), .12, .12, "gunmetal", (0, 1, 0))
def director(pn, arm):
    """rotating rangefinder hood: faceted shell, long armoured arms, stepped lens ends, roof gear and radar mattress"""
    with node("proto:"+pn, "prop"):
        k = 1 if arm > 4 else .92; L_ = arm > 4; h0 = [(1.2, 2.0), (1.5, 1.72), (1.55, -1.5), (1.25, -1.8)] if L_ else [(.95, 1.85), (1.68, .95), (1.7, -.8), (.95, -1.7)]; wx = 1.53 if L_ else 1.68; P = shrink(h0, 0, .3 if L_ else .12, 2); b = lambda d, z: [(a*(1+d/1.6), c*(1+d/1.8), z) for a, c in P]
        lathe(0, 0, 0, [(1.45, 0), (1.45, .12), (1.3, .16), (1.3, .34)], "steel", 18); rings([b(-.15, .32), b(0, .42), b(0, 2.2), b(-.06, 2.36), b(-.18, 2.45), b(-.34, 2.5)], "grey", None, "grey"); B.add(b(-.15, .32), [tuple(range(len(P)))[::-1]], "steel"); band(P, 1.15, .05, .03); (lathe(0, .1, 2.48, [(1.05, 0), (.95, .1), (.6, .18)], "grey", 16, None, "grey") if not L_ else None)
        for s in (-1, 1):
            with mirror(s < 0):
                wbox(((wx, 0, 1.35), (0, 1, 0), (1, 0, 0)), -.72, -.6, -.1, .72, .72, .55, "grey", .08) if L_ else spindle((wx-.1, 0, 1.35), (1, 0, 0), [(0, .72), (.2, .72), (.28, .6), (.4, .5)], "grey", 14, None, "grey")
                spindle((2.0*k, 0, 1.35), (1, 0, 0), [(0, .4), (.22, .3), (arm-1.35-2*k, .25), (arm-1.3-2*k, .33), (arm-.35-2*k, .33), (arm-.3-2*k, .38), (arm-.12-2*k, .38), (arm-2*k, .3)], "grey", 12, None, "gunmetal")
                fr = ((arm-.82, .27, 1.35), (-1, 0, 0), (0, 1, 0)); wbox(fr, -.26, -.2, 0, .26, .2, .14, "grey", .03); wbox(fr, -.19, -.13, .08, .19, .13, .145, "lens"); wbox(fr, -.32, .2, 0, .32, .25, .26, "grey", .02)
                door(((1.84*k, -.98*k, .4), (0, 1, 0), (1, 0, 0)), .5, 1.1) if 0 else None
                wbox(((.62, 1.93*k, 1.55), (-1, 0, 0), (0, 1, 0)), -.24, -.14, 0, .24, .14, .16, "grey", .03); wbox(((.62, 1.93*k, 1.55), (-1, 0, 0), (0, 1, 0)), -.17, -.08, .08, .17, .08, .165, "lens")
                lathe(.75, -.6, 2.5, [(.22, 0), (.22, .22), (.16, .3), (.04, .34)], "grey", 8)
        door(((0, -1.8*k, .4), (1, 0, 0), (0, -1, 0)), .6, 1.25); lathe(0, .1, 2.6, [(.5, 0), (.5, .1), (.42, .14), (.16, .16), (.14, .3), (.3, .33), (.26, .42)], "grey", 12, None, "grey"); ladder(((.75, -1.78*k, .4), (1, 0, 0), (0, -1, 0)), 2.0, .34, False)
        beam((-1.0, .9, 2.66), (1.0, .9, 2.66), .05, .06, "grey")
def radar_frame():
    """radar mattress before the hood, on struts: its dipoles are an alpha-cut card"""
    with node("proto:RadarFrame", "prop"):
        w, h, yy, z0 = 1.95, 1.75, 2.55, 1.05
        for a, b in (((-w, z0), (w, z0)), ((w, z0), (w, z0+h)), ((w, z0+h), (-w, z0+h)), ((-w, z0+h), (-w, z0)), ((-w, z0+h/2), (w, z0+h/2)), ((-w/3, z0), (-w/3, z0+h)), ((w/3, z0), (w/3, z0+h))): tube([(a[0], yy, a[1]), (b[0], yy, b[1])], .035, "gunmetal", 4)
        for s in (-1, 1):
            for zz in (z0+.2, z0+h-.35): beam((s*.95, yy, zz), (s*.95, 1.75, min(zz, 2.1)), .06, .06, "grey")
def directors():
    director("DirectorL", 5.6); director("DirectorS", 3.9); radar_frame()
    for (nm, x, y, z, arm, rot), m in zip(DIRECTORS, ("Radar_Fwd", "Radar_Main", "Radar_Aft")):
        inst(nm, "DirectorL" if arm > 4 else "DirectorS", x, y, z, rot); inst(m, "RadarFrame", x, y, z, rot, nm)
        with at(x, y, z, rot): B.cards.append(([B.tp((-1.95, 2.63, 1.05)), B.tp((1.95, 2.63, 1.05))], 1.75, m))
        if y < 0:
            with node("Mast_Aft_Pole", "mid", (x, y, z), nm), at(x, y, z, rot): lathe(0, .1, 3.0, [(.3, 0), (.26, 1.2), (.16, 1.25), (.13, 7.6), (.05, 8.6)], "grey", 8); lattice_t(0, .1, 9.2)
def lattice_t(x, y, z):
    beam((x-1.3, y, z), (x+1.3, y, z), .06, .08, "grey"); beam((x-.9, y, z+.02), (x, y, z+.8), .04, .04, "grey"); beam((x+.9, y, z+.02), (x, y, z+.8), .04, .04, "grey")
def ha_directors():
    pr = [(2.38, 0), (2.5, .06), (2.5, .22), (2.42, .3)]+[(2.55*cos(a), 1.35+2.55*sin(a)) for a in (-.36, -.12, .12, .36, .6, .84, 1.08, 1.32)]+[(.02, 3.92)]
    with node("proto:HA_Dome", "prop"):                                   # with its sight tube through the shell
        lathe(0, 0, 0, pr, "grey", 20); fr = (.55, 1.55, 3.05); spindle(fr, (.1, 1, .25), [(-.3, .42), (.5, .42), (.55, .34), (1.0, .34), (1.04, .28), (1.0, .26)], "grey", 12, None, "lens"); spindle((-.35, 1.7, 3.0), (-.05, 1, .3), [(-.3, .22), (.42, .22)], "grey", 9, None, "lens"); lathe(0, 0, 3.86, [(.3, 0), (.3, .12), (.18, .2)], "grey", 8, None, "grey"); ladder(((0, -2.36, .3), (1, 0, 0), (0, -1, 0)), .9, .36, False)
    with node("proto:HA_DomeMid", "prop"): lathe(0, 0, 0, pr, "grey", 20); wbox(((0, -2.5, .9), (1, 0, 0), (0, -1, 0)), -.35, -.4, -.1, .35, .4, .1, "grey", .04)
    with node("proto:HA_Director", "prop"):
        lathe(0, 0, 0, [(.95, 0), (.95, .1), (.5, .2), (.45, .7), (.85, .8), (.85, 1.0)], "grey", 12, None, "steel")
        facets([[(x, y, z) for x, y in offset(chm([(.62, .75), (.9, .3), (.9, -.6), (.5, -.95)], .08), d)] for d, z in ((0, .98), (0, 1.6), (-.12, 1.95), (-.35, 2.05))], "grey", "grey", .04)
        for s in (-1, 1): spindle((s*.85, .05, 1.45), (s, 0, 0), [(0, .26), (.2, .22), (1.0, .18), (1.05, .25), (1.4, .25)], "grey", 9, None, "gunmetal"); spindle((s*2.05, .15, 1.45), (0, 1, 0), [(0, .14), (.2, .14)], "grey", 7, None, "lens"); spindle((s*.35, .6, 1.5), (0, 1, .1), [(0, .17), (.45, .15)], "gunmetal", 8, None, "lens")
def place():
    for i, (nm, y, z, f) in enumerate(MAIN):
        inst(f"Turret_Main_{nm}", "Turret38", 0, y, z, f); 
        if nm != "A": inst(f"Rangefinder_Main_{nm}", "Turret38_Ears", 0, y, z, f, f"Turret_Main_{nm}")
        with at(0, y, z, f): inst(f"Barrels_Main_{nm}", "Barrels38", 0, MAIN_TRUNNION[1], MAIN_TRUNNION[2], 0, f"Turret_Main_{nm}")
    def one(sg):
        s = "P" if sg < 0 else "S"
        def mount(nm, bn, p, bp, x, y, z, f, t):
            inst(nm, p, x, y, z, f)
            with at(x, y, z, f): inst(bn, bp, *t, 0, nm)
        for i, (x, y, f) in enumerate(SEC): mount(f"Turret_Sec_{s}{i+1}", f"Barrels_Sec_{s}{i+1}", "Turret15", "Barrels15", x, y, SEC_Z, f, SEC_TRUNNION)
        for i, (x, y, f) in enumerate(HA): mount(f"AA_Heavy_{s}{i+1}", f"Barrels_AA_Heavy_{s}{i+1}", "Mount105", "Barrels105", x, y, HA_Z, f, HA_TRUNNION)
        for i, (x, y, z, f) in enumerate(F37): mount(f"AA_Instanced_37mm_{s}{i+1}", f"Barrels_37mm_{s}{i+1}", "Flak37", "Barrels37", x, y, z, -f, (0, 0, 1.2))
        for i, (x, y, z, f) in enumerate(F20): mount(f"AA_Instanced_20mm_{s}{i+1}", f"Barrel_20mm_{s}{i+1}", "Flak20", "Barrel20", x, y, deck_z(y, x)-.02 if z is None else z, -f, (0, 0, 1.2))
        for i, (x, y, z, f) in enumerate(F20Q): mount(f"AA_Instanced_20mmQuad_{s}{i+1}", f"Barrels_20mmQuad_{s}{i+1}", "Flak20Quad", "Barrels20Quad", x, y, z, -f, (0, 0, 1.25))
    both(one)
    for i, (x, y, z, f) in enumerate(F20C):
        inst(f"AA_Instanced_20mm_C{i+1}", "Flak20", x, y, z, f)
        with at(x, y, z, f): inst(f"Barrel_20mm_C{i+1}", "Barrel20", 0, 0, 1.2, 0, f"AA_Instanced_20mm_C{i+1}")
def build():
    turret38(); turret15(); ha105(); light(); ha_directors(); place()
    directors()
