"""The Cesare Borgia's lines. She was never built; they are laid out over the owner's pictures of her (2 Jan 2027): the head of
her side, her stem, her keel's rise and her waterline were read through cameras worked out for each picture. Sections between, and under
water where no picture shows them, are faired by eye. Her deck's edge, her section amidships, her belt and her forefoot were then set right off the owner's pictures of her hull from above, abeam, ahead and astern.

Metres: a frame is a metre, frame 0 at the head of her stem; heights are over her keel."""
from hullform import Broken, FT, spline
from kitship import table

T0, F0, BRK = 6.9, 107.5, 103.2
M = lambda rows: [(a, b/FT) for a, b in rows]
KEEL = [(4.5, 1.25), (5.1, .6), (6.2, .25), (8.6, .06), (12, 0), (180, 0), (187.1, .02), (188, .2), (190.5, 1.15), (193.5, 2.2), (194.8, 2.5), (197, 2.62), (201, 2.9), (205, 3.7), (208.5, 5.0), (211.4, 6.2), (213.9, 6.85)]
DECK = [(0, 14.75), (3.5, 14.55), (10, 14.33), (18.5, 14.13), (36, 13.93), (54.5, 13.85), (76, 13.93), (103.2, 13.95), (215, 13.95)]
MAIN = [(0, 11.7), (103.2, 11.62), (116.5, 11.65), (130, 11.74), (168, 11.8), (200, 12.05), (215, 12.18)]
WL = table([(3.3, 0), (5, 0.25), (8.5, 0.85), (17.5, 1.84), (28.5, 3.21), (41.5, 5.08), (56.5, 7.31), (71.5, 9.08), (87, 10.27), (98, 10.78), (116, 11.0), (143.5, 10.75), (155, 10.11), (163.5, 9.32), (172, 8.63), (180.5, 7.81), (187.5, 6.99), (194, 5.89), (200.5, 4.53), (206, 3.29), (210.5, 1.85), (214, 0.35)])
SIDE = table([(0, 0.1), (2, 0.75), (6, 1.9), (11.01, 2.99), (15.03, 3.59), (19.05, 4.15), (24.07, 4.77), (29.1, 5.38), (35.13, 6.16), (41.16, 6.91), (47.18, 7.57), (53.21, 8.17), (59.24, 8.71), (65.27, 9.18), (71.3, 9.54), (77.33, 9.88), (83.36, 10.17), (89.39, 10.43), (96.42, 10.67), (103.46, 10.8), (111.5, 10.85), (124.56, 10.85), (132.6, 10.83), (136.62, 10.75), (140.64, 10.62), (144.66, 10.48), (148.68, 10.35), (152.7, 10.15), (156.72, 9.91), (160.74, 9.59), (164.76, 9.27), (168.78, 8.96), (172.79, 8.59), (176.81, 8.24), (180.83, 7.92), (184.85, 7.63), (188.87, 7.27), (192.89, 6.82), (196.91, 6.29), (200.93, 5.65), (204.95, 4.84), (208.4, 3.73), (210.5, 2.73), (212.4, 1.68), (213.6, 0.88), (214.6, 0.28), (215, 0.1)])
TOP = table([(0, 0.14), (0.25, 1.0), (0.8, 1.7), (1.7, 2.3), (3, 2.8), (4.6, 3.1), (6.5, 3.45), (8.5, 3.95), (12.52, 4.45), (16.43, 4.98), (20.55, 5.42), (24.57, 5.83), (28.49, 6.23), (32.51, 6.6), (36.53, 7.0), (40.45, 7.34), (44.47, 7.68), (48.49, 7.99), (52.51, 8.28), (56.43, 8.56), (60.45, 8.82), (64.27, 9.08), (68.29, 9.32), (72.31, 9.53), (76.33, 9.76), (80.35, 9.96), (85.37, 10.16), (90.39, 10.38), (96.42, 10.62), (102.96, 10.8), (111.5, 10.86), (124.56, 10.86), (132.6, 10.84), (136.62, 10.76), (140.64, 10.63), (144.66, 10.49), (148.68, 10.36), (152.7, 10.16), (156.72, 9.92), (160.74, 9.6), (164.76, 9.28), (168.78, 8.97), (172.79, 8.6), (176.81, 8.25), (180.83, 7.93), (184.85, 7.64), (188.87, 7.28), (192.89, 6.83), (196.91, 6.3), (200.93, 5.66), (208.4, 3.75), (210.5, 2.75), (212.4, 1.7), (213.6, 0.9), (214.6, 0.3), (215, 0.1)])
BULGE = table([(0, 0), (215, 0)])
SOFT = table([(0, 0), (16, .05), (32, .18), (48, .42), (62, .66), (78, .88), (92, 1), (118, 1), (134, .86), (150, .58), (166, .3), (182, .1), (198, .02), (215, 0)])
VEE = table([(0, .68), (22, .66), (45, .6), (75, .5), (130, .52), (155, .62), (178, .68), (198, .6), (215, .5)])
BULB = table([(0, 0), (4, .5), (5.5, 1.1), (8, 1.2), (12, 1.3), (18, 1.0), (26, .4), (34, 0), (215, 0)])                # a slight swelling at her forefoot, seen from ahead
FR = [.25, .8, 1.7, 3.0, 4.6, 6.2, 7.4, 9.4, 11.5, 15, 20, 26, 34, 43, 53, 64, 76, 89, 103.2, 112, 126, 137, 148, 159, 169, 178, 186, 193, 199, 204, 208.5]
STEM = table([(1.25, 4.5), (2.65, 4.15), (4.9, 3.75), (7.05, 3.1), (8.95, 2.45), (10.85, 1.7), (12.85, .8), (14.2, .15), (14.75, 0)])
def section(f):
    """A frame: (height, half breadth) in feet. Under water her middle is a round-bilged, V-bottomed section, as the pictures from ahead and astern have it."""
    if f < 7.2:                                                     # her nose: each level runs in to her stem from the first whole section, straight below, rounder and rounder toward her deck
        d, k = table(DECK)(f), table(KEEL)(f) if f > 4.5 else 1.25; A = section(7.4); A = table([(h*FT, b*FT) for h, b in A]); d1 = table(DECK)(7.4); out = []
        for u in [i/24 for i in range(25)]:
            h = k+(d-k)*u; a = STEM(h); x = max(0, (f-a)/(7.4-a)); v = max(0, (h-T0)/(d-T0)); t = TOP(f)/TOP(7.4); e = A(min(d1, k+(d1-k)*u)); r = x**(1-.3*v); g = max(0, (v-.45)/.55)**2.2; out.append((h/FT, max(.05, e*(r+(t-r)*g if x > 0 else 0))/FT))
        return out
    k, d, md = table(KEEL)(f), table(DECK)(f), table(MAIN)(f); w, mm, e = WL(f), SOFT(f), VEE(f); out = []
    for u in (0, .02, .05, .1, .17, .25, .34, .44, .55, .66, .77, .88, 1.0):
        h = k+(T0-k)*u; b = w*((1-mm)*u**e+mm*(1-(1-u)**3.6)**.385) if f > 7.2 else 0.0
        q = BULB(f)*max(0, 1-((h-1.6)/1.7)**2)**.5; out.append((h, max(.13, (b**2.4+q**2.4)**(1/2.4))))
    s, t = SIDE(f), TOP(f)
    for v in (.12, .27, .45, .65, .84, 1.0): r = min(1, max(0, (70-f)/60)); out.append((T0+(md-T0)*v, w+(s-w)*(v**(1+.9*r) if r else 1-(1-v)**1.4)))
    for v in (.25, .5, .75, 1.0): out.append((md+(d-md)*v, s+(t-s)*(v*(1-.12*(1-v)))))
    return [(h/FT, b/FT) for h, b in out]


