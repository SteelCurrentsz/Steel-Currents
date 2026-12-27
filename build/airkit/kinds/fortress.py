"""Boeing B-17G Flying Fortress, a late one in bare metal: chin turret, cheek guns, Sperry upper and ball, staggerless
waist, Cheyenne tail. Off Boeing's published sizes, three-views and photographs. Drawing's own frame: the ball turret's
middle is z 0; `place` puts her where the game has her."""
from heavy import *
import skin as sk
from skin import hx
BODY = Body([(10.44, 2.500, 1.300, .560, 1.92, 2, 2), (10.0, 2.660, 1.215, .725, 1.92, 2, 2.05), (9.5, 2.795, 1.110, .830, 1.90, 2, 2.1), (9.0, 2.880, .985, .905, 1.87, 2, 2.1), (8.45, 2.930, .860, .975, 1.84, 2, 2.1), (8.16, 2.965, .810, 1.010, 1.83, 2, 2.1), (7.86, 3.170, .775, 1.040, 1.82, 1.98, 2.1), (7.50, 3.385, .735, 1.070, 1.81, 1.96, 2.1), (7.1, 3.415, .710, 1.095, 1.80, 1.96, 2.1), (6.3, 3.418, .680, 1.130, 1.80, 1.96, 2.1), (5.0, 3.416, .667, 1.145, 1.80, 1.96, 2.1), (4.0, 3.408, .667, 1.150, 1.80, 1.96, 2.1),
    (3.0, 3.345, .667, 1.150, 1.80, 1.96, 2.1), (2.0, 3.225, .667, 1.150, 1.80, 1.97, 2.1), (1.2, 3.075, .667, 1.150, 1.80, 2, 2.1), (.6, 2.945, .667, 1.150, 1.80, 2, 2.1), (-.5, 2.900, .668, 1.140, 1.79, 2, 2.05), (-1.5, 2.850, .690, 1.065, 1.78, 2, 2), (-3.0, 2.770, .775, .945, 1.78, 2, 2), (-4.4, 2.692, .885, .830, 1.79, 2, 2), (-5.6, 2.625, .995, .745, 1.82, 2, 2), (-7.0, 2.535, 1.130, .650, 1.86, 2, 2), (-8.4, 2.445, 1.262, .555, 1.88, 2, 2), (-9.4, 2.375, 1.340, .480, 1.88, 2, 2), (-10.3, 2.290, 1.415, .430, 1.88, 2.1, 2.1), (-10.72, 2.270, 1.450, .415, 1.88, 2.2, 2.2)])
NOSE = Body([(11.10, 1.975, 1.900, .012, 1.94, 2, 2), (11.07, 2.09, 1.79, .125, 1.94, 2, 2), (10.98, 2.215, 1.660, .245, 1.935, 2, 2), (10.80, 2.345, 1.505, .385, 1.93, 2, 2), (10.62, 2.432, 1.390, .485, 1.925, 2, 2), (10.43, 2.503, 1.297, .562, 1.92, 2, 2)])
HOODT = Body([(-8.35, 2.46, 2.0, .10, 2.2, 2.2, 2), (-8.62, 2.735, 2.0, .300, 2.25, 2.6, 2), (-8.9, 2.785, 2.0, .345, 2.25, 2.9, 2), (-10.05, 2.785, 1.95, .345, 2.25, 2.9, 2), (-10.32, 2.745, 1.95, .335, 2.25, 2.8, 2), (-10.62, 2.40, 1.95, .31, 2.2, 2.4, 2)])
TAIL = Body([(-10.70, 2.262, 1.455, .412, 1.88, 2.2, 2.2), (-11.0, 2.245, 1.475, .400, 1.88, 2.3, 2.3), (-11.28, 2.205, 1.525, .365, 1.88, 2.2, 2.2), (-11.46, 2.14, 1.60, .305, 1.88, 2.1, 2.1), (-11.56, 2.05, 1.70, .215, 1.88, 2, 2), (-11.60, 1.90, 1.86, .02, 1.88, 2, 2)])
IX, IY, IZ = 3.02, 1.70, 8.10; OX, OY, OZ = 6.50, 1.84, 7.65
def cowl(z, y): return Body([(z, y+.545, y-.545, .545, y, 2, 2), (z-.03, y+.625, y-.625, .625, y, 2, 2), (z-.10, y+.675, y-.675, .675, y, 2, 2), (z-.26, y+.705, y-.705, .705, y, 2, 2), (z-.60, y+.712, y-.712, .712, y, 2, 2), (z-.98, y+.690, y-.690, .690, y, 2, 2)])
def nac(z, y, deep): return Body([(z-.95, y+.635, y-.635, .635, y, 2, 2), (z-1.6, y+.650, y-.655, .655, y, 2, 2), (z-2.4, y+.640, y-.60-deep*.35, .640, y, 2, 2.1), (z-3.1, y+.60, y-.55-deep*.35, .575, y, 2, 2.2), (z-3.8, y+.50, y-.45-deep*.1, .405, y+.02, 2, 2.1), (z-4.15, y+.42, y-.34, .27, y+.05, 2, 2), (z-4.35, y+.30, y-.20, .12, y+.06, 2, 2), (z-4.40, y+.10, y+.02, .01, y+.06, 2, 2)])
ROOT, CLIP = 1.46, 9.0
W = Surf([(1.2, 6.43), (14.6, 4.40), (16, 4.19)], [(1.2, .69), (14.6, 2.13), (16, 2.28)], [(1.2, 1.46), (16, 2.62)], [(1.2, .175), (9, .145), (16, .100)], ROOT, 15.81, CLIP, (14.45, 3.42, 2.3, 2.2), 3.0, .10, extra=(3.02, 6.5))
S = Surf([(0, -5.62), (6.4, -7.12)], [(0, -8.93), (6.4, -8.50)], [(0, 2.12), (7, 2.12)], [(0, .12), (6.4, .09)], .30, 6.55, None, (5.35, -7.74, 2.2, 2.2), 0, 0, 0)
F = Fin([(2.45, -4.85), (3.62, -5.05), (3.92, -5.60), (4.35, -6.18), (4.85, -6.60), (5.4, -6.86), (6.0, -7.03), (7, -7.2)], [(2.45, -10.06), (6.0, -9.47), (7, -9.3)], 2.45, 6.61, (5.72, -8.22, 2.2, 2.2), .075)
AIL = [(9.05, 1.93+.38), (14.4, 2.72)]; FLAP = [(1.5, 1.86), (8.95, 2.36)]
FIFTY = dict(r=.021)
P0, P1 = (.055, .50), (3.035, 3.335)
SILL = 2.80
INFO = dict(R=1.765); OWN = dict(fin=(1, 4.15, 5.8), fus=(2, -5.9, -3.3), wingU=(0, 9.9, 13.4), wingL=(0, 9.9, 13.4)); FINE = dict(cowl=.8, nac=.75, nacO=.75, fus=1.12)
WAIST = rounded(-3.14, -2.03, 1.70, 2.42, .05)
WINDOWS = [([(z0, 2.02), (z1, 2.02), (z1, 2.25), (z0, 2.25)], 'side') for z0, z1 in ((8.95, 9.25), (8.52, 8.82))]
def windows(p):
    """What is let into her, inside and out alike."""
    fr = 'frame'
    p.window([(P0[0], 3.03), (.56, 3.03), (.46, 3.335), (P0[0], 3.345)], 'front', .034, sw=fr, lim=(2, 7.45, 8.2)); p.window([(7.56, 2.86), (7.99, 2.86), (7.63, 3.18), (7.56, 3.20)], 'side', .030, sw=fr)
    p.window([(6.92, 2.83), (7.49, 2.83), (7.49, 3.17), (6.92, 3.17)], 'side', .030, sw=fr, bars=()); p.window([(6.44, 2.83), (6.85, 2.83), (6.85, 3.17), (6.44, 3.17)], 'side', .030, sw=fr); p.window([(.20, 6.98), (.52, 6.98), (.52, 7.32), (.20, 7.32)], 'top', .026, sw=fr, lim=(1, 2.8, 4))
    for z0, z1 in ((8.95, 9.25), (8.52, 8.82)): p.window(rounded(z0, z1, 2.02, 2.25, .03), 'side', .022, sw=fr)
    p.window([(9.70, 1.82), (10.20, 1.86), (10.22, 2.22), (10.06, 2.40), (9.70, 2.42)], 'side', .030, sw=fr)
    p.window(disc(0, 9.10, .27), 'top', 0, glass=False, lim=(1, 2.3, 4))
    p.window(rounded(1.94, 2.27, 2.38, 2.56, .03), 'side', .022, sw=fr); p.window(WAIST, 'side', .034, sw=fr); p.window(rounded(3.42, 3.66, 3.12-.05, 3.22, .02), 'side', .018, sw=fr)
    p.window([(0, .78), (.36, .78), (.36, 1.62), (0, 1.62)], 'top', .030, sw=fr, lim=(1, 2.6, 4))
