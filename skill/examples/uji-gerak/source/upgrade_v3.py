import bpy, math, json, random
from mathutils import Vector
s=bpy.context.scene;random.seed(21)
def material(n,c,rough=.7):
 m=bpy.data.materials.new(n);m.diffuse_color=(*c,1);m.use_nodes=True;b=m.node_tree.nodes.get('Principled BSDF');b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=rough;return m
def cube(n,loc,dim,mat,par=None,bevel=.025):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc);o=bpy.context.object;o.name=n;o.dimensions=dim;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
 if bevel:
  b=o.modifiers.new('Edge bevel','BEVEL');b.width=bevel;b.segments=3;o.modifiers.new('Normal','WEIGHTED_NORMAL')
 o.data.materials.append(mat)
 if par:o.parent=par
 return o
def sphere(n,loc,scale,mat,par=None):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=8,location=loc);o=bpy.context.object;o.name=n;o.scale=scale;o.data.materials.append(mat)
 if par:o.parent=par
 for p in o.data.polygons:p.use_smooth=True
 return o
def cylinder(n,loc,r,depth,mat,par=None):
 bpy.ops.mesh.primitive_cylinder_add(vertices=16,radius=r,depth=depth,location=loc);o=bpy.context.object;o.name=n;o.data.materials.append(mat)
 if par:o.parent=par
 return o
boy=bpy.data.objects['Dimas'];woman=bpy.data.objects['Bu Rini'];navy=bpy.data.materials['Pants | indigo']; gold=bpy.data.materials['Jacket trims'];dark=bpy.data.materials['Frame | dark'];ivory=bpy.data.materials['Canvas shoes'];brown=bpy.data.materials['Wood'];grass=bpy.data.materials['Grass'];leaf=bpy.data.materials['Tree leaves'];wall=bpy.data.materials['Paint | cream'];clay=bpy.data.materials['Roof | clay'];teal=bpy.data.materials['Umbrella | teal']
flowerpink=material('Bougainvillea coral',(.9,.12,.23));flowerorange=material('Marigold',(.98,.46,.025));sky=material('Background pale teal',(.23,.44,.48));turq=material('Door turquoise',(.025,.38,.4));tile=material('Ceramic terrazzo pink',(.63,.22,.13));rooflight=material('Roof tile bright',(.72,.27,.12));vase=material('Terracotta pots',(.6,.18,.09)); signage=material('Bus stop sign',(.09,.28,.55));greenlight=material('Leaves light green',(.25,.53,.15))
# Hips provide a continuous anatomical connection between torso and legs.
for root in (boy,woman):cube(root.name+' pelvis',(0,0,.77),(.65,.38,.27),navy,root,.1)
# Give each character enough space to keep arms apart.
for f,x in [(1,.65),(228,.65),(330,3.60),(360,3.60)]:
 s.frame_set(f);woman.location.x=x;woman.keyframe_insert(data_path='location',frame=f)
# Local forward is -Y, so rotate +90 degrees about Z while moving right.
for root,intervals in [(boy,[(60,73,150,163),(216,229,326,339)]),(woman,[(216,229,326,339)])]:
 keys={1:0,360:0}
 for before,start,end,after in intervals:keys.update({before:0,start:math.pi/2,end:math.pi/2,after:0})
 for f,z in sorted(keys.items()):root.rotation_euler.z=z;root.keyframe_insert(data_path='rotation_euler',index=2,frame=f)
# Make umbrella a convex, panelled canopy with a ferrule and curved hook.
old=bpy.data.objects.get('umbrella canopy');bpy.data.objects.remove(old,do_unlink=True)
umb=bpy.data.objects['Umbrella'];umb.location.x=.43
panel2=material('Umbrella alternate panels',(.05,.38,.37),.38)
verts=[]; faces=[]; rings=7;segments=24;radius=1.48
for ring in range(rings+1):
 r=radius*ring/rings; z=2.73+.31*(1-(r/radius)**1.7)
 for k in range(segments):
  th=2*math.pi*k/segments;verts.append((r*math.cos(th),r*math.sin(th),z))
for ring in range(rings):
 for k in range(segments):faces.append((ring*segments+k,ring*segments+(k+1)%segments,(ring+1)*segments+(k+1)%segments,(ring+1)*segments+k))
mesh=bpy.data.meshes.new('Panelled canopy mesh');mesh.from_pydata(verts,[],faces);mesh.materials.append(teal);mesh.materials.append(panel2);mesh.update();o=bpy.data.objects.new('Sewn curved canopy',mesh);s.collection.objects.link(o);o.parent=umb
for poly in o.data.polygons:poly.material_index=(poly.index%segments)//3%2;poly.use_smooth=True
sol=o.modifiers.new('Fabric thickness','SOLIDIFY');sol.thickness=.015
# Curved grip at lower end of shaft.
cu=bpy.data.curves.new('Bent handle','CURVE');cu.dimensions='3D';cu.bevel_depth=.027;cu.bevel_resolution=3;sp=cu.splines.new('POLY');sp.points.add(12)
for i,p in enumerate(sp.points):
 th=math.pi*i/12;p.co=(.15-.15*math.cos(th),0,.79-.15*math.sin(th),1)
