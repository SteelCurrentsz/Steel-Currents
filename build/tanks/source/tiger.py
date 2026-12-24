"""Pz.Kpfw. VI Ausf. E, Tiger I, as she was in the summer of 1943: the drum cupola, the rubber-tyred wheels, the Feifel
air cleaners astern. Sizes off the maker's figures (6.316 m of hull, 3.705 wide on battle tracks, 8.45 with the gun)."""
from tankkit import *
import marks
DK = 1.75; RING = (0, DK, -.12); TRUN = (0, .41, 1.10); TX = 1.4135; WY, WR = .472, .40
AX8 = [1.875-.516*i for i in range(8)]; SPR = (2.50, .80); UX = 1.57
def fy(z): return 1.47-(2.18-z)*.060            # the line her side skirts are bolted on

def hull(p):
    p.mat = 'paint'
    def half(p):
        p.mat = 'paint'
        slab(p, [(UX, y, z) for z, y in ((2.20, 1.30), (2.135, DK), (-2.93, DK), (-2.815, 1.0), (-2.6, .98), (1.6, 1.24))], .08, out=(1, 0, 0))
        eye_ = [(3.0-.0, .90)]
        poly = [(2.20, 1.32), (2.95, 1.17), (3.06, 1.02), (3.075, .86), (3.03, .75), (2.92, .70), (2.76, .56), (2.10, .42), (-2.62, .42), (-2.80, .64), (-2.90, .70), (-2.97, .82), (-2.94, .95), (-2.82, 1.02), (1.6, 1.28)]
        p.side(poly, .08, .885, [circ(.075, 24, 2.965, .875), circ(.06, 20, -2.885, .82)], 'paint', .006)
        shackle(p, T(.885, .845, 2.965) @ RX(.1), 1.35)
        p.box(.70, .02, 4.8, 1.24, 1.09, -.35, .004, 'plain', RX(-.058))
        # the skirts over her tracks: four bolted lengths a side
        Z = [2.18, .95, -.28, -1.54, -2.80]
        for a, b in zip(Z, Z[1:]):
            b += .008; prof = lambda z: [(UX+.004, fy(z)), (UX+.05, fy(z)-.012), (1.835, fy(z)-.175), (1.858, fy(z)-.200), (1.860, fy(z)-.285)]
            R = []
            for z in (a, (a+b)/2, b):
                o = prof(z); w = .004*math.sin(z*9); R.append([(x+w*(i > 1), y, z) for i, (x, y) in enumerate(o)]+[(x-.007+w*(i > 1), y-.005, z) for i, (x, y) in list(enumerate(o))[::-1]])
            p.loft(R, strip=True)
            for i in range(4): z = a+(b-a)*(i+.5)/4; p.bolt(UX+.022, fy(z)-.006, z, .013, ax='y'); 
            for z in (a-.05, b+.05): p.side([(z-.012, fy(z)-.02), (z+.012, fy(z)-.02), (z+.012, fy(z)-.19), (z-.012, fy(z)-.19)], .10, 1.70, c=.002, mat='plain') if 0 else p.bar((UX+.02, fy(z)-.025, z), (1.835, fy(z)-.19, z), .03, .006)
        # front mudguard: a fixed inner half and the hinged outer flap, the drop plate ahead
        gy = lambda z: 1.335-(z-2.20)*.17
        for x0, x1 in ((.93, 1.565), (1.572, 1.86)):
            sheet(p, [(2.21, gy(2.21)), (2.60, gy(2.60)), (2.96, gy(2.96)), (2.99, gy(2.99)-.02), (3.005, 1.05), (3.025, .82)] if x1 < 1.6 else [(2.21, gy(2.21)), (2.60, gy(2.60)), (2.96, gy(2.96)), (2.99, gy(2.99)-.02), (3.005, 1.05)], x0, x1, .007)
        for z in (2.35, 2.62, 2.88): hinge(p, 1.568, gy(z)+.004, z, .13, .012, RY(pi/2)@RZ(0) @ RX(0))
        for x in (1.02, 1.25, 1.48): hinge(p, x, gy(2.95)+.004, 2.965, .08, .010)
        for q in (1.05, 1.42): p.box(.04, .006, .60, q, gy(2.55)+.008, 2.57, .002, r=RX(.168))
        weld(p, [(UX-.01, DK+.002, 2.10), (UX-.01, DK+.002, -2.90)], .009); weld(p, [(UX+.0, 1.36, 2.19), (UX, DK, 2.13)], .010)
        # head lamp on the corner of her roof, its cable
        lamp(p, 1.40, DK+.155, 1.92, .080, .12, .07, hood=True); p.tube([(1.40, DK+.02, 1.86), (1.32, DK+.012, 1.75), (1.22, DK+.012, 1.98), (1.10, DK+.012, 2.02)], .008, 6, 'rubber')
        # hatch over driver and wireless man
        with p.at(T(.93, DK, 1.60)):
            p.lathe([(.30, -.01), (.30, .022), (.285, .030), (.262, .030)], ax='y', seg=56); p.lathe([(.258, .012), (.258, .040), (.245, .050), (0, .052)], ax='y', seg=56)
            p.box(.20, .06, .12, .02, .078, .10, .012, r=RY(-.45)); p.box(.13, .03, .006, .02+.05*math.sin(-.45), .085, .165, .002, 'glass', RY(-.45)); handle(p, (-.08, .052, -.08), (.08, .052, -.08), .04, .009)
            p.cyl(.03, .16, .30, .035, -.12, 'z', 14, .005); p.box(.14, .03, .10, .22, .05, -.10, .008); p.lathe([(.035, 0), (.035, .05), (.02, .06), (0, .06)], -.20, .05, .04, 'y', 14)
        # the gratings over her radiators: a heavy frame, slats across it, wire over all
        for z0, z1 in ((-2.02, -1.44), (-2.82, -2.42)):
            x0, x1 = .64, 1.46; cz = (z0+z1)/2; w = z1-z0
            p.box(x1-x0, .006, w, (x0+x1)/2, DK-.006+.008, cz, .001, 'dark')
            for x in (x0, x1): p.box(.045, .05, w+.045, x, DK+.015, cz, .008)
            for z in (z0, z1): p.box(x1-x0+.045, .05, .045, (x0+x1)/2, DK+.0155, z, .008)
            n = int(w/.058)
            for i in range(n): p.box(x1-x0-.03, .032, .017, (x0+x1)/2, DK+.018, z0+w*(i+.5)/n, .004)
            p.box(.026, .036, w-.03, (x0+x1)/2, DK+.0165, cz, .003)
            for x in (x0, (x0+x1)/2, x1): [p.bolt(x, DK+.040, z, .012) for z in (z0, z1)]
        with p.at(T(1.04, DK, -2.22)): p.lathe([(.115, 0), (.115, .02), (.10, .032), (.05, .036), (0, .036)], ax='y', seg=32); p.box(.12, .02, .025, 0, .044, 0, .005)
        p.lathe([(.075, 0), (.075, .02), (.06, .028), (0, .03)], 1.36, DK, -2.20, 'y', 24); bolts_line(p, (.66, DK+.002, -2.14), (1.44, DK+.002, -2.14), 7, (0, 1, 0), .013); bolts_line(p, (.66, DK+.002, -2.31), (1.44, DK+.002, -2.31), 7, (0, 1, 0), .013)
        # Feifel pre-cleaners: a pair of drums on a cone each, their trunks over the deck to the engine
        for q in (1.125, 1.435):
            z = -3.055
            p.lathe([(0, 1.375), (.035, 1.38), (.045, 1.42), (.150, 1.60), (.156, 1.615), (.156, 1.865), (.150, 1.90), (.128, 1.915), (.12, 1.90), (.06, 1.885), (0, 1.885)], q, 0, z, 'y', 32); p.ring(.157, .006, q, 1.62, z, 'y', 36, 5); p.ring(.157, .006, q, 1.80, z, 'y', 36, 5)
            p.tube([(q-.158, 1.72, z), (q-.11, 1.72, z+.112), (q, 1.72, z+.16), (q+.11, 1.72, z+.112), (q+.158, 1.72, z)], .01, 4, 'steel', sq=(.03, .006))
        p.box(.36, .14, .12, 1.28, 1.70, -2.97, .02); p.box(.24, .06, .08, 1.28, 1.52, -2.95, .01)
        for k, q in enumerate((0, .14)):
            pts = fair([(1.12-q*.3, 1.84-.04*k, -3.10), (.97-q*.15, 1.855, -3.06), (.86-q*.35, 1.862, -2.86), (.58-q*.62, 1.862, -2.36), (.44-q*.62, 1.862, -2.10), (.40-q*.62, 1.862, -1.98)], 5)
            p.tube([tuple(v) for v in pts], .058, 16, 'plain')
            for i in (9, 14, 19, 23): a, b = pts[i], pts[i+1]; p.lathe([(.060, -.02), (.066, -.02), (.066, .02), (.060, .02)], ax='z', seg=20, r=frame(a, b-a), mat='steel')
        p.box(.32, .11, .15, .36, 1.835, -1.93, .02); p.bar((.62, DK+.02, -2.24), (.30, DK+.15, -2.24), .04, .008); p.bar((.62, DK+.02, -2.24), (.62, DK+.12, -2.24), .04, .008)
        # exhaust: the cast hood low on the plate, the pipe up through it, and the sheet shroud
        zr = -2.92+.02; x = .385
        p.lathe([(.075, 1.18), (.085, 1.62), (.085, 1.93), (.076, 1.94), (.070, 1.93), (.070, 1.7), (0, 1.7)], x, 0, -3.07, 'y', 28, 'burnt')
        cast(p, [[(x+a*w, y, -2.93-d*(1-abs(a)**2.6)) for a in (-1, -.75, -.4, 0, .4, .75, 1)]+[(x, y, -2.84)] for y, w, d in ((.98, .10, .02), (1.0, .17, .10), (1.10, .19, .20), (1.30, .18, .245), (1.44, .165, .24), (1.50, .14, .22), (1.52, .10, .19))], 48, 3, 'cast', .002)
        o = [(-.225, -2.865), (-.225, -3.10), (-.205, -3.19), (-.14, -3.245), (0, -3.26), (.14, -3.245), (.205, -3.19), (.225, -3.10), (.225, -2.865)]
        P2 = fair([(a, 0, b) for a, b in o], 3); N = len(P2); th = .005
        def shell(y): return [(x+q.x, y, q.z) for q in P2]+[(x+q.x*.978, y, -3.06+(q.z+3.06)*.974) for q in P2[::-1]]
        p.loft([shell(y) for y in (.76, .80, 1.35, 1.90, 1.945)], 'paint', strip=True)
        for y in (.86, 1.34, 1.84):
            for s in (-1, 1): p.box(.012, .05, .12, x+s*.232, y, -2.93, .002); p.bolt(x+s*.24, y, -2.97, .012, ax='x' if s > 0 else '-x')
        # astern: mudflap, track adjuster's cap
        sheet(p, [(-2.82, 1.0), (-2.98, .86), (-3.13, .68)], .97, 1.72, .007); [hinge(p, q, .995, -2.835, .12, .012, RX(-.8)) for q in (1.1, 1.55)]; sheet(p, [(-2.82, 1.0), (-2.98, .86), (-3.09, .73)], 1.728, 1.86, .007)
        p.lathe([(.095, 0), (.09, .03), (.06, .055), (0, .06)], .74, .69, -2.80, '-z', 28, 'cast'); p.box(.045, .02, .03, .74, .69, -2.865, .005)
        # swing arms of her torsion bars, bump stops
        for i, z in enumerate(AX8):
            p.cyl(.085, .10, .96, .46, z+.0, 'x', 24, .01, 'wheel'); p.cyl(.10, .05, .945, .46, z-.0, 'x', 24, .008, 'plain')
        p.cyl(.30, .16, 1.00, SPR[1], SPR[0], 'x', 44, .02, 'cast'); p.bolts(14, .255, 1.08, SPR[1], SPR[0], 'x', .015); p.cyl(.12, .20, .98, .60, IDZ, 'x', 28, .012, 'cast')
    both(p, half)
    W = UX-.005
    slab(p, [(-W, 1.33, 2.20), (W, 1.33, 2.20), (W, DK, 2.135), (-W, DK, 2.135)], .10, out=(0, 0, 1))
    slab(p, [(-.92, 1.335, 2.19), (.92, 1.335, 2.19), (.92, 1.185, 2.985), (-.92, 1.185, 2.985)], .06, out=(0, 1, .2))
    slab(p, [(-.92, 1.185, 2.99), (.92, 1.185, 2.99), (.92, .60, 2.735), (-.92, .60, 2.735)], .10, out=(0, -.2, 1)); slab(p, [(-.90, .60, 2.735), (.90, .60, 2.735), (.90, .43, 2.10), (-.90, .43, 2.10)], .06, out=(0, -1, .3), mat='plain')
    p.box(1.76, .026, 4.75, 0, .435, -.27, .003, 'plain')
    slab(p, [(-W, DK, -2.925), (W, DK, -2.925), (W, 1.02, -2.813), (.92, 1.02, -2.813), (.92, .62, -2.752), (-.92, .62, -2.752), (-.92, 1.02, -2.813), (-W, 1.02, -2.813)], .08, out=(0, 0, -1)); slab(p, [(-.92, .62, -2.752), (.92, .62, -2.752), (.92, .43, -2.60), (-.92, .43, -2.60)], .06, out=(0, -1, -1), mat='plain')
    slab(p, [(-W, DK+.001, 2.10), (W, DK+.001, 2.10), (W, DK+.001, -2.90), (-W, DK+.001, -2.90)], .026, out=(0, 1, 0))
    g = lambda y: 2.20-(y-1.33)*.155+.004
    weld(p, [(-UX+.08, DK+.003, 2.10), (UX-.08, DK+.003, 2.10)], .011); weld(p, [(-.92, 1.34, 2.205), (.92, 1.34, 2.205)], .012); weld(p, [(-.84, 1.19, 2.985), (.84, 1.19, 2.985)], .010); weld(p, [(-UX+.08, DK+.003, 1.20), (UX-.08, DK+.003, 1.20)], .007); weld(p, [(-UX+.08, DK+.003, -1.36), (UX-.08, DK+.003, -1.36)], .007)
    for x in (-.845, .845): weld(p, [(x, 1.18, 2.992), (x, .60, 2.74)], .010)
    bolts_line(p, (-1.5, DK+.002, 1.12), (1.5, DK+.002, 1.12), 15, (0, 1, 0), .012)
    # driver's visor: the armoured shutter between its two rails; the bow gun's ball
    with p.at(T(.475, 1.555, g(1.555)) @ RX(-.155)):
        p.front(rrect(-.33, -.17, .33, .17, .04, 3), .012, .004, (), 'cast'); p.box(.56, .075, .085, 0, .095, .045, .014, 'cast'); p.box(.56, .075, .085, 0, -.095, .045, .014, 'cast')
        p.box(.36, .036, .055, 0, 0, .025, .006, 'dark'); p.box(.34, .022, .02, 0, 0, .052, .003, 'glass')
        for x in (-.29, .29): p.box(.05, .27, .07, x, 0, .038, .010, 'cast'); [p.bolt(x, q, .074, .012, ax='z') for q in (-.10, .10)]
        for x in (-.05, .05): p.cyl(.011, .004, x, .185, .012, 'z', 12, .001, 'dark')
    with p.at(T(-.58, 1.535, g(1.535)) @ RX(-.155)):
        cast(p, [[(r*math.cos(t), r*math.sin(t), z) for t in [2*pi*i/16 for i in range(16)]] for r, z in ((.215, -.01), (.212, .025), (.196, .075), (.160, .118), (.128, .130), (.112, .118))], 64, 4, 'cast', .001)
        p.lathe([(.125*math.sin(t), .125*math.cos(t)) for t in [pi*.6*(1-i/12) for i in range(13)]], 0, 0, .05, 'z', 36, 'cast'); p.lathe([(.034, .1), (.034, .20), (.026, .205), (.026, .16)], ax='z', seg=20, mat='cast')
        p.lathe([(.021, .15), (.021, .40), (.017, .41), (.017, .44), (.010, .445), (.004, .445), (.004, .4)], ax='z', seg=16, mat='gun'); p.cyl(.011, .012, -.065, .035, .160, 'z', 12, .002, 'dark')
    # roof: ventilator, the gun's lock, tools
    with p.at(T(0, DK, 1.72)): p.lathe([(.18, 0), (.18, .012), (.15, .02), (.15, .045), (.165, .052), (.155, .075), (.07, .092), (0, .095)], ax='y', seg=44)
    sheet_ = [(-1.44, .02), (-1.36, .02)]
    def tow(s):
        P = [(s*1.44, DK+.03, 1.12), (s*1.46, DK+.03, .60), (s*1.475, DK+.03, -.30), (s*1.50, DK+.03, -1.30), (s*1.50, DK+.045, -1.95), (s*1.38, DK+.05, -2.25), (s*1.02, DK+.05, -2.33), (s*.72, DK+.05, -2.16), (s*.585, DK+.03, -1.72), (s*.78, DK+.03, -1.18), (s*1.10, DK+.03, -.72) if 0 else (s*1.27, DK+.03, -.55), (s*1.32, DK+.03, .05), (s*1.31, DK+.03, .66), (s*1.29, DK+.03, 1.16)]
        cable(p, P, .0145, n=7)
        for z in (.55, -.30): p.box(.24, .010, .035, s*1.385, DK+.052, z, .002, 'steel'); p.cyl(.010, .04, s*1.385, DK+.065, z, 'y', 8, .002, 'steel')
    tow(1); tow(-1)
    for i in range(3): p.cyl(.017, 1.05, 1.365+.045*i-.02, DK+.022, .12, 'z', 10, .003, 'wood'); p.cyl(.021, .06, 1.365+.045*i-.02, DK+.022, .66, 'z', 10, .003, 'steel'); p.cyl(.021, .06, 1.365+.045*i-.02, DK+.022, -.42, 'z', 10, .003, 'steel')
    axe(p, T(-1.385, DK, .10), .84); crowbar(p, T(0, DK+.002, 2.055) @ RY(pi/2) @ T(0, 0, -.55) if 0 else T(-.62, DK+.002, 2.06) @ RY(pi/2), .95, .015); sledge(p, T(.52, DK+.002, 2.045) @ RY(pi/2), .70)
    shovel(p, T(-.12, 1.250, 2.64) @ RX(.187) @ RY(pi/2), 1.15); crowbar(p, T(.12, 1.215, 2.86) @ RX(.187) @ RY(pi/2), 1.5); 
    with p.at(T(-.55, DK, 1.35) @ RY(pi/2)): p.box(.02, .02, .34, .02, .03, 0, .004, 'steel'); p.box(.02, .02, .34, -.02, .03, 0, .004, 'steel'); p.box(.10, .03, .07, 0, .03, .20, .006, 'steel'); strap(p, 0, 0, 0, .08, .05)      # wire cutters
    extinguisher(p, T(1.18, DK+.06, -1.36) @ RY(-pi/2+.2) @ T(0, 0, -.18), .05, .36) if 0 else None
    # engine hatch, its mushroom, the caps astern of it
    p.box(1.10, .022, 1.18, 0, DK+.011, -2.10, .004); [hinge(p, x, DK+.012, -1.51, .16, .016) for x in (-.36, .36)]
    with p.at(T(0, DK+.022, -2.10)): p.lathe([(.17, 0), (.17, .05), (.225, .055), (.235, .075), (.215, .105), (.12, .135), (0, .142)], ax='y', seg=52, mat='cast'); p.bolts(6, .14, 0, .118, 0, 'y', .012)
    for x, z, r in ((.30, -2.58, .10), (-.30, -2.60, .13), (.0, -2.80, .06), (.42, -2.82, .06)): p.lathe([(r, 0), (r, .022), (r*.85, .035), (0, .04)], x, DK+(.022 if z > -2.69 else 0), z, 'y', 30); p.box(r*1.1, .02, .02, x, DK+.055, z, .004, 'steel')
    handle(p, (-.09, DK+.022, -2.45), (.09, DK+.022, -2.45), .05, .011)
    aerial(p, 1.30, DK, -1.30, 1.7)
    # astern: starter cover, jack and block, tow coupling, the tool box and the cables' tensioning gear
    zp = lambda y: -2.925+(1.75-y)*.155-.004
    with p.at(T(0, 1.48, zp(1.48)) @ RX(-.155) @ RY(pi)): p.front([(0, -.22), (.13, -.10), (.14, 0), (.13, .10), (0, .22), (-.13, .10), (-.14, 0), (-.13, -.10)], .03, .012, (), 'cast', .006); [p.bolt(0, q, .026, .016, ax='z') for q in (-.17, .17)]; p.cyl(.04, .02, 0, 0, .03, 'z', 18, .004, 'cast')
    with p.at(T(0, .74, zp(.74)) @ RY(pi)): p.box(.28, .26, .04, 0, 0, .01, .01, 'cast'); p.bolts(4, .155, 0, 0, .03, 'z', .017, a0=pi/4, a1=pi/4+2*pi); [p.side([(.02, -.07), (.17, -.045), (.19, 0), (.17, .045), (.02, .07)], .035, s*.055, c=.006, mat='cast') for s in (-1, 1)]; p.cyl(.02, .19, 0, 0, .14, 'x', 12, .003, 'steel')
    with p.at(T(-1.28, 1.14, zp(1.14)-.075)): jack(p, RZ(pi/2) @ T(0, -.23, 0), 1.05); [p.box(.03, .16, .13, q, 0, .02, .004) for q in (-.16, .14)]
    p.box(.44, .22, .16, 1.28, 1.22, zp(1.22)-.085, .010); p.box(.45, .012, .17, 1.28, 1.335, zp(1.22)-.085, .003); [p.box(.03, .07, .006, 1.28+q, 1.31, zp(1.22)-.168, .002, 'steel') for q in (-.13, .13)]
    p.box(.20, .20, .09, .78 if 0 else -.80, 1.30, zp(1.30)-.045, .012, 'wood'); lamp(p, -1.46 if 0 else -.78, 1.12, zp(1.12)-.05, .035, .06, .0, (0, 0, -1))
    for x in (-.72, .72): p.box(.05, .10, .06, x, .60, zp(.62)-.02, .01, 'cast')

