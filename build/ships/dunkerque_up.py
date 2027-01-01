"""Steel Currents: Naval Battles. The Dunkerque's upperworks, traced off the owner's three pictures of her (1 Jan 2027): a camera was solved for
each, and the heights and places below were read through two of them at least. Her square-sided tower with its glazed head and three directors
one over another, the round conning tower with the closed bridge wrapped round its front, the funnel with its black hooded cap, the lamps'
house beside it, the after tower in rings, the hangar and the folding crane, the boats between. Outlines run from aft up her port side. Metres."""
from richelieu_up import *
import richelieu_up as ru

SP, HR, BD = 9.33, 12.2, 16.85                                                         # the deck amidships by her houses; the roof of the long house; her bridge deck
AR = 13.5                                                                            # the after house's roof
LAMPS = []
TWIN, BEAM4, MID4 = (11.7, -12.3), (8.5, -50.2), -58.2                                 # her 130s: the twins on her beam, the quadruples either side, the one over the hangar
NOTCH = lambda a: (TWIN[0]-5.15*math.sin(a), TWIN[1]-5.15*math.cos(a))


def house_d(p, B_, z0, foot, y0, y1):
    "a director's house: flat plates, a chamfered plate each side of its flat face, its foot drawn in to the roller path, laps at the corners"
    o = mirror(B_); k = lambda e, y: [(x*e, y, z0+(z-z0)*e) for x, z in o]; p.loft([k(foot, y0-.3), k(1, y0)], 'grey', caps=True); p.prism(o, y0, y1, 'grey', bottom=False); p.prism([(x*1.012, z0+(z-z0)*1.012) for x, z in o], y1-.06, y1+.03, 'grey'); p.tube([(x*1.006, y0+.02, z0+(z-z0)*1.006) for x, z in o], .03, 5, 'grey', closed=True)
    for a, c in zip(o, o[1:]):
        p.cube(.06, y1-y0, .06, a[0], (y0+y1)/2, a[1], 'grey')
        if math.dist(a, c) > 1.5: w = math.atan2(-(c[1]-a[1]), c[0]-a[0]); p.push(T((a[0]+c[0])/2, (y0+y1)/2, (a[1]+c[1])/2) @ RY(w)); p.cube(.05, y1-y0-.1, .03, 0, 0, 0, 'grey'); p.pop()


def hoods(p, m, w, n, h=.7, d=.5):
    "the row of small humped covers over a director's eyes: grey, a dark slit under the lip of each"
    k = w/n
    with p.at(m):
        for i in range(n):
            x = -w/2+k*(i+.5); a = k*.4; f = [(-a*(1 if j < 1 else math.cos(pi*j/10)) if j < 10 else a, 0) for j in range(0)]; q = [(-a, 0)]+[(-a*math.cos(t), h-a+a*math.sin(t)) for t in [pi*j/10 for j in range(11)]]+[(a, 0)]
            p.loft([[(x+u, v, -.1) for u, v in q], [(x+u, v, d*.55) for u, v in q], [(x+u*.8, v*.9, d*.75) for u, v in q]], 'grey', caps=True); p.cube(a*1.1, h*.22, .03, x, h*.45, d*.76, 'black'); p.cube(a*1.4, .035, .1, x, h*.6, d*.78, 'grey')


def walls(p, pts, y0, y1, every=1.9, t=.09, s=(1, -1)):
    "the butt straps of a wall's plates and the angle along its foot"
    for a, b in zip(pts, pts[1:]):
        n = max(1, round(math.dist(a, b)/every))
        for i in range(n):
            x, z, w = wallspot(a, b, (i+.5)/n)
            for q in s: p.push(T(q*x, 0, z) @ RY(q*w)); p.cube(t, y1-y0-.06, .022, 0, (y0+y1)/2, .008, 'grey'); p.pop()


def scut(p, a, b, t, y, r=.19, s=(1, -1)):
    for q in s: x, z, w = wallspot(a, b, t); p.push(T(q*x, y, z) @ RY(q*w)); p.port(0, 0, 0, 'z+', r); p.pop()


def fan(p, x, y, z, yaw, r=.62):
    "the round black mouth of a fog horn's sound trap: a ring, a dark disc ribbed across, a bar down it"
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(r, -.1), (r, .2), (r*.9, .24), (r*.86, .14), (0, .14)], 0, 0, 0, 'z', 32, 'dark'); [p.ring(r*k, .018, 0, 0, .15, 'z', 28, 4, 'black') for k in (.3, .5, .7)]; p.beam((0, -r*.95, .2), (0, r*.95, .2), .07, .05, 'grey')
        for i in range(8): a = pi*i/4; p.rod((0, 0, .16), (r*.84*math.cos(a), r*.84*math.sin(a), .16), .012, 4, 'black')


# ---- the long house on her deck, the one under her bridge ---------------------------------------------------------------------------------------------------
HOUSE = [(9.05, -30.7), (9.05, -20.4), (8.5, -16.6)]+[NOTCH(a) for a in (.72, .95, 1.2, 1.45, 1.7, 1.95, 2.15)]+[(9.1, -6.6), (8.75, -2.2), (7.3, 1.4), (5.3, 6.2), (3.7, 8.3)]
def house(out, U):
    A = P('Bridge_House'); A.crease = 34; out.append(A); o = mirror(HOUSE); A.prism(o, SP-.55, HR, 'grey', top=False, bottom=False); deck_plate(A, outset(o, .09, True), HR+.02, .1)
    walls(A, [HOUSE[0], HOUSE[1], HOUSE[2]], SP, HR, 1.7); walls(A, HOUSE[-5:], SP, HR, 1.7); walls(A, HOUSE[2:-4], SP, HR, 9)
    for s in (1, -1):
        # the row of openings in her side abaft the twin 130s: some open and dark, some shut with a lid
        a, b = HOUSE[1], HOUSE[0]
        for i in range(9):
            z = -18.9-1.27*i if i else -18.6; z = lerp(a[1]-.6, b[1]+.9, i/8); A.push(T(s*9.05, 10.95, z) @ RY(s*pi/2)); A.tube([(-.36, -.5, .03), (.36, -.5, .03), (.36, .5, .03), (-.36, .5, .03)], .045, 5, 'grey', closed=True)
            A.cube(.66, .94, .02, 0, 0, .012, 'black') if i in (1, 2, 3, 4) else A.box(.66, .94, .05, 0, 0, .03, .02, 'grey'); A.pop()
        A.locker(s*9.5, SP-.1, -27.6, .95, .55, .6, s*pi/2, 'grey'); A.lathe([(.5, -.3), (.5, .2), (.3, .42), (0, .48)], s*9.15, SP+.5, -24.0, 'y', 22, 'grey'); ladder_(A, s*8.3, SP, HR+.2, -30.76, pi)
        doors(A, HOUSE[2], HOUSE[1], SP+.1, (.5,), .7, 1.7, (s,)); doors(A, HOUSE[4], HOUSE[5], SP+.1, (.5,), .7, 1.6, (s,)); doors(A, HOUSE[7], HOUSE[8], SP+.1, (.5,), .7, 1.6, (s,)); doors(A, HOUSE[-5], HOUSE[-4], SP+.1, (.4,), .7, 1.6, (s,)); doors(A, HOUSE[-3], HOUSE[-2], SP+.1, (.3, .75), .7, 1.6, (s,))
        for t in (.2, .8): scut(A, HOUSE[-4], HOUSE[-3], t, 11.2, .2, (s,)); scut(A, HOUSE[-5], HOUSE[-4], t, 11.2, .2, (s,))
        A.box(.8, 1.1, .6, s*7.2, SP+.55, 3.2, .05, 'grey'); lines_on(A, two([(9.0, -6.9), (8.65, -2.2), (7.2, 1.3), (5.2, 6.0), (3.75, 7.9)], s), HR+.02, every=1.4); lines_on(A, two([(8.95, -30.6), (8.95, -21.0)], s), HR+.02, every=1.6)
        # the crews' ventilators in a row by the signal house, a ladder up to her bridge, lockers
        for x, z in ((8.1, -1.6), (7.7, .1), (8.3, -4.3)): A.lathe([(.34, 0), (.34, .1), (.26, .18), (.24, .75), (.34, .8), (.34, .92), (.14, 1.05), (.1, 1.25), (0, 1.3)], s*x, HR+.02, z, 'y', 22, 'grey'); A.rod((s*x, HR+1.2, z), (s*(x-.35), HR+1.45, z+.1), .05, 6, 'grey')
        A.stairs((s*4.4, HR, 9.0-2.2), (s*3.9, BD, 4.0), .7); A.stairs((s*8.3, HR, -5.6), (s*9.6, 15.0, -3.6), .7); ready_box(A, s*4.7, HR, 1.8, 1.2, .8, .5, s*pi/2); hosereel(A, s*5.6, HR, 3.6, s*.5, .4, .6); ready_box(A, s*6.9, HR, -9.0, 1.3, .8, .55, 0); mushroom(A, s*5.0, HR, -10.2, .4, .6)
    A.door(0, SP+.1, -30.7, 'z-', .8, 1.7); return A


