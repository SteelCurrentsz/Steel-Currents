"""Steel Currents: Naval Battles. The fore mast and bridge of the Tosa as she would have been finished in 1922, traced off the
owner's picture of her from her port bow: seven legs, a thick one in the midst of six, standing on a house that opens out like
a wedge from the round face of her conning tower. From below: the house; the closed bridge on the tower's flared head in two
storeys, its plan drawn in toward its face, the upper glazed all round under a pale roof, the lower down its sides only; the
walled wing behind it, its screen lashed round with mats and swelling out into a lobe at either after corner; the deck of the
great searchlights, the deck of the smaller ones, the round one inside her legs; the ring her rangefinder travels on; the
collar her legs run up into; the spotting top, a long lozenge glazed round its fore end and open at its after, the house on
its roof and the drum of the director on that. Every height and breadth is read off the picture through its own camera
(docs in README.md). Metres: x to port, z ahead of her middle, y over her waterline. Outlines run up her port side, aft forward."""
import mutsu_bridge as mb
from mutsu_bridge import *
from amagi_bridge import seamed

D2, HR, LB, LS, LT, CB, US, UT, RF = 9.05, 13.6, 15.65, 16.72, 17.72, 18.1, 19.12, 20.06, 20.36    # the upper deck, the house's roof; the lower bridge's floor, sill, head; the upper's floor, sill, head, roof
WG, SD, LD, ID, RG, CL, FA, FS, FT, FR, FH, DT = 18.1, 21.2, 24.4, 27.25, 30.95, 32.35, 33.85, 35.2, 36.14, 36.6, 37.6, 39.66
SH = 21.6                                                                               # the thick leg
LEGS = [((2.1, 25.8, HR), (.9, 23.9)), ((4.7, 21.2, HR), (1.85, 21.6)), ((4.35, 15.6, D2), (1.1, 19.2))]
def leg(i, y): (a, b, v), (c, d) = LEGS[i]; t = (y-v)/(30.0-v); return lerp(a, c, t), lerp(b, d, t)
def ring_(o, k, y, m=SH): return [(x*k, y, m+(z-m)*k) for x, z in o]


def bev(o, d=.3, n=4):
    """An outline's corners turned on a small radius, its two ends kept: crisp where rnd() is soft."""
    q = [o[0]]
    for a, b, c in zip(o, o[1:], o[2:]):
        u, v = math.dist(a, b), math.dist(b, c); e, f = min(d, u*.45)/u, min(d, v*.45)/v; p0, p1 = (lerp(b[0], a[0], e), lerp(b[1], a[1], e)), (lerp(b[0], c[0], f), lerp(b[1], c[1], f))
        q += [(p0[0]*(1-t)**2+2*b[0]*t*(1-t)+p1[0]*t*t, p0[1]*(1-t)**2+2*b[1]*t*(1-t)+p1[1]*t*t) for t in [i/n for i in range(n+1)]]
    return q+[o[-1]]


def legs_(B, y0, y1, r=.44):
    """Her legs between two heights: tubes of plate, a butt strap every metre and a half, the cable up each; the thick one with its seams and pipes."""
    for i in range(3):
        for s in (1, -1):
            a = max(y0, LEGS[i][0][2]-.05)
            if a > y1-.2: continue
            p = lambda y: (s*leg(i, y)[0], y, leg(i, y)[1]); B.tube([p(a), p(y1)], r, 24, 'grey')
            for y in run_(a+.5, y1-.3, 1.5): B.tube([p(y-.06), p(y+.06)], r+.018, 24, 'grey')
            u, v = p(a), p(y1); B.tube([(u[0]+s*(r+.03), u[1], u[2]), (v[0]+s*(r+.03), v[1], v[2])], .032, 6, 'dark'); B.tube([(u[0], u[1], u[2]-r-.03), (v[0], v[1], v[2]-r-.03)], .02, 5, 'dark')
            if a > y0-.01 and abs(a-LEGS[i][0][2]) < .2: B.lathe([(r+.24, 0), (r+.24, .05), (r+.05, .12), (r, .32)], u[0], a+.03, u[2], 'y', 26, 'grey')
    B.lathe([(.88, y0), (.88, y1)], 0, 0, SH, 'y', 44, 'grey'); [B.ring(.892, .022, 0, y, SH, 'y', 44, 5, 'grey') for y in run_(y0+.3, y1-.25, 1.3)]
    for a, rr in ((2.1, .05), (2.35, .03), (-2.1, .07), (.7, .05), (-.8, .035)): x, z = .96*math.sin(a), SH+.96*math.cos(a); B.tube([(x, y0, z), (x, y1, z)], rr, 7, 'dark' if rr < .05 else 'grey')