def turret(p):
    """82 mm of plate bent to a horseshoe, open to the front."""
    R = 1.185; top = .81; zf = 1.13; kn = .42
    p.lathe([(1.02, 0), (1.02, .10), (.9, .10)], ax='y', seg=80, mat='plain')
    A = [-.10+(pi+.20)*i/44 for i in range(45)]; kx = .885+(R*math.cos(-.10)-.885)*(zf-kn)/(zf+R*math.sin(-.10)); plan = [(.885, zf), (kx, kn)]+[(R*math.cos(a), -R*math.sin(a)) for a in A]+[(-kx, kn), (-.885, zf)]
    yt = lambda z: top if z < kn else top-(z-kn)*.155
    p.mat = 'paint'; c = .012; inn = lambda x, z, k: (x*(1-k/R), z-(k*.0 if z > .5 else z*k/R))
    p.loft([[(x*.97, .078, z*.97) for x, z in plan], [(x, .09, z) for x, z in plan], [(x, yt(z)-c, z) for x, z in plan], [(x*(1-c/R), yt(z), z if z > .9 else z*(1-c/R)) for x, z in plan]])
    # roof, let in and welded: flat aft, then falling away to the front
    k = .965; slab(p, [(x*k, top+.001, z*k if z < kn else z) for x, z in plan if z <= kn], .02, out=(0, 1, 0)); slab(p, [(kx*k, top+.001, kn), (.865, yt(zf)+.001, zf), (-.865, yt(zf)+.001, zf), (-kx*k, top+.001, kn)], .02, out=(0, 1, .1))
    weld(p, [(x*k, yt(z)+.004, z*k if z < 1 else z) for x, z in plan], .008); weld(p, [(-1.0, top+.004, kn), (1.0, top+.004, kn)], .007)
    # the front frame her gun's shield works in, trunnion bosses either side
    zz = zf-.03; p.front(rrect(-.885, .085, .885, yt(zf)-.004, .02, 2), .10, zz, [rrect(-.70, .16, .70, .62, .03, 3)[::-1]], 'cast', .008); p.box(1.42, .46, .02, 0, .39, .95, .004, 'dark')
    for s in (-1, 1):
        p.lathe([(.105, 0), (.105, .02), (.085, .045), (.05, .05), (.05, .04), (0, .04)], s*.905, .41, .97, 'x' if s > 0 else '-x', 28, 'cast')
        # vision slit low forward, the pistol port, dischargers, lifting stubs
        with p.at(frame((s*1.115, .46, .34), (s, 0, .16))): cast(p, [[(a*math.cos(t), b*math.sin(t), z) for t in [2*pi*i/14 for i in range(14)]] for a, b, z in ((.115, .13, -.02), (.105, .12, .03), (.085, .10, .05), (.05, .06, .058))], 42, 3, 'cast', .001); p.box(.11, .013, .01, 0, .01, .058, .002, 'dark')
        with p.at(frame((s*1.115*.93, .67, .74), (s, .15, .16))):
            p.box(.05, .20, .02, 0, -.02, .02, .003)
            for i in range(3):
                with p.at(T(0, .07-.095*i, .085) @ RY(-s*(.5+.0*i)) @ RX(-.32) @ RY(s*(-.22+.0*i) if s > 0 else .22)):
                    pass
        for i in range(3):
            o = Vector((s*(1.075+.028*i), .72-.095*i, .72)); d = Vector((s*(.55+.13*i), .42, 1)).normalized()
            with p.at(frame(o+d*.0, d)): p.lathe([(0, -.10), (.045, -.10), (.047, -.09), (.047, .10), (.043, .102), (.040, .09), (.040, .0), (0, .0)], ax='z', seg=22, mat='steel'); p.ring(.048, .005, 0, 0, .02, 'z', 22, 5, 'paint')
            p.bar((s*1.02, .69-.095*i, .70), tuple(o-Vector((s*.02, 0, 0))), .05, .012)
        p.lathe([(.05, -.01), (.05, .02), (.032, .035), (.032, .075), (.048, .085), (.048, .10), (0, .102)], s*1.155, .60, .02, 'x' if s > 0 else '-x', 20, 'steel')
    a = 2.42; q = Vector((math.cos(a)*-1, 0, -math.sin(a)))
    with p.at(frame((.80, .43, -.865), (.68, 0, -.735))): p.lathe([(.18, -.03), (.18, .035), (.165, .05), (0, .052)], ax='z', seg=44, mat='cast'); p.lathe([(.075, .05), (.075, .085), (.06, .095), (.02, .095), (.02, .07), (0, .07)], ax='z', seg=28, mat='cast'); p.bolts(6, .14, 0, 0, .05, 'z', .012)
    with p.at(frame((-.80, .43, -.865), (-.68, 0, -.735))):       # the way out for her loader, dropping on its hinge
        p.lathe([(.255, -.04), (.255, .025), (.245, .035), (0, .037)], ax='z', seg=52, mat='cast'); p.cyl(.03, .26, 0, -.27, .02, 'x', 16, .005, 'cast'); [p.box(.06, .11, .03, x, -.225, .04, .008, 'cast') for x in (-.09, .09)]; p.cyl(.035, .03, 0, 0, .045, 'z', 18, .005, 'cast')
    # cupola: a drum with five slits round it, the lid laid over on its hinge
    with p.at(T(.555, top, -.43)):
        p.lathe([(.435, -.02), (.435, .035), (.415, .05), (.405, .235), (.392, .262), (.375, .27), (.345, .27), (.345, .20)], ax='y', seg=72, mat='cast'); weld(p, [(.438*math.cos(t), .0, .438*math.sin(t)) for t in [2*pi*i/40 for i in range(41)]], .012)
        for i in range(5):
            t = pi/2+2*pi*i/5
            with p.at(frame((.408*math.cos(t), .15, .408*math.sin(t)), (math.cos(t), .05, math.sin(t)))): p.box(.20, .020, .02, 0, 0, .0, .003, 'dark'); p.box(.24, .012, .03, 0, .018, .0, .003, 'cast')
        p.lathe([(.35, .245), (.35, .275), (.335, .29), (.10, .305), (0, .306)], ax='y', seg=60, mat='paint'); p.lathe([(.265, .295), (.265, .312), (.25, .318), (.235, .312), (.235, .285), (.265, .285), (.265, .295)], ax='y', seg=52); p.cyl(.03, .24, 0, .285, -.375, 'x', 16, .005, 'cast')
        for x in (-.075, .075): p.box(.05, .025, .22, x, .305, -.30, .008, 'cast')
        p.handwheel(.06, 0, .33, 0, 'y', 'steel', 3, False); p.cyl(.012, .05, 0, .31, 0, 'y', 10, .002, 'steel'); p.side([(.32, .27), (.36, .27), (.35, .36), (.33, .36)], .012, 0, c=.002, mat='steel')
    # loader's hatch, square with round corners, and the vent aft of it
    with p.at(T(-.655, top+.002, -.14)):
        p.flat(rrect(-.34, -.255, .34, .255, .09, 5), .022, .011, c=.004); p.flat(rrect(-.285, -.205, .285, .205, .07, 5), .03, .036, c=.008); [hinge(p, x, .022, .235, .11, .017) for x in (-.16, .16)]; handle(p, (-.09, .05, -.06), (.09, .05, -.06), .045, .010); p.lathe([(.04, .05), (.04, .07), (.02, .08), (0, .08)], .18, 0, .04, 'y', 18, 'steel')
    with p.at(T(-.56, top, -.80)): p.lathe([(.165, 0), (.165, .018), (.135, .03), (.135, .055), (.15, .062), (.14, .085), (.06, .10), (0, .102)], ax='y', seg=44, mat='cast')
    with p.at(T(-.62, yt(.75), .72) @ RX(.155)): p.box(.19, .05, .10, 0, .025, 0, .012, 'cast'); p.box(.13, .02, .006, 0, .03, .052, .002, 'glass')       # loader's periscope
    for x, z in ((.62, .78), (-.90, .20), (.0, -.98)): lift(p, x, yt(z)-.004, z, RX(.155 if z > kn else 0) @ RY(.3*x), .8, .017)
    # the stowage bin bent round her stern
    n = 14; A = [-.62+1.24*i/n for i in range(n+1)]
    def bow(r, f=1.): return [(r*math.sin(a)*1.0, -r*math.cos(a)*(1.0)) for a in A]
    o = [(x*.98, z) for x, z in bow(1.60)]; o = [(x, max(z, -1.60)) for x, z in o]; i_ = bow(1.195)
    ring = lambda y, g=1.: [(x*g, y, z*g if g != 1 else z) for x, z in o]+[(x, y, z) for x, z in i_[::-1]]
    p.loft([ring(.145, .992), ring(.155), ring(.745)], 'plain'); p.loft([[(x*1.012, y, z*1.008) for x, z in o]+[(x, y, z) for x, z in i_[::-1]] for y in (.735, .772, .782)], 'plain')
    for a in (-.32, .32):
        x, z = 1.61*math.sin(a), -1.61*math.cos(a)
        with p.at(frame((x, .70, z-.004), (math.sin(a), 0, -math.cos(a)))): p.box(.035, .11, .012, 0, 0, .006, .003, 'steel'); p.box(.05, .04, .03, 0, -.055, .014, .006, 'steel')
    for a in (-.45, 0, .45): x, z = 1.36*math.sin(a), -1.36*math.cos(a); p.box(.04, .012, .36, x, .786, z, .003, 'steel', RY(-a))
