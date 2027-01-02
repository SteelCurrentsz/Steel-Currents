"""The American fast battleships' three-gun turret, traced: the camera was worked out for a photograph of the Iowa's forward turret (Richmond, California, January 2012; the marks land within a pixel), which gives the
breadth of the face, its slope, how far the sides lean in and where the guns' mouths stand; lengths off the Bureau of Ordnance's catalogue sheet and plan. The outside only."""
from bigturret import *
from traced import flat, slackrope
class House3:
    """foot, head: the starboard corners (x, y) at the floor and the roof, from the face aft; back: how far the middle of the back stands out; z0, z1: floor and roof; zr, yu: the overhang's floor aft and where it starts to rise."""
    def __init__(s, foot, head, back, z0, z1, zr, yu, lip=.27, drop=0.0, yb=None, za=None): s.za = za; s.drop = drop; s.yb = yb; s.foot, s.head, s.b, s.z0, s.z1, s.zr, s.yu, s.lip = foot, head, back, z0, z1, zr, yu, lip; a, b = V((0, foot[0][1], z0+lip)), V((0, head[0][1], z1-drop)); s.o = a; s.U = (b-a).normalized(); s.NF = V((0, s.U.z, -s.U.y)); s.S = (b-a).length
    def half(s, y, z):
        """Half the breadth at y and height z."""
        def at(L):
            for (xa, ya), (xb, yb) in zip(L, L[1:]):
                if y >= yb or (xb, yb) == L[-1]: return lerp(xa, xb, (ya-y)/(ya-yb))
        return lerp(at(s.foot), at(s.head), (z-s.z0)/(s.z1-s.z0))
    def rz(s, y):
        if s.za is not None: e = s.head[2][1]; return s.z1 if y >= s.yb else lerp(s.za, s.z1, max(0, (y-e)/(s.yb-e)))
        yk = s.head[1][1] if s.yb is None else s.yb; return s.z1-s.drop*max(0, min(1, (y-yk)/(s.head[0][1]-yk)))
    def side(s, q, y, z): return V((q*s.half(y, z), y, z))
    def sn(s, q, y, z=None):
        z = z or (s.z0+s.z1)/2; fw = y > s.foot[1][1]; y_ = y if abs(y-s.foot[1][1]) > .06 else s.foot[1][1]+(.06 if fw else -.06); n = (s.side(q, y_+.03, z)-s.side(q, y_-.03, z)).cross(s.side(q, y_, z+.2)-s.side(q, y_, z-.2)).normalized(); return n if n.x*q > 0 else -n
    def F(s, q, y, z): n = s.sn(q, y, z); return F_(s.side(q, y, z), n, Z-n*n.z)
    def low(s, y): return s.z0+max(0, (s.yu-y)/(s.yu-s.foot[2][1]))*(s.zr-s.z0)
    def face(s, x, u): return V((x, s.o.y, s.o.z))+V((0, s.U.y, s.U.z))*u
    def rear(s, x, z): u = abs(x)/s.half(s.foot[2][1], z); return V((x, s.foot[2][1]-s.b*(1-u), z))
    def rn(s, x): return V(((1 if x > 0 else -1)*s.b, -s.foot[2][1]*0-s.half(s.foot[2][1], s.z1), 0)).normalized() if abs(x) > .05 else V((0, -1, 0))
    def solid(s, h, ports, hi):
        f, k, a = s.foot; yu = s.yu; R = [V((f[0], f[1], s.z0)), V((k[0], k[1], s.z0)), s.side(1, yu, s.z0), V((s.half(a[1], s.zr), a[1], s.zr))]; T = [V((x, y, s.rz(y))) for x, y in s.head]; m = lambda P: [V((-p.x, p.y, p.z)) for p in P]; c0, c1 = V((0, a[1]-s.b, s.zr)), V((0, s.head[2][1]-s.b, s.rz(s.head[2][1])))
        N = [V((s.half(f[1], s.o.z), f[1], s.o.z))]; VS = R+m(R)+T+m(T)+[c0, c1]+N+m(N); FS = [(16, 17, 11, 8), (0, 4, 17, 16), (1, 0, 16, 8, 9), (2, 1, 9), (3, 2, 9, 10), (4, 5, 12, 11, 17), (5, 6, 12), (6, 7, 13, 12), (3, 10, 15, 14), (14, 15, 13, 7), (8, 11, 12, 13, 15, 10, 9), (0, 1, 2, 6, 5, 4), (2, 3, 14, 7, 6)]
        if s.yb is not None and s.yb < k[1]-.05: a, b = s.head[1], s.head[2]; x = lerp(a[0], b[0], (a[1]-s.yb)/(a[1]-b[1])); VS += [V((x, s.yb, s.z1)), V((-x, s.yb, s.z1))]; FS[4] = (3, 2, 9, 18, 10); FS[7] = (6, 7, 13, 19, 12); FS[10:11] = [(8, 11, 12, 19, 18, 9), (18, 19, 13, 15, 10)]
        M = [Matrix(((1, 0, 0, x), (0, s.U.y, s.NF.y, s.o.y), (0, s.U.z, s.NF.z, s.o.z), (0, 0, 0, 1))) for x in ports[0]]; house(h, VS, FS, .045, [(0, q, stad(*ports[1], 32 if hi else 14)) for q in M]); return M
