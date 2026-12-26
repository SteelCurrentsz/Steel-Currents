"""Steel Currents: Naval Battles. The catapult that throws a warship's scouts, drawn after the Kure Type 2 No.5 the
Imperial Navy's cruisers and battleships carried, worked by powder: a lattice girder of two side trusses, deepest over
its turntable and drawn up to its muzzle, ties and crossed bracing between them, the two rails on its top chords, the
ram's long cylinder and the breech down its middle, wire sheaves, buffers, a narrow footway either side; the turntable
on its roller path; and the car, its shoes, frame and the padded arms a float sits in. The game lays the girder on
each ship's own span and trains it (client/js/render/catapultModel.js). Off photographs and general drawings of the
type; its sizes are the game's own. Metres: z along the girder toward its muzzle, y over the rails' tops, x across."""
from ijn import *
from fine import *

BACK, FRONT, FOOT, DEEP, RAD, GAUGE = -7.0, 13.0, -1.41, -1.3, 1.8, .485                  # half the rails' gauge
def pu(p, m): p.push(m); return True
low = lambda z: lerp(-.78, DEEP, (z-BACK)/3.6) if z < BACK+3.6 else DEEP if z < 2.6 else lerp(DEEP, -.42, (z-2.6)/(FRONT-2.6))    # its lower chord


