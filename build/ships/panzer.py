# Admiral Graf Spee and Admiral Scheer (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
"""Steel Currents: Naval Battles. KMS Admiral Graf Spee as the owner's pictures have her: six 28 cm in two triples under smooth round hoods, eight
15 cm behind tall single shields, six 10.5 cm in three twins, eight 3.7 cm in four, ten single 2 cm and two fourfold banks of 53.3 cm tubes under
their weather houses on her quarterdeck.

Her hull is panzer_lines.py, all that stands on it panzer_up.py, both read off the owner's five pictures of her and five of her sister through a camera
solved for each. What no picture shows (her bottom, the far sides of things) is worked out. Her kit is her navy's (kriegsmarine.py). Everything in
metres: z from her middle, y from her waterline. Her sister Scheer (scheer.py) is built on her."""
from common import *
from panzer_lines import L, STATIONS, STERN, M as FEET, F as FR, ZB
from decks import Deck
from kriegsmarine import *
import kriegsmarine as km
import bismarck as bk


# ---- what her navy's other ships take from here ------------------------------------------------------------------
def rangetube(p, x, y, z, half, r, box=(1.2, .8, .9), yaw=0.0):
    """A long rangefinder on its cradle: the tube in its joints, the end boxes and their glasses, the seats' housing at the middle."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.box(box[0], box[1], box[2], 0, 0, -.05, .06, 'grey'); p.box(.5, .24, .14, 0, .05, box[2]/2-.02, .03, 'dark')
        for q in (-1, 1):
            p.lathe([(r+.03, .3), (r+.03, .5), (r-.02, .53), (r-.02, half*.52), (r+.02, half*.53), (r+.02, half*.58), (r-.03, half*.6), (r-.03, half-.75), (r+.05, half-.72), (r+.05, half-.06), (r-.02, half), (0, half)], 0, 0, 0, 'x' if q > 0 else '-x', 22, 'grey')
            p.box(.5, r*1.05, .1, q*(half-.4), 0, r-.0, .02, 'grey'); p.cube(.36, r*.7, .02, q*(half-.4), 0, r+.055, 'glass'); p.tube([(q*.6, r+.12, -r*.4), (q*(half-.2), r+.12, -r*.4)], .014, 4, 'rail'); [p.rod((q*half*t, r-.04, -r*.35), (q*half*t, r+.12, -r*.4), .012, 4, 'rail') for t in (.25, .5, .75, .92)]



def hood_(p, x, y, z, half=5.0, R=1.08, H=1.95, yaw=0.0, r=.33):
    """The hood of a long rangefinder: a tall drum with square shoulders on its flanks, the arms out of them to their end
    boxes, a grab rail under each (NH 81110, NH 80897)."""
    with p.at(T(x, y, z) @ RY(yaw)):
        p.lathe([(R+.22, -.02), (R+.22, .1), (R+.05, .16), (R+.05, .3), (R-.05, .3)], ax='y', seg=44, mat='grey'); p.bolts(24, R+.14, 0, .1, 0, r=.022)
        p.lathe([(0, .3), (R, .3), (R, H), (R-.1, H+.1), (.3, H+.16), (0, H+.16)], ax='y', seg=44, mat='grey'); [p.tube([(math.cos(t)*(R+.004), v, math.sin(t)*(R+.004)) for t in [2*pi*k/44 for k in range(44)]], .018, 4, 'grey', closed=True) for v in (.42, H-.06)]
        for a in (.5, -.5, 2.6, -2.6): p.push(RY(a)); p.cube(.13, H-.5, .03, 0, (H+.36)/2, R, 'grey'); [p.lathe([(.02, .015), (0, .035)], 0, .5+.18*k, R, 'z', 5, 'grey') for k in range(int((H-.6)/.18)+1)]; p.pop()
        c = .3+(H-.3)*.56; S0 = R+.82
        for q in (-1, 1):
            sh = [(-.62, .5), (.55, .5), (.72, .8), (.72, H-.3), (.5, H-.12), (-.5, H-.12), (-.62, H-.3)]; ring = lambda X, k: [(q*X, c+(v-c)*k, w*k) for w, v in sh]; R_ = [ring(R*.6, 1), ring(S0-.16, .94), ring(S0, .8)]; p.loft(R_ if q > 0 else [t[::-1] for t in R_], 'grey'); p.tube(ring(S0-.15, .95), .02, 5, 'grey', closed=True)
            p.lathe([(r+.08, S0-.02), (r+.08, S0+.14), (r, S0+.17), (r, half*.62), (r+.035, half*.63), (r+.035, half*.7), (r-.02, half*.715), (r-.02, half-.8), (r+.06, half-.77), (r+.06, half-.05), (r, half), (0, half)], 0, c, .06, 'x' if q > 0 else '-x', 22, 'grey')
            p.box(.56, r*1.1, .1, q*(half-.42), c, .06+r, .02, 'grey'); p.cube(.42, r*.72, .02, q*(half-.42), c, .06+r+.06, 'glass')
            p.tube([(q*(S0+.1), c-r-.18, .06), (q*(half-.15), c-r-.18, .06)], .016, 5, 'rail'); [p.rod((q*X, c-r+.03, .06), (q*X, c-r-.18, .06), .012, 4, 'rail') for X in (S0+.2, lerp(S0, half, .5), half-.3)]
            p.push(T(q*.42, c+.12, 0) @ T(0, 0, math.sqrt(max(0, R*R-.176)))); p.box(.34, .3, .1, 0, 0, .0, .02, 'grey'); p.cube(.24, .2, .02, 0, 0, .06, 'glass'); p.cube(.4, .04, .18, 0, .18, .04, 'grey'); p.pop()
            for k in range(int((H-.6)/.3)): p.push(RY(q*2.05)); p.tube([(-.16, .55+.3*k, R-.02), (-.16, .55+.3*k, R+.1), (.16, .55+.3*k, R+.1), (.16, .55+.3*k, R-.02)], .013, 4, 'rail'); p.pop()
        p.push(T(0, .42, -R) @ RY(pi)); p.door(0, 0, -.01, 'z+', .55, 1.15); p.pop()



def window(B, w=.56, h=.44, shut=True, flap=True):
    """One of her bridge's square windows: its frame, the glass, the wiper, the plate that folds down under it."""
    B.tube([(-w/2, -h/2, .03), (w/2, -h/2, .03), (w/2, h/2, .03), (-w/2, h/2, .03)], .032, 5, 'grey', closed=True); B.cube(w-.02, h-.02, .02, 0, 0, .006, 'glass'); B.rod((-.02, h*.45, .035), (.1, -h*.25, .035), .01, 4, 'dark'); B.cube(w+.14, .035, .13, 0, h/2+.07, .06, 'grey')
    if flap: B.box(w*.96, h*.92, .05, 0, -h-.1, .03, .015, 'grey'); [B.cube(.07, .1, .05, q*w*.3, -h/2-.08, .04, 'dark') for q in (-1, 1)]; B.lathe([(.05, 0), (.05, .02), (0, .03)], 0, -h-.12, .055, 'z', 10, 'grey')



