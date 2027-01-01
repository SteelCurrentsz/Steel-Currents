"""Steel Currents: Naval Battles. What stands on the Sovremenny's decks, traced off the owner's three pictures of her (1 Jan 2027); every place below was read through the
cameras solved for them. Flat clean plate in the pictures' own steps, and nothing hung on it that they do not show; the two bits the owner ringed (the raised nets beside her
landing deck, the torn piece by her ensign staff) are left out. Outlines run from aft up her port side. Metres."""
from conde_up import *
import slava_up as su
from nakhimov_up import loft, block, slab, bulwark, both, on, win, dr, drum_, grille, bitts, oct, whip, S2
from slava_up import solid, sid, hose, dome, rafts, boat, BOX, CREAM
from sovremenny_lines import L, TOP, EDGE, FC, MN

LAMPS = []
ME = L.edge; MD = lambda x, z: L.deck(x, z)
FH, UR, DH, BRK, BR, H2 = 8.97, 10.05, 11.63, 12.05, 14.3, 16.6                           # roofs: fore house, launcher's step, director's house; the gallery; her bridge; the house on it
SH, PAD, AH, MID = 6.9, 9.72, 7.15, 10.0                                                 # the shelf over her open side, the landing deck, the after house, the deck the funnel stands on
RZ = (34.97, -43.6)                                                                       # her two launchers
TILT = .23; TUBES = [(x, y, z) for x in (7.05, 5.22) for y, z in ((9.98, 25.35), (8.29, 25.75))]; TR, TL = .92, 9.5
FISH = (6.9, 5.5, -2.6, .25)


def one(p, s, q, y0, y1, top='deck', mat='grey', q1=None): return loft(p, sid(s, q), y0, sid(s, q1 or q), y1, mat, top, False)
def shelf(p, s, q, y, th=.16): return slab(p, sid(s, q), y, th, False)
def lid(p, q, y, mat='grey'): p.add([(x, y, z) for x, z in mirror(q)], [tuple(range(2*len(q)))], mat)


def drum(p, x, y, z, yaw=0.0, k=1.0, stand=.45):
    "a director in its drum: a slatted foot, the box of it behind, the round-nosed drum looking out of a hood"
    with p.at(T(x, y, z) @ RY(yaw) @ Matrix.Scale(k, 4)):
        p.loft([[(a*w, h, b*w) for a, b in ((-.5, -.5), (-.5, .5), (.5, .5), (.5, -.5))] for h, w in ((0, 1.1), (stand, .72))], 'grey', caps=True); p.box(.62, .3, .5, 0, stand+.14, 0, .04, 'grey'); c = stand+.86
        p.lathe([(0, -.62), (.5, -.62), (.6, -.5), (.64, -.1), (.66, .32), (.6, .32), (.6, .1), (0, .1)], 0, c, 0, 'z', 32, 'grey'); p.lathe([(.57, .1), (.57, .36)], 0, c, 0, 'z', 32, 'dark'); p.lathe([(.57, .36), (.57, .62), (.5, .74), (.3, .83), (0, .86)], 0, c, 0, 'z', 32, 'grey'); p.box(.9, .7, .3, 0, c, -.66, .08, 'grey')


def rafts(p, x, y, z):
    "a raft in its canister, ribbed, on two feet"
    p.lathe([(0, -.72), (.2, -.72), (.3, -.62)]+[q for i in range(7) for c in [-.52+.16*i] for q in ((.3, c-.04), (.315, c-.02), (.315, c+.02), (.3, c+.04))]+[(.3, .62), (.2, .72), (0, .72)], x, y+.5, z, 'z', 20, 'white'); [p.cube(.34, .26, .06, x, y+.12, z+e, 'grey') for e in (-.4, .4)]


# ---- her foredeck ------------------------------------------------------------------------------------------------------------------------------------------------------
def ring_wall(F, z, v, way, front, r=4.05, h=1.12):
    "the ribbed wall round her turret, open where the barrels lie over the box"
    A = [(r*math.sin(a), z+way*r*math.cos(a)) for a in [lerp(1.18, 2*pi-1.18, i/38) for i in range(39)]]; e = [(lerp(A[0][0], 2.5, t), lerp(A[0][1], z+way*front, t)) for t in (1, .75, .5, .25)]; A = e+A+[(-x, q) for x, q in reversed(e)]; n = len(A)-1; F.wall(A, v-.05, v+h, .07); F.tube([(x, v+h, q) for x, q in A], .05, 6, 'grey')
    for i in range(0, n+1): x, q = A[i]; k = (r+.09)/r; F.beam((x*k, v, z+(q-z)*k), (x*k, v+h-.06, z+(q-z)*k), .05, .11, 'grey')
def foredeck(out):
    F = P('Forecastle'); F.crease = 32; out.append(F); v = FC(48); ring_wall(F, 48.0, v, 1, 5.25); F.lathe([(3.1, v-.1), (3.1, v+.16), (2.95, v+.22), (0, v+.22)], 0, 0, 48.0, 'y', 64, 'grey')
    # the box under the barrels, its face thrown forward, its low wings swept aft
    f = FC(55)-.05; 
    V = [(2.5, f, 53.1), (2.5, f, 55.15), (-2.5, f, 55.15), (-2.5, f, 53.1), (2.35, 9.2, 53.1), (2.4, 8.8, 55.8), (-2.4, 8.8, 55.8), (-2.35, 9.2, 53.1)]
    solid(F, V, [(0, 1, 5, 4), (3, 2, 6, 7), (1, 2, 6, 5), (4, 5, 6, 7), (0, 3, 7, 4)], 'grey')
    for x in (-.5, .5): F.cube(.16, .05, 1.7, x, 9.02, 54.5, 'dark')
    for s in S2:
        a, b = (2.5, 54.9), (6.65, 50.8); q = [(s*lerp(a[0], b[0], t), lerp(a[1], b[1], t)) for t in [i/6 for i in range(7)]]; W = [(x, FC(z)-.06, z) for x, z in q]+[(x, FC(z)+lerp(.62, .32, i/6), z+.12) for i, (x, z) in enumerate(q)]; G = [(i, i+1, 8+i, 7+i) for i in range(6)]
        F.add(W, G if s < 0 else [g[::-1] for g in G], 'grey'); F.add([(x, y, z-.07) for x, y, z in W], [g[::-1] for g in G] if s < 0 else G, 'grey'); F.tube(W[7:], .05, 6, 'grey')
        F.beam((s*6.6, FC(51)+.12, 50.85), (s*5.5, FC(50)+.1, 50.0), .07, .42, 'grey')
        x, z = s*1.55, 63.4; c = FC(z); F.lathe([(.78, 0), (.78, .1), (.5, .16), (.42, .55), (.62, .7), (.62, .86), (.3, .9), (0, .9)], x, c, z, 'y', 30, 'grey'); F.cable([(x, c+.2, z+.6), (s*1.5, FC(67)+.1, 67.0), (s*1.3, FC(71)+.1, 71.0), (s*.95, FC(74)+.1, 74.2)], .085); F.box(.75, .32, 1.35, s*1.55, FC(65.4)+.17, 65.4, .05, 'grey'); F.cube(.1, .03, 1.3, s*1.55, FC(65.4)+.34, 65.4, 'dark')
        for z in (69.6, 64.0, 57.6, 43.4): x = s*(ME(z)-.95); F.push(T(x, FC(z), z) @ RY(-s*math.atan2(ME(z-1)-ME(z+1), 2))); F.box(.5, .1, 1.8, 0, .05, 0, .02, 'dark'); [F.lathe([(.14, .08), (.12, .4), (.24, .46), (.24, .56), (0, .6)], 0, 0, e, 'y', 18, 'grey') for e in (-.5, .5)]; F.pop()
    F.tube([(0, FC(77.6), 77.5), (0, FC(77.6)+4.1, 78.3)], .05, 7, 'dark'); F.rod((0, FC(76), 75.9), (0, FC(77)+1.9, 77.85), .03, 5, 'dark')
    reel(F, 1.75, FC(43.6), 43.45, 0.0); reel(F, .55, FC(43.6), 43.45, 0.0); reel(F, 4.35, FC(45), 44.6, .9)
def reel(F, x, y, z, yaw=0.0, r=.5, w=1.15):
    with F.at(T(x, y+r+.12, z) @ RY(yaw)):
        F.cyl(r*.62, w, 0, 0, 0, 'x', 24, .02, 'dark'); [F.ring(r*.63, .035, t*w*.44, 0, 0, 'x', 24, 5, 'grey') for t in [(i-4)/4.5 for i in range(9)]]
        for e in S2: F.cyl(r, .07, e*w/2, 0, 0, 'x', 28, .02, 'grey'); [F.cyl(.07, .09, e*w/2, r*.68*math.cos(a), r*.68*math.sin(a), 'x', 8, .01, 'dark') for a in [2*pi*i/8 for i in range(8)]]; F.beam((e*(w/2+.1), 0, 0), (e*(w/2+.1), -r-.1, .3), .07, .07, 'grey'); F.beam((e*(w/2+.1), 0, 0), (e*(w/2+.1), -r-.1, -.3), .07, .07, 'grey')