# ---- her conning tower, the closed bridge round its front, the wings ---------------------------------------------------------------------------
ZC = 8.5
WH = [(2.75, 9.5), (3.85, 12.2), (3.05, 13.35), (1.5, 13.8)]
WING = [(6.55, .1), (6.3, 4.4), (5.9, 7.2), (5.1, 9.9), (3.85, 12.2)]
def bridge(out):
    K = P('Conning_Tower'); K.crease = 34; out.append(K); K.lathe([(2.72, SP-.7), (2.72, SP+.1), (2.5, SP+.2), (2.5, 14.0), (2.82, 14.1), (2.82, 18.3), (2.7, 18.42), (0, 18.46)], 0, 0, ZC, 'y', 76, 'grey'); [K.ring(2.51, .025, 0, v, ZC, 'y', 76, 4, 'grey') for v in (11.0, 12.6)]; K.ring(2.84, .05, 0, 14.2, ZC, 'y', 76, 5, 'grey'); K.lathe([(2.68, 18.44), (0, 18.475)], 0, 0, ZC, 'y', 72, 'slate')
    for a in (-1.25, -.8, -.4, .0, .4, .8, 1.25): K.push(T(0, 0, ZC) @ RY(a)); [K.beam((0, 14.0, 2.86), (0, 15.9, 2.86), .07, .07, 'dark') if abs(a) > .1 else None]; K.pop()           # the straps round the thick wall under her bridge
    for a in (1.75, 2.15, -1.75, -2.15): K.push(T(0, 17.7, ZC) @ RY(a)); K.cube(.8, .14, .05, 0, 0, 2.81, 'black'); K.cube(.9, .04, .1, 0, .1, 2.83, 'grey'); K.pop()
    for a, v in ((.9, 10.6), (-.9, 10.6), (.3, 11.9), (-.3, 11.9)): K.push(T(0, v, ZC) @ RY(a)); K.port(0, 0, 2.5, 'z+', .18); K.pop()
    for a in (.55, 1.15, 1.9, 2.6, -.55, -1.15, -1.9, -2.6): x, z = 2.35*math.sin(a), ZC+2.35*math.cos(a); K.lathe([(.17, 0), (.17, .16), (.13, .2), (.13, .36), (0, .38)], x, 18.45, z, 'y', 14, 'grey'); K.box(.24, .2, .24, x, 18.9, z, .03, 'grey', RY(a)); K.cube(.16, .11, .02, x+.13*math.sin(a), 18.91, z+.13*math.cos(a), 'glass', RY(a))
    # the closed bridge: eight flat panes' width, its flared foot, its eaved roof; the two halves of the wings run aft from it
    B = P('Bridge'); B.crease = 32; out.append(B); o = mirror(WH); B.loft([[(x*.8, 15.5, 10.6+(z-10.6)*.8) for x, z in o], [(x, 16.1, z) for x, z in o], [(x, 17.2, z) for x, z in o]], 'grey', caps=False); B.prism([(x*.8, 10.6+(z-10.6)*.8) for x, z in o], 15.44, 15.5, 'grey'); B.prism(outset(o, -.1, True), 16.19, 16.25, 'deck'); B.loft([[(x, 18.16, z) for x, z in o], [(x, 18.42, z) for x, z in o]], 'grey', caps=True); i_ = outset(o, -.28, True); B.prism(i_, 17.15, 18.2, 'black', bottom=False, top=False); deck_plate(B, outset(o, .12, True), 18.5, .1)
    fn.framed(B, Line([WH[3], (-WH[3][0], WH[3][1])]), 17.2, .96, .74, visor=0, wipe=2)
    for s in (1, -1):
        for a, b, n in ((WH[0], WH[1], 4), (WH[1], WH[2], 3), (WH[2], WH[3], 3)): fn.framed(B, Line(side([a, b], s)), 17.2, .96, math.dist(a, b)/n-.001, visor=0, wipe=2 if b[1] > 13.5 else 0)
        w = two(WING, s); q = [(x-(s*.9 if i < 4 else s*.5), z) for i, (x, z) in enumerate(w)] if s > 0 else [(x+(.9 if i > 0 else .5), z) for i, (x, z) in enumerate(w)]
        fl = mirror([(6.5, .1), (6.25, 4.4), (5.85, 7.2), (5.05, 9.9), (3.8, 12.1)]) if s > 0 else None
        if fl: B.prism(fl, BD-.16, BD-.03, 'grey', top=False); B.prism(fl, BD-.04, BD, 'slate', bottom=False)
        screen(B, w, BD-.18, BD+1.02, 1.05, False, .2); B.tube([(x, BD+1.02, z) for x, z in w], .05, 6, 'grey'); [B.beam((s*3.2, BD-.2, z), (s*x, BD-.2, z), .1, .16, 'grey') for z, x in ((9.6, 5.0), (7.2, 5.8), (4.4, 6.2), (1.6, 6.4))]
        for z, x in ((7.2, 5.55), (2.0, 6.15)): B.rod((s*x, HR, z), (s*x, BD-.15, z), .1, 10, 'grey'); B.lathe([(.2, 0), (.2, .08), (.1, .2)], s*x, HR, z, 'y', 14, 'grey')
        pelorus(B, s*5.1, BD, 8.6); target_post(B, s*5.4, BD, 5.4, s*1.0); flagbag(B, s*3.9, BD, 6.6, 1.5); ready_box(B, s*3.3, BD, 7.0, .9, .7, .45, s*pi/2) if s < 0 else None; B.box(.5, .9, .12, s*5.98, BD+.5, 6.0, .03, 'grey', RY(s*pi/2))
        # the light gun's round stage outboard of it, hung on two legs, open rails round it
        x0, z0 = 6.95, 2.45; B.lathe([(2.05, 15.22), (2.05, 15.36), (0, 15.36)], s*x0, 0, z0, 'y', 48, 'grey'); B.lathe([(2.03, 15.36), (0, 15.37)], s*x0, 0, z0, 'y', 48, 'slate'); B.ring(2.06, .05, s*x0, 15.3, z0, 'y', 48, 6, 'grey'); lines_on(B, [(s*(x0+1.98*math.sin(a)), z0-1.98*math.cos(a)) for a in [lerp(.35, pi-.35, i/14) for i in range(15)]], 15.37, every=.9)
        [B.rod((s*(x0+1.3), SP if z0+q > 3.8 else HR, z0+q), (s*(x0+1.3), 15.2, z0+q), .09, 9, 'grey') for q in (-1.1, 1.1)]; B.rod((s*(x0+.0), HR, z0-1.5), (s*x0, 15.2, z0-1.5), .09, 9, 'grey'); B.box(.7, .9, .12, s*6.45, BD+.35, 2.0, .03, 'grey', RY(s*pi/2)); ladder_(B, s*5.1, 15.4, BD+.9, z0+1.4, s*pi/2)
        # the signal house out at the wing's after end: red to port, green to starboard, the small director on its roof
        bx = [(8.9, -1.5), (10.9, -1.5), (11.5, -.9), (11.5, .5), (10.9, 1.1), (8.9, 1.1)]; B.prism(side(bx, s), 15.0, 16.5, 'grey', top=False); B.prism(side(bx, s), 15.08, 15.12, 'slate', bottom=False); screen(B, side(bx[:], s)+[side(bx, s)[0]], 15.0, 17.15, 1.0, False, .16); B.tube([(x, 17.15, z) for x, z in side(bx, s)], .05, 6, 'grey', closed=True); B.prism(side([(9.1, -1.3), (10.8, -1.3), (11.3, -.8), (11.3, .4), (10.8, .9), (9.1, .9)], s), 16.9, 17.0, 'slate')
        B.cube(.04, .55, .95, s*11.53, 16.5, -.3, 'red' if s > 0 else 'blue'); B.box(.3, .9, .08, s*11.66, 16.45, .3, .02, 'grey'); B.beam((s*6.4, BD-.1, -.2), (s*9.0, 16.4, -.5), .45, .2, 'grey'); B.beam((s*6.4, BD+.8, .4), (s*9.0, 17.0, .4), .06, .08, 'grey'); B.beam((s*6.4, BD-.3, 1.2), (s*9.0, 15.4, .8), .2, .3, 'grey')
        B.lathe([(.42, HR), (.42, 14.5), (.9, 15.0)], s*9.9, 0, -.3, 'y', 26, 'grey'); [B.rod((s*x, HR-3 if x > 9.1 else HR, z), (s*x, 15.0, z), .08, 8, 'grey') for x, z in ((10.9, .8),)]
        B.lathe([(.55, 17.0), (.55, 17.3), (.95, 17.4), (.95, 18.5), (.85, 18.62), (0, 18.66)], s*9.9, 0, -.3, 'y', 30, 'grey'); hoods(B, T(s*9.9, 17.72, -.3) @ RY(s*.55) @ T(0, 0, .9), 1.35, 3, .72, .3); [B.cyl(.13, .55, s*9.9+q*1.1*math.cos(.55), 18.0, -.3-s*q*1.1*math.sin(.55), 'x', 12, .02, 'white') for q in (-1, 1)]
        B.lathe([(.38, 18.64), (.38, 19.1), (.22, 19.25), (.2, 19.6), (.3, 19.65), (.28, 19.9), (0, 19.95)], s*9.9, 0, -.55, 'y', 20, 'grey')
    w_ = [(4.7, .6), (4.5, 4.4), (3.9, 7.4), (2.0, 7.9)]; B.prism(mirror(w_), HR, BD-.1, 'grey', bottom=False, top=False); walls(B, w_[:3], HR, BD-.2, 1.5)
    for s in (1, -1): [scut(B, w_[0], w_[1], t_, 14.9, .17, (s,)) for t_ in (.2, .33, .8)]; doors(B, w_[1], w_[2], HR+.1, (.5,), .7, 1.7, (s,))
    # the walk from her bridge's roof back to the tower; the fighting director on its low pedestal on the conning tower
    B.prism(mirror([(1.9, 3.6), (1.9, 7.2)]), 18.28, 18.44, 'slate'); lines_on(B, [(1.85, 5.0), (1.85, 6.4)], 18.44, every=.8); lines_on(B, [(-1.85, 6.4), (-1.85, 5.0)], 18.44, every=.8)
    D_ = P('Fore_Director'); D_.crease = 20; out.append(D_); z = 9.0; D_.loft([[(x, v, z+q) for x, q in C(0, 0, 1, 32) for x, q in [(x*1.05*k, q*1.45*k)]] for v, k in ((18.44, 1.0), (18.95, 1.0), (19.05, .93))], 'grey', caps=True); D_.lathe([(.85, 19.0), (.85, 19.25)], 0, 0, z, 'y', 36, 'grey')
    b = mirror([(.75, z-1.3), (1.05, z-.9), (1.05, z+.75), (.7, z+1.25)]); D_.loft([[(x, 19.22, q) for x, q in b], [(x, 21.15, q) for x, q in b], [(x*.9, 21.3, z+(q-z)*.9) for x, q in b]], 'grey', caps=True); t = [(x*.72, z+.1+(q-z)*.62) for x, q in b]; D_.loft([[(x, 21.3, q) for x, q in t], [(x*.94, 21.95, q) for x, q in t], [(x*.8, 22.1, q) for x, q in t]], 'grey', caps=True)
    for s in (1, -1):
        D_.lathe([(.62, 0), (.52, .3), (.3, .75), (.24, .8), (.24, 1.45), (.28, 1.5), (.28, 1.75), (0, 1.75)], s*1.02, 20.25, z, 'x' if s > 0 else '-x', 26, 'grey'); D_.cube(.24, .2, .03, s*2.6, 20.25, z+.28, 'glass'); D_.cube(.05, .5, .04, s*1.07, 20.9, z+.62, 'dark'); [D_.cube(.02, .3, .3, s*.76, 21.62, z+.1+k*.42, 'black') for k in (-1, 0, 1)]; D_.door(s*.0+s*.35, 19.35, z-1.3, 'z-', .5, 1.5) if s > 0 else None
    for x in (-.45, 0, .45): D_.cube(.32, .32, .03, x*.9, 21.62, z+.88, 'black'); D_.cube(.36, .05, .16, x*.9, 21.82, z+.92, 'grey')
    D_.cube(1.1, .05, .03, 0, 20.3, z+1.26, 'dark'); D_.box(.7, .5, .2, 0, 20.3, z+1.3, .04, 'grey')