def deck_(B, o, y, k=.42, drop=.42, ring=(.7,), rail=True, mid=SH):
    f = bev(o, .35); mb.deckp(B, f, y, .09, .6); mb.under(B, f, y, k, mid, 1.0, drop, ring)
    if rail: q = mirror(f); lines_on(B, q+[q[0]], y, every=.95)


def roll(B, path, y0, y1, th=.3, lash=1.5):
    """A screen with mats lashed along its outside: the plate, the fat roll standing off it, the lashings round it. `path` runs so that its outside is on the line's own."""
    L_ = Line(path); N = max(2, round(L_.L/.22)); P_ = [L_.at(L_.L*i/N) for i in range(N+1)]; nr = []
    for i in range(N+1):
        a, b = P_[max(0, i-1)], P_[min(N, i+1)]; l = math.dist(a, b) or 1; nr.append(((b[1]-a[1])/l, -(b[0]-a[0])/l))
    sg = 1 if sum(n[0]*p[0]+n[1]*(p[1]-SH) for n, p in zip(nr, P_)) > 0 else -1; nr = [(sg*a, sg*b) for a, b in nr]; h = y1-y0
    pf = [(0, 0), (th*.5, .03*h), (th*.86, .16*h), (th, .38*h), (th, .64*h), (th*.84, .86*h), (th*.5, .98*h), (0, h), (-.05, h*.97), (-.05, .02)]
    B.loft([[(p[0]+n[0]*e, y0+v, p[1]+n[1]*e) for e, v in pf] for p, n in zip(P_, nr)], 'grey', caps=True)
    B.tube([(p[0]-n[0]*.03, y1+.03, p[1]-n[1]*.03) for p, n in zip(P_, nr)], .035, 6, 'grey')
    for t in run_(.3, L_.L-.2, lash):
        i = min(N, round(t/L_.L*N)); p, n = P_[i], nr[i]; B.tube([(p[0]+n[0]*(e+.012), y0+v, p[1]+n[1]*(e+.012)) for e, v in pf[:8]], .014, 4, 'dark')


