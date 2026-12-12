import bpy,math,json,os
from mathutils import Vector
s=bpy.context.scene
# Source: normative gait descriptions: stance ~60%, alternating stance, brief double support.
# Video reference metadata found, but footage was inaccessible, so this is procedural and not motion capture.
navy=bpy.data.materials['Pants | indigo'];ivory=bpy.data.materials['Canvas shoes'];blue=bpy.data.materials['Umbrella | teal']
def cube(n,dim,mat,parent,bevel=.045):
 bpy.ops.mesh.primitive_cube_add(size=1);o=bpy.context.object;o.name=n;o.dimensions=dim;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
 mod=o.modifiers.new('Soft bevel','BEVEL');mod.width=bevel;mod.segments=3;o.modifiers.new('Normals','WEIGHTED_NORMAL');o.data.materials.append(mat);o.parent=parent;return o
roots=[bpy.data.objects['Dimas'],bpy.data.objects['Bu Rini']]
# Replace rigid one-piece legs with independently animated upper leg, shin and flat shoe.
for o in list(s.objects):
 if o.type=='MESH' and (o.name=='trouser' or o.name.startswith('trouser.') or o.name=='shoe' or o.name.startswith('shoe.') or o.name=='shoe stripe' or o.name.startswith('shoe stripe.')):
  bpy.data.objects.remove(o,do_unlink=True)
parts=[]
for idx,root in enumerate(roots):
 for side in (-1,1):
  upper=cube(f'{root.name} upper {side}',(.235,.245,1),navy,root)
  lower=cube(f'{root.name} shin {side}',(.22,.235,1),navy,root)
  foot=cube(f'{root.name} planted shoe {side}',(.27,.37,.16),ivory,root,.055)
  stripe=cube(f'{root.name} shoe stripe {side}',(.17,.018,.025),blue,foot,.008)
  stripe.location=(0,-.19,0)
  parts.append((idx,root,side,upper,lower,foot))
# Sample root transforms, including times around the start/end, to determine exact stance anchors.
rootdata={}
for f in range(-65,216):
 s.frame_set(f);bpy.context.view_layer.update()
 for root in roots:rootdata[(root.name,f)]=root.matrix_world.copy()
period=30;stance=18;support={};targets={}
def anchor(root,side,t):
 m=rootdata[(root.name,t)];hip=m@Vector((side*.17,0,0));return Vector((m.translation.x+.105,hip.y,.08))
def segment(ob,a,b):
 d=b-a;ob.location=(a+b)/2;ob.rotation_mode='QUATERNION';ob.rotation_quaternion=d.to_track_quat('Z','Y');ob.scale=(1,1,max(.05,d.length))
for f in range(1,151):
 s.frame_set(f);bpy.context.view_layer.update()
 for idx,root,side,upper,lower,foot in parts:
  # offset the second walker's stride so both do not march in synchrony.
  offset=(0 if side==-1 else 15)+(6 if idx else 0);u=f+offset;k=math.floor(u/period);phase=u-k*period;start=k*period-offset
  a=anchor(root,side,start);b=anchor(root,side,start+period)
  if phase<stance:world=a;contact=True
  else:
   t=(phase-stance)/(period-stance);ease=t*t*(3-2*t);world=a.lerp(b,ease);world.z=.08+.045*math.sin(math.pi*t);contact=False
  current=rootdata[(root.name,f)];local=current.inverted()@world
  # shoe faces local -Y, root turns it toward travel direction.
  foot.location=local;foot.rotation_euler=(0,0,0)
  hip=Vector((side*.17,0,.76));ankle=local+Vector((0,0,.10));mid=(hip+ankle)*.5
  d=(ankle-hip);distance=d.length
  # Two link lengths with knee bent gently in the forward (-Y) direction.
  bend=max(0,.325**2-(distance*.5)**2)**.5
  forward=Vector((0,-1,0));axis=d.normalized();perp=forward-axis*forward.dot(axis)
  if perp.length<.0001:perp=Vector((0,-1,0))
  knee=mid+perp.normalized()*min(bend,.095)
  segment(upper,hip,knee);segment(lower,knee,ankle)
  for obj in (upper,lower):
   for path in ('location','rotation_quaternion','scale'):obj.keyframe_insert(path,frame=f)
  foot.keyframe_insert('location',frame=f)
  support[(idx,side,f)]=contact;targets[(idx,side,f)]=tuple(world)
# Linear foot keys avoid interpolation overshoot between consecutive solved samples.
for idx,root,side,upper,lower,foot in parts:
 if foot.animation_data:
  for fc in foot.animation_data.action.fcurves:
   for key in fc.keyframe_points:key.interpolation='LINEAR'
# Audit stance slip, ground clearance and double support at every rendered frame.
max_slip=0.;max_ground_err=0.;no_support=[];penetration=[]
for f in range(1,151):
 s.frame_set(f);bpy.context.view_layer.update()
 for idx in (0,1):
  if not any(support[(idx,side,f)] for side in (-1,1)):no_support.append([f,idx])
 for idx,root,side,upper,lower,foot in parts:
  lowerz=min((foot.matrix_world@Vector(p)).z for p in foot.bound_box)
  if lowerz<-.002:penetration.append([f,foot.name,round(lowerz,5)])
  if support[(idx,side,f)]:
   max_ground_err=max(max_ground_err,abs(lowerz))
   if f>1 and support[(idx,side,f-1)]:
    now=foot.matrix_world.translation.copy();prev=Vector(targets[(idx,side,f-1)]);max_slip=max(max_slip,(now-prev).length)
report={'method':'one per-frame procedural foot target, stance 18/30 frames; cube bounding boxes, flat z=0','frames':150,'max_stance_frame_displacement_m':round(max_slip,6),'max_stance_ground_error_m':round(max_ground_err,6),'frames_no_support':len(no_support),'foot_box_below_ground_count':len(penetration),'limitations':['Procedural approximation for blocky characters, not captured human motion.','BBox is not mesh-level collision detection.','No automated check for knee/limb/body intersections, umbrella hand contact, or all other scene objects.']}
with open('/home/user/kacaurajxz_project/audit-v7.json','w') as o:json.dump(report,o,indent=2)
print('GAIT AUDIT',report,flush=True)
s.frame_start=1;s.frame_end=150;s.render.fps=30;s.render.image_settings.file_format='FFMPEG';s.render.ffmpeg.format='MPEG4';s.render.ffmpeg.codec='H264';s.render.filepath='/home/user/kacaurajxz_project/uji-v7-silent.mp4'
s.frame_set(80);bpy.ops.wm.save_as_mainfile(filepath='/home/user/kacaurajxz_project/uji-v7.blend')
if os.environ.get('PREVIEW'):
 s.render.image_settings.file_format='PNG';s.render.filepath='/home/user/kacaurajxz_project/v7-preview.png';bpy.ops.render.render(write_still=True)
else:bpy.ops.render.render(animation=True)