def span(w, A, B, sag=.5, r=.012, n=10):
    A, B = Vector(A), Vector(B); w.tube([A+(B-A)*(i/n)-Vector((0, 4*sag*(i/n)*(1-i/n), 0)) for i in range(n+1)], r, 4, 'rail')
    for t in (.06, .94): c = A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.26), (.05, -.2), (.03, -.1), (.05, 0), (.03, .1), (.05, .2), (0, .26)], ax='y', seg=7, mat='dark'); w.pop()


import panzer_up as up                                                                       # which takes the above from here


class Decks(Deck):
    def MD(s, x, z): return s.L.deck(x, z)


K_ = Decks(L, .018); MD, ME = K_.MD, K_.ME
def on(x, z): return MD(x, z)
UP = lambda x, z: L.deck(x, z, True)                                     # her quarterdeck, whichever side of the break

# ---- her mountings ------------------------------------------------------------------------------------------
KINDS = {**km.KINDS, **up.KINDS_}
TT = [(49.1, 6.38), (-43.0, 5.98)]
S15 = [(7.24, 19.9, 0), (8.5, 13.6, .05), (8.58, -7.1, pi-.08), (7.64, -14.4, pi)]
S10 = (8.93, 7.82); S10C = -31.6
S37 = [(4.31, 28.07, up.DF+.06, .6), (4.72, -21.6, up.da(0, -21.6)+.06, pi/2)]
FUN2 = [(1.62, 9.2, up.FL+.05, .35), (3.85, 4.0, up.FL+.05, pi/2)]; TOP2 = [(2.14, 22.1, up.FT, pi/2)]; AFT2 = [(3.0, -57.2, L.deck(3.0, ZB+.01)+.02, 2.8)]
S2 = FUN2+TOP2+[(7.9, -32.0, None, 2.0)]+AFT2
TUBES = up.TUBES_


