"""Steel Currents: Naval Battles. The Nimitz's flight deck as it is painted, and her four lifts, for client/js/render/supercarrier.js.

  python3 build/ships/nimitz_deck.py [picture.png]

Her outline and her lift wells are nimitz.py's own; the paint is laid out off photographs of her from overhead (superdeck.py). Writes client/js/render/nimitzDeck.data.js."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from superdeck import *
import nimitz as N

CL = lambda z: -4+.1593*(z+158); D = Deck(N.B, -168.0, 336.0, -38.5, 80.0, 68, CL)
CATS = [((-5.2, 72), (-5.2, 164)), ((6.4, 74), (6.4, 164.6)), ((21.8, -6), (31.4, 82)), ((31.2, -12), (35.6, 60))]
RUNS = [[(-20, 26), (-12, 34), (-5.2, 50), (-5.2, 70)], [(-20, -20), (-9, -2), (2, 30), (6.4, 70)], [(-20, -99), (-10, -86), (-6, -40), (-9, 20)], [(20, -104), (4, -90), (-6, -60)], [(CL(20)-4, 20), (4, 34), (-14, 26)]]
D.ground(CATS, RUNS); D.strip(-160.5, 58, 12.0, (-111.5, -99.0, -86.5, -74.0), (-158, 40), 7)
for i, (a, b) in enumerate(CATS): D.catapult(a, b, 13.5 if i < 2 else 12.5, i+1)
D.lay(D.text('68', .6, 153.6, 7.6, 90)*D.wear, WH); D.paint(lambda d: [D.line(d, [(-16.5, 158), (-9, 164.8)], .3), D.line(d, [(18, 158), (10.4, 164.8)], .3)], WH)
for x, z, n in ((0, 2, '1'), (CL(-28)+0, -28, '4'), (CL(-54), -54, '5'), (CL(18), 18, '3'), (-2.4, 30, '2'), (-14.6, -124, '7'), (CL(-134), -134, '8')): D.heli(x, z, n)
# the lines her aircraft are led along to her bow, the parking line down her starboard side, places abreast the island and on the bow
D.paint(lambda d: [D.dashes(d, q, .2, 2.4, 1.6) for q in ([(-19, 26), (-12, 34), (-5.2, 50), (-5.2, 66)], [(-19, -20), (-8, 0), (2, 34), (6.4, 66)], [(-19, -99), (-10, -84), (-7, -40), (-8, 0)], [(19, -104), (6, -96), (-6, -70)])], YE)
D.paint(lambda d: D.line(d, [(-9.4, 108), (-12.4, 70), (-13.4, 44)], .22), WH); D.paint(lambda d: D.line(d, [(-14.8, -10), (-14.2, -82)], .22), WH)
for i in range(6): z = 116-i*8.4; D.paint(lambda d: (D.line(d, [(-19.8, z), (-12.0, z+5.4)], .15), D.line(d, [(-20.2, z-.8), (-19.4, z+.8)], .15)), YE, .9)
for i in range(6): z = -28-i*9.4; D.paint(lambda d: (D.line(d, [(-24.6, z), (-16.4, z+5.6)], .15), D.line(d, [(-25.0, z-.8), (-24.2, z+.8)], .15)), YE, .9)
D.lifts(); D.fittings(lambda x, z: not (x < 0 and -88 < z < -34), [(-14, 60), (14, 66), (-3, 40), (8, 14), (-9, -92), (-22, -124), (1, 60), (-14, 100), (15, 104), (33, -30), (32, -60), (24, -84), (-15, -140), (12, 128), (-12, 130)], [(-12.6, 88, 1.6, 3.6), (-21.4, 2.4, 1.6, 3.4), (-20.6, -128, 1.6, 3.2), (13.2, 92, 1.5, 3.2)])
D.write('nimitzDeck.data.js', "the Nimitz's", 'nimitz_deck.py', sys.argv[1] if len(sys.argv) > 1 else None)
