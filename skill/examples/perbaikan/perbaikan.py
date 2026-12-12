import bpy, math, os, random
from mathutils import Vector
from math import sin,pi
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
s=bpy.context.scene;out='/home/user/kacaurajxz_project';random.seed(19)
s.render.engine='CYCLES';s.cycles.samples=8;s.cycles.use_denoising=True;s.cycles.preview_samples=4
s.render.resolution_x=360;s.render.resolution_y=640;s.render.resolution_percentage=100
s.render.fps=12;s.frame_start=1;s.frame_end=360
s.world.color=(.16,.16,.16)
s.view_settings.view_transform='AgX'
def material(n,c,rough=.65,noise=0):
 m=bpy.data.materials.new(n);m.diffuse_color=(*c,1);m.use_nodes=True;nodes=m.node_tree.nodes;bs=nodes.get('Principled BSDF');bs.inputs['Base Color'].default_value=(*c,1);bs.inputs['Roughness'].default_value=rough
 if noise:
  tex=nodes.new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=35;tex.inputs['Detail'].default_value=2
  bump=nodes.new('ShaderNodeBump');bump.inputs['Strength'].default_value=noise;bump.inputs['Distance'].default_value=.025
  m.node_tree.links.new(tex.outputs['Fac'],bump.inputs['Height']);m.node_tree.links.new(bump.outputs['Normal'],bs.inputs['Normal'])
 return m
skin=material('Skin | warm matte',(.68,.34,.19),.63,.12); pinkskin=material('Skin | warm rose',(.72,.43,.31),.67,.10)
hair=material('Hair | espresso',(.045,.029,.025),.8); pupil=material('Pupils',(.015,.012,.01),.28); eye=material('Eye whites',(.97,.93,.81),.35); smile=material('Mouth',(.15,.04,.035),.6); blush=material('Cheek',(.78,.25,.23),.75)
yellow=material('Jacket | marigold',(.96,.52,.07),.77,.15); gold=material('Jacket trims',(1,.74,.24),.6); navy=material('Pants | indigo',(.045,.12,.22),.82,.12); cloth=material('Hijab | rose',(.67,.24,.32),.85,.13); dress=material('Dress | mauve',(.35,.20,.33),.8,.15); ivory=material('Canvas shoes',(.88,.82,.71),.83,.2); blue=material('Umbrella | teal',(.035,.26,.31),.45,.12); dark=material('Frame | dark',(.035,.06,.065),.5); white=material('Paint | cream',(.77,.69,.50),.9,.1); terracotta=material('Roof | clay',(.48,.16,.075),.8,.22); window=material('Glass | stylized',(.12,.31,.36),.24); pavement=material('Wet tiles',(.22,.27,.26),.32,.16); plant=material('Tree leaves',(.12,.32,.21),.9,.2); grass=material('Grass',(.2,.32,.15),.88,.25); brown=material('Wood',(.33,.15,.065),.7,.2); rain=material('Rain',(.54,.74,.77),.15)
def cube(n,loc,dim,mat,parent=None,bevel=.035):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=n;o.dimensions=dim;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
 if bevel:
  mod=o.modifiers.new('Rounded corners','BEVEL');mod.width=bevel;mod.segments=3;o.modifiers.new('Weighted normals','WEIGHTED_NORMAL')
 o.data.materials.append(mat)
 if parent:o.parent=parent
 return o
def uv(n,loc,scale,mat,parent=None):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,location=loc);o=bpy.context.object;o.name=n;o.scale=scale;o.data.materials.append(mat)
 if parent:o.parent=parent
 for p in o.data.polygons:p.use_smooth=True
 return o
def cylinder(n,loc,r,depth,mat,parent=None,vertices=16):
 bpy.ops.mesh.primitive_cylinder_add(vertices=vertices,radius=r,depth=depth,location=loc);o=bpy.context.object;o.name=n;o.data.materials.append(mat)
 if parent:o.parent=parent
 mod=o.modifiers.new('Edge round','BEVEL');mod.width=.02;mod.segments=2;o.modifiers.new('Normals','WEIGHTED_NORMAL');return o
def empty(n,loc=(0,0,0),parent=None):
 o=bpy.data.objects.new(n,None);s.collection.objects.link(o);o.location=loc;o.parent=parent;return o