def seats(main='t28v'):
    S = [(main, 'Turret_1', 0, TT[0][1]-.3, TT[0][0], 0), (main, 'Turret_2', 0, TT[1][1]-.3, TT[1][0], pi)]
    for sg, s in ((1, 'P'), (-1, 'S')):
        for i, (x, z, a) in enumerate(S15): S.append(('s15p', f'Six_{s}{i+1}', sg*x, on(x, z)+.02, z, a if a in (0, pi) else sg*a))
        S.append(('dp105p', f'Ten_{s}', sg*S10[0], up.DM+.05, S10[1], 0))
        for i, (x, z, v, a) in enumerate(S37): S.append(('aa37p', f'Flak37_{s}{i+1}', sg*x, v, z, sg*a))
        for i, (x, z, v, a) in enumerate(S2): S.append(('aa20p', f'Flak20_{s}{i+1}', sg*x, (on(x, z) if v is None else v)+.03, z, sg*a))
        S.append(('tt4p', f'Tubes_{s}', sg*TUBES[0], on(*TUBES)+.1, TUBES[1], pi))
    return S+[('dp105p', 'Ten_C', 0, up.da(0, S10C)+.05, S10C, pi)]


SEATS = seats()
SHEET = {'main': ['t28v'], 'sec': ['s15p'], 'names': ['Anton', 'Bruno'], 'on': {}, 'aa': [
    ('dp105p', '10.5 cm SK C/33', 105, 4.2, 6400, 'dp', (-.14, 1.396), ['Her three 10.5 cm twins: one a side abreast her funnel, out at her side, and one on her after house.'], 'dp'),
    ('aa37p', '3.7 cm SK C/30', 37, .75, 3200, 'aa37', (-.157, 1.484), ['Four 3.7 cm twins: two before her tower, two on her after house.']),
    ('aa20p', '2 cm C/30', 20, .12, 1900, 'aa1', (-.192, 1.571), ['Ten single 2 cm: four on her funnel\'s platform, two on her foretop, the rest on her upper deck aft.'])]}
VIEWS = {'plan': ((-900, 14, -2), (0, 16, -2), 6.0), 'bow': ((76, 28, 152), (0, 8, 26), 32), 'quarter': ((-78, 34, -156), (0, 7, -26), 32), 'port': ((280, 16, 0), (0, 10, 0), 40), 'stbd': ((-280, 16, 0), (0, 10, 0), 40), 'top': ((0, 280, 0), (0, 0, .01), 40),
         'bridge': ((27, 18, 62), (0, 13, 28), 34), 'towr': ((15, 22, 50), (0, 17, 22), 34), 'towr2': ((-24, 28, 4), (0, 18, 20), 38), 'brg': ((12, 21, 50), (0, 10, 33), 40), 'mid': ((38, 24, 12), (0, 9, -2), 50), 'mid2': ((-36, 24, -30), (0, 9, -8), 46), 'after': ((28, 20, -56), (0, 10, -28), 42),
         'side': ((50, 9, 6), (8, 7, 4), 46), 'step': ((24, 12, -76), (2, 4, -56), 40), 'qdk': ((-20, 20, -108), (0, 4, -72), 42), 'stern': ((22, 12, -118), (0, 3, -80), 36), 'under': ((34, -14, -120), (0, -4, -70), 32), 'fcsl': ((18, 20, 104), (0, 7, 72), 42), 'stem': ((14, 6, 118), (0, 3, 86), 34), 'fun': ((18, 25, 18), (0, 15, 4), 40), 'tur': ((16, 14, 68), (0, 7, 50), 40)}
LAMPS = []
FACE_EACH = (3.5, 34, -94, 94, 11.5)


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=40, up=8, across=12); H.crease = 40; out.append(H); LAMPS.clear()
    dk(top, lambda z: 'wood' if z < 86 else 'deck'); dk(low, lambda z: 'wood')
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t28v': 32, 't28q': 24, 's15p': 24, 'dp105p': 30, 'tt4p': 40})


bk.on = on; up.lend(globals()); PARTS = up.PARTS
