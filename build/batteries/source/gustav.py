"""Schwerer Gustav, 80 cm Kanone (E). Published sizes: barrel 32.48 m, 47.3 m over all, 7.1 m wide, 11.6 m high, eight bogies of five axles on two
standard-gauge tracks laid side by side. How it is put together is off a photograph of the loading platform at Sevastopol and photographs of two museum
models. Worked out: the barrel's thickness (off its 400 t; the museum models have it too thin), the well between the girders, the cabin under the platform.
The rails' heads are at y = 0; the trunnions stand over the origin. Bogies are one mesh with eight seats."""
from kit import *
from katyusha import smooth
TC = 2.05; TY = 8.0                               # middle of each track; trunnions
AXLES = [-2.24, -1.12, 0, 1.12, 2.24]
BOGIES = [14.50, 6.15, -7.25, -14.45]
def ax_(s): return 'x' if s > 0 else '-x'
class Big(Part):
    """Fittings drawn for a thing this size: there are thousands of them."""
    def rivet(s, x, y, z, r=.015, ax='y', mat=None): s.lathe([(r, 0), (r*.72, r*.48), (0, r*.6)], x, y, z, ax[-1], 6, mat, 0, 2*pi, RY(pi) if ax == '-x' else RX(pi) if ax in ('-y', '-z') else None)
    def railing(s, pts, h=1.0, mids=1, r=.021, mat=None, every=1.45):
        Q = [Vector(p) for p in pts]
        for k in range(mids+1): s.tube([q+Vector((0, h*(k+1)/(mids+1), 0)) for q in Q], r if k == mids else r*.8, 6, mat)
        for i, (a, b) in enumerate(zip(Q, Q[1:])):
            n = max(1, round((b-a).length/every))
            for j in range(n+(i == len(Q)-2)): q = a+(b-a)*(j/n); s.tube([q, q+Vector((0, h, 0))], r, 6, mat, caps=False); s.cube(.09, .02, .09, q.x, q.y+.01, q.z, mat)

def bogie():
    B = Big('gus_bogie'); B.mat = 'paint'; WR = .47
    # frame: two side plates with a way cut up into each for every axlebox
    edge = [(-2.86, .62), (-2.86, 1.10), (-2.78, 1.20), (2.78, 1.20), (2.86, 1.10), (2.86, .62)]
    low = []
    for z in AXLES[::-1]: low += [(z+.30, .40), (z+.165, .34), (z+.165, .74), (z-.165, .74), (z-.165, .34), (z-.30, .40)] ; low += [(z-.40, .62), (z-.72, .62)] if z > AXLES[0] else []
    for s in (-1, 1):
        x = s*1.00
        B.side(edge+low, .035, x, c=.004)
        B.box(.10, .035, 5.60, s*1.055, 1.185, 0, .006); B.tube([(s*1.022, .655, 2.80), (s*1.022, .655, -2.80)], 0, sq=(.05, .03)) if False else None
        B.rivets((s*1.0175, 1.125, -2.70), (s*1.0175, 1.125, 2.70), 40, .017, ax_(s))
        for z in AXLES:
            # wheel: dished disc, tyre and flange, on its axle
            B.lathe([(.082, -.09), (.14, -.05), (.36, -.012), (.40, -.055), (WR+.026, -.050), (WR+.030, -.028), (WR, .000), (WR-.004, .078), (.40, .085), (.36, .022), (.14, .10), (.082, .115)], s*.7175, WR, z, ax_(s), 24, 'wheel')
            # axlebox in its guides, cover and cap, leaf spring over it with buckle and hangers
            B.box(.20, .33, .30, s*1.03, .50, z, .025); B.lathe([(.115, 0), (.112, .03), (.05, .034), (.046, .055), (0, .058)], s*1.13, WR, z, ax_(s), 16)
            for q in (-1, 1): B.box(.12, .42, .035, s*1.055, .55, z+q*.185, .006); B.box(.09, .05, .09, s*1.055, .355, z+q*.17, .008)
            for i in range(5):
                L = .50-.085*i; y = .755+.024*i; B.tube([(s*1.075, y+.045*(k/2)**2*(1-i*.08), z+L*k/2) for k in range(-2, 3)], 0, sq=(.10, .022))
            B.box(.125, .15, .10, s*1.075, .80, z, .010)
            for q in (-1, 1): B.cyl(.016, .20, s*1.075, .885, z+q*.485, 'y', 6, .003, 'worn'); B.box(.11, .05, .07, s*1.06, .985, z+q*.485, .008); B.cyl(.028, .13, s*1.075, .80, z+q*.485, 'x', 8, .004)
        # brake blocks hung between the wheels
        for a, b in zip(AXLES, AXLES[1:]):
            m = (a+b)/2
            for q in (-1, 1): B.lathe([(.478, -.045), (.535, -.045), (.535, .045), (.478, .045), (.478, -.045)], s*.7175, WR, m-q*.56, 'x', 6, 'black', a0=(D(8) if q < 0 else D(155)), a1=(D(25) if q < 0 else D(172))); 
            B.tube([(s*.76, 1.08, m-.03), (s*.76, .62, m-.05)], 0, sq=(.05, .025)); B.tube([(s*.76, 1.08, m+.03), (s*.76, .62, m+.05)], 0, sq=(.05, .025))
        B.box(.02, .13, .24, s*1.028, 1.02, 0, .003, 'white') if False else B.box(.012, .10, .20, s*1.024, .93, .56, .002, 'black')
    for z in AXLES: B.cyl(.082, 1.86, 0, WR, z, 'x', 16, .004, 'steel')
    for z in (-2.80, -1.68, -.56, .56, 1.68, 2.80): B.box(1.965, .34, .06, 0, .98, z, .008)
    B.box(1.965, .03, 5.62, 0, 1.165, 0, .004); B.lathe([(0, 1.18), (.46, 1.18), (.46, 1.24), (.40, 1.27), (0, 1.27)], ax='y', seg=36); B.bolts(12, .42, 0, 1.235, 0, 'y', .02)
    B.cyl(.12, .55, .30, .72, .56, 'z', 18, .02); B.tube([(0, .62, -2.5), (0, .62, 2.5)], .025, 8, 'worn')
    return B