def cradle(p):
    """The cast shield across her front: 1.65 m broad, thick round the gun, with the sights' and the machine gun's holes."""
    N = 25; rows = []
    xs = [-.845+1.69*i/(N-1) for i in range(N)]
    def face(x):                      # how far it stands out: flat wings, a swell round the bore
        d = abs(x+.0); s = 1/(1+math.exp((d-.335)/.028)); return .235+.105*s+(.018 if x > .3 else 0)*(1-s)
    def sec(x, e=0): h = .318-e; f = face(x)-e; return [(x, -h, .10), (x, -h, f-.035), (x, -h+.012, f-.012), (x, -h+.045, f), (x, -.12, f+.004), (x, .12, f+.004), (x, h-.045, f), (x, h-.012, f-.012), (x, h, f-.035), (x, h, .10)]
    p.loft([sec(-.857, .014)]+[sec(x) for x in xs]+[sec(.857, .014)], 'cast')
    p.lathe([(.235, .30), (.235, .355), (.215, .372), (.190, .378), (.180, .372), (.180, .30)], ax='z', seg=60, mat='cast'); p.bolts(8, .262, 0, 0, .338, 'z', .020, a0=pi/8, a1=pi/8+2*pi)
    f = face(.45)+.004
    for x in (.47, .54): p.lathe([(.036, f-.01), (.036, f+.012), (.028, f+.016), (.021, f+.012), (.018, f-.0)], x, .035, 0, 'z', 22, 'cast'); p.cyl(.018, .01, x, .035, f+.002, 'z', 16, .001, 'glass')
    f = face(-.45)+.004; p.lathe([(.055, f-.01), (.055, f+.01), (.045, f+.016), (.026, f+.012), (.024, f)], -.47, .0, 0, 'z', 24, 'cast'); p.lathe([(.016, f-.05), (.016, f+.055), (.010, f+.06), (.005, f+.06), (.005, f+.02)], -.47, 0, 0, 'z', 14, 'gun')
    p.box(.50, .03, .05, .505, .20, face(.5)-.0, .010, 'cast'); weld(p, [(.27, .12, f+.02), (.27, -.12, f+.02)], .004)
