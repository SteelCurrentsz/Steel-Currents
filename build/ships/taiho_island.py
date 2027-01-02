"""Steel Currents: Naval Battles. The Taiho's island, funnel and mast. The house runs forty-four metres along her starboard side: a low
story under it all that swells out inboard at its foot and tapers forward to a high-angle director; a second one set back on that, its
outboard wall leaning out to carry the funnel; the compass bridge and a long deckhouse on its roof under the air look-out's deck; the
funnel, upright through the house and then over to starboard, with its curtain of pierced plate and pipes under the lee.

Drawn off the plans and the detailed models of her, how each thing was made off the photographs of the Junyo's island. Metres: x to port,
z ahead of her middle, y over her waterline; `u` is off the island's own middle line, inboard plus."""
from ijn import *
from decks import *
from fine import *
from bearn import run_
from usn_cruiser import raft_flat
from shinano_island import loop2
from akagi42 import cup
import fine as fn, random

FD = 12.9; XI = -15.7; BR = FD+.034; S1, S2, S4 = BR+2.25, BR+5.95, BR+8.85                         # its deck; the roofs of its two storeys; the air look-out's deck
X = lambda u: XI+u; o_ = lambda pts: [(XI+u, z) for u, z in pts]; WA, WB = 2.95, 2.8
smt = lambda t: (lambda q: q*q*(3-2*q))(max(0, min(1, t)))
DZ = (39.9, .4)                                                                            # the axis of her fore director, along her and off the island's middle line


def panel(B, x, y, z, S, w, h, n, arch=0, th=.09):
    """A tall opening in a wall with the dark behind it: frame, upright ribs, a gusset in its upper corners where `arch`."""
    with B.at(T(x, y, z) @ RY(pi/2 if S > 0 else -pi/2)):
        B.cube(w, h, .02, 0, h/2, .012, 'black'); [B.box(w+.18, .09, .16, 0, v, .03, .012, 'grey') for v in (-.02, h+.02)]; [B.box(.09, h, .16, q*(w/2+.04), h/2, .03, .012, 'grey') for q in (-1, 1)]; [B.cube(.055, h, th, -w/2+w*(i+1)/(n+1), h/2, .03, 'grey') for i in range(n)]; B.cube(w, .04, .05, 0, h*.52, .03, 'grey')
        for q in ((-1, 1) if arch == 2 else (arch,) if arch else ()): B.add([(q*w/2, h, .05), (q*(w/2-.62), h, .05), (q*(w/2-.4), h-.12, .05), (q*(w/2-.16), h-.42, .05), (q*w/2, h-1.0, .05)], [(0, 1, 2, 3, 4)[::1 if q > 0 else -1]], 'grey')


def rowports(B, zz, y, u, r=.16):
    s = 'x+' if u > 0 else 'x-'
    for z in zz: B.port(X(u), y, z, s, r)


def irons(B, x, z, y0, y1, S):
    [B.tube([(x-S*.02, a, z-.2), (x+S*.13, a, z-.2), (x+S*.13, a, z+.2), (x-S*.02, a, z+.2)], .015, 4, 'rail') for a in run_(y0, y1, .34)]


# ---- its first storey, and what stands on the fore end of its roof -------------------------------------------------------------------------------------------
def outA():
    dz, du = DZ; a0 = -.13; arc = [(du+1.52*math.cos(t), dz+1.52*math.sin(t)) for t in [lerp(.05, pi-.05, i/16) for i in range(17)]]
    return [(WA, -2.6), (WA, 27.0), *arc, (-1.35, 38.0), (-3.0, 30.5), (-3.0, -2.6)]


