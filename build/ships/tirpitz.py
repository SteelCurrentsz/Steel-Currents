"""Steel Currents: Naval Battles. KMS Tirpitz as she lay in the Altafjord in the winter of 1943-44:
her sister's eight 38 cm, twelve 15 cm, sixteen 10.5 cm and sixteen 3.7 cm, two quadruple banks
of 53.3 cm tubes, ten fourfold 2 cm and twelve single.

She is built on her sister (bismarck.py: the same hull, houses and turrets) with everything
drawn anew that was different on her, off the American navy's recognition plate of her
(profile and plan, declassified) and the photograph of her broadside in the Altafjord: both her
after flak directors shut in their balls, the longer cranes that lay fore and aft along her boat
deck, the 10.5 cm pair beside her funnel moved out to her side, the tubes on her upper deck, the
mainmast without its crow's nest and with the long gaff, the radar's cabin over her foretop's
rangefinder, and her fourfold 2 cm. Everything in metres, as in bismarck.py."""
import bismarck as bk
from bismarck import *

TUBES = (16.45, -14.6)
bk.S10 = S10 = [(11.2, 25.0, pi/2), (15.2, 2.4, pi/2), (11.0, -15.9, pi/2), (9.4, -31.6, pi/2)]
bk.S2 = S2 = [(10.6, 47.5, None, .7), (7.6, 33.0, D3, pi/2), (3.15, -25.35, HR, pi/2), (11.8, -47.5, None, 2.2), (5.35, 97.6, None, .3), (3.7, -92.5, None, 2.8), (9.6, 63.4, None, 1.0), (10.6, -61.0, None, 2.0), (8.2, -86.6, None, 2.4)]
bk.TUB = 1.2
FOUR = (0, 2, 3)                                                                       # of those, the ones that are fourfold on her
ROOF = {'Vierling_B': (TT[1], 'Bruno', 1), 'Vierling_C': (TT[2], 'Caesar', -1)}                # and the two that ride on turrets' roofs
RY0, RZ0 = 3.5, -1.5
SEATS = [('t38c34a', 'Turret_1', 0, TT[0][1], TT[0][0], 0), ('t38c34', 'Turret_2', 0, TT[1][1], TT[1][0], 0), ('t38c34', 'Turret_3', 0, TT[2][1], TT[2][0], pi), ('t38c34', 'Turret_4', 0, TT[3][1], TT[3][0], pi)]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, z, a) in enumerate(S15): SEATS.append(('s15c28r' if i == 1 else 's15c28', f'Six_{s}{i+1}', sg*x, S15Y, z, a))
    for i, (x, z, a) in enumerate(S10): SEATS.append(('dp105', f'Ten_{s}{i+1}', sg*x, D1+.45, z, sg*a))
    for i, (x, z, v, a) in enumerate(S37): SEATS.append(('aa37d', f'Flak37_{s}{i+1}', sg*x, v+.06, z, sg*a))
    for i, (x, z, v, a) in enumerate(S2): SEATS.append(('aa20q' if i in FOUR else 'aa20', f'{"Vierling" if i in FOUR else "Flak20"}_{s}{i+1}', sg*x, (on(x, z) if v is None else v)+.03, z, sg*a))
    SEATS.append(('aa20q', f'Vierling_{s}', sg*S2Q[0], S2Q[2]+.06, S2Q[1], sg*S2Q[3]))
    SEATS.append(('tt4g', f'Tubes_{s}', sg*TUBES[0], on(*TUBES)+.12, TUBES[1], 0))
for nm, ((z, y), _, q) in ROOF.items(): SEATS.append(('aa20q', nm, 0, y+RY0, z+q*RZ0, 0 if q > 0 else pi))
bk.SEATS = SEATS