def girder():
    B = P('Catapult_Girder'); B.crease = 34; W = .56; n = 20; zs = [lerp(BACK+.12, FRONT-.12, i/n) for i in range(n+1)]
    for s in (1, -1):
        x = s*W
        # the rail, a channel with its running face and the chord under it, plates over its joints
        B.box(.13, .05, FRONT-BACK, s*GAUGE, -.025, (FRONT+BACK)/2, .008, 'grey'); B.box(.045, .1, FRONT-BACK, s*GAUGE, -.09, (FRONT+BACK)/2, 0, 'grey'); B.box(.2, .035, FRONT-BACK, s*(GAUGE+.02), -.155, (FRONT+BACK)/2, .005, 'grey'); B.box(.022, .13, FRONT-BACK, s*(GAUGE+.075), -.095, (FRONT+BACK)/2, 0, 'dark')
        for z in (-3.6, .3, 4.3, 8.4): B.box(.05, .12, .5, s*(GAUGE+.045), -.095, z, .006, 'grey')
        # the lower chord, two angles back to back; posts, diagonals that cross, gussets where they meet
        q = [(x, low(z), z) for z in zs]
        for a, b in zip(q, q[1:]): B.beam(a, b, .11, .1, 'grey')
        for i, z in enumerate(zs):
            y = low(z); B.beam((x, -.17, z), (x, y, z), .075, .06, 'grey')
            if i < n:
                z1 = zs[i+1]; y1 = low(z1); a, b = ((x, -.19, z), (x, y1+.05, z1)) if i % 2 else ((x, y+.05, z), (x, -.19, z1)); B.beam(a, b, .06, .045, 'grey')
                if -4 < z < 5: a, b = ((x, -.19, z), (x, y1+.05, z1)) if not i % 2 else ((x, y+.05, z), (x, -.19, z1)); B.rod(a, b, .018, 5, 'grey')
            B.push(T(x+s*.032, 0, z) @ RY(s*pi/2)); B.plate([(-.15, y+.0), (.15, y+.0), (.1, y+.17), (-.1, y+.17)], .012, c=.0, mat='grey'); B.plate([(-.13, -.17), (-.08, -.32), (.08, -.32), (.13, -.17)], .012, c=.0, mat='grey') if y < -.5 else None; B.pop()
        # the footway outboard of it on brackets: plate with holes along it, its toe rail
        z0, z1 = -5.4, 6.4; B.box(.34, .022, z1-z0, s*.8, -.32, (z0+z1)/2, .0, 'dark'); B.box(.02, .07, z1-z0, s*.97, -.29, (z0+z1)/2, 0, 'grey')
        for z in run_c(z0+.3, z1-.2, 1.0): B.side([(z-.02, -.33), (z+.02, -.33), (z+.02, -.62), (z-.02, -.62)], .02, s*.6, mat='grey') if False else None; B.beam((s*.96, -.345, z), (s*.6, -.62, z), .04, .03, 'grey'); B.beam((s*.96, -.345, z), (s*.6, -.345, z), .04, .03, 'grey')
        # the buffers and stops at its muzzle, the sheave there
        B.lathe([(.055, 0), (.055, .42), (.075, .44), (.075, .5), (0, .5)], s*.3, -.12, FRONT-.55, 'z', 14, 'dark'); B.box(.16, .2, .1, s*.3, -.12, FRONT-.58, .012, 'grey'); B.box(.14, .14, .12, s*GAUGE, .05, FRONT-.08, .015, 'grey'); B.box(.14, .12, .1, s*GAUGE, .04, BACK+.07, .015, 'grey')
        B.lathe([(.05, -.045), (.17, -.045), (.15, -.015), (.15, .015), (.17, .045), (.05, .045)], s*.12, -.24, FRONT-.32, 'x', 20, 'dark'); B.lathe([(.05, -.045), (.17, -.045), (.15, -.015), (.15, .015), (.17, .045), (.05, .045)], s*.12, -.36, BACK+.55, 'x', 20, 'dark')
        # wires from the ram to the sheaves
        B.rod((s*.12, -.08, FRONT-.32), (s*.12, -.1, 1.0), .012, 4, 'rail'); B.rod((s*.12, -.42, FRONT-.32), (s*.12, -.62, 4.6), .012, 4, 'rail'); B.rod((s*.12, -.52, BACK+.55), (s*.12, -.7, -3.9), .012, 4, 'rail')
    # across it: ties at every post, crossed bracing under, the end frames
    for i, z in enumerate(zs):
        y = low(z); B.beam((-W, y, z), (W, y, z), .08, .06, 'grey'); B.beam((-W, -.19, z), (W, -.19, z), .06, .05, 'grey')
        if i < n: z1 = zs[i+1]; y1 = low(z1); B.rod((-W, y, z), (W, y1, z1), .018, 5, 'grey'); B.rod((W, y, z), (-W, y1, z1), .018, 5, 'grey')
        if i % 4 == 2 and y < -.7: B.rod((-W, y, z), (W, -.2, z), .018, 5, 'grey'); B.rod((W, y, z), (-W, -.2, z), .018, 5, 'grey')
    B.box(1.24, .26, .07, 0, -.2, FRONT-.05, .015, 'grey'); B.box(1.24, .5, .07, 0, -.4, BACK+.06, .015, 'grey'); [B.lathe([(.09, 0), (.09, .02), (.075, .03)], x, -.42, BACK+.03, '-z', 14, 'dark') for x in (-.3, .3)]
    # the ram: its cylinder in straps, the breech with its lever, the crosshead, the air bottle beside
    y = -.66; B.lathe([(0, -4.0), (.14, -4.0), (.14, -3.9), (.11, -3.88), (.11, 4.5), (.14, 4.52), (.14, 4.62), (0, 4.62)], 0, y, 0, 'z', 22, 'grey'); [B.lathe([(.125, z-.05), (.135, z-.04), (.135, z+.04), (.125, z+.05)], 0, y, 0, 'z', 22, 'grey') for z in (-3.0, -1.6, -.2, 1.2, 2.6, 3.8)]; [B.box(.9, .05, .08, 0, y-.14, z, .008, 'grey') for z in (-3.0, -.2, 2.6)]
    B.lathe([(0, -4.55), (.16, -4.55), (.2, -4.5), (.2, -4.05), (.16, -4.0)], 0, y, 0, 'z', 24, 'dark'); B.tube([(.18, y, -4.3), (.34, y+.08, -4.3), (.34, y+.24, -4.45)], .02, 6, 'dark'); B.lathe([(.035, 0), (.035, .06), (0, .08)], .34, y+.22, -4.45, 'y', 8, 'dark'); B.lathe([(0, -.1), (.07, -.05), (.07, 1.25), (0, 1.3)], -.36, y+.04, -3.2, 'z', 14, 'grey'); B.tube([(-.36, y+.1, -3.3), (-.3, y+.2, -3.8), (-.1, y+.14, -4.1)], .018, 5, 'dark')
    B.box(.4, .24, .3, .35, y+.02, -2.4, .03, 'grey'); B.handwheel(.13, .42, y+.02, -2.0, ax='z', mat='dark', knob=True)
    # the training pinion's gearing over the turntable, the seat of the man who trains it
    B.box(.46, .3, .7, .0, -1.08, .0, .04, 'grey'); B.lathe([(.2, -.05), (.2, .05), (0, .05)], .0, -1.0, .52, 'y', 20, 'dark'); B.box(.3, .04, .28, .8, -.18, -1.3, .015, 'canvas'); B.rod((.8, -.3, -1.3), (.8, -.19, -1.3), .025, 6, 'grey'); B.lathe([(.05, 0), (.05, .2), (.09, .23), (.09, .29), (0, .29)], .84, -.31, -.7, 'y', 12, 'grey'); B.handwheel(.15, .84, -.14, -.6, ax='z', mat='dark', knob=True)
    return B


def run_c(a, b, s): n = max(1, round((b-a)/s)); return [lerp(a, b, i/n) for i in range(n+1)]