# ---- the long fore house, the launcher's step, the director's house and the ramp up to the bridge ----------------------------------------------------------------------------
HO = [(3.68, 20.0), (3.7, 26.6), (3.701, 26.72), (4.1, 37.8), (2.14, 42.85)]
def fore(out):
    H = P('Fore_House'); H.crease = 30; out.append(H); fy = lambda x, z: (FC(z) if z > 26.65 else 4.2)-.08; block(H, HO, fy, FH)
    a, b, c, d = HO[1], HO[3], HO[4], (-2.14, 42.85)
    for s in S2:
        q = [(s*x, z) for x, z in (a, b, c)]; w = lambda i, t: (q[i], q[i+1], t) if s > 0 else (q[i+1], q[i], 1-t)
        for i, t, y, f in ((1, .28, 8.3, drum_(.17)), (1, .48, 8.3, drum_(.2)), (1, .86, 8.35, drum_(.14)), (1, .93, 8.35, drum_(.14)), (0, .16, 8.25, drum_(.17)), (0, .21, 8.25, drum_(.17)), (0, .52, 8.2, drum_(.17)), (0, .93, 8.3, drum_(.17)), (0, .28, 7.95, win(.42, .5)), (0, .08, 8.0, win(.42, .5)), (0, .67, 7.9, grille(.75, .55, 4)), (0, .74, 7.9, grille(.75, .55, 4)), (0, .44, FC(30)+.02, dr), (0, .8, FC(36)+.02, dr)): on(H, *w(i, t), y, f, .02)
        H.rungs(s*3.83, FC(28), FH, 29.6, 'x+' if s > 0 else 'x-')
    block(H, [(3.15, 31.3), (2.97, 36.9)], FH-.02, UR); H.door(0, FH+.02, 42.9, 'z+', .6, 1.3) if 0 else None
    for s in S2:                                                                          # a locker before the step, two small cowls on it
        H.box(.9, .55, 1.9, s*2.55, FH+.28, 39.0, .05, 'grey') if s > 0 else None
        for x, z in ((2.6, 32.0), (2.5, 35.6)): H.loft([[(s*x-.24, UR, z-.24), (s*x+.24, UR, z-.24), (s*x+.24, UR, z+.24), (s*x-.24, UR, z+.24)], [(s*x-.04, UR+.55, z-.12), (s*x+.04, UR+.55, z-.12), (s*x+.04, UR+.5, z-.02), (s*x-.04, UR+.5, z-.02)]], 'grey', caps=True)
    lo = [(3.1, 24.4), (3.05, 28.15), (2.0, 28.75), (1.98, 31.0)]; hi = [(2.85, 24.4), (2.81, 28.05), (1.85, 28.65), (1.82, 30.8)]; loft(H, lo, FH-.02, hi, DH, 'grey', 'grey'); H.door(1.94, FH+.1, 29.75, 'x+', .72, 1.7); H.door(-1.94, FH+.1, 29.75, 'x-', .72, 1.7)
    H.lathe([(1.5, DH-.02), (1.42, DH+.22), (.95, DH+.5), (.78, DH+.52), (.78, DH+1.62), (.7, DH+1.72), (0, DH+1.76)], 0, 0, 26.5, 'y', 40, 'grey'); H.box(1.0, .75, .5, 0, DH+1.2, 27.05, .06, 'grey'); H.cube(.8, .55, .05, 0, DH+1.2, 27.31, 'dark')
    V = [(1.85, FH-.02, 24.5), (3.6, FH-.02, 20.2), (-3.6, FH-.02, 20.2), (-1.85, FH-.02, 24.5), (1.75, DH+.05, 24.5), (3.5, 12.3, 20.2), (-3.5, 12.3, 20.2), (-1.75, DH+.05, 24.5)]; solid(H, V, BOX, 'grey')
    H.tube([(.2, DH, 30.5), (.2, DH+4.2, 30.7)], .05, 7, 'grey'); H.rod((.2, DH+1.6, 30.6), (.2, DH, 29.3), .035, 5, 'grey'); H.box(.3, .25, .2, .2, DH+4.2, 30.7, .03, 'grey'); H.box(.2, .2, .2, .2, DH+1.7, 30.62, .03, 'grey')
    whip(H, -1.2, DH, 28.4, 5.2, .5); whip(H, 2.3, DH, 25.2, 5.0, .5)
    for s in S2:                                                                          # the close-in guns' shelf each side, on a wall drawn in under it
        q = [(1.6, 20.1), (4.28, 20.1), (4.83, 22.25), (4.3, 23.6), (1.55, 23.6)]; lo = [(1.6, 20.1), (3.72, 20.1), (3.95, 21.9), (3.7, 23.0), (1.6, 23.2)]
        loft(H, sid(s, lo), FH-.02, sid(s, [(1.6, 20.1), (4.1, 20.1), (4.6, 22.2), (4.15, 23.4), (1.6, 23.4)]), 10.62, 'grey', None, False); shelf(H, s, q, 10.75, .2)


def uragan(out):
    "the single-arm launchers: a round table, the tower with its ladder, two cheeks at its head and the arm between them"
    A = P('Missile_Launchers'); A.crease = 30; out.append(A)
    for z, y, w in ((RZ[0], UR, 1), (RZ[1], AH, -1)):
        with A.at(T(0, y, z) @ RY(0 if w > 0 else pi)):
            A.lathe([(2.05, -.02), (2.05, .2), (1.95, .24), (0, .24)], ax='y', seg=56, mat='grey'); A.lathe([(1.62, .27), (1.62, .42), (1.3, .5), (0, .5)], ax='y', seg=48, mat='grey')
            for s in S2: A.loft([[(s*x+a*.24, h, b*w_) for a, b in ((-1, -1), (-1, 1), (1, 1), (1, -1))] for h, x, w_ in ((.48, .82, .78), (2.0, .7, .46))], 'grey', caps=True); A.rungs(s*1.0, .6, 1.95, 0, 'x+' if s > 0 else 'x-', .4, .28, .1)
            for s in S2:
                A.side([(-.75, 1.9), (.75, 1.9), (.95, 2.45), (.55, 3.05), (-.6, 3.05), (-1.0, 2.5)], .36, s*.74, mat='grey'); A.cyl(.4, .2, s*.96, 2.6, 0, 'x', 26, .03, 'grey'); A.box(.34, .75, .95, s*1.06, 2.5, -.62, .07, 'grey'); A.box(.26, .5, .5, s*1.06, 2.35, .75, .05, 'dark'); A.cube(.2, .1, .4, s*1.0, 1.9, .2, 'dark')
            A.box(.5, .5, 3.1, 0, 2.6, .25, .05, 'grey'); A.box(.34, .2, 3.7, 0, 2.95, .25, .03, 'grey'); A.box(.8, .5, .9, 0, 2.55, -1.15, .08, 'grey'); A.loft([[(a*w_, 2.6+h, d) for a, h in ((-.2, -.18), (.2, -.18), (.2, .2), (-.2, .2))] for d, w_ in ((1.75, 1.0), (2.05, .6))], 'grey', caps=True)


