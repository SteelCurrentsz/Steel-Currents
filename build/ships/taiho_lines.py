"""The Taiho's lines: kuma_lines.py's form drawn out for the game to her own size -- 260.6 m over all, 27.7 m in the beam, 9.59 m of
draught -- with what set her apart from every Japanese carrier before her: her side plated right up to her flight deck and her bow
shut in under it, flaring out from a fine foot with a bulb to the full breadth of the deck's fore end, and her sides falling a little
in above the water amidships. Her upper deck here is her flight deck's underside. Metres: a frame is a metre, frame 0 where her stem
meets her flight deck; heights are over her keel."""
import kuma_lines as KL

T0, F0, LOA, BRK = 9.59, 130.3, 260.6, 233.4
UP = 22.04
L, STATIONS, STERN = KL.lines(LOA, 27.7, T0, BRK, 1.0, [(0, UP), (BRK, UP), (LOA, UP)], [(0, 16.6), (40, 15.7), (90, 15.4), (200, 15.4), (222, 16.1), (232, 16.5), (LOA, 16.85)], f0=F0, rows=dict(
    stem=[(1.9, 5.5), (3.4, 5.0), (5.4, 5.3), (7.6, 5.9), (9.59, 6.1), (12, 5.5), (14.6, 4.35), (17, 3.0), (19.4, 1.5), (21, .55), (22.04, 0)],
    soft=[(0, .55), (14, .5), (26, .2), (40, .1), (54, .34), (70, .66), (84, .88), (100, .96), (152, .96), (168, .82), (184, .4), (200, .12), (214, 0), (261, 0)],
    vee=[(0, .16), (14, .17), (24, .25), (36, .4), (52, .5), (80, .55), (170, .6), (190, .82), (206, .98), (222, 1.05), (238, .8), (261, .6)],
    wl=[(6.1, 0), (10, .95), (15, 1.95), (21, 3.1), (31, 4.85), (46, 7.2), (61, 9.3), (81, 11.65), (101, 13.05), (118, 13.7), (130, 13.85), (152, 13.85), (168, 13.6), (184, 13.0), (200, 12.1), (220, 10.4), (235, 8.4), (246, 6.1), (253, 3.8), (257.6, 1.6)],
    fore=[(0, .3), (1.2, 2.4), (3, 4.3), (6, 6.2), (10, 7.7), (15, 8.75), (22, 9.7), (32, 10.75), (46, 11.75), (61, 12.4), (81, 12.85), (101, 13.0), (184, 12.95), (206, 12.6), (222, 11.7), (233.4, 10.6), (260.6, 8)],
    side=[(170, 13.9), (200, 13.3), (214, 12.7), (228, 11.6), (238, 10.4), (246, 8.9), (253, 6.6), (257.4, 4.2), (259.6, 2.3), (260.6, .8)],
    keel=[(5.5, 1.9), (5.9, 1.1), (6.8, .5), (8.6, .1), (11, 0), (221, 0), (226, .7), (231, 2.9), (236, 4.7), (246, 6.9), (254.6, 8.4)]))
