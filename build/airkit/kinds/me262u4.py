"""Messerschmitt Me 262 A-1a/U4: the one fifty-millimetre standing two metres out of her nose for shooting at bombers."""
from kinds import me262 as base
from kinds.me262 import *
def build(p): base.build(p, u4=True)
class Paint(base.Paint): big = True; UP = hx(0x565b46); UP2 = hx(0x434b36)