# ---- the Moskits, four a side, and what stands abaft them ------------------------------------------------------------------------------------------------------------------
def moskit(out):
    M = P('Moskit'); M.crease = 32; out.append(M); ca, sa = math.cos(TILT), math.sin(TILT)
    for s in S2:
        for i, (x, y, z) in enumerate(TUBES):
            with M.at(T(s*x, y, z) @ RX(-TILT)):
                r = TR; M.lathe([(0, -.1), (.5, -.1), (r*.9, -.02), (r*.97, -.06), (r, -.14), (r, -1.9), (r*1.025, -1.94), (r*1.025, -2.06), (r, -2.1), (r, -4.0), (r*1.025, -4.04), (r*1.025, -4.16), (r, -4.2), (r, -TL+.25), (r*.85, -TL), (r*.5, -TL-.08), (0, -TL-.1)], ax='z', seg=40, mat='grey')
                for a in [2*pi*(j+.5)/6 for j in range(6)]: M.lathe([(0, .1), (.08, .1), (.1, .04), (.1, -.1)], .7*math.cos(a), .7*math.sin(a), 0, 'z', 10, 'grey')
                M.cyl(.2, .1, 0, 0, -.06, 'z', 18, .02, 'grey'); [M.cyl(.09, .12, .6*math.cos(a), .6*math.sin(a), -TL-.04, 'z', 10, .01, 'grey') for a in [2*pi*j/4 for j in range(4)]]
                if i < 2:
                    for d, w in ((-1.35, .62), (-2.7, .4), (-8.4, .4)): M.box(.05, w if w > .5 else .14, w, s*(r+.0), .06, d, .02, 'grey')
        # the saddles between them, on two pairs of legs
        ax = (TUBES[0][0]+TUBES[2][0])/2
        for d in (2.55, 7.2):
            c = lambda u, h: (25.55-d*ca+h*-sa*0, 9.13-d*sa+h)
            zc, yc = c(0, 0); M.push(T(s*ax, yc, zc) @ RX(-TILT))
            for e in S2: M.box(.1, 2.5, .62, e*1.83, -.35, 0, .02, 'grey'); [M.cube(.04, .24, .2, e*1.89, h, k, 'black') for h in (.18, -.16, -1.3) for k in (-.14, .14)]
            M.box(3.7, .26, .5, 0, -1.9, 0, .04, 'grey'); M.box(.16, 3.3, .5, 0, -.25, 0, .02, 'grey'); M.box(3.66, .2, .5, 0, 0, 0, .02, 'grey'); M.pop()
            for e in S2:
                x = s*ax+e*1.55; g = FC(zc) if zc > 24.6 else wedge(x*s, zc); z0 = zc-.45; M.rod((x, yc-1.8, z0), (x, g+.9, z0), .17, 10, 'grey'); M.box(.52, .2, .52, x, g+.9, z0, .02, 'grey'); [M.beam((x+a*.15, g+.9, z0+b*.15), (x+a*.2, g-.05, z0+b*.2), .08, .08, 'grey') for a in S2 for b in S2]
        M.loft([[(s*ax+a*.3, y, z+b*.24) for a, b in ((-1, -1), (-1, 1), (1, 1), (1, -1))] for y, z in ((MN(18)-.02, 17.35), (5.0, 17.35), (5.6, 17.0), (6.4, 17.1))], 'grey', caps=True)
        # the plated block abaft them, the low deck outboard of it
        q = [(3.5, 8.0), (6.46, 8.0), (6.46, 10.3), (4.4, 15.6), (3.5, 16.3)]; one(M, s, q, MN(12)-.1, 8.65); w = [(6.3, 10.2), (ME(10.2)-.02, 10.2), (ME(13)-.02, 13.0), (ME(15.6)-.02, 15.68), (4.3, 15.5)]; one(M, s, w, MN(13)-.12, 5.35)
        M.add([(s*(ME(15.68)-.02), 5.35, 15.68), (s*(ME(16.4)-.02), TOP(16.4), 16.45), (s*(ME(15.68)-.02), TOP(15.68)-.1, 15.68)], [(0, 1, 2)] if s < 0 else [(2, 1, 0)], 'grey')
        for a, b in (((8.5, 15.55), (5.0, 15.35)), ((7.0, 10.6), (8.5, 10.6))): stanchions(M, [(s*a[0], 5.35, a[1]), (s*b[0], 5.35, b[1])], h=.95, wires=2, every=1.3)
        on(M, *(((s*3.66, 13.0), (s*3.66, 15.0), .5) if s > 0 else ((-3.66, 15.0), (-3.66, 13.0), .5)), 9.5, lambda p: (p.box(.85, .9, .5, 0, 0, .25, .04, 'grey'), p.push(T(0, 0, .51)), grille(.66, .66, 5)(p), p.pop()), .0)
def wedge(x, z):
    "the height of the plate that falls from the forecastle to the main deck under the Moskits"
    a, b = (3.8, 26.7), (4.76, 15.1); return max(MN(z), min(6.5, 4.3+2.1*max(0, (z-lerp(15.1, 23.2, min(1, max(0, (x-4.76)/2.9))))/max(.5, lerp(26.7, 25, min(1, max(0, (x-3.8)/4.35)))-lerp(15.1, 23.2, min(1, max(0, (x-4.76)/2.9)))))))


# ---- her open side: the director's post, the shelf with the rafts, the pillar, the tubes under it -----------------------------------------------------------------------------
def waist(out):
    W = P('Waist'); W.crease = 30; out.append(W)
    for s in S2:
        e = lambda z: ME(z)-.01
        one(W, s, [(5.2, 7.2), (e(7.2), 7.2), (e(8.8), 8.8), (e(10.3), 10.3), (6.3, 10.3)], MN(8)-.12, 7.8)                                         # the step in her side, and the tall post over it
        one(W, s, [(3.6, 5.55), (e(5.6), 5.55), (e(7), 7.3), (5.75, 9.75), (3.6, 9.75)], MN(7)-.12, 10.3); W.tube([(s*x, 10.3, z) for x, z in ((3.7, 9.78), (5.76, 9.78), (e(7)+.02, 7.32), (e(5.6)+.02, 5.55))], .07, 6, 'grey')
        stanchions(W, [(s*x, 10.3, z) for x, z in ((3.9, 9.6), (5.7, 9.6), (8.4, 7.3), (8.4, 5.7))], h=.95, wires=2, every=1.3); W.box(1.6, .1, 1.6, s*6.6, 10.35, 6.6, .03, 'grey'); drum(W, s*6.6, 10.38, 6.4, 0, 1.12, .3)
        # the shelf, the strip of her side that hangs from it and the pillar, their corners cut
        q = [(3.5, -12.2), (5.25, -12.2), (5.15, -8.7), (7.5, -7.05), (e(-6), -6.85), (e(0), 0), (e(5.6), 5.6), (3.5, 5.6)]; shelf(W, s, q, SH, .3)
        side = lambda p_: (lambda V: (W.add(V, [tuple(range(len(V)))], 'grey'), W.add([(x-s*.14, y, z) for x, y, z in V], [tuple(range(len(V)))[::-1]], 'grey')))([(s*e(z), y, z) for z, y in (p_ if s > 0 else p_[::-1])])
        g = MN(2)-.05
        for p_ in ([(5.6, 6.85), (5.6, g), (5.1, g), (5.5, 4.75), (5.5, 5.9), (5.0, 6.3), (5.0, 6.85)], [(5.0, 6.85), (5.0, 6.3), (2.2, 6.3), (2.2, 6.85)], [(2.2, 6.85), (2.2, 6.3), (1.75, 5.9), (1.75, 4.8), (2.15, g), (.0, g), (.3, 4.8), (.3, 5.9), (-.2, 6.3), (-.2, 6.85)], [(-.2, 6.85), (-.2, 6.4), (-6.85, 6.55), (-6.85, 6.85)]): side(p_)
        for p_ in ([(5.1, g), (5.5, 4.75), (5.5, 5.9), (5.0, 6.3), (2.2, 6.3), (1.75, 5.9), (1.75, 4.8), (2.15, g)], [(0, g), (.3, 4.8), (.3, 5.9), (-.2, 6.3), (-6.85, 6.55)]): W.tube([(s*(e(z)-.07), y, z) for z, y in p_], .075, 6, 'grey')
        # the second director on its box, the rafts
        W.loft([[(s*7.3+a*k, h, 2.0+b*k) for a, b in ((-.55, -.6), (-.55, .6), (.55, .6), (.55, -.6))] for h, k in ((SH, 1), (8.0, .84), (8.06, .95), (8.14, .95))], 'grey', caps=True); W.door(s*7.82, SH+.1, 2.0, 'x+' if s > 0 else 'x-', .5, .8); drum(W, s*7.3, 8.14, 1.95, 0, 1.0, .15)
        for x, z, y in ((7.9, 4.45, 0), (7.1, 4.3, .62), (7.95, -.1, .62), (8.0, -1.5, 0), (8.0, -3.0, 0), (8.0, -4.5, 0), (8.0, -6.0, 0), (7.1, -6.0, .62)): rafts(W, s*x, SH+y, z); [W.beam((s*x+a*.18, SH, z+b*.4), (s*x+a*.18, SH+y, z+b*.4), .06, .06, 'grey') for a in S2 for b in S2] if y else None
        stanchions(W, [(s*6.9, SH, .4), (s*6.9, SH, -4.9)], h=.95, wires=2, every=1.4); stanchions(W, [(s*8.45, SH, 5.2), (s*8.45, SH, .9)], h=.95, wires=2, every=1.4)
        x, y, z, a = FISH                                                                 # her two fixed tubes, the breeches aft
        with W.at(T(s*x, y, z) @ RY(s*a)):
            for d in (-.36, .36): W.lathe([(0, 2.6), (.24, 2.6), (.26, 3.0), (.32, 3.0), (.32, 1.6), (.35, 1.56), (.35, 1.4), (.32, 1.36), (.32, -.4), (.35, -.44), (.35, -.6), (.32, -.64), (.32, -3.95), (.36, -3.99), (.36, -4.25), (.25, -4.38), (0, -4.4)], d, 0, 0, 'z', 28, 'grey')
            for q_ in (-2.7, .6): W.box(1.5, .14, .34, 0, -.4, q_, .03, 'grey'); [W.beam((e_*.5, -.4, q_), (e_*.6, -1.2, q_), .14, .2, 'grey') for e_ in S2]
        canvas_boat(W, s*6.55, 7.9, -4.05, s) if s > 0 else boat(W, -6.55, 7.9, -4.05, s, 8.6, 2.2, 1.15)
        for z in (-6.8, -1.3): W.beam((s*6.0, SH, z), (s*6.3, 8.15, z), .12, .2, 'grey'); W.beam((s*7.1, SH, z), (s*6.8, 8.15, z), .12, .2, 'grey')
        # the small dome on its own stand
        one(W, s, [(4.35, -2.7), (5.15, -2.7), (5.15, -1.2), (4.35, -1.2)], SH-.05, 11.5, None); shelf(W, s, [(4.1, -3.4), (5.3, -3.35), (5.85, -2.9), (5.9, -.7), (4.1, -.5)], 11.62, .14); W.lathe([(.62, 0), (.62, .55), (.56, .62), (.56, .8), (.5, 1.1), (.3, 1.34), (0, 1.42)], s*5.25, 11.62, -1.35, 'y', 28, 'grey'); W.box(.75, .9, .7, s*4.6, 12.07, -2.6, .05, 'grey')
        stanchions(W, [(s*4.15, 11.62, -3.3), (s*5.8, 11.62, -2.9), (s*5.8, 11.62, -.8)], h=.9, wires=2, every=1.0)
