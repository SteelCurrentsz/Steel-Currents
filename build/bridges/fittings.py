"""What stands on a bridge. A man at each stands aft of it (-z) looking to the bow (+z), unless it says so."""
from shapes import *
P = {}
def piece(f): p = Piece(f.__name__); f(p, p.part('body')); P[p.name] = p; return f
def feet(b, r=.2, slot='paint', n=6): b.lathe(slot, [(0, 0), (r, 0), (r, .018), (r*.94, .024), (r*.62, .03), (0, .03)]); b.bolts('steel', (0, .024, 0), r*.8, n, .011, .012)

# ---------------- wheels ----------------
def spoked(w, R, n, wood, rim='brass'):
    if wood:
        w.torus('wood', (0, 0, 0), R, .03, 'z', 40, 10); w.torus('brass', (0, 0, 0), R, .0325, 'z', 40, 4)
        for k in range(n):
            a = 2*PI*k/n; u = V((math.cos(a), math.sin(a), 0)); z = V((0, 0, 1))
            w.lathe('wood', [(0, .05), (.02, .05), (.016, R*.35), (.024, R*.62), (.017, R*.8), (.02, R-.02), (.02, R+.03), (.013, R+.05), (.021, R+.1), (.016, R+.15), (.008, R+.165), (0, R+.166)], (0, 0, 0), u, 10, smooth=60)
        w.lathe('wood', [(0, -.045), (.1, -.045), (.108, -.03), (.108, .03), (.1, .045), (0, .045)], (0, 0, 0), 'z', 28); w.lathe('brass', [(0, -.062), (.05, -.058), (.066, -.045), (.066, .045), (0, .05)], (0, 0, 0), 'z', 24)
    else:
        w.torus(rim, (0, 0, 0), R, .017, 'z', 44, 10)
        for k in range(n): a = 2*PI*k/n; w.cyl(rim, (math.cos(a)*.04, math.sin(a)*.04, 0), (math.cos(a)*R, math.sin(a)*R, 0), .011, .009, 8)
        w.lathe(rim, [(0, -.05), (.034, -.048), (.045, -.03), (.045, .035), (0, .04)], (0, 0, 0), 'z', 20)
    w.torus('red', (0, R, 0), .024 if not wood else .036, .006, 'x', 14, 6)     # the king spoke's turk's head
def gyro_top(p, b, y, z=0, slot='paint'):
    """A gyro repeater on a slope, facing the man."""
    b.lathe(slot, [(0, 0), (.13, 0), (.15, .03), (.15, .09), (.135, .105), (.125, .1), (.12, .088), (0, .088)], (0, y, z), V((0, .9, -.44)).normalized(), 28); q = V((0, y, z))+V((0, .9, -.44)).normalized()*.0895
    p.dial('compass', q, V((0, .9, -.44)).normalized(), .119, up=(0, .44, .9)); b.torus('brass', q+V((0, .9, -.44)).normalized()*.004, .122, .006, V((0, .9, -.44)).normalized(), 28, 6)
@piece
def helm_us(p, b):       # the grey steering stand of an American pilot house
    b.box('trim', (0, 0, 0), (.5, .05, .46), .01); b.prism('paint', [(-.16, .05), (.17, .05), (.17, 1.16), (.04, 1.22), (-.1, 1.12), (-.16, .98)], -.21, .21, .016)
    b.cyl('steel', (0, 1.0, -.16), (0, 1.0, -.27), .035); gyro_top(p, b, 1.17, .02)
    for x in (-.15, .15): b.box('steel', (x, .3, -.165), (.03, .5, .01), .003)
    b.box('steel', (0, .5, -.166), (.2, .1, .008), .002); p.dial('rudder', V((0, 1.345, .218))+V((0, .25, -1)).normalized()*.0615, (0, .25, -1), .085); b.lathe('trim', [(0, 0), (.1, 0), (.1, .05), (.09, .06), (0, .06)], (0, 1.345, .218), V((0, .25, -1)).normalized(), 24); b.cyl('paint', (0, 1.15, .13), (0, 1.33, .2), .025)
    b.cyl('red', (.225, .85, 0), (.25, .85, 0), .03); spoked(p.part('wheel', (0, 1.0, -.27)), .36, 6, False, 'steel')
@piece
def helm_brass(p, b):    # a telemotor: brass and iron pedestal, brass-bound wheel, the British way and the liner's
    b.lathe('paint', [(0, 0), (.26, 0), (.26, .03), (.2, .05), (.15, .12), (.12, .4), (.13, .78), (.17, .86), (.17, 1.12), (.15, 1.16), (0, 1.16)], seg=32); b.torus('brass', (0, .86, 0), .172, .012, 'y', 32); b.torus('brass', (0, 1.13, 0), .165, .01, 'y', 32); b.bolts('brass', (0, .04, 0), .225, 8, .012, .014)
    b.cyl('brass', (0, 1.0, -.1), (0, 1.0, -.3), .05, .04); b.cyl('brass', (.1, .55, 0), (.24, .55, 0), .022); b.torus('brass', (.25, .55, 0), .05, .008, 'x', 18, 6)
    for x in (-.07, .07): b.tube('brass', [(x, .05, .12), (x, .5, .15), (x, .8, .14)], .014)
    b.lathe('brass', [(.0, 0), (.12, 0), (.13, .02), (.13, .07), (.115, .075), (.11, .06), (0, .06)], (0, 1.16, 0), V((0, .8, -.6)).normalized()); q = V((0, 1.16, 0))+V((0, .8, -.6)).normalized()*.062; p.dial('rudder', q, V((0, .8, -.6)).normalized(), .108, up=(0, .6, .8)); spoked(p.part('wheel', (0, 1.0, -.31)), .42, 8, True)
