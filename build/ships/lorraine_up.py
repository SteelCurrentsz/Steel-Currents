"""Steel Currents: Naval Battles. The Lorraine's upperworks, traced off the owner's three pictures of her (1 Jan 2027): a camera was solved for each, and
the heights and places below were read through two of them at least. Her round conning tower with the closed bridge wrapped round its head and a drum on that,
the trunk abaft it in pale stages with two directors over, the air search radar and the pole mast; the mast and the funnel in one piece, the funnel thrown over
aft to a square mouth; the domed directors on pillars and the long cranes between; the after director. Outlines run from aft up her port side. Metres."""
from dunkerque_up import *
import dunkerque_up as du

UD, HR, BK, BR = 8.0, 10.2, 16.4, 18.9                                                 # the deck amidships; the long house's roof; her bridge's floor and its roof
B1, B2 = (17.0, 13.5, 3.25), (-44.8, 12.45, 3.22)                                      # the drums of the 138s: z, top, radius
B3 = (-54.7, 9.85, 3.02); II = (31.7, 9.95, 6.8)
ZM = -21.1                                                                             # the middle of her after mast
LAMPS = []
poly = lambda q, s: side(q, s)


def drum(p, x, z, r, y0, y1, n=72, seams_=(), foot=True, lip=True):
    "a gun's tall drum: plate, butts and laps, an angle round its foot, the rim the mounting turns on"
    p.lathe([(r, y0), (r, y1-.14), (r-.06, y1-.05), (r-.2, y1), (r*.86, y1)], x, 0, z, 'y', n, 'grey')
    if foot: p.ring(r+.05, .06, x, y0+.06, z, 'y', n, 6, 'grey')
    if lip: p.ring(r+.02, .05, x, y1-.14, z, 'y', n, 6, 'grey')
    for v in seams_: p.ring(r+.005, .022, x, v, z, 'y', n, 4, 'grey')
    m = max(6, round(2*pi*r/2.6))
    for i in range(m): p.push(T(x, 0, z) @ RY(2*pi*(i+.5)/m)); p.cube(.1, y1-y0-.3, .024, 0, (y0+y1)/2, r, 'grey'); p.pop()


def ribbed(p, q, y0, y1, step=.62, d=.17, closed=False):
    "a bulwark as her bridge's: plate, a flat coping, a close row of ribs down its outside"
    p.wall(q, lambda x, z: y0, lambda x, z: y1, .05, closed=closed); L_ = Line(list(q)+[q[0]] if closed else list(q)); n = max(1, round(L_.L/step))
    p.tube([(x, y1, z) for x, z in outset(q, .02, closed)], .05, 6, 'grey', closed=closed); p.tube([(x, y1-.17, z) for x, z in outset(q, .05, closed)], .035, 4, 'grey', closed=closed); p.tube([(x, y0+.03, z) for x, z in outset(q, .03, closed)], .04, 5, 'grey', closed=closed)
    for i in range(n):
        with p.at(L_.frame(L_.L*(i+.5)/n, 0)): p.loft([[(k, y0+.05, .01), (k, y1-.12, .01), (k, y1-.12, d), (k, y0+.28, d*.32)] for k in (-.03, .03)], 'grey', caps=True)


def slats(p, m, w, h, n=6):
    "a row of upright louvres in a wall, dark between"
    with p.at(m): p.cube(w, h, .02, 0, 0, .0, 'black'); p.tube([(-w/2, -h/2, .03), (w/2, -h/2, .03), (w/2, h/2, .03), (-w/2, h/2, .03)], .03, 4, 'grey', closed=True); [p.cube(.045, h, .08, lerp(-w/2, w/2, i/n), 0, .03, 'grey') for i in range(1, n)]


def bench(p, x, y, z, yaw, w=2.2):
    "a slatted seat, as the picture has them about her decks"
    with p.at(T(x, y, z) @ RY(yaw)):
        for k in range(4): p.box(w, .035, .1, 0, .46, -.16+.125*k, .01, 'wood'); k < 4 and p.box(w, .1, .03, 0, .58+.13*k, -.27-.035*k, .01, 'wood')
        for s in (-1, 1): p.tube([(s*w*.38, .02, .26), (s*w*.38, .44, .2), (s*w*.38, .44, -.2), (s*w*.38, .02, -.3)], .025, 5, 'dark'); p.rod((s*w*.38, .44, -.22), (s*w*.38, 1.06, -.4), .022, 5, 'dark')


def drumbin(p, x, y, z, r=.42, h=1.25): p.lathe([(r, 0), (r*1.02, .1), (r*1.02, h-.22), (r*.8, h-.06), (r*.3, h), (0, h)], x, y, z, 'y', 26, 'canvas'); [p.ring(r*1.02, .02, x, y+v, z, 'y', 24, 4, 'wood') for v in (.3, .62, .94)]; p.ring(.13, .022, x, y+h+.1, z, 'x', 14, 5, 'dark')


def dome(p, x, y, z, yaw):
    """One of her big domed directors: a deep house cut at its corners, a shoulder, over it two humped hoods side by side with their lights; the long
    rangefinder through it from front to back with a round head at each end; a bent-pipe cage on one side. It looks along +z."""
    with p.at(T(x, y, z) @ RY(yaw)):
        A = lambda e, v, d=0.0: [(a*e, v, b*e+d) for a, b in mirror([(1.05, -1.75), (1.85, -1.1), (1.95, .55), (1.2, 1.6)])]
        p.lathe([(1.0, -.35), (1.35, -.3), (1.35, .05), (0, .05)], 0, 0, 0, 'y', 44, 'grey'); R = [A(.8, .0), A(1, .35), A(1, 1.75), A(.93, 2.3, -.04), A(.66, 2.95, -.12)]; p.loft(R, 'grey', caps=True); [p.tube(r, .022, 4, 'grey', closed=True) for r in R[1:]]
        for a, b in zip(A(1, .35), A(1, 1.75)): p.rod(a, b, .03, 5, 'grey')
        for s in (1, -1):                                                            # the hoods: a quarter round of ribs from the roof down her face, dark glass between
            q = [(-.9+2.05*math.sin(a), 1.35+2.45*math.cos(a)) for a in [lerp(-.55, 1.5, i/16) for i in range(17)]]; w, c = .44, s*.62
            p.loft([[(c+k*w, v, zz) for zz, v in q]+[(c+k*w, 1.2, -.9)] for k in (-1, 1)], 'grey', caps=True)
            for k in (-1, -.05, 1): p.tube([(c+k*w, v, zz) for zz, v in q], .06, 6, 'grey')
            for i0, i1 in ((5, 8), (9, 12)):
                for k in (-.52, .47): V = [(c+k*w+e*w*.4, q[i][1]+.03, q[i][0]+.03) for i in range(i0, i1+1) for e in (-1, 1)]; p.add(V, [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(i1-i0)], 'black')
                for i in (i0, i1): p.beam((c-w, q[i][1]+.02, q[i][0]+.02), (c+w, q[i][1]+.02, q[i][0]+.02), .05, .09, 'grey')
            p.lathe([(.36, 0), (.36, 1.1), (.46, 1.16), (.56, 1.3), (.6, 1.55), (.56, 1.8), (.4, 1.92), (0, 1.94)], s*1.55, 1.25, -.1, 'x' if s > 0 else '-x', 28, 'grey'); p.cube(.34, .28, .03, s*3.05, 1.3, .46, 'glass'); p.ring(.57, .025, s*3.1, 1.25, -.1, 'x', 26, 4, 'grey')
            p.push(T(s*1.92, 1.15, -.15) @ RY(s*pi/2)); p.pop(); slats(p, T(s*.55, 1.0, 1.66) @ RY(s*.56) @ T(s*.0, 0, -.02), .42, .62, 4); p.cube(.34, .44, .05, s*1.0, 2.0, 1.24, 'dark')
            p.tube([(s*1.7, .9, -1.35), (s*2.15, .95, -1.6), (s*2.2, 2.2, -1.45), (s*1.75, 2.75, -1.0)], .025, 5, 'rail'); p.tube([(s*1.4, .9, -1.7), (s*1.75, .95, -2.05), (s*1.8, 2.3, -1.8), (s*1.3, 2.85, -1.2)], .025, 5, 'rail')
        p.door(0, .4, -1.78, 'z-', .6, 1.45); p.box(.5, .4, .3, 0, 2.75, 1.0, .05, 'grey'); p.cube(.3, .16, .02, 0, 2.78, 1.16, 'black')
        p.box(.9, .5, .7, 0, .1, 1.7, .08, 'grey'); [p.loft([[(k, .0, .9), (k, .35, 1.55), (k, .0, 1.55)] for k in (q-.03, q+.03)], 'grey', caps=True) for q in (-.9, .9)]


def small_dir(p, x, y, z, yaw):
    "a small director: a faceted house half round at the back, lights along its brow, a ball in the middle of its face"
    with p.at(T(x, y, z) @ RY(yaw)):
        o = [(1.3*math.sin(a), 1.3*math.cos(a)) for a in [pi/8+2*pi*i/8 for i in range(8)]]; p.lathe([(1.15, 0), (1.15, .12), (1.0, .18), (.9, .4)], 0, 0, 0, 'y', 36, 'grey'); R = [[(a*e, v, b*e) for a, b in o] for v, e in ((.3, .86), (.55, 1), (1.55, 1), (1.62, 1.05), (2.15, 1.05), (2.3, .98), (2.38, .6))]; p.loft(R, 'grey', caps=True); [p.tube(R[i], .02, 4, 'grey', closed=True) for i in (1, 3, 5)]
        for i in range(5):
            for e in (-.27, .27): p.push(RY((i-2)*pi/4)); p.cube(.3, .34, .03, e, 1.86, 1.3*.924*1.05, 'black'); p.cube(.38, .04, .1, e, 2.08, 1.3*.924*1.05+.03, 'grey'); p.pop()
        p.lathe([(0, -.1), (.42, 0), (.5, .2), (.42, .42), (.2, .54), (0, .56)], 0, 1.05, 1.12, 'z', 24, 'grey'); [p.box(.4, .5, .3, s*.85, .95, 1.0, .05, 'grey', RY(s*.7)) for s in (1, -1)]; p.door(0, .5, -1.2, 'z-', .5, 1.3); p.lathe([(.14, 2.36), (.12, 2.6), (.2, 2.66), (0, 2.74)], 0, 0, -.1, 'y', 14, 'grey')