# ---- the house she stands on ----------------------------------------------------------------------------------------------------------------------------------------------
HF = [(7.55, 20.5), (2.45, 28.85), (1.75, 29.6), (.95, 30.0), (0, 30.15)]                                # the wedge: its long slant sides, its round face
HB = [(0, 19.2), (6.7, 19.2), (7.55, 20.5)]
AB = [(0, 15.0), (2.75, 15.0), (3.1, 15.4), (3.1, 19.3)]; AB1, AB2 = 13.6, 16.0                            # the two-storeyed house behind it, under her after legs
AH = [(4.4, 16.3), (8.7, 16.3), (9.4, 16.9), (9.75, 17.7), (9.5, 18.6), (6.35, 22.6)]; WY = 11.5
AAG = (7.9, WY, 17.7)
def foot(out):
    B = P('Bridge_House'); B.crease = 32; out.append(B); y0 = D2-.05; o = HB+HF[1:2]+[(0, 28.85)]; f = mirror(o); B.prism(f, y0, HR-.04, 'grey', top=False, bottom=False); q = ring_(f, 1.006, 0); deck_plate(B, [(x, z) for x, _, z in q], HR, .1); tread(B, [(x*.97, SH+(z-SH)*.97) for x, z in f], HR, .64)
    [B.tube([(x*k, y, SH+(z-SH)*k) for x, z in f], r, 5, 'grey', closed=True) for y, r, k in ((y0+.12, .045, 1.003), (11.3, .02, 1.002), (HR-.05, .045, 1.006))]; seamed(B, [p for p in o if p[0] > 1.2 and p[1] > 20][::1], y0+.1, HR-.15, 1.35)
    for s in (1, -1):
        a_, b_ = ((HF[0], HF[1]) if s > 0 else (HF[1], HF[0])); L_ = Line([(s*a_[0], a_[1]), (s*b_[0], b_[1])]); g = lambda t: t if s > 0 else L_.L-t
        for y, ts in ((13.02, (4.3, 6.2, 8.0)), (10.75, (1.3, 4.5, 7.9))): [(B.push(L_.frame(g(t), y, .02)), B.port(0, 0, 0, 'z+', .17), B.pop()) for t in ts]           # the ports where the picture has them
        for t in (3.2, 6.6): B.push(L_.frame(g(t), y0+.14, .01)); B.door(0, 0, 0, 'z+', .78, 1.72); B.pop()
        lines_on(B, S_([(3.2, 19.25), (6.65, 19.25), (7.5, 20.55), (2.7, 28.4)], s), HR, every=1.05)
        for a in (.35, .62): x = 1.2+.62*(a > .5); B.push(T(s*x, 10.75, 29.9 if a < .5 else 29.52) @ RY(s*(.45 if a < .5 else .72))); B.port(0, 0, .03, 'z+', .17); B.pop()
        steam(B, [(s*6.95, y0, 21.9), (s*6.95, HR-.2, 21.9)], .07, .1, 1.3); B.push(L_.frame(g(.55), 0, .02)); B.rungs(0, y0+.2, HR, .0, 'z+', .42, .33, .13); B.pop()
        mushroom(B, s*5.5, HR, 21.9, .3, .7); hosereel(B, s*3.9, HR, 24.9, s*.9, .34, .56); B.locker(s*1.35, HR, 24.4, 1.0, .9, .5, 0, 'grey'); voicepipes(B, s*2.9, HR, 26.2, s*.6, 2, 1.1)
        # the wing her high-angle gun stands on: rounded at its after corner, plate knees back to the house, two posts at its edge
        x, v, z = AAG; w = S_(AH[:1]+rnd(AH, 1)[1:-1]+AH[-1:], s); deck_plate(B, w, v, .12); tread(B, w, v, .62); B.tube([(a, v-.06, b) for a, b in w[1:]], .05, 6, 'grey'); lines_on(B, w[1:-1], v, every=.95); B.lathe([(.98, 0), (.98, .05), (.88, .07), (0, .07)], s*x, v-.02, z, 'y', 36, 'grey')
        for (a, b), (c, d) in (((6.9, 21.6), (7.25, 21.3)), ((6.5, 19.4), (9.2, 18.8)), ((3.2, 17.7), (9.5, 17.7)), ((3.2, 16.6), (8.7, 16.6))): knee(B, (s*a, b), (s*c, d), v-.12, .8, .045, True, .1) if math.dist((a, b), (c, d)) > 1 else None
        for xx, zz in ((9.3, 17.4), (8.6, 16.5), (7.7, 20.4)): B.tube([(s*xx, D2-.05, zz), (s*xx, v-.12, zz)], .065, 10, 'grey'); B.lathe([(.17, 0), (.17, .05), (.07, .09)], s*xx, D2, zz, 'y', 12, 'grey')
        B.rod((s*9.3, v-.15, 17.4), (s*9.75, D2+.05, 16.6), .05, 7, 'grey'); B.locker(s*5.2, v, 16.9, 1.0, .8, .45, 0, 'grey'); B.locker(s*6.9, v, 20.3, .9, .8, .45, s*2.2, 'grey')
    # the after house: two storeys, each roof a railed deck
    h = mirror(AB); B.prism(h, y0, AB2-.04, 'grey', top=False, bottom=False); [B.tube([(x*1.004, y, z) for x, z in h], .03, 5, 'grey', closed=True) for y in (y0+.1, 11.6, AB2-.1)]; e = mirror([(0, 14.7), (3.1, 14.7), (3.45, 15.2), (3.45, 19.6), (0, 19.6)]); deck_plate(B, e, AB2, .1); tread(B, e, AB2, .6); lines_on(B, e+[e[0]], AB2, every=.9)
    for s in (1, -1):
        m = S_([(3.1, 14.8), (3.9, 14.8), (4.1, 15.2), (4.1, 19.2), (3.1, 19.2)], s); deck_plate(B, m, AB1, .1); lines_on(B, S_([(3.2, 14.85), (3.85, 14.85), (4.05, 15.2), (4.05, 19.2)], s), AB1, every=.9)
        for y, zs in ((15.05, (16.2, 18.6)), (12.75, (16.2, 18.2)), (10.6, (15.9, 18.7))): [(B.push(T(s*3.1, y, zz) @ RY(s*pi/2)), B.port(0, 0, .01, 'z+', .16), B.pop()) for zz in zs]
        for y, zz in ((AB1+.05, 17.4), (y0+.12, 17.2)): B.push(T(s*3.1, y, zz) @ RY(s*pi/2)); B.door(0, 0, .01, 'z+', .72, 1.65); B.pop()
    ladderway(B, 3.62, 19.0, AB1, 17.9, AB2, .44); B.push(T(0, 0, 15.0) @ RY(pi)); B.door(0, y0+.14, .01, 'z+', .72, 1.65); [B.port(x, y, .01, 'z+', .16) for x in (-1.6, 1.6) for y in (10.8, 12.9, 15.1)]; B.pop()
    B.stairs((-5.4, D2, 14.2), (-5.4, WY, 16.25), .66); legs_(B, D2, WG-.05)


# ---- the conning tower's flared head, the two closed bridges on it -----------------------------------------------------------------------------------------------------------
LO = [(4.1, 26.7), (4.1, 27.15), (2.3, 32.0), (1.95, 32.28), (0, 32.4)]                                   # the lower bridge; the upper, drawn in
UP = [(3.55, 26.7), (3.55, 27.0), (1.95, 31.95), (1.65, 32.22), (0, 32.35)]


