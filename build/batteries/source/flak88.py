"""8.8 cm Flak 37 on its cruciform platform, wheels away. Leading sizes are published ones (tube 4.93 m over all, 5.8 m of platform fore and aft and 5.14 m
across, trunnions 1.6 m up, 2.1 m high with the gun level); the shape of everything on them is off photographs of guns at Malta, Helsinki and Fort
Benning and a wartime one from starboard. Worked out: the underside of the platform, the inside of the breech. Origin on the ground under the pedestal."""
from kit import *
from katyusha import smooth
TY, TZ = 1.60, -.36                 # trunnions
BY = .125; RCY = .345               # bore and recuperator over them
TOP, BOT = .315, .085               # the platform's girders
CX = .262                           # middle of each cheek
def ax_(s): return 'x' if s > 0 else '-x'

def jack(P, x, z):
    """Levelling jack: spoked foot, screw, its nut in the girder's end and the hexagon the spanner takes."""
    P.lathe([(0, .010), (.185, .010), (.192, .016), (.192, .034), (.180, .040), (.150, .040), (.144, .028), (.075, .030), (.066, .052), (.040, .060), (0, .060)], x, 0, z, 'y', 40, 'paint')
    for i in range(6): a = 2*pi*i/6; P.bar((x+.05*math.cos(a), .038, z+.05*math.sin(a)), (x+.165*math.cos(a), .036, z+.165*math.sin(a)), .024, .020)
    P.cyl(.030, .42, x, .27, z, 'y', 20, .003, 'worn')
    for i in range(9): P.ring(.0305, .0035, x, .062+i*.011, z, 'y', 18, 5, 'worn')
    P.lathe([(0, .300), (.072, .300), (.076, .306), (.076, .372), (.068, .384), (.050, .388), (.047, .430), (.040, .438), (0, .438)], x, 0, z, 'y', 28, 'paint')
    P.lathe([(.026, .438), (.026, .490), (.021, .496), (0, .496)], x, 0, z, 'y', 6, 'worn')
    P.bolts(6, .061, x, .384, z, 'y', .007)
def stake(P, x, z, h=.62):
    """Ground stake, driven through its keeper."""
    P.box(.105, .10, .085, x, .23, z, .008); P.box(.030, h, .046, x, h-.14, z, .005, 'steel'); P.box(.046, .022, .062, x, 2*h-.14-h/2+.005, z, .006, 'worn')
    for y in (.20, .26): P.bolt(x+.0525, y, z+.026, .008, ax='x')
def eye(P, x, y, z, R=.045, t=.012, r=None):
    with P.at(T(x, y, z) @ (r or Matrix.Identity(4))): P.ring(R, t, 0, R*.9, 0, 'x', 24, 8, 'worn'); P.box(.05, .022, .07, 0, .004, 0, .005)
def girder(P, z0, z1, w0, w1, y0=BOT, y1=None):
    """Riveted box girder along +z, narrowing and shallowing to its end."""
    y1 = y1 or BOT+.045; n = 12
    r = lambda z, w, b, o=0: [(-w/2-o, b, z), (w/2+o, b, z), (w/2+o, TOP, z), (-w/2-o, TOP, z)][::-1]
    P.loft([r(z0, w0, y0), r(z0+(z1-z0)*.45, w0+(w1-w0)*.35, y0), r(z1, w1, y1)][::-1])
    for s in (-1, 1):
        for y, q in ((TOP-.016, 0), (y0+.018, 1)):
            a, b = (s*(w0/2+.004), y, z0), (s*(w1/2+.004), y if not q else y1+.018, z1)
            P.tube([a, b], 0, sq=(.010, .036)); P.rivets((a[0]+s*.005, a[1], z0+.06), (b[0]+s*.005, b[1], z1-.06), n, .0075, ax_(s))
    # top plate, standing a little proud, riveted down both edges
    P.loft([[(-w/2-.012, TOP-.002, z), (w/2+.012, TOP-.002, z), (w/2+.012, TOP+.008, z), (-w/2-.012, TOP+.008, z)][::-1] for z, w in ((z0, w0), (z1, w1))][::-1])
    for s in (-1, 1): P.rivets((s*(w0/2-.022), TOP+.008, z0+.07), (s*(w1/2-.018), TOP+.008, z1-.05), n+4, .007, 'y')

