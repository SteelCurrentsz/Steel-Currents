"""The Imperial Navy's 14 cm/50 3rd Year Type on its pivot mounting, off the two photographs of the Mutsu's that stands in the museum at Kure: a ribbed cone for a pedestal, the pivot on it, the gun in its sleeve with two long cylinders over it and its big square-cornered breech, the toothed arc beside; and the shields that went round it: the cut drum of the
casemates, and the box of the light cruisers' upper decks. The outside only: cradle, breech and cylinders are plain solids."""
from sovturret import *
from smallguns import *
from rnopen import panel, M_, cyl
def spec(name, L, el, cal=140, oa=7.235, **k):
    return dict(dict(name=name, category='Secondary battery', caliber_mm=cal, bore_length_m=oa, barrel_count=1, trunnion=(0, 0, 1.62), muzzle=L, recoil=.40, elev=el, traverse=(-70, 70),
            view=1.7, centre=(0, .9, 1.25), ortho=14, side=(0, 1.2, 1.2), hero=(-4.7, 5.6, 2.5), hero2=(4.7, 5.6, 2.5), rear=(-3.6, -4.6, 2.3), show=12, check_elev=True, clear_r=0, gap=.006, mz=1.6), **k)
def gun14(S, O):
    hi, T0, base, h, c, g = start(S); sg = U.sg; kk = 7 if hi else 3; cb = .014 if hi else 0; ZT = T0.z; L = S['muzzle']; r0 = O.get('foot', .88); zp = .56
    # the pedestal: a flange, a cone, its ribs, the holed table on top
    base.lathe([(.3, 0), (r0+.05, 0), (r0+.05, .04), (r0-.02, .06), (.55, zp-.08), (.64, zp-.06), (.64, zp-.01), (.60, zp), (.3, zp)], (0, 0, 0), Z, sg(64)); n = 12
    for k in range(n): a = 2*pi*(k+.5)/n; d = V((math.cos(a), math.sin(a), 0)); base.plate([d*.52+Z*(zp-.09), d*(r0-.02)+Z*.055, d*(r0+.03)+Z*.055, d*.625+Z*(zp-.06)], Z.cross(d), .035)
    hi and bolts(base, (0, 0, zp-.01), Z, .55, 24, .017, .012); hi and bolts(base, (0, 0, .045), Z, r0+.015, 36, .014, .012)
    # the pivot, the yoke, the gear below the shield, the layer's and trainer's places
    h.lathe([(0, zp+.01), (.50, zp+.01), (.50, zp+.05), (.30, zp+.09), (.27, zp+.34), (.34, zp+.40), (.34, zp+.46), (0, zp+.46)], (0, 0, 0), Z, sg(44)); yk = O.get('yoke', .42)
    h.box((2*yk+.14, .44, .09), F_(V((0, 0, zp+.44)), Z, Y), c=cb)
    for q in (-1, 1):
        h.plate([V((q*yk, a, b)) for a, b in ((-.25, zp+.46), (.27, zp+.46), (.17, ZT-.04), (.10, ZT+.12), (-.10, ZT+.12), (-.17, ZT-.04))], X*q, .08); h.lathe([(0, 0), (.135, 0), (.135, .04), (.08, .06), (0, .06)], V((q*(yk+.045), 0, ZT)), X*q, sg(26)); hi and bolts(h, V((q*(yk+.085), 0, ZT)), X*q, .11, 8, .011, .010)
        x = q*(yk+.16); case(h, (min(x-q*.10, x+q*.10), -.44, ZT-.62), (max(x-q*.10, x+q*.10), -.16, ZT-.34), c=.02); h.lathe([(0, -.03), (.13, -.03), (.155, 0), (.155, .09), (.10, .15), (0, .15)], V((x, -.46, ZT-.46)), -Y, sg(24), 'brass'); wheel(h, V((x+q*.20, -.42, ZT-.42)), X*q, .17, 4, w=.014); h.lathe([(0, 0), (.028, 0), (.028, .12), (0, .12)], V((x+q*.10, -.42, ZT-.42)), X*q, sg(12)); h.tube([V((x, -.30, ZT-.34)), V((q*(yk+.10), -.05, ZT-.14)), V((q*(yk+.06), .05, ZT-.05))], .030, kk)
        scope(h, V((q*(yk+.26), .30, ZT+.22)), l=.58, r=.036); h.bar([V((q*(yk+.04), .02, ZT+.07)), V((q*(yk+.24), .22, ZT+.14))], Y, .07, .03); pad(h, V((q*(yk+.34), -.62, ZT-.52)), post=.14, a=.17, rest=.24); h.bar([V((q*.30, -.10, zp+.40)), V((q*(yk+.34), -.62, zp+.36))], Z, .09, .05)
        [h.bar([V((q*.20, y, zp+.42)), V((q*(O['R']-.10 if O.get('R') else .9), y*1.3, O.get('z0', zp+.5)+.03))], Y, .05, .09) for y in (.14,)]
    O['shield'](h, S, hi, T0)
    # what lifts: trunnions, the sleeve, the two cylinders on top, the arc, the guard that shuts the port
    rj = O.get('cradle', .29); g.lathe([(0, -yk+.09), (.10, -yk+.09), (.10, yk-.09), (0, yk-.09)], T0, X, sg(22)); g.lathe([(.10, -.92), (rj, -.92), (rj+.02, -.90), (rj+.02, -.82), (rj, -.80), (rj, .48), (rj+.02, .50), (rj+.02, .57), (rj-.02, .60), (.10, .60)], T0, Y, sg(40))
    for e in (-1, 1): cyl(g, T0+V((e*.155, 0, rj+.06)), -1.18, .52, .105, 26); g.lathe([(0, 0), (.06, 0), (.06, .035), (.025, .05), (0, .05)], T0+V((e*.155, -1.18, rj+.06)), -Y, sg(16), 'brass'); cyl(g, T0+V((e*.19, 0, -.20)), -1.02, .30, .070, 20)
    [g.box((.50, .07, .20), Matrix.Translation(T0+V((0, y, rj-.07))), c=cb) for y in (-.70, .30)]; g.box((.20, .30, .08), F_(T0+V((0, -.80, rj+.15)), Z, Y), 'brass', c=cb)
    x = -rj-.05; ks = 16 if hi else 7; A = [lerp(pi-.62, pi+.95, i/ks) for i in range(ks+1)]; R1, R2 = .88, .74; M = lambda r, a: T0+V((x, r*math.cos(a), r*math.sin(a))); g.plate([M(R1, a) for a in A]+[M(R2, a) for a in A[::-1]], X, .06); hi and [g.box((.06, .030, .026), F_(M(R1-.004, a)-X*.03, V((0, math.cos(a), math.sin(a))), X)) for a in [lerp(A[0]+.02, A[-1]-.02, i/24) for i in range(25)]]; g.bar([T0+V((x+.03, -.32, .02)), T0+V((x, -.76, .02))], X, .16, .05)
    if O.get('guard'):
        ww, rg, a0, a1 = O['guard']; A = [math.radians(lerp(a0, a1, i/(14 if hi else 6))) for i in range(15 if hi else 7)]; m = len(A); g.add([T0+V((e*ww, r*math.cos(a), r*math.sin(a))) for r in (rg, rg-.025) for a in A for e in (-1, 1)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(m-1)]+[(2*m+2*i, 2*m+2*i+2, 2*m+2*i+3, 2*m+2*i+1) for i in range(m-1)]+[(0, 2*m, 2*m+1, 1), (2*m-2, 2*m-1, 4*m-1, 4*m-2)]+[(2*i+e, 2*i+2+e, 2*m+2*i+2+e, 2*m+2*i+e)[::1 if e == 0 else -1] for i in range(m-1) for e in (0, 1)]); [g.bar([T0+V((e*.13, .50, 0)), T0+V((e*.13, rg-.02, 0))], X*e, .09, .025) for e in (-1, 1)]
    b = Part('Barrel_Recoil_C', T0); yb = -1.28; b.lathe([(.05, yb+.30), (.24, yb+.30), (.26, yb+.33), (.25, .60), (.10, .60)], T0, Y, sg(40))
    w = .31; P = [(-w, -w*.62), (-w*.62, -w), (w*.62, -w), (w, -w*.62), (w, w*.55), (w*.55, w*.98), (-w*.55, w*.98), (-w, w*.55)]; loft(b, [[T0+V((u*k, y, v*k)) for u, v in P] for y, k in ((yb-.01, .93), (yb+.015, 1), (yb+.325, 1), (yb+.35, .95))]); hi and [hexb(b, T0+V((u*.84, yb-.01, v*.84)), -Y, .022, .020, False) for u, v in P]
    b.lathe([(0, 0), (.17, 0), (.17, .03), (.12, .05), (.05, .06), (.05, .09), (0, .09)], T0+V((0, yb-.01, 0)), -Y, sg(28), 'gun'); carve(b, (-.20, yb-.13, ZT-w*1.02), (.20, yb-.005, ZT-.13), [], 'brass', c=.02); b.tube([T0+V((-.14, yb-.10, -.20)), T0+V((-.34, yb-.15, -.24)), T0+V((-.46, yb-.15, -.24)), T0+V((-.46, yb-.15, -.10))], .016, kk, 'brass')
    b.lathe([(.10, .58)]+O['prof'](L)+[(O.get('bore', .07), L), (O.get('bore', .07), L-.02)], T0, Y, sg(40)); b.lathe([(O.get('bore', .07), L-.02), (O.get('bore', .07), L-.7), (0, L-.7)], T0, Y, sg(20), 'bore'); h.dome = base.dome = 4
    return dict(apart=1, parts=[base, h, g, b], spec=S, trunnion=T0, muzzles=[T0+Y*L], soot=(L-.45, L-.01))