def build(p):
    p.fuselage(BODY, tail=-5.20, doors=[(2.62, 5.00, .74, 'bayR')], nq=40, gap=.24, cap=False); p.well_(BODY, 2.62, 5.00, .74, 2.55); p.bombdoors(BODY, 2.62, 5.00, .74, 1.50)
    windows(p); p.glazed(NOSE, hoops=(10.45,), runs=(), r=.013); p.w(tube([(.0, 2.10, 11.06), (0, 2.10, 11.075)], .13, 24), None, tag=22) if False else 0
    # the bombardier's flat pane, let into the nose at its rake
    if p.hi: c, n = A([0, 1.70, 10.93]), unit(A([0, -.62, .78])); u = unit(np.cross(n, (1, 0, 0))); p.w(tube([c+n*.012+(math.cos(t)*A([1., 0, 0])*.20+math.sin(t)*u*.22) for t in np.linspace(0, 2*PI, 29)], .010, 6, False), 'frame')
    # her wings, and four Cyclones in their cowls, a supercharger under each
    p.wing(W, body=BODY, fillet=dict(aft=-.20, fore=.10, up=.16, dn=.10, bulge=.32)); p.hinges(W, (10.1, 11.7, 13.3), AIL, lambda x: 'wingOutR', 'lower')
    for x, y, z, ch, dp in ((IX, IY, IZ, 'nac', .30), (OX, OY, OZ, 'nacO', .0)):
        C, N = cowl(z, y), nac(z, y, dp)
        def draw():
            p.fuselage(N, chart=ch, seg='wingInR', cap=False, gap=.34, nq=26); p.cowl(C, lip=.865, gills=(22, .20, .035, .03, 1.97), engine=dict(z=z-.33, r=.60, n=9, y=y, hub=.24), seg='wingInR', nq=32)
            if p.hi:
                zt = z-2.25; yb = float(N.low(zt)); p.w(lathe([(0, .02), (.15, .02), (.20, -.01), (.205, -.05), (.185, -.075), (.165, -.045), (.05, -.06), (0, -.075)], (0, yb+.005, zt), 'y', 24), 'exhaust', 'wingInR', 40, 3); [p.w(beam((.05*math.cos(a), yb-.045, zt+.05*math.sin(a)), (.165*math.cos(a+.3), yb-.045, zt+.165*math.sin(a+.3)), (0, -1, 0), .018, .02), 'exhaust', 'wingInR', 30, 3) for a in np.linspace(0, 2*PI, 13)[:-1]]
                p.pipe([(.20, yb+.12, z-1.15), (.22, yb+.01, z-1.35), (.13, yb-.015, z-1.8), (.10, yb-.01, z-2.06)], .062, 'wingInR', half=False); p.w(facing(sheet([[(x_, yb-.012-.05*q, z-2.55-.33*q) for x_ in (-.17, -.06, .06, .17)] for q in (0, .5, 1)]), (0, -1, 0)), 'exhaust', 'wingInR', 60, 3)
                # the oil cooler's and intercooler's slot in the leading edge beside her, and her tyre standing half out of the inner one
            if dp: p.wheel((0, .905, 5.55), .70, .235, 'wingInR', half=False)
        p.beside(x, draw)
        p.prop((x, y, z+.16), 1.765, 3, chord=.335, root=.26, tip=.6, half=True, name='propR' if x == IX else 'propOR', square=False); p.h(lathe([(0, .20), (.090, .19), (.115, .30), (.105, .46), (.07, .52), (0, .535)], (x, y, z+.16), 'z', 18), 'hub', 'propR' if x == IX else 'propOR', 45, 7)
    if p.hi:
        for xa, xb in ((1.72, 2.16), (4.10, 5.30)):       # ducts in her leading edge
            q = [W.pt(x, float(W.le(x))-.012, -1, 0) for x in np.linspace(xa, xb, 7)]; p.h(facing(sheet([[a+[0, h, .034-abs(h)*.25] for a in q] for h in (-.055, 0, .075)]), (0, 0, 1)), None, 'wingInR', tag=22); p.h(tube([q[0]+[0, -.062, .02]]+[a+[0, -.064, .028] for a in q]+[q[-1]+[0, -.062, .02], q[-1]+[0, .08, .012]]+[a+[0, .083, .012] for a in q[::-1]]+[q[0]+[0, .08, .012], q[0]+[0, -.062, .02]], .012, 6, False), 'upper', 'wingInR')
        for x in np.linspace(9.6, 14.2, 2): pass
        p.w(tube([(x_, float(W.at(abs(x_), float(W.le(abs(x_)))-.30, -1))-d, float(W.le(abs(x_)))-.30+dz) for x_, d, dz in ((-13.4, .0, 0), (-13.4, .10, .02), (-13.4, .11, .50))], .012, 8), 'metal', 'wingOutL', tag=7)
    p.lights(W, 15.0); p.stab(S); p.fin(F, dorsal=(.15, -5.02, .86, .075, 1.35), B=BODY)
    # the tail gunner's hood, and the Cheyenne turret's end that turns with his guns
    p.fuselage(HOODT, chart='hoodt', seg='tail', gap=.18, nq=30, cap=False)
    for z0, z1 in ((-9.40, -9.00), (-9.88, -9.48)): p.window(rounded(z0, z1, 2.36, 2.68, .03), 'side', .022, only=('hoodt',))
    p.window([(.025, 2.42), (.20, 2.42), (.20, 2.70), (.025, 2.70)], 'back', .024, only=('hoodt',)); p.fuselage(TAIL, chart='tailt', seg='tail', gap=.10, nq=30, cap=False)
    for x in (-.115, .115): p.fifty((x, 1.95, -11.40), .95, 'gun_tail', (0, 0, -1), jacket=False, r=.024); p.w(lathe([(0, .10), (.075, .09), (.085, 0), (.06, -.14), (.03, -.16)], (x, 1.95, -11.52), 'z', 14), 'gunmetal', 'gun_tail', 50)
    p.turret('tail', (0, 1.95, -11.15), PI, 1.25, dict(y=.05, z=-1.62, scale=.72, pose='kneeling', fixed=True))
    if p.hi: p.w(lathe([(0, .012), (.035, .008), (.045, -.02), (.045, -.12)], (0, 2.36, -10.66), 'z', 12), 'gunmetal', 'gun_tail')
    # the chin: Bendix's, a drum under the bombardier with two fifties in its cheeks
    c = A([0, .93, 9.93]); T = lathe([(0, -.35), (.20, -.345), (.33, -.29), (.415, -.17), (.44, .0), (.44, .22), (.43, .36), (0, .36)], (0, 0, 0), 'y', 36 if p.hi else 12)*[1, 1, 1.12]+c; p.w(T, 'upper', 'gun_chin', 50); p.turret('chin', c, 0., 1.35)
    for x in (-.225, .225):
        p.fifty((x, .80, 10.25), .88, 'gun_chin', (0, 0, 1)); p.w(lathe([(.06, .10), (.105, .02), (.115, -.12), (.08, -.20)], (x, .80, 10.30), 'z', 16), 'upper', 'gun_chin', 60)
        if p.hi: p.w(facing(sheet(A([[(x+.03, .80-.09, 10.36), (x+.03, .80+.17, 10.32)], [(x-.03, .80-.09, 10.36), (x-.03, .80+.17, 10.32)]])), (0, 0, 1)), None, 'gun_chin', tag=22)
    p.w(lathe([(.46, .40), (.50, .30), (.485, .16), (.45, .15)], (0, 0, 0), 'y', 36 if p.hi else 12)*[1, 1, 1.14]+c, 'upper', 'body', 60)
    # the upper: Sperry's, its glass between the armoured cheeks
    c = A([0, 3.42, 5.84]); p.turret('dorsal', c, PI, 1.30, dict(y=-.74, z=-.12, scale=.86, pose='gunner')); p.dome('dorsal', c, [(.44, -.06), (.445, .10), (.43, .24), (.375, .36), (.26, .435), (.12, .465), (0, .470)], bars=(.42, -.42, PI-.42, PI+.42, PI/2, -PI/2), rings=(.10, .36), r=.012)
    p.w(lathe([(.42, -.30), (.50, -.10), (.515, .0), (.47, .055), (.445, .05)], c, 'y', 36 if p.hi else 12), 'upper', 'body', 60)
    for x in (-.30, .30):
        p.fifty((x, 3.62, 5.46), .98, 'gun_dorsal', (0, 0, -1), jacket=True); p.w(box((x, 3.60, 5.76), (.115, .18, .62)), 'gunmetal', 'gun_dorsal', tag=7)
        if p.hi: p.w(box((x*1.12, 3.56, 5.72), (.05, .32, .70), .2), 'upper', 'gun_dorsal')
    # the ball under her, the man in it curled round his sight: guns as they lie, level and aft
    c = A([0, .64, 0]); p.turret('ball', c, PI, 1.25); a = np.linspace(-PI/2, PI/2, 13); T = lathe([(max(.555*math.cos(t), 0), .555*math.sin(t)) for t in a], c, 'x', 36 if p.hi else 12); p.w(T, 'ballm', 'gun_ball', 60)
    if p.hi:
        p.w(facing(fan(c+[0, 0, -.562], [c+[.20*math.cos(t), .20*math.sin(t), -.525] for t in np.linspace(0, 2*PI, 25)]), (0, 0, -1)), None, 'gun_ball', tag=2); p.w(tube([c+[.205*math.cos(t), .205*math.sin(t), -.528] for t in np.linspace(0, 2*PI, 29)], .015, 6, False), 'frame', 'gun_ball')
        for x in (-.245, .245): p.w(tube([c+[x, .56*math.cos(.98*math.asin(min(1, abs(x)/.56)))*math.sin(t), .56*math.cos(.98*math.asin(min(1, abs(x)/.56)))*math.cos(t)] for t in np.linspace(0, 2*PI, 41)], .012, 6, False), 'frame', 'gun_ball')
        for sx in (-1, 1): p.w(beam((sx*.57, 1.30, 0), (sx*.57, .52, 0), (sx, 0, 0), .17, .05), 'upper', 'body'); p.w(lathe([(0, .05), (.10, .045), (.12, 0), (0, 0)], (0, 0, 0), 'x', 18)*[sx, 1, 1]+[sx*.575, .64, 0], 'gunmetal', 'body')
        p.w(lathe([(.60, .10), (.66, .03), (.64, -.02), (.58, -.03)], (0, .72, 0), 'y', 40), 'upper', 'body', 60)
    for x in (-.33, .33): p.fifty((x, .64, -.40), .86, 'gun_ball', (0, 0, -1), jacket=True)
    # a gun a side at her waist, and one in each cheek
    m = lambda T: T
    if p.hi:
        for sx in (-1, 1): p.fifty((sx*1.02, 1.98, -2.62), 1.0, 'body', (sx*.72, -.10, -.55)); p.fifty((sx*.72, 2.06, 9.95), .92, 'body', (sx*.42, -.04, 1)); p.w(lathe([(.05, .02), (.10, 0), (.11, -.05)], (0, 0, 0), 'y', 14)+[sx*1.0, 1.78, -2.55], 'metal', tag=7)
    # her astrodome, aerials, the loop's teardrop, drift meter and lights
    if p.hi:
        p.w(lathe([(.275, -.06), (.27, .06), (.225, .15), (.14, .215), (.06, .24), (0, .245)], (0, 2.86, 9.10), 'y', 28), None, 'body', 70, 2); p.w(tube([(.275*math.cos(t), 2.87, 9.10+.275*math.sin(t)) for t in np.linspace(0, 2*PI, 33)], .014, 6, False), 'frame')
        p.loft([(6.84, 0, .40, .02, .02), (6.72, 0, .40, .085, .085), (6.55, 0, .40, .105, .105), (6.3, 0, .40, .085, .085), (6.02, 0, .40, .03, .03)], 'gunmetal', half=False); p.mast((0, .70, 6.52), (0, .49, 6.52), .15, .04)
        p.mast((0, 2.9, -1.08), (0, 3.90, -1.08), .085, .028); p.wire((0, 3.89, -1.08), (0, 5.82, -7.02)); p.wire((.78, 2.50, 1.82), (0, 5.80, -7.02)); p.w(tube([(0, 2.74, 9.62), (0, 3.09, 9.70), (0, 3.09, 9.70)], .016, 6), 'metal'); p.w(tube([(-.22, 3.11, 9.66), (.22, 3.11, 9.66)], .010, 6), 'metal'); p.w(box((0, 3.11, 9.68), (.03, .03, .5)), 'metal')
        for z, l in ((2.0, .42), (.95, .5)): p.w(tube([(0, float(BODY.top(z))-.02, z), (0, float(BODY.top(z))+l, z+.10*(1 if z > 1.5 else -3))], .012, 6), 'metal')
        p.w(lathe([(0, .035), (.045, .025), (.06, 0)], (0, 3.415, 4.55), 'y', 12), 'pane', tag=2); p.w(lathe([(0, -.035), (.05, -.02), (.06, 0)], (0, .669, 1.9), 'y', 12), 'red', tag=2)
        for x in (-.30, .30): p.w(tube([(x, 1.35, 9.35), (x*1.02, 1.12-.05, 9.4), (x*1.02, 1.00, 9.72)], .014, 8), 'metal', tag=7)      # pitot masts
        # her tail wheel, drawn up but standing out of her
        p.wheel((0, 1.03, -5.86), .30, .095, 'tail', half=False)
    p.meta.update(place=(.75, .42), span=31.62, length=22.66, mid=0, tip=(15.6, 2.6, 3.4), cuts=dict(root=ROOT, clip=CLIP, tail=-5.20, y=1.7, z=3.4, ty=2.0), nose=(0, 1.94, 11.1), exhaust=[], gloss=.62, eye=(.42, 2.9, 7.0),
        rack=[(sx*.47, y, z) for y in (2.22, 1.72, 1.22) for z in (4.42, 3.18) for sx in (1, -1)], bomb=dict(len=1.16, r=.18))
