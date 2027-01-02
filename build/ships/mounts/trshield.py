"""The cruisers' gun houses as the photographs show them: a low house with its flanks leaning in, a face that runs up in a curve into a flat roof, and over face and roof a second skin of thin plates held off on
a close row of distance pieces, whose dark slot shows all along the edges. Traced with the camera worked out for each photograph. The outside only."""
from jdetail import *
from traced import flat, slackrope, periscopebox
class Shield:
    """Q: the face in section from the foot up to the roof (y, height over the foot); W: half the width at the foot; lean: how far each flank comes in by the roof; taper: (y where the flanks turn in, y of the back's foot, half the
    back's width); rake: how far the back leans forward; slot: (half width, the height it starts at, how far aft on the roof it ends)."""
    OFF, TH = .115, .018
    def __init__(s, Q, W, lean, taper, rake, bow, z0, GX, slot, wf=None, bk=(1, .45), mid=None, pitch=.21):
        # wf: half the width at the front's foot where the house is widest further aft; bk: where the bowed back folds, out from the middle; mid: the height of a level joint in the flanks' plates; pitch: of the distance pieces
        s.wf, s.bk, s.mid, s.pitch = W if wf is None else wf, bk, mid, pitch
        s.zt = Q[-1][1]; s.W, s.lean, s.taper, s.rake, s.bow, s.z0, s.GX, s.sl = W, lean, taper, rake, bow, z0, GX, slot; P = [V((0, y, z0+z)) for y, z in Q]; P = P[:2]+resample(P[1:], .10)[1:]; s.Q = P; s.D = [0.0]
        for a, b in zip(P, P[1:]): s.D.append(s.D[-1]+(b-a).length)
        s.zr = P[-1].z; s.yr = P[-1].y
    def half(s, y, z): yc, yb, x1 = s.taper; return (lerp(s.W, s.wf, (y-yc)/(s.Q[0].y-yc)) if y >= yc else lerp(s.W, x1, (yc-y)/(yc-yb)))-s.lean*(z-s.z0)/s.zt
    def back(s, z): return s.taper[1]+s.rake*(z-s.z0)/s.zt
    def bulge(s, u):
        """How far the back's wall stands aft of its corners, u (0 to 1) out from the middle."""
        k = s.bk[-1]; return s.bow*min(1, (1-u*u)/(1-k*k))
    def fold(s, x):
        x = abs(x); k = list(s.bk); return next((lerp(s.bulge(b), s.bulge(a), (x-b)/(a-b)) for a, b in zip(k, k[1:]) if b <= x <= a), s.bow)
    def at(s, v):
        """A place on the face v metres up along it (on past the edge: aft along the roof), and how it faces."""
        D, Q = s.D, s.Q
        if v >= D[-1]: return V((0, s.yr-(v-D[-1]), s.zr)), V((0, 0, 1))
        i = next(k for k in range(len(D)-1) if D[k+1] >= v); t = (v-D[i])/(D[i+1]-D[i]); n = lambda a, b: V((0, b.z-a.z, a.y-b.y)).normalized(); m = n(Q[i], Q[i+1]); u = n(Q[i-1], Q[i]) if i else m; w = n(Q[i+1], Q[i+2]) if i+2 < len(Q) else V((0, 0, 1)); return Q[i].lerp(Q[i+1], t), (((u+m)/2).lerp((m+w)/2, t)).normalized()
    def v_of(s, z): return next(lerp(s.D[i], s.D[i+1], (z-s.Q[i].z)/max(1e-6, s.Q[i+1].z-s.Q[i].z)) for i in range(len(s.Q)-1) if s.Q[i+1].z >= z-1e-9)
    def side(s, q, y, z): return V((q*s.half(y, z), y, z))
    def sn(s, q, y): yc, yb, x1 = s.taper; d = Z*s.zt+X*(-q*s.lean); f = V((q*(s.wf-s.W), s.Q[0].y-yc, 0)) if y >= yc else V((q*(x1-s.W), yb-yc, 0)); n = f.cross(d).normalized(); return n if n.x*q > 0 else -n
    def top(s, x, y): return V((x, y, s.zr+s.OFF+s.TH))
    def slots(s): w, z0, aft = s.sl; return s.v_of(s.z0+z0), s.D[-1]+aft
    def solid(s, h):
        v0, v1 = s.slots(); w = s.sl[0]; VV = sorted(set([0.0, v0, v1]+[d for d in s.D if abs(d-v0) > .02])); R = [s.at(v)[0] for v in VV]; e = [x+k*w for x in sorted(s.GX) for k in (-1, 1)]
        for v, a, b in zip(VV, R, R[1:]):
            xa, xb = s.half(a.y, a.z), s.half(b.y, b.z); cut = v0-1e-6 <= v < v1-1e-6; X_ = [(-xa, -xb)]+[(k, k) for k in e]+[(xa, xb)]; J = range(0, len(X_)-1, 2) if cut else None
            for (l, l_), (r, r_) in ([(X_[j], X_[j+1]) for j in J] if cut else [(X_[0], X_[-1])]): flat(h, [V((l, a.y, a.z)), V((r, a.y, a.z)), V((r_, b.y, b.z)), V((l_, b.y, b.z))], V((0, b.z-a.z, a.y-b.y)))
            if cut:
                for i, k in enumerate(e): n = Y*(.30)+Z*.05; flat(h, [V((k, a.y, a.z)), V((k, b.y, b.z)), V((k, b.y, b.z))-s.at(v)[1]*.45, V((k, a.y, a.z))-s.at(v)[1]*.45], X*(1 if i % 2 == 0 else -1))
        yc, yb, x1 = s.taper; nb = 2*len(s.bk); B = [V((u*s.half(s.back(z), z), s.back(z)-s.bulge(u), z)) for z in (s.z0, s.zr) for u in [-u for u in s.bk]+list(s.bk)[::-1]]; s.B = B
        yv = R[-1].y; flat(h, [V((-s.half(yv, s.zr), yv, s.zr)), V((-s.half(yc, s.zr), yc, s.zr))]+B[nb:]+[V((s.half(yc, s.zr), yc, s.zr)), V((s.half(yv, s.zr), yv, s.zr))], Z)
        for i in range(nb-1): flat(h, [B[i], B[i+1], B[i+1+nb], B[i+nb]], (B[i+1]-B[i]).cross(Z))
        for q in (-1, 1): flat(h, [s.side(q, p.y, p.z) for p in R]+[s.side(q, yc, s.zr), s.side(q, yc, s.z0)], s.sn(q, 9)); flat(h, [s.side(q, yc, s.z0), s.side(q, yc, s.zr), s.side(q, s.back(s.zr), s.zr), s.side(q, s.back(s.z0), s.z0)], s.sn(q, -9))
        flat(h, [s.side(-1, R[0].y, s.z0), s.side(-1, yc, s.z0)]+B[:nb]+[s.side(1, yc, s.z0), s.side(1, R[0].y, s.z0)], -Z)
    def sheet(s, h, xa, xb, v0, v1, hi, rv=True):
        """One thin plate of the outer skin from v0 to v1 up the face, between xa and xb (numbers, or -1, 1 as 'edge')."""
        m = max(1, int((v1-v0)/(.10 if hi else .3))) if v0 < s.D[-1] else 1; A, B = [], []; ed = lambda x, p: s.half(p.y, p.z)*(1 if x == 'r' else -1) if isinstance(x, str) else x
        for k in range(m+1):
            p, n = s.at(lerp(v0, v1, k/m)); l, r = ed(xa, p), ed(xb, p); A += [V((l, p.y, p.z))+n*(s.OFF+s.TH), V((r, p.y, p.z))+n*(s.OFF+s.TH)]; B += [V((l, p.y, p.z))+n*s.OFF, V((r, p.y, p.z))+n*s.OFF]
        k = len(A); F = []
        for j in range(m): a = 2*j; F += [(a, a+1, a+3, a+2), (k+a, k+a+2, k+a+3, k+a+1), (a, a+2, k+a+2, k+a), (a+1, k+a+1, k+a+3, a+3)]
        F += [(0, k, k+1, 1), (k-2, k-1, 2*k-1, 2*k-2)]; h.add(A+B, F)
        if hi and rv:
            d = .05
            for x, e in ((xa, d), (xb, -d)):
                for t in range(int((v1-v0-.1)/.13)+1): p, n = s.at(v0+.05+t*.13); h.rivet(V((ed(x, p)+e, p.y, p.z))+n*(s.OFF+s.TH), n, .013)
            for v in (v0+d, v1-d): p, n = s.at(v); a, b = ed(xa, p)+d, ed(xb, p)-d; [h.rivet(V((lerp(a, b, t/max(1, int((b-a)/.13))), p.y, p.z))+n*(s.OFF+s.TH), n, .013) for t in range(int((b-a)/.13)+1)]
    def skin(s, h, hi, seams, cuts, side=()):
        """Face and roof in their thin plates; seams: heights over the foot where the face's plates meet; cuts: the roof's joints (y); side: the flank plates' joints (y)."""
        v0, v1 = s.slots(); w = s.sl[0]+.045; g = .008; S_ = [.03]+[s.v_of(s.z0+z) for z in seams]+[v1]; G = sorted(s.GX); cols = [('l', G[0]-w)]+[(a+w, b-w) for a, b in zip(G, G[1:])]+[(G[-1]+w, 'r')]
        for a, b in zip(S_, S_[1:]): [s.sheet(h, l, r, a+g, b-g, hi) for l, r in cols]
        yc = s.taper[0]; ye = s.back(s.zr)+.05; Y_ = [s.at(v1)[0].y]+list(cuts)+[ye]
        for a, b in zip(Y_, Y_[1:]):
            L = [a-g]+([yc] if b < yc < a else [])+[b+g]; TL = [V((u*s.half(ye, s.zr), ye-s.bulge(u), s.zr+s.OFF)) for u in [-u for u in s.bk]+list(s.bk)[::-1]][1:-1] if b == ye and len(s.bk) > 2 else []; h.plate([V((-s.half(y, s.zr), y, s.zr+s.OFF)) for y in L]+TL+[V((s.half(y, s.zr), y, s.zr+s.OFF)) for y in L[::-1]], Z, s.TH)
            hi and h.rivets([V((x, y, s.zr+s.OFF+s.TH)) for y, x in [(a-.06, -s.half(a, s.zr)+.06), (a-.06, s.half(a, s.zr)-.06)]], Z, .15, .013)
        if hi:                                                                         # the row of distance pieces, seen edge on all round
            for q in (-1, 1):
                v = .10
                while v < s.D[-1]+s.yr-ye:
                    p, n = s.at(v); x = s.half(p.y, p.z)-.035; h.box((.045, .030, s.OFF-.002), F_(V((q*x, p.y, p.z)), n, X), 'paint'); v += s.pitch
            for x in [lerp(-1, 1, i/18) for i in range(19)]: p = V((x*(s.half(ye, s.zr)-.05), ye+.03-(s.fold(x) if len(s.bk) > 2 else 0), s.zr)); h.box((.030, .045, s.OFF-.002), F_(p, Z, Y), 'paint')
        bands = ((.05, s.mid-.006), (s.mid+.006, s.zt-.015)) if s.mid else ((.05, s.zt-.015),)
        for q in (-1, 1):                                                              # the flanks' plates, lapped on the house
            o = .004
            for lo, up in bands:
                zz = (s.z0+lo, s.z0+up); F = [p for p in [s.at(v)[0] for v in [.06+k*.06 for k in range(int((s.D[-1]-.07)/.06)+1)]] if zz[0]-1e-6 <= p.z <= zz[1]+1e-6]
                if F[0].z > zz[0]+.004: F = [s.at(s.v_of(zz[0]))[0]]+F
                if F[-1].z < zz[1]-.004: F.append(s.at(s.v_of(zz[1]))[0])
                n = s.sn(q, 9); y1 = side[0]; P = [s.side(q, p.y-.02, p.z) for p in F]+[s.side(q, y1+.006, zz[1]), s.side(q, y1+.006, zz[0])]; h.plate([p+n*o for p in P], n, .022); hi and h.rivets(inset([p+n*(o+.022) for p in P], n, .05), n, .15, .013, closed=True); Y2 = list(side)
                for a, b in zip(Y2, Y2[1:]+[None]):
                    n = s.sn(q, a-.1); b0, b1 = (b+.006, b+.006) if b is not None else (s.back(zz[0])+.02, s.back(zz[1])+.02); P = [s.side(q, a-.006, zz[0]), s.side(q, a-.006, zz[1]), s.side(q, b1, zz[1]), s.side(q, b0, zz[0])]; h.plate([p+n*o for p in P], n, .022); hi and h.rivets(inset([p+n*(o+.022) for p in P], n, .05), n, .15, .013, closed=True)
    def window(s, h, hi, x, v, w=.54, t=.58):
        """A port for the layer or trainer: a framed opening rounded at its corners, its shutter inside, lashings crossed over it."""
        o = s.OFF+s.TH; P = lambda a, b, d=0: (lambda pn: V((x+a*w/2, pn[0].y, pn[0].z))+pn[1]*(o+d))(s.at(v+b*t/2)); r = .16; C = [(-1+r, -1), (1-r, -1), (1, -1+r), (1, 1-r), (1-r, 1), (-1+r, 1), (-1, 1-r), (-1, -1+r)]; C = C[:2]+[(1, lerp(-1+r, 1-r, k/6)) for k in range(7)]+C[4:6]+[(-1, lerp(1-r, -1+r, k/6)) for k in range(7)]; n = s.at(v)[1]
        h.tube([P(a, b, .012) for a, b in C], .022, 6 if hi else 4, closed=True); [flat(h, [P(-.97, lerp(-.97, .97, k/6), .005), P(.97, lerp(-.97, .97, k/6), .005), P(.97, lerp(-.97, .97, (k+1)/6), .005), P(-.97, lerp(-.97, .97, (k+1)/6), .005)], n, 'dark') for k in range(6)]; [h.plate([P(a*.86, y0, .008), P(a*.86, y1, .008), P(-a*.86, y1, .008), P(-a*.86, y0, .008)], s.at(v+(y0+y1)/4*t)[1], .014) for a in (-1,) for y0, y1 in ((-.86, -.30), (-.28, .28), (.30, .86))]
        if hi:
            for a, b in ((-1, 1), (1, -1)): h.tube([P(-.9, -.9*a, .024), P(.9, .9*a, .024)], .007, 4, 'rail')
            for a in (-.55, .55): h.box((.07, .11, .03), F_(P(a, 1.02, 0), n, Z), c=.006); hexb(h, P(a, -1.0, .03), n, .016, .014, False)
