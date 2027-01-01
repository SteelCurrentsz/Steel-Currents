"""15.5 cm/60 triple turret, which the Mogami class carried first, traced: the camera was worked out for the photograph of the same turret on the Oyodo in dock at Kure (her No. 1, its plates laid bare by the salvage), which
gives the house its breadth, height and the curve of its face; its rear arms, roof and mast off a drawing of the Mogami's turret from the side, the plan off the U.S. Naval Technical Mission's report. The outside only."""
from trshield import *
GX = (-1.55, 0, 1.55); L = 7.05; F0 = .42; T0 = V((0, 1.69, F0+1.19))
SPEC = dict(name='15.5 cm/60 triple (Mogami class)', category='Main battery', caliber_mm=155, bore_length_m=9.3, barrel_count=3, spacing=1.55, trunnion=tuple(T0), muzzle=L, recoil=.60, elev=(-7, 55), traverse=(-150, 150),
            view=2.75, centre=(-.1, 1.6, 2.0), ortho=21, side=(0, 1.0, 1.3), hero=(-6.1, 6.2, 2.7), hero2=(5.7, 6.0, 3.0), rear=(-4.9, -7.0, 3.3), show=7, clear_r=0, gap=.01, mz=2.0)
Q = [(3.08, 0), (3.05, .80), (3.00, 1.14), (2.88, 1.44), (2.64, 1.76), (2.28, 2.00), (1.88, 2.11), (1.58, 2.15)]
PROF = [(.19, .5), (.195, .54), (.195, 3.50), (.188, 3.56), (.166, 3.60), (.118, L-.30), (.118, L-.18), (.128, L-.10), (.128, L-.03), (.122, L)]
def hoops(h, S, hi, x, w=.47):
    """The bent pipes that stand over the edges of a slot, from the face up over on to the roof."""
    v0 = S.v_of(F0+1.05); v1 = S.D[-1]+.62; m = 12 if hi else 5
    for e in (-1, 1):
        P = []
        for i in range(m+1): p, n = S.at(lerp(v0, v1, i/m)); P.append(V((x+e*w, p.y, p.z))+n*(S.OFF+S.TH+(0 if i in (0, m) else .30*math.sin(pi*i/m)**.55)))
        h.tube(P, .020, 7 if hi else 4, 'rail')
        if hi: k = m//2; p, n = S.at(lerp(v0, v1, k/m)); h.tube([P[k], V((x+e*w, p.y, p.z))+n*(S.OFF+S.TH)], .016, 6, 'rail')
def arm(h, S, hi, q):
    """The rangefinder's arm out of the after corner: a deep round-topped box, a wedge ahead of it, the window near its end looking forward."""
    k = 5 if hi else 2; y0, zc = -4.20, F0+1.78; loft(h, [rsec(q*x, y0+d, zc, hy, hz, .20, k) for x, hy, hz, d in ((1.7, .84, .57, 0), (3.00, .84, .57, 0), (3.95, .80, .54, 0), (4.10, .74, .48, 0))]); yf = y0+.80
    for x in (2.72, 3.34): hi and h.tube([p for p in rsec(q*x, y0, zc, .852, .582, .20, 4)], .018, 5, closed=True)
    A = [V((q*2.30, yf+.02, zz)) for zz in (F0+1.20, F0+2.30)]; B = [V((q*3.22, yf+.02, zz)) for zz in (F0+1.30, F0+2.24)]; C = [V((q*(S.W+.02), yf+.80, zz)) for zz in (F0+1.38, F0+2.16)]; f = lambda P, n: flat(h, P, n); f([C[0], B[0], B[1], C[1]], V((q, 1, 0))); f([A[1], C[1], B[1]], Z); f([A[0], C[0], B[0]], -Z)
    w, t, r, xc = .22, .22, .07, q*3.66; O = [(-w+r, -t), (w-r, -t), (w, -t+r), (w, t-r), (w-r, t), (-w+r, t), (-w, t-r), (-w, -t+r)]; h.tube([V((xc+u, yf+.012, zc+v)) for u, v in O], .028, 8 if hi else 4, closed=True); flat(h, [V((xc+u, yf+.006, zc+v)) for u, v in O], Y, 'dark'); flat(h, [V((xc+u*.74, yf+.010, zc+v*.74)) for u, v in O], Y, 'glass')
    if hi:
        h.rivets([V((q*4.101, y0+u, zc+v)) for u, v in ((-.62, .36), (.62, .36), (.62, -.36), (-.62, -.36))], X*q, .14, .013, closed=True)
        for zz in (zc+.56, zc-.56): h.rivets([V((q*3.05, yf+.002, zz-.16 if zz > zc else zz+.16)), V((q*3.90, yf-.02, zz-.16 if zz > zc else zz+.16))], Y, .14, .013)
        [h.tube([V((q*4.09, y0+u, zc+v)), V((q*4.19, y0+u, zc+v)), V((q*4.19, y0+u+.30, zc+v)), V((q*4.09, y0+u+.30, zc+v))], .012, 5, 'rail') for u, v in ((-.15, -.28), (-.15, 0), (-.15, .28))]
