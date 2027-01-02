"""15 cm/55 twin casemate mounting, Dopp MPL C/36, of the aircraft carrier Graf Zeppelin: shaped off the photograph of one going into her on 21 August 1939 (Bundesarchiv RM 25 Bild-50), its size off the published distance between its guns, 80 cm. She never had her guns: the barrels are those of the same gun aboard the Scharnhorst and the Graf Spee.
A drum of plate that turns with the guns and fills the casemate's mouth, open behind below a deep band, hung clear of the round platform on brackets; two slots before, each with its curved guard. The outside only."""
from smallguns import *
from sovturret import *
GX = (-.40, .40); YT, ZT = .05, 1.52; L = 6.2; RS, Z0, Z1 = 1.56, .74, 3.06; SW = .275; SB, ST = .98, 2.94
SPEC = dict(name='15 cm/55 twin casemate mounting, Dopp MPL C/36 (Graf Zeppelin)', category='Secondary battery', caliber_mm=150, bore_length_m=7.8, barrel_count=2, spacing=.80, trunnion=(0, YT, ZT), muzzle=L, recoil=.37, elev=(-10, 37), traverse=(-60, 60),
            view=2.0, centre=(0, 1.2, 1.4), ortho=16, side=(0, 1.3, 1.6), hero=(-4.9, 5.8, 2.6), hero2=(4.9, 5.8, 2.6), rear=(-3.2, -5.6, 2.2), show=12, check_elev=True, clear_r=0, gap=.008, mz=1.9)