grip=bpy.data.objects.new('Umbrella curved handle',cu);s.collection.objects.link(grip);grip.parent=umb;cu.materials.append(brown)
# Add colorful background and garden objects; surface details use actual mesh, not image stickers.
cube('sky backdrop',(0,7,4),(30,.15,10),sky,bevel=0)
cube('house 2 wall',(3.0,5.5,1.3),(4.8,1.2,2.6),material('Wall soft peach',(.83,.49,.31)),bevel=.05)
cube('house 2 roof',(3,5.45,2.7),(5.1,1.5,.20),rooflight)
for x in (1.4,3,4.6):
 cube('house 2 window',(x,4.85,1.6),(.75,.06,.9),turq)
 cube('house 2 sill',(x,4.78,1.1),(.9,.12,.07),ivory)
for x in [(-5.5+i*.45) for i in range(12)]:
 cube('roof seam',(x,2.25,3.25),(.025,.12,.16),rooflight,bevel=.01)
for x in (-5.2,-4.4,-1.2,-.4,1.2,4.8,5.4):
 cylinder('garden flower pot',(x,1.95,.18),.18,.36,vase)
 for i in range(4):
  a=i*math.pi/2;sphere('leaves',(x+.1*math.cos(a),1.95+.1*math.sin(a),.47),(.12,.1,.14),greenlight)
 for i in range(3):sphere('flower',(x+(i-1)*.11,1.93,.62+(i%2)*.09),(.09,.09,.09),flowerpink if i%2==0 else flowerorange)
# Accent path, distinct tile color
for x in range(-8,9):
 for y in range(-3,0):
  if (x+y)%3==0:cube('warm tile accent',(x+.5,y+.5,.008),(.94,.94,.008),tile,bevel=.008)
# Add signs and readable built-in lettering.
font=bpy.data.curves.new('Halte letters','FONT');font.body='HALTE';font.align_x='CENTER';font.size=.28;font.extrude=.002
text=bpy.data.objects.new('HALTE label',font);s.collection.objects.link(text);text.location=(3.3,1.88,2.29);text.rotation_euler=(math.pi/2,0,0);font.materials.append(ivory)
cube('halte sign board',(3.3,1.98,2.38),(1.4,.07,.4),signage)
# Camera keeps subjects within portrait view while tracking.
cam=s.camera
for f,x in [(1,-1.2),(160,-1.2),(225,-.2),(330,2.75),(360,2.75)]:cam.location.x=x;cam.keyframe_insert(data_path='location',frame=f)
# Enforce conservative ground clearance for animated shoe bounding boxes, per frame.
shoes=[bpy.data.objects[n] for n in ('shoe','shoe.001','shoe.002','shoe.003')]
for f in range(1,361):
 s.frame_set(f);bpy.context.view_layer.update()
 for shoe in shoes:
  leg=shoe.parent
  # sample geometric bounding corners after evaluated transforms
  lo=min((shoe.matrix_world@Vector(c)).z for c in shoe.bound_box)
  leg.location.z+=max(0.0,.004-lo)
  leg.keyframe_insert(data_path='location',index=2,frame=f)
 bpy.context.view_layer.update()
# Check same method again after applying keyframes.
issues=[]
for f in range(1,361):
 s.frame_set(f);bpy.context.view_layer.update()
 for shoe in shoes:
  lo=min((shoe.matrix_world@Vector(c)).z for c in shoe.bound_box)
  if lo<-.01:issues.append((f,shoe.name,round(lo,4)))
report={'ground_check':'flat z=0, four shoe object bounding boxes per frame; flags z<-0.01','samples':1440,'warnings':len(issues),'first_warnings':issues[:30],'limitations':['Conservative bound only; cannot certify exact mesh surface contact.','Other objects, hand-umbrella contact, inter-character collision, foot sliding, camera, textures, and visual continuity not automatically verified.','360 checks at scene frames; interpolation between frames is not checked.']}
with open('/home/user/kacaurajxz_project/audit-v3.json','w') as f:json.dump(report,f,indent=2)
print('GROUND_AUDIT',report,flush=True)
s.cycles.samples=4;s.cycles.use_denoising=True;s.render.resolution_x=720;s.render.resolution_y=1280;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG';s.frame_set(130)
bpy.ops.wm.save_as_mainfile(filepath='/home/user/kacaurajxz_project/revisi-v3.blend')
s.render.filepath='/home/user/kacaurajxz_project/revisi-v3-preview.png';bpy.ops.render.render(write_still=True)
