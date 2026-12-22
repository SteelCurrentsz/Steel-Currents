"""Fort Drum: 14-inch M1909 twin turret (Battery Wilson), after the 1937 photographs. Scaled off the man sat on the barrel: face 7 m across, 2.4 m high."""
from kit import *
RT, H0 = 5.2, .52             # collar ring, and its top, where the house's armour begins
HT = 2.42; ZR, ZF, RUN = -3.85, 2.75, 2.42
BY, SP, TZ = H0+1.36, 1.14, 2.55      # bore over the deck, half the spacing of the guns, trunnions
def plan(y):                  # the house in plan at a height: the face leans back, the sides and rear stand upright
    k = 1-(y-H0)/HT; f = ZF+RUN*k
    R = 6.63; c = -(1.2)+0
    a = math.asin(3.5/R)
    rear = [(-R*math.sin(t), ZR-1.2+R-R*math.cos(t)) for t in [a-2*a*i/18 for i in range(19)]]
    return [(3.8, ZF-.95+RUN*k)][::-1]+[(3.32, f), (-3.32, f), (-3.8, ZF-.95+RUN*k)]+rear
def build():
    B = Part('drum_ring'); H = Part('drum_house'); g = [Part('drum_gun0', (SP, BY, TZ), 'drum_house'), Part('drum_gun1', (-SP, BY, TZ), 'drum_house')]
    # ---- the collar in its gutter: outer wall, ledge with its ribs, inner wall
    B.mat = 'black'
    B.lathe([(RT-.62, .02), (RT+.02, .02), (RT+.02, .10), (RT, .12), (RT, .50), (RT-.02, .52), (RT-.09, .52), (RT-.10, .50), (RT-.10, .34), (RT-.80, .34), (RT-.80, .02), (RT-.62, .02)], 0, 0, 0, 'y', 96)
    for i in range(72):
        a = 2*pi*i/72; B.box(.60, .13, .045, (RT-.44)*math.cos(a), .405, (RT-.44)*math.sin(a), .006, r=RY(-a))
    B.bolts(72, RT-.055, 0, .52, 0, 'y', .022)
    B.lathe([(3.4, .02), (RT-.82, .02), (RT-.82, .30), (3.4, .30), (3.4, .02)], 0, 0, 0, 'y', 72)
    B.rivets  # rivets round the outer wall
    for i in range(96): a = 2*pi*i/96; B.lathe([(.020, 0), (.015, .009), (0, .012)], RT*math.cos(a), .43, RT*math.sin(a), 'z', 6, r=RY(pi/2-a))
    # ---- the house, one solid less the two gun ports
    H.mat = 'paint'
    def body(q):
        L = [H0+.03, H0+.05, H0+HT-.05, H0+HT-.012, H0+HT]; ins = [.02, 0, 0, .012, .04]; R = []
        for y, d in zip(L, ins):
            P = plan(y); R.append([(x*(1-d/3.8), y, z-(d if z > 0 else -d)) for x, z in P])
        q.loft(R)
    def ports(q):
        N = 24; o = [(.575*math.cos(a), .56*math.sin(a)+(.22 if math.sin(a) >= 0 else -.06)) for a in [pi*(i+.5)/N*1 for i in range(2*N)]]
        for s in (-1, 1): q.loft([[(s*SP+x, BY+y, z) for x, y in o] for z in (2.35, 6.8)], 'bore')
    H.diff(body, ports)
    k = math.atan2(HT, RUN)
    # face plate: white, with the thickness of its armour standing over the roof's front edge
    def face(q):
        y0, y1 = H0+.06, H0+HT+.03
        def zf(y): return ZF+RUN*(1-(y-H0)/HT)
        q.loft([[(-3.31, y, zf(y)+dz), (3.31, y, zf(y)+dz), (3.31, y, zf(y)+.035), (-3.31, y, zf(y)+.035)][::-1] for y, dz in ((y0, -.02), (y1, -.42))])
    H.mat = 'white'; H.diff(face, ports); H.mat = 'paint'
    for s in (-1, 1):
        N = 24; o = [(s*SP+.575*math.cos(a), BY+.56*math.sin(a)+(.22 if math.sin(a) >= 0 else -.06)) for a in [pi*(i+.5)/N for i in range(2*N)]]
        H.tube([(x, y, ZF+RUN*(1-(y-H0)/HT)+.03) for x, y in o], 0, closed=True, sq=(.035, .05), mat='black')
    # seams between the face's three plates, and its bolts
    for x in (0,): H.tube([(x, H0+.10, ZF+RUN*(1-.10/HT)+.037), (x, H0+HT-.05, ZF+RUN*.02+.037)], 0, sq=(.012, .008), mat='dark')
    # ---- roof plates: laps, and the lines of rivets that show in the photograph from the mast
    y = H0+HT
    rp = [(-3.25, ZF-.48), (3.25, ZF-.48), (3.68, ZF-1.0), (3.40, -3.45)]
    P = plan(y); inn = [(x*.985, z+(.05 if z < 0 else -.46 if abs(x) < 3.4 else -.10)) for x, z in P]; H.flat(inn, .03, y+.012, c=.006)
    def row(a, b, n): H.rivets((a[0], y+.027, a[1]), (b[0], y+.027, b[1]), n, .022, 'y')
    ed = [(x*.965, z+(.13 if z < 0 else -.55 if abs(x) < 3.4 else -.16)) for x, z in P]
    for a, b in zip(ed, ed[1:]+ed[:1]): row(a, b, max(2, int(math.dist(a, b)/.17)))
    for z in (1.15, -.55, -2.25):
        for d in (-.05, .05): row((-3.45, z+d), (3.45, z+d), 38)
        H.box(6.9, .012, .02, 0, y+.028, z, .002, 'dark')
    for x, z0, z1 in ((-1.75, 1.15, -.55), (1.75, 1.15, -.55), (0, -.55, -2.25), (-1.1, 1.15, -.55), (1.1, 1.15, -.55), (0, 1.15, 2.2)):
        for d in (-.05, .05): row((x+d, z0-.12), (x+d, z1+.12), 9)
    # ---- sighting hoods on the front edge, the periscope aft, the vent caps
    for s in (-1, 1):
        H.lathe([(0, .40), (.10, .392), (.19, .35), (.255, .27), (.285, .16), (.29, .02), (.34, .0), (.34, -.02), (0, -.02)], s*2.42, y+.02, ZF-.62, 'y', 28); H.bolts(10, .315, s*2.42, y+.02, ZF-.62, 'y', .017)
        H.box(.26, .055, .05, s*2.42, y+.24, ZF-.355, .01, 'black'); H.box(.30, .02, .09, s*2.42, y+.285, ZF-.37, .006)
    H.lathe([(0, .46), (.09, .46), (.10, .44), (.105, .17), (.21, .15), (.22, .13), (.22, .055), (.36, .05), (.37, .035), (.37, 0), (0, 0)], .38, y+.025, -3.0, 'y', 28); H.bolts(12, .315, .38, y+.075, -3.0, 'y', .017)
    H.box(.13, .22, .16, .38, y+.56, -3.0, .02); H.box(.09, .09, .02, .38, y+.60, -2.915, .004, 'glass'); H.cyl(.02, .30, .38, y+.50, -3.0, 'x', 10)
    H.cyl(.13, .05, -1.6, y+.05, -3.2, 'y', 20, .012); H.cyl(.13, .05, 2.2, y+.05, -2.9, 'y', 20, .012)
    # ---- side plates: a joint a third of the way back, countersunk plugs, the E for excellence, the ladder to starboard
    for s in (-1, 1):
        def sx(z): return 3.8+(3.5-3.8)*((ZF-.95-z)/(ZF-.95-ZR))
        for z in (0,): H.box(.012, HT-.12, .016, s*(sx(z)+.004), H0+HT/2, z, .002, 'black')
        for z in (-3.45, -2.8, -.9, -.35, .35, 1.2):
            for h in (.28, HT-.28): H.cyl(.055, .016, s*(sx(z)+.004), H0+h, z, 'x', 16, .004)
        zc = -1.95; d = Vector((s*(sx(zc-.1)-sx(zc)), 0, -.1)).normalized()*s; n = d.cross(Vector((0, 1, 0)))       # block letter E, as it was painted
        M = Matrix((( d.x, 0, n.x, s*(sx(zc)+.012)), (0, 1, 0, H0+HT-.90), (d.z, 0, n.z, zc), (0, 0, 0, 1)))
        E = [(-.60, -.70), (.60, -.70), (.60, -.42), (-.28, -.42), (-.28, -.13), (.40, -.13), (.40, .13), (-.28, .13), (-.28, .42), (.60, .42), (.60, .70), (-.60, .70)]
        H.add([tuple(M @ Vector((x, y, 0))) for x, y in E], [tuple(range(12))], 'white')
    with H.at(T(-3.90, H0+.05, 1.25)):
        for d in (-.19, .19): H.tube([(.0, 0, d), (0, HT+.45, d), (.08, HT+.62, d), (.24, HT+.66, d), (.38, HT+.56, d), (.42, HT-.02, d)], .021, 8)
        for i in range(8): H.cyl(.014, .38, 0, .22+i*.30, 0, 'z', 8, .002)
        for h in (.5, 1.9):
            for d in (-.19, .19): H.box(.09, .03, .04, .04, h, d, .005)
    # ---- the rear: rivet line under the roof, the painted title
    R = 6.63; zc = ZR-1.2+R
    for i in range(40):
        a = -.52+1.04*i/39; H.lathe([(.020, 0), (.015, .009), (0, .012)], R*math.sin(a), H0+HT-.10, zc-R*math.cos(a), 'z', 6, r=RY(pi-a))
    for a in (-.27, .27): H.box(.016, HT-.12, .012, R*math.sin(a), H0+HT/2, zc-R*math.cos(a)-.002, .002, 'black', r=RY(-a))
    n0 = len(H.V); H.text('BATTERY WILSON', .17, Matrix(), th=.004)
    for i in range(n0, len(H.V)):
        x, y, z = H.V[i]; a = x/R; H.V[i] = (-(R+z)*math.sin(a), H0+1.62+y, zc-(R+z)*math.cos(a))
    # ---- the guns: L/40, 14.6 m over all, hooped in steps, wire bound
    L = 11.9-TZ
    for p in g:
        p.mat = 'gun'
        p.lathe([(.178, 1.0), (.178, L-.01), (.19, L), (.285, L), (.300, L-.02), (.303, L-.55), (.296, L-.62), (.312, L-2.2), (.325, L-2.24), (.355, L-4.3), (.374, L-4.34), (.374, L-4.42), (.395, L-4.46), (.425, L-6.0), (.445, L-6.04), (.445, L-6.12), (.462, L-6.16), (.465, .75), (.465, -.5)], 0, 0, 0, 'z', 48)
        p.lathe([(.179, L-.012), (.179, 4.0), (0, 4.0)], 0, 0, 0, 'z', 40, 'bore')
        for i in range(12): p.cube(.010, .008, 1.8, .177*math.cos(i*pi/6), .177*math.sin(i*pi/6), L-.95, 'bore', RZ(i*pi/6+pi/2))
        # buckler: a curved plate about the trunnions that fills the port as she lifts, and the collar round the chase
        Q = [(-.66+1.32*i/8) for i in range(9)]; A = [-.95+1.95*j/20 for j in range(21)]; r0 = .90
        p.loft([[(x, r0*math.sin(a), r0*math.cos(a)) for x in Q]+[(x, (r0-.05)*math.sin(a), (r0-.05)*math.cos(a)) for x in Q[::-1]] for a in A], 'white')
        p.lathe([(.46, 1.02), (.485, 1.02), (.49, 1.01), (.53, .93), (.53, .80), (.46, .80)], 0, 0, 0, 'z', 40, 'white')
        p.bolts(16, .508, 0, 0, .985, 'z', .014, mat='white')
    return [B, H]+g, INFO