def rib(p, x, y, z, yaw=0.0, L_=9.2, arch=True):
    "a rigid inflatable: two fat black tubes meeting at the bow, a pale hull under, a console, seats, a pipe arch aft; on its cradle"
    with p.at(T(x, y, z) @ RY(yaw)):
        r, W = .33, 1.15; zt = lambda t: -L_/2+L_*t; ax = [(W, zt(0)), (W, zt(.3)), (W*.98, zt(.55)), (W*.82, zt(.75)), (W*.5, zt(.9)), (W*.16, zt(.985)), (0, zt(1))]; hy = lambda zz: .95+.42*max(0, (zz-zt(.5))/(L_*.5))**2
        pts = [(a, hy(b), b) for a, b in ax]; p.tube(pts+[(-a, v, b) for a, v, b in pts[-2::-1]], r, 14, 'black'); [p.lathe([(r, 0), (r*.7, -.25), (0, -.36)], s*W, .95, zt(0), 'z', 14, 'black') for s in (1, -1)]
        sec = lambda t, w, k: [(-w, .9+.4*max(0, t-.5)**2*4, zt(t)), (0, k, zt(t)), (w, .9+.4*max(0, t-.5)**2*4, zt(t))]; p.loft([sec(0, 1.0, .3), sec(.5, 1.0, .28), sec(.75, .74, .34), sec(.92, .3, .66), sec(.98, .06, 1.0)], 'white', caps=True); p.prism([(.85, zt(.02)), (.85, zt(.6)), (.5, zt(.82)), (-.5, zt(.82)), (-.85, zt(.6)), (-.85, zt(.02))][::-1], .9, .94, 'grey')
        p.box(.85, .95, .9, 0, 1.4, zt(.52), .08, 'white'); p.box(.7, .5, .06, 0, 2.05, zt(.55), .02, 'glass', RX(-.35)); [p.box(.5, .55, .6, 0, 1.2, zt(t), .08, 'dark') for t in (.42, .32, .22)]; [p.box(.46, .5, .1, 0, 1.68, zt(t)-.26, .04, 'dark') for t in (.42, .32, .22)]; [p.tube([(s*.24, 1.5, zt(t)+.1), (s*.24, 1.85, zt(t)+.05), (s*.1, 1.85, zt(t)+.05)], .02, 5, 'rail') for s in (1, -1) for t in (.42, .32, .22)]
        for s in (1, -1): p.box(.44, .75, .6, s*.36, 1.25, zt(-.02), .1, 'dark'); p.box(.3, .55, .2, s*.36, .7, zt(-.03), .05, 'dark')
        if arch: [p.tube([(s*.85, .95, zt(.06+k)), (s*.85, 2.3, zt(.03+k)), (s*.6, 2.62, zt(.02+k)), (0, 2.66, zt(.02+k))], .05, 7, 'white') for s in (1, -1) for k in (0, .05)]; p.lathe([(.16, 0), (.16, .12), (.1, .2), (0, .22)], 0, 2.68, zt(.04), 'y', 14, 'white')
        for t in (.18, .68): p.box(2.1 if t < .5 else 1.7, .16, .3, 0, .08, zt(t), .03, 'grey'); [p.loft([[(s*.35, .1, zt(t)+k), (s*1.0*(1 if t < .5 else .8), .1, zt(t)+k), (s*1.0*(1 if t < .5 else .8), .8, zt(t)+k)] for k in (-.06, .06)], 'grey', caps=True) for s in (1, -1)]


# ---- the long house her bridge and her mast stand on -----------------------------------------------------------------------------------------------------------------------------------
HS = [(5.9, -45.0), (7.4, -41.5), (7.7, -33.0), (7.3, -21.0), (7.1, -5.2), (7.9, .2), (9.7, 5.6), (9.9, 8.3), (7.0, 14.5), (4.6, 16.2), (3.2, 17.4)]
def house(out, U):
    H = P('Bridge_House'); H.crease = 30; out.append(H); o = mirror(HS); H.prism(o, lambda x, z: U(x, z)-.25, HR-.06, 'grey', bottom=False, top=False); H.prism(outset(o, .22, True), HR-.16, HR-.01, 'grey'); H.prism(outset(o, .2, True), HR-.012, HR, 'deck', bottom=False); H.tube([(x, HR-.08, z) for x, z in outset(o, .23, True)], .05, 5, 'grey', closed=True); walls(H, HS, UD, HR-.15, 1.9)
    for s in (1, -1):
        for i, ts in ((1, (.2, .5, .8)), (2, (.1, .22, .5, .62, .88)), (3, (.06, .2, .34, .62, .76, .9)), (4, (.3, .7)), (5, (.25, .5, .78)), (7, (.15, .32, .5, .66)), (8, (.4,))): [scut(H, HS[i], HS[i+1], t, 9.25, .17, (s,)) for t in ts]
        for i, ts in ((0, (.5,)), (2, (.35, .75)), (3, (.48,)), (4, (.5,)), (6, (.5,)), (7, (.84,))): doors(H, HS[i], HS[i+1], UD+.08, ts, .7, 1.65, (s,))
        L_ = poly(HS[1:10], s); lines_on(H, L_, HR, every=1.35)
        for i, t in ((1, .8), (3, .4), (5, .1)): x, z, w = wallspot(HS[i], HS[i+1], t); H.push(T(s*(x+.1), 0, z) @ RY(s*w)); H.rungs(0, UD, HR+.9, 0, 'z+', .42, .3, .2); H.pop()
        x, z, w = wallspot(HS[8], HS[9], .75); d = Vector((math.sin(w), 0, math.cos(w))); H.stairs((s*(x+d.x*2.0), UD+.02, z+d.z*2.0), (s*(x+d.x*.15), HR, z+d.z*.15), .8)
        # lockers against its front corners, hose reels, a boxed vent, mats
        for i, t in ((7, .25), (7, .4), (8, .2)): x, z, w = wallspot(HS[i], HS[i+1], t); H.push(T(s*x, UD, z) @ RY(s*w)); H.box(.85, .95, .5, 0, .5, .27, .03, 'grey'); H.beam((-.43, .78, .53), (.43, .78, .53), .03, .03, 'dark'); H.pop()
        for x, z, a in ((8.7, 6.4, .3), (6.0, 12.3, .9), (4.6, 13.2, .5)): H.push(T(s*x, HR, z) @ RY(s*a)); H.loft([[(u*1.0, 0, v*.6) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [(u*.85, .3, v*.45) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))]], 'grey', caps=True); H.beam((-.6, .34, 0), (.6, .34, 0), .05, .05, 'dark'); H.pop()
        nets(H, (s*6.9, -2.6), (s*7.2, .2), HR, .6, .5)
        rafts(H, s*6.0, HR, -27.3, 1.5, 3.2, 3); rafts(H, s*6.0, HR, -31.0, 1.5, 3.2, 3)
        bench(H, s*7.1, HR, -24.6, s*pi/2); bench(H, s*6.75, HR, -35.0+.2, s*pi/2)
        for z in (-38.3-1.4, ): bench(H, s*6.3, HR, z, s*pi/2, 1.9)
        mushroom(H, s*4.9, HR, 10.6, .3, .5); mushroom(H, s*6.1, HR, 2.6, .34, .6); ready_box(H, s*5.4, HR, -11.5-7.4, 1.1, .8, .5, 0)
    for z in (B1[0], B2[0]):                                                         # the drums of the 138s before the bridge and abaft the director
        r, y1 = (B1 if z > 0 else B2)[2], (B1 if z > 0 else B2)[1]; drum(H, 0, z, r, UD-.1, y1, 76, (9.7, 11.6)); f = 1 if z > 0 else -1
        for a in (.5, 1.2): [(H.push(T(0, 0, z) @ RY((0 if f > 0 else pi)+k*a)), H.door(0, UD+.1, r, 'z+', .66, 1.6) if a > 1 else H.port(0, 11.0, r, 'z+', .17), H.pop()) for k in (1, -1)]
        for k in (1, -1): H.push(T(0, 0, z) @ RY(pi/2*k*f+(.9*k if f > 0 else -.9*k))); H.rungs(0, HR, y1, r, 'z+', .42, .3, .2); H.pop()
    b = [(3.1, -55.5), (3.05, -49.2), (4.6, -47.2), (5.8, -45.1)]; H.prism(mirror(b), UD-2.3, UD+.02, 'grey', bottom=False, top=False) if False else None


