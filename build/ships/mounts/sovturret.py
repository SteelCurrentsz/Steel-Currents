"""What the Soviet turrets share on gerturret's flat-plated house: one broad opening for all three guns with a curtain of canvas lifting behind it, the lozenge of plate the guns' stepped sleeves stand on, ladders up the face, round two-windowed hoods on the roof's edge, sponson ports that look forward past the face. The outside only."""
from gerturret import *
from jdetail import rearwall, lamp
class Broad(Shell):
    """Shell with a slot far wider than it is round: its corners are turned on a small radius."""
    def __init__(s, *a, r=.30, **k): s.r = r; super().__init__(*a, **k)
    def slot(s, g, w=None, out=0):
        w = w or s.w; r = min(s.r, w); k = 12 if not U.LOD else 5; T = V((0, s.topp[0], s.topp[1])); z0 = s.low; c = V((g, s.fy(z0), z0))+s.uf*r; d = T+s.ur*(s.high-r)+X*g; f = lambda i: (1 if i <= k/2 else -1)
        return [V((g+w, T.y, T.z))]+[c+X*(f(i)*(w-r)+r*math.cos(a))+s.uf*r*math.sin(a) for i, a in [(i, -pi*i/k) for i in range(k+1)]]+[V((g-w, T.y, T.z))]+[d+X*(-f(i)*(w-r)+r*math.cos(a))+s.ur*r*math.sin(a) for i, a in [(i, pi-pi*i/k) for i in range(k+1)]]
def ladderface(h, A, x, z0, z1, w=.40):
    """A ladder up the sloping face, its stiles standing off it."""
    ladder(h, A.face(x, z0), A.face(x, z1), A.nf, w=w, step=.28, mat='rail')
def hood2(h, p, look=Y, r=.36, ht=.40):
    """A low round hood with a broad flat brow and two square windows side by side."""
    hi = not U.LOD; p = V(p); h.lathe([(r*1.20, -.05), (r*1.20, .03), (r*1.06, .045), (r*1.02, ht*.62), (r*.92, ht*.86), (r*.60, ht), (0, ht*1.02)], p, Z, U.sg(28)); hi and bolts(h, p+Z*.03, Z, r*1.13, 12, .013, .011); d = V(look).normalized(); s = Z.cross(d); F = F_(p+d*(r*.86)+Z*ht*.50, d, Z); h.box((r*1.62, ht*.62, r*.24), F, c=.03 if hi else 0); G = F @ Matrix.Translation(V((0, 0, r*.24))); [h.box((r*.62, ht*.40, .030), G @ Matrix.Translation(V((e*r*.37, 0, 0))), c=.02 if hi else 0) for e in (-1, 1)]; [h.box((r*.48, ht*.29, .010), G @ Matrix.Translation(V((e*r*.37, 0, .029))), 'glass', c=0) for e in (-1, 1)]; h.box((r*1.74, .030, .10), F @ Matrix.Translation(V((0, ht*.34, r*.18))), c=.006 if hi else 0)
def sponson(h, A, q, y, z, out=.52, w=.44, t=.50, l=.62):
    """A box on the flank hard behind the face: a big framed square port in its front end, a lid thrown up over it."""
    hi = not U.LOD; x = pl(A.K if z > pl(A.K, y)[0].z else A.F, y)[0].x; zk = pl(A.K, y)[0].z; v = (z-pl(A.F, y)[0].z)/(zk-pl(A.F, y)[0].z); x = A.at(1, y, v)[0].x if v <= 1 else A.at(1, y, 1+(z-zk)/(pl(A.R, y)[0].z-zk))[0].x; a, b = sorted((q*(x-.45), q*(x+out))); case(h, (a, y-l, z-t*.62), (b, y, z+t*.62), c=.05); F = F_((q*(x+out*.46), y, z), Y, Z); M = lambda a, b, d: F @ Matrix.Translation(V((a, b, d)))
    h.box((w, t, .012), M(0, 0, 0), 'bore', c=0); h.box((w*.86, t*.86, .012), M(0, 0, .006), 'glass', c=0); [h.box((.055, t+.10, .060), M(e*(w/2+.02), 0, 0), c=.014 if hi else 0) for e in (-1, 1)]; [h.box((w+.09, .055, .060), M(0, e*(t/2+.02), 0), c=.014 if hi else 0) for e in (-1, 1)]; h.plate([F @ V((e*(w/2+.03), t/2+.05+s*.14, .05+s*.20)) for e, s in ((-1, 0), (1, 0), (1, 1), (-1, 1))], (0, .5, -1), .012); hi and [hexb(h, F @ V((e*(w/2+.02), s*t*.36, .060)), Y, .013, .011, False) for e in (-1, 1) for s in (-1, 1)]
    h.plate([V((q*(x-.02), y-l*.5, z-t*.62)), V((q*(x+out-.06), y-l*.5, z-t*.62)), V((q*(x+.02), y-l*.5, z-t*.62-.50))], Y, .025)