def rail(P, pts, h=1.02): P.railing(pts, h, 1, .021, 'paint', 1.45)
def deckplate(P, x0, x1, z0, z1, y, t=.035):
    """Chequered plate on its angles, in lengths as it was laid."""
    n = max(1, round(abs(z1-z0)/2.0)); w = abs(x1-x0); L = (z1-z0)/n
    for i in range(n): P.box(w, t, abs(L)-.012, (x0+x1)/2, y-t/2, z0+L*(i+.5), .004, 'tread')
    for x in (x0, x1): P.box(.03, .10, abs(z1-z0), x, y-.055, (z0+z1)/2, .005)
def ribs(P, zs, x, d, y0, y1, w=.022, foot=True):
    """Upright stiffeners off a web at x, d deep (signed); y0, y1 functions of z."""
    for z in zs:
        a, b = y0(z), y1(z)
        if b-a < .12: continue
        P.cube(abs(d), b-a, w, x+d/2, (a+b)/2, z)
        P.cube(.014, b-a, .11, x+d, (a+b)/2, z)

TOP = [(12.3, 3.88), (4.2, 5.05), (-5.4, 5.05), (-12.1, 3.45)]
def ytop(z):
    for (a, p), (b, q) in zip(TOP, TOP[1:]):
        if b <= z <= a: return p+(q-p)*(a-z)/(a-b)
    return TOP[0][1] if z > 0 else TOP[-1][1]
def yfl(z): return 3.20 if -6.5 <= z <= 6.5 else 3.20-(abs(z)-6.5)*.055                 # flange between ribbed web and smooth box
def ybot(z): return .36 if -4.05 < z < 2.95 else 1.98
def girder(P, s):
    c = s*TC
    # smooth upper box, its deck of chequered plate, butt straps and rivets
    zs = [12.3, 9.6, 6.9, 4.2, 1.8, -.6, -3.0, -5.4, -8.7, -12.1]
    P.loft([[(c-.62, yfl(z), z), (c+.62, yfl(z), z), (c+.62, ytop(z), z), (c-.62, ytop(z), z)] for z in zs])
    for a, b in zip(TOP, TOP[1:]):
        L = math.hypot(a[0]-b[0], a[1]-b[1]); n = round(L/1.9); an = math.atan2(a[1]-b[1], a[0]-b[0])
        for i in range(n):
            t = (i+.5)/n; P.box(1.44, .03, L/n-.012, c, a[1]+(b[1]-a[1])*t+.018, a[0]+(b[0]-a[0])*t, .004, 'tread', RX(-an))
        for q in (-1, 1): P.tube([(c+q*.71, a[1]-.03, a[0]), (c+q*.71, b[1]-.03, b[0])], 0, sq=(.02, .11))
    for z in (4.75, 4.05, -5.2, -5.9):                        # straps where the lengths are bolted together
        for q in (-1, 1): P.cube(.02, ytop(z)-yfl(z)-.14, .20, c+q*.625, (ytop(z)+yfl(z))/2-.01, z); P.rivets((c+q*.635, yfl(z)+.14, z), (c+q*.635, ytop(z)-.16, z), 7, .024, ax_(q))
    for q in (-1, 1):
        for a, b in ((12.1, 4.9), (3.9, -5.0), (-6.1, -11.9)): P.rivets((c+q*.622, yfl(a)+.10, a), (c+q*.622, yfl(b)+.10, b), round(abs(a-b)/.24), .016, ax_(q))
    # ribbed lower box: web, three flanges, upright ribs both faces, the big bolts under the top flange
    Z = [12.3, 8.6, 5.0, 2.96]; Z2 = [-4.06, -6.5, -9.0, -12.1]
    P.loft([[(c-.74, 1.98, z), (c+.74, 1.98, z), (c+.74, yfl(z), z), (c-.74, yfl(z), z)] for z in (12.3, 9.0, 6.5, 0, -6.5, -9.0, -12.1)])
    P.box(1.48, 1.64, 7.0, c, 1.17, -.55, .01)
    for (za, zb) in ((12.3, 6.5), (6.5, -6.5), (-6.5, -12.1)):
        P.tube([(c, yfl(za)+.0, za), (c, yfl(zb)+.0, zb)], 0, sq=(2.02, .05))
    for za, zb in ((12.3, 2.9), (-4.0, -12.1)): P.box(1.96, .045, abs(za-zb), c, 1.975, (za+zb)/2, .006)
    P.box(2.02, .06, 7.1, c, .36, -.55, .008)
    n = 38; zr = [12.05-i*(24.0/n) for i in range(n+1)]
    for q in (-1, 1):
        x = c+q*.74
        ribs(P, zr, x, q*.235, lambda z: ybot(z)+.03, lambda z: yfl(z)-.03)
        for y in (2.42,): P.box(.12, .03, 24.2, x+q*.06, y, .1, .004)
        P.box(.16, .035, 6.9, x+q*.08, 1.32, -.55, .004)
        for a, b in zip(zr, zr[1:]):
            m = (a+b)/2
            for d in (-.13, .13): P.lathe([(.066, 0), (.060, .055), (0, .075)], x, yfl(m)-.20, m+d, ax_(q), 7)
            if q == s and -4 < m < 2.9: P.box(.18, .20, .30, x+q*.10, 1.05, m, .010); P.bolt(x+q*.19, 1.05, m-.09, .018, ax=ax_(q)); P.bolt(x+q*.19, 1.05, m+.09, .018, ax=ax_(q))
    for z, w in ((12.32, 1), (-12.12, -1)):
        P.box(1.42, 1.15, .04, c, 2.6, z, .006); [P.box(.03, 1.1, .12, c+d, 2.6, z+w*.06, .004) for d in (-.62, -.2, .2, .62)]; P.bolts(8, .20, c, 2.65, z+w*.02, 'z' if w > 0 else '-z', .022)