# ---- her conning tower and the closed bridge round its head --------------------------------------------------------------------------------------------------------------------
CT = [(4.25, 1.0), (4.25, 5.4), (4.0, 6.8), (3.35, 7.9), (2.4, 8.55), (1.2, 8.88), (.01, 8.95)]                   # the tower's plan: flat sides, a round front
RG = [(5.1, .9), (5.45, 2.4), (5.6, 4.6), (5.5, 6.5), (4.9, 7.7), (4.1, 8.8), (2.0, 11.1), (.01, 11.25)]   # its roof's bulwark
CB = [(4.6, 6.75), (3.15, 8.84), (1.75, 10.85), (.01, 11.0)]                              # the glazed front between them
GL = [(6.9, -1.2), (7.5, .6), (7.4, 3.4), (6.2, 5.2), (4.6, 6.8)]                                               # the open gallery from it back along her side
def bridge(out):
    B = P('Bridge'); B.crease = 26; out.append(B); o = mirror(CT); B.prism(o, HR, BK-.2, 'grey', bottom=False, top=False)
    for v in (12.1, 14.2): B.tube([(x*1.002, v, z*1.001) for x, z in o], .02, 4, 'grey', closed=True)
    for i in (1, 3): [B.cube(.1, BK-HR-.3, .1, s*CT[i][0], (HR+BK)/2-.1, CT[i][1], 'grey') for s in (1, -1)]
    for s in (1, -1):
        for a, b, t, y in ((CT[0], CT[1], .75, 14.9), (CT[0], CT[1], .75, 12.9), (CT[2], CT[3], .5, 13.3), (CT[4], CT[5], .5, 14.9), (CT[4], CT[5], .4, 12.2)): scut(B, a, b, t, y, .18, (s,))
        doors(B, CT[0], CT[1], HR+.1, (.55,), .72, 1.7, (s,)); doors(B, CT[3], CT[4], HR+.1, (.5,), .6, 1.55, (s,)); doors(B, CT[0], CT[1], 14.0, (.35,), .7, 1.6, (s,)); B.tube([(s*4.4, HR, 4.9), (s*4.4, BK-.2, 4.9)], .07, 7, 'grey'); B.box(.3, .5, .2, s*4.3, 12.0, 3.9, .03, 'grey')
    # the closed front: a wall rolled in under at its foot, a row of square lights, the nameplate under them; hollow
    w = mirror(CB); foot = lambda e, v, d=0.0: [(x*e, v, 7.1+(z-7.1)*e-d) for x, z in w]; B.loft([foot(.86, BK-.34, .3), foot(.93, BK-.26, .12), foot(.985, BK-.02), foot(1, BK+.3), foot(1, 18.56)], 'grey', caps=False); B.prism([(x*.97, 7.1+(z-7.1)*.97) for x, z in w], BK-.3, BK, 'grey', bottom=True); B.prism([(x*.985, 7.1+(z-7.1)*.985) for x, z in w], 18.5, BR-.1, 'grey', top=False)
    for s in (1, -1):                                                                # her windows: five broad square lights to each bow, a clear-view one and three narrow ones across her front
        L_ = Line(poly([CB[0], CB[2]], s)); n = 5
        for i in range(n):
            with B.at(L_.frame(L_.L*(.07+.86*(i+.5)/n), 0)): B.cube(.66, .76, .03, 0, 18.0, .02, 'white'); B.tube([(-.36, 17.6, .05), (.36, 17.6, .05), (.36, 18.4, .05), (-.36, 18.4, .05)], .035, 5, 'grey', closed=True); B.cube(.82, .04, .16, 0, 18.5, .08, 'grey')
        x, z, W_ = wallspot(CB[2], CB[3], .22); B.push(T(s*x, 18.0, z) @ RY(s*W_)); B.ring(.3, .05, 0, 0, .04, 'z', 26, 6, 'grey'); B.lathe([(.29, .01), (0, .02)], 0, 0, 0, 'z', 26, 'white'); B.lathe([(.07, 0), (.07, .05), (0, .06)], 0, 0, .03, 'z', 12, 'dark'); B.pop()
    for x in (-.66, 0, .66): B.cube(.4, .76, .03, x, 18.0, 10.98, 'white'); B.tube([(x-.22, 17.6, 11.02), (x+.22, 17.6, 11.02), (x+.22, 18.4, 11.02), (x-.22, 18.4, 11.02)], .035, 5, 'grey', closed=True)
    B.beam((-1.6, 18.5, 11.05), (1.6, 18.5, 11.05), .16, .04, 'grey')
    x, z, W_ = wallspot(CB[1], CB[2], .5)
    for s in (1, -1): B.push(T(s*x, 16.95, z) @ RY(s*W_)); B.box(1.5, .28, .05, 0, 0, .02, .1, 'slate'); B.tube([(-.72, -.14, .05), (.72, -.14, .05), (.8, 0, .05), (.72, .14, .05), (-.72, .14, .05), (-.8, 0, .05)], .018, 4, 'brass', closed=True); B.pop()
    for s in (1, -1): q = [(4.3, .9), (4.35, 6.9)]; B.wall(poly(q, s), lambda x, z: BK-.1, lambda x, z: BR-.1, .06); doors(B, q[0], q[1], BK+.05, (.62,), .7, 1.7, (s,)); [scut(B, q[0], q[1], t, 17.9, .17, (s,)) for t in (.15, .4, .85)]
    # the open gallery from its after end back along each side, ribbed, a round lookout's tub at its end
    for s in (1, -1):
        q = poly(GL, s); fl = poly([(4.2, -2.4), (6.6, -2.4)]+GL+[(3.6, 6.9), (3.9, 2.0)], s); fl = poly([(4.2, -2.6), (6.9, -2.6)]+GL, s)+([(s*3.0, 7.1), (s*4.0, 2.0)] if s > 0 else []); pl = [(s*4.1, -2.6), (s*6.9, -2.6)]+[(s*x, z) for x, z in GL]+[(s*3.9, 6.8)]; pl = pl if s > 0 else pl[::-1]
        B.prism(pl, BK-.22, BK-.01, 'grey'); B.prism(pl, BK-.012, BK, 'deck', bottom=False); ribbed(B, q, BK-.2, 17.6, .66); walls(B, [], 0, 0) if False else None
        x, z, r = 7.15, -2.6, 1.18; B.lathe([(.5, BK-.95), (r-.1, BK-.32), (r, BK-.2), (r, 17.75), (r-.05, 17.8), (r-.1, 17.75), (r-.1, BK+.02), (0, BK+.02)], s*x, 0, z, 'y', 44, 'grey'); B.lathe([(.16, BK), (.13, 1.05+BK), (.22, 1.1+BK), (0, 1.2+BK)], s*x, 0, z, 'y', 16, 'grey'); fn.big_glasses(B, s*x, BK, z, s*pi/2)
        B.push(T(s*(x+r), 17.0, z+.1) @ RY(s*pi/2)); B.box(.26, .78, .07, 0, 0, .0, .02, 'dark'); B.lathe([(.08, .03), (.08, .08), (0, .09)], 0, .24, 0, 'z', 12, 'red' if s > 0 else 'glass'); B.lathe([(.08, .03), (.08, .08), (0, .09)], 0, 0, 0, 'z', 12, 'white'); B.pop()
        for a, b in (((4.1, 2.2), (7.3, 3.2)), ((4.1, .4), (7.3, .5)), ((4.1, 4.6), (6.2, 4.9)), ((4.1, -1.6), (7.0, -2.3))): B.loft([[(s*a[0], BK-.22, a[1]+k), (s*b[0], BK-.22, b[1]+k), (s*b[0], BK-.34, b[1]+k), (s*a[0], BK-1.3, a[1]+k)] for k in (-.035, .035)], 'grey', caps=True)
        flagbag(B, s*6.6, BK, 1.0, 2.0); B.box(.5, .5, 1.2, s*6.75, BK+.3, 3.1, .04, 'grey'); [B.lathe([(.11, 0), (.09, .5), (.12, .55), (0, .62)], s*(6.9-.1*k), BK+.7, 2.2-.5*k+.0, 'y', 10, 'brass') for k in range(0)]; fn.big_glasses(B, s*5.7, BK, 4.9, s*.9); pelorus(B, s*4.9, BK, 5.9)
        B.push(T(s*7.5, 16.7, .1) @ RY(s*pi/2)); B.cube(.95, .6, .05, 0, 0, .12, 'red' if s > 0 else 'glass'); B.cube(.06, .6, .5, .5 if s > 0 else -.5, 0, .36, 'grey'); B.lathe([(.14, 0), (.14, .3), (.08, .36), (0, .36)], .1, 0, .14, 'z', 14, 'grey'); B.pop()
        # the lower walks along her trunk, railed; the lowest carried out to the forward domed director
        W1 = [(4.1, -5.2), (5.0, -5.0), (5.05, 1.9), (4.75, 4.0), (4.1, 5.0)]; q = [(s*x, z) for x, z in W1]; B.prism(q if s > 0 else q[::-1], 13.72, 13.88, 'grey'); lines_on(B, poly(W1[1:], s), 13.88, every=1.15); [B.loft([[(s*4.1, 13.74, z+k), (s*4.95, 13.74, z+k), (s*4.1, 13.1, z+k)] for k in (-.03, .03)], 'grey', caps=True) for z in (-4.4, -2.2, 0, 2.2)]
        W2 = [(4.1, -1.6), (8.0, -.6), (8.2, 1.4), (7.5, 2.5), (4.1, 5.4)]; q = [(s*x, z) for x, z in W2]; B.prism(q if s > 0 else q[::-1], 11.72, 11.9, 'grey'); lines_on(B, poly(W2[:2], s), 11.9, every=1.1); lines_on(B, poly(W2[3:], s), 11.9, every=1.1); [B.rod((s*x, HR, z), (s*x, 11.8, z), .055, 7, 'grey') for x, z in ((6.9, -.6), (7.0, 2.6), (5.3, 4.1))]
        slats(B, T(s*4.72, 12.9, -1.2) @ RY(s*pi/2), 1.0, .8, 7); slats(B, T(s*4.72, 12.9, -3.4) @ RY(s*pi/2), 1.0, .8, 7)
    # the roof: planked underfoot, its ribbed bulwark, a railed gap and a screen at each after end; the big drum with a shallow crowned top
    R_ = P('Bridge_Roof'); R_.crease = 24; out.append(R_); o = mirror(RG+[]); R_.prism([(x, z) for x, z in o], BR-.16, BR-.01, 'grey'); R_.prism([(x*.99, z) for x, z in o], BR-.012, BR, 'wood', bottom=False); q = [(-x, z) for x, z in RG]; q = RG+q[:-1][::-1]; ribbed(R_, q, BR-.16, 19.92, .6)
    dz = 6.55; r = 2.95; R_.lathe([(r, BR), (r, 21.2), (r+.05, 21.24), (r+.05, 21.36), (r-.02, 21.42), (r*.5, 21.5), (0, 21.53)], 0, 0, dz, 'y', 84, 'grey'); R_.lathe([(r+.01, 21.39), (r*.5, 21.51), (0, 21.54)], 0, 0, dz, 'y', 84, 'slate'); R_.ring(r+.04, .05, 0, BR+.06, dz, 'y', 84, 6, 'grey')
    for i in range(20): R_.push(T(0, 0, dz) @ RY(2*pi*(i+.5)/20)); R_.cube(.08, 2.2, .022, 0, 20.1, r, 'grey'); R_.pop()
    for a in (.5, -.5, 1.9, -1.9): R_.push(T(0, 0, dz) @ RY(a)); R_.box(.62, .9, .1, 0, 19.55, r+.03, .04, 'grey'); R_.lathe([(.24, .08), (.24, .16), (.17, .2), (0, .2)], 0, 19.7, r, 'z', 20, 'dark'); R_.pop()
    for x, z in ((-1.4, 1.5), (.3, -.3), (1.1, -1.1), (1.5, .9)): R_.lathe([(.17, 0), (.14, .1), (.1, .3), (.24, .36), (.24, .5), (.1, .58), (0, .6)], x, 21.48, dz+z, 'y', 16, 'grey'); R_.cube(.3, .12, .12, x, 21.95, dz+z+.18, 'dark')
    for s in (1, -1):
        R_.tube([(s*2.0, 20.9, dz+2.3), (s*2.3, 20.85, dz+2.05), (s*2.9, 20.85, dz+.95), (s*3.1, 20.9, dz+.4)], .03, 5, 'rail'); lines_on(R_, [(s*1.9, 10.3), (s*2.7, 9.9)], BR, every=.5) if False else None
        R_.box(1.1, 1.15, .06, s*3.35, BR+.62, dz-2.2, .02, 'grey', RY(s*.5)); [R_.lathe([(.07, 0), (.05, .55), (.05, .9), (.16, .95), (.16, 1.05), (0, 1.08)], s*x, BR, z, 'y', 12, 'grey') for x, z in ((4.7, 7.4), (4.9, 5.2), (1.5, 10.3))]; fn.big_glasses(R_, s*4.9, BR, 3.4, s*1.3)
        q = [(4.6, -4.6), (6.05, -1.8), (5.15, -.4)]; pl = [(s*3.9, -4.8)]+[(s*x, z) for x, z in q]+[(s*5.1, 1.1), (s*3.9, 1.1)]; R_.prism(pl if s > 0 else pl[::-1], BR-.16, BR, 'grey'); screen(R_, poly(q, s), BR-.16, 20.0, .9, False, .14); lines_on(R_, poly([(5.15, -.35), (5.1, .85)], s), BR, every=.6)
        R_.stairs((s*5.05, BR, -2.0), (s*5.05, 21.55, -3.4), .62)


