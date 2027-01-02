"""14-inch/50 triple turret of the New Mexico, Mississippi and Idaho, traced: the camera worked out for the photograph of USS New Mexico's forward turrets from her port bow in 1919 (the muzzles land within a pixel), lengths and heights off
the Bureau of Ordnance's catalogue sheet; the floats, their ropes, the ports' bolted frames and the awning rolled along the roof's edge off the same photograph. The outside only."""
from usold import *
F0 = .12; H1 = F0+2.89; GX = (-1.64, 0, 1.64); T0 = V((0, 2.82, F0+.99)); L = 13.02
H = House3([(3.28, 4.72), (5.19, -1.10), (3.30, -8.36)], [(2.76, 2.64), (3.90, -1.85), (2.30, -8.36)], .0, F0, H1, F0, -7.0, lip=.16, drop=.59, yb=-7.9)
SPEC = dict(name='14-inch/50 Mark 4, triple (New Mexico class)', category='Main battery', caliber_mm=356, bore_length_m=17.78, barrel_count=3, spacing=1.64, trunnion=tuple(T0), muzzle=L, recoil=1.12, elev=(-2, 30), traverse=(-150, 150),
            view=3.3, centre=(-.3, 4.7, 1.8), ortho=30, side=(0, 2.4, 1.3), hero=(-6.2, 6.6, 2.6), hero2=(5.8, 6.4, 3.0), rear=(-5.0, -7.4, 3.0), show=10, clear_r=0, gap=.02, mz=3.0)
PROF = [(.42, .50), (.43, .55), (.44, 1.30), (.505, 1.55), (.510, 1.60), (.512, 3.70), (.505, 3.75), (.488, 3.78), (.470, 4.80), (.450, 5.30), (.444, 5.34), (.425, 5.37), (.380, 7.40), (.335, 9.60), (.300, 11.6), (.284, L-.10), (.276, L-.04), (.262, L)]
def dress(h, H, hi):
    """The awning rolled up and lashed along the front of the roof."""
    k = 60 if hi else 14; y = H.head[0][1]-.20; x1 = H.head[0][0]-.05; P = [V((lerp(-x1, x1, i/k), y+.02*math.sin(i*.9), H.rz(y)+.10+.014*math.sin(i*1.7))) for i in range(k+1)]; rr = lambda i: .105+.016*math.sin(i*2.3)+.012*math.sin(i*.8)
    sec = 12 if hi else 6; vs = [p+V((0, math.cos(a)*rr(i), math.sin(a)*rr(i)*.9)) for i, p in enumerate(P) for a in [2*pi*j/sec+.25*i for j in range(sec)]]; h.add(vs, [(i*sec+j, i*sec+(j+1) % sec, (i+1)*sec+(j+1) % sec, (i+1)*sec+j) for i in range(k) for j in range(sec)]+[tuple(range(sec))[::-1], tuple(k*sec+j for j in range(sec))], 'cover')
    if hi: [h.tube([V((x, y+.118*math.cos(a), H.rz(y)+.10+.118*math.sin(a))) for a in [2*pi*j/10 for j in range(10)]], .010, 4, 'dark', closed=True) for x in [lerp(-x1+.1, x1-.1, i/22) for i in range(23)]]
def build():
    return turret(SPEC, H, GX, PROF, (.63, .735, 1.70), L, .178, hoops=((3.74, .508, .035, .007), (5.32, .447, .03, .006)), seams=(.7, -1.1, -2.9, -4.7, -6.5), arms=(-6.07, F0+2.28, 5.50, .27, (.62, .62, .62)),
                  floats=((1.45, 1.20, 3.0, 1.66, .25), (-3.3, 1.32, 2.55, 1.35, .22)), rope=True, collar_=(1.95, .535), lugs=((2.5, 1.2), (2.8, -2.1), (1.9, -7.2)), vents=((1.3, -7.1, .20),), hatches=((2.0, -3.8),), scopes=((1.0, 1.35), (-2.7, -.9), (2.7, -.9)), rungs=-5.05, extra=dress)