# ---- her tower ----------------------------------------------------------------------------------------------------------------------------------------------------
LOW = [(2.9, -4.75), (3.35, -4.0), (2.05, 4.9)]                                      # the lower tower: a flat wall aft, flat sides drawing in to a narrow flat front
TOPS = [(2.9, -4.75), (3.35, -4.0), (2.15, 2.75)]                                   # the same above the gallery, its front set back
BAY = [(3.3, -2.4), (2.12, 4.55)]; HEAD = [(3.15, -5.25), (3.6, -4.5), (3.5, -2.6), (3.1, -2.2), (2.5, 4.3)]
def tower(out):
    A = P('Tower'); A.crease = 24; out.append(A); o = mirror(LOW); A.prism(o, HR, 20.5, 'grey', top=True, bottom=False); u = mirror(TOPS); A.prism(u, 20.4, 30.2, 'grey', top=True, bottom=False)
    for y in (14.6, 18.75): A.tube([(x*1.003, y, z*1.003) for x, z in o], .028, 4, 'grey', closed=True)
    for y in (24.15, 27.0): A.tube([(x*1.003, y, z*1.003) for x, z in u], .028, 4, 'grey', closed=True)
    for q, a, b in ((LOW, HR, 20.5), (TOPS, 20.5, 30.0)):
        for x, z in mirror(q): A.cube(.09, b-a, .09, x, (a+b)/2, z, 'grey')
    walls(A, [LOW[1], LOW[2]], HR, 20.4, 2.2); walls(A, [TOPS[1], TOPS[2]], 21.5, 28.0, 2.2); [A.cube(.08, 7.8, .022, x, 16.4, -4.76, 'grey') for x in (-1.2, 1.2)]; [A.cube(.08, 7.6, .022, x, 25.6, -4.76, 'grey') for x in (-1.1, 1.1)]
    # the scuttles as they stand in the pictures, slits, doors; ladders up her after corners; cables down her side
    for t, y in ((.16, 19.6), (.42, 19.6), (.12, 17.7), (.38, 17.7), (.62, 17.7), (.9, 17.7), (.28, 15.0), (.7, 15.0), (.5, 13.4)): scut(A, LOW[1], LOW[2], t, y, .17)
    for t, y in ((.2, 23.2), (.42, 23.2), (.62, 23.2), (.1, 26.8), (.68, 26.9), (.3, 22.0), (.74, 21.9), (.88, 22.0)): scut(A, TOPS[1], TOPS[2], t, y, .17)
    for t in (.72, .82, .5): 
        x, z, w = wallspot(LOW[1], LOW[2], t)
        for s in (1, -1): A.push(T(s*x, 18.35, z) @ RY(s*w)); A.cube(.42, .11, .03, 0, 0, .01, 'black'); A.cube(.5, .03, .09, 0, .08, .03, 'grey'); A.pop()
    for x, y in ((-1.7, 18.6), (.1, 18.4), (-1.7, 15.6), (.1, 15.4), (-1.6, 13.4), (.2, 13.2), (1.9, 15.8), (-.6, 22.5), (1.1, 23.5), (-1.9, 28.9), (.9, 29.2)): A.port(x, y, -4.75, 'z-', .17)
    A.door(-1.2, 24.95, -4.76, 'z-', .7, 1.7); A.door(1.4, HR+.1, -4.76, 'z-', .75, 1.7); A.door(1.3, 20.75, -4.76, 'z-', .7, 1.6); A.box(.9, .7, .2, -1.6, 27.6, -4.8, .03, 'grey')
    for s in (1, -1):
        doors(A, TOPS[1], TOPS[2], 24.5, (.84,), .68, 1.75, (s,)); doors(A, LOW[1], LOW[2], BD+.1, (.78,), .68, 1.7, (s,)); doors(A, TOPS[1], TOPS[2], 20.7, (.93,), .62, 1.5, (s,)); ladder_(A, s*3.42, HR, 20.4, -3.6, s*pi/2*1.06, .4); A.tube([(s*2.25, 21.2, 2.35), (s*2.25, 28.2, 2.35), (s*2.3, 28.6, 2.2)], .05, 7, 'dark'); A.tube([(s*2.5, HR, -4.85), (s*2.5, 20.4, -4.85)], .07, 8, 'dark'); A.tube([(s*2.35, HR, -4.83), (s*2.35, 29.9, -4.83)], .045, 7, 'grey')
        A.tube([(s*(3.4-.2*(k)), 24.6, -3.0+1.1*k) for k in (0, 0)][:1]+[(s*3.28, 27.8, -3.0)], .04, 6, 'grey')
        x, z, w = wallspot(TOPS[1], TOPS[2], .5); A.push(T(s*x, 21.85, z) @ RY(s*w)); A.cube(1.9, .7, .03, 0, 0, .01, 'dark'); A.tube([(-.95, -.35, .03), (.95, -.35, .03), (.95, .35, .03), (-.95, .35, .03)], .03, 4, 'grey', closed=True); A.port(.35, 0, .03, 'z+', .18); A.pop()

    # the gallery at her front: a second closed bridge with square lights, its bulwark carried on along her side and round the wide stage aft
    G = P('Tower_Gallery'); G.crease = 30; out.append(G); f = [(2.55, 1.9), (2.85, 4.4), (2.1, 5.55)]; o = mirror(f); G.loft([[(x*.72, 19.3, 3.4+(z-3.4)*.66) for x, z in o], [(x, 20.45, z) for x, z in o], [(x, 20.6, z) for x, z in o]], 'grey', caps=True); G.prism(o, 20.55, 21.35, 'grey', top=False, bottom=False); G.prism(outset(o, -.22, True), 21.3, 22.1, 'black', top=False, bottom=False); G.prism(o, 22.02, 22.45, 'grey', bottom=True)
    for s in (1, -1):
        for a, b, n in ((f[0], f[1], 3), (f[1], f[2], 2)): fn.framed(G, Line(side([a, b], s)), 21.35, .68, math.dist(a, b)/n-.001, visor=.0, wipe=0)
    fn.framed(G, Line([f[2], (-f[2][0], f[2][1])]), 21.35, .68, .83, visor=0, wipe=2); G.prism(mirror([(2.95, 1.9), (3.25, 4.5), (2.35, 5.85)]), 22.42, 22.52, 'grey'); G.prism(mirror([(2.9, 1.9), (3.2, 4.45), (2.3, 5.8)]), 22.52, 22.53, 'slate')
    R_ = mirror([(2.3, 2.6), (2.62, 3.6), (2.45, 4.7), (1.95, 5.5), (1.1, 6.0), (.35, 6.15)]); G.wall(R_, lambda x, z: 22.45, lambda x, z: 23.75, .06); G.tube([(x, 23.75, z) for x, z in R_], .05, 6, 'grey'); G.wall(R_, lambda x, z: 23.4, lambda x, z: 23.44, .1); [G.cube(.05, 1.25, .05, x*.985, 23.1, z-.03, 'grey') for x, z in R_]
    fl = [(2.85, 4.4), (4.55, .2), (5.45, -2.6), (5.55, -5.6), (5.2, -7.35)]                # the bulwark's line
    for s in (1, -1):
        w = two(fl[::-1], s); fl2 = mirror(fl[::-1]) if s > 0 else None
        if fl2: G.prism(fl2, 20.42, 20.55, 'grey', top=False, bottom=False); G.prism(fl2, 20.54, 20.56, 'slate', bottom=False); G.prism(fl2, 20.4, 20.43, 'wood', top=False)
        screen(G, w, 20.4, 21.62, 1.05, False, .2); G.tube([(x, 21.62, z) for x, z in w], .055, 6, 'grey')
        for z, x in ((3.0, 3.2), (.4, 4.3), (-2.2, 5.1), (-5.0, 5.3)): G.loft([[(s*a, v, z+k) for a, v in ((2.6, 20.38), (x, 20.38), (x, 20.22), (3.0 if z < 2 else 2.4, 19.2))] for k in (-.04, .04)], 'grey', caps=True)
        # the shallow dish hung outboard of it with its sight; the boxes at the stage's after corners
        G.lathe([(.55, 20.6), (.55, 21.5), (.75, 21.62), (1.25, 21.85), (1.3, 22.0), (1.2, 22.02), (1.1, 21.92), (0, 21.9)], s*5.55, 0, -.6, 'y', 36, 'grey'); target_post(G, s*5.55, 21.9, -.6, s*1.4); G.box(.7, 1.5, .6, s*5.15, 21.2, -7.3, .05, 'grey'); G.box(.5, .3, .5, s*5.5, 21.9, -7.3, .04, 'grey'); G.rod((s*5.1, 21.9, -7.3), (s*5.1, 23.4, -7.3), .03, 5, 'grey')
        flagbag(G, s*3.9, 20.56, -5.9, 1.6); fn.big_glasses(G, s*4.3, 20.56, -2.6, s*1.5); ready_box(G, s*3.6, 20.56, 1.9, .8, .7, .4, s*1.2)
    screen(G, [(-5.2, -7.35), (5.2, -7.35)], 20.4, 21.5, 1.05, False, .2); [G.beam((x, 20.3, -4.7), (x, 20.3, -7.3), .1, .24, 'grey') for x in (-4.2, -2.1, 0, 2.1, 4.2)]; G.cube(10.3, .12, .2, 0, 20.3, -7.3, 'grey')

    # the lamps' stages: one before her, two deep aft, open rails, the lamps with their shutters
    S_ = P('Tower_Platform'); S_.crease = 32; out.append(S_)
    for z, v, r, xs in ((4.25, 24.55, 1.55, (0,)), (-6.1, 24.75, 1.62, (1.55, -1.55))):
        for x in xs: S_.lathe([(r*.45, v-.75), (r-.1, v-.16), (r, v-.1), (r, v), (0, v)], x, 0, z, 'y', 40, 'grey'); S_.lathe([(r-.02, v), (0, v+.008)], x, 0, z, 'y', 40, 'slate'); S_.lathe([(.72, v), (.72, v+.28), (.55, v+.34), (.5, v+.62), (0, v+.64)], x, 0, z, 'y', 28, 'grey'); LAMPS.append((x, v+.6, z, 1 if z > 0 else 0 if x == 0 else (1 if x > 0 else -1)))
        S_.prism(mirror([(1.0 if z > 0 else 2.6, -4.7 if z < 0 else 4.0), (1.5 if z > 0 else 3.1, -5.6 if z < 0 else 2.7)][::1 if z > 0 else -1] if z < 0 else [(2.0, 2.6), (1.5, 4.3)]), v-.14, v-.005, 'slate')
    lines_on(S_, [(1.5*math.sin(a), 4.25+1.5*math.cos(a)) for a in [lerp(2.1, -2.1, i/16) for i in range(17)]], 24.56, every=.8); lines_on(S_, [(3.05, -5.0), (3.1, -6.2), (2.5, -7.3), (1.5, -7.65), (0, -7.65), (-1.5, -7.65), (-2.5, -7.3), (-3.1, -6.2), (-3.05, -5.0)], 24.76, every=.8)
    o = mirror([(1.4, -7.9), (2.6, -7.5), (3.2, -6.6), (3.2, -4.8)]); S_.prism(o, 22.8, 22.92, 'grey'); S_.prism(o, 22.92, 22.93, 'slate', bottom=False); S_.tube([(x, 22.9, z) for x, z in o], .05, 6, 'grey'); lines_on(S_, [(x*.97, z+.05) for x, z in [(3.2, -4.9), (3.2, -6.6), (2.6, -7.5), (1.4, -7.9), (-1.4, -7.9), (-2.6, -7.5), (-3.2, -6.6), (-3.2, -4.9)]], 22.93, every=.9); [S_.loft([[(x+k, 22.8, -4.7), (x+k, 22.8, -7.4), (x+k, 22.66, -7.4), (x+k, 21.9, -4.7)] for k in (-.04, .04)], 'grey', caps=True) for x in (-2.6, 0, 2.6)]
    for s in (1, -1):
        # the walk along her side with its two lookouts' drums, each on a cone, a hood with a glass over it
        a, b = (3.05, 1.6), (3.95, -3.7); S_.prism(two([(3.35, -4.0), (4.25, -4.0), (3.35, 1.9), (2.3, 1.9)], s), 24.1, 24.2, 'grey'); S_.prism(two([(3.35, -4.0), (4.2, -3.95), (3.3, 1.85), (2.3, 1.85)], s), 24.2, 24.21, 'slate', bottom=False); lines_on(S_, two([(4.2, -2.6), (3.6, .6)], s), 24.21, every=.8)
        for x, z in ((3.6, 1.1), (4.15, -3.3)):
            S_.lathe([(.0, 23.0), (.3, 23.1), (.92, 23.98), (.98, 24.1), (.98, 24.22), (.72, 24.24), (.72, 25.25), (.66, 25.3), (0, 25.3)], s*x, 0, z, 'y', 32, 'grey'); S_.lathe([(0, 0), (.62, 0), (.6, .3), (.42, .62), (0, .74)], s*x, 25.28, z, 'y', 26, 'grey'); S_.push(T(s*x, 25.52, z) @ RY(s*1.25)); S_.cube(.62, .34, .5, 0, 0, .36, 'black'); S_.tube([(-.34, -.2, .62), (.34, -.2, .62), (.34, .2, .62), (-.34, .2, .62)], .04, 5, 'grey', closed=True); S_.pop(); S_.ring(.5, .025, s*x, 26.05, z, 'z', 20, 4, 'grey')
        S_.lathe([(.28, 0), (.5, .1), (.5, .14), (0, .14)], s*2.35, 23.7, 4.9, 'y', 20, 'grey'); S_.lathe([(.12, 0), (.1, .3), (.17, .34), (.14, .5), (0, .56)], s*2.35, 23.84, 4.9, 'y', 14, 'grey')
    head(out)