def build():
    hi, T0, base, h, c, g = start(SPEC); sg = U.sg; kk = 6 if hi else 3
    base.lathe([(.5, 0), (.98, 0), (.98, .05), (.90, .07), (.90, .17), (.86, .19), (.5, .19)], (0, 0, 0), Z, sg(64)); hi and bolts(base, (0, 0, .05), Z, .94, 28, .016, .015)
    h.lathe([(0, .19), (1.52, .19), (1.52, .215), (1.50, .24), (0, .24)], (0, 0, 0), Z, sg(72)); h.lathe([(0, .241), (1.46, .241), (1.46, .246), (0, .246)], (0, 0, 0), Z, sg(64), 'tread')
    P = lambda a, z, r=RS: V((r*math.sin(a), r*math.cos(a), z)); N = 72 if hi else 32; bk = math.asin(.90/RS)                    # a: from dead ahead round to starboard
    def wall(a0, a1, z0, z1, r=RS, t=.035, n=None, mat='paint'):
        k = n or max(1, round(abs(a1-a0)/(2*pi)*N)); A = [lerp(a0, a1, i/k) for i in range(k+1)]; m = k+1; VS = [P(a, z, r_) for r_ in (r, r-t) for z in (z0, z1) for a in A]; F = []
        for i in range(k): F += [(i, i+1, m+i+1, m+i)[::-1], (2*m+i, 2*m+i+1, 3*m+i+1, 3*m+i), (m+i, m+i+1, 3*m+i+1, 3*m+i)[::-1], (i, i+1, 2*m+i+1, 2*m+i)]
        h.add(VS, F+[(0, m, 3*m, 2*m)[::-1], (m-1, 2*m-1, 4*m-1, 3*m-1)], mat)
    s0, s1 = math.asin((.40-SW)/RS), math.asin((.40+SW)/RS); zb = Z1-.66
    wall(-s0, s0, Z0, Z1); [wall(*sorted((q*s1, q*(pi-bk))), Z0, Z1) for q in (-1, 1)]; [wall(*sorted((q*s0, q*s1)), Z0, SB) for q in (-1, 1)]; [wall(*sorted((q*s0, q*s1)), ST, Z1) for q in (-1, 1)]; wall(pi-bk, pi+bk, zb, Z1)
    full = [P(2*pi*i/N, Z1) for i in range(N)]; h.tube(full, .022, kk, closed=True); h.add([P(2*pi*i/N, Z1-.01, RS-.02) for i in range(N)], [tuple(range(N))[::-1]], 'paint'); h.tube([P(lerp(-(pi-bk), pi-bk, i/N), Z0) for i in range(N+1)], .020, kk); h.tube([P(pi-bk, Z0), P(pi-bk, zb)]+[P(lerp(pi-bk, pi+bk, i/10), zb) for i in range(11)]+[P(pi+bk, Z0)], .020, kk)
    hi and [h.rivets([P(a, z) for a in [lerp(-(pi-bk-.05), pi-bk-.05, i/90) for i in range(91)] if z > ST or z < SB or not s0-.03 < abs(a) < s1+.03], lambda p: V((p.x, p.y, 0)).normalized(), .17, .013) for z in (Z0+.06, Z1-.07)]
    for q in (-1, 1):
        for a in (.62, 1.15, 1.85): u = P(q*a, 0, 1); [h.bar([u*r0+Z*.24, u*r0+Z*.52, u*(RS-.03)+Z*(Z0+.10)], Z.cross(u), .09, .045) for r0 in (1.34,)]
        a = q*(pi-bk); u = P(a, 0, 1); h.bar([u*1.38+Z*.24, u*1.38+Z*(Z0+.02)], u, .10, .06)
        seam(h, P(q*1.02, Z0+.02), P(q*1.02, Z1-.02), P(q*1.02, 0, 1), .010); hi and [h.rivets([P(q*(1.02+e), Z0+.1), P(q*(1.02+e), Z1-.1)], P(q*1.02, 0, 1), .17, .012) for e in (-.04, .04)]
        ring = [P(q*a, z, RS+.006) for a, z in ((s0, SB), (s1, SB), (s1, ST), (s0, ST))]; h.tube(ring, .018, kk, closed=True); h.lathe([(0, 0), (.07, 0), (.07, .035), (.03, .045), (0, .045)], P(q*.72, 2.12, RS-.004), P(q*.72, 0, 1), sg(20)); F = F_(P(q*.72, 1.92, RS+.002), P(q*.72, 0, 1), Z); h.box((.34, .24, .03), F, c=.008 if hi else 0); h.box((.25, .14, .034), F, 'glass', c=0); h.box((.40, .03, .11), F @ Matrix.Translation(V((0, .14, 0))), c=0)
        # within, past the open back: the carriage's cheeks, the seats, the wheels, the traverse motor on its end
        h.plate([V((q*.80, y, z)) for y, z in ((-.66, .24), (.60, .24), (.24, ZT+.18), (-.22, ZT+.18))], X*q, .10); h.lathe([(0, 0), (.17, 0), (.17, .04), (.08, .055), (0, .055)], V((q*.90, YT, ZT)), X*q, sg(26)); h.bar([V((q*1.10, -.70, .24)), V((q*1.10, -.70, .74))], X, .08, .08); h.lathe([(0, 0), (.17, 0), (.18, .03), (.15, .055), (0, .05)], V((q*1.10, -.70, .74)), Z, sg(20)); wheel(h, V((q*1.10, -.18, 1.20)), V((0, -1, .2)), .16); h.bar([V((q*1.10, -.14, .24)), V((q*1.10, -.14, 1.18))], X, .10, .10)
    carve(h, (-.86, -.78, .24), (.86, -.50, .62), [(V((0, -.78, .5)), V((0, -.6, .8)))], c=.02); h.lathe([(0, 0), (.15, 0), (.15, .10), (.13, .12), (.13, .42), (0, .42)], V((.95, -.95, .44)), V((.25, -1, 0)).normalized()*-1, sg(24)); h.tube([V((-.7, -.80, .55)), V((-.1, -.90, .40)), V((.3, -.86, .34)), V((.9, -.8, .44))], .025, kk, 'dark')
    # --- what lifts: each gun's curved guard, its cradle and breech, plain solids, the buffer over it, the gun
    g.lathe([(0, -.66), (.11, -.66), (.11, .66), (0, .66)], T0, X, sg(20)); bars = []
    for i, x in enumerate(GX):
        o = T0+X*x; rg = 1.26; w = SW-.03; A = [pi/180*a for a in range(-56, 59, 6 if hi else 12)]; m = len(A); g.add([o+V((e*w, r*math.cos(a), r*math.sin(a))) for r in (rg, rg-.05) for a in A for e in (-1, 1)], [(2*k, 2*k+1, 2*k+3, 2*k+2) for k in range(m-1)]+[(2*m+2*k, 2*m+2*k+2, 2*m+2*k+3, 2*m+2*k+1) for k in range(m-1)], 'paint')
        carve(g, (x-.23, YT-1.15, ZT-.25), (x+.23, YT+.60, ZT+.25), [], c=.035); g.lathe([(0, -.62), (.235, -.62), (.25, -.60), (.25, 0), (0, 0)], o-Y*.86, Y, sg(32)); g.lathe([(0, 0), (.15, 0), (.15, .01), (0, .01)], o-Y*1.475, -Y, sg(24), 'dark'); g.lathe([(0, -1.0), (.075, -1.0), (.075, 1.0), (0, 1.0)], o+Z*.34, Y, sg(18)); [g.tube([o+V((e*.17, -1.05, -.20)), o+V((e*.17, .55, -.20))], .035, kk) for e in (-1, 1)]; g.lathe([(.17, .55), (.230, .55), (.230, 1.34), (.222, 1.36), (.17, 1.42)], o, Y, sg(36))
        b = Part('Barrel_Recoil_'+'LR'[i], o); bars.append(b); b.lathe([(.12, 1.2), (.212, 1.2), (.212, 3.30), (.198, 3.32), (.170, 3.34), (.128, L-.30), (.124, L-.05), (.116, L), (.075, L), (.075, L-.02)], o, Y, sg(40)); b.lathe([(.075, L-.02), (.075, L-.7), (0, L-.7)], o, Y, sg(20), 'bore'); hi and b.tube([o+V((.214*math.cos(a), 3.26, .214*math.sin(a))) for a in [2*pi*k/32 for k in range(32)]], .008, 5, closed=True)
    h.dome = base.dome = 4
    return dict(apart=1, parts=[base, h, g]+bars, spec=SPEC, trunnion=T0, muzzles=[T0+V((x, L, 0)) for x in GX], soot=(L-.45, L-.01))