def build():
    hi, _t, base, h, c, g = start(SPEC); h.dome = base.dome = 4; sg = U.sg
    S = Shield(Q, 2.97, .03, (-2.60, -4.95, 2.55), .0, .38, F0, GX, (.37, .16, .10)); S.OFF = .07; S.solid(h); S.skin(h, hi, (.92,), (.35, -1.45, -3.2), side=(1.50, .30, -1.15, -2.60))
    R = 2.97; base.lathe([(R-.5, 0), (R+.26, 0), (R+.26, .03), (R+.05, .05), (R+.05, .24), (R-.5, .24)], (0, 0, 0), Z, sg(110)); h.lathe([(R-.5, .255), (R+.0, .255), (R+.0, F0+.01), (R-.5, F0+.01)], (0, 0, 0), Z, sg(110)); hi and bolts(base, (0, 0, .032), Z, R+.16, 60, .018, .014)
    for i, x in enumerate(GX): sack(c, S, x, T0, 2.05, .36, hi, seed=i+11, sag=.20, deep=1.4); sleeve(g, T0+X*x, 1.45, .33, 2.95, .215, hi, seed=i+11); hoops(h, S, hi, x)
    va = S.v_of(F0+.92); vb = S.D[-1]
    for x in (-2.44, 2.44): S.window(h, hi, x, va+(vb-va)*.40, w=.50, t=.56)
    for x in (-.775, .775): S.window(h, hi, x, va+(vb-va)*.40, w=.40, t=.50)
    for x in (-2.44, 2.44): p, n = S.at(S.v_of(F0+.48)); F = F_(V((x, p.y, p.z))+n*(S.OFF+S.TH), n, Z); h.box((.56, .42, .016), F, c=.005 if hi else 0); hi and [hexb(h, F @ V((a*.24, b*.17, .016)), n, .012, .010, False) for a in (-1, 0, 1) for b in (-1, 1)]
    [arm(h, S, hi, q) for q in (-1, 1)]; top = S.top; zr = top(0, 0).z
    # the roof: a low plated step forward, the sighting hoods on it, the after house, the tripod for the aerial
    P = [(-2.35, .62), (2.35, .62), (2.35, 1.42), (-2.35, 1.42)]; h.plate([V((x, y, zr)) for x, y in P], Z, .10); hi and h.rivets([V((x*.975, y+(.06 if y < 1 else -.06), zr+.10)) for x, y in P], Z, .16, .013, closed=True)
    for x in (-2.0, 0, 2.0): boxhood(h, top(x, 1.02)+Z*.10, Z, .46, .50, .28)
    house(h, [V((x, y, zr-.01)) for x, y in ((-1.05, -3.05), (1.05, -3.05), (1.05, -1.62), (-1.05, -1.62))]+[V((x, y, zr+.44)) for x, y in ((-.88, -2.70), (.88, -2.70), (.88, -2.02), (-.88, -2.02))], [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], chamfer=.03)
    for x in (-1, 1): hatch(h, top(x*1.85, -1.9), .64, .64); cowl(h, top(x*1.95, -.55), .15, .20)
    hm = 3.6; F = [(0, .30), (-1.15, -1.25), (1.15, -1.25)]; [h.tube([top(x, y), V((x*.06, -.28+(y+.28)*.06, zr+hm*.78))], .050, 10 if hi else 5) for x, y in F]; [h.lathe([(.13, 0), (.13, .025), (.055, .04)], top(x, y), Z, sg(14)) for x, y in F]; zt = zr+hm*.78; o = V((0, -.28, zt)); h.lathe([(0, -.10), (.10, -.06), (.10, .05), (.055, .08), (.045, hm*.20), (.06, hm*.205), (.06, hm*.22), (0, hm*.225)], o, Z, sg(16)); zz = zr+hm*.46; E = [V((lerp(x, x*.06, .59), lerp(y, -.28+(y+.28)*.06, .59), zz)) for x, y in F]; h.tube(E, .030, 7 if hi else 4, closed=True)
    for q in (-1, 1): slackrope(h, [top(q*2.80, y) for y in (.45, -.45, -1.35)], .74, (.72, .40)); slackrope(h, [top(q*(S.half(y, S.zr)-.12), y) for y in (-1.6, -2.3, -3.1)], .74, (.72, .40))
    for q in (-1, 1):
        n = S.sn(q, 9); nt = S.sn(q, -9); w = lambda y, z, o=.026: S.side(q, y, F0+z)+S.sn(q, y)*o
        ladder(h, w(-.02, .10), w(-.02, 2.2), n, w=.36, step=.27, mat='rail')
        D = F_(w(-2.02, 1.0), n, Z); h.box((.74, 1.56, .035), D, c=.03 if hi else 0); h.box((.62, 1.44, .035), D @ Matrix.Translation(V((0, 0, .032))), c=.02 if hi else 0); hi and [h.box((.13, .05, .03), D @ Matrix.Translation(V((-q*.31, b, .062)))) for b in (-.5, .5)]; hi and h.tube([D @ V((q*.20, -.12, .07)), D @ V((q*.20, -.12, .12)), D @ V((q*.20, .12, .12)), D @ V((q*.20, .12, .07))], .012, 5, 'rail')
        for y in (2.3, -.6): lug(h, w(y, .30), n, .045, .08)
        hi and [h.tube([w(a, z, .03), w(a, z, .11), w(b, z, .11), w(b, z, .03)], .015, 6, 'rail') for a, b, z in ((-.30, -.85, 1.15), (1.95, .30, 1.15))]
        hi and h.rivets([w(2.7, .98, .022), w(-.90, .98, .022)], n, .15, .012)
    yb = S.taper[1]-S.bow; nb = V((0, -1, 0)); backdoor(h, yb-.005, 0, F0+1.02, nb); [louvres(h, V((q*1.55, lerp(S.taper[1], yb, .55)-.01, F0+1.68)), S.sn(q, -9).lerp(nb, .8).normalized() if False else V((q*.30, -1, 0)).normalized(), .50, .34) for q in (-1, 1)]; [lamp(h, V((q*.60, yb-.005, F0+1.72)), nb, hi) for q in (-1, 1)]
    return finish(SPEC, base, h, c, g, GX, PROF, .0775, (), None)