PROF = lambda L: [(.212, .60), (.212, 1.30), (.204, 1.34), (.195, 2.30), (.187, 2.34), (.128, L-.42), (.122, L-.30), (.136, L-.16), (.140, L-.06), (.134, L-.01), (.126, L)]
def drum(R, z0, z1, ae, gap, win):
    """The casemate's shield: two pieces of a drum either side of the gun, open above and behind, a square light in each; win: (bearing, half breadth, foot, head)."""
    def f(h, S, hi, T0):
        N = 30 if hi else 12; t = .030; kk = 6 if hi else 3; wa, ww, w0, w1 = win; a0 = math.asin(gap/R); P = lambda a, z, r=R: V((r*math.sin(a), r*math.cos(a), z)); nn = lambda a: V((math.sin(a), math.cos(a), 0))
        for q in (-1, 1):
            def piece(a, b, lo, up):
                m = max(1, round(abs(b-a)/(ae-a0)*N)); A = [q*lerp(a, b, i/m) for i in range(m+1)]; k = m+1; VS = [P(x, z, r) for r in (R, R-t) for z in (lo, up) for x in A]; h.add(VS, [f_ for i in range(m) for f_ in ((i, i+1, k+i+1, k+i), (2*k+i, 3*k+i, 3*k+i+1, 2*k+i+1), (i, 2*k+i, 2*k+i+1, i+1), (k+i, k+i+1, 3*k+i+1, 3*k+i))]+[(0, k, 3*k, 2*k), (m, 2*k+m, 3*k+m, k+m)])
            d = ww/R; piece(a0, wa-d, z0, z1); piece(wa-d, wa+d, z0, w0); piece(wa-d, wa+d, w1, z1); piece(wa+d, ae, z0, z1)
            E = [P(q*lerp(a0, ae, i/N), z1) for i in range(N+1)]+[P(q*lerp(ae, a0, i/N), z0) for i in range(N+1)]; h.tube(E, .016, kk, closed=True); h.tube([P(q*a, z, R+.002) for a, z in ((wa-d, w0), (wa+d, w0), (wa+d, w1), (wa-d, w1))], .010, kk, closed=True)
            B = [q*lerp(a0, ae, i/N) for i in range(N+1)]; h.bar([P(a, z0+.05, R) for a in B], lambda i: nn(B[i]), .09, .012); hi and h.rivets([P(a, z0+.05, R+.012) for a in B], lambda p: V((p.x, p.y, 0)).normalized(), .11, .011); hi and h.rivets([P(a, z1-.05, R) for a in B], lambda p: V((p.x, p.y, 0)).normalized(), .11, .010)
            hi and [h.rivets([P(q*a, z0+.12, R), P(q*a, z1-.08, R)], nn(q*a), .11, .010) for a in (a0+.05, ae-.05)]
            fl = [V((0, 0, 0)), *[P(q*lerp(a0, ae, i/8), z0+.01, R-.03) for i in range(9)]]; h.plate([P(q*lerp(a0+.10, ae, i/8), z0+.012, R-.03) for i in range(9)]+[P(q*lerp(ae, a0+.10, i/8), z0+.012, .60) for i in range(9)], Z, .02, 'tread')
            [h.bar([P(q*a, z0+.02, .28), P(q*a, z0+.02, R-.03)], Z, .07, .05) for a in (.55, 1.25)]
    return f
