# Yumihari (Remodeled): final model, over the owner's pictures. A note for the files only; never shown in the game.
"""Steel Currents: Naval Battles. The Yumihari, a battlecruiser of the game's own invention: what the Amagi's yard might
have built next, eight 41 cm in four twins, fourteen 14 cm in casemates, eight twin 12.7 cm, one trunked funnel whose two
uptakes straddle her deck, and an open deck abaft it for her aeroplanes and their catapult.

She is the Amagi's near relation, so amagi.py is read here with her own places put in: the lines (yumihari_lines.py), the
turrets, casemates and gear, the tower bridge moved to stand abaft her No.2 and the after tower moved to stand before her
No.3. Her funnel, the long tubs of light guns at the foot of the bridge, the guns down her forecastle and her quarterdeck,
the aircraft deck and the boats are her own. Metres: x to port, z ahead of her middle, y over her waterline."""
import os, re, types
_pd = os.path.dirname(os.path.abspath(__file__)); _pa = os.path.join(_pd, 'amagi.py'); _t = open(_pa).read()
def _q(a, b, n=1):
    global _t; assert _t.count(a) == n, (_t.count(a), a); _t = _t.replace(a, b)
_q("'from amagi_lines import'", "'from yumihari_lines import'"); _q("'TT = [(66.3, 7.6), (51.9, 10.85), (-27.9, 8.7), (-56.0, 8.05), (-70.4, 4.75)]'", "'TT = [(61.3, 7.6), (48.5, 10.85), (-55.1, 8.0), (-70.9, 4.75)]'")
_q("C1 = [(11.0, 36.4), (12.0, 26.4), (12.9, 15.2), (13.35, 4.0), (13.45, -7.2), (13.4, -18.4), (13.1, -28.0), (12.3, -35.6)]", "C1 = [(13.3, 32.1), (14.5, 24.6), (14.3, 4.6), (14.6, -13.5), (14.6, -22.5), (14.2, -32.3), (12.9, -39.6)]"); _q("XW = [12.15, 13.15, 14.05, 14.5, 14.6, 14.55, 14.25, 13.45]", "XW = [14.45, 15.6, 15.4, 15.7, 15.7, 15.35, 14.05]")
_q("(('t41', 't41a', 't41a', 't41a', 't41')[i]", "(('t41r', 't41a', 't41a', 't41r')[i]"); _q("HAG = [(7.1, 10.3, 23.9), (12.35, 7.35, 8.6), (12.3, 7.35, -2.0), (6.7, 10.0, -8.2)]", "HAG = [(9.8, 9.35, 24.3), (11.9, 7.1, 14.3), (12.6, 7.1, -4.3), (7.1, 8.3, -37.6)]"); _q("\"('t100h', f'Flak\"", "\"('h127t', f'Flak\"")
_q("A3 = [(7.0, None, 82.0, .4), (10.2, None, 58.6, .9), (12.3, None, -14.0, 1.57), (12.0, None, -23.6, 1.7), (10.6, None, -63.4, 1.9), (8.7, None, -84.0, 2.2)]", "A3 = [(5.9, 11.4, 31.9, .9), (9.8, None, -78.4, 2.0), (7.7, None, -83.6, 2.2), (5.4, None, -88.8, 2.4)]")
_q("AG1 = [(4.6, 92.6, .4), (10.6, 46.0, 1.3), (12.9, 21.4, 1.5), (11.4, -40.0, 1.9), (7.6, -92.6, 2.4), (6.2, -99.4, 2.6)]", "AG1 = [(8.6, 76.8, 1.57), (7.7, 82.6, 1.57), (6.7, 88.4, 1.57), (5.4, 95.2, 1.57), (4.4, 101.0, 1.57), (6.3, -97.0, 2.36), (5.5, -101.2, 2.36), (4.7, -105.4, 2.36), (3.9, -109.6, 2.36), (3.1, -113.8, 2.36)]")
_q("'for n in (2, 3, 4):  '", "'for n in ():  '"); _q("'z > ZB or z < -45'", "'z > ZB or z < -61.5'"); _q("W1 = [(4.7, -45.0), (7.2, -44.7), (12.4, -42.9), (13.2, -42.3)]", "W1 = [(5.2, -61.5), (7.4, -61.0), (8.8, -55.0), (10.2, -47.4), (13.2, -41.6)]"); _q("'for i in range(7, -1, -1)'", "'for i in range(6, -1, -1)'"); _q("W1 += [(12.0, 46.0)]", "W1 += [(12.6, 45.4)]")
# her own battery: three guns well forward, four aft, the wall drawn in behind the two high-angle guns' drums that stand on the ledge
_w = '''W1 = [(5.2, -61.5), (7.4, -61.0), (8.8, -55.0), (10.4, -47.4)]+[(x, lerp(zg, z, .95) if abs(z-zg) > 2 else z) for xg, zg, xo, d in ((12.9, -39.6, 14.05, -1), (14.2, -32.3, 15.35, -1), (14.6, -22.5, 15.7, 1), (14.6, -13.5, 15.7, 1)) for x, z in bay(xg, zg, xo, d)]+[(12.2, -6.6), (12.0, -2.0)]+bay(14.3, 4.6, 15.4, 1)[:4]+[(14.9, 8.2), (11.9, 11.4), (11.7, 17.4), (15.3, 22.2)]+[(x, lerp(zg, z, .95) if abs(z-zg) > 2 else z) for xg, zg, xo, d in ((14.5, 24.6, 15.6, 1), (13.3, 32.1, 14.45, 1)) for x, z in bay(xg, zg, xo, d)]+[(13.6, 41.5), (12.6, 45.4)]\n\n\n'''
_q("_shift('underwater'", "_r('def cover(W, guns', "+repr(_w+'def cover(W, guns')+")\n_shift('underwater'")
_q("'1 if i < 6 else -1', 2", "'1 if i < 5 else -1', 2"); _q("sg*(.52 if i < 6 else 2.62)", "sg*(.52 if i < 5 else 2.62)")
_q("D1C = [(12.68, ZB)]", "D1C = [(13.42, ZB)]"); _q("[(4.6, -45.05)]", "[(5.1, -61.55)]"); _q("L.half(ZB, L.main_y(ZB)), 12.68", "L.half(ZB, L.main_y(ZB)), 13.42"); _q("zz = [ZB, 51.4, 49.8, 48.0, ze-.05]", "zz = [ZB, 51.0, 49.4, 47.4, ze-.05]"); _q("(12.5, ZB-.1)", "(13.25, ZB-.1)")
_q("for z in (2.0, 13.2, 24.6): A.rungs(sg*(14.6 if z < 10 else 14.2 if z < 20 else 13.5)", "for z in (-1.8, 10.4, 22.6): A.rungs(sg*(15.4 if z < 10 else 15.1 if z < 20 else 14.2)"); _q("(-41.4, -21.8, -11.4, 10.6, 21.8, 33.2, 43.4, 49.6)", "(-56, -44, -28.6, -16.8, 7.4, 19.6, 31.6, 43.4, 49.4)"); _q("(-43, -32, -15, -3, 8, 19, 30, 41, 46.6, 51)", "(-59, -50, -38, -21, -8, 4, 16, 28, 40, 46, 51)"); _q("z = -46+3.75*i", "z = -60+4.15*i")
_q("for x, z, _ in AG1[:3]:", "for x, z, _ in AG1[:5]:"); _q("for x, z, _ in AG1[4:]:", "for x, z, _ in AG1[5:]:"); _q("'barbette(F, 3, MD(0, -56.0)); barbette(F, 4, MD(0, -70.4))'", "'barbette(F, 3, MD(0, -70.9))'"); _q("'barbette(F, 0, FC(66.3)); barbette(F, 1, FC(51.9))'", "'barbette(F, 0, FC(61.3)); barbette(F, 1, FC(48.5))'")
_q("way((35.4, 40.4), (47, 47.8), (53, 60.0), (63, 74.5), (72, 90.4), (76, 95.6), (106, 125.6))", "way((35.4, 40.4), (47, 45.0), (53, 55.6), (63, 71.4), (72, 88.6), (76, 94.0), (106, 124.6))"); _q("way((-106.5, -126.1), (-80, -98.6), (-71, -78.4), (-63, -63.4), (-55, -51), (-45, -45.2))", "way((-106.5, -125.1), (-80, -98.6), (-71, -79.6), (-63, -76.4), (-55, -66), (-45, -61.8))"); _q("v-19.6 if v < -45 else v", "v-18.6 if v < -45 else v")
for a, b in (("125.4, i/60", "124.4, i/60"), ("124.4, i/50", "123.4, i/50"), ("lerp(-125.4, ZB", "lerp(-124.4, ZB"), ("strake(F, sg, -117, -45", "strake(F, sg, -117, -61"), ("(58, 68, 78, 88, 99, -50, -62, -74, -86, -98, -109)", "(58, 68, 78, 88, 98, -64, -75, -86, -98, -109)"), ("v, zc, R = .6, -94.0, 4.2", "v, zc, R = .6, -93.0, 4.2"), ("one_anchor(F, sg, 110.6, 5.6); one_anchor(F, sg, 106.0, 5.5, 1.05)", "one_anchor(F, sg, 109.6, 5.6); one_anchor(F, sg, 105.0, 5.5, 1.05)"), ("(5.8, 6.8, 8.0, 9.5, 11.2, 12.8, 14.4, 16.0, 17.8)", "(5.9, 6.9, 8.2, 9.7, 11.4, 13.0, 14.6, 16.2, 18.0)"), ("fuso_for_amagi", "fuso_for_yumihari")): _q(a, b)
# the parts of the Mutsu and the Nagato, stood before her No.3; the tall mast without the Nagato's long boom
_q("{float(m[0])+7.5:.2f}", "{float(m[0])-13.0:.2f}"); _q("MZ = -8.25", "MZ = -28.75"); _q("('(1.75, .0), (1.75, .04), (1.6, .05)', '(2.4, .0), (2.4, .05), (2.25, .06)'), ", ""); _q("'HAG[3]; R = 3.3'", "'HAG[3]; R = 2.95'"); _q("('(-5.6, 12.5, .6)', '(-5.9, 12.5, 7.6)'), ('c.x+e, AM, c.z', 'c.x+e, FC(6), c.z')", "('    a, b = Vector((-.5, 12.6', '    return\\n    a, b = Vector((-.5, 12.6')")
_q("_shift('underwater'", "_r(\"; cowl(F, sg*7.6, U(7.6, 34.4), 34.4, 0, .34, 1.8)\", '')\n_shift('underwater'")
_n = types.ModuleType('amagi_for_yumihari'); _n.__file__ = _pa; exec(compile(_t, _pa, 'exec'), _n.__dict__)
globals().update({k: v for k, v in _n.__dict__.items() if not k.startswith('__')})
import yumihari_bridge as yb, yumihari_funnel as yf, musashi_bridge as mu, aki_bridge as akb, math
from tosa_bridge import bev, tread, knee, seamed, grid, Line, screen
# her inner turrets carry the twin 25 mm's six-sided stand right aft on their roofs
KINDS = {**KINDS, 't41r': (lambda b, g: jn.gunhouse(b, g, {**jn.H41, 'rf': (-5.6, -.4, 5.4)}, True), 2), 't41a': (lambda b, g: jn.gunhouse(b, g, {**jn.H41, 'aa': (-7.7, -3.5, 3.55), 'rf': (-5.6, -.4, 5.4)}, True, True), 2)}
TW = [(yb.T25[0], yb.T25[1], yb.T25[2], 2.8)]                                          # the pair aft on the lookouts' deck
SG = [(6.2, 44.1, .9), (9.4, 38.4, 1.1), (11.0, 30.4, 1.3), (12.7, 20.2, 1.5), (11.3, 7.4, 1.5), (13.4, -11.4, 1.6), (11.4, -40.9, 1.8), (9.2, -47.6, 2.0)]
SEATS[:] = [q for q in SEATS if not q[1].startswith('Twin25')]
for sg, s in ((1, 'P'), (-1, 'S')):
    for i, (x, v, z, a) in enumerate(TW): SEATS.append(('aa25d', f'Twin25_{s}{i+1}', sg*x, v+.04, z, sg*a))
    for i, (x, z, a) in enumerate(SG): SEATS.append(('aa25s', f'Single25_{s}{i+11}', sg*x, deck_at(x, z)+.02, z, sg*a))
    for n in (2, 3): z, v = TT[n-1]; d = 1 if n < 3 else -1; nm = f'Roof25_{n}{s}'; SEATS.append(('aa25d', nm, sg*1.9, v+3.38, z-d*5.55, sg*.35 if n < 3 else pi-sg*.35)); ON[nm] = f'No.{n}'