@piece
def helm_wood(p, b):     # the great spoked wheel of a Japanese or an older ship
    b.box('trim', (0, 0, .02), (.6, .06, .55), .012); b.prism('paint', [(-.14, .06), (.24, .06), (.22, 1.2), (-.1, 1.26), (-.12, 1.1)], -.17, .17, .02); b.cyl('brass', (0, 1.06, -.12), (0, 1.06, -.26), .06, .05); b.torus('brass', (0, 1.06, -.13), .1, .012, 'z')
    b.lathe('brass', [(0, 0), (.1, 0), (.11, .015), (.11, .06), (.098, .066), (.094, .054), (0, .054)], (0, 1.36, -.02), V((0, .5, -.86)).normalized()); p.dial('rudder', V((0, 1.36, -.02))+V((0, .5, -.86)).normalized()*.056, V((0, .5, -.86)).normalized(), .092, up=(0, .86, .5)); b.cyl('paint', (0, 1.2, .03), (0, 1.34, .02), .03); spoked(p.part('wheel', (0, 1.06, -.28)), .5, 8, True)
@piece
def helm_button(p, b):   # a German steering stand: she was steered by two press buttons, with the rudder's angle before the man
    b.box('trim', (0, 0, 0), (.62, .05, .5), .012); b.prism('paint', [(-.13, .05), (.2, .05), (.2, 1.2), (.08, 1.26), (-.17, 1.02), (-.17, .92), (-.1, .84)], -.27, .27, .018); n = V((0, .72, -.69)).normalized()
    p.dial('compass', V((0, 1.175, -.005))+n*.004, n, .11, up=(0, .69, .72)); b.torus('brass', V((0, 1.172, -.005)), .115, .009, n, 30, 6)
    for x in (-.19, .19): b.lathe('steel', [(0, 0), (.045, 0), (.045, .02), (.03, .024), (.03, .06), (.02, .068), (0, .07)], (x, 1.06, -.13), n, 20); b.torus('trim', V((x, 1.06, -.13)), .05, .007, n, 20, 6)
    p.dial('rudder', (0, 1.5, .1), (0, .1, -1), .12); b.lathe('trim', [(0, 0), (.135, 0), (.135, .07), (.125, .08), (0, .08)], (0, 1.492, .18), V((0, .1, -1)).normalized(), 28); b.cyl('paint', (0, 1.2, .12), (0, 1.45, .16), .03); b.tube('steel', [(-.3, .92, -.2), (-.3, .98, -.24), (.3, .98, -.24), (.3, .92, -.2)], .014)
@piece
def helm_modern(p, b):   # a console of the missile age, a small wheel on it
    b.box('trim', (0, 0, .04), (1.0, .08, .56), .01); b.prism('paint', [(-.12, .08), (.32, .08), (.32, 1.18), (.2, 1.24), (.06, 1.0), (-.26, .9), (-.26, .84), (-.12, .76)], -.52, .52, .014); n = V((0, .5, -.86)).normalized(); m = V((0, .954, -.298)).normalized()
    for x in (-.26, .26): b.box('black', (x, 1.0, .135), (.44, .28, .03), .008, (.53, 0, 0)); p.pic('conn' if x < 0 else 'nav', V((x, 1.118, .108))+n*.016, n, .4, .235, up=(0, .86, .5))
    for i in range(10): b.box(('steel', 'green', 'red', 'steel', 'black')[i % 5], (-.42+i*.052 if i < 5 else .2+(i-5)*.052, .96-.0, -.06), (.03, .018, .03), .004, (-.3, 0, 0))
    b.cyl('black', (.36, .92, -.17), (.36, .99, -.2), .02); b.ball('black', (.36, 1.0, -.205), .028); w = p.part('wheel', (0, 1.0, -.22)); w.torus('black', (0, 0, 0), .15, .014, V((0, .45, -.9)).normalized(), 30, 8)
    for a in (PI/2, PI*7/6, PI*11/6): w.cyl('steel', (0, 0, .01), (math.cos(a)*.15, math.sin(a)*.135, math.sin(a)*.067), .01)
    w.ball('black', (0, 0, 0), .035); b.cyl('steel', (0, .9, -.1), (0, 1.0, -.21), .02); b.box('steel', (0, .1, -.13), (.9, .05, .012), .004)
@piece
def helm_boat(p, b):     # a motor boat's dash: car wheel, throttles, clocks
    b.prism('paint', [(-.02, .7), (.2, .7), (.2, 1.12), (.12, 1.14), (-.02, .98)], -.55, .55, .01); n = V((0, .66, -.75)).normalized()
    for i, k in enumerate(('rpm', 'rpm', 'rpm', 'compass', 'knots')): q = V((-.42+i*.2, 1.055, .046)); b.torus('brass', q, .062, .007, n, 22, 6); p.dial(k, q+n*.003, n, .06, up=(0, .75, .66))
    w = p.part('wheel', (.28, .95, -.14)); w.torus('black', (0, 0, 0), .2, .015, V((0, .3, -.95)).normalized(), 34, 8)
    for k in range(3): a = PI/2+k*2*PI/3; w.cyl('steel', (0, 0, 0), (math.cos(a)*.2, math.sin(a)*.19, math.sin(a)*.06), .009)
    w.ball('steel', (0, 0, 0), .035); b.cyl('steel', (.28, .85, .02), (.28, .95, -.13), .018); b.box('steel', (-.3, .92, -.06), (.24, .05, .1), .01)
    for i in range(3): x = -.38+i*.08; b.cyl('steel', (x, .95, -.06), (x, 1.1, -.1+i*.012), .008); b.ball('red' if i == 1 else 'black', (x, 1.11, -.103+i*.012), .02)
# ---------------- engine telegraphs ----------------
def tele(p, b, x=0, words='tele', lev='lever', slot='brass', H=1.12):
    b.lathe('paint' if slot != 'brass' else 'brass', [(0, 0), (.17, 0), (.17, .02), (.15, .035), (.075, .07), (.055, .12), (.047, .4), (.047, H-.3), (.065, H-.22), (.05, H-.2), (0, H-.2)], (x, 0, 0), seg=24); b.bolts('steel', (x, .026, 0), .13, 4, .01, .012)
    for z in (-1, 1): b.torus(slot, (x, H, z*.07), .182, .013, 'z', 36, 8); p.dial(words, (x, H, z*.0745), (0, 0, z), .175)
    b.lathe(slot, [(0, -.07), (.19, -.07), (.196, -.05), (.196, .05), (.19, .07), (0, .07)], (x, H, 0), 'z', 36); b.ball(slot, (x, H+.185, 0), .045, 14, 5, 0, PI/2)
    l = p.part(lev, (x, H, 0))
    for z in (-1, 1): l.box(slot, (0, .02, z*.094), (.022, .24, .01), .003); l.lathe(slot, [(0, 0), (.032, 0), (.03, .012), (0, .014)], (0, 0, z*.088), (0, 0, z), 18)
    l.cyl(slot, (0, .262, -.1), (0, .262, .1), .012); l.cyl('wood', (0, .262, -.075), (0, .262, .075), .02); l.box('red', (0, .05, -.081), (.01, .1, .003), 0); l.box('red', (0, .05, .081), (.01, .1, .003), 0)
