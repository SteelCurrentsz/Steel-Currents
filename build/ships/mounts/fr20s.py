"""203 mm/50 twin turret, Modele 1929, of the submarine cruiser Surcouf: off six photographs, three from ahead (the muzzles with their watertight shutters and gear cases, the tall ports, the little hood), one of her whole flank with the turret trained, one from the quay, one from over the bow. A round-backed casing, arched in section, blunt and rounded ahead, flat behind, on its own strip of deck. The outside only."""
from rnopen import *
TY = .55; ZT = 2.50; GX = (-1.32, 1.32); L = 7.40; T0 = V((0, TY, ZT)); R = 2.50; Z0 = 2.0; YF = 1.0; D = 3.0; E = 2.5; YR = -5.60; ZB = .16
SPEC = dict(name='203 mm/50 twin turret, Modele 1929 (Surcouf)', category='Main battery', caliber_mm=203, bore_length_m=10.15, barrel_count=2, spacing=2.64, trunnion=tuple(T0), muzzle=L, recoil=.70, elev=(-5, 30), traverse=(-90, 90),
            view=2.6, centre=(0, 1.6, 2.1), ortho=20, side=(0, 1.0, 2.1), hero=(-5.4, 7.6, 2.9), hero2=(5.4, 7.6, 2.9), rear=(-5.2, -7.4, 3.9), show=12, check_elev=True, clear_r=0, gap=.01, mz=2.2)
def rr(x, z): return abs(x)/R if z < Z0 else math.hypot(x, z-Z0)/R
def front(x, z): return YF+D*max(0, 1-min(1, rr(x, z))**E)**(1/E)
def skin(x, y):
    "height of the roof over x at y"
    r = (1-max(0, (y-YF)/D)**E)**(1/E) if y > YF else 1; return Z0+math.sqrt(max(0, (R*r)**2-x*x))
def nrm(x, y, z):
    e = .01
    if y <= YF+.02: return V((x, 0, max(0, z-Z0))).normalized()
    return V((-(front(x+e, z)-front(x-e, z))/(2*e), 1, -(front(x, z+e)-front(x, z-e))/(2*e))).normalized()
