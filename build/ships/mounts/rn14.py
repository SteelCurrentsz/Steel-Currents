"""14-inch/45 quadruple turret, Mark III, of the King George V class (this file's build) and the twin Mark II that stood above it (rn14t.py): its plan off the sheet of the Mark III gun house in the Admiralty's handbook, its upright face with the open-topped ports off a photograph of one being
put together in April 1940, its roof off one taken down on the Prince of Wales's forward turrets. The outside only."""
from gerturret import *
from rnturret import heads, port_, rfend, throat, sleeve
class House(Shell):
    """Flat plates leaning in all the way from foot to roof, an upright face; the same slots. secs: (y, half width at the foot, at the roof, roof's height), rear to front; face: (y, half at the foot, half at the roof, height)."""
    def __init__(s, secs, face, GX, w, low, high, H0=.10, lean=.05):
        zk = 1.30; mid = lambda a, b, z: lerp(a, b, (zk-H0)/(z-H0)); y, a, b, z = face; super().__init__([(y_, H0, a_, zk, b_, z_) for y_, a_, b_, z_ in secs], (y, H0, a), (mid(a, b, z), zk), (y-lean, z, b), GX, w, low, high); s.H0, s.zk = H0, zk; s.K = [V((mid(a_, b_, z_), y_, zk)) for y_, a_, b_, z_ in secs]+[s.K[-1]]; s.corners = [q[0] for q in secs]
    def v(s, y, z): r = pl(s.R, y)[0].z; return (z-s.H0)/(s.zk-s.H0) if z <= s.zk else 1+(z-s.zk)/(r-s.zk)
    def which(s, y): return 0
    def side(s, w, q, y, z): return s.at(q, y, s.v(y, z))
    def frame(s, w, q, y, z): p, n = s.side(w, q, y, z); return F_(p, n, (Z-n*n.z).normalized())