SHEET = {'main': ['t38c34a', 't38c34'], 'sec': ['s15c28', 's15c28r'], 'names': ['Anton', 'Bruno', 'Caesar', 'Dora'], 'on': {n: t for n, (_, t, _) in ROOF.items()}, 'aa': [
    ('dp105', '10.5 cm SK C/33', 105, 4.2, 6400, 'dp', (-.14, 1.396), ['Eight 10.5 cm twins, four a side on her superstructure deck, the pair beside her funnel out over her side.'], 'dp'),
    ('aa37d', '3.7 cm SK C/30', 37, .75, 3200, 'aa37', (-.157, 1.484), ['Eight 3.7 cm twins: before her bridge, abaft her tower, and two a side abreast her after house.']),
    ('aa20', '2 cm C/30', 20, .12, 1900, 'aa1', (-.192, 1.571), ['The twelve 2 cm singles she kept, on her bridge, her forecastle and her quarterdeck.']),
    ('aa20q', '2 cm C/38 Vierling', 20, .1, 1900, 'aa20q', (-.17, 1.571), ['Her ten fourfold 2 cm: two on her tower, two on her hangar, four', 'on her upper deck and her quarterdeck, and one each on the roofs of Bruno and Caesar.'])]}
VIEWS = {**VIEWS, 'mastaft': ((-34, 30, -62), (0, 17, -30), 36), 'crane': ((40, 22, 30), (8, 11, 6), 42), 'tubes': ((36, 14, -30), (14, 6, -14), 34), 'top3': ((24, 42, 44), (0, 32, 17), 26)}

# her superstructure deck's edge, run out under the 10.5 cm pair beside her funnel
D1O = list(bk.D1O); i0 = D1O.index((15.6, -.9)); D1O[i0:i0+4] = [(15.4, -1.2), (17.3, .3), (17.45, 1.2), (17.45, 3.8), (17.3, 4.7), (15.8, 6.4)]; bk.D1O = D1O


def cranes_(out):
    """One a side, longer than her sister's and standing clear of her funnel's house: the jib lies fore and aft over her boats."""
    for sg, nm in ((1, 'Crane_P'), (-1, 'Crane_S')):
        C = P(nm); out.append(C); C.push(T(sg*10.75, 0, -.3) @ RY(sg*.03)); crane(C, 0, D1+.6, 0, 19.6, 6.4, sg); C.lathe([(1.12, D1-.02), (1.12, D1+.1), (1.0, D1+.16), (1.0, D1+.6)], 0, 0, 0, 'y', 36, 'grey'); C.pop()
        # the rest its head lies on, off the flank of her flak director's tower
        C.beam((sg*9.3, 15.2, 18.3), (sg*11.5, 15.2, 18.3), .16, .2, 'grey'); C.rod((sg*11.0, 15.1, 18.3), (sg*9.3, 13.6, 18.6), .06, 7, 'grey'); [C.beam((sg*x, 15.2, 18.3), (sg*x, 15.75, 18.3), .1, .14, 'grey') for x in (10.7, 11.45)]
    K = P('Catapult_Track'); out.append(K); cat_track(K, D1+.38, -7.4, 17.4)
    for x in [lerp(-16.4, 16.4, i/12) for i in range(13)]:
        if abs(x) < 14: K.box(.3, .4, 2.6, x, D1+.2, -7.4, .02, 'grey')
        else: s = 1 if x > 0 else -1; [K.rod((x, D1+.36, -7.4+e), (s*13.6, D1-1.6, -7.4+e), .08, 7, 'grey') for e in (-.95, .95)]; K.beam((s*13.9, D1+.34, -6.45), (s*17.3, D1+.34, -6.45), .12, .16, 'grey'); K.beam((s*13.9, D1+.34, -8.35), (s*17.3, D1+.34, -8.35), .12, .16, 'grey')
    for sg in (1, -1):
        K.box(1.6, 1.0, .9, sg*8.2, D1+.52, -10.3, .05, 'grey'); K.box(1.6, 1.0, .9, sg*3.4, D1+.52, -3.2, .05, 'grey'); K.locker(sg*5.6, D1, -11.4, 1.6, .9, .6, 0, 'grey')


bk.flakstand = lambda p, x, y, z, yaw=0.0, r=1.75: (sphere(p, x, y-.02, z, 1.75, 0, 1.35, 1.2), [p.lathe([(r, 0), (r+.05, .03), (r+.05, .1), (r-.1, .1)], x, y-.02, z, 'y', 44, 'grey')])