def lower_house(out):
    B = P('Island'); B.crease = 36; out.append(B); A = outA(); a = o_(A); La = Line(a+[a[0]]); B.wall(a+[a[0]], BR, S1-.05, .05); r_ = random.Random(8)
    fn.seams(B, La, BR, S1-.1, 1.15, laps=(BR+1.12,)); [B.tube([(x, y, z) for x, z in outset(a, .02, True)], r, 6, 'grey', closed=True) for y, r in ((BR+.05, .05), (S1-.09, .06))]
    B.prism(a, S1-.07, S1-.002, 'grey', top=False); B.prism(a, S1-.002, S1, 'deck', bottom=False)
    # the swell along its foot inboard: a bellied trunk, its top sloped back to the wall, its doors, round ventilators and rungs
    g = [(WA-.02, 26.2), (WA+.2, 25.5), (WA+.42, 24.3), (WA+.56, 22.6), (WA+.56, 7.0), (WA+.46, 5.8), (WA+.24, 5.0), (WA-.02, 4.6)]; hh = [0, .02, 1.25, 1.6, 1.85]; k = [1, 1, 1, .72, 0]
    G = [[(X(lerp(WA-.02, u, q)), BR+h, z) for u, z in g] for h, q in zip(hh, k)]; grid(B, G, 'grey', flip=True); [B.tube([(p[0]+.01, p[1], p[2]) for p in G[i]], .026, 5, 'grey') for i in (1, 2, 4)]
    for z in run_(7.6, 22.4, 1.48): B.tube([(X(lerp(WA-.02, WA+.56, q))+.012, BR+h, z) for h, q in zip(hh, k)], .016, 4, 'grey')
    w = WA+.57
    for z in (21.0, 9.2, 7.4): panel(B, X(w-.02), BR+.22, z, 1, .72, .95, 0)
    for z in (19.3, 12.9): B.push(T(X(w), BR+.78, z) @ RY(pi/2)); B.lathe([(.44, -.02), (.48, .06), (.44, .14), (.36, .14), (.34, .02), (0, .02)], seg=30, mat='grey'); B.cube(.62, .62, .012, 0, 0, .03, 'black') if False else B.lathe([(.35, .035), (0, .035)], seg=24, mat='black'); [B.cube(.03, .66, .04, q, 0, .06, 'grey') for q in (-.16, 0, .16)]; B.pop()
    for z in (15.0, 17.2): inlet(B.push(T(X(w)+.0, BR+.12, z) @ RY(pi/2)) or B, .8, .55, .28); B.pop()
    B.box(3.8, .06, .62, X(WA+.34), BR+1.98, 8.4, .015, 'grey', RY(pi/2)); [knee(B, (X(WA), z), (X(WA+.62), z), BR+1.95, .3, .035, False, .06) for z in (6.8, 7.9, 9.0, 10.1)]; hosereel(B, X(WA+.36), BR+2.0, 7.4, pi/2, .24, .36); B.locker(X(WA+.34), BR+2.01, 9.3, 1.4, .6, .4, pi/2, 'grey')
    # its doors and scuttles, inboard and outboard; lamps over them, reels, junction boxes, the pipes up it
    for z in (28.6, 1.4, .1): dz = z; B.door(X(WA), BR+.14, z, 'x+', .72, 1.62); lamp_(B, X(WA), BR+1.96, z+.05, pi/2)
    s = La; at = lambda z, sg: min((t for t in [s.L*i/900 for i in range(900)] if (s.at(t)[0] > X(.2)) == (sg > 0)), key=lambda t: abs(s.at(t)[1]-z))
    for z, sg, kind in ((30.4, 1, 'p'), (32.2, 1, 'p'), (34.0, 1, 'p'), (36.0, 1, 'd'), (37.6, 1, 'p'), (31.8, -1, 'p'), (33.6, -1, 'p'), (35.2, -1, 'd'), (36.8, -1, 'p')):
        B.push(s.frame(at(z, sg), BR+(1.62 if kind == 'p' else .14), .03)); B.port(0, 0, 0, 'z+', .15) if kind == 'p' else (B.door(0, 0, 0, 'z+', .7, 1.6), lamp_(B, .5, 1.72, 0, 0)); B.pop()
    for z, sg in ((29.6, 1), (38.4, 1), (30.6, -1)): B.push(s.frame(at(z, sg), BR+1.05, .03)); jbox(B, 0, 0, 0, 0, .34, .42, .7); B.pop()
    for z, sg in ((27.5, 1), (37.0, 1), (38.0, -1)): B.push(s.frame(at(z, sg), BR+.3, .0)); [B.tube([(-.18, a, 0), (-.18, a, .14), (.18, a, .14), (.18, a, 0)], .014, 4, 'rail') for a in run_(.1, 1.9, .33)]; B.pop()
    hosereel(B, X(WA+.34), BR, 3.4, pi/2, .28, .42); rowports(B, (2.7, -1.2, -2.0), BR+1.55, WA); extinguisher(B, X(WA), BR+.75, 26.7, pi/2)
    # outboard, the arcade that lets air in to her fan rooms, plated over between
    for z, wd, n, ar in ((4.6, 5.6, 7, 1), (11.3, 2.5, 3, 2), (21.0, 7.4, 9, -1)): panel(B, X(-3.0), BR+.16, z, -1, wd, 1.62, n, ar)
    for z in (-1.4, 8.8, 14.6, 26.2): B.door(X(-3.0), BR+.14, z, 'x-', .7, 1.6); lamp_(B, X(-3.0), BR+1.94, z, -pi/2)
    rowports(B, (.4, 27.6, 29.2), BR+1.55, -3.0); [B.locker(X(-3.28), BR, z, 1.1, .7, .42, -pi/2, 'grey') for z in (16.0, 28.6)]
    B.push(T(0, 0, -2.62) @ RY(pi)); [B.door(-X(u), BR+.14, 0, 'z+', .72, 1.62) for u in (1.6,)]; [B.port(-X(u), BR+1.55, 0, 'z+', .16) for u in (-2.2, -1.0, .4)]; hosereel(B, -X(-1.6), BR, .34, 0, .28, .42); B.pop()
    # the after end of its roof: a bulwark with her after search aerial turning inside it
    q = o_([(-WA-.02, 2.5), (-WA-.02, -2.58), (WA, -2.58), (WA, 2.5)]); screen(B, q, S1-.05, S1+.95, .85, gusset=.14); tread(B, o_([(-2.6, -2.2), (2.6, -2.2), (2.6, 2.2), (-2.6, 2.2)]), S1, .5, inside=lambda x, z: (x-XI)**2+(z+.6)**2 > 1.2)
    B.lathe([(.95, 0), (.95, .05), (.72, .12), (.62, .5), (.62, 1.25), (.82, 1.35), (.82, 1.42), (0, 1.42)], XI, S1, -.6, 'y', 30, 'grey'); [B.push(T(XI, S1, -.6) @ RY(2*pi*i/8)) and (B.side([(.6, .06), (.92, .06), (.62, .55)], .035, 0, mat='grey'), B.pop()) for i in range(8)]; radar21(B, XI, S1+1.42, -.6, 3.5, 2.0, pi*.94)
    B.locker(X(2.3), S1, 1.7, .9, .7, .4, pi/2, 'grey'); lamp60(B, X(-2.2), S1, 1.5, -2.4); voicepipes(B, X(2.55), S1, -1.4, pi/2, 2, 1.0)
    # its fore end: the high-angle director on its drum, the walk to it, a look-out's seat up on a pedestal, rails
    dz, du = DZ; B.lathe([(1.54, 0), (1.54, .06), (0, .06)], X(du), S1, dz, 'y', 44, 'grey'); cupola(B, X(du), S1+.05, dz, 0, True, 0, 11)
    z = 34.1; u = .7; B.lathe([(.5, 0), (.5, .06), (.36, .14), (.34, 1.3), (.5, 1.42), (1.0, 1.5), (1.05, 1.56), (1.05, 1.62), (0, 1.62)], X(u), S1, z, 'y', 32, 'grey'); [B.push(T(X(u), S1, z) @ RY(2*pi*i/10)) and (B.side([(.35, .95), (1.0, 1.5), (.35, 1.5)], .03, 0, mat='grey'), B.pop()) for i in range(10)]
    lines_on(B, [(X(u)+.98*math.cos(a), z+.98*math.sin(a)) for a in [lerp(-pi*.9, pi*.6, i/14) for i in range(15)]][::-1], S1+1.62, h=.9, every=.6); big_glasses(B, X(u), S1+1.62, z, .1, .15); irons(B, X(u-.36), z-.1, S1+.3, S1+1.5, -1)
    e = outset(a, -.1, True); rl = [p for p in e if p[1] > 31.0]; po = [p for p in rl if p[0] > X(.4) and p[1] < 39.6]; st = [p for p in rl if p[0] < X(.4) and p[1] < 39.6]
    pw = lambda sg: [(s.at(at(z_, sg))[0]-sg*.1, z_) for z_ in (31.4, 33.4, 35.4, 37.4)]; lines_on(B, pw(1), S1, every=1.3); lines_on(B, pw(-1)[::-1], S1, every=1.3)
    duckboard(B, X(-1.0), S1, 34.4, .8, 3.6); duckboard(B, X(2.0), S1, 33.0, .7, 2.2); mushroom(B, X(-.5), S1, 37.0, .28, .85); B.locker(X(-1.7), S1, 32.0, 1.0, .75, .42, -pi/2, 'grey'); hatch(B, X(.8), S1, 36.6, .8, 1.0); pelorus(B, X(.2), S1, 31.9)


# ---- its second storey -----------------------------------------------------------------------------------------------------------------------------------------
OB = [(-2.9, 27.4), (-1.9, 29.3), (1.7, 29.3), (WB, 27.4)]
def lean(z, y):
    """How far out its outboard wall stands: it leans out under the funnel."""
    return 2.9+2.25*smt((y-S1-.4)/(S2-S1-.4))*smt((z-2.7)/5.5)*smt((18.6-z)/3.6)