SEATS.append(('aa25t', 'Triple25_C', 0, MD(0, -96.4)+.03, -96.4, pi))
SHEET.clear(); SHEET.update({'main': ['t41r', 't41a'], 'sec': ['c14'], 'on': ON, 'aa': [
    ('h127t', '12.7 cm Type 89', 127, 4.0, 6200, 'ha', (-.14, 1.57), ['Eight 12.7 cm/40 Type 89 twins in their shields, four a side: one in a round tub beside her', 'bridge, two on drums abreast her funnel, one behind a curved wall abreast her after tower.'], 'dp'),
    ('aa25t', '25 mm Type 96 triple', 25, .16, 3000, 'aa', (-.175, 1.396), ['Nine triple 25 mm Type 96: one on each flank of her bridge and seven in a wide V on her', 'quarterdeck.']),
    ('aa25d', '25 mm Type 96 twin', 25, .16, 3000, 'aa25d', (-.175, 1.396), ['Six pairs: two aft on her lookouts\' deck, two on the roof of each of her inner turrets.']),
    ('aa25s', '25 mm Type 96 single', 25, .22, 3000, 'aa25s', (-.175, 1.396), ['And thirty-six singles along her weather decks.'])]})
FIT.update(seed=47, bridges=('Bridge_House', 'Lower_Bridge', 'Compass_Bridge', 'Lookout_Deck', 'Pagoda', 'Foretop'))
VIEWS.update({'mid': ((90, 22, -2), (0, 19, -2), 34), 'towerp': ((46, 30, 74), (0, 22, 29), 32), 'towera': ((34, 34, -14), (0, 24, 24), 38), 'after': ((-34, 26, -64), (0, 13, -34), 46), 'aftp': ((30, 28, -10), (0, 14, -34), 46), 'funnels': ((44, 28, 30), (0, 14, 6), 50), 'air': ((36, 44, -6), (0, 8, -18), 50)})