def bolster(P, s, z0, z1, zm, end):
    """What bridges two bogies: side plates that dip between them, a deck, the pivot the girder stands on. end: +1 fore, -1 aft."""
    c = s*TC; a, b = max(z0, z1), min(z0, z1)
    for q in (-1, 1):
        x = c+q*1.44
        o = [(a, 1.28), (a, 1.60), (b, 1.60), (b, 1.28), (zm-1.3-(1.6 if end > 0 else 1.7), 1.18), (zm-.75, .56), (zm+.75, .56), (zm+1.3+(1.7 if end > 0 else 1.6), 1.18)]
        P.side(o, .03, x, [[(zm+d-.13, 1.02), (zm+d+.13, 1.02), (zm+d+.13, 1.14), (zm+d-.13, 1.14)] for d in (-1.25, 1.25)], c=.004)
        e = o[3:]+[o[0]]; P.tube([(x+q*.045, y, z) for z, y in e], 0, sq=(.13, .025) if False else (.025, .13)); P.box(.13, .03, a-b, x+q*.045, 1.585, (a+b)/2, .004)
        for i in range(1, round((a-b)/.72)):
            z = b+(a-b)*i/round((a-b)/.72); d = min(1, max(0, (abs(z-zm)-.75)/2.2)); yb = .58+(1.20-.58)*d; P.cube(.11, 1.57-yb, .018, x+q*.06, (1.57+yb)/2, z)
        P.rivets((x+q*.017, 1.53, a-.1), (x+q*.017, 1.53, b+.1), round((a-b)/.22), .015, ax_(q))
    P.box(1.7, .95, 1.55, c, 1.08, zm, .03); P.box(2.86, .10, a-b-.05, c, 1.50, (a+b)/2, .008); deckplate(P, c-1.47, c+1.47, a, b, 1.645)
    P.lathe([(0, 1.64), (.80, 1.64), (.80, 1.72), (.66, 1.76), (.60, 1.96), (0, 1.96)], c, 0, zm, 'y', 40); P.bolts(16, .73, c, 1.735, zm, 'y', .030)
    P.box(2.6, .22, .10, c, 1.36, a-.06, .008); P.box(2.6, .22, .10, c, 1.36, b+.06, .008)

