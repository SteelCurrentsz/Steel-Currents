"""Steel Currents: Naval Battles. USS Louisiana (BB-71), the last of the Montanas: ordered with
her sisters in 1940 and never laid down. Here she is as she might have commissioned at the end
of the 1940s: eight 16-inch in four twins, twenty 5-inch of fifty-four calibres in ten twins,
eighteen twin 3-inch in weather shields where her sisters had their quads, forty Oerlikons.

Her hull, her decks and her after works are her class's, off the Navy's general arrangement
of 1941 (see montana.py, which draws them). What is hers alone is here: the narrower houses
and barbettes of her twin turrets, the closed-in navigating bridge the Navy went over to with
the New Jersey, the new light guns and the big directors that lay them, the later radars, the
taller foremast and the tripod behind her after funnel that carries the height finder."""
import functools, importlib.util, os, sys

# her class's drawing, a copy of it to herself, so what is changed here is changed in her alone
_s = importlib.util.spec_from_file_location('louisiana_class', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'montana.py')); M_ = importlib.util.module_from_spec(_s); _s.loader.exec_module(M_)
globals().update({k: v for k, v in vars(M_).items() if not k.startswith('__')})

FIT = dict(seed=71, dense=1.2, bridges=('Bridge', 'Navigating_Bridge', 'Pilothouse_Top', 'After_Control'))
KINDS = {'t406c2': bb.KINDS['t406c2'], 's54t': us.KINDS['s54t'], 'dp76t': bb.KINDS['dp76t'], 'aa1': light.KINDS['aa1']}
UP76 = .5                                                                                # how high her three-inch stand over their tubs' floors
SEATS = [('t406c2', *q[1:]) if q[0].startswith('t406') else ('dp76t', q[1].replace('Bofors', 'Three'), q[2], q[3]-PED+UP76, *q[4:]) if q[0] == 'aa4' else q for q in SEATS]
SHEET = {'main': ['t406c2'], 'sec': ['s54t'], 'names': ['A', 'B', 'X', 'Y'], 'aa': [
    ('dp76t', '3"/50 Mk 33', 76, 2, 6000, 'dp', (-.26, 1.48), ['Her 3-inch/50 twins in their weather shields, nine a side, fed by automatic', 'loaders: dual-purpose, a round every two seconds a barrel.'], 'dp'),
    ('aa1', '20mm Oerlikon', 20, .1, 1800, 'oer', None, ['Forty single Oerlikons, from her eyes to her quarterdeck.'])]}
number = lambda p, l, t, *a: M_number(p, l, '71', *a)
M_number = M_.number
seat = lambda p, x, v, z: p.lathe([(1.72, 0), (1.72, .1), (1.62, .14), (1.62, UP76-.02), (0, UP76-.02)], x, v, z, 'y', 40, 'grey')
deck_quad = functools.partial(bb.deck_quad, h=1.2, seat=seat); wing_quad = functools.partial(bb.wing_quad, h=1.2, seat=seat)
_barb = K_.barbette
K_.barbette = lambda p, f, v, a, b: _barb(p, f, v, a*.85, b*.85)                            # twin turrets turn on narrower rings


def heavy(p, x, v, z, q):
    """One of her five-inch guns' directors, a single dish over it in place of the troughs."""
    mk37(p, x, v, z, False)
    with p.at(T(x, v, z)):
        p.lathe([(.5, 1.96), (.5, 2.08), (.3, 2.14), (.24, 2.62), (0, 2.64)], 0, 0, -.35, 'y', 22, 'grey'); [p.beam((s*.5, 2.5, -.4), (s*.42, 3.1, -.3), .1, .16, 'grey') for s in (1, -1)]; p.beam((-.52, 2.52, -.4), (.52, 2.52, -.4), .14, .2, 'grey'); p.box(.7, .5, .5, 0, 3.05, -.42, .05, 'grey')
        d = lambda t: .2*t*t; ring = lambda t, o, k: [(.77*t*math.cos(k*2*pi*i/28), 3.05+.77*t*math.sin(k*2*pi*i/28), -.14+o+d(t)) for i in range(28)]
        p.loft([ring(t, 0, 1) for t in (.02, .35, .7, 1)], 'grey', caps=False); p.loft([ring(t, -.03, -1) for t in (.02, .35, .7, 1)], 'grey', caps=False); p.ring(.77, .025, 0, 3.05, .05, 'z', 28, 5, 'grey'); p.cyl(.05, .5, 0, 3.05, .12, 'z', 10, .01, 'dark'); [p.rod((.7*math.cos(a), 3.05+.7*math.sin(a), .04), (0, 3.05, .36), .012, 4, 'grey') for a in (pi/2, pi*7/6, pi*11/6)]