def box(W, y0, y1, z0, z1, zr, win):
    """The upper deck's shield: a face that leans, its corners rolled, flat sides, a roof that rises aft, all open behind; win: (x, half breadth, foot, head)."""
    def f(h, S, hi, T0):
        kk = 6 if hi else 3; gap = .24; R = .46; k = 7 if hi else 3; lean = .16; zs = z1-.30
        def sec(z, o=0): u = (z-z0)/(z1-z0); yf = y0-lean*u; return [(gap, yf-o), (W-R, yf-o)]+[(W-R+(R-o)*math.sin(a), yf-R+(R-o)*math.cos(a)) for a in [pi/2*i/k for i in range(1, k+1)]]+[(W-o, y1)]
        Zs = [z0, (z0+zs)/2, zs]; rise = lambda y: lerp(z1, zr, (y0-y)/(y0-y1))
        for q in (-1, 1):
            V3 = lambda x, y, z: V((q*x, y, z)); rows = [[V3(x, y, z) for x, y in sec(z)] for z in Zs]; top = [V3(x-(.10 if i > 1 else 0), y-(.14 if y > y1 else 0), rise(y)) for i, (x, y) in enumerate(sec(z1))]; rows.append(top); m = len(top)
            inn = lambda p: V((-q*(1 if abs(p.x) > W-R else 0), -1 if p.y > y0-R else 0, 0)).normalized()*.022; O = [p for r in rows for p in r]; n = len(O); h.add(O+[p+inn(p) for p in O], [f_ for j in range(len(rows)-1) for i in range(m-1) for a in (j*m+i,) for f_ in ((a, a+1, a+m+1, a+m), (n+a, n+a+m, n+a+m+1, n+a+1))]+[f_ for i in range(m-1) for a in (i,) for f_ in ((a, n+a, n+a+1, a+1),)]+[f_ for j in range(len(rows)-1) for a in (j*m, j*m+m-1) for f_ in ((a, a+m, n+a+m, n+a),)])
            yg = y0-.62; roof = top+[V3(0, y1, rise(y1)), V3(0, yg, rise(yg)), V3(gap, yg, rise(yg))]; h.plate(roof, Z, .02); h.tube(top, .014, kk); h.tube([rows[0][0], rows[2][0], top[0], V3(gap, yg, rise(yg)+.01), V3(0, yg, rise(yg)+.01)], .016, kk); h.tube([p for p in rows[0]], .014, kk); h.tube([rows[0][-1], rows[2][-1], top[-1], V3(0, y1, rise(y1))], .018, kk)
            if hi:
                out = lambda p: V((q if abs(p.x) > W-R*.3 else 0, 1 if p.y > y0-R else 0, 0)).normalized(); [h.rivets([p+Z*.06 for p in r], out, .12, .011) for r in (rows[0],)]; h.rivets([p-Z*.05 for p in rows[2]], out, .12, .010); [h.rivets([rows[0][i]+e, rows[2][i]+e], d, .12, .011) for i, e, d in ((0, V((q*.05, .002, .08)), Y), (m-1, V((0, .06, .08)), X*q), (m-2, V((0, -.30, .08)), X*q))]; h.rivets([V3(x, y, rise(y)+.02) for x, y in ((.06, y1+.05), (W-.18, y1+.05), (W-.18, y0-.75))], Z, .13, .010)
            x, ww, w0, w1 = win; p = V3(x, y0-lean*((w0+w1)/2-z0)/(z1-z0), (w0+w1)/2); nf = V((0, z1-z0, lean)).normalized(); F = F_(p+nf*.004, nf, Z); h.box((2*ww, w1-w0, .012), F, 'bore'); h.tube([F @ V((a*ww, b*(w1-w0)/2, .012)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .014, kk, closed=True); G = F @ Matrix.Translation(V((0, (w1-w0)/2+.03, .03))) @ Matrix.Rotation(-.75, 4, 'X'); h.box((2*ww+.06, .22, .014), G @ Matrix.Translation(V((0, .10, 0))), c=.005 if hi else 0); hi and [h.lathe([(0, -.05), (.014, -.05), (.014, .05), (0, .05)], F @ V((a*ww*.6, (w1-w0)/2+.03, .02)), X, 8) for a in (-1, 1)]
            [h.bar([V3(.30, y, z0+.03), V3(W-.03, y, z0+.03)], Z, .07, .05) for y in (.35, -.35)]; h.plate([V3(a, b, z0+.03) for a, b in ((.52, y0-.35), (W-.05, y0-.55), (W-.05, y1), (.52, y1))], Z, .018, 'tread'); E = [V3(W+.05, y1+.25, lerp(z0+.3, z1-.2, t)) for t in (0, 1)]; h.tube([E[0]-X*q*.05, E[0], E[1], E[1]-X*q*.05], .012, kk, 'rail'); eye(h, V3(W-.45, .1, rise(.1)+.02), Z, Y, .045)
    return f