def build():
    out = []; H = P('Hull'); top, low, dk = L.shell(H, STATIONS, STERN, rows=34); H.crease = 40; out.append(H); dk(top, lambda z: 'wood'); dk(low, lambda z: 'wood' if z < -61 else 'grey')
    dk([(x, FC(z)+.0, z) for x, z in D1C], lambda z: 'wood'); LAMPS.clear()
    for f in (underwater, on_side, casemates, forecastle, waist, yb.tower, funnel, after_tower, mainmast, aircraft_deck, boats, quarterdeck, rigging): f(out)
    LAMPS.extend(yb.LAMPS); return out, stand(out, SEATS, KINDS, crease_by={'t41r': 32, 't41a': 32, 'c14': 30, 'h127t': 34})


# ---- her open deck: the drums her high-angle guns stand on, what lies about ------------------------------------------------------------------------------------------------
def eight(A, s, x, z, v, R=2.05, h=1.15, a0=0.0):
    """One of the eight-sided stands of her light guns: a raised plate, a plain screen open at its after side."""
    o = [(s*x+R*1.06*math.sin(a), z+R*1.06*math.cos(a)) for a in [a0+2*pi*(i+.5)/8 for i in range(8)]]; o = o if s < 0 or True else o[::-1]; A.prism(o, v-.3, v+.1, 'grey'); A.prism([(s*x+(a-s*x)*.97, z+(b-z)*.97) for a, b in o], v+.1, v+.14, 'deck', bottom=False); w = o[:]
    screen(A, w[4:]+w[:4][:-1], v-.1, v+h, .85, plates=True); [A.locker(s*x+(R+.75)*math.sin(a), v, z+(R+.75)*math.cos(a), .8, .7, .5, a, 'grey') for a in (a0+pi+.3, a0+pi-.5)]
def waist(out):
    A = P('Waist'); A.crease = 34; out.append(A); barbette(A, 2, FC(-55.1))
    for s in (1, -1):
        for x, _, z, a in A3[1:]: eight(A, s, x, z, MD(x, z)-.1, 2.1, 1.15, s*a)
        for x, v, z in HAG[1:3]:
            b = L.main_y(z); R = 3.05; A.lathe([(1.5, b-v-.05), (1.5, -.75), (R*.55, -.62), (R*.86, -.5), (R, -.34), (R, 1.05), (R-.04, 1.1), (R-.08, 1.05), (R-.08, 0), (0, 0)], s*x, v, z, 'y', 64, 'grey'); A.ring(R, .045, s*x, v+1.07, z, 'y', 64, 6, 'grey'); [A.ring(R+.006, .018, s*x, v+e, z, 'y', 64, 5, 'grey') for e in (-.3, .4)]; A.ring(1.52, .03, s*x, b+.1, z, 'y', 40, 5, 'grey'); [A.beam((s*x+1.45*math.sin(a), v-1.5, z+1.45*math.cos(a)), (s*x+2.5*math.sin(a), v-.58, z+2.5*math.cos(a)), .06, .22, 'grey') for a in [pi/4*i+.4 for i in range(8)]]
            A.lathe([(1.75, 0), (1.75, .04), (1.6, .05)], s*x, v, z, 'y', 44, 'grey'); A.bolts(26, 1.95, s*x, v, z, r=.022); [A.locker(s*x-s*2.4*math.cos(a), v, z+2.4*math.sin(a), .75, .62, .45, -s*(pi/2-a) if s > 0 else pi/2-a, 'grey') for a in (-.35, .1, .55)]; [A.box(1.0, .5, .6, s*(x-3.6), FC(z)+.27, z+e, .04, 'grey', RY(.4*e)) for e in (-.7, .6)]
        # the little round bay of her deck's edge forward of the after drum
        for x, z, r, h in ((11.4, 19.2, .38, 1.05), (8.9, 15.4, .34, .95), (8.3, 2.2, .36, 1.0), (11.3, -8.4, .36, 1.0), (4.6, -48.4, .36, 1.0), (7.2, -59.2, .34, .95), (11.4, 42.2, .36, 1.0), (5.4, 41.4, .32, .9), (3.4, 41.6, .3, .9)): mushroom(A, s*x, U(x, z), z, r, h)
        for x, z in ((8.9, -52.4), (8.0, 42.6), (8.3, -46.6)): hatch(A, s*x, U(x, z), z, .95, 1.4)
        for x, z in ((8.4, 11.2), (11.4, -9.4)): cowl(A, s*x, U(x, z), z, 0, .32, 1.6)
        hosereel(A, s*7.0, U(7, 9), 10.6, s*pi/2, .42, .66); hosereel(A, s*8.6, U(8.6, -50), -50.4, s*pi/2, .42, .66)
        for z in (20.0, 1.0, -10.4, -46.0): bitt(A, s*(11.9 if z > 0 else 12.6 if z > -40 else 9.9), U(11, z), z, 0, .14, .44, .72)
        for z, e in ((-44.6, 10.6), (-49.4, 9.5), (-51.4, 9.2)): A.lathe([(.34, 0), (.34, .6), (.3, .66), (0, .68)], s*(e+.9), L.main_y(z), z, 'y', 18, 'wood')
        raft_flat(A, s*10.2, U(10, 36)+.24, 27.2, 1.3, 2.4, .18); us.paravane(A, s*10.3, U(10, 42)+.5, 41.0, pi)
        # the round-topped lockers and sheds along the uptakes' house, the pump before her after drum
        for z, l in ((9.9, 2.6), (-5.9, 4.2), (5.9, 2.4)):
            x = 6.1; A.box(1.5, .7, l, s*x, Y+.95, z, .05, 'grey'); A.loft([[(s*a, v, c) for a, v, c in ((5.1, h, z-l/2-e), (6.95+e, h, z-l/2-e), (6.95+e, h, z+l/2+e), (5.1, h, z+l/2+e))][::-s] for h, e in ((Y+1.5, .12), (Y+1.58, .14), (Y+2.0, -.1))], 'grey', caps=True); A.cube(1.3, .5, l-.3, s*x, Y+.35, z, 'dark'); [A.cube(.03, .5, .04, s*6.9, Y+.35, z-l/2+.2+(l-.4)*k/6, 'grey') for k in range(7)]; A.box(1.6, .1, l, s*x, Y+.08, z, .02, 'grey')
        A.box(1.0, .14, 2.0, s*8.0, Y+.1, 1.0, .02, 'grey'); A.lathe([(0, -.55), (.42, -.5), (.42, .5), (0, .55)], s*8.0, Y+.62, 1.35, 'z', 24, 'grey'); A.lathe([(0, -.3), (.34, -.3), (.34, .3), (0, .3)], s*8.0, Y+.5, .3, 'z', 20, 'grey'); A.lathe([(.5, -.05), (.5, .05), (0, .06)], s*8.0, Y+.6, -.1, 'z', 24, 'dark'); [A.lathe([(.22, 0), (.22, 2.4), (0, 2.4)], s*(7.0+.5*k), Y+.35, -3.6, 'z', 16, 'grey') for k in (0, 1)]


