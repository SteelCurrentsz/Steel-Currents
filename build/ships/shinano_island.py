"""Steel Currents: Naval Battles. The Shinano's island, funnel and mast, drawn tier by tier to
SHINANO-SPEC.md: where each thing stands is off Shizuo Fukui's side view of her, how such things were
made is off the photographs of the Junyo's island of October 1945, whose funnel leans the same way.
Metres: x to port, z ahead of her middle, y over her waterline; `u` here is off the island's own middle
line, inboard plus."""
from ijn import *
from decks import *
from fine import *
from bearn import run_
from usn_cruiser import raft_flat
import fine as fn

FD = 14.8; XI = -22.2; BR = FD+.034; S1, S2, S3, S4 = BR+2.62, BR+5.05, BR+7.2, BR+9.68; YR = S4-.35       # its deck; its tiers; the roof abaft the bridge
W_ = 3.2; ZA, ZF = -15.2, 13.3; WELL = (-15.2, -11.0); WD = 1.6                                      # the main house, the open stair well cut in its after corner inboard
LEAN = math.radians(26); ZC, HL, HW = -6.2, 6.45, 2.75; CL, SL = math.cos(LEAN), math.sin(LEAN)
F0_ = (22.35, YR-.9)                                                                                    # where the middle line of the funnel starts, out from hers and up
AT = lambda t: (F0_[0]+SL*t, F0_[1]+CL*t)
TL = (21.0+FD-F0_[1])/CL                                                                               # how long it is, foot to lip
o_ = lambda pts: [(XI+u, z) for u, z in pts]


def nose(w, za, zf, c, b, n=8):
    """An outline of the island's rounded forward: port side aft, forward, across, down its starboard side; u, z."""
    h = [(w, za), (w, zf-c)]+[(b+(w-b)*math.cos(t), zf-c+c*math.sin(t)) for t in [pi/2*i/n for i in range(1, n+1)]]; return h+[(-u, z) for u, z in h[::-1]]


def swell(z, h):
    """How far the casing's outboard wall stands out over the island's own, `h` over its deck."""
    s = lambda t: (lambda q: q*q*(3-2*q))(max(0, min(1, t))); return 1.5*s((h-3.3)/4.9)*s((z+13.9)/2.9)*s((1.5-z)/2.9)


# ---- its walls ------------------------------------------------------------------------------------------------------------------------
def island(out):
    B = P('Island'); B.crease = 38; out.append(B); w = W_; wa, wf = WELL; X = lambda u: XI+u
    # tier A: two lobbies sunk in its inboard wall
    LOB = ((-8.9, -7.1), (5.6, 7.4)); n0 = nose(w, ZA, ZF, 1.9, 1.6)
    a = [(w-WD, ZA), (w-WD, wf), (w, wf)]+[q for z0, z1 in LOB for q in ((w, z0), (w-.7, z0), (w-.7, z1), (w, z1))]+n0[1:]; B.prism(o_(a), BR, S1, 'grey', bottom=False, top=False)
    for z0, z1 in LOB:                                                              # their deckheads, doors, lamps, sills
        B.prism(o_([(w, z0), (w-.7, z0), (w-.7, z1), (w, z1)]), S1-.3, S1-.02, 'grey'); [B.door(X(w-.7), BR+.14, lerp(z0, z1, k), 'x+', .7, 1.66) for k in ((.5,) if z1-z0 < 1.6 else (.29, .72))]; B.cube(.1, .1, z1-z0, X(w-.05), BR+.05, (z0+z1)/2, 'grey'); lamp_(B, X(w-.68), BR+2.05, (z0+z1)/2, pi/2)
    # tier B: its inboard wall a hand's breadth in from the one below, the ledge between sloped
    WB = w-.16; b_ = [(w-WD, ZA), (w-WD, wf), (WB, wf)]+nose(WB, ZA, ZF-.16, 1.85, 1.5)[1:-1]+[(-w, ZF-1.95), (-w, ZA)]; B.prism(o_(b_), S1, S2, 'grey', bottom=False, top=False)
    grid(B, [[(XI+w+.03, S1-.06, z) for z in (wf, 11.4)], [(XI+w+.03, S1+.0, z) for z in (wf, 11.4)], [(XI+WB, S1+.14, z) for z in (wf, 11.4)]], flip=True); B.tube([(XI+w+.03, S1-.04, wf), (XI+w+.03, S1-.04, 11.4)], .035, 6, 'grey')
    for y_, k, g_ in ((S1, w+.02, ZF+.02), (S2, WB+.035, ZF-.125)): B.prism(o_([(w-WD+.02, ZA+.03), (w-WD+.02, wf-.02), (k, wf-.02)]+nose(k, ZA+.03, g_, 1.9, 1.6)[1:]), y_-.05, y_+.01, 'grey')
    # tier C: a lookout gallery sunk along its inboard side, abaft the bridge
    G0, G1 = -10.2, -.6; gd = .95; c_ = [(w-WD, ZA), (w-WD, wf), (WB, wf), (WB, G0), (WB-gd, G0), (WB-gd, G1), (WB, G1)]+nose(WB, ZA, ZF-.16, 1.85, 1.5)[1:-1]+[(-w, ZF-1.95), (-w, ZA)]; B.prism(o_(c_), S2, S3, 'grey', bottom=False, top=False)
    B.prism(o_([(WB+.42, G0), (WB-gd, G0), (WB-gd, G1), (WB+.42, G1)]), S2-.1, S2, 'grey'); B.prism(o_([(WB+.42, G0+.05), (WB-gd, G0+.05), (WB-gd, G1-.05), (WB+.42, G1-.05)]), S2, S2+.004, 'deck', bottom=False)
    for z in run_(G0+.12, G1-.12, 1.58): B.beam((X(WB+.0), S2, z), (X(WB+.0), S3-.1, z), .09, .09, 'grey'); knee(B, (X(WB), z), (X(WB+.4), z), S2-.1, .75, .04, False, .07); [B.beam((X(WB), S3-.55, z), (X(WB), S3-.14, z+q*.36), .05, .05, 'grey') for q in (-1, 1) if G0+.3 < z+q*.3 < G1-.3]
    screen(B, o_([(WB+.42, G0), (WB+.42, G1)]), S2-.1, S2+1.05, .8, deflect=True); [B.wall(o_(q), S2-.1, S2+1.05, .03) for q in ([(WB, G0), (WB+.42, G0)], [(WB+.42, G1), (WB, G1)])]
    B.tube([(XI+u, S2-.06, z) for u, z in ((WB, G0), (WB+.43, G0), (WB+.43, G1), (WB, G1))], .05, 6, 'grey')
    for i, z in enumerate((-9.3, -7.2, -5.1, -3.0, -1.4)): big_glasses(B, X(WB-.18), S2, z, pi/2+(.3, -.15, .1, -.25, .2)[i], .1+.05*i)
    for z in (-8.3, -2.2): B.door(X(WB-gd), S2+.12, z, 'x+', .7, 1.62)
    [B.port(X(WB-gd), S2+1.35, z, 'x+', .17) for z in (-6.7, -5.5, -4.3)]; B.locker(X(WB-gd+.24), S2, -6.1, 1.3, .5, .4, pi/2, 'grey'); [voicepipes(B, X(WB+.25), S2, z, pi/2, 2, 1.0) for z in (-8.2, -4.0)]
    # tier D: the house abaft the bridge, its roof
    d_ = [(w-WD, ZA), (w-WD, wf), (w-.05, wf), (w-.05, 1.02), (-w, 1.02), (-w, ZA)]; B.prism(o_(d_), S3, YR, 'grey', bottom=False, top=False); B.prism(o_([(WB+.0, G0-.8), (w-.03, G0-.8), (w-.03, 1.0), (WB+.0, 1.0)]), S3-.12, S3+.02, 'grey')
    r_ = [(w-WD-.02, ZA-.1), (w-WD-.02, wf-1.3), (w+.12, wf-1.3), (w+.12, .9), (-w-.12, .9), (-w-.12, ZA-.1)]; B.prism(o_(r_), YR-.09, YR-.002, 'grey', top=False); B.prism(o_(r_), YR-.002, YR, 'deck', bottom=False); B.tube([(x, YR-.05, z) for x, z in o_(r_)], .055, 6, 'grey', closed=True)
    skin_wall(B); casing(B); well(B); foot(B); inboard(B); ends(B, out); outboard(B)