# ---- the trunk in its stages -------------------------------------------------------------------------------------------------------------------------------------------------
TK = [(3.9, -6.3), (4.7, -5.6), (4.7, -1.6), (4.05, .7), (2.25, 2.8)]
def tower(out):
    A = P('Tower'); A.crease = 24; out.append(A); o = mirror(TK); A.prism(o, HR, 27.0, 'grey', bottom=False)
    for v in (13.0, 16.2, 19.0, 21.55, 23.2, 25.6): A.tube([(x*1.003, v, z*1.003) for x, z in o], .025, 4, 'grey', closed=True)
    for x, z in o: A.cube(.09, 27-HR, .09, x, (HR+27)/2, z, 'grey')
    walls(A, TK[:5], HR, 26.9, 1.5)
    for i, t, y in ((1, .2, 12.2), (1, .2, 15.1), (1, .5, 17.6), (1, .3, 20.3), (1, .8, 20.3), (2, .5, 22.6), (2, .5, 24.9), (1, .35, 24.9), (1, .7, 22.9), (3, .4, 22.7), (3, .7, 24.9), (3, .5, 20.2), (0, .5, 15.0), (0, .5, 22.8)): scut(A, TK[i], TK[i+1], t, y, .18)
    for x, y in ((-2.4, 12.0), (1.6, 12.2), (-1.2, 15.0), (2.6, 15.2), (.6, 18.0), (-2.6, 18.2), (2.2, 20.6), (-1.0, 20.5), (1.2, 23.2), (-2.3, 23.0), (2.9, 25.5), (-.4, 25.5)): A.port(x, y, -6.3, 'z-', .18)
    A.door(.2, HR+.1, -6.3, 'z-', .75, 1.7); A.door(-1.9, 13.9, -6.3, 'z-', .7, 1.7); [doors(A, TK[1], TK[2], y, (.55,), .68, 1.65, (s,)) for s in (1, -1) for y in (BK+.08, BR+.08, 23.6)]; A.tube([(-.9, HR, -6.45), (-.9, 21.4, -6.45)], .09, 8, 'grey'); A.tube([(-.6, HR, -6.42), (-.6, 21.4, -6.42)], .05, 7, 'dark'); [ladder_(A, x, HR, 21.5, -6.32, pi) for x in (1.2,)]
    for s in (1, -1): A.stairs((s*3.9, 13.9, -6.9), (s*3.9, 16.3, -6.9) if False else (s*2.2, 16.3, -6.9), .6) if False else None
    for x, y0 in ((-2.6, HR), (2.4, 13.9), (-2.4, 17.2)): A.push(T(x, 0, -6.35) @ RY(pi)); A.rungs(0, y0, y0+3.4, 0, 'z+', .5, .3, .16); A.pop()
    # the lowest pale stage: a flat skirt round her front, a deep screen round each after corner with a gap for the stair
    S1 = P('Tower_Gallery'); S1.crease = 24; out.append(S1); f = [(4.2, .75), (2.35, 2.95)]; w = mirror([(4.78, -1.5), (4.15, .78), (2.3, 2.9)]); S1.wall(w, lambda x, z: 21.3, lambda x, z: 22.0, .05); S1.tube([(x, 21.3, z) for x, z in w], .04, 5, 'grey')
    q = [(5.1, -6.95), (5.75, -6.3), (5.75, -2.6), (4.75, -2.5)]; fl = mirror([(5.1, -6.95), (5.75, -6.3), (5.75, -2.55), (4.6, -2.45)]); S1.prism(fl, 21.42, 21.58, 'grey'); S1.prism(fl, 21.575, 21.59, 'deck', bottom=False); ring_ = [(4.75, -2.5), (5.75, -2.6), (5.75, -6.3), (5.1, -6.95), (-5.1, -6.95), (-5.75, -6.3), (-5.75, -2.6), (-4.75, -2.5)][::-1]; screen(S1, ring_, 21.4, 22.45, 1.0, False, .14); S1.loft([[(x*e, v, -4.6+(z+4.6)*e2) for x, z in fl] for e, e2, v in ((.84, .7, 20.75), (1, 1, 21.42))], 'grey', caps=False)
    # the middle one: a round front with its ribs, straight sides, a round tub at each after corner
    G = [(5.0, -2.6), (4.85, .9), (4.3, 3.0), (3.4, 4.35), (2.2, 5.15), (1.0, 5.45), (.01, 5.5)]; g = mirror(G); g2 = mirror([(4.4, -7.1), (5.4, -6.4), (5.6, -2.7)]+G[1:]); S1.prism(g2, 23.5, 23.64, 'grey'); S1.prism(g2, 23.635, 23.65, 'deck', bottom=False); S1.loft([[(x*.78, 22.95, z*.72 if z > 0 else z) for x, z in g2], [(x*.97, 23.5, z*.98 if z > 0 else z) for x, z in g2]], 'grey', caps=False)
    ribbed(S1, g, 23.5, 24.85, .52, .2); r0, x0, z0 = 1.35, 5.45, -4.1; aft = [(4.1, -7.15), (-4.1, -7.15)]
    screen(S1, [(-5.1, -5.5), (-4.5, -7.05), (4.5, -7.05), (5.1, -5.5)], 23.5, 24.85, .9, False, .14)
    for s in (1, -1):
        S1.lathe([(.55, 22.85), (r0-.08, 23.42), (r0, 23.5), (r0, 24.9), (r0-.04, 24.95), (r0-.09, 24.9), (r0-.09, 23.66), (0, 23.66)], s*x0, 0, z0, 'y', 48, 'grey'); fn.big_glasses(S1, s*x0, 23.66, z0+.2, s*1.4); S1.box(.8, .8, .5, s*(x0+.3), 24.3, z0-.7, .06, 'grey', RY(s*.5)); LAMPS.append((s*4.9, 23.66, -6.0, s))
        for x, z, a in ((1.9, 4.3, .4), (3.4, 2.9, .9)): S1.push(T(s*x, 23.65, z) @ RY(s*a)); S1.box(.66, 1.05, .1, .0, .62, -.28, .05, 'grey'); S1.box(.6, .12, .55, 0, .5, 0, .04, 'grey'); S1.lathe([(.07, 0), (.07, .46)], 0, 0, 0, 'y', 10, 'grey'); S1.pop()
        fn.big_glasses(S1, s*.9, 23.65, 4.6, s*.2); target_post(S1, s*4.2, 23.65, 1.4, s*1.2); stand_box(S1, s*3.0, 23.65, 3.4, s*.8); S1.door(s*1.3, 23.7, 2.82, 'z+', .62, 1.6); S1.rod((s*1.9, 23.6, 3.2), (s*1.9, 26.0, 3.2), .07, 8, 'grey')
        # a sound signal's trumpet under each bow, the yards, one short ahead and one long abaft, their lifts and footropes
        for y, z, x in ((22.95, 4.3, 2.9), (22.0, 2.4, 3.4)): S1.push(T(s*x, y, z) @ RY(s*.5)); S1.lathe([(.05, -.6), (.06, .5), (.1, .8), (.2, 1.0), (.4, 1.14), (.42, 1.16), (.36, 1.14), (0, .9)], 0, 0, 0, 'z', 22, 'dark'); S1.pop()
        S1.lathe([(0, 0), (.06, 0), (.12, 2.0), (.14, 4.2), (.14, 5.2), (0, 5.2)], *(s*7.5, 26.0, 4.3), 'z', 10, 'grey') if False else S1.tube([(s*4.3, 25.5, 1.2), (s*6.0, 25.78, 2.9), (s*7.5, 26.0, 4.3)], .08, 8, 'grey'); S1.lathe([(.09, 0), (.09, .22), (.03, .3), (.018, 1.9), (0, 1.9)], s*7.5, 26.0, 4.3, 'y', 8, 'grey')
        S1.tube([(s*4.5, 25.85, -4.6), (s*8.4, 26.15, -6.2), (s*12.4, 26.4, -7.8)], .11, 10, 'grey'); S1.lathe([(.17, 0), (.17, .8), (.13, .9)], s*4.5, 25.85, -4.6, 'x' if s > 0 else '-x', 14, 'grey'); S1.lathe([(.09, 0), (.09, .22), (.03, .3), (.018, 2.1), (0, 2.1)], s*12.4, 26.4, -7.8, 'y', 8, 'grey'); stay(S1, (s*12.2, 26.45, -7.7), (s*4.2, 29.9, -5.0)); stay(S1, (s*7.4, 26.05, 4.2), (s*3.0, 28.8, 1.0)); [stay(S1, (s*lerp(4.9, 12.2, t), lerp(25.85, 26.36, t)-.0, lerp(-4.8, -7.7, t)), (s*lerp(4.9, 12.2, t+.13), lerp(25.4, 25.9, t), lerp(-4.8, -7.7, t+.13))) for t in (.1, .25, .4, .55, .7, .85)]
    # the top one: a smooth deep bulwark, its front in a shallow wave, square cheeks abaft; the directors' platform inside it
    W = [(4.1, -6.95), (5.15, -6.3), (5.2, -2.6), (5.15, -2.5), (5.1, .7), (4.75, 1.7), (3.9, 2.15), (3.0, 2.5), (2.3, 3.25), (1.2, 3.5), (.01, 3.55)]; q = mirror(W); S1.prism(q, 26.0, 26.14, 'grey'); S1.prism(q, 26.135, 26.15, 'deck', bottom=False); e = q+[q[0]]
    S1.wall(q, lambda x, z: 26.0, lambda x, z: 27.2, .06, closed=True); S1.tube([(x, 27.2, z) for x, z in q], .06, 7, 'grey', closed=True); S1.tube([(x, 26.02, z) for x, z in q], .05, 6, 'grey', closed=True); [S1.cube(.1, 1.15, .1, s*x, 26.6, z, 'grey') for s in (1, -1) for x, z in ((5.17, -2.55), (5.15, -6.3), (4.1, -6.95))]; S1.loft([[(x*.8, 25.4, z*.8) for x, z in q], [(x*.98, 26.0, z*.98) for x, z in q]], 'grey', caps=False)
    for s in (1, -1):
        S1.push(T(s*4.98, 26.6, 1.2) @ RY(s*1.1)); S1.box(.3, .85, .07, 0, 0, .08, .02, 'dark'); S1.lathe([(.09, .1), (.09, .15), (0, .16)], 0, .24, 0, 'z', 12, 'red'); S1.lathe([(.09, .1), (.09, .15), (0, .16)], 0, -.02, 0, 'z', 12, 'glass'); S1.pop()
        for x, z, a in ((3.9, .4, 1.0), (4.1, -4.6, 1.8), (1.4, 2.8, .2)): fn.big_glasses(S1, s*x, 26.15, z, s*a)
        ready_box(S1, s*4.5, 26.15, -2.6, 1.0, .8, .4, s*pi/2)


def front_(p, o, y0, y1, foot, z0, drop=.35, lid=.03):
    "a director's house on its roller path: flat plates, butt straps at the corners"
    k = lambda e, y: [(x*e, y, z0+(z-z0)*e) for x, z in o]; p.loft([k(foot, y0-drop), k(1, y0)], 'grey', caps=True); p.prism(o, y0, y1, 'grey', bottom=False); p.prism(k(1.012, 0) and [(x*1.012, z0+(z-z0)*1.012) for x, z in o], y1-.06, y1+lid, 'grey'); p.tube(k(1.006, y0+.02), .035, 5, 'grey', closed=True)
    for a, c in zip(o, o[1:]+[o[0]]):
        p.cube(.07, y1-y0, .07, a[0], (y0+y1)/2, a[1], 'grey')
        if math.dist(a, c) > 1.4: w = math.atan2(-(c[1]-a[1]), c[0]-a[0]); p.push(T((a[0]+c[0])/2, (y0+y1)/2, (a[1]+c[1])/2) @ RY(w)); p.cube(.06, y1-y0-.1, .03, 0, 0, 0, 'grey'); p.pop()


def arches(p, w, n, y0, z0, d, h):
    "the row of curved hoods over a director's eyes: a quarter round in ribs, dark between"
    q = [(z0+d*math.sin(a), y0+h*math.cos(a)) for a in [pi/2*i/9 for i in range(10)]]; g = w/n
    p.loft([[(x, y0, z0-.2)]+[(x, v, z) for z, v in q] for x in (-w/2, w/2)], 'slate', caps=True)
    for i in range(n+1): x = -w/2+g*i; p.loft([[(x+k, y0, z0-.25)]+[(x+k, y0+(v-y0)*1.05, z0+(z-z0)*1.08) for z, v in q] for k in (-.07, .07)], 'grey', caps=True)
    for i in range(n): p.cube(g*.55, .05, .16, -w/2+g*(i+.5), q[6][1]+.05, q[6][0]+.02, 'grey')


