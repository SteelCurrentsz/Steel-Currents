"""The Mark 41's four modules in one coaming, thirty-two cells, on a low house with a walkway round it (vls8.py draws the module)."""
from vls8 import *
SPEC = spec(2, 2, .62, 2.35, 'Mark 41 vertical launcher, thirty-two cells', 10.4)
def build(): return deckhouse(2, 2, .62, False, SPEC)