def canvas_boat(p, x, y, z, s):
    "her cutter under its canvas, ridged over a pole"
    L_ = 10.0; n = 20; R, C = [], []
    for i in range(n+1):
        t = i/n; u = 2*t-1; b = 1.12*(1-max(0, u)**2.4)**.75*(1-.35*max(0, -u)**3); b = max(b, .05); h = .95+.3*max(0, u)**2; k = .3*max(0, u)**3; zz = z+u*L_/2; top = h+lerp(.28, 1.12, math.sin(pi*min(1, max(0, (t-.02)/.9)))**.8); f = .05*math.sin(i*2.4)
        R.append([(x+a*b*q, y+k+(h-k)*w, zz) for a, q, w in ((-1, 1, 1), (-1, .96, .6), (-1, .7, .22), (0, 0, 0), (1, .7, .22), (1, .96, .6), (1, 1, 1))]); C.append([(x+a*b*q*1.04, y+h+(top-h)*w+f*(w > 0), zz) for a, q, w in ((1, 1, -.06), (1, 1, .12), (1, .62, .66), (1, .3, .93), (0, 0, 1), (-1, .3, .93), (-1, .62, .66), (-1, 1, .12), (-1, 1, -.06))])
    p.loft([[q for q in r] for r in R], 'dark', caps=True) if 0 else None
    for S, m in ((R, 'dark'), (C, 'canvas')): w = len(S[0]); V = [q for r in S for q in r]; G = [(i*w+j, i*w+j+1, (i+1)*w+j+1, (i+1)*w+j) for i in range(n) for j in range(w-1)]; p.add(V, [g[::-1] for g in G], m); [p.add(S[i], [tuple(range(w)) if i == 0 else tuple(range(w))[::-1]], m) for i in (0, n)]
    for a in (0, -1): p.tube([r[a] for r in R], .06, 6, 'grey')


# ---- her bridge, the gallery round it, the house on its roof -----------------------------------------------------------------------------------------------------------------
def bridge(out):
    B = P('Bridge'); B.crease = 28; out.append(B)
    W0 = [(3.6, 14.6), (3.62, 18.0), (2.38, 20.0)]; W1 = [(3.82, 14.6), (3.9, 18.15), (2.57, 20.35)]
    block(B, [(3.65, -.3), (3.65, 14.0)]+W0, lambda x, z: MN(8)-.1 if z < 19 else FH-.05, 12.7, None)
    loft(B, [(3.6, 1.5), (3.6, 14.55)]+W0, 12.68, [(3.6, 1.5), (3.6, 14.55)]+W1, BR-.12, 'grey', None); slab(B, [(3.72, 1.45), (3.78, 14.5), (3.97, 14.6), (4.02, 18.22), (2.65, 20.5)], BR, .14, True, 'grey')
    lean = lambda fn, k: lambda p: (p.push(RX(-.12 if k else 0) if 0 else Matrix.Identity(4)), fn(p), p.pop())
    mid = [tuple(lerp(a[i], b[i], .42) for i in (0, 1)) for a, b in zip(W0, W1)]; tilt = math.atan2(.26, 1.5)
    def pane(a, b, t, v=13.36): x, z, w = wallspot(a, b, t); B.push(T(x, v, z) @ RY(w) @ RX(tilt) @ T(0, 0, .012)); B.window(0, 0, 0, 'z+', .5, .4); B.pop()
    f = [(mid[2][0], mid[2][1]), (-mid[2][0], mid[2][1])]; [pane(f[0], f[1], (i+.5)/5) for i in range(5)]
    for s in S2:
        a, b = (s*mid[1][0], mid[1][1]), (s*mid[2][0], mid[2][1]); [pane(*((a, b) if s > 0 else (b, a)), t) for t in (.2, .5, .8)]; a, b = (s*mid[0][0], mid[0][1]), (s*mid[1][0], mid[1][1]); [pane(*((a, b) if s > 0 else (b, a)), t) for t in (.18, .5, .82)]
        O = lambda z, y, fn, k=.01, x=3.65: on(B, *(((s*x, z-1), (s*x, z+1), .5) if s > 0 else ((-x, z+1), (-x, z-1), .5)), y, fn, k)
        a, b = (s*3.62, 18.0), (s*2.38, 20.0); on(B, *((a, b) if s > 0 else (b, a)), .5, 11.6, win(.5, .55), .012)                                # the lower lights
        for z in (17.1, 15.7, 13.4): O(z, 11.5, win(.45, .6), .0 if z > 14 else .012)
        for z in (12.2, 8.5, 2.6): O(z, 13.35, win(.42, .55), .0, 3.6)
        O(7.2, 13.45, lambda p: (p.box(.95, .7, .4, 0, 0, .2, .05, 'grey'), p.lathe([(.25, 0), (.25, .03), (0, .03)], -.15, 0, .4, 'z', 20, 'dark')), 0, 3.6); O(10.4, 13.3, lambda p: p.ring(.4, .085, 0, 0, .09, 'z', 26, 8, 'red'), 0, 3.6); O(3.0, 10.9, lambda p: p.ring(.4, .085, 0, 0, .09, 'z', 26, 8, 'red')); O(6.2, 11.2, lambda p: (p.box(.8, .6, .4, 0, 0, .2, .04, 'grey'), p.push(T(0, 0, .41)), grille(.6, .42, 4)(p), p.pop()))
        B.rungs(s*3.65, SH+3.4, BRK-.1, 10.6, 'x+' if s > 0 else 'x-'); B.rungs(s*3.6, BRK, BR, 9.3, 'x+' if s > 0 else 'x-'); O(13.0, BRK+.05, dr, .0, 3.6) if 0 else None
        B.tube([(s*3.72, 12.6, 14.4), (s*3.72, 10.5, 14.4), (s*3.78, 8.7, 15.6), (s*3.78, 6.6, 15.6)], .1, 7, 'grey')
        # the gallery: a deep bulwark round its floor, rounded in at its fore end
        g = [(3.55, -.3), (5.9, -.3), (6.0, .1), (5.57, 1.9), (5.4, 12.6), (5.2, 13.5), (4.6, 14.1), (3.55, 14.35)]; shelf(B, s, g, BRK, .18); b_ = g[1:]; B.wall(sid(s, b_) if s > 0 else sid(s, b_), 11.9, 13.28, .07); B.tube([(s*x, 13.28, z) for x, z in b_], .06, 6, 'grey')
        B.cube(.03, .42, 1.15, s*5.5, 12.62, 7.6, 'red'); B.cube(.03, .34, .36, s*5.63, 12.9, 1.2, 'red')
    B.wall([(5.9, -.3), (-5.9, -.3)], 11.9, 13.28, .07); B.tube([(5.9, 13.28, -.3), (-5.9, 13.28, -.3)], .06, 6, 'grey'); slab(B, [(3.6, -.3), (3.6, 1.6)], BRK, .18); [B.ring(.4, .085, x, 12.9, -.42, 'z', 26, 8, 'red') for x in (-1.6, .1)]
    # the house on the roof, the white dome before it, the dish on its post
    N = [(3.0, 1.4), (3.0, 11.0), (2.5, 14.2), (1.15, 15.9)]; block(B, N, BR-.02, H2, 'grey'); B.tube([(x, H2-.03, z) for x, z in mirror(N)], .06, 6, 'grey', closed=True)
    for s in S2:
        q = [(s*x, z) for x, z in N]; w = lambda i, t: (q[i], q[i+1], t) if s > 0 else (q[i+1], q[i], 1-t)
        for i, t, y, fn in ((1, .25, 15.7, drum_(.15)), (0, .93, 15.7, drum_(.2)), (0, .78, BR+.05, dr), (1, .8, 15.5, lambda p: p.cyl(.1, .5, 0, 0, .1, 'y', 12, .03, 'red'))): on(B, *w(i, t), y, fn, .01)
        B.lathe([(.34, 0), (.34, .5), (.25, .6), (0, .6)], s*3.25, BR, 10.9, 'y', 8, 'grey'); B.push(T(s*3.25, BR+1.15, 10.9) @ RY(s*.7)); B.lathe([(0, -.4), (.35, -.36), (.46, -.1), (.47, .3), (.42, .3), (.42, .24), (0, .24)], ax='z', seg=28, mat='grey'); B.lathe([(.42, .25), (.2, .3), (0, .31)], ax='z', seg=24, mat='white'); B.pop()
        B.lathe([(.62, 0), (.62, .06), (.44, 1.25), (.36, 1.3), (0, 1.3)], s*3.1, BR, 4.9, 'y', 28, 'grey')
        whip(B, s*3.5, BR, 16.4, 6.6, .7); whip(B, s*2.5, BR, 20.0, 6.2, .7); whip(B, s*3.6, BR, 13.4, 5.0, .4); stanchions(B, [(s*3.55, BR, 4.1), (s*3.55, BR, 1.6)], h=.95, wires=2, every=1.2)
    B.lathe([(1.7, 0), (1.7, .1), (1.58, .14), (1.58, .34), (0, .34)], 0, BR-.02, 18.3, 'y', 48, 'grey'); B.lathe([(1.55, .34), (1.67, .38), (1.68, 2.42)]+[(1.68*math.cos(a), 2.42+1.6*math.sin(a)) for a in [pi/2*i/12 for i in range(1, 12)]]+[(0, 4.02)], 0, BR-.02, 18.3, 'y', 56, 'white')
    D = P('Dish_Director'); D.crease = 32; out.append(D); z = 14.4; D.lathe([(.55, 0), (.55, .1), (.42, .16), (.34, 1.5), (.42, 1.56), (0, 1.56)], 0, H2, z, 'y', 10, 'grey'); D.box(.16, .5, .05, .2, H2+.8, z+.38, .02, 'red')
    D.box(1.15, 1.15, 1.35, 0, 19.0, z-.05, .05, 'grey'); D.box(1.0, 1.05, .7, 0, 18.98, z-1.12, .05, 'grey'); [D.box(.8, .3, .7, s*1.0, 18.8, z-1.1, .04, 'grey') for s in S2]
    D.lathe([(0, .12), (.4, .14), (.9, .28), (1.25, .5), (1.28, .5), (1.28, .46), (.9, .2), (.4, .04), (0, .02)], 0, 19.05, z+.75, 'z', 40, 'grey'); [D.rod((.5*math.cos(a), 19.05+.5*math.sin(a), z+.92), (0, 19.05, z+2.0), .025, 5, 'grey') for a in (.5, 2.6, 4.7)]; D.cyl(.08, .2, 0, 19.05, z+2.0, 'z', 12, .02, 'dark')


