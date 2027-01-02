"""25 mm/60 Type 96 triple, open: the open mounting for three guns (jp25.py). The outside only."""
from jp25 import *
SPEC = spec(3, "25 mm/60 Type 96 triple, open", 1.06)
def build(): return multi(SPEC, (-.29, 0, .29))
