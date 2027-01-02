"""12.7 cm/40 Type 89 single, model B1, of the Matsu class escort destroyers: the gun off the one photographed on Guam, standing in the single guns' cheeks (jpha.py); ahead of it the low bent spray shield that the photograph of the Take under way shows on her forecastle. The outside only."""
from jpha import *
L = 3.85; T0 = V((0, 0, 1.86))
SPEC = dict(name='12.7 cm/40 Type 89 single, model B1 (Matsu class)', category='Main battery', caliber_mm=127, bore_length_m=5.284, barrel_count=1, spacing=0, trunnion=tuple(T0), muzzle=L, recoil=.32, elev=(-8, 75), traverse=(-150, 150),
            view=1.7, centre=(0, .5, 1.4), ortho=11, side=(0, .8, 1.3), hero=(-4.9, 5.4, 2.5), hero2=(4.9, 5.3, 2.7), rear=(-3.9, -5.2, 2.5), show=30, clear_r=0, gap=.006, mz=1.5)
def P127(L): return [(.10, .2), (.162, .52), (.162, 1.10), (.150, 1.14), (.140, 1.85), (.134, 1.90), (.100, L-.26), (.098, L-.18), (.112, L-.11), (.114, L-.03), (.106, L)]
def shield(h, T0, hi):
    k = 8 if hi else 4; B = Bent([(1.42, .30), (1.40, 1.15), (1.30, 1.75)]+[(.55+.74*math.cos(a), 1.92+.74*math.sin(a)) for a in [lerp(.15, pi/2, i/k) for i in range(k+1)]]+[(.05, 2.66)]); E = B.D[-1]; w = .30; W = 1.32; va = B.v_z(1.20)
    for a, b in ((-W, -w), (w, W)): B.sheet(h, a, b, 0, E)
    B.sheet(h, -w, w, 0, va); [B.lip(h, e*w, va, E) for e in (-1, 1)]; h.tube([V((-w, *B.at(va)[0].yz)), V((w, *B.at(va)[0].yz))], .016, 6 if hi else 3); kk = 6 if hi else 3
    for q in (-1, 1):
        P = [V((q*W, p.y, p.z)) for p, n in B.part(0, E)]+[V((q*W, -.30, 2.60)), V((q*W, -.05, .30))]; h.plate(P, X*q, .022); h.tube(P, .016, kk, closed=True); hi and h.rivets(inset(P, X*q, .05), X*q, .12, .011, closed=True); [h.bar([V((q*W, y0, z)), V((q*W, y1, z))], X*q, .07, .03) for z, y0, y1 in ((.95, 1.38, -.10), (1.75, 1.28, -.22))]
        F = B.frame(q*.82, B.v_z(1.62)); h.box((.34, .32, .02), F, c=.01 if hi else 0); h.box((.25, .22, .01), F @ Matrix.Translation(V((0, 0, .018))), 'glass'); h.box((.42, .03, .13), F @ Matrix.Translation(V((0, .18, 0))), c=.005 if hi else 0); [grabs(h, B.frame(q*1.12, B.v_z(z)), 1) for z in (.60, .88, 1.14)]
        h.plate([V((q*.48, 1.40, .30)), V((q*W, 1.38, .30)), V((q*W, .50, .24)), V((q*.48, .84, .24))], Z, .02, 'tread')
def build(): return ha(SPEC, dict(prof=P127, bore=.0635, shield=shield))