@piece
def telegraph(p, b): tele(p, b)
@piece
def telegraph_twin(p, b):    # both shafts on one stand, as an American lee helm
    b.box('trim', (0, 0, 0), (.62, .04, .42), .01); b.prism('paint', [(-.13, .04), (.13, .04), (.13, .86), (-.13, .86)], -.24, .24, .014)
    for i, x in enumerate((-.21, .21)):
        b.lathe('paint', [(0, -.07), (.19, -.07), (.196, -.05), (.196, .05), (.19, .07), (0, .07)], (x, 1.05, 0), 'z', 36); l = p.part('lever' if not i else 'lever2', (x, 1.05, 0))
        for z in (-1, 1): b.torus('brass', (x, 1.05, z*.07), .182, .011, 'z', 36, 8); p.dial('tele', (x, 1.05, z*.0745), (0, 0, z), .175); l.box('brass', (0, .02, z*.094), (.022, .24, .01), .003)
        l.cyl('brass', (0, .262, -.1), (0, .262, .1), .012); l.cyl('black', (0, .262, -.075), (0, .262, .075), .02); l.box('red', (0, .05, -.081), (.01, .1, .003), 0)
    p.dial('rpm', (0, .7, -.134), (0, 0, -1), .07); b.torus('brass', (0, .7, -.132), .073, .007, 'z', 22, 6)
@piece
def telegraph_modern(p, b):  # throttles on a pedestal console
    b.box('trim', (0, 0, .05), (.56, .08, .5), .01); b.prism('paint', [(-.12, .08), (.28, .08), (.28, 1.02), (-.2, .9), (-.2, .84), (-.12, .78)], -.28, .28, .012); n = V((0, .97, -.24)).normalized()
    for i, x in enumerate((-.08, .08)): b.box('black', (x, .945, .03), (.05, .012, .3), .003, (-.245, 0, 0)); l = p.part('lever' if not i else 'lever2', (x, .9, .03)); l.box('steel', (0, .04, 0), (.018, .13, .03), .004); l.box('black', (0, .16, 0), (.06, .04, .055), .012)
    p.pic('eng', V((0, 1.025, .27))+V((0, 0, -.045)), (0, .1, -1), .44, .2); b.box('black', (0, .93, .26), (.5, .24, .05), .008)
# ---------------- compasses and bearings ----------------
def binn(p, b, body, H=1.05):
    b.lathe(body, [(0, 0), (.24, 0), (.24, .04), (.2, .06), (.17, .12), (.155, .5), (.16, H-.2), (.19, H-.16), (.19, H-.1), (0, H-.1)], seg=8 if body == 'wood' else 28, a0=PI/8); b.bolts('brass', (0, .05, 0), .215, 8, .012, .012)
    b.lathe('brass', [(.17, H-.1), (.205, H-.09), (.21, H-.02), (.2, H), (.185, H), (.18, H-.03), (0, H-.03)], seg=32); p.dial('compass', (0, H-.026, 0), (0, 1, 0), .172, up=(0, 0, 1))
    for s, c in ((1, 'red'), (-1, 'green')): b.ball(c, (s*.31, H-.09, 0), .085, 20, 10); b.box('brass', (s*.22, H-.12, 0), (.14, .02, .07), .004)
    b.box('brass', (0, H-.6, -.165), (.09, .34, .012), .003)
def hood(b):
    q = [(.2, 1.03), (.206, 1.09), (.18, 1.2), (.11, 1.27), (.03, 1.292), (0, 1.293)]; b.lathe('brass', q, seg=20, arc=PI, a0=-PI/2); b.lathe('brass', [(max(0, r-.006), y-.005) for r, y in q][::-1], seg=20, arc=PI, a0=-PI/2)
    b.tube('brass', [(-.2, 1.03, 0)]+[(-r, y, 0) for r, y in q[1:]]+[(r, y, 0) for r, y in q[-2::-1]], .007, 6)
@piece
def binnacle(p, b): binn(p, b, 'paint'); hood(b)
@piece
def binnacle_wood(p, b): binn(p, b, 'wood'); hood(b)
@piece
def pelorus(p, b):       # a gyro repeater on its stand, an azimuth circle on top to take bearings with
    feet(b, .19); b.lathe('paint', [(0, .03), (.075, .03), (.06, .08), (.055, .85), (.1, .95), (.15, .98), (.16, 1.06), (.15, 1.09), (.14, 1.09), (.135, 1.07), (0, 1.07)], seg=28); p.dial('compass', (0, 1.073, 0), (0, 1, 0), .134, up=(0, 0, 1)); b.torus('brass', (0, 1.095, 0), .142, .008, 'y', 32, 6)
    a = p.part('ring', (0, 1.1, 0)); a.torus('brass', (0, 0, 0), .125, .006, 'y', 32, 6); a.box('brass', (0, 0, .125), (.03, .1, .008), .002); a.box('brass', (0, 0, -.125), (.022, .075, .008), .002); a.box('brass', (0, 0, 0), (.245, .006, .012), .001); a.box('mirror', (0, .012, .108), (.05, .05, .004), 0, (.6, 0, 0))