# ---- her bridge, closed in ------------------------------------------------------------------------------
D4 = [(2.6, 103.7), (8.8, 102.7), (8.8, 100.0), (20.8, 99.9), (20.8, 97.75), (14.8, 97.7), (14.8, 78.5), (13.3, 76.3), (9.6, 75.15), (4.7, 74.7)]
H4 = [(2.4, 103.4), (8.1, 102.4), (8.1, 90.2), (14.2, 88.8), (14.2, 78.7), (12.8, 76.7), (9.3, 75.6), (4.5, 75.15)]
D5 = [(8.4, 97.3), (11.4, 97.2), (11.4, 89.4), (15.3, 88.9), (15.3, 78.3), (13.7, 75.95), (9.9, 74.7), (4.9, 74.2)]


def nav_bridge(out):
    B = P('Navigating_Bridge'); out.append(B); h = O(H4); house(B, M(H4), NB, PH-.03, lip=.03); v = NB+1.4; dress(B, h, v, door=((1, .28), (1, .62)), sill=NB+.15, skip=(2, 3, 4, 5, 6, 7)); a, b = h[2], h[3]; doors(B, a, b, NB+.15, (.5,), .7, 1.6)
    # her windows, a band of them round her front and down each side, a visor over the band and the wipers' motors under it
    def window(x, z, w, wd): B.push(T(x, NB+1.68, z) @ RY(w)); B.cube(wd, .84, .04, 0, 0, .012, 'grey'); B.cube(wd-.12, .7, .03, 0, 0, .026, 'glass'); B.box(.14, .1, .08, 0, -.5, .04, .015, 'grey'); B.beam((0, -.46, .06), (wd*.22, .12, .055), .018, .015, 'dark'); B.pop()
    for (a, b), n in (((h[3], h[4]), 9), ((h[4], h[5]), 3), ((h[5], h[6]), 3)):
        l = math.dist(a, b)
        for i in range(n): x, z, w = wallspot(a, b, (i+.5)/n); [window(q*x, z, q*w, min(.96, l/n-.06)) for q in (1, -1)]
    [window(x*FT, h[7][1], 0, .84) for x in (-3, 0, 3)]
    o = O(H4)[3:]; vis = o+[(-a, b) for a, b in o[::-1]]; zc = Z(82.0)
    for (ax, az), (bx, bz) in zip(vis, vis[1:]):
        nx, nz = -(bz-az), bx-ax; l = math.hypot(nx, nz); nx, nz = nx/l, nz/l; s = 1 if nx*(ax+bx)/2+nz*((az+bz)/2-zc) > 0 else -1; B.add([(ax, NB+2.16, az), (bx, NB+2.16, bz), (bx+s*nx*.32, NB+2.12, bz+s*nz*.32), (ax+s*nx*.32, NB+2.12, az+s*nz*.32)]+[(ax, NB+2.13, az), (bx, NB+2.13, bz), (bx+s*nx*.32, NB+2.09, bz+s*nz*.32), (ax+s*nx*.32, NB+2.09, az+s*nz*.32)], [(0, 1, 2, 3), (7, 6, 5, 4), (3, 2, 6, 7), (1, 0, 4, 5), (0, 3, 7, 4), (2, 1, 5, 6)] if s < 0 else [(3, 2, 1, 0), (4, 5, 6, 7), (7, 6, 2, 3), (5, 4, 0, 1), (4, 7, 3, 0), (6, 5, 1, 2)], 'grey')
    B.tube([(a*1.002, NB+1.12, b) for a, b in vis], .03, 5, 'grey')
    o = O(D4)
    for sg in (1, -1):
        shield(B, side(O([(14.8, 91.3), (14.8, 88.9)]), sg), NB-.12, NB+1.3, every=1.2)
        X = 'x+' if sg > 0 else 'x-'; o5 = side(O([(8.0, 99.85), (20.5, 99.8), (20.5, 97.95), (8.0, 97.9)]), sg); B.prism(o5, NB+.001, PH-.12, 'grey', top=False, bottom=False); B.tube([(a, NB+.04, b) for a, b in o5], .045, 5, 'grey', closed=True); B.port(sg*(20.5*FT+.004), v, Z(98.9), X, .17); B.door(sg*15*FT, NB+.15, Z(97.9), 'z+', .66, 1.55)
        w, f, vq, _ = QD[3]; wing_quad(B, sg*w*FT, Z(f), vq, QR[3]*FT, (-pi/2, D(40)), 11, cone=1.5)
        x, z = sg*w*FT, Z(f); B.lathe([(QR[3]*FT*.36, -(NB-FB)), (QR[3]*FT*.36, -1.4)], x, NB, z, 'y', 30, 'grey'); B.push(T(x, FB+.15, z) @ RY(sg*pi*.8)); B.door(0, 0, QR[3]*FT*.36, 'z+', .62, 1.5); B.pop()
        lines_on(B, [(sg*x*.985, z) for x, z in (o[4], o[5], (14.8*FT, Z(96.4)))], NB, every=1.4); pelorus(B, sg*12.8*FT, NB, Z(90.4)); target(B, sg*9.8*FT, NB, Z(92.0), sg*1.4)
        B.stairs((sg*10.6*FT, NB, Z(94.4)), (sg*10.6*FT, PH, Z(96.8)), .6); pillar(B, sg*15.6*FT, NB, PH-.12, Z(96.2), .075)
        for w_, f in ((12.6, 86.0), (12.6, 82.6), (11.8, 78.8), (6.0, 76.0)): pillar(B, sg*w_*FT, FB, NB-.12, Z(f), .085)
        for f in (87.0, 84.0): bracket(B, (sg*9.2*FT, Z(f)), (sg*14.4*FT, Z(f)), NB-.12, 1.0, .06)