def platform(P):
    P.mat = 'paint'
    # middle: the box the pedestal stands on, its corners cut off
    c = .50; k = .20; oct_ = [(-c, -c+k), (-c+k, -c), (c-k, -c), (c, -c+k), (c, c-k), (c-k, c), (-c+k, c), (-c, c-k)]
    P.flat(oct_, TOP-BOT-.02, (TOP+BOT)/2-.004, c=.006); P.flat([(x*1.02, z*1.02) for x, z in oct_], .012, TOP+.004, c=.003); P.flat([(x*1.02, z*1.02) for x, z in oct_], .012, BOT+.006, c=.003)
    for i in range(8):
        a, b = oct_[i], oct_[(i+1) % 8]; n = 5 if i % 2 else 4
        for j in range(n): t = (j+.5)/n; P.rivet((a[0]+(b[0]-a[0])*t)*.965, TOP+.010, (a[1]+(b[1]-a[1])*t)*.965, .008)
    # pedestal: a cone with its foot bolted down, webs up its foot, the levelling joint's collar on top
    P.lathe([(0, TOP+.006), (.395, TOP+.006), (.400, TOP+.012), (.400, TOP+.030), (.392, TOP+.038), (.322, TOP+.040), (.306, TOP+.052), (.298, TOP+.072), (.236, .770), (.236, .785), (.292, .790), (.298, .796), (.298, .824), (.290, .830), (0, .830)], ax='y', seg=64)
    P.bolts(16, .360, 0, TOP+.038, 0, 'y', .017, .018); P.bolts(12, .268, 0, .7875, 0, '-y', .010)
    for i in range(8):
        a = 2*pi*(i+.5)/8
        with P.at(RY(a)): P.side([(.285, TOP+.036), (.385, TOP+.036), (.372, TOP+.055), (.290, TOP+.215), (.270, TOP+.215)], .014, 0, c=.002)
    P.box(.17, .20, .012, 0, .56, -.272, .003, r=RX(.115)); [P.bolt(x, y, -.283+(y-.56)*.115, .008, ax='-z') for x in (-.065, .065) for y in (.48, .64)]
    # ==== fore and after girders, part of the platform
    for s in (1, -1):
        with P.at(RY(0 if s > 0 else pi)):
            girder(P, .46, 2.74, .40, .235)
            jack(P, 0, 2.50); stake(P, .185, 2.62, .60 if s > 0 else .52)
            # draught end: two cheeks and the pins the limber's jaws take
            for q in (-1, 1):
                P.side([(2.66, .10), (2.66, .305), (2.86, .305), (2.90, .27), (2.90, .165), (2.86, .125)], .020, q*.128, [circ(.026, 16, 2.825, .215)], c=.003)
                P.cyl(.040, .018, q*.146, .215, 2.825, 'x', 24, .004); P.cyl(.024, .040, q*.158, .215, 2.825, 'x', 18, .004, 'worn')
                [P.bolt(q*.138, y, 2.70, .010, ax=ax_(q)) for y in (.14, .20, .26)]
            P.cyl(.017, .30, 0, .215, 2.825, 'x', 16, .003, 'worn'); P.box(.235, .012, .16, 0, .100, 2.76, .003)
            P.cyl(.034, .014, 0, .110, 2.80, 'y', 20, .003)
            # lashing rods along the top, their clips; lifting eyes; footman's loops
            for q, L in ((-1, (.75, 2.25)), (1, (1.05, 2.32))):
                x0, x1 = q*.150, q*.105; f = lambda z: x0+(x1-x0)*(z-.5)/2.2
                P.tube([(f(L[0]), TOP+.040, L[0]), (f(L[1]), TOP+.040, L[1])], .0135, 10, 'worn'); P.tube([(f(L[1]), TOP+.040, L[1]), (f(L[1]), TOP+.044, L[1]+.05), (f(L[1])+q*.045, TOP+.044, L[1]+.075)], .0125, 8, 'worn')
                for z in (L[0]+.10, (L[0]+L[1])/2, L[1]-.10): P.box(.040, .034, .030, f(z), TOP+.024, z, .005); P.cyl(.019, .024, f(z), TOP+.042, z, 'z', 14, .003)
            eye(P, 0, TOP+.010, 1.62); eye(P, 0, TOP+.010, .66)
            # hand wheel of the levelling gear on the girder's side, its shaft into the box
            P.cyl(.040, .05, .215, .215, .72, 'x', 22, .006); P.handwheel(.105, .285, .215, .72, 'x', spokes=4, t=.0095); P.cyl(.012, .10, .25, .215, .72, 'x', 10, .002, 'worn')
            # clip that locks the folded arm in travel
            P.box(.030, .105, .16, -.208, .215, .86, .006); P.cyl(.030, .06, -.232, .235, .90, 'x', 18, .005); P.tube([(-.250, .235, .90), (-.262, .215, .98), (-.262, .170, 1.12)], .011, 8, 'worn'); P.lathe([(0, 0), (.017, 0), (.019, .02), (.014, .05), (0, .055)], -.262, .170, 1.12, 'z', 12, 'worn')
            # tool box between the rods, strapped down
            if s > 0:
                P.box(.18, .085, .46, 0, TOP+.052, 1.22, .008); P.box(.19, .012, .47, 0, TOP+.098, 1.22, .003)
                for z in (1.08, 1.36): P.box(.196, .006, .028, 0, TOP+.106, z, .001, 'leather'); P.box(.008, .06, .028, .096, TOP+.075, z, .001, 'leather'); P.box(.012, .026, .034, .102, TOP+.070, z, .002, 'worn')
            else:
                P.tube([(-.05, TOP+.045, .95), (-.05, TOP+.045, 2.15)], .017, 10, 'wood'); P.box(.045, .07, .13, -.05, TOP+.047, 2.20, .012, 'steel'); [P.box(.05, .04, .028, -.05, TOP+.030, z, .005) for z in (1.1, 1.95)]
    # ==== side arms, hinged at the box, their pins and the lugs they swing on
    for s in (1, -1):
        with P.at(RY(s*pi/2)):
            for q in (-1, 1):
                P.side([(.44, .10), (.44, .335), (.66, .335), (.71, .30), (.71, .15), (.66, .10)], .024, q*.178, [circ(.028, 18, .645, .285)], c=.003)
                P.cyl(.047, .020, q*.200, .285, .645, 'x', 26, .004); P.cyl(.027, .05, q*.206, .285, .645, 'x', 6, .004, 'worn'); [P.bolt(q*.190, y, .49, .011, ax=ax_(q)) for y in (.15, .215, .28)]
            P.cyl(.026, .42, 0, .285, .645, 'x', 20, .003, 'worn')
            girder(P, .60, 2.40, .315, .200); jack(P, 0, 2.20); stake(P, .165, 2.33, .56)
            P.box(.215, .175, .016, 0, .215, 2.405, .004); P.tube([(-.07, .25, 2.41), (-.07, .25, 2.475), (.07, .25, 2.475), (.07, .25, 2.41)], .012, 8, 'worn')
            # latch that holds the arm out, and up in travel
            P.box(.15, .05, .11, 0, TOP+.030, .78, .010); P.cyl(.020, .22, 0, TOP+.050, .74, 'x', 16, .004, 'worn'); P.tube([(.105, TOP+.05, .74), (.120, TOP+.075, .80), (.120, TOP+.085, .93)], .010, 8, 'worn')
            P.tube([(-.095, TOP+.036, 1.02), (-.082, TOP+.036, 1.92)], .0135, 10, 'worn'); [P.box(.038, .032, .030, x, TOP+.022, z, .005) for x, z in ((-.093, 1.12), (-.084, 1.82))]
            eye(P, .03, TOP+.010, 1.50); 
            # chain hung along the side from its two eyes
            for i in range(15):
                t = i/14; z = 1.02+.62*t; y = .262-.085*math.sin(pi*t)
                with P.at(T(.172-.022*t, y, z) @ RX(-(-.085*pi*math.cos(pi*t))/.62) @ RZ(pi/2*(i % 2)+.4)): P.tube([(.009*math.cos(a), .0, .026*math.sin(a)) for a in [2*pi*j/10 for j in range(10)]], .0038, 5, 'worn', closed=True)
            [P.box(.024, .030, .024, .170-.022*t, .268, 1.02+.62*t, .004) for t in (0, 1)]
    # cable to the predictor, coming in over the after box
    P.tube(smooth([(-.33, TOP+.03, -.16), (-.42, TOP+.035, -.32), (-.50, .30, -.50), (-.62, .10, -.72), (-.85, .024, -1.05), (-1.25, .022, -1.40), (-1.55, .022, -2.05), (-1.95, .022, -2.35)], 5), .017, 10, 'rubber')
    P.box(.14, .11, .12, -.30, TOP+.055, -.10, .012); P.cyl(.034, .06, -.33, TOP+.050, -.175, 'z', 18, .005, 'worn')
    return P

