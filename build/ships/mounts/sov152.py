"""152 mm/57 triple turret, MK-5bis, of the Chapayev and Sverdlov classes, traced off photographs: a Sverdlov's from the beam, the Chapayev's fore turret from above and the Mikhail Kutuzov's from close ahead, as she lies at Novorossiysk. Three cameras and one house fitted together
(trace/so152.py): the tall face laid back with a narrow facet at either corner, the flanks that bow out past the ring and draw in aft, the roof that climbs a little aft, the broad oval drum of the rangefinder athwart her, the dome on the roof, the white canvas hung over each gun. The guns' length over all, lift and recoil are published figures, their pitch is the class's; where the trunnions stand comes off the photographs. The outside only."""
import random
from itturret import *
from sovturret import ladderface, hood2, rearwall, lamp
GX = (-1.45, 0, 1.45); L = 6.15
SPEC = dict(name='152 mm/57 triple turret, MK-5bis (Chapayev, Sverdlov classes)', category='Main battery', caliber_mm=152, bore_length_m=8.94, barrel_count=3, spacing=1.45, trunnion=(0, 1.21, 1.37), muzzle=L, recoil=.55, elev=(-5, 45), traverse=(-150, 150),
            view=2.2, centre=(-.2, 1.1, 1.5), ortho=19, side=(0, .6, 1.1), hero=(-6.0, 7.2, 3.1), hero2=(5.8, 7.0, 3.5), rear=(-5.2, -7.0, 3.8), show=10, check_elev=True, clear_r=0, gap=.008, mz=2.0)
Z0 = .36; zr = lambda y: 2.33+.070*(2.17-y)
def secs():
    S = []
    for y, x, e, d in ((-4.22, 1.72, .24, 0), (-4.10, 1.93, .25, 0), (-3.80, 2.10, .26, 0), (-2.90, 2.33, .28, 0), (-1.90, 2.53, .29, -.02), (-.90, 2.72, .30, -.06), (.05, 2.80, .29, -.14), (.80, 2.77, .24, -.28), (1.55, 2.63, .12, -.55), (2.06, 2.47, .04, -.84)): S.append((y-d, Z0, x+e, 1.1, x, zr(y), d))
    return S
