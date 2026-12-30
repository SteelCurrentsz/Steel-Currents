"""12 cm anti-aircraft rocket launcher, 28 rails in five shelves (6, 6, 6, 5, 5), as the wartime general arrangement shows it: 6.8 mm a line-drawing pixel.
A picture of the outside for the game: the rails are plain tubes, the rockets plain rounded plugs, every box a solid."""
from mountkit import *
import mountkit as U
from gunhouse127 import grab, port
SPEC = dict(name='IJN 12 cm 28-rail AA rocket launcher', category='Rocket launcher', caliber_mm=120, bore_length_m=1.5, barrel_count=28, trunnion=(0, 0, 1.17), muzzle=.80, recoil=0, elev=(5, 80), traverse=(-180, 180),
            view=.57, centre=(0, 0, 1.02), ortho=5.0, hero=(-7.0, 10.0, 4.4), hero2=(7.6, 8.4, 5.4), rear=(-5.6, -9.0, 5.0), show=30, check_elev=True, gap=.004, mz=1.3)
S = SPEC; T0 = V(S['trunnion']); PX, PZ = .155, .205; ROWS = [6, 6, 6, 5, 5]; BW, Y0, Y1 = .485, -.70, .70
def seats():
    out = []
    for r, n in enumerate(ROWS): z = (2-r)*PZ+.02; out += [((k-2.5)*PX+(0 if n == 6 else 0), z) for k in range(n)]
    return out
def rr(w, h, r, n=4):
    """Outline of an upright box with its two top corners rounded."""
    return [(-w, 0)]+[(-w+r-r*math.cos(t), h-r+r*math.sin(t)) for t in [pi/2*k/n for k in range(n+1)]]+[(w-r+r*math.sin(t), h-r+r*math.cos(t)) for t in [pi/2*k/n for k in range(n+1)]]+[(w, 0)]
def shell(h, x0, x1, y0, y1, z0, z1, q):
    """A man's flame shield: front, roof bent down into the outer side, inner side; open behind, plate 12 mm thick, a hood and a light in front."""
    r, n, t = .16, 5 if not U.LOD else 2, .014; xi, xo = (x0, x1) if q > 0 else (x1, x0); s = 1 if q > 0 else -1
    P = [(xi, z0), (xi, z1-.05), (xi+s*.05, z1)]+[(xo-s*r+s*r*math.sin(a), z1-r+r*math.cos(a)) for a in [pi/2*k/n for k in range(n+1)]]+[(xo, z0)]; m = len(P); c = ((x0+x1)/2, (z0+z1)/2); I = [(x+(t if x < c[0] else -t), z-(t if z > z1-.3 else 0)) for x, z in P]
    h.add([(x, y, z) for y in (y0, y1) for x, z in P], [(k, m+k, m+k+1, k+1) if s > 0 else (k+1, m+k+1, m+k, k) for k in range(m-1)]); h.add([(x, y, z) for y in (y0, y1-t) for x, z in I], [(k+1, m+k+1, m+k, k) if s > 0 else (k, m+k, m+k+1, k+1) for k in range(m-1)])
    h.add([(x, y0, z) for x, z in P]+[(x, y0, z) for x, z in I], [(k, k+1, m+k+1, m+k) if s > 0 else (m+k, m+k+1, k+1, k) for k in range(m-1)])
    L = [(x, y1, z) for x, z in P]; wx, wz = (x0+x1)/2, z1-.46; hole = [(wx+dx, y1, wz+dz) for dx, dz in ((-.17, -.07), (.17, -.07), (.17, .07), (-.17, .07))]; h.plate(L, (0, 1, 0), t, holes=[hole]); h.plate([(p[0], y1-.006, p[2]) for p in hole], (0, 1, 0), .004, 'glass')
    h.bar([(wx-.23, y1, wz+.10), (wx+.23, y1, wz+.10)], (0, 1, 0), .02, .09); [h.bar([(wx+e*.175, y1, wz-.09), (wx+e*.175, y1, wz+.10)], (0, 1, 0), .03, .019) for e in (-1, 1)]; h.bar([(wx-.19, y1, wz-.075), (wx+.19, y1, wz-.075)], (0, 1, 0), .03, .022)
    B = [V((x, y0+.01, z)) for x, z in P]; h.tube(B, .013, 5 if not U.LOD else 3, 'paint'); h.tube([V((x, y1-.004, z)) for x, z in P]+[V((*P[0], 0)).xzy*0+V((P[0][0], y1-.004, P[0][1]))], .011, 4 if not U.LOD else 3, 'paint')
    for k in range(m-1): h.rivets([(P[k][0], y1, P[k][1]), (P[k+1][0], y1, P[k+1][1])], (0, 1, 0), .1, .0, False) if False else None
    if U.LOD: return
    G = [V((x+(.045 if x < c[0] else -.045), y1, z-(.045 if z > z1-.2 else -.03 if z == z0 else 0))) for x, z in P]; h.rivets(G, (0, 1, 0), .085, .0115); h.rivets([(x0+.05, y1, z0+.04), (x1-.05, y1, z0+.04)], (0, 1, 0), .085, .0115)
    for yy in (y0+.05, (y0+y1)/2, y1-.045): h.rivets([(xo, yy, z0+.05), (xo, yy, z1-r-.02)], (s, 0, 0), .085, .0115); h.rivets([(xi+s*.09, yy, z1), (xo-s*r, yy, z1)], (0, 0, 1), .085, .0115)
    h.bar([(xo, y0+.03, lerp(z0, z1, .42)), (xo, y1-.03, lerp(z0, z1, .42))], (s, 0, 0), .04, .012); [h.tube([(xo-s*.01, y, z), (xo+s*.06, y, z), (xo+s*.06, y+.26, z), (xo-s*.01, y+.26, z)], .011, 5, 'rail') for y, z in ((-.18, z0+.35), (-.18, z0+.68), (-.18, z0+1.02))]