# ---- the tower, its yards, the great radar back to back with the drum ----------------------------------------------------------------------------------------------------------
def tower(out):
    M = P('Tower'); M.crease = 28; out.append(M)
    loft(M, [(1.72, .7), (1.98, 5.6)], H2-.02, [(1.48, 1.1), (1.74, 5.2)], 18.5, 'grey', 'grey'); loft(M, [(1.42, 1.15), (1.66, 5.1)], 18.55, [(.55, 2.0), (.6, 3.5)], 23.15, 'grey', 'grey')
    o = mirror([(1.56, .98), (1.84, 5.32)]); M.prism(o, 18.4, 18.62, 'grey'); M.tube([(x, 18.51, z) for x, z in o], .13, 8, 'grey', closed=True)
    M.lathe([(.7, 23.05), (1.35, 23.22), (1.47, 23.24), (1.47, 23.4), (0, 23.4)], 0, 0, 2.75, 'y', 44, 'grey'); bulwark(M, [(1.42*math.sin(a), 2.75+1.42*math.cos(a)) for a in [lerp(.75, 2.1, i/10) for i in range(11)]], 23.38, 24.1); bulwark(M, [(1.42*math.sin(a), 2.75+1.42*math.cos(a)) for a in [lerp(2.7, 5.5, i/18) for i in range(19)]], 23.38, 23.9)
    M.rungs(0, H2, 23.0, .95, 'z-') if 0 else None; [M.tube([(x, 16.7, .62), (x*.9, 18.3, .93), (x*.5, 22.8, 1.85)], .03, 5, 'grey') for x in (-.5, -.3, -.1)]
    # the yards: one thrown forward, one each side, plate brackets under them, a round lamp at every end
    Y = 21.3; slab(M, [(.95, 3.2), (.62, 8.06)], Y, .1, True, 'grey'); [M.side([(3.6, Y-.1), (7.4, Y-.1), (4.6, Y-1.05), (4.05, Y-1.6)] if 0 else [(4.2, Y-1.5), (7.4, Y-.12), (3.5, Y-.12), (3.4, Y-1.0)], .05, s*.55, mat='grey') for s in S2]; stanchions(M, [(.58, Y, 4.6), (.52, Y, 7.95), (-.52, Y, 7.95), (-.58, Y, 4.6)], h=.8, wires=2, every=1.2); lamp(M, 0, Y, 7.2)
    for s in S2:
        q = [(.7, .55), (5.3, .75), (5.45, 1.45), (5.3, 2.2), (.9, 2.55)]; shelf(M, s, q, Y, .1); lamp(M, s*4.5, Y, 1.5); lamp(M, s*2.6, Y, 1.5)
        for z in (.85, 2.1): V = [(s*.9, Y-.1, z), (s*5.1, Y-.1, z), (s*3.4, Y-.6, z), (s*1.15, Y-1.55, z)]; M.add(V, [(0, 1, 2, 3)], 'grey'); M.add([(a, b, c-.05) for a, b, c in V], [(3, 2, 1, 0)], 'grey')
        M.box(.7, .5, .1, s*5.0, Y-.35, .8, .02, 'grey'); stanchions(M, [(s*1.7, Y, .7), (s*5.25, Y, .8), (s*5.3, Y, 2.1), (s*1.8, Y, 2.4)], h=.8, wires=2, every=1.3)
        # the balcony by its foot: a drum each side, a dome, a white box
        q = [(1.9, 1.0), (3.3, 1.05), (4.1, 2.9), (4.8, 5.4), (4.25, 7.5), (3.0, 8.0), (1.9, 7.9)]; shelf(M, s, q, H2+.2, .22); drum(M, s*3.3, H2+.22, 6.2, 0, 1.06, .42); stanchions(M, [(s*3.1, H2+.2, 7.9), (s*4.2, H2+.2, 7.4), (s*4.7, H2+.2, 5.4), (s*4.05, H2+.2, 3.1)], h=.95, wires=2, every=1.1)
        M.lathe([(.5, 0), (.5, .5), (.44, .55), (.44, .75), (.34, 1.05), (.18, 1.18), (0, 1.2)], s*3.0, H2+.2, 2.0, 'y', 26, 'grey'); M.box(.75, 1.15, .7, s*2.4, H2+.78, 3.2, .05, 'grey')
        M.loft([[(s*1.95, H2+.0, 1.2), (s*1.95, H2+.0, 7.6), (s*4.1, H2, 6.9), (s*3.9, H2, 3.2)], [(s*1.95, H2-.9, 2.2), (s*1.95, H2-.9, 6.9), (s*2.9, H2-.9, 6.6), (s*2.9, H2-.9, 3.4)]], 'grey', caps=True) if 0 else None
    R = P('Radar'); R.crease = 30; out.append(R); R.lathe([(.55, 23.35), (.46, 23.6), (.42, 25.6), (.5, 25.7), (0, 25.7)], 0, 0, 2.7, 'y', 20, 'grey'); R.box(1.1, .95, 1.5, 0, 26.2, 2.5, .05, 'grey')
    for s in S2: R.beam((s*.62, 25.9, 1.75), (s*.62, 27.3, 1.75), .1, .22, 'grey'); R.beam((s*.62, 27.3, 1.7), (s*.62, 27.3, 3.2), .1, .18, 'grey'); R.beam((s*.62, 27.3, 3.15), (s*.62, 26.6, 3.15), .1, .2, 'grey'); R.beam((s*.5, 26.4, 3.2), (s*.8, 27.9, 5.15), .12, .3, 'grey'); R.beam((s*.5, 25.9, 3.2), (s*.9, 25.0, 5.9), .12, .3, 'grey')
    R.beam((-.62, 27.3, 1.75), (.62, 27.3, 1.75), .18, .12, 'grey')
    n, m = 14, 6; C = lambda u, v, d: (lambda w: (w*(2*u-1), lerp(23.7, 29.3, v)-d*.26, lerp(6.55, 5.05, v)+1.1*(2*u-1)**2-d*.97))(lerp(2.2, 1.95, v)); F_ = [[C(i/n, j/m, 0) for j in range(m+1)] for i in range(n+1)]; K = [[C(i/n, j/m, .34) for j in range(m+1)] for i in range(n+1)]; w = m+1
    V = [q for r in F_ for q in r]; G = [(i*w+j, (i+1)*w+j, (i+1)*w+j+1, i*w+j+1) for i in range(n) for j in range(m)]; R.add(V, G, 'grey'); R.add([q for r in K for q in r], [g[::-1] for g in G], 'grey')
    for A, B_ in ((F_[0], K[0]), (K[-1], F_[-1])): [R.add([A[j], A[j+1], B_[j+1], B_[j]], [(0, 1, 2, 3)], 'dark') for j in range(m)]
    for j, d in ((0, 0), (m, 1)): [R.add([F_[i][j], F_[i+1][j], K[i+1][j], K[i][j]], [(3, 2, 1, 0) if d == 0 else (0, 1, 2, 3)], 'grey') for i in range(n)]
    for v in (.0, .33, .66, 1): R.tube([C(i/n, v, -.03) for i in range(n+1)], .05, 6, 'grey')
    for u in (0, .28, .72, 1): R.tube([C(u, j/m, -.03) for j in range(m+1)], .045, 6, 'grey')
    R.box(1.3, .5, .3, 0, 29.45, 4.75, .04, 'grey')
    R.lathe([(0, 2.0), (.5, 2.0), (.95, 1.6), (1.0, 1.0), (1.06, .96), (1.06, .78), (1.0, .74), (1.0, .4), (1.05, .36), (1.05, .2), (.98, .16), (.8, -1.9), (.7, -2.35), (.55, -2.5), (0, -2.52)], 0, 26.25, -.1, 'z', 40, 'grey'); R.ring(1.02, .05, 0, 26.25, .76, 'z', 40, 6, 'dark')
    for s in S2: R.beam((s*.4, 25.6, 1.3), (s*.45, 24.5, .3), .1, .35, 'grey'); R.beam((s*.45, 24.5, .35), (s*.45, 24.6, -2.5), .1, .3, 'grey'); R.beam((s*.45, 24.55, -2.4), (s*.45, 25.2, -2.85), .1, .25, 'grey')
    R.box(1.0, .1, .5, 0, 24.5, -1.0, .03, 'grey')