def F_(p, n, up): return frame(p, n, up)
def sack(c, S, x, o, s1, r1, hi, seed=0, mat='white', sag=.30, deep=1.0, pw=None):
    """The canvas over one slot: laced round its edge, drawn forward round the gun to (s1, r1) ahead of the trunnion, the slack hanging in long folds under it."""
    rnd = random.Random(seed*7+3); ph = [rnd.uniform(0, 6) for _ in range(6)]; v0, v1 = S.slots(); v0 -= .05; v1 += .03; w = S.sl[0]+.055; k, m = (72, 30) if hi else (18, 6); vs = []; yc = o.y+s1
    def edge(a): u, v = math.cos(a), math.sin(a); e_ = pw or (7 if deep == 1 else 16); f = (abs(u)**e_+abs(v)**e_)**(-1/e_); p, n = S.at(lerp(v0, v1, (v*f+1)/2)); return V((x+w*u*f, p.y, p.z)), n
    for j in range(m+1):
        t = j/m
        for i in range(k):
            a = 2*pi*i/k; p, n = edge(a); e = V((x+r1*math.cos(a), yc, o.z+r1*math.sin(a))); p = p+n*(S.OFF+S.TH+.012); q = p+n*.30*(1 if math.sin(a) < .5 else .6); u = 1-t; lo = max(0, -math.sin(a))**.5 if deep != 1 else 0; q = q.lerp(p+(e-p)*.30+n*.06, lo); dy = .55-.47*lo; r = p*u**3+q*3*u*u*t+(e-Y*dy)*3*u*t*t+e*t**3       # from the lacing out, then along the gun
            b = math.sin(pi*t); lo = max(0, -math.sin(a)); r.z -= sag*lo*b*b*(.8+.4*math.sin(5*t+ph[0])); r.x += math.cos(a)*.05*b
            f = deep*(.030*math.sin(5*a+ph[1]+4*t)+.020*math.sin(11*a+ph[2]-7*t)+.034*(abs(math.sin(4*a+ph[3]+3.2*t))-.6)+.016*math.sin(19*a+ph[4]+5*t)); out = V((math.cos(a), 0, math.sin(a))); out = (n*(1-t)*1.2+out*(t+.15)).normalized() if deep != 1 else out; vs.append(r+out*f*min(1, 2.4*b))
    if deep != 1:                                                                      # the fore end rounded over, not cut off flat
        nd = 9 if hi else 3; m += nd
        for j in range(1, nd+1):
            u = j/nd*pi/2
            for i in range(k): a = 2*pi*i/k; R_ = (r1+.020*math.sin(5*a+ph[1]+4+j*.2)*math.cos(u))*math.cos(u)+.02; vs.append(V((x+R_*math.cos(a), yc+.34*math.sin(u), o.z+R_*math.sin(a)-.05*math.sin(u))))
    for i in range(k): a = 2*pi*i/k; vs.append(V((x+.02*math.cos(a), yc-.12, o.z+.02*math.sin(a))))
    c.add(vs, [(j*k+i, j*k+(i+1) % k, j*k+k+(i+1) % k, j*k+k+i) for j in range(m+1) for i in range(k)], mat); E = [edge(2*pi*i/k) for i in range(k)]; c.tube([p+n*(S.OFF+S.TH+.012) for p, n in E], .022, 6 if hi else 3, mat, closed=True)
