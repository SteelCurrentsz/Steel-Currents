"""The Soviet destroyers' shields: one sheet bent round big upright corners and rolled over into the roof, a round-ended slot through front and roof, open behind. The outside only, with a second skin within so the open back reads as plate."""
from frguns import *
class Rolled:
    """flank: [(x, y)] rear to front of the starboard side; front: (half breadth, y of the front, corner's radius); z0 foot, zs where the roll begins, zt roof; lean: how far the front comes back from foot to shoulder; slot: half width, zb its foot's lowest point, notch: how far back over the roof it runs (y)."""
    def __init__(s, flank, front, z0, zs, zt, lean, slot, notch, zb): s.X, s.YF, s.rc = front; s.YR = flank[0][1]; s.z0, s.zs, s.zt, s.lean, s.w, s.yn, s.zb = z0, zs, zt, lean, slot, notch, zb; s.R = zt-zs
    def rows(s, t=0.0):
        """Heights with how far the outline has come in there, its front's own lean besides."""
        hi = not U.LOD; k = 8 if hi else 3; zz = [s.z0, s.zb, s.zb+s.w, lerp(s.zb+s.w, s.zs, .5), s.zs]; R = [(z, t, s.lean*(z-s.z0)/(s.zs-s.z0)) for z in zz]; return R+[(s.zs+(s.R-t)*math.sin(a), t+(s.R-t)*(1-math.cos(a)), s.lean) for a in [pi/2*i/k for i in range(1, k+1)]]
    def outline(s, d, l):
        """Starboard half of the plan from the slot's edge round to the rear, d in from the sheet's outside."""
        hi = not U.LOD; k = 9 if hi else 4; r = max(.02, s.rc-d); cx, cy = s.X-s.rc, s.YF-s.rc-l; return [V((s.w, s.YF-d-l, 0)), V((cx, s.YF-d-l, 0))]+[V((cx+r*math.sin(a), cy+r*math.cos(a), 0)) for a in [pi/2*i/k for i in range(1, k+1)]]+[V((s.X-d, lerp(cy, s.YR, .5), 0)), V((s.X-d, s.YR, 0))]
    def front(s, x, z): n = V((0, s.zs-s.z0, s.lean)).normalized() if z <= s.zs else Y; return F_(V((x, s.YF-s.lean*(z-s.z0)/(s.zs-s.z0), z)), n, Z)
    def line(s, z): 
        """Outline at a height, for a seam."""
        R = s.rows(); i = next((i for i in range(len(R)-1) if R[i+1][0] >= z), len(R)-2); a, b = R[i], R[i+1]; t = (z-a[0])/((b[0]-a[0]) or 1); return [p+Z*z for p in s.outline(lerp(a[1], b[1], t), lerp(a[2], b[2], t))]
    def draw(s, h):
        hi = not U.LOD; kk = 6 if hi else 3; k = 12 if hi else 5; a = s.w
        for q in (-1, 1):
            for t in (0.0, .020):
                R = s.rows(t); O = [[V((q*p.x, p.y, z-(t if z > s.zt-.03 else 0))) for p in s.outline(d, l)] for z, d, l in R]; m = len(O[0]); vs = [p for r in O for p in r]; f = [(j*m+i, j*m+i+1, j*m+m+i+1, j*m+m+i) for j in range(len(O)-1) for i in range(m-1)]; h.add(vs, f if (q < 0) == (t == 0) else [x[::-1] for x in f])
                top = O[-1]; yb = s.YR; T_ = top+[V((q*a, yb, top[0].z))]; ys = top[0].y; n = Z if t == 0 else -Z; h.plate(T_, n, .004)
            O = [[V((q*p.x, p.y, z)) for p in s.outline(d, l)] for z, d, l in s.rows()]; h.tube(O[0], .016, kk); h.tube([r[-1] for r in O]+[V((q*a, s.YR, s.zt)), V((0, s.YR, s.zt))], .018, kk); S_ = [V((q*p.x, p.y, p.z)) for p in s.line(s.zs+.02)]; hi and h.tube(S_, .009, 5)
        yf = lambda z: s.YF-s.lean*(z-s.z0)/(s.zs-s.z0); U_ = [V((a*math.cos(t), 0, s.zb+a+a*math.sin(t))) for t in [-pi*i/k for i in range(k+1)]]; h.plate([V((a, yf(s.z0), s.z0))]+[V((p.x, yf(p.z), p.z)) for p in U_]+[V((-a, yf(s.z0), s.z0))], (0, 1, .03), .020)       # under the slot, its round foot
        tp = s.rows()[-1]; y0 = s.YF-tp[1]-tp[2]; yn = s.yn; V_ = [V((a*math.cos(t), yn+a*math.sin(t) if False else yn-a*math.sin(t)*-1, s.zt)) for t in [0]]; h.plate([V((a, s.YR, s.zt)), V((-a, s.YR, s.zt))]+[V((-a*math.cos(t), yn-.0+a*(1-math.sin(t)), s.zt)) for t in [pi*i/k for i in range(k+1)]], Z, .018)
        prof = [V((0, s.YF-d-l, z)) for z, d, l in s.rows() if z >= s.zb+a-1e-6]+[V((0, yn+a, s.zt))]; Lp = [p+X*a for p in prof][::-1]+[V((p.x, yf(p.z), p.z)) for p in U_[1:-1]]+[p-X*a for p in prof]; C = Lp+[V((-a*math.cos(t), yn+a*(1-math.sin(t)), s.zt)) for t in [pi*i/k for i in range(1, k)]]; h.tube(C, .030, 7 if hi else 3, closed=True)
        def out(p):
            """Off the slot's middle line, on the sheet."""
            z = p.z; return p
        c2 = [p+(V((math.copysign(.075, p.x), 0, 0)) if abs(p.x) > a*.99 else V((p.x/a*.075, 0, -.075*math.sqrt(max(0, 1-(p.x/a)**2)))) if p.z < s.zb+a else V((p.x/a*.075, -.075*math.sqrt(max(0, 1-(p.x/a)**2)), 0))) for p in C]; hi and h.tube([p+V((0, .006, .004)) for p in c2], .016, 6, closed=True)
    def flange(s, h):
        """The bolted angle round the open back."""
        hi = not U.LOD
        for q in (-1, 1): P = [V((q*(p[-1].x), s.YR+.03, z)) for z, p in [(z, s.outline(d+.022, l)) for z, d, l in s.rows()]]; P[-1].z -= .022; P.append(V((q*.05, s.YR+.03, s.zt-.022))); N = [V((-q, 0, 0))]*5+[V((-q*math.cos(a), 0, -math.sin(a))) for a in [pi/2*i/(len(P)-6) for i in range(1, len(P)-5)]]+[V((0, 0, -1))]; N = (N+[V((0, 0, -1))]*9)[:len(P)]; h.bar(P, lambda i: N[i], .09, .05); hi and [hexb(h, p, V((0, -1, 0)), .016, .016, False) for p in [o+V((0, -.045, 0))+n*.025 for o, n in zip(resample(P, .27), [V((-q, 0, 0))]*40)]]
    def seam(s, h, q, x, z0, z1):
        """An upright weld on the front."""
        R = [(z, d, l) for z, d, l in s.rows() if z0 <= z <= z1]; P = [V((q*x, s.YF-d-l+.004, z)) for z, d, l in [(z0, 0, s.lean*(z0-s.z0)/(s.zs-s.z0))]+R]; U.LOD or h.tube(P, .009, 5)
def flap(h, F, w, t):
    """A square lid over a sight's port: rounded corners, two strap hinges below it on their lugs."""
    hi = not U.LOD; M = lambda a, b, c: F @ Matrix.Translation(V((a, b, c))); r = .05; k = 4 if hi else 1; O = [F @ V((sx*(w/2-r)+r*math.cos(a+a0), sy*(t/2-r)+r*math.sin(a+a0), .030)) for sx, sy, a0 in ((1, 1, 0), (-1, 1, pi/2), (-1, -1, pi), (1, -1, 1.5*pi)) for a in [pi/2*i/k for i in range(k+1)]]; n = F.to_3x3() @ Z; h.plate(O, n, .030); hi and h.tube([p-n*.022 for p in O], .012, 5, closed=True)
    for e in (-1, 1): h.box((.055, .17, .022), M(e*w*.32, -t/2+.02, .028), c=.006 if hi else 0); h.lathe([(0, -.045), (.022, -.045), (.022, .045), (0, .045)], F @ V((e*w*.32, -t/2-.035, .035)), F.to_3x3() @ X, 9 if hi else 5); h.box((.085, .075, .030), M(e*w*.32, -t/2-.075, 0), c=.008 if hi else 0)