def gun(p):
    """8.8 cm KwK 36 L/56, trunnions to muzzle 4.11 m."""
    M = 4.11; B = 3.53
    p.lathe([(.150, .20), (.170, .33), (.170, .98), (.164, 1.10), (.150, 1.115), (.113, 1.12), (.113, 1.95), (.108, 1.985), (.086, 2.045), (.080, 2.06), (.0665, B-.02), (.0665, B)], ax='z', seg=56, mat='paint'); p.lathe([(.172, .355), (.178, .36), (.178, .40), (.172, .405)], ax='z', seg=56)
    def solid(q): q.lathe([(0, B-.01), (.078, B-.01), (.083, B), (.083, B+.045), (.079, B+.06), (.092, B+.12), (.112, B+.24), (.122, B+.30), (.122, B+.325), (.108, B+.355), (.100, B+.40), (.100, B+.44), (.112, B+.52), (.112, M-.02), (.104, M), (.05, M), (0, M)], ax='z', seg=48)
    def cut(q):
        q.lathe([(0, B+.03), (.046, B+.03), (.046, M+.05), (0, M+.05)], ax='z', seg=24)
        for z0, z1 in ((B+.13, B+.265), (B+.375, B+.515)): q.loft([[(x, y, z) for y, z in ((-.066, z0), (-.066, z1), (.066, z1), (.066, z0))] for x in (-.2, .2)])
    p.diff(solid, cut, 'steel'); p.lathe([(.047, B+.035), (.044, B+.03), (.044, B-.5), (0, B-.5)], ax='z', seg=24, mat='bore')

