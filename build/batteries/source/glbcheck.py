import bpy,sys,finish as f,kit,importlib
from PIL import Image
# the exported file itself, opened fresh and photographed
for n in sys.argv[1:]:
    f.reset(); bpy.ops.import_scene.gltf(filepath=f'{f.OUT}/{n}.glb'); s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'
    mod=importlib.import_module(n); M=[o for o in bpy.data.objects if o.type=='MESH']; t=sum(len(p.vertices)-2 for o in M for p in o.data.polygons); print('GLB',n,len(M),'meshes',t,'tris',[o.name for o in M][:8],[tuple(i.size) for i in bpy.data.images if i.size[0]])
    f.stage(**mod.INFO.get('stage',{})); e,l,fl,*g=mod.VIEWS[0]; f.shoot(f'{f.OUT}/{n}_g.jpg',e,l,fl,800,500,8)
