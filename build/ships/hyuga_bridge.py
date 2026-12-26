"""Steel Currents: Naval Battles. The pagoda of the Hyuga after her conversion of 1943: her sister's (ise_bridge.py), with a
tub for a triple 25 mm where the two rangefinders stood on her conning tower, triples for twins on the pagoda itself and
another pair on the lamps' deck, a Type 21 aerial on the arms of her great rangefinder and the horns of a Type 22 either side."""
import os, types
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ise_bridge.py'); _s = open(_p).read()
def _r(a, b, n=1):
    global _s; assert _s.count(a) == n, (_s.count(a), a); _s = _s.replace(a, b)
_r('TWO_SIGHTS = True', 'TWO_SIGHTS = False'); _r('SL = (3.55, 26.0)', 'SL = (3.5, 28.3)'); _r("big_glasses(A, s*3.6, SD, 28.0, s*1.5, .14); ", ''); _r("A.locker(s*2.7, SD, 24.6, .8, .7, .42, pi, 'grey')", "A.lathe([(1.05, 0), (1.05, .05), (.95, .06), (0, .06)], s*3.2, SD-.02, 25.5, 'y', 34, 'grey')"); _r("big_glasses(A, s*2.0, SD, 24.2, s*2.8, .14); ", '')
_m = types.ModuleType('ise_bridge_for_hyuga'); _m.__file__ = _p; exec(compile(_s, _p, 'exec'), _m.__dict__)
globals().update({k: v for k, v in _m.__dict__.items() if not k.startswith('__')})
from ijn import radar21, horn22
G0 = (0, 39.9)                                                                          # the triple on her conning tower
G3 = (3.2, 25.5)                                                                        # and the pair on the lamps' deck


def added(out):
    B = P('Bridge_Aerials'); B.crease = 32; out.append(B); y = 17.65; q = rnd([(3.2, 38.0), (3.2, 40.6), (2.5, 41.5), (0, 41.6)], 1); bulwark(B, q, y, 1.0, closed=False); B.lathe([(1.15, 0), (1.15, .05), (1.02, .06), (0, .06)], 0, y-.02, G0[1], 'y', 36, 'grey')
    for s in (1, -1):
        B.locker(s*2.5, y, 38.4, .9, .8, .5, s*pi/2, 'grey')
        # the horns of her surface search set on brackets from the yards' deck
        x, z = 4.75, 31.4; B.lathe([(0, -.52), (.34, -.5), (.6, -.14), (.6, 0), (0, 0)], s*x, YD, z, 'y', 24, 'grey'); B.beam((s*3.6, YD-.25, 31.0), (s*4.6, YD-.25, 31.4), .3, .22, 'grey'); horn22(B, s*x, YD, z, s*.35)
    yr = FT_+2.6; z = 27.0; [B.rod((s*.8, yr+1.6, z+.55), (s*.8, yr+2.35, z+.75), .05, 6, 'grey') for s in (1, -1)]; B.box(2.6, .12, .45, 0, yr+2.35, z+.8, .03, 'grey'); radar21(B, 0, yr+2.42, z+.85, 3.3, 1.75)
    [B.rod((s*2.4, yr+1.15, z), (s*1.3, yr+2.4, z+.7), .035, 5, 'grey') for s in (1, -1)]


def tower(out): _m.tower(out); added(out)
def build(): out = []; tower(out); return out, {}
VIEWS = _m.VIEWS