Y = 6.53
# ---- her funnel ----------------------------------------------------------------------------------------------------------------------------------------------------------------
def funnel(out):
    A = P('Funnel'); A.crease = 32; out.append(A); yf.stack(A); H_ = P('Uptake_House'); H_.crease = 32; out.append(H_); o = yf.house(H_)
    for s in (1, -1):
        lines_on(H_, S_([(4.6, -7.4), (5.05, 8), (5.4, 16), (5.4, 20.6)], s), 9.8, every=1.1); [H_.door(s*x, Y+.1, z, 'x+' if s > 0 else 'x-', .72, 1.65) for x, z in ((5.43, 14.4), (4.98, 3.2), (4.78, -2.2))]; [(H_.port(s*(4.72+.05*(z+7)*.9), 8.9, z, 'x+' if s > 0 else 'x-', .17)) for z in (12.6, 7.9, 1.4, -4.4)]
        mushroom(H_, s*4.5, 9.8, 17.8, .28, .7); mushroom(H_, s*4.4, 9.8, -5.6, .3, .75); H_.locker(s*3.9, 9.8, -6.6, 1.1, .7, .5, pi, 'grey')
    lines_on(H_, [(4.5, -7.8), (-4.5, -7.8)], 9.8, every=1.1); [H_.door(q*2.2, Y+.1, -7.9, 'z-', .72, 1.65) for q in (-1, 1)]
    A = P('Lamp_Towers'); A.crease = 34; out.append(A); [yf.lamp_tower(A, s, lamps=LAMPS) for s in (1, -1)]


# ---- her after tower -----------------------------------------------------------------------------------------------------------------------------------------------------------
LOW = [(0, -46.5), (3.1, -46.5), (4.45, -44.2), (4.4, -38.2), (3.5, -34.7), (0, -34.7)]; UPP = [(0, -46.9), (1.25, -46.9), (3.25, -43.4), (3.45, -41.0), (3.1, -37.9), (0, -37.9)]; LT, RT = 13.5, 19.6
GW = [(4.45, -43.9), (7.6, -43.3), (9.6, -41.4), (10.35, -38.6), (10.3, -35.6), (9.4, -33.3), (7.9, -32.0), (6.0, -32.4), (4.0, -34.6)]
def rf_drum(A, x, y, z, yaw, root, r=1.55):
    """One of the rangefinder directors that stand out round her after tower: a deep drum tapering to a stem under a shut drum with its stub arms."""
    A.lathe([(r*.5, -1.75), (r*.84, -1.6), (r*.95, -1.35), (r*.97, .1), (0, .12)], x, y, z, 'y', 44, 'grey'); A.ring(r*.97, .025, x, y-.9, z, 'y', 44, 5, 'grey'); A.ring(r*.98, .03, x, y-.08, z, 'y', 44, 5, 'grey'); A.beam((x, y-1.1, z), (root[0], y-1.1, root[1]), 1.5, 1.0, 'grey'); yb.small_rf(A, x, y, z, yaw, r, 1.3)