def bridges(out):
    B = P('Closed_Bridge'); B.crease = 30; out.append(B); lo, up = mirror([(0, 26.7)]+LO[:-1]+[LO[-1]]), mirror([(0, 26.7)]+UP)
    # the tower's head: from the house's round face it leans out under the bridge's floor in a long curve
    def sec(t): k = t**2.3; a = [(2.2, 26.7), (2.55, 27.6), (2.45, 28.85), (1.75, 29.6), (.95, 30.0), (0, 30.15)]; b = [(4.0, 26.7), (3.95, 27.25), (3.1, 29.7), (2.2, 31.85), (1.1, 32.15), (0, 32.2)]; return mirror([(0, 26.7)]+[(lerp(p[0], q[0], k), lerp(p[1], q[1], k)) for p, q in zip(a, b)])
    n = 14; B.loft([[(x, lerp(D2-.05, LB, i/n), z) for x, z in sec(i/n)] for i in range(n+1)], 'grey', caps=False)
    for i in (4, 8, 11): B.tube([(x*1.002, lerp(D2-.05, LB, i/n), 29.0+(z-29.0)*1.003) for x, z in sec(i/n)], .02, 5, 'grey', closed=True)
    B.prism(lo, LB-.03, LB+.04, 'deck'); k_ = lambda o, d: outset(o, d, True)
    # the lower bridge: plate all round but for the run of panes down either side, shut with square plates at its after end; the brow under the upper
    B.wall(lo, LB, LS, .05, closed=True); B.wall(lo, LT, CB-.06, .05, closed=True); a = [p for p in LO if p[1] < 32.1]
    for s in (1, -1):
        q = S_([LO[1], LO[2]], s); L_ = Line(q); B.wall(S_([LO[0], LO[1]], s), LS-.01, LT+.01, .05); framed(B, L_, LS, LT-LS, 1.05, .1, L_.L-.06, mull=.05, visor=0, wipe=3); B.wall(S_(LO[2:4], s), LS-.01, LT+.01, .05); B.push(T(s*3.0, 0, 26.7) @ RY(pi)); B.door(0, LB+.06, .02, 'z+', .7, 1.7); B.pop()
        [(B.push(T(s*x, LT-.2-.28*i, 32.36-.06*x)), B.port(0, 0, .0, 'z+', .13), B.pop()) for i, x in enumerate((.5, 1.55))]
    B.wall(whole(LO[3:]), LS-.01, LT+.01, .05); B.wall([(4.1, 26.7), (-4.1, 26.7)], LS-.01, LT+.01, .05)
    [B.tube([(x, y, z) for x, z in k_(lo, .02)], r, 6, 'grey', closed=True) for y, r in ((LB+.05, .04), (LS-.03, .028), (LT+.04, .03))]; seamed(B, LO[1:], LB+.05, LS-.06, .95)
    b0, b1 = k_(lo, .0), k_(lo, .2); B.loft([[(x, CB-.3, z) for x, z in b0], [(x, CB-.2, z) for x, z in b1], [(x, CB-.1, z) for x, z in b1], [(x, CB-.02, z) for x, z in b0]], 'grey', caps=False); deck_plate(B, lo, CB, .08)                # its rounded brow
    # the upper: its plate is carried down past the lower's brow; tall narrow panes right round, a pale roof with a fat rolled edge
    B.wall(up, CB-.02, US, .05, closed=True); L_ = Line(whole(UP[1:])); framed(B, L_, US, UT-US, .56, mull=.05, visor=0, wipe=4); B.wall([(3.55, 26.7), (3.55, 27.0)], US, UT, .05); B.wall([(-3.55, 27.0), (-3.55, 26.7)], US, UT, .05); B.wall([(-3.55, 26.7), (3.55, 26.7)][::-1], US, UT, .05)
    [B.tube([(x, y, z) for x, z in k_(up, .02)], r, 6, 'grey', closed=True) for y, r in ((CB+.12, .03), (US-.03, .034), (UT+.02, .03))]; seamed(B, UP[1:], CB+.1, US-.06, .95)
    e = lambda d: k_(up, d); m = 29.4; g = lambda k, y: [(x*k, y, m+(z-m)*k) for x, z in e(.16)]; B.loft([[(x, UT+.0, z) for x, z in e(.0)], [(x, UT+.05, z) for x, z in e(.14)], [(x, UT+.16, z) for x, z in e(.17)], g(.985, RF-.04), g(.93, RF+.03), g(.5, RF+.12), g(.02, RF+.14)], 'canvas', caps=False)
    [B.tube([g(.985, RF-.03)[i], g(.93, RF+.04)[i], g(.5, RF+.13)[i]], .014, 4, 'canvas') for i in range(len(up)) if up[i][1] > 27.5]
    for s in (1, -1): B.push(T(s*2.3, 0, 26.7) @ RY(pi)); B.door(0, CB+.06, .02, 'z+', .7, 1.7); B.pop(); big_glasses(B, s*1.1, CB, 31.3, s*.1, .1); voicepipes(B, s*.45, CB, 31.7, 0, 2, 1.0); stand_box(B, s*2.3, CB, 28.6, s*.3, 1); B.box(.9, .95, .5, s*1.9, CB+.5, 29.6, .04, 'grey')
    tb.compass_stand_(B, 0, CB, 30.9)