def base(P):
    P.mat = 'paint'
    for s in (-1, 1):
        c = s*TC; o = s*(TC+1.44)
        girder(P, s)
        bolster(P, s, 5.65, 14.30, 10.32, 1); bolster(P, s, -7.75, -14.60, -10.85, -1)
        # ---- open ends over the outer bogies: planks, buffers, coupling hook, hand brake, lamp irons, steps
        for e, z0, z1 in ((1, 14.42, 17.36), (-1, -14.72, -17.31)):
            n = 16
            for i in range(n): P.box(2.02, .045, abs(z1-z0)/n-.012, c, 1.295, z0+(z1-z0)*(i+.5)/n, .005, 'wood')
            for q in (-1, 1): P.box(.14, .11, abs(z1-z0), c+q*.92, 1.235, (z0+z1)/2, .008)
            P.box(1.7, .06, abs(z1-z0), c, 1.24, (z0+z1)/2, .008); P.box(2.30, .34, .09, c, 1.10, z1+e*.05, .012); P.box(.34, .05, .03, c, 1.02, z1+e*.10, .004)
            for q in (-1, 1):
                x = c+q*.875
                with P.at(T(x, 1.055, z1+e*.09) @ (Matrix.Identity(4) if e > 0 else RY(pi))):
                    P.box(.32, .32, .03, 0, 0, .012, .006); [P.bolt(a, b, .027, .018, ax='z') for a in (-.12, .12) for b in (-.12, .12)]
                    P.lathe([(0, .02), (.125, .02), (.115, .08), (.10, .10), (.10, .36), (.106, .37), (.106, .40), (.075, .40), (.070, .56), (.13, .585), (.225, .60), (.228, .625), (.16, .655), (0, .665)], 0, 0, 0, 'z', 28)
                P.tube([(c+q*1.10, .93, z1-e*.05), (c+q*1.16, .55, z1-e*.10), (c+q*1.16, .55, z1-e*.48), (c+q*1.10, .93, z1-e*.53)], 0, sq=(.045, .012)); P.box(.20, .025, .42, c+q*1.17, .55, z1-e*.29, .005, 'tread')
                P.tube([(c+q*1.08, 1.31, z1-e*.04), (c+q*1.08, 2.25, z1-e*.04)], .016, 8); P.tube([(c+q*1.08, 1.75, z1-e*.04), (c+q*1.08, 1.75, z1-e*.55), (c+q*1.08, 1.31, z1-e*.55)], .016, 8)
                P.tube([(c+q*.62, 1.05, z1+e*.12), (c+q*.62, .80, z1+e*.24), (c+q*.60, .45, z1+e*.24)], .025, 8, 'rubber'); P.cyl(.035, .06, c+q*.62, 1.05, z1+e*.13, 'z', 12, .005, 'worn')
            P.tube([(c, 1.06, z1+e*.10), (c, 1.06, z1+e*.32), (c, 1.00, z1+e*.40), (c, .92, z1+e*.36), (c, .93, z1+e*.29)], .032, 10, 'worn')
            for k in range(3): P.ring(.055, .015, c, .86-.105*k, z1+e*.33, 'x' if k % 2 else 'z', 16, 6, 'worn')
            P.cyl(.05, 1.0, c-s*.55, 1.80, z0+e*.9, 'y', 16, .01); P.lathe([(0, 1.30), (.12, 1.30), (.12, 1.34), (.055, 1.40), (0, 1.40)], c-s*.55, 0, z0+e*.9, 'y', 20); P.handwheel(.20, c-s*.55, 2.32, z0+e*.9, 'y', spokes=5)
            P.box(.42, .20, .34, c+s*.45, 1.42, z0+e*.55, .02); P.box(.44, .02, .36, c+s*.45, 1.53, z0+e*.55, .004)
        # ---- bolster decks: rails along both edges, cabinets, the drums at the girders' ends
        rail(P, [(o, 1.645, 5.75), (o, 1.645, 14.22), (c, 1.645, 14.22)]); rail(P, [(o, 1.645, -7.85), (o, 1.645, -14.52), (c, 1.645, -14.52)])
        for x, z, w, h, d in ((c+s*.62, 13.55, 1.25, .92, .80), (c-s*.72, 13.45, .95, .62, .75), (c+s*.55, -13.40, 1.35, .85, 1.05), (c-s*.75, -13.55, .85, .70, .70)):
            P.box(w, h, d, x, 1.645+h/2, z, .02); P.box(w+.05, .03, d+.05, x, 1.66+h, z, .006); P.box(w*.42, h*.72, .015, x-w*.22, 1.645+h*.48, z+math.copysign(d/2, z), .004); P.box(w*.42, h*.72, .015, x+w*.24, 1.645+h*.48, z+math.copysign(d/2, z), .004)
            for q in (-.22, .24): P.box(.025, .10, .03, x+q*w+.12, 1.645+h*.5, z+math.copysign(d/2+.015, z), .004, 'worn')
            for q in (-1, 1): [P.box(.015, .012, d*.6, x+q*w/2, 1.645+h*(.35+.07*k), z, .002, 'black') for k in range(6)]
        for z in (12.72, -12.50):
            P.cyl(.34, 1.50, c, 2.10, z, 'x', 32, .03); P.cyl(.36, .06, c-.55, 2.10, z, 'x', 32, .008); P.cyl(.36, .06, c+.55, 2.10, z, 'x', 32, .008); [P.bolts(8, .27, c+q*.75, 2.10, z, ax_(q), .022) for q in (-1, 1)]
            P.box(1.1, .16, .55, c, 1.72, z, .015); P.cyl(.21, .62, c-s*.35, 2.66, z, 'x', 24, .02); P.box(.45, .16, .34, c-s*.35, 2.46, z, .012); P.cyl(.13, .16, c+s*.06, 2.66, z, 'x', 18, .02)
        # ---- gallery along the girder amidships, on brackets, joining the two decks
        deckplate(P, c+s*.98, o, 5.60, -7.72, 1.645)
        for i in range(9): z = 2.7-i*.80; P.loft([[(c+s*.76, 1.60, z-.01), (o, 1.60, z-.01), (c+s*.76, 1.05, z-.01)][::s], [(c+s*.76, 1.60, z+.01), (o, 1.60, z+.01), (c+s*.76, 1.05, z+.01)][::s]][::-1])
        rail(P, [(o, 1.645, 5.60), (o, 1.645, -7.72)])
        # ---- rails up the girders' sloping tops, and a short flight up to the first of the slope
        for A, B in ((TOP[0], TOP[1]), (TOP[2], TOP[3])): rail(P, [(c+s*.66, A[1]+.03, A[0]-(.08 if A[0] > 0 else 0)), (c+s*.66, B[1]+.03, B[0]+(.08 if B[0] < 0 else 0))], .98)
        for z in (12.0, -11.8): P.ladder(ytop(z)-1.65, .42, c+s*.95, 1.65, z, RY(pi/2))
        # ---- lower gallery, along the flat of the girder's top
        deckplate(P, c+s*.60, c+s*1.38, 4.3, -5.3, 5.10); rail(P, [(c+s*.75, 5.10, 4.25), (c+s*1.35, 5.10, 4.25), (c+s*1.35, 5.10, -5.25), (c+s*.75, 5.10, -5.25)])
        for i in range(8): z = 3.9-i*1.25; P.bar((c+s*1.32, 5.02, z), (c+s*.62, 4.35, z), .05, .05)
        # ==== upper carriage: cheek and its outer wall, both with lightening holes; ribs between; trunnion block
        x = s*1.56
        ch = [(4.55, 5.05), (4.40, 6.30), (2.35, 6.85)]+[(1.02*math.cos(a), TY+1.02*math.sin(a)) for a in [D(-20)+D(220)*i/22 for i in range(23)]]+[(-2.45, 6.85), (-4.35, 6.30), (-4.55, 5.05)]
        hl = [circ(.36, 22, 3.25, 5.75), circ(.46, 24, 1.85, 6.10), circ(.46, 24, -1.85, 6.10), circ(.36, 22, -3.25, 5.75), circ(.30, 20, .60, 6.15), circ(.30, 20, -.60, 6.15)]
        P.side(ch, .07, x-s*.14, hl, c=.008); P.side(ch, .07, x+s*.20, hl, c=.008)
        P.tube([(x+s*.03, y, z) for z, y in ch], 0, sq=(.50, .05) if False else (.05, .50))
        for r, zc, yc in ((.36, 3.25, 5.75), (.46, 1.85, 6.10), (.46, -1.85, 6.10), (.36, -3.25, 5.75)): P.ring(r, .028, x+s*.235, yc, zc, 'x', 28, 8)
        P.cyl(.86, .56, x+s*.02, TY, 0, 'x', 56, .03); P.cyl(.74, .14, x+s*.36, TY, 0, 'x', 48, .03); P.cyl(.34, .10, x+s*.46, TY, 0, 'x', 32, .02, 'worn')
        P.bolts(16, .60, x+s*.43, TY, 0, ax_(s), .055, .07, mat='worn'); P.bolts(20, .795, x+s*.30, TY, 0, ax_(s), .032)
        for i in range(13):                                        # the struts that spread from the trunnion to the girder
            a = D(-158+i*(136/12)); r1 = 2.55/max(.36, abs(math.sin(a))) if True else 0; zb = max(-4.3, min(4.3, .88*math.cos(a)*0+math.cos(a)*r1)); P.bar((x+s*.34, TY+.84*math.sin(a), .84*math.cos(a)), (x+s*.52, 5.13, zb), .075, .05)
        for zz in (4.3, 3.6, 2.9, 2.2, 1.5, .8, 0, -.8, -1.5, -2.2, -2.9, -3.6, -4.3):          # ribbed wall behind them
            P.box(.12, 1.32, .035, x+s*.30, 5.72, zz, .004); [P.cyl(.045, .06, x+s*.27, y, zz-.35, 'x', 8, .01) for y in (5.30, 5.62, 6.18) if zz > -4.2]
        P.box(.34, .12, 9.1, x+s*.30, 5.12, 0, .01); P.box(.30, .06, 9.0, x+s*.30, 6.42, 0, .008)
        # deck beside the trunnions, its brackets, its rail; the thick pipe rails and lockers seen at Sevastopol
        deckplate(P, s*1.92, s*3.40, 4.6, -4.55, 6.62); rail(P, [(s*1.95, 6.62, 4.56), (s*3.37, 6.62, 4.56), (s*3.37, 6.62, -4.55)])
        for i in range(8): z = 4.3-i*1.25; P.bar((s*3.32, 6.52, z), (s*1.88, 5.72, z), .06, .06); P.box(1.42, .10, .05, s*2.65, 6.535, z, .006)
        for z, w in ((3.75, .85), (2.45, .6)): P.box(.62, .68, w, s*2.32, 6.96, z, .018); P.box(.66, .03, w+.04, s*2.32, 7.31, z, .005); P.box(.02, .10, .03, s*2.64, 7.0, z, .004, 'worn')
        P.ladder(1.75, .46, s*2.75, 5.12, 4.95, RX(-.17)); P.tube([(s*2.50, 5.6, 5.0), (s*2.50, 7.45, 4.72), (s*2.50, 7.62, 4.50), (s*2.50, 7.55, 4.30)], .02, 8); P.tube([(s*3.0, 5.6, 5.0), (s*3.0, 7.45, 4.72), (s*3.0, 7.62, 4.50), (s*3.0, 7.55, 4.30)], .02, 8)
        deckplate(P, s*1.43, s*3.35, 5.6, 4.32, 5.12); rail(P, [(s*3.32, 5.12, 4.34), (s*3.32, 5.12, 5.56), (s*1.5, 5.12, 5.56)])
        for k in range(3): P.tube([(s*2.05, 6.72+k*.10, 1.9), (s*2.05, 6.72+k*.10, -4.4)], .028, 8, 'worn')
        # elevating gear: pinion shaft, gearcase and motor on the cheek's foot
        P.box(.60, .75, 1.0, s*1.18, 5.40, 2.85, .03); P.cyl(.27, .85, s*1.18, 5.55, 3.85, 'z', 28, .03); P.bolts(8, .21, s*1.18, 5.55, 4.275, 'z', .02); P.cyl(.16, .5, s*1.02, 5.55, 2.35, 'x', 20, .02, 'worn')
        # ==== loading platform: deep plate girder, stiffened, on its rear legs
        X = s*2.80
        P.box(.05, 1.36, 13.2, X, 5.75, -11.0, .006); P.box(.34, .05, 13.2, X, 6.42, -11.0, .006); P.box(.34, .05, 13.2, X, 5.08, -11.0, .006)
        for i in range(15):
            z = -4.55-i*.92
            for q in (-1, 1): P.box(.14, 1.29, .02, X+q*.095, 5.75, z, .003)
        P.rivets((X+s*.025, 6.33, -4.5), (X+s*.025, 6.33, -17.5), 60, .015, ax_(s)); P.rivets((X+s*.025, 5.17, -4.5), (X+s*.025, 5.17, -17.5), 60, .015, ax_(s))
        for a, b in ((-9.3, -8.3), (-11.0, -12.1)): P.bar((X+s*.10, 5.12, a), (X+s*.10, 6.38, b), .12, .02)
        P.box(.32, .75, .50, s*2.55, 5.45, -4.55, .02); P.box(.45, .30, .55, s*2.40, 5.18, -4.9, .02)
        deckplate(P, s*1.18, s*3.36, -4.60, -17.60, 6.50); rail(P, [(s*3.33, 6.50, -4.60), (s*3.33, 6.50, -17.58)])
        for i in range(14): z = -4.9-i*.95; P.bar((s*3.30, 6.42, z), (X+s*.05, 5.85, z), .045, .045)
        for d in (-.46, .46):                                      # trolley rails along it
            P.box(.05, .07, 12.4, s*1.98+d, 6.55, -11.2, .006, 'worn'); P.box(.12, .02, 12.4, s*1.98+d, 6.515, -11.2, .003)
        # ---- hoist: two masts down to the bogie, head beam, winch, hook, stays, climbing cleats
        for z in (-15.55, -16.75):
            for q in (-1, 1): P.box(.02, 10.10, .24, X+q*.12, 6.30, z, .003)
            P.box(.24, 10.10, .02, X, 6.30, z, .002); P.box(.42, .06, .42, X, 1.32, z, .008)
            for i in range(13): P.tube([(X+s*.14, 7.0+i*.33, z), (X+s*.30, 7.03+i*.33, z)], .014, 6)
            for y in (2.6, 4.2): P.box(.34, .30, .34, X, y, z, .02)
        for y in (3.4, 5.02, 8.55): P.box(.16, .18, 1.2, X, y, -16.15, .01)
        P.box(.50, .30, 1.85, X, 11.02-.10, -16.15, .02); P.box(.62, .05, 2.0, X, 11.09, -16.15, .008); P.cyl(.24, 1.25, X, 11.36, -16.05, 'z', 28, .03); [P.cyl(.255, .04, X, 11.36, -16.05+d, 'z', 28, .006) for d in (-.45, -.15, .15, .45)]; P.cyl(.17, .45, X, 11.36, -16.88, 'z', 22, .03); P.box(.36, .22, .36, X, 11.22, -15.40, .02)
        for d in (-.06, .06): P.tube([(X-s*0, 10.8, -16.15+d), (X, 9.75, -16.15+d)], .012, 6, 'worn')
        P.side([(-15.98, 9.75), (-15.92, 9.45), (-16.02, 9.05), (-16.28, 9.05), (-16.38, 9.45), (-16.32, 9.75)], .16, X, c=.02); P.cyl(.13, .20, X, 9.45, -16.15, 'x', 20, .02, 'worn'); P.tube([(X, 9.05, -16.15), (X, 8.90, -16.15), (X, 8.82, -16.06), (X, 8.72, -16.08), (X, 8.68, -16.18), (X, 8.75, -16.27)], .03, 8, 'worn')
        for z, zz in ((-15.55, -13.9), (-16.75, -14.3)): P.bar((X-s*.10, 8.9, z), (X-s*.55, 6.52, zz), .035)
        P.box(.14, .10, 1.3, X, 9.9, -16.15, .01); [P.bar((X+s*.05, 9.9, z), (X+s*.55, 10.15, z), .02) for z in (-15.6, -16.7)]; P.tube([(X+s*.55, 10.15, -15.5), (X+s*.55, 10.15, -16.8)], .018, 8)
        # balcony behind
        deckplate(P, s*1.6, s*3.0, -17.62, -18.60, 5.62); rail(P, [(s*1.62, 5.62, -17.66), (s*1.62, 5.62, -18.57), (s*2.97, 5.62, -18.57), (s*2.97, 5.62, -17.66)]); [P.bar((s*x, 5.55, -18.5), (s*x, 5.10, -17.62), .05, .05) for x in (1.75, 2.8)]
        # what is on the rails: a trolley a side
        trolley(P, s*1.98, -11.3)
    # ==== between the girders: cross beams, front and rear diaphragms with holes, bracing in the slopes
    for z in (2.6, 1.2, -.2, -1.6, -3.0, -3.9): P.box(2.62, .55, .20, 0, .66, z, .02)
    P.box(2.62, .05, 6.9, 0, .96, -.55, .005, 'tread')
    for z in (12.0, 5.0, -5.6, -11.8):
        h = 2.0; P.front([(-1.32, h), (1.32, h), (1.32, yfl(z)+.35), (.9, yfl(z)+.55), (-.9, yfl(z)+.55), (-1.32, yfl(z)+.35)], .06, z, [circ(.30, 20, -.62, 2.72), circ(.30, 20, .62, 2.72)], c=.008)
        [P.ring(.30, .03, q*.62, 2.72, z+math.copysign(.03, z), 'z', 24, 8) for q in (-1, 1)]
    for a, b in ((11.6, 5.3), (-6.0, -11.4)):
        for q in (-1, 1): P.bar((q*1.28, 3.0, a), (-q*1.28, 3.0, b), .13, .08)
        P.box(2.60, .05, abs(a-b), 0, 2.05, (a+b)/2, .006)
    for z, y in ((4.55, 5.55), (-5.25, 4.60)): P.box(2.90, 1.0, .10, 0, y, z, .01); P.box(2.90, .10, .34, 0, y+.51, z, .01)
    # ==== loading platform across: beams, the raised table before the breech, the rammer behind it
    for i in range(11): P.box(5.55, .42, .10, 0, 6.18, -6.14-i*1.12, .008)
    for q in (-1, 1): P.box(1.62, .42, .10, q*1.99, 6.18, -4.95, .008); P.box(.05, .52, 1.6, q*1.20, 6.23, -5.38, .006)
    P.box(5.6, 1.36, .06, 0, 5.75, -17.57, .008); deckplate(P, -1.20, 1.20, -8.4, -17.60, 6.50); rail(P, [(-3.33, 6.50, -17.58), (3.33, 6.50, -17.58)])
    P.box(2.36, .62, 2.30, 0, 6.80, -7.27, .012); [P.box(2.40, .02, .55, 0, 7.12, -6.42-i*.57, .006, 'tread') for i in range(4)]
    for q in (-1, 1): [P.box(.03, .56, .06, q*1.195, 6.80, -6.25-i*.51, .004) for i in range(5)]; P.box(.10, .10, 2.30, q*.42, 7.18, -7.27, .01, 'worn')
    for q in (-1, 1):
        P.side([(-8.45, 6.50), (-8.45, 7.45), (-9.0, 7.62), (-13.2, 7.62), (-14.1, 6.95), (-14.1, 6.50)], .05, q*.52, [[(-9.0-k*1.05, 6.72), (-9.75-k*1.05, 6.72), (-9.75-k*1.05, 7.32), (-9.0-k*1.05, 7.32)] for k in range(4)], c=.006); P.box(.20, .05, 4.2, q*.52, 7.64, -11.1, .006)
        P.cyl(.13, 3.3, q*.40, 8.36, -10.7, 'z', 22, .015); P.cyl(.16, .20, q*.40, 8.36, -9.15, 'z', 22, .012); P.cyl(.16, .20, q*.40, 8.36, -12.25, 'z', 22, .012)
    P.cyl(.27, 5.2, 0, TY, -10.9, 'z', 32, .02); P.cyl(.20, .9, 0, TY, -8.15, 'z', 28, .01, 'steel'); P.lathe([(0, -7.80), (.30, -7.80), (.345, -7.74), (.345, -7.60), (.30, -7.55), (0, -7.55)], 0, TY, 0, 'z', 32)
    for z in (-8.7, -10.2, -11.7, -13.2): P.front([(-.62, 7.62), (.62, 7.62), (.62, 7.78), (.36, 8.26), (-.36, 8.26), (-.62, 7.78)], .10, z, c=.012)
    P.box(1.15, .95, 1.1, 0, 7.45, -14.35, .03); P.gear(.50, .14, 40, .72, 7.95, -13.6, 'x', ri=.36, mat='paint'); [P.bar((.72, 7.95, -13.6), (.72, 7.95+.40*math.sin(a), -13.6+.40*math.cos(a)), .025) for a in [2*pi*i/6 for i in range(6)]]; P.cyl(.08, 1.7, 0, 7.95, -13.6, 'x', 16, .01, 'worn'); P.cyl(.24, .85, -.05, 8.18, -14.35, 'x', 28, .03); P.bolts(8, .19, .375, 8.18, -14.35, 'x', .018)
    P.box(.70, 1.05, .5, 0, 7.02, -15.6, .02); P.box(.60, .30, .03, 0, 7.38, -15.34, .006, 'black', RX(-.3)); [P.cyl(.05, .02, -.2+.2*i, 7.40, -15.32, 'z', 16, .003, 'white', r=RX(-.3)) for i in range(3)]; [P.bar((d, 7.55, -15.55), (d, 7.80, -15.62), .012) for d in (-.15, 0, .15)]
    # ==== the machinery house slung beneath, its gallery, ladder and doors
    P.box(2.44, 1.52, 5.9, 0, 4.24, -12.2, .02); P.box(2.52, .05, 6.0, 0, 3.47, -12.2, .006); [P.box(2.50, 1.46, .05, 0, 4.24, -9.4-i*1.12, .004) for i in range(6)]
    for q in (-1, 1): [(P.box(.02, .52, .34, q*1.225, 4.42, -9.95-i*1.12, .003, 'glass'), P.ring(.04, .010, q*1.235, 4.0, -9.75-i*1.12, 'x', 10, 6, 'worn')) for i in range(5)]
    P.box(.80, 1.25, .03, 0, 4.18, -15.16, .006); P.box(.70, .02, .05, 0, 4.86, -15.18, .004); P.cyl(.02, .12, .30, 4.15, -15.20, 'y', 10, .003, 'worn'); deckplate(P, -1.25, 1.25, -15.2, -16.2, 3.50); rail(P, [(-1.22, 3.5, -15.2), (-1.22, 3.5, -16.17), (.55, 3.5, -16.17)]); P.ladder(2.2, .42, .90, 1.32, -16.24)
    [P.box(.10, .30, .10, q*1.0, 5.06, z, .01) for q in (-1, 1) for z in (-9.6, -12.2, -14.8)]
    P.tube(smooth([(.6, 3.45, -9.5), (.6, 3.2, -8.9), (.7, 2.6, -8.3), (.8, 2.12, -7.0), (.8, 2.12, -6.0)], 4), .05, 10, 'rubber')
    return P