def disc(p, x, out=True, hub=True):
    """One 80 cm wheel disc: rubber tyre, dished pressing, bolts."""
    with p.at(T(x, 0, 0)):
        p.lathe([(.337, -.036), (.375, -.0375), (.395, -.033), (.400, -.022), (.400, .022), (.395, .033), (.375, .0375), (.337, .036), (.337, -.036)], ax='x', seg=60, mat='rubber')
        p.lathe([(.338, -.036), (.346, -.044), (.330, -.044), (.318, -.02), (.12, -.045), (.10, -.045), (.10, .010), (.12, .010), (.300, .030), (.318, .026), (.330, .044), (.346, .044), (.338, .036), (.338, -.036)], ax='x', seg=60, mat='wheel')
        if out:
            p.lathe([(.12, .010), (.165, .012), (.172, .022), (.165, .036), (.115, .046), (.108, .085), (.095, .105), (.06, .115), (0, .117)], ax='x', seg=48, mat='wheel'); p.bolts(6, .138, .041, 0, 0, 'x', .015, mat='wheel'); p.bolts(6, .078, .108, 0, 0, 'x', .010, mat='steel'); p.cyl(.03, .02, .12, 0, 0, 'x', 14, .004, 'steel'); p.bolts(12, .284, .028, 0, 0, 'x', .009, mat='wheel')
