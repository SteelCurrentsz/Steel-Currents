"""Steel Currents: Naval Battles. The Gerald R. Ford's flight deck as it is painted, and her three lifts, for client/js/render/supercarrier.js.

  python3 build/ships/ford_deck.py [picture.png]

Her outline and her lift wells are ford.py's own; the paint is laid out off photographs of her from overhead (superdeck.py). Writes client/js/render/fordDeck.data.js."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from superdeck import *
import ford as N

CL = lambda z: -4.5+.155*(z+158); D = Deck(N.B, -169.0, 339.0, -40.5, 83.0, 78, CL)
CATS = [((-13, 60), (-8.6, 160)), ((1.5, 60), (3.0, 160.6)), ((21.4, -14), (31.0, 78)), ((31.2, -20), (36.2, 58))]
RUNS = [[(-21, 11), (-17, 24), (-13, 40), (-13, 58)], [(-21, -64), (-9, -44), (-2, 10), (1.5, 56)], [(20.6, -107), (4, -92), (-6, -60)], [(-12, 26), (-24, 60), (-26, 72)]]
D.ground(CATS, RUNS); D.strip(-161.0, 58, 12.0, (-106.0, -92.0, -78.0), (-158, 40), 7)
for i, (a, b) in enumerate(CATS): D.catapult(a, b, 13.5 if i < 2 else 12.5, i+1)
D.lay(D.text('78', -2.7, 154.4, 6.6, 90)*D.wear, WH); D.paint(lambda d: [D.line(d, [(-15.0, 158), (-8, 166.4)], .3), D.line(d, [(12.6, 158), (7.4, 166.4)], .3)], WH)
for x, z, n in ((0, -10, '1'), (CL(-36), -36, '4'), (CL(-60), -60, '5'), (CL(10), 10, '3'), (-6.4, 22, '2'), (-14.6, -122, '6'), (CL(-134), -134, '7')): D.heli(x, z, n)
D.paint(lambda d: [D.dashes(d, q, .2, 2.4, 1.6) for q in ([(-20, 11), (-16, 26), (-13, 42), (-13, 54)], [(-20, -64), (-8, -46), (-2, 0), (1.5, 54)], [(20, -107), (6, -96), (-6, -66)])], YE)
D.paint(lambda d: D.line(d, [(-19.4, 108), (-22.4, 70), (-23.4, 40)], .22), WH); D.paint(lambda d: D.line(d, [(-15.4, -30), (-14.8, -112)], .22), WH)
for i in range(5): z = 62-i*8.4; D.paint(lambda d: (D.line(d, [(-34.8, z), (-26.0, z+5.4)], .15), D.line(d, [(-35.2, z-.8), (-34.4, z+.8)], .15)), YE, .9)
for i in range(5): z = -8-i*8.8; D.paint(lambda d: (D.line(d, [(-34.6, z), (-25.4, z+5.6)], .15), D.line(d, [(-35.0, z-.8), (-34.2, z+.8)], .15)), YE, .9)
for i in range(4): z = -118-i*8.6; D.paint(lambda d: (D.line(d, [(-34.0, z), (-25.0, z+5.6)], .15), D.line(d, [(-34.4, z-.8), (-33.6, z+.8)], .15)), YE, .9)
D.lifts(); D.fittings(lambda x, z: not (x < 0 and -118 < z < -78), [(-20, 60), (10, 66), (-8, 40), (8, 0), (-9, -100), (-22, -132), (1, 40), (-3, 100), (12, 104), (33, -34), (32, -70), (24, -88), (-12, -146), (9, 128), (-2, 124)], [(-28.8, 32.0, 1.8, 3.6), (-24.8, -28.0, 1.8, 3.4), (-20.6, -124, 1.6, 3.2)])
D.write('fordDeck.data.js', "the Gerald R. Ford's", 'ford_deck.py', sys.argv[1] if len(sys.argv) > 1 else None)