GZ = 2.52; W = .46
def port(n):
    "the port's edge about (gun, GZ): angle, radius"
    zb, zt = 2.35, 4.20; P = []; m = n
    P += [(W*math.cos(a), zb+W*math.sin(a)) for a in [lerp(pi, 2*pi, i/m) for i in range(m+1)]]; c = .30; P += [(W-c+c*math.cos(a), zt-c+c*math.sin(a)) for a in [lerp(0, pi/2, i/m) for i in range(m+1)]]+[(-W+c+c*math.cos(a), zt-c+c*math.sin(a)) for a in [lerp(pi/2, pi, i/m) for i in range(m+1)]]; lim = lambda x: Z0+math.sqrt((.957*R)**2-(x+GX[1])**2); bz = lambda a, b, c: [((1-t)**2*a[0]+2*t*(1-t)*b[0]+t*t*c[0], (1-t)**2*a[1]+2*t*(1-t)*b[1]+t*t*c[1]) for t in [i/max(2, m//2) for i in range(max(2, m//2)+1)]]; z2 = min(zt, lim(-W)); u = .30
    P = P[:m+1]+bz((W, lim(W)-u), (W, lim(W)), (W-u, min(zt, lim(W-u))))+[(x, min(zt, lim(x))) for x in [lerp(W-u, -W+u, i/4) for i in range(1, 4)]]+bz((-W+u, min(zt, lim(-W+u))), (-W, z2), (-W, z2-u)); return P
def hit(P, a):
    "distance from (0, GZ) along angle a to polygon P (x, z)"
    dx, dz = math.cos(a), math.sin(a); b = 0
    for (x0, z0), (x1, z1) in zip(P, P[1:]+P[:1]):
        ex, ez = x1-x0, z1-z0; den = dx*ez-dz*ex
        if abs(den) < 1e-9: continue
        t = (x0*ez-(z0-GZ)*ex)/den; u = (x0*dz-(z0-GZ)*dx)/den
        if -1e-6 <= u <= 1+1e-6 and t > 0: b = max(b, t)
    return b
def casing(h, hi):
    gx = GX[1]; RI = .975; P = port(16 if hi else 4); k = 30 if hi else 10; arch = [(R*RI*math.cos(a), Z0+R*RI*math.sin(a)) for a in [lerp(0, pi/2, i/(2*k)) for i in range(2*k+1)]]; out = [(0, ZB), (R*RI, ZB)]+arch; out = [(x-gx, z) for x, z in out]
    an = sorted({round(math.atan2(z-GZ, x), 5) for x, z in P} | {round(math.atan2(z-GZ, x), 5) for x, z in [out[0], out[1], out[-1], out[2]]} | {round(2*pi*i/(64 if hi else 20)-pi+.01, 5) for i in range(64 if hi else 20)}); A = [an[0]]
    for a in an[1:]:
        if a-A[-1] > .004: A.append(a)
    nr = 9 if hi else 4; ys = ([.35, -.60, -1.6, -2.6, -3.6, -4.6, YR] if hi else [-.60, YR])
    for q in (-1, 1):
        vs, fs = [], []; cols = []
        for a in A:
            r0, r1 = hit(P, a), hit(out, a); c = []; x1, z1 = gx+r1*math.cos(a), GZ+r1*math.sin(a); side = x1 > .02 and z1 > ZB+.004
            for j in range(nr+1): r = lerp(r0, r1, (j/nr)); x, z = gx+r*math.cos(a), GZ+r*math.sin(a); x = 0 if abs(x) < 1e-3 else x; c.append(V((q*x, front(x, z), z)))
            if side or abs(z1-ZB) < .005 and x1 > R*RI-.02:
                for rf in (.985, .995, 1.0):
                    s = rf/RI; x, z = (x1*s, z1) if z1 < Z0 else (x1*s, Z0+(z1-Z0)*s); c.append(V((q*x, front(x, z) if rf < 1 else YF, z)))
                c += [V((c[-1].x, y, c[-1].z)) for y in ys]
            elif x1 <= .02 and z1 > Z0+R*RI-.05:
                for rf in (.985, .995, 1.0): z = Z0+R*rf; c.append(V((0, front(0, z) if rf < 1 else YF, z)))
                c += [V((0, y, Z0+R)) for y in ys]
            cols.append(c)
        ix = []; 
        for c in cols: ix.append([len(vs)+i for i in range(len(c))]); vs += c
        for c, d in zip(ix, ix[1:]+ix[:1]):
            for i in range(min(len(c), len(d))-1): f = (c[i], c[i+1], d[i+1], d[i]); fs.append(f if q > 0 else f[::-1])
        fs = [f[::-1] for f in fs]; h.add(vs, fs)
        # the edge of the port and the plain dark box behind it
        E_ = [V((q*(gx+x), front(gx+x, z), z)) for x, z in P]; h.tube(E_, .030, 7 if hi else 3, closed=True); B = [V((q*(gx+x*1.0), .05, z)) for x, z in P]; n = len(P); S_ = [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]; h.add(E_+B, S_ if q < 0 else [f[::-1] for f in S_], 'dark'); h.plate([V((q*(gx+x), .05, z)) for x, z in P][::q], Y, .03, 'dark')
def build():
    hi, _t, base, h, c, g = start(SPEC); sg = U.sg; h.dome = base.dome = 20; kk = 8 if hi else 4; M = lambda x, y, z: T0+V((x, y, z)); cb = .015 if hi else 0
    base.lathe([(1.7, 0), (2.25, 0), (2.25, .05), (2.18, .07), (1.7, .07)], (0, 0, 0), Z, sg(72)); hi and bolts(base, (0, 0, .052), Z, 2.215, 40, .016, .014)
    # its own strip of deck, lens-shaped ahead
    k = 20 if hi else 8; O = [(2.62, YR), (2.62, .6)]+[(2.62*math.cos(t)**.9 if t < pi/2-.001 else 0, .6+4.9*math.sin(t)) for t in [lerp(0, pi/2, i/k) for i in range(1, k+1)]]; O = O+[(-x, y) for x, y in O[::-1][1:]]; h.plate([V((x, y, .16)) for x, y in O], Z, .07, 'tread'); h.tube([V((x, y, .125)) for x, y in O], .045, kk, closed=True)
    casing(h, hi)
    n = 40 if hi else 12; A = [(R, ZB)]+[(R*math.cos(a), Z0+R*math.sin(a)) for a in [lerp(0, pi, i/n) for i in range(n+1)]]+[(-R, ZB)]; h.plate([V((x, YR+.012, z)) for x, z in A][::-1], -Y, .03); h.tube([V((x, YR, z)) for x, z in A], .035, kk)
    ring = lambda y, o: [V((x*(R+o)/R, y, z if z < Z0 else Z0+(z-Z0)*(R+o)/R)) for x, z in A]
    for y, w, t in ((-.60, .10, .010), (-3.10, .05, .006)): hi and h.bar(ring(y, 0), lambda i: V((A[i][0], 0, max(0, A[i][1]-Z0))), w, t)
    if hi:
        for y in (-.66, -.54): h.rivets([p for p in ring(y, .008)], lambda p: V((p.x, 0, max(0, p.z-Z0))).normalized(), .20, .012) if 0 else [h.lathe([(.013, 0), (.010, .008), (0, .010)], p, V((p.x, 0, max(0, p.z-Z0))).normalized(), 6) for p in resample(ring(y, .010), .22)]
        for q in (-1, 1): h.tube([V((q*(R+.004), y, 2.02)) for y in (.9, YR+.05)], .010, 5); P_ = [V((x, front(x, 2.02)+.004, 2.02)) for x in [q*lerp(R*.96, 1.80, i/10) for i in range(11)]]; h.tube(P_, .010, 5)
        P_ = [V((x, front(x, 2.02)+.004, 2.02)) for x in [lerp(-.84, .84, i/12) for i in range(13)]]; h.tube(P_, .010, 5)
    # on the roof: the sighting hood ahead, two domed hatches, the handholds; a door and steps in the flank
    y = 2.35; z = skin(0, y); h.lathe([(.15, -.18), (.15, .22), (.17, .23), (.17, .27), (.10, .30), (0, .31)], (0, y, z), Z, sg(24)); h.box((.17, .05, .09), F_(V((0, y+.145, z+.11)), Z, Y), 'glass'); h.lathe([(.24, -.14), (.24, -.05), (.20, .0), (.15, .02)], (0, y, z+.03), Z, sg(24))
    for x, y, r in ((-.62, .30, .36), (.62, .30, .36), (0, -2.0, .42)): p = V((x, y, skin(x, y))); nn = V((x, 0, p.z-Z0)).normalized(); h.lathe([(r+.05, -.03), (r+.05, .03), (r, .045), (r, .07), (r*.8, .11), (r*.4, .135), (0, .14)], p, nn, sg(32)); hi and [h.lathe([(0, 0), (.022, 0), (.022, .03), (0, .035)], p+nn*.03+(nn.orthogonal().normalized() @ Matrix.Rotation(a, 3, nn))*(r+.025), nn, 8) for a in [2*pi*i/8 for i in range(8)]]; grab(h, F_(p+nn*.13, nn, Y), .22, .05, .011)
    for q in (-1, 1):
        h.bar([V((q*(R+.004), -4.6, .30)), V((q*(R+.004), -4.6, 1.95))], X*q, .74, .014); hi and [h.box((.05, .10, .04), F_(V((q*(R+.014), -4.24, z)), X*q, Z), c=.006) for z in (.60, 1.60)]; hi and grab(h, F_(V((q*(R+.014), -4.84, 1.1)), X*q, Z), .20, .06, .011); [grab(h, F_(V((q*R*math.cos(a), -3.75, Z0+R*math.sin(a))) if a >= 0 else V((q*R, -3.75, Z0+a*2.3)), V((q*math.cos(max(0, a)), 0, math.sin(max(0, a)))), Z), .34, .08, .014) for a in [-.62+.155*i for i in range(12)]]
        h.tube([V((q*R*math.cos(1.05), y, Z0+R*math.sin(1.05)+.06)) for y in (.2, YR+.5)], .014, kk, 'rail'); [h.tube([V((q*R*math.cos(1.05), y, Z0+R*math.sin(1.05)-.01)), V((q*R*math.cos(1.05), y, Z0+R*math.sin(1.05)+.06))], .010, 5, 'rail') for y in [lerp(.2, YR+.5, i/6) for i in range(7)]]
    # what lifts: a plain drum at each trunnion, its collar
    parts = [base, h, g]
    for i, x in enumerate(GX):
        q = 1 if x > 0 else -1; o = T0+X*x; g.lathe([(0, -.25), (.37, -.25), (.37, 1.15), (.33, 1.22), (.24, 1.22)], o, Y, sg(36))
        b = Part('Barrel_Recoil_'+'LR'[i], o); b.lathe([(.20, .9), (.255, .9), (.255, 2.45), (.285, 2.47), (.285, 2.62), (.245, 2.64), (.235, 4.45), (.215, 4.47), (.175, L-.55), (.185, L-.52), (.245, L-.48), (.250, L-.30), (.285, L-.28), (.285, L-.03), (.27, L), (.1015, L), (.1015, L-.04)], o, Y, sg(40)); b.lathe([(.1015, L-.04), (.100, L-.9), (0, L-.9)], o, Y, sg(24), 'bore'); hi and [b.lathe([(0, 0), (.014, 0), (.014, .012), (0, .012)], o+Y*(L-.006)+V((.20*math.cos(a), 0, .20*math.sin(a))), Y, 8) for a in [2*pi*j/8 for j in range(8)]]
        # the watertight shutter swung up over the muzzle on its bracket, the round gear case outboard, the rod that worked it
        for e in (-1, 1): b.plate([o+V((e*.20, a_, z_)) for a_, z_ in ((L-.28, .16), (L-.05, .16), (L-.03, .36), (L-.09, .44), (L-.20, .44), (L-.28, .34))], X*e, .035)
        b.lathe([(0, -.26), (.032, -.26), (.032, .26), (0, .26)], o+V((0, L-.12, .385)), X, sg(12)); b.lathe([(0, 0), (.165, 0), (.175, .012), (.175, .05), (.15, .065), (.07, .07), (.06, .11), (0, .115)], o+V((0, L-.28, .46)), V((0, .28, 1)).normalized(), sg(30)); b.bar([o+V((0, L-.12, .385)), o+V((0, L-.22, .46))], X, .15, .05)
        u = V((q, 0, .45)).normalized(); p = o+V((q*.30, L-.22, .38)); b.lathe([(0, -.06), (.17, -.06), (.21, -.05), (.225, -.03), (.225, .03), (.20, .045), (.14, .085), (0, .105)], p, u, sg(32)); hi and [b.lathe([(0, 0), (.020, 0), (.020, .035), (0, .04)], p+u*-.018+(V((0, math.cos(a), 0))+u.cross(Y)*math.sin(a))*.235, V((0, math.cos(a), 0))+u.cross(Y)*math.sin(a), 8) for a in [2*pi*j/8 for j in range(8)]]; b.box((.14, .22, .13), F_(p-u*.10, u, Y), c=cb)
        s0, s1 = p+V((q*.0, -.20, -.14)), o+V((q*.300, 2.20, -.10)); b.tube([s0, s1], .024, sg(12)); b.lathe([(0, -.05), (.045, -.05), (.045, .05), (0, .05)], s0, Y, sg(14)); [b.bar([lerp_(s0, s1, t), o+V((q*rr_, lerp_(s0, s1, t).y-o.y, .06))], Y, .06, .020) for t, rr_ in ((.45, .20), (.86, .24))]
        parts.append(b)
    return dict(apart=1, parts=parts, spec=SPEC, trunnion=T0, muzzles=[M(x, L, 0) for x in GX], soot=(L-.7, L-.02))
def lerp_(a, b, t): return a+(b-a)*t
