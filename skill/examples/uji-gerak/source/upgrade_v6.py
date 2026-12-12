import bpy,math,random,json,os
from mathutils import Vector
s=bpy.context.scene;random.seed(992)
def cube(n,loc,dim,mat,parent=None,bevel=.08):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=n;o.dimensions=dim;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
 if bevel:
  mod=o.modifiers.new('Rounded bevel','BEVEL');mod.width=bevel;mod.segments=4;o.modifiers.new('Weighted normals','WEIGHTED_NORMAL')
 o.data.materials.append(mat)
 if parent:o.parent=parent
 return o
# Replace the round hood and thick face with a rounded cuboid and a zero-thickness inset face surface.
head=bpy.data.objects['Bu Rini head'];old=bpy.data.objects['hijab volume'];mat=old.data.materials[0];bpy.data.objects.remove(old,do_unlink=True)
cube('Hijab | rounded block hood',(0,.04,.01),(.88,.72,.91),mat,head,.18)
face=bpy.data.objects['face'];skin=face.data.materials[0];bpy.data.objects.remove(face,do_unlink=True)
N=40;rings=6;verts=[(0,-.322,.01)]
for r in range(1,rings+1):
 for i in range(N):
  a=2*math.pi*i/N;rad=r/rings
  verts.append((.30*rad*math.cos(a),-.322,.01+.29*rad*math.sin(a)))
faces=[]
for i in range(N):faces.append((0,1+i,1+(i+1)%N))
for r in range(1,rings):
 inner=1+(r-1)*N;outer=1+r*N
 for i in range(N):j=(i+1)%N;faces.append((inner+i,outer+i,outer+j,inner+j))
mesh=bpy.data.meshes.new('Inset face without plate depth');mesh.from_pydata(verts,[],faces);mesh.materials.append(skin);mesh.update();o=bpy.data.objects.new('Face | flush opening',mesh);s.collection.objects.link(o);o.parent=head
# Move facial features onto the inset surface, so they do not hover outside the hood.
for ob in s.objects:
 if ob.parent==head:
  if ob.name.startswith('eye white'):ob.location.y=-.325;ob.scale.y=.004
  elif ob.name.startswith('pupil'):ob.location.y=-.330;ob.scale.y=.004
  elif ob.name.startswith('eye glint'):ob.location.y=-.334;ob.scale.y=.002
  elif ob.name.startswith('eyebrow'):ob.location.y=-.327
  elif ob.name.startswith('blush'):ob.location.y=-.324;ob.scale.y=.002
  elif ob.name.startswith('small mouth'):ob.location.y=-.328;ob.scale.y=.003
# Squarer arms and hands: bevelled cuboids with matching cuff/sleeve materials.
for old in list(s.objects):
 if old.type=='MESH' and (old.name=='sleeve' or old.name.startswith('sleeve.') or old.name=='hand' or old.name.startswith('hand.')):
  ishand=old.name.startswith('hand'); name=old.name+' | block';loc=old.location.copy();par=old.parent;mat=old.data.materials[0]
  bpy.data.objects.remove(old,do_unlink=True)
  cube(name,loc,(.25,.25,.24) if ishand else (.30,.30,.53),mat,par,.06 if ishand else .065)
# Finer, faster rain: roughly 6.2 m/s descending, small streaks, mostly behind characters.
rains=[o for o in list(s.objects) if o.type=='MESH' and (o.name=='rain' or o.name.startswith('rain.'))]
for i in range(20):
 orig=rains[i%len(rains)];o=orig.copy();o.data=orig.data.copy();s.collection.objects.link(o);o.name='rain_extra_%02d'%i;rains.append(o)
for o in rains:
 o.animation_data_clear();o.dimensions=(.006,.006,.095);o.location.x=random.uniform(-6.5,6.5);o.location.y=random.uniform(.75,2.4)
 offset=random.randint(-19,0)
 for start in range(offset,170,20):
  o.location.z=4.2;o.keyframe_insert('location',index=2,frame=start)
  o.location.z=.13;o.keyframe_insert('location',index=2,frame=start+19)
 if o.animation_data and o.animation_data.action:
  for fc in o.animation_data.action.fcurves:
   for k in fc.keyframe_points:k.interpolation='LINEAR'
# Correct support foot: for each frame, lower whichever shoe of each character is closest to the floor.
shoes=[bpy.data.objects[n] for n in ('shoe','shoe.001','shoe.002','shoe.003')]
for f in range(1,151):
 s.frame_set(f);bpy.context.view_layer.update()
 for pair in (shoes[:2],shoes[2:]):
  z=[min((shoe.matrix_world@Vector(p)).z for p in shoe.bound_box) for shoe in pair]
  j=0 if z[0]<=z[1] else 1;leg=pair[j].parent;leg.location.z += .002-z[j];leg.keyframe_insert('location',index=2,frame=f)
 bpy.context.view_layer.update()
# Audit conservative shoe bounding boxes per frame, including lack of a support foot.
penetrations=[];unsupported=[]
for f in range(1,151):
 s.frame_set(f);bpy.context.view_layer.update();lo=[]
 for shoe in shoes:
  z=min((shoe.matrix_world@Vector(p)).z for p in shoe.bound_box);lo.append(z)
  if z<-.01:penetrations.append([f,shoe.name,round(z,4)])
 for k in (0,2):
  if min(lo[k:k+2])>.012:unsupported.append([f,k,round(min(lo[k:k+2]),4)])
rep={'frames':150,'shoe_box_checks':600,'bbox_below_ground':len(penetrations),'frames_without_near_ground_box':len(unsupported),'examples':(penetrations+unsupported)[:10],'limits':'Flat ground; bounding boxes only. Does not validate actual mesh contact, foot slide, body collisions, held umbrella, facial anatomy, or similarity to references.'}
with open('/home/user/kacaurajxz_project/audit-v6.json','w') as f:json.dump(rep,f,indent=2)
print('AUDIT',rep,flush=True)
s.frame_start=1;s.frame_end=150;s.render.fps=30;s.cycles.samples=2;s.cycles.use_denoising=True
s.render.resolution_x=720;s.render.resolution_y=1280;s.render.resolution_percentage=100
s.render.image_settings.file_format='FFMPEG';s.render.ffmpeg.format='MPEG4';s.render.ffmpeg.codec='H264';s.render.ffmpeg.constant_rate_factor='HIGH';s.render.filepath='/home/user/kacaurajxz_project/uji-v6-silent.mp4'
s.frame_set(80);bpy.ops.wm.save_as_mainfile(filepath='/home/user/kacaurajxz_project/uji-v6.blend')
if os.environ.get('PREVIEW'):
 s.render.image_settings.file_format='PNG';s.render.filepath='/home/user/kacaurajxz_project/v6-side.png';bpy.ops.render.render(write_still=True)
 # Pose female forward for a face-geometry check; do not save this pose into project.
 s.frame_set(80);bpy.data.objects['Bu Rini'].rotation_euler.z=0
 s.render.filepath='/home/user/kacaurajxz_project/v6-face.png';bpy.ops.render.render(write_still=True)
else:bpy.ops.render.render(animation=True)