# ---- the walled wing behind it ------------------------------------------------------------------------------------------------------------------------------------------------
def lobe(c, r, a0, a1, n=12): return [(c[0]+r*math.sin(a), c[1]+r*math.cos(a)) for a in [lerp(a0, a1, i/n) for i in range(n+1)]]
LB_ = lobe((4.95, 17.55), 1.05, .55, 3.6)
WN = [(3.3, 26.75), (4.4, 26.35), (5.2, 25.2), (5.55, 23.4), (5.6, 21.0), (5.5, 18.95)]+LB_+[(3.3, 17.2)]           # the screen's line, from the bridge's after corner round the lobe
LAMP = [(2.05, SD, 25.35), (3.55, SD, 20.1)]


def wings(out):
    B = P('Bridge_Wings'); B.crease = 32; out.append(B); o = [(0, 17.0)]+WN[::-1]+[(0, 26.75)]; mb.deckp(B, o, WG, .1, .62); mb.under(B, o, WG, .5, SH, 1.05, .5, (.78,)); a = Line(WN)
    for s in (1, -1):
        W = [(s*x, z) for x, z in WN]; c = [p for p in W if p[1] > 22.6]; roll(B, c, WG-.12, WG+1.3, .34); e = [c[-1]]+[p for p in W[:6] if p[1] <= 22.6]; screen(B, e if s < 0 else e[::-1], WG-.1, WG+1.1, .8, plates=False)
        roll(B, [(s*5.56, 22.2), (s*5.5, 18.95)], WG+.3, WG+1.25, .26); roll(B, [(s*x, z) for x, z in LB_], WG-.3, WG+1.45, .34, 1.6); mb_ = [(s*3.95, 16.75), (s*3.3, 17.2), (s*1.2, 17.2)]; screen(B, mb_[::-1] if s < 0 else mb_, WG-.1, WG+1.05, .8, plates=False)
        B.box(.5, .34, .12, s*5.72, WG+.3, 22.5, .02, 'red', RY(s*pi/2))
        lamp60(B, s*4.95, WG, 17.6, s*1.6); big_glasses(B, s*4.6, WG, 24.4, s*1.5, .12); big_glasses(B, s*4.7, WG, 20.4, s*1.7, .12); B.locker(s*2.0, WG, 17.8, 1.0, .75, .42, pi, 'grey'); voicepipes(B, s*3.9, WG, 25.7, s*1.1, 2, 1.0); stand_box(B, s*3.4, WG, 19.2, s*1.3, 1)
        B.push(T(s*2.6, WG+.72, 20.1) @ RY(s*.5)); B.box(1.4, 1.2, .46, 0, 0, 0, .02, 'grey'); [B.box(.19, .2, .05, -.56+.225*i, -.4+.27*j, -.23, 0, 'black') for i in range(6) for j in range(4)]; B.pop()
    B.lathe([(.9, WG-.95), (1.35, WG-.5), (1.35, WG-.1)], 0, 0, SH, 'y', 40, 'grey')                # the boss under its floor round the thick leg
    ladderway(B, 2.7, 24.0, HR, 22.0, WG, .56); legs_(B, WG, SD-.05)


# ---- the decks up her legs -----------------------------------------------------------------------------------------------------------------------------------------------------
SO = [(0, 17.5), (3.2, 17.5), (4.3, 18.4), (4.75, 19.7), (5.1, 24.3), (4.6, 25.3), (1.75, 27.35), (0, 27.4)]
LA = [(0, 18.2), (2.9, 18.2), (3.6, 19.0), (4.1, 22.2), (3.9, 23.6), (2.8, 25.7), (0, 25.95)]
IN = [(2.8*math.sin(a), SH-.3-2.8*math.cos(a)) for a in [pi*i/14 for i in range(15)]]