# Ground and street details
cube('wet pavement',(0,0,-.12),(20,15,.24),pavement,bevel=.01)
# faint straight tile joints along road
for x in range(-10,11):cube('tile joint',(x,0,.003),(.012,9,.006),dark,bevel=0)
for y in range(-4,5):cube('tile joint',(0,y,.003),(20,.012,.006),dark,bevel=0)
cube('front garden',(-3,2.65,.04),(6,2.2,.09),grass)
cube('house wall',(-3,3.7,1.5),(5.5,1.9,3),white,bevel=.06)
cube('house plinth',(-3,2.7,.25),(5.5,.16,.45),terracotta)
cube('roof fascia',(-3,3.5,3.12),(5.9,2.5,.28),terracotta)
for xx in (-5,-2.0):
 cube('blue window',(xx,2.715,1.8),(1.05,.08,1.1),window)
 for dx in (-.56,.56):cube('window side',(xx+dx,2.65,1.8),(.09,.08,1.25),ivory)
 for zz in (1.2,1.8,2.4):cube('window cross',(xx,2.65,zz),(1.2,.08,.07),ivory)
cube('front door',(-3.5,2.64,1.1),(.9,.1,2.2),brown)
cylinder('door knob',(-3.18,2.55,1.05),.045,.09,gold)
# picket fence
for x in [i*.36-5.8 for i in range(16)]:
 cube('picket fence',(x,1.55,.48),(.07,.09,.95),ivory,bevel=.025)
for z in (.25,.72):cube('fence crossbar',(-3.1,1.59,z),(5.6,.08,.08),white)
# little tree, flower pot
cylinder('tree trunk',(-5.8,2,1),.11,2,brown)
for loc,sc in [((-5.8,2,2.6),(.7,.55,.8)),((-6.2,2,2.4),(.55,.5,.6)),((-5.4,2,2.4),(.55,.5,.6))]:uv('leaf cluster',loc,sc,plant)
for x in (1.9,4.7):cube('bus stop post',(x,2,1.28),(.13,.13,2.56),dark)
cube('shelter roof',(3.3,2,2.62),(3.2,1,.18),blue);cube('shelter glass',(3.3,2.17,1.45),(2.55,.06,1.6),window)
cube('bench seat',(3.3,1.65,.5),(1.8,.42,.12),brown)
for x in (2.6,4):cube('bench leg',(x,1.7,.25),(.09,.09,.5),dark)
# Character has individual limb pivots and feet so locomotion can be animated
def person(n,outfit,sk,wear_hijab=False):
 root=empty(n)
 body=empty(n+' body',(0,0,0),root)
 cube(n+' torso',(0,0,1.13),(.68,.4,.72),outfit,body,.12)
 cube(n+' collar',(0,-.215,1.38),(.3,.035,.11),ivory,body,.03)
 if not wear_hijab:
  cube('jacket zipper',(0,-.215,1.04),(.025,.025,.58),gold,body,.008)
  for x in (-.22,.22):cube('jacket pocket',(x,-.22,.94),(.18,.025,.14),gold,body,.02)
 head=empty(n+' head',(0,0,1.91),body)
 if wear_hijab:
  uv('hijab volume',(0,.04,.01),(.46,.38,.48),cloth,head)
  uv('face',(0,-.285,.015),(.34,.12,.34),sk,head)
  cube('hijab drape',(0,.01,-.35),(.75,.38,.45),cloth,head,.12)
  fy=-.396
 else:
  cube('rounded head',(0,0,0),(.78,.60,.70),sk,head,.2)
  cube('hair cap',(0,.025,.30),(.82,.64,.23),hair,head,.09)
  for xx in (-.30,-.15,0,.15,.30):uv('hair tuft',(xx,-.26,.26),(.12,.10,.13),hair,head)
  fy=-.31
 for x in (-.145,.145):
  uv('eye white',(x,fy,.035),(.09,.035,.115),eye,head)
  uv('pupil',(x,fy-.031,.025),(.045,.022,.064),pupil,head)
  uv('eye glint',(x-.012,fy-.052,.05),(.013,.008,.018),ivory,head)
  brow=cube('eyebrow',(x,fy-.006,.20),(.17,.025,.035),hair,head,.015)
  uv('blush',(x*1.6,fy+.002,-.09),(.07,.012,.035),blush,head)
 uv('small mouth',(0,fy-.023,-.13),(.075,.018,.025),smile,head)
 arms=[];legs=[]
 for sign in (-1,1):
  arm=empty(n+' arm',(sign*.42,0,1.40),body);arms.append(arm)
  uv('sleeve',(sign*.03,0,-.20),(.16,.16,.27),outfit,arm);uv('hand',(sign*.04,-.01,-.43),(.13,.13,.13),sk,arm)
  leg=empty(n+' leg',(sign*.19,0,.76),root);legs.append(leg)
  cube('trouser',(0,0,-.30),(.24,.26,.53),navy,leg,.065)
  cube('shoe',(0,-.09,-.67),(.29,.42,.17),ivory,leg,.065)
  cube('shoe stripe',(0,-.305,-.67),(.20,.025,.04),blue,leg,.01)
 return root,body,head,arms,legs