def trolley(P, x, z):
    """Port: a 4.8-tonne high-explosive shell on its trolley. Starboard: a charge in its brass case."""
    for d in (-.46, .46):
        P.box(.08, .16, 3.0, x+d*.82, 6.88, z, .012)
        for zz in (-1.1, 1.1): P.lathe([(0, -.05), (.17, -.05), (.17, -.028), (.145, -.02), (.145, .04), (0, .04)], x+d, 6.732, z+zz, ax_(-1 if d > 0 else 1), 24, 'wheel')
    for zz in (-1.1, 1.1): P.cyl(.035, 1.0, x, 6.735, z+zz, 'x', 12, .003, 'worn')
    for zz in (-1.2, -.4, .5, 1.2):
        P.box(.86, .09, .14, x, 6.93, z+zz, .012)
        P.front([(x-.40, 6.96), (x+.40, 6.96), (x+.40, 7.18)]+[(x+.42*math.cos(a), 7.40+.42*math.sin(a)) for a in [D(-28)-D(124)*i/12 for i in range(13)]]+[(x-.40, 7.18)], .08, z+zz, c=.008)
    if x > 0:
        P.lathe([(0, -2.05), (.36, -2.05), (.385, -2.02), (.395, -1.70), (.395, -1.62), (.404, -1.61), (.404, -1.50), (.395, -1.49), (.395, -1.38), (.404, -1.37), (.404, -1.26), (.395, -1.25), (.397, .55), (.385, .95), (.345, 1.40), (.275, 1.80), (.175, 2.12), (.085, 2.28), (.075, 2.34), (.03, 2.42), (0, 2.42)], x, 7.41, z, 'z', 40, 'shell')
        for q in (-1.555, -1.315): P.lathe([(.4045, q-.045), (.409, q-.04), (.409, q+.04), (.4045, q+.045)], x, 7.41, z, 'z', 40, 'copper')
    else:
        P.lathe([(0, -1.62), (.12, -1.62), (.13, -1.60), (.36, -1.60), (.445, -1.60), (.445, -1.54), (.415, -1.53), (.405, -1.48), (.398, 1.45), (.38, 1.47), (.38, 1.42), (0, 1.42)], x, 7.41, z, 'z', 40, 'brass')
    for zz in (-.8, .85): P.tube([(x+.428*math.cos(a), 7.41+.428*math.sin(a), z+zz) for a in [D(-20)+D(220)*i/16 for i in range(17)]], 0, sq=(.07, .012), mat='worn')