def skin_wall(B):
    """What ties the tiers together: rows of plates and rivets, laps between, along both sides."""
    IN = Line(o_([(W_, WELL[1]), (W_, 11.4)])); no = lambda t, y: any(a-.12 < IN.at(t)[1] < b+.12 for a, b in ((-8.9, -7.1), (5.6, 7.4))) or y < BR+1.0
    seams(B, IN, BR+1.0, S1-.12, 1.45, skip=no); IB = Line(o_([(W_-.16, WELL[1]), (W_-.16, 11.2)])); seams(B, IB, S1+.16, S2-.12, 1.3, laps=(S1+1.32,), skip=lambda t, y: any(a-.1 < IB.at(t)[1] < b+.1 for a, b in TALL))
    ID = Line(o_([(W_-.05, WELL[1]), (W_-.05, .95)])); seams(B, ID, S3+.05, YR-.12, 1.2, laps=(S3+1.05,))
    AF = Line(o_([(-W_, ZA), (W_-WD, ZA)])); [seams(B, AF, a, b, 1.2) for a, b in ((BR+4.0, S2-.05), (S2+.05, S3-.05), (S3+.05, YR-.1))]


TALL = ((-9.95, -9.45), (-9.05, -8.55), (-7.6, -6.45), (-5.5, -4.35))                            # the operations rooms' tall windows
def inboard(B):
    """Its face to the flight deck: the walk along the second tier on its knees, the tall windows, louvres, hose and cable runs, reels, lockers, floats."""
    X = lambda u: XI+u; w = W_; WB = w-.16
    for a, b in TALL:
        m, wd = (a+b)/2, b-a
        with B.at(T(X(WB), S1+.62, m) @ RY(pi/2)):
            B.cube(wd, 1.4, .02, 0, .7, .0, 'glass'); [B.cube(.06, 1.52, .11, q*(wd/2+.0), .7, .02, 'grey') for q in (-1, 1)]; [B.cube(wd+.1, .06, .11, 0, y, .02, 'grey') for y in (-.03, 1.43)]; B.cube(wd+.16, .03, .2, 0, 1.5, .08, 'grey'); B.cube(wd+.1, .03, .14, 0, -.07, .06, 'grey')
            if wd > .8: B.cube(.07, 1.4, .1, 0, .7, .02, 'grey')
            [B.cube(wd, .03, .05, 0, y, .02, 'grey') for y in (.47, .94)]
    # the walk
    y = S1; z0, z1 = -3.6, 11.0; o = o_([(w-.02, z0), (w+.78, z0), (w+.78, z1), (w-.02, z1)]); B.prism(o, y-.07, y-.002, 'grey', top=False); B.prism(o, y-.002, y, 'deck', bottom=False); B.tube([(x, y-.04, z) for x, z in o], .035, 5, 'grey'); lines_on(B, [(X(w+.72), z0+.05), (X(w+.72), 1.0)], y, h=1.0, every=1.2); lines_on(B, [(X(w+.72), 2.0), (X(w+.72), z1-.05), (X(w+.05), z1-.05)], y, h=1.0, every=1.2)
    [knee(B, (X(w), z), (X(w+.74), z), y-.07, .7, .04, True, .07) for z in (-3.4, -1.9, -.4, 1.1, 2.6, 4.1, 8.4, 9.7, 10.8)]; [B.box(.12, .1, .3, X(w+.5), y-.13, z, .02, 'grey') for z in (-2.6, 3.4, 9.0)]
    B.stairs((X(w+.42), BR+.02, 4.0), (X(w+.42), y-.02, 1.95), .56)
    for z in (-2.4, 3.6, 8.6): B.door(X(WB), S1+.12, z, 'x+', .7, 1.66)
    [B.port(X(WB), S1+1.45, z, 'x+', .17) for z in (-.9, .4, 5.2, 6.4, 10.2)]; [B.port(X(WB), S2+1.3, z, 'x+', .17) for z in (1.3, 2.6, 5.6, 7.0, 8.4, 9.7)]; B.door(X(WB), S2+.12, 4.1, 'x+', .66, 1.55); B.port(X(w), BR+1.65, -10.2, 'x+', .17); [B.port(X(w), BR+1.65, z, 'x+', .17) for z in (-5.2, -1.6, .2, 9.6)]
    # louvres of its fan rooms
    for y_, z, a, b in ((BR+1.65, -3.4, 1.5, 1.0), (S3+1.25, -9.2, 1.7, 1.2), (S3+1.25, -6.8, 1.7, 1.2), (S3+1.25, -3.6, 1.3, 1.2)): B.push(T(X(w if y_ < S1 else w-.05), y_, z) @ RY(pi/2)); louvre(B, a, b); B.pop()
    B.door(X(w-.05), S3+.1, -1.3, 'x+', .7, 1.62); B.port(X(w-.05), S3+1.3, .3, 'x+', .16)
    # pipes and cable runs up it, bent round what stands in their way
    for z, r in ((-10.55, .085), (-10.3, .05)): steam(B, [(X(w+.1), BR+.95, z), (X(w+.1), S1-.3, z), (X(w+.06), S1+.35, z), (X(w-.02), S2-.3, z), (X(w+.1), S2+.2, z), (X(w+.08), YR+.5, z)], r, .2, 1.3, sec=8)
    steam(B, [(X(w+.09), BR+.95, 5.15), (X(w+.09), S1-.35, 5.15), (X(w+.0), S1-.2, 5.15)], .05, .12, 1.0, sec=7); steam(B, [(X(w+.1), BR+.9, 11.0), (X(w+.1), S1+.3, 11.15), (X(w-.05), S1+.6, 11.2), (X(w-.05), S3-.3, 11.2)], .07, .2, 1.4, sec=8)
    for k in range(4): B.tube([(X(WB+.03), S1+.35+.05*k, z) for z in (-4.0, 11.0)], .018, 4, 'dark')
    [B.cube(.05, .28, .06, X(WB+.02), S1+.42, z, 'grey') for z in run_(-3.8, 10.8, 1.2)]
    for z, y_ in ((-5.9, BR+1.25), (2.6, BR+1.2), (9.0, BR+1.2), (-3.3, S1+1.5), (1.3, S1+1.5), (7.5, S1+1.45), (-.1, S3+1.4)): jbox(B, X(w if y_ < S1 else WB if y_ < S3 else w-.05)+.0, y_, z, pi/2, .32, .42, .5)
    hosereel(B, X(WB+.3), S1, -1.5, pi/2, .28, .42); B.locker(X(WB+.26), S1, 9.6, 1.1, .7, .4, pi/2, 'grey')
    for z in (-6.9, -4.9): pass
    for z, y_ in ((-12.9, S3+1.0),): pass
    for z in (-6.9, -1.9): B.push(T(X(w+.0), YR+.62, z) @ RY(pi/2)); B.push(RX(pi/2-.12)); raft_flat(B, 0, .15, 0, 2.2, 1.1, .16); raft_flat(B, 0, .42, 0, 2.0, .95, .15); B.pop(); [B.beam((e, -.62, -.1), (e, -.62, .62), .06, .08, 'grey') for e in (-.7, .7)]; [B.beam((e, -.62, .6), (e, -.3, .62), .05, .05, 'grey') for e in (-.7, .7)]; B.pop()


def foot(B):
    """The sloped splinter skirt along its foot to the flight deck, and the hooded inlets of its fans in it."""
    IN = Line(o_([(W_, WELL[1]), (W_, 11.4)])); t = lambda z: z-WELL[1]
    for a, b in ((-10.0, -9.0), (-7.0, 1.35), (3.0+1.1, 5.5), (7.5, 11.3)): skirt(B, IN, t(a), t(b), BR, .95, .38)
    for z in (-6.45, -4.45, -3.35, -2.25, -1.15, -.05, 1.0-.2, 7.95, 9.9, 10.75): B.push(T(XI+W_+.2, BR+.08, z) @ RY(pi/2)); inlet(B, .52, .5, .34); B.pop()


