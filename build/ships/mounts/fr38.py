"""380 mm/45 quadruple turret, Modele 1935, of the Richelieu and the Jean Bart, traced off photographs: the Richelieu's two turrets from above and ahead coming into New York in 1943, both again from off her port bow that August (80-G-78789), and her Turret I opened up in 1968.
Five cameras and one house fitted together (trace/rich.py): the roof that falls to the face from a crease two thirds aft, the long wing plates that widen and rise going aft, the stepped plates over the slots, the squared rangefinder arms. The pitch of the guns, their length, lift and recoil are published figures. The outside only."""
from frturret import *
TY = 3.62; GX = (-3.425, -1.475, 1.475, 3.425); L = 2.95+13.25-TY
SPEC = dict(name='380 mm/45 quadruple turret, Modele 1935 (Richelieu class)', category='Main battery', caliber_mm=380, bore_length_m=17.25, barrel_count=4, spacing=1.95, trunnion=(0, TY, 2.02), muzzle=L, recoil=1.325, elev=(-5, 35), traverse=(-150, 150),
            view=3.9, centre=(-.3, 3.4, 2.2), ortho=36, side=(0, 2.4, 1.5), hero=(-5.6, 7.4, 3.4), hero2=(5.5, 7.0, 3.6), rear=(-5.0, -7.2, 3.5), show=12, check_elev=True, clear_r=0, gap=.02, mz=3.2)
A = Shell([(-8.30, .62, .15, 3.40, .12, 4.01), (-7.90, .62, 4.95, 3.36, 4.50, 4.00), (-7.25, .60, 5.50, 3.30, 4.48, 3.98), (-5.0, .56, 5.82, 3.20, 4.46, 3.92), (-2.95, .55, 5.95, 3.12, 4.44, 3.83), (1.0, .58, 5.85, 3.00, 4.48, 3.445)], (5.35, .67, 5.20), (5.30, 2.63), (4.24, 3.12, 4.54), GX, .61, 1.02, .17)
def more(h, A, hi):
    for q in (-1, 1):
        for v in (.98, 1.03): studs(h, [A.at(q, y, v)[0] for y in [lerp(4.1, -7.1, i/24) for i in range(25)]], lambda p, v=v: A.at(q, p.y, v)[1], .46, .026)
        studs(h, [A.top(q*(A.half(y)-.10), y) for y in [lerp(4.0, -7.6, i/24) for i in range(25)]], A.rn(0), .46, .026)
        seam(h, A.top(q*2.45, 2.0), A.top(q*2.35, -2.9), A.rn(0), .012); seam(h, A.top(q*2.35, -3.0), A.top(q*2.25, -8.0), A.rn(-5), .012)
        for y in (-5.6, -3.2, -1.0, .9): p, n = A.at(q, y, .90); F = F_(p, n, Z); h.box((.42, .09, .05), F, c=.01 if hi else 0); h.box((.36, .16, .025), F @ Matrix.Translation(V((0, -.10, 0))) , c=.008 if hi else 0)
        p, n = A.at(q, 3.35, .62); h.lathe([(0, -.05), (.20, -.05), (.20, .04), (.13, .06), (.12, .22), (.16, .24), (.16, .30), (.10, .32), (.09, .29), (0, .28)], p, n, U.sg(24))
        # the rod the slots' lacing runs on, up each side of a port, its clips
        for x in GX:
            e = q; K = [A.face(x+e*(A.w+.10), lerp(.90, 2.92, i/8)) for i in range(9)]; hi and [h.box((.11, .09, .05), F_(p, A.nf, Z), c=.008) for p in K]; h.tube([p+A.nf*.055 for p in K], .014, 6 if hi else 3, 'rail')
    a, b = A.F[0], A.R[0]; seam(h, V((0, a.y-.004, a.z+.05)), V((0, b.y-.004, b.z-.05)), -Y, .016)
    for x, y in ((-.36, .9), (.30, .9), (-.02, .45)): h.lathe([(0, -.01), (.075, -.01), (.075, .03), (.045, .05), (0, .05)], A.top(x, y), A.rn(y), 14, 'dark')
    for q in (-1, 1): h.plate([V((q*a, -7.90-.40*(1-abs(a)/4.95)-.02, z)) for a, z in ((1.5, .85), (2.35, .85), (2.35, 2.45), (1.5, 2.45))], V((q*.08, -1, 0)), .05)
def build():
    r = [(.430, .45), (.468, .60), (.465, 3.40), (.440, 3.52), (.425, 5.2), (.405, 5.26), (.385, 7.4), (.368, 7.46), (.330, 10.0), (.306, L-.50), (.300, L-.34), (.322, L-.27), (.325, L-.05), (.315, L)]
    return quad(SPEC, A, GX, r, .190, (),
        dict(ring=(6.60, .55), deep=(1.9, 3.00), band=.10, boxes=(), peris=(), rf=(-5.92, 3.16, 7.50, .78, .66, .26), lens=(.40, .84), ladder=None, lockers=(), jacks=(), knee=False, joints=[-5.0, 1.0],
             hatches=(), vents=(), eyes=((4.1, -7.2),), seams=(-2.95,), cross=(), domes=((0, 3.42, .40, .44),), more=more,
             steps=(((2.05, .72), (2.92, .70), (3.36, .65), (3.92, .56)), (.32, .21, .11), 0), sheath=(-.55, .565, 3.52, .535), rungs=(.92, 2.92, .29, .34)))
