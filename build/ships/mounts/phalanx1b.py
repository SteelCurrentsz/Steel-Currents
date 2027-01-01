"""The later Phalanx, Mark 15 Block 1B: the camera on its cover's side, longer barrels in a latticed brace (phalanx.py draws the rest)."""
from phalanx import *
SPEC = spec('Phalanx, Mark 15 Block 1B', 2.02, (-20, 80))
def build(): return mount(True, SPEC)
