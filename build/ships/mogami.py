"""Steel Currents: Naval Battles. The cruiser Mogami, first of her class, as the game arms her: the ten 20.3 cm guns
in five twin turrets she was given in 1939, on the barbettes of the triples she was built with, four twin 10 cm on
the shelves abreast her funnel, ten twin 40 mm and twenty-eight single 25 mm, four quadruple banks of 61 cm tubes
and two catapults, with the wireless sets of 1943 at her mastheads.

She is the Suzuya's elder sister, and what they shared is read out of suzuya.py here with her own numbers put in
(where that came from is written there). Her own are off the photographs of her: on trial in 1935, from ahead for the
front of her bridge, and three taken aboard her in 1943, over her forward turrets, down on to her deck abreast her
funnel, and over the deck for her aeroplanes. What no photograph shows, and the light guns' places, are the game's.
Metres: x to port, z ahead of her middle, y over her waterline. Her catapults' girders and her searchlights are the
game's own (seaplaneFits.js, lampSeats.js)."""
import os, types

_q = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'suzuya.py'); _t = open(_q).read()
def _m(a, b, n=1):
    global _t; assert _t.count(a) == n, (_t.count(a), a); _t = _t.replace(a, b)
_m("TT = [(55.6, U(0, 55.6)+.25), (43.1, 8.45), (-48.9, 8.6), (-58.7, U(0, -58.7)+.25)]", "TT = [(67.2, U(0, 67.2)+.25), (50.6, U(0, 50.6)+.25), (41.4, 8.55), (-48.9, 8.6), (-58.7, U(0, -58.7)+.25)]")
_m("('t155m' if i in (1, 2) else 't155p', f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi)", "('t203em' if i in (2, 3) else 't203e', f'Turret_{i+1}', 0, v, z, 0 if i < 3 else pi)")
_m("r = 2.96 if i in (0, 3) else 3.0", "r = 2.86 if i in (0, 1, 4) else 2.95"); _m('"        if i in (0, 3): F.lathe"', '"        if i in (0, 1, 4): F.lathe"')
_m("'h127t', f'High_{s}{i+1}'", "'t100s', f'High_{s}{i+1}'"); _m("(('aa25t', 'Triple25', A3), ('aa25d', 'Twin25', A2), ('aa25s', 'Single25', A1))", "(('m40t5', 'Twin40', [A3[0], A2[1], A2[2], A2[3], A3[1]]), ('aa25s', 'Single25', A1+[A2[0]]))")
_m("(6.0, None, 67.4, 1.1)", "(6.5, None, 59.4, 1.3)"); _m("crease_by={'t155m': 34, 't155p': 34, 'h127t': 34}", "crease_by={'t203e': 34, 't203em': 34, 't100s': 34, 'm40t5': 34}")
_i = _t.index("SHEET = {"); _j = _t.index("FIT = dict("); _t = _t[:_i]+"""SHEET = {'main': ['t203e', 't203em'], 'sec': ['t100s'], 'aa': [
    ('m40t5', '40 mm Type 5 twin', 40, .5, 3800, 'm40', (-.17, 1.4), ['Her ten twin 40 mm: two ahead of her bridge, two on the platforms by her after uptake, two abreast her', 'mainmast, two at the after end of the house there and two on her quarterdeck.']),
    ('aa25s', '25 mm Type 96 single', 25, .24, 3000, 'aa25s', (-.175, 1.396), ['And her twenty-eight singles, two on the platform before her bridge and the rest along her decks.'])]}
"""+_t[_j:].replace('seed=83', 'seed=89')
# her deck gear, clear of five turrets as they train
_m("(70.6, 4.4, .3, .86), (66.4, 4.7, .32, .95), (62.6, 6.4, .3, .9), (57.0, 7.5, .34, 1.0), (55.4, 7.7, .3, .9), (45.6, 5.0, .32, .95), (43.0, 4.4, .3, .9), (39.6, 6.8, .3, .9)", "(76.0, 3.2, .3, .86), (74.4, 4.4, .32, .95), (59.6, 4.6, .3, .9), (58.4, 5.8, .34, 1.0), (57.4, 7.3, .3, .9), (44.4, 6.6, .32, .95), (43.0, 7.6, .3, .9), (39.6, 6.8, .3, .9)")
_m("(94.6, 85.6, 74.6, 58.4, 46.0)", "(94.6, 85.6, 75.4, 59.6, 44.6)"); _m("(92.4, 82.6, 67.6, 48.4, 39.0)", "(92.4, 82.6, 76.8, 57.0, 39.0)")
_m("(6.9, 49.4, .85, 1.2), (6.0, 43.4, .85, 1.2), (4.9, 39.6, .85, 1.2)", "(6.4, 57.0, .85, 1.2), (6.2, 42.6, .85, 1.2), (4.9, 39.6, .85, 1.2)"); _m("((5.7, 60.2, 1.5), (5.6, 41.4, 1.3), (7.0, 51.6, 1.3))", "((5.2, 60.6, 1.5), (5.4, 40.6, 1.3), (7.9, 45.8, 1.3))")
_m("valve(F, sg*6.6, U(6.6, 56.6)+.6, 56.6, 0, .12, .1, .6)", "valve(F, sg*4.0, U(4.0, 58.4)+.6, 58.4, 0, .12, .1, .6)"); _m("hosereel(F, sg*6.6, U(6.6, 47.0), 46.8, sg*pi/2, .4, .62)", "hosereel(F, sg*7.0, U(7.0, 44.2), 44.0, sg*pi/2, .4, .62)"); _m("us.paravane(F, sg*7.1, U(7.1, 53.6)+.44, 52.6, 0)", "us.paravane(F, sg*7.5, U(7.5, 53.6)+.44, 53.4, 0)")
# the light guns' tubs, a size larger
_m("f = ring_of(s*x, z, 1.42, *((.2, pi-.2) if s > 0 else (pi+.2, 2*pi-.2)), 22)", "f = ring_of(s*x, z, 1.72, *((.2, pi-.2) if s > 0 else (pi+.2, 2*pi-.2)), 24)"); _m("ready_box(A, s*(x-1.3), SD, z-.6", "ready_box(A, s*(x-1.75), SD, z-.6"); _m("f = ring_of(s*x, z, 1.25, *((-.9, pi-.9) if s > 0 else (pi+.9, 2*pi+.9)), 22)", "f = ring_of(s*x, z, 1.5, *((-.7, pi-.9) if s > 0 else (pi+.9, 2*pi+.7)), 24)")
_m("(2.2, HT, -21.2, 2.5)", "(2.15, HT, -20.6, 2.5)"); _m("(6.6, SD, -9.9, 1.7)", "(6.2, SD, -9.6, 1.7)"); _m("A.lathe([(.74, 0), (.74, .05), (.66, .07)], s*A2[3][0], HT-.01, A2[3][2], 'y', 28, 'grey')", "A.lathe([(1.14, 0), (1.14, .05), (1.06, .07)], s*A2[3][0], HT-.01, A2[3][2], 'y', 32, 'grey')")
# the house her after control position stands in, and the sight abaft it, moved up to give the after pair room
_m("z = -20.6; pan(A, 0, z, 10.9 if False else 11.2, HT, 1.2, .55); sight95(A, 0, 11.2, z, pi)", "rf15(A, 0, y1, -14.95 if False else -17.2, pi/2, 1.4) if False else None")
MOD_ = types.ModuleType('suzuya_for_mogami'); MOD_.__file__ = _q; exec(compile(_t, _q, 'exec'), MOD_.__dict__)
globals().update({k: v for k, v in MOD_.__dict__.items() if not k.startswith('__')})
SHEET, SEATS, LAMPS = MOD_.SHEET, MOD_.SEATS, MOD_.LAMPS


def wireless(out):
    """Her sets of 1943: the air search one's mattress on the front of her director, the surface search one's horns either side of her foremast."""
    A = P('Wireless'); out.append(A); y, z = B5+2.6, DZ-.5
    jn.radar21(A, 0, y, z, 3.1, 1.6); A.tube([(0, B5+2.2, z-.75), (0, y+.35, z-.75)], .09, 12, 'grey'); A.lathe([(.3, 0), (.3, .06), (.14, .16)], 0, B5+2.3, z-.75, 'y', 18, 'grey'); A.rod((-1.0, y+.3, z-.75), (1.0, y+.3, z-.75), .045, 8, 'grey')
    jn.horns22(A, 0, 21.44, 19.95 if False else 17.9)


MOD_.PARTS.insert(MOD_.PARTS.index(MOD_.foremast)+1, wireless); PARTS = MOD_.PARTS; build = MOD_.build
