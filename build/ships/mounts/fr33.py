"""330 mm/50 quadruple turret, Modele 1931, of the Dunkerque and the Strasbourg, traced off photographs: the Strasbourg's two turrets from right ahead in 1938 and down over their roofs from her bridge. Two cameras and one house, which stands in each picture twice,
fitted together (trace/stra.py): the covers over the slots with their arched after edges, the piped canvases, the rangefinder's arms, the roof that falls to the face. The pitch of the guns, their length, lift and recoil are published figures. The outside only."""
from frturret import *
GX = (-2.96, -1.27, 1.27, 2.96); TY = 3.96; L = 2.28+12.54-TY
SPEC = dict(name='330 mm/50 quadruple turret, Modele 1931 (Dunkerque class)', category='Main battery', caliber_mm=330, bore_length_m=16.5, barrel_count=4, spacing=1.69, trunnion=(0, TY, 2.08), muzzle=L, recoil=1.15, elev=(-5, 35), traverse=(-150, 150),
            view=3.55, centre=(-.3, 3.1, 2.0), ortho=33, side=(0, 2.2, 1.4), hero=(-5.6, 7.4, 3.4), hero2=(5.5, 7.0, 3.6), rear=(-5.0, -7.2, 3.5), show=12, check_elev=True, clear_r=0, gap=.02, mz=3.0)
A = Shell([(-7.04, .62, .15, 2.40, .12, 3.57), (-6.64, .62, 4.40, 2.40, 4.13, 3.55), (-4.2, .62, 5.45, 2.36, 4.06, 3.375), (-.74, .62, 6.02, 2.33, 3.98, 3.12)], (4.49, .62, 4.70), (4.70, 2.40), (4.24, 2.76, 3.82), GX, .54, .66, .62)
def more(h, A, hi):
    for q in (-1, 1):
        p, n = A.at(q, 1.30, 1.42); p = p+n*.10; r = .36; E = F_(p, n, Y); h.lathe([(0, -.30), (r+.16, -.30), (r+.16, .035), (r+.03, .04), (r+.01, .10), (r-.03, .15), (0, .16)], p, n, U.sg(36)); [hexb(h, E @ V(((r+.10)*math.cos(a), (r+.10)*math.sin(a), .035)), n, .024, .022, False) for a in [2*pi*i/12 for i in range(12)]]
        P = [A.top(q*(A.half(y)-.10), y) for y in [lerp(3.9, -6.3, i/20) for i in range(21)]]; [h.rivet(p, A.rn(p.y), .036) for p in P]; [h.rivet(A.at(q, y, 1.9)[0], A.at(q, y, 1.9)[1], .034) for y in [lerp(3.7, -6.0, i/16) for i in range(17)]]
        [h.rivet(A.top(q*x, y), A.rn(y), .040) for x, y in ((3.3, -1.2), (2.4, -1.2), (1.9, -1.2), (1.9, -2.2), (1.9, -2.7), (3.6, -6.1), (2.6, -6.15), (1.3, -6.2), (.5, -6.35), (1.3, .3))]
    seam(h, A.top(0, 2.85), A.top(0, -.88), A.rn(0), .012); a, b = A.F[0], A.R[0]; seam(h, V((0, a.y-.004, a.z+.05)), V((0, b.y-.004, b.z-.05)), -Y, .016)
    for x in (-3.2, -1.6, 1.6, 3.2): y = lerp(-7.04, -6.64, (abs(x)-.12)/4.0); hi and h.box((.10, .06, .16), F_((x, y-.005, 3.38), -Y, Z), c=.01)
def build():
    r = [(.400, .45), (.436, .60), (.430, 1.28), (.398, 3.98), (.352, 6.58), (.300, 9.28), (.276, L-.50), (.272, L-.36), (.292, L-.30), (.296, L-.05), (.286, L)]
    return quad(SPEC, A, GX, r, .165, (),
        dict(ring=(5.60, .58), deep=(2.3, 2.70), band=.10, boxes=(), peris=(), rf=(-4.96, 2.83, 6.56, 1.12, .63, .50), lens=(.44, .80), ladder=None, lockers=(), jacks=(), knee=False, joints=[],
             hatches=(), vents=(), eyes=((3.5, -5.9),), seams=(-.90,), ribs=((2.6, -6.2, 2.20, 2.08),), cross=(), domes=((0, 3.43, .44, .44),), more=more,
             steps=(((2.77, .525), (3.50, .52), (3.78, .47), (4.05, .42)), (.25, .17, .09), .46), cleats=((.52, 4.13),), sheath=(-.45, .485, .9, .465), canvas=(.535, .68, 2.74, 1.33, .54, .70, .50, 1.63, .445), rungs=(.90, 2.54, .235, .40), rods=((3.72, 4.10, 3.96, -5.6),), slits=((3.9, 2.52),)))