def upper_house(out):
    B = P('Island_Upper'); B.crease = 36; out.append(B); za = 2.55; f = o_([(WB, za), (WB, 27.4), (1.7, 29.3), (-1.9, 29.3), (-2.9, 27.4), (-2.9, 18.6)]); L = Line(f); B.wall(f, S1, S2-.05, .05); B.wall(o_([(-2.9, za), (WB, za)]), S1, S2-.05, .05)
    fn.seams(B, L, S1, S2-.1, 1.18, laps=(S1+1.2, S1+2.45)); [B.tube([(x, y, z) for x, z in outset(f, .02)], r, 6, 'grey') for y, r in ((S1+.05, .05), (S2-.1, .06))]
    Z = run_(za, 18.6, .73); Y = run_(S1, S2-.02, .42); grid(B, [[(X(-lean(z, y)), y, z) for z in Z] for y in Y], 'grey', flip=True); [B.tube([(X(-lean(z, y)-.012), y, z) for z in Z], .015, 4, 'grey') for y in (S1+1.2, S1+2.45)]; [B.tube([(X(-lean(z, y)-.012), y, z) for y in Y], .015, 4, 'grey') for z in Z[2:-1:2]]; B.tube([(X(-lean(z, S2)-.02), S2-.06, z) for z in Z], .065, 6, 'grey')
    # its roof: the wings of the compass bridge forward, the deck round the funnel, a look-out's round stage at its after corner
    r = o_([(WB, za), (WB, 27.4), (1.7, 29.3), (-1.9, 29.3), (-2.9, 27.4)]+[(-lean(z, S2), z) for z in Z[::-1]]); B.prism(r, S2-.07, S2-.002, 'grey', top=False); B.prism(r, S2-.002, S2, 'deck', bottom=False)
    c = (X(2.75), 2.5); R = 1.0; B.lathe([(.15, -1.5), (.3, -1.38), (R-.06, -.32), (R, -.2), (R, 0), (0, 0)], c[0], S2, c[1], 'y', 30, 'grey'); g = [(c[0]+(R-.02)*math.cos(t), c[1]+(R-.02)*math.sin(t)) for t in [lerp(pi*.92, -pi*.38, i/16) for i in range(17)]]; screen(B, g[::-1] if False else [(p, q) for p, q in g][::-1], S2-.06, S2+1.0, .5, gusset=.1); big_glasses(B, c[0]+.1, S2, c[1], 2.4, .1)
    bw = o_([(WB, 3.4), (WB, 17.4)]); screen(B, bw, S2-.06, S2+.95, .9, gusset=.13); ob = [(X(-lean(z, S2)+.02), z) for z in run_(8.2, za, .7)[::-1]] if False else [(X(-lean(z, S2)+.02), z) for z in run_(za, 8.4, .73)[::-1]]; screen(B, ob+[(X(1.85), za)], S2-.06, S2+.95, .9, gusset=.13)
    # inboard: two rows of scuttles, the plot's tall windows, a louvred trunk standing off it, rungs, pipes, cable runs, floats
    rowports(B, (26.4, 24.5, 23.1, 21.0, 14.8, 3.4), S1+1.3, WB, .17); rowports(B, (26.2, 24.3, 22.9, 19.8, 15.2, 13.0, 9.6, 4.6), S1+2.95, WB, .17)
    for z in (18.5, 16.5, 12.9, 11.7): panel(B, X(WB), S1+.55, z, 1, .82, 1.5, 1)
    B.box(.42, 1.7, 3.9, X(WB+.21), S1+.9, 8.0, .03, 'grey'); [louvre(B.push(T(X(WB+.43), S1+.95, z) @ RY(pi/2)) or B, 1.6, 1.25) or B.pop() for z in (7.05, 8.95)]; B.box(.5, .06, 4.1, X(WB+.23), S1+1.78, 8.0, .012, 'grey')
    B.door(X(WB), S1+.12, 22.0, 'x+', .7, 1.6); lamp_(B, X(WB), S1+1.95, 22.05, pi/2); B.door(X(WB), S1+.12, 4.4, 'x+', .7, 1.6)
    for z in (25.6, 17.5, 12.3): irons(B, X(WB), z, S1+.3, S2-.2, 1)
    for z, rr in ((20.2, .07), (20.42, .045), (10.6, .08), (10.8, .04), (5.7, .055)): steam(B, [(X(WB+.1), S1+.02, z), (X(WB+.1), S2-.2, z)], rr, .12, 1.2, sec=8)
    for k in range(3): B.tube([(X(WB+.03), S1+2.25+.05*k, z) for z in (5.9, 25.2)], .017, 4, 'dark')
    [B.cube(.05, .2, .06, X(WB+.02), S1+2.3, z, 'grey') for z in run_(6.2, 25.0, 1.3)]
    for z, y in ((24.0, S1+.55), (15.6, S1+.9), (3.0, S1+2.3)): B.push(T(X(WB), y, z) @ RY(pi/2)); jbox(B, 0, 0, 0, 0, .34, .42, .6); B.pop()
    for z in (14.2, 23.4): B.push(T(X(WB+.02), S1+1.0, z) @ RY(pi/2)); B.push(RX(pi/2)); raft_flat(B, 0, .16, 0, .95, 1.7, .14); B.pop(); B.pop()
    # the walk along it, on the lower house's shoulder: there the two roofs' difference is a step a man can stand on
    for u0, u1, za_, zb_ in ((WB, WA+.75, 14.0, 27.0),): o = o_([(u0, za_), (u1, za_), (u1, zb_), (u0, zb_)]); B.prism(o, S1-.07, S1-.002, 'grey', top=False); B.prism(o, S1-.002, S1+.004, 'deck', bottom=False); lines_on(B, [(X(u1-.05), za_+.05), (X(u1-.05), zb_-.05)], S1, every=1.3); lines_on(B, [(X(u1-.05), za_+.05), (X(u0+.1), za_+.05)], S1, every=.7); [knee(B, (X(WA), z), (X(u1-.03), z), S1-.07, .6, .04, True, .07) for z in run_(za_+.3, zb_-.3, 1.5)]
    B.stairs((X(WA+.4), S1+.0, 27.05), (X(WA+.4), BR+.02, 28.5), .5) if False else B.stairs((X(WA+.38), BR+.02, 30.0), (X(WA+.38), S1, 27.1), .56)
    # outboard: doors, scuttles, the tall ribbed openings in it, pipes; ahead, its face under the bridge
    for z, wd, n in ((5.7, 1.7, 1), (12.0, 3.5, 4), (15.9, 1.5, 1)): panel(B, X(-lean(z, S1+1.2)-.05), S1+.3, z, -1, wd, 1.55, n)
    rowports(B, (26.0, 24.4, 22.8), S1+1.4, -2.9, .17); rowports(B, (26.0, 24.2, 21.4), S1+2.95, -2.9, .17); B.door(X(-2.9), S1+.12, 20.6, 'x-', .7, 1.6); irons(B, X(-2.9), 19.4, S1+.3, S2-.2, -1)
    for z, rr in ((22.0, .07), (22.2, .04)): steam(B, [(X(-3.0), S1+.02, z), (X(-3.0), S2-.2, z)], rr, .12, 1.2, sec=8)
    rowports(B, (4.0,), S1+1.4, -3.0, .16)
    for t in (-1.15, 0, 1.15): B.push(L.frame(L.where(lambda x, z: x < XI-.1 and z > 29) if False else min([L.L*i/400 for i in range(401)], key=lambda q: abs(L.at(q)[0]-X(-.1+t))+(9 if L.at(q)[1] < 29 else 0)), S1+3.0, .03)); B.port(0, 0, 0, 'z+', .16); B.pop()
    B.door(X(.9), S1+.12, 29.32, 'z+', .7, 1.55); B.port(X(-.9), S1+1.35, 29.32, 'z+', .16); B.push(T(0, 0, za-.02) @ RY(pi)); B.door(-X(-1.5), S1+.12, 0, 'z+', .7, 1.6); [B.port(-X(u), S1+1.5, 0, 'z+', .16) for u in (-.2, 1.0, 2.0)]; [B.port(-X(u), S1+2.95, 0, 'z+', .16) for u in (-2.2, -.8, .6, 2.0)]; B.stairs if False else None; [B.tube([(-X(-2.3)-.2, a, 0), (-X(-2.3)-.2, a, .14), (-X(-2.3)+.2, a, .14), (-X(-2.3)+.2, a, 0)], .014, 4, 'rail') for a in run_(S1+.3, S2+.8, .33)]; B.pop()