t0 = (1.1-Z0)/(2.33-Z0); A = Raked(secs(), (3.05, Z0, 2.29), (lerp(2.29, 2.26, t0), 1.1), (2.17, 2.33, 2.26), GX, .40, .74, 1.08, kn=1.0); A.mid = 3
def more(h, A, hi):
    k = U.sg(40); kk = 7 if hi else 3
    for q in (-1, 1):                                                          # the rangefinder's drum: a broad oval trunk athwart her, its capped end, the window looking ahead
        y, z, a, b = -3.19, 2.17, .72, .335; ov = lambda x, f=1.0: [V((q*x, y+(a-b+b*f)*max(-1, min(1, 1.25*math.cos(t))) if abs(math.cos(t)) > .999 else y+(a-b)*(1 if math.cos(t) > 0 else -1)+b*f*math.cos(t), z+b*f*math.sin(t))) for t in [2*pi*(i+.5)/k for i in range(k)]]
        loft(h, [ov(1.6), ov(3.58)]); loft(h, [ov(3.56, .9), ov(3.57, 1.09), ov(3.83, 1.09), ov(3.89, .98)]); h.tube([p+X*q*.006 for p in ov(3.89, .72)], .012, 5 if hi else 3, closed=True); hi and [hexb(h, p, X*q, .016, .014, False) for p in resample(ov(3.89, .86), .24, closed=True)]
        F = F_(V((q*3.16, y+a-.04, z)), Y, Z); h.box((.46, .44, .10), F, c=.03 if hi else 0); h.box((.32, .28, .012), F @ Matrix.Translation(V((0, 0, .098))), 'glass', c=0); h.box((.56, .035, .20), F @ Matrix.Translation(V((0, .25, .02))), c=.006 if hi else 0);
        studs(h, [A.at(q, y_, 1.93)[0] for y_ in [lerp(-3.9, 1.6, i/24) for i in range(25)]], lambda p: A.at(q, p.y, 1.93)[1], .24, .018); studs(h, [A.at(q, y_, .05)[0] for y_ in [lerp(-3.9, 1.9, i/24) for i in range(25)]], lambda p: A.at(q, p.y, .05)[1], .24, .018)
        for y_ in (-2.4, -.1): (p, n), (r_, _) = A.at(q, y_, .03), A.at(q, y_, .99); seam(h, p, r_, n, .010); (p, n), (r_, _) = A.at(q, y_, 1.01), A.at(q, y_, 1.98); seam(h, p, r_, n, .010)
        for y_, v in ((1.35, 1.62), (1.05, 1.62), (-1.6, 1.62)): p, n = A.at(q, y_, v); h.tube([p-Y*.10, p-Y*.10+n*.07, p+Y*.10+n*.07, p+Y*.10], .012, kk, 'rail')
    o = A.top(-1.75, .46); h.lathe([(.47, -.10), (.47, .36), (.455, .50), (.40, .63), (.30, .73), (.16, .79), (0, .81)], o, Z, U.sg(44)); h.lathe([(.53, -.10), (.53, .03), (.47, .04)], o, Z, U.sg(44)); hi and bolts(h, o+Z*.03, Z, .50, 20, .012, .010); F = F_(o+Y*.44+Z*.34, Y, Z); h.box((.44, .30, .07), F, c=.03 if hi else 0); h.box((.34, .20, .012), F @ Matrix.Translation(V((0, 0, .068))), 'glass', c=0)
    p = A.top(-1.60, -.72); h.box((.62, 1.06, .10), F_(p, Z, Y), c=.02 if hi else 0)                                                    # the low railed platform abaft the dome
    for z_ in (.20, .36): h.tube([p+V((a, b, z_)) for a, b in ((-.30, -.52), (.30, -.52), (.30, .52), (-.30, .52))], .014, kk, 'rail', closed=True)
    [h.tube([p+V((a, b, .05)), p+V((a, b, .36))], .014, kk, 'rail') for a in (-.30, .30) for b in (-.52, 0, .52)]
    hood2(h, A.top(1.98, 1.58), Y, .24, .30); [hatch(h, A.top(x, y), .74, .74, A.rn(y)) for x, y in ((1.35, -.9), (-.3, -2.3))]; cowl(h, A.top(.35, -.9), .15, .2); cowl(h, A.top(1.2, -2.5), .13, .18)
    ladderface(h, A, 2.00, .46, 2.22, w=.26); ladderface(h, A, -.74, .46, 2.22, w=.24)
    for x in GX:                                                               # the clips that hold a raised canvas, two under each gun
        for e in (-.27, .27): F = F_(A.face(x+e, .56), A.nf, Z); h.box((.08, .30, .035), F, c=.008 if hi else 0); hi and [h.tube([F @ V((a*.045, -.13, .03)), F @ V((a*.045, .0, .085)), F @ V((a*.045, .13, .03))], .010, 5, 'rail') for a in (-1, 1)]
    for q in (-1, 1): p = A.face(q*2.22, .44); h.tube([p, p+A.nf*.09, p+A.nf*.09+Z*.10], .018, kk, 'rail')
    F = F_(V((0, -4.20, 1.42)), -Y, Z); h.box((2.10, 1.15, .62), F, c=.05 if hi else 0); h.box((.64, 1.0, .03), F @ Matrix.Translation(V((-.55, 0, .62))), c=.02 if hi else 0); grab(h, F @ Matrix.Translation(V((-.34, 0, .65))) @ Matrix.Rotation(pi/2, 4, 'Z'), .24, .06, .012); [h.box((.62, .035, .03), F @ Matrix.Translation(V((.50, -.24+.12*i, .62))), 'slat') for i in range(5)]   # the box on her back