def head(out):
    "the glazed bay, the blind wall over it with its sound traps, its open top, her yards"
    H = P('Tower_Head'); H.crease = 24; out.append(H); o = mirror(BAY); H.loft([[(x*.96, 27.85, z-(.25 if z > 0 else 0)) for x, z in o], [(x, 28.1, z) for x, z in o], [(x, 29.05, z) for x, z in o]], 'grey', caps=True); H.prism(outset(o, -.2, True), 29.0, 29.9, 'black', top=False, bottom=False)
    for s in (1, -1): fn.framed(H, Line(side([BAY[0], BAY[1]], s)), 29.05, .72, math.dist(*BAY)/7-.001, visor=0, wipe=0)
    fn.framed(H, Line([BAY[1], (-BAY[1][0], BAY[1][1])]), 29.05, .72, 1.05, visor=0, wipe=2); H.prism(o, 29.75, 30.05, 'grey')
    h = mirror(HEAD); H.prism(h, 30.0, 31.45, 'grey'); H.prism(outset(h, -.06, True), 31.45, 31.46, 'slate', bottom=False); e = h+[h[0]]; H.wall(e, lambda x, z: 31.4, lambda x, z: 32.62, .07); H.tube([(x, 32.62, z) for x, z in h], .055, 6, 'grey', closed=True); H.tube([(x*1.004, 30.02, z*1.004) for x, z in h], .045, 5, 'grey', closed=True)
    walls(H, HEAD, 30.05, 32.6, 1.6); [H.cube(.07, 2.6, .07, x, 31.3, z, 'grey') for x, z in h]
    for a, b in zip(e, e[1:]):
        n = max(1, round(math.dist(a, b)/1.2))
        for j in range(n): x, z = lerp(a[0], b[0], (j+.5)/n), lerp(a[1], b[1], (j+.5)/n); H.beam((x*.97, 31.5, z*.97), (x*.97, 32.55, z*.97), .05, .16, 'grey')
    w = math.atan2(HEAD[4][1]-HEAD[3][1], HEAD[3][0]-HEAD[4][0]); nrm = lambda a, b: math.atan2((b[1]-a[1]), -(b[0]-a[0])); yw = math.atan2(b_ := (HEAD[4][1]-HEAD[3][1]), HEAD[3][0]-HEAD[4][0])
    for s in (1, -1):
        x, z, w = wallspot(HEAD[3], HEAD[4], .22); fan(H, s*x, 31.15, z, s*w, .66); fan(H, .25, 31.0, 4.3, 0, .7) if s > 0 else None
        # the strut beside the bay, a whistle under it; the lockers and sights round the open top
        x, z, w = wallspot(BAY[0], BAY[1], .8); a = Vector((s*(x+.15), 30.6, z-1.3)); H.beam(tuple(a), (s*(x+.95), 28.75, z+.7), .3, .1, 'grey'); H.beam((s*x, 29.2, z+.2), (s*(x+.95), 28.75, z+.7), .07, .07, 'grey'); H.beam((s*x, 30.0, z-.2), (s*(x+.6), 29.5, z+.1), .06, .06, 'grey')
        for x, z, a_, b_ in ((1.9, 3.5, 1.0, .9), (2.35, 1.6, .9, .7), (2.5, -.6, .8, .6), (2.7, -3.9, .9, .9), (1.2, -4.5, .9, .6)): H.box(a_, .95, b_, s*x, 31.93, z, .05, 'grey', RY(s*.17)); H.box(a_*.7, .25, b_*.7, s*x, 32.5, z, .04, 'grey')
        H.box(.5, .9, .1, s*2.95, 32.3, 3.0, .03, 'grey', RY(s*1.4)); H.box(.45, .8, .1, s*3.1, 32.3, 1.4, .03, 'grey', RY(s*1.4)); H.lathe([(.16, 0), (.16, .5), (.3, .6), (.3, .75), (0, .8)], s*3.3, 32.6, -4.9, 'y', 16, 'grey')
        # the block her after yards grow out of: a box with two square mouths
        H.box(1.1, 1.05, 1.15, s*3.75, 30.35, -4.75, .05, 'grey'); H.cube(.5, .34, .03, s*3.75, 30.55, -5.34, 'black'); H.cube(.5, .34, .03, s*3.75, 30.1, -5.34, 'black'); H.cube(.03, .36, .6, s*4.31, 30.15, -4.6, 'black'); H.lathe([(.14, 0), (.2, -.1), (.2, -.35), (0, -.42)], s*4.2, 29.8, -5.1, 'y', 14, 'grey')
    def yard(a, b, w0=.42, w1=.1, seat=True):
        a, b = Vector(a), Vector(b); u = (b-a).normalized(); n = Vector((-u.z, 0, u.x)); f = lambda t, k: [tuple(a+(b-a)*t+n*(e*lerp(w0, w1, t)/2)+Vector((0, g*lerp(w0, w1, t)/2, 0))) for e, g in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; H.loft([f(t, 0) for t in (0, .3, .65, 1)], 'grey', caps=True)
        for i in range(1, 12): t = i/12; c = a+(b-a)*t; k = lerp(w0, w1, t); [H.cube(.03, .03, .03, *(c+n*(q*k/2)), 'grey') for q in (-1, 1)]; H.beam(tuple(c-n*(k/2+.02)), tuple(c+n*(k/2+.02)), .05, k+.03, 'grey')
        for t in (.3, .62, .96): c = a+(b-a)*t; H.rod(tuple(c), tuple(c+Vector((0, .85, 0))), .025, 5, 'grey')
        wire(H, tuple(a+Vector((0, 1.2, 0))), tuple(b+Vector((0, .85, 0))), .05); wire(H, tuple(a-Vector((0, .25, 0))), tuple(b-Vector((0, .05, 0))), .5); return b
    global YARDS; YARDS = [yard((4.2, 31.0, -5.0), (12.8, 31.15, -11.0)), yard((-4.2, 31.0, -5.0), (-12.8, 31.15, -11.0)), yard((-2.6, 31.2, 3.6), (-9.2, 31.15, 8.2), .24, .07), yard((2.6, 31.2, 3.6), (9.2, 31.15, 8.2), .24, .07)]
    # her three directors one over another on a studded ring, the shelf between each pair, the box on top, the mast
    D_ = P('Tower_Top'); D_.crease = 10; out.append(D_); z = -1.45; D_.lathe([(2.45, 31.4), (2.45, 32.0), (2.9, 32.15), (2.9, 32.42), (2.62, 32.46), (2.62, 32.78), (0, 32.8)], 0, 0, z, 'y', 64, 'grey'); [(D_.push(T(0, 0, z) @ RY(2*pi*(i+.5)/40)), D_.cube(.1, .16, .08, 0, 32.6, 2.64, 'dark'), D_.pop()) for i in range(40)]
    A1 = [(1.6, z-2.85), (2.75, z-1.7), (2.95, z+.2), (2.75, z+1.4), (1.75, z+2.55)]; house_d(D_, A1, z, .93, 32.95, 35.52); A2 = [(1.4, z-2.1), (2.2, z-1.3), (2.35, z+.1), (2.15, z+1.1), (1.5, z+1.95)]; house_d(D_, A2, z, .9, 35.95, 37.5); A3 = [(1.0, z-1.6), (1.65, z-1.0), (1.75, z+.1), (1.6, z+.9), (1.1, z+1.5)]; house_d(D_, A3, z, .9, 37.95, 39.6)
    for o_, y0, y1, w, n, f in ((A1, 34.35, 35.5, 3.4, 5, .0), (A2, 36.72, 37.5, 2.9, 3, 0), (A3, 38.85, 39.6, 2.1, 3, 0)):
        zf = o_[4][1]; hoods(D_, T(0, y0, zf), w, n, y1-y0, .5); D_.box(w*.62, (y1-y0)*.95, .7, 0, y0-.58, zf+.28, .07, 'grey') if y0 < 37 else None; D_.cube(w*.5, .12, .03, 0, y0-.55, zf+.65, 'black') if y0 < 37 else None
        for s in (1, -1): a, b = o_[3], o_[4]; x, zz, w_ = wallspot(a, b, .5); D_.push(T(s*x, y0-.1, zz) @ RY(s*w_)); D_.box(.55, 1.1, .06, 0, 0, .02, .03, 'grey'); D_.port(0, .2, .06, 'z+', .12); D_.pop(); scut(D_, o_[1], o_[2], .5, y0+.2, .13, (s,)); D_.push(T(s*o_[2][0], 0, o_[2][1]-.5) @ RY(s*pi/2)); D_.box(.62, min(1.6, y1-y0+.5), .06, 0, (y0+y1)/2-.35, .02, .03, 'grey'); D_.pop(); ladder_(D_, s*(o_[1][0]+.02), y0-1.5, y1+.1, o_[1][1]+.25, s*pi/2, .32)
    for s in (1, -1):
        for o_, y, x1, r in ((A1, 34.15, 6.5, .33), (A2, 36.8, 4.55, .24), (A3, 38.85, 3.35, .22)): zz = z-.9; x = o_[2][0]; D_.box(.75, r*3.6, r*3.6, s*(x+.05), y, zz, .05, 'grey'); rf_arm(D_, s*(x+.4), s*x1, y, zz, r, 'grey'); D_.cube(.06, r*2.2, .05, s*(x+.2), y, zz+r*1.85, 'dark')
    for y, r in ((35.55, 3.65), (37.53, 2.75), (39.62, 1.85)): o_ = C(0, z, r, 40); deck_plate(D_, o_, y+.05, .08); D_.rail([(x, y+.05, q) for x, q in o_[::2]], 1.0, 3, .9, closed=True); [D_.beam((0, y-.08, z), (r*.96*math.sin(a), y-.08, z+r*.96*math.cos(a)), .06, .12, 'grey') for a in [2*pi*i/10 for i in range(10)]]
    b = mirror([(.5, z-.5), (.62, z-.3), (.62, z+.75), (.45, z+.95)]); D_.prism(b, 39.65, 41.0, 'grey'); D_.prism([(x*1.06, z+(q-z)*1.05) for x, q in b], 40.95, 41.05, 'grey'); D_.box(.36, .8, .3, .0, 40.4, z+1.05, .05, 'grey'); D_.box(.5, .5, .5, .45, 40.0, z-1.0, .05, 'grey'); D_.port(.2, 40.5, z+.96, 'z+', .1)
    M = P('Foremast'); M.crease = 40; out.append(M); zm = z-.75; M.lathe([(.17, 39.6), (.17, 41.3), (.13, 41.5), (.11, 45.6), (.08, 46.6), (.055, 50.0), (.04, 50.3), (0, 50.35)], 0, 0, zm, 'y', 18, 'grey'); ladder_(M, 0, 39.7, 47.0, zm-.18, pi, .3); M.ring(.17, .03, 0, 43.4, zm, 'y', 16, 5, 'grey')
    t = [(-.75, zm-.4), (.75, zm-.4), (0, zm+.9)]; M.tube([(x, 46.1, q) for x, q in t], .045, 6, 'grey', closed=True); [M.rod((x, 46.1, q), (0, 45.4, zm), .03, 5, 'grey') for x, q in t]; M.lathe([(.03, -1.9), (.055, 0), (.03, 1.9)], 0, 47.3, zm, 'x', 10, 'grey'); [M.rod((s*.9, 47.3, zm), (0, 46.3, zm), .025, 5, 'grey') for s in (1, -1)]; M.lathe([(.12, -.1), (.12, .1), (0, .16)], 0, 50.2, zm, 'y', 12, 'grey'); M.lathe([(.1, 0), (.1, .22), (0, .3)], 0, 48.9, zm+.12, 'y', 10, 'glass')
    for s in (1, -1):
        stay(M, (s*.72, 46.1, zm-.4), (s*3.0, 32.6, -4.6)); stay(M, (0, 46.1, zm+.85), (s*1.6, 32.6, 4.1)); [wire(M, (s*(.9+.4*k), 47.25, zm), (s*(2.9+.1*k), 32.6, -3.6-.5*k), 0) for k in (0, 1, 2)]


# ---- her funnel, the lamps' house beside it -----------------------------------------------------------------------------------------------------
ZF = -23.4
def funnel(out):
    A = P('Funnel'); A.crease = 40; out.append(A); A.lathe([(3.5, HR-.2), (3.5, HR+.25), (3.12, HR+.4), (3.12, 23.0)], 0, 0, ZF, 'y', 84, 'grey'); [A.ring(3.13, .025, 0, v, ZF, 'y', 84, 4, 'grey') for v in (14.4, 16.8, 19.0, 21.2)]; A.lathe([(3.14, 22.1), (3.14, 23.0), (3.4, 23.06), (3.62, 23.3), (3.62, 23.46), (3.4, 23.62), (3.3, 23.5), (2.7, 23.7)], 0, 0, ZF, 'y', 84, 'black')
    for i in range(30): a = 2*pi*i/30; A.push(T(0, 0, ZF) @ RY(a)); A.cube(.06, .32, .3, 0, 23.75, 3.2, 'black'); A.pop()
    A.ring(3.45, .05, 0, 23.9, ZF, 'y', 64, 5, 'black')
    # the hood over her mouth: rings tipped back one after another about its after lip, open aft, bars across
    r = 2.8; hy = 23.6; m_ = 64; T1, T0_ = Vector((0, 26.95, ZF-.35)), Vector((0, 24.35, ZF-2.72)); ax_ = (T1-T0_)/2; mid = (T1+T0_)/2; W_ = 2.3; nn = Vector((0, -ax_.z, ax_.y)).normalized()
    M_ = lambda a, k=1.0, e=0.0: mid+Vector((W_*k*math.sin(a), 0, 0))-ax_*(k*math.cos(a))-nn*e
    def rib(a, n=9, k=1.0):
        B0 = Vector((r*k*math.sin(a), hy, ZF-r*k*math.cos(a))); M1 = M_(a, k); c = (1-math.cos(a))/2; C1 = B0+Vector((0, lerp(.3, 2.55, c), 0)); C2 = M1.lerp(Vector((B0.x, M1.y, B0.z)), .55*c+.25); return [B0*(1-u)**3+C1*(3*u*(1-u)**2)+C2*(3*u*u*(1-u))+M1*u**3 for u in [i/n for i in range(n+1)]]
    R1 = [rib(2*pi*i/m_) for i in range(m_)]; A.loft([[tuple(R1[i][j]) for i in range(m_)] for j in range(10)], 'black', caps=False); R2_ = [rib(2*pi*i/m_, 9, .95) for i in range(m_)]; A.loft([[tuple(R2_[i][j]) for i in range(m_)] for j in range(9, -1, -1)], 'black', caps=False); A.tube([tuple(M_(2*pi*i/m_)) for i in range(m_)], .085, 7, 'black', closed=True); [A.tube([tuple(R1[i][j]) for i in range(m_)], .03, 5, 'black', closed=True) for j in (2, 5)]
    P_ = lambda x, t: tuple(mid+Vector((x, 0, 0))+ax_*(.97*t)-nn*.08); r = W_/.9
    for i in range(7): t = -.82+1.64*i/6; w = r*.9*math.sqrt(max(0, 1-t*t)); A.beam(P_(-w, t), P_(w, t), .1, .16, 'dark')
    for x in (-1.3, 0, 1.3): w = math.sqrt(max(0, 1-(x/(r*.9))**2)); A.beam(P_(x, -w), P_(x, w), .1, .1, 'dark')
    A.lathe([(2.66, 23.6), (0, 23.6)], 0, 0, ZF, 'y', 40, 'black')
    # the tall square-headed pipes at its corners, steam pipes up her after side, rungs, hand rings
    for x, z, y1 in ((2.5, ZF+2.35, 26.75), (-2.5, ZF+2.35, 26.75), (2.55, ZF-2.3, 25.3), (-2.55, ZF-2.3, 25.3)): A.rod((x, 23.3, z), (x, y1-.5, z), .11, 10, 'black'); A.box(.42, .6, .42, x, y1-.3, z, .04, 'black'); A.beam((x, 24.6, z), (x*.82, 24.6, ZF+(z-ZF)*.82), .05, .07, 'black')
    for a, r_ in ((.3, .09), (-.3, .09)): x, z = (3.12+r_)*math.sin(a), ZF-(3.12+r_)*math.cos(a); A.tube([(x, HR, z), (x, 22.9, z)], r_, 10, 'grey'); [A.ring(r_+.02, .025, x, v, z, 'y', 12, 4, 'dark') for v in (14.0, 16.2, 18.4, 20.6)]
    for a in (1.15, -1.15, 2.2, -2.2): A.push(T(0, 0, ZF) @ RY(a)); A.rungs(0, HR+.4, 22.8, 3.14, 'z+', .42, .32, .15); A.pop(); A.push(T(0, 0, ZF) @ RY(a)); [A.beam((-.2, 23.9+.5*k, 2.8-.28*k*k*.3), (.2, 23.9+.5*k, 2.8-.28*k*k*.3), .03, .03, 'dark') for k in range(4)]; A.pop()
    for s in (1, -1): A.tube([(s*3.5, 17.6, ZF+.9), (s*3.5, 23.0, ZF+.9)], .07, 8, 'grey'); A.lathe([(.16, 0), (.1, .1), (.1, .5), (.18, .7), (.18, .8), (0, .84)], s*3.5, 22.9, ZF+.9, 'y', 14, 'grey'); [A.beam((s*3.1, v, ZF+.85), (s*3.55, v, ZF+.9), .06, .06, 'grey') for v in (18, 20.4, 22.6)]
    # the block at her foot: two storeys of it beside her and abaft her, a shelf of glass between them, the lamps' round stage over all
    B = P('Lamp_House'); B.crease = 32; out.append(B); z0, z1 = -30.2, -24.3
    for s in (1, -1):
        b = [(1.2, z0), (4.35, z0), (5.1, -28.6), (5.1, z1)]; b = b+[(3.0, z1)]; o = side(b, s); B.prism(o, HR, 16.1, 'grey', bottom=False); B.prism(side([(x-.3 if x > 2 else x, z+(.3 if z < -29 else -.25 if z > -25 else 0)) for x, z in b], s), 16.05, 17.0, 'grey', top=False); [(B.push(T(*[(s*x_, 16.48, z_) for x_, z_, w1 in [wallspot((4.8, -28.45), (4.8, -24.7), t_)]][0]) @ RY(s*pi/2)), B.cube(.52, .4, .03, 0, 0, .01, 'black'), B.tube([(-.28, -.22, .03), (.28, -.22, .03), (.28, .22, .03), (-.28, .22, .03)], .025, 4, 'grey', closed=True), B.pop()) for t_ in (.1, .27, .44, .61, .78, .95)]; [(B.cube(.5, .4, .03, s*x_, 16.48, z0+.29, 'black'), B.cube(.56, .05, .05, s*x_, 16.72, z0+.28, 'grey')) for x_ in (2.0, 2.7, 3.4)]; bb = [(1.2, z0-.05), (3.6, z0-.05)]+[(3.35+1.95*math.sin(a), -28.25-1.95*math.cos(a)) for a in (.35, .7, 1.05, 1.4)]+[(5.3, -25.9)]+[(3.35+1.95*math.sin(a), -26.1-1.95*math.cos(a)) for a in (1.75, 2.1, 2.45, 2.8, 3.1)]
        q = side(bb, s); B.prism(q, 16.85, 18.95, 'grey'); B.prism(q, 18.95, 18.97, 'slate', bottom=False); B.tube([(x, 18.95, z) for x, z in q], .07, 6, 'grey'); B.tube([(x, 16.87, z) for x, z in q], .05, 6, 'grey'); B.tube([(x*1.01, 16.1, z) for x, z in o[:-1]], .06, 6, 'grey'); lines_on(B, [(x+(0 if abs(x) < 2 else -s*.06), z) for x, z in q], 18.97, every=.95)
        for z in (-26.0, -28.5): B.lathe([(.78, 18.95), (.78, 19.25), (.6, 19.3), (.5, 19.6), (0, 19.62)], s*3.75, 0, z, 'y', 30, 'grey'); LAMPS.append((s*3.75, 19.6, z, s))
        walls(B, [b[1], b[2], b[3]], HR, 16.05, 1.7, s=(s,)); [scut(B, b[2], b[3], t, v, .17, (s,)) for t, v in ((.25, 14.2), (.6, 14.2), (.85, 14.2), (.4, 18.0))]; doors(B, b[2], b[3], HR+.1, (.3,), .7, 1.7, (s,)); doors(B, b[1], b[0], HR+.1, (.5,), .7, 1.7, (s,)) if False else B.door(s*2.8, HR+.1, z0, 'z-', .7, 1.7); B.cube(1.0, .2, .03, s*2.4, 18.1, z0-.06, 'dark')
        ladder_(B, s*1.9, AR, 19.0, z0-.02, pi); B.box(.95, .85, .7, s*1.9, 19.38, -29.6, .05, 'grey'); B.box(.8, .8, .8, s*1.4, 17.6, z0-.45, .05, 'grey')
        # a small house with tall barred windows before it, under the boom's legs
        B.prism(two([(3.2, -24.3), (6.2, -24.3), (6.2, -20.9), (3.2, -20.9)], s), HR, 14.15, 'grey', bottom=False); deck_plate(B, two([(3.1, -24.4), (6.35, -24.4), (6.35, -20.75), (3.1, -20.75)], s), 14.25, .1, 'grey')
        B.cube(.03, 1.25, 2.5, s*6.21, 13.2, -22.5, 'black'); [B.cube(.06, 1.3, .07, s*6.23, 13.2, -23.75+.5*k, 'grey') for k in range(6)]; [B.cube(.06, .06, 2.55, s*6.23, 12.58+.42*k, -22.5, 'grey') for k in range(4)]; B.cube(1.9, 1.2, .03, s*4.8, 13.2, -20.89, 'black'); [B.cube(.07, 1.25, .06, s*(3.9+.47*k), 13.2, -20.87, 'grey') for k in range(5)]
    B.prism([(1.25, z0), (1.25, -26), (-1.25, -26), (-1.25, z0)][::-1], HR, 16.1, 'grey', bottom=False); B.prism([(1.25, z0), (1.25, -26), (-1.25, -26), (-1.25, z0)][::-1], 16.0, 18.2, 'grey')


# ---- the house abaft her funnel, the after tower in its rings ------------------------------------------------------------------------------
AFT = [(3.5, -55.6), (4.75, -52.9), (4.75, -31.6), (4.3, -30.8)]
ZA = -48.6
BULGE = (5.35, -38.4); INNER = (4.05, -43.6)
def after(out, U):
    A = P('After_House'); A.crease = 34; out.append(A); o = mirror(AFT); A.prism(o, 8.5, AR, 'grey', top=False, bottom=False); q_ = mirror([(3.6, -56.3), (5.4, -53.2), (5.4, -31.2), (4.3, -30.9)]); A.prism(q_, 8.5, 11.75, 'grey', top=False, bottom=False); A.prism(outset(q_, .07, True), 11.68, 11.8, 'grey'); deck_plate(A, outset(o, .12, True), AR+.02, .12); A.tube([(x*1.01, 11.2, z) for x, z in AFT[:3]], .1, 6, 'grey'); A.tube([(-x*1.01, 11.2, z) for x, z in AFT[:3]], .1, 6, 'grey'); walls(A, AFT[:3], 8.9, AR, 2.1)
    for s in (1, -1):
        for t, v in ((.06, 12.5), (.14, 12.5), (.27, 12.5), (.4, 12.5), (.55, 12.5), (.68, 12.5), (.8, 12.5), (.92, 12.5)): scut(A, AFT[1], AFT[2], t, v, .18, (s,))
        for t in (.2, .48, .74): scut(A, (5.4, -53.2), (5.4, -31.2), t, 10.4, .18, (s,))
        doors(A, (5.4, -53.2), (5.4, -31.2), SP-.05, (.34, .6), .7, 1.7, (s,)); doors(A, (3.6, -56.3), (5.4, -53.2), SP-.05, (.5,), .7, 1.7, (s,)) if False else None; x, z = BULGE; A.lathe([(.9, AR-1.6), (1.5, AR-.4), (1.75, AR-.12), (1.75, AR+.03), (0, AR+.03)], s*x, 0, z, 'y', 40, 'grey'); A.lathe([(1.73, AR+.03), (0, AR+.035)], s*x, 0, z, 'y', 40, 'slate')
        b = [(x+1.7*math.sin(a), z-1.7*math.cos(a)) for a in [lerp(.35, pi-.35, i/10) for i in range(11)]]; lines_on(A, two([(4.78, -52.8), (4.78, -46.0), (4.78, -40.6)]+b+[(4.78, -36.0), (4.78, -31.8)], s), AR+.03, every=1.3)
        # the crane's cab and the louvred boxes before the tower; net racks; ready-use lockers
        A.box(1.5, 1.6, 3.2, s*2.6, AR+.82, -39.4, .05, 'grey'); [A.cube(.03, 1.3, .09, s*3.37, AR+.82, -40.8+.35*k, 'dark') for k in range(9)]; [A.beam((s*1.0, AR+.25+.2*k, -36.9), (s*4.2, AR+.25+.2*k, -36.9), .05, .05, 'grey') for k in range(4)]; [A.beam((s*x_, AR, -36.9), (s*x_, AR+1.0, -36.9), .05, .05, 'grey') for x_ in (1.0, 2.6, 4.2)]
        if s > 0: A.box(1.8, .5, 2.6, 2.6, AR+.26, -33.4, .05, 'grey'); [A.cube(.05, .04, 2.5, 2.6+.3*k, AR+.52, -33.4, 'dark') for k in range(-2, 3)]; continue
        A.box(2.0, 1.35, 2.0, s*3.0, AR+.68, -33.6, .05, 'grey'); A.prism(two([(1.95, -34.65), (4.05, -34.65), (4.05, -32.55), (1.95, -32.55)], s), AR+1.3, AR+2.25, 'black', bottom=False); [A.beam((s*x_, AR+1.3, z_), (s*x_, AR+2.3, z_), .12, .12, 'grey') for x_ in (1.95, 3.0, 4.05) for z_ in (-34.65, -33.6, -32.55)]; A.prism(two([(1.75, -34.85), (4.25, -34.85), (4.25, -32.35), (1.75, -32.35)], s), AR+2.25, AR+2.38, 'grey'); A.lathe([(.2, 0), (.2, .25), (0, .3)], s*3.0, AR+2.3, -33.6, 'y', 14, 'grey')
        ready_box(A, s*3.0, AR+.03, -45.6, 1.1, .8, .5, s*pi/2); hosereel(A, s*4.0, AR+.03, -41.5, s*1.5, .36, .5); mushroom(A, s*1.0, AR+.03, -34.6, .4, .6); mushroom(A, s*1.0, AR+.03, -42.4, .34, .5); fn.wire_reel(A, s*3.9, AR+.03, -48.6+4.0, s*.3) if False else None
    # the low house round the tower's foot: flat plates, a barred intake each side, two ears at its fore corners
    B = P('After_Control'); B.crease = 32; out.append(B); z = ZA; b = mirror([(1.9, z-3.2), (3.0, z-2.0), (3.0, z+2.3), (2.4, z+3.3)]); B.prism(b, AR, 15.85, 'grey', bottom=False); deck_plate(B, outset(b, .1, True), 15.95, .1)
    for s in (1, -1):
        B.cube(.03, 1.3, 2.0, s*3.01, 14.8, z+.9, 'dark'); [B.cube(.05, 1.3, .03, s*3.03, 14.8, z-.1+.2*k, 'grey') for k in range(11)]; [B.cube(.05, .03, 2.0, s*3.03, 14.2+.2*k, z+.9, 'grey') for k in range(7)]; B.tube([(s*3.04, 14.1, z-.15), (s*3.04, 14.1, z+1.95), (s*3.04, 15.5, z+1.95), (s*3.04, 15.5, z-.15)], .05, 5, 'grey', closed=True)
        B.box(.7, 1.9, .7, s*2.9, 14.9, z+3.1, .05, 'grey'); B.lathe([(.2, 0), (.2, .4), (0, .5)], s*2.9, 15.9, z+3.1, 'y', 14, 'grey'); scut(B, (3.0, z-2.0), (3.0, z+2.3), .18, 14.9, .18, (s,)); B.door(s*.9, AR+.1, z-3.2, 'z-', .7, 1.7) if s > 0 else None; lines_on(B, two([(1.9, z-3.1), (2.95, z-1.9), (2.95, z+2.2)], s), 15.95, every=1.1)
    R_ = P('After_Tower'); R_.crease = 30; out.append(R_); R_.lathe([(2.6, 15.9), (2.6, 16.5), (2.5, 16.55), (2.5, 17.1), (2.62, 17.15), (2.62, 17.35), (2.3, 17.4), (2.3, 17.9)], 0, 0, z, 'y', 64, 'grey'); [(R_.push(T(0, 0, z) @ RY(2*pi*(i+.5)/36)), R_.cube(.1, .16, .08, 0, 17.6, 2.32, 'dark'), R_.pop()) for i in range(36)]
    o1 = [(1.5, z-2.1), (2.25, z-1.2), (2.4, z), (2.25, z+1.1), (1.5, z+2.0)]; house_d(R_, o1, z, .92, 18.1, 20.4); o2 = [(1.2, z-1.7), (1.85, z-1.0), (2.0, z), (1.85, z+.9), (1.2, z+1.7)]; house_d(R_, o2, z, .92, 20.75, 22.7)
    for o_, y0, y1, w, n in ((o1, 19.4, 20.35, 2.7, 4), (o2, 21.85, 22.65, 2.2, 3)):
        for e in (1, -1): hoods(R_, T(0, y0, z) @ RY(0 if e > 0 else pi) @ T(0, 0, abs((o_[4] if e > 0 else o_[0])[1]-z)), w, n, y1-y0, .4); R_.box(w*.6, .8, .5, 0, y0-.55, z+e*(abs(o_[4][1]-z)+.15), .06, 'grey')
        for s in (1, -1): R_.box(.6, .85, .85, s*(o_[2][0]+.05), y0-.1, z, .05, 'grey'); rf_arm(R_, s*(o_[2][0]+.3), s*(4.55 if y0 < 20 else 3.75), y0-.1, z, .25, 'grey'); scut(R_, o_[0], o_[1], .5, y0-.3, .14, (s,)); scut(R_, o_[3], o_[4], .5, y0-.3, .14, (s,)); ladder_(R_, s*(o_[1][0]+.06), y0-1.3, y1+.2, z-.75, s*pi/2, .32)
    for y, r in ((20.45, 2.95), (22.75, 2.35)): c = C(0, z, r, 40); deck_plate(R_, c, y+.05, .08); R_.rail([(x, y+.05, q) for x, q in c[::2]], 1.0, 3, .9, closed=True); [R_.beam((0, y-.08, z), (r*.96*math.sin(a), y-.08, z+r*.96*math.cos(a)), .06, .12, 'grey') for a in [2*pi*i/10 for i in range(10)]]
    R_.lathe([(1.8, 22.75), (1.8, 25.1), (1.9, 25.15), (1.9, 25.3), (1.75, 25.32), (0, 25.34)], 0, 0, z, 'y', 52, 'grey'); R_.ring(1.81, .03, 0, 24.0, z, 'y', 52, 4, 'grey'); R_.lathe([(1.74, 25.335), (0, 25.35)], 0, 0, z, 'y', 48, 'slate'); R_.lathe([(.5, 25.3), (.5, 25.7), (.3, 25.8), (0, 25.85)], .9, 0, z+.5, 'y', 20, 'grey'); fan(R_, -.8, 24.1, z-1.55, pi+.48, .74); fan(R_, .8, 24.1, z+1.55, .48, .74)
    for a in (.9, -.9, 2.2, -2.2): R_.push(T(0, 0, z) @ RY(a)); R_.port(0, 24.3, 1.8, 'z+', .17); R_.rungs(.5, 22.8, 25.3, 1.72, 'z+', .3, .3, .14) if a == 2.2 else None; R_.pop()
    R_.beam((0, 24.9, z-1.8), (0, 25.1, z-3.3), .08, .1, 'grey'); R_.beam((.4, 24.9, z-1.8), (0, 25.1, z-3.3), .05, .05, 'grey'); R_.lathe([(.06, 0), (.06, .3), (0, .34)], 0, 25.1, z-3.25, 'y', 8, 'grey')
    # the mainmast: a stout pole, its fore-and-aft spreader, the thin topmast before it
    M = P('Mainmast'); M.crease = 40; out.append(M); M.lathe([(.42, 25.3), (.4, 25.7), (.34, 26.0), (.3, 30.0), (.24, 34.6), (.3, 34.7), (.3, 34.95), (.12, 35.0), (.1, 39.0), (.05, 41.7), (0, 41.8)], 0, 0, z, 'y', 24, 'grey'); ladder_(M, 0, 25.5, 34.6, z-.34, pi, .32); [M.ring(.36, .04, 0, v, z, 'y', 18, 5, 'grey') for v in (27.6, 30.8, 33.0)]
    for a in (0, pi/2, pi, 1.5*pi): M.push(T(0, 0, z) @ RY(a)); M.side([(.3, 27.4), (.95, 25.34), (.3, 25.34)], .07, 0, mat='grey'); M.pop()
    M.lathe([(.04, -4.2), (.09, -1.5), (.11, 0), (.09, 1.5), (.04, 4.2)], 0, 34.3, z+.35, 'x', 12, 'grey'); M.lathe([(.11, 0), (.04, 4.6)], 0, 34.3, z+.3, 'z', 10, 'grey'); M.ring(.8, .03, 0, 35.9, z, 'y', 24, 5, 'grey'); [M.rod((.8*math.cos(a), 35.9, z+.8*math.sin(a)), (0, 34.95, z), .02, 5, 'grey') for a in (0, pi/2, pi, 1.5*pi)]; M.lathe([(.03, -1.5), (.05, 0), (.03, 1.5)], 0, 39.3, z, 'x', 8, 'grey')
    for s in (1, -1): M.rod((s*2.4, 34.3, z+.35), (0, 33.0, z+.2), .035, 6, 'grey'); [M.rod((s*x, 34.25, z+.35), (s*x, 35.0, z+.35), .02, 5, 'grey') for x in (4.0, 2.6)]; wire(M, (s*4.0, 34.95, z+.35), (0, 36.8, z), .1); wire(M, (s*4.15, 34.3, z+.35), (0, 34.3, z+4.85), .05)
    M.rod((0, 36.0, z), (0, 34.0, z-3.2), .03, 5, 'grey'); M.rod((0, 33.0, z-.2), (0, 34.0, z-3.2), .05, 6, 'grey')


# ---- the hangar, the crane, the catapult ---------------------------------------------------------------------------------------------------------------
def hangar(out, MD):
    H = P('Hangar'); H.crease = 32; out.append(H); z0, z1 = -76.6, -60.5; x0 = 3.75; y1 = 12.12; yb = 6.45; H.prism(mirror([(x0, z0+.25), (x0, z1)]), yb, y1-.06, 'grey', bottom=False); z = MID4; H.lathe([(3.85, 8.3), (3.85, 11.1), (3.75, 11.25), (3.75, 11.45), (0, 11.46)], 0, 0, z, 'y', 76, 'grey'); [H.ring(3.86, .04, 0, v, z, 'y', 76, 5, 'grey') for v in (9.9, 11.0)]
    # its after end: the frame, the slatted roller door, the two cheeks carried up over the roof
    for s in (1, -1): H.cube(.5, y1-yb+.35, .3, s*(x0-.25), (y1+yb)/2+.15, z0+.1, 'grey'); H.cube(.1, 1.0, .1, s*(x0-.05), y1+.35, z0+.0, 'grey') if False else None; H.loft([[(s*(x0+k), yb, z0+.3), (s*(x0+k), y1+.3, z0+.3), (s*(x0+k), y1-.05, z0+1.9), (s*(x0+k), yb, z0+1.9)] for k in (-.06, .02)], 'grey', caps=True)
    H.cube(2*x0-1.0, 1.15, .28, 0, y1-.5, z0+.1, 'grey'); H.cube(2*x0-1, 4.4, .04, 0, yb+2.2, z0+.2, 'dark')
    for i in range(7): v = yb+.05+.62*i; H.loft([[(x, v, z0+.17), (x, v, z0+.05), (x, v+.5, z0+.1), (x, v+.58, z0+.17)] for x in (-x0+.5, x0-.5)], 'grey', caps=True)
    for s in (1, -1): H.loft([[(s*(x0-.5), y1-1.07, z0-.06+k), (s*(x0-1.15), y1-1.07, z0-.06+k), (s*(x0-.5), y1-1.75, z0-.06+k)] for k in (0, .2)], 'grey', caps=True)
    H.cube(2*x0+.04, .12, .34, 0, y1+.02, z0+.1, 'grey')
    # its roof: the green leaves it slides in, their rails, the long box of the gear down its middle
    for a, b in ((z0+1.5, -71.9), (-71.7, -66.9), (-66.7, z1+.2)): deck_plate(H, mirror([(x0-.25, a), (x0-.25, b)]), y1+.06, .1); H.cube(2*x0-.4, .07, .1, 0, y1+.09, b, 'grey')
    H.box(1.15, .6, 10.2, .0, y1+.36, -68.6, .06, 'grey'); H.loft([[(x, y1+v, -74.2+c) for c, v in ((-1.0, .05), (.9, .05), (.9, .75), (.3, 1.2), (-.3, 1.2), (-1.0, .5))] for x in (-.95, .95)], 'grey', caps=True); [H.cube(1.2, .05, .09, 0, y1+.67, -73+1.4*k, 'grey') for k in range(7)]
    for s in (1, -1):
        H.beam((s*(x0-.1), y1+.1, z0+1.5), (s*(x0-.1), y1+.1, z1), .1, .1, 'grey'); [H.cube(.022, y1-yb-.1, .1, s*(x0+.008), (y1+yb)/2, zz, 'grey') for zz in (-74.4, -72, -69.9, -67.4, -65.2, -63)]; H.beam((s*(x0+.02), 9.05, -69.2), (s*(x0+.02), 9.05, z1), .06, .08, 'grey'); H.lathe([(.36, 0), (.36, .35), (.28, .42), (0, .42)], s*x0, 10.9, -64.2, 'x' if s > 0 else '-x', 22, 'grey'); H.box(.35, .5, .6, s*(x0+.15), 10.9, -68.2, .05, 'grey'); ladder_(H, s*x0, 9.0, y1+.1, -66.1, s*pi/2); lines_on(H, two([(x0-.15, z0+.5), (x0-.15, z1+.3)], s), y1+.05, every=1.5)
        H.push(T(s*x0, 0, -71.2) @ RY(s*pi/2)); H.door(0, yb+.3, 0, 'z+', .8, 1.8); H.pop(); H.push(T(s*x0, 0, -62.0) @ RY(s*pi/2)); H.door(0, 8.95, 0, 'z+', .75, 1.7); H.pop()
    for a in (1.0, 1.6, -1.0, -1.6): H.push(T(0, 0, z) @ RY(a)); H.port(0, 10.4, 3.85, 'z+', .18); H.pop()
    # her folding crane on the port side: the box jib with its walk, its bent head, the frame its backstays go down to
    K = P('Crane'); K.crease = 26; out.append(K); a, b, c, d = Vector((6.15, 9.3, -70.2)), Vector((6.3, 21.75, -78.2)), Vector((6.0, 21.15, -84.3)), Vector((6.5, 12.0, -66.6)); u = (b-a).normalized(); n = Vector((0, -u.z, u.y)); q = lambda c_, n_, w, h: [tuple(c_+Vector((e*w, 0, 0))+n_*(g*h)) for e, g in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    K.loft([q(a+(b-a)*t, n, lerp(.34, .24, t), lerp(.2, .4, t) if t < .75 else .42) for t in (0, .05, .5, .75, .97, 1.03)], 'grey', caps=True); u2 = (c-b).normalized(); n2 = Vector((0, -u2.z, u2.y)); K.loft([q(b+(c-b)*t+Vector((0, .25*(1-t), 0)), n2, lerp(.26, .14, t), lerp(.55, .14, t)) for t in (-.06, .1, .5, 1.02)], 'grey', caps=True)
    K.lathe([(0, -.5), (.34, -.5), (.34, .5), (0, .5)], b.x, b.y+.35, b.z+.15, 'x', 22, 'grey'); [K.ring(.35, .05, b.x+e, b.y+.35, b.z+.15, 'x', 20, 5, 'dark') for e in (-.3, .3)]
    for s in (1, -1):
        m = 20; K.rod(tuple(a+u*1.2+n*-.95+Vector((s*.28, 0, 0))), tuple(b-u*.8+n*-.95+Vector((s*.28, 0, 0))), .022, 5, 'grey'); [K.rod(tuple(a+u*lerp(1.2, (b-a).length-.8, i/9)+n*-.2+Vector((s*.28, 0, 0))), tuple(a+u*lerp(1.2, (b-a).length-.8, i/9)+n*-.95+Vector((s*.28, 0, 0))), .02, 5, 'grey') for i in range(10)]
        K.beam((d.x+s*.55, 9.0, d.z-.7), tuple(d+Vector((s*.15, 0, 0))), .12, .16, 'grey'); K.beam((d.x+s*.55, 9.0, d.z+.7), tuple(d+Vector((s*.15, 0, 0))), .12, .16, 'grey'); [K.rod(tuple(b+Vector((s*(.12+.12*k), .5-.1*k, .3))), tuple(d+Vector((s*(.1+.1*k), 0, 0))), .045, 7, 'grey') for k in (0, 1)]
        K.box(.16, 1.2, 1.5, a.x+s*.42, 9.2, a.z+.1, .03, 'grey')
    for i in range(36): c_ = a+u*lerp(.6, (b-a).length-.8, i/35)+n*-.36; K.rod(tuple(c_-Vector((.22, 0, 0))), tuple(c_+Vector((.22, 0, 0))), .016, 4, 'grey')
    K.lathe([(0, -.32), (.3, -.32), (.3, .32), (0, .32)], d.x, d.y, d.z, 'x', 20, 'dark'); K.lathe([(1.15, 8.6), (1.15, 8.95), (.9, 9.02), (0, 9.05)], a.x, 0, a.z, 'y', 30, 'grey'); fn.block(K, c.x, c.y-.42, c.z-.05, .2); K.rod((c.x, c.y-.6, c.z-.05), (c.x, c.y-1.3, c.z-.05), .02, 5, 'dark'); fn.hook(K, c.x, c.y-1.45, c.z-.05, 1.3); K.box(1.3, .9, 1.0, 5.1, 9.3, -67.6, .06, 'grey'); K.lathe([(0, -.5), (.35, -.5), (.35, .5), (0, .5)], 5.1, 9.95, -67.6, 'x', 18, 'dark')


CAT = (0.05, 10.8, -92.2); CAT_A, CAT_B = -103.4, -81.2
def catapult(out, MD, dz=0.0, plate=True, off=-.6):
    """Her catapult as the picture has it: a deep girder of lattice, a plate along its top pierced with round holes, two rails; the drum it turns on."""
    G = P('Catapult'); G.crease = 32; out.append(G); G.push(T(0, 0, dz)); w, y1, y0 = .85, CAT[1]-.14, CAT[1]-2.0; n = 17; a, b = CAT_A, CAT_B; yb = lambda z: lerp(y1-.95, y0, min(1, (b-z)/8))
    for s in (1, -1):
        G.beam((s*w, y1, a), (s*w, y1, b), .2, .2, 'grey'); G.tube([(s*w, yb(z), z) for z in (a, b-8, b)], .1, 6, 'grey'); G.beam((s*w, CAT[1]-.05, a), (s*w, CAT[1]-.05, b), .12, .1, 'grey'); G.beam((s*(w+.06), y1-.05, a), (s*(w+.06), y1-.05, b), .04, .3, 'grey')
        for i in range(n): z0, z1 = lerp(a+.1, b-.1, i/n), lerp(a+.1, b-.1, (i+1)/n); G.beam((s*w, y1, z0), (s*w, yb(z0), z0), .09, .12, 'grey'); zm = (z0+z1)/2; G.beam((s*w, yb(z0), z0), (s*w, y1, zm), .08, .1, 'grey'); G.beam((s*w, y1, zm), (s*w, yb(z1), z1), .08, .1, 'grey')
        G.beam((s*(w+.55), y0+.25, -99.0), (s*(w+.55), y0+.25, -91.0), .5, .05, 'grey'); [G.beam((s*w, y0+.2, z), (s*(w+.75), y0+.22, z), .07, .1, 'grey') for z in (-98.5, -96, -93.6, -91.3)]; G.beam((s*(w+.5), y0+.55, -88.6), (s*(w+.5), y0+.95, -82.0), .42, .05, 'grey')
    G.loft([[(e*.06, v, z) for e, v in ((-1, yb(z)+.05), (1, yb(z)+.05), (1, y1-.1), (-1, y1-.1))] for z in (a+.1, b-8, b-.1)], 'dark', caps=True); G.loft([[(e*w, yb(z)+f, z) for e, f in ((-1, 0), (1, 0), (1, .04), (-1, .04))] for z in (a+.1, b-8, b-.1)], 'grey', caps=True)
    for i in range(n):
        z0, z1 = lerp(a, b, i/n), lerp(a, b, (i+1)/n); zm = (z0+z1)/2; r = .5; m = 20; I = [(r*math.cos(2*pi*k/m), zm+r*math.sin(2*pi*k/m)) for k in range(m)]; hw, hl = w, (z1-z0)/2; O = []
        for k in range(m): c, s_ = math.cos(2*pi*k/m), math.sin(2*pi*k/m); e = min(hw/abs(c) if abs(c) > 1e-6 else 99, hl/abs(s_) if abs(s_) > 1e-6 else 99); O.append((c*e, zm+s_*e))
        for v, f in ((y1+.06, 1), (y1+.02, -1)): G.add([(x, v, z) for x, z in O]+[(x, v, z) for x, z in I], [((k, m+k, m+(k+1) % m, (k+1) % m) if f > 0 else ((k+1) % m, m+(k+1) % m, m+k, k)) for k in range(m)], 'grey')
        G.tube([(x, y1+.06, z) for x, z in I], .025, 4, 'grey', closed=True); G.beam((-w, yb(z0), z0), (w, yb(z0), z0), .07, .1, 'grey'); G.beam((-w, yb(z0), z0), (w, yb(z1), z1), .05, .06, 'grey')
    G.box(2*w+.2, 1.0, .3, 0, y1-.42, b+.05, .05, 'grey'); G.box(2*w+.2, 1.0, .3, 0, y1-.42, a-.05, .05, 'grey'); [G.lathe([(0, -.1), (.28, -.1), (.28, .1), (0, .1)], 0, y1-.35, z, 'x', 18, 'dark') for z in (b+.3, a-.3)]
    z = -95.0; v = MD(0, z+dz); G.push(T(off, 0, 0)); G.lathe([(2.55, v-.3), (2.55, v+1.72), (2.45, v+1.84), (0, v+1.86)], 0, 0, z, 'y', 56, 'grey'); G.ring(2.57, .05, 0, v+.08, z, 'y', 56, 5, 'grey'); G.ring(2.57, .04, 0, v+1.68, z, 'y', 56, 5, 'grey'); [(G.push(T(0, 0, z) @ RY(t)), G.cube(.07, 1.72, .03, 0, v+.86, 2.56, 'grey'), G.pop()) for t in [2*pi*i/16 for i in range(16)]]; [(G.push(T(0, 0, z) @ RY(t)), G.box(.9, 1.3, .06, 0, v+.92, 2.56, .05, 'grey'), G.pop()) for t in (.9, 2.3, -.9, -2.3)]
    G.pop(); G.box(1.5, y0-v-1.9, 2.0, .05, (y0+v+1.84)/2, z, .02, 'dark') if y0 > v+1.95 else None
    # the turning plate let into her deck, the rails from it to the hangar
    if not plate: G.pop(); return
    z = -84.0; v = MD(0, z); G.lathe([(1.72, v-.06), (1.72, v+.03), (1.6, v+.035), (1.6, v+.015), (0, v+.02)], .2, 0, z, 'y', 56, 'slate'); G.ring(1.66, .035, .2, v+.03, z, 'y', 56, 5, 'grey'); [G.beam((x+.2, MD(x, zz)+.03, zz), (x+.2, MD(x, zz-7.6)+.03, zz-7.6 if False else -85.5), .09, .07, 'grey') for x in (-.75, .75) for zz in (-76.7,)]; G.pop()


# ---- her boats, the booms over them ------------------------------------------------------------------------------------------------------------------------
def boats(out, U):
    K = P('Boat_Stands'); K.crease = 34; out.append(K); B = P('Boats'); B.crease = 34; out.append(B)
    for s in (1, -1):
        # a motor launch hard by the tower, the long white pinnace on trestles outboard of it, another launch abaft
        ru.launch(B, s*4.15, HR+.75, -13.6, 11.0, 2.9, 0); fn.chocks(B, s*4.15, HR+.05, -13.6, 11.0, 2.9, 1.4, 0, .6); awning(B, s*4.15, HR+.75, -15.6, 4.2)
        fn.open_boat(B, s*7.55, 13.35, -13.4, 13.4, 3.1, 1.3, 0, True, mat='white')
        for z in (-9.2, -17.6): [K.beam((s*(7.55+e*1.0), HR, z+q), (s*(7.55+e*.9), 13.75, z), .1, .14, 'white') for e in (-1, 1) for q in ((-.5, .5) if z < -10 else (-.5, .5))]; K.beam((s*6.45, 13.5, z), (s*8.65, 13.5, z), .16, .2, 'white'); K.beam((s*6.45, HR+.15, z), (s*8.65, HR+.15, z), .16, .14, 'white')
        ru.launch(B, s*7.5, HR+.8, -25.8, 11.6, 3.0, 0); fn.chocks(B, s*7.5, HR+.05, -25.8, 11.6, 3.0, 1.4, 0, .65); awning(B, s*7.5, HR+.8, -28.0, 4.4)
        # on her deck before the houses: the open boat by No.2, the launch and the grey pinnace abreast her bridge
        for x, z, l, w, k in ((9.3, 14.4, 9.0, 2.4, 0), (9.6, 4.6, 10.4, 2.7, 1)):
            v = U(x, z); K.beam((s*(x-1.2), v+.2, z-2.4), (s*(x+1.2), v+.2, z-2.4), .12, .14, 'grey'); K.beam((s*(x-1.2), v+.2, z+2.4), (s*(x+1.2), v+.2, z+2.4), .12, .14, 'grey'); fn.chocks(B, s*x, v+.2, z, l, w, 1.1, 0, .4)
            if k: ru.launch(B, s*x, v+.7, z, l, w); awning(B, s*x, v+.7, z-2.0, 4.0)
            else: fn.open_boat(B, s*x, v+.72, z, l, w, .95, 0, False, mat='grey')
        x, z = 11.9, -3.6; v = U(x, z); ru.launch(B, s*x, v+.65, z, 9.0, 2.4, 0); fn.chocks(B, s*x, v+.05, z, 9.0, 2.4, 1.3, 0, .6); B.loft([[(s*x+e*w, v+h, z+zz) for e, w, h in ((-1, .85, 1.55), (-1, .8, 2.3), (-1, .5, 2.5), (1, .5, 2.5), (1, .8, 2.3), (1, .85, 1.55))] for zz in (-3.3, -.9)], 'white', caps=True)
        # the whaler lying on deck abaft the long house
        x, z = 6.7, -37.0; v = U(x, z); fn.open_boat(B, s*x, v+.45, z, 8.2, 2.0, .85, 0, False, mat='grey'); fn.chocks(B, s*x, v, z, 8.2, 2.0, .9, 0, .4); [K.rod((s*(x+1.3), v, z+q), (s*(x+.9), v+2.3, z+q-.6), .035, 6, 'grey') for q in (-2.6, 2.6)]
        # the boom over them, from her tower's foot aft to the trestle beside the funnel
        a, b = Vector((s*4.5, 15.9, -5.3)), Vector((s*3.75, 16.1, -19.9)); u = (b-a).normalized(); W = lambda t: lerp(.4, .5, 1-abs(2*t-1)); K.loft([[tuple(a+(b-a)*t+Vector((e*W(t)*.55, g*W(t)*.5, 0))) for e, g in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for t in (0, .1, .5, .9, 1)], 'grey', caps=True); [K.cube(.46, .03, .07, *(a+(b-a)*t+Vector((0, W(t)*.5+.01, 0))), 'grey') for t in [i/16 for i in range(1, 16)]]
        K.lathe([(.5, HR), (.5, HR+.2), (.32, HR+.35), (.3, 15.4), (.42, 15.5), (.42, 16.2), (.3, 16.4), (0, 16.45)], s*4.5, 0, -5.3, 'y', 24, 'grey')
        for e in (-.55, .55): K.beam((s*3.75+e, HR, -19.9), (s*3.75+e, 16.0, -19.9), .2, .28, 'grey')
        K.beam((s*3.75-.65, 15.75, -19.9), (s*3.75+.65, 15.75, -19.9), .22, .22, 'grey'); [K.beam((s*3.75+e, HR, -20.7), (s*3.75+e, 14.6, -19.95), .12, .14, 'grey') for e in (-.55, .55)]; fn.fall(K, tuple(b-Vector((0, .3, -1.0))), (b.x, 13.9, b.z+1.0)) if False else None
        for t in (.45, 1.0): stay(K, tuple(a+(b-a)*t+Vector((0, .28, 0))), (s*3.1, 29.9, -4.9))


def awning(p, x, y, z, l, w=2.3):
    "the canvas top over a launch's after cockpit, on brass stanchions"
    v = y+2.25; o = [(x+e*w/2, z+q*l/2) for q, e in ((-1, 1), (1, 1), (1, -1), (-1, -1))]; p.loft([[(x+e*w/2, v+h, z+q*l/2) for e, h in ((-1, 0), (-.5, .1), (0, .13), (.5, .1), (1, 0))]+[(x+w/2, v-.05, z+q*l/2), (x-w/2, v-.05, z+q*l/2)] for q in (-1, 0, 1)], 'canvas', caps=True)
    for e in (-1, 1): [p.rod((x+e*(w/2-.1), y+1.1, z+q*l/2*.94), (x+e*(w/2-.1), v, z+q*l/2*.94), .025, 5, 'brass') for q in (-1, -.33, .33, 1)]


# ---- her rigging --------------------------------------------------------------------------------------------------------------------------------------------------
def rigging(out, U):
    R = P('Rigging'); out.append(R); z = ZA
    def span(a, b, n=4, w=.35, t0=.2, t1=.82, sag=.5):
        "an aerial: one wire, then a bundle of four held apart between two spreaders with their insulators, then one again"
        a, b = Vector(a), Vector(b); d = b-a; f = lambda t, o=Vector(): a+d*t+Vector((0, -sag*4*t*(1-t), 0))+o; off = [Vector((w*math.cos(k*pi/2+.8), w*math.sin(k*pi/2+.8), 0)) for k in range(n)]; v = lambda p0, p1, m, o=Vector(): R.tube([tuple(f(lerp(p0, p1, i/m), o)) for i in range(m+1)], .012, 3, 'rail')
        v(0, t0, 4); v(t1, 1, 4); [v(t0, t1, 10, o) for o in off]
        for t in (t0, t1): c = f(t); [R.rod(tuple(c-o), tuple(c+o), .02, 4, 'dark') for o in off[:2]]; R.lathe([(0, -.16), (.1, -.12), (.1, .12), (0, .16)], *(f(t-.006 if t < .5 else t+.006)), 'z', 10, 'black'); R.lathe([(0, -.16), (.1, -.12), (.1, .12), (0, .16)], *(f(t-.016 if t < .5 else t+.016)), 'z', 10, 'black')
    for s in (1, -1):
        span((s*1.5, 33.2, -4.6), (s*4.1, 34.35, z+.35)); span((s*2.2, 32.7, -5.1), (s*.6, 34.35, z+4.0)); span((s*4.1, 34.2, z+.35), (s*3.6, AR+5.2, -30.0), 4, .25, .2, .7, .2) if True else None; span((s*.5, 34.9, z-.1), (s*2.9, 15.9+.5, z+3.1), 2, .08, .3, .7, 0); stay(R, (s*.3, 34.6, z), (s*2.8, 20.5, z-.5)) if False else None
        # halliards and the long falls off her yards
        for y_, n in ((YARDS[0 if s > 0 else 1], 5), (YARDS[3 if s > 0 else 2], 4)):
            r0 = Vector((s*4.2, 31.0, -5.0)) if n == 5 else Vector((s*2.6, 31.2, 3.6))
            for i in range(n): c = r0+(y_-r0)*((i+1.2)/(n+.4)); e = (s*(5.0-.15*i), 21.6, -6.9) if n == 5 else (s*(4.1+.3*i), BD+1.0, 6.4+.5*i); wire(R, (c.x, c.y-.1, c.z), e, .25 if n == 5 else .5, .011); wire(R, (c.x+.12, c.y-.1, c.z), (e[0]+.1, e[1], e[2]), .25 if n == 5 else .5, .011)
        stay(R, (s*.25, 34.5, z-.1), (s*5.9, 9.2, -66.0)); stay(R, (s*.2, 41.5, z), (s*6.5, 9.0, -64.5)); [stay(R, (s*.3, 34.0, z+k), (s*(4.4+.1*i), AR+.1, z-3.6+2.2*i)) for i, k in enumerate((-.1, 0, .1))]; stay(R, (s*.3, 31.5, -5.3+.1), (s*2.9, 23.0, ZF+2.2)) if False else None
    stay(R, (0, 46.0, -.9), (0, 9.2, 68.0)) if False else None