def axleA(p): disc(p, .31); disc(p, .07, False); disc(p, -.20, False); p.cyl(.095, .66, -.02, 0, 0, 'x', 28, .01, 'wheel')
def axleB(p): disc(p, .20); disc(p, -.07, False); disc(p, -.31, False); p.cyl(.095, .62, -.08, 0, 0, 'x', 28, .01, 'wheel')
def sprocket(p):
    n = 20; Rp = .4138; poly = []
    for i in range(n):
        a = 2*pi*i/n
        for da, r in ((-.5, Rp-.040), (-.36, Rp-.032), (-.22, Rp+.004), (-.12, Rp+.034), (.12, Rp+.034), (.22, Rp+.004), (.36, Rp-.032)): t = a+da*2*pi/n; poly.append((r*math.cos(t), r*math.sin(t)))
    for x in (-.262, .262): p.plate(poly, .042, [circ(.305, 48)], T(x, 0, 0) @ AX['x'], .006, 'steel'); p.bolts(20, .335, x+(.021 if x > 0 else -.021), 0, 0, 'x' if x > 0 else '-x', .013, a0=.157, a1=.157+2*pi, mat='steel')
    p.mat = 'wheel'; p.lathe([(.320, -.30), (.335, -.24), (.335, .24), (.320, .30), (.300, .30), (.300, -.30), (.320, -.30)], ax='x', seg=60)
    # the outer face: twelve spokes in to a domed hub
    for i in range(12):
        with p.at(RX(2*pi*i/12)): p.loft([[(.20, .150, -.034), (.20, .150, .034), (.31, .150, .030), (.31, .150, -.030)], [(.235, .306, -.022), (.235, .306, .022), (.295, .306, .020), (.295, .306, -.020)]]); p.box(.10, .16, .012, .22, .23, 0, .003)
    p.lathe([(0, -.28), (.155, -.28), (.155, .15), (.302, .185), (.302, .215), (.16, .20), (0, .20)], ax='x', seg=44, mat='plain'); p.lathe([(.165, .20), (.165, .31), (.152, .325), (.125, .33), (.115, .352), (.05, .365), (0, .366)], ax='x', seg=48); p.bolts(8, .138, .328, 0, 0, 'x', .014, mat='steel'); p.bolts(6, .07, .360, 0, 0, 'x', .010, mat='steel')