def hang(c, M, H, w, h0, h1, o, s1, r1, hi, seed=0, mat='bloomer', sag=.30):
    """The canvas hung round one gun: laced down round a tall oval on the face, drawn forward to a ring on the gun, the slack falling in heavy folds under it."""
    rnd = random.Random(seed*3+2); ph = [rnd.uniform(0, 6) for _ in range(6)]; k, m = (76, 26) if hi else (18, 6); O = stad(w, h0, h1, k); cm = (h0+h1)/2; vs = []; top = h1+w; bot = h0-w; yc = o.y+s1
    for j in range(m+1):
        t = j/m; u = 1-t
        for x, y in O:
            a = math.atan2(y-cm, x); p = M @ V((x, y, .01)); e = V((o.x+r1*math.cos(a), yc, o.z+r1*math.sin(a))); up = max(0, math.sin(a)); q = p+H.NF*(.42+.10*up); r = p*u**3+q*3*u*u*t+(e-Y*.50+V((math.cos(a), 0, math.sin(a)))*.16)*3*u*t*t+e*t**3
            b = math.sin(pi*t)**.8; lo = max(0, -math.sin(a)); r.z -= sag*lo**1.5*b*(1+.35*math.sin(3.2*a+ph[0]))*(1-.35*t); f = .042*math.sin(5*a+ph[1]+3*t)+.030*math.sin(9*a+ph[2]-4*t)+.050*(abs(math.sin(3.5*a+ph[3]+2.4*t))-.62)+.020*math.sin(17*a+ph[4]+3*t); vs.append(r+V((math.cos(a), .2, math.sin(a)))*f*min(1, 2.2*b))
    for i in range(k): a = 2*pi*i/k; vs.append(V((o.x+.03*math.cos(a), yc-.15, o.z+.03*math.sin(a))))
    c.add(vs, [(j*k+i, j*k+(i+1) % k, j*k+k+(i+1) % k, j*k+k+i) for j in range(m+1) for i in range(k)], mat); L = [M @ V((x*1.02, cm+(y-cm)*1.02, .012)) for x, y in O]; c.tube(L, .024, 6 if hi else 3, 'dark', closed=True); hi and [hexb(c, M @ V((x*1.07, cm+(y-cm)*1.05, 0)), H.NF, .018, .022, False) for x, y in resample_(O, .21)]
def pillow(c, M, w, h0, h1, out, hi, seed=0, mat='bloomer', sag=.16, lift=.24, cr=1.0, st=None):
    """The canvas as the colour photograph of the North Carolina shows it: a fat oval bolster laced down round its edge, tight and smooth, with long wrinkles lying across it and gathering toward its foot."""
    st = st or stad; rnd = random.Random(seed*5+9); ph = [rnd.uniform(0, 6) for _ in range(6)]; k, T = (72, (0, .015, .05, .11, .20, .32, .46, .60, .74, .87, 1)) if hi else (18, (0, .08, .3, .65, 1)); O = st(w, h0, h1, k); cm = (h0+h1)/2; R = (h1-h0)/2+w; vs = []
    for t in T:
        s = 1-t; rise = out*(1-s**2.6)**.5 if t else 0; bul = 1+.17*math.sin(pi*min(1, 1.15*rise/out))*(1 if t < .5 else s)
        for x, y in O:
            q = y-cm; v = q/R*s; lo = max(0, -v-.15); e = min(1, rise/out*1.6); f = (.022*math.sin(34*q*s+1.6*math.sin(2.2*x+ph[0])+ph[1])*(.35+1.6*lo)+.016*math.sin(19*q*s+2*x+ph[2])+.018*math.sin(5*x+ph[3]+4*q)+.030*(cr-1)*(abs(math.sin(4*math.atan2(q, x)+ph[4]+3*t))-.6))*e*cr
            vs.append(M @ V((x*s*bul, cm+q*s*bul+(lift*max(0, v)**1.5-sag*.5*lo)*e, rise+f-sag*.6*v*e)))
    m = len(T); c.add(vs[:(m-1)*k]+[M @ V((0, cm, out))], [(j*k+i, j*k+(i+1) % k, j*k+k+(i+1) % k, j*k+k+i) for j in range(m-2) for i in range(k)]+[((m-2)*k+i, (m-2)*k+(i+1) % k, (m-1)*k) for i in range(k)]+[tuple(range(k))[::-1]], mat)
    L = [M @ V((x*1.03, cm+(y-cm)*1.02, .012)) for x, y in O]; c.tube(L, .022, 6 if hi else 3, 'dark', closed=True); n = M.to_3x3() @ Z; hi and [hexb(c, M @ V((x*1.07, cm+(y-cm)*1.05, 0)), n, .018, .022, False) for x, y in resample_(O, .21)]