def cradle(G):
    G.mat = 'paint'
    # ring cradle: collar in front, open cage of longerons and hoops round the barrel, solid drum at the trunnions
    G.lathe([(.905, 4.02), (1.17, 4.02), (1.20, 3.98), (1.20, 3.74), (1.14, 3.70), (1.06, 3.68), (1.06, 1.45), (1.12, 1.40), (1.18, 1.38), (1.18, -1.05), (1.12, -1.10), (1.06, -1.12), (1.06, -2.02), (1.10, -2.05), (1.10, -2.22), (.905, -2.22)], ax='z', seg=64)
    G.lathe([(.905, 4.02), (.905, -2.22)], ax='z', seg=64, mat='bore'); G.bolts(24, 1.06, 0, 0, 4.02, 'z', .032)
    for z in (3.05, 2.40, 1.80): G.lathe([(1.055, z-.09), (1.13, z-.09), (1.14, z-.08), (1.14, z+.08), (1.13, z+.09), (1.055, z+.09)], ax='z', seg=64)
    for i in range(12):
        a = 2*pi*(i+.5)/12
        with G.at(RZ(a)): G.box(.12, .13, 2.30, 1.11, 0, 2.55, .012); [G.bolt(1.17, 0, z, .024, ax='x') for z in (3.40, 2.73, 2.10, 1.62)]
    for a in (0, pi):
        with G.at(RZ(a)): G.cyl(.30, .08, 1.14, 0, 2.73, 'x', 28, .015); G.bolts(10, .24, 1.18, 0, 2.73, 'x', .022)
    for s in (-1, 1):
        G.cyl(.60, .60, s*1.18, 0, 0, 'x', 48, .02, 'worn'); G.box(.26, 1.35, 2.30, s*1.02, 0, .12, .05); [G.bolt(s*1.15, y, z, .035, ax=ax_(s)) for y in (-.55, .55) for z in (-.85, -.45, .75, 1.10)]
        # recuperators above, recoil brakes below: slim cylinder in front of a thick one, rods back to the breech
        for up in (1, -1):
            x, y = s*.60, up*1.40
            G.lathe([(0, 4.36), (.06, 4.36), (.08, 4.30), (.17, 4.26), (.245, 4.24), (.25, 4.20), (.25, 4.02), (.225, 3.99), (.22, 1.95), (.29, 1.92), (.30, 1.88), (.30, 1.76), (.285, 1.74), (.285, .72), (.305, .70), (.305, .56), (.285, .54), (.285, -.86), (.305, -.88), (.305, -1.05), (.28, -1.08), (.16, -1.10), (0, -1.10)], x, y, 0, 'z', 36)
            G.bolts(12, .245, x, y, 1.90, 'z', .020); G.bolts(12, .24, x, y, -1.075, '-z', .022); G.bolts(8, .19, x, y, 4.255, 'z', .02)
            for z in (3.85, 1.20, -.55): G.box(.34, .34, .20, s*.50, up*1.12, z, .02); G.tube([(x+.31*math.cos(a), y+.31*math.sin(a), z) for a in [2*pi*i/24 for i in range(24)]], 0, sq=(.16, .035), closed=True)
        G.cyl(.075, 2.5, s*.42, 1.86, .15, 'z', 18, .01); G.cyl(.10, .16, s*.42, 1.86, 1.35, 'z', 18, .01); G.box(.14, .20, .10, s*.42, 1.72, .9, .01); G.box(.14, .20, .10, s*.42, 1.72, -.7, .01)
        # toothed arc and its webs under the drum
        G.gear(2.62, .16, 150, s*1.02, 0, 0, 'x', .065, a0=D(-150), a1=D(-62), ri=2.34)
        for a in (D(-146), D(-122), D(-98), D(-70)): G.bar((s*1.02, 2.38*math.sin(a), -2.38*math.cos(a)), (s*1.02, 1.0*math.sin(a), -1.0*math.cos(a)), .16, .10)
    G.box(1.1, .06, 1.6, 0, 1.94, .2, .01); [G.tube([(q*.52, 1.97, .95), (q*.52, 2.45, .95), (q*.52, 2.45, -.55), (q*.52, 1.97, -.55)], .018, 8) for q in (-1, 1)]
    return G