boy,bbody,bhead,barms,blegs=person('Dimas',yellow,skin);woman,wbody,whead,warms,wlegs=person('Bu Rini',dress,pinkskin,True)
# Umbrella is anchored beside raised hand; larger to cover both people near ending
umb=empty('Umbrella',(.35,0,0),boy)
cylinder('umbrella shaft',(0,0,1.78),.025,1.9,dark,umb)
bpy.ops.mesh.primitive_cone_add(vertices=24,radius1=1.07,radius2=.06,depth=.35,location=(0,0,2.81));o=bpy.context.object;o.name='umbrella canopy';o.data.materials.append(blue);o.parent=umb
uv('umbrella tip',(0,0,3.02),(.045,.045,.08),gold,umb)
# Human staging, changes in body/arms and head; idle movement plus alternating stepping
for ob,keys in [(boy,[(1,-3.1),(72,-3.1),(155,-.7),(228,-.7),(330,2.25),(360,2.25)]),(woman,[(1,.25),(228,.25),(330,3.2),(360,3.2)])]:
 for f,x in keys:ob.location=(x,0,0);ob.keyframe_insert(data_path='location',frame=f)
for body,head,arms,legs,intervals in [(bbody,bhead,barms,blegs,[(72,155),(228,330)]),(wbody,whead,warms,wlegs,[(228,330)])]:
 for f in range(1,361,3):
  active=any(a<=f<=b for a,b in intervals);phase=2*pi*f/16
  body.location.z=.018*(1+sin(phase*2)) if active else .007*sin(f*.12)
  body.rotation_euler.y=.04*sin(phase) if active else .012*sin(f*.07)
  head.rotation_euler.y=.035*sin(f*.085);head.rotation_euler.z=.035*sin(f*.05)
  for idx,leg in enumerate(legs):leg.rotation_euler.x=(1 if idx==0 else -1)*(.35*sin(phase) if active else 0);leg.keyframe_insert(data_path='rotation_euler',frame=f)
  for idx,arm in enumerate(arms):arm.rotation_euler.x=(1 if idx==0 else -1)*(.3*sin(phase) if active else .03*sin(f*.09));arm.keyframe_insert(data_path='rotation_euler',frame=f)
  body.keyframe_insert(data_path='location',frame=f);body.keyframe_insert(data_path='rotation_euler',frame=f);head.keyframe_insert(data_path='rotation_euler',frame=f)
# Keep hand close to umbrella, this is a stylized contact not IK.
# light rain streaks intentionally airborne
for i in range(40):
 x=random.uniform(-5,5);y=random.uniform(-.5,2);z=random.uniform(.3,4.3)
 ob=cube('rain', (x,y,z),(.012,.012,.16),rain,bevel=0)
 for f in range(1,362,12):
  ob.location.z=(z-(f-1)*.1)%4.2+.15;ob.keyframe_insert(data_path='location',frame=f)
# lights
def area(loc,power,size,color,target):
 bpy.ops.object.light_add(type='AREA',location=loc);o=bpy.context.object;o.data.energy=power;o.data.shape='DISK';o.data.size=size;o.data.color=color;o.rotation_euler=(Vector(target)-o.location).to_track_quat('-Z','Y').to_euler()
area((-4,-4,8),750,6,(1,.80,.60),(0,0,0));area((4,-2,6),400,5,(.55,.72,1),(0,0,1));area((0,5,7),650,5,(1,.73,.44),(0,0,1))
# landscape with tracking camera, a tighter character scale than earlier demo
bpy.ops.object.camera_add(location=(-1.2,-12,5.0));cam=bpy.context.object;cam.rotation_euler=(Vector((-1.2,0,1.5))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.type='ORTHO';cam.data.ortho_scale=9.6;s.camera=cam
for f,x in [(1,-1.2),(160,-1.2),(225,-.3),(330,2.3),(360,2.3)]:cam.location.x=x;cam.keyframe_insert(data_path='location',frame=f)
s.frame_set(130)
bpy.ops.wm.save_as_mainfile(filepath=out+'/perbaikan.blend')
if os.environ.get('KAC_STILL'):
 s.render.image_settings.file_format='PNG';s.render.filepath=out+'/perbaikan-preview.png';bpy.ops.render.render(write_still=True)
else:
 s.frame_set(1);s.render.image_settings.file_format='FFMPEG';s.render.ffmpeg.format='MPEG4';s.render.ffmpeg.codec='H264';s.render.ffmpeg.constant_rate_factor='HIGH';s.render.filepath=out+'/perbaikan-silent.mp4';bpy.ops.render.render(animation=True)