def sleeve(g, o, s0, r0, s1, r1, hi, seed=0, mat='white'):
    """The fore end of the canvas, which goes up and down with the gun: loose folds drawn in to a lashing."""
    rnd = random.Random(seed*5+1); ph = [rnd.uniform(0, 6) for _ in range(5)]; k, m = (60, 26) if hi else (14, 5); vs = []
    for j in range(m+1):
        t = j/m; s_ = lerp(s0, s1, t); r = lerp(r0, r1, t**.8)
        for i in range(k): a = 2*pi*i/k; b = math.sin(pi*min(1, t*1.04))**.7; f = .020*math.sin(4*a+ph[0]+5*t)+.014*math.sin(9*a+ph[1]-9*t)+.018*(abs(math.sin(5.5*a+ph[2]+6*t))-.6)+.012*math.sin(13*t*3+2*math.sin(a+ph[3])); R = r+f*b+.05*max(0, -math.sin(a))*b; vs.append(o+V((R*math.cos(a), s_, R*math.sin(a))))
    c_ = len(vs); vs += [o+V((r1*.6*math.cos(2*pi*i/k), s1+.03, r1*.6*math.sin(2*pi*i/k))) for i in range(k)]; g.add(vs, [(j*k+i, j*k+(i+1) % k, j*k+k+(i+1) % k, j*k+k+i) for j in range(m+1) for i in range(k)], mat); hi and [g.lathe([(r1-.02, s-.02), (r1+.022, s-.014), (r1+.022, s+.014), (r1-.02, s+.02)], o, Y, 24, 'cover' if mat == 'white' else mat) for s in (s1-.07, s1-.03)]