def mainmast(out):
    """Her mainmast after her refit: the pole on its two legs and the lamps' stage as before, no crow's nest; a shorter
    topmast, and the long gaff that slopes up aft from its foot, its struts, the wireless spread at its end."""
    A = next(p for p in out if p.name == 'Mainmast'); out.remove(A); N = P('Mainmast'); out.append(N); zm = -17.7; pole(N, (0, HR, zm), (0, 33.6, zm), table([(HR, .5), (22, .45), (33.6, .34)]), 22); N.lathe([(.8, 0), (.8, .1), (.55, .2), (.5, .5), (0, .5)], 0, HR, zm, 'y', 28, 'grey')
    for q in (-1, 1): N.tube([(q*.62, HR, zm+.5), (q*.5, 26.4, zm+.42)], .075, 8, 'grey'); [N.beam((q*.3, v, zm+.2), (q*.6, v, zm+.48), .05, .08, 'grey') for v in (17, 20, 23, 25.8)]
    vl = 18.6; o = [(0, -19.4), (1.6, -19.2), (3.2, -18.6), (4.1, -17.4), (3.9, -16.2), (2.8, -15.5), (0, -15.3)]; m = o+[(-x, z) for x, z in o[1:-1][::-1]]; deck_plate(N, m, vl, .11, 'dark'); lines_on(N, [(x*.97, z) for x, z in m+m[:1]], vl, h=.95, every=1.3); [N.rod((q*.3, vl-1.8, zm), (q*3.5, vl-.1, -17.2+e), .07, 7, 'grey') for q in (-1, 1) for e in (-.8, .8)]
    tower_gear(N, 0, zm, .44, HR+.6, 28.0, (1.57, -1.57), random.Random(3)); [N.lathe([(.44, -.06), (.52, -.05), (.52, .05), (.44, .06)], 0, v, zm, 'y', 22, 'grey') for v in (17.0, 20.4, 23.4, 26.6, 29.6, 32.4)]
    for q in (-1, 1): speaker(N, q*1.0, vl+.9, -15.6, q*.5); N.box(.4, .5, .3, q*1.2, vl+.27, -18.6, .03, 'grey'); target_post(N, q*3.4, vl, -18.2, q*2.2)
    yard_on(N, 29.6, zm+.36, 7.2, .1); [N.rod((q*3.6, 29.6, zm+.36), (0, 28.0, zm), .045, 6, 'grey') for q in (-1, 1)]
    N.box(.5, 1.5, .4, 0, 30.6, zm-.45, .06, 'grey'); N.box(.34, .3, .3, 0, 27.2, zm-.45, .04, 'grey')                              # the lamp box abaft it
    c = ring_of(0, zm, .85, n=22); deck_plate(N, c, 33.6, .08, 'dark'); lines_on(N, [(x*.95, zm+(z-zm)*.95) for x, z in c+c[:1]], 33.6, h=.85, wires=2, every=1.0)
    pole(N, (0, 33.3, zm-.1), (0, 40.4, zm-.1), table([(33.3, .2), (37, .15), (40.4, .07)]), 14); yard_on(N, 38.2, zm+.05, 3.2, .06)
    G = lambda t, d=0.0: (0, lerp(34.4, 40.6, t)+d, zm-lerp(.2, 7.9, t)); N.tube([G(0), G(.5), G(1)], .13, 10, 'grey'); N.tube([G(.02, -.75), G(.55, -.3)], .07, 8, 'grey'); [N.rod(G(t), G(t+.09, -.75+.45*(t+.09)/.55), .035, 5, 'grey') for t in (.06, .2, .34)]
    N.rod(G(.58), (0, 39.0, zm-.15), .05, 6, 'grey'); N.rod((0, 36.4, zm-.2), G(.58), .04, 6, 'grey'); [N.rod((q*1.1, G(k)[1], G(k)[2]), (-q*1.1, G(k)[1], G(k)[2]), .035, 5, 'grey') for q in (1,) for k in (.62, .96)]
    [N.box(.1, .16, .1, q, G(.96)[1]-.14, G(.96)[2], .02, 'dark') for q in (-1.05, 1.05)]; N.rungs(0, HR+.6, 33.4, zm-.38, 'z-', .4, .34, .14)