@piece
def bigbino(p, b):       # a lookout's twelve-centimetre binoculars, Japanese pattern, on a trainable pedestal
    feet(b, .2); b.lathe('paint', [(0, .03), (.1, .03), (.075, .1), (.07, .8), (.09, .84), (.09, .9), (0, .9)], seg=24); t = p.part('top', (0, .9, 0)); t.lathe('trim', [(0, 0), (.08, 0), (.08, .05), (0, .05)])
    for s in (-1, 1):
        t.box('paint', (s*.17, .04, 0), (.022, .34, .1), .01); t.cyl('paint', (s*.08, .34, -.1), (s*.08, .36, .36), .055, .075, 24); t.cyl('trim', (s*.08, .358, .34), (s*.08, .361, .43), .082, .084, 24, .006); t.cyl('mirror', (s*.08, .361, .43), (s*.08, .3611, .434), .07, seg=24, bev=0)
        t.box('paint', (s*.06, .29, -.17), (.085, .11, .13), .014); t.cyl('black', (s*.035, .4, -.17), (s*.035, .44, -.27), .024, .027, 18); t.cyl('steel', (s*.18, .34, 0), (s*.215, .34, 0), .035)
    t.box('paint', (0, .3, .0), (.32, .06, .1), .012); t.tube('black', [(-.2, .18, -.14), (-.12, .15, -.2), (.12, .15, -.2), (.2, .18, -.14)], .014); t.lathe('rubber', [(.05, 0), (.065, .01), (.065, .03), (.05, .04)], (0, .47, -.24), (0, 0, -1), 14); t.box('trim', (0, .36, .1), (.05, .05, .2), .008)
@piece
def director_sight(p, b):   # a target bearing sight: German Zielsaeule, British Evershed
    feet(b, .22); b.lathe('paint', [(0, .03), (.13, .03), (.11, .12), (.1, .82), (.14, .9), (.14, .98), (0, .98)], seg=28); t = p.part('top', (0, .98, 0)); t.lathe('trim', [(0, 0), (.13, 0), (.13, .05), (.1, .07), (0, .07)])
    t.box('paint', (0, .06, 0), (.09, .22, .12), .014)
    for s in (-1, 1): t.cyl('black', (s*.045, .3, -.14), (s*.045, .31, .14), .036, .042, 20); t.cyl('black', (s*.045, .3, -.14), (s*.045, .299, -.17), .024, .028, 18); t.cyl('mirror', (s*.045, .31, .14), (s*.045, .31, .142), .036, seg=20, bev=0); t.tube('black', [(s*.05, .16, -.04), (s*.16, .15, -.1), (s*.2, .15, -.16)], .014)
    p.dial('bearing', (0, .75, -.108), (0, 0, -1), .07); b.torus('brass', (0, .75, -.106), .073, .007, 'z', 22, 6)
# ---------------- where men sit ----------------
def seat(b, y, slot='leather', arms=True):
    b.box(slot, (0, y, .02), (.5, .1, .46), .035, None, 3); b.box(slot, (0, y+.13, -.22), (.48, .46, .09), .035, (-.12, 0, 0), 3); b.tube('steel', [(-.22, y, -.2), (-.22, y+.2, -.27), (-.22, y+.6, -.33), (.22, y+.6, -.33), (.22, y+.2, -.27), (.22, y, -.2)], .014)
    if arms:
        for s in (-1, 1): b.tube('steel', [(s*.27, y+.02, .2), (s*.27, y+.24, .2), (s*.27, y+.26, -.2)], .013); b.box(slot, (s*.27, y+.25, 0), (.06, .035, .34), .014)
@piece
def chair(p, b):         # the captain's: high, so he sees over the dodger
    feet(b, .24, 'steel'); b.cyl('steel', (0, .03, 0), (0, .88, 0), .05, .045); b.torus('steel', (0, .38, .02), .22, .013, 'y', 28); b.cyl('steel', (0, .38, -.2), (0, .38, .24), .011); seat(b, .88)
@piece
def stool(p, b):
    feet(b, .17, 'steel', 4); b.cyl('steel', (0, .03, 0), (0, .7, 0), .035); b.lathe('leather', [(0, 0), (.17, 0), (.185, .02), (.185, .05), (.16, .075), (0, .085)], (0, .7, 0), seg=24, smooth=60); b.torus('steel', (0, .3, 0), .14, .01, 'y', 24)
@piece
def chair_modern(p, b):
    feet(b, .26, 'trim'); b.lathe('trim', [(0, .03), (.12, .03), (.09, .1), (.07, .75), (.12, .82), (0, .82)]); b.box('black', (0, .8, .04), (.54, .13, .5), .05, None, 3); b.box('black', (0, .95, -.24), (.5, .62, .13), .05, (-.14, 0, 0), 3); b.box('black', (0, 1.56, -.34), (.3, .2, .1), .04, (-.1, 0, 0), 3); b.box('trim', (0, .28, .3), (.42, .03, .2), .008); b.cyl('trim', (0, .3, .05), (0, .3, .28), .03)
    for s in (-1, 1): b.box('black', (s*.31, 1.04, .02), (.09, .07, .4), .02); b.box('trim', (s*.31, .88, -.1), (.05, .18, .07), .01)
    b.box('black', (.31, 1.12, .17), (.13, .1, .02), .004, (.7, 0, 0)); p.pic('nav', (.31, 1.158, .185), V((0, .8, -.6)).normalized(), .11, .07, up=(0, .6, .8))
# ---------------- radar, plots and boards ----------------
@piece
def radar(p, b):         # a remote plan position indicator, looked down into through a hood
    b.box('trim', (0, 0, 0), (.56, .06, .6), .01); b.prism('paint', [(-.26, .06), (.27, .06), (.27, 1.02), (.1, 1.08), (-.26, .94)], -.27, .27, .018); n = V((0, .93, -.36)).normalized()
    b.lathe('rubber', [(.17, 0), (.185, 0), (.2, .2), (.185, .2), (.165, .01)], (0, 1.02, -.07), n, 28); p.dial('ppi', V((0, 1.015, -.07))+n*.008, n, .168, up=(0, .36, .93))
    for i in range(6): b.cyl('black', (-.2+i*.08, .83, -.258), (-.2+i*.08, .83, -.285), .018, .016, 14)
    b.box('steel', (0, .7, -.262), (.42, .05, .008), .002)
    for i in range(5): b.box('trim', (0, .2+i*.06, -.26), (.36, .02, .008), .002)
