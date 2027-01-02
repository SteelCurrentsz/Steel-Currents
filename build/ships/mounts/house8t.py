"""The Pensacola's two-gun house: house8.py says what it is drawn from."""
from house8 import *
import house8 as A
SPEC = dict(A.BASE, name='8-inch/55 twin gun house (Pensacola class)', barrel_count=2)
def build(): return shape(SPEC, 2.61, 2)
