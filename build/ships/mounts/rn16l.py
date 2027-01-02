"""16-inch/45 triple turret, Mark II, of the Lion class battleships of 1938, laid down and never finished: on the lines of the King George V's turrets (rn14.py), whose makers and drawing office were the same, with three guns 2.44 m apart. The outside only."""
import rn14 as T
GX = (-2.44, 0, 2.44); L = 13.1
SPEC = dict(T.spec(3, '16-inch/45 Mark II, triple (Lion class, never built)'), caliber_mm=406, bore_length_m=18.3, muzzle=L, recoil=1.17, trunnion=(0, 2.85, 1.50), view=3.7, ortho=37)
A = T.House([(-8.85, 1.30, 1.05, 2.72), (-7.50, 4.55, 3.62, 2.76), (.25, 5.40, 4.45, 2.90)], (4.60, 4.72, 3.95, 2.74), GX, .70, .46, 1.38)
def prof(): return [(.55, .9), (.592, 1.06), (.588, 2.3), (.562, 5.20), (.540, 5.24), (.524, 5.28), (.455, 8.10), (.372, 11.0), (.342, L-.66), (.338, L-.56), (.366, L-.50), (.370, L-.48), (.370, L-.06), (.360, L)]
def build():
    return T.kgv(SPEC, A, GX, dict(ring=5.15, drum=(1.12, -78, 80), rf=(-3.75, -5.75, 6.25, 2.88, .92), step=(-2.95, 3.75), lines=(.95, -6.45), rungs=(-6.55,), hatches=((-3.1, -6.3, .24), (1.7, -7.1, .32)), peep=(-1.22, 1.22), domex=-1.22, prof=prof(), bore=.2032, hoops=((5.22, .552, .03, .012),)))