ALU = hx(0xa3a7a8)
def plates(k, u, v, us, vs, amount=.065, seed=3):
    """Bare metal: every sheet its own shade, as they came from the mill."""
    i, j = np.searchsorted(np.sort(us), u), np.searchsorted(np.sort(vs), v); h = ((i*7349+j*9151+seed*577) % 101)/100.; k.c = k.c*(1+(h-.5)*2*amount)[:, None]
STAR = dict(blue=hx(0x1b2a45))
class Paint(sk.Paint):
    UP, LOW = ALU, ALU; OD = hx(0x3b3e30); BLADE = hx(0x1d1d1f); TIP = hx(0xd0a22a); TIPW = .10; SW = dict(cowl=hx(0x8d9192), bay=hx(0x8c9091), hub=hx(0x74777a), frame=hx(0x8a8e90), gunmetal=hx(0x34363a), ballm=hx(0x9a9ea0), pane=hx(0x33444c))
    frames = (10.44, 9.85, 9.35, 8.40, 7.95, 6.55, 5.10, 4.3, 3.6, 2.62, 1.55, .58, -.55, -1.55, -2.0+.06, -3.24, -4.2, -5.20, -6.1, -7.0, -7.9, -8.8, -9.7, -10.3); stringers = ((-1.30, -10, 7.2), (-.72, -10.2, 10.3), (-.18, -10.2, 10.3), (.42, -10.2, 10.3), (1.0, -10, 10.3)); belts = (10.1, 9.6, 8.9, 8.1, 7.5, 7.0, 6.0, 5.5, 4.7, 3.95, 3.1, 2.1, 1.05, 0, -1.0, -2.6, -3.7, -4.7, -5.6, -6.55, -7.4, -8.3, -9.2, -10)
    boxes = ((-4.92, -4.18, .02, .80), (8.35, 8.98, .55, 1.05), (5.35, 5.75, .3, .6)); wear = .7
    def on_fus(s, k):
        plates(k, k.z, k.v, s.frames, (-1.3, -.72, -.18, .42, 1.0)); s.fuselage(k); g = 1 if not k.right else -1
        k.mix(s.OD, k.edge(np.maximum(np.abs(k.x)-.42-.0*k.z, np.maximum(8.02-k.z, 2.4-k.y)), .02)); k.mix(s.OD, k.edge(np.maximum(np.abs(k.x)-.50, np.maximum(np.maximum(6.3-k.z, k.z-7.6), 3.1-k.y)), .02))
        sk.star(k, k.t-4.55*g, k.y-1.80, .46, bars=True, **STAR); k.mix(sk.SOOT, sk.stamp(CODE, k.t-3.55*g, k.y, .62, .02*g, 1.83) if False else 0*k.x)
        d = np.maximum(np.abs(k.z+4.55)-.37, np.abs(k.y-1.42)-.62); k.line(d, k.y < 2.1); s.soot(k, 9.9, 2.0, .05, .4, 0, .05, amount=.35); s.soot(k, -2.6, 2.0, .10, .8, 0, .06, amount=.4)
        k.mix(hx(0xb7281f), k.edge(np.maximum(np.abs(k.z-8.24)-.012, np.abs(k.y-1.7)-1.05))*.85)       # the line of her airscrews
    def on_hoodt(s, k): k.rivets(k.z+9.44, k.v, off=0); k.seam(k.z+8.95, k.v); k.seam(k.z+9.94, k.v)
    def on_tailt(s, k): k.seam(k.z+11.0, k.v); s.soot(k, -11.2, 1.95, .06, .4, amount=.5)
    def nacs(s, k, z, y, x):
        plates(k, k.z, k.v, (z-1.7, z-2.4, z-3.2), (-.7, 0, .7)); [k.seam(k.z-q, k.v) for q in (z-1.7, z-2.4, z-3.2)]; [k.line(k.v-v, k.z > z-3.2) for v in (-.75, 0, .75)]; s.soot(k, z-1.2, y-.62, .16, 2.2, 0, .05, amount=.9); k.mix(s.OD, k.edge(np.maximum(y+.36-k.y, 0*k.z-1), .02)*(k.x < x+.0)*1.)
    def on_nac(s, k): s.nacs(k, IZ, IY, IX)
    def on_nacO(s, k): s.nacs(k, OZ, OY, OX)
    def on_cowl(s, k):
        k.c[:] = ALU; z = np.where(k.x > 4.8, k.z-OZ, k.z-IZ); k.seam(z+.62, k.v); k.seam(z+.10, k.v); [k.line(k.v-v) for v in (-1.0, -.33, .33, 1.0)]; k.mix(hx(0xb08a1e), k.edge(np.abs(z+.05)-.055))
        y = np.where(k.x > 4.8, OY, IY); x0 = np.where(k.x > 4.8, OX, IX); k.mix(s.OD, k.edge(np.maximum(y+.36-k.y, k.x-x0), .02))
    def on_wingU(s, k): plates(k, k.x, (W.le(np.clip(k.x, ROOT, 15.7))-k.z)/np.maximum(W.ch(np.clip(k.x, ROOT, 15.7)), .1), np.arange(1.5, 16, 1.55), (.13, .37, .62)); s.surf(k, W, True, ribs=np.arange(1.9, 15, .46), ail=(9.05, 14.4, AIL)); s.tread(k, 1.45, 2.0, 1.6, 5.6); [k.box(k.x, k.z, *b) for b in ((3.9, 5.2, 3.5, 4.6), (7.4, 8.6, 3.6, 4.6), (4.2, 5.2, 2.5, 3.3))]; sk.star(k, k.x-11.65, k.z-3.55, .72, bars=True, **STAR) if not k.right else None; s.boot(k, W, 1.6, 15)
    def on_wingL(s, k):
        plates(k, k.x, (W.le(np.clip(k.x, ROOT, 15.7))-k.z)/np.maximum(W.ch(np.clip(k.x, ROOT, 15.7)), .1), np.arange(1.5, 16, 1.55), (.13, .37, .62)); s.surf(k, W, False, ribs=np.arange(1.9, 15, .46), ail=(9.05, 14.4, AIL), flap=(1.5, 8.95, FLAP)); sk.star(k, k.x-11.65, k.z-3.55, .72, bars=True, **STAR) if k.right else None; s.boot(k, W, 1.6, 15)
        for x in (IX, OX): k.streak += np.exp(-((k.x-x)/.22)**2)*np.clip((5.2-k.z)/.8, 0, 1)*.8
    def boot(s, k, W, a, b, w=.17):
        """Goodrich's rubber along her leading edges."""
        q = W.le(np.clip(k.x, W.root, W.tip-.01))-k.z; k.mix(hx(0x232324), k.edge(np.maximum(q-w, np.maximum(a-k.x, k.x-b)))) 
    def on_stabU(s, k): plates(k, k.x, k.z, np.arange(.5, 6, 1.1), (-7.4,)); s.stab(k, S, True, [(0, -7.86), (7, -7.74)], ribs=.42); s.boot(k, S, .7, 5.6, .12)
    def on_stabL(s, k): plates(k, k.x, k.z, np.arange(.5, 6, 1.1), (-7.4,)); s.stab(k, S, False, [(0, -7.86), (7, -7.74)], ribs=.42); s.boot(k, S, .7, 5.6, .12)
    def on_fin(s, k):
        plates(k, k.y, k.z, (3.6, 4.65, 5.7), (-7.6, -6.7)); s.fin(k, F, [(2.4, -8.52), (6.2, -8.93), (7, -9)], ribs=.40); g = 1 if not k.right else -1; k.mix(sk.SOOT, sk.stamp(NUM, k.t-7.55*g, k.y, .34, 0, 4.42)); d = np.maximum(-(k.y-5.02), np.abs(k.t-7.95*g)*.866+(k.y-5.02)*.5-.40); k.mix(sk.SOOT, k.edge(d)); k.mix(hx(0xe9e6da), sk.stamp(sk.text_mask('J', squeeze=.9), k.t-7.95*g, k.y, .30, 0, 5.22)); s.boot(k, _F, 0, 0) if False else None
    def on_dorsal(s, k): k.seam(k.z+1.6, k.v); k.seam(k.z+3.2, k.v)
