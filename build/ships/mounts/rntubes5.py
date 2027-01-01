"""The quintuple 21-inch torpedo tubes, PR, of the British J, K and N class destroyers: the quadruple mounting's parts, five abreast (see rntubes.py)."""
from rntubes import *
SPEC = spec(5, '21-inch quintuple torpedo tubes, PR (J, K and N classes)', view=1.06)
def build(): return mount(5, SPEC)
