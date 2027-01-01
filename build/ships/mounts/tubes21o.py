"""The open Mark 14 quintuple torpedo tubes: tubes21.py without the blast hood, the trainer's station in its place."""
import tubes21 as T
SPEC = dict(T.SPEC, name='21-inch quintuple torpedo tubes, Mark 14')
def build(): return T.mount(False)