@piece
def console(p, b):       # two flat screens on a sloped desk
    b.box('trim', (0, 0, .06), (1.24, .08, .56), .01); b.prism('paint', [(-.12, .08), (.36, .08), (.36, 1.32), (.26, 1.36), (.12, .96), (-.24, .86), (-.24, .8), (-.12, .72)], -.64, .64, .014); n = V((0, .33, -.943)).normalized()
    for x, k in ((-.31, 'ppi2'), (.31, 'nav')): b.box('black', (x, .98, .125), (.54, .35, .03), .008, (.34, 0, 0)); p.pic(k, V((x, 1.147, .1835))+n*.0172, n, .5, .3, up=(0, .943, .33))
    m = V((0, .963, -.268)).normalized()
    for x in (-.31, .31): b.box('black', (x, .905, -.07), (.42, .014, .15), .004, (-.27, 0, 0)); b.ball('steel', (x+.26, .94, -.06), .026)
    for x in (-.4, -.2, .2, .4): b.box('trim', (x, .15, -.125), (.17, .5, .012), .004)
@piece
def chart(p, b):         # chart table, drawers under it
    b.box('wood', (0, .08, 0), (1.18, .8, .76), .008); b.box('trim', (0, 0, 0), (1.1, .08, .68), 0); b.box('wood', (0, .88, 0), (1.26, .035, .84), .01)
    for i in range(4): b.box('wood', (0, .12+i*.19, -.382), (1.1, .17, .014), .005); [b.tube('brass', [(x-.05, .21+i*.19, -.39), (x-.05, .205+i*.19, -.412), (x+.05, .205+i*.19, -.412), (x+.05, .21+i*.19, -.39)], .006, 6) for x in (-.32, .32)]
    p.pic('chart', (0, .9175, .0), (0, 1, 0), 1.12, .72, up=(0, 0, 1)); b.box('wood', (0, .915, .41), (1.26, .025, .02), .004)
    for z in (.02, .1): b.box('black', (.1, .919, z), (.46, .012, .045), .003, (0, .3, 0))
    for r in (-.3, .3): b.cyl('brass', (-.25, .926, -.12), (-.25+math.sin(r)*.18, .924, -.12+math.cos(r)*.18), .005, .002, 6, 0)
    b.tube('black', [(.55, .915, .34), (.55, 1.25, .34), (.5, 1.36, .28), (.38, 1.38, .16)], .009); b.lathe('trim', [(.02, 0), (.03, -.01), (.085, -.09), (.08, -.09), (.025, -.015)], (.36, 1.385, .14), 'y', 20); b.ball('glow', (.36, 1.32, .14), .025, 12, 6)
    b.box('wood', (-.46, .915, .28), (.2, .13, .2), .006); p.dial('clock', (-.46, 1.047, .28), (0, 1, 0), .07, up=(0, 0, 1))
@piece
def chart_open(p, b):    # the hooded chart table of an open bridge
    b.box('paint', (0, .0, .1), (1.0, .9, .6), .012); b.prism('paint', [(-.2, .9), (-.16, .9), (.0, 1.3), (.4, 1.3), (.4, .9), (.43, .9), (.43, 1.34), (-.03, 1.34)], -.5, .5, .004); b.box('paint', (-.49, .9, .1), (.02, .4, .6), .003); b.box('paint', (.49, .9, .1), (.02, .4, .6), .003); p.pic('chart', (0, .906, .1), (0, 1, 0), .9, .52, up=(0, 0, 1)); b.ball('glow', (0, 1.27, .25), .025, 12, 6)
    for i in range(3): b.box('trim', (0, .15+i*.24, -.204), (.9, .2, .012), .004)
@piece
def plot(p, b):          # a glazed plotting table
    for x in (-.45, .45):
        for z in (-.3, .3): b.box('paint', (x, 0, z), (.06, .86, .06), .006)
    b.box('paint', (0, .8, 0), (1.06, .12, .78), .012); p.pic('plot', (0, .9235, 0), (0, 1, 0), .92, .64, up=(0, 0, 1)); b.box('trim', (0, .915, .34), (.98, .012, .03), .003); b.box('trim', (0, .915, -.34), (.98, .012, .03), .003); b.box('trim', (.475, .915, 0), (.03, .012, .65), .003); b.box('trim', (-.475, .915, 0), (.03, .012, .65), .003)
# ---------------- on the bulkheads and deckhead: z = 0 is the plate, they stand off it toward -z ----------------
@piece
def voices(p, b):        # four voice pipes with their bell mouths and lids, up out of the deck
    for i in range(4):
        x = -.24+i*.16; h = 1.12+(i % 2)*.07; b.tube('brass', [(x, 0, .02), (x, h-.12, .02), (x, h-.04, 0), (x, h+.01, -.05)], .027, 12); d = V((0, .62, -.78)).normalized(); b.lathe('brass', [(.027, 0), (.032, .02), (.045, .06), (.072, .1), (.078, .104), (.07, .104), (.04, .06), (.02, .02)], (x, h, -.045), d, 20, smooth=60); q = V((x, h, -.045))+d*.1+V((0, .07, .055)); b.lathe('brass', [(0, 0), (.076, 0), (.076, .01), (0, .02)], q, V((0, .35, .94)).normalized(), 20); b.torus('brass', (x, .5, .02), .03, .008, 'y', 14, 6); b.box('steel', (x, h-.32, .0), (.1, .045, .006), .001)
    b.box('steel', (0, .42, .04), (.62, .03, .02), .004); b.box('steel', (0, .9, .04), (.62, .03, .02), .004)
@piece
def phones(p, b):        # sound-powered telephones and their call box
    b.box('paint', (0, 0, -.05), (.34, .3, .1), .012); p.dial('selector', (-.07, .17, -.103), (0, 0, -1), .07); b.cyl('black', (-.07, .17, -.1), (-.07, .17, -.135), .02); b.torus('steel', (.11, .21, -.105), .03, .006, 'z', 16, 6); b.cyl('steel', (.11, .1, -.1), (.11, .1, -.125), .012)
    for x in (-.28, .28): b.box('steel', (x, .08, -.03), (.05, .06, .06), .006); b.box('steel', (x, .24, -.03), (.05, .04, .06), .006); b.cyl('black', (x, .06, -.09), (x, .27, -.09), .017); b.lathe('black', [(.02, 0), (.032, .015), (.032, .035), (0, .035)], (x, .06, -.08), (0, 0, -1), 16); b.lathe('black', [(.02, 0), (.03, .012), (.03, .03), (0, .03)], (x, .27, -.08), (0, 0, -1), 16); b.tube('black', [(x, .06, -.09), (x*.9, -.06, -.06), (x*.7, -.05, -.05), (x*.55, .02, -.05)], .006, 6)
