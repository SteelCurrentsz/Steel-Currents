"""25 mm/60 Type 96 twin, open: the open mounting for two guns (jp25.py). The outside only."""
from jp25 import *
SPEC = spec(2, "25 mm/60 Type 96 twin, open", 1.06)
def build(): return multi(SPEC, (-.15, .15))
