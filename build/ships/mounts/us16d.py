"""16-inch/50 twin turret of the Louisiana, a Montana rearmed on paper and never built: the Iowa's three-gun turret (turret16mk7.py, traced) drawn in to two guns on a narrower ring. The outside only."""
from us16q import *
H = house(f=(3.66, 4.92, 3.95)); GX = (-1.86, 1.86)
SPEC = dict(I7.SPEC, name='16-inch/50 Mark 7, twin (Louisiana, never built)', barrel_count=2, spacing=1.86, view=3.7, ortho=31, mz=2.6)
def build(): return build3(SPEC, H, T0, GX, PROF, (.80, .96, 2.50), (.92, 1.02, 2.46), .86, ((5.47, .522, .05, .008), (8.66, .407, .05, .007)), (3.66, .600), L, (-3.2, 0, 3.2), ((1.35, 2.02, 1), (-1.05, 1.42, .95)), (-8.35, -5.97, .16, 1.50, 2.25), cr=1.9, ring_=4.78, kx=.76)
