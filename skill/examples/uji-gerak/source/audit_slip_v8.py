import bpy,math,json
s=bpy.context.scene
shoes=[o for o in s.objects if 'planted shoe' in o.name];prev={};diffs=[]
for frame in range(1,181):
 s.frame_set(frame);bpy.context.view_layer.update();orig=(frame+1)/2
 for shoe in shoes:
  idx=0 if shoe.name.startswith('Dimas') else 1;side=-1 if shoe.name.endswith('-1') else 1;offset=(0 if side==-1 else 15)+(6 if idx else 0);phase=(orig+offset)%30;contact=phase<18
  p=shoe.matrix_world.translation.copy()
  if contact and shoe.name in prev and prev[shoe.name][0]:diffs.append((p-prev[shoe.name][1]).length)
  prev[shoe.name]=(contact,p)
print('max stance displacement between 60fps frames:',max(diffs) if diffs else None,'samples',len(diffs))
