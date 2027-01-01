"""The Soryu's lines: kuma_lines.py's cruiser form, which is what she was built on, filled out for the game to her own size and
breadths -- 227.5 m over all, 21.3 m in the beam, 7.62 m of draught -- with the sheer photographs of her on her trials show:
a long forecastle falling to an upper deck level under her hangars, stepped down a deck at her after hangar's end, four
screws under a long flat run aft. Metres: a frame is a metre, frame 0 at the head of her stem; heights are over her keel."""
import kuma_lines as KL

T0, F0, LOA, BRK = 7.62, 113.75, 227.5, 199.0
L, STATIONS, STERN = KL.lines(LOA, 21.3, T0, BRK, 1.0,
    [(0, 16.5), (7, 16.0), (16, 15.5), (30, 14.95), (52, 14.55), (70, 14.5), (227.5, 14.5)], [(0, 12.4), (199, 12.4), (212, 12.45), (227.5, 12.75)], f0=F0, rows=dict(
    wl=[(4.9, 0), (8, .5), (14, 1.75), (22, 3.4), (30, 5.0), (44, 7.5), (58, 9.2), (74, 10.3), (92, 10.65), (142, 10.65), (158, 10.3), (174, 9.5), (188, 8.4), (200, 6.95), (209, 5.4), (216, 3.7), (221.5, 1.9), (224.8, .5)],
    fore=[(0, .16), (1.2, 1.1), (3.5, 2.2), (7, 3.35), (12, 4.6), (18, 5.8), (26, 7.2), (36, 8.6), (48, 9.7), (62, 10.4), (78, 10.75), (150, 10.75), (175, 10.6), (199, 10.1), (227.5, 8)],
    side=[(150, 10.7), (175, 10.3), (190, 9.7), (199, 9.1), (207, 8.2), (214, 7.0), (220, 5.4), (224.2, 3.7), (226.4, 2.1), (227.5, .7)],
    keel=[(9.7, 1.9), (10.9, .98), (12.9, .4), (16.1, .06), (20, 0), (176, 0), (188, .55), (198, 1.75), (206, 3.2), (213, 4.55), (219, 5.85), (222.5, 6.51)]))
