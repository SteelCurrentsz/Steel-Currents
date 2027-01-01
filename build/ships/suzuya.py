"""Steel Currents: Naval Battles. The cruiser Suzuya as she was in the last summers before the war, when she still
carried her triple 15.5 cm guns: twelve of them here in four turrets, as the game arms her, four twin 12.7 cm on
their shelves, four quadruple banks of 61 cm tubes behind the openings in her side, two catapults; and the light
guns the war gave her, eight twin, four triple and twenty-six single 25 mm.

Where things stand along her, and how high, is taken off the photograph of her on her trials of November 1935 and
the one of her at anchor in 1939, both square off her side; her plan off the photograph of her from the air on
her trials; the front of her bridge off the photograph of her sister Mogami on trial in 1935; what stands abreast
her funnel off one taken down on to the Mogami's deck in 1943, her turrets' roofs off one of the Kumano's in 1939.
What no photograph shows is the game's. What she shares with the Tone, whose hull and side were drawn after hers,
is read out of tone.py here with her own numbers put in. Metres: x to port, z ahead of her middle, y over her
waterline. Her catapults' girders and her searchlights are the game's own (seaplaneFits.js, lampSeats.js)."""
import os, types

_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tone.py'); _s = open(_p).read()
def _r(a, b, n=1):
    global _s; assert _s.count(a) == n, (_s.count(a), a); _s = _s.replace(a, b)
def _cut(a, b):
    """Leaves out what stands from a up to b."""
    global _s; i = _s.index(a); j = _s.index(b, i); _s = _s[:i]+_s[j:]
_r('import tone_lines\n', 'import suzuya_lines\n'); _r("'from tone_lines import L, STATIONS, STERN, F0, T0\\nZC = 18.0'", "'from suzuya_lines import L, STATIONS, STERN, F0, T0\\nZC = 26.0'")
_r('SD, HT = 7.05, 10.0', 'SD, HT = 7.0, 9.2'); _r('ZA, ZF = -56.0, 19.5', 'ZA, ZF = -39.4, 37.4')
_r("TT = [(66.2, .25), (58.6, None), (51.6, .25), (35.0, .25)]; TT = [(z, U(0, z)+d if d else 9.05) for z, d in TT]", "TT = [(55.6, U(0, 55.6)+.25), (43.1, 8.45), (-48.9, 8.6), (-58.7, U(0, -58.7)+.25)]")
_r('SX, SZ, SR = 7.95, (1.4, -11.9), 3.5', 'SX, SZ, SR = 8.05, (8.8, -4.9), 3.4'); _r('CX, CZ, CY = 8.55, -38.6, 8.0', 'CX, CZ, CY = 8.6, -26.6, 8.0'); _r('TB = [(-50.7, -42.9), (-28.9, -21.6)]', 'TB = [(-38.2, -30.8), (-17.1, -9.7)]')
_r("+[(BT[0], BT[1], OY0+.25, OY1)]", ""); _r("BT[0]-.6 < z < TB[1][1]+.6", "TB[1][0]-.6 < z < TB[1][1]+.6")
_r("(-54.2, -52.4, -41.2, -37.2, -18.0, -7.4, -5.0, 6.6, 9.2, 11.8, 14.4, 17.0)", "(-28.6, -22.4, -19.8, 1.0, 2.6, 13.6, 16.0, 18.4, 20.8, 23.2, 25.6, 28.0, 30.4, 32.8, 35.2)"); _r("for z in (-40.0, 12.9):", "for z in (-20.8, 14.8):"); _r("for i in range(19):\n            z = ZA+1.6", "for i in range(20):\n            z = ZA+1.6")
_r("((ZA+.3, -45.0), (-32.0, -15.6), (-8.2, -2.2), (5.1, ZF-.2))", "((ZA+.3, -33.8), (-22.6, -9.0), (-.9, 4.8), (12.8, 13.4), (21.4, ZF-.2))")
_r("[(s*3.3, -51.6), (s*3.3, -20.6)]", "[(s*3.3, -38.9), (s*3.3, -8.9)]"); _r("for z in (-51.6, -42.2, -35.9, -29.5, -20.6):", "for z in (-38.9, -29.9, -18.0, -8.9):"); _r("if zc > -30 else", "if zc > 99 else")
_cut("    # the ramp down which", "\n\ndef tubes(out):")
_r("for i in (-1, 0, 1):\n                    t = i*d;", "for i in (-1.5, -.5, .5, 1.5):\n                    t = i*d;"); _r("r = .36; d = .76", "r = .36; d = .74"); _r("(q*1.05, .46, -3.2), (q*1.05, .46, 3.2)", "(q*1.36, .46, -3.2), (q*1.36, .46, 3.2)"); _r("[(-1.3, h-.12), (-1.24, .42), (1.24, .42), (1.3, h-.12)]", "[(-1.66, h-.12), (-1.6, .42), (1.6, .42), (1.66, h-.12)]")
_r("q*1.42", "q*1.86", 5); _r("(q*1.3, .42, -.2)", "(q*1.6, .42, -.2)"); _r("Her four triple banks, stowed fore and aft behind their openings: the table each turns on, three tubes", "Her four quadruple banks, stowed fore and aft behind their openings: the table each turns on, its tubes"); _r("x = s*6.35; v = U(6.35, z)", "x = s*6.3; v = U(6.3, z)"); _cut("        # the spares on their rails inboard", "\n\n# ---- her forecastle")
_r("(70.6, 4.4, .3, .86), (64.6, 6.6, .32, .95), (56.4, 6.9, .3, .9), (54.4, 7.7, .34, 1.0), (45.2, 5.4, .32, .95), (43.0, 4.2, .3, .9), (39.2, 6.8, .3, .9), (31.0, 6.4, .32, .95), (27.4, 5.7, .3, .9)", "(70.6, 4.4, .3, .86), (66.4, 4.7, .32, .95), (62.6, 6.4, .3, .9), (57.0, 7.5, .34, 1.0), (55.4, 7.7, .3, .9), (45.6, 5.0, .32, .95), (43.0, 4.4, .3, .9), (39.6, 6.8, .3, .9)")
_r("cowl(F, sg*3.6, U(3.6, 45.6), 45.0, 0, .3, 1.5); ", "cowl(F, sg*3.8, U(3.8, 39.6), 39.4, 0, .3, 1.5); "); _r("cowl(F, sg*4.4, U(4.4, 26.8), 26.6, 0, .3, 1.5); ", ""); _r("hosereel(F, sg*5.3, U(5.3, 47.0), 46.8, sg*pi/2, .4, .62)", "hosereel(F, sg*6.6, U(6.6, 47.0), 46.8, sg*pi/2, .4, .62)"); _r("; hosereel(F, sg*6.7, U(6.7, 24.2), 24.0, sg*pi/2, .4, .62)", "")
_r("(6.4, 49.4, .85, 1.2), (4.6, 43.0, .85, 1.2), (7.1, 33.4, .85, 1.2), (6.7, 21.6, .85, 1.2)", "(6.9, 49.4, .85, 1.2), (6.0, 43.4, .85, 1.2), (4.9, 39.6, .85, 1.2)"); _r("((4.7, 59.4, 1.5), (5.6, 41.4, 1.3), (5.7, 30.2, 1.3))", "((5.7, 60.2, 1.5), (5.6, 41.4, 1.3), (7.0, 51.6, 1.3))"); _r("valve(F, sg*4.4, U(4.4, 57.0)+.6, 57.0, 0, .12, .1, .6)", "valve(F, sg*6.6, U(6.6, 56.6)+.6, 56.6, 0, .12, .1, .6)")
_r("(94.6, 85.6, 74.6, 55.0, 39.6, 24.6)", "(94.6, 85.6, 74.6, 58.4, 46.0)"); _r("(92.4, 82.6, 66.4, 48.4, 36.4, 22.4)", "(92.4, 82.6, 67.6, 48.4, 39.0)"); _r("us.paravane(F, sg*6.4, U(6.4, 53.6)+.44, 52.4, 0)", "us.paravane(F, sg*7.1, U(7.1, 53.6)+.44, 52.6, 0)")
_r("r = 2.86 if i != 1 else 2.95", "r = 2.96 if i in (0, 3) else 3.0"); _r("        if i != 1: F.lathe", "        if i in (0, 3): F.lathe")
_r("[F.beam((e, U(e, -63.8)+.05, -63.8), (e, U(e, -86)+.05, -85.6), .09, .1, 'dark') for e in (-1.02, -.34, .34, 1.02)]", "None"); _r("for z in (-67.4, -76.6): v = U(0, z); F.lathe", "for z in (): v = U(0, z); F.lathe"); _r("K_.lines(F, fr(ZA-.3), fr(-95.6)", "K_.lines(F, fr(ZA-.4), fr(-95.2)"); _r("(-95.6, -97.2, -98.6)]+[(1.4, -99.7), (.5, -100.3)]", "(-95.2, -96.8, -98.2)]+[(1.4, -99.1), (.5, -99.7)]"); _r("z = -100.1; v = U(0, z)", "z = -99.5; v = U(0, z)"); _r("sg*.5, U(0, -98.2), -98.2", "sg*.5, U(0, -97.6), -97.6")
_r("((-58.8, 4.4, .32, .95), (-66.2, 6.0, .32, .95), (-68.6, 3.6, .3, .9), (-74.8, 3.4, .3, .9), (-75.2, 5.2, .28, .85)", "((-42.0, 5.4, .32, .95), (-46.6, 6.2, .32, .95), (-52.4, 6.6, .3, .9), (-66.4, 5.6, .32, .95), (-68.8, 3.4, .3, .9), (-73.0, 1.4, .3, .9), (-78.6, 4.9, .28, .85)")
_r("cowl(F, sg*3.4, U(3.4, -65.4), -65.6, pi, .28, 1.4)", "cowl(F, sg*2.6, U(2.6, -70.6), -70.8, pi, .28, 1.4)"); _r("hosereel(F, sg*5.6, U(5.6, -67.2), -67.2, sg*pi/2, .4, .62)", "hosereel(F, sg*5.0, U(5.0, -70.4), -70.4, sg*pi/2, .4, .62)"); _r("(4.3, -57.6, .85, 1.2), (3.2, -72.6, .85, 1.2)", "(7.0, -44.4, .85, 1.2), (6.7, -60.6, .85, 1.2), (4.4, -67.6, .85, 1.2)")
_r("((5.7, -62.6, 1), (4.95, -71.0, 1), (4.1, -79.4, 1))", "((3.7, -75.6, 1),)"); _r("for z in (-57.8, -69.0, -82.0, -92.6):", "for z in (-42.6, -57.0, -69.0, -82.0, -92.2):"); _r("for z in (-60.0, -76.0, -85.2, -94.0):", "for z in (-45.0, -62.6, -76.0, -85.2, -93.6):"); _r("for z, w, l in ((-90.8, .9, 1.3), (-87.2, .8, 1.1)):", "for z, w, l in ((-90.8, .9, 1.3), (-87.2, .8, 1.1), (-78.0, .9, 1.3), (-68.4, .9, 1.3), (-83.0, .8, 1.1)):")
_i = _s.index('# ---- her bridge ----'); _j = _s.index('def big(p, x, y, z, r, yaw=0.0):'); _k = _s.index('\ndef compass_bridge(out):'); _s = _s[:_i]+_s[_j:_k]; _s = _s.replace("for sg, s in ((1, 'P'), (-1, 'S')):", "for sg, s in ():")
TEXT = _s                                                                                # (yodo.py reads it on)
T_ = types.ModuleType('tone_for_suzuya'); T_.__file__ = _p; exec(compile(_s, _p, 'exec'), T_.__dict__)
globals().update({k: v for k, v in T_.__dict__.items() if not k.startswith('__')})