def idler(p):
    p.mat = 'wheel'
    for x in (-.245, .245):
        p.lathe([(.262, x-.055), (.296, x-.052), (.300, x-.045), (.300, x+.045), (.296, x+.052), (.262, x+.055), (.258, x+.03), (.272, x+.02), (.272, x-.02), (.258, x-.03), (.262, x-.055)], ax='x', seg=56)
        for i in range(8):
            with p.at(T(x, 0, 0) @ RX(2*pi*i/8)): p.loft([[(-.035, .08, -.032), (-.035, .08, .032), (.035, .08, .032), (.035, .08, -.032)], [(-.02, .264, -.022), (-.02, .264, .022), (.02, .264, .022), (.02, .264, -.022)]])
    p.lathe([(0, -.33), (.10, -.33), (.11, -.30), (.11, .30), (.10, .32), (.07, .335), (.06, .35), (0, .352)], ax='x', seg=40); p.bolts(6, .085, .326, 0, 0, 'x', .011, mat='steel')
def link(p):
    """Kgs 63/725/130: +y to the wheels, two guide horns, eight lugs on the pin, cleats on the ground side."""
    p.mat = 'track'; P = .130; W = .3625
    p.box(W*2, .024, .080, 0, -.004, 0, .005)
    for s in (-1, 1):
        for a, b in ((.005, .055), (.115, .155), (.215, .245), (.285, W)):                 # knuckles: fore ones here, the aft ones between them
            m = (a+b)/2; p.cyl(.0185, b-a, s*m, 0, -P/2, 'x', 10, .003); p.box(b-a, .028, .05, s*m, 0, -.040, .004)
        for a, b in ((.060, .112), (.160, .210), (.248, .282)): m = (a+b)/2; p.cyl(.0185, b-a, s*m, 0, P/2, 'x', 10, .003); p.box(b-a, .028, .05, s*m, 0, .040, .004)
        x = s*.135; p.loft([[(x-.021, .004, -.052), (x+.021, .004, -.052), (x+.021, .004, .052), (x-.021, .004, .052)], [(x-.017, .062, -.036), (x+.017, .062, -.036), (x+.017, .062, .036), (x-.017, .062, .036)], [(x-.010, .100, -.014), (x+.010, .100, -.014), (x+.010, .100, .014), (x-.010, .100, .014)]])
        # the chevron cleat, broken by its ice slots
        for a, b in ((.01, .11), (.125, .235), (.25, .355)): za, zb = -.012+.03*(a/.36), -.012+.03*(b/.36); p.loft([[(s*x, -.010, z-.018), (s*x, -.036, z-.011), (s*x, -.036, z+.011), (s*x, -.010, z+.018)] for x, z in ((a, za), (b, zb))])
        p.box(.018, .022, .10, s*(W-.010), -.018, 0, .004); p.cyl(.013, .012, s*(W+.004), 0, -P/2, 'x', 9, .003, 'steel')