def tower_top(out):
    D_ = P('Tower_Top'); D_.crease = 18; out.append(D_); z0 = -1.9
    D_.lathe([(3.5, 26.1), (3.5, 26.9), (3.62, 26.95), (3.62, 27.12), (3.3, 27.16), (3.3, 27.5), (0, 27.5)], 0, 0, z0, 'y', 84, 'grey'); [(D_.push(T(0, 0, z0) @ RY(2*pi*i/36)), D_.loft([[(k, 27.14, 3.3), (k, 27.45, 3.3), (k, 27.14, 3.55)] for k in (-.03, .03)], 'grey', caps=True), D_.pop()) for i in range(36)]
    # the lower director, for her main guns: a broad house, the slatted box of its radar across its front, arched hoods over, square ears each with a long pale arm
    o = mirror([(2.3, -5.2), (3.35, -4.3), (3.55, -1.2), (2.6, 1.0), (1.9, 1.55)]); front_(D_, o, 27.75, 29.9, .93, z0); D_.push(T(0, 0, 0)); arches(D_, 3.4, 4, 29.0, .75, .95, 1.15)
    D_.box(3.9, 1.65, .75, 0, 28.55, 2.0, .03, 'dark'); [D_.beam((-1.97, v, 2.4), (1.97, v, 2.4), .09, .1, 'grey') for v in (27.75, 28.08, 28.41, 28.74, 29.07, 29.36)]; [D_.beam((x, 27.72, 2.4), (x, 29.4, 2.4), .09, .12, 'grey') for x in (-1.95, -.98, 0, .98, 1.95)]; [D_.beam((s*1.95, v, 1.62), (s*1.95, v, 2.38), .06, .08, 'grey') for s in (1, -1) for v in (27.76, 28.3, 28.85, 29.38)]; D_.pop()
    for s in (1, -1):
        D_.cube(1.1, 2.15, 1.75, s*3.95, 28.95, -4.0, 'grey'); [D_.cube(1.14, .05, 1.79, s*3.95, v, -4.0, 'grey') for v in (27.9, 30.02)]; D_.cube(.04, .9, .9, s*4.52, 28.9, -4.0, 'dark'); rf_arm(D_, s*4.45, s*7.3, 28.95, -4.0, .24); D_.lathe([(.05, 0), (.03, .5), (0, .55)], s*7.3, 28.95, -4.0, 'x' if s > 0 else '-x', 8, 'white'); D_.loft([[(s*4.5, 28.0, -4.0+k), (s*5.7, 28.1, -4.0+k), (s*5.7, 28.45, -4.0+k), (s*4.5, 29.6, -4.0+k)] for k in (-.34, -.28)], 'grey', caps=True)
        D_.push(T(s*3.5, 28.75, -2.3) @ RY(s*1.5)); D_.box(.8, 1.9, .07, 0, 0, .03, .03, 'grey'); D_.box(.64, 1.72, .06, 0, 0, .07, .02, 'grey'); D_.lathe([(.14, .1), (.14, .14), (0, .15)], 0, .5, 0, 'z', 14, 'dark'); D_.lathe([(.11, .1), (.11, .2), (0, .22)], 0, -.45, 0, 'z', 12, 'brass'); D_.pop()
        for z, v in ((-.6, 29.6), (-1.1, 28.0)): D_.lathe([(0, -.1), (.16, -.06), (.17, .1), (0, .16)], s*3.5, v, z, 'x' if s > 0 else '-x', 14, 'white')
        D_.tube([(s*2.1, 29.15, 1.5), (s*3.1, 29.55, .1), (s*3.6, 29.62, -1.0)], .05, 6, 'grey'); ladder_(D_, s*3.58, 27.5, 30.0, -3.2, s*pi/2, .36)
    w = mirror([(2.4, -5.3), (4.55, -4.85), (4.55, -3.1), (3.5, -2.2), (3.4, -.4), (2.3, .9)]); D_.prism(w, 29.94, 30.0, 'deck'); lines_on(D_, [(2.4, -5.25), (4.5, -4.8), (4.5, -3.1), (3.5, -2.2), (3.35, -.4)], 30.0, every=.9); lines_on(D_, [(-2.4, -5.25), (-4.5, -4.8), (-4.5, -3.1), (-3.5, -2.2), (-3.35, -.4)][::-1], 30.0, every=.9)
    # the upper one, for her light battery: smaller, rounder, three hoods over dark lights, short arms; the neck the radar stands on
    z1 = -2.35; D_.lathe([(2.75, 29.98), (2.75, 30.3), (2.6, 30.36), (2.25, 30.4), (2.25, 30.75), (2.05, 30.8), (0, 30.8)], 0, 0, z1, 'y', 64, 'grey'); o = mirror([(1.7, -5.1), (2.6, -4.3), (2.75, -2.0), (2.0, -.1), (1.45, .55)]); front_(D_, o, 31.1, 33.1, .8, z1, .36); arches(D_, 2.7, 3, 32.1, .0, .85, 1.0); D_.lathe([(1.9, 33.1), (1.9, 33.3), (1.7, 33.36), (0, 33.4)], 0, 0, z1, 'y', 56, 'grey')
    for s in (1, -1):
        D_.cube(.9, 1.6, 1.3, s*2.85, 32.15, -4.1, 'grey'); D_.cube(.94, .05, 1.34, s*2.85, 32.95, -4.1, 'grey'); rf_arm(D_, s*3.25, s*4.9, 32.25, -4.1, .19, 'dark'); D_.push(T(s*2.72, 32.05, -2.9) @ RY(s*1.55)); D_.box(.7, 1.7, .06, 0, 0, .03, .03, 'grey'); D_.lathe([(.12, .05), (.12, .1), (0, .11)], 0, .45, 0, 'z', 12, 'dark'); D_.lathe([(.14, .05), (.14, .14), (0, .16)], 0, -.45, 0, 'z', 12, 'brass'); D_.pop()
        for z, v in ((-.9, 32.5), (-.45, 32.3), (-1.7, 32.85)): D_.lathe([(0, -.1), (.15, -.06), (.16, .12), (0, .18)], s*lerp(2.1, 2.7, (-z-.3)/1.4), v, z, 'x' if s > 0 else '-x', 14, 'white')
        D_.box(.5, .62, .4, s*.75, 31.75, .78, .05, 'grey', RY(s*.3)); D_.box(.4, .5, .3, s*.2, 31.55, .85, .04, 'grey'); ladder_(D_, s*2.6, 30.8, 33.2, -3.6, s*pi/2, .36); D_.beam((s*.8, 30.0, 2.0) if False else (s*1.0, 31.1, .3), (s*1.5, 31.1, .3), .1, .1, 'grey')
    lines_on(D_, [(1.75*math.sin(a), z1-1.75*math.cos(a)) for a in [lerp(-2.2, 2.2, i/12) for i in range(13)]], 33.36, every=.8)
    Q = P('Radar'); Q.crease = 26; out.append(Q); Q.lathe([(.72, 33.3), (.72, 34.3), (.95, 34.45), (1.0, 34.62)], 0, 0, z1, 'y', 32, 'grey'); pl = mirror([(.55, -4.6), (.85, -3.6), (1.2, -2.6), (.9, .3), (.4, 1.0)]); Q.prism(pl, 34.6, 34.74, 'grey'); lines_on(Q, mirror([(.5, -3.2), (1.1, -2.6), (.85, .2), (.38, .9)]), 34.74, every=.8)
    for s in (1, -1): Q.beam((s*.2, 34.68, .2), (s*.7, 34.74, 2.9), .09, .09, 'grey'); Q.lathe([(.05, 0), (.05, .2), (.015, .26), (.012, .5), (0, .5)], s*.7, 34.74, 2.9, 'y', 8, 'grey'); Q.beam((s*.3, 34.68, -3.8), (s*1.1, 34.7, -5.6), .07, .07, 'grey')
    # the air search aerial: a tall sheet of mesh bent round a level axis, framed, two horns of its feed reaching before it
    zc, yc = -.2, 37.2; Q.lathe([(.3, 34.7), (.22, 34.95), (.2, 35.4), (.3, 35.5), (.3, 35.75), (0, 35.78)], 0, 0, zc-.4, 'y', 20, 'grey'); f = lambda x, t: (x, yc+1.32*t, zc-.25+.2*t*t+.75*max(0, (abs(t)-.55)/.45)**2); n, m = 14, 12; V = [f(lerp(-2.1, 2.1, i/n), lerp(-1, 1, j/m)) for j in range(m+1) for i in range(n+1)]
    F = [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(m) for i in range(n)]; Q.add(V, F, 'grey'); Q.add([(x, y, z-.012) for x, y, z in V], [q[::-1] for q in F], 'grey')
    for j in range(0, m+1, 2): Q.tube([f(lerp(-2.1, 2.1, i/n), lerp(-1, 1, j/m)) for i in range(n+1)], .035 if 0 < j < m else .06, 5, 'grey')
    for i in range(0, n+1, 2): Q.tube([f(lerp(-2.1, 2.1, i/n), lerp(-1, 1, j/m)) for j in range(m+1)], .03 if 0 < i < n else .06, 5, 'grey')
    for s in (1, -1): [Q.rod(f(s*1.9, t), (s*.3, yc+.1*t, zc+1.15), .035, 5, 'grey') for t in (-.95, .95)]; Q.rod((s*.9, yc-.9, zc-.3), (s*.1, 35.6, zc-.5), .05, 6, 'grey')
    Q.box(.9, .26, .3, 0, yc, zc+1.2, .04, 'dark')
    # the pole mast: a light pole stepped on the platform's after end, its yard, peg ladder, whip aerials and little drums on arms
    zf = -4.2; M_ = P('Foremast'); M_.crease = 40; out.append(M_); M_.lathe([(.26, 33.9), (.26, 34.9), (.2, 35.0), (.18, 40.2), (.13, 41.9), (.16, 41.95), (.16, 42.1), (.03, 42.2), (.015, 44.4), (0, 44.4)], 0, 0, zf, 'y', 18, 'grey'); M_.beam((-2.0, 40.2, zf), (2.0, 40.2, zf), .1, .12, 'grey'); [M_.tube([(-.16, v, zf-.19), (-.16, v, zf-.33), (.16, v, zf-.33), (.16, v, zf-.19)], .012, 4, 'rail') for v in [35.1+.34*i for i in range(19)]]
    for s in (1, -1): M_.lathe([(.06, 0), (.06, .2), (.11, .24), (.11, .44), (0, .46)], s*1.95, 40.25, zf, 'y', 10, 'grey'); M_.rod((s*1.9, 40.2, zf), (0, 41.6, zf), .018, 4, 'rail'); M_.rod((s*.3, 40.2, zf-.3), (s*.3, 41.5, zf-.3), .02, 4, 'rail'); stay(M_, (s*1.2, 40.15, zf), (s*.25, 37.0, zf))
    for v in (34.3, 36.1): M_.beam((0, v, zf-.15), (0, v+.02, zf-1.9), .06, .06, 'grey'); M_.beam((-.55, v+.06, zf-1.55), (.55, v+.06, zf-1.55), .05, .05, 'grey'); [M_.lathe([(0, -.14), (.12, -.1), (.12, .1), (0, .14)], s*.5, v+.24, zf-1.55, 'z', 12, 'grey') for s in (1, -1)]; M_.rod((0, v+.9, zf-.15), (0, v+.02, zf-1.7), .02, 4, 'rail')
    M_.lathe([(.16, -.1), (.16, .1), (0, .12)], .0, 38.3, zf+.3, 'z', 12, 'dark')


