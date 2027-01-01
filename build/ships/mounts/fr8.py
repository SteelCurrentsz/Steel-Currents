"""203 mm/50 twin turret, Modele 1924, of the cruisers Duquesne, Tourville, Suffren, Colbert, Foch and Dupleix, traced off photographs: the Foch's forward pair from her forecastle, the Suffren's from off her starboard bow in Hampton Roads (1931) and from overhead in New York (1934). Three cameras and one house,
which stands in two of them twice, fitted together (trace/foch.py): the face laid back between two canted cheeks with their big sight ports, the slab sides that lean in, the wings that taper away going aft. The pitch of the guns, their length, lift and recoil are published figures. The outside only."""
from frturret import *
GX = (-.94, .94); L = 8.16
SPEC = dict(name='203 mm/50 twin turret, Modele 1924 (Suffren class)', category='Main battery', caliber_mm=203, bore_length_m=10.15, barrel_count=2, spacing=1.88, trunnion=(0, 1.17, 1.70), muzzle=L, recoil=.70, elev=(-5, 45), traverse=(-150, 150),
            view=2.2, centre=(-.2, 1.8, 1.5), ortho=20, side=(0, 1.1, 1.0), hero=(-6.0, 7.2, 3.1), hero2=(5.8, 7.0, 3.5), rear=(-5.2, -7.0, 3.6), show=12, check_elev=True, clear_r=0, gap=.01, mz=1.9)
