"""152 mm/55 triple turret, Modele 1930, of the Emile Bertin and the La Galissonniere class, traced off photographs: the Emile Bertin's two forward turrets trained abeam, from her forecastle, and both again from off her starboard bow. Two cameras and one house, which stands in each picture twice, fitted together
(trace/bert.py): the long slab side, the roof that climbs aft to its crease, the narrow slanted strip that runs along the roof and down the face, the black boots at the guns with their white aprons, the round trunk of the rangefinder through the rear. The guns' length, lift and recoil are published figures, their pitch comes off the photographs. The outside only."""
from frturret import *
GX = (-1.71, 0, 1.71); L = 6.98
SPEC = dict(name='152 mm/55 triple turret, Modele 1930 (La Galissonniere class)', category='Main battery', caliber_mm=152, bore_length_m=8.39, barrel_count=3, spacing=1.71, trunnion=(0, 1.03, 1.70), muzzle=L, recoil=.75, elev=(-10, 45), traverse=(-150, 150),
            view=2.1, centre=(-.2, 1.5, 1.5), ortho=18, side=(0, .9, 1.0), hero=(-6.0, 7.2, 3.1), hero2=(5.8, 7.0, 3.5), rear=(-5.2, -7.0, 3.6), show=10, check_elev=True, clear_r=0, gap=.008, mz=1.9)