def conning(out):
    C = P('Conning_Tower'); out.append(C); zc = Z(78.4); oval_tower(C, zc, [(v, w*FT, l*FT) for v, w, l in ((S1-.05, 11.8, 8.7), (S2, 11.4, 8.4), (y(75.0), 10.8, 8.0), (FB, 9.2, 7.2), (NB+.03, 9.0, 7.0))], [(FB, 9.05*FT, 7.05*FT)], PH, e=.94, decks=(S1, S2))       # its upper level is inside her bridge, its periscopes out through the roof


def pilot_top(out):
    B = P('Pilothouse_Top'); out.append(B); deck_plate(B, M(D5), PH, .12); DF = y(101.6); v = PH+1.4
    tube_house(B, Z(84.1), PH, DF, 4.6*FT, rings=(PH+1.6,), door=2.4, rungs=-2.2, ports_=((pi/2, PH+1.7), (-pi/2, PH+1.7))); heavy(B, 0, DF, Z(84.1), -1)
    o = O(D5)[3:]; lines_on(B, [(a*.975, b-.1) for a, b in o]+[(-a*.975, b-.1) for a, b in o[::-1]], PH, every=1.5)
    for sg in (1, -1):
        a = side(O([(7.6, 101.35)]+arc(22.4, 100.2, 4.5, -.1, pi+.1, 14)+[(7.6, 99.05)]), sg); deck_plate(B, a, PH+.004, .12); w = O(arc(22.4, 100.2, 4.5, 0, pi, 14)); shield(B, side(w, sg), PH-.12, PH+.62, every=1.2); lines_on(B, [(sg*8.8*FT, Z(101.25)), (sg*22.0*FT, Z(101.25))], PH, every=1.6); LAMPS.append((sg*22.4*FT, PH+.02, Z(100.2), sg))
        a = side(O([(7.6, 97.05)]+arc(17.4, 95.95, 4.3, 0, pi, 14)+[(7.6, 94.9)]), sg); deck_plate(B, a, PH+.008, .12); shield(B, side(O(arc(17.4, 95.95, 4.3, .2, pi, 14)), sg), PH-.12, PH+.62, every=1.2); LAMPS.append((sg*17.4*FT, PH+.02, Z(95.95), sg)); lines_on(B, [(sg*17.0*FT, Z(94.95)), (sg*11.5*FT, Z(94.9))], PH, every=1.4)
        for f in (101.0, 99.4): B.rod((sg*22.4*FT, PH-.12, Z(f)), (sg*8.2*FT, NB+.3, Z(f)), .07, 6, 'grey')
        B.rod((sg*19.0*FT, PH-.12, Z(95.95)), (sg*14.6*FT, NB+.1, Z(95.95)), .07, 6, 'grey')
        x, z = sg*17.5*FT, Z(98.05); tube_house(B, z, NB+.3, DF, 4.5*FT, rings=(PH+1.6,), door=None, rungs=sg*2.4, ports_=((sg*pi/2, PH+1.9),), x=x); B.push(T(x, PH+.15, z) @ RY(sg*-1.2)); B.door(0, 0, 4.5*FT-.005, 'z+', .6, 1.45); B.pop(); heavy(B, x, DF, z, sg)
        # the big new director of her three-inch guns, two of them forward on her bridge's roof, two on brackets beside her tower
        x, z = sg*10.4*FT, Z(79.4); tub(B, x, PH+.012, z, 1.34, 1.1, n=28, floor=.13); mk56(B, x, PH+.1, z, sg*.35)
        x, z = sg*14.4*FT, Z(91.9); tub(B, x, PH+.012, z, 1.34, 1.1, n=28, floor=.13); mk56(B, x, PH+.1, z, sg*1.3); [bracket(B, (sg*8.2*FT, z+e), (sg*(14.4*FT+1.1), z+e), PH-.12, 1.0, .06) for e in (-.7, .5)]
        B.box(.5, .42, .7, sg*14.6*FT, PH+.62, Z(85.4), .03, 'dark'); B.cube(.1, .3, .4, sg*(14.6*FT+.22), PH+.62, Z(85.2), 'glass'); B.locker(sg*8.2*FT, PH, Z(88.0), 1.3, .85, .5, sg*pi/2, 'grey'); mushroom(B, sg*12.0*FT, PH, Z(83.2), .32, .7); pelorus(B, sg*5.2*FT, PH, Z(76.4))


