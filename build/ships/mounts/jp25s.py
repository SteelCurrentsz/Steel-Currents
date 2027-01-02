"""25 mm/60 Type 96 single: the open mounting for one gun on its post (jp25.py). The outside only."""
from jp25 import *
SPEC = spec(1, "25 mm/60 Type 96 single", 1.24, trunnion=(0, -.22, 1.24))
def build(): return single(SPEC)
