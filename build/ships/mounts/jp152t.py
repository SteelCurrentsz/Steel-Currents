"""15.2 cm/50 twin turret of the Agano class, traced off the photograph of the Sakawa's two forward turrets alongside after the war (the slope of the face and of the back, the roof, the three hooded lights in the flank, the plates' joints) and the Noshiro's at sea in June 1944 (the framed ports in the face, the
rangefinder across the roof); the guns 1.55 m apart. The outside only."""
from trshield import *
GX = (-.775, .775); L = 6.0; F0 = .50; T0 = V((0, 1.45, F0+1.02))
SPEC = dict(name='15.2 cm/50 41st Year Type, twin (Agano class)', category='Main battery', caliber_mm=152, bore_length_m=7.6, barrel_count=2, spacing=.775, trunnion=tuple(T0), muzzle=L, recoil=.50, elev=(-5, 55), traverse=(-150, 150),
            view=2.3, centre=(-.1, 1.0, 1.6), ortho=17, side=(0, .8, 1.2), hero=(-6.1, 6.2, 2.7), hero2=(5.7, 6.0, 3.0), rear=(-4.9, -7.0, 3.3), show=10, clear_r=0, gap=.01, mz=1.8)
Q = [(2.86, 0), (2.90, .22), (2.72, .46), (1.52, 1.92), (1.40, 1.98)]
PROF = [(.165, .5), (.170, .54), (.170, 2.4), (.163, 2.46), (.150, 3.4), (.112, L-.30), (.110, L-.18), (.122, L-.10), (.122, L-.03), (.116, L)]
def eyebrow(h, S, hi, q, y, z, r=.13):
    """A round light in the flank with its rim, hinge and the half drum that hoods it."""
    n = S.sn(q, y); p = S.side(q, y, F0+z)+n*.024; h.lathe([(r*.72, .0), (r*.72, .030), (r, .034), (r+.02, .028), (r+.02, 0)], p, n, U.sg(26)); h.lathe([(0, .012), (r*.72, .012)], p, n, U.sg(20), 'glass'); k = 10 if hi else 5; u = Y; v = n.cross(u); v = v if v.z > 0 else -v; A = [lerp(-.15, pi+.15, i/k) for i in range(k+1)]
    R1 = [p+(u*math.cos(a)+v*math.sin(a))*(r+.030) for a in A]; h.add(R1+[a+n*.14*(.35+.65*max(0, math.sin(t))) for a, t in zip(R1, A)]+[a+v*.012 for a in R1]+[a+v*.012+n*.14*(.35+.65*max(0, math.sin(t))) for a, t in zip(R1, A)], [f for i in range(k) for m in (k+1,) for f in ((i, i+1, m+i+1, m+i), (2*m+i, 3*m+i, 3*m+i+1, 2*m+i+1), (m+i, m+i+1, 3*m+i+1, 3*m+i))])
    hi and [hexb(h, p+(u*math.cos(a)+v*math.sin(a))*(r+.055), n, .012, .012, False) for a in (-.6, -1.57, -2.54)]