def well(B):
    """The open stair well in its after corner: landings by turns at either end, a flight between each two, a rail to every edge, the post at its corner."""
    u0, u1 = W_-WD, W_; za, zf = WELL; X = lambda u: XI+u; um = (u0+u1)/2; lv = [BR, S1, S2, S3, YR]
    B.wall(o_([(u0, za), (u0, zf)]), S1, YR, .02) if False else None
    for i, y in enumerate(lv[1:]):
        a, b = (zf-1.3, zf) if i % 2 == 0 else (za, za+1.3); q = o_([(u1, a), (u0, a), (u0, b), (u1, b)]); B.prism(q, y-.08, y-.002, 'grey', top=False); B.prism(q, y-.002, y, 'deck', bottom=False); B.tube([(x, y-.04, z) for x, z in q], .035, 5, 'grey', closed=True)
        [B.beam((X(u0+.05), y-.14, z), (X(u1-.03), y-.14, z), .05, .12, 'grey') for z in (a+.08, b-.08)]
        c, d = (b, a) if i % 2 == 0 else (a, b)                                          # c its end against the house, d the end the flights come to
        side_ = [(X(u1-.05), c), (X(u1-.05), d)]; lines_on(B, side_, y, h=1.0, every=1.2)
        e = u0+.42 if i % 2 else u1-.42; lines_on(B, [(X(u0+.8), d), (X(u0+.8), d)], y, h=1.0) if False else None
        f0 = lv[i]; zs, ze = (za+.75, zf-1.32) if i % 2 == 0 else (zf-1.35, za+1.32)
        B.stairs((X(e), f0+.02, zs), (X(e), y-.0, ze), .58)
    for z in (za+.06,): B.beam((X(u1-.06), BR, z), (X(u1-.06), YR+.02, z), .13, .13, 'grey'); B.box(.34, .06, .34, X(u1-.06), BR+.03, z, .01, 'grey')
    B.beam((X(u1-.06), YR-.12, za+.06), (X(u1-.06), YR-.12, zf-1.3), .12, .16, 'grey'); B.beam((X(u0), YR-.12, za+.06), (X(u1-.06), YR-.12, za+.06), .12, .16, 'grey')
    for y, z, S in ((S1, zf-.7, 'x+'), (S2, za+.7, 'x+'), (S3, zf-.7, 'x+')): B.door(X(u0), y+.12, z, S, .68, 1.62); lamp_(B, X(u0+.02), y+1.95, z+.55, pi/2)
    B.door(X(u0), BR+.14, zf-.9, 'x+', .7, 1.66); B.port(X(u0), S1+1.4, za+1.0, 'x+', .16); B.port(X(u0), S3+1.3, za+1.0, 'x+', .16); [B.tube([(X(u0+.07+.09*k), BR+.1, zf-.06), (X(u0+.07+.09*k), YR-.1, zf-.06)], .03, 6, 'grey' if k else 'dark') for k in range(3)]
    extinguisher(B, X(u0+.02), S1+.9, zf-1.2, pi/2); extinguisher(B, X(u0+.02), S3+.9, zf-1.2, pi/2)


# ---- the casing outboard, where the uptakes come up, and what the funnel lies on -------------------------------------------------------------------------
def casing(B):
    z = run_(-14.0, 1.6, .52); H = run_(3.2, YR-BR, .4); U = lambda z_, h: XI-W_-swell(z_, h)
    grid(B, [[(U(q, h)-.014, BR+h, q) for q in z] for h in H], 'grey', flip=True)
    top = [(U(q, YR-BR)-.05, q) for q in z]; n = len(top); V = [(x, YR+.002, q) for x, q in top]+[(XI-W_+.2, YR+.002, q) for _, q in top]; B.add(V, [(i, i+1, n+i+1, n+i)[::-1] for i in range(n-1)], 'deck'); V = [(x, YR-.1, q) for x, _, q in V]; B.add(V, [(i, i+1, n+i+1, n+i) for i in range(n-1)], 'grey')
    B.tube([(x, YR-.05, q) for x, q in top], .07, 7, 'grey')
    for h in (4.6, 6.05, 7.5): B.tube([(U(q, h)-.022, BR+h, q) for q in z], .014, 4, 'grey')                               # its strakes' laps and butts
    for q in run_(-12.6, .4, 1.3): B.tube([(U(q, h)-.022, BR+h, q) for h in H], .013, 4, 'grey')
    # three dark arches under its lip that let the air in round the uptakes
    for m in (-9.0, -6.2, -3.4):
        w = .82; o = [(m-w, 7.35), (m+w, 7.35), (m+w, 8.3)]+[(m+w*math.cos(t), 8.3+.62*math.sin(t)) for t in [pi*k/8 for k in range(1, 8)]]+[(m-w, 8.3)]; pt = lambda q, h, d=.03: (U(q, h)-d, BR+h, q)
        hw_ = lambda h: w*math.sqrt(max(0, 1-(max(0, h-8.3)/.62)**2)); grid(B, [[pt(m+hw_(h)*k, h) for k in (-1, -.6, -.2, .2, .6, 1)] for h in (7.35, 7.6, 7.85, 8.1, 8.3, 8.45, 8.6, 8.72, 8.82, 8.89, 8.919)], 'black', flip=True)
        B.tube([pt(*q, .05) for q in o], .075, 7, 'grey', closed=True); [B.tube([pt(m+e, h, .05) for h in run_(7.35, 8.86 if abs(e) < .1 else 8.7, .5)], .028, 5, 'grey') for e in (-.41, 0, .41)]; B.tube([pt(q, 7.9, .05) for q in (m-w, m, m+w)], .024, 5, 'grey')
        B.box(.22, .06, 2*w+.3, U(m, 7.25)-.09, BR+7.22, m, .01, 'grey')


def outboard(B):
    """Its face to the sea: doors to the gun platforms, scuttles, rungs, trunks and lamps clear of the casing's swell."""
    x = XI-W_; X = 'x-'
    for y, z in ((BR+.14, -12.4), (BR+.14, -2.0), (BR+.14, 8.0), (S1+.12, 7.2), (S2+.12, 3.6)): B.door(x, y, z, X, .72, 1.66)
    OB = Line(o_([(-W_, 11.3), (-W_, ZA)])); seams(B, OB, BR+.12, S1-.05, 1.5); seams(B, Line(o_([(-W_, 11.3), (-W_, 1.7)])), S1+.05, S2-.05, 1.35); seams(B, Line(o_([(-W_, 11.3), (-W_, 2.2)])), S2+.05, S3-.2, 1.35)
    for y, zz in ((BR+1.6, (-10.9, -9.6, -8.3, -5.6, -4.3, .2, 1.5, 4.4, 5.7, 10.3)), (S1+1.4, (2.6, 4.0, 5.4, 9.4, 10.6)), (S2+1.3, (5.2, 6.5, 7.8, 9.1, 10.4))): [B.port(x, y, z, X, .17) for z in zz]
    for y, z, a, b in ((BR+1.5, -7.0, 1.3, .9), (BR+1.5, 3.0, 1.1, .9), (S1+1.3, 8.4-.0, .8, .8)): B.push(T(x, y, z) @ RY(-pi/2)); louvre(B, a, b); B.pop()
    for z in (-14.6, 1.95): steam(B, [(x-.1, BR+.1, z), (x-.1, S3-.4, z), (x-.1, YR+.35, z)], .07, .2, 1.4, sec=8)
    for y, z in ((S1, 7.2), (S2, 3.6)):
        o = o_([(-W_, z+.8), (-W_-.85, z+.8), (-W_-.85, z-.8), (-W_, z-.8)]); B.prism(o[::-1], y-.07, y, 'dark'); lines_on(B, [(a+.05 if i in (1, 2) else a, b) for i, (a, b) in enumerate(o)], y, h=.95, every=.8); [knee(B, (x, z+e), (x-.8, z+e), y-.07, .75, .04, False, .07) for e in (-.7, .7)]
    B.stairs((x-.45, S1+.02, 6.3), (x-.45, S2-.0, 4.45), .54)
    with B.at(T(x, 0, 11.0) @ RY(-pi/2)): [B.tube([(-.2, y, 0), (-.2, y, .14), (.2, y, .14), (.2, y, 0)], .014, 4, 'rail') for y in run_(BR+.4, S3-.6, .33)]
    for z, y in ((9.2, BR+1.2), (-3.2, BR+1.3), (6.3, S1+1.5), (2.5, S2+1.3)): jbox(B, x, y, z, -pi/2, .3, .4, .5)
    [lamp_(B, x, BR+1.95, z, -pi/2) for z in (-11.7, -1.2, 8.8)]; hosereel(B, x-.34, BR, -.3, -pi/2, .28, .42); [B.locker(x-.26, BR, z, 1.1, .7, .42, -pi/2, 'grey') for z in (6.4, -9.9)]


