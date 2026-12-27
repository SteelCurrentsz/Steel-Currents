import sys,os,time,importlib; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import finish as f, kit, bpy, math
from mathutils import Matrix
name=sys.argv[1]; mode=sys.argv[2]; f.reset(); t0=time.time()
if mode=='shots':       # python3 run.py karl shots 03 [w h]: photograph the baked model again
    bpy.ops.wm.open_mainfile(filepath=f'{f.OUT}/{name}.blend'); s_=bpy.context.scene; s_.render.engine='CYCLES'; s_.cycles.device='CPU'
    mod=importlib.import_module(name); info=mod.INFO; obs=bpy.data.objects
    for n,a in info.get('elev',{}).items(): obs[n].rotation_euler=(math.radians(-a),0,0)
    for n,a in info.get('train',{}).items(): obs[n].rotation_euler=(0,0,math.radians(a))
    f.stage(**info.get('stage',{}))
    for i,(e,l,fl,*g) in enumerate(mod.VIEWS):
        if g: mod.pose(obs,g[0])
        if str(i) in sys.argv[3]: f.shoot(f'{f.OUT}/{name}{i}.jpg',e,l,fl,1600,1000,24)
    print('TIME',time.time()-t0); sys.exit()
mod=importlib.import_module(name); parts,info=mod.build(); obs=kit.realise(parts,{m:bpy.data.materials.new(m) for p in parts for m in p.mats} if mode=='clay' else {m:v for m,v in mod.paints(f).items()})
def pose(on=True):
    for n,a in info.get('elev',{}).items(): obs[n].rotation_euler=(math.radians(-a if on else 0),0,0)
    for n,a in info.get('train',{}).items(): obs[n].rotation_euler=(0,0,math.radians(a if on else 0))
T=kit.tris(parts); print('TRIS',sum(T.values()),T)
def copies():       # one mesh, many seats (rockets)
    for n,S in info.get('copies',{}).items():
        for i,p in enumerate(S):
            o=obs[n] if i==0 else obs[n].copy(); o.location=f.G2B@f.Vector(p)
            if i: bpy.context.scene.collection.objects.link(o); o.name=f'{n}_{i}'; obs[o.name]=o
def views(tag,spp,w,h,only=None):
    for i,(e,l,fl,*g) in enumerate(mod.VIEWS):
        if only and str(i) not in only: continue
        if g: mod.pose(obs,g[0])
        f.shoot(f'{f.OUT}/{tag}{i}.jpg',e,l,fl,w,h,spp)
if mode=='clay':
    pose(os.environ.get('LOW')!='1'); f.clay(obs); copies(); f.stage(**info.get('stage',{})); views(f'{name}_c',5,960,640,sys.argv[3] if len(sys.argv)>3 else None)
else:
    f.bake(obs,int(sys.argv[3]) if len(sys.argv)>3 else 2048,8,tag=name,alone=[p.name for p in parts if p.name in ('todt_base','osc_base','drum_ring','tow_base','lon_base','flak_base','gus_track')]); copies(); f.export(obs,name); print('BAKED',time.time()-t0)
    bpy.ops.wm.save_as_mainfile(filepath=f'{f.OUT}/{name}.blend')
    if mode=='bake': sys.exit()
    pose(); f.stage(**info.get('stage',{})); views(name,24,1600,1000)
if mode=='none': pass
print('TIME',time.time()-t0)
