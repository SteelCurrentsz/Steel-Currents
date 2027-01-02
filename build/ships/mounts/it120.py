"""120 mm/50 twin, Ansaldo 1936 and 1937, of the destroyers of the Soldati class: off photographs of their forward mounts (the low angular shield, its face laid well back, its flanks a flat tapering plate, both barrels close together in one cradle behind a dark canvas boot, the square ports); the guns' length, lift and recoil are published figures, their pitch an estimate off the pictures. The outside only: guns and breeches are plain solids."""
from frguns import *
T0 = V((0, -.02, 1.34)); L = 4.60; GX = (-.235, .235)
SPEC = dict(name='120 mm/50 twin, Ansaldo 1936 (Soldati class)', category='Main battery', caliber_mm=120, bore_length_m=6.0, barrel_count=2, spacing=.235, trunnion=tuple(T0), muzzle=L, recoil=.52, elev=(-10, 35), traverse=(-150, 150),
            view=1.12, centre=(0, .55, 1.15), ortho=9.6, side=(0, 1.0, .2), hero=(-5.8, 6.8, 3.2), hero2=(5.4, 7.0, 3.0), rear=(-4.4, -5.8, 3.4), show=12, check_elev=True, clear_r=.16, gap=.005, mz=1.2)
S = OpenShield(zf=.16, zb=.92, zk=1.56, zt=2.16, face=(1.86, 1.56, .62), w=(1.50, 1.42, 1.02), ya=-1.16, zr=2.24, rear=[(-1.10, .16), (-1.12, .80), (-1.15, 1.62)], slots=(0,), sw=.50, zs=.80, notch=.10, ribs=(.20, -.60))
def drop(h):
    """The corner and the roof fall toward the face, as the photograph has them: everything above the face's break is let down ahead and raised behind."""
    k = lambda p: V((p.x, p.y, p.z-.20*max(0, p.z-.92)+.17*max(0, min(1, (p.z-.92)/.64))*max(0, S.fy(p.z)-p.y-.05))); h.v[:] = [k(V(p)) for p in h.v]; h.riv[:] = [(k(V(t[0])),)+tuple(t[1:]) for t in h.riv]
def merge(a, b):
    """Everything of b into a."""
    n = len(a.v); ix = []
    for m in b.mats: a.mats.append(m) if m not in a.mats else None; ix.append(a.mats.index(m))
    a.v += b.v; a.f += [tuple(n+i for i in f) for f in b.f]; a.m += [ix[i] for i in b.m]; a.riv += b.riv