CIR, TRACK = belt([(SPR[0], SPR[1], .4138), (AX8[0], WY, WR+.026), (AX8[-1], WY, WR+.026), (-2.36, .60, .30+.026)], {3: .10}, 96, .130, 3)
IDZ = CIR[3][0]
INFO = dict(ring=RING, trunnion=TRUN, muzzle=4.11, bore=.088, stroke=.58, track=dict(TRACK, x=TX, teeth=20, phase=0, links=['tiger_link']),
    seats=dict(tiger_axlea=[(s*TX, WY, z, s < 0) for s in (1, -1) for z in AX8[0::2]], tiger_axleb=[(s*TX, WY, z, s < 0) for s in (1, -1) for z in AX8[1::2]], tiger_sprocket=[(s*TX, SPR[1], SPR[0], s < 0) for s in (1, -1)], tiger_idler=[(s*TX, .60, IDZ, s < 0) for s in (1, -1)]))
def build():
    P = []
    def part(n, fn, piv=(0, 0, 0), par=None): q = Part('tiger_'+n, piv, par and 'tiger_'+par); fn(q); P.append(q)
    part('hull', hull); part('turret', turret, RING); part('cradle', cradle, TRUN, 'turret'); part('gun', gun, (0, 0, 0), 'cradle')
    for n, f in (('axlea', axleA), ('axleb', axleB), ('sprocket', sprocket), ('idler', idler), ('link', link)): part(n, f)
    return P, INFO
def paints(TF):
    bk = marks.balken(); num, ar = marks.text('231', 'num', (168, 40, 30), (222, 218, 204)); a = 1.0
    M = [(bk, (UX, 1.60, -.35), (0, 0, -1), (0, 1, 0), .26, .26), (bk, (-UX, 1.60, -.35), (0, 0, 1), (0, 1, 0), .26, .26), (bk, (-.78, 1.60, -2.90), (-1, 0, 0), (0, 1, 0), .22, .22)]
    for s in (1, -1): M.append((num, (s*1.17, DK+.47, -.12-.12), (0, 0, -s), (0, 1, 0), .30*ar, .30))
    return TF.usual(0xa08a58, camo=[(0x565a34, 3, .85, .36, .10), (0x5c3524, 9, .95, .26, .10)], marks=M, wear=.42, dirt=.55, primer=0x5d2c20)
VIEWS = [((5.2, 2.7, 7.0), (0, 1.15, .7), 46), ((-6.4, 3.4, -6.0), (0, 1.15, -.4), 46), ((11, 1.45, .8), (0, 1.3, .8), 48), ((0, 13, .8), (0, 0, .75), 50), ((2.9, 1.5, 4.4), (.9, 1.1, 1.9), 45), ((2.4, 4.0, -2.6), (0, 2.2, -.2), 40), ((-1.6, 2.2, -5.4), (0, 1.2, -2.6), 42)]