def after_tower(out):
    """A house of flat plates stepped back once: her after conning place glazed round its after corners, hoods on struts under it, four little rangefinders out on drums, the after director on its roof with two great hoods; a walled stand for a high-angle gun on either side."""
    A = P('After_Control'); A.crease = 30; out.append(A); wall = lambda o, y0, y1, laps=(): (A.prism(mirror(bev(o, .1)), y0, y1, 'grey', top=False, bottom=False), seamed(A, o[1:-1], y0+.08, y1-.08, 1.4, laps)); deck = lambda o, y: (A.prism(mirror(bev(o, .1)), y-.06, y, 'deck', bottom=False), A.tube([(x, y-.03, z) for x, z in mirror(bev(o, .1))], .05, 6, 'grey', closed=True))
    wall(LOW, Y-.1, LT, (8.9, 11.3)); deck(LOW, LT); wall(UPP, LT-.05, 18.0, (15.4,)); wall(UPP, 18.9, RT); deck(UPP, RT); A.prism(mirror([(0, -46.3), (1.0, -46.3), (2.7, -43.3), (2.7, -38.4), (0, -38.4)]), 18.0, 18.9, 'dark'); A.prism(mirror([(0, -41.2), (3.44, -41.2), (3.1, -37.9), (0, -37.9)]), 17.98, 18.92, 'grey', top=False, bottom=False)
    # the closed bridge's glass: across its after end, down its two slant sides
    for a, b in (((1.25, -46.9), (-1.25, -46.9)), ((3.25, -43.4), (1.25, -46.9)), ((-1.25, -46.9), (-3.25, -43.4)), ((3.42, -41.2), (3.25, -43.4)), ((-3.25, -43.4), (-3.42, -41.2))): yb.glaze(A, [a, b], 18.02, 18.86, .62, .1, .1, 3)
    [A.tube([(x*1.004, y, z) for x, z in mirror(bev(UPP, .1))], .03, 5, 'grey', closed=True) for y in (17.3, 18.0, 18.92)]; seamed(A, UPP[1:4], 17.35, 17.95, 1.2)
    R_ = [(3.6, -36.2), (4.4, -37.6), (4.7, -40.6), (4.3, -43.6), (2.1, -47.3)]; f = mirror([(0, -47.4)]+R_[::-1]+[(0, -36.1)]); A.prism(f, RT, RT+.07, 'deck'); A.tube([(x, RT+.03, z) for x, z in f], .05, 6, 'grey', closed=True); lines_on(A, mirror([(0, -47.3)]+[(x-.08, z) for x, z in R_[::-1]]+[(0, -36.2)])[:-1], RT+.07, every=.9); [A.beam((s*a, RT-.9, z), (s*b, RT-.02, z), .07, .1, 'grey') for s in (1, -1) for a, b, z in ((3.3, 4.5, -42.2), (3.4, 4.6, -40.4), (3.2, 4.4, -38.6))]
    # on the roof: the drum of her after director, a little one at its foot, the two hoods right up by the mast
    A.lathe([(1.95, 0), (1.95, .9), (1.8, 1.0), (1.8, 1.9), (1.85, 1.95), (1.85, 2.75), (1.78, 2.85), (1.4, 2.95), (0, 3.0)], 0, RT, -42.6, 'y', 52, 'grey'); [A.ring(r, .02, 0, RT+v, -42.6, 'y', 52, 5, 'grey') for v, r in ((.12, 1.96), (1.5, 1.81), (2.68, 1.86))]; an = [pi+lerp(-.62, .2, i/8) for i in range(9)]; grid(A, [[(1.875*math.sin(a), v, -42.6+1.875*math.cos(a)) for a in an] for v in (RT+2.02, RT+2.6)], 'black'); yb.open_dir(A, 0, RT+.07, -45.9, pi+.5, .95, 1.1)
    for s in (1, -1):
        A.lathe([(.8, 0), (.8, 2.0), (1.02, 2.1)], s*2.3, RT, -38.0, 'y', 36, 'grey'); yb.cut_hood(A, s*2.3, RT+2.05, -38.0, s*.95, 1.05, 2.3, 1.45); rf_drum(A, s*5.3, 18.9, -41.3, s*2.0, (s*3.2, -41.3)); rf_drum(A, s*5.75, 15.95, -38.6, s*1.5, (s*3.2, -38.8))
        # the hoods on their struts under the glass, another at the shoulder
        A.lathe([(.42, -.7), (.95, -.35), (1.02, -.1), (1.02, .02), (0, .02)], s*2.25, 14.4, -47.0, 'y', 36, 'grey'); yb.cut_hood(A, s*2.25, 14.4, -47.0, pi-s*.3, 1.02, 2.05, 1.0); A.beam((s*2.2, 14.0, -46.9), (s*1.9, LT-.9, -46.2), .42, .5, 'grey'); A.beam((s*2.0, 14.2, -46.6), (s*1.5, 14.6, -45.6), .5, .3, 'grey')
        A.lathe([(.5, -1.0), (.9, -.5), (.95, -.1), (.95, .02), (0, .02)], s*4.3, 14.0, -43.0, 'y', 36, 'grey'); yb.cut_hood(A, s*4.3, 14.0, -43.0, s*2.0, .95, 2.5, 1.7)
        # the walled stand of the high-angle gun
        x, v, z = HAG[3]; q = [(s*a, b) for a, b in bev(GW, .9, 6)]; g = q[::-1] if s > 0 else q; g = g[::-1]; A.prism(q[::1] if s < 0 else q[::-1], Y-.1, v, 'grey', top=False, bottom=False) if False else A.prism(q, Y-.1, v-.02, 'grey', bottom=False); A.prism(q, v-.03, v, 'deck', bottom=False); n = len(q); inn = [(s*x+(a-s*x)*.975, z+(b-z)*.975) for a, b in q]; h = lambda i: 1.12+.9*max(0, (i/(n-1)-.62)/.38)**2
        grid(A, [[(a, v-.05, b) for a, b in q], [(a, v+h(i), b) for i, (a, b) in enumerate(q)], [(a, v+h(i), b) for i, (a, b) in enumerate(inn)], [(a, v, b) for a, b in inn]], 'grey', flip=s > 0); A.tube([(a, v+h(i)+.01, b) for i, (a, b) in enumerate(q)], .045, 6, 'grey'); [A.tube([(s*x+(a-s*x)*1.002, e, z+(b-z)*1.002) for a, b in q], .02, 5, 'grey') for e in (Y+.1, v-.05)]
        A.lathe([(1.75, 0), (1.75, .04), (1.6, .05)], s*x, v, z, 'y', 44, 'grey'); [A.locker(s*(x+a), v, z+b, .75, .6, .45, c*s, 'grey') for a, b, c in ((-.6, 3.9, .2), (.9, -4.3, 2.6), (2.0, -3.6, 2.2))]
        ln = Line([(s*7.6, -43.3), (s*9.6, -41.4)] if s > 0 else [(s*9.6, -41.4), (s*7.6, -43.3)]); A.push(ln.frame(ln.L/2, 7.4, .03)); A.box(1.9, 1.15, .1, 0, 0, .03, .03, 'grey'); [(A.push(T(0, -.42+.21*k, .11) @ RX(-.5)), A.box(1.75, .2, .05, 0, 0, 0, .012, 'grey'), A.pop()) for k in range(5)]; A.pop()
        # doors, scuttles, ladders, pipes
        for o, a, b, t, y, k in ((LOW, 1, 2, .4, Y+.1, 'd'), (LOW, 2, 3, .25, 8.4, 'd'), (UPP, 2, 3, .5, LT+.08, 'd'), (UPP, 3, 4, .6, LT+.08, 'd'), (LOW, 1, 2, .7, 9.8, 'p'), (LOW, 2, 3, .3, 11.6, 'p'), (LOW, 2, 3, .75, 11.6, 'p'), (LOW, 3, 4, .5, 11.4, 'p'), (UPP, 1, 2, .6, 16.2, 'p'), (UPP, 1, 2, .3, 15.2, 'p'), (UPP, 3, 4, .3, 16.3, 'p')):
            l = Line([(s*o[a][0], o[a][1]), (s*o[b][0], o[b][1])] if s > 0 else [(s*o[b][0], o[b][1]), (s*o[a][0], o[a][1])]); A.push(l.frame(l.L*(t if s > 0 else 1-t), y, .02)); (A.door(0, 0, 0, 'z+', .68, 1.6) if k == 'd' else A.port(0, 0, 0, 'z+', .17)); A.pop()
        l = Line([(s*3.25, -43.4), (s*3.45, -41.0)] if s > 0 else [(s*3.45, -41.0), (s*3.25, -43.4)]); A.push(l.frame(l.L*.5, 0, .02)); A.rungs(0, LT+.2, RT, 0, 'z+', .42, .33, .12); A.pop(); A.rungs(s*1.2, Y+.2, LT, -46.52, 'z-', .42, .33, .12); steam(A, [(s*4.5, Y, -42.8), (s*4.5, LT-.2, -42.8)], .06, .1, 1.3); steam(A, [(s*3.4, LT, -40.2), (s*3.4, RT-.2, -40.2)], .05, .1, 1.3)
        lines_on(A, S_([(3.0, -46.4), (4.35, -44.2), (4.3, -38.2), (3.4, -34.8)], s), LT, every=.9)
        # the two lattice masts of her wireless abaft the roof
        x, z = 2.9, -40.0; fn.lattice(A, (s*x, RT+.05, z), (s*x, 26.0, z), .42, .3, 9, .03, .018, ladder=False); [A.rod((s*x-.9, y, z), (s*x+.9, y, z), .025, 5, 'grey') for y in (22.4, 23.7, 25.0)]; A.lathe([(.1, 0), (.14, .2), (.1, .45), (0, .5)], s*x, 26.0, z, 'y', 10, 'dark')
        glasses(A, s*3.9, RT+.9, -38.9, s*1.5); glasses(A, s*3.7, RT+.9, -43.8, s*2.3)
    A.door(.0, LT+.05, -37.88, 'z+', .66, 1.6); A.rungs(-1.6, Y+.2, LT, -34.68, 'z+', .42, .33, .12); A.port(1.9, 10.6, -34.68, 'z+', .3); A.door(-.2, Y+.1, -34.68, 'z+', .7, 1.65)