B1, B2, B3, B4, B5 = 9.7, 12.5, 15.4, 18.4, 20.7                                        # the decks of her bridge: over its foot, the lookouts', the compass bridge, its roof, the top of the rangefinder's drum
PF_, PA, LP, LQ, HD = 12.0, 10.2, 12.9, 12.0, 12.6                                        # the platform before her bridge; the light guns' by her after uptake; her lamps', fore and after; her high-angle rangefinders'
KINDS = jn.KINDS
SEATS = [('t155m' if i in (1, 2) else 't155p', f'Turret_{i+1}', 0, v, z, 0 if i < 2 else pi) for i, (z, v) in enumerate(TT)]
A3 = [(6.3, SD, 35.3, .7), (3.7, None, -75.6, 2.0)]
A2 = [(1.75, PF_, 32.35, .3), (4.35, PA, 1.95, 1.57), (4.5, HT, -10.9, 1.7), (2.2, HT, -21.2, 2.5)]
A1 = [(3.5, None, 84.2, .5), (4.7, None, 76.4, .8), (6.0, None, 67.4, 1.1), (7.5, None, 48.0, 1.3), (8.5, SD, 24.0, 1.5), (8.75, SD, 2.6, 1.57), (8.75, SD, 1.0, 1.57), (8.6, SD, -12.6, 1.57), (8.6, SD, -16.6, 1.57), (7.9, SD, -34.6, 1.7), (7.6, None, -44.0, 1.7), (4.6, None, -71.4, 1.9), (2.9, None, -86.8, 2.6)]
A2[2] = (6.6, SD, -9.9, 1.7)
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, z in enumerate(SZ): SEATS.append(('h127t', f'High_{s}{i+1}', sg*SX, SD+.03, z, sg*pi/2))
    for k, n, S_ in (('aa25t', 'Triple25', A3), ('aa25d', 'Twin25', A2), ('aa25s', 'Single25', A1)):
        for i, (x, v, z, a) in enumerate(S_): SEATS.append((k, f'{n}_{s}{i+1}', sg*x, (U(x, z) if v is None else v)+.03, z, sg*a))
SHEET = {'main': ['t155m', 't155p'], 'sec': ['h127t'], 'aa': [
    ('aa25d', '25 mm Type 96 twin', 25, .24, 3000, 'aa25d', (-.17, 1.4), ['Her eight twin 25 mm: two before her bridge, two on the platforms by her after uptake, two abreast her', 'mainmast and two at the after end of the house there.']),
    ('aa25t', '25 mm Type 96 triple', 25, .24, 3000, 'aa', (-.175, 1.396), ['Her four triples, two ahead of her bridge and two on her quarterdeck.']),
    ('aa25s', '25 mm Type 96 single', 25, .24, 2500, 'aa25s', (-.175, 1.396), ['And her twenty-six singles along her decks.'])]}
FIT = dict(seed=83, dense=1.3, bridges=('Bridge', 'Compass_Bridge', 'Tower_Top', 'Bridge_Wings', 'After_Director'))
VIEWS = {'bow': ((-66, 26, 150), (0, 7, 30), 32), 'quarter': ((66, 27, -152), (0, 6, -24), 32), 'port': ((265, 14, 0), (0, 10, 0), 44), 'stbd': ((-265, 14, 0), (0, 10, 0), 44), 'top': ((0, 276, 0), (0, 0, .01), 43),
         'at39': ((150, 10, 10), (0, 12, 10), 34), 'bridge': ((-24, 19, 62), (0, 13.5, 24), 40), 'front': ((-7, 12, 66), (0, 13.5, 26), 36), 'trial': ((38, 8, 70), (0, 13, 22), 34), 'bridgeaft': ((24, 26, 2), (0, 14, 20), 44), 'guns': ((-5, 19, 35), (0, 5, 60), 56), 'fcsl': ((20, 17, 106), (0, 6, 70), 42),
         'funnel': ((-30, 17, 16), (0, 11, 6), 48), 'funnelaft': ((26, 24, -18), (0, 12, 4), 44), 'waist': ((-30, 20, -32), (0, 8, -8), 48), 'air': ((-46, 60, 10), (0, 8, 8), 44), 'acdeck': ((-32, 21, -58), (0, 7, -26), 46), 'mast': ((24, 24, -36), (0, 15, -12), 44), 'stern': ((-20, 14, -122), (0, 3, -78), 42), 'under': ((-36, -13, -118), (0, -3.8, -78), 34),
         'sponson': ((-26, 6, 20), (-8, 7, 3), 40), 'opening': ((-24, 7, -36), (-8, 5.8, -28), 40), 'afterg': ((-22, 16, -78), (0, 7, -52), 44)}
LAMPS = []; T_.LAMPS = LAMPS


def build():
    out = []; H = P('Hull'); L.shell(H, STATIONS, STERN, rows=34, camber=CAM, across=12, paint=lambda z: 'lino' if -93.5 < z < 78.4 else 'grey'); H.crease = 40; out.append(H); LAMPS.clear()
    for f in PARTS: f(out)
    return out, stand(out, SEATS, KINDS, crease_by={'t155m': 34, 't155p': 34, 'h127t': 34})


# ---- her bridge ---------------------------------------------------------------------------------------------------------------------------
OA = [(3.5, 19.6), (4.4, 20.4), (4.4, 28.6), (3.9, 30.6), (2.8, 31.9), (1.4, 32.4)]                      # the house at its foot, on her shelter deck
OB = [(2.9, 21.6), (3.35, 22.2), (3.35, 27.6), (2.75, 29.6), (1.9, 30.5), (.9, 30.7)]                    # the tower, two storeys, its front a narrow curve of plate
PB = [(3.5, 19.6), (4.9, 20.2), (5.2, 21.4), (5.2, 25.4), (4.3, 27.2), (3.3, 27.9)]                      # the lookouts' galleries on either side of it
PG = [(2.6, 29.9), (3.3, 30.7), (3.3, 32.7), (2.5, 33.8), (1.1, 34.3)]                                   # the platform run out before it
OE = [(3.1, 23.4), (3.6, 23.9), (3.6, 27.9), (3.0, 29.8), (1.9, 30.7), (.8, 30.9)]                       # her compass bridge
PE = [(2.4, 19.8), (3.7, 20.0), (4.4, 20.9), (4.4, 23.0), (3.6, 24.4)]                                   # its open wings
RF = [(2.2, 21.0), (3.6, 21.4), (4.1, 22.3), (4.1, 27.9), (3.4, 30.2), (2.2, 31.2), (.9, 31.5)]          # its roof: a flat plate out over all, a rail round it


