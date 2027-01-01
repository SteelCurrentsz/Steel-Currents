"""The Shinano's lines. She was the third of the Yamato's class, and her hull is the Musashi's as this game
draws it (musashi_lines.py: worked out from published figures and photographs), brought to the figures
published of the Shinano herself -- 36.3 m broad on the water, 10.31 m of draught, 266 m over all with the
gun platform that stands out over her stern -- her weather deck level along her hangar in place of the
battleship's dip abreast her turrets, and cut down a deck's height from the after wall of her hangar aft,
as the photograph of her on her trials (11 November 1944) and Shizuo Fukui's side view of her show.

Metres: a frame is a metre, frame 0 at the head of her stem; heights are over her keel, 10.31 m under her
waterline."""
import types
import musashi_lines as m
from hullform import Broken, FT
from kitship import table

T0, F0, BRK, K = 10.31, 133.0, 233, 36.3/36.9
M = lambda rows: [(a, b/FT) for a, b in rows]
DECK = [(0, 20.4), (6, 19.95), (14, 19.45), (24, 18.95), (36, 18.5), (48, 18.25), (60, 18.15), (263, 18.15)]       # level along her hangar: 7.84 m over the water
MAIN = [(0, 16.0), (30, 15.7), (60, 15.55), (263, 15.55)]
KEEL, FR, STATIONS, STERN = m.KEEL, m.FR, m.STATIONS, m.STERN
form = types.FunctionType(m.section.__code__, {**m.__dict__, 'DECK': DECK, 'MAIN': MAIN})     # her sister's section, on this deck
section = lambda f: [(h, b*K) for h, b in form(f)]
S_ = lambda rows: [(h/FT, f) for h, f in rows]
L = Broken({f: section(f) for f in FR}, keel=M(KEEL), deck=M(DECK), main=M(MAIN), brk=BRK, camber=.008,
           stem=S_([(1.1, 5.6), (1.6, 4.95), (2.3, 4.4), (3.3, 4.15), (4.3, 4.35), (5.3, 5.0), (6.3, 5.85), (7.4, 6.6), (8.6, 7.05), (9.8, 7.22), (10.4, 7.2), (11.6, 6.85), (13, 6.1), (14.6, 4.95), (16.2, 3.6), (17.8, 2.15), (19.2, .9), (20.4, 0)]),
           stern=S_([(10.35, 258.6), (10.7, 259.6), (11.4, 260.7), (12.4, 261.7), (13.6, 262.5), (15.25, 263), (18.75, 263)]),
           plan=[(0, 0), (.05, .13), (.15, .23), (.35, .35), (.7, .49), (1.2, .62), (2.0, .77), (3.0, .88), (4.4, .96), (6.0, 1.0), (8.0, 1.05)],
           space=1.0, f0=F0, base=-T0, k0=(1.1/FT, 10.35/FT), bar=.2)


if __name__ == '__main__':
    import numpy as np
    A = []; zs = np.arange(-127, 129, 1.0)
    for z in zs:
        k = L.k(min(max(L.f(z), 5.6), 258.6))*FT-T0; ys = np.linspace(-T0, 0, 40); A.append(2*np.trapezoid([L.half(z, y) if y >= k else 0 for y in ys], ys))
    v = sum(A); print('tonnes', round(v*1.025), 'Cm %.3f' % (max(A)/36.3/T0)); print(L.zb, [(z, round(L.upper_y(z), 2), round(L.half(z, L.upper_y(z)), 2), round(L.half(z, 5.2), 2), round(L.half(z, 3), 2), round(L.half(z, .4), 2)) for z in (128, 118, 108, 100, 92, 80, 66, 50, 20, -20, -60, -80, -99, -110, -120, -127)])
