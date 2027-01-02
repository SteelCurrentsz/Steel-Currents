"""4 cm Flak 28, the Bofors the Kriegsmarine set on its cruisers from 1943: off a photograph taken aboard the Prinz Eugen at Philadelphia (her deck ring, the seats, the loader, the bent shields either side), its gun off the US Ordnance's side view of the same gun (bof1.py). The outside only."""
from bof1 import *
SPEC = dict(name='4 cm Flak 28 single', category='Medium AA', caliber_mm=40, bore_length_m=2.25, barrel_count=1, spacing=0, trunnion=(0, -.24, 1.12), muzzle=L, recoil=.20, elev=(-6, 90), traverse=(-180, 180),
            view=.9, centre=(0, .9, .9), ortho=7.4, side=(0, .9, .9), hero=(-4.0, 5.2, 2.4), hero2=(4.0, 5.2, 2.4), rear=(-3.8, -4.4, 2.6), show=14, check_elev=True, clear_r=0, gap=.004, mz=1.1)
def build():
    hi, T0, base, h, c, g = start(SPEC); sg = U.sg; kk = 6 if hi else 3
    base.lathe([(0, 0), (.86, 0), (.86, .02), (.80, .03), (.78, .07), (0, .07)], (0, 0, 0), Z, sg(64)); hi and bolts(base, (0, 0, .02), Z, .83, 28, .012, .011); h.lathe([(0, .075), (.72, .075), (.74, .09), (.74, .12), (.70, .135), (0, .135)], (0, 0, 0), Z, sg(56)); carriage(h, T0, .135, sg, hi)
    # the shields: three plates a side, each leaning its own way, stiffened at the joints, carried on struts
    for q in (-1, 1):
        P = lambda x, z: V((q*x, .86-.34*max(0, x-.55)-.62*(z-.55), z)); ins, out = .17, 1.06; J = (ins, .52, .84, out); zt = (1.62, 1.62, 1.56, 1.34); z0 = (.52, .40, .30, .42)
        for i in range(3):
            a, b = J[i], J[i+1]; W_ = [P(a, z0[i]), P(b, z0[i+1]), P(b, zt[i+1]), P(a, zt[i])]; n = (W_[1]-W_[0]).cross(W_[3]-W_[0]).normalized(); n = n if n.y > 0 else -n; h.plate(W_, n, .012); hi and h.rivets([p*.96+sum(W_, V((0, 0, 0)))*.01 for p in W_], n, .12, .009, closed=True) if 0 else None
            hi and [hexb(h, W_[0].lerp(W_[3], t).lerp(W_[1].lerp(W_[2], t), e), n, .011, .009, False) for t in (.08, .36, .64, .92) for e in (.10, .90)]
        for x, a, b in ((.52, .42, 1.60), (.84, .32, 1.54)): h.bar([P(x, a)-Y*.02, P(x, b)-Y*.02], Y, .05, .03)
        E = [P(ins, zt[0]), P(ins, z0[0]), P(.52, z0[1]), P(.84, z0[2]), P(out, z0[3]), P(out, zt[3]), P(.84, zt[2]), P(.52, zt[1])]; h.tube(E, .010, kk, closed=True); h.tube([V((q*.17, .40, .55)), P(.52, .70)-Y*.03], .020, kk); h.tube([V((q*.17, .42, .30)), P(.84, .50)-Y*.03], .020, kk); h.tube([V((q*.17, .20, .80)), P(.52, 1.25)-Y*.03], .018, kk)
    b = gun40(g, T0, 'Barrel_Recoil_L', sg, hi, sights=.42); h.dome = base.dome = 4
    return dict(apart=1, parts=[base, h, g, b], spec=SPEC, trunnion=T0, muzzles=[T0+Y*L], soot=(L-.3, L-.005))