def resample_(O, d): return [(p.x, p.y) for p in resample([V((x, y, 0)) for x, y in O], d, closed=True)]
def neck(g, o, s0, r0, s1, r1, hi, seed=0, mat='bloomer'):
    """The fore end of the canvas, on the gun: gathered folds under a lashing."""
    rnd = random.Random(seed*11+4); ph = [rnd.uniform(0, 6) for _ in range(4)]; k, m = (56, 14) if hi else (14, 4); vs = []
    for j in range(m+1):
        t = j/m; b = math.sin(pi*min(1, .08+t*.95)); r = lerp(r0, r1, t)+.05*b
        for i in range(k): a = 2*pi*i/k; f = (.030*math.sin(7*a+ph[0]+3*t)+.022*math.sin(13*a+ph[1]-4*t)+.030*(abs(math.sin(4.5*a+ph[2]+2*t))-.6))*b; vs.append(o+V(((r+f)*math.cos(a), lerp(s0, s1, t), (r+f)*math.sin(a)-.06*b*max(0, -math.sin(a)))))
    g.add(vs, [(j*k+i, j*k+(i+1) % k, j*k+k+(i+1) % k, j*k+k+i) for j in range(m) for i in range(k)]+[tuple(range(k))[::-1], tuple(m*k+i for i in range(k))], mat); hi and [g.lathe([(r1-.03, s-.02), (r1+.026, s-.015), (r1+.026, s+.015), (r1-.03, s+.02)], o, Y, 44, 'dark') for s in (s1-.09, s1-.03)]
