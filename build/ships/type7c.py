"""KMS Type VIIC, the workhorse of the Battle of the Atlantic, as five hundred and sixty-eight of them were: a round hull with a
tank laid along either side, a narrow slatted casing, a small tower with one round gun platform abaft her bridge and a 2 cm on
it, her deck gun landed. 67.1 m over all, floated at 4.74 m. Modelled for Steel Currents after the type's published plan
(type7.py). Her periscopes, when they are up, are the game's own (scopemasts.js), and so is her signal lamp."""
from type7 import *

GZ, GR = -1.62, 1.36
AFT = [(.05, -3.0), (.16, -2.95), (.52, -1.9), (.86, -.9), (1.06, -.1)]
SEATS = [('aa20', 'Flak20_1', 0, BF+.06, GZ, pi)]
SHEET = {'aa': [('aa20', '2 cm C/30', 20, .3, 2200, 'aa1', (-.17, 1.48), ['Her 2 cm on the platform abaft her bridge, which drowns with the boat.'])]}
FIT = dict(seed=7, dense=.0, bridges=())
VIEWS = {'bow': ((-24, 9, 48), (0, 0, 8), 34), 'quarter': ((22, 9, -48), (0, 0, -8), 34), 'port': ((86, 4, 0), (0, 0, 0), 44), 'top': ((0, 88, 0), (0, 0, 0), 44), 'tower': ((-7.5, 8, 10.5), (0, 3.6, 1), 46), 'towera': ((6.4, 8.6, -8.4), (0, 3.6, .8), 48), 'side': ((11, 4.2, .8), (0, 3.4, .6), 48),
         'nose': ((-9, 3.5, 40), (0, .2, 27), 48), 'planes': ((-11, -4, 34), (0, -1, 26), 44), 'stern': ((8, 2.5, -41), (0, -1, -28), 40), 'under': ((-9, -4.5, -38), (0, -1.8, -27.5), 38), 'deck': ((5, 6.5, 24), (0, 1.8, 15), 52), 'mid': ((13, 1, 12), (0, -.6, 3), 48), 'belly': ((16, -9, 4), (0, -2.4, -4), 50), 'bridge': ((1.8, 7.6, -1.6), (0, 4.0, 3), 62)}


def build():
    out = []; H = P('Hull'); H.crease = 34; out.append(H); shell(H, plank); in_ = lambda x, z, h: z-h < TF+TR_+.7 and z+h > -3.2 and abs(x) < (1.15 if z+h > -.6 else .75); hat = lambda x, z, h: any(abs(x) < .5 and abs(z-c) < h+.45 for c in (15.6, -11.9, -19.6))
    fittings(out, False); tail(out); casing(out, (in_, hat), False); tower_c(out); wires(out, False, 0); return out, stand(out, SEATS, KINDS)


def tower_c(out):
    B = tower(out, False, AFT, .3); a = garten(B, GZ, GR, BF, AFT+[(TR_, .3)], .3); o = a+[(-x, z) for x, z in a[::-1]]; deck_plate(B, o, BF, .04, 'dark', edge=False); grating(B, -1.35, 1.35, .28, -3.1, BF, lambda x, z: math.hypot(x, z-GZ) < GR-.08 and math.hypot(x, z-GZ) > .5 or (z > GZ and abs(x) < GR-.1 and math.hypot(x, z-GZ) > .5)); B.lathe([(.5, 0), (.5, .05), (0, .05)], 0, BF, GZ, 'y', 26, 'grey')
    r = [(GR-.03, .2)]+[(x*.97, z+(GZ-z)*.03) for x, z in a[-2::-1]]; h = r+[(-x, z) for x, z in r[::-1]]; rails(B, h, BF, 1.12, 2, .22, (0, GZ))
    for q in (1, -1): B.tube([(q*(GR+.12), BF+1.12, .2), (q*1.2, BF+1.25, .5), (q*TR_, TT-.12, .85)], .024, 7, 'grey'); ready_box(B, q*.95, BF, .0, .4, .42, .3, q*pi/2)
    B.rod((.55, BF+.3, -2.8), (.75, 6.6, -3.25), .014, 6, 'dark'); B.lathe([(.05, 0), (.05, .3), (.02, .34)], .55, BF, -2.8, 'y', 10, 'grey')