def gun(R):
    R.mat = 'gun'; m = 28.18; b = -4.30
    R.lathe([(.402, m-.03), (.43, m), (.555, m), (.58, m-.03), (.585, m-.30), (.588, m-.8), (.665, 15.95), (.665, 15.25), (.785, 15.22), (.80, 15.18), (.80, 14.60), (.775, 14.52), (.775, 13.68), (.80, 13.64), (.80, 13.30), (.775, 13.26), (.782, 12.27), (.795, 12.22), (.815, 9.48), (.88, 9.42), (.905, 9.36), (.91, 7.26), (.895, 7.20), (.865, 7.19)], ax='z', seg=72)
    R.lathe([(.665, 15.95), (.668, 15.93), (.668, 15.27), (.665, 15.25)], ax='z', seg=72, mat='bright'); R.lathe([(.865, 7.19), (.87, 7.18), (.87, -2.10), (.865, -2.12)], ax='z', seg=72, mat='bright')
    R.lathe([(.402, m-.03), (.402, m-8), (0, m-8)], ax='z', seg=64, mat='bore')
    for i in range(48): a = 2*pi*i/48; R.cube(.026, .012, 5.0, .398*math.cos(a), .398*math.sin(a), m-2.75, 'bore', RZ(a+pi/2))
    # breech ring and the block that slides across it
    R.lathe([(.86, -2.10), (.98, -2.14), (1.02, -2.20), (1.02, -2.62), (.86, -2.62)], ax='z', seg=56); R.bolts(20, .945, 0, 0, -2.13, 'z', .03) if False else None
    o = [(-1.02, -.86), (-.86, -1.02), (.86, -1.02), (1.02, -.86), (1.02, .86), (.86, 1.02), (-.86, 1.02), (-1.02, .86)]
    R.diff(lambda q: q.loft([[(x*k, y*k, z) for x, y in o] for z, k in ((b, .965), (b+.07, 1), (-2.52, 1), (-2.44, .95))]), lambda q: (q.box(3.2, 1.16, 1.05, .0, 0, -3.42, .04), q.cyl(.455, 1.6, 0, 0, b, 'z', 56, .004)))
    R.box(2.10, 1.10, .99, -.02, 0, -3.42, .03, 'steel'); [R.box(.06, .70, .10, q*1.045, 0, -3.42, .01, 'worn') for q in (-1, 1)]; [R.bolt(q*1.03, y, z, .035, ax=ax_(q)) for q in (-1, 1) for y in (-.42, .42) for z in (-3.75, -3.10)]
    R.lathe([(0, -3.93), (.28, -3.93), (.30, -3.95), (.24, -3.97), (.10, -3.99), (0, -3.99)], ax='z', seg=36, mat='worn')
    # gear on the ring's roof, lugs the brakes' and recuperators' rods take
    R.box(1.1, .16, 1.15, 0, 1.09, -3.40, .02); R.cyl(.40, .18, 0, 1.26, -3.42, 'y', 36, .02); R.bolts(12, .33, 0, 1.35, -3.42, 'y', .026); R.cyl(.10, 1.1, .45, 1.28, -3.35, 'z', 18, .01); R.cyl(.05, .35, -.42, 1.33, -2.95, 'y', 12, .008, 'worn'); R.tube([(-.42, 1.50, -2.95), (-.62, 1.54, -2.75), (-.80, 1.54, -2.45)], .03, 8, 'worn')
    for s in (-1, 1):
        for up in (-1, 1):
            R.box(.46, .72, .55, s*.60, up*1.22, -2.72, .05); R.cyl(.105, 1.75, s*.60, up*1.40, -1.95, 'z', 24, .01, 'steel'); R.cyl(.17, .16, s*.60, up*1.40, -3.06, 'z', 6, .02, 'worn')
        [R.bolt(s*.80, y, b+.002, .04, ax='-z') for y in (-.80, .80)]; [R.bolt(s*.35, y, b+.002, .04, ax='-z') for y in (-.85, .85)]
    return R