def bridge(out):
    B = P('Bridge'); out.append(B); rng = random.Random(9); y0 = SD
    tier(B, OA, y0-.05, B1-.05, rng, sc=((8.6, 1.75),), busy={(1, 8.6): (0, 2, 4)}, dr={1: (.06, .5, .92), 2: (.5,)}, bands=(.5,)); deck_plate(B, lip(mirror(OA)), B1, .1, 'lino'); B.tube([(x*1.004, y0+.05, 26+(z-26)*1.004) for x, z in mirror(OA)], .045, 5, 'grey', closed=True)
    lines_on(B, whole([(4.3, 25.6), (4.3, 28.55), (3.8, 30.5), (2.72, 31.8), (1.35, 32.3)]), B1, h=.95, every=1.3)
    with B.at(T(0, y0+.1, 32.4)): B.door(0, 0, 0, 'z+', .7, 1.6); [B.port(q*.95, 1.75, 0, 'z+', .15) for q in (-1, 1)]
    tier(B, OB, B1-.02, B2-.05, rng, sc=((11.25, 1.6),), busy={(1, 11.25): (1, 3)}, dr={1: (.3, .85)}, bands=(.33, .66), gear=(1, 2)); deck_plate(B, lip(mirror(OB)), B2-.03, .06, 'lino')
    tier(B, OB, B2-.02, B3-.05, rng, sc=((14.1, 1.5),), busy={(1, 14.1): (0,)}, dr={1: (.12, .75)}, bands=(.33, .66), gear=(1, 2))
    # the front of the tower: the ribs down its plating
    for x in (-.6, 0, .6): B.beam((x, B1+.1, 30.72), (x, B3-1.0, 30.72), .07, .03, 'grey')
    # the platform before it, stood out on a slanting strut either side; the light guns there and the sight between them
    o = mirror(PG); deck_plate(B, o, PF_, .1, 'lino'); f = whole(PG); shield(B, f, PF_-.1, PF_+.95, every=1.1); plated(B, f, PF_-.05, PF_+.89, 1.3); B.loft([[(x*.985, PF_-.11, 31.6+(z-31.6)*.985) for x, z in o], [(x*.8, PF_-.8, 31.2+(z-31.2)*.7) for x, z in o]], 'grey', caps=False)
    deck_plate(B, mirror([(2.7, 28.6), (3.0, 30.4)]), PF_-.02, .08, 'grey')
    for s in (1, -1):
        B.beam((s*1.6, B1+.02, 31.6), (s*2.2, PF_-.3, 33.2), .16, .22, 'grey'); B.beam((s*2.6, B1+.02, 30.4), (s*2.9, PF_-.12, 31.4), .12, .16, 'grey'); B.beam((s*1.6, B1+.1, 31.7), (s*2.7, PF_-.6, 31.6), .06, .08, 'grey')
        x, v, z, _ = A2[0]; B.lathe([(.74, 0), (.74, .05), (.66, .07)], s*x, v-.01, z, 'y', 28, 'grey'); ready_box(B, s*2.95, PF_, 31.4, .7, .55, .42, s*pi/2)
        for x_, z_ in ((4.42, 21.2), (4.42, 24.6), (4.42, 27.4)): B.tube([(s*(x_+.04), y0, z_), (s*(x_+.04), B1-.2, z_)], .055, 7, 'grey')
        raft(B, s*4.44, y0+.35, 25.9, s*pi/2, 2.1, 1.5); hosecoil(B, s*4.43, y0+1.5, 23.0, s*pi/2); B.rungs(s*4.42, y0+.3, B1, 20.9, 'x+' if s > 0 else 'x-', .42, .34, .11)
        with B.at(T(s*4.41, 8.3, 22.2) @ RY(s*pi/2)): B.box(1.2, 1.5, .07, 0, 0, 0, .02, 'grey'); [B.cube(1.0, .05, .05, 0, -.62+.15*k, .05, 'dark') for k in range(9)]
        # the galleries, screened; her flag lockers under them, the lookouts' glasses on them
        q = side(PB, s); c = q+[(s*3.2, 27.7), (s*2.9, 21.6), (s*2.9, 19.6)]; deck_plate(B, c if s > 0 else c[::-1], B2, .1, 'lino'); shield(B, q[1:], B2-.1, B2+1.05, every=1.1); plated(B, q[1:], B2-.05, B2+.99, 1.3); lines_on(B, side([(2.95, 19.65), (4.8, 20.14)], s), B2, h=1.0, every=1.0)
        [bracket(B, (s*3.33, z), (s*x, z), B2-.1, 1.4, .06) for x, z in ((5.1, 22.0), (5.1, 23.7), (5.1, 25.3))]
        for x, z, a in ((4.8, 21.8, 1.8), (4.85, 23.4, 1.57), (4.6, 25.4, 1.3), (3.9, 26.9, .8)): glasses(B, s*x, B2, z, s*a)
        voicepipes(B, s*3.6, B2, 24.0, s*pi/2, 3, 1.1); lamp60(B, s*4.3, B2, 20.9, s*2.0)
        for i in range(2): z = 23.6+1.35*i; B.box(.42, 1.0, 1.25, s*3.59, B1+.55, z, .03, 'grey'); [B.cube(.02, .17, .16, s*3.81, B1+.25+.21*j, z-.45+.18*k, 'dark') for j in range(4) for k in range(6)]
        for k in range(3): B.tube([(s*3.38, B1+.05, 26.6+.13*k), (s*3.38, B2-.2, 26.6+.13*k)], .032, 6, 'grey'); B.tube([(s*3.38, B2+.05, 25.4+.13*k), (s*3.38, B3-1.0, 25.4+.13*k)], .032, 6, 'grey')
        ladderway(B, s*3.95, 18.3, B1-2.65 if False else SD, 20.7, B1, .55) if False else None
    # the knees under her compass bridge, its floor drawn in to the tower
    B.loft([[(x*.985, B3-.12, 26+(z-26)*.985) for x, z in mirror(OE)], [(x*.9, B3-1.0, 26+(z-26)*.94) for x, z in mirror(OE)]], 'grey', caps=False)


def bridge_wings(out):
    """What stands either side of the tower: the round towers of her light guns' and high-angle guns' sights, the small shut houses for their crews, the great cowls that feed her fore boiler rooms, and
    abaft it the pair of tall towers with her high-angle rangefinders."""
    B = P('Bridge_Wings'); out.append(B)
    def drum(x, z, R, y0, y1, bowl=1.1, screen=1.0, rungs=True):
        B.lathe([(0, y0), (R*.35, y0+.04), (R*.7, y0+bowl*.3), (R*.93, y0+bowl*.72), (R, y0+bowl), (R, y1-.14), (R+.05, y1-.1), (R+.05, y1), (0, y1)], x, 0, z, 'y', 42, 'grey'); [B.ring(R+.014, .024, x, v, z, 'y', 42, 5, 'grey') for v in (y0+bowl+.04, (y0+bowl+y1)/2)]; [B.beam((x+(R+.003)*math.sin(a), y0+bowl, z+(R+.003)*math.cos(a)), (x+(R+.003)*math.sin(a), y1-.12, z+(R+.003)*math.cos(a)), .1, .015, 'grey') for a in [2*pi*k/8 for k in range(8)]]
        f = ring_of(x, z, R-.01, 0, 2*pi, 28)[:-1]; shield(B, f, y1-.06, y1+screen, closed=True, every=1.0)
    for s in (1, -1):
        drum(s*4.7, 29.3, .98, 9.9, 12.7); sight95(B, s*4.7, 12.7, 29.3, s*.7); [B.beam((s*3.0, 10.9, 29.0+e), (s*4.3, 10.7, 29.2+e*.8), .1, .34, 'grey') for e in (-.45, .45)]
        drum(s*4.55, 27.0, .9, 9.75, 11.85); rf15(B, s*4.55, 11.85, 27.0, s*1.0, 1.6)
        big(B, s*5.9, SD, 28.6, .66, s*.2)
        # the shut house of her gunnery officers' stand, windows round it, on a table over her shelter deck
        x, z = s*6.1, 23.2; o = [(x+a*1.35, z+b*1.7) for a, b in ((-1, -1), (-.5, -1), (.55, -1), (1, -.6), (1, .6), (.55, 1), (-.5, 1), (-1, 1))]; o = o if s > 0 else [(2*x-a, b) for a, b in o]; c = o if s > 0 else o[::-1]; deck_plate(B, [(x+(a-x)*1.18, z+(b-z)*1.18) for a, b in c], B1-.3, .12, 'grey'); B.prism(c, B1-.3, B1+1.5, 'grey', top=False, bottom=False); deck_plate(B, [(x+(a-x)*1.06, z+(b-z)*1.05) for a, b in c], B1+1.6, .12, 'grey')
        for a, d, w in ((s*pi/2, 1.36, .62), (0, 1.71, .55), (pi, 1.71, .55)): [(B.push(T(x, B1+.95, z) @ RY(a)), B.box(w, .46, .06, e, 0, d, .02, 'grey'), B.cube(w-.14, .32, .02, e, 0, d+.035, 'glass'), B.cube(w+.06, .04, .16, e, .27, d+.04, 'grey'), B.pop()) for e in ((-.42, .42) if a else (0,))]
        with B.at(T(x, B1-.26, z-1.7) @ RY(pi)): B.door(s*.55, 0, .0, 'z+', .56, 1.4)
        for e in (-1.4, 1.4): B.tube([(x+s*1.1, SD, z+e), (x+s*1.1, B1-.4, z+e)], .1, 10, 'grey'); B.tube([(x-s*1.0, SD, z+e), (x-s*1.0, B1-.4, z+e)], .1, 10, 'grey'); B.rod((x+s*1.1, SD+.2, z+e), (x-s*1.0, B1-.5, z+e), .04, 6, 'grey')
        B.rod((x+s*1.1, SD+.2, z-1.4), (x+s*1.1, B1-.5, z+1.4), .04, 6, 'grey'); B.rod((x+s*1.1, SD+.2, z+1.4), (x+s*1.1, B1-.5, z-1.4), .04, 6, 'grey'); B.lathe([(.3, 0), (.3, .3), (.2, .4), (0, .42)], x, B1+1.6, z, 'y', 18, 'grey')
        # the high-angle rangefinder's tower
        x, z, R = s*6.15, 15.2, 1.25; B.lathe([(1.0, SD-.02), (1.0, SD+.08), (.8, SD+.18), (.8, 10.3), (.9, 10.5), (R, 11.0), (R, HD-.14), (R+.05, HD-.1), (R+.05, HD), (0, HD)], x, 0, z, 'y', 42, 'grey'); [B.ring(.815, .024, x, v, z, 'y', 34, 5, 'grey') for v in (8.2, 9.4)]; [B.ring(R+.014, .024, x, v, z, 'y', 42, 5, 'grey') for v in (11.05, 11.8)]
        f = ring_of(x, z, R-.01, 0, 2*pi, 28)[:-1]; shield(B, f, HD-.06, HD+.95, closed=True, every=1.0); arm_rf(B, x, HD+1.35, z, 4.6, .2, s*.35); B.lathe([(.5, 0), (.5, .08), (.3, .16), (.24, 1.05), (0, 1.05)], x, HD, z, 'y', 20, 'grey')
        with B.at(T(x, SD+.14, z) @ RY(s*pi/2)): B.door(0, 0, .79, 'z+', .56, 1.5)
        with B.at(T(x, 0, z) @ RY(pi)): B.rungs(0, SD+.3, 10.3, .82, 'z+', .38, .34, .1); B.rungs(0, 11.1, HD, R, 'z+', .38, .34, .1)
        for a in (s*.9, s*2.3):
            with B.at(T(x, 0, z) @ RY(a)): B.port(0, 11.9, R, 'z+', .14)