def foretop(out):
    B = P('Radar_Cabin'); out.append(B); B.crease = 24; y, z = TB+2.35+.45+2.55, 17.2; o = [(1.4, z-1.35), (1.4, z+.8), (.95, z+1.25)]
    B.prism(mirror(o), y-.1, y+1.95, 'smooth', bottom=False); deck_plate(B, mirror([(a*1.03, b) for a, b in o]), y+2.0, .07); [B.tube([(a*1.004, v, b) for a, b in mirror(o)], .026, 5, 'grey', closed=True) for v in (y+.12, y+1.0, y+1.86)]
    mattress(B, 0, y+1.05, z+1.62, 5.6, 2.15); [B.beam((q*1.2, y+v, z+.9), (q*1.2, y+v, z+1.6), .08, .1, 'grey') for q in (-1, 1) for v in (.4, 1.6)]
    B.push(T(0, y+.1, z-1.35) @ RY(pi)); B.door(0, 0, 0, 'z+', .6, 1.35); B.pop()
    for q in (-1, 1):
        B.rungs(q*1.4, y+.1, y+1.95, z-.6, 'x+' if q > 0 else 'x-', .4, .3, .12); jbox(B, q*1.4, y+1.2, z+.3, q*pi/2, .24, .32, .5, 2); lines_on(B, [(q*1.3, z+.7), (q*1.3, z-1.25), (q*.1, z-1.25)], y+2.0, h=.7, wires=2, every=.9)
    B.lathe([(.55, 0), (.55, .1), (.34, .2), (.3, .9), (.42, 1.0), (.42, 1.3), (.3, 1.5), (0, 1.58)], 0, y+2.0, z-.3, 'y', 24, 'smooth'); B.rod((0, y+3.5, z-.3), (0, y+4.9, z-.3), .035, 7, 'grey'); [B.rod((q*.55, y+4.1, z-.3), (-q*.55, y+4.1, z-.3), .02, 5, 'grey') for q in (1,)]


def waist(out):
    """Along her waist, clear of the tubes and of the guns run out over her side; the tubes' rings, the rails their
    fish are run in on, the spare warheads' lockers."""
    F = P('Lifelines'); out.append(F)
    for a, b in ((54, 41), (29.5, 6), (3, -9.0), (-29, -58)): K_.lines(F, FR(a), FR(b), 1.8)
    K_.gear(F, [FR(z) for z in (44.6, 24, 0, -38, -56)], [FR(z) for z in (51.6, 21, -34, -53)])
    for sg in (1, -1):
        for x, z, r, hh in ((14.6, 38.0, .45, 1.05), (16.2, 20.6, .4, 1.0), (15.4, -5.0, .45, 1.05), (14.6, -34.4, .5, 1.1), (12.2, -42.4, .4, 1.0), (10.4, -52.4, .5, 1.15), (12.0, 42.0, .5, 1.1)): mushroom(F, sg*x, on(x, z), z, r*.72, hh*.66)
        for x, z in ((12.6, 45.0), (15.6, 24.4), (14.4, -39.0), (9.6, -56.6)): hatch(F, sg*x, on(x, z), z, 1.05, 1.5)
        for x, z in ((7.2, 50.6), (8.6, -51.2)): cable_drum(F, sg*x, on(x, z), z, 0.0, .72, 1.1) if z < 0 else F.locker(sg*x, on(x, z), z, 1.5, .95, .6, sg*pi/2, 'grey')
        x, z = TUBES; y = on(x, z); F.lathe([(1.42, -.1), (1.42, .06), (1.3, .12), (0, .12)], sg*x, y, z, 'y', 44, 'grey'); F.bolts(24, 1.36, sg*x, y+.08, z, r=.024)
        F.box(.5, .7, 2.2, sg*13.75, on(13.7, -11.4)+.36, -11.6, .04, 'grey'); F.box(.5, .62, 1.6, sg*13.75, on(13.7, -18)+.32, -18.0, .04, 'grey') if False else None
        x, z = S2[6][:2]; ready_box(F, sg*(x-1.5), on(x, z), z, 1.0, .8, .45, sg*pi/2); x, z = S2[7][:2]; ready_box(F, sg*(x-1.5), on(x, z), z, 1.0, .8, .45, sg*pi/2)
    # the knees under the guns run out over her side
    A = next(p for p in out if p.name == 'Superstructure_Deck'); knees(A, [(13.1, .2), (13.1, 4.8)], D1-.1, 4.1, 1.15, 1.9)


bk.UPPER = ((3.0, 38.15, -17.65), (40.2, -17.8), (38.2, -17.65), (40.3, -17.8))
bk.cranes_, bk.waist = cranes_, waist


def build():
    out, seats = bk.build(); mainmast(out); foretop(out); return out, seats
