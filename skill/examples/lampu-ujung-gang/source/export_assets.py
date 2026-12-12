import bpy,math,json,os
from mathutils import Vector
s=bpy.context.scene;s.frame_set(1);out='/home/user/lampu_revisi/assets';os.makedirs(out,exist_ok=True)
def desc(o):
 yield o
 for c in o.children:
  if c.name=='Umbrella':continue
  yield from desc(c)
def select(root):
 bpy.ops.object.select_all(action='DESELECT')
 for o in desc(root):o.select_set(True)
 bpy.context.view_layer.objects.active=root
def export(root,path):
 select(root);bpy.ops.export_scene.gltf(filepath=path,export_format='GLB',use_selection=True,export_animations=False,export_current_frame=True,export_cameras=False,export_lights=False)
def segment(ob,a,b):
 d=b-a;ob.location=(a+b)/2;ob.rotation_mode='QUATERNION';ob.rotation_quaternion=d.to_track_quat('Z','Y');ob.scale=(1,1,max(.05,d.length))
boy=bpy.data.objects['Dimas'];boy.animation_data_clear();boy.location=(0,0,0);boy.rotation_euler=(0,0,math.pi/2)
body=bpy.data.objects['Dimas body'];body.animation_data_clear();body.location=(0,0,0);body.rotation_euler=(0,0,0)
for name in ('Dimas head','Dimas arm','Dimas arm.001'):
 o=bpy.data.objects[name];o.animation_data_clear();o.rotation_euler=(0,0,0)
legs={}
for side in (-1,1):
 upper=bpy.data.objects[f'Dimas upper {side}'];lower=bpy.data.objects[f'Dimas shin {side}'];foot=bpy.data.objects[f'Dimas planted shoe {side}']
 for ob in (upper,lower,foot):ob.animation_data_clear()
 legs[side]=(upper,lower,foot)
def gait(i,speed,arm_prefix='Dimas'):
 for side in (-1,1):
  phase=(i+(0 if side==-1 else 30))%60
  if phase<36:
   rel=speed*.3-speed*phase/60;lift=0
  else:
   t=(phase-36)/24;e=t*t*(3-2*t);rel=-speed*.3+speed*.6*e;lift=.025*math.sin(math.pi*t)
  upper,lower,foot=legs[side];local=Vector((side*.17,-rel,.08+lift));foot.location=local;foot.rotation_euler=(0,0,0)
  hip=Vector((side*.17,0,.76));ankle=local+Vector((0,0,.10));d=ankle-hip;mid=(hip+ankle)*.5;bend=max(0,.325**2-(d.length*.5)**2)**.5
  axis=d.normalized();forward=Vector((0,-1,0));perp=forward-axis*forward.dot(axis)
  if perp.length<.00001:perp=Vector((0,-1,0))
  knee=mid+perp.normalized()*min(bend,.075);segment(upper,hip,knee);segment(lower,knee,ankle)
 for j,name in enumerate((arm_prefix+' arm',arm_prefix+' arm.001')):bpy.data.objects[name].rotation_euler.x=(1 if j==0 else -1)*.23*math.sin(2*math.pi*i/60)
 body.location.z=.004*math.sin(4*math.pi*i/60);bpy.context.view_layer.update()
for prefix,speed in [('walk',2.65/5.75),('retreat',1.5/2.075),('exit',1.15/4.075)]:
 boy.rotation_euler.z=math.pi/2
 for i in range(60):gait(i,speed);export(boy,f'{out}/{prefix}_{i:02}.glb')
 # Last half-second of approach, or last quarter-second of other travel, settles to neutral.
 count=30 if prefix=='walk' else 15
 for j in range(count):
  q=j/(count-1);factor=1-(q*q*(3-2*q));phase0=30 if prefix=='walk' else (57 if prefix=='retreat' else 45);gait((phase0+j)%60,speed*factor);export(boy,f'{out}/{prefix}_stop_{j:02}.glb')