def lamp(p, x, y, z): p.loft([[(x+a*w, y+h, z+b*w) for a, b in ((-1, -1), (-1, 1), (1, 1), (1, -1))] for h, w in ((0, .36), (.6, .3), (.78, .2))], 'grey', caps=True); p.lathe([(.2, .76), (.2, .84), (.38, .88), (.38, 1.16), (.3, 1.2), (0, 1.2)], x, y, z, 'y', 8, 'grey')


# ---- the funnel, the hangar behind it, the lattice mast over both ------------------------------------------------------------------------------------------------------------
def funnel(out):
    F = P('Funnel'); F.crease = 26; out.append(F)
    block(F, [(5.2, -14.8), (5.2, -4.8)], MN(-9)-.1, MID); block(F, [(3.05, -4.85), (3.05, -.2)], MN(-2)-.1, MID)
    for s in S2:
        for z in (-6.0, -7.9, -9.8, -11.6): F.push(T(s*5.21, 8.6, z) @ RY(s*pi/2)); grille(1.25, 1.5, 7)(F); F.pop()
        stanchions(F, [(s*5.1, MID, -4.95), (s*5.1, MID, -10.4)], h=.95, wires=2, every=1.35)
    R = lambda y: [(lerp(a, b, t_(y)), lerp(c, d, t_(y))) for (a, c), (b, d) in zip(FB, FT_)]; t_ = lambda y: (y-MID)/7.85
    FB = [(4.35, -15.2), (4.5, -11.6), (3.25, -7.0), (1.5, -5.6)]; FT_ = [(2.75, -15.8), (2.75, -11.8), (2.33, -8.5), (1.25, -6.0)]; top = lambda x, z: 17.85-.07*max(0, -8.5-z)
    loft(F, R(MID), MID-.02, FT_, top, 'grey', None); inn = [(x*.94, -10.4+(z+10.4)*.95) for x, z in FT_]
    a, b = mirror(FT_), mirror(inn); n = len(a); F.add([(x, top(x, z), z) for x, z in a]+[(x, top(x, z), z) for x, z in b]+[(x, 15.9, z) for x, z in b], [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)], 'grey'); F.add([(x, top(x, z), z) for x, z in b]+[(x, 15.9, z) for x, z in b], [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)], 'black'); F.add([(x, 15.9, z) for x, z in b], [tuple(range(n))], 'black')
    for y in (16.95, 14.7, 12.4): q = mirror(R(y)); F.tube([(x, y, z) for x, z in q], .055, 6, 'grey', closed=True)
    F.tube([(x, top(x, z), z) for x, z in a], .06, 6, 'grey', closed=True)
    def face(s, i, t, y, fn):                                                             # on a face that leans: across it at t, up it at y
        q = R(y); u = R(y+.5); A = Vector((q[i][0], y, q[i][1])); B = Vector((q[i+1][0], y, q[i+1][1])); A2 = Vector((u[i][0], y+.5, u[i][1])); X = (B-A).normalized(); U = (A2-A); U = (U-X*U.dot(X)).normalized(); Nn = X.cross(U); c = A.lerp(B, t)
        if Nn.x < 0: Nn = -Nn
        if s < 0: c.x, X.x, U.x, Nn.x = -c.x, -X.x, -U.x, -Nn.x
        X = U.cross(Nn); m_ = Matrix((X, U, Nn)).transposed().to_4x4(); m_.translation = c+Nn*.01; F.push(m_); fn(F); F.pop()
    for s in S2:
        for i, t, y in ((2, .25, 11.9), (2, .7, 11.9), (1, .15, 11.7), (1, .5, 11.7), (1, .85, 11.7), (0, .3, 11.9), (0, .75, 11.9)): face(s, i, t, y, grille(.48, .95, 5))
        for i, t, y in ((1, .2, 10.65), (1, .52, 10.65), (1, .84, 10.65), (0, .45, 10.65)): face(s, i, t, y, grille(1.05, .75, 5))
        for t, y in ((.35, 14.1), (.7, 14.1), (.35, 13.2), (.7, 13.2)): face(s, 0, t, y, grille(.5, .62, 4))
        shelf(F, s, [(2.6, -14.7), (4.6, -14.6), (4.75, -11.8), (2.6, -11.6)], 14.95, .14); drum(F, s*4.0, 14.95, -13.0, s*pi/2*1.0, .95, .3) if 0 else F.lathe([(.48, 0), (.48, .7), (.38, .95), (0, 1.1)], s*4.1, 14.95, -12.7, 'y', 20, 'grey'); stanchions(F, [(s*3.5, 14.95, -14.55), (s*4.55, 14.95, -14.5), (s*4.65, 14.95, -11.9), (s*3.5, 14.95, -11.75)], h=.9, wires=2, every=1.0)
    V = [(-2.9, 13.6, -5.9), (-.4, 13.6, -5.2), (.3, 13.6, -4.5), (-2.9, 13.6, -4.2), (-2.5, 12.6, -5.7), (-.6, 12.6, -5.25), (-.6, 12.6, -5.2), (-2.5, 12.6, -5.5)]; solid(F, V, BOX, 'grey'); stanchions(F, [(-2.8, 13.6, -4.3), (.2, 13.6, -4.6)], h=.9, wires=2, every=1.1)