# ---- the blocks before and abaft it, the cupolas on them ---------------------------------------------------------------------------------------------------------
def ends(B, out):
    # before it, in two steps, both round-nosed: its roof is a lookout deck
    y1, y2 = S1+.15, BR+6.3; a, b = nose(2.78, ZF-.6, 17.7, 2.0, 1.15), nose(2.42, ZF-.6, 17.15, 1.8, 1.0); A_, Bn = Line(o_(a)), Line(o_(b)); B.prism(o_(a), BR, y1, 'grey', bottom=False, top=False); B.prism(o_(a), y1-.07, y1, 'deck', bottom=False); B.tube([(x, y1-.03, z) for x, z in o_(a)], .05, 6, 'grey'); B.prism(o_(b), y1, y2, 'grey', bottom=False, top=False)
    seams(B, A_, BR+.95, y1-.08, 1.15); seams(B, Bn, y1+.05, y2-.4, 1.05, laps=(y1+1.8,)); lines_on(B, [q for q in outset(o_(a), -.05) if q[1] > ZF+.1], y1, h=.92, every=1.1)
    m = A_.L/2; skirt(B, A_, m-3.4, m+3.4, BR, .85, .32, 1.0); [put(B, A_.frame(m+q, BR+.07, .16), inlet, .46, .44, .3) for q in (-2.3, 2.3)]
    for s, S in ((1, 'x+'), (-1, 'x-')): B.door(XI+s*2.78, BR+.14, 14.1, S, .72, 1.66); B.port(XI+s*2.78, BR+1.6, 15.2, S, .17); B.door(XI+s*2.42, y1+.12, 14.0, S, .68, 1.6); [B.port(XI+s*2.42, v, 15.0, S, .16) for v in (y1+1.4, y2-1.0)]
    for q in (-1.35, 0, 1.35): B.push(Bn.frame(Bn.L/2+q, y1+1.45, .0)); B.port(0, 0, 0, 'z+', .17); B.pop(); B.push(Bn.frame(Bn.L/2+q, y2-.95, .0)); B.port(0, 0, 0, 'z+', .17); B.pop()
    steam(B, [(XI+2.62, BR+.1, 13.5), (XI+2.62, y1+.2, 13.5), (XI+2.5, y1+.5, 13.5), (XI+2.5, y2-.3, 13.5)], .06, .15, 1.2, sec=8); B.push(Bn.frame(Bn.L/2-2.6, 0)); [B.tube([(-.2, y, 0), (-.2, y, .14), (.2, y, .14), (.2, y, 0)], .014, 4, 'rail') for y in run_(y1+.35, y2+.75, .33)]; B.pop()
    f = nose(3.05, ZF+.02, 17.85, 2.15, 1.35); fo = o_(f); g = [q for q in fo if q[1] > ZF-.0]; B.prism(fo, y2-.1, y2-.002, 'grey', top=False); B.prism(fo, y2-.002, y2, 'deck', bottom=False); screen(B, g, y2-.1, y2+1.1, .62, deflect=True); L = Line(fo)
    for i in range(13): t = lerp(.3, L.L-.3, i/12); x, z = L.at(t); W = L.yaw(t); d = .62 if abs(x-XI) < 2.9 else .55; knee(B, (x-math.sin(W)*d, z-math.cos(W)*d), (x-math.sin(W)*.03, z-math.cos(W)*.03), y2-.1, .62, .035, False, .07)
    tread(B, o_(nose(2.7, ZF+.3, 17.5, 1.9, 1.1)), y2, .5); rf15(B, XI, y2, 16.7, 0, 2.0); [big_glasses(B, XI+s*q, y2, z, s*a, .15) for s in (-1, 1) for q, z, a in ((2.45, 15.2, 1.15), (1.65, 16.75, .5))]; [voicepipes(B, XI+s*.85, y2, 17.35, 0, 2, 1.0) for s in (-1, 1)]; pelorus(B, XI, y2, 15.6); B.locker(XI-1.6, y2, 13.75, 1.2, .55, .4, 0, 'grey')
    # abaft it: the low house with the louvred wall of its fan room, a direction finder and lamps on its roof
    q = [(2.7, -17.7), (2.7, ZA+.1), (-2.7, ZA+.1), (-2.7, -17.7)]; y = BR+3.9; Q = o_(q); B.prism(Q, BR, y, 'grey', bottom=False, top=False); k = o_([(2.98, -17.98), (2.98, ZA-.02), (-2.98, ZA-.02), (-2.98, -17.98)]); B.prism(k, y-.1, y-.002, 'grey', top=False); B.prism(k, y-.002, y, 'deck', bottom=False); r = [k[2], k[3], k[0], k[1]]; r = [(k[0][0], ZA-.05), k[0], k[3], (k[2][0], ZA-.05)][::-1]
    screen(B, [k[2], k[3], k[0], k[1]], y-.1, y+1.0, .7); [put(B, T(XI+s*2.7, BR+1.35, -16.45) @ RY(s*pi/2), louvre, 1.9, 1.95) for s in (1, -1)]
    B.push(T(XI, BR, -17.7) @ RY(pi)); B.door(-1.3, .14, 0, 'z+', .72, 1.66); B.port(.2, 1.62, 0, 'z+', .17); B.push(T(1.5, 1.4, 0)); louvre(B, 1.3, 1.4); B.pop(); [B.port(e, 3.15, 0, 'z+', .16) for e in (-1.6, -.4, .9, 2.0)]; B.cube(5.3, .05, .04, 0, 2.62, .01, 'grey'); B.pop()
    for s in (-1, 1): lamp60(B, XI+s*1.75, y, -16.9, s*pi*.72); [knee(B, (XI+s*2.7, z), (XI+s*2.95, z), y-.1, .35, .035, False, .05) for z in (-17.4, -16.5, -15.6)]
    loop2(B, XI, y, -16.4, .46, 2.1); B.locker(XI+.9, y, -15.55, 1.1, .8, .42, pi, 'grey')
    with B.at(T(XI, 0, ZA) @ RY(pi)): B.door(1.4, S2+.12, 0, 'z+', .68, 1.6); [B.port(e, S1+1.75, 0, 'z+', .16) for e in (-.9, 2.2)]; [B.port(e, S3+1.3, 0, 'z+', .16) for e in (.4, 1.6, 2.6)]; B.push(T(-.4, S2+1.2, 0)); louvre(B, 1.5, 1.1); B.pop(); cage(B, T(2.7, 0, 0), y+.1, YR+.95, .4, .16, False)
    # the two cupolas on their trunks, the big lamp before the fore one, the loop abaft
    cupola(B, XI, BR+2.35, 21.0, 0, True, 2.35, 3); cupola(B, XI, BR+1.75, -20.6, pi, True, 1.75, 4); B.push(T(XI, BR, 21.0) @ RY(-pi/2)); B.door(0, .12, 1.28, 'z+', .58, 1.45); B.pop(); radar21(B, XI, BR+4.35, -20.75, 3.6, 1.9, pi); lamp110(B, XI-.3, BR, 24.35, .2, .06); loop2(B, XI+2.6, BR, 23.6, .42, 1.6); loop2(B, XI-2.7, BR, -22.9, .4, 1.4)
    [B.rungs(XI+1.36*math.sin(a), BR+.3, BR+2.2, 21.0+1.36*math.cos(a), 'x+', .36, .3, .1) for a in (pi/2,)]


