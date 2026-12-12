"""Conservative Blender AABB audit. Only objects explicitly tagged audit_grounded.
Does not prove contact or mesh collision. See report limitations."""
import bpy,json,sys,os,argparse
from mathutils import Vector
p=argparse.ArgumentParser();p.add_argument('--output',default='audit.json');p.add_argument('--ground',type=float,default=0.0);p.add_argument('--step',type=int,default=1);a=p.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])
s=bpy.context.scene; findings=[]; tested=0; marked=[o for o in s.objects if o.get('audit_grounded',False)]
for f in range(s.frame_start,s.frame_end+1,max(1,a.step)):
 s.frame_set(f);deps=bpy.context.evaluated_depsgraph_get()
 for o in marked:
  if o.type!='MESH':continue
  ev=o.evaluated_get(deps); low=min((ev.matrix_world @ Vector(c)).z for c in ev.bound_box);tested+=1
  if low < a.ground-.01:findings.append({'frame':f,'object':o.name,'kind':'below_ground_aabb','min_z':round(low,4)})
  if low > a.ground+.03:findings.append({'frame':f,'object':o.name,'kind':'above_ground_aabb','min_z':round(low,4)})
report={'status':'NEEDS_MANUAL_REVIEW','frames':[s.frame_start,s.frame_end],'step':a.step,'marked_objects':[o.name for o in marked],'checks':tested,'findings':findings,'limitations':['Only meshes with custom property audit_grounded=true are checked.','World-Z flat ground assumption; AABB is conservative and cannot identify true mesh contact.','Does not test collision, intentional intersections, camera boundaries, audio, or visual quality.','Human review and appropriate mesh/rig checks are required.']}
os.makedirs(os.path.dirname(os.path.abspath(a.output)),exist_ok=True)
with open(a.output,'w') as f:json.dump(report,f,indent=2)
print('AUDIT_WRITTEN',a.output,report['status'],'checks',tested)