def hangar(out):
    H = P('Hangar'); H.crease = 30; out.append(H)
    def arch(w, h, r, y0, n=7): return [(-w, y0)]+[(-w+r-r*math.cos(a), h-r+r*math.sin(a)) for a in [pi/2*i/n for i in range(n+1)]]+[(w-r+r*math.sin(a), h-r+r*math.cos(a)) for a in [pi/2*i/n for i in range(n+1)]]+[(w, y0)]
    def box_(z0, z1, w, h, r, lip=0):
        o = arch(w, h, r, PAD-.02); n = len(o); V = [(x, y, z1) for x, y in o]+[(x, y, z0) for x, y in o]; H.add(V, [(i, i+1, n+i+1, n+i) for i in range(n-1)], 'grey'); H.add(V[:n], [tuple(range(n))[::-1]], 'grey'); H.add(V[n:], [tuple(range(n))], 'grey')
    box_(-19.4, -14.5, 3.75, 15.8, .35); block(H, [(3.75, -14.6), (3.9, -12.5)], MID-.02, 13.0, None) if 0 else None
    H.tube([(x, y, -19.4) for x, y in arch(3.78, 15.83, .35, PAD)], .1, 8, 'grey'); box_(-22.6, -19.3, 2.6, 15.4, .06)
    for s in S2:
        for i in range(22): z = lerp(-19.55, -22.35, i/21); H.cube(.05, 5.5, .06, s*2.61, PAD+2.8, z, 'grey')
        H.box(.14, 5.75, .14, s*2.56, PAD+2.85, -22.66, .02, 'grey'); H.cube(2.44, 5.3, .04, s*1.26, PAD+2.72, -22.63, 'grey'); [H.cube(2.4, .07, .06, s*1.26, PAD+y, -22.67, 'dark') for y in (1.1, 2.4, 3.7)]; H.cube(.06, 1.0, .08, s*2.2, PAD+1.1, -22.69, 'dark'); [H.cube(.05, 5.3, .05, s*x, PAD+2.72, -22.66, 'dark') for x in (.06, 2.44)]
        shelf(H, s, [(3.7, -18.9), (4.5, -18.9), (4.85, -17.9), (4.5, -16.9), (3.7, -16.9)], 13.1, .14); drum(H, s*4.2, 13.1, -17.9, s*(pi-.6) if 1 else 0, .95, .3)
        H.beam((s*3.75, 12.1, -17.9), (s*4.5, 12.98, -17.9), .1, .5, 'grey')
        q = [(3.72, -20.2), (4.9, -20.2), (5.75, -19.3), (5.9, -18.5), (5.76, -14.75), (3.72, -14.75)]; one(H, s, q, PAD-.02, 11.75); cab = [(s*x, z) for x, z in q]                                                 # the flying control's house
        for i, t, y, f in ((0, .5, 11.0, win(.7, .5)), (1, .5, 11.0, win(.7, .5)), (2, .5, 11.0, win(.55, .5)), (3, .28, PAD+.05, dr), (3, .78, 11.0, lambda p: p.ring(.38, .08, 0, 0, .08, 'z', 26, 8, 'red'))): a, b = cab[i], cab[i+1]; on(H, *((a, b, t) if s > 0 else (b, a, 1-t)), y, f, .012)
        H.rungs(s*5.84, PAD, 11.7, -16.3, 'x+' if s > 0 else 'x-'); stanchions(H, [(s*x, 11.75, z) for x, z in ((4.0, -14.9), (5.65, -14.9), (5.78, -18.4), (4.85, -20.05), (3.9, -20.05))], h=.9, wires=2, every=1.2)
    H.box(.5, .7, .06, 1.9, PAD+1.9, -22.7, .02, 'grey'); H.cube(.22, 5.2, .07, -1.1, PAD+2.72, -22.66, 'white')
    M = P('Lattice_Mast'); M.crease = 40; out.append(M); A = [(1.45, 15.75, -15.0), (1.87, 15.75, -18.9)]; B = [(.62, 22.2, -16.9), (.7, 22.2, -18.1)]
    J = lambda s, i, t: (s*lerp(A[i][0], B[i][0], t), lerp(A[i][1], B[i][1], t), lerp(A[i][2], B[i][2], t)); leg = [(1, 0), (1, 1), (-1, 1), (-1, 0)]
    for s, i in leg: M.rod(J(s, i, 0), J(s, i, 1), .1, 8, 'dark'); M.lathe([(.25, 0), (.25, .05), (.12, .1)], *J(s, i, 0), 'y', 10, 'dark')
    T_ = (.02, .3, .55, .77, .97)
    for k, t in enumerate(T_):
        for a in range(4): p, q = leg[a], leg[(a+1) % 4]; M.rod(J(*p, t), J(*q, t), .035, 5, 'dark'); (M.rod(J(*p, t), J(*q, T_[k+1]), .03, 4, 'dark'), M.rod(J(*q, t), J(*p, T_[k+1]), .03, 4, 'dark')) if k < 4 else None
    # the crossed yard: a deep truss drawn to its ends, and the tapering lattice over it
    Q = [(s_, z) for s_ in S2 for z in (-17.05, -17.95)]
    for s in S2:
        for z in (-17.05, -17.95):
            M.rod((0, 22.2, z), (s*5.5, 21.95, -17.5+(z+17.5)*.5), .06, 6, 'dark'); M.rod((s*.7, 20.5, z), (s*5.4, 21.6, -17.5+(z+17.5)*.5), .05, 6, 'dark'); P0 = lambda t, z=z: (s*lerp(.7, 5.4, t), lerp(22.17, 21.95, t), lerp(z, -17.5+(z+17.5)*.5, t)); P1 = lambda t, z=z: (s*lerp(.7, 5.4, t), lerp(20.5, 21.6, t), lerp(z, -17.5+(z+17.5)*.5, t))
            for k in range(8): a, b = k/8, (k+1)/8; M.rod(P0(a), P1(b), .028, 4, 'dark'); M.rod(P1(a), P0(b), .028, 4, 'dark'); M.rod(P0(b), P1(b), .028, 4, 'dark')
        for k in range(9): t = k/8; M.rod((s*lerp(.7, 5.4, t), lerp(22.17, 21.95, t), lerp(-17.05, -17.275, t)), (s*lerp(.7, 5.4, t), lerp(22.17, 21.95, t), lerp(-17.95, -17.725, t)), .028, 4, 'dark')
        M.lathe([(.16, -.55), (.19, -.5), (.19, .62), (.14, .72), (0, .74)], s*5.55, 22.3, -17.5, 'y', 14, 'dark')
    w0, w1, y0, y1 = .8, .26, 22.2, 27.2; N_ = 7; c = lambda a, b, t: (a*lerp(w0, w1, t), lerp(y0, y1, t), -17.5+b*lerp(w0, w1, t)); cr = [(1, 1), (1, -1), (-1, -1), (-1, 1)]
    for a, b in cr: M.rod(c(a, b, 0), c(a, b, 1), .05, 6, 'dark')
    for k in range(N_+1):
        for i in range(4): p, q = cr[i], cr[(i+1) % 4]; M.rod(c(*p, k/N_), c(*q, k/N_), .03, 4, 'dark'); (M.rod(c(*p, k/N_), c(*q, (k+1)/N_), .026, 4, 'dark'), M.rod(c(*q, k/N_), c(*p, (k+1)/N_), .026, 4, 'dark')) if k < N_ else None
    M.cyl(.08, .8, .1, 27.6, -17.5, 'y', 12, .02, 'dark')


def crane(out):
    C = P('Crane'); C.crease = 30; out.append(C)
    for s in S2:
        x, z = s*5.75, -12.9; C.box(.34, 5.6, .34, x, MN(z)+2.8, z, .03, 'grey'); C.box(.8, .16, .5, x-s*.1, MN(z)+5.6, z, .03, 'grey'); C.box(.2, 3.6, .24, s*5.4, 11.7, z-.05, .03, 'grey'); C.box(.5, .5, .5, s*5.45, 10.15, z+.2, .06, 'grey'); C.cyl(.2, .5, s*5.45, 11.6, z+.15, 'x', 14, .02, 'dark')
        a, b = Vector((s*5.45, 10.2, -12.6)), Vector((s*5.15, 15.0, -3.3)); C.beam(a, b, .15, .24, 'grey'); C.rod(a+Vector((0, .28, 0)), b+Vector((0, .2, 0)), .03, 5, 'dark'); C.cyl(.16, .2, *b, 'x', 16, .02, 'grey'); C.rod(b, (b.x, b.y-1.9, b.z), .025, 4, 'dark'); C.box(.14, .3, .14, b.x, b.y-1.9, b.z, .03, 'dark'); C.rod(b+Vector((0, .1, 0)), (s*5.4, 13.45, z), .025, 4, 'dark')


# ---- her landing deck and the house under it, the after launcher's house, her quarter --------------------------------------------------------------------------------------------
PO = [(4.0, -39.5), (6.15, -34.5), (6.5, -28.9), (7.0, -27.35), (8.1, -27.2), (8.45, -26.2), (8.4, -23.3), (7.6, -22.0), (6.25, -14.7)]
def pad(out):
    D = P('Landing_Deck'); D.crease = 30; out.append(D); w = [(3.9, -39.3), (5.85, -34.4), (6.1, -28.9), (6.06, -21.0), (6.05, -14.72)]
    block(D, w, lambda x, z: MN(z)-.1, PAD-.2, None); slab(D, PO, PAD, .22); v = PAD+.012
    import usn_modern as um; fl = lambda x, z: PAD+.002; um.helo_marks(D, 0, fl, -33.2, 4.55, .2); um.helo_marks(D, 0, fl, -33.2, 1.55, .16)
    for s in S2: one(D, s, [(5.9, -27.6), (7.0, -27.0), (7.65, -26.4), (7.75, -25.6), (7.7, -23.6), (7.2, -22.4), (5.9, -21.6)], AH-.02, PAD-.2, None); shelf(D, s, [(5.9, -27.6), (7.0, -27.0), (7.65, -26.4), (7.75, -25.6), (7.7, -23.6), (7.2, -22.4), (5.9, -21.6)], AH+.02, .1)
    def line(a, b, k=.12): d = (Vector((b[0]-a[0], 0, b[1]-a[1]))).normalized(); q = Vector((d.z, 0, -d.x))*k/2; A, B = Vector((a[0], v, a[1])), Vector((b[0], v, b[1])); D.add([tuple(A+q), tuple(B+q), tuple(B-q), tuple(A-q)], [(0, 1, 2, 3)], 'white')
    line((0, -33.2), (0, -37.7), .2); [line((x, -23.2), (x, -29.2)) for x in (-1.5, -.9, .9, 1.5)]; E = [(5.0, -27.4), (6.15, -28.9), (5.85, -34.5), (3.75, -39.2)]; [line((s*a[0], a[1]), (s*b[0], b[1]), .1) for s in S2 for a, b in zip(E, E[1:])]; line((3.75, -39.2), (-3.75, -39.2), .1); [line((s*5.0, -27.4), (s*2.6, -27.2), .1) for s in S2]
    for s in S2:
        for (a, b), n in zip(zip(E[1:], E[2:]), (4, 4)): [D.box(.16, .16, .16, s*(lerp(a[0], b[0], i/n)+.2), PAD+.06, lerp(a[1], b[1], i/n), .03, 'grey') for i in range(n+1)]
        D.beam((s*2.75, PAD+.05, -22.8), (s*3.2, PAD+.05, -27.0), .12, .12, 'grey')
        q = [(s*x, z) for x, z in w]; W_ = lambda i, t, y, f, k=.012: on(D, *((q[i], q[i+1], t) if s > 0 else (q[i+1], q[i], 1-t)), y, f, k)
        W_(3, .5, 8.9, grille(1.3, .45, 3)); W_(3, .22, MN(-19)+.05, dr); W_(3, .8, 6.4, lambda p: p.ring(.4, .085, 0, 0, .09, 'z', 26, 8, 'red')); [W_(3, t, y, drum_(r)) for t, y, r in ((.05, 7.3, .15), (.05, 6.6, .15), (.35, 7.4, .15), (.5, 7.5, .22), (.62, 7.4, .15), (.74, 7.4, .15), (.3, 8.9, .15))]
        W_(1, .25, 8.35, lambda p: p.box(1.3, .95, .3, 0, 0, .15, .05, 'grey')); W_(1, .62, 8.3, win(.4, .55)); W_(1, .8, 8.5, drum_(.17)); W_(0, .25, 8.5, drum_(.17)); W_(0, .55, 8.5, drum_(.22)); D.stairs((s*6.75, AH, -30.4), (s*6.6, PAD-.15, -28.2), .6)
        # the leaf of the magazine's door at the corner, the pillar at her side under the shelf
        with D.at(T(s*4.15, AH, -39.3) @ RY(s*.5)): D.box(1.25, 1.75, .12, 0, .95, -.1, .03, 'grey'); [D.cube(.06, 1.7, .08, a, .95, -.2, 'grey') for a in (-.45, 0, .45)]
        W_(0, .12, 8.6, grille(.9, .6, 4))
        P_ = lambda y, a, b: [(s*(ME(-25)-.02), y, a), (s*(ME(-25)-.02), y, b), (s*(ME(-25)-.3), y, b), (s*(ME(-25)-.3), y, a)]; D.loft([P_(MN(-25)-.05, -24.0, -25.9), P_(MN(-25)+.55, -24.4, -25.5), P_(6.6, -24.4, -25.5), P_(7.15, -24.1, -26.3)], 'grey', caps=True)
