# (Remodeled)
"""Steel Currents: Naval Battles. The heavy cruiser Maya as she came out of Yokosuka in April 1944, an anti-aircraft
cruiser: eight 20.3 cm in four twins, her third turret landed; six twin 12.7 cm; thirteen triple and twenty-seven
single 25 mm; four quadruple banks of 61 cm tubes.

She is the Takao's sister: what the two share is read out of takao.py, which was traced off the owner's pictures, with
her own numbers put in; her own upperworks are in maya_up.py. Metres: x to port, z ahead of her middle, y over her
waterline."""
import os, types
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'takao.py'); _s = open(_p).read()
def _r(a, b, n=1):
    global _s; assert _s.count(a) == n, (_s.count(a), a); _s = _s.replace(a, b)
_r('import takao_up as up\n', 'import maya_up as up\n'); _r('(43.0, U(0, 43.0)+.4), ', ''); _r('if i != 3 else 6.3', 'if i != 2 else 6.3'); _r('if i in (1, 3): F.lathe', 'if i in (1, 2): F.lathe')
# what stood on her deck where the high-angle twins are
_r('(41.2, 7.4, .3, .9), (37.8, 6.3, .3, .9), (35.6, 3.2, .32, .95)', '(34.2, 8.0, .3, .9), (35.4, 5.2, .3, .9)'); _r('cowl(F, sg*4.9, U(4.9, 36.2), 36.2, 0, .3, 1.5); ', 'cowl(F, sg*4.9, U(4.9, 46.0), 46.0, 0, .3, 1.5); '); _r('(4.6, 38.2, .85, 1.2)', '(6.0, 34.0, .85, 1.2)'); _r('(7.9, 39.6, 1.3), ', '')
_r('A2 = [(*up.FP[:2], up.FP[2], 1.57), (*up.AP[:2], up.AP[2], 1.57), (up.CU[0], up.CU[1], up.CU[2], 1.75)]', 'A2 = []')
_r("A3 = [(*up.TUB[:2], up.TUB[2], .9), (6.6, up.LH, -3.35, 1.57), (3.1, None, -84.0, 2.4)]", "A3 = [(up.TR[1][0], up.TR[1][1], up.TR[1][2], .25), (*up.TUB[:2], up.TUB[2], .9), (*up.FP[:2], up.FP[2], 1.57), (6.6, up.LH, -3.35, 1.57), (*up.AP[:2], up.AP[2], 1.57), (up.CU[0], up.CU[1], up.CU[2], 1.75)]")
_r('(4.9, None, 36.6, .6), ', ''); _r('(5.3, None, -69.6, 2.2), ', ''); _r("for z, r in ((1, 1),)", "") if False else None
_r("for sg, s in ((1, 'P'), (-1, 'S')):\n    for i, z in enumerate(SZ): SEATS.append(('h127t', f'High_{s}{i+1}', sg*SX, SD+.03, z, sg*pi/2))", "for sg, s in ((1, 'P'), (-1, 'S')):\n    SEATS.append(('h127t', f'High_{s}1', sg*up.HX, up.Y3()+.03, up.HZ, sg*1.2))\n    for i, z in enumerate(SZ): SEATS.append(('h127t', f'High_{s}{i+2}', sg*SX, SD+.03, z, sg*pi/2))")
_r("SHEET = {'main'", "SEATS += [('aa25t', 'Triple25_C', *up.TR[0][:2], up.TR[0][2], 0), ('aa25s', 'Single25_C', 0, U(0, -88.4)+.03, -88.4, pi)]\nSHEET = {'main'")
_i, _j = _s.index("    ('aa25d', '25 mm Type 96 twin'"), _s.index("VIEWS = {"); _s = _s[:_i]+"""    ('aa25t', '25 mm Type 96 triple', 25, .16, 3000, 'aa', (-.175, 1.396), ['Thirteen triples: three on the stepped decks before her bridge, two on its shoulders, six on the platforms and', 'houses abreast her funnels, two in the cups by her after director.']),
    ('aa25s', '25 mm Type 96 single', 25, .16, 2500, 'aa25s', (-.175, 1.396), ['And twenty-seven singles along her weather decks.'])]}
"""+_s[_j:]
_r('barbettes, up.tower,', 'barbettes, up.gun_decks, up.tower,')
exec(compile(_s, _p, 'exec'), globals())
