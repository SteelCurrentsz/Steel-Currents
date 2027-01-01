"""Lines of the Regia Marina's Soldati class: 106.7 m by 10.15 m, a raised forecastle to
her funnel, a round stern. Her profile and her deck's edge are read off the owner's
reference pictures; her body is drawn through her beam, her draught and her real
displacement. Heights in metres over her waterline here, a frame a metre."""
from hullform import Broken, FT, table

F0 = 55.0
# z: half-breadth at her upper deck, at her waterline, how full she is below it (1 a V, 3 nearly square)
B = {50: (1.68, .36, 1.02), 46: (2.84, 1.1, 1.1), 42: (3.55, 1.84, 1.22), 36: (4.42, 2.84, 1.42), 30: (4.8, 3.64, 1.65), 22: (5.0, 4.5, 2.05), 12: (5.06, 4.97, 2.3), 0: (5.08, 5.06, 2.45),
     -12: (5.08, 5.05, 2.4), -22: (5.03, 4.98, 2.25), -30: (4.97, 4.85, 2.1), -38: (4.87, 4.6, 1.9), -44: (4.78, 4.32, 1.75), -49: (4.62, 3.95, 1.65)}
KEEL = [(4.93, -3.6), (74, -3.6), (82, -3.52), (88, -3.3), (93, -2.98), (99, -2.42), (104, -1.82), (107.1, -1.28)]
UP = [(1.65, 4.93), (4.2, 4.83), (8, 4.73), (13, 4.6), (18, 4.5), (25, 4.43), (33, 4.4), (41, 4.4), (70, 4.4), (90, 4.45), (104, 4.6), (108.3, 4.7)]
MAIN = [(1.65, 2.9), (55, 2.9), (85, 2.88), (101, 3.0), (108.3, 3.2)]
k, d = table(KEEL), table(UP)


def section(z):
    D, W, p = B[z]; f = F0-z; K, U = k(f), d(f); n = []
    for u in (0, .015, .04, .08, .14, .22, .32, .44, .58, .74, .9, 1): n.append((K*(1-u), max(.07, W*(1-(1-u)**p)**(1/p)*(.97+.03*u))))
    e = 1.0+.75*min(1, max(0, (D-W)/1.4))
    for v in (.15, .3, .45, .6, .75, .9, 1): n.append((U*v, W+(D-W)*v**e))
    return [(y/FT, b/FT) for y, b in n]


ft = lambda q: [(a, b/FT) for a, b in q]
L = Broken({F0-z: section(z) for z in B}, keel=ft(KEEL), deck=ft(UP),
           stem=[(-3.6/FT, 4.93), (-2.13/FT, 4.55), (-.52/FT, 4.06), (1.58/FT, 3.3), (3.34/FT, 2.5), (4.93/FT, 1.65)],
           stern=[(-1.3/FT, 107.15), (-.85/FT, 107.7), (-.4/FT, 107.98), (.5/FT, 108.24), (2/FT, 108.32), (4.7/FT, 108.32)],
           plan=[(0, 0)]+[(t, (1-(1-t/4.32)**3.6)**(1/3.6)) for t in (.01, .04, .1, .2, .4, .7, 1.1, 1.7, 2.5, 3.4)]+[(4.32, 1)],
           space=1.0, f0=F0, base=0.0, k0=(-3.55/FT, -1.3/FT), bar=.2, main=ft(MAIN), brk=40.5, camber=.03)
STATIONS = [1.65, 1.9, 2.3, 2.8, 3.4, 4.1, 5, 6, 7.2, 8.6, 10.2, 12, 14, 16.2, 18.6, 21, 23.5, 26, 28.5, 31, 33.5, 36, 38.4, 40.5, 43, 46, 49, 52, 55, 58.5, 62, 65.5, 69, 72.5, 76, 79, 82, 85, 88, 90.5, 93, 95.5, 98, 100.5, 102.6, 104]
STERN = [3.6, 2.9, 2.3, 1.75, 1.3, .95, .66, .44, .28, .16, .08, .03, .008, 0]