def cheek_edge():
    front = smooth([(-.275, 1.695), (-.13, 1.660), (.03, 1.570), (.17, 1.430), (.265, 1.250), (.300, 1.070), (.300, .905)], 5)
    rear = smooth([(-.430, 1.535), (-.335, 1.470), (-.245, 1.345), (-.195, 1.190), (-.190, 1.050), (-.225, .965), (-.300, .930)], 5)
    return front, rear
def mount(M):
    M.mat = 'paint'
    # turning base over the pedestal's collar, with its clamp
    M.lathe([(0, .834), (.318, .834), (.326, .842), (.326, .888), (.316, .898), (.250, .902), (.235, .915), (0, .915)], ax='y', seg=64); M.bolts(18, .288, 0, .900, 0, 'y', .010)
    M.gear(.345, .030, 96, 0, .866, 0, 'y', .013, ri=.30, mat='worn')
    front, rear = cheek_edge(); boss = [(TZ+.098*math.cos(a), TY+.098*math.sin(a)) for a in [D(48)+(D(222)-D(48))*i/14 for i in range(15)]]
    for s in (-1, 1):
        o = front[::-1]+boss+rear+[(-.300, .892), (.300, .892)]
        M.side(o, .012, s*CX, [circ(.042, 20, .145, 1.27), circ(.030, 18, .215, 1.02)], c=.002)
        for E in (front, rear): M.tube([(s*(CX+.002), y, z) for z, y in E], 0, sq=(.066, .010) if False else (.010, .066))
        for E, d in ((front, -1), (rear, 1)):
            for i in range(3, len(E)-2, 4): z, y = E[i]; M.lathe([(.0075, 0), (.006, .004), (0, .0055)], s*(CX+.006), y+d*.030, z+d*(.022 if d < 0 else .020), ax_(s), 8)
        # trunnion bearing: split block, cap held by four bolts, the cover plate over its end
        M.cyl(.098, .066, s*(CX+.008), TY, TZ, 'x', 40, .006); M.cyl(.073, .026, s*(CX+.050), TY, TZ, 'x', 36, .005); M.cyl(.040, .018, s*(CX+.070), TY, TZ, 'x', 28, .004, 'worn'); M.bolts(6, .056, s*(CX+.063), TY, TZ, ax_(s), .008)
        M.cyl(.011, .03, s*(CX+.03), TY+.103, TZ+.02, 'y', 6, .003, 'brass')
        M.box(.050, .042, .055, s*(CX+.012), TY+.030, TZ+.112, .006, r=RX(.5)); M.box(.050, .042, .055, s*(CX+.012), TY-.070, TZ-.085, .006, r=RX(-.4))
        # foot of the cheek, bolted to the turning base
        M.box(.085, .014, .60, s*(CX+.032), .905, .025, .003); [M.bolt(s*(CX+.050), .912, z, .012) for z in (-.23, -.11, .01, .13, .25)]
        for z in (-.18, .06, .26): M.loft([[(s*(CX+.004), .912, z-.005), (s*(CX+.068), .912, z-.005), (s*(CX+.004), 1.01, z-.005)][::s], [(s*(CX+.004), .912, z+.005), (s*(CX+.068), .912, z+.005), (s*(CX+.004), 1.01, z+.005)][::s]][::-1])
    # between the cheeks: cross tubes, the closing plate in front, the pinion the elevating arc runs on
    M.cyl(.032, .52, 0, 1.05, .24, 'x', 24, .003); M.cyl(.026, .52, 0, 1.36, .15, 'x', 22, .003); M.cyl(.022, .54, .0, 1.084, TZ+.158, 'x', 18, .003, 'worn'); M.gear(.052, .046, 15, -.045, 1.084, TZ+.158, 'x', .013, ri=0)
    ff = [(z, y) for z, y in front if y < 1.32]; M.loft([[(-CX, y, z-.012), (CX, y, z-.012), (CX, y, z-.004), (-CX, y, z-.004)][::-1] for z, y in ff])
    for x in (-.17, -.06, .06, .17): M.rivets((x, .95, .296), (x, 1.20, .274), 5, .007, 'z')
    # ==== equilibrators: two spring cases side by side, forward under the gun, their rods to the cradle
    M.push(T(0, 0, -.075))
    for s in (-1, 1):
        x, y = s*.108, 1.245
        M.lathe([(0, .30), (.070, .30), (.104, .312), (.108, .325), (.108, .375), (.098, .385), (.0955, .390), (.0955, 1.215), (.100, 1.220), (.100, 1.262), (.092, 1.272), (.060, 1.276), (.056, 1.290), (.030, 1.294), (0, 1.294)], x, y, 0, 'z', 44)
        M.ring(.096, .0045, x, y, .72, 'z', 40, 6); M.bolts(6, .076, x, y, 1.270, 'z', .008); M.cyl(.016, .022, x, y, 1.298, 'z', 6, .004, 'worn'); M.bolts(8, .088, x, y, .306, '-z', .007)
        M.cyl(.019, .26, x, y+.010, .20, 'z', 16, .002, 'worn')
    M.box(.36, .030, .10, 0, 1.125, .36, .006); M.box(.44, .20, .022, 0, 1.245, .345, .006); M.box(.10, .016, .05, 0, 1.345, .86, .003); M.pop()
    # ==== port: fuze setter -- its case, the stepped door, two cups for the shells' noses, cranks and drive
    B = [(.115, 1.255), (.455, 1.255), (.470, 1.080), (.360, .760), (.215, .720), (.120, .860)]; M.side(B, .175, .385, c=.006)
    M.side([(.150, 1.215), (.420, 1.215), (.432, 1.090), (.150, 1.090)], .010, .478, c=.003); M.side([(.150, 1.060), (.425, 1.060), (.345, .800), (.225, .770), (.150, .870)], .010, .478, c=.003)
    for z, y in ((.165, 1.200), (.285, 1.200), (.405, 1.200), (.165, 1.105), (.285, 1.105), (.415, 1.105), (.165, 1.045), (.29, 1.045), (.41, 1.045), (.165, .885), (.235, .79), (.335, .812), (.385, .93)): M.rivet(.483, y, z, .008, 'x')
    M.loft([[(.310, 1.255, .16), (.455, 1.255, .16), (.455, 1.255, .43), (.310, 1.255, .43)], [(.335, 1.365, .20), (.425, 1.365, .20), (.425, 1.365, .36), (.335, 1.365, .36)]][::-1])
    M.cyl(.046, .035, .380, 1.380, .28, 'y', 24, .005); M.lathe([(.040, 0), (.040, .02), (.020, .070), (.012, .085), (0, .088)], .380, 1.397, .28, 'y', 24)
    M.box(.21, .17, .20, .425, .815, .02, .012); M.box(.225, .016, .215, .425, .905, .02, .004); [M.bolt(.425+a, .913, .02+b, .008) for a in (-.095, .095) for b in (-.09, .09)]
    for z in (-.035, .078):
        M.lathe([(0, .905), (.050, .905), (.053, .910)]+[p for i in range(6) for p in ((.053, .920+i*.013), (.048, .923+i*.013), (.048, .929+i*.013), (.053, .932+i*.013))]+[(.053, 1.004), (.047, 1.010), (.040, 1.008), (.024, .960), (0, .955)], .440, 0, z, 'y', 30, 'worn')
        M.cyl(.012, .06, .538, .80, z, 'x', 14, .003, 'worn')
    M.tube([(.548, .80, .078), (.560, .735, .078), (.560, .70, .078)], .009, 8, 'worn'); M.cyl(.013, .075, .590, .70, .078, 'x', 14, .004, 'wood')
    M.tube([(.44, .985, -.035-.055), (.44, 1.20, -.11), (.42, 1.30, -.09)], .013, 10, 'worn'); M.cyl(.021, .28, .345, 1.06, .055, 'y', 18, .004)
    M.tube([(.330, .990, .455), (.330, .985, .60), (.330, .970, .74)], .024, 14); M.box(.085, .085, .075, .330, .966, .775, .010); M.cyl(.016, .11, .330, .905, .775, 'y', 14, .003, 'worn'); M.lathe([(0, 0), (.021, .004), (.024, .025), (.015, .050), (0, .052)], .330, .835, .775, 'y', 14, 'wood')
    # chain hanging down the cheek to the setter's pin, as in the photographs
    for i in range(22):
        with M.at(T(CX+.022, 1.375-.020*i, -.012+.010*math.sin(i*.35)) @ RY(pi/2*(i % 2)+.3)): M.tube([(.0085*math.cos(a), .0145*math.sin(a), 0) for a in [2*pi*j/10 for j in range(10)]], .0035, 5, 'worn', closed=True)
    M.box(.022, .030, .030, CX+.016, 1.392, -.012, .004); M.cyl(.040, .040, CX+.022, 1.455, .045, 'x', 24, .005, 'black'); M.lathe([(.046, 0), (.050, .006), (.046, .016), (.030, .034), (0, .040)], CX+.006, 1.430, -.090, 'x', 26)
    M.box(.040, .085, .075, CX+.022, 1.500, .080, .006, 'black'); M.cyl(.024, .022, CX+.050, 1.500, .080, 'x', 18, .004, 'glass')
    # firing and brake linkage down the port cheek
    M.tube([(CX+.026, 1.235, -.02), (CX+.030, 1.230, -.16), (CX+.030, 1.215, -.34)], .014, 10, 'worn'); M.box(.044, .055, .070, CX+.030, 1.212, -.36, .008); M.cyl(.020, .055, CX+.034, 1.212, -.385, 'x', 16, .003, 'worn')
    # ==== starboard: training and elevating gears, each with its indicator, wheel and man's seat
    for z, up, tag in ((.340, 1.30, 0), (-.085, 1.18, 1)):
        x = -(CX+.115); q = -D(28)
        M.box(.20, .22, .20, x+.005, 1.085+.02*(1-tag), z, .014); M.box(.215, .018, .215, x+.005, 1.205+.02*(1-tag), z, .004); [M.bolt(x+.005+a, 1.214+.02*(1-tag), z+b, .008) for a in (-.09, .09) for b in (-.09, .09)]
        M.box(.05, .16, .16, x+.10, 1.05, z, .006)
        with M.at(T(x-.012, 1.05, z) @ RY(q)):          # everything the man faces is turned a little to the rear
            M.cyl(.060, .035, -.112, 0, 0, 'x', 28, .006); M.bolts(5, .046, -.129, 0, 0, '-x', .007); M.cyl(.016, .16, -.17, 0, 0, 'x', 14, .002, 'worn')
            M.handwheel(.155, -.235, 0, 0, 'x', spokes=4, t=.0115, r=RY(pi))
            M.tube([(-.08, -.10, .02), (-.17, -.18, .02), (-.17, -.24, .02)], .012, 8); M.cyl(.030, .06, -.10, -.07, .05, 'x', 18, .005)
        # the receiver: a shallow case with a hood, three rings of lamps behind glass, its cable
        with M.at(T(x-.01, 1.405+.02*(1-tag), z) @ RY(-pi/2+q) @ RX(-.16)):
            M.box(.245, .225, .125, 0, 0, 0, .018); M.box(.262, .014, .165, 0, .118, .022, .004); [M.box(.012, .20, .040, d*.126, .012, .075, .003) for d in (-1, 1)]
            M.cyl(.098, .012, 0, 0, .066, 'z', 40, .003, 'worn'); M.cyl(.087, .008, 0, 0, .071, 'z', 40, .001, 'glass')
            for R_, n in ((.076, 20), (.052, 12), (.030, 10)):
                for i in range(n): a = 2*pi*i/n; M.lathe([(.0050, 0), (.0045, .002), (0, .0026)], R_*math.cos(a), R_*math.sin(a), .0748, 'z', 7, 'white')
            M.box(.0045, .090, .002, .006, .026, .0765, .0004, 'white', RZ(-.45)); M.cyl(.010, .006, 0, 0, .077, 'z', 14, .002, 'brass')
            [M.bolt(a, b, .0625, .007, ax='z') for a in (-.108, .108) for b in (-.095, .095)]; M.box(.05, .10, .05, 0, -.150, -.01, .008); M.cyl(.022, .05, .075, -.125, -.01, 'y', 16, .004, 'worn')
        M.tube(smooth([(x+.02, 1.29, z+.07), (x+.03, 1.235, z+.115), (x+.06, 1.08, z+.125), (x+.09, .955, z+.09), (-.25, .92, .02+z*.5)], 4), .0115, 8, 'rubber')
        # seat on its arm, footrest under it
        sx, sz = x-.33, z-.30 if tag else z+.10; sy = .835
        M.tube(smooth([(x+.06, .955, z-.02), (x-.08, .80, (z+sz)/2), (sx+.02, .74, sz), (sx, .765, sz)], 4), .021, 12)
        M.lathe([(0, .768), (.05, .770), (.06, .782), (.17, .806), (.186, .822), (.190, .836), (.182, .842), (.160, .826), (.06, .808), (0, .805)], sx, 0, sz, 'y', 36); M.lathe([(0, .809), (.060, .812), (.158, .830), (.168, .846), (.150, .862), (.06, .858), (0, .856)], sx, 0, sz, 'y', 32, 'leather')
        M.tube(smooth([(x+.05, .92, z+.02), (x-.05, .66, z+(.05 if tag else .19)), (x-.16, .50, z+(.05 if tag else .22)), (x-.17, .47, z+(.05 if tag else .22))], 4), .015, 10); M.box(.13, .016, .30, x-.18, .465, z+(.05 if tag else .22), .003); [M.box(.13, .008, .016, x-.18, .476, z+(.05 if tag else .22)+d, .002, 'worn') for d in (-.11, -.055, 0, .055, .11)]
    M.tube([(-(CX+.10), 1.06, .24), (-(CX+.10), 1.06, .02)], .018, 14, 'worn'); M.cyl(.030, .03, -(CX+.10), 1.06, .13, 'z', 18, .005)
    M.tube([(-(CX+.12), 1.30, .34), (-(CX+.12), 1.30, -.09)], .014, 10); 
    # terminal box low behind, cable down the pedestal
    M.box(.19, .15, .08, .11, 1.00, -.20, .010); M.box(.20, .012, .09, .11, 1.08, -.20, .003); [M.cyl(.017, .05, .11+d, .905, -.21, 'y', 14, .003, 'worn') for d in (-.055, 0, .055)]
    return M