def case(h, a, b, c=.02): h.box((b[0]-a[0], b[1]-a[1], b[2]-a[2]), F_(((a[0]+b[0])/2, (a[1]+b[1])/2, a[2]), Z, Y), c=c if not U.LOD else 0)
def sleeves(g, T0, GX, s0, s1, r0, r1, mat='paint', rings=3):
    """The stepped cones the guns come out of, and the lozenge they stand on."""
    hi = not U.LOD
    for x in GX:
        o = T0+X*x; P = [(r1-.05, s0)]
        for i in range(rings): a, b = lerp(r0, r1, i/rings), lerp(r0, r1, (i+.72)/rings); y0, y1 = lerp(s0, s1, i/rings), lerp(s0, s1, (i+1)/rings); P += [(a, y0+.004), (a, y0+(y1-y0)*.34), (b, y1-.004)]
        g.lathe(P+[(r1, s1), (r1-.05, s1)], o, Y, U.sg(36), mat); hi and bolts(g, o+Y*(s0+.01), Y, r0-.035, 14, .013, .012)
def lozenge(g, T0, GX, y, r, t=.05, mat='paint'):
    """The broad round-ended plate across all the guns, bolted."""
    hi = not U.LOD; k = 14 if hi else 6; a, b = max(GX), min(GX); O = [V((a+r*math.cos(t_), y, r*math.sin(t_))) for t_ in [-pi/2+pi*i/k for i in range(k+1)]]+[V((b+r*math.cos(t_), y, r*math.sin(t_))) for t_ in [pi/2+pi*i/k for i in range(k+1)]]; O = [T0+p for p in O]; g.plate(O, Y, t, mat); hi and [hexb(g, p, Y, .016, .014, False) for p in resample([T0+V((p.x-T0.x, y, (p.z-T0.z)*.90)) if abs(p.x) < a else p+(T0+V((math.copysign(a, p.x), y, 0))-p).normalized()*.05 for p in O], .22, closed=True)]; hi and g.tube([p for p in O], .016, 5, closed=True)
def extras(W_, A, O):
    """ladders [(x, z0, z1)] on the face, hoods [(x, y)], sponsons [(y, z)], straps down the face beside the slot."""
    h = next(p for p in W_['parts'] if p.name == 'Housing_Static'); g = next(p for p in W_['parts'] if p.name == 'Elev_Group'); hi = not U.LOD
    for q in (-1, 1):
        for x, z0, z1 in O.get('fladders', ()): ladderface(h, A, q*x, z0, z1)
        for x, y, r, t in O.get('hoods2', ()): hood2(h, A.top(q*x, y), Y, r, t)
        for y, z in O.get('sponsons', ()): sponson(h, A, q, y, z)
        for x, z0, z1 in O.get('fstraps', ()): a, b = A.face(q*x, z0), A.face(q*x, z1); h.bar([a, b], A.nf, .11, .018); hi and studs(h, [a+A.nf*.018, b+A.nf*.018], A.nf, .20, .018)
        for y in O.get('butts2', ()):                                        # straps over the flank's joints, two rows of rivets on each
            for v0, v1 in ((.05, .97), (1.04, 1.95)): (a, n), (b, _) = A.at(q, y, v0), A.at(q, y, v1); m = A.at(q, y, (v0+v1)/2)[1]; h.bar([a, b], m, .19, .018); hi and [h.rivets([a+Y*e+m*.018, b+Y*e+m*.018], m, .17, .014) for e in (-.055, .055)]
        if hi and O.get('edge'): y0, y1 = O['edge']; [h.rivets([A.at(q, y, v)[0] for y in [lerp(y0, y1, i/8) for i in range(9)]], lambda p, v=v: A.at(q, p.y, v)[1], .17, .014) for v in (.94, 1.06, 1.93)]; h.rivets([A.at(q, y, .06)[0] for y in [lerp(y0, y1, i/8) for i in range(9)]], lambda p: A.at(q, p.y, .06)[1], .17, .014)
        if hi and O.get('facedge'): z0, z1, d = O['facedge']; h.rivets([A.face(q*(d(z)-.07), z) for z in [lerp(z0, z1, i/6) for i in range(7)]], A.nf, .17, .014)
    if O.get('back'):
        x, z0, z1 = O['back']; y = A.YR; at = lambda x_, z: (V((x_, y, z)), V((0, -1, 0))); rearwall(h, at, (-x, x), z0, z1, hi, rails=((z0+.55, x+.12, x+.62), (z0+.55, -x-.12, -x-.62)), lines=((z1-.06, -x-.6, x+.6),)); [louvres(h, V((e*(x+.38), y-.01, (z0+z1)/2+.25)), (0, -1, 0), .44, .40) for e in (-1, 1)]; lamp(h, V((x-.28, y-.01, z1-.22)), V((0, -1, 0)), hi)
    return W_, h, g