def build():
    P = base(Big('gus_base')); G = cradle(Big('gus_cradle', (0, TY, 0), 'gus_base')); R = gun(Part('gus_gun', (0, 0, 0), 'gus_cradle'))
    B = bogie(); return [P, G, R, B], INFO
INFO = dict(elev={'gus_cradle': 14}, muzzle=28.18, stage=dict(), copies={'gus_bogie': [(s*TC, 0, z) for s in (-1, 1) for z in BOGIES]})
VIEWS = [((34, 9, 30), (0, 6, 4), 34), ((30, 12, -30), (0, 5, -4), 36), ((11, 7.5, 13), (1, 4.5, 3), 30), ((12, 10, -13), (0, 7, -7), 30), ((9, 2.2, 20), (1.5, 1.6, 13), 32), ((3.4, 11, -21), (0, 7.6, -9), 30), ((48, 7, 0), (0, 5.6, 4), 40), ((7.5, 9.5, 5.5), (0, 7.5, 0), 28), ((-8, 2.4, -3), (-2, 2.2, 1), 26)]
def paints(f):
    M = f.material; g = 0x666c69
    return dict(paint=M('paint', g, .6, 0, .5, .8, .5, var=.16, scale=.35, bevel=.03), gun=M('gun', 0x5f6564, .5, 0, .35, .55, .2, var=.12, scale=.3, bevel=.03), tread=M('tread', 0x64665f, .65, .1, .7, .9, .4, var=.16, scale=.4), wheel=M('wheel', 0x4a4038, .55, .4, .5, .7, .5), worn=M('worn', 0x6b6c69, .4, .7, .5, .55, .2), steel=M('steel', 0x7d7f7e, .33, .85, .3, .5, .1),
        bright=M('bright', 0x7d7f7e, .3, .85, .15, .5, .04, streak=.1), black=M('black', 0x101112, .6, 0, .3, .3, 0), bore=M('bore', 0x24221f, .35, .7, 0, .4, .1, streak=0), wood=M('wood', 0x5a4b39, .8, 0, .4, .7, 0), shell=M('shell', 0x565b52, .5, 0, .3, .4, .1), copper=M('copper', 0x8a4f33, .4, .85, .3, .4, 0), brass=M('brass', 0x9a7a3c, .32, .9, .2, .35, 0), glass=M('glass', 0x141d22, .08, 0, 0, 0, 0, streak=0), white=M('white', 0xb9b6a4, .5, 0, 0, .2, 0, streak=0), rubber=M('rubber', 0x1c1c1b, .8, 0, .1, .6, 0))