def cradle(G):
    G.mat = 'paint'
    w = .135
    def sec(z, k=1., t=0): return [(-w*k, .012-t, z), (-w*k, -.125, z), (-w*k*.74, -.172, z), (w*k*.74, -.172, z), (w*k, -.125, z), (w*k, .012-t, z)]
    # trough: riveted plate, open on top for the slides, a collar at each end
    G.loft([sec(z) for z in (-.60, -.30, .40, 1.10)])
    for z in (-.585, -.33, .30, .68, 1.075): G.loft([[(x*1.045, y-(.007 if y < 0 else 0), z+dz) for x, y, _ in sec(0)] for dz in (-.017, .017)])
    for s in (-1, 1):
        G.box(.052, .030, 1.74, s*.126, .024, .235, .004); G.box(.030, .012, 1.74, s*.160, .008, .235, .003)
        G.rivets((s*.1355, -.010, -.53), (s*.1355, -.010, 1.04), 22, .0075, ax_(s)); G.rivets((s*.1355, -.108, -.53), (s*.1355, -.108, 1.04), 22, .0075, ax_(s))
        G.side([(-.24, -.04), (-.24, -.115), (.22, -.115), (.22, -.04)], .008, s*.139, c=.002)
        # trunnion, its square root on the trough's side
        G.cyl(.062, .125, s*.198, 0, 0, 'x', 36, .004, 'worn'); G.box(.030, .19, .24, s*.142, -.035, 0, .012); G.cyl(.088, .024, s*.158, 0, 0, 'x', 36, .005)
        [G.bolt(s*.157, y, z, .010, ax=ax_(s)) for y in (-.11, .04) for z in (-.095, .095)]
    # recoil cylinder in the trough, its head out in front
    G.lathe([(0, 1.09), (.098, 1.09), (.102, 1.096), (.102, 1.128), (.094, 1.134), (.080, 1.136), (.080, 1.265), (.084, 1.270), (.084, 1.310), (.074, 1.318), (.040, 1.320), (.038, 1.340), (.020, 1.344), (0, 1.344)], 0, -.080, 0, 'z', 40); G.bolts(8, .088, 0, -.080, 1.132, 'z', .008); G.bolts(6, .056, 0, -.080, 1.318, 'z', .009); G.cyl(.013, .03, .05, .005, 1.20, 'y', 6, .003, 'brass')
    G.front([(-.145, -.180), (.145, -.180), (.145, .015), (-.145, .015)], .016, 1.098, c=.004)
    # ==== recuperator over the barrel: cylinder, its valve head behind, saddle, and the strap round it forward
    y = RCY
    G.lathe([(0, -.325), (.060, -.325), (.098, -.315), (.106, -.300), (.106, -.235), (.100, -.226), (.098, .30), (.1005, .305), (.1005, .345), (.098, .350), (.098, .860), (.103, .866), (.103, .915), (.095, .926), (.068, .930), (.062, .948), (.030, .952), (0, .952)], 0, y, 0, 'z', 48); G.bolts(10, .088, 0, y, -.314, '-z', .008); G.bolts(8, .078, 0, y, .928, 'z', .008)
    G.cyl(.040, .075, 0, y, -.355, 'z', 28, .006); G.cyl(.022, .13, 0, y, -.43, 'z', 20, .004, 'worn'); G.cyl(.034, .030, 0, y, -.485, 'z', 6, .005, 'worn'); G.cyl(.022, .055, .062, y+.055, -.338, 'z', 16, .004, 'worn'); G.cyl(.010, .045, .062, y+.055, -.385, 'z', 6, .002, 'brass')
    for z in (-.205, .070):            # saddle's two webs, cut to both cylinders
        rb, rr = .137, .101; o = [(rb*math.cos(a), BY+rb*math.sin(a)) for a in [D(8)+D(164)*i/16 for i in range(17)]]; u = [(rr*math.cos(a), y+rr*math.sin(a)) for a in [D(200)+D(140)*i/12 for i in range(13)]]
        L = [(.137, .040)]+o+[(-.137, .040), (-.158, .040), (-.158, .16), (-.118, y+.02)]+u+[(.118, y+.02), (.158, .16), (.158, .040)]
        G.front(L, .016, z, c=.002)
    for s in (-1, 1): G.box(.012, .10, .30, s*.151, .105, -.068, .003); G.box(.040, .018, .32, s*.150, .046, -.068, .004); [G.bolt(s*.156, .055, z, .010) for z in (-.17, -.07, .03)]
    St = [(s_*x, yy) for s_, x, yy in ((-1, .150, -.075), (-1, .150, .135), (-1, .138, .215), (-1, .116, .300))]; cap = [(-(.107)*math.cos(a), y+.107*math.sin(a)) for a in [D(-5)+D(190)*i/18 for i in range(19)]]
    Q = St+cap+[(-x, yy) for x, yy in St[::-1]]; G.tube([(x, yy, .80) for x, yy in Q], 0, sq=(.012, .046) if False else (.046, .012))
    for s in (-1, 1): G.box(.026, .055, .060, s*.155, -.060, .80, .005); G.cyl(.012, .05, s*.166, -.060, .80, 'x', 6, .003, 'worn'); G.cyl(.013, .06, s*.150, -.115, .80, 'y', 12, .003, 'worn')
    G.box(.055, .030, .07, 0, y+.110, .02, .005); G.box(.030, .060, .045, 0, y+.150, .02, .006); G.cyl(.024, .035, 0, y+.196, .02, 'y', 18, .004); G.box(.060, .018, .050, 0, y+.222, .02, .004)
    # ==== elevating arc under the trough
    G.gear(.50, .034, 118, -.045, 0, 0, 'x', .014, a0=D(-116), a1=D(-24), ri=.445)
    for a in (D(-108), D(-66), D(-30)): G.tube([(-.045, .455*math.sin(a), -.455*math.cos(a)), (-.045, -.165, -.455*math.cos(a)*.86)], 0, sq=(.026, .055))
    # ==== behind: the guide rails past the breech, the rammer's tray to port, the crew's guard to starboard
    for s in (-1, 1):
        G.tube([(s*.118, -.028, -.58), (s*.118, -.028, -1.33)], 0, sq=(.024, .062)); G.tube([(s*.135, -.058, -.58), (s*.135, -.058, -1.33)], 0, sq=(.040, .008)); G.box(.036, .075, .020, s*.118, -.030, -1.335, .005); G.rivets((s*.130, -.022, -.66), (s*.130, -.022, -1.28), 9, .007, ax_(s))
    G.flat([(-.115, -.60), (.115, -.60), (.115, -1.30), (-.115, -1.30)], .006, -.064, c=.001); [G.box(.25, .045, .018, 0, -.050, z, .004) for z in (-.82, -1.08, -1.325)]
    G.tube(smooth([(.175, -.03, -.50), (.225, .05, -.56), (.235, .085, -.70), (.235, .090, -1.02), (.215, .085, -1.10)], 4), .013, 10, 'worn')
    tr = [(.052*math.cos(a), .052*math.sin(a)) for a in [pi+pi*i/14 for i in range(15)]]; tr = tr+[(x*.90, yy*.90+.001) for x, yy in tr[::-1]]        # half-round tray, swung clear of the breech
    G.loft([[(x+.300, yy+.055, z) for x, yy in tr] for z in (-1.30, -.52)], strip=True); [G.box(.13, .012, .030, .300, -.002, z, .003) for z in (-.62, -1.18)]; G.tube([(.300, -.008, -.62), (.215, -.035, -.60), (.140, -.040, -.55)], .017, 12); G.tube([(.300, -.008, -1.15), (.225, -.040, -1.12), (.140, -.045, -1.10)], .013, 10)
    G.tube([(-.150, -.02, -.52), (-.255, .00, -.56), (-.270, .22, -.60), (-.270, .24, -1.02), (-.250, .02, -1.10), (-.140, -.03, -1.10)], .012, 10); G.plate(rrect(0, -.13, .47, .13, .05, 4), .005, [rrect(.20, -.02, .33, .05, .03, 3)], T(-.272, .115, -.575) @ RY(pi/2), .001)
    # line to the breech's re-cocking lever
    G.tube([(.155, .02, -.18), (.165, .015, -.34), (.160, .03, -.47)], .010, 8, 'worn'); G.box(.035, .05, .045, .158, .02, -.18, .006)
    return G