A = Shell([(-4.34, .20, 2.15, 2.89, 1.97, 3.14), (-2.16, .20, 2.19, 2.96, 2.01, 3.21)], (2.55, .20, 2.29), (2.29, 2.14, 1.72), (1.76, 2.385, 2.11), GX, .34, .92, .46, nose=(2.08, 1.80, 2.39, 2.70, 2.07))
def more(h, A, hi):
    for q in (-1, 1):
        for y in (.52, -1.01, -2.55): p, n = A.at(q, y, .955); [h.tube([p+Y*(e*.12-.06), p+Y*(e*.12-.06)+n*.07, p+Y*(e*.12+.06)+n*.07, p+Y*(e*.12+.06)], .012, 6 if hi else 3, 'rail') for e in (-1, 1)]
        P = [A.at(q, -3.95, (z-.2)/2.7)[0] for z in (.60, 2.25)]; n = X*q; [h.tube([p+Y*e*.19, p+Y*e*.19+n*.13, r+Y*e*.19+n*.13, r+Y*e*.19], .016, 6 if hi else 3, 'rail') for e in (-1, 1) for p, r in (P,)]; [h.tube([p-Y*.19+n*.13, p+Y*.19+n*.13], .012, 5 if hi else 3, 'rail', cap=False) for p in resample(P, .28)[1:-1]]
        studs(h, [A.at(q, y, .965)[0] for y in [lerp(1.5, -4.2, i/24) for i in range(25)]], lambda p: A.at(q, p.y, .9)[1], .24, .016); studs(h, [A.at(q, y, .04)[0] for y in [lerp(2.3, -4.2, i/24) for i in range(25)]], lambda p: A.at(q, p.y, .05)[1], .24, .018)
        for y in (-3.18, -.70): (a, n1), (b, _) = A.at(q, y, .03), A.at(q, y, .97); seam(h, a, b, n1, .010)
        # the rangefinder's round trunk: a dark collar in the side, the barrel, its capped end with the lens looking forward
        o = V((0, -3.80, 2.66)); k = U.sg(40); x0 = A.at(q, -3.80, .9)[0].x*q; h.lathe([(.50, x0-.06), (.50, x0+.025), (.44, x0+.030), (.40, x0+.012), (.38, x0-.06)], o, X*q, k); h.lathe([(.36, .3), (.36, 3.52), (.395, 3.53), (.395, 4.22), (.37, 4.29), (.30, 4.33), (0, 4.335)], o, X*q, k)
        F = F_(o+X*q*3.90+Y*.375, Y, Z); h.box((.40, .40, .05), F, c=.012 if hi else 0); h.box((.28, .28, .012), F @ Matrix.Translation(V((0, 0, .05))), 'glass'); hi and [h.lathe([(.358, a), (.374, a+.01), (.374, a+.05), (.358, a+.06)], o, X*q, k) for a in (2.70, 3.15)]
        # the trainer's and layer's hooded sight on the roof, its window dark
        F = F_(A.top(q*1.38, -2.28), A.rn(-3.), Y); [h.box((.50-.05*i, .74-.05*i, .30+.05*i), F, c=.05 if hi else 0) for i in (0, 1)]; h.box((.36, .17, .012), F_(A.top(q*1.38, -1.905)+Z*.17, Y, Z), 'glass'); h.box((.46, .20, .05), F_(A.top(q*1.38, -1.92)+Z*.33, Z, Y), c=.01 if hi else 0)
    for x in GX:                                                               # the white rolls of canvas laid over each slot's upper end, strapped down
        L = A.slot(x, A.w+.035); k = len(L)//2; P = L[k:]+L[:1]; h.tube([A.face(x-.375, 2.05)+A.nf*.03]+[p+A.nr*.035 for p in P]+[A.face(x+.375, 2.05)+A.nf*.03], .062, 9 if hi else 4, 'white')
        for e in (-.36, .36): p = A.face(x+e, 2.20); h.box((.06, .16, .07), F_(p, A.nf, Z), c=.01 if hi else 0); hi and h.tube([p+A.nf*.07, p+A.nf*.12+Z*.07, p+A.nf*.07+Z*.11], .014, 5, 'rail')
    # the white aprons that hang out from under the guns
    for i, x in enumerate(GX):
        k, m = (16, 12) if hi else (5, 3); rnd = random.Random(i+5); ph = [rnd.uniform(0, 6) for _ in range(4)]; R = []
        for j in range(m+1):
            t = j/m; c0 = A.face(x, .98, .16).lerp(V((x, 3.40, .36)), t); w = lerp(.30, .43, t); R.append([c0+X*(w*u)+V((0, .05*math.sin(3.1*t+ph[0])-.16*u*u*(1-.3*t), .035*math.sin(6*u+ph[1])*t+.02*math.sin(13*u+ph[2]+3*t))) for u in [lerp(-1, 1, a/k) for a in range(k+1)]])
        n_ = len(h.v); h.add([p for r in R for p in r]+[p+V((0, -.02, -.02)) for r in R for p in r], [f for j in range(m) for a in range(k) for s_, flip in ((0, 0), ((m+1)*(k+1), 1)) for q_ in ((s_+j*(k+1)+a, s_+j*(k+1)+a+1, s_+(j+1)*(k+1)+a+1, s_+(j+1)*(k+1)+a),) for f in (q_ if flip else q_[::-1],)], 'white')
    F = F_(V((-.95, A.YR, 1.25)), -Y, Z); h.box((.78, 1.62, .04), F, c=.03 if hi else 0); h.box((.68, 1.52, .06), F, c=.03 if hi else 0); [h.box((.12, .05, .10), F @ Matrix.Translation(V((-.32, e, 0)))) for e in (-.5, .5)]; grab(h, F @ Matrix.Translation(V((.22, 0, .06))) @ Matrix.Rotation(pi/2, 4, 'Z'), .26, .06, .012)
    F = F_(V((.95, A.YR, 1.55)), -Y, Z); h.box((.80, .60, .05), F, c=.02 if hi else 0); [h.box((.66, .035, .06), F @ Matrix.Translation(V((0, -.2+.1*i, .03))), 'slat') for i in range(5)]
def build():
    r = [(.185, .30), (.222, .38), (.222, 2.10), (.212, 2.13), (.200, 3.20), (.180, 3.23), (.164, 4.60), (.152, 4.63), (.124, 6.2), (.115, L-.24), (.113, L-.16), (.124, L-.13), (.124, L-.03), (.118, L)]
    W_ = quad(SPEC, A, GX, r, .076, (),
        dict(ring=(2.35, .19), deep=(.15, 2.34), band=.07, bandw=.12, pitch=.22, knee=False, joints=[], boxes=(), peris=(), rf=None, ladder=None, lockers=(), jacks=(),
             hatches=((.75, -.9), (.55, -3.5)), vents=((0, -1.9, .15),), eyes=((1.75, 1.2), (1.75, -4.0)), seams=(-.70, -2.16), cross=(), domes=(), more=more, cloth='bloomer',
             steps=None, sheath=(-.30, .272, 1.15, .250), canvas=(.335, .98, 2.10, 1.50, .32, 1.20, .31, 1.90, .245), rungs=(.60, 2.1, .30, .34, (-.855, .855))))
    g = next(p for p in W_['parts'] if p.name == 'Elev_Group'); [shutter(g, V(SPEC['trunnion']), x, .655, .30, -28, 96, 'white') for x in GX]
    return W_