MZ = -37.2
def mainmast(out):
    """A great pole stepped before the after tower and two legs raked up to it from the roof: pale to the foot of her star yard, black above; the railed stage on that yard, the lattice diamond of her wireless, the topmast with its two long yards; the boats' derrick topped right up before it."""
    import tosa as tz
    A = P('Mainmast'); A.crease = 38; out.append(A); K = 24.9; z = lambda y: MZ-.008*(y-13.5); A.tube([(0, LT-.05, MZ), (0, K, z(K))], .56, 28, 'grey'); A.tube([(0, K, z(K)), (0, 29.4, z(29.4))], .565, 28, 'black'); A.lathe([(1.0, 0), (1.0, .08), (.7, .3), (.58, .7)], 0, LT, MZ, 'y', 30, 'grey'); [A.tube([(0, y-.05, z(y)), (0, y+.05, z(y))], .58, 28, 'grey' if y < K else 'black') for y in run_(LT+1.2, 29.0, 1.8)]; A.rungs(0, LT+.6, 28.0, MZ-.62, 'z-', .42, .33, .13); steam(A, [(.62, LT, MZ), (.62, K, MZ-.1)], .05, .1, 1.6)
    for s in (1, -1):
        f, h = Vector((s*1.55, RT, -40.3)), Vector((s*.35, 27.6, -37.7)); q = lambda t: tuple(f.lerp(h, t)); t = (K-RT)/(27.6-RT); A.tube([q(0), q(t)], .44, 24, 'grey'); A.tube([q(t), q(1)], .445, 24, 'black'); A.lathe([(.7, 0), (.7, .08), (.5, .22)], f.x, f.y, f.z, 'y', 26, 'grey')
    # the star yard with its stage and rail
    y = 28.3; A.lathe([(.58, y-1.3), (.95, y-.5), (1.05, y-.1), (1.05, y)], 0, 0, z(y), 'y', 26, 'black'); o = [(1.5, z(y)-1.15), (1.5, z(y)+1.15)]; A.prism(mirror([(0, z(y)-1.2), (1.4, z(y)-1.2), (1.4, z(y)+1.2), (0, z(y)+1.2)]), y, y+.06, 'black'); lines_on(A, [(-1.35, z(y)-1.15), (1.35, z(y)-1.15), (1.35, z(y)+1.15), (-1.35, z(y)+1.15), (-1.35, z(y)-1.15)], y+.06, every=.7)
    for a, l in ((pi/2, 5.6), (-pi/2, 5.6), (pi/2+.75, 4.4), (-pi/2-.75, 4.4)):
        A.push(T(0, y, z(y)) @ RY(a)); A.side([(.5, -.02), (l*.8, -.02), (l*.8, -.1), (.5, -.85)], .05, 0, [[(.95+.85*k+.16*math.cos(2*pi*j/12), -.35+.07*k+.13*math.sin(2*pi*j/12)) for j in range(12)] for k in range(2)], mat='black'); A.beam((0, .01, .4), (0, .01, l), .18, .07, 'black'); A.lathe([(.03, 0), (.06, -.05), (.06, -.14), (0, -.19)], 0, -.05, l*.96, 'y', 8, 'black'); A.pop()
    # the topmast, its two yards, the crown of lamps at its head; the diamond abaft it
    tz.spar(A, (0, 28.3, z(28)+.1), (0, 41.5, z(41)), .27, .15, 'black', 8); tz.spar(A, (0, 40.9, z(41)+.24), (0, 48.4, z(47)+.1), .11, .05, 'black', 5)
    for yy, l in ((35.9, 5.8), (41.2, 4.3)):
        for s in (1, -1): tz.spar(A, (0, yy, z(yy)), (s*l, yy, z(yy)), .08, .035, 'black', 4, 8); A.tube([(s*l*t, yy-.28*math.sin(pi*min(1, t*4)) if t < .99 else yy, z(yy)) for t in (.1, .3, .5, .7, .9, 1)], .012, 4, 'rail'); A.rod((0, yy+2.4, z(yy)), (s*l*.92, yy+.04, z(yy)), .012, 4, 'rail'); [A.lathe([(.03, 0), (.06, -.05), (.06, -.14), (0, -.19)], s*l*t, yy-.04, z(yy), 'y', 8, 'black') for t in (.4, .7, .97)]
    [A.lathe([(.1, 0), (.14, .1), (.14, .3), (0, .4)], x, yy, z(47)+.1, 'y', 10, 'dark') for x, yy in ((0, 48.3), (.3, 47.5), (-.3, 47.5))]; A.rod((-.35, 47.5, z(47)+.1), (.35, 47.5, z(47)+.1), .03, 5, 'black')
    c = Vector((0, 34.2, z(34)-1.5)); D = [c+Vector(v) for v in ((0, 1.25, 0), (.95, 0, 0), (0, -1.25, 0), (-.95, 0, 0))]; [A.beam(tuple(a), tuple(b), .09, .09, 'grey') for a, b in zip(D, D[1:]+D[:1])]; A.rod(tuple(D[0]), tuple(D[2]), .04, 6, 'grey'); A.rod(tuple(D[1]), tuple(D[3]), .04, 6, 'grey'); A.tube([tuple(D[2]-Vector((0, 1.2, -.9))), tuple(D[2]), tuple(D[0]), tuple(D[0]+Vector((0, 1.0, 0)))], .04, 6, 'grey'); A.rod((0, 35.3, z(35)), tuple(D[0]), .04, 6, 'grey'); A.rod((0, 32.6, z(33)), tuple(D[2]), .04, 6, 'grey')
    fn.lattice(A, (.0, 25.0, z(25)-1.0), (.0, 28.2, z(28)-.75), .3, .3, 5, .025, .016, ladder=False)
    # the derrick
    a, e = Vector((0, 11.8, -33.9)), Vector((0, 34.4, -25.6)); A.box(.9, .8, 1.0, 0, 11.7, -34.3, .06, 'grey'); A.lathe([(.2, -.6), (.2, .6), (0, .6)], 0, 11.85, -33.9, 'x', 14, 'dark'); A.tube([tuple(a), tuple(a.lerp(e, .5)), tuple(e)], .3, 20, 'grey'); [A.tube([tuple(a.lerp(e, t)), tuple(a.lerp(e, t+.006))], .325, 20, 'grey') for t in (.15, .33, .5, .68, .85)]; A.box(.5, 1.0, .5, *tuple(e), .08, 'grey', RX(.35)); A.lathe([(.28, -.35), (.28, .35), (0, .35)], e.x, e.y+.4, e.z+.1, 'x', 20, 'dark')
    [A.rod((q*.3, 28.4, z(28)+1.1), tuple(e+Vector((q*.2, .3, 0))), .016, 4, 'rail') for q in (-1, 1)]; fn.block(A, 0, e.y-1.0, e.z+.35, .2); A.rod((0, e.y-.4, e.z+.35), (0, e.y-2.4, e.z+.35), .016, 4, 'rail'); fn.hook(A, 0, e.y-2.4, e.z+.35); [A.rod((q*.1, e.y-.6, e.z+.1), (q*.12, 13.0, -33.4), .012, 4, 'rail') for q in (-1, 1)]