def crossfinder(h, S, hi, y, z, half, a=.20, b=.155, head=(.58, .92, .64), legs=(.55, 1.55), lens=False):
    """The rangefinder carried athwart the roof: a round-shouldered trunk on low feet, a square head hung outboard at either end with one window in a rounded frame looking ahead."""
    k = 5 if hi else 2; hx, hy, hz = head; top = z+b; loft(h, [rsec(x, y, z, a, b, b*.75, k) for x in (-half+hx*.5, half-hx*.5)]); zt = S.top(0, 0).z
    for q in (-1, 1):
        zc = top+.02-hz/2; xa, xb = half-hx, half; loft(h, [rsec(q*x, y+.04, zc, hy/2*e, hz/2*e, .09, k) for x, e in ((xa, .93), (xa+.05, 1), (xb-.05, 1), (xb, .94))]); yf = y+.04+hy/2; w, t, r = .20, .21, .07; C = [(-w+r, -t), (w-r, -t), (w, -t+r), (w, t-r), (w-r, t), (-w+r, t), (-w, t-r), (-w, -t+r)]; xc = q*(xa+xb)/2
        if lens == 'end':                                                              # a round port in the box's outer end, its cover swung down aft on the hinge, as the Aoba's were found in 1945
            m_ = U.sg(30); o_ = V((q*xb, y+.10, zc+.06)); h.lathe([(0, .012), (.20, .012), (.20, .05), (.245, .05), (.245, 0)], o_, X*q, m_); disc(h, o_+X*q*.016, X*q, .19, m_, 'glass'); o_ = V((q*(xb+.10), y-.22, zc-.34)); ax = V((q, 0, .12)).normalized(); h.lathe([(0, 0), (.235, 0), (.245, .012), (.245, .035), (.21, .045), (0, .045)], o_, ax, m_); h.box((.10, .22, .04), F_(V((q*(xb+.05), y-.07, zc-.15)), X*q, V((0, .55, 1)).normalized()), c=.008 if hi else 0)
        if lens is True:                                                               # a round light with its cover swung down on the hinge
            m_ = U.sg(30); o_ = V((xc, yf, zc+.10)); h.lathe([(0, .012), (.20, .012), (.20, .05), (.245, .05), (.245, 0)], o_, Y, m_); disc(h, o_+Y*.016, Y, .19, m_, 'glass'); o_ = V((xc+q*.05, yf+.10, zc-.36)); ax = V((0, 1, .25)).normalized(); h.lathe([(0, 0), (.235, 0), (.245, .012), (.245, .035), (.21, .045), (0, .045)], o_, ax, m_); h.box((.10, .16, .04), F_(V((xc, yf+.05, zc-.13)), Y, Z), c=.008 if hi else 0)
        else:
            h.tube([V((xc+u, yf+.012, zc+v)) for u, v in C], .026, 8 if hi else 4, closed=True); flat(h, [V((xc+u, yf+.006, zc+v)) for u, v in C], Y, 'dark'); flat(h, [V((xc+u*.72, yf+.010, zc+v*.72)) for u, v in C], Y, 'glass')
        for x in legs: h.plate([V((q*x, y+u, v)) for u, v in ((-a*1.5, zt-.03), (a*1.5, zt-.03), (a*.7, z-.04), (-a*.7, z-.04))], X, .05)
        if hi:
            for x in (legs[0]-.25, legs[1]+.25, half-hx-.10): h.tube(rsec(q*x, y, z, a+.008, b+.008, b*.75, 4), .014, 5, closed=True)
            h.rivets([V((q*(xb+.001), y+.04+u, zc+v)) for u, v in ((-hy/2+.10, hz/2-.10), (hy/2-.10, hz/2-.10), (hy/2-.10, -hz/2+.10), (-hy/2+.10, -hz/2+.10))], X*q, .13, .013, closed=True)
            lens != 'end' and [h.tube([V((q*xb, y+.1, zc+v)), V((q*(xb+.09), y+.1, zc+v)), V((q*(xb+.09), y-.16, zc+v)), V((q*xb, y-.16, zc+v))], .011, 5, 'rail') for v in (-.16, .06)]
    h.box((.62, 2*a+.10, .10), F_(V((0, y, z+b-.03)), Z, Y), c=.02 if hi else 0); hi and [h.box((.22, .03, .09), F_(V((x, y+a-.005, z+.02)), Y, Z), c=.005) for x in (-.9, .9)]

