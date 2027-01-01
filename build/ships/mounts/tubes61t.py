"""61 cm triple torpedo tubes, Type 90, as the Fubuki and Hatsuharu classes carried them: three of tubes61.py's barrels in the same shield, a tube narrower. The outside only."""
import tubes61 as T
SPEC = T.spec(3, '61 cm triple torpedo tubes, Type 90', view=.96, ortho=11.4)
def build(): return T.mount(3, SPEC)