# ---- the deck for her aeroplanes ---------------------------------------------------------------------------------------------------------------------------------------------------
CATP = (13.9, 8.35, -26.4)
LINO = [(0, -33.6), (3.6, -33.6), (6.0, -31.8), (8.2, -31.2), (11.6, -30.2), (12.4, -24.0), (12.6, -19.5), (12.4, -12.4), (9.6, -8.9), (0, -8.9)]
def trolley(A, x, v, z, yaw=0.0):
    with A.at(T(x, v, z) @ RY(yaw)):
        [A.beam((e, .24, -1.5), (e, .24, 1.5), .1, .14, 'grey') for e in (-.5, .5)]; [A.beam((-.5, .24, e), (.5, .24, e), .09, .1, 'grey') for e in (-1.2, 0, 1.2)]; [A.lathe([(.13, -.05), (.13, .05), (0, .06)], e, .13, c, 'x', 12, 'dark') for e in (-.5, .5) for c in (-1.1, 1.1)]; [A.beam((e*.5, .3, c), (e*.2, 1.35, c*.35), .06, .08, 'grey') for e in (-1, 1) for c in (-1.2, 1.2)]; A.beam((0, 1.35, -.5), (0, 1.35, .5), .5, .1, 'grey'); [A.rod((e*.5, .3, c*-1), (e*.2, 1.3, c*.4), .025, 4, 'grey') for e in (-1, 1) for c in (-1.2, 1.2)]
def aircraft_deck(out):
    """Brown linoleum in brass strips between her funnel and her after tower: rails down either side and across, a turntable where they meet, trolleys; a catapult's column at each edge; the rack of folded wings before her funnel's house."""
    A = P('Aircraft_Deck'); A.crease = 34; out.append(A); v = Y+.19; f = mirror(LINO); A.prism(f, Y-.05, v, 'lino', bottom=False); A.tube([(x, v, z) for x, z in f], .035, 5, 'brass', closed=True)
    hw = lambda z: next(lerp(a[0], b[0], (z-a[1])/((b[1]-a[1]) or 1)) for a, b in zip(LINO[1:-1], LINO[2:]) if min(a[1], b[1])-1e-6 <= z <= max(a[1], b[1])+1e-6)
    for z in run_(-33.2, -9.3, .62): w = hw(z)-.05; A.cube(2*w, .012, .035, 0, v+.004, z, 'brass')
    for s in (1, -1):
        for e in (-.5, .5): A.tube([(s*7.2+e, v+.04, z) for z in (-29.6, -20, -10.2)], .045, 4, 'grey'); A.tube([(s*1.1, v+.04, -22.3+e), (s*12.0, v+.04, -22.3+e)], .045, 4, 'grey'); A.tube([(s*1.1, v+.04, -13.2+e), (s*6.2, v+.04, -13.2+e)], .045, 4, 'grey') if s > 0 else None
        A.lathe([(1.5, 0), (1.5, .06), (1.35, .09), (0, .09)], s*7.2, v, -22.3, 'y', 44, 'grey'); A.ring(1.1, .035, s*7.2, v+.09, -22.3, 'y', 44, 5, 'dark')
        x, h, z = CATP; b = FC(z); h -= b; A.lathe([(1.35, -.1), (1.35, .08), (1.1, .2), (1.02, h-.32), (1.2, h-.2), (1.2, h), (0, h)], s*x, b, z, 'y', 48, 'grey'); A.bolts(26, 1.24, s*x, b+.08, z, r=.026); trolley(A, s*7.2, v+.02, -27.0, .0); trolley(A, s*7.2 if s < 0 else 3.4, v+.02, -17.4 if s < 0 else -13.2, 0 if s < 0 else pi/2)
        A.locker(s*10.6, Y, -10.6, 1.2, .8, .5, 0, 'grey'); fn.wire_reel(A, s*3.6, v, -10.4, pi/2); lines_on(A, S_([(12.9, -24.6), (12.9, -28.4)], s), lambda x, z: Y, every=1.2) if False else None
    A.lathe([(1.5, 0), (1.5, .06), (1.35, .09), (0, .09)], 0, v, -22.3, 'y', 44, 'grey'); A.ring(1.1, .035, 0, v+.09, -22.3, 'y', 44, 5, 'dark')
    # the rack her seaplanes' wings are stowed in
    with A.at(T(-5.9, v, -12.6) @ RY(.35)):
        for x in (-2.0, 0, 2.0): [A.rod((x, 0, z), (x, 2.5, z), .05, 6, 'grey') for z in (-.5, .5)]; [A.rod((x, y, -.5), (x, y, .5), .035, 5, 'grey') for y in (.3, 2.5)]
        [A.rod((-2.0, y, z), (2.0, y, z), .04, 6, 'grey') for y in (.3, 1.4, 2.5) for z in (-.5, .5)]; [A.plate([(-1.9, .0), (1.7, .0), (1.95, .5), (1.95, 1.5), (1.6, 1.9), (-1.9, 1.9)], .11, m=T(0, .45, z), c=.03, mat='grey') for z in (-.28, 0, .28)]