def trunkfinder(h, S, hi, y0, y1, y2, zb, zl, zh, half, w=.95):
    """The big boxed rangefinder across the after part of the roof, as on the Chokai's No. 2 turret in 1938: a flat-topped trunk from y0 to y1 on low feet, at either end a deeper box hung outboard of the flank down to zb, its light
    looking ahead out of a smaller housing that reaches forward to y2."""
    zt = S.top(0, 0).z; ym, a = (y0+y1)/2, (y1-y0)/2; c = .05; R = lambda x, yc, z0, z1, b, r, k=3: rsec(x, yc, (z0+z1)/2, b, (z1-z0)/2, r, k if hi else 1); inn = half-w
    loft(h, [R(x, ym, zl, zh-.05, a-.04, c) for x in (-inn-.02, inn+.02)])
    for x in (-.95, .95): h.box((.10, 2*a-.20, zl-zt+.04), F_(V((x, ym, (zl+zt)/2)), Z, Y), c=.01 if hi else 0)
    if hi:
        for x in [lerp(-inn+.12, inn-.12, i/6) for i in range(7)]: h.tube(R(x, ym, zl-.006, zh-.044, a-.034, c, 3), .012, 4, closed=True)
        h.box((.5, .5, .05), F_(V((.55, ym, zh-.03)), Z, Y), c=.012); h.tube([V((.40, ym-.1, zh)), V((.40, ym-.1, zh+.05)), V((.40, ym+.1, zh+.05)), V((.40, ym+.1, zh))], .010, 5, 'rail')
    for q in (-1, 1):
        loft(h, [R(q*x, ym, zb+d, zh-d, a-d, .09, 4) for x, d in ((inn, .03), (inn+.03, 0), (half-.03, 0), (half, .03))]); yc = (y1+y2)/2-.01; b = (y2-y1)/2+.01; xa, xb = half-.66, half-.02; loft(h, [R(q*x, yc, zb+.03+d, zh-.16-d, b-d*.5, .05, 3) for x, d in ((xa, .02), (xa+.03, 0), (xb-.03, 0), (xb, .02))])
        xc = q*(xa+xb)/2; zc = (zb+zh)/2-.05; u, t, r = .21, .25, .07; C = [(-u+r, -t), (u-r, -t), (u, -t+r), (u, t-r), (u-r, t), (-u+r, t), (-u, t-r), (-u, -t+r)]; yf = y2; h.tube([V((xc+e, yf+.012, zc+v)) for e, v in C], .024, 8 if hi else 4, closed=True); flat(h, [V((xc+e, yf+.005, zc+v)) for e, v in C], Y, 'dark'); flat(h, [V((xc+e*.74, yf+.009, zc+v*.74)) for e, v in C], Y, 'glass')
        h.box((.56, .10, .025), F_(V((xc, yf+.05, zc+t+.055)), Z, Y), c=.004 if hi else 0); h.plate([V((q*(half-.5), ym+e, v)) for e, v in ((-a*.7, zb+.02), (a*.7, zb+.02), (a*.5, zb-.02), (-a*.5, zb-.02))], X, .04)
        if hi:
            E = lambda e, v: V((q*(half+.001), ym+e*(a-.07), lerp(zb+.07, zh-.07, v))); h.rivets([E(-1, 0), E(1, 0), E(1, 1), E(-1, 1)], X*q, .13, .013, closed=True); D = F_(V((q*(half+.006), ym, (zb+zh)/2)), X*q, Z); h.box((.72, .52, .02), D, c=.01); [h.box((.10, .04, .03), D @ Matrix.Translation(V((-.30, e, .015)))) for e in (-.17, .17)]
            for v in (.28, .62): h.tube([E(.72, v)+X*q*0, E(.72, v)+X*q*.07, E(1.0, v)+X*q*.07, E(1.0, v)], .010, 5, 'rail')