def lookout(out):
    """The look-outs' platform before and to starboard of it at the second storey's shoulder, on its posts: glasses on their pillars, a pair of signal lamps in the round of its wing."""
    B = P('Lookout'); B.crease = 34; out.append(B); y = S1+2.05
    lp = (-4.75, 25.6); o = [(2.05, 29.32), (2.05, 31.2), (1.35, 32.1), (-1.6, 32.1), (-3.95, 30.0), (-3.95, 26.6)]+[(lp[0]+1.05*math.cos(t), lp[1]+1.05*math.sin(t)) for t in [lerp(pi*.42, pi*1.5, i/12) for i in range(13)]]+[(-2.92, 24.55)]; e = o+[(-2.92, 27.45), (-1.92, 29.32)]
    B.prism(o_(e), y-.09, y-.002, 'grey', top=False); B.prism(o_(e), y-.002, y, 'deck', bottom=False); B.tube([(x, y-.05, z) for x, z in o_(o)], .05, 6, 'grey'); screen(B, o_(o), y-.08, y+1.05, .6, gusset=.12)
    for u, z in ((1.6, 31.2), (-1.3, 31.6), (-3.5, 29.8), (-3.6, 27.0), (-5.0, 25.4)): B.lathe([(.18, 0), (.18, .04), (.085, .1), (.085, y-S1-.12), (.2, y-S1-.08)] if u > -3 else [(.07, 0), (.085, y-S1-.6), (.2, y-S1-.5), (.2, y-S1-.4)], X(u), S1 if u > -3 else S1+.35, z, 'y', 14, 'grey')
    for (u, z), (a, b) in (((-3.5, 29.8), (-2.4, 28.6)), ((-3.6, 27.0), (-2.9, 26.6)), ((-5.0, 25.4), (-2.95, 25.2))): B.tube([(X(u), S1+.4, z), (X(a), S1+.25, b)] if False else [(X(a), S1+.35, b), (X(u), y-.3, z)], .07, 8, 'grey')
    for (a, b), (c, d) in (((1.2, 29.3), (1.2, 32.0)), ((0, 29.3), (0, 32.0)), ((-1.2, 29.3), (-1.2, 32.0)), ((-2.5, 28.3), (-2.9, 30.8)), ((-2.9, 26.4), (-3.9, 26.6)), ((-2.9, 25.4), (-5.6, 25.6))): knee(B, (X(a), b), (X(c), d), y-.09, .8, .045, True, .1)
    for u, z, a in ((1.4, 31.0, .5), (.3, 31.5, 0), (-1.2, 31.4, -.4)): big_glasses(B, X(u), y, z, a, .15)
    lamp60(B, X(lp[0]), y, lp[1], -pi/2); lamp60(B, X(-3.0), y, 29.6, -.6); voicepipes(B, X(-.45), y, 31.8, 0, 2, 1.0); B.locker(X(-3.25), y, 27.9, 1.0, .7, .4, -pi/2, 'grey'); irons(B, X(1.72), 29.36, S1+.2, y-.1, 1) if False else B.stairs((X(1.55), S1+.0, 33.4), (X(1.55), y, 32.15), .5) if False else None
    B.push(T(X(-.6), 0, 29.34)); [B.tube([(-.18, a, 0), (-.18, a, .14), (.18, a, .14), (.18, a, 0)], .014, 4, 'rail') for a in run_(S1+.3, y+.1, .33)]; B.pop()


# ---- the compass bridge, the deckhouse abaft it, the air look-out over both ------------------------------------------------------------------------------------------
RC = [(2.85, 23.3), (2.85, 28.7), (1.55, 30.3), (-2.05, 30.3), (-2.95, 28.7), (-2.95, 23.3)]
def compass_bridge(out):
    """The compass bridge: glazed round its face and both sides, the plate under it bellied out on knees; its open wings abaft with a look-out's tub to port; what they steer her by inside."""
    B = P('Compass_Bridge'); B.crease = 32; out.append(B); g = o_(RC); G = Line(g); yb, y0, h = S2-.42, S2+1.38, .86; top = S4-.1; B.wall(g, yb, y0, .05); B.wall(g, y0+h, top, .05); framed(B, G, y0, h, .74, t0=.35, t1=G.L-.35, mull=.1, visor=.2, wipe=2, deep=.055); B.wall([g[0], G.at(.35)], y0, y0+h, .05); B.wall([G.at(G.L-.35), g[-1]], y0, y0+h, .05)
    plated(B, outset(g, .012), yb, y0-.04, .85); [B.tube([(x, y, z) for x, z in outset(g, .02)], r, 5, 'grey') for y, r in ((yb+.03, .05), (S2+.62, .02), (y0-.05, .035), (y0+h+.04, .03), (top-.04, .03))]; f = o_([(2.85, 23.3), (2.85, 28.7), (1.55, 30.3), (-2.05, 30.3), (-2.95, 28.7), (-2.95, 23.3)]); B.prism(f, yb-.04, yb, 'grey'); B.prism(f, S2-.004, S2+.002, 'deck', bottom=False)
    for i in range(7): t = lerp(5.6, G.L-5.6, i/6); x, z = G.at(t); W = G.yaw(t); knee(B, (x-math.sin(W)*.95, z-math.cos(W)*.95), (x-math.sin(W)*.05, z-math.cos(W)*.05), yb-.04, .6, .04, False, .08)
    for s, x in ((1, 2.87), (-1, -2.97)): B.box(.34, .035, .8, X(x+s*.16), S2+.55, 27.6, .01, 'grey'); B.cube(.03, .4, .8, X(x+s*.02), S2+.76, 27.6, 'black'); B.lathe([(.08, 0), (.1, .03), (.1, .2), (.05, .26), (0, .27)], X(x+s*.18), S2+.57, 27.75, 'y', 12, 'red' if s > 0 else 'dark')
    for s, x in ((1, 2.88), (-1, -2.98)): [B.port(X(x), S2+.35, z, 'x+' if s > 0 else 'x-', .13) for z in (24.4, 25.8)]
    B.box(1.15, .5, .3, X(-.25), S2+.72, 30.44, .03, 'grey') if False else [B.push(T(X(u), S2+.55, 30.32)) and (B.lathe([(.1, 0), (.12, .08), (.12, .3), (.16, .34), (.16, .4), (0, .4)], seg=14, mat='grey'), B.lathe([(.13, .405), (0, .405)], seg=14, mat='glass'), B.pop()) for u in (-1.2, .7)]
    # its after wall and the chart house on through under the look-out's deck; the open wings either side
    zc, zd = 18.0, 23.3; w1, w2 = 1.55, -1.75; q = o_([(w1, zc), (w1, zd), (w2, zd), (w2, zc)]); B.wall(q+[q[0]], S2, top, .05); C = Line(q+[q[0]]); fn.seams(B, C, S2, top, .95, laps=(S2+1.25,)); B.wall([g[0], (X(w1), zd)], S2, top, .05); B.wall([(X(w2), zd), g[-1]], S2, top, .05)
    B.push(T(0, 0, zd) @ RY(pi)); B.door(-X(2.2), S2+.1, .0, 'z+', .66, 1.7); B.door(-X(-2.35), S2+.1, .0, 'z+', .66, 1.7); B.pop()
    for s, w in ((1, w1), (-1, w2)): S = 'x+' if s > 0 else 'x-'; B.door(X(w), S2+.1, 21.8 if s > 0 else 20.4, S, .68, 1.65); rowports(B, (20.3, 18.8) if s > 0 else (22.2, 19.0), S2+1.55, w, .16); lamp_(B, X(w), S2+1.98, 21.2 if s > 0 else 21.0, s*pi/2); steam(B, [(X(w+s*.1), S2, 19.5), (X(w+s*.1), top, 19.5)], .055, .12, 1.0, sec=8); hosereel(B, X(w+s*.36), S2, 22.8, s*pi/2, .24, .36) if s < 0 else None
    # the wings' bulwarks, each with its look-out's tub
    c = (X(3.15), 21.2); R = 1.02; m = [(c[0]+R*math.cos(t), c[1]+R*math.sin(t)) for t in [lerp(-pi*.56, pi*.56, i/14) for i in range(15)]]; B.lathe([(.2, -1.7), (.32, -1.6), (R-.06, -.34), (R, -.22), (R, .002), (0, .002)], c[0], S2, c[1], 'y', 30, 'grey'); screen(B, [(X(WB), 17.4), (X(WB), 20.1)]+m[1:-1]+[(X(WB), 22.3), (X(WB), 23.25)], S2-.06, S2+1.12, .6, gusset=.12); big_glasses(B, c[0]+.1, S2, c[1], 1.5, .12)
    screen(B, o_([(-2.88, 23.25), (-2.88, 18.7)]), S2-.06, S2+1.12, .7, gusset=.12); big_glasses(B, X(-2.35), S2, 21.4, -1.5, .1); big_glasses(B, X(-2.35), S2, 19.6, -1.8, .1); lamp60(B, X(2.25), S2, 18.6, 1.8)
    for u, z in ((2.7, 22.9), (2.62, 18.1), (-2.75, 22.9), (-2.75, 18.6)): B.tube([(X(u), S2, z), (X(u), top, z)], .055, 8, 'grey')
    # inside
    from takao_bridge import compass_stand_
    compass_stand_(B, X(-.2), S2, 28.3); voicepipes(B, X(-.2), S2, 30.0, 0, 5, 1.1); stand_box(B, X(1.8), S2, 28.0, 1.2, 1); stand_box(B, X(-2.0), S2, 28.0, -1.4, 0); big_glasses(B, X(1.0), S2, 29.4, .4, .1); big_glasses(B, X(-1.5), S2, 29.4, -.4, .1); B.locker(X(2.5), S2, 25.0, 1.6, .9, .45, pi/2, 'grey'); B.locker(X(-2.55), S2, 25.0, 1.6, .9, .45, -pi/2, 'grey'); B.box(1.7, .08, .9, X(-.1), S2+.95, 25.6, .02, 'grey'); [B.rod((X(e), S2, z), (X(e), S2+.95, z), .03, 5, 'grey') for e in (-.8, .6) for z in (25.3, 25.9)]