# ---- mast and funnel in one -------------------------------------------------------------------------------------------------------------------------------------------------------
HM = [(3.6, -31.0), (5.0, -29.6), (5.3, -27.2), (5.3, -20.4), (4.3, -18.2), (1.6, -18.0)]                          # the house they stand on
FA = [((17.1, -23.6), (17.1, -30.3), 2.75), ((19.2, -23.8), (18.7, -31.3), 2.5), ((21.9, -24.3), (19.95, -32.3), 2.4), ((24.95, -26.4), (20.95, -33.2), 2.34)]   # the funnel: fore edge, after edge, half breadth
def mack(out):
    A = P('Mast_House'); A.crease = 24; out.append(A); lo = [(x*.87, z) for x, z in HM]; A.prism(mirror(lo), HR, 13.3, 'grey', top=False, bottom=False); A.prism(mirror(HM), 13.1, 17.1, 'grey'); A.tube([(x*1.002, 13.12, z) for x, z in mirror(HM)], .05, 5, 'grey', closed=True); A.prism(outset(mirror(HM), .1, True), 17.06, 17.16, 'deck'); walls(A, HM, 13.15, 17.0, 1.6); walls(A, lo, HR, 13.1, 1.6)
    lines_on(A, [(x*.98, z) for x, z in HM[:4]], 17.16, every=1.1); lines_on(A, [(-x*.98, z) for x, z in HM[:4]][::-1], 17.16, every=1.1); A.cube(8.6, .9, .03, 0, 14.5, -31.02, 'grey') if False else None
    for s in (1, -1):
        for i, t, y, w, h in ((2, .1, 12.0, 1.0, 1.3), (2, .3, 12.0, 1.0, 1.3), (2, .55, 12.0, 1.0, 1.3), (1, .5, 12.2, 1.1, 1.2)): x, z, a = wallspot(lo[i], lo[i+1], t); slats(A, T(s*(x+.01), y, z) @ RY(s*a), w, h, 7)
        for i, t, y in ((2, .2, 16.0), (2, .55, 16.0), (2, .82, 15.2), (3, .5, 15.6), (0, .5, 15.6), (3, .5, 12.2), (4, .5, 15.0)): scut(A, HM[i], HM[i+1], t, y, .17, (s,))
        doors(A, lo[2], lo[3], HR+.08, (.82,), .7, 1.65, (s,)); doors(A, lo[3], lo[4], HR+.08, (.5,), .7, 1.65, (s,)); doors(A, lo[0], lo[1], HR+.08, (.5,), .6, 1.65, (s,)); x, z, a = wallspot(HM[2], HM[3], .35); A.push(T(s*x, 16.2, z) @ RY(s*a)); A.box(1.3, .4, .08, 0, 0, .02, .03, 'dark'); A.pop(); A.tube([(s*4.95, HR, -22.6), (s*5.0, 17.0, -22.6)], .06, 7, 'grey'); A.tube([(s*2.4, 13.2, -18.1), (s*2.4, 16.9, -18.1)], .05, 7, 'grey')
        [A.cube(.14, 1.25, .4, s*(5.02), 12.3, z, 'dark') for z in ()]; A.port(s*1.8, 15.2, -31.0, 'z-', .18); A.port(s*2.6, 12.0, -31.0, 'z-', .18); A.tube([(s*1.0, HR, -31.1), (s*1.0, 17.0, -31.1)], .07, 7, 'grey'); A.tube([(s*1.3, 13.0, -31.1), (s*1.3, 17.0, -31.1)], .05, 7, 'grey')
    # the mast's column: a flare at its foot, a plain round trunk, the ring under its head, the grey director turning on it
    M_ = P('Funnel'); M_.crease = 34; out.append(M_); r = 2.85; M_.lathe([(2.95, 17.1), (2.95, 17.35), (r, 17.5), (r, 23.3)], 0, 0, ZM, 'y', 76, 'grey'); [M_.ring(q+.01, .022, 0, v, ZM, 'y', 76, 4, 'grey') for q, v in ((r, 18.6), (r, 20.4), (r, 22.0))]
    for i in range(12): M_.push(T(0, 0, ZM) @ RY(2*pi*(i+.5)/12)); M_.cube(.09, 3.4, .024, 0, 21.6, r, 'grey'); M_.pop()
    for a in (.35, -.35, 1.2, -1.2, 2.0): M_.push(T(0, 0, ZM) @ RY(a)); M_.cube(.3, 1.2, .05, 0, 21.0, r, 'dark') if abs(a) < .5 else M_.port(0, 22.6, r, 'z+', .17); M_.pop()
    M_.lathe([(r, 23.0), (3.1, 23.25), (3.42, 23.5), (3.5, 23.6), (3.5, 24.7), (3.44, 24.76), (3.38, 24.7), (3.38, 23.75), (0, 23.75)], 0, 0, ZM, 'y', 84, 'grey'); D = P('Mast_Director'); D.crease = 20; out.append(D)
    rr_ = 2.95; o = [(rr_*math.sin(a), ZM-rr_*math.cos(a)) for a in [lerp(-2.45, 2.45, i/22) for i in range(23)]]+[]; D.lathe([(2.6, 23.75), (2.6, 24.2), (0, 24.2)], 0, 0, ZM, 'y', 60, 'grey'); D.prism(o, 24.2, 26.15, 'grey', bottom=True); D.prism([(x*1.012, ZM+(z-ZM)*1.012) for x, z in o], 26.1, 26.22, 'grey'); D.prism([(x*.98, ZM+(z-ZM)*.98) for x, z in o], 26.21, 26.23, 'slate', bottom=False)
    for i in range(1, 22, 3): a = lerp(-2.45, 2.45, i/22); D.push(T(0, 0, ZM) @ RY(pi-a)); D.cube(.08, 1.9, .025, 0, 25.2, rr_, 'grey'); D.pop()
    zf = o[0][1]; hoods(D, T(0, 25.2, zf+.05), 3.5, 4, .75, .55); D.box(3.5, .5, .2, 0, 24.75, zf+.08, .04, 'grey')
    for s in (1, -1):
        rf_arm(D, s*2.75, s*4.55, 25.25, ZM-.3, .17); D.box(.25, .75, .8, s*2.85, 25.25, ZM-.3, .05, 'grey'); D.push(T(0, 25.0, ZM) @ RY(s*2.2)); D.box(.66, 1.5, .07, 0, 0, rr_+.01, .03, 'grey'); D.lathe([(.14, 0), (.14, .05), (0, .06)], 0, .35, rr_+.03, 'z', 12, 'dark'); D.pop()
        for a in (1.0, 2.75): D.push(T(0, 25.55, ZM) @ RY(s*a)); D.lathe([(.2, -.05), (.2, .1), (.14, .14), (0, .14)], 0, 0, rr_, 'z', 16, 'dark'); D.pop()
        D.lathe([(.26, 0), (.26, .2), (.14, .3), (.14, .5), (0, .54)], s*1.8, 26.2, ZM+1.0, 'y', 16, 'grey')
        # the sponsons: a round tub thrown out on each bow of the column, a small fire director in it, its walk round the front
        x, y, z = s*4.25, 20.9, ZM+1.5; M_.lathe([(.35, y-1.5), (.8, y-.6), (1.2, y-.12), (1.25, y), (1.25, y+1.2), (1.2, y+1.24), (1.16, y+1.2), (1.16, y+.06), (0, y+.06)], x, 0, z, 'y', 44, 'grey'); M_.loft([[(s*2.2, y-.1, z-.9), (s*4.2, y-.1, z-.9), (s*4.2, y-.25, z-.9), (s*2.2, y-1.5, z-.5)], [(s*2.2, y-.1, z+.9), (s*4.2, y-.1, z+.9), (s*4.2, y-.25, z+.9), (s*2.2, y-1.5, z+.5)]], 'grey', caps=True)
        M_.lathe([(.5, y), (.5, y+.9), (.62, y+1.0), (.62, y+1.15), (0, y+1.2)], x, 0, z, 'y', 24, 'grey'); M_.push(T(x, y+1.15, z) @ RY(s*1.1)); M_.box(1.15, 1.15, 1.1, 0, .6, 0, .12, 'grey'); M_.box(.7, .3, .7, 0, 1.3, -.05, .08, 'grey'); M_.lathe([(.62, 0), (.62, .1), (.5, .16), (.2, .1), (0, .1)], 0, .62, .6, 'z', 30, 'dark'); M_.tube([(.6*math.cos(t), .62+.6*math.sin(t), .74) for t in [2*pi*i/20 for i in range(20)]], .02, 4, 'rail', closed=True); [M_.rod((0, .62, .9), (.6*math.cos(t), .62+.6*math.sin(t), .74), .015, 4, 'rail') for t in (.5, 2.1, 3.7, 5.2)]; M_.box(.24, .5, .5, .7, .55, 0, .05, 'grey'); M_.pop()
        M_.tube([(s*3.0, 20.2, ZM+2.4), (s*3.3, 20.6, ZM+2.9), (s*2.4, 20.6, ZM+3.7)], .05, 6, 'dark')
    w = [(3.75*math.sin(a), ZM+3.75*math.cos(a)) for a in [lerp(.62, -.62, i/10) for i in range(11)]]; M_.prism([(2.6, ZM+1.2)]+w+[(-2.6, ZM+1.2)], 20.75, 20.88, 'grey'); lines_on(M_, w, 20.88, every=.8)
    for a in (.3, -.3): M_.push(T(0, 0, ZM) @ RY(a)); M_.loft([[(k, 20.76, 2.8), (k, 20.76, 3.7), (k, 20.0, 2.8)] for k in (-.04, .04)], 'grey', caps=True); M_.pop()
    # the funnel: flat sides with their edges eased, thrown over aft; black over its shoulder and round the lip, a square mouth barred across
    ring = lambda k, e=0.0, n=5, f=None: fr_(FA[k], e, n)
    def fr_(S, e, n):
        (ya, za), (yb, zb), w = S; a, b = Vector((0, ya, za)), Vector((0, yb, zb)); u = a-b; hl = u.length/2; u.normalize(); c = (a+b)/2; return [(x, c.y+u.y*t, c.z+u.z*t) for x, t in rr(w+e, hl+e, .55, n)]
    R = [ring(k) for k in range(4)]; M_.loft(R[:3], 'grey', caps=False); mid = [tuple(lerp(a, b, .34) for a, b in zip(p, q)) for p, q in zip(R[2], R[3])]; M_.loft([R[2], mid], 'grey', caps=False); M_.loft([mid, R[3]], 'black', caps=False); [M_.tube(q, .025, 4, 'grey', closed=True) for q in (R[1], R[2])]; M_.tube(mid, .04, 5, 'black', closed=True)
    (ya, za), (yb, zb), w = FA[3]; a, b = Vector((0, ya, za)), Vector((0, yb, zb)); u = a-b; hl = u.length/2; u.normalize(); c = (a+b)/2; N = Vector((1, 0, 0)).cross(u); N = N if N.y > 0 else -N; at = lambda x, t, o=0.0: tuple(c+u*t+N*o+Vector((x, 0, 0)))
    lip = [at(x, t, .0) for x, t in rr(w+.16, hl+.16, .2, 3)]; M_.tube(lip, .11, 6, 'black', closed=True); M_.loft([[at(x, t, .02) for x, t in rr(w-.05, hl-.05, .3, 3)], [at(x, t, -1.1) for x, t in rr(w-.05, hl-.05, .3, 3)]], 'black', caps=True)
    top = -hl+2*hl*.64; M_.add([at(-w, top, .05), at(w, top, .05), at(w, hl, .05), at(-w, hl, .05)], [(0, 1, 2, 3)], 'black'); M_.add([at(-w, top, .04), at(w, top, .04), at(w, hl, .04), at(-w, hl, .04)], [(3, 2, 1, 0)], 'black'); M_.beam(at(-w-.1, top, .08), at(w+.1, top, .08), .16, .2, 'black')
    for x in (-1.55, -.5, .5, 1.55): M_.beam(at(x, -hl+.1, .08), at(x, top, .08), .1, .16, 'black')
    for i in range(1, 6): t = lerp(-hl+.1, top, i/6); M_.beam(at(-w+.1, t, .1), at(w-.1, t, .1), .1, .14, 'black')
    for q in (.27, .74):
        for e, r_, m in ((.9, .07, 'dark'), (.55, .05, 'grey')): t = lerp(-hl, top, q); M_.tube([at(k*w*.62*e, t+j*.72*e, .2) for k, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))], r_, 4, m, closed=True)
    for s in (1, -1): M_.rail([at(s*(w+.1), t, .06) for t in (-hl, -hl/2, 0, hl/2, hl)], .75, 2, 1.1); M_.tube([at(s*(w+.03), t, -.5) for t in (-hl+.2, hl-.3)], .04, 5, 'black')
    M_.rail([at(x, -hl-.05, .06) for x in (-w, 0, w)], .75, 2, 1.1)
    for s in (1, -1):                                                                # straps up her after side, the three bent pipes up over the column's ring on to her shoulder
        for x in (.5, 1.35, 2.0): M_.tube([(s*x, FA[k][1][0]-.02, FA[k][1][1]-.04) for k in (0, 1, 2, 3)], .05, 6, 'grey')
        for k in range(3): x = 2.95+.2*k; M_.tube([(s*(r*.0+2.75+.0*k), 20.6, ZM-1.1-.26*k), (s*2.95, 22.9, ZM-1.1-.26*k), (s*(3.5+.12), 23.6, ZM-.9-.3*k), (s*(3.5+.12), 24.35, ZM-1.25-.32*k), (s*3.0, 24.55, ZM-2.7-.34*k), (s*2.55, 24.75, ZM-4.0-.34*k), (s*2.3, 25.55, ZM-5.2-.34*k), (s*2.1, 25.75, ZM-6.0-.34*k), (s*1.3, 25.5, ZM-6.3-.34*k)], .1, 9, 'grey')
        for z in (ZM-4.3, ZM-6.1): M_.box(.66, .7, .55, s*1.45, 25.55+(0 if z > -26 else -.2), z, .05, 'grey'); M_.lathe([(.12, -1.0), (.12, -.3)], s*1.45, 25.55, z, 'y', 10, 'grey')
        M_.door(s*2.52, 17.25, -26.5, 'x+' if s > 0 else 'x-', .65, 1.6); ladder_(M_, s*2.5, 17.2, 21.0, -28.0, s*pi/2); M_.tube([(s*2.62, 17.2, -25.0), (s*2.5, 19.2, -25.1), (s*2.42, 21.6, -25.6)], .07, 7, 'grey')
    # the after mast: a pale pole on the director's head, a lattice stay abaft it, the radars' platform with a dish and a wheel, the yard, the head's basket
    K = P('Mainmast'); K.crease = 36; out.append(K); z = ZM-.3; yt = 40.0; K.lathe([(1.5, 26.2), (1.5, 26.45), (1.3, 26.5), (.42, 26.6), (.42, 29.0), (.3, 29.2), (.27, 34.6), (.2, 38.6), (.18, 39.3), (0, 39.3)], 0, 0, z, 'y', 24, 'grey'); [K.tube([(-.17, v, z-.3), (-.17, v, z-.5), (.17, v, z-.5), (.17, v, z-.3)], .013, 4, 'rail') for v in [26.8+.34*i for i in range(35)]]
    pl = mirror([(.4, z-3.2), (.95, z-2.6), (1.0, z-1.0), (.7, z+1.6), (.3, z+2.1)]); K.prism(pl, 28.4, 28.55, 'grey'); lines_on(K, mirror([(.36, z-3.1), (.9, z-2.5), (.95, z-1.0), (.66, z+1.5), (.28, z+2.0)]), 28.55, every=.75); [K.loft([[(k, 28.42, z-.2), (k, 28.42, z-2.8), (k, 27.3, z-.3)] for k in (x-.03, x+.03)], 'grey', caps=True) for x in (-.3, .3)]
    K.push(T(.35, 30.7, z-.9) @ RY(.55)); K.lathe([(0, -.02), (.5, .03), (.95, .2), (1.15, .42), (1.18, .42), (.95, .14), (.5, -.06), (0, -.12)], 0, 0, 0, 'z', 36, 'grey'); [K.rod((1.1*math.cos(t), 1.1*math.sin(t), .4), (0, 0, 1.15), .02, 4, 'grey') for t in (.5, 2.6, 4.7)]; K.lathe([(.1, 1.0), (.1, 1.25), (0, 1.27)], 0, 0, 0, 'z', 12, 'dark'); K.pop(); K.lathe([(.28, 28.5), (.2, 28.9), (.14, 29.6), (.2, 30.6)], .35, 0, z-1.1, 'y', 14, 'grey')
    K.push(T(0, 30.7, z-2.75) @ RY(2.6)); [K.ring(q, .028, 0, 0, .3*(q/1.1)**2, 'z', 32, 5, 'grey') for q in (1.15, .78, .4)]; [K.tube([(q*math.cos(t), q*math.sin(t), .3*(q/1.1)**2) for q in (0, .4, .78, 1.15)], .02, 4, 'grey') for t in [2*pi*i/12 for i in range(12)]]; K.rod((0, 0, 0), (0, 0, .95), .04, 6, 'dark'); K.pop(); K.lathe([(.55, 28.5), (.2, 29.7), (.16, 30.7), (0, 30.75)], 0, 0, z-2.6, 'y', 4, 'dark'); K.box(.4, .4, .5, 0, 30.6, z-2.5, .06, 'dark')
    K.beam((-2.37, 34.2, z), (2.37, 34.2, z), .1, .12, 'grey'); [K.rod((s*2.3, 34.2, z), (0, 35.8, z-3.2), .03, 5, 'rail') for s in (1, -1)]; K.beam((0, 34.25, z), (0, 35.8, z-3.3), .09, .09, 'grey'); K.rod((0, 38.0, z), (0, 35.8, z-3.3), .018, 4, 'rail')
    bk = [(.55*math.cos(2*pi*i/8), .55*math.sin(2*pi*i/8)) for i in range(8)]; K.tube([(x*.7, 37.7, z+y) for x, y in [(a*.8, b*.8) for a, b in bk]], .03, 5, 'grey', closed=True); K.tube([(x, 38.6, z+y) for x, y in bk], .03, 5, 'grey', closed=True); [K.rod((x*.56, 37.7, z+y*.8), (x, 38.6, z+y), .018, 4, 'rail') for x, y in bk]; K.lathe([(.14, 39.2), (.12, 39.6), (.3, 39.7), (.3, 40.0), (.1, 40.1), (0, 40.12)], 0, 0, z, 'y', 14, 'grey'); K.rod((0, 39.0, z-.3), (0, 41.3, z-.7), .016, 4, 'rail')
    for s in (1, -1): K.lathe([(.05, 0), (.05, .2), (.1, .24), (.1, .42), (0, .44)], s*2.3, 34.25, z, 'y', 8, 'grey'); K.ring(.28, .02, s*.9, 29.2, z+1.5, 'z', 18, 4, 'rail')