# ---- her masts ---------------------------------------------------------------------------------------------
YF, YT, YA, ZA = y(160.5), y(186.0), y(125.0), Z(125.3); ZS = ZF+2.95


def masts(out):
    N = P('Foremast'); out.append(N); b = y(121.4); pole(N, (0, b, ZF), (0, YT, ZF), table([(b, .34), (y(140), .3), (YF, .26), (YF+.4, .17), (YT, .09)])); N.lathe([(.56, 0), (.56, .06), (.38, .1), (.38, .2), (0, .2)], 0, y(122.6), ZF, 'y', 22, 'grey')
    for q in (-1, 1): N.tube([(q*1.3, y(131.6), Z(93.9)), (q*.16, y(146), ZF-.02)], .12, 9, 'grey'); N.tube([(q*1.7, y(119.6), Z(100.9)), (q*.16, y(140), ZF-.1)], .11, 9, 'grey')
    # the air search set on a platform out before her mast, struts under it, a rail round it; the surface set and the wind vanes above
    o = rrect(-1.15, ZF-.75, 1.15, ZS+1.1, .5, 4); deck_plate(N, [(a, c) for a, c in o], YF, .09, 'dark'); lines_on(N, [(a*.95, ZS-.9+(c-ZS+.9)*.96) for a, c in o+[o[0]]], YF, h=.8, wires=2, every=1.2); [N.rod((q*.9, YF-.08, ZS+.6), (q*.12, YF-3.2, ZF+.2), .07, 7, 'grey') for q in (-1, 1)]; [N.beam((q*.85, YF-.14, ZF-.6), (q*.85, YF-.14, ZS+.9), .1, .14, 'grey') for q in (-1, 1)]; [N.rod((q*.95, YF-.08, ZF+.6), (q*.14, YF-1.7, ZF), .05, 6, 'grey') for q in (-1, 1)]; radar_sps6(N, 0, YF, ZS)
    v = y(149.0); us.yard_on(N, v, ZF-.38, 5.2, .09); [N.rod((q*3.2, v, ZF-.38), (0, v-1.8, ZF), .05, 6, 'grey') for q in (-1, 1)]; v = y(172.0); us.yard_on(N, v, ZF-.2, 2.6, .06, (.5, .85)); N.rungs(0, y(123.6), YF-.2, ZF-.3, 'z-', .4, .34, .1); N.rungs(0, YF+.4, YT-1.0, ZF-.17, 'z-', .34, .34, .08)
    vs = y(178.0); deck_plate(N, ring_of(0, ZF+.95, .62, n=20), vs, .06, 'dark'); [N.rod((q*.4, vs-.05, ZF+1.2), (0, vs-1.1, ZF), .035, 5, 'grey') for q in (-1, 1)]; radar_sg(N, 0, vs, ZF+.95)
    for q in (-1, 1): N.rod((0, YT-.5, ZF), (q*.6, YT-.3, ZF), .025, 5, 'grey'); N.lathe([(0, 0), (.09, .03), (.09, .1), (0, .13)], q*.6, YT-.3, ZF, 'y', 10, 'dark')
    N.lathe([(.1, 0), (.14, .06), (.14, .2), (0, .26)], 0, YT, ZF, 'y', 12, 'dark')
    # her mainmast: a tripod behind her after funnel, the height finder on its head
    A = P('Mainmast'); out.append(A); pole(A, (0, S2-.05, ZA), (0, YA, ZA), table([(S2, .46), (y(100), .42), (YA, .36)]), 24); A.lathe([(.78, 0), (.78, .1), (.55, .18), (.55, .4), (0, .4)], 0, S2, ZA, 'y', 28, 'grey')
    for q in (-1, 1): a, c = (q*9.6*FT, S2-.05, Z(128.7)), (q*.2, y(113.0), ZA-.1); pole(A, a, c, table([(S2-.05, .27), (y(113), .2)]), 16); A.lathe([(.5, 0), (.5, .08), (.34, .14), (.34, .3), (0, .3)], a[0], S2, a[2], 'y', 20, 'grey')
    v = y(100.0); t = (v-S2)/(y(113)-S2); k = [(q*lerp(9.6*FT, .2, t), v, lerp(Z(128.7), ZA-.1, t)) for q in (1, -1)]; A.rod(k[0], k[1], .08, 8, 'grey'); [A.rod(e, (0, v, ZA), .07, 7, 'grey') for e in k]
    o = ring_of(0, ZA, 1.9, n=28); deck_plate(A, o, YA, .1, 'dark'); lines_on(A, [(a*.96, ZA+(c-ZA)*.96) for a, c in o+[o[0]]], YA, h=.85, wires=2, every=1.3); [A.rod((1.6*math.cos(a), YA-.08, ZA+1.6*math.sin(a)), (.3*math.cos(a), YA-1.9, ZA+.3*math.sin(a)), .06, 6, 'grey') for a in [2*pi*(i+.5)/6 for i in range(6)]]; radar_sps8(A, 0, YA, ZA); A.rungs(0, S2+.5, YA-.2, ZA+.4, 'z+', .4, .34, .11)
    v = y(118.6); us.yard_on(A, v, ZA-.5, 5.9, .08, (.3, .6, .85)); [A.rod((q*3.6, v, ZA-.5), (0, v-1.7, ZA), .05, 6, 'grey') for q in (-1, 1)]; A.tube([(0, y(113.4), ZA-.35), (0, y(119.0), ZA-4.2)], .07, 8, 'grey')