def kgv(S, A, GX, O, lod=None):
    """O: ring, drum (radius, a0, a1), peep [x of the slits in the face], ears [(y, z, r)], rf (y, z, x out, half depth, half height), straps, rungs, hatches, vents, domes, eyes, booth, door x, prof.."""
    hi, T0, base, h, c, g = start(S); rr = O['ring']; W_ = A.w; sg = U.sg; yr = A.YR
    base.lathe([(rr-.6, 0), (rr+.10, 0), (rr+.10, .035), (rr+.03, .045), (rr+.03, .075), (rr-.6, .075)], (0, 0, 0), Z, sg(96)); A.solid(h, .035); h.lathe([(rr-.9, .078), (rr+.02, .078), (rr+.02, .13), (rr-.9, .13)], (0, 0, 0), Z, sg(96))
    for x in GX:
        o = T0+X*x; R, a0, a1 = O['drum']; shutter(g, T0, x, R, W_-.03, a0, a1, 'paint'); rc = O['prof'][1][0]; cheeks(h, A, x, T0, R, (S['elev'][1], S['recoil']), rc+.085); g.lathe([(0, R-.12), (rc+.085, R-.12), (rc+.085, R+.035), (rc+.06, R+.06), (rc+.012, R+.065), (0, R+.065)], o, Y, sg(44)); hi and bolts(g, o+Y*(R+.05), Y, rc+.055, 18, .014, .010)
        L = A.slot(x, W_+.035); L = [p+(A.nf if i < len(L)//2+1 else A.nr)*.006 for i, p in enumerate(L)]; hi and h.tube(L, .020, 5, closed=True)
        if hi: k = len(L)//2+1; heads(h, A.slot(x, W_+.16)[k:], A.nr, .28, .036)
    for q in (-1, 1):
        at = lambda y, v, o=0: (lambda a: a[0]+a[1]*o)(A.at(q, y, v)); nn = lambda y: A.at(q, y, .5)[1]
        # the plates' joints at each corner and across the long side, a strap over each, bolts either side
        for y in O['butts']: a, b = at(y, .05), at(y, 1.94); h.bar([a, b], nn(y-.01), .24, .016); [heads(h, [a+Y*e, b+Y*e], nn(y-.01), .30, .026) for e in (-.18, .18)]
        for y in A.corners[1:]+[A.YF]:
            for e in (-.16, .16):
                if not yr < y+e < A.YF-.1: continue
                if y == A.corners[1] and False: continue
                heads(h, [at(y+e, .08), at(y+e, 1.90)], nn(y+e), .30, .026)
        R_ = [A.top(q*(A.half(y)-.13), y) for y in [lerp(A.secs[1][0]+.1, A.topp[0]-.08, i/12) for i in range(13)]]; heads(h, R_, lambda p: A.rn(p.y), .30, .040); heads(h, [at(y, 1.90) for y in [lerp(A.secs[2][0]+.2, A.topp[0]-.2, i/12) for i in range(13)]], lambda p: nn(p.y), .34, .026)
        for y, z, r in O['ears']: port_(h, A.frame(0, q, y, z), r)
        for y in O['rungs']: steps(h, at(y, .15), at(y, 1.93), nn(y), w=.42)
        for y0, y1, v in O['grabs']: jack(h, A, q, y0, y1, v, .09, .017)
        rfend(h, A, q, *O['rf']); [lug(h, at(y, .35), nn(y)) for y in O['lugs']]
        for x, y in O['hatches']: hatch(h, A.top(q*x, y), .88, .88, A.rn(y))
        for x, y, r in O['vents']: cowl(h, A.top(q*x, y), r, r*1.25)
        for x, y in O['eyes']: eye(h, A.top(q*x, y), A.rn(y), Y, .09)
        for x, y, r in O['domes']: (x or q > 0) and dome(h, A.top(q*x, y), r, r*1.3)
        rope(h, [A.top(q*(A.half(y)-.28), y) for y in [lerp(A.secs[2][0]+.3, A.topp[0]-1.0, i/4) for i in range(5)]], .60, 1.25)
        louvres(h, V((q*O['door']*1.0, (lambda a: a.y)(pl2(A, q*O['door'])), 1.65)), back_(A, q), .9, .7) if hi or True else None
        xs = A.toe[2]-.3; heads(h, [A.face(q*(A.toe[2]-.15), .25, .0), A.face(q*(A.topp[2]-.12), A.topp[1]-.12, .0)], A.nf, .30, .028)
    for y in O['straps']:
        w = A.half(y)-.16; n = A.rn(y-.01); P = [A.top(-w, y)+n*.001, A.top(w, y)+n*.001]; h.bar(P, n, .24, .028); [heads(h, [P[0]+X*.1+Y*e, P[1]-X*.1+Y*e], n, .30, .042) for e in (-.20, .20)]
    for x in O['long']:
        for a, b in zip(O['straps'], O['straps'][1:]):
            Q = [a-.14]+[y for y in A.corners[::-1] if b+.3 < y < a-.3]+[b+.14]
            for a_, b_ in zip(Q, Q[1:]): n = A.rn((a_+b_)/2); [(h.bar([A.top(s*x, a_)+n*.001, A.top(s*x, b_)+n*.001], n, .22, .028), [heads(h, [A.top(s*x+e, a_-.16), A.top(s*x+e, b_+.16)], n, .30, .042) for e in (-.19, .19)]) for s in ((-1, 1) if x else (1,))]
    for x in O['peep']: F = F_(A.face(x, 1.86), A.nf, Z); h.box((.26, .44, .035), F, c=.01 if hi else 0); h.box((.12, .28, .008), F @ Matrix.Translation(V((0, 0, .034))), 'glass'); h.box((.32, .035, .14), F @ Matrix.Translation(V((0, .235, 0))), c=.006 if hi else 0); hi and [hexb(h, F @ V((i*.10, j*.18, .035)), A.nf, .013, .011, False) for i in (-1, 1) for j in (-1, 1)]
    for x in O['rows']: hi and heads(h, [A.face(x, .22), A.face(x, A.topp[1]-.10)], A.nf, .30, .028)
    h.box((2*A.toe[2]-.3, .15, .05), F_(A.face(0, .16), A.nf, Z), c=.01 if hi else 0); backdoor(h, yr-.004, 0, 1.25); steps(h, V((.62, yr-.004, .30)), V((.62, yr+(A.R[0].y-A.F[0].y), A.R[0].z-.12)), -Y, w=.36) if A.secs[0][2] > .9 else None; booth(h, A.top(0, O['booth']), ht=.42)
    return finish(S, base, h, c, g, GX, O['prof'], O['bore'], O['hoops'], O.get('band'))
def back_(A, q): a, b = A.F[0], A.F[1]; return V((q*abs(a.y-b.y), -abs(b.x-a.x), 0)).normalized()
def pl2(A, x): a, b = A.F[0], A.F[1]; t = (abs(x)-a.x)/(b.x-a.x); p = a.lerp(b, t); return V((x, p.y+.012-.02, 1.65))
L = 12.75; GX = (-3.66, -1.22, 1.22, 3.66)
def prof(): return [(.500, .9), (.508, 1.06), (.508, 2.70), (.500, 2.74), (.492, 2.78), (.455, 5.00), (.448, 5.05), (.412, 5.11), (.385, 7.10), (.378, 7.15), (.346, 7.21), (.298, L-.8), (.292, L-.40), (.318, L-.23), (.322, L-.06), (.314, L)]
HOOPS = ((2.72, .496, .05, .012), (5.08, .432, .05, .010), (7.18, .364, .045, .008))
def spec(n, name, **k): return dict(dict(name=name, category='Main battery', caliber_mm=356, bore_length_m=16.0, barrel_count=n, spacing=2.44, trunnion=(0, 2.70, 1.36), muzzle=L, recoil=1.14, elev=(-3, 40), traverse=(-150, 150), view=3.7, centre=(-.3, 4.0, 1.9), ortho=36, side=(0, 2.0, 1.4),
    hero=(-6.2, 6.4, 3.1), hero2=(5.8, 6.2, 3.2), rear=(-5.0, -7.2, 3.6), show=12, clear_r=0, gap=.02, mz=3.1), **k)
SPEC = spec(4, '14-inch/45 Mark III, quadruple (King George V class)')
A = House([(-8.42, 1.20, 1.00, 2.50), (-7.60, 4.05, 3.70, 2.53), (-6.90, 5.35, 4.85, 2.56), (.20, 6.00, 5.22, 2.74)], (4.25, 5.55, 4.72, 2.56), GX, .64, .50, .98)
def build():
    return kgv(SPEC, A, GX, dict(ring=5.55, drum=(1.06, -78, 80), butts=(-3.0,), ears=((3.2, 1.55, .25), (1.5, 1.70, .25)), rf=(-4.45, 1.98, 6.80, .92, .52), straps=(1.15, -1.45, -3.95, -6.35), long=(2.35,), rungs=(-.9,), grabs=((-1.5, -2.6, 1.35), (-5.7, -6.6, 1.35)), lugs=(.9, -6.3), hatches=((3.7, -2.6), (2.3, -7.1)), vents=((4.5, -.6, .22), (1.2, -5.1, .20)),
        domes=((2.44, 2.9, .22), (0, 2.6, .24)), eyes=((4.5, 1.9), (4.4, -5.9)), booth=-7.0, door=2.55, peep=(-2.44, 0, 2.44), rows=(-2.9, -1.98, -.5, .5, 1.98, 2.9), prof=prof(), bore=.1778, hoops=HOOPS, band=(1.35, 2.45, .508)))