# ---- the domed directors on their pillars, the cranes, her boats ------------------------------------------------------------------------------------------------------------------
PF, PA, CR = (9.1, 1.2), (7.35, -20.6), (7.6, -3.6)
def waist(out):
    W = P('Directors'); W.crease = 30; out.append(W); C_ = P('Cranes'); C_.crease = 30; out.append(C_); B = P('Boats'); B.crease = 40; out.append(B)
    for s in (1, -1):
        x, z = PF; W.lathe([(.82, UD-.1), (.82, UD+.1), (.72, UD+.2), (.72, 10.6), (.85, 11.3), (1.35, 11.7), (1.45, 11.85), (1.45, 12.15), (1.3, 12.2), (0, 12.2)], s*x, 0, z, 'y', 40, 'grey'); W.ring(.74, .03, s*x, 9.8, z, 'y', 36, 5, 'grey'); W.loft([[(s*x, 11.85, z-.4), (s*x, 11.85, z+.4), (s*7.2, 11.85, z+.4), (s*7.2, 11.85, z-.4)], [(s*x, 11.3, z-.3), (s*x, 11.3, z+.3), (s*7.2, 11.72, z+.3), (s*7.2, 11.72, z-.3)]], 'grey', caps=True); dome(W, s*x, 12.5, z, s*pi/2)
        x, z = PA; W.lathe([(.78, HR), (.78, HR+.1), (.68, HR+.2), (.68, 12.7), (.86, 12.8), (.86, 14.9), (1.0, 15.1), (1.0, 15.3), (0, 15.3)], s*x, 0, z, 'y', 40, 'grey'); dome(W, s*x, 15.65, z, s*pi/2); W.ring(.88, .05, s*x, 13.0, z, 'y', 36, 6, 'grey'); W.ring(.88, .05, s*x, 14.75, z, 'y', 36, 6, 'grey')
        # the bridge from the mast's house to the pillar, the little round stage abaft it
        pl = [(s*4.9, z-3.4), (s*8.2, z-3.4), (s*8.2, z+.9), (s*4.8, z+.9)]; W.prism(pl if s > 0 else pl[::-1], 13.55, 13.75, 'grey'); screen(W, side([(8.2, z-1.4), (8.2, z+.9), (5.2, z+.9)], s), 13.55, 14.8, .8, False, .12); r = 1.15; W.lathe([(.3, 12.9), (r-.1, 13.45), (r, 13.55), (r, 14.85), (r-.05, 14.9), (r-.1, 14.85), (r-.1, 13.76), (0, 13.76)], s*7.9, 0, z-2.5, 'y', 40, 'grey'); target_post(W, s*7.9, 13.76, z-2.5, s*1.5); lines_on(W, side([(5.2, z-3.35), (6.8, z-3.35)], s), 13.75, every=.7)
        for x, zz, y in ((7.55, 7.7, HR), (6.9, -37.3, HR)): small_dir(W, s*x, y, zz, s*(1.0 if zz > 0 else 2.0))
        # the crane: its drum, the round table, the winch and its gear, a long box jib stowed aft against the pillar
        x, z = CR; C_.lathe([(1.35, HR), (1.35, HR+.35), (1.28, HR+.4), (1.28, 12.3), (1.5, 12.5), (1.75, 12.6), (1.75, 12.8), (0, 12.8)], s*x, 0, z, 'y', 48, 'grey'); [C_.tube([(s*(x+1.3*math.sin(.6))+e*.0, v, z+1.3*math.cos(.6)+e*.18) for e in (-1, 1)], .016, 4, 'rail') for v in (10.9, 11.2, 11.5, 11.8, 12.1)]
        C_.box(.5, 1.2, .9, s*(x-.5), 13.4, z+.5, .06, 'grey'); C_.box(.5, 1.2, .9, s*(x+.5), 13.4, z+.5, .06, 'grey'); [C_.lathe([(.42, -.45), (.42, -.4), (.26, -.38), (.26, .38), (.42, .4), (.42, .45), (0, .45)], s*x, v, zz, 'x', 22, 'grey') for v, zz in ((13.3, z+.9), (13.2, z-.6))]; C_.box(.7, .9, .7, s*(x+.1), 13.2, z+1.35, .06, 'grey'); C_.beam((s*(x-.3), 12.8, z-.2), (s*x, 15.1, z+.3), .16, .2, 'grey'); C_.beam((s*(x+.3), 12.8, z-.2), (s*x, 15.1, z+.3), .16, .2, 'grey'); lines_on(C_, [(s*(x+1.6*math.sin(t)), z+1.6*math.cos(t)) for t in [lerp(-1.2, 1.2, i/8) for i in range(9)]], 12.8, every=.8)
        a, b = Vector((s*x, 13.75, z+.2)), Vector((s*(PA[0]+.1), 14.35, PA[1]+2.4)); d = b-a; u = lambda t, e, v: tuple(a+d*t+Vector((e, v, 0)))
        C_.loft([[u(t, -w, -h), u(t, w, -h), u(t, w, h), u(t, -w, h)] for t, w, h in ((0, .3, .3), (.12, .3, .36), (.5, .27, .33), (.85, .22, .26), (.97, .18, .2), (1, .14, .16))], 'grey', caps=True); [C_.tube([u(t, e*w_, v*h_) for t, w_, h_ in ((0, .3, .3), (.12, .3, .36), (.5, .27, .33), (.85, .22, .26), (1, .14, .16))], .04, 5, 'grey') for e in (-1, 1) for v in (-1, 1)]; [C_.beam(u(t, -.3, .36-.1*t), u(t, .3, .36-.1*t), .05, .05, 'grey') for t in [.06*i for i in range(1, 16)]]
        C_.lathe([(0, -.14), (.34, -.14), (.36, 0), (.34, .14), (0, .14)], *u(1, 0, 0), 'x', 20, 'dark'); stay(C_, (s*x, 15.1, z+.3), u(.96, 0, .3)); stay(C_, (s*x+.12, 15.1, z+.3), u(.5, .1, .34)); fn.hook(C_, *u(.99, 0, -.95), .8) if False else None; stay(C_, u(.99, 0, -.2), (s*PA[0], 13.3, PA[1]+2.1)); C_.beam((s*(PA[0]), 13.9, PA[1]+.6), (s*(PA[0]+.1), 14.0, PA[1]+2.3), .3, .2, 'grey')
        rib(B, s*4.75, HR, -11.4, 0, 9.0); rafts(B, s*6.4, HR, -15.9, 1.2, 1.7, 2) if False else None
    rib(B, 0, HR, -11.9, 0, 9.0, False)