def loop2(p, x, y, z, r, h):
    """A direction finder: two hoops crossed on a post, their insulator, three stays to its foot."""
    p.lathe([(.18, 0), (.18, .06), (.06, .12), (.045, h), (.09, h+.02), (.09, h+.2), (0, h+.22)], x, y, z, 'y', 12, 'grey'); p.lathe([(.12, h+.04), (.12, h+.16)], x, y, z, 'y', 12, 'dark')
    for a in (0, pi/2): p.push(T(x, y+h+.2+r, z) @ RY(a+.4)); p.tube([(r*math.sin(t), r*math.cos(t), 0) for t in [2*pi*i/26 for i in range(26)]], .034, 7, 'grey', closed=True); p.pop()
    p.lathe([(.05, 0), (.05, .1), (0, .12)], x, y+h+.17+2*r, z, 'y', 10, 'grey'); [p.rod((x+.62*math.sin(a), y, z+.62*math.cos(a)), (x, y+h*.8, z), .018, 5, 'grey') for a in (0, 2.1, 4.2)]


# ---- the compass bridge, and the open deck on its roof ------------------------------------------------------------------------------------------------------------------
def compass_bridge(out):
    B = P('Compass_Bridge'); B.crease = 38; out.append(B); w = 3.95; zb, zf = 1.0, 14.35; X = lambda u: XI+u; o = o_(nose(w, zb, zf, 2.35, 1.9)); L = Line(o)
    y0, y1 = S3+1.12, S3+2.12; B.prism(outset(o, -.04, True), S3-.11, S3, 'grey'); B.wall(o, S3-.12, y0, .05); B.wall(o, y1, S4-.1, .05); B.wall(outset(o, -.12), y0-.02, y1+.02, .02, 'dark')
    B.tube([(x, S3-.1, z) for x, z in outset(o, .02)], .05, 6, 'grey'); B.tube([(x, y0-.03, z) for x, z in outset(o, .02)], .035, 5, 'grey'); B.tube([(x, y1+.05, z) for x, z in outset(o, .02)], .035, 5, 'grey'); seams(B, L, S3-.06, y0-.06, 1.12, laps=(S3+.5,))
    # windows all round it inboard and forward; outboard in three long groups with plate between
    f = lambda z_, s: L.where(lambda x, z: (x < XI) == (s < 0) and (z >= z_ if s > 0 else z <= z_)); tA = 0.0; tB = f(11.6, -1); framed(B, L, y0, y1-y0, .82, tA+.1, tB-.1)
    for a, b in ((11.4, 8.35), (7.9, 4.6), (4.15, 1.2)): framed(B, L, y0, y1-y0, .8, f(a, -1), f(b, -1))
    for a, b in ((11.6, 11.4), (8.35, 7.9), (4.6, 4.15), (1.2, zb+.02)): put(B, T(X(-w), (y0+y1)/2, (a+b)/2) @ RY(-pi/2), P.box, a-b+.12, y1-y0+.08, .09, 0, 0, 0, .012, 'grey')
    # under it: the slats between its beams, the knees back to the walls, the pierced girder at its lip
    for s in (1, -1):
        zz = run_(1.3, 11.4, 1.26); [knee(B, (X(s*(W_-.17)), z), (X(s*(w-.06)), z), S3-.12, .92, .045, True, .09) for z in zz]
        for a, b in zip(zz, zz[1:]): [B.cube(.03, .09, b-a-.06, X(s*u), S3-.2, (a+b)/2, 'dark') for u in run_(W_-.02, w-.14, .13)]
    for i in range(7): t = lerp(f(12.1, 1), f(12.1, -1), i/6); x, z = L.at(t); W = L.yaw(t); knee(B, (x-math.sin(W)*1.15, z-math.cos(W)*1.15), (x-math.sin(W)*.05, z-math.cos(W)*.05), S3-.12, .85, .045, True, .09)
    B.wall(o_(nose(W_-.45, 12.4, 13.6, 1.4, 1.5)), BR+6.25, S3-.1, .05); [B.port(X(q), BR+6.72, 13.6, 'z+', .13) for q in (-1.1, 0, 1.1)]
    # its after wall, open wings abaft it
    B.wall(o_([(-w, zb), (w, zb)]), S3-.05, S4-.1, .05); B.push(T(XI, S3, zb) @ RY(pi)); [B.door(q*3.52, .12, 0, 'z+', .6, 1.62) for q in (-1, 1)]; B.pop()
    for s in (1, -1):
        q = o_([(s*W_-s*.05, -.75), (s*w, -.75), (s*w, zb), (s*W_-s*.05, zb)]); q = q if s > 0 else q[::-1]; B.prism(q, S3-.12, S3-.002, 'grey', top=False); B.prism(q, S3-.002, S3, 'deck', bottom=False); e = o_([(s*(W_-.05), -.75), (s*w, -.75), (s*w, zb)]); screen(B, e if s > 0 else e[::-1], S3-.12, S3+1.1, .6); knee(B, (X(s*W_), -.4), (X(s*w), -.4), S3-.12, .8, .045, True, .08)
        B.beam((X(s*(w-.02)), S3-.14, zb), (X(s*(w-.02)), S4-.1, zb), .15, .17, 'grey'); B.beam((X(s*(w-.02)), S3-.14, -.74), (X(s*(w-.02)), S3+1.12, -.74), .11, .11, 'grey'); B.tube([(X(s*w), S3-.1, -.75), (X(s*w), S3-.1, zb)], .05, 6, 'grey'); B.tube([(X(s*W_), S3-.1, -.76), (X(s*w), S3-.1, -.76)], .05, 6, 'grey')
        # the lamp platforms, five-sided, with the signal lamp, the glasses, a flare box; her sidelights in their screens
        v = S3-.06; z = 5.2; p = o_([(s*w, z-1.55), (s*(w+.75), z-1.55), (s*(w+1.55), z-.75), (s*(w+1.55), z+.75), (s*(w+.75), z+1.55), (s*w, z+1.55)]); p = p if s > 0 else p[::-1]; B.prism(p, v-.1, v-.002, 'grey', top=False); B.prism(p, v-.002, v, 'deck', bottom=False); screen(B, p, v-.1, v+1.05, .62, deflect=False); tread(B, p, v, .42)
        lamp60(B, X(s*(w+.78)), v, z-.45, s*pi/2); big_glasses(B, X(s*(w+1.05)), v, z+.8, s*pi/2, .1); [knee(B, (X(s*(W_-.17)), z+e), (X(s*(w+1.45)), z+e), v-.1, 1.55, .05, True, .1) for e in (-.72, .72)]; B.beam((X(s*(w+1.0)), v-.18, z-1.5), (X(s*(w+1.0)), v-.18, z+1.5), .08, .14, 'grey')
        zq = 9.6; c = 'red' if s > 0 else 'dark'; B.push(T(X(s*w), S3+.55, zq) @ RY(s*pi/2)); B.box(.95, .06, .42, 0, -.28, .2, .01, 'grey'); B.side([(0, -.26), (.4, -.26), (.4, .3), (0, .42)], .03, s*-.45, mat='grey'); B.cube(.9, .5, .02, 0, 0, .03, 'black'); B.lathe([(.15, 0), (.17, .04), (.17, .2), (.1, .24), (.1, .3), (0, .31)], -s*.12, -.24, .22, 'y', 14, 'grey'); B.lathe([(.14, .05), (.14, .18)], -s*.12, -.24, .24, 'y', 14, c); B.pop()
        # a lookout's cup at each fore corner
        x_, z_ = X(s*3.55), 13.25; v = S3-.5; R = .82; c_ = ring_of(x_, z_, R, n=20); B.prism(c_, v-.08, v, 'grey'); B.lathe([(R, -.08), (.3, -.62), (0, -.64)], x_, v, z_, 'y', 20, 'grey'); g = [(x_+s*R*math.cos(a), z_+R*math.sin(a)) for a in [lerp(-1.25, 2.3, i/16) for i in range(17)]]; screen(B, g if s > 0 else g[::-1], v-.08, v+.98, .5, plates=False); big_glasses(B, x_+s*.12, v, z_+.1, s*.75, .12)
    r = o_(nose(w+.3, zb-.4, zf+.32, 2.5, 2.05)); B.prism(r, S4-.14, S4-.002, 'grey', top=False); B.prism(r, S4-.002, S4, 'deck', bottom=False); B.tube([(x, S4-.07, z) for x, z in r], .06, 6, 'grey', closed=True); [B.beam((x-math.sin(W)*.32, S4-.18, z-math.cos(W)*.32), (x-math.sin(W)*.02, S4-.16, z-math.cos(W)*.02), .05, .1, 'grey') for (x, z), W in [(Line(r).at(t), Line(r).yaw(t)) for t in run_(.4, Line(r).L-.4, 1.1)]]


