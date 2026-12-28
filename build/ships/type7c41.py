"""KMS Type VIIC/41, the VIIC built again from 1943 with a stronger pressure hull and the flak the air war over the Biscay had
taught the U-boats they needed: a broad platform abaft her bridge with a 2 cm either side of it, a second lower one over her
after casing with a 3.7 cm behind its shield, an 8.8 cm on her fore casing, a mattress aerial by her bridge. 67.2 m over all,
floated at 4.74 m. Modelled for Steel Currents after the type's published plan (type7.py)."""
from type7 import *

G1, G2 = 3.72, 2.72                                                       # her two platforms' floors
GZ2, GR2, ZG = -4.1, 1.72, 8.0
LOW = [(0, -5.95), (.5, -5.85), (.92, -5.4), (1.12, -4.7), (1.14, -3.4), (1.14, -1.0), (TR_, -.2)]
SEATS = [('s88u', 'Deck_Gun', 0, D_(ZG)+.03, ZG, 0), ('aa20', 'Flak20_P', 1.02, G1+.05, -.75, pi), ('aa20', 'Flak20_S', -1.02, G1+.05, -.75, pi), ('m37u', 'Flak37_1', 0, G2+.05, GZ2, pi)]
SHEET = {'main': ['s88u'], 'names': ['Deck gun'], 'aa': [('aa20', '2 cm C/38', 20, .27, 2200, 'aa1', (-.17, 1.48), ['Her two 2 cm, one either side of her upper platform.']), ('m37u', '3.7 cm Flak M42', 37, .36, 4200, 'aa37', (-.17, 1.48), ['And her 3.7 cm on the lower one, over her after casing.'])]}
FIT = dict(seed=41, dense=.0, bridges=())
VIEWS = {'bow': ((-24, 9, 48), (0, 0, 8), 34), 'quarter': ((22, 9, -48), (0, 0, -8), 34), 'port': ((86, 4, 0), (0, 0, 0), 44), 'top': ((0, 88, 0), (0, 0, 0), 44), 'tower': ((-8.5, 8.5, 12), (0, 3.4, 1), 48), 'towera': ((7.6, 9.2, -11), (0, 3.3, -.8), 48), 'side': ((14, 4.4, .4), (0, 3.2, .2), 50), 'gun': ((4.6, 4.6, 12), (0, 2.2, 7.6), 44), 'bridge': ((1.8, 7.8, -2.6), (0, 4.0, 2.6), 62), 'sidea': ((-9, 3.2, -9), (0, 2.6, -2.5), 50)}


def build():
    out = []; H = P('Hull'); H.crease = 34; out.append(H); shell(H, plank); in_ = lambda x, z, h: z-h < TF+TR_+.7 and z+h > -6.0 and abs(x) < 1.18; hat = lambda x, z, h: any(abs(x) < .5 and abs(z-c) < h+.45 for c in (15.6, -11.9, -19.6))
    fittings(out, True); tail(out); casing(out, (in_, hat), True); tower_41(out); wires(out, True, 0)
    F = P('Gun_Step'); out.append(F); F.lathe([(.95, -.04), (.95, .02), (0, .02)], 0, D_(ZG), ZG, 'y', 36, 'grey'); [ready_box(F, s*.95, D_(6.3), 6.4, .6, .3, .36, s*pi/2) for s in (1, -1)]; o = [(1.5*math.sin(t), ZG+1.75*math.cos(t)) for t in [lerp(.75, 2.4, i/10) for i in range(11)]]; [rails(F, half_side(o, s), D_(ZG), .85, 2, .06, (0, ZG), .8) for s in (1, -1)]
    return out, stand(out, SEATS, KINDS)