TD = [(2.05, 3.9), (2.05, 15.7), (2.72, 17.8), (2.72, 24.5), (2.98, 25.4), (2.98, 29.05), (1.65, 30.65), (-2.2, 30.65), (-3.0, 29.05), (-3.0, 18.2), (-2.4, 17.6)]
AFTT = [(-2.4, 5.2), (-2.4, 4.4), (-1.9, 3.7), (1.6, 3.7)]
def deckhouse(out):
    """The long deckhouse beside the funnel's root on the roof of the second storey."""
    B = P('Deckhouse'); B.crease = 34; out.append(B); top = S4-.09; q = o_([(1.7, 4.2), (1.7, 15.6), (.9, 17.4), (-1.6, 17.4), (-1.6, 4.2)]); B.wall(q+[q[0]], S2, top, .05); L = Line(q+[q[0]]); fn.seams(B, L, S2, top, 1.15, laps=(S2+1.3,)); [B.tube([(x, y, z) for x, z in outset(q, .02, True)], r, 5, 'grey', closed=True) for y, r in ((S2+.04, .04), (top-.05, .045))]
    B.door(X(1.7), S2+.1, 9.8, 'x+', .7, 1.65); lamp_(B, X(1.7), S2+1.98, 9.85, pi/2); B.door(X(1.7), S2+.1, 14.6, 'x+', .7, 1.65); rowports(B, (5.2, 6.6, 8.2, 12.2, 13.3), S2+1.6, 1.7, .16); [louvre(B.push(T(X(1.7), S2+1.5, z) @ RY(pi/2)) or B, 1.1, .9) or B.pop() for z in (11.0,)]
    for z in (7.4, 13.9): steam(B, [(X(1.8), S2, z), (X(1.8), top, z)], .06, .12, 1.0, sec=8)
    hosereel(B, X(2.06), S2, 6.0, pi/2, .26, .4); B.locker(X(1.98), S2, 12.4, 1.1, .75, .4, pi/2, 'grey'); extinguisher(B, X(1.7), S2+.75, 9.1, pi/2); irons(B, X(1.7), 5.9, S2+.4, S4+.9, 1) if False else None
    B.push(T(0, 0, 4.18) @ RY(pi)); B.door(-X(.9), S2+.1, 0, 'z+', .68, 1.65); [B.port(-X(u), S2+1.6, 0, 'z+', .15) for u in (-.1, -1.0)]; B.pop(); B.stairs((X(-.6), S2, 1.6+1.1), (X(-.6), S4-.02, 4.0+.05), .56) if False else None
    cage(B, T(X(-1.0), 0, 4.18) @ RY(pi), S2+.15, S4+.95, .4, .15, hoops=False)
    # a stage hung off its side for the look-outs' ready gear, the raft in its cradle over it
    B.push(T(X(1.72), S2+2.05, 16.3)); B.pop(); B.push(T(X(2.25), S2+2.1, 19.0) @ RY(pi/2)); B.lathe([(0, -.75), (.24, -.74), (.27, -.68), (.27, .68), (.24, .74), (0, .75)], ax='x', seg=18, mat='grey'); [B.lathe([(.29, -.03), (.29, .03)], q, 0, 0, 'x', 18, 'grey') for q in (-.4, .4)]; [B.beam((q, .2, 0), (q, .62, 0), .05, .05, 'grey') for q in (-.4, .4)]; B.pop()


def air_lookout(out):
    """The air look-out: a deck from the compass bridge's face to abaft the funnel, its screen ribbed inside with a lip to throw the wind up, the grating and the baffle forward, glasses in every bay, sights for her light guns, her second search aerial, a loop, lamps."""
    B = P('Air_Lookout'); B.crease = 34; out.append(B); f = o_(TD+AFTT); y = S4; B.prism(f, y-.1, y-.002, 'grey', top=False); B.prism(f, y-.002, y, 'deck', bottom=False); B.tube([(x, y-.05, z) for x, z in f], .05, 6, 'grey', closed=True)
    s = o_(TD[:10]); screen(B, s, y-.06, y+1.1, .62, gusset=.16, deflect=False); fr = o_([(2.98, 26.4), (2.98, 29.05), (1.65, 30.65), (-2.2, 30.65), (-3.0, 29.05), (-3.0, 26.4)]); fn.windscreen(B, outset(fr, .02), y+1.1, .24, .36, .8); screen(B, o_(AFTT+[TD[0]]), y-.06, y+1.1, .62, gusset=.16)
    for z in run_(18.6, 24.2, 1.1): knee(B, (X(1.6), z), (X(2.66), z), y-.1, .5, .04, True, .07); knee(B, (X(-1.8), z), (X(-2.94), z), y-.1, .5, .04, True, .07)
    # its floor: treads abaft, a grating raised over the fore end, the baffle that shelters the plotter's desk
    tread(B, o_([(1.7, 4.4), (1.7, 15.4), (2.4, 17.6), (2.4, 26.0), (-2.6, 26.0), (-2.6, 18.6), (.6, 17.8), (.6, 4.4)]), y, .55, inside=lambda x, z: (x-XI)**2+(z-23.1)**2 > 2.6)
    for z in run_(26.7, 30.2, .46): B.beam((X(max(-2.7, -2.9+max(0, z-28.7)*.55)), y+.12, z), (X(min(2.7, 2.85-max(0, z-28.7)*.85)), y+.12, z), .05, .07, 'dark')
    for u in run_(-2.5, 2.5, .46): zt = 30.35 if -2.0 < u < 1.5 else 29.2; B.beam((X(u), y+.12, 26.7), (X(u), y+.12, zt), .04, .07, 'dark')
    q = o_([(1.5, 27.2), (1.5, 28.4), (.95, 29.0), (-1.15, 29.0), (-1.65, 28.4), (-1.65, 27.2)]); B.wall(q, y+.1, y+1.25, .045); [B.tube([(x, y+1.27, z) for x, z in q], .035, 6, 'grey')]; [B.tube([(x, y+.12, z), (x, y+1.27, z)], .035, 6, 'grey') for x, z in q]; B.box(1.6, .07, .7, X(0), y+1.05, 28.3, .02, 'grey', RX(.2)); [B.rod((X(e), y, 28.3), (X(e), y+1.03, 28.3), .03, 5, 'grey') for e in (-.7, .7)]; pelorus(B, X(-.05), y+.12, 27.5)
    G_ = [(2.35, 27.6, 1.45), (2.1, 28.9, 1.0), (.8, 30.05, .25), (-.3, 30.05, 0), (-1.4, 30.05, -.25), (-2.55, 28.8, -1.0), (-2.4, 27.4, -1.5), (2.3, 25.9, 1.6), (2.05, 23.0, 1.5), (2.05, 20.9, 1.7), (2.05, 18.7, 1.8), (-2.4, 25.6, -1.6), (-2.4, 21.4, -1.7), (-2.4, 19.6, -1.8), (1.45, 12.8, 1.6), (1.45, 8.9, 1.7), (1.3, 4.6, 2.3)]
    for i, (u, z, a) in enumerate(G_): big_glasses(B, X(u), y+(.13 if z > 26.8 else 0), z, a, .12+.04*(i % 3), chair=i in (7, 11))
    sight95(B, X(1.0), y, 25.4, 1.2); sight95(B, X(-1.0), y, 25.4, -1.2); lamp60(B, X(-1.9), y, 4.7, -2.4); lamp60(B, X(2.0), y, 16.6, 1.8); voicepipes(B, X(-2.65), y, 24.2, -pi/2, 3, 1.0); voicepipes(B, X(2.4), y, 24.4, pi/2, 3, 1.0); B.locker(X(1.3), y, 14.6, 1.3, .8, .4, pi/2, 'grey'); B.locker(X(1.3), y, 10.8, 1.0, .7, .4, pi/2, 'grey'); horns(B, X(1.55), y+.2, 6.6, 1.2); mushroom(B, X(1.2), y, 7.8, .22, .7); hatch(B, X(1.5), y, 19.9, .8, .9)
    # her fore search aerial on the drum of its own room, a walk round it
    z = 23.1; B.lathe([(1.12, 0), (1.12, 1.28), (1.3, 1.34), (1.3, 1.4), (0, 1.42)], XI, y, z, 'y', 40, 'grey'); [B.ring(1.13, .022, XI, y+k, z, 'y', 40, 5, 'grey') for k in (.05, .7, 1.2)]
    for i in range(10): a = 2*pi*(i+.5)/10; B.push(T(XI, y, z) @ RY(a)); B.side([(1.1, .9), (1.28, 1.33), (1.1, 1.33)], .035, 0, mat='grey'); B.port(0, .82, 1.12, 'z+', .1) if i % 3 == 0 else None; B.pop()
    B.push(T(XI, y, z) @ RY(-1.7)); B.door(0, .06, 1.11, 'z+', .5, 1.05); B.pop(); radar21(B, XI, y+1.42, z, 3.6, 2.1, .42)
    loop2(B, X(.2), y, 4.35, .46, 1.75)


