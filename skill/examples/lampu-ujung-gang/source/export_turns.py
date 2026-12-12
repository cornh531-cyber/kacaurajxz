import bpy,math,os,json
from mathutils import Vector
s=bpy.context.scene;s.frame_set(1);out='/home/user/lampu_revisi/assets'
def descend(o):
 yield o
 for c in o.children:
  if c.name=='Umbrella':continue
  yield from descend(c)
def export(root,path):
 bpy.ops.object.select_all(action='DESELECT')
 for o in descend(root):o.select_set(True)
 bpy.context.view_layer.objects.active=root
 bpy.ops.export_scene.gltf(filepath=path,export_format='GLB',use_selection=True,export_animations=False,export_current_frame=True,export_cameras=False,export_lights=False)
def ease(x):
 x=max(0,min(1,x));return x*x*(3-2*x)
def rot2(v,a):return Vector((v.x*math.cos(a)-v.y*math.sin(a),v.x*math.sin(a)+v.y*math.cos(a),v.z))
def segment(ob,a,b):
 d=b-a;ob.location=(a+b)/2;ob.rotation_mode='QUATERNION';ob.rotation_quaternion=d.to_track_quat('Z','Y');ob.scale=(1,1,max(.05,d.length))
root=bpy.data.objects['Dimas'];root.animation_data_clear();root.location=(0,0,0)
body=bpy.data.objects['Dimas body'];body.animation_data_clear();body.location=(0,0,0);body.rotation_euler=(0,0,0)
for name in ('Dimas head','Dimas arm','Dimas arm.001'):
 o=bpy.data.objects[name];o.animation_data_clear();o.rotation_euler=(0,0,0)
legs={}
for side in (-1,1):
 objs=[bpy.data.objects[f'Dimas upper {side}'],bpy.data.objects[f'Dimas shin {side}'],bpy.data.objects[f'Dimas planted shoe {side}']]
 for o in objs:o.animation_data_clear()
 legs[side]=objs
report={}
for name,y0,y1,count in [('turn_approach',math.pi/2,math.pi,60),('turn_retreat',math.pi,3*math.pi/2,30),('turn_face',3*math.pi/2,math.pi/2,60),('turn_exit',math.pi/2,3*math.pi/2,48)]:
 is180=abs(y1-y0)>2;prev={};max_slip=0;below=0;nosupport=0
 for i in range(count):
  t=i/(count-1);root.rotation_euler=(0,0,y0+(y1-y0)*ease(t));yaw=root.rotation_euler.z
  body.rotation_euler.y=.025*math.sin(math.pi*t);in_swing=[]
  for side in (-1,1):
   orig=rot2(Vector((side*.17,0,.08)),y0);goal=rot2(Vector((side*.17,0,.08)),y1)
   # 180 degree turns use a safe intermediate step to avoid swapping feet through each other.
   if is180 and side==-1:
    mid=Vector((.24,0,.08))
    if t<.32:p=ease(t/.32);w=orig.lerp(mid,p);lift=.022*math.sin(math.pi*p);footyaw=y0+(y1-y0)*.45*p;contact=(p<.001 or p>.999)
    elif t<.67:w=mid;lift=0;footyaw=y0+(y1-y0)*.45;contact=True
    else:p=ease((t-.67)/.33);w=mid.lerp(goal,p);lift=.022*math.sin(math.pi*p);footyaw=y0+(y1-y0)*(.45+.55*p);contact=(p<.001 or p>.999)
   else:
    if is180:a,b=.32,.67
    elif side==-1:a,b=0,.5
    else:a,b=.5,1
    p=ease((t-a)/(b-a));w=orig.lerp(goal,p);lift=.022*math.sin(math.pi*p);footyaw=y0+(y1-y0)*p;contact=(t<=a or t>=b)
   in_swing.append(not contact);w.z=.08+lift
   local=rot2(w,-yaw);upper,lower,foot=legs[side];foot.location=local;foot.rotation_euler=(0,0,footyaw-yaw)
   hip=Vector((side*.17,0,.76));ankle=local+Vector((0,0,.1));d=ankle-hip;midleg=(hip+ankle)*.5
   bend=max(0,.325**2-(d.length*.5)**2)**.5;axis=d.normalized();fw=Vector((0,-1,0));perp=fw-axis*fw.dot(axis)
   if perp.length<1e-5:perp=Vector((0,-1,0))
   knee=midleg+perp.normalized()*min(bend,.075);segment(upper,hip,knee);segment(lower,knee,ankle)
   if contact and side in prev and prev[side][0]:max_slip=max(max_slip,(w-prev[side][1]).length)
   prev[side]=(contact,w.copy())
  if all(in_swing):nosupport+=1
  bpy.context.view_layer.update()
  for side,(upper,lower,foot) in legs.items():
   z=min((foot.matrix_world@Vector(v)).z for v in foot.bound_box)
   if z<-.002:below+=1
  export(root,f'{out}/{name}_{i:02}.glb')
 report[name]={'poses':count,'max_stance_drift_m_per_frame':max_slip,'no_support_poses':nosupport,'bbox_below_floor':below}
with open('/home/user/lampu_revisi/turn-audit.json','w') as f:json.dump({'turns':report,'limitations':'Foot bounding-box approximation; no full leg mesh collision or optical realism validation.'},f,indent=2)
print('TURN_ASSETS_OK',report,flush=True)
