import bpy,math,json,os
from mathutils import Vector
s=bpy.context.scene
# Double animation sample rate while preserving timing; source actions evaluated at 60 fps.
for a in bpy.data.actions:
 for fc in a.fcurves:
  for k in fc.keyframe_points:
   x=k.co.x;left=k.handle_left.x;right=k.handle_right.x
   k.co.x=(x-1)*2+1;k.handle_left.x=(left-1)*2+1;k.handle_right.x=(right-1)*2+1
  fc.update()
s.render.fps=60;s.frame_start=1;s.frame_end=180
root=bpy.data.objects['Dimas'];body=bpy.data.objects['Dimas body'];umb=bpy.data.objects['Umbrella'];umb.location.x=-.43
arm=bpy.data.objects['Dimas arm']
for obj in list(arm.children):bpy.data.objects.remove(obj,do_unlink=True)
if arm.animation_data:arm.animation_data_clear()
arm.hide_render=True
jacket=bpy.data.materials['Jacket | marigold'];skin=bpy.data.materials['Skin | warm matte']
def cube(n,dim,mat,bevel=.04):
 bpy.ops.mesh.primitive_cube_add(size=1);o=bpy.context.object;o.name=n;o.dimensions=dim;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
 mod=o.modifiers.new('Bevel','BEVEL');mod.width=bevel;mod.segments=3;o.modifiers.new('Normals','WEIGHTED_NORMAL');o.data.materials.append(mat);o.parent=root;return o
upper=cube('Holding upper arm',(.25,.25,1),jacket);fore=cube('Holding forearm',(.22,.22,1),jacket);hand=cube('Hand around umbrella',(.20,.20,.21),skin,.07);thumb=cube('Grip thumb',(.08,.085,.12),skin,.03)
def segment(o,a,b):
 d=b-a;o.location=(a+b)*.5;o.rotation_mode='QUATERNION';o.rotation_quaternion=d.to_track_quat('Z','Y');o.scale=(1,1,d.length)
# Pole is tilted: contact point at z=1.26 on its centre line.
angle=math.atan(.73/1.9);z=1.26;y=-.365-math.tan(angle)*(z-1.78)
target=Vector((-.43,y,z))
for f in range(1,181):
 s.frame_set(f);bpy.context.view_layer.update();bob=body.location.z
 shoulder=Vector((-.42,0,1.4+bob));elbow=Vector((-.45,-.035,1.10+bob*.55))
 segment(upper,shoulder,elbow);segment(fore,elbow,target)
 for o in (upper,fore):
  for p in ('location','rotation_quaternion','scale'):o.keyframe_insert(p,frame=f)
 hand.location=target;thumb.location=target+Vector((-.10,-.03,.01))
# All frames evaluated at 60 Hz; measure grip centre to pole axis and support box.
shaft=bpy.data.objects['umbrella shaft'];shoes=[o for o in s.objects if 'planted shoe' in o.name];maxgrip=0;badgrounds=[];nosupport=[]
for f in range(1,181):
 s.frame_set(f);bpy.context.view_layer.update()
 center=shaft.matrix_world.translation;axis=(shaft.matrix_world.to_3x3()@Vector((0,0,1))).normalized();handpos=hand.matrix_world.translation;d=handpos-center;dist=(d-axis*d.dot(axis)).length;maxgrip=max(maxgrip,dist)
 boxes={}
 for o in shoes:
  low=min((o.matrix_world@Vector(c)).z for c in o.bound_box);boxes[o.name]=low
  if low<-.01:badgrounds.append([f,o.name,round(low,4)])
 for person in ('Dimas','Bu Rini'):
  if min(boxes[name] for name in boxes if name.startswith(person))>.02:nosupport.append([f,person])
report={'frames':180,'fps':60,'max_palm_center_to_shaft_axis_m':round(maxgrip,6),'bounding_box_below_ground':len(badgrounds),'frames_without_near_floor_box':len(nosupport),'intentional_overlap':'palm and shaft overlap to model gripping','limitations':['Geometric proximity does not prove a visually realistic hand grip.','BBox is not actual mesh contact; foot sliding and other collisions require review.','Procedural walk is not human motion capture.']}
with open('/home/user/kacaurajxz_project/audit-v8.json','w') as f:json.dump(report,f,indent=2)
print('AUDIT_V8',report,flush=True)
s.render.engine='CYCLES';s.cycles.samples=2;s.cycles.use_denoising=True;s.render.resolution_x=720;s.render.resolution_y=1280;s.render.resolution_percentage=100
s.render.image_settings.file_format='FFMPEG';s.render.ffmpeg.format='MPEG4';s.render.ffmpeg.codec='H264';s.render.ffmpeg.constant_rate_factor='HIGH';s.render.filepath='/home/user/kacaurajxz_project/uji-v8-silent.mp4'
s.frame_set(90);bpy.ops.wm.save_as_mainfile(filepath='/home/user/kacaurajxz_project/uji-v8.blend')
if os.environ.get('PREVIEW'):
 s.render.image_settings.file_format='PNG';s.render.filepath='/home/user/kacaurajxz_project/v8-preview.png';bpy.ops.render.render(write_still=True)
else:bpy.ops.render.render(animation=True)