# ---- her mast -------------------------------------------------------------------------------------------------------------------------------------------------------
ZM, TOP = 19.55, FD+27.4
def mast(out):
    """Her tripod: the pole and its two legs, the yard and the wireless yard over it, the aerial of her Type 13 search set before it, the halyards down to the flag lockers."""
    A = P('Mast'); A.crease = 40; out.append(A); y0 = S4; hd = FD+17.6; us.pole(A, (XI, y0, ZM), (XI, TOP, ZM), table([(y0, .19), (hd, .15), (TOP-1.0, .07), (TOP, .045)]), 14); A.lathe([(.4, 0), (.4, .06), (.22, .16)], XI, y0, ZM, 'y', 20, 'grey')
    legs = [Vector((XI+s*1.15, y0, 17.95)) for s in (-1, 1)]; h_ = Vector((XI, hd+2.0, ZM-.1))
    for l in legs: A.tube([tuple(l), tuple(h_)], .1, 10, 'grey'); A.lathe([(.3, 0), (.3, .05), (.12, .14)], *l, 'y', 16, 'grey')
    for t in (.22, .44, .66, .84): a, b = (tuple(l.lerp(h_, t)) for l in legs); yy = a[1]; c = (XI, yy, ZM); [A.tube([p, q], .045, 6, 'grey') for p, q in ((a, b), (a, c), (b, c))]
    for t0, t1 in ((0, .22), (.22, .44), (.44, .66)): a, b = legs[0].lerp(h_, t0), legs[1].lerp(h_, t1); A.rod(tuple(a), tuple(b), .028, 5, 'grey')
    A.push(T(XI+.0, 0, ZM+.0) @ RY(-pi/2)); A.rungs(0, y0+.4, hd+1.6, .17, 'z+', .34, .33, .1); A.pop()
    # a look-out's stage half way, its rail; the search set's ladder on brackets ahead
    v = FD+12.4; A.lathe([(.2, -.5), (.82, -.05), (.82, 0), (0, 0)], XI, v, ZM+.25, 'y', 24, 'grey'); lines_on(A, [(XI+.78*math.sin(t), ZM+.25+.78*math.cos(t)) for t in [2*pi*i/12 for i in range(13)]], v, h=.9, every=.4); big_glasses(A, XI+.3, v, ZM+.7, .4, .1)
    radar13(A, XI, FD+16.6, ZM+.72, 3.9, 0); [A.rod((XI, y, ZM), (XI, y, ZM+.7), .04, 6, 'grey') for y in (FD+17.2, FD+18.8, FD+20.2)]
    for y, h, r in ((FD+20.9, 5.6, .1), (FD+24.2, 2.8, .065)):
        z = ZM-.24; yaw = .1 if h > 4 else 0; E = lambda k: (XI+h*k*math.cos(yaw), y+.12*abs(k), z+h*k*math.sin(yaw)); A.tube([E(k) for k in (-1, -.5, 0, .5, 1)], r, 9, 'grey'); A.box(.46, .32, .42, XI, y, z+.08, .03, 'grey')
        for s in (-1, 1):
            A.rod(E(s*.8), (XI, y+1.5, ZM-.05), .014, 4, 'rail'); p = E(s*.98); A.lathe([(.08, 0), (.1, .05), (.1, .26), (0, .32)], p[0], p[1]+.06, p[2], 'y', 12, 'glass'); A.tube([(E(s*.06)[0], y-.1, z), (E(s*.5)[0], y-.42, E(s*.5)[2]), (p[0], p[1]-.06, p[2])], .012, 4, 'rail'); [A.rod(E(s*k), (E(s*k)[0], y-.32, E(s*k)[2]), .01, 3, 'rail') for k in (.3, .5, .7)]
            if h > 4:
                A.tube([(XI+s*.1, y-1.9, z), E(s*.45)], .05, 7, 'grey'); ks = (.42, .54, .66, .78, .9); [A.lathe([(.05, 0), (.07, .05), (.05, .12), (0, .12)], E(s*k)[0], y-.2, E(s*k)[2], 'y', 8, 'dark') for k in ks]
                for k in ks: wire(A, (XI+s*(1.7+1.2*(k-.4)/.5), S4+1.0, 18.4), (E(s*k)[0], y-.12, E(s*k)[2]), .12, .008, 6)
    A.lathe([(.12, 0), (.17, .08), (.17, .38), (.08, .48), (0, .5)], XI, TOP-.05, ZM, 'y', 12, 'glass'); [A.rod((XI+.5*math.cos(a), TOP-.8, ZM+.5*math.sin(a)), (XI, TOP-.8, ZM), .012, 4, 'dark') for a in [pi*k/3 for k in range(6)]]; A.tube([(XI, FD+22.4, ZM-.1), (XI, FD+23.6, ZM-3.2)], .05, 7, 'grey')
    for s in (-1, 1): flagbag(A, X(s*1.75), S4, 18.35, 1.2) if s > 0 else flagbag(A, X(-2.2), S4, 18.8, 1.0); stay(A, (X(s*2.6), S4+.15, 25.0), (XI+s*.15, FD+18.4, ZM+.1)); stay(A, (X(s*2.75), S4+.12, 29.0), (XI, FD+22.0, ZM+.1)) if s > 0 else None


