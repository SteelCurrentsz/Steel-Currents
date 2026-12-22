import bpy
import sys,importlib
class F:
    def material(s,*a,**k): return a[0]
for n in sys.argv[1:]:
    m=importlib.import_module(n); P,_=m.build(); have=set(m.paints(F())); print(n,'missing',sorted({x for p in P for x in p.mats}-have),'unused',sorted(have-{x for p in P for x in p.mats}))