def decks_(out):
    B = P('Searchlight_Deck'); B.crease = 34; out.append(B); deck_(B, SO, SD, k=.44, drop=.5)
    for s in (1, -1):
        for x, y, z in LAMP: B.lathe([(.82, 0), (.8, .12), (.62, .3), (.52, .62), (.6, .66), (0, .66)], s*x, y, z, 'y', 36, 'grey'); B.bolts(14, .72, s*x, y+.16, z, r=.02)
        B.locker(s*1.4, SD, 18.0, .9, .7, .42, pi, 'grey'); voicepipes(B, s*.8, SD, 26.9, s*.2, 2, 1.0); tb.lamp_sight(B, s*3.9, SD, 23.9, s*1.2)
    ladderway(B, 3.0, 23.4, WG, 21.7, SD, .5); q = [(3.3, SD+.0, 23.6), (3.3, SD, 21.6)]; lines_on(B, [(3.35, 23.7), (3.35, 21.5)], SD, every=.8); legs_(B, SD, LD-.05)
    A = P('Lookout_Deck'); A.crease = 34; out.append(A); deck_(A, LA, LD, k=.4, drop=.4)
    for s in (1, -1):
        lamp60(A, s*1.95, LD, 24.85, s*.25); big_glasses(A, s*3.4, LD, 22.9, s*1.4, .14); big_glasses(A, s*3.2, LD, 19.9, s*1.9, .14); A.locker(s*1.1, LD, 18.7, .8, .7, .42, pi, 'grey'); stand_box(A, s*.7, LD, 25.3, 0, 1)
        A.rod((s*3.5, LD, 18.9), (s*3.5, LD+1.35, 18.9), .045, 7, 'grey'); A.lathe([(0, -.16), (.15, -.12), (.18, .1), (0, .12)], s*3.5, LD+1.45, 18.9, 'x' if s > 0 else '-x', 14, 'dark')
    A.rungs(1.5, SD+.1, LD+.1, 18.55, 'z-', .42, .33, .1); legs_(A, LD, ID-.05)
    C = P('Inner_Deck'); C.crease = 34; out.append(C); o = [(0, IN[0][1])]+IN[1:-1]+[(0, IN[-1][1])]; mb.deckp(C, o, ID, .1, .6); mb.under(C, o, ID, .34, SH-.3, .9, .5, (.66,))
    for s in (1, -1): lamp60(C, s*1.75, ID, 19.9, s*1.9)
    C.rungs(-1.3, LD+.1, ID+.1, 18.75, 'z-', .42, .33, .1); legs_(C, ID, RG-.1)


# ---- the rangefinder's ring, the collar, the spotting top -----------------------------------------------------------------------------------------------------------------------
RR = 4.72; RO = [(RR*math.sin(a), SH+.1-RR*math.cos(a)) for a in [pi*i/22 for i in range(23)]]
TP = [(0, 18.35), (1.45, 18.4), (3.05, 21.3), (2.95, 22.6), (.85, 26.9), (0, 27.0)]


