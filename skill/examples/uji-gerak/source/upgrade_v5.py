import bpy, os
s=bpy.context.scene
# Restore rounded hood silhouette: set face close to opening rather than a deep protruding sphere.
face=bpy.data.objects['face'];face.location.y=-.307;face.scale=(.315,.052,.305)
for o in s.objects:
 if o.parent and o.parent.name=='Bu Rini head':
  if o.name.startswith('eye white'):o.location.y=-.355;o.scale.y=.007
  elif o.name.startswith('pupil'):o.location.y=-.364;o.scale.y=.006
  elif o.name.startswith('eye glint'):o.location.y=-.371;o.scale.y=.004
  elif o.name.startswith('eyebrow'):o.location.y=-.352
  elif o.name.startswith('blush'):o.location.y=-.354;o.scale.y=.004
  elif o.name.startswith('small mouth'):o.location.y=-.364;o.scale.y=.007
# Subtle material variation, clothing grain and broad roughness variation.
for n in ('Jacket | marigold','Hijab | rose','Dress | mauve','Pants | indigo','Skin | warm matte','Skin | warm rose','Wet tiles'):
 m=bpy.data.materials.get(n)
 if m and m.use_nodes:
  nodes=m.node_tree.nodes;bs=nodes.get('Principled BSDF')
  if not any(node.type=='TEX_NOISE' for node in nodes):
   t=nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=45;t.inputs['Detail'].default_value=2
   b=nodes.new('ShaderNodeBump');b.inputs['Strength'].default_value=.08;b.inputs['Distance'].default_value=.012
   m.node_tree.links.new(t.outputs['Fac'],b.inputs['Height']);m.node_tree.links.new(b.outputs['Normal'],bs.inputs['Normal'])
# Add illustrated edge emphasis via Freestyle; black ink at low thickness, not hard outlines on every face.
s.render.use_freestyle=True
vl=bpy.context.view_layer;vl.use_freestyle=True
fs=vl.freestyle_settings
if not fs.linesets: fs.linesets.new('Visible silhouettes')
for lineset in fs.linesets:
 lineset.select_silhouette=True;lineset.select_border=True;lineset.select_crease=False
 style=lineset.linestyle;style.color=(.045,.032,.028);style.alpha=.60;style.thickness=.75
# Convert existing 12fps animation timing to genuine 30fps keyframe evaluation.
# 96 old frames -> 240 new frames, preserving animation timing and handles.
for a in bpy.data.actions:
 for fc in a.fcurves:
  for k in fc.keyframe_points:
   k.co.x=(k.co.x-228)*2.5+1;k.handle_left.x=(k.handle_left.x-228)*2.5+1;k.handle_right.x=(k.handle_right.x-228)*2.5+1
  fc.update()
s.frame_start=1;s.frame_end=240;s.render.fps=30
s.render.engine='CYCLES';s.cycles.samples=2;s.cycles.use_denoising=True
s.render.resolution_x=720;s.render.resolution_y=1280;s.render.resolution_percentage=100
s.render.image_settings.file_format='FFMPEG';s.render.ffmpeg.format='MPEG4';s.render.ffmpeg.codec='H264';s.render.ffmpeg.constant_rate_factor='HIGH';s.render.filepath='/home/user/kacaurajxz_project/uji-v5-silent.mp4'
s.frame_set(80);bpy.ops.wm.save_as_mainfile(filepath='/home/user/kacaurajxz_project/uji-v5.blend')
if os.environ.get('STILL'):
 s.render.image_settings.file_format='PNG';s.render.filepath='/home/user/kacaurajxz_project/uji-v5-preview.png';bpy.ops.render.render(write_still=True)
else:bpy.ops.render.render(animation=True)