ZM, DRUM, TOP = 3.7, 20.6+FD, 25.0+FD
def island_top(out):
    B = P('Island_Top'); out.append(B); w = 4.25; r = o_(nose(w, .6, 14.67, 2.5, 2.05)); X = lambda u: XI+u; y = S4; screen(B, r, y-.14, y+1.12, .72, deflect=False); windscreen(B, [q for q in r if q[1] > 4.2], y+1.12, .24, .34, .8)
    [B.wall(o_([(a, .6), (b, .6)]), y-.14, y+1.12, .04) for a, b in ((-w, -3.4), (-2.3, 2.3), (3.4, w))]; tread(B, o_(nose(3.9, .9, 14.3, 2.3, 1.9)), y, .52, inside=lambda x, z: (x-XI)**2+(z-8.6)**2 > 4)
    # the watch's gear: glasses in the rib's bays, some with chairs, the sights of the light guns, compass, chart table, voice pipes
    for s in (-1, 1):
        for q, z, a, c in ((3.6, 5.3, pi/2, False), (3.6, 6.9, 1.35, True), (3.6, 11.0, 1.2, True), (2.9, 12.85, .75, False)): big_glasses(B, X(s*q), y, z, s*a, .2, c)
        sight95(B, X(s*3.0), y, 9.0, s*1.2); voicepipes(B, X(s*.95), y, 13.95, 0, 3, 1.05); stand_box(B, X(s*3.75), y, 3.4, s*pi/2, 0); flagbag(B, X(s*2.9), y, 1.45, 1.5); horns22(B, X(s*2.55), y, 13.3) if False else None
        B.lathe([(.5, 0), (.5, .05), (.4, .1), (.38, .8), (.48, .86), (.48, .9), (0, .9)], X(s*1.75), y, 13.5, 'y', 26, 'grey'); [put(B, T(X(s*1.75), y, 13.5) @ RY(pi/2*k+.4), P.side, [(.37, .05), (.6, .05), (.38, .5)], .025, 0, mat='grey') for k in range(4)]; horns(B, X(s*1.75), y+.9, 13.5, s*.35); B.box(.98, .17, .5, X(s*2.85), YR+.09, .3, .02, 'grey'); lamp_(B, X(s*(w-.05)), y+.8, 2.4, -s*pi/2)
    pelorus(B, XI, y, 12.35); rf15(B, XI, y, 14.0, 0, 1.6) if False else None; duckboard(B, XI, y, 12.0, 2.6, .9); B.box(1.1, .1, .7, X(0), y+1.0, 11.15, .02, 'grey', RX(.25)); [B.rod((X(e), y, 11.15), (X(e), y+.98, 11.15), .03, 6, 'grey') for e in (-.45, .45)]
    cupola(B, XI, y+1.25, 8.6, 0, True, 1.25, 5); radar21(B, XI, y+3.35, 8.35, 3.7, 2.0, 0); B.push(T(XI, y+.06, 8.6) @ RY(pi)); B.door(0, 0, 1.28, 'z+', .54, .98); B.pop()
    mast(B)
    # the roof abaft it: rails, hatch, mushroom heads, whip, the trunk its aerials come down to
    lines_on(B, [(X(-W_+.0), ZA+.1), (X(W_-WD-.1), ZA+.1), (X(W_-WD-.1), WELL[1]-1.2), (X(W_), WELL[1]-1.2)][::-1], YR, every=1.3); lines_on(B, [(X(W_), -9.6), (X(W_), .6)], YR, every=1.4)
    e = [(XI-W_-swell(z, YR-BR)-.0, z) for z in run_(-14.6, .4, .9)]; lines_on(B, e[::-1], YR, every=1.4)
    for z, u, k in ((-13.9, -1.6, .3), (-14.0, .4, .24)): mushroom(B, X(u), YR, z, k, .9)
    B.box(1.1, 1.0, 1.4, X(1.9), YR+.5, .0-.35, .04, 'grey'); [B.lathe([(.07, 0), (.1, .06), (.06, .12), (.1, .2), (.05, .3), (0, .32)], X(1.65+.5*k), YR+1.0, -.35, 'y', 10, 'white') for k in range(2)]
    whip9(B, X(-2.2), YR+.1, -14.3, 5.2); whip9(B, X(2.7), YR+.1, -9.2, 4.6)


def mast(B):
    """The lattice mast Fukui drew before her funnel, leaning a little aft: the lookouts' drum on its head, the search set's ladder before it, two yards, the pole and what is rigged from them."""
    f = lambda y: ZM-(y-S4)*math.tan(math.radians(4)); lattice(B, (XI, S4, ZM), (XI, DRUM, f(DRUM)), 1.5, .52, 9, .07, .045); zd = f(DRUM)
    B.lathe([(.26, -.5), (.95, -.02), (.95, 1.02), (1.0, 1.04), (1.0, 1.1), (.93, 1.1), (.93, .02), (0, .02)], XI, DRUM, zd, 'y', 30, 'grey'); [B.ring(.965, .02, XI, DRUM+k, zd, 'y', 30, 5, 'grey') for k in (.06, .55)]; big_glasses(B, XI, DRUM+.02, zd+.45, 0, .1); [put(B, T(XI, DRUM, zd) @ RY(a), P.side, [(.3, -.45), (.93, -.05), (.3, -.05)], .03, 0, mat='grey') for a in [2*pi*i/6 for i in range(6)]]
    us.pole(B, (XI, DRUM, zd-.3), (XI, TOP, f(TOP)-.3), table([(DRUM, .15), (TOP-1.5, .1), (TOP, .05)]), 12); radar13(B, XI, DRUM-5.1, f(DRUM-3)+.62, 3.9, 0)
    for y, h, r in ((DRUM-1.3, 4.2, .085), (DRUM+2.4, 2.4, .06)):                             # the signal yard and the wireless yard, footropes, blocks, lamps at their ends
        z = f(y)-.42; B.tube([(XI-h, y+.1, z), (XI-h*.5, y+.04, z), (XI, y, z), (XI+h*.5, y+.04, z), (XI+h, y+.1, z)], r, 8, 'grey'); B.box(.44, .3, .4, XI, y, z+.1, .03, 'grey')
        for s in (-1, 1):
            B.rod((XI+s*h*.82, y+.07, z), (XI, y+1.3, f(y+1.3)-.3), .014, 4, 'rail'); B.lathe([(.08, 0), (.1, .05), (.1, .26), (0, .32)], XI+s*(h-.1), y+.12, z, 'y', 12, 'glass'); B.tube([(XI+s*.2, y-.1, z), (XI+s*h*.5, y-.36, z), (XI+s*(h-.15), y+.02, z)], .012, 4, 'rail'); [B.rod((XI+s*h*k, y+.05, z), (XI+s*h*k, y-.3, z), .01, 3, 'rail') for k in (.3, .55, .8)]
            if h > 3: B.beam((XI+s*.2, y-1.1, f(y-1.1)), (XI+s*h*.42, y-.05, z), .05, .05, 'grey'); [B.lathe([(.045, 0), (.06, .05), (.045, .1), (0, .1)], XI+s*h*k, y-.16, z, 'y', 8, 'dark') for k in (.4, .52, .64, .76, .9)]
    z = f(TOP)-.3; B.lathe([(.12, 0), (.16, .08), (.16, .36), (.08, .46), (0, .48)], XI, TOP-.05, z, 'y', 12, 'glass'); [B.rod((XI+.5*math.cos(a), TOP-.7, z+.5*math.sin(a)), (XI, TOP-.7, z), .012, 4, 'dark') for a in [pi*k/3 for k in range(6)]]; B.tube([(XI, DRUM+3.2, f(DRUM+3.2)-.3), (XI, DRUM+4.0, f(DRUM)-3.2)], .05, 7, 'grey')                              # the ensign's gaff
    # what is rigged from it
    ys = DRUM-1.3; zs = f(ys)-.42
    for s in (-1, 1):
        for k in (.4, .52, .64, .76, .9): wire(B, (XI+s*(2.3+1.3*(k-.4)/.5), S4+.98, 1.5), (XI+s*4.2*k, ys-.06, zs), .12, .0075, 6)
        stay(B, (XI+s*3.6, S4+.12, 10.2), (XI+s*.2, DRUM-2.0, f(DRUM-2.0)+.2)); stay(B, (XI+s*2.9, YR+.12, -.55), (XI+s*.25, DRUM-.8, f(DRUM-.8)-.2))
        wire(B, (XI+s*.9, YR+1.32, -.35) if s > 0 else (XI+2.15, YR+1.32, -.35), (XI+s*2.2, DRUM+2.4, f(DRUM+2.4)-.42), .25, .008, 7)