def build():
    base = Part('Base_Static'); h = Part('Housing_Static'); g = Part('Elev_Group', T0); sg = U.sg
    base.lathe([(.93, 0), (.93, .05), (.90, .065), (.80, .065), (.80, .15), (.3, .15)], (0, 0, 0), (0, 0, 1), sg(40)); [base.rivet((.865*math.cos(a), .865*math.sin(a), .065), (0, 0, 1), .02) for a in [2*pi*(k+.5)/20 for k in range(20)]]
    h.lathe([(.86, .155), (.87, .165), (.87, .215), (.85, .23), (0, .23)], (0, 0, 0), (0, 0, 1), sg(40)); h.lathe([(.16, .23), (.16, .28), (.13, .30), (0, .30)], (0, 0, 0), (0, 0, 1), sg(16))
    fl = [(-1.515, -.62), (-1.515, .595), (-.62, .595), (-.62, -.62)]
    for q in (-1, 1):
        # floor under each man, on two brackets
        P = [(q*x, y, .27) for x, y in fl]; h.plate(P, (0, 0, 1), .035); [h.bar([(q*.55, y, .20), (q*1.46, y, .235)], (0, 0, -1), .05, .06) for y in (-.45, .35)]
        if not U.LOD: [h.bar([(q*(x-.035), y-.02, .27), (q*(x+.035), y+.02, .27)], (0, 0, 1), .012, .005) for x in [.72+.11*i for i in range(7)] for y in [-.52+.14*j for j in range(8)]]
        # the arm that carries the rack: a boxed post, broad at its foot
        A = [(-.34, .23), (.34, .23), (.15, .80), (.11, 1.17), (.06, 1.27), (-.06, 1.27), (-.11, 1.17), (-.15, .80)]; x0 = q*.555
        h.plate([(x0+q*.035, y, z) for y, z in A], (q, 0, 0), .07, holes=[[(x0+q*.035, .13*math.cos(t)*(1.0), .50+.15*math.sin(t)) for t in [2*pi*k/sg(12) for k in range(sg(12))]]])
        C = [V((x0+q*.035, y, z)) for y, z in A]; [h.bar([a, b], (q, 0, 0), .025, .035) for a, b in zip(C, C[1:]+C[:1])]; h.lathe([(.10, .0), (.10, .075), (.08, .09), (.045, .09), (.045, .12), (0, .125)], (q*.58, 0, 1.17), (q, 0, 0), sg(16)); [h.rivet((q*.67, .08*math.cos(t), 1.17+.08*math.sin(t)), (q, 0, 0), .010) for t in [2*pi*k/6 for k in range(6)]]
        [h.rivet((x0+q*.036, y, .27), (q, 0, 0), .013) for y in (-.27, -.16, .16, .27)]
        # motor, gearing, handwheel, seat, sight, boxes and their cables
        h.lathe([(0, -.17), (.09, -.17), (.115, -.14), (.115, .14), (.09, .17), (.04, .17), (.04, .22), (0, .22)], (q*.86, .20, .42), (0, 1, 0), sg(16)); h.box((.26, .30, .05), frame((q*.86, .20, .27), (0, 0, 1), (0, 1, 0)), c=.012); [h.lathe([(.12, y-.012), (.12, y+.012)], (q*.86, .20, .42), (0, 1, 0), sg(16)) for y in (-.06, .06)]
        h.box((.16, .22, .20), frame((q*.80, .28, .72), (0, -1, 0)), c=.02); h.tube([(q*.80, .28, .62), (q*.84, .24, .52)], .03, sg(10)); ax = V((0, -1, .45)).normalized() if q < 0 else V((0, -.25, 1)).normalized(); hc = V((q*.98, .02, .92)); h.tube([(q*.80, .2, .76), (q*.9, .1, .84), hc], .02, 6, 'gun')
        F = frame(hc, ax); k_ = 16 if not U.LOD else 8; h.tube([F @ V((.17*math.cos(t), .17*math.sin(t), .02)) for t in [2*pi*i/k_ for i in range(k_)]], .013, 6 if not U.LOD else 3, 'gun', closed=True); [h.tube([F @ V((0, 0, .01)), F @ V((.17*math.cos(t), .17*math.sin(t), .02))], .009, 4 if not U.LOD else 3, 'gun') for t in (pi/2, pi/2+2*pi/3, pi/2+4*pi/3)]; h.lathe([(0, 0), (.03, 0), (.03, .03), (0, .035)], hc, ax, 8, 'gun'); h.lathe([(.012, .02), (.016, .09), (.02, .11), (0, .12)], F @ V((.17, 0, 0)), ax, 6, 'wood')
        h.tube([(q*1.02, -.10, .27), (q*1.02, -.14, .55), (q*1.02, -.30, .66)], .025, 6); h.lathe([(0, 0), (.12, 0), (.18, .02), (.19, .045), (.15, .035), (0, .022)], (q*1.02, -.34, .66), (0, 0, 1), sg(16), 'dark'); h.box((.30, .18, .035), frame((q*1.02, -.53, .86), (0, 1, .12)), 'canvas', c=.012); [h.tube([(q*1.02+e*.09, -.45, .66), (q*1.02+e*.09, -.54, .70), (q*1.02+e*.09, -.55, .92)], .010, 5 if not U.LOD else 3, 'rail') for e in (-1, 1)]
        h.tube([(q*.66, 0, 1.20), (q*.74, 0, 1.38), (q*1.08, .02, 1.38)], .022, 6, 'paint'); h.tube([(q*1.05, .02, 1.38), (q*1.05, .02, 1.46)], .012, 5, 'gun'); R_ = 12 if not U.LOD else 6
        for rad in (.065, .032): h.tube([(q*1.05+rad*math.cos(t), .02, 1.525+rad*math.sin(t)) for t in [2*pi*i/R_ for i in range(R_)]], .0045, 3, 'gun', closed=True)
        if not U.LOD: [h.tube([(q*1.05-.065*math.cos(t), .02, 1.525-.065*math.sin(t)), (q*1.05+.065*math.cos(t), .02, 1.525+.065*math.sin(t))], .0035, 3, 'gun') for t in (0, pi/2)]
        h.box((.14, .24, .11), frame((q*.66, -.22, .62), (q, 0, 0)), 'paint', c=.012); [h.rivet((q*.771, -.22+a*.045, .62+b*.09), (q, 0, 0), .008) for a in (-1, 1) for b in (-1, 1)]
        h.tube(spline([(q*.72, -.22, .52), (q*.74, -.26, .38), (q*.66, -.2, .29), (q*.4, -.12, .26), (0, 0, .27)], 3 if not U.LOD else 1), .014, 5 if not U.LOD else 3, 'dark'); h.tube(spline([(q*.70, -.2, .74), (q*.70, -.17, .95), (q*.645, -.10, 1.14)], 3 if not U.LOD else 1), .013, 5 if not U.LOD else 3, 'dark')
        shell(h, *sorted((q*.70, q*1.52)), -.60, .60, .27, 1.98, q)
    h.box((.24, .30, .22), frame((-1.30, -.40, .27), (0, 0, 1), (0, 1, 0)), 'dark', c=.015); h.box((.20, .04, .02), frame((-1.30, -.40, .49), (0, 0, 1), (0, 1, 0)), 'brass')
    # the rack: shelves with their saddles, a sheathed case round them, the notch low on the port side for the leads
    zt, zb = 2.5*PZ+.03, -2.5*PZ-.01; X5 = 2.0*PX+.02; Z5 = -.5*PZ-PZ+.105
    prof = [(-BW, zt), (-BW, zb), (X5, zb), (X5, Z5), (BW, Z5), (BW, zt)]; t = .012; Pf = lambda x, y, z: T0+V((x, y, z)); m = len(prof); cx, cz = 0, .1
    ins = [(x-math.copysign(t, x) if (x, z) != (X5, Z5) else x-t, z-t if z > 0 else z+t) for x, z in prof]; ya, yb = Y0+.10, Y1-.06
    g.add([Pf(x, y, z) for y in (ya, yb) for x, z in prof], [(k, (k+1) % m, m+(k+1) % m, m+k) for k in range(m)]); g.add([Pf(x, y, z) for y in (ya, yb) for x, z in ins], [(m+k, m+(k+1) % m, (k+1) % m, k) for k in range(m)]); [g.add([Pf(x, y, z) for x, z in prof]+[Pf(x, y, z) for x, z in ins], [(k, (k+1) % m, m+(k+1) % m, m+k) if y == ya else (m+k, m+(k+1) % m, (k+1) % m, k) for k in range(m)]) for y in (ya, yb)]
    for y in (ya+.02, -.12, .12, yb-.02): L = [Pf(x, y, z) for x, z in prof]; [g.bar([a, b], (V((b-a).z, 0, -(b-a).x) if k != 0 else V((-1, 0, 0))) if False else ((a+b)/2-Pf(0, y, .05))*V((1, 0, 1)), .045, .016) for k, (a, b) in enumerate(zip(L, L[1:]+L[:1]))]
    for yy in ((ya+.075, -.065, .065, yb-.075) if not U.LOD else ()): g.rivets([Pf(-BW+.03, yy, zt), Pf(BW-.03, yy, zt)], (0, 0, 1), .085, .010); [g.rivets([Pf(q*BW, yy, (zb if q < 0 else Z5)+.04), Pf(q*BW, yy, zt-.04)], (q, 0, 0), .085, .010) for q in (-1, 1)]
    for r, n in enumerate(ROWS):
        z = (2-r)*PZ+.02-.082; xe = BW-.012 if n == 6 else X5-.012; g.box((xe+BW-.012, Y1-Y0-.10, .010), Matrix.Translation(Pf((xe-BW+.012)/2, .02, z-.006)))
        for k in range(n):                                            # the saddle either side of each rail
            if U.LOD: break
            x = (k-2.5)*PX
            for y in (Y0+.13, .0, Y1-.10): g.add([Pf(x-.072, y, z), Pf(x-.034, y, z), Pf(x-.072, y, z+.052), Pf(x+.034, y, z), Pf(x+.072, y, z), Pf(x+.072, y, z+.052)], [(0, 1, 2), (2, 1, 0), (3, 4, 5), (5, 4, 3)])
    for x, z in seats():
        o = Pf(x, 0, z); r = .064; s_ = 12 if not U.LOD else 7; g.lathe([(r-.004, Y0), (r, Y1+.06), (r+.004, Y1+.065), (r+.004, Y1+.10), (r-.006, Y1+.10), (r-.0065, Y1-.10)] if not U.LOD else [(r-.004, Y0), (r, Y1+.10), (r-.0065, Y1+.10), (r-.0065, Y1-.02)], o, (0, 1, 0), s_, 'gun')
        g.lathe([(r-.0065, Y1-.10 if not U.LOD else Y1-.02), (.050, Y1-.10 if not U.LOD else Y1-.02), (.047, Y1-.02), (.034, Y1+.035), (0, Y1+.072)][:None if not U.LOD else 2]+([] if not U.LOD else [(0, Y1+.03)]), o, (0, 1, 0), s_, 'paint'); g.lathe([(r-.004, Y0), (.020, Y0+.010), (.016, Y0-.03), (0, Y0-.032)] if not U.LOD else [(r-.004, Y0), (0, Y0)], o, (0, 1, 0), s_, 'dark')
    # the trunnions, the elevating arc below, the junction box and the leads up the back
    for q in (-1, 1): g.lathe([(.11, 0), (.11, .014), (.06, .02), (.05, .028)], Pf(q*BW, 0, 0), (q, 0, 0), sg(16)); g.bar([Pf(q*(BW+.0), -.30, -.20 if q < 0 else -.10), Pf(q*BW, 0, .0), Pf(q*BW, .30, -.20 if q < 0 else -.10)], (q, 0, 0), .06, .014)
    g.box((.12, .30, .055), frame(Pf(-BW, -.42, .28), (-1, 0, 0)), c=.01); [g.rivet(Pf(-BW-.055, -.42+a*.04, .28+b*.12), (-1, 0, 0), .007) for a in (-1, 1) for b in (-1, 1)]
    for r, n in enumerate(ROWS): z = (2-r)*PZ+.02-.055; g.tube([Pf(-BW+.03, Y0-.02, z), Pf((n-3.0)*PX+.02, Y0-.02, z)], .008, 4 if not U.LOD else 3, 'dark', cap=False)
    g.tube([Pf(-BW+.03, Y0-.02, zb+.05), Pf(-BW+.03, Y0-.02, zt-.05)], .013, 5 if not U.LOD else 3, 'dark')
    for y in (-.45, .45): grab(g, frame(Pf(0, y, zt), (0, 0, 1), (0, 1, 0)), .24, .06, .010)
    tips = [('Muzzle_Tip_%02d' % (i+1), Pf(x, Y1+.10, z), 'Elev_Group') for i, (x, z) in enumerate(seats())]
    return dict(parts=[base, h, g], spec=S, trunnion=T0, muzzles=[t[1] for t in tips], tips=tips, soot=(.4, .8))