def compass_bridge(out):
    """Her compass bridge: a breast of plate bent round its front, the windows over it right under the roof, the wings open abaft on their knees; the roof a flat plate out over all of it, railed."""
    B = P('Compass_Bridge'); out.append(B); o = mirror(OE); B.prism(o, B3-.02, B4-.14, 'grey', top=False, bottom=False); deck_plate(B, mirror(PE[:-1]+[(3.5, 24.0)]+[(x+.05, z+.04) for x, z in OE[2:]]), B3, .1, 'lino'); f = whole(OE[1:])
    windows(B, f, B3+2.28, .68, .56, .82, .1); [B.tube([(x*1.004, v, 27+(z-27)*1.004) for x, z in f], r, 5, 'grey') for v, r in ((B3+1.76, .045), (B3+.06, .045), (B3+.9, .022))]; plated(B, f, B3+.1, B3+1.72, 1.3)
    with B.at(T(0, B3+.05, 23.4) @ RY(pi)): [B.door(q*1.6, 0, 0, 'z+', .72, 1.75) for q in (-1, 1)]; [B.port(q*.45, 1.75, 0, 'z+', .16) for q in (-1, 1)]; B.box(.6, .9, .22, 0, .75, .1, .03, 'grey')
    k_ = lambda k, y: [(x*k, y, 26+(z-26)*k) for x, z in mirror(RF)]; rings_(B, [k_(*q)[::-1] for q in ((.985, B4-.2), (1, B4-.16), (1, B4-.04), (.99, B4))]); B.prism([(x, z) for x, _, z in k_(.985, 0)], B4-.22, B4-.195, 'grey', top=False); B.prism([(x, z) for x, _, z in k_(.97, 0)], B4+.035, B4+.045, 'lino', bottom=False); B.tube(k_(1.002, B4-.1), .03, 5, 'grey', closed=True)
    lines_on(B, whole([(x*.975, 26+(z-26)*.975) for x, z in RF]), B4, h=.95, every=1.2); lines_on(B, [(k*x, z) for k, x, z in ((1, 2.15, 21.12), (-1, 2.15, 21.12))], B4, h=.95, every=1.1)
    for s in (1, -1):
        w = side(PE[1:], s); shield(B, w, B3-.1, B3+1.1, every=1.1); plated(B, w, B3-.05, B3+1.04, 1.3); [bracket(B, (s*3.33, z), (s*4.3, z), B3-.1, 1.0, .05) for z in (21.6, 22.8)]; lines_on(B, side([(.9, 19.8), (2.4, 19.8), (3.65, 20.0)], s), B3, h=1.0, every=.9)
        for x, z in ((4.0, 21.2), (4.0, 23.0)): B.tube([(s*x, B3, z), (s*x, B4-.18, z)], .055, 8, 'grey')
        glasses(B, s*3.95, B3, 22.1, s*1.5, .09); glasses(B, s*3.6, B3, 20.8, s*2.1, .09); lamp60(B, s*2.9, B3, 20.8, s*2.3); voicepipes(B, s*2.8, B3, 23.0, s*pi/2, 3, 1.1); B.locker(s*2.3, B3, 22.4, .9, .6, .4, 0, 'grey')
        B.lathe([(.17, 0), (.2, .05), (.2, .38), (.13, .46), (0, .48)], s*3.92, B3+.55, 25.2, 'y', 16, 'grey'); B.lathe([(.206, .09), (.206, .33)], s*3.92, B3+.55, 25.2, 'y', 16, 'glass'); B.beam((s*3.55, B3+.51, 25.2), (s*4.15, B3+.51, 25.2), .5, .05, 'grey'); B.cube(.03, .5, 1.1, s*3.66, B3+.8, 25.7, 'black')     # her side lamps in their screens
        for x, z, a in ((3.6, 22.6, 1.8), (3.65, 25.4, 1.5), (3.4, 27.8, 1.2), (2.7, 29.8, .7)): glasses(B, s*x, B4+.03, z, s*a, .09)
        rf15(B, s*1.5, B4+.03, 29.8, s*.4, 1.6); B.tube([(s*3.95, B4, 27.0), (s*4.0, B4+3.2, 27.1)], .03, 6, 'grey'); B.tube([(s*2.1, B4, 31.0), (s*2.1, B4+2.8, 31.2)], .028, 6, 'grey'); B.locker(s*2.9, B4+.03, 22.0, .8, .6, .4, s*2.4, 'grey')
    compass_stand(B, 0, B4+.03, 30.3); lamp60(B, 0, B4+.03, 21.9, pi)


DZ = 26.2


def tower_top(out):
    """The wide drum on her roof with her main rangefinder in it, its arms boxed out either side; over it the smaller stepped drum of the director, periscopes on its roof."""
    B = P('Tower_Top'); out.append(B); z = DZ; R = 2.05
    B.lathe([(1.5, B4), (1.5, B4+.12), (1.34, B4+.2), (1.34, B4+.55), (R-.12, B4+.62), (R, B4+.72), (R, B5-.16), (R-.1, B5-.03), (R-.22, B5), (0, B5)], 0, 0, z, 'y', 60, 'grey'); [B.ring(R+.012, .026, 0, v, z, 'y', 60, 5, 'grey') for v in (B4+.8, B5-.24)]; [B.beam(((R+.003)*math.sin(a), B4+.76, z+(R+.003)*math.cos(a)), ((R+.003)*math.sin(a), B5-.2, z+(R+.003)*math.cos(a)), .1, .016, 'grey') for a in [2*pi*(k+.5)/12 for k in range(12)]]
    for q in (-1, 1):
        B.box(1.0, .92, 1.05, q*(R+.34), B4+1.55, z+.1, .06, 'grey'); B.box(.34, .72, .82, q*(R+.98), B4+1.55, z+.1, .05, 'grey'); B.cube(.62, .5, .03, q*(R+.4), B4+1.58, z+.64, 'black'); B.cube(.4, .3, .02, q*(R+.4), B4+1.58, z+.66, 'glass'); B.cube(.8, .05, .2, q*(R+.4), B4+1.9, z+.7, 'grey'); [B.cube(1.06, .05, 1.1, q*(R+.34), B4+1.55+e, z+.1, 'grey') for e in (-.3, .3)]
        with B.at(T(0, B4+.85, z) @ RY(q*2.5)): B.door(0, 0, R, 'z+', .55, 1.25)
        for a in (.45, 1.05):
            with B.at(T(0, B4+1.6, z) @ RY(q*a)): B.box(.42, .34, .1, 0, 0, R+.01, .02, 'grey'); B.cube(.28, .2, .02, 0, 0, R+.07, 'glass'); B.cube(.52, .04, .18, 0, .21, R+.06, 'grey')
        B.lathe([(.14, 0), (.14, .22), (.2, .26), (.2, .42), (0, .46)], q*1.5, B5-.02, z-.4, 'y', 14, 'grey')
    with B.at(T(0, 0, z) @ RY(pi)): B.rungs(0, B4+.7, B5, R, 'z+', .38, .33, .1)
    main_director(B, 0, B5-.02, z+.05, 0); f = ring_of(0, z, 1.95, .5, 2*pi-.5, 30); lines_on(B, f, B5-.04, h=.6, wires=1, every=1.1); B.tube([(-.9, B5, z-1.3), (-.9, B5+3.0, z-1.35)], .03, 6, 'grey'); B.lathe([(.05, 0), (.08, .04), (.08, .12), (0, .15)], -.9, B5+2.98, z-1.35, 'y', 10, 'dark')


# ---- her foremast ----------------------------------------------------------------------------------------------------------------------------------
def foremast(out):
    """Her light foremast of three legs abaft her bridge: two before and one abaft it, hardly braced; the signalmen's box on its middle, the head of it with its lamp and the arms that slant up and out."""
    M_ = P('Foremast'); out.append(M_); Y1 = 26.0; a0, a1 = Vector((0, SD-.02, 16.5)), Vector((0, Y1, 18.6)); fr_ = lambda v: a0+(a1-a0)*((v-a0.y)/(a1.y-a0.y)); b0 = lambda s: Vector((s*2.15, SD-.02, 20.3 if False else 19.35)); b1 = lambda s: Vector((s*.36, Y1-.2, 19.55)); lg = lambda s, v: b0(s)+(b1(s)-b0(s))*((v-b0(s).y)/(b1(s).y-b0(s).y))
    M_.tube([a0, a1], .19, 16, 'grey'); M_.lathe([(.42, 0), (.42, .08), (.26, .22)], *a0, 'y', 20, 'grey')
    for s in (1, -1): M_.tube([b0(s), b1(s)], .17, 16, 'grey'); M_.lathe([(.38, 0), (.38, .08), (.24, .22)], *b0(s), 'y', 20, 'grey')
    A = [lambda v: lg(1, v), lambda v: lg(-1, v), fr_]; lv = (12.6, 14.7, 17.0, 19.4, 21.4, 23.4, 25.4)
    for k, v in enumerate(lv):
        for i, j in ((0, 1), (1, 2), (2, 0)): M_.rod(A[i](v), A[j](v), .055, 6, 'grey')
        [M_.lathe([(.2, -.08), (.215, -.06), (.215, .06), (.2, .08)], *a(v), 'y', 16, 'grey') for a in A]
    for v0, v1 in ((12.6, 14.7), (14.7, 17.0)):
        for i, j in ((0, 1), (1, 2), (2, 0)): M_.rod(A[i](v0), A[j](v1), .035, 6, 'grey'); M_.rod(A[j](v0), A[i](v1), .035, 6, 'grey')
    # the signalmen's box, the head
    y = 17.0; q = [(1.0, 16.9), (1.5, 17.4), (1.5, 19.9), (1.0, 20.5)]; deck_plate(M_, mirror(q), y, .09, 'grey'); c = mirror(q); shield(M_, c, y-.08, y+1.1, closed=True, every=1.0); [M_.beam((s*1.3, y-.06, zz), (s*.55, y-1.2, 18.7), .07, .11, 'grey') for s in (1, -1) for zz in (17.7, 19.8)]; [glasses(M_, s*1.05, y, 19.2, s*1.3) for s in (1, -1)]; lamp60(M_, .5, y, 17.6, 2.6)
    y = 21.4; q = [(.7, 17.0), (1.05, 17.5), (1.05, 19.9), (.7, 20.4)]; deck_plate(M_, mirror(q), y, .08, 'grey'); [lines_on(M_, side(q, s), y, h=.85, wires=2, every=1.0) for s in (1, -1)]; [M_.beam((s*.9, y-.06, zz), (s*.4, y-.9, 18.9), .06, .1, 'grey') for s in (1, -1) for zz in (17.7, 19.8)]
    z = 19.05; M_.lathe([(.5, Y1-.25), (.72, Y1-.1), (.78, Y1-.04), (.78, Y1+.04), (0, Y1+.04)], 0, 0, z, 'y', 30, 'grey'); lamp60(M_, 0, Y1+.04, z+.35, 0); M_.beam((0, 24.4, 19.3), (0, 24.4, 20.6), .5, .08, 'grey'); M_.lathe([(.1, 0), (.13, .05), (.13, .26), (.07, .32), (0, .34)], 0, 24.44, 20.45, 'y', 14, 'brass')
    for s in (1, -1):
        a, b = Vector((s*.3, Y1-.5, 18.8)), Vector((s*6.4, 28.5, 17.9)); at = lambda t: a+(b-a)*t; M_.tube([a, at(.5), b], .075, 9, 'grey'); M_.rod((s*.3, 24.0, 18.7), tuple(at(.5)), .045, 7, 'grey'); [M_.lathe([(.02, 0), (.06, -.06), (.06, -.2), (0, -.25)], *(at(t)-Vector((0, .07, 0))), 'y', 8, 'dark') for t in (.3, .45, .6, .75, .88, .98)]
        M_.beam((s*6.38, 28.45, 17.9), (s*6.38, 29.1, 17.9), .04, .04, 'grey'); M_.lathe([(0, 0), (.08, .02), (.08, .08), (0, .11)], s*6.38, 29.1, 17.9, 'y', 8, 'dark'); M_.rod((s*3.3, 21.42, 17.0), (0, 23.6, 18.2), .013, 4, 'rail')
    us.yard_on(M_, 21.35, 16.95, 3.6, .07, (.45, .7, .95)); M_.tube([(0, Y1-1.2, 18.35), (0, 32.4, 18.0)], .055, 9, 'grey'); us.yard_on(M_, 30.6, 18.05, 1.4, .035, (.5, .9)); v = SD+.6
    while v < 25.6: p = fr_(v); M_.tube([(-.17, v, p.z-.1), (-.17, v, p.z-.34), (.17, v, p.z-.34), (.17, v, p.z-.1)], .013, 4, 'rail'); v += .36