INFO = dict(elev={'drum_gun0': 4, 'drum_gun1': 4}, trunnion=(SP, BY, TZ), muzzle=11.9-TZ, stage=dict(kind='concrete', ground=0x9a958a))
VIEWS = [((10.5, 4.6, 15.5), (.2, 1.5, 3.4), 40), ((19, 3.2, 3.5), (0, 1.55, 3.4), 40), ((-6.5, 7.8, -12.5), (0, 1.3, 0), 38), ((.4, 2.4, 17), (0, 1.5, 0), 48), ((-6.8, 3.4, 9.0), (-.6, 1.6, 2.6), 35), ((3.2, 9.0, -15), (0, 1.4, 0), 45), ((.9, 3.0, -8.5), (0, 2.0, -5), 60), ((4.2, 3.4, 8.2), (.9, 1.95, 3.6), 45), ((11, 1.9, -1.0), (3.6, 1.7, -1.4), 45)]
def paints(f):
    M = f.material
    return dict(paint=M('paint', 0x4a4b42, .6, 0, .5, .6, .2), black=M('black', 0x26272a, .55, .05, .55, .6, .25), white=M('white', 0xd2cec0, .6, 0, .55, .8, .35), gun=M('gun', 0x3f4240, .42, .1, .4, .5, .1), dark=M('dark', 0x1e1f20, .6, 0, .2, .4, .1),
        bore=M('bore', 0x1a1918, .45, .5, 0, .4, .1, streak=0), canvas=M('canvas', 0x7d7560, .92, 0, 0, .9, 0, bevel=.03), glass=M('glass', 0x10181c, .1, 0, 0, .1, 0, streak=0))