# ---- her boats --------------------------------------------------------------------------------------------------------------------------------------------------------------------------
def boats(out):
    A = P('Boats'); out.append(A); v = Y+.19
    fn.chocks(A, 7.0, v, -14.9, 12.6, 3.0, 1.5, -.3, .6); fn.open_boat(A, 7.0, v+.6, -14.9, 12.6, 3.0, 1.5, -.3, power=True, oars=False)
    import tosa as tz
    with A.at(T(.7, v, -31.6) @ RY(1.87)): tz.steam_pinnace(A, 0, 0, 0, 13.4, 2.9, 1.5)
    for e in (-.55, .55):                                                                   # a pair of floats on their cradle before her
        with A.at(T(-1.9+.2*e, v+.75, -28.6+e) @ RY(1.87)): A.loft([[(r*math.cos(a), r*1.05*math.sin(a)+up, z) for a in [2*pi*i/18 for i in range(18)]] for z, r, up in ((-3.6, .03, .15), (-3.0, .2, .1), (-1.6, .36, .02), (0, .42, 0), (1.8, .4, .03), (2.8, .27, .1), (3.3, .06, .2))], 'grey', caps=True); [A.beam((-.5, -.55, z), (.5, -.55, z), .12, .22, 'grey') for z in (-1.7, 1.5)]; [A.rod((q*.35, -.75, z), (q*.3, -.2, z), .05, 5, 'grey') for q in (-1, 1) for z in (-1.7, 1.5)]
    for s in (1, -1):
        x, z = 11.0, -63.6; b = MD(x, z); fn.chocks(A, s*x, b, z, 9.0, 2.35, .95, s*.08, .5); fn.open_boat(A, s*x, b+.5, z, 9.0, 2.35, .95, s*.08); [fn.davit(A, s, s*(L.half(z+e, 3)-.35), L.main_y(z)-.05, z+e, 1.9, 4.0, foot=None) for e in (-3.4, 3.4)]
        x, z = 11.9, -74.6; A.box(.9, .22, 4.2, s*x, MD(x, z)+.22, z, .03, 'wood'); [A.cube(.95, .05, .12, s*x, MD(x, z)+.34, z-1.9+.38*k, 'wood') for k in range(11)]


def rigging(out):
    w = P('Rigging'); out.append(w); M_ = lambda y: MZ-.008*(y-13.5)
    def aerial(A, B, sag=1.0, n=14, ins=(.05, .95)):
        A, B = Vector(A), Vector(B); pt = lambda t: A+(B-A)*t-Vector((0, 4*sag*t*(1-t), 0)); w.tube([pt(i/n) for i in range(n+1)], .013, 4, 'rail')
        for t in ins: c = pt(t); w.push(T(*c) @ RX(pi/2)); w.lathe([(0, -.28), (.055, -.22), (.035, -.12), (.055, -.03), (.035, .05), (.055, .14), (0, .28)], ax='y', seg=8, mat='dark'); w.pop()
    for s in (1, -1):
        for x0, x1 in ((7.3, 5.6), (5.0, 3.6)): aerial((s*x0, 34.82, 24.5), (s*x1, 35.86, M_(36)), 1.3)
        aerial((s*3.9, 41.2, M_(41)), (s*.8, 10.2, -121.0), 1.4); aerial((s*5.4, 35.9, M_(36)), (s*1.6, MD(0, -118)+1.2, -121.6), 1.4); aerial((s*5.0, 34.8, 24.6), (s*.9, FC(120)+5.0, 122.4), 1.6)
        for t in (.3, .41, .52, .63, .74, .85): x, z = lerp(2.3, 10.45, t), lerp(25.0, 20.4, t); w.rod((s*x, 31.2, z), (s*(5.0+1.6*t), 26.5, 21.5-2.2*t), .009, 3, 'rail')
        w.rod((s*.3, 29.3, M_(29)-.3), (s*9.2, U(9, -50), -52.4), .016, 4, 'rail'); w.rod((s*.3, 29.3, M_(29)+.2), (s*12.4, U(12, -36), -36.8), .016, 4, 'rail'); w.rod((s*.05, 41.0, M_(41)), (s*5.4, 28.4, M_(28)), .012, 4, 'rail'); w.rod((s*.05, 47.0, M_(47)), (s*5.5, 35.95, M_(36)), .012, 4, 'rail')
        for x in (3.2, 5.0): w.rod((s*x, 28.25, M_(28)), (s*(x*.45+.6), RT+.1, -37.0), .009, 3, 'rail')
    b = FC(122)+6.4; w.tube([(0, lerp(39.6, b, t)-4.0*t*(1-t), lerp(25.0, 123.4, t)) for t in (0, .25, .5, .75, 1)], .012, 4, 'rail'); w.tube([(0, lerp(47.6, 40.6, t)-4.0*t*(1-t), lerp(M_(47), 23.7, t)) for t in (0, .25, .5, .75, 1)], .012, 4, 'rail')