def tower_41(out):
    B = tower(out, True, [(.9, -1.6), (1.02, -.9)], .2); lo = LOW
    # the lower platform on its own skirt over her casing, its floor, the ladder up to it
    a = garten(B, GZ2, GR2, G2, LOW[:6], -1.0); h = half_rev(LOW[:6]); B.wall(h[::-1], lambda x, z: D_(z)-.04, lambda x, z: G2-.97, .04)
    fl = a+[(-x, z) for x, z in a[::-1] if x > 1e-6]; deck_plate(B, fl, G2, .05, 'dark', edge=False); grating(B, -1.62, 1.62, -1.05, -5.8, G2, lambda x, z: math.hypot(x, z-GZ2) > .66 and (math.hypot(x, z-GZ2) < GR2-.1 or z > GZ2) and not (abs(x) < 1.06 and z > -1.7)); B.lathe([(.66, 0), (.66, .05), (0, .05)], 0, G2, GZ2, 'y', 30, 'grey')
    r = [(x*.97, z+(GZ2-z)*.03) for x, z in a[::-1]]; r[0] = (1.66, -1.02); rails(B, r+[(-x, z) for x, z in r[::-1] if x > 1e-6], G2, 1.05, 3, .14, (0, GZ2))
    # the upper one: a broad plate with its corners cut, abreast her bridge's after end
    u = [(.0, -2.42), (1.1, -2.42), (1.72, -1.7), (1.95, -.9), (1.95, -.1), (1.3, .62), (1.12, .7)]; p = u+[(-x, z) for x, z in u[::-1] if x > 1e-6]; deck_plate(B, p, G1, .06, 'dark'); w = [(1.02, -1.6)]
    grating(B, -1.89, 1.89, .5, -2.35, G1, lambda x, z: (abs(x) < 1.0 or abs(x) < 1.88 and z < .55-(abs(x)-1.3)*1.1 and z > -2.3+max(0, abs(x)-1.1)*1.25) and min(math.hypot(x-1.02, z+.75), math.hypot(x+1.02, z+.75)) > .48 and not (abs(x) < 1.04 and z > .28)); [B.lathe([(.48, 0), (.48, .045), (0, .045)], s*1.02, G1, -.75, 'y', 26, 'grey') for s in (1, -1)]
    for s in (1, -1):
        [bracket(B, (s*1.08, z), (s*1.85, z), G1-.05, .75, .045) for z in (.1, -.75)]; B.tube([(s*1.55, G2, -1.75), (s*1.55, G1-.05, -1.65)], .045, 8, 'grey')
        c = [(1.24, .62), (1.9, -.08), (1.9, -.92), (1.68, -1.68), (1.08, -2.36), (.32, -2.37)]; rails(B, half_side(c, s), G1, 1.05, 3, .1, (0, -.8), .75)
        with B.at(T(s*(TR_-.02), 0, 0)): pass
        ready_box(B, s*1.35, G2, -1.95, .55, .5, .34, 0) if False else None; B.tube([(s*TR_, 2.62, -.1), (s*1.24, 2.62, -.14), (s*1.24, 2.62, -1.2), (s*1.14, 2.62, -1.24)], .016, 6, 'dark')
    # the ladder between them, the after wall of her tower with its door
    B.push(T(0, 0, -1.62) @ RY(pi)); [B.box(.62, .05, .02, 0, 0, 0, .005, 'grey') for _ in ()]; B.pop(); B.push(T(.38, G2+.02, -1.63) @ RY(pi)); B.pop()
    [B.rod((x, G2, -2.95), (x, G1+.0, -2.44), .022, 7, 'grey') for x in (-.24, .24)]; [B.rod((-.24, lerp(G2, G1, t), lerp(-2.95, -2.44, t)), (.24, lerp(G2, G1, t), lerp(-2.95, -2.44, t)), .017, 6, 'grey') for t in (.25, .5, .75)]
    B.push(T(0, G2+.04, -1.605) @ RY(pi)); B.lathe([(.3, 0), (.3, .02), (.26, .04), (0, .04)], -.42, .5, 0, 'z', 24, 'grey'); B.lathe([(.3, 0), (.3, .02), (.26, .04), (0, .04)], .42, .5, 0, 'z', 24, 'grey'); B.pop()
    # the after ends of her bridge's walls, boxed in; the ventilating trunk with its louvres; the mattress aerial on its stalk
    for s in (1, -1): B.box(.3, 1.02, .52, s*.92, BF+.55, .92, .08, 'grey'); [B.cube(.02, .5, .025, s*.765, BF+.62, .74+.07*k, 'dark') for k in range(6)]
    B.lathe([(.08, 0), (.08, .1), (.05, .16), (.045, .85), (0, .85)], .92, TT-.12, .95, 'y', 14, 'grey'); mattress(B, .92, TT+1.1, 1.0, 1.28, .95, 0.0); B.beam((.4, TT+.72, .95), (1.44, TT+.72, .95), .04, .05, 'grey')
    B.rod((-.9, G1+.9, -2.35), (-1.0, 6.9, -2.75), .014, 6, 'dark'); B.lathe([(.05, 0), (.05, .28), (.02, .32)], -.9, G1+.62, -2.34, 'y', 10, 'grey')
    B.rungs(0, D_(-6)+.2, G2, -5.95, 'z-', .4, .33, .1) if False else [B.tube([(s*.22, D_(-6.4), -6.35), (s*.22, G2+.95, -5.95)], .02, 7, 'grey') for s in (1, -1)]; [B.rod((-.22, v, -6.35+.17*(v-1.6)), (.22, v, -6.35+.17*(v-1.6)), .016, 6, 'grey') for v in run_(1.95, 3.0, .3)]
