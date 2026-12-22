import bpy,sys,importlib,finish
n=sys.argv[1]; bpy.ops.wm.open_mainfile(filepath=f'{finish.OUT}/{n}.blend'); finish.export({p.name:bpy.data.objects[p.name] for p in importlib.import_module(n).build()[0]},n); print('OK',n)
