"""The after tower the Yumihari carries: a flat-sided tower with two walled platforms, glazed under its upper one, in the Mutsu's own places.
Read as text by yumihari_base.py, which moves it; it is not run by itself."""

B1, B2_ = 14.9, 18.7
OP = [(0, -25.9), (2.0, -25.9), (3.6, -25.2), (4.5, -23.6), (4.5, -20.4), (3.7, -17.9), (2.6, -16.7), (1.35, -16.3)]
OQ = [(0, -25.6), (1.8, -25.6), (3.4, -24.9), (4.3, -23.4), (4.3, -20.6), (3.4, -18.2), (2.4, -17.0), (1.35, -16.6)]


def after_tower(out):
    """Folded out of flat plate: a battered foot, a tower with sharp corners on it, the glazed room of her after control between its two platforms."""
    import fuso_bridge as fb, nagato_works as nw
    A = P('After_Tower'); A.crease = 32; out.append(A); f0 = FC(0)-.05; G8 = [(.5, -1), (1, -.66), (1, .5), (.55, 1)]; ZM = -20.9; half8 = lambda hw, hl: [(x*hw, ZM+z*hl) for x, z in G8]
    ov = lambda hw, hl, v: [(x, v, z) for x, z in nw.kit_.breaks(mirror(half8(hw, hl)), .07, True)]
    A.loft([ov(3.35, 5.0, f0), ov(3.3, 4.95, 9.0), ov(2.9, 4.6, 12.4), ov(2.85, 4.5, B1)], 'grey', caps=False); A.loft([ov(2.35, 3.9, B1), ov(2.3, 3.85, B1+2.3)], 'grey', caps=False); A.loft([ov(2.3, 3.85, B1+3.1), ov(2.3, 3.85, B2_)], 'grey', caps=False)
    for hw, hl, v in ((3.37, 5.02, f0+.1), (3.32, 4.97, 9.0), (2.92, 4.62, 12.4), (2.37, 3.92, B1+.06)): A.tube(ov(hw, hl, v), .032, 5, 'grey', closed=True)
    for (hw, hl, v0), (hw1, hl1, v1) in (((3.33, 4.98, f0+.12), (3.31, 4.96, 8.96)), ((2.87, 4.52, 12.45), (2.86, 4.51, B1-.1)), ((2.34, 3.89, B1+.1), (2.31, 3.86, B1+2.2))): q = half8(hw, hl); fn.seams(A, Line(fb.whole(q)), v0, v1, 1.05, rivet=.26); fn.seams(A, Line([(-q[0][0], q[0][1]), q[0]][::-1]), v0, v1, 1.0, rivet=.26)
    q = half8(2.3, 3.85); fb.panes(A, fb.whole(q), B1+2.3, .8, .56, .12, 3); A.wall([(-q[0][0], q[0][1]), q[0]][::-1], B1+2.28, B1+3.12, .05); A.prism(mirror([(x*.97, ZM+(z-ZM)*.97) for x, z in q]), B1+.9, B1+.94, 'deck')
    def at(a, v, o=0.0):
        hw, hl = (3.32, 4.97) if v < 9 else (lerp(3.3, 2.9, (v-9)/3.4), lerp(4.95, 4.6, (v-9)/3.4)) if v < 12.4 else (2.87, 4.54) if v < B1 else (2.33, 3.88); g = mirror(half8(hw, hl)); dx, dz = math.sin(a)*hw, math.cos(a)*hl
        for (x0, z0), (x1, z1) in zip(g, g[1:]+g[:1]):                                    # the flat face that lies that way, and the place on it, kept off its corners
            z0 -= ZM; z1 -= ZM; ex, ez = x1-x0, z1-z0; d = dx*ez-dz*ex
            if abs(d) < 1e-9: continue
            t, u = (x0*ez-z0*ex)/d, (x0*dz-z0*dx)/d
            if t > 0 and -1e-9 <= u <= 1+1e-9: l = math.hypot(ex, ez); m = min(.45, .42/l); u = min(1-m, max(m, u)); x, z = x0+ex*u, z0+ez*u; n = (ez, -ex) if ez*x-ex*z > 0 else (-ez, ex); return T(x, v, ZM+z) @ RY(math.atan2(*n)) @ T(0, 0, o)
    for s in (1, -1):
        for v, n in ((8.0, 6), (10.8, 5), (13.4, 5)):
            for k in range(n): A.push(at(s*lerp(.45, 2.7, (k+.5)/n), v, .01)); A.port(0, 0, 0, 'z+', .16); A.pop()
        for a in (.8, 1.35, 1.9, 2.45):
            for v0, v1 in ((7.0, 8.9), (12.5, B1-.6)): A.push(at(s*a, (v0+v1)/2, -.005)); strap(A, .09, v1-v0, 0, 0, 0, .02); A.pop()
        for a, v in ((1.55, f0+.17), (1.1, B1+.08)): A.push(at(s*a, v)); A.door(0, 0, 0, 'z+', .7, 1.62); A.pop()
        for a, v in ((1.0, 12.9), (2.1, 15.9), (2.2, 9.6)): A.push(at(s*a, v)); jbox(A, 0, 0, 0, 0, .28, .36, .8); A.pop()
        A.push(at(s*2.2, 11.6, .02)); louvre(A, .7, .6); A.pop(); A.tube([tuple(at(s*1.7, v, .1) @ Vector((0, 0, 0))) for v in run_(7.0, B1-.4, .8)], .05, 6, 'grey')
    # its two platforms, walled round, on holed knees
    for o, y, hw, hl in ((OP, B1, 2.85, 4.5), (OQ, B2_, 2.3, 3.85)):
        mb.deckp(A, o, y); mb.under(A, o, y, .56, -21.0, 1.05, .5, ()); w = whole(o); screen(A, w, y-.1, y+1.15, .85, plates=True); A.tube([(x, y-.12, z) for x, _, z in ov(hw*1.01, hl*1.01, 0)], .05, 6, 'grey', closed=True); f = Line(o)
    for s in (1, -1):
        for x, y, z, a in ((3.5, B1, -23.6, 2.2), (3.6, B1, -21.0, 1.6), (2.9, B1, -18.4, 1.0), (3.5, B2_, -19.6, 1.2)): big_glasses(A, s*x, y, z, s*a, .12)
        x, z = 3.05, -22.2; A.lathe([(.72, B2_), (.72, B2_+.12), (.55, B2_+.2), (.55, B2_+1.0), (.72, B2_+1.08), (.72, B2_+1.16), (0, B2_+1.16)], s*x, 0, z, 'y', 30, 'grey'); _L0.append(('sl_jpn110', s*x, B2_+1.16, z, s)); A.locker(s*2.5, B1, -25.0, 1.0, .7, .42, s*2.7, 'grey'); stand_box(A, s*3.2, B2_, -18.6, s*.9, 1); voicepipes(A, s*2.2, B2_, -17.8, s*.4, 2, 1.1); sight95(A, s*2.5, B1, -17.6, s*.7)
        A.tube([(s*4.1, B1+1.1, -23.9), (s*4.0, B2_-.1, -23.8)], .06, 8, 'grey'); A.tube([(s*2.6, B1+1.1, -25.6), (s*2.5, B2_-.1, -25.3)], .06, 8, 'grey'); ladderway(A, s*3.0, -20.6, B1, -18.4, B2_, .56) if s > 0 else None
        # the 12.7 cm guns' stand each side: a drum corbelled out, its screen
        x, v, z = HAG[1]; R = 3.12; A.lathe([(1.9, FC(0)-v-.05), (1.9, -1.9), (R-.03, -.35), (R, -.3), (R, 0), (0, 0)], s*x, v, z, 'y', 48, 'grey'); A.lathe([(R-.05, .005), (0, .005)], s*x, v, z, 'y', 44, 'deck'); A.lathe([(1.75, .0), (1.75, .04), (1.6, .05)], s*x, v, z, 'y', 40, 'grey'); [A.ring(1.915, .025, s*x, u, z, 'y', 44, 5, 'grey') for u in (FC(0)+.08, v-1.92)]
        screen(A, ring_of(s*x, z, R, *((-.7, pi+.9) if s > 0 else (pi-.9, 2*pi+.7)), 30), v-.05, v+1.0, .8, plates=True); [(pu(A, T(s*x, 0, z) @ RY(s*k*.62)), web(A, [(1.88, v-1.9), (R-.1, v-.32), (1.9, v-.3)], .04), A.pop()) for k in range(6)]
        A.push(T(s*x, FC(0)+.12, z) @ RY(s*1.9)); A.door(0, 0, 1.88, 'z+', .68, 1.6); A.pop(); A.push(T(s*x, 0, z) @ RY(s*.75)); A.rungs(0, FC(0)+.2, v-1.8, 1.9, 'z+', .4, .33, .1); A.port(0, 8.4, 1.88, 'z+', .16); A.pop()
        for a in (.6, 1.2, 1.8, 2.4): A.locker(s*x+s*(R-.24)*math.sin(a), v, z-(R-.24)*math.cos(a), .8, .8, .34, s*(pi-a), 'grey')
    # her after control: the shut director, the hut behind it
    z = -24.0; A.lathe([(1.3, B2_), (1.3, B2_+1.9), (1.62, B2_+2.05), (1.62, B2_+2.15), (0, B2_+2.15)], 0, 0, z, 'y', 40, 'grey'); [A.ring(1.315, .022, 0, B2_+v, z, 'y', 40, 5, 'grey') for v in (.06, 1.8)]; A.push(T(0, 0, z) @ RY(.5)); A.door(0, B2_+.08, 1.28, 'z+', .56, 1.5); A.pop(); [(pu(A, T(0, B2_+1.35, z) @ RY(a)), A.port(0, 0, 1.3, 'z+', .14), A.pop()) for a in (1.5, 2.3, 3.14, -2.3, -1.5, -.5)]; tb.director(pu(A, T(0, B2_+2.15, z) @ RY(pi) @ Matrix.Scale(.92, 4)) and A, 0, 0, 0); A.pop()


def rigging(out): pass
