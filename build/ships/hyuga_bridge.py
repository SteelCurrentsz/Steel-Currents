"""Steel Currents: Naval Battles. The pagoda of the Hyuga after her conversion of 1943: her sister's (ise_bridge.py), with a
triple 25 mm in the walled platform on her conning tower where the rangefinder stood, triples for twins on the pagoda itself
and two more pairs, abaft her side lights and on the yards' deck, and the horns of a Type 22 either side of the yards."""
import os, types
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ise_bridge.py'); _s = open(_p).read()
assert _s.count('LATE = False ') == 1; _s = _s.replace('LATE = False ', 'LATE = True ')
_m = types.ModuleType('ise_bridge_for_hyuga'); _m.__file__ = _p; exec(compile(_s, _p, 'exec'), _m.__dict__)
globals().update({k: v for k, v in _m.__dict__.items() if not k.startswith('__')})