lerp = lambda a, b, t: a+(b-a)*t
class Nose(Broken):
    "a hull whose sections begin right behind her stem: a level takes only those it has reached"
    def line(s, t):
        t = round(t, 4)
        if t not in s.cache: a = s.ends(t)[0][0]; fr = [f for f in s.fr if f > a+.18]; s.cache[t] = spline([a]+fr, [s.bar*(.6+.4*t)]+[s.sec[f](t) for f in fr])
        return s.cache[t]


S_ = lambda rows: [(h/FT, f) for h, f in rows]
L = Nose({f: section(f) for f in FR}, keel=M(KEEL), deck=M(DECK), main=M(MAIN), brk=BRK, camber=.012,
           stem=S_([(1.25, 4.5), (2.65, 4.15), (4.9, 3.75), (7.05, 3.1), (8.95, 2.45), (10.85, 1.7), (12.85, .8), (14.2, .15), (14.75, 0)]),
           stern=S_([(6.85, 213.9), (7.2, 214.7), (8.0, 215.0), (10.0, 215.05), (12.2, 214.95), (14.0, 214.9)]),
           plan=[(0, 0), (.1, .04), (.3, .085), (1.3, .245), (2.5, .46), (4.4, .74), (6.4, 1.0), (8, 1.06)],
           space=1.0, f0=F0, base=-T0, k0=(1.25/FT, 6.85/FT), bar=.2)
STATIONS = [.0, .08, .25, .5, .8, 1.2, 1.7, 2.3, 3.0, 3.8, 4.6, 5.8, 7.2, 8.8, 10.6, 12.6, 15, 17.8, 21, 24.6, 28.5, 33, 38, 43, 48, 54, 60, 66, 72, 78, 84, 90, 96, 99.8, 103.2, 108, 114, 121, 127, 133, 139, 145, 151, 157, 162.5, 168, 173, 177.5, 181.5, 185, 187, 188.2, 190.5, 193.5, 195, 198, 201, 203.6, 206, 208.2, 210, 211.4]
STERN = [3.3, 2.9, 2.5, 2.1, 1.72, 1.4, 1.12, .86, .64, .46, .31, .2, .11, .05, 0]


if __name__ == '__main__':
    import numpy as np
    A = []; zs = np.arange(-106, 101, 1.0)
    for z in zs:
        k = L.k(min(max(L.f(z), 4.5), 213.8))*FT-T0; ys = np.linspace(-T0, 0, 40); A.append(2*np.trapezoid([L.half(z, y) if y >= k else 0 for y in ys], ys))
    v = sum(A); print('tonnes', round(v*1.025), 'Cm %.3f' % (max(A)/22/T0), 'Cb %.3f' % (v/209/22/T0))
    print(L.zb, [(z, round(L.sheer_at(z), 2), round(L.edge(z), 2), round(L.half(z, 0), 2)) for z in (106, 95, 80, 60, 50, 40, 30, 10, 5, 3, -8, -45, -57, -70, -86, -100)])