A = Shell([(-3.88, .20, 2.05, 2.83, 1.80, 2.94), (-3.12, .20, 2.90, 2.72, 2.06, 2.91), (-1.20, .19, 3.04, 2.48, 1.92, 2.83)], (1.61, .18, 3.19), (2.82, 2.10, 1.21), (1.41, 2.71, 1.82), GX, .44, .97, .10, nose=(1.94, 1.46, 2.73, 2.56, 1.75))
# the cheek: its foot where it meets the face, its plane
C0, C1, C2 = V((1.94, 2.56, .18)), V((3.19, 1.61, .18)), V((2.82, 1.21, 2.10)); CN = (C1-C0).cross(C2-C0).normalized(); CN = CN if CN.y > 0 else -CN
def more(h, A, hi):
    for q in (-1, 1):
        m = lambda v: V((q*v.x, v.y, v.z)); on = lambda x, z: m(V((x, C0.y-((x-C0.x)*CN.x+(z-C0.z)*CN.z)/CN.y, z))); n = m(CN); F = F_(on(2.21, 1.50), n, Z)   # the sight port: a deep square frame, its shutter shut, the hinge over it
        h.box((.84, .70, .05), F, c=.015 if hi else 0); h.box((.70, .56, .012), F @ Matrix.Translation(V((0, 0, .05))), 'glass'); W = F @ Matrix.Translation(V((0, .37, .05))); h.box((.88, .05, .16), W, c=.01 if hi else 0)
        for e in (-1, 1): h.box((.05, .74, .14), F @ Matrix.Translation(V((e*.415, 0, .05))), c=.01 if hi else 0)
        hi and [hexb(h, F @ V((e*.36, f, .055)), n, .022, .018, False) for e in (-1, 1) for f in (-.30, .30)]
        # the cheek's edges bolted to the face and the side
        [studs(h, [a+(b-a)*.06, a+(b-a)*.94], n, .20, .022) for a, b in ((m(C0+V((.10, 0, 0))+(C1-C0).normalized()*.02), m(V((1.90, 1.60, 2.60)))),)]
        # the ladder up the face beside the gun
        x = q*1.66; P = [A.face(x, .42), A.face(x, 2.62)]; [h.tube([p+X*e*.16, p+X*e*.16+A.nf*.10, r+X*e*.16+A.nf*.10, r+X*e*.16], .014, 6 if hi else 3, 'rail') for e in (-1, 1) for p, r in (P,)]; [h.tube([p-X*.16+A.nf*.10, p+X*.16+A.nf*.10], .011, 5 if hi else 3, 'rail', cap=False) for p in resample(P, .25)[1:-1]]
        # plates with the turret's names, the clips of the gun covers down either side of a slot
        h.box((.94, .085, .018), F_(A.face(q*.97, .68), A.nf, Z), c=.005 if hi else 0)
        for x in GX:
            for z in (1.72, 1.98, 2.24, 2.50): p = A.face(x+q*.50, z); h.box((.05, .09, .05), F_(p, A.nf, Z), c=.008 if hi else 0); hi and h.tube([p+A.nf*.05+V((0, 0, .03)), p+A.nf*.09, p+A.nf*.05-V((0, 0, .05))], .012, 5, 'rail')
        for v in (.06, .93): studs(h, [A.at(q, y, v)[0] for y in [lerp(-3.0, 1.3, i/20) for i in range(21)]], lambda p, v=v: A.at(q, p.y, v)[1], .24, .020)
        for y in (-2.75, -.6): (a, n1), (b, _) = A.at(q, y, .04), A.at(q, y, .96); seam(h, a, b, n1, .010); studs(h, [a+Y*.08, b+Y*.08], n1, .24, .018)
        p, n1 = A.at(q, -1.75, .55); F = F_(p, n1, Z); h.box((.62, 1.30, .04), F, c=.02 if hi else 0); h.box((.54, 1.22, .055), F, c=.02 if hi else 0); [h.box((.10, .05, .09), F @ Matrix.Translation(V((.25*q, e, 0)))) for e in (-.42, .42)]; grab(h, F @ Matrix.Translation(V((-.17*q, 0, .055))) @ Matrix.Rotation(pi/2, 4, 'Z'), .24, .06, .011)
        for z in [.45+.30*i for i in range(8)]: p, n1 = A.at(q, -3.5, (z-.2)/2.6); grab(h, F_(p, n1, Z), .30, .09, .013)
    F = F_(A.face(0, 2.12), A.nf, Z); h.box((.46, .44, .05), F, c=.015 if hi else 0); h.box((.34, .32, .012), F @ Matrix.Translation(V((0, 0, .05))), 'glass'); h.box((.48, .045, .13), F @ Matrix.Translation(V((0, .235, .03))), c=.01 if hi else 0)
    rz = lambda x, y: A.top(x, y); studs(h, [rz(-1.70, 1.36), rz(1.70, 1.36)], A.rn(0), .22, .020)
    h.box((1.9, .07, .05), F_(rz(0, 1.22), A.rn(0), Y), c=.01 if hi else 0)                                                         # the bar the gun covers are laced to, along the roof's fore edge
    seam(h, rz(0, 1.1), rz(0, -3.7), A.rn(0), .011)
    h.box((.62, .62, .07), F_(V((.9, A.YR-.03, 1.15)), -Y, Z), c=.02 if hi else 0); F = F_(V((-.55, A.YR, 1.20)), -Y, Z); h.box((.78, 1.62, .04), F, c=.03 if hi else 0); h.box((.68, 1.52, .06), F, c=.03 if hi else 0); [h.box((.12, .05, .10), F @ Matrix.Translation(V((-.32, e, 0)))) for e in (-.5, .5)]; grab(h, F @ Matrix.Translation(V((.22, 0, .06))) @ Matrix.Rotation(pi/2, 4, 'Z'), .26, .06, .012)
def build():
    r = [(.262, .30), (.300, .42), (.300, 2.05), (.285, 2.10), (.272, 3.70), (.250, 3.74), (.232, 5.20), (.216, 5.24), (.182, 7.1), (.168, L-.32), (.165, L-.22), (.178, L-.18), (.178, L-.04), (.172, L)]
    return quad(SPEC, A, GX, r, .1016, (),
        dict(ring=(3.02, .17), deep=(.0, 2.60), band=.20, bandw=.12, pitch=.22, knee=False, joints=[], boxes=(), peris=(), rf=None, ladder=None, lockers=(), jacks=(),
             hatches=((1.0, -1.5),), vents=((.60, -3.30, .15),), eyes=((1.55, .9), (1.6, -3.2)), seams=(-1.20,), cross=(), domes=((0, -2.4, .20, .30),), more=more,
             steps=None, sheath=(-.42, .405, 2.06, .325), rungs=(.54, 1.72, .285, .46)))