def turntable():
    B = P('Catapult_Turntable'); B.crease = 34; f = FOOT; B.lathe([(0, f), (RAD, f), (RAD, f+.05), (RAD-.06, f+.09), (RAD-.22, f+.09), (RAD-.22, f+.06), (.6, f+.06), (.55, f+.12), (0, f+.12)], ax='y', seg=56, mat='grey'); B.ring(RAD-.02, .018, 0, f+.05, 0, 'y', 56, 5, 'grey')
    B.lathe([(RAD-.3, f+.06), (RAD-.3, f+.075), (RAD-.42, f+.075), (RAD-.42, f+.06)], ax='y', seg=56, mat='dark')
    for i in range(28): a = 2*pi*i/28; B.lathe([(.026, 0), (.022, .024), (0, .03)], (RAD-.13)*math.sin(a), f+.09, (RAD-.13)*math.cos(a), 'y', 6, 'grey')
    for i in range(8): a = 2*pi*(i+.5)/8; B.push(RY(a)); B.box(.05, .035, .8, 0, f+.075, 1.02, .0, 'grey'); B.pop()
    for s in (1, -1): B.box(.16, .08, 2.7, s*.56, f+.1, 0, .01, 'grey'); [B.box(.24, .06, .18, s*.56, f+.1, z, .01, 'dark') for z in (-1.1, 0, 1.1)]
    B.tube([(RAD+.0, f+.05, .3), (RAD+.0, f+.13, .3), (RAD+.0, f+.13, .55), (RAD+.0, f+.05, .55)], .018, 5, 'dark'); return B


def car():
    B = P('Catapult_Car'); B.crease = 34; H = 1.0; g = GAUGE
    for s in (1, -1):
        for e in (1, -1):                                                       # its four shoes, each hooked under its rail, a roller either end
            z = e*.78; B.box(.17, .07, .4, s*g, .035, z, .012, 'grey'); B.box(.03, .16, .4, s*(g+.1), -.03, z, .006, 'grey'); B.box(.09, .025, .4, s*(g+.062), -.1, z, .005, 'grey'); [B.lathe([(.034, -.02), (.034, .02), (0, .024)], s*(g+.115), .03, z+q, 'x' if s > 0 else '-x', 10, 'dark') for q in (-.13, .13)]
            B.box(.1, .12, .12, s*g, .13, z, .012, 'grey')
        B.box(.09, .1, 2*H-.1, s*g, .2, 0, .012, 'grey'); [B.lathe([(.03, -.055), (.03, .055)], s*g, .2, z, 'x', 10, 'black') for z in (-.42, 0, .42)]
        # the arms that hold a float: hinged at their feet, sloped out, padded, a strut behind each
        for e in (1, -1):
            z = e*.62; B.beam((s*.16, .42, z), (s*.8, .76, z), .09, .11, 'grey'); B.beam((s*.2, .48, z), (s*.8, .8, z), .13, .035, 'canvas'); B.beam((s*.78, .75, z), (s*g, .22, z+e*.12), .04, .04, 'grey'); B.lathe([(.045, -.09), (.045, .09)], s*.16, .42, z, 'z', 12, 'dark'); B.lathe([(.03, -.08), (.03, .08), (0, .08)], s*.79, .56, z, 'z', 10, 'dark')
        B.beam((s*.8, .77, -.62), (s*.8, .77, .62), .05, .07, 'grey'); B.beam((s*.17, .507, -.9), (s*.17, .507, .9), .1, .05, 'canvas')
    for z in (-.78, 0, .78): B.beam((-g, .2, z), (g, .2, z), .09, .1, 'grey'); B.side([(.24, -.1), (.24, .1), (.47, .06), (.47, -.06)], .34, 0, mat='grey') if False else B.box(.4, .24, .07, 0, .36, z*.8, .01, 'grey')
    B.rod((-g, .2, -.78), (g, .2, 0), .02, 6, 'grey'); B.rod((g, .2, 0), (-g, .2, .78), .02, 6, 'grey')
    # the hook the ram's wire takes, the hold back, the release lever
    B.box(.2, .16, .36, 0, .1, -.3, .02, 'dark'); B.tube([(0, .06, -.5), (0, -.06, -.6), (0, -.1, -.5)], .03, 7, 'dark'); B.rod((.22, .22, .8), (.26, .46, .92), .015, 5, 'dark'); B.lathe([(.03, 0), (.03, .05), (0, .06)], .26, .45, .92, 'y', 8, 'red'); B.box(.22, .1, .14, 0, .27, .0, .015, 'canvas'); return B


KINDS, SEATS, SHEET, LAMPS, FIT = {}, [], {}, [], {}
VIEWS = {'a': ((7, 4, 12), (0, -.3, 2.0), 40), 'b': ((-6, 2.4, -10), (0, -.4, -1.5), 40), 'c': ((3.4, 2.2, 3.6), (0, .1, 0), 40), 'd': ((14, .2, 3), (0, -.4, 3), 42)}


def build(): return [girder(), turntable(), car()], {}
