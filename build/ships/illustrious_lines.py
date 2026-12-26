"""HMS Illustrious's lines, off the Admiralty's own drawings of her and the Victorious (Director of Naval Construction,
November 1936, an eighth of an inch to the foot; National Maritime Museum, Greenwich): the twelve half-sections of the sheet
of sections, and her stem, her counter, her skeg, her rudder and her screws off the profile. Everything here is in feet:
frames are feet aft of the tip of her stem at her hangar deck, heights are over the underside of her keel. `L` is her hull to
her hangar deck, the strength deck her sides are plated up to from end to end; `side_` is how far out her side stands at a
height over it, up to her flight deck, for the galleries' plating (her sponsons are illustrious.py's)."""
from kitship import table, lerp
from hullform import Form, fair

FT = .3048; TIP = 3.3; f = lambda a: a+TIP; DR = 28.0                                     # a: feet aft of her forward perpendicular
HD, LG, UG, FD = 44.2, 51.6, 59.1, 66.7                                                     # hangar deck, lower and upper galleries, flight deck
KEEL = [(0, 0), (f(604), 0), (f(612), 1.2), (f(622), 5.4), (f(632), 10.2), (f(644), 14.4), (f(656), 16.9), (f(668), 17.8), (f(690), 17.8), (f(701.4), 17.8), (f(704), 18.6), (f(710), 24)]
DECK = [(0, HD), (f(718.5), HD)]
S_ = {-.1: [], 12: [(0, .8), (6, 1.1), (12.6, 1.35), (20.5, 1.8), (28.5, 2.45), (36.6, 3.7), (41, 4.9), (HD, 6.1)],
      30: [(0, .9), (4.4, 1.55), (12.6, 2.75), (20.7, 3.95), (28.6, 5.35), (36.7, 8.0), (41.5, 11.0), (HD, 13.3)],
      60: [(0, 1.0), (4.4, 2.5), (12.6, 4.9), (20.8, 7.2), (28.7, 9.8), (36.9, 14.4), (42, 20.0), (HD, 23.0)],
      132: [(0, 1.4), (1.6, 3.6), (3.6, 5.9), (7.4, 9.5), (12.6, 13.9), (20.5, 19.2), (28.4, 24.0), (36.6, 30.2), (HD, 37.4)],
      208: [(0, 1.6), (1.2, 5.0), (2.8, 10.5), (5.4, 19.5), (8.7, 26.8), (12.5, 31.5), (20.5, 35.9), (28.4, 39.2), (36.4, 42.1), (HD, 44.4)],
      276: [(0, 2.0), (1.0, 14), (2.8, 32.7), (4.5, 39.2), (7, 42.6), (12, 44.7), (18.7, 45.9), (28.5, 46.8), (HD, 47.2)],
      308: [(0, 6), (.35, 20), (1.1, 35), (1.9, 40.6), (2.9, 43.6), (4.3, 45.4), (6.7, 46.7), (12.5, 47.6), (19, 47.9), (28, 47.9), (HD, 47.9)],
      368: [(0, 8), (.35, 22), (1.1, 36), (2, 41.6), (3.6, 44.4), (5.7, 45.9), (10, 47.2), (19, 47.9), (28, 47.9), (HD, 47.9)],
      436: [(0, 5), (1.2, 23.4), (3.0, 37.2), (5.5, 43.6), (10, 46.1), (19, 47.3), (28, 47.5), (HD, 47.6)],
      476: [(0, 1.8), (1.2, 10.3), (3.2, 22.7), (5.6, 33.0), (8.6, 38.6), (12.8, 41.9), (20.9, 44.4), (29, 45.6), (36.9, 46.6), (HD, 47.3)],
      528: [(0, 1.4), (1.2, 3.4), (4.0, 9.6), (7.7, 18.2), (11.4, 26.0), (16, 32.6), (21.8, 37.2), (29.2, 40.9), (36.8, 44), (HD, 46.4)],
      600: [(0, 1.1), (.8, 1.5), (4.9, 3.6), (9.8, 8.2), (14.8, 14.4), (20.8, 22.6), (28.4, 29.8), (36.6, 35.2), (HD, 39.9)],
      644: [(14.4, 2.8), (16, 4.4), (18.4, 8.2), (21, 13.1), (28.9, 21.2), (36.8, 27.2), (HD, 32.4)],
      673: [(17.8, .8), (19.7, 3.4), (23.8, 8.4), (29, 13.8), (36.9, 20.5), (HD, 25.9)],
      700: [(17.8, .3), (20.4, 1.9), (24, 4.8), (29, 8.7), (36.6, 14.2), (HD, 19.0)]}
del S_[-.1]
END = dict(stem=[(0, f(5.2)), (5, f(4.1)), (13, f(2.2)), (28.4, f(-.4)), (36.3, f(-1.8)), (HD, 0)], stern=[(17.8, f(701.4)), (20.4, f(706.4)), (28.4, f(710.8)), (36.3, f(714.9)), (HD, f(718.5))])
smooth = fair({f(n): q for n, q in S_.items()}, KEEL, DECK, along=12, up=.05, n=40)
PLAN = [(0, 0), (.03, .1), (.3, .3), (1.2, .55), (3.2, .77), (7, .92), (12, .985), (18.5, 1.0)]
L = Form(smooth, keel=KEEL, deck=DECK, plan=PLAN, space=FT, f0=f(351.4), base=-DR*FT, k0=(0, 24), bar=.5, **END)
STATIONS = [0, .8, 2, 4, 7, 11, 16, 22, 29, 37, 46, 56, 68, 82, 98, 114, 130, *range(148, 600, 18), 603, 610, 618, 626, 636, 646, 656, 666, 676, 686, 695, 703.3]
STERN = [15.5, 12, 9, 6.6, 4.6, 3.1, 2.0, 1.2, .65, .3, .1, 0]
if __name__ == '__main__':
    v = wp = m = 0; dr = DR*FT
    for i in range(500):
        z = -114+226*(i+.5)/500; a = 0
        for j in range(80): y = -dr+dr*(j+.5)/80; a += (L.half(z, y) if y > L.y(L.foot(L.f(z))) else 0)*dr/80*2
        v += a*226/500; m += a*z*226/500; wp += 2*L.half(z, 0)*226/500
    print('volume', round(v), 'tonnes', round(v*1.025), 'centre', round(m/v, 2), 'waterplane', round(wp), 'edge', [(z, round(L.edge(z), 2)) for z in (107, 100, 90, 70, 40, 0, -40, -80, -100, -110)])