# ---- her funnel ----------------------------------------------------------------------------------------------------------------------------------------------------
LEAN = math.radians(26); ZC, HL, HW = 11.9, 5.5, 2.3; N = 60; UX0 = -2.0; YB, YL = S2-.1, FD+9.4; TTOP = FD+17.3
def axis():
    """The funnel's middle line: upright through the deckhouse, eased over, then straight out at its lean: places along it as (u, y, slope)."""
    P0 = [(UX0, YB, 0.0), (UX0, YL-1.4, 0.0)]; n = 6; R = 5.0; c = [(UX0-R*(1-math.cos(LEAN*i/n)), YL-1.4+R*math.sin(LEAN*i/n), LEAN*i/n) for i in range(1, n+1)]; u, y, _ = c[-1]; q = P0+c; d = (TTOP-y)/math.cos(LEAN); k = 9
    return q+[(u-d*i/k*math.sin(LEAN), y+d*i/k*math.cos(LEAN), LEAN) for i in range(1, k+1)]
AX = axis()
SS = [0.0]
for a_, b_ in zip(AX, AX[1:]): SS.append(SS[-1]+math.dist(a_[:2], b_[:2]))
LEN = SS[-1]
def AT(t):
    t = max(-.5, t)
    for i in range(len(SS)-1):
        if t <= SS[i+1] or i == len(SS)-2: k = (t-SS[i])/(SS[i+1]-SS[i]); a, b = AX[i], AX[i+1]; return tuple(lerp(p, q, k) for p, q in zip(a, b)) if k <= 1 else (b[0]-(t-SS[-1])*math.sin(LEAN), b[1]+(t-SS[-1])*math.cos(LEAN), LEAN)
def ring_(t, k=1.0, off=0.0, sq=.44):
    """A ring of it `t` metres along: straight-sided, its corners drawn in more toward her side than away from it."""
    u, y, l = AT(t); R = []; c_, s_ = math.cos(l), math.sin(l)
    for j in range(N):
        q = 2*pi*(j+.5)/N; c, s = math.cos(q), math.sin(q); a = math.copysign(abs(c)**(1-sq), c); b = math.copysign(abs(s)**(1-sq*.92), s); d = Vector((a/HW, b/HL)).normalized(); A_ = HW*k*a+d.x*off; F = HL*(.93+.07*k)*b*(1-.1*max(0, a))+d.y*off; R.append((X(u+c_*A_), y+s_*A_, ZC+F))
    return R