# ---- her uptakes, the houses under them --------------------------------------------------------------------------------------------------------------
HA_ = [(1.9, -8.3), (2.5, -7.9), (2.5, 4.9), (1.9, 5.4)]                                                                   # the house under her after uptake
HF_ = [(2.0, 10.4), (2.6, 10.8), (2.6, 21.2), (2.2, 21.6)]                                                                 # and the one her fore trunk comes out of
HB = [(2.9, -21.9), (3.6, -21.3), (3.6, -9.4), (2.9, -8.9)]                                                                # the house about her mainmast's foot


def funnel_house(out):
    A = P('Funnel_House'); out.append(A); rng = random.Random(4)
    for o_, dr, sk in ((HA_, (.08, .5, .9), (1, 4)), (HF_, (.1, .55, .92), (1, 3)), (HB, (.06, .4, .72, .93), (0, 3, 5))):
        o = mirror(o_); A.prism(o, SD-.05, HT-.05, 'grey', top=False, bottom=False); deck_plate(A, lip(o), HT, .1, 'lino'); A.tube([(x*1.003, SD+.05, z) for x, z in o], .045, 5, 'grey', closed=True); a, b = o_[1], o_[2]; doors(A, a, b, SD+.1, dr, .66, 1.6); lit(A, a, b, 8.55, 1.6, .15, skip=sk); wall_gear(A, a, b, SD+.1, HT-.12, [(t, .05) for t in dr], rng, rich=1.4)
        z0, z1 = o_[0][1], o_[3][1]
        with A.at(T(0, SD+.1, z0) @ RY(pi)): A.door(1.0, 0, 0, 'z+', .66, 1.6); [A.port(e, 1.6, 0, 'z+', .15) for e in (-1.1, -.2)]
        with A.at(T(0, SD+.1, z1)): A.door(-1.0, 0, 0, 'z+', .66, 1.6); [A.port(e, 1.6, 0, 'z+', .15) for e in (.4, 1.3)]
        for i in range(12):
            z = a[1]+.9+2.2*i
            if z < b[1]: [A.beam((s*(a[0]+.005), SD, z), (s*(a[0]+.005), HT-.1, z), .09, .02, 'grey') for s in (1, -1)]
    for s in (1, -1):
        for z in (-2.6, 2.6, 12.9, 17.6):                                                                                 # her boiler rooms' screened intakes
            x = 2.52 if z < 9 else 2.62
            with A.at(T(s*x, 8.0, z) @ RY(s*pi/2)): A.box(1.7, 1.2, .06, 0, 0, 0, .02, 'grey'); [A.cube(1.5, .04, .05, 0, -.45+.14*k, .04, 'dark') for k in range(7)]; [A.cube(.035, 1.06, .07, -.65+.3*k, 0, .05, 'dark') for k in range(5)]
        for x, z, a_, k in ((3.6, 6.4, 1.57, 1.1), (3.55, 18.9, 1.57, 1.0), (3.3, -6.9, 1.57, 1.0)): blower(A, s*x, SD, z, s*a_, 1.0*k, 1.1*k, 1.1*k)
        for x, z, r, h in ((2.1, -7.6, .28, .85), (3.0, -20.4, .3, .9), (1.2, -9.8, .28, .85), (2.2, 20.7, .28, .85)): mushroom(A, s*x, HT, z, r, h)
        for o_, z0, z1 in ((HB, -21.0, -13.4), (HA_, -7.7, -4.6)): lines_on(A, side([(o_[1][0]-.08, z0), (o_[1][0]-.08, z1)], s), HT, h=.95, every=1.4)
        A.rungs(s*3.61, SD+.3, HT, -12.2, 'x+' if s > 0 else 'x-', .42, .34, .11); A.rungs(s*2.51, SD+.3, HT, -5.9, 'x+' if s > 0 else 'x-', .42, .34, .11); raft(A, s*3.64, SD+.35, -15.9, s*pi/2, 2.0, 1.5); hosecoil(A, s*2.63, SD+1.5, 15.2, s*pi/2)
        A.lathe([(.74, 0), (.74, .05), (.66, .07)], s*A2[3][0], HT-.01, A2[3][2], 'y', 28, 'grey'); f = ring_of(s*A2[3][0], A2[3][2], 1.32, *((-.5, pi-.35) if s > 0 else (pi+.35, 2*pi+.5)), 22) if False else None
    lines_on(A, [(3.55, -21.25), (2.85, -21.8), (-2.85, -21.8), (-3.55, -21.25)], HT, h=.95, every=1.3)


W1, YT, SL, BL = 1.95, 17.1, 2.2, 1.55                                                                                     # the casing's half breadth, the height of its head aft, how much higher it stands ahead, the depth of its cap