# ---- the after director and its house, the lower after drum -----------------------------------------------------------------------------------------------------------------------------
AH = [(2.6, -41.3), (4.3, -40.1), (5.25, -38.0), (5.3, -33.0), (4.6, -31.1)]
def after(out, U):
    A = P('After_Control'); A.crease = 26; out.append(A); o = mirror(AH); A.prism(o, HR, 12.55, 'grey', bottom=False, top=False); A.prism(outset(o, .18, True), 12.45, 12.6, 'deck'); walls(A, AH, HR, 12.45, 1.5)
    for s in (1, -1):
        for i, t in ((1, .5), (2, .2), (2, .75), (0, .5)): scut(A, AH[i], AH[i+1], t, 11.7, .17, (s,))
        doors(A, AH[2], AH[3], HR+.08, (.46,), .7, 1.65, (s,)); lines_on(A, side([(2.6, -41.3), (4.3, -40.1), (5.3, -38.0), (5.35, -33.2)], s), 12.6, every=1.1); A.stairs((s*6.3, HR, -32.6), (s*5.4, 12.6, -32.6), .7) if False else A.stairs((s*5.75, HR, -36.6), (s*5.75, 12.6, -34.6), .7); pl = [(s*5.3, -34.7), (s*6.15, -34.7), (s*6.15, -33.2), (s*5.3, -33.2)]; A.prism(pl if s > 0 else pl[::-1], 12.48, 12.6, 'grey'); slats(A, T(s*5.31, 11.4, -37.2) @ RY(s*pi/2), .9, .9, 6)
    z = -36.3; A.lathe([(3.5, 12.55), (3.5, 13.3), (3.62, 13.36), (3.62, 13.5), (3.2, 13.54), (3.2, 14.0), (0, 14.0)], 0, 0, z, 'y', 80, 'grey'); [(A.push(T(0, 0, z) @ RY(2*pi*i/30)), A.loft([[(k, 13.5, 3.2), (k, 13.95, 3.2), (k, 13.5, 3.58)] for k in (-.03, .03)], 'grey', caps=True), A.pop()) for i in range(30)]
    o = mirror([(1.95, z-3.35), (2.95, z-2.6), (3.25, z-.4), (3.2, z+1.6), (2.0, z+2.9)]); front_(A, o, 14.3, 17.0, .93, z, .36); A.prism([(x*.97, z+(q-z)*.97) for x, q in o], 17.02, 17.04, 'slate', bottom=False)
    A.push(T(0, 0, 0)); zf = z-3.35                                                # its face looks aft: the slatted radar box across it, a row of small hoods over
    A.box(4.2, 1.9, .7, 0, 15.15, zf-.3, .03, 'dark'); [A.beam((-2.12, v, zf-.66), (2.12, v, zf-.66), .1, .1, 'grey') for v in (14.22, 14.6, 14.98, 15.36, 15.74, 16.1)]; [A.beam((x, 14.2, zf-.66), (x, 16.12, zf-.66), .08, .1, 'grey') for x in (-2.1, 0, 2.1)]; A.pop(); hoods(A, T(0, 16.25, zf+.1) @ RY(pi), 3.9, 6, .62, .5)
    for s in (1, -1):
        rf_arm(A, s*3.15, s*5.4, 15.55, z+.5, .18); A.box(.8, 1.5, 1.3, s*3.2, 15.55, z+.5, .05, 'grey'); A.push(T(s*3.2, 15.5, z-1.2) @ RY(s*1.5)); A.box(.72, 1.8, .07, 0, 0, .03, .03, 'grey'); A.lathe([(.14, .05), (.14, .1), (0, .11)], 0, .45, 0, 'z', 12, 'dark'); A.pop()
        for q, v in ((z+2.0, 16.4), (z-2.0, 16.5)): A.lathe([(.2, -.05), (.2, .1), (.13, .14), (0, .14)], s*3.08, v, q, 'x' if s > 0 else '-x', 14, 'dark')
        A.cube(.8, .06, .9, s*3.4, 16.35, z+.5, 'grey'); ladder_(A, s*3.25, 13.5, 17.1, z+1.3, s*pi/2, .36)
    # the lower of the after drums, its foot on the quarterdeck, the walls that tie it to the house before it
    z, y1, r = B3[0], B3[1], B3[2]; drum(A, 0, z, r, U(0, z)-.15, y1, 72, (7.6,)); [(A.push(T(0, 0, z) @ RY(k*2.2)), A.door(0, 6.2, r, 'z+', .66, 1.6), A.port(.9, 8.8, r-.13, 'z+', .17), A.pop()) for k in (1, -1)]
    for s in (1, -1): A.push(T(0, 0, z) @ RY(s*1.35)); A.rungs(0, 6.2, y1, r, 'z+', .42, .3, .2); A.pop()


# ---- her rigging ----------------------------------------------------------------------------------------------------------------------------------------------------------
def rigging(out, U):
    R = P('Rigging'); out.append(R); z = ZM-.3
    def cage(a, b, t0=.06, t1=.9, w=.3, n=5, sag=.35):
        "one of her long aerials: four wires held apart by rings, a single one at each end"
        a, b = Vector(a), Vector(b); d = b-a; f = lambda t, o=Vector(): tuple(a+d*t+Vector((0, -sag*4*t*(1-t), 0))+o); off = [Vector((w*math.cos(k*pi/2+.8), w*math.sin(k*pi/2+.8), 0)) for k in range(4)]; R.tube([f(0), f(t0)], .012, 3, 'rail'); R.tube([f(t1), f(1)], .012, 3, 'rail'); [R.tube([f(lerp(t0, t1, i/10), o if 0 < i < 10 else o*.1) for i in range(11)], .011, 3, 'rail') for o in off]
        for i in range(1, n): R.ring(w, .016, *f(lerp(t0, t1, i/n)), 'z', 14, 4, 'rail')
        R.lathe([(0, -.16), (.09, -.12), (.09, .12), (0, .16)], *f(t1+.02), 'z', 10, 'black'); R.lathe([(0, -.16), (.09, -.12), (.09, .12), (0, .16)], *f(t0-.02), 'z', 10, 'black')
    for s in (1, -1):
        cage((s*1.95, 40.15, -4.3), (s*2.3, 34.3, z)); cage((s*3.9, 30.0, -4.6), (s*2.3, 34.1, z), .1, .92, .2, 4, .2)
        stay(R, (s*.15, 39.8, -4.3), (s*5.0, 17.3, -20.0)); stay(R, (s*2.35, 34.15, z), (s*4.9, 17.2, -28.6)); stay(R, (0+s*.1, 37.8, z), (s*3.3, 24.7, ZM-.6)); stay(R, (s*2.2, 34.15, z), (s*3.3, 24.7, ZM+.8)); stay(R, (s*.1, 35.8, z-3.3), (s*2.3, 24.9, -27.2)); stay(R, (s*.15, 41.5, -4.2), (s*3.0, 30.0, -5.2)) if False else None
        for i in range(5): t = .25+.17*i; a = (s*lerp(4.5, 12.4, t), lerp(25.85, 26.4, t)-.1, lerp(-4.6, -7.8, t)); wire(R, a, (s*(7.2-.1*i), 13.9, -19.4+.3*i) if False else (s*(6.0+.1*i), BR+1.05, -3.9+.3*i), .15, .011)
        for i in range(4): t = .35+.2*i; a = (s*lerp(4.3, 7.5, t), lerp(25.5, 26.0, t)-.08, lerp(1.2, 4.3, t)); wire(R, a, (s*(5.3-.12*i), 19.95, 5.5+.8*i), .12, .011); wire(R, (a[0]+.1, a[1], a[2]), (s*(5.3-.12*i)+.06, 19.95, 5.5+.8*i), .12, .011)
        stay(R, (s*.1, 41.2, -4.1), (s*7.4, 26.1, 4.2)); stay(R, (s*12.3, 26.4, -7.8), (s*3.2, 26.3, ZM+.6)); stay(R, (s*2.3, 34.2, z), (s*12.3, 26.4, -7.8)) if False else None