def rigging(out):
    w = P('Rigging'); out.append(w); vf, va = y(149.0)+.05, y(118.6)+.05; zf, za = ZF-.44, ZA-.5
    def aerial(a, b, sag, n=12):
        A, B = Vector(a), Vector(b); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], .012, 4, 'rail')
        for t in (.05, .95): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.05, -.22), (.03, -.12), (.05, -.03), (.03, .05), (.05, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
    for q in (-1, 1):
        for x0, x1 in ((4.7, 5.3), (2.6, 3.3)): aerial((q*x0, vf, zf), (q*x1, va, za), .7)
        w.rod((q*.1, y(180), ZF), (q*2.2, vf, zf), .014, 4, 'rail'); w.rod((q*.14, YF-.4, ZF), (q*1.9, U4+1.3, Z(94.6)), .016, 4, 'rail'); w.rod((q*.1, YF-.5, ZF), (q*1.6, y(116.6), Z(102.4)), .016, 4, 'rail')
        for t in (.45, .55, .65, .75): w.rod((q*7.9*t, y(129.6)-.1, Z(90.3)+.1), (q*(4.4+2.4*(t-.45)), FB+.95, Z(89.9)), .008, 3, 'rail')


# what is hers put over her class's
for k_ in 'KINDS SEATS SHEET number seat deck_quad wing_quad heavy D4 H4 D5 nav_bridge conning pilot_top masts rigging ZA YA YF'.split(): setattr(M_, k_, globals()[k_])
build = M_.build