def funnel(out):
    """Her uptakes: the after one straight up from its house; the fore one out of the house by her bridge, aft and up in a long sweep; the two drawn into one casing at their heads, daylight between them
    under it."""
    from hullform import spline
    A = P('Funnel'); out.append(A); N = 64; base = oval(1, 1, N, .34); yt, sl, bl = YT, SL, BL; c, l = 3.62, 4.12
    s_ = lambda y: sl*max(0, min(1, (y-13.0)/(yt-bl-13.0))) if y < yt-bl else sl; ring = lambda y, k=1.0, e=0.0: [(x*(W1*k+e), y+s_(y)*(q+1)/2, c+q*(l*k+e)) for x, q in base]
    ys = [13.0, 13.7, 14.6, yt-bl]; A.loft([ring(12.9, .93), ring(13.0)]+[ring(y) for y in ys[1:]], 'grey', caps=False); A.add([(x, y, z) for x, y, z in ring(12.9, .93)], [tuple(range(N))], 'grey')
    A.loft([ring(yt-bl), ring(yt-bl, 1, .035), ring(yt-.16, 1, .035), ring(yt-.1, 1, .12), ring(yt, 1, .12), ring(yt+.02, 1, 0), ring(yt-.12, .965), ring(yt-1.3, .95)], 'black', caps=False); A.loft([ring(yt-1.36, .955), ring(yt-1.3, .955)], 'black')
    A.tube(ring(yt-bl, 1, .045), .035, 5, 'grey', closed=True); [A.tube(ring(v, 1, .012), .024, 5, 'grey', closed=True) for v in (13.9, 14.8)]; A.tube(ring(yt-.75, 1, .05), .02, 4, 'black', closed=True)
    for i in range(0, N, 5): p = [ring(v, 1, .006)[i] for v in ys]; [A.beam(a, b, .07, .014, 'grey') for a, b in zip(p, p[1:])]
    hy = lambda q: yt+sl*(q+1)/2; cz = lambda q: c+q*l; wd = lambda e: W1*max(0, 1-abs(e)**2.7)**(1/2.7)*.95
    for e in [lerp(-.92, .92, i/15) for i in range(16)]: A.beam((-wd(e), hy(e)-.2, cz(e)), (wd(e), hy(e)-.2, cz(e)), .05, .15, 'black')
    A.beam((-wd(0), hy(0)-.5, cz(0)), (wd(0), hy(0)-.5, cz(0)), .1, .8, 'black')                                        # the wall between the two
    for u in (-.5, 0, .5): x = max(0, 1-abs(u)**2.7)**(1/2.7)*.94; A.beam((u*W1, hy(-x)-.2, cz(-x)), (u*W1, hy(x)-.2, cz(x)), .05, .15, 'black')
    for q0, q1 in ((-.94, -.06), (.06, .94)): [A.tube([(W1*u, hy(q)+.1+.6*(1-((q-(q0+q1)/2)/((q1-q0)/2))**2), cz(q)) for q in [lerp(q0, q1, i/12) for i in range(13)]], .028, 5, 'black') for u in (-.4, .4)]
    [A.tube([(W1*.96*math.cos(t), hy(q)+.1+.55*math.sin(t), cz(q)) for t in [pi*i/12 for i in range(13)]], .028, 5, 'black') for q in (-.7, -.35, .35, .7)]
    # the after uptake, its foot in a skirt, a deck round it on its house
    M = 48; b2 = oval(1, 1, M, .2); W2, L2, z2 = 1.86, 2.1, 1.7; r2 = lambda y, e=0.0: [(x*(W2+e), y, z2+q*(L2+e)) for x, q in b2]; v2 = [HT+.18, 10.4, 11.6, 13.4]; A.loft([r2(HT-.02, .16), r2(HT+.1, .16)]+[r2(v) for v in v2], 'grey', caps=False); [A.tube(r2(v, .012), .024, 5, 'grey', closed=True) for v in (10.4, 11.6, 12.6)]
    for i in range(0, M, 6): p = [r2(v, .006)[i] for v in v2]; [A.beam(a, b, .07, .014, 'grey') for a, b in zip(p, p[1:])]
    # the fore uptake: one swept trunk, round-cornered, up into the casing's front
    W = 1.9; M = 44; C = [(20.6, 10.25, 1.0), (19.4, 10.27, 1.12), (17.6, 10.42, 1.3), (15.4, 10.8, 1.5), (13.0, 11.42, 1.68), (10.9, 12.25, 1.78), (9.1, 13.3, 1.78), (7.6, 14.5, 1.66), (6.2, 15.6, 1.4)]; d_ = [0.0]
    for p, q in zip(C, C[1:]): d_.append(d_[-1]+math.dist(p[:2], q[:2]))
    fz, fy, fh = (spline(d_, [p[k] for p in C]) for k in range(3)); e_ = .72
    def fr3(u): g = (Vector((0, fy(u+.02), fz(u+.02)))-Vector((0, fy(u-.02), fz(u-.02)))).normalized(); return Vector((0, fy(u), fz(u))), Vector((0, -g.z, g.y))
    def sec(u, k=1.0): c0, up = fr3(u); return [tuple(c0+Vector((W*k*(abs(math.cos(t))**e_)*math.copysign(1, math.cos(t)), 0, 0))+up*(fh(u)*k*(abs(math.sin(t))**e_)*math.copysign(1, math.sin(t)))) for t in [2*pi*i/M for i in range(M)]]
    G = [sec(.02, .93)]+[sec(lerp(.1, d_[-1]-.02, i/38)) for i in range(39)]; A.add([p for g in G for p in g], [(j*M+i, (j+1)*M+i, (j+1)*M+(i+1) % M, j*M+(i+1) % M)[::-1] for j in range(len(G)-1) for i in range(M)], 'grey'); A.add([(x, y, z+.02) for x, y, z in G[0]], [tuple(range(M))], 'grey'); [A.tube(sec(u, 1.006), .028, 5, 'grey', closed=True) for u in [lerp(.5, d_[-1]-3.2, i/8) for i in range(9)]]
    top = table(sorted((g[M//4][2], g[M//4][1]) for g in G)); fl = lambda u, h, e: (lambda q: Vector((e, 0, 0))+q[0]+q[1]*h)(fr3(u))
    for s in (1, -1):
        for h, rr, u0, u1 in ((.55, .16, .8, d_[-1]-1.5), (.18, .16, 1.1, d_[-1]-1.7), (-.2, .1, 1.4, d_[-1]-2.4)):         # the steam pipes that follow the sweep of it, up beside the casing
            q = [tuple(fl(lerp(u0, u1, k/12), h*1.1, s*(W+.1+rr))) for k in range(13)]; e = q[-1]; q += [(e[0]+s*.06, e[1]+.7, e[2]-.3), (e[0]+s*.08, 16.9+h*2.2, e[2]-.45)]; q = [(q[0][0], HT+.02, q[0][2]+.25), (q[0][0], q[0][1]-.25, q[0][2]+.2)]+q; A.tube(q, rr, 11, 'grey'); A.ring(rr+.015, .026, *q[-1], 'y', 12, 4, 'grey'); [(A.beam(q[k], (q[k][0]-s*(rr+.16), q[k][1], q[k][2]), .08, .08, 'grey'), A.lathe([(rr+.03, -.05), (rr+.03, .05)], *q[k], 'z', 14, 'grey')) for k in (4, 7, 10, 13)]
        for k in range(16): z = 19.2-.62*k; y = top(z)+.02; A.tube([(s*.8-.18, y, z), (s*.8-.18, y+.14, z+.04), (s*.8+.18, y+.14, z+.04), (s*.8+.18, y, z)], .015, 4, 'rail')
        A.tube([(s*1.35, top(z)+.6, z) for z in [lerp(19.2, 9.8, i/14) for i in range(15)]], .02, 5, 'rail'); [A.rod((s*1.35, top(z)-.05, z), (s*1.35, top(z)+.6, z), .018, 4, 'rail') for z in [lerp(19.2, 9.8, i/7) for i in range(8)]]
        [A.tube([(x, yy, z) for x, yy, z in ring(13.6, 1, .16)[i:i+8]], .018, 4, 'rail') for i in range(3, N-6, 11)] if s > 0 else None
        for x, y1, z in ((s*1.2, 18.0, -.72),): A.tube([(x, HT, z), (x, y1, z)], .13, 10, 'grey'); A.ring(.145, .026, x, y1, z, 'y', 12, 4, 'grey'); [A.beam((x, v, z), (x, v, z+.32), .08, .08, 'grey') for v in (10.6, 12.6, 14.6, 16.4)]
        for z in (4.6, -.9): A.beam((s*W2*.7, 11.4, z*.55+.8), (s*3.0, HT+.05, z), .06, .08, 'grey') if False else None
    v = HT+.4; k = min(range(M), key=lambda i: abs(b2[i % len(b2)][0])+(9 if b2[i % len(b2)][1] > 0 else 0))
    while v < 12.9: A.tube([(-.17, v, z2-L2+.02), (-.17, v, z2-L2-.15), (.17, v, z2-L2-.15), (.17, v, z2-L2+.02)], .014, 4, 'rail'); v += .35
    while v < yt-.2: A.tube([(-.17, v, c-l+.02), (-.17, v, c-l-.15), (.17, v, c-l-.15), (.17, v, c-l+.02)], .014, 4, 'rail'); v += .35


def pan(A, x, z, v, b, R, r=.62, rungs=True):
    """A round pan on a stout pedestal: her lamps', her directors'."""
    A.lathe([(r+.2, b-.02), (r+.2, b+.07), (r, b+.16), (r, v-.95), (R-.06, v-.16), (R, v-.1), (R, v), (0, v)], x, 0, z, 'y', 42, 'grey'); [A.ring(r+.014, .024, x, q, z, 'y', 32, 5, 'grey') for q in (b+.8, v-.98)]
    if rungs:
        with A.at(T(x, 0, z) @ RY(pi)): A.rungs(0, b+.3, v-.3, r+.02, 'z+', .36, .34, .1)
    f = ring_of(x, z, R-.03, .5, 2*pi-.5, 32); shield(A, f, v-.05, v+1.05, every=1.0); plated(A, f, v, v+.99, 1.2)


# ---- lamps, light guns, the after control position ------------------------------------------------------------------------------------------------------
def lamps(out):
    """Her four big searchlights: the fore pair on trestles abreast the sweep of her trunk, the after pair on pedestals abaft her after uptake."""
    A = P('Searchlight_Towers'); out.append(A)
    for s in (1, -1):
        x, z, R = s*4.55, 13.0 if False else 4.6, 1.42
        x, z = s*3.95, 6.9; b = SD; legs = [((x+q*.95, b-.02, z+e*.95), (x+q*.5, LP-.5, z+e*.52)) for q in (-1, 1) for e in (-1, 1)]; at = lambda l_, v: tuple(lerp(l_[0][k], l_[1][k], (v-b)/(LP-.5-b)) for k in range(3))
        for l_ in legs: A.tube([l_[0], l_[1]], .1, 9, 'grey'); A.lathe([(.24, 0), (.24, .05), (.13, .12)], l_[0][0], b-.01, l_[0][2], 'y', 12, 'grey')
        lv = (b+.4, 8.6, 10.2, 11.6, LP-.6)
        for v0, v1 in zip(lv, lv[1:]):
            for i, j in ((0, 1), (2, 3), (0, 2), (1, 3)): A.rod(at(legs[i], v0), at(legs[j], v1), .032, 5, 'grey'); A.rod(at(legs[j], v0), at(legs[i], v1), .032, 5, 'grey'); A.rod(at(legs[i], v1), at(legs[j], v1), .05, 6, 'grey')
        A.lathe([(.7, LP-.75), (.95, LP-.6), (R-.06, LP-.16), (R, LP-.1), (R, LP), (0, LP)], x, 0, z, 'y', 40, 'grey'); f = ring_of(x, z, R-.03, 0, 2*pi, 32)[:-1]; shield(A, f, LP-.05, LP+.92, closed=True, every=1.0); plated(A, f, LP, LP+.86, 1.2, True); A.lathe([(.62, 0), (.62, .06), (.5, .1), (.42, .28), (.52, .34), (.52, .42), (0, .42)], x, LP-.01, z, 'y', 28, 'grey'); LAMPS.append(('sl_jpn110', x, LP+.42, z, s)); A.beam((s*2.0, 12.3, z), (x-s*.9, 12.3, z), .1, .12, 'grey')
        with A.at(T(x, 0, z) @ RY(pi)): A.rungs(0, b+.3, LP-.3, .98, 'z+', .36, .34, .1)
        x, z = s*3.55 if False else s*2.0, -6.3; pan(A, x, z, LQ, HT, 1.36); A.lathe([(.62, 0), (.62, .06), (.5, .1), (.42, .5), (.52, .56), (.52, .66), (0, .66)], x, LQ-.01, z, 'y', 28, 'grey'); LAMPS.append(('sl_jpn110', x, LQ+.66, z, s))


KE = [(2.3, 2.5), (4.2, 2.45), (5.1, 1.9), (5.45, 1.0), (5.45, -1.0), (5.1, -1.9), (4.2, -2.45), (2.3, -2.5)]


def gun_platforms(out):
    A = P('Gun_Platforms'); out.append(A)
    for s in (1, -1):
        x, v, zc, _ = A2[1]; o = side([(q, zc+z) for q, z in KE], s); deck_plate(A, o, PA, .1, 'lino'); f = o[1:-1]; shield(A, f, PA-.1, PA+.95, every=1.0); plated(A, f, PA-.05, PA+.89, 1.2); A.lathe([(.74, 0), (.74, .05), (.66, .07)], s*x, PA-.01, zc, 'y', 28, 'grey')
        for e in (-1.8, 0, 1.8): A.beam((s*2.3, PA-.18, zc+e), (s*5.3, PA-.18, zc+e), .08, .18, 'grey'); bracket(A, (s*2.52, zc+e), (s*4.4, zc+e), PA-.1, .85, .055)
        for e in (-2.0, 2.0): A.tube([(s*4.9, SD, zc+e), (s*4.9, PA-.1, zc+e)], .09, 10, 'grey'); A.lathe([(.22, 0), (.22, .05), (.13, .12)], s*4.9, SD, zc+e, 'y', 14, 'grey')
        A.rod((s*4.9, SD+.2, zc-2.0), (s*4.9, PA-.3, zc+2.0), .04, 6, 'grey'); A.rod((s*4.9, SD+.2, zc+2.0), (s*4.9, PA-.3, zc-2.0), .04, 6, 'grey'); [ready_box(A, s*3.1, PA, zc+e, .7, .55, .42, 0) for e in (-1.8, 1.8)]; [A.locker(s*4.85, PA, zc+e*1.45, .7, .6, .36, s*(pi/2-e*.5), 'grey') for e in (-1, 1)]; A.rungs(s*3.8, SD+.2, PA, zc-2.48, 'z-', .38, .34, .1)
        x, v, z, _ = A2[2]; f = ring_of(s*x, z, 1.42, *((.2, pi-.2) if s > 0 else (pi+.2, 2*pi-.2)), 22); shield(A, f, SD-.02, SD+.9, every=1.0); A.lathe([(.74, 0), (.74, .05), (.66, .07)], s*x, SD-.01, z, 'y', 28, 'grey'); ready_box(A, s*(x-1.3), SD, z-.6, .7, .55, .42, s*pi/2)
        x, v, z, _ = A3[0]; f = ring_of(s*x, z, 1.7, *((.9, pi+.35) if s > 0 else (pi-.35, 2*pi-.9)), 26); shield(A, f, SD-.02, SD+.95, every=1.0); A.lathe([(1.12, 0), (1.12, .05), (1.02, .08)], s*x, SD-.01, z, 'y', 34, 'grey'); ready_box(A, s*(x-1.9), SD, z-.5, .8, .6, .45, s*pi/2); ready_box(A, s*(x+.4), SD, z-2.0, .8, .6, .45, 0)
        x, v, z, _ = A2[3]; f = ring_of(s*x, z, 1.25, *((-.9, pi-.9) if s > 0 else (pi+.9, 2*pi+.9)), 22); shield(A, f, HT-.02, HT+.8, every=1.0)


def after_director(out):
    """Abaft her mainmast, the house of her after control position: its rangefinder and its director each on its own drum."""
    A = P('After_Director'); out.append(A); q = [(1.5, -18.9), (2.0, -18.4), (2.0, -14.7), (1.5, -14.2)]; y1 = 11.9; A.prism(mirror(q), HT-.02, y1-.05, 'grey', top=False, bottom=False); deck_plate(A, lip(mirror(q)), y1, .09, 'grey'); [A.tube([(x*1.003, v, -16.5+(z+16.5)*1.003) for x, z in mirror(q)], .026, 5, 'grey', closed=True) for v in (HT+.05, 10.6)]; doors(A, q[1], q[2], HT+.06, (.15, .85), .62, 1.5); ports(A, q[1], q[2], 11.15, (.35, .5, .65), .14); wall_gear(A, q[1], q[2], HT+.1, y1-.15, [(.15, .1), (.85, .1)], random.Random(3))
    main_director(A, 0, y1, -15.9, pi); lines_on(A, [(1.9, -14.75), (1.9, -18.35), (1.45, -18.8), (-1.45, -18.8), (-1.9, -18.35), (-1.9, -14.75)], y1, h=.9, every=1.1); rf15(A, 0, y1, -18.2, pi, 1.8); [glasses(A, s*1.55, y1, -17.6, s*1.9) for s in (1, -1)]
    z = -20.6; pan(A, 0, z, 10.9 if False else 11.2, HT, 1.2, .55); sight95(A, 0, 11.2, z, pi)


# ---- her boats, her deck gear amidships ---------------------------------------------------------------------------------------------------------------
def davits(A, s, z, l, xb, v, t):
    for e in (-l*.36, l*.36):
        a = s*(ME(z)-1.5); q = [(a, t, z+e), (a, t+2.6, z+e), (a+s*.05, t+3.3, z+e), (a+s*.3, t+3.85, z+e), (a+s*.75, t+4.1, z+e), (xb+s*.05, t+4.08, z+e)]; A.tube(q, .1, 10, 'grey'); A.lathe([(.27, 0), (.27, .08), (.17, .24), (.16, .95), (0, .95)], a, t, z+e, 'y', 16, 'grey'); A.lathe([(.06, 0), (.12, -.06), (.12, -.26), (0, -.31)], xb, t+4.03, z+e, 'y', 10, 'dark')
        [A.rod((xb+k, t+3.74, z+e), (xb+k, v+1.05, z+e*.96), .013, 4, 'rail') for k in (-.06, .06)]; A.box(.15, .26, .14, xb, v+1.15, z+e*.96, .02, 'dark'); A.beam((a, v+.35, z+e*.7), (xb+s*.1, v+.2, z+e*.7), .12, .14, 'wood'); A.beam((a, t, z+e*.7), (a, v+.4, z+e*.7), .1, .1, 'grey')
    A.rod((s*(ME(z)-1.5), t+3.4, z-l*.36), (s*(ME(z)-1.5), t+3.4, z+l*.36), .014, 4, 'rail')


def boats(out):
    A = P('Boats'); out.append(A)
    for s in (1, -1):
        z = 17.4; xb = s*(ME(z)-.2); us.launch(A, xb, SD+1.3, z, 8.4, 2.3, 1.25, cover=True); davits(A, s, z, 8.0, xb, SD+1.25, SD)
        z = 29.3; xb = s*(ME(z)-.15); A.whaleboat(xb, SD+1.35, z, L=6.4, B=1.9, H=.95, yaw=0, cover=s < 0, gripes=(-1.6, 1.6)); davits(A, s, z, 6.2, xb, SD+1.3, SD)
        z = -15.95; A.whaleboat(s*5.3, SD+.85, z, L=6.9, B=2.2, H=1.1, yaw=0, cover=True); [A.beam((s*4.6, SD+.25, z+e), (s*6.0, SD+.25, z+e), .14, .5, 'wood') for e in (-1.9, 1.9)]


def waist(out):
    A = P('Waist'); out.append(A)
    for s in (1, -1):
        for x, z, r, h in ((5.6, 11.6, .32, .95), (7.4, 2.0 if False else -1.0, .28, .85), (5.2, -2.4, .3, .9), (7.6, 21.6, .3, .9), (7.0, 32.4, .3, .9), (3.4, 34.6, .32, .95), (4.7, -6.6, .28, .85), (6.9, -21.2, .3, .9)): mushroom(A, s*x, SD, z, r, h)
        for x, z, w, l in ((6.2, 12.6, .85, 1.2), (6.6, 4.6, .85, 1.2), (7.2, 20.0, .85, 1.2), (4.6, 34.0, .85, 1.2), (7.3, -13.4 if False else -14.6, .85, 1.2)): hatch(A, s*x, SD, z, w, l)
        hosereel(A, s*7.0, SD, 25.8, s*pi/2, .4, .62); hosereel(A, s*7.5, SD, -19.4, s*pi/2, .4, .62); valve(A, s*4.0, SD+.6, -3.4, 0, .12, .1, .6); A.locker(s*5.5, SD, -1.6, 1.2, .7, .5, s*pi/2, 'grey'); A.locker(s*2.2, SD, 34.4, 1.2, .7, .5, 0, 'grey')
        for z in (24.4 if False else 22.0, -21.0): bitt(A, s*(ME(z)-.8), SD, z, 0, .14, .5, .72)


def aircraft_deck(out):
    """The deck for her aeroplanes abaft her mainmast: the rails and turntables that took them to either catapult, the columns those stand on out over her side, petrol gear along its edges."""
    A = P('Aircraft_Deck'); out.append(A)
    for x in (-5.4, -3.6, -1.8, 0, 1.8, 3.6, 5.4): A.tube([(x, SD+.005, -22.4), (x, SD+.005, ZA+.6)], .012, 4, 'brass')
    zt = (-25.4, -34.6)
    for z in zt: A.lathe([(1.5, .0), (1.5, .05), (1.42, .08), (0, .08)], 0, SD, z, 'y', 48, 'grey'); A.lathe([(1.34, .115), (0, .115)], 0, SD, z, 'y', 40, 'lino'); A.bolts(20, 1.38, 0, SD+.08, z, r=.024); [A.beam((e, SD+.14, z-1.45), (e, SD+.14, z+1.45), .09, .08, 'dark') for e in (-.34, .34)]
    for z0, z1 in ((zt[0]-1.5, zt[1]+1.5), (zt[1]-1.5, ZA+.4)): [A.beam((e, SD+.05, z0), (e, SD+.05, z1), .09, .09, 'dark') for e in (-.34, .34)]
    for s in (1, -1):
        for z, z1 in ((zt[0], zt[0]-.6), (zt[1], zt[1]+3.6)): [A.beam((s*1.5, SD+.05, z+e), (s*5.9, SD+.05, z1+e), .09, .09, 'dark') for e in (-.34, .34)]
        [A.beam((s*3.0+e, SD+.05, -27.6), (s*3.0+e, SD+.05, ZA+.6), .09, .09, 'dark') for e in (-.34, .34)]                 # the stowage rails either side
        x, z = s*CX, CZ; b = SD; A.lathe([(1.55, b-.05), (1.55, b+.1), (1.35, b+.2), (1.25, CY-.35), (1.45, CY-.2), (1.45, CY), (0, CY)], x, 0, z, 'y', 44, 'grey'); A.bolts(24, 1.48, x, b+.1, z, r=.026); e_ = ME(z); N = 24; R = 1.95
        rim = [(CX+R*math.cos(a), z+R*math.sin(a)) for a in [lerp(-1.2, 1.2, i/N) for i in range(N+1)]]; G = []
        for t in [i/8 for i in range(9)]: v = lerp(SD-.12, 3.6, t); G.append([(s*max(hs(z+(rz-z)*(1-t)**.8, v)-.05, lerp(rx, hs(z+(rz-z)*(1-t)**.8, v)-.05, t**.9)), v, z+(rz-z)*(1-t)**.8) for rx, rz in rim])
        V = [p for g in G for p in g]; m = N+1; f = [(j*m+i, j*m+i+1, (j+1)*m+i+1, (j+1)*m+i) for j in range(8) for i in range(N)]; A.add(V, f if s > 0 else [q[::-1] for q in f], 'grey'); c = [(s*rx, rz) for rx, rz in rim]+[(s*(e_-.4), rim[-1][1]), (s*(e_-.4), rim[0][1])]; deck_plate(A, c if s > 0 else c[::-1], SD+.012, .12, 'grey'); [A.tube([(p[0]+s*.012, p[1], p[2]) for p in (G[j][i] for j in range(9))], .02, 4, 'grey') for i in (5, 9, 12, 15, 19)]
        for z in (-31.6, -37.6): A.locker(s*(ME(z)-1.0), SD, z, 1.5, .8, .6, s*pi/2, 'grey')
        for x, z, r, h in ((4.9, -23.6, .3, .9), (5.4, -36.4, .28, .85)): mushroom(A, s*x, SD, z, r, h)
        hatch(A, s*4.6, SD, -29.4 if False else -31.4, .95, 1.3); A.lathe([(.28, 0), (.28, .9), (.2, 1.0), (.08, 1.04), (.08, 1.12), (0, 1.12)], s*6.4, SD, -38.4, 'y', 18, 'grey'); hosereel(A, s*5.0, SD, -38.6, s*pi/2, .4, .62)
        lines_on(A, side([(.3, ZA+.1), (3.0, ZA+.1), (5.6, ZA+.1), (ME(ZA)-.1, ZA+.1)], s), SD, h=.95, every=1.4)
        # down from it to her quarterdeck
        ladderway(A, s*6.9, ZA-2.3, U(6.9, ZA-2.3)+.02, ZA-.1, SD, .6)


# ---- her mainmast and her crane -------------------------------------------------------------------------------------------------------------------------
MZ = -12.9


def mainmast(out):
    """Her mainmast: a stout post that is the crane's king post as well, two legs spread before it and tied to it by level struts; the head of it a stage with its lamp, the pole and its yards over it;
    the crane's long jib hinged half way up the post."""
    M_ = P('Mainmast'); out.append(M_); b = HT; J = 24.4; a0, a1 = Vector((0, b-.05, MZ)), Vector((0, 26.4, MZ+.1)); fr_ = lambda v: a0+(a1-a0)*((v-a0.y)/(a1.y-a0.y)); lg = lambda s, v: Vector((s*lerp(2.1, .46, (v-b)/(J-b)), v, lerp(-10.2, MZ+1.3, (v-b)/(J-b)))); M_.tube([a0, a1], .36, 20, 'grey'); M_.lathe([(.72, 0), (.72, .1), (.46, .3)], *a0, 'y', 24, 'grey'); [M_.ring(.38, .03, 0, v, MZ, 'y', 24, 5, 'grey') for v in (11.0, 13.4, 17.6, 20.6)]
    for s in (1, -1): M_.tube([lg(s, b-.02), lg(s, J)], .23, 16, 'grey'); M_.lathe([(.46, 0), (.46, .08), (.3, .24)], *lg(s, b), 'y', 18, 'grey')
    A = [lambda v: lg(1, v), lambda v: lg(-1, v), fr_]; lv = (10.0, 12.2, 14.4, 16.6, 18.8, 21.0, 23.0)
    for v in lv[1:]:
        for i, j in ((0, 1), (1, 2), (2, 0)): M_.rod(A[i](v), A[j](v), .08, 8, 'grey')
        [M_.lathe([(.26, -.1), (.28, -.08), (.28, .08), (.26, .1)], *A[k](v), 'y', 16, 'grey') for k in (0, 1)]
    for v0, v1 in ((10.0, 12.2), (12.2, 14.4)):
        for i, j in ((0, 1), (1, 2), (2, 0)): M_.rod(A[i](v0), A[j](v1), .045, 6, 'grey'); M_.rod(A[j](v0), A[i](v1), .045, 6, 'grey')
    # its stages: the lookouts' at half height, the head's
    for y, w, l0, l1 in ((16.65, 1.5, MZ-1.0, -10.4), (J, 1.5, MZ-1.4, MZ+2.4)):
        q = [(w*.65, l0), (w, l0+.45), (w, l1-.45), (w*.65, l1)]; deck_plate(M_, mirror(q), y, .08, 'grey'); [lines_on(M_, side(q, s), y, h=.9, wires=2, every=1.0) for s in (1, -1)]; [M_.beam((s*w*.85, y-.06, (l0+l1)/2+e), (s*.5, y-1.1, MZ+.7+e*.4), .07, .1, 'grey') for s in (1, -1) for e in (-.6, .7)]
    [glasses(M_, s*1.2, 16.65, -11.2, s*1.8) for s in (1, -1)]; lamp60(M_, 0, J, MZ+1.75, 0); M_.lathe([(.42, 0), (.42, 1.5), (.5, 1.56), (.5, 1.66), (0, 1.7)], 0, J, MZ-.5, 'y', 26, 'grey')
    y = 23.3; z = MZ+1.75
    for s in (1, -1):
        V = [(s*.25, y-.65, z-.1), (s*3.9, y-.36, z-.05), (s*3.9, y-.24, z-.05), (s*.25, y-.05, z-.1), (s*.25, y-.65, z+.1), (s*3.9, y-.36, z+.05), (s*3.9, y-.24, z+.05), (s*.25, y-.05, z+.1)]; f = [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3)]; M_.add(V, f if s < 0 else [q[::-1] for q in f], 'grey'); [M_.lathe([(.02, 0), (.055, -.06), (.055, -.18), (0, -.23)], s*3.9*t, y-.65+.29*t-.01, z, 'y', 8, 'dark') for t in (.35, .5, .65, .8, .97)]
    pz = lambda v: MZ+1.3-(v-23)*.02; us.pole(M_, (0, 22.4, pz(22.4)), (0, 36.6, pz(36.6)), table([(22, .17), (29, .11), (36.6, .05)]), 14); [M_.beam((0, v, pz(v)), (0, v, MZ+.2), .2, .3, 'grey') for v in (23.6, 25.8)]; us.yard_on(M_, 33.4, pz(33.4)-.1, 1.9, .045, (.5, .92)); us.yard_on(M_, 29.6, pz(29.6)-.1, 1.2, .04, (.9,)); [M_.rod((q*1.75, 33.4, pz(33.4)-.1), (0, 35.2, pz(35.2)), .012, 4, 'rail') for q in (-1, 1)]
    v = b+.6
    while v < 25.8: p = fr_(v); M_.tube([(.32, v, p.z+.16), (.6, v, p.z+.16), (.6, v, p.z-.18), (.32, v, p.z-.18)], .014, 4, 'rail'); v += .36
    while v < 35.5: M_.tube([(-.15, v, pz(v)-.05), (-.15, v, pz(v)-.26), (.15, v, pz(v)-.26), (.15, v, pz(v)-.05)], .012, 4, 'rail'); v += .38
    M_.lathe([(.06, 0), (.06, .08), (0, .14)], 0, 36.58, pz(36.6), 'y', 10, 'grey'); [(M_.lathe([(.1, 0), (.13, .05), (.13, .26), (.07, .32), (0, .34)], 0, y, pz(y)-.62, 'y', 14, 'brass'), M_.beam((0, y-.03, pz(y)), (0, y-.03, pz(y)-.75), .18, .05, 'grey')) for y in (27.4, 31.0)]
    # the crane
    M_.lathe([(.36, 14.9), (.58, 14.96), (.58, 15.84), (.36, 15.9)], 0, 0, MZ, 'y', 28, 'grey'); [M_.ring(.59, .03, 0, v, MZ, 'y', 28, 5, 'grey') for v in (15.05, 15.75)]
    k0, k1 = Vector((0, 15.4, MZ-.8)), Vector((0, 17.8, -33.4)); n = 22; sd = Vector((1, 0, 0)); u = (k1-k0).normalized(); up = sd.cross(u); w = table([(0, .18), (6, .46), (15, .46), (n, .16)]); R_ = [[tuple(k0+(k1-k0)*(i/n)+sd*(p*w(i)*.9)+up*(q*w(i))) for p, q in ((-1, -1), (1, -1), (1, 1), (-1, 1))] for i in range(n+1)]
    for k in range(4): M_.tube([r[k] for r in R_], .06, 7, 'grey')
    for i in range(n):
        for k in range(4): M_.rod(R_[i][k if (i+k) % 2 else (k+1) % 4], R_[i+1][(k+1) % 4 if (i+k) % 2 else k], .028, 5, 'grey'); M_.rod(R_[i][k], R_[i][(k+1) % 4], .028, 5, 'grey')
    M_.box(.8, .7, .7, *(k0+Vector((0, 0, .1))), .06, 'grey'); e = k1; [M_.lathe([(.32, -.03), (.32, .03), (0, .03)], q*.14, e.y+.05, e.z-.1, 'x', 18, 'dark') for q in (-1, 1)]; p = k0+(k1-k0)*.66; r = Vector((0, 19.2, -25.2)); [M_.rod((q*.3, J-.3, MZ-.4), (q*.16, r.y, r.z), .02, 5, 'rail') for q in (-1, 1)]; [M_.lathe([(.24, -.05), (.24, .05), (0, .05)], q*.1, r.y, r.z, 'x', 16, 'dark') for q in (-1, 1)]; [M_.rod((q*.14, r.y, r.z), (q*.3, p.y+.45, p.z), .018, 4, 'rail') for q in (-1, 1)]; [M_.rod((q*.14, r.y, r.z), (q*.12, e.y+.2, e.z), .018, 4, 'rail') for q in (-1, 1)]
    [M_.rod((q*.1, e.y, e.z), (q*.1, e.y-2.0, e.z), .014, 4, 'rail') for q in (-1, 1)]; M_.lathe([(0, 0), (.14, -.05), (.2, -.3), (.14, -.55), (.05, -.62), (.05, -.8), (0, -.8)], e.x, e.y-1.95, e.z, 'y', 14, 'dark')
    M_.box(1.3, .9, .9, 1.6 if False else 2.4, HT+.5, -13.0, .05, 'grey') if False else None


def rigging(out):
    w = P('Rigging'); out.append(w); mz = lambda v: MZ+1.3-(v-23)*.02
    def aerial(A, B, sag=.8, n=14, ins=(.04, .96)):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .012, 4, 'rail')
        for t in ins:
            for d in (-.009, 0, .009): c = pt(t+d); w.lathe([(0, -.07), (.055, -.045), (.055, .045), (0, .07)], c[0], c[1], c[2], 'z', 7, 'dark')
    for s in (1, -1):
        aerial((s*6.3, 28.45, 17.88), (s*1.85, 33.35, mz(33.4)-.1)); aerial((s*4.4, 27.6, 18.1), (s*1.1, 33.3, mz(33.4)-.1))
        for t in (.35, .5, .65, .8, .95): p = Vector((s*(.3+6.1*t), 25.5+3*t-.3, 18.8-.9*t)); w.rod(tuple(p), (s*(4.0+1.0*t), B2+1.02, 20.3+1.4*t), .01, 3, 'rail')
        w.rod((s*.3, 24.0, MZ), (s*3.5, HT+.02, -20.8), .014, 4, 'rail'); w.rod((s*.1, 28.0, mz(28)), (s*8.6, SD+.02, -8.6 if False else 0.0), .014, 4, 'rail'); w.rod((s*.2, 24.8, 18.6), (s*8.8, SD+.02, 13.0), .014, 4, 'rail'); w.rod((s*W1*.98, 16.2, .8), (s*2.42, HT+.02, -4.3), .012, 4, 'rail')
    a, b = (0, 32.3, 18.0), (.3, SH_(100.1)+5.6, 99.9); w.tube([(.3*t, lerp(a[1], b[1], t)-3.6*t*(1-t), lerp(a[2], b[2], t)) for t in [i/8 for i in range(9)]], .012, 4, 'rail'); aerial((0, 32.1, 18.0), (0, 36.5, mz(36.6)), 1.0); a, b = (0, 36.4, mz(36.5)-.02), (.28, U(0, -99.5)+5.4, -100.9); w.tube([(.28*t, lerp(a[1], b[1], t)-3.4*t*(1-t), lerp(a[2], b[2], t)) for t in [i/8 for i in range(9)]], .012, 4, 'rail')


PARTS = [T_.underwater, T_.on_side, T_.shelter, T_.tubes, T_.forecastle, T_.barbettes, bridge, bridge_wings, compass_bridge, tower_top, foremast, funnel_house, funnel, lamps, gun_platforms, after_director, boats, waist, aircraft_deck, mainmast, T_.quarterdeck, rigging]