def build3(SPEC, H, T0, GX, PROF, port, oval, out, hoops, collar_, L, ladders, sights, rf, ring_=5.62, mats=('bloomer',)*3, roof=None, steps_=False, neck_=None, cr=1.0, bore=.2032, bare=False, ropes=True, kx=1.0):
    """A whole three-gun turret of the fast battleships' pattern. port, oval: (half width, low, high) of the gun port and of its canvas, up the face; collar_: (along, radius) of the canvas's ring on the gun; sights: (y, height over the
    floor, size); rf: (aft, fore, head, foot, reach) of the rangefinder's boxes."""
    hi = not U.LOD; F0, H1 = H.z0, H.z1; base = Part('Base_Static'); h = Part('Housing_Static'); c = Part('BlastBag'); g = Part('Elev_Group', T0); bars = []; M = H.solid(h, (GX, port), hi); up = H.S; side, sn, half = H.side, H.sn, H.half; yk = H.foot[1][1]; ya = H.foot[2][1]; hh = H1-F0
    ring(base, ring_); plan = [H.foot[0], H.foot[1], H.foot[2], (-H.foot[2][0], ya), (-H.foot[1][0], yk), (-H.foot[0][0], H.foot[0][1])]; apron(h, plan, ring_+.68, F0+.05); joints = (-3.1, H.yu+.25)
    for q in (-1, 1):
        d = V((q*(H.foot[1][0]-H.foot[0][0]), yk-H.foot[0][1], 0)).normalized()*.44; seam(h, side(q, H.foot[0][1]+d.y, F0+.05), side(q, H.head[0][1]+d.y, H.rz(H.head[0][1])-.05), sn(q, 3))
        for y in joints: seam(h, side(q, y, F0+.04), side(q, y, H1-.05), sn(q, y))
        if hi:
            for y in (H.head[0][1]-.5, .32, yk-.32, joints[0]+.25, joints[0]-.25, joints[1]+.25, ya+.25):
                for z in [F0+.24+.44*i for i in range(6)]: F0+.2 < z < H.rz(y)-.15 and z > H.low(y)+.12 and h.rivet(side(q, y, z), sn(q, y, z), .030)
        jackstay(h, [side(q, y, F0+.12) for y in (H.foot[0][1]-.45, .05)], sn(q, 3)); jackstay(h, [side(q, y, F0+.12) for y in (-.25, H.yu+.3)], sn(q, -3))
        for y, z, k in sights: sight(h, H.F(q, y, F0+z), .78*k, .66*k, .50*k, q)
        y0, y1, zt, zb, reach = rf; rangebox(h, q, half((y0+y1)/2, H1-.7), y0, y1, H1-zt, H1-zb, reach, lambda y: half(y, H1-.8))
        y = -3.95; n = sn(q, y); (steps if steps_ else ladder)(h, side(q, y, F0+.25), side(q, y, H1-.10), n, **({} if steps_ else dict(top=V((-q, 0, 0)))))
        if hi: [grab(h, H.F(q, y, z), .30, .075, .012) for y, z in ((joints[1]+.9, F0+1.1), (joints[1]+.9, F0+2.2), (-2.2, F0+1.1), (-2.2, F0+2.2), (2.6, F0+1.0), (.35, F0+1.0))]
        if ropes: slackrope(h, [V((q*(half(y, H1)-.14), y, H.rz(y))) for y in (1.9, .1, -1.8, -3.5)], .86, (.84, .45)); slackrope(h, [V((q*(half(y, H1)-.14), y, H1)) for y in (-4.4, y1-.1)], .86, (.84, .45))
    b = H.foot[0][0]; h.box((2*b-.2, .20, .055), F_(V((0, H.foot[0][1]-.06, F0-.010)), -Z, Y), c=.01 if hi else 0); hi and [h.rivet(V((x, H.foot[0][1], F0+.14)), Y, .026) for x in [lerp(-b+.25, b-.25, i/30) for i in range(31)]]
    for x in ladders: ladder(h, H.face(x, .05), H.face(x, up-.06), H.NF, w=.34, mat='paint', top=-Y)
    sc, rc = collar_
    for i, x in enumerate(GX):
        o = T0+X*x; pillow(c, M[i], *oval, out, hi, seed=i, mat=mats[i % len(mats)], cr=cr); n0 = neck_ or (sc-1.55, rc+.06); neck(g, o, n0[0], n0[1], sc-.03, rc+.02, hi, seed=i, mat=mats[i % len(mats)]); collar(g, o, sc, rc); bars.append(gun('Barrel_Recoil_'+{2: 'LR', 3: 'LCR', 4: 'ABCD'}[len(GX)][i], o, PROF, bore, hoops=hoops))
    if not bare:
        for y in (1.35, -1.75, -4.85): x = half(y, H1); seam(h, V((-x+.07, y, H.rz(y))), V((x-.07, y, H.rz(y))), Z); hi and [h.rivet((a, y+e, H.rz(y+e)), Z, .026) for e in (-.18, .18) for a in [lerp(-x+.25, x-.25, k/26) for k in range(27)]]
        for x, y0, y1 in ((-2.05*kx, -1.75, ya), (2.05*kx, -1.75, ya), (0, H.head[0][1]-.05, 1.35)): seam(h, V((x, y0, H.rz(y0))), V((x, y1, H.rz(y1))), Z)
        for x, y in ((3.2, -3.3), (-3.2, -3.3), (0, -6.3)): hatch(h, (x*kx, y, H1), .92, .92)
        for x, y in ((0, H.head[0][1]-.8), (-3.8, .55), (3.8, .55), (-2.3, ya+1.3), (2.3, ya+1.3)): periscope(h, (x*kx, y, H.rz(y)))
        for x, y in ((-3.8, -5.7), (3.8, -5.7)): cowl(h, (x*kx, y, H1), .24, .32)
    for q in (-1, 1): eye(h, (q*H.head[0][0]*.83, H.head[0][1]-1.2, H.rz(H.head[0][1]-1.2)), Z, Y); eye(h, (q*(H.head[2][0]-.7), ya+.45, H1), Z, Y); eye(h, (q*1.55*kx, -.2, H1), Z, X); hoopr(h, [V((x, H.head[0][1]-.16, H.rz(H.head[0][1]-.16))) for x in (q*(b*.47), q*(b*.88))], .24)
    ladder(h, H.rear(0, H.zr+.15)+Y*.01, H.rear(0, H1-.12)+Y*.01, -Y, top=Y)
    for q in (-1, 1):
        n = H.rn(q*2.6); F = F_(H.rear(q*2.6*kx, F0+.54*hh), n, Z); h.box((1.15, .80, .11), F, c=.02 if hi else 0); [h.box((1.0, .035, .05), F @ Matrix.Translation(V((0, -.30+.12*k, .108))), 'dark') for k in range(6)]; seam(h, H.rear(q*1.15*kx, H.zr+.05), H.rear(q*1.15*kx, H1-.05), n)
        hi and [h.rivet(H.rear(q*x, z), n, .030) for x in (.55, 1.7*kx, 3.65*kx, H.foot[2][0]-.5) for z in [H.zr+.25+.42*i for i in range(6)] if z < H1-.1]
    roof and roof(h, H, hi)
    return dict(apart=1, fold=1, parts=[base, h, c, g]+bars, spec=SPEC, trunnion=T0, muzzles=[T0+V((x, L, 0)) for x in GX], soot=(L-1.4, L-.05))
