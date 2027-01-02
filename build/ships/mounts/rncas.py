"""The Royal Navy's 6-inch guns in their casemates: the rolled shield that turned with the gun, off the photograph of one of the Warspite's landed on a quay after Jutland, its oval port with the bolted frame and the tall sighting slots; the mounting within off the one that stands aboard the monitor M33 at Portsmouth; the guns off one at Woolwich and one being hoisted aboard. The outside only: cradle, breech and cylinders are plain solids."""
from sovturret import *
from smallguns import *
def spec(name, cal, L, oa, el, **k):
    return dict(dict(name=name, category='Secondary battery', caliber_mm=cal, bore_length_m=oa, barrel_count=1, trunnion=(0, .30, 1.22), muzzle=L, recoil=.42, elev=el, traverse=(-60, 60),
            view=1.9, centre=(0, 1.0, 1.15), ortho=15, side=(0, 1.3, 1.2), hero=(-4.7, 5.6, 2.5), hero2=(4.7, 5.6, 2.5), rear=(-3.0, -5.0, 2.2), show=8, check_elev=True, clear_r=0, gap=.008, mz=1.6), **k)
def casemate(S, O):
    hi, T0, base, h, c, g = start(S); sg = U.sg; kk = 7 if hi else 3; cb = .012 if hi else 0; YT, ZT = T0.y, T0.z; RS, Z0, Z1 = O.get('R', 1.50), .12, O.get('H', 2.16); N = 84 if hi else 34; ae = O.get('ae', 2.05); t = .038; L = S['muzzle']
    P = lambda a, z, r=RS: V((r*math.sin(a), r*math.cos(a), z)); nn = lambda a: V((math.sin(a), math.cos(a), 0))
    def wall(A, lo, hi_, r=RS, t=t, mat='paint'):
        """A piece of the rolled plate over the angles A, its lower and upper edges given at each."""
        m = len(A); VS = [P(a, e[i], r_) for r_ in (r, r-t) for e in (lo, hi_) for i, a in enumerate(A)]; F = []
        for i in range(m-1): F += [(i, i+1, m+i+1, m+i)[::-1], (2*m+i, 2*m+i+1, 3*m+i+1, 3*m+i), (m+i, m+i+1, 3*m+i+1, 3*m+i)[::-1], (i, i+1, 2*m+i+1, 2*m+i)]
        h.add(VS, F+[(0, m, 3*m, 2*m)[::-1], (m-1, 2*m-1, 4*m-1, 3*m-1)], mat)
    def flat(a0, a1, z0, z1, **k): n = max(1, round(abs(a1-a0)/(2*pi)*N)); A = [lerp(a0, a1, i/n) for i in range(n+1)]; wall(A, [z0]*len(A), [z1]*len(A), **k)
    w, zp0, zp1 = O['port']; ap = math.asin(w/RS); rc = O.get('round', w)                     # the port: its half breadth, foot and head, how round its ends are
    sa, sw, sz0, sz1 = O['slot']; s0, s1 = sa-sw/2/RS, sa+sw/2/RS
    m = 16 if hi else 8; A = [lerp(-ap, ap, i/m) for i in range(m+1)]; dr = lambda a: rc-math.sqrt(max(0, rc*rc-max(0, abs(RS*math.sin(a))-(w-rc))**2)); wall(A, [Z0]*(m+1), [zp0+dr(a) for a in A]); wall(A, [zp1-dr(a) for a in A], [Z1]*(m+1))
    for q in (-1, 1): F_w = lambda a, b, z0, z1: flat(*sorted((q*a, q*b)), z0, z1); F_w(ap, s0, Z0, Z1); F_w(s0, s1, Z0, sz0); F_w(s0, s1, sz1, Z1); F_w(s1, ae, Z0, Z1)
    # edges, the roof (a flat plate on an angle ring), the strips of rivets
    E = [P(lerp(-ae, ae, i/N), Z1) for i in range(N+1)]; h.tube([p+Z*.0 for p in E], .018, kk); h.tube([p-Z*(Z1-Z0) for p in E], .016, kk); rf = [P(lerp(-ae, ae, i/N), Z1+.012, RS-.01) for i in range(N+1)]; h.plate(rf, Z, .025); xe = RS*math.sin(pi-ae) if ae > pi/2 else RS; h.bar([rf[0], rf[-1]], -Y, .05, .03)
    hi and [h.rivets([P(a, z) for a in [lerp(-ae+.05, ae-.05, i/70) for i in range(71)]], lambda p: V((p.x, p.y, 0)).normalized(), .17, .012) for z in (Z0+.06, Z1-.07)]; hi and h.rivets([P(a, Z1+.012, RS-.07) for a in [lerp(-ae+.05, ae-.05, i/60) for i in range(61)]], Z, .20, .011)
    for a in O['strips']:
        for q in (-1, 1): h.bar([P(q*a, Z0+.02), P(q*a, Z1-.02)], nn(q*a), .15, .014); hi and [h.rivets([P(q*a+e/RS, Z0+.05, RS+.014), P(q*a+e/RS, Z1-.05, RS+.014)], nn(q*a), .105, .011) for e in (-.048, .048)]
    # the port's frame: a heavy bolted ring standing off the plate
    k = 10 if hi else 5; o_ = lambda g_: [(s*(w-rc)+ (rc+g_)*math.cos(u), (zp1-rc if v > 0 else zp0+rc)+(rc+g_)*math.sin(u)) for s, v, u0 in ((1, 1, 0), (-1, 1, pi/2), (-1, -1, pi), (1, -1, 1.5*pi)) for u in [u0+pi/2*i/k for i in range(k+1)]]
    on = lambda x, z, r: V((x, math.sqrt(r*r-x*x), z)); q0, q1, n_ = o_(.0), o_(.085), 4*(k+1); VS = [on(x, z, r) for lp, r in ((q0, RS-.06), (q0, RS+.035), (q1, RS+.035), (q1, RS-.005)) for x, z in lp]; h.add(VS, [(a*n_+i, a*n_+(i+1) % n_, (a+1)*n_+(i+1) % n_, (a+1)*n_+i)[::-1] for a in range(3) for i in range(n_)]); mid = [on(x, z, RS+.035) for x, z in o_(.045)]
    hi and [hexb(h, p, nn(math.asin(p.x/RS)), .014, .012, False) for p in resample(mid+[mid[0]], .16)[:-1]]
    for q in (-1, 1):
        R_ = [P(q*a, z, RS+.002) for a, z in ((s0, sz0), (s1, sz0), (s1, sz1), (s0, sz1))]; h.tube(R_, .010, kk, closed=True); d = nn(q*(sa)); F = F_(P(q*(s1+.03), (sz0+sz1)/2, RS+.01), nn(q*(s1+.03)), Z)
        if O.get('shutters'): h.box((.022, sz1-sz0+.02, sw*.9), F, c=.004 if hi else 0); hi and [h.lathe([(0, -.04), (.014, -.04), (.014, .04), (0, .04)], P(q*(s1+.01), z, RS+.014), Z, 8) for z in (sz0+.06, sz1-.06)]
        if O.get('hood'): h.box((sw+.10, .03, .20), F_(P(q*sa, sz1+.05, RS-.005), d, Z), c=cb)
        u = [P(q*a, z, RS+.10) for a, z in ((O['rail'], .95), (O['rail'], 1.62))]; h.tube([P(q*O['rail'], .95), u[0], u[1], P(q*O['rail'], 1.62)], .014, kk, 'rail')
        h.lathe([(0, 0), (.055, 0), (.055, .016), (.03, .03), (0, .03)], P(q*.30, Z1-.13, RS-.002), nn(q*.30), sg(18))
    pd = O.get('ped', .62)
    # inside, past the open back: the pedestal's flange, its barrel and yoke, brackets that carry the shield, the layer's gear and seats
    base.lathe([(.28, 0), (.66, 0), (.66, .05), (.60, .065), (.50, .07), (.50, .10), (.28, .10)], (0, 0, 0), Z, sg(56)); hi and bolts(base, (0, 0, .055), Z, .60, 20, .020, .018)
    h.lathe([(.0, .105), (.49, .105), (.49, .15), (.40, .19), (.35, .32), (.34, pd-.06), (.40, pd), (0, pd)], (0, 0, 0), Z, sg(48)); [h.bar([nn(a)*.42+Z*.22, nn(a)*(RS-.03)+Z*.20], Z, .12, .07) for a in (0, .9, -.9, 1.9, -1.9)]
    for q in (-1, 1):
        x = q*.47; h.plate([V((x, a, b)) for a, b in ((-.30, pd-.12), (.40, pd-.12), (YT+.20, ZT-.06), (YT+.13, ZT+.12), (YT-.13, ZT+.12), (YT-.20, ZT-.06))], X*q, .09); h.lathe([(0, 0), (.15, 0), (.15, .04), (.09, .06), (0, .06)], V((q*.52, YT, ZT)), X*q, sg(26)); hi and bolts(h, V((q*.56, YT, ZT)), X*q, .125, 8, .012, .011)
        case(h, (min(q*.53, q*.76), .30, .72), (max(q*.53, q*.76), .62, 1.04), c=.02, bolted=X*q); wheel(h, V((q*.86, .44, .92)), X*q, .19, 4, w=.016); h.lathe([(0, 0), (.03, 0), (.03, .14), (0, .14)], V((q*.73, .44, .92)), X*q, sg(12)); pad(h, V((q*.78, -.34, .78)), post=.52, a=.18, rest=.24); h.bar([V((q*.48, -.20, .32)), V((q*.78, -.34, .27))], Z, .09, .04)
        scope(h, V((q*.64, .55, ZT+.30)), l=.60, r=.036); h.bar([V((q*.50, .28, ZT+.06)), V((q*.64, .50, ZT+.22))], Y, .07, .03)
    # what lifts: the cradle's sleeve, two long cylinders over it, the curved guard that shuts the port behind, the breech
    g.lathe([(0, -.37), (.11, -.37), (.11, .37), (0, .37)], T0, X, sg(22)); rj = O['cradle']; g.lathe([(.10, -.78), (rj, -.78), (rj+.02, -.76), (rj+.02, -.68), (rj, -.66), (rj, .70), (rj+.02, .72), (rj+.02, .80), (rj-.02, .82), (.10, .82)], T0, Y, sg(40))
    for e in (-1, 1): yb = -1.0; g.lathe([(0, yb), (.085, yb), (.10, yb+.02), (.10, .62), (.085, .64), (0, .64)], T0+V((e*.12, 0, rj+.10)), Y, sg(24)); g.lathe([(0, 0), (.045, 0), (.045, .03), (.02, .05), (0, .05)], T0+V((e*.12, yb, rj+.10)), -Y, sg(14), 'brass')
    [g.box((.44, .06, .16), Matrix.Translation(T0+V((0, y, rj-.04))), c=cb) for y in (-.70, .10, .56)]; hi and g.box((.10, .012, .07), F_(T0+V((rj+.004, -.48, .05)), X, Z), 'brass')
    rg = RS-.12-YT; ww = w-.03; gz0, gz1 = O['guard']; A = [math.radians(lerp(gz0, gz1, i/(16 if hi else 7))) for i in range(17 if hi else 8)]; m = len(A); g.add([T0+V((e*ww, r*math.cos(a), r*math.sin(a))) for r in (rg, rg-.04) for a in A for e in (-1, 1)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(m-1)]+[(2*m+2*i, 2*m+2*i+2, 2*m+2*i+3, 2*m+2*i+1) for i in range(m-1)]+[(0, 2*m, 2*m+1, 1), (2*m-2, 2*m-1, 4*m-1, 4*m-2)]+[(2*i+e, 2*i+2+e, 2*m+2*i+2+e, 2*m+2*i+e)[::1 if e == 0 else -1] for i in range(m-1) for e in (0, 1)], 'paint'); [g.bar([T0+V((e*.20, .70, 0)), T0+V((e*.20, rg-.03, 0))], X*e, .10, .03) for e in (-1, 1)]
    b = Part('Barrel_Recoil_C', T0); yb = O['breech']; r0 = O['prof'][0][0]; b.lathe([(0, yb), (r0-.01, yb), (r0+.01, yb+.03), (r0+.01, yb+.40), (r0-.005, yb+.44), (r0-.005, .84), (.10, .84)], T0, Y, sg(40)); b.lathe([(0, 0), (.155, 0), (.155, .02), (.10, .05), (.05, .06), (.05, .10), (0, .10)], T0+Y*yb, -Y, sg(28), 'gun'); carve(b, (.06, YT+yb-.16, ZT-.14), (.34, YT+yb+.05, ZT+.14), [], 'brass', c=.03); b.tube([T0+V((-.02, yb-.10, 0)), T0+V((-.16, yb-.14, -.05)), T0+V((-.24, yb-.14, .04))], .018, kk, 'brass')
    pr = O['prof']; b.lathe([(.10, .82)]+pr+[(.0765, L), (.0765, L-.02)], T0, Y, sg(40)); b.lathe([(.0765, L-.02), (.0765, L-.7), (0, L-.7)], T0, Y, sg(20), 'bore'); h.dome = base.dome = 4
    return dict(apart=1, parts=[base, h, g, b], spec=S, trunnion=T0, muzzles=[T0+Y*L], soot=(L-.45, L-.01))