def gun(R):
    R.mat = 'gun'; b = BY; m = 4.215; br = -.718          # muzzle, breech face
    # tube, then the jacket: collar, shrunk rings, its thicker after length
    R.lathe([(.0445, m-.004), (.048, m), (.0665, m), (.0715, m-.006), (.0725, m-.03), (.0705, m-.10), (.072, 3.60), (.0885, 2.355), (.092, 2.350), (.104, 2.335), (.112, 2.300), (.114, 2.285), (.114, 2.115), (.117, 2.108), (.117, 2.060), (.114, 2.053), (.1145, 1.80), (.1205, 1.79), (.1235, 1.782), (.1235, 1.728), (.1205, 1.720), (.117, 1.715), (.120, 1.20), (.1235, .40), (.1235, -.26), (.112, -.272), (.112, -.36)], 0, b, 0, 'z', 64)
    R.lathe([(.0445, m-.004), (.0445, m-1.8), (0, m-1.8)], 0, b, 0, 'z', 48, 'bore')
    for i in range(32): a = 2*pi*i/32; R.cube(.0042, .0024, 1.2, .0438*math.cos(a), b+.0438*math.sin(a), m-.62, 'bore', RZ(a+pi/2+.02))
    # breech ring: chamfered block, the block's way cut across it, loading opening behind
    out = [(-.148, -.095), (-.120, -.128), (.120, -.128), (.148, -.095), (.148, .100), (.105, .142), (-.105, .142), (-.148, .100)]
    R.diff(lambda q: q.loft([[(x*k, yy*k+b, z) for x, yy in out] for z, k in ((br, .97), (br+.010, 1), (-.350, 1), (-.340, .97))]), lambda q: (q.box(.40, .170, .150, .06, b, -.530, .012), q.cyl(.058, .30, 0, b, br, 'z', 44, .001), q.box(.12, .108, .12, .10, b, br-.005, .02)))
    R.box(.270, .160, .138, -.010, b, -.530, .008, 'steel'); R.cyl(.020, .012, -.02, b, -.603, 'z', 20, .003, 'worn'); R.box(.08, .05, .008, .055, b+.04, -.601, .002, 'worn')
    R.cyl(.052, .020, .0, b+.150, -.62, 'y', 30, .004); R.bolts(6, .040, 0, b+.160, -.62, 'y', .006); R.cyl(.014, .06, .108, b+.150, -.47, 'y', 14, .003, 'worn')
    R.cyl(.017, .29, -.160, b+.02, -.53, 'y', 16, .003, 'worn'); R.tube([(-.160, b+.165, -.53), (-.195, b+.172, -.585), (-.215, b+.172, -.70)], .012, 10, 'worn'); R.lathe([(0, 0), (.015, .004), (.020, .03), (.017, .075), (0, .082)], -.215, b+.172, -.70, '-z', 14, 'wood')
    R.cyl(.032, .19, .098, b+.075, -.36, 'z', 20, .005); R.cyl(.026, .13, -.098, b+.075, -.31, 'z', 18, .005)      # closing springs
    # lugs to recoil and recuperator rods, slides that ride the cradle
    R.box(.115, .105, .115, 0, b+.180, -.520, .012); R.cyl(.026, .030, 0, RCY, -.590, 'z', 6, .005, 'worn'); R.box(.135, .055, .11, 0, b-.150, -.54, .008)
    for s in (-1, 1): R.box(.030, .030, .36, s*.105, .042, -.45, .004, 'worn'); R.box(.028, .024, .30, s*.100, .048, .95, .004, 'worn')
    for z in (.80, 1.09): R.lathe([(.119, z-.03), (.126, z-.026), (.126, z+.026), (.119, z+.03)], 0, b, 0, 'z', 48)
    return R
