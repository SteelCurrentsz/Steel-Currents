"""5-inch/54 twin, Mark 41, ordered for the Montanas and stopped with them: the Midways' single mount (us54.py, traced) drawn out for two guns, as wide as the twin 5-inch/38. No photograph of one exists. The outside only."""
from us54 import *
import us54 as S1
SPEC = dict(S1.SPEC, name='5-inch/54 twin, enclosed (Mark 41, never finished)', barrel_count=2, spacing=.92, mz=1.8, ortho=11.5)
def build(): return build54(SPEC, 86*I, 1.05, (-.92, .92), 11*I, 2.02)