def top(out):
    B = P('Rangefinder_Ring'); B.crease = 34; out.append(B); m = SH+.1; o = [(0, RO[0][1])]+RO[1:-1]+[(0, RO[-1][1])]; f = mirror(o); B.prism(f, RG-.1, RG-.002, 'grey', top=False); B.prism(f, RG-.002, RG, 'deck', bottom=False); tread(B, f, RG, .62)
    B.lathe([(1.2, -.98), (RR-.62, -.72), (RR-.14, -.52), (RR-.02, -.34), (RR-.02, -.1), (RR+.04, -.05), (RR, 0)], 0, RG, m, 'y', 96, 'grey')                                                          # its rim: a lip, a hand's depth of plate, then drawn in underneath
    for r, h, w in ((RR-.62, .12, .1), (RR-1.25, .1, .07), (2.35, .1, .06)): B.lathe([(r+w, 0), (r+w, h), (r-w, h), (r-w, 0)], 0, RG, m, 'y', 88, 'grey')                            # the rails the rangefinder runs on
    [(pu(B, T(0, RG, m) @ RY(2*pi*i/24)), B.box(.1, .05, .5, 0, .03, RR-.94, .01, 'grey'), B.pop()) for i in range(24)]; lines_on(B, [(x*.985, m+(z-m)*.985) for x, z in f]+[(f[0][0]*.985, m+(f[0][1]-m)*.985)], RG, every=.98)
    for i in range(16): B.push(T(0, RG-.75, m) @ RY(2*pi*(i+.5)/16)); web(B, [(1.1, -.3), (RR-.75, .0), (RR-.75, .12), (1.1, .12)], .03); B.pop()
    z = 25.35; B.lathe([(1.1, 0), (1.1, .1), (.95, .2), (.95, .34), (0, .34)], 0, RG+.1, z, 'y', 40, 'grey'); B.box(1.5, 1.1, 1.15, 0, RG+.95, z-.05, .1, 'grey'); B.box(1.15, .3, 1.35, 0, RG+1.62, z-.05, .07, 'grey'); arm_rf(B, 0, RG+1.35, z, 8.9, .27); [B.cube(.24, .17, .03, x, RG+1.12, z+.54, 'glass') for x in (-.42, .42)]
    for s in (1, -1): big_glasses(B, s*3.5, RG, 21.0, s*1.7, .14); B.locker(s*2.2, RG, 18.6, .7, .7, .4, s*2.5, 'grey')
    legs_(B, RG, CL+.02, .4)
    A = P('Foretop'); A.crease = 30; out.append(A); N = 48; c8 = lambda r, y, k=1.0: [(r*math.sin(2*pi*i/N), y, SH+r*k*math.cos(2*pi*i/N)) for i in range(N)]; A.loft([c8(1.62, CL), c8(1.66, CL+.06), c8(1.66, FA-.3), c8(1.9, FA-.02)], 'grey', caps=True); A.ring(1.67, .03, 0, CL+.1, SH, 'y', N, 5, 'grey')
    for i in range(20): a = 2*pi*i/20; A.push(T(0, 0, SH) @ RY(a)); A.cube(.06, FA-CL-.4, .03, 0, (FA+CL)/2-.1, 1.67, 'grey'); A.pop()
    t_ = bev(TP, .55); cl = mirror(t_); m = 22.8; g = lambda k, y: [(x*k, y, m+(z-m)*k) for x, z in cl]; A.loft([g(.84, FA-.02), g(.92, FA+.02), g(.955, FA+.12), g(1.0, FS-.06), g(1.0, FS)], 'grey', caps=True)                   # the tub: round-bilged, leaning out to its sill
    A.prism([(x*.97, m+(z-m)*.97) for x, z in cl], FA+.3, FA+.34, 'deck'); A.tube(g(1.004, FS), .04, 6, 'grey', closed=True); A.tube(g(.985, FA+.75), .016, 5, 'grey', closed=True)
    F_ = [(2.27, 24.0)]+[p for p in t_ if p[1] > 24.0]; S3 = [p for p in t_ if 21.0 < p[1] < 24.0]; fw = Line(whole(F_)); framed(A, fw, FS, FT-FS, .52, mull=.05, visor=0, wipe=4); A.wall(whole(F_), FT-.02, FR-.1, .05)
    for s in (1, -1):
        w = S_(S3+[F_[0]], s); A.wall(w, FS-.02, FR-.1, .05); k_ = Line(w); [(A.push(k_.frame(k_.L*t, 0, .012)), strap(A, .09, FR-FS-.2, 0, (FS+FR)/2-.05, 0, .016), A.pop()) for t in (.2, .5, .8)]; A.wall(S_([(.6, S3[0][1]), S3[0]], s), FA+.3, FR-.1, .05)
        for z in (19.0, 20.3): x = min(p[0]+(q[0]-p[0])*(z-p[1])/(q[1]-p[1]) for p, q in zip(t_, t_[1:]) if p[1] <= z <= q[1] and q[1] > p[1]); A.tube([(s*(x-.06), FS, z), (s*(x-.06), FR-.2, z)], .05, 8, 'grey')
        big_glasses(A, s*1.5, FA+.1, 19.9, s*2.4, .14); big_glasses(A, s*.6, FA+.05, 26.1, s*.1, .12); big_glasses(A, s*1.6, FA+.05, 24.6, s*.7, .12); voicepipes(A, s*.9, FA+.3, 24.2, 0, 2, 1.0)
    A.tube([(0, FS, 18.45), (0, FR-.2, 18.45)], .05, 8, 'grey')
    r = lambda k, y: [(x*k, y, m+(z-m)*k) for x, z in cl]; A.loft([r(.99, FT-.0), r(1.02, FT+.03), r(1.035, FT+.14), r(1.03, FT+.26), r(.985, FT+.37), r(.9, FR-.02), r(.5, FR+.05)], 'grey', caps=True)                                       # its roof: a fat rounded brow, near flat on top
    h = mirror(bev([(0, 19.55), (1.35, 19.6), (2.55, 21.4), (2.45, 22.3), (1.0, 24.4), (0, 24.5)], .4)); q = lambda k, y: [(x*k, y, 22.0+(z-22.0)*k) for x, z in h]; A.loft([q(1, FR-.1), q(1, FH-.14), q(.975, FH-.04), q(.94, FH), q(.3, FH+.02)], 'grey', caps=True); A.tube(q(1.004, FR+.08), .03, 5, 'grey', closed=True)
    A.push(T(0, 0, 19.58) @ RY(pi)); A.door(0, FR+.02, .02, 'z+', .5, .9); A.pop(); [(A.push(T(s*2.2, FR+.6, 21.6) @ RY(s*pi/2)), louvre(A, .6, .34), A.pop()) for s in (1, -1)]
    # the director: a drum, its low skirt, a hooded window cut in its face with the glasses behind
    R = 1.24; A.lathe([(R+.07, FH-.02), (R+.07, FH+.26), (R, FH+.3), (R, DT-.1), (R+.05, DT-.06), (R+.05, DT), (R-.1, DT+.05), (0, DT+.1)], 0, 0, SH+.08, 'y', 56, 'grey'); [A.ring(R+.008, .016, 0, y, SH+.08, 'y', 56, 5, 'grey') for y in (FH+1.05,)]
    for s in (1, -1):
        A.push(T(0, 0, SH+.08) @ RY(s*.42)); A.cube(.62, .8, .04, 0, DT-.72, R-.0, 'black'); [A.cube(.05, .9, .1, q*.33, DT-.72, R+.02, 'grey') for q in (-1, 1)]; A.cube(.72, .05, .14, 0, DT-.3, R+.03, 'grey'); A.cube(.72, .05, .12, 0, DT-1.14, R+.02, 'grey'); [A.lathe([(0, 0), (.1, 0), (.1, .12), (0, .12)], q*.14, DT-.66, R-.02, 'z', 12, 'glass') for q in (-1, 1)]; A.pop()
        A.push(T(0, 0, SH+.08) @ RY(s*1.9)); strap(A, .1, 1.5, 0, FH+1.1, R-.01, .018); A.pop()
    A.push(T(0, 0, SH+.08) @ RY(pi)); A.door(0, FH+.32, R-.02, 'z+', .54, 1.3); A.pop(); A.tube([(0, DT+.05, SH+.1), (0, DT+.5, SH+.1)], .035, 7, 'grey'); A.tube([(0, DT+.4, SH+.1), (0, 41.1, SH+.1)], .014, 5, 'dark')
    A.tube([(-1.0, FH, 19.9), (-1.0, 39.85, 19.9)], .05, 8, 'grey'); A.push(T(-1.0, 40.32, 19.9) @ RY(.7)); A.ring(.47, .035, 0, 0, 0, 'z', 36, 7, 'grey'); A.box(.16, .12, .12, 0, -.47, 0, .02, 'dark'); A.pop()                                            # the direction-finding loop
    for s in (1, -1):                                                                       # the two signal yards: a light one off the house, a heavy one under the ring
        a, b = Vector((s*.9, FH-.1, 19.8)), Vector((s*5.2, FH-.1, 19.9)); A.tube([tuple(a), tuple(b)], .055, 8, 'grey'); A.rod(tuple(b), (s*.9, FH+1.0, 20.6), .012, 4, 'rail')
        a, b = Vector((s*1.6, RG-1.05, 19.6)), Vector((s*8.8, RG-1.6, 19.5)); q = lambda t: a.lerp(b, t); A.tube([tuple(q(0)), tuple(q(.3))], .2, 12, 'grey'); [A.tube([tuple(q(t)), tuple(q(t+.1))], r, 12, 'grey') for t, r in ((.3, .165), (.4, .15), (.5, .135), (.6, .12), (.7, .105), (.8, .09), (.9, .075))]
        [A.lathe([(.03, 0), (.065, -.05), (.065, -.14), (0, -.19)], *tuple(q(t)-Vector((0, .12, 0))), 'y', 8, 'dark') for t in (.4, .52, .64, .76, .88, .98)]; A.tube([tuple(q(t)-Vector((0, .7, 0))) for t in (.35, .6, .98)], .014, 4, 'rail'); [A.rod(tuple(q(t)), tuple(q(t)-Vector((0, .7, 0))), .01, 3, 'rail') for t in (.35, .5, .65, .8, .98)]
    A.rungs(0, ID+.2, RG-.2, SH-1.02, 'z-', .4, .33, .1); A.rungs(0, RG+.1, FA-.2, SH-1.75, 'z-', .4, .33, .1)


def tower(out):
    for f in (foot, bridges, wings, decks_, top): f(out)


KINDS, SEATS, SHEET, LAMPS, FIT = {}, [], {}, [], {}
VIEWS = {'all': ((-30, 28, 70), (0, 23, 23), 42), 'front': ((0, 26, 86), (0, 23, 23), 28), 'side': ((84, 23, 23), (0, 23, 23), 28), 'aft': ((26, 32, -8), (0, 23, 21), 46), 'close': ((14, 20, 50), (0, 17, 27), 44), 'top': ((-13, 40, 42), (0, 33, 21.5), 46), 'mid': ((-16, 24, 42), (0, 21, 22), 48), 'flank': ((18, 21, 6), (2, 17, 20), 50)}


def build():
    out = []; tower(out); return out, {}