def build():
    hi = not U.LOD; base = Part('Base_Static'); h = Part('Housing_Static'); g = Part('Elev_Group', T0); sg = U.sg; n = 54 if hi else 20; kk = 7 if hi else 3; M = lambda x, y, z: T0+V((x, y, z))
    base.lathe([(.50, 0), (1.08, 0), (1.08, .028), (1.00, .036), (.98, .070), (.50, .070)], (0, 0, 0), Z, n); hi and bolts(base, (0, 0, .029), Z, 1.04, 30, .015, .013); h.lathe([(0, .078), (1.0, .078), (1.0, .13), (.95, .14), (.64, .15), (.58, .22), (.54, .34), (.54, .40), (0, .40)], (0, 0, 0), Z, n); hi and bolts(h, (0, 0, .135), Z, .92, 24, .013, .013)
    shell = h; h = Part('tmp'); S.draw(h)
    for q in (-1, 1):
        p = lambda x, y, z: V((q*x, y, z)); port(h, S, q*.98, 1.34, .36, .30, 1); port(h, S, q*1.00, .58, .44, .30, 0); door(h, S, q, .52, .92, .50, .78); treads(h, S, q, -.32, .95, 1.42, .28); h.tube([S.side(q, y, 1.46)[0]+S.side(q, y, 1.46)[1]*.06 for y in (.78, -.80)], .010, kk, 'rail'); hi and [h.tube([S.side(q, y, 1.46)[0], S.side(q, y, 1.46)[0]+S.side(q, y, 1.46)[1]*.06], .008, 6, 'rail') for y in (.78, 0, -.80)]
        a, nn = S.side(q, 1.02, .30); b = S.side(q, 1.02, 1.42)[0]; h.bar([a, b], nn, .13, .012); hi and [h.rivets([a+Y*e+nn*.012, b+Y*e+nn*.012], nn, .10, .009) for e in (-.04, .04)]; [eye(h, S.roof(q*.82, y), S.nr, Y, .045) for y in (.44, -.96)]; lug(h, S.f(q*.66, 2.07), S.nu, .035, .05); h.bar([S.f(q*.60, .30, .002), S.f(q*.60, .86, .002)], S.nl, .07, .014)
        t_, h = h, shell; h.plate([p(.52, 1.30, .19), p(1.36, 1.0, .19), p(1.36, -.55, .19), p(1.05, -1.10, .19), p(.52, -1.20, .19)], Z, .016, 'tread'); [h.bar([p(.40, y, .165), p(1.36, y, .165)], Z, .06, .035) for y in (-.45, .30, .90)]; locker(h, q, 1.16, -.28, .19, .28, .40, .72); hi and line(t_, [p(1.20, -.15, .92), p(1.26, 0, 1.3), p(1.1, .2, 1.7), p(.8, .2, 2.02)], .011); h = t_; h.box((.46, .36, .03), F_(S.roof(q*.56, -.52), S.nr, Y), c=.01 if hi else 0); hi and [hexb(h, S.roof(q*.56+a*.19, -.52+b*.14)+S.nr*.03, S.nr, .012, .010, False) for a in (-1, 1) for b in (-1, 1)]
        shell.tube([p(1.02, -1.06, .20), p(1.02, -1.08, 1.05), p(.60, -1.18, 1.05), p(.60, -1.18, .20)], .016, kk, 'rail')
    cowl(h, S.roof(0, -.45), .11, .15); drop(h); t_, h = h, shell; merge(h, t_); carriage(h, T0, .585, .38, .18, .30, .11); h.plate([V((x, 1.02+(.8-z)*.3, z)) for x, z in ((-.56, .20), (.56, .20), (.56, .80), (-.56, .80))], (0, 1, .3), .012, 'dark')
    # --- what lifts: one cradle for the pair, three cylinders, the boot of canvas over its front, the plate that fills the slot, the plain breeches
    g.lathe([(0, -.56), (.085, -.56), (.085, .56), (0, .56)], T0, X, sg(20)); case(g, M(-.43, -.56, -.20), M(.43, .50, .19), c=.03, bolted=Z)
    for x, z, r, a, b in ((-.235, .27, .070, -.60, .54), (0, .25, .075, -.60, .56), (.235, .27, .070, -.60, .54), (0, -.26, .075, -.45, .45)): g.lathe([(0, a), (r*.8, a), (r, a+.03), (r, b-.03), (r*.8, b), (0, b)], M(x, 0, z), Y, sg(16)); hi and [g.lathe([(r-.004, y-.02), (r+.010, y-.016), (r+.010, y+.016), (r-.004, y+.02)], M(x, 0, z), Y, 16) for y in (a+.16, b-.16)]
    shutter(g, T0, 0, .66, .47, -70, 80, 'paint'); k = 40 if hi else 14; m = 10 if hi else 4; vs = []
    for j in range(m+1):                                                         # the boot: a flat oval about both barrels, gathered toward its front
        t = j/m; y = lerp(.70, 1.34, t); a = lerp(.455, .415, t)+.016*math.sin(6.3*t*3)*(t > 0); b = lerp(.34, .225, t)+.018*math.sin(6.3*t*3)
        for i in range(k): u = 2*pi*i/k; c_, s_ = math.cos(u), math.sin(u); vs.append(M(a*abs(c_)**.72*(1 if c_ > 0 else -1)*(1+.012*math.sin(9*u+j)), y, b*abs(s_)**.80*(.88 if s_ > 0 else -lerp(1.22, 1.06, t))))
    g.add(vs, [(j*k+i, j*k+(i+1) % k, j*k+k+(i+1) % k, j*k+k+i) for j in range(m) for i in range(k)]+[tuple(range(k))[::-1], tuple(m*k+i for i in range(k))], 'bloomer'); hi and g.tube([vs[i]+Y*.05 for i in range(k)], .012, 5, 'dark', closed=True)
    for x in GX: o = T0+X*x; g.lathe([(.150, 1.33), (.190, 1.33), (.190, 1.40), (.180, 1.41), (.150, 1.41)], o, Y, sg(28)); hi and bolts(g, o+Y*1.405, Y, .172, 10, .009, .008); [case(g, M(x+e*.185-.016, -1.22, -.12), M(x+e*.185+.016, -.56, .10), c=.006) for e in (-1, 1)]; case(g, M(x-.11, -1.55, -.18), M(x+.11, -1.18, -.15), 'rail', .006)
    k_ = 16 if hi else 7; A = [lerp(-.95*pi, -.42*pi, i/k_) for i in range(k_+1)]; [g.plate([M(e*.47, .48*math.cos(a), .48*math.sin(a)) for a in A]+[M(e*.47, .39*math.cos(a), .39*math.sin(a)) for a in A[::-1]], X*e, .030, 'dark') for e in (-1, 1)]; [g.bar([M(e*.455, -.43, -.07), M(e*.455, 0, 0), M(e*.455, .10, -.42)], X, .06, .018) for e in (-1, 1)]
    bs = []
    for x, nm in zip(GX, 'LR'):
        b = Part(f'Barrel_Recoil_{nm}', T0); o = T0+X*x; b.lathe([(.12, .56), (.148, .58), (.148, 2.10), (.138, 2.14), (.134, 2.95), (.118, 2.99), (.096, L-.26), (.093, L-.14), (.106, L-.10), (.106, L-.02), (.100, L), (.061, L), (.060, L-.03)], o, Y, sg(32)); b.lathe([(.060, L-.03), (.059, L-.55), (0, L-.55)], o, Y, sg(22), 'bore'); case(b, M(x-.150, -1.16, -.16), M(x+.150, -.60, .15), 'dark', .018); hi and case(b, M(x-.06, -1.21, -.16), M(x+.06, -1.17, -.04), 'dark', .008); bs.append(b)
    return dict(apart=1, parts=[base, h, g]+bs, spec=SPEC, trunnion=T0, muzzles=[T0+V((x, L, 0)) for x in GX], soot=(L-.48, L-.02))