@piece
def squawk(p, b):        # the 21MC: a grey box of keys and a loudspeaker
    b.box('paint', (0, 0, -.07), (.42, .28, .14), .014)
    for i in range(10): b.box('cream' if i % 5 else 'red', (-.17+(i % 5)*.036, .16-(i//5)*.06, -.145), (.024, .035, .014), .003)
    for i in range(7): b.box('black', (.11, .07+i*.024, -.142), (.15, .009, .006), 0)
    b.cyl('black', (-.15, .05, -.14), (-.15, .05, -.165), .018); b.cyl('black', (-.05, .05, -.14), (-.05, .05, -.165), .018)
@piece
def gauges(p, b):        # the row over the windows: rudder, revolutions, speed, clock, heel
    b.box('paint', (0, -.14, -.03), (1.36, .28, .06), .012)
    for i, k in enumerate(('knots', 'rpm', 'rudder', 'rpm', 'heel')): x = -.54+i*.27; b.lathe('trim', [(0, 0), (.118, 0), (.118, .05), (.11, .058), (.102, .05), (0, .05)], (x, 0, -.055), (0, 0, -1), 28); b.torus('brass', (x, 0, -.108), .107, .006, 'z', 28, 6); p.dial(k, (x, 0, -.1055), (0, 0, -1), .101)
@piece
def clock(p, b): b.lathe('brass', [(0, 0), (.13, 0), (.13, .04), (.115, .06), (.108, .05), (0, .05)], (0, 0, 0), (0, 0, -1), 28); p.dial('clock', (0, 0, -.0508), (0, 0, -1), .107)
@piece
def baro(p, b): b.lathe('brass', [(0, 0), (.11, 0), (.11, .05), (.095, .06), (.088, .05), (0, .05)], (0, 0, 0), (0, 0, -1), 24); p.dial('baro', (0, 0, -.0508), (0, 0, -1), .087)
@piece
def screens(p, b):       # a row of flat screens over modern windows
    for x, k in ((-.62, 'eng'), (0, 'conn'), (.62, 'nav')): b.box('black', (x, -.16, -.06), (.56, .32, .06), .008, (-.16, 0, 0)); p.pic(k, (x, .0, -.1185), V((0, -.16, -.987)).normalized(), .52, .28); b.box('steel', (x, .1, -.03), (.08, .1, .05), .004)
@piece
def clearview(p, b):     # a disc of glass spun so fast no spray stays on it
    b.torus('trim', (0, 0, 0), .22, .016, 'z', 36, 8); b.lathe('trim', [(0, -.1), (.045, -.1), (.055, -.085), (.055, -.01), (.03, 0), (.03, .02), (0, .02)][::1], (0, 0, 0), 'z', 20); b.box('trim', (0, -.32, -.03), (.05, .3, .04), .006)
@piece
def ladder(p, b):        # up to a scuttle in the deckhead: 2.3 m, foot at 0, a hand off the plate
    for s in (-.2, .2): b.box('steel', (s, 0, -.12), (.014, 2.3, .055), .003); [b.box('steel', (s, y, -.055), (.014, .05, .11), .002) for y in (.2, 1.1, 2.0)]
    for i in range(7): b.cyl('steel', (-.2, .3+i*.3, -.12), (.2, .3+i*.3, -.12), .011, seg=8)
@piece
def door(p, b):          # a watertight door in its frame, shut, .8 by 1.84 m, its foot at the sill
    b.box('trim', (0, .1, -.012), (.94, .05, .05), .006)
    for s in (-1, 1): b.box('trim', (s*.445, .1, -.012), (.05, 1.88, .05), .006)
    b.box('trim', (0, 1.96, -.012), (.94, .05, .05), .006); b.box('paint', (0, .16, -.035), (.8, 1.79, .035), .05, None, 3); b.box('paint', (0, .34, -.058), (.5, .6, .012), .02); b.box('paint', (0, 1.12, -.058), (.5, .6, .012), .02)
    for y in (.32, 1.0, 1.72):
        for s in (-1, 1): b.cyl('steel', (s*.36, y, -.05), (s*.36, y, -.09), .018); b.box('steel', (s*.36, y-.015, -.092), (.03, .15, .014), .005, (0, 0, s*.7))
    b.torus('brass', (0, 1.42, -.068), .12, .016, 'z', 24, 8); b.cyl('mirror', (0, 1.42, -.066), (0, 1.42, -.068), .11, seg=24, bev=0)
@piece
def doorleaf(p, b):      # the same leaf hooked back open; its hinge at x = 0, lying along -x
    b.box('paint', (-.4, .16, 0), (.8, 1.79, .035), .05, None, 3); b.torus('rubber', (-.4, 1.05, .022), .02, .004, 'z', 8, 4)
    for y in (.32, 1.0, 1.72): b.cyl('steel', (-.72, y, .03), (-.72, y, -.06), .018); b.box('steel', (-.72, y-.015, -.06), (.03, .15, .014), .005, (0, 0, .7)); b.cyl('steel', (.01, y-.06, 0), (.01, y+.06, 0), .018)
@piece
def extinguisher(p, b): b.lathe('red', [(0, 0), (.065, 0), (.07, .02), (.07, .42), (.05, .49), (.022, .52), (.022, .56), (0, .56)], (0, 0, -.1), seg=20); b.box('steel', (0, .25, -.02), (.1, .04, .05), .004); b.tube('black', [(0, .54, -.1), (.07, .55, -.11), (.1, .4, -.12), (.09, .15, -.12)], .009); b.torus('steel', (0, .3, -.1), .072, .005, 'y', 20, 4)
@piece
def locker(p, b): b.box('paint', (0, 0, -.09), (.42, .5, .18), .01); b.box('red', (0, .32, -.183), (.13, .035, .004), 0); b.box('red', (0, .273, -.183), (.035, .13, .004), 0); b.box('steel', (.17, .22, -.185), (.02, .08, .02), .004)
@piece
def flags(p, b):         # signal flags in their pigeon holes
    b.box('paint', (0, 0, -.17), (1.1, 1.0, .34), .01); cs = ['red', 'cream', 'green', 'canvas', 'red', 'brass', 'cream', 'black']
    for i in range(6):
        for j in range(5): x = -.445+i*.178; y = .06+j*.185; b.box('black', (x, y, -.337), (.16, .16, .01), 0); b.lathe(cs[(i*3+j*5) % 8], [(0, 0), (.045, 0), (.05, .012), (.035, .02), (0, .022)], (x, y+.06, -.343), (0, 0, -1), 10); b.lathe(cs[(i*5+j*3+1) % 8], [(0, 0), (.03, 0), (.028, .01), (0, .012)], (x+.045, y+.11, -.343), (0, 0, -1), 8)
@piece
def fusebox(p, b): b.box('paint', (0, 0, -.06), (.36, .5, .12), .01); [b.cyl('steel', (x, y, -.12), (x, y, -.14), .014) for x in (-.1, 0, .1) for y in (.1, .2)]; b.box('black', (0, .32, -.125), (.24, .1, .012), .003); [b.tube('trim', [(x, .5, -.06), (x, .9, -.06)], .014) for x in (-.1, 0, .1)]
@piece
def lamp(p, b): b.lathe('trim', [(0, 0), (.1, 0), (.11, -.02), (.11, -.04), (.095, -.045)][::-1], seg=20); b.ball('glow', (0, -.035, 0), .085, 16, 6, -PI/2, 0); [b.tube('steel', [(math.cos(a)*.1, -.04, math.sin(a)*.1), (math.cos(a)*.08, -.1, math.sin(a)*.08), (0, -.135, 0)], .004, 5) for a in (0, 2.1, 4.2)]
@piece
def binos(p, b):
    for s in (-1, 1): b.cyl('black', (s*.036, .035, -.07), (s*.036, .035, .02), .022, .03); b.cyl('black', (s*.036, .035, .02), (s*.036, .035, .075), .031, .034); b.cyl('mirror', (s*.036, .035, .075), (s*.036, .035, .076), .028, bev=0)
    b.box('black', (0, .025, -.03), (.05, .016, .06), .004)
@piece
def signal_lamp(p, b):   # a ten-inch signalling lamp on a rail bracket: louvres, handle, sight
    b.cyl('paint', (0, 0, 0), (0, 1.02, 0), .028); feet(b, .11, 'paint', 4); t = p.part('top', (0, 1.02, 0)); t.tube('steel', [(-.17, .26, 0), (-.17, .06, 0), (-.1, 0, 0), (.1, 0, 0), (.17, .06, 0), (.17, .26, 0)], .013)
    t.lathe('paint', [(0, -.14), (.07, -.13), (.13, -.06), (.14, 0), (.14, .13), (.15, .135), (.15, .155), (.135, .155), (.135, .13)], (0, .26, 0), 'z', 28); [t.box('trim', (0, .26-.12+i*.04, .135), (2*math.sqrt(max(.0004, .134**2-(-.12+i*.04)**2)), .004, .024), 0, (.5, 0, 0)) for i in range(1, 7)]; t.tube('black', [(.07, .2, -.13), (.1, .17, -.22), (.1, .13, -.26)], .012); t.cyl('trim', (0, .41, -.1), (0, .41, .12), .012)
@piece
def lookout(p, b):       # a sky lookout's reclining seat with its glasses on an arm
    feet(b, .22, 'steel'); b.cyl('steel', (0, .03, 0), (0, .42, 0), .05); b.box('leather', (0, .42, .05), (.42, .08, .44), .03, None, 3); b.box('leather', (0, .5, -.2), (.42, .62, .08), .03, (-.6, 0, 0), 3); b.tube('steel', [(.24, .45, 0), (.27, .8, -.05), (.24, 1.05, .1), (.04, 1.1, .16)], .014)
    for s in (-1, 1): b.cyl('black', (s*.04, 1.1, .08), (s*.04, 1.2, .24), .028, .038)
@piece
def compass_small(p, b): b.box('paint', (0, 0, 0), (.2, .1, .2), .02); b.ball('mirror', (0, .1, 0), .08, 20, 5, 0, PI/2); p.dial('compass', (0, .102, 0), (0, 1, 0), .075, up=(0, 0, 1)); b.torus('brass', (0, .102, 0), .082, .007, 'y', 24, 6)
# ---------------- a submarine's conning tower ----------------
@piece
def tdc(p, b):           # the torpedo data computer: against her side, its face to the middle (-z)
    b.box('trim', (0, 0, -.22), (1.0, .08, .4), .008); b.box('paint', (0, .08, -.22), (.98, 1.3, .4), .014)
    for i, (x, y, r, k) in enumerate(((-.28, 1.14, .13, 'bearing'), (.05, 1.14, .13, 'bearing'), (.33, 1.17, .09, 'rpm'), (-.3, .8, .11, 'knots'), (-.03, .8, .11, 'clock'), (.26, .82, .13, 'compass'))): b.torus('steel', (x, y, -.424), r+.006, .008, 'z', 24, 6); p.dial(k, (x, y, -.4225), (0, 0, -1), r)
    for i in range(6): x = -.38+i*.15; b.cyl('black', (x, .55, -.42), (x, .55, -.46), .03, .028, 14); b.cyl('steel', (x+.02, .55, -.46), (x+.02, .55, -.5), .007, seg=8)
@piece
def helm_sub(p, b):      # a boat's wheel on the forward bulkhead, its indicators over it
    b.box('paint', (0, .7, -.07), (.62, .95, .14), .012); b.cyl('steel', (0, .95, -.14), (0, .95, -.24), .03); p.dial('compass', (0, 1.42, -.144), (0, 0, -1), .13); b.torus('brass', (0, 1.42, -.143), .136, .008, 'z', 28, 6); p.dial('rudder', (-.21, 1.2, -.144), (0, 0, -1), .07); b.torus('brass', (-.21, 1.2, -.143), .074, .006, 'z', 20, 6); p.dial('knots', (.21, 1.2, -.144), (0, 0, -1), .07); b.torus('brass', (.21, 1.2, -.143), .074, .006, 'z', 20, 6); spoked(p.part('wheel', (0, .95, -.25)), .26, 6, False, 'steel')
@piece
def helm_uboat(p, b):    # and a German one's: two buttons and an indicator
    b.box('paint', (0, .75, -.08), (.44, .5, .16), .014); p.dial('rudder', (0, 1.12, -.163), (0, 0, -1), .09); b.torus('brass', (0, 1.12, -.162), .095, .007, 'z', 24, 6); [b.lathe('steel', [(0, 0), (.04, 0), (.04, .02), (.028, .025), (.028, .055), (0, .06)], (x, .88, -.16), (0, 0, -1), 18) for x in (-.12, .12)]; p.dial('compass', (0, 1.5, -.06), (0, -.1, -1), .13); b.lathe('trim', [(0, 0), (.145, 0), (.145, .06), (.135, .065), (0, .065)], (0, 1.5, .01), (0, -.1, -1), 28)
@piece
def depth(p, b):         # the great depth gauge, a small one and her trim
    b.box('paint', (0, -.22, -.03), (.74, .46, .06), .014); [(b.lathe('brass', [(0, 0), (r+.014, 0), (r+.014, .05), (r+.002, .06), (r-.002, .05), (0, .05)], (x, y, -.055), (0, 0, -1), 30), p.dial(k, (x, y, -.1055), (0, 0, -1), r-.002)) for x, y, r, k in ((-.17, 0, .16, 'depth'), (.17, .09, .09, 'depth'), (.17, -.12, .09, 'heel'))]
@piece
def valves(p, b):        # a manifold: pipes and hand wheels
    for i in range(5): x = -.4+i*.2; b.tube('trim' if i % 2 else 'paint', [(x, 0, -.08), (x, .5, -.08), (x+.03, .62, -.08), (x+.03, 1.5, -.08)], .026, 10); b.lathe('brass', [(0, 0), (.045, 0), (.045, .04), (.02, .06), (.02, .11), (0, .11)], (x, .4+(i % 2)*.22, -.09), (0, 0, -1), 16); c = (x, .4+(i % 2)*.22, -.205); b.torus('red' if i in (1, 4) else 'steel', c, .06, .008, 'z', 20, 6); [b.cyl('steel', c, (c[0]+math.cos(a)*.06, c[1]+math.sin(a)*.06, c[2]), .005, seg=6) for a in (0, PI/2, PI, 3*PI/2)]; b.torus('steel', (x, .2, -.08), .03, .009, 'y', 14, 6)
    b.tube('paint', [(-.5, .1, -.06), (.55, .1, -.06)], .034, 12)
def scope(p, b, r, box, attack):
    """The tube is its own part, z = 0 on its middle, and goes up and down; the man's eye is 1.56 m off the deck when it is up."""
    s = p.part('scope', (0, 0, 0)); s.cyl('mirror', (0, 1.75, 0), (0, 3.75, 0), r, seg=24); s.cyl('mirror', (0, 1.0, 0), (0, 1.36, 0), r, seg=24); s.lathe('trim', [(0, 1.34), (r+.03, 1.34), (box, 1.38), (box, 1.72), (r+.03, 1.78), (0, 1.78)], seg=24)
    s.box('trim', (0, 1.42, -box), (.17, .3, .12), .016); s.lathe('black', [(0, 0), (.036, 0), (.036, .05), (.045, .06), (.047, .085), (.03, .09), (.026, .07), (0, .07)], (-.0 if attack else -.033, 1.56, -box-.055), (0, 0, -1), 20)
    if not attack: s.lathe('black', [(0, 0), (.036, 0), (.036, .05), (.045, .06), (.047, .085), (.03, .09), (.026, .07), (0, .07)], (.05, 1.56, -box-.055), (0, 0, -1), 20)
    s.lathe('rubber', [(.05, 0), (.065, .0), (.07, .02), (.06, .03)], (0, 1.68, -box-.06), (0, 0, -1), 16)
    for x in (-1, 1): s.lathe('steel', [(0, 0), (.035, 0), (.03, .05), (.017, .07), (0, .07)], (x*(box-.01), 1.46, -.02), (x, 0, 0), 16); s.cyl('steel', (x*(box+.05), 1.46, -.02), (x*(box+.13), 1.45, -.06), .014); s.cyl('rubber', (x*(box+.12), 1.45, -.055), (x*(box+.27), 1.435, -.12), .022, .02)
    s.torus('brass', (0, 1.35, 0), box-.02, .012, 'y', 28, 6); p.dial('bearing', (0, 1.62, -box-.062) if attack else (.0, 1.49, -box-.062), (0, 0, -1), .035, 'scope')
    b.lathe('trim', [(r+.004, 0), (r+.12, 0), (r+.12, .03), (r+.05, .05), (r+.05, .1), (r+.004, .1)]); b.bolts('steel', (0, .03, 0), r+.09, 8, .01, .01)
    for x in (-1, 1): s.cyl('steel', (x*(r+.05), 1.78, .02), (x*(r+.05), 3.75, .02), .011, seg=8)       # the hoisting wires
@piece
def scope_attack(p, b): scope(p, b, .085, .125, True)
@piece
def scope_search(p, b): scope(p, b, .095, .15, False)
@piece
def gland(p, b): b.lathe('steel', [(.1, 0), (.19, 0), (.19, -.03), (.15, -.04), (.14, -.1), (.1, -.1)][::-1], seg=24); b.bolts('steel', (0, -.045, 0), .165, 8, .011, -.012)   # where it goes up through her
@piece
def mast_attack(p, b):   # outside: the head and tube of the attack scope, top of the glass at 0
    s = p.part('body'); s.lathe('trim', [(.085, -4), (.085, -1.5), (.07, -1.42), (.05, -1.2), (.026, -.7), (.024, -.14), (.03, -.12), (.03, -.02), (.022, 0), (0, .004)], seg=18); s.box('glass', (0, -.095, .024), (.032, .055, .014), .004)
@piece
def mast_search(p, b):
    s = p.part('body'); s.lathe('trim', [(.1, -4), (.1, -1.3), (.09, -1.2), (.075, -.9), (.06, -.4), (.06, -.26), (.075, -.24), (.075, -.05), (.06, -.01), (0, .004)], seg=20); s.box('glass', (0, -.2, .062), (.075, .12, .024), .008); s.cyl('steel', (-.05, .0, 0), (-.05, .05, 0), .008)