# ---- her funnel ------------------------------------------------------------------------------------------------------------------------------------------
def ringed(t, k=1.0, n=60, sq=.3, off=0.0):
    """A ring of the funnel `t` metres up it, `k` times its size, `off` metres proud of it."""
    x, y = AT(t); R = []
    for j in range(n):
        q = 2*pi*(j+.5)/n; c, s = math.copysign(abs(math.cos(q)), math.cos(q)), math.copysign(abs(math.sin(q))**(1-sq), math.sin(q)); d = Vector((c/HW, s/HL)).normalized(); a, b = HW*k*c+d.x*off, HL*(.94+.06*k)*s+d.y*off
        R.append((-(x+CL*a), y-SL*a, ZC+b))
    return R


def funnel(out):
    A = P('Funnel'); A.crease = 38; out.append(A); N = 60; ts = [0]+run_(.9, TL-2.6, 1.0); A.loft([ringed(t) for t in ts][::-1], 'grey', caps=False)
    b = [q for q in range(1)]; e = 60; A.tube([(-(F0_[0]+(YR+.03-F0_[1])*math.tan(LEAN)+(HW/CL+.06)*math.copysign(abs(math.cos(q)), math.cos(q))), YR+.05, ZC+(HL+.1)*math.copysign(abs(math.sin(q))**.7, math.sin(q))) for q in [2*pi*j/e for j in range(e)]], .13, 8, 'grey', closed=True)
    # its cap: the skirt's lap, the black casing swelling to the lip, the rolled edge, the well inside with the walls between the uptakes
    c = [(TL-2.75, 1.0), (TL-2.7, 1.025), (TL-1.9, 1.035), (TL-1.1, 1.07), (TL-.45, 1.105), (TL-.1, 1.115), (TL, 1.105), (TL, 1.06), (TL-.35, 1.03), (TL-2.6, .96)]; A.loft([ringed(*q) for q in c][::-1], 'black', caps=False); b = ringed(TL-2.6, .96); A.add(b, [tuple(range(N))], 'black'); A.tube(ringed(TL-.04, 1.112), .085, 7, 'black', closed=True); A.tube(ringed(TL-2.7, 1.03), .05, 6, 'black', closed=True); A.tube(ringed(TL-1.3, 1.066), .035, 5, 'black', closed=True)
    M = T(-AT(0)[0], AT(0)[1], ZC) @ RZ(LEAN)                                                       # the funnel's own frame: y up it, x inboard, z along her
    P_ = lambda t, j, off=0.0, k=1.0: ringed(t, k, N, .3, off)[j % N]
    with A.at(M):
        for z in (-3.2, 0, 3.2): A.slab(-HW+.25, HW-.25, TL-2.6, TL-.35, z-.05, z+.05, 'black')
        for z in run_(-5.4, 5.4, 1.8)[1:-1]: A.beam((-HW+.1, TL-.2, z), (HW-.1, TL-.2, z), .07, .2, 'dark')
        for x in (-1.3, 0, 1.3): A.beam((x, TL-.22, -HL+.3), (x, TL-.22, HL-.3), .07, .16, 'dark')
    for h in (.38, .72): A.tube([tuple(Vector(q)+Vector((-SL, CL, 0))*h) for q in ringed(TL, 1.04)], .024, 5, 'black', closed=True)                    # the guard hoops over it, on their stanchions
    for i in range(18): q = Vector(ringed(TL, 1.04)[int(i*N/18)]); A.rod(tuple(q), tuple(q+Vector((-SL, CL, 0))*.72), .022, 5, 'black')
    for i in range(7): A.tube(ringed(1.95+1.25*i, off=.02), .052, 6, 'grey', closed=True)                          # hoops, butts and rivets
    for j in range(0, N, 5): A.tube([P_(t, j+(2 if (j//5) % 2 else 0), .008) for t in ts[1:]], .018, 4, 'grey')
    # the ladder up its fore end in a cage, the platform for her sirens inboard, the lamps' outrigger to starboard
    j = next(i for i in range(N) if ringed(5)[i][2] == max(q[2] for q in ringed(5))); f = Vector(P_(5, j)); A.push(T(*P_(0, j)) @ RZ(LEAN)); cage(A, T(.35, 0, .02), .9, TL-.3, .42, .16); A.pop()
    with A.at(M):
        y = 6.9; o = [(HW-.12, -3.1), (HW+1.15, -3.1), (HW+1.15, 3.1), (HW-.12, 3.1)]; A.prism(o[::-1], y-.08, y, 'grey'); lines_on(A, [(HW+.1, -3.05), (HW+1.1, -3.05), (HW+1.1, 3.05), (HW+.1, 3.05)], y, h=.98, every=1.1); [A.side([(z-.0, 0)], .01, 0) if False else A.front([(HW-.05, y-.08), (HW+1.12, y-.08), (HW+1.12, y-.18), (HW-.05, y-1.15)], .05, z, [[(HW+.27+.13*math.cos(a), y-.36+.13*math.sin(a)) for a in [2*pi*i/10 for i in range(10)]]], mat='grey') for z in (-2.9, -1, 1, 2.9)]; grating(A, HW, HW+1.1, -3.0, 3.0, y+.01, .22)
        for z in (-1.5, 1.5): A.lathe([(.13, 0), (.13, .3), (.21, .4), (.21, .75), (.16, .8), (.33, 1.2), (.31, 1.22), (.13, .84), (0, .84)], HW+.55, y+.02, z, 'y', 18, 'brass'); A.tube(bend([(HW+.55, y+.06, z), (HW+.55, y+.16, z), (HW+.02, y+.3, z), (HW+.1, y-1.4, z)], .14, 4), .05, 7, 'grey')
        for q in (-1, 1): A.stairs((HW+.5, y-2.6, q*2.0), (HW+.5, y-.02, q*2.0), .5) if False else None
    # steam pipes, laid to its skin and clamped, their elbows down into the roof
    zmin = min(q[2] for q in ringed(5)); aft = [i for i in range(N) if ringed(5)[i][2] < ZC-HL*.75 and ringed(5)[i][0] < -AT(5)[0]]; fwd = [i for i in range(N) if ringed(5)[i][2] > ZC+HL*.78 and ringed(5)[i][0] < -AT(5)[0]]
    def lay(j, r, top=.25, foot_=None, s=1.7):
        pts = [Vector(P_(t, j, r*1.35)) for t in (2.2, 5, 8, TL-2.9)]+[Vector(P_(TL-2.0, j, r*1.35, 1.035)), Vector(P_(TL+top, j, r*1.35, 1.12))]; a = pts[0]; g = foot_ or (a.x+.35, YR+.02, a.z); steam(A, [g, (g[0], YR+.85, g[2])]+[tuple(q) for q in pts], r, .42, s, sec=10); q = pts[-1]; A.lathe([(r*1.25, 0), (r*1.25, .12), (r*.85, .12), (r*.85, .03), (0, .03)], q.x, q.y-.05, q.z, 'y', 12, 'black')
    for k, j in enumerate(sorted(aft, key=lambda i: ringed(5)[i][0])[::3][:3]): lay(j, (.21, .18, .15)[k])
    for k, j in enumerate(sorted(fwd, key=lambda i: ringed(5)[i][0])[::3][:2]): lay(j, (.18, .12)[k])
    jb = next(i for i in sorted(range(N), key=lambda i: ringed(5)[i][2]) if ringed(5)[i][0] > -AT(5)[0]+.8); a = P_(3.4, jb, .28); lay(jb, .15, .1, (a[0]+.9, YR+.02, a[2]-.5))
    for t in (3.4, 6.2, 9.0):                                                                      # straps that hold them
        for G in (aft, fwd): u = sorted(G, key=lambda i: ringed(5)[i][0]); u = sorted(u[:9], key=lambda i: math.atan2(ringed(5)[i][2]-ZC, ringed(5)[i][0]+AT(5)[0])); A.tube([P_(t, j, .3) for j in u], 1, mat='grey', sq=(.03, .12)) if len(u) > 2 else None
    # what it lies on: four pierced webs under its lee, dark arched intakes between, struts from the roof to its third hoop
    ux = lambda y: -(F0_[0]+HW/CL+(y-F0_[1])*math.tan(LEAN)); W4 = (-10.6, -7.7, -4.7, -1.8); y0, y1 = YR, YR+4.9; xo = lambda y: lerp(XI-W_-1.42, ux(y1)-.02, (y-y0)/(y1-y0))
    for z in W4:
        q = [(ux(y0)+.1, y0), (xo(y0), y0), (xo(y1), y1), (ux(y1)+.1, y1)]; H = [[((ux(y)+xo(y))/2+r*math.cos(a), y+r*1.25*math.sin(a)) for a in [2*pi*i/12 for i in range(12)]] for y, r in ((y0+.75, .32), (y0+1.75, .25), (y0+2.65, .18), (y0+3.4, .12))]; A.front(q, .07, z, H, mat='grey'); A.beam((xo(y0), y0, z), (xo(y1), y1, z), .22, .06, 'grey'); [A.cube(.05, .05, .1, lerp(ux(y0), xo(y0), t), y0+.03, z, 'grey') for t in (.2, .5, .8)]
    for a, b in zip(W4, W4[1:]):
        m, w = (a+b)/2, (b-a)/2-.12; x_ = lambda y: xo(y)+.12; o = [(m-w, y0+.5), (m+w, y0+.5), (m+w, y0+2.9)]+[(m+w*math.cos(t), y0+2.9+.8*math.sin(t)) for t in [pi*k/8 for k in range(1, 8)]]+[(m-w, y0+2.9)]
        fr = [(m-w-.08, y0+.1), (m+w+.08, y0+.1), (m+w+.08, y0+4.5), (m-w-.08, y0+4.5)]; V = [(x_(y), y, z) for z, y in fr]+[(x_(y), y, z) for z, y in o]; A.plate_h = None
        # the frame's plate round the arch, in strips from its edge to the arch's
        n = len(o); E = [min(fr, key=lambda q: 0) for _ in o]; E = [(fr[0] if i == 0 else fr[1] if i == 1 else (fr[1][0], y0+2.9) if i == 2 else (lerp(fr[2][0], fr[3][0], (i-2)/8), y0+4.5) if i < n-1 else (fr[0][0], y0+2.9)) for i in range(n)]
        V = [(x_(y), y, z) for z, y in E]+[(x_(y), y, z) for z, y in o]; F = [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]; A.add(V, F, 'grey'); A.add([(x+.03, y, z) for x, y, z in V], [f_[::-1] for f_ in F], 'grey'); A.tube([(x_(y)-.01, y, z) for z, y in o], .06, 6, 'grey', closed=True)
        A.add([(ux(y)-.03, y, z) for z, y in ((m-w-.1, y0), (m+w+.1, y0), (m+w+.1, y0+4.4), (m-w-.1, y0+4.4))], [(0, 1, 2, 3)], 'black'); [A.tube([(x_(y0+.5), y0+.5, m+e), (x_(y0+3.6), y0+3.6, m+e)], .028, 5, 'grey') for e in (-w*.5, 0, w*.5)]; A.tube([(x_(y0+1.9), y0+1.9, m-w), (x_(y0+1.9), y0+1.9, m+w)], .024, 5, 'grey')
    for z in (-10.9, -1.5): q = AT(4.45); A.tube([(XI+2.85, YR, z), (-(q[0]-CL*HW-.02), q[1]+SL*HW, z)], .085, 8, 'grey'); A.lathe([(.22, 0), (.22, .05), (.1, .14)], XI+2.85, YR, z, 'y', 12, 'grey')
    # the outrigger: a lattice boom off its outboard side for signal lamps, stayed to the cap
    q = AT(8.4); x0, y = -(q[0]+HW*CL)+.1, q[1]-SL*HW; tip = (x0-4.4, y+.35, ZC+1.2); r3 = [(x0, y+.45, ZC+1.2), (x0, y-.25, ZC+.75), (x0, y-.25, ZC+1.65)]; e3 = [(tip[0], tip[1]+.05, tip[2]), (tip[0], tip[1]-.08, tip[2]-.08), (tip[0], tip[1]-.08, tip[2]+.08)]; k = 7; L3 = lambda i, t: tuple(Vector(r3[i]).lerp(Vector(e3[i]), t))
    [A.tube([r3[i], e3[i]], .035, 6, 'grey') for i in range(3)]; [A.rod(L3(i, s/k), L3((i+1) % 3, (s+1)/k), .018, 4, 'grey') for s in range(k) for i in range(3)]; [A.rod(L3(i, s/k), L3((i+1) % 3, s/k), .016, 4, 'grey') for s in range(1, k) for i in range(3)]
    for s in range(8): p = Vector(L3(1+s % 2, .2+.1*s)); A.rod(tuple(p), tuple(p-Vector((0, .16, 0))), .012, 4, 'dark'); A.lathe([(.05, 0), (.075, -.04), (.075, -.2), (0, -.24)], p.x, p.y-.14, p.z, 'y', 9, 'glass' if s % 3 else 'dark')
    for dz in (-2.2, 2.2): stay(A, tip, P_(TL-1.6, min(range(N), key=lambda i: abs(ringed(9)[i][2]-(ZC+1.2+dz))+(9 if ringed(9)[i][0] > -AT(9)[0] else 0)), .05, 1.05), .012)
    # its guys, and the aerials to the mast
    for z, s in ((2.6, 1), (-14.4, -1)): [stay(A, (XI+u, YR+.05, z if s < 0 else .3), P_(TL-3.1, min(range(N), key=lambda i: math.dist(ringed(9)[i][::2], (-AT(9)[0]+v, ZC+s*HL*.9))), .03), .012) for u, v in ((2.6 if s > 0 else 1.2, 1.2), (-2.6, -1.2))]
    f_ = lambda y_: ZM-(y_-S4)*math.tan(math.radians(4)); yy = DRUM+2.4
    for i, u in enumerate((-2.2, -1.1, 1.1, 2.2)): a, b = (XI+u, yy+.05, f_(yy)-.42), (tip[0]+.4*i, tip[1]+.1, tip[2]+.1*i); c = egg(A, a, b, 2); d = egg(A, b, a, 2); wire(A, c, d, .22, .009, 7)


PARTS = [island, compass_bridge, island_top, funnel]