# Neutral stance and turn.
gait(0,0);body.location.z=0
for n in ('Dimas arm','Dimas arm.001'):bpy.data.objects[n].rotation_euler=(0,0,0)
boy.rotation_euler.z=math.pi/2;bpy.context.view_layer.update();export(boy,f'{out}/stand_side.glb')
# Face directly toward +Y, where the actual door plane is.
boy.rotation_euler.z=math.pi;body.location.z=0;arm=bpy.data.objects['Dimas arm'];hand=bpy.data.objects['hand | block'];checks=[]
for i in range(60):
 # Deliberate short hand motion, contacts the door at the peak rather than penetrating.
 arm.rotation_euler.x=-1.00-.10*(.5-.5*math.cos(2*math.pi*i/60));bpy.context.view_layer.update()
 ymax=max((hand.matrix_world@Vector(c)).y for c in hand.bound_box);checks.append(ymax)
 export(boy,f'{out}/knock_{i:02}.glb')
# Reach/retract poses avoid snapping from a lowered hand to knocking.
for i in range(60):
 q=i/59;e=q*q*(3-2*q);arm.rotation_euler.x=-e;bpy.context.view_layer.update();export(boy,f'{out}/reach_{i:02}.glb')
arm.rotation_euler.x=0;bpy.context.view_layer.update();export(boy,f'{out}/stand_door.glb')
# Wave with shoulder raised toward neighbour.
boy.rotation_euler.z=math.pi/2
for i in range(60):
 arm.rotation_euler.x=(-2.25+.20*math.sin(2*math.pi*i/60))*min(1,i/18,(59-i)/18);bpy.context.view_layer.update();export(boy,f'{out}/wave_{i:02}.glb')
# Scale all features of head and hood together, preserving their relationships.
woman=bpy.data.objects['Bu Rini'];woman.animation_data_clear();woman.location=(0,0,0);woman.rotation_euler=(0,0,-math.pi/3)
whead=bpy.data.objects['Bu Rini head'];whead.animation_data_clear();whead.scale=(.76,.76,.76);bpy.context.view_layer.update();export(woman,f'{out}/neighbor.glb')
# Brief entry walking out of the house, facing camera.
woman.rotation_euler.z=0
body=bpy.data.objects['Bu Rini body'];body.animation_data_clear();body.location=(0,0,0);body.rotation_euler=(0,0,0)
for n in ('Bu Rini arm','Bu Rini arm.001'):
 o=bpy.data.objects[n];o.animation_data_clear();o.rotation_euler=(0,0,0)
legs={}
for side in (-1,1):
 upper=bpy.data.objects[f'Bu Rini upper {side}'];lower=bpy.data.objects[f'Bu Rini shin {side}'];foot=bpy.data.objects[f'Bu Rini planted shoe {side}']
 for o in (upper,lower,foot):o.animation_data_clear()
 legs[side]=(upper,lower,foot)
for i in range(60):gait(i,.55/.875,'Bu Rini');export(woman,f'{out}/neighbor_walk_{i:02}.glb')
for j in range(15):
 q=j/14;factor=1-(q*q*(3-2*q));gait((57+j)%60,(.55/.875)*factor,'Bu Rini');export(woman,f'{out}/neighbor_stop_{j:02}.glb')
gait(0,0,'Bu Rini');body.location.z=0
for n in ('Bu Rini arm','Bu Rini arm.001'):bpy.data.objects[n].rotation_euler=(0,0,0)
woman.rotation_euler.z=0;bpy.context.view_layer.update();export(woman,f'{out}/neighbor_stand.glb')
woman.rotation_euler.z=-math.pi/3;bpy.context.view_layer.update();export(woman,f'{out}/neighbor.glb')
with open('/home/user/lampu_revisi/knock_geometry.json','w') as fp:json.dump({'hand_ymax_min':min(checks),'hand_ymax_max':max(checks),'door_front_y':1.14,'required_y_offset':1.14-max(checks)-.002,'note':'Bounds from Blender hand pose before GLB export; approximate after import, visual review necessary.'},fp,indent=2)
print('ASSETS_READY','hand ymax',min(checks),max(checks),flush=True)