CODE = sk.text_mask('XK', squeeze=.8); NUM = sk.text_mask('297431', squeeze=.8)

# ---- what a man walks through ----
import cabin as cb
from cabin import Cabin, CabinPaint
class Inside:
    """Her inside, off photographs of preserved B-17Gs and the erection manual's layout: bombardier and navigator in the
    nose, the flight deck over the crawlway, the upper turret's column, the bay with its catwalk, the wireless room, the
    ball's well, the waist and the crawl to the tail."""
    PLANE = Cabin; SIZE = 2048; INFO = {}; FINE = cb.FINE; OWN = {}
    class Paint(CabinPaint):
        LIN = hx(0x8b8f8c); FLOOR = hx(0x84704c); WALL = hx(0x7f8481); frames = BF = tuple(z for z in np.arange(-8.6, 10.4, .50)); stringers = (-1.3, -.9, -.5, -.1, .3, .7, 1.1); SW = dict(rib=hx(0x878b88), frame=hx(0x5a6340))
        def zone(s, k):      # her nose and flight deck were painted, the rest left in bare metal
            if k.chart != 'floor': k.mix(hx(0x55603f), k.edge(5.02-k.z, .02))
    @staticmethod
    def build(p):
        p.meta['place'] = (.75, .42); B = BODY; windows(p); DECK, NOSEF, BAYF, RADF, WAIF = 1.95, 1.30, 1.02, 1.32, .94; low = lambda z: DECK if 5.2 < z < 8.36 else (RADF if .55 < z < 2.55 else -9.) if z > 0 else -9.
        p.lining(B, -8.50, 10.40, nq=56); zs = [z for z in np.arange(-8.10, 10.3, .50) if not (abs(z+5.18) < .12 or abs(z-5.06) < .15 or abs(z-2.56) < .12 or abs(z-.56) < .12 or abs(z-8.42) < .12)]; p.frames(B, zs, .055, .026); p.stringers(B, (.18, .36, .54, .74, .92, 1.10, 1.28, 1.46, 1.66), -8.4, 10.3)
        bh = lambda z, d, **k: p.bulkhead(B, z, d, stiff=(.30, .62, .92), **k)
        # --- the nose: bombardier at his sight on a stool, the navigator's table along her port side
        p.floor(8.44, 10.40, [(8.44, NOSEF), (10.40, NOSEF+.06)], lambda z: float(B.side(z, NOSEF+.02))-.06); bh(8.42, (.36, .98, 2.05), chart='bulkF')
        p.lay(lambda: p.table(1.15, .46, .66, lamp=True), (.60, NOSEF, 9.22), PI/2+PI); p.sit((-.02, NOSEF+.46, 9.05), PI/2, 'seated', .92, 'navigator'); p.lay(lambda: p.stool(.40, False, r=.16), (-.02, NOSEF, 9.05)); p.lay(lambda: p.stool(.30, True, r=.17), (0, NOSEF+.03, 9.92)); p.sit((0, NOSEF+.36, 9.80), 0, 'seated', .88, 'bombardier')
        def norden():
            p.w(box((0, .10, 0), (.30, .16, .30), .1), 'black', 'in'); p.w(lathe([(0, .30), (.075, .29), (.085, .24), (.085, .10), (.11, .06), (.11, 0), (0, 0)], (0, .12, .02), 'y', 20), 'black', 'in', 50); p.w(tube([(0, .33, .02), (0, .46, -.08), (0, .47, -.09)], [.028, .024, .030], 10), 'black', 'in'); [p.knob((x, .12, -.15), .022, .03, (0, 0, -1), 'chrome') for x in (-.09, 0, .09)]; p.w(tube([(.15, .1, .05), (.22, .1, .05)], .04, 14), 'gun', 'in'); p.dial((0, .19, -.152), .024, 'compass', (0, 0, -1)); p.w(tube([(0, 0, 0), (0, -.42, 0)], .05, 12), 'metal', 'in')
        p.lay(norden, (0, NOSEF+.46, 10.36))
        p.lay(lambda: p.panel(.30, .36, [(-.07, .10, .044, 'speed'), (.07, .10, .044, 'alt'), (-.07, -.02, .040, 'temp'), (.07, -.02, .040, 'clock')], toggles=[(x, -.12) for x in np.linspace(-.10, .10, 6)], cards=[(0, -.155, .16, .03, 'plate')]), (.60, 1.95, 10.02), PI+.62); p.lay(lambda: p.panel(.20, .42, [(0, .13, .040, 'amps')], toggles=[(x, y) for x in (-.06, -.02, .02, .06) for y in (.02, -.05)], knobs=[(-.05, -.14), (.05, -.14)]), (.62, 1.68, 9.72), -PI/2)
        for sx in (1, -1): p.lay(lambda: p.browning(), (sx*.62, 2.06, 9.78), math.atan2(sx*.42, 1), -.04); p.lay(lambda: p.ammo(.30, .24, .20), (sx*.60, NOSEF+.02, 10.0) if sx < 0 else (.62, NOSEF, 9.98), 0); p.chute([(sx*.60, NOSEF+.26, 10.0), (sx*.66, 1.75, 9.92), (sx*.60, 2.02, 9.66)], .08, .02)
        p.lay(lambda: p.radio(.34, .22, .24, 'recv'), (-.62, 1.98, 9.16), PI/2); p.w(box((-.72, 1.96, 9.16), (.30, .02, .40)), 'seat', 'in'); p.lay(lambda: p.dial((0, 0, 0), .10, 'compass'), (-.70, 1.72, 8.86), PI/2); p.lay(p.lampbox, (.32, 2.70, 8.80)); p.lay(p.extinguisher, (-.66, NOSEF, 8.62), PI/2); p.lay(p.pack, (-.55, NOSEF, 9.35), PI/2)
        p.lay(lambda: p.bottle(.5, .07), (-.60, 1.45, 8.92), PI/2)
        # --- the crawlway beneath the flight deck, and the steps up out of it
        cw = lambda z: .98; p.floor(7.10, 8.42, .985, .46); p.floor(6.55, 7.10, .985, .46)
        for i in range(4): y = 1.03+.235*i; p.w(box((0, y+.10, 7.02-.115*i), (.42, .022, .13)), 'seat', 'in'); 
        for x in (-.225, .225): p.w(beam((x, 1.0, 7.12), (x, DECK-.03, 6.62), (x, 0, 0), .10, .012), 'seat', 'in')
        for sx in (1, -1): p.w(facing(sheet([[(sx*.50, .99, z), (sx*.50, DECK-.03, z)] for z in (5.2, 6.8, 8.40)]), (-sx, 0, 0)), 'rib', 'in'); [p.w(beam((sx*.498, 1.0, z), (sx*.498, DECK-.03, z), (-sx, 0, 0), .035, .02), 'rib', 'in') for z in np.arange(5.6, 8.3, .45)]; [p.lay(lambda: p.bottle(.62, .085), (sx*.40, y_, 7.85), PI/2) for y_ in (1.14, 1.34)]
        p.w(facing(sheet([[(x, DECK-.026, z) for x in (-.5, .5)] for z in (7.34, 8.40)]), (0, -1, 0)), 'rib', 'in')
        # --- the flight deck
        half = lambda z: float(B.side(z, DECK+.02))-.06; p.floor(5.10, 6.60, DECK, half); p.floor(6.60, 7.34, DECK, half, x0=.25); p.floor(7.34, 8.40, DECK, half)
        for sx, nm in ((1, 'pilot'), (-1, 'copilot')): p.lay(lambda: p.pilotseat(), (sx*.50, DECK, 7.02)); p.lay(lambda: p.yoke(.70, .06, .165), (sx*.50, DECK, 7.60)); p.lay(p.pedals, (sx*.50, DECK, 7.98), 0, .15); p.sit((sx*.45, DECK+.45, 7.00), 0, 'pilot', .95, nm)
        d = [(-.40, .07, .044, 'speed'), (-.28, .07, .044, 'turn'), (-.16, .07, .044, 'climb'), (-.40, -.05, .044, 'alt'), (-.28, -.05, .044, 'gyro'), (-.16, -.05, .044, 'horizon'), (-.02, .075, .036, 'compass'), (.09, .075, .036, 'mani'), (.19, .075, .036, 'mani'), (.29, .075, .036, 'tach'), (.39, .075, .036, 'tach'), (-.02, -.035, .034, 'suck'), (.09, -.035, .034, 'press'), (.18, -.035, .034, 'press'), (.27, -.035, .034, 'temp'), (.36, -.035, .034, 'temp'), (.44, -.035, .030, 'clock')]
        p.lay(lambda: p.panel(1.12, .36, [(-x, y, r, k) for x, y, r, k in d], toggles=[(x, -.145) for x in np.linspace(-.45, .45, 16)], cards=[(.50, .06, .05, .05, 'warn'), (-.50, .06, .05, .05, 'warn')], chop=.09), (0, 2.62, 7.96), PI, .16)
        p.w(facing(sheet([[(x, 2.815-.05*(x/.6)**2+.0, 7.93), (x, 2.845-.05*(x/.6)**2, 7.78)] for x in np.linspace(-.60, .60, 13)]), (0, 1, 0)), 'leatherette', 'in'); p.w(facing(sheet([[(x, 2.812-.05*(x/.6)**2, 7.93), (x, 2.838-.05*(x/.6)**2, 7.78)] for x in np.linspace(-.60, .60, 13)]), (0, -1, 0)), 'leatherette', 'in')
        p.lay(lambda: p.quadrant(.30, .50, .44, [(x, 'black') for x in (-.12, -.07, -.02, .03)]+[(.08, 'red'), (.12, 'red')], top=np.linspace(-.12, .12, 7)), (0, DECK, 7.66)); p.w(box((0, 2.44, 7.82), (.28, .10, .02)), 'panel', 'in')
        p.lay(lambda: p.panel(.44, .30, [(-.12, .08, .034, 'freq'), (.12, .08, .034, 'freq'), (0, .08, .034, 'tune')], toggles=[(x, y) for x in np.linspace(-.17, .17, 8) for y in (-.02, -.08)], cards=[(0, -.12, .2, .03, 'plate')]), (0, 3.255, 7.18), 0, -PI/2+.05)
        for sx in (1, -1): p.lay(lambda: p.panel(.40, .22, [(-.12, .02, .038, 'oxy'), (.0, .02, .032, 'amps')], toggles=[(x, -.07) for x in np.linspace(-.14, .14, 7)], knobs=[(.12, .03, .02)]), (sx*.98, 2.52, 7.25), -sx*PI/2, .25); p.lay(p.lampbox, (sx*.30, 3.31, 6.35)); p.hose(p, (sx*.96, 2.45, 7.1), (sx*.62, 2.75, 7.05)) if False else p.hose((sx*.95, 2.44, 7.12), (sx*.66, 2.62, 7.02), .10)
        p.lay(p.extinguisher, (.82, DECK, 6.25), PI/2); p.lay(p.pack, (-.78, DECK, 6.22), PI/2); p.lay(lambda: p.ammo(.26, .30, .44, 'seat'), (-.78, DECK, 5.60)); p.lay(lambda: p.ammo(.26, .30, .44, 'seat'), (.78, DECK, 5.60)); [p.lay(lambda: p.bottle(.46, .072), (sx*.88, y_, 6.55), PI/2) for sx in (1, -1) for y_ in (2.20, 2.38)]
        # --- the upper turret, its column and the rings he stood in
        t = 5.84; p.w(lathe([(.46, 3.33), (.52, 3.33), (.52, 3.24), (.46, 3.24), (.46, 3.33)], (0, 0, t), 'y', 36), 'metal', 'in', 40, 7); p.w(lathe([(.445, 3.23), (.475, 3.23), (.475, 3.17), (.445, 3.17), (.445, 3.23)], (0, 0, t), 'y', 36), 'black', 'in', 40)
        for a in (PI/4, 3*PI/4, -PI/4, -3*PI/4): p.w(tube([(.45*math.sin(a), 3.18, t+.45*math.cos(a)), (.40*math.sin(a), 2.55, t+.40*math.cos(a)), (.32*math.sin(a), DECK+.13, t+.32*math.cos(a))], .016, 8), 'metal', 'in', 60, 7)
        p.w(lathe([(0, .135), (.34, .135), (.36, .12), (.36, .10), (0, .10)], (0, DECK, t), 'y', 30), 'seat', 'in', 30); p.w(tube([(0, DECK, t), (0, DECK+.10, t)], .07, 14), 'black', 'in'); [p.lay(lambda: p.browning(False), (x, 3.60, t+.05), PI) for x in (-.30, .30)]
        p.lay(lambda: p.ammo(.16, .34, .40, 'seat'), (-.32, 2.62, t+.10)); p.lay(lambda: p.ammo(.16, .34, .40, 'seat'), (.32, 2.62, t+.10)); p.chute([(.32, 2.97, t+.10), (.36, 3.2, t+.12), (.30, 3.46, t+.0)], .08, .02); p.chute([(-.32, 2.97, t+.10), (-.36, 3.2, t+.12), (-.30, 3.46, t+.0)], .08, .02); p.lay(lambda: p.radio(.20, .20, .22, 'box', feet=False), (0, 3.22, t-.24))
        # --- the bay: a foot's breadth of catwalk between her racks
        bh(5.06, (.30, BAYF, 2.75), chart='bulkF'); bh(2.56, (.30, BAYF, 2.70)); p.w(box((0, BAYF-.02, 3.81), (.30, .035, 2.44), .1), 'rack', 'in'); p.w(box((0, .84, 3.81), (.09, .30, 2.44), .06), 'rack', 'in')
        for i in range(4): p.w(box((0, BAYF+.18*(i+1)+.0, 5.12+.10*(i+.5)), (.44, .022, .11)), 'seat', 'in')
        for z in (4.86, 4.02, 3.60, 2.78):
            for x in (.255, .665): p.bombrack(x, z, .92 if x < .4 else 1.02, 2.80 if x < .4 else 2.66, hooks=(1.42, 1.92, 2.42))
            p.h(beam((.24, 2.76, z), (.70, 2.62, z), (0, 1, 0), .06, .02), 'rack', 'in')
        for x in (-.17, .17): p.w(tube([(x, 1.98, 4.95), (x, 1.94, 3.8), (x, 1.98, 2.66)], .008, 6, False), 'strap', 'in')
        for q, r, sw in ((.42, .018, 'yellow'), (.47, .012, 'metal'), (.52, .012, 'metal')): p.along(B, q, 2.7, 4.95, r, sw, .10)
        # --- the wireless room: his table to port, the sets on it, the gun overhead
        p.floor(.56, 2.56, RADF, lambda z: float(B.side(z, RADF+.02))-.06); p.lay(lambda: p.table(.62, .48, .72, chart=False, lamp=True), (.72, RADF, 1.95), PI); p.lay(lambda: p.radio(.42, .27, .30, 'recv'), (.72, RADF+.735, 2.02), PI); p.lay(lambda: p.radio(.40, .22, .26, 'recv'), (.70, RADF+1.02, 2.05), PI); p.lay(lambda: p.stool(.44), (.70, RADF, 1.42)); p.sit((.70, RADF+.50, 1.42), 0, 'seated', .95, 'wireless operator')
        p.w(tube([(.50, RADF+.74, 1.76), (.50, RADF+.765, 1.76)], .022, 10), 'black', 'in'); p.w(beam((.50, RADF+.765, 1.80), (.50, RADF+.775, 1.70), (0, 1, 0), .018, .006), 'brass', 'in')
        for i, (y, k, w) in enumerate(((RADF+.10, 'xmit', .52), (RADF+.48, 'xmit', .52), (RADF+.86, 'xmit', .46))): p.lay(lambda: p.radio(w, .33, .28, k), (-.78, y, 1.92), PI/2); p.w(box((-.80, y-.012, 1.92), (.32, .018, .60)), 'seat', 'in')
        p.lay(lambda: p.stool(.42), (-.60, RADF, .98), PI/2); p.lay(p.extinguisher, (.88, RADF, .82), -PI/2); p.lay(p.pack, (.72, RADF, .80), PI) if False else 0; p.lay(lambda: p.ammo(.32, .28, .36), (-.34, RADF, .78)) if False else 0
        bh(.56, (.30, RADF-.18, 2.75))
        p.lay(lambda: p.browning(), (0, 2.80, .95), PI, .18); [p.w(tube([(x, 2.92, .80), (0, 2.78, .95)], .012, 6), 'metal', 'in') for x in (-.30, .30)]; p.lay(p.lampbox, (.0, float(B.top(2.2))-.05, 2.2))
        # --- the ball turret's well: its ring, its column up to her spine, the gear that turned it
        p.floor(-1.05, .56, WAIF, lambda z: float(B.side(z, WAIF+.02))-.06, x0=.58); p.w(lathe([(.585, .04), (.64, .04), (.64, -.02), (.585, -.02), (.585, .04)], (0, WAIF, 0), 'y', 40), 'metal', 'in', 40, 7)
        for (za, zb) in ((.56, .60), (-1.05, -.60)): p.floor(min(za, zb), max(za, zb), WAIF, .60) if abs(za-zb) > .1 else 0
        a = np.linspace(0, PI/2, 8); p.w(lathe([(.545*math.cos(t), .545*math.sin(t)) for t in a], (0, .72, 0), 'y', 32), 'grey', 'in', 60); p.w(tube([(0, 1.24, 0), (0, 2.83, 0)], [.050, .045], 14), 'metal', 'in', 60, 7); p.w(beam((-.42, 1.30, 0), (.42, 1.30, 0), (0, 1, 0), .16, .05), 'gun', 'in'); [p.w(beam((x*.42, 1.30, 0), (x*.60, .98, 0), (x, 0, 0), .16, .04), 'gun', 'in') for x in (-1, 1)]; p.w(lathe([(0, .0), (.16, .0), (.17, -.05), (.10, -.12), (.05, -.14)], (0, 2.86, 0), 'y', 20), 'metal', 'in')
        p.lay(lambda: p.radio(.22, .24, .22, 'box', feet=False), (0, 1.62, -.16), PI); p.lay(lambda: p.ammo(.28, .30, .30, 'seat'), (.0, 1.36, .19)) if False else 0; [p.lay(lambda: p.bottle(.50, .07), (sx*.84, y_, .22), PI/2) for sx in (1, -1) for y_ in (1.42, 1.60)]
        # --- the waist: a gun a side, belts up out of their boxes
        p.floor(-5.16, -1.05, [(-5.16, 1.22), (-3.4, WAIF+.01), (-1.05, WAIF)], lambda z: float(B.side(z, .98 if z > -4 else 1.12))-.06)
        for sx, yaw in ((1, math.atan2(.72, -.55)), (-1, math.atan2(-.72, -.55))):
            p.lay(lambda: p.browning(), (sx*.93, 1.98, -2.56), yaw, -.08); p.w(tube([(sx*.96, 1.66, -2.56), (sx*.95, 1.94, -2.56)], .022, 10), 'metal', 'in'); p.w(beam((sx*.97, 1.67, -2.10), (sx*.97, 1.67, -3.05), (0, 1, 0), .06, .03), 'metal', 'in')
            p.lay(lambda: p.ammo(.24, .44, .40), (sx*.72, WAIF, -1.75)); p.chute([(sx*.72, WAIF+.45, -1.75), (sx*.74, 1.78, -1.85), (sx*.82, 2.02, -2.22), (sx*.88, 2.0, -2.42)], .085, .022); p.sit((sx*.25, WAIF, -1.98), math.atan2(sx*.72, -.42), 'waist', .90, 'waist gunner'); p.lay(lambda: p.bottle(.46, .07), (sx*.74, 1.42, -3.62), PI/2); p.lay(lambda: p.bottle(.46, .07), (sx*.74, 1.60, -3.62), PI/2); p.lay(lambda: p.box_(.14, .18, .06, knobs=2), (sx*.93, 1.95, -1.75), -sx*PI/2)
        p.w(box((0, WAIF+.012, -2.6), (.9, .012, 1.3), .02), 'leatherette', 'in'); p.lay(p.extinguisher, (-.58, 1.09, -4.3), PI/2); p.lay(p.pack, (.56, 1.07, -4.2), -PI/2); p.lay(p.pack, (.55, 1.30, -4.2), -PI/2+.2); p.lay(p.pack, (-.56, 1.16, -4.75), PI/2)
        [p.lay(p.lampbox, (.12, float(B.top(z))-.055, z)) for z in (-1.6, -3.9)]
        # her entrance door aft on the starboard side, shut
        for z in (-4.92, -4.18): P = [(-(float(B.side(z, y))-.062), y, z) for y in np.linspace(1.28, 2.20, 6)]; p.w(tube(P, .012, 6), 'frame', 'in')
        p.w(tube([(-(float(B.side(-4.3, 1.75))-.09), 1.70, -4.30), (-(float(B.side(-4.3, 1.75))-.09), 1.80, -4.30)], .012, 8), 'chrome', 'in', tag=7)
        # --- past the tail wheel to the gunner on his knees
        bh(-5.18, (.27, 1.24, 2.40)); p.floor(-8.45, -5.18, [(-8.45, 1.62), (-6.6, 1.52), (-5.18, 1.22)], lambda z: .30); p.w(lathe([(0, .10), (.30, .10), (.33, .06), (.33, -.06), (.30, -.10), (0, -.10)], (0, 1.28, -5.95), 'x', 28), 'tyre', 'in', 60) if False else 0
        p.w(tube([(-.36, 1.50, -5.75), (-.30, 2.05, -5.62), (.30, 2.05, -5.62), (.36, 1.50, -5.75)], .025, 8), 'metal', 'in', 60, 7)
        for x in (-.36, .36): p.lay(lambda: p.ammo(.10, .30, .90, 'seat'), (x, 1.62, -7.75)); p.chute([(x, 1.86, -8.15), (x*.9, 1.95, -8.45)], .085, .022)
        # control cables, pipes and looms, the length of her
        for q in (.62, .66, .70): p.along(B, q, -8.2, .45, .0035, 'metal', .085, clips=0)
        for q, r, sw in ((.28, .016, 'wire'), (.32, .010, 'yellow'), (1.12, .014, 'metal'), (1.16, .009, 'wire')): p.along(B, q, -4.9, .45, r, sw, .085); p.along(B, q, .68, 2.45, r, sw, .085)
        p.along(B, .24, 5.2, 6.3, .014, 'wire', .085)
        # where he can go
        c = lambda z: float(B.top(z))-.12
        p.ways(floor=[(-8.35, 1.62), (-6.6, 1.52), (-5.25, 1.24), (-5.1, 1.22), (-3.4, WAIF+.01), (.50, WAIF), (.64, RADF), (2.48, RADF), (2.62, BAYF), (5.05, BAYF), (5.45, DECK), (6.62, DECK), (7.12, .99), (8.36, .99), (8.52, NOSEF), (9.55, NOSEF+.03)],
            half=[(-8.35, .30), (-5.3, .30), (-5.1, .62), (-4.0, .70), (-1.1, .86), (-.3, .90), (.45, .90), (.56, .50), (.70, .50), (.9, .80), (2.35, .60), (2.50, .32), (5.10, .32), (5.3, .70), (6.35, .70), (6.58, .24), (8.42, .30), (8.6, .55), (9.55, .42)],
            ceil=[(-8.35, 2.42), (-5.3, c(-5.3))]+[(z, c(z)) for z in np.arange(-5, 5, .8)]+[(5.24, c(5.2)), (5.40, 2.91), (6.24, 2.91), (6.40, c(6.4))]+[(6.75, c(6.75)), (7.05, 3.0), (7.30, 1.94), (8.38, 1.94), (8.50, 2.02), (8.62, c(8.6)), (9.55, c(9.55))],
            start=(0, DECK, 6.45), walls=[(-5.18, .27), (.56, .30), (2.56, .30), (5.06, .30), (8.42, .36)], things=[(0, 0, .34), (.05, .93, .15), (.05, 1.33, .15), (0, 5.84, .25), (.66, 1.5, .30), (-.70, 1.92, .24), (.62, 9.2, .22), (.14, 9.05, .20)])
