"""The Arkhangelsk's lines: HMS Royal Sovereign's. Her profile, her stem and her stern, her decks' outlines and where
her guns and her masts stand are taken off the plan of her published at forty feet to the inch in Warships
To-day (1936); no body plan of her is to be had here, so her sections are filled out for the game between that,
her published figures (620 ft 7 in over all, 102 ft 3 in over her bulges, some 31,500 tonnes on 29 ft 6 in) and what
a photograph of her from the air in the war shows of her bulges and her side.

A frame is a foot, frame 0 the foremost point of her stem under water; heights are feet over her keel. Her side is
plated flush to frame 236; abaft that her shell stops at her upper deck and her battery stands inboard of it."""
from hullform import Broken, FT
from kitship import table

T0F, F0, BRK = 29.53, 310.6, 236
T0 = T0F*FT
KEEL = [(12.0, .6), (14.5, .12), (18, 0), (546, 0), (550, 3.2), (556, 6.6), (565, 9.2), (575, 10.9), (583, 13.8), (587, 17.8), (593, 19.1), (601, 20.3), (608, 22.4), (614, 25.4), (617.4, 28.6)]
DECK = [(0, 52.9), (60, 52.3), (150, 51.75), (240, 51.9), (621.2, 51.9)]
MAIN = [(0, 44.6), (150, 43.9), (236, 43.7), (440, 43.6), (510, 44.6), (565, 45.7), (621.2, 46.6)]
WL = table([(5.4, 0), (10, 1.0), (18, 3.4), (28, 6.6), (42, 11), (60, 16.1), (80, 21.2), (100, 26.0), (120, 30.6), (140, 35.2), (160, 39.7), (180, 43.7), (200, 46.9), (225, 49.7), (250, 50.9), (280, 51.1), (360, 51.1), (400, 50.6), (430, 49.0), (460, 46.0), (485, 42.4), (505, 38.6), (525, 34.0), (545, 28.5), (562, 23.0), (578, 17.4), (592, 12.0), (604, 7.0), (612, 3.2), (617.6, .3), (621.2, 0)])
PLAIN = table([(0, 99), (100, 99), (112, 28.8), (124, 30.6), (147, 33.4), (170, 35.8), (196, 38.4), (225, 40.8), (251, 42.7), (280, 43.8), (360, 44.0), (438, 42.4), (480, 39.2), (510, 35.4), (528, 32.4), (545, 28.5), (556, 99), (622, 99)])
SIDE = table([(0, .3), (9.7, 2.6), (20, 5.8), (33, 9.7), (47, 13.6), (68, 18.0), (91, 22.4), (124, 27.6), (147, 31.0), (170, 34.0), (196, 37.0), (225, 39.6), (251, 42.4), (280, 43.8), (333, 44.2), (360, 44.2), (400, 43.8), (438, 42.9), (480, 40.7), (513, 38.7), (544, 35.4), (562, 32.4), (578, 28.9), (590, 25.2), (601, 19.8), (611, 12.6), (621.2, 4.0)])
FORE = table([(0, .5), (9, .6), (11, 2.2), (15, 4.2), (22, 7.2), (36, 12.2), (60, 20.2), (76, 23.8), (108, 29.7), (148, 33.6), (181, 35.8), (225, 37.0), (245, 37.6), (621.2, 37.6)])
SOFT = table([(0, 0), (40, .05), (80, .2), (120, .45), (160, .72), (200, .9), (240, .99), (270, 1), (380, 1), (420, .93), (460, .74), (500, .48), (540, .24), (580, .06), (621.2, 0)])
VEE = table([(0, .6), (60, .62), (140, .56), (240, .45), (400, .45), (470, .55), (530, .66), (580, .62), (621.2, .55)])
FR = [14.5, 19, 26, 35, 47, 61, 78, 98, 120, 144, 170, 198, 228, 250, 280, 320, 360, 398, 432, 464, 494, 520, 542, 560, 575, 588, 598, 606, 612]


def section(f):
    k, d, md = table(KEEL)(f), table(DECK)(f), table(MAIN)(f); w, m, e = WL(f), SOFT(f), VEE(f); p = min(w, PLAIN(f)); g = w-p; s = SIDE(f); out = []; r = max(0, 1-f/150)
    for u in (0, .015, .04, .08, .14, .22, .32, .43, .55, .68, .82, 1.0):
        out.append((k+(T0F-k)*u, max(.45, p*((1-m)*u**e+m*(1-(1-u)**9)**.4)+g*max(0, 1-((max(0, .62-u))/.6)**2)**.8)))
    for v in (.1, .2, .3, .42, .56, .72, .87, 1.0): b = 1 if v <= .2 else .5+.5*__import__('math').cos(min(1, (v-.2)/.3)*3.14159); out.append((T0F+(md-T0F)*v, p+(s-p)*v**(1+.7*r)+g*b))
    t = FORE(f) if f <= BRK+10 else s
    for v in (.3, .6, 1.0): out.append((md+(d-md)*v, s+(t-s)*v))
    return out


L = Broken({f: section(f) for f in FR}, keel=KEEL, deck=DECK, main=MAIN, brk=BRK, camber=.014,
           stem=[(.6, 12.0), (1.8, 8.2), (6, 2.9), (11.8, .3), (16.6, 0), (22.6, 1.9), (29.5, 5.4), (36.1, 7.5), (44.3, 8.8), (52.9, 9.0)],
           stern=[(28.6, 617.4), (30.0, 618.6), (32.5, 620.1), (35.5, 621.0), (39, 621.2), (46.6, 619.8), (51.9, 619.5)],
           plan=[(0, 0), (.3, .22), (1.0, .42), (2.4, .66), (4.6, .9), (7.6, 1.12), (12, 1.4)],
           space=FT, f0=F0, base=-T0, k0=(.6, 28.6), bar=.55)
STATIONS = [.0, .8, 2, 3.4, 5, 7, 9.4, 12, 15, 18.6, 23, 28, 34, 41, 49, 58, 68, 79, 91, 104, 118, 133, 149, 166, 184, 203, 221, 236, 252, 270, 290, 312, 335, 358, 380, 400, 420, 438, 455, 471, 486, 500, 513, 525, 536, 545, 550, 556, 563, 570, 577, 583, 587, 592, 598, 604, 609]
STERN = [10.5, 8.8, 7.2, 5.8, 4.6, 3.5, 2.6, 1.85, 1.25, .8, .45, .22, .08, .02, 0]


if __name__ == '__main__':
    import numpy as np
    A = []; zs = np.arange(-92, 93, 1.0)
    for z in zs:
        k = L.k(min(max(L.f(z), 12), 617.4))*FT-T0; ys = np.linspace(-T0, 0, 40); A.append(2*np.trapezoid([L.half(z, y) if y >= k else 0 for y in ys], ys))
    v = sum(A); print('tonnes', round(v*1.025), 'Cm %.3f' % (max(A)/31.2/T0), 'beam %.2f' % (2*max(L.half(z, y) for z in range(-30, 20, 4) for y in np.linspace(-8, 4, 40))))
    print(L.zb, [(z, round(L.sheer_at(z), 2), round(L.edge(z), 2), round(L.half(z, 0), 2)) for z in (90, 80, 60, 50, 35, 24, 22, 0, -20, -40, -55, -75, -88, -93)])
