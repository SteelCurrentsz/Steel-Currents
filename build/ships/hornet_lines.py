"""USS Hornet's lines: the moulded offsets of the Yorktowns she was built to (enterprise_lines.py), without the
blister her sister was given in 1943."""
import importlib.util, os

_s = importlib.util.spec_from_file_location('yorktown_lines', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'enterprise_lines.py')); Y_ = importlib.util.module_from_spec(_s); _s.loader.exec_module(Y_)
Y_.blister = lambda f, h: 0
STATIONS, STERN = Y_.STATIONS, Y_.STERN
L = Y_.Broken({f: Y_.section(f) for f in Y_.FR}, keel=Y_.KEEL, deck=Y_.UPPER, main=Y_.MAIN, brk=Y_.BRK, stem=Y_.STEM, stern=Y_.END, plan=Y_.PLAN, space=1.2192, f0=98.44, base=-8.35, k0=(.4, 24.3), bar=.09, camber=.0)
