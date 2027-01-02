"""The houses of the big German turrets that were never built: the Bismarck's and the Scharnhorst's, which every later design repeated, made wide enough for their guns and carried up in size. The outside only."""
from gerturret import *
import ger38, ger28
def grow(d, k):
    """The whole turret carried up in size."""
    for p in d['parts']: p.o = p.o*k; p.v = [v*k for v in p.v]; p.riv = [(a*k, n, r*min(k, 1.05)) for a, n, r in p.riv]
    d['trunnion'] = V(d['trunnion'])*k; d['muzzles'] = [m*k for m in d['muzzles']]; d['soot'] = tuple(s*k for s in d['soot']); return d
def wide(secs, d): return [(y, z0, x+d, zk, xr+d, zr) for y, z0, x, zk, xr, zr in secs]
def small(S, k): return dict(S, trunnion=tuple(a/k for a in S['trunnion']), muzzle=S['muzzle']/k, recoil=S['recoil']/k)
def bismarck(S, k, d, GX, L, r, bore, w=.64, cuff=.505, boxes=None, rf=0, hoops=True):
    """S: the finished turret's own figures; k: how far the Bismarck's house is carried up; d: how much wider it is to either side, before that; GX, L, r, bore: before it too."""
    A = Shell(wide([(-6.92, .655, 4.60, 2.47, 2.60, 3.75), (-6.39, .655, 4.555, 2.466, 3.07, 3.93), (2.98, .655, 3.80, 2.40, 2.82, 3.976)], d), (5.28, .655, 3.61+d), (3.60+d, 2.385), (5.06, 2.86, 3.38+d), GX, w, .98, .81); f = r/.43
    prof = [(.400*f, .5), (r, .6), (r, 3.20), (.967*r, 3.25), (.958*r, 4.95), (.907*r, 5.00), (.865*r, 6.60), (.828*r, 6.65), (.61*r, L-.95), (.58*r, L-.85), (.58*r, L-.52), (.614*r, L-.44), (.614*r, L-.05), (.59*r, L)]
    return grow(german(small(S, k), A, GX, prof, bore, ((3.18, r+.001, .05, .008), (4.93, .96*r, .04, .006), (6.58, .867*r, .04, .006)),
        dict(ring=(5.36+d*.82, .545), lip=3.2, cuff=(1.26, 2.28, cuff), drum=(1.28, -84, 68), boxes=boxes or ((3.16+d, 1.72, .40, .56),), peris=(), rf=(-4.30, 3.06, 5.72+d+rf, 1.14, .75, .56), rfback=False, irons=1, ladder=-2.42, lockers=(), jacks=((-6.72, -5.75, 1.01), (-1.95, 4.55, 1.01)), knee=False, joints=[],
             hatches=((1.25, -1.0),), vents=(), eyes=((2.2+d, -5.4),), seams=(-3.4, 1.0), door=None, more=ger38.more)), k)
def scharnhorst(S, k, d, GX, L, r, bore, boxes, tail=None):
    A = Shell(wide([(-7.07, .64, 4.99, 2.285, 2.95, 3.32), (-5.64, .64, 4.945, 2.31, 3.28, 3.79), (-.80, .64, 4.825, 2.36, 3.07, 3.99)], d), (4.77, .64, 3.95+d), (4.02+d, 2.305), (4.52, 2.495, 3.81+d), GX, .52, .90, 1.16); f = r/.345
    prof = [(.300*f, .5), (r, .7), (r, 1.9), (.300*f, 4.55), (.279*f, 4.60), (.216*f, L-.50), (.207*f, L-.42), (.207*f, L-.26), (.218*f, L-.20), (.218*f, L-.04), (.208*f, L)]
    return grow(german(small(S, k), A, GX, prof, bore, ((4.57, .300*f, .035, .003),),
        dict(ring=(4.95+d*.8, .53), lip=3.0, cuff=(.95, 2.0, .385), boot=(.372*f, 5.42, 1.98, .36, .56, .84), curtain='canvas', drum=(.90, -88, 84), boxes=boxes, peris=(), rf=(-4.15, 3.29, 5.75+d, 1.05, .63, .42), rfback=False, ladder=-2.1, lockers=(), jacks=((-6.2, -5.3, 1.01), (-1.7, 3.6, 1.01)), knee=False, joints=[],
             hatches=((1.5, -2.6),), vents=((2.2+d, -6.3, .18),), eyes=((2.7+d, -5.0),), seams=(-5.6, -3.2), ribs=((3.0+d, -.7, 1.77+d, 1.71),), cross=((3.08, 3.42+d, .92),), door=(.70, 1.72, 1.10), more=ger28.more)), k)