def build():
    hi, _t, base, h, c, g = start(SPEC); h.dome = base.dome = 4; sg = U.sg
    S = Shield(Q, 2.52, .24, (1.25, -3.55, 2.30), .82, .05, F0, GX, (.36, .50, .30), wf=2.20, pitch=.30); S.OFF = .035; S.solid(h); S.skin(h, hi, (.46, 1.10), (.30, -1.00), side=(.75, -.55, -1.95))
    R = 2.20; base.lathe([(R-.5, 0), (R+.24, 0), (R+.24, .03), (R+.05, .05), (R+.05, .28), (R-.5, .28)], (0, 0, 0), Z, sg(96)); h.lathe([(R-.5, .295), (R+.0, .295), (R+.0, F0+.01), (R-.5, F0+.01)], (0, 0, 0), Z, sg(96)); hi and bolts(base, (0, 0, .032), Z, R+.15, 48, .018, .014)
    for i, x in enumerate(GX): sack(c, S, x, T0, 1.95, .31, hi, seed=i+21, sag=.18, deep=1.3); sleeve(g, T0+X*x, 1.45, .29, 2.60, .195, hi, seed=i+21)
    va = S.v_of(F0+.55); vb = S.D[-1]; m_ = va+(vb-va)*.52
    for x in (-1.62, 1.62): S.window(h, hi, x, m_, w=.56, t=.78)
    S.window(h, hi, 0, m_, w=.46, t=.62); top = S.top; zr = top(0, 0).z
    for x in (-1.5, 1.5): p, n = S.at(S.v_of(F0+.30)); F = F_(V((x, p.y, p.z))+n*(S.OFF+S.TH), n, Z); h.box((.60, .20, .016), F, c=.005 if hi else 0); hi and [hexb(h, F @ V((a*.26, b*.07, .016)), n, .012, .010, False) for a in (-1, 0, 1) for b in (-1, 1)]
    # the roof: layers' hoods by its fore edge, the rangefinder in its long box across it behind, hatches and cowls
    for x in (-1.62, 1.62): boxhood(h, top(x, .72), Z, .46, .50, .26)
    crossfinder(h, S, hi, -1.78, zr+.40, 2.66, a=.27, b=.24, head=(.60, .74, .66), legs=(.50, 1.45), lens='end'); booth(h, top(0, -.55), .66, .66, .30)
    for x in (-1, 1): hatch(h, top(x*1.30, -.45), .60, .60); cowl(h, top(x*1.75, -1.15), .13, .18); eye(h, top(x*1.9, .25), Z, Y, .05)
    for q in (-1, 1):
        n = S.sn(q, 0); w = lambda y, z, o=.026: S.side(q, y, F0+z)+S.sn(q, y)*o
        for y in (1.02, -.02, -1.20): eyebrow(h, S, hi, q, y, 1.30)
        h.bar([w(1.9, .05), w(-3.3, .05)], n, .07, .035); ladder(h, w(-.62, .12), w(-.62, 1.86), n, w=.34, step=.27, mat='rail')
        D = F_(w(-2.32, .92), S.sn(q, -2.3), (S.side(q, -2.3, 1)-S.side(q, -2.3, 0)).normalized()); h.box((.66, 1.30, .03), D, c=.03 if hi else 0); h.box((.54, 1.18, .035), D @ Matrix.Translation(V((0, 0, .028))), c=.02 if hi else 0); hi and [h.box((.13, .05, .03), D @ Matrix.Translation(V((-q*.28, b, .055)))) for b in (-.42, .42)]; hi and h.tube([D @ V((q*.18, -.12, .06)), D @ V((q*.18, -.12, .11)), D @ V((q*.18, .12, .11)), D @ V((q*.18, .12, .06))], .012, 5, 'rail')
        for y in (1.5, -1.5): lug(h, w(y, .24), S.sn(q, y), .045, .08)
        hi and [h.tube([w(a, z, .03), w(a, z, .10), w(b, z, .10), w(b, z, .03)], .014, 6, 'rail') for a, b, z in ((1.3, -.3, 1.66), (-.9, -1.9, 1.66))]; slackrope(h, [top(q*(S.half(y, S.zr)-.14), y) for y in (.9, -.3, -1.2)], .74, (.72, .40))
    z_ = 1.1; nb = V((0, -S.zt, S.rake)).normalized(); yb = lambda z: S.taper[1]+S.rake*(z-F0)/S.zt-S.bow
    for q in (-1, 1): louvres(h, V((q*1.35, yb(F0+1.25)-.01, F0+1.25)), nb, .56, .40); ladder(h, V((q*.62, yb(F0+.15)-.01, F0+.15)), V((q*.62, yb(F0+1.85)-.01, F0+1.85)), nb, w=.34, mat='rail')
    backdoor(h, yb(F0+.9), 0, F0+.95, nb)
    return finish(SPEC, base, h, c, g, GX, PROF, .0762, (), None)
