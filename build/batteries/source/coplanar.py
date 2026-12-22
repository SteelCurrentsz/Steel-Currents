"""python3 coplanar.py <name...>: faces of two pieces in one plane, before and after kit.settle."""
import sys,importlib,bpy,kit
for n in sys.argv[1:]:
    for p in importlib.import_module(n).build()[0]:
        kit.turn_out(p); L,_=kit.fights(p); a=sum(l[0] for l in L)*1e4; W=[tuple(v) for v in p.V]; kit.settle(p); far=max(range(len(W)),key=lambda i:max(abs(x-y) for x,y in zip(W[i],p.V[i]))); M,_=kit.fights(p); M.sort(key=lambda l:-l[0])
        print('PLANES',n,p.name,len(L),'faces',round(a),'cm2 | furthest moved mm',round(1000*max(abs(x-y) for x,y in zip(W[far],p.V[far])),1),[round(c,3) for c in W[far]],'->',len(M),round(sum(l[0] for l in M)*1e4,1),[(round(l[0]*1e4,1),[round(c,3) for c in l[5]],[round(c,2) for c in l[4]]) for l in M[:4]],flush=True)