def hung(c, g, x, hi, w=.46, z0=.69, z1=2.33, s1=1.72, r1=.30, seed=0):
    """The white canvas over a gun's slot: pinned along the roof's edge, it hangs down the face in deep curved folds and is gathered to the gun."""
    T0 = V(SPEC['trunnion'])+X*x; k, n = (120, 44) if hi else (24, 7); rnd = random.Random(seed*7+3); ph = [rnd.uniform(0, 6) for _ in range(6)]; vs = []; zc = T0.z+.10
    for j in range(n+1):
        t = j/n
        for i in range(k):
            a = 2*pi*i/k; ca, sa = math.cos(a), math.sin(a); m = min(w/max(1e-6, abs(ca)), ((z1-zc) if sa > 0 else (zc-z0))/max(1e-6, abs(sa))); u, z = m*ca, zc+m*sa; E = A.face(x+u, z)+A.nf*(.022+.012*math.sin(u*31+ph[0])*(1 if hi else 0)); R = T0+V((r1*ca, s1, r1*sa)); dn = max(0, -sa+.25)/1.25; e = t**1.25
            p = E.lerp(R, e); b = math.sin(pi*t); p += A.nf*(.10*dn+.03)*b-Z*.07*dn*b
            uu, dz = p.x-x, p.z-(zc+.42); d_ = math.hypot(uu*1.55, min(0, dz)); rg = (abs(math.sin(pi*d_/.150+ph[1]+.35*math.sin(3*uu+ph[2])))-.64)
            f = .085*rg*dn**.5+.012*math.sin(7*a+ph[4]+3*t)*(1-dn*.6)+(.022*math.sin(40*u+ph[5]) if abs(ca) > .75 else 0); p += A.nf*f*b**.6*(1 if hi else .5); vs.append(p)
    c.add(vs, [(j*k+i, j*k+(i+1) % k, j*k+k+(i+1) % k, j*k+k+i) for j in range(n) for i in range(k)], 'cover')
    c.add(vs[-k:]+[T0+V((.004*math.cos(2*pi*i/k), s1+.02, .004*math.sin(2*pi*i/k))) for i in range(k)], [(i, (i+1) % k, k+(i+1) % k, k+i) for i in range(k)], 'cover'); h_ = A.top(x, A.topp[0]); P = [h_+V((u, .03, .015)) for u in (-w, w)]; c.bar([P[0], P[1]], Z, .10, .012, 'cover')
    from trshield import sleeve; sleeve(g, T0, 1.50, .29, 2.00, .222, hi, seed=seed, mat='cover')
    vs = []; m_, q_ = (16, 8) if hi else (5, 3)                                # its after part, lying over the slot on the roof
    for j in range(q_+1):
        for i in range(m_+1): u = -1+2*i/m_; v = j/q_; y = lerp(2.20, 1.02, v); b = (1-abs(u)**5)*(1 if j < q_ else 0); vs.append(A.top(x+u*(w+.02), y)+Z*(.014+.045*b+(.012*math.sin(u*9+y*7+seed)*b if hi else 0)))
    M_ = m_+1; c.add(vs, [(j*M_+i, j*M_+i+1, j*M_+M_+i+1, j*M_+M_+i) for j in range(q_) for i in range(m_)], 'cover'); c.add([p-Z*.010 for p in vs], [(j*M_+M_+i, j*M_+M_+i+1, j*M_+i+1, j*M_+i) for j in range(q_) for i in range(m_)], 'cover')
def build():
    r = [(.196, .30), (.208, .38), (.208, 1.90), (.198, 1.93), (.190, 2.95), (.174, 2.98), (.160, 4.20), (.148, 4.23), (.126, 5.5), (.118, L-.24), (.116, L-.16), (.128, L-.13), (.128, L-.03), (.122, L)]
    W_ = german(SPEC, A, GX, r, .076, ((1.91, .203, .022, .004), (2.96, .182, .020, .004), (4.21, .154, .018, .004)),
        dict(ring=(2.95, .34), lip=.9, cuff=(.86, 1.50, .232), drum=(.90, -80, 62), curtain='cover', band=.05, bandw=.10, pitch=.24, knee=False, boxes=(), peris=(), rf=None, ladder=-1.35, lockers=(), jacks=(), skirt=None, joints=[], hatches=(), vents=(), eyes=((2.3, .9), (1.7, -3.7)), seams=(-1.9, .6), ribs=(), cross=(), roofrail=(), domes=(), more=more))
    part = lambda n: next(p for p in W_['parts'] if p.name == n); c, g = part('BlastBag'), part('Elev_Group')
    for i, x in enumerate(GX): hung(c, g, x, not U.LOD, seed=i+2)
    return W_
