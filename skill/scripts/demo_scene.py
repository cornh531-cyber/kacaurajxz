"""Minimal original Blender proof of concept, not reference-quality production."""
import bpy, math, os, random
from mathutils import Vector
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
s=bpy.context.scene
out=os.environ.get('KAC_OUTPUT',os.path.abspath('output')); os.makedirs(out,exist_ok=True)
s.render.engine='BLENDER_WORKBENCH'
s.display.shading.light='STUDIO'; s.display.shading.color_type='MATERIAL'; s.display.shading.show_shadows=True; s.display.shading.show_cavity=True
s.display.shading.background_type='WORLD'; s.world.color=(0.18,0.22,0.28)
s.render.resolution_x=270;s.render.resolution_y=480;s.render.resolution_percentage=100
s.render.fps=12;s.frame_start=1;s.frame_end=360
s.render.image_settings.file_format='FFMPEG';s.render.ffmpeg.format='MPEG4';s.render.ffmpeg.codec='H264';s.render.ffmpeg.constant_rate_factor='MEDIUM';s.render.filepath=os.path.join(out,'demo.mp4')
def mat(name,col):
 m=bpy.data.materials.new(name);m.diffuse_color=(*col,1);return m
skin=mat('skin',(0.72,0.41,0.25)); blue=mat('blue',(0.13,0.35,0.62)); yellow=mat('yellow',(0.95,0.67,0.20)); dark=mat('dark',(0.06,0.08,0.12)); white=mat('cream',(0.92,0.88,0.78)); pink=mat('pink',(0.74,0.38,0.42)); grey=mat('pavement',(0.30,0.33,0.35)); red=mat('roof',(0.54,0.25,0.17)); glass=mat('window',(0.27,0.48,0.57)); rain=mat('rain',(0.55,0.71,0.79)); green=mat('grass',(0.28,0.43,0.31))
def cube(name,loc,scale,material,parent=None,bevel=.04):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=name;o.dimensions=scale;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
 if bevel: mod=o.modifiers.new('Soft edges','BEVEL');mod.width=bevel;mod.segments=2;o.modifiers.new('Normals','WEIGHTED_NORMAL')
 o.data.materials.append(material)
 if parent:o.parent=parent
 return o
def ball(name,loc,scale,material,parent=None):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=8,location=loc);o=bpy.context.object;o.name=name;o.scale=scale;o.data.materials.append(material)
 if parent:o.parent=parent
 for p in o.data.polygons:p.use_smooth=True
 return o
def empty(name):
 o=bpy.data.objects.new(name,None);s.collection.objects.link(o);return o
# pavement, house, bus stop
cube('road',(0,0,-.11),(14,12,.2),grey,bevel=0)
cube('grass',(0,3,-.10),(14,3,.18),green,bevel=0)
cube('house',(-3,2.5,1.45),(4,1.5,2.9),white)
cube('roof',(-3,2.5,3.0),(4.3,1.8,.24),red)
cube('door',(-2,1.71,1.0),(.75,.08,2),red)
cube('window',(-4,1.70,1.75),(1.05,.08,.9),glass)
for x in (2.2,4.2):cube('halte post',(x,1.5,1.2),(.12,.12,2.4),dark)
cube('halte roof',(3.2,1.5,2.5),(2.4,1,.16),blue)
cube('halte sign',(3.2,1.42,2.24),(1.5,.1,.3),white)
cube('bench',(3.2,1.65,.48),(1.4,.38,.12),red)
for x in (2.7,3.7):cube('bench leg',(x,1.65,.24),(.1,.3,.48),dark)
# animated figures face toward camera (-Y)
def person(name,bodymat,headwear=False):
 root=empty(name)
 cube(name+' torso',(0,0,1.00),(.55,.34,.63),bodymat,root,.09)
 ball(name+' head',(0,-.015,1.67),(.37,.30,.36),skin,root)
 if headwear:
  ball(name+' scarf',(0,.08,1.69),(.41,.33,.40),pink,root)
  ball(name+' face',(0,-.235,1.68),(.29,.12,.28),skin,root)
 else:
  ball(name+' hair',(0,.01,1.93),(.38,.31,.18),dark,root)
 for x in (-.13,.13):ball(name+' eye',(x,-.298 if not headwear else -.347,1.70),(.035,.025,.06),dark,root)
 for x in (-.18,.18):
  cube(name+' leg',(x,0,.35),(.18,.2,.48),dark,root,.035)
  cube(name+' shoe',(x,-.06,.09),(.23,.35,.18),dark,root,.04)
 for x in (-.38,.38):
  ball(name+' sleeve',(x,0,1.04),(.13,.14,.28),bodymat,root)
  ball(name+' hand',(x,-.02,.81),(.11,.11,.11),skin,root)
 return root
boy=person('Dimas',yellow); woman=person('Bu Rini',pink,True)
for ob,keys in [(boy,[(1,-3.1),(80,-3.1),(170,-.5),(240,-.5),(340,2.2),(360,2.2)]),(woman,[(1,.4),(170,.4),(240,.4),(340,3.1),(360,3.1)])]:
 for f,x in keys:ob.location=(x,0,0);ob.keyframe_insert(data_path='location',frame=f)
# Umbrella moves with Dimas. Cone approximates open canopy.
umb=empty('Payung');umb.parent=boy;umb.location=(.38,0,0)
cube('umbrella pole',(0,0,1.9),(.045,.045,1.7),dark,umb,.01)
bpy.ops.mesh.primitive_cone_add(vertices=16,radius1=1.05,radius2=.04,depth=.38,location=(0,0,2.78));o=bpy.context.object;o.name='umbrella canopy';o.data.materials.append(blue);o.parent=umb
# Stylized rain streaks, intentionally airborne
random.seed(23)
for i in range(55):
 x=random.uniform(-5,5);y=random.uniform(-.5,2);z=random.uniform(.4,4)
 drop=cube('rain_%02d'%i,(x,y,z),(.018,.018,.18),rain,None,0)
 for f in (1,13,25,37,49,61,73,85,97,109,121,133,145,157,169,181,193,205,217,229,241,253,265,277,289,301,313,325,337,349,361):
  drop.location.z=(z-(f-1)*.12)%4+.1;drop.keyframe_insert(data_path='location',frame=f)
# camera
bpy.ops.object.camera_add(location=(0,-12,6.0));cam=bpy.context.object;cam.rotation_euler=(Vector((0,0,1.35))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.type='ORTHO';cam.data.ortho_scale=10.5;s.camera=cam
for f,x in [(1,-1.2),(170,-1.2),(240,-.1),(340,2.3),(360,2.3)]:
 cam.location.x=x;cam.keyframe_insert(data_path='location',frame=f)
s.view_settings.view_transform='Standard';s.render.film_transparent=False
s.frame_set(1);bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out,'demo.blend'))
bpy.ops.render.render(animation=True)