def build():
    P = platform(Part('flak_base')); M = mount(Part('flak_mount', (0, 0, 0), 'flak_base')); G = cradle(Part('flak_cradle', (0, TY, TZ), 'flak_mount')); R = gun(Part('flak_gun', (0, 0, 0), 'flak_cradle'))
    return [P, M, G, R], INFO
INFO = dict(elev={'flak_cradle': 26}, muzzle=4.215, stage=dict())
VIEWS = [((4.6, 1.9, -3.9), (0, 1.2, .2), 38), ((-4.6, 2.3, -3.4), (0, 1.15, .2), 38), ((2.0, 1.75, -1.7), (.1, 1.2, .0), 34), ((-2.0, 1.7, -1.3), (-.15, 1.15, .05), 34), ((2.6, 1.6, 2.9), (0, 1.1, .4), 34), ((6.5, 1.5, 0.8), (0, 1.5, .8), 40), ((3.4, 1.4, 1.9), (0, .25, 1.5), 34), ((1.3, 2.4, -1.9), (0, 1.55, -.6), 34)]
def paints(f):
    M = f.material; cm = [(0x55583a, .56, .75, (1, 1.2, 1.1), .10), (0x5a3d29, .60, .95, (1.2, 1, 1.1), .10)]
    return dict(paint=M('paint', 0x8b7b55, .62, 0, .42, .62, .22, camo=cm), gun=M('gun', 0x8b7b55, .58, 0, .35, .5, .12, camo=cm), worn=M('worn', 0x6f706c, .4, .7, .5, .55, .2), steel=M('steel', 0x7d7f7e, .33, .85, .3, .5, .1), black=M('black', 0x101112, .6, 0, .3, .3, 0), bore=M('bore', 0x2a2825, .35, .7, 0, .4, .1, streak=0),
        wood=M('wood', 0x6b5236, .75, 0, .4, .6, 0), leather=M('leather', 0x40291a, .55, 0, .3, .5, 0), brass=M('brass', 0x8a6d35, .4, .8, .3, .4, .1), glass=M('glass', 0x141d22, .08, 0, 0, 0, 0, streak=0), white=M('white', 0xb9b6a4, .5, 0, 0, .2, 0, streak=0), rubber=M('rubber', 0x1c1c1b, .8, 0, .1, .6, 0))