def funnel(out):
    A = P('Funnel'); A.crease = 38; out.append(A); T0_ = LEN-2.9; ts = [0]+[t for t in run_(1.6, T0_, .82)]; A.loft([ring_(t) for t in ts], 'grey', caps=False)
    # its cap: the lap of the skirt, the black casing swelling to its rolled lip, the well with the walls between her uptakes, the hoops of the guard over it
    c = [(LEN-3.0, 1.0), (LEN-2.95, 1.022), (LEN-1.9, 1.028), (LEN-.7, 1.05), (LEN-.12, 1.06), (LEN, 1.05), (LEN, 1.0), (LEN-.35, .97), (LEN-2.6, .9)]; A.loft([ring_(*q) for q in c], 'black', caps=False); b = ring_(LEN-2.6, .9); A.add(b, [tuple(range(N))[::-1], tuple(range(N))], 'black'); [A.tube(ring_(t, k), r, 6, 'black', closed=True) for t, k, r in ((LEN-.05, 1.058, .08), (LEN-2.95, 1.026, .06), (LEN-1.6, 1.036, .035), (LEN-.75, 1.052, .03))]
    u, y, l = AT(LEN); M = T(X(u), y, ZC) @ RZ(LEAN)
    with A.at(M):
        for z in (-2.7, 0, 2.7): A.slab(-HW+.25, HW-.25, -2.6, -.3, z-.05, z+.05, 'black')
        for z in run_(-4.6, 4.6, 1.5): A.beam((-HW+.08, -.18, z), (HW-.08, -.18, z), .07, .2, 'dark')
        for x in (-1.2, 0, 1.2): A.beam((x, -.2, -HL+.35), (x, -.2, HL-.35), .07, .16, 'dark')
    ax = Vector((-math.sin(LEAN), math.cos(LEAN), 0)); lip = ring_(LEN, 1.02)
    for h in (.36, .7): A.tube([tuple(Vector(q)+ax*h) for q in lip], .024, 5, 'black', closed=True)
    for i in range(0, N, 3): q = Vector(lip[i]); A.rod(tuple(q), tuple(q+ax*.7), .021, 5, 'black')
    for i, t in enumerate(run_(YL-YB+1.0, T0_-.4, .92)): A.tube(ring_(t, off=.02), .055 if i % 3 == 0 else .036, 6, 'grey', closed=True)                          # hoops, the walk's irons, the butts of its plates
    A.tube(ring_(S4-YB+.06, off=.05), .12, 8, 'grey', closed=True); A.tube(ring_(S2-YB+.08, off=.05), .1, 8, 'grey', closed=True); Pt = lambda t, j, off=0.0, k=1.0: ring_(t, k, off)[j % N]
    for j in range(0, N, 5): A.tube([Pt(t, j+(2 if (j//5) % 2 else 0), .008) for t in ts[2:]], .017, 4, 'grey')
    # caged irons up its fore end, a walk round it under the cap on brackets
    jf = max(range(N), key=lambda i: ring_(8)[i][2]-.2*abs(ring_(8)[i][0]-X(AT(8)[0]))); f0, f1 = Vector(Pt(S4-YB+.4, jf)), Vector(Pt(T0_-.3, jf)); n = 26
    for i in range(n+1):
        c0 = Vector(Pt(lerp(S4-YB+.4, LEN-.2, i/n), jf, .02)); A.tube([tuple(c0+Vector((e, 0, d))) for e, d in ((-.19, 0), (-.19, .16), (.19, .16), (.19, 0))], .015, 4, 'rail')
        if i % 3 == 2: A.tube([tuple(c0+Vector((.36*math.cos(a), 0, .1+.62*max(0, math.sin(a))))) for a in [pi*k/8 for k in range(9)]], .02, 4, 'rail')
    for e in (-.36, 0, .36): A.tube([tuple(Vector(Pt(lerp(S4-YB+2.2, LEN-.4, i/8), jf, .02))+Vector((e, 0, .1+.62*(1-(e/.36)**2*1.0)))) for i in range(9)], .016, 4, 'rail')
    tw = T0_-.35; wr = [i for i in range(N) if True]; inn = ring_(tw, off=.02); ou = ring_(tw, off=.8); V = [tuple(p) for p in inn]+[(p[0], q[1]+(p[1]-q[1])*1.0, p[2]) for p, q in zip(ou, inn)]; F = [(i, (i+1) % N, N+(i+1) % N, N+i) for i in range(N)]; A.add(V, F, 'dark'); A.add([(x, y_-.05, z) for x, y_, z in V], [q[::-1] for q in F], 'grey'); R1 = [Vector(p) for p in ou]
    A.tube([tuple(p) for p in R1], .035, 5, 'grey', closed=True); [A.tube([tuple(p+ax*h) for p in R1], .016, 5, 'rail', closed=True) for h in (.5, .98)]; [A.rod(tuple(R1[i]), tuple(R1[i]+ax*.98), .017, 4, 'rail') for i in range(0, N, 3)]; [A.beam(tuple(Vector(ring_(tw-.75, off=.01)[i])), tuple(R1[i]-ax*.06), .05, .07, 'grey') for i in range(1, N, 4)]
    # steam pipes and waste pipes laid to it, clamped, their elbows down into the roof
    def lay(j, r, t0, top=.3, s=1.6): pts = [Pt(t, j, r*1.35) for t in run_(t0, LEN-3.2, 1.9)]+[Pt(LEN-2.6, j, r*1.35, 1.03), Pt(LEN+top, j, r*1.35, 1.07)]; steam(A, pts, r, .4, s, sec=10); q = pts[-1]; A.lathe([(r*1.25, 0), (r*1.25, .12), (r*.85, .12), (r*.85, .03), (0, .03)], q[0], q[1]-.05, q[2], 'y', 12, 'black')
    Q = ring_(10); srt = sorted(range(N), key=lambda i: Q[i][2]); aft = sorted(srt[:14], key=lambda i: Q[i][0]); fwd = sorted(srt[-14:], key=lambda i: Q[i][0]); base = S2-YB+.1
    for j, r in zip(aft[2::4], (.2, .15, .17)): lay(j, r, base)
    for j, r in ((fwd[1], .15), (fwd[4], .1)): lay(j, r, base)
    inb = min(range(N), key=lambda i: abs(Q[i][2]-(ZC-3.0))+(20 if Q[i][0] < X(AT(10)[0]) else 0)); lay(inb, .14, S4-YB+.1); inb2 = min(range(N), key=lambda i: abs(Q[i][2]-(ZC+2.4))+(20 if Q[i][0] < X(AT(10)[0]) else 0)); lay(inb2, .11, S4-YB+.1)
    # her sirens on a bracket inboard
    for z in (-.9, .7):
        t = S4-YB+4.4; p = min(ring_(t), key=lambda q: abs(q[2]-(ZC+z))+(20 if q[0] < X(AT(t)[0]) else 0)); A.box(.7, .06, .6, p[0]+.3, p[1], p[2], .01, 'grey'); A.beam((p[0]+.55, p[1]-.03, p[2]), (p[0]+.12, p[1]-.75, p[2]), .05, .05, 'grey'); A.lathe([(.12, 0), (.12, .28), (.2, .38), (.2, .7), (.15, .75), (.31, 1.12), (.29, 1.14), (.12, .78), (0, .78)], p[0]+.35, p[1]+.03, p[2], 'y', 18, 'brass')
    curtain(A)


def curtain(A):
    """Under its lee: the plate that stands on the leaning wall's edge, pierced with four rows of round lights, box girders over it, and six great pipes from the roof's edge up to the casing."""
    za, zb = 7.7, 15.5; u0 = lambda z: -lean(z, S2)+.08; yt = S2+3.2; ut = -lean(11, S2)-.75; PL = lambda z, y: (X(lerp(u0(z), ut, (y-S2)/(yt-S2))), y, z); Z = run_(za, zb, .78); n = len(Z)
    A.add([PL(z, y) for y in (S2-.02, yt) for z in Z], [(i, i+1, n+i+1, n+i) for i in range(n-1)], 'grey'); A.add([(PL(z, y)[0]+.05, y, z) for y in (S2-.02, yt) for z in Z], [(i, i+1, n+i+1, n+i)[::-1] for i in range(n-1)], 'grey')
    cz = [lerp(za+.65, zb-.65, i/5) for i in range(6)]
    for z in cz:
        for k in range(4): x, y, _ = PL(z+.0, S2+.42+.72*k); A.push(T(x, y, z) @ RY(-pi/2) @ RX(.17)); A.lathe([(.27, -.0), (.27, .05), (.21, .07), (.2, .02)], seg=20, mat='grey'); A.lathe([(.21, .022), (0, .022)], seg=18, mat='black'); A.pop()
    for y in (S2+.03, yt): A.tube([(PL(z, y)[0]-.02, y, z) for z in Z], .06, 6, 'grey')
    under = lambda y, z: min((p for t in run_(4, LEN-3.2, .25) for p in ring_(t)[:] if abs(p[1]-y) < .3 and abs(p[2]-z) < .5), key=lambda p: p[0], default=None)
    # the girders over it, back to the casing, and the pipes standing up their outer edge
    for z in (za, *[(a+b)/2 for a, b in zip(cz, cz[1:])], zb):
        g = under(yt+2.6, z) or (X(ut-.4), yt+2.6, z); x0 = PL(z, yt)[0]; bk = under(yt-.4, z); xb = bk[0]+.25 if bk else X(-3.4); q = [(xb, S2+.02), (PL(z, S2)[0], S2+.02), (x0, yt), (g[0]+.05, yt+2.6), (g[0]+.3, yt+2.6)]; H = [[(lerp(xb, x0, .52)+r*math.cos(a), y+r*math.sin(a)) for a in [2*pi*i/12 for i in range(12)]] for y, r in ((S2+.95, .3), (S2+2.0, .3), (S2+3.0, .24))]; A.front(q, .07, z, H, mat='grey')
    for a, b in zip([za]+[0]*0, [zb]): 
        for y in (yt+.65, yt+1.5): gz = [(under(y+.0, z) or (X(ut), y, z)) for z in (za+.2, (za+zb)/2, zb-.2)]; x = lerp(PL(11, yt)[0], X(ut-.5), (y-yt)/2.6)-.02; A.beam((x, y, za), (x, y, zb), .12, .42, 'grey')
    for z in cz:
        hi = under(FD+13.6, z); x0, y_, _ = PL(z, S2+.05); e = (hi[0]-.05, FD+13.6, z) if hi else (X(ut-1.4), FD+13.6, z); p = [(x0-.2, S2-.3, z), (x0-.22, S2+.1, z), (PL(z, yt)[0]-.2, yt, z), (lerp(PL(z, yt)[0], e[0], .55)-.24, lerp(yt, e[1], .5), z), e]; steam(A, p, .12, .3, 1.3, sec=9)
    for z, r in ((za-.45, .09), (zb+.4, .09)): steam(A, [(X(-lean(z, S2)+.25), S2, z), (X(-lean(z, S2)+.1), S2+2.6, z), (X(ut-.1), S2+4.2, z)], r, .3, 1.2, sec=8)


# ---- outboard of it: the great lamp's stage, the rail along her deck's edge -----------------------------------------------------------------------------------------
def outboard(out):
    from taiho42 import SPL, LAMPS, E, U
    A = P('Island_Stages'); A.crease = 36; out.append(A); x, z = SPL; v = FD-.3; R = 2.0; cup(A, -1, -x, v, z, R, 2.0, 17.2, r0=.9, n=44); A.ring(R, .05, x, v-.02, z, 'y', 44, 6, 'grey'); [A.push(T(x, v, z) @ RY(2*pi*i/16)) and (A.side([(.98, -1.88), (R-.04, -.36), (R-.04, -.28), (1.02, -1.5)], .03, 0, mat='grey'), A.pop()) for i in range(16)]
    A.lathe([(0, -2.5), (.55, -2.44), (.92, -2.0)], x, v, z, 'y', 40, 'grey'); lines_on(A, [(x+(R-.07)*math.cos(t), z+(R-.07)*math.sin(t)) for t in [lerp(.85, 2*pi-.85, i/20) for i in range(21)]][::-1], v, h=.98, every=.7); LAMPS.append((x, v+.02, z, -1)); A.prism(o_([(-1.6, z-1.2), (-1.6, z+1.2), (-3.9, z+1.2), (-3.9, z-1.2)]), v-.02, v+.0, 'grey') if False else None
    for a, b in ((ISLA[0], z-2.2), (z+2.2, 24.6)): lines_on(A, [(-E(-1, q)+.12, q) for q in run_(a, b, 2.0)][::-1], FD, h=.98, every=1.5)
    raftz = (6.0, 9.6, 20.2)
    for q in raftz: A.push(T(-E(-1, q)+.55, FD+.02, q)); raft_flat(A, 0, .1, 0, 1.1, 2.0, .15); raft_flat(A, 0, .36, 0, 1.0, 1.9, .14); A.pop()
    [mushroom(A, X(-3.7) if False else -E(-1, q)+1.0, FD, q, .24, .8) for q in (2.4, 12.4, 23.2)]
ISLA = (-3.4, 38.0)


island_parts = [lower_house, upper_house, lookout, compass_bridge, deckhouse, air_lookout, mast, funnel, outboard]