def after(out):
    A = P('After_House'); A.crease = 30; out.append(A); w = [(2.25, -48.9), (7.3, -40.6), (6.6, -36.2), (6.6, -26.6)]
    block(A, w, lambda x, z: MN(z)-.1, AH); q = [(2.3, -48.95), (7.35, -40.65), (7.75, -39.5), (7.8, -35.0), (8.3, -34.6), (8.3, -33.4), (7.7, -32.8), (7.8, -29.5), (8.3, -29.3), (8.3, -26.0), (6.0, -26.0)]; [shelf(A, s, [(x, z) for x, z in [(5.9, -38.5)]+q[1:]], AH+.01, .16) for s in S2]
    for s in S2:
        p_ = [(s*x, z) for x, z in w]; W_ = lambda i, t, y, f, k=.012: on(A, *((p_[i], p_[i+1], t) if s > 0 else (p_[i+1], p_[i], 1-t)), y, f, k)
        for t, y, r in ((.08, 6.6, .22), (.8, 6.6, .18), (.87, 6.6, .18)): W_(0, t, y, drum_(r))
        W_(0, .42, MN(-45)+.06, dr); [W_(0, t, 5.95, lambda p: p.ring(.42, .09, 0, 0, .09, 'z', 26, 8, 'red')) for t in (.22, .72)]; A.cube(.2, .5, .2, s*1.5, AH-.6, -48.95, 'dark') if 0 else None
        for y in (4.95, 5.85): [rafts(A, s*7.75, y-.15, z) for z in (-26.9, -28.45, -30.0, -31.55)]
        for z in (-26.1, -27.7, -29.2, -30.8, -32.3): A.beam((s*7.4, MN(z), z), (s*7.4, AH-.1, z), .08, .08, 'grey')
        x = s*8.05; A.box(.08, .1, 7.9, x, 6.12, -36.8, .02, 'grey'); A.box(.08, .1, 7.9, x, 4.95, -36.8, .02, 'grey'); [A.cube(.05, 1.15, .14, x, 5.53, lerp(-33.0, -40.6, i/27), 'grey') for i in range(28)]; [A.beam((x-s*.05, MN(z)-.02, z), (x-s*.05, 6.1, z), .1, .1, 'grey') for z in (-32.9, -36.8, -40.7)]; A.cube(.02, 1.1, 7.7, x-s*.05, 5.53, -36.8, 'dark')
        A.box(1.75, .06, 1.75, s*6.27, AH+.04, -38.76, .02, 'grey') if 0 else None
    A.stairs((1.35, MN(-50.4), -50.1), (1.35, AH, -49.0), .6); stanchions(A, [(2.2, AH, -48.7), (-2.2, AH, -48.7)], h=.95, wires=2, every=1.4)
def quarter(out):
    Q = P('Quarterdeck'); Q.crease = 32; out.append(Q); z = -56.5; v = MN(z); ring_wall(Q, z, v, -1, 5.0); Q.lathe([(3.1, v-.1), (3.1, v+.2), (2.95, v+.25), (0, v+.25)], 0, 0, z, 'y', 64, 'grey')
    V = [(2.0, v-.05, -59.9), (1.95, MN(-65)-.05, -65.1), (-1.95, MN(-65)-.05, -65.1), (-2.0, v-.05, -59.9), (1.95, 6.9, -60.2), (1.85, 6.75, -62.6), (1.7, 6.15, -65.1), (-1.7, 6.15, -65.1), (-1.85, 6.75, -62.6), (-1.95, 6.9, -60.2)]; solid(Q, V, [(0, 4, 5, 6, 1), (3, 9, 8, 7, 2), (1, 2, 7, 6), (6, 7, 8, 5), (5, 8, 9, 4), (0, 3, 9, 4)], 'grey'); [(Q.push(T(s*1.97, 6.1, a) @ RY(s*pi/2)), drum_(.18)(Q), Q.pop()) for s in S2 for a in (-60.9, -62.2)]
    [reel(Q, x, MN(-67.5), -67.9, 0, .52, 1.1) for x in (-1.45, -.1, 1.25)]; reel(Q, 2.95, MN(-61.6), -61.7, pi/2*0, .5, 1.1)
    for s in S2:
        R = [(7.25, -14.0), (7.35, -42.5), (6.9, -46.0), (6.0, -50.0), (5.15, -54.0), (4.75, -58.5), (4.3, -62.5), (4.0, -66.0), (3.75, -75.0)]                                             # the tracks along her deck and round her quarter
        from nakhimov_lines import smooth as sm; f = sm([(z_, x) for x, z_ in R]); [Q.tube([(s*(f(z_)+e), MN(z_)+.07, z_) for z_ in [lerp(-14.0, -75.6, i/46) for i in range(47)]], .05, 5, 'grey') for e in (-.2, .2)]
        [Q.tube([(s*x, MN(-51)+.07, z_+e*1.0) for x, z_ in ((6.15, -49.3), (4.6, -50.7), (2.4, -51.45), (0, -51.6))], .05, 5, 'grey') for e in (-.2, .2)]
        Q.lathe([(.55, 0), (.55, .5), (.42, .56), (.42, .6), (.36, .95), (.56, 1.05), (.56, 1.2), (.3, 1.24), (0, 1.24)], s*5.71, MN(-64.5), -64.5, 'y', 30, 'grey'); Q.ring(.43, .05, s*5.71, MN(-64.5)+.66, -64.5, 'y', 28, 6, 'red')
        for z_ in (-51.5, -59.8, -72.8): x = s*(ME(z_)-.62); Q.box(.5, .1, 1.8, x, MN(z_)+.05, z_, .02, 'dark'); [Q.lathe([(.14, .08), (.12, .4), (.24, .46), (.24, .56), (0, .6)], x, MN(z_), z_+e, 'y', 18, 'grey') for e in (-.5, .5)]
        x, z_ = s*5.29, -75.4; y = MN(z_); Q.lathe([(.85, 0), (.85, .14), (.8, .18), (.8, .36), (.7, .42), (.55, .46), (0, .46)], x, y, z_, 'y', 32, 'grey'); Q.loft([[(x+a*k, y+h, z_+b*k) for a, b in ((-.42, -.4), (-.42, .4), (.42, .4), (.42, -.4))] for h, k in ((.44, 1), (.9, .9), (1.12, .5))], 'grey', caps=True); [Q.rod((x+e, y+.82, z_-.3), (x+e, y+.9, z_-1.25), .055, 8, 'gun') for e in (-.12, .12)]
        Q.loft([[(x+s*.5+a, y+h, z_-1.0) for a, h in ((-.34, .0), (.34, .0), (.34, .34), (-.34, .34))], [(x+s*.5+a, y+h, z_-2.55) for a, h in ((-.34, .16), (.34, .16), (.34, .42), (-.34, .42))]], 'grey', caps=True); Q.cube(.5, .03, 1.4, x+s*.5, y+.4, z_-1.75, 'dark') if 0 else None
    Q.tube([(0, MN(-77.5), -77.6), (0, MN(-77.5)+3.5, -79.2)], .05, 7, 'dark'); [Q.rod((s*1.2, MN(-76), -76.0), (0, MN(-77)+1.5, -78.25), .03, 5, 'dark') for s in S2]


def rigging(out):
    R = P('Rigging'); R.crease = 40; out.append(R)
    for s in S2:
        for k in range(4): R.tube([(s*(3.6+.45*k), 21.1, 1.0-.1*k), (s*(3.9+.25*k), 12.2, .5-.12*k)], .02, 4, 'dark')
        R.tube([(s*1.4, 21.9, 1.0), (s*1.3, 22.0, -6.0), (s*4.5, 22.1, -17.3)], .018, 4, 'dark')
        for k in (0, .3): R.tube([(s*(1.6+k), 21.5-k*.5, .8), (s*(1.7+k), 21.2-k*.5, -4.5), (s*(2.0+k), 17.9, -8.0)], .018, 4, 'dark')
        for k in (0, .3, .6): R.tube([(s*(2.4+k*.5), 20.9, -17.5), (s*(3.6+k*.6), 15.6, -15.4), (s*(4.9+k*.5), 11.8, -14.9)], .018, 4, 'dark')
        R.tube([(s*5.5, 21.9, -17.5), (s*3.7, 15.7, -19.2)], .018, 4, 'dark')
