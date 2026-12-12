import bpy, math, os
s=bpy.context.scene
# Reduce the prominent protruding eyes of V3: compact near-flat cartoon features.
for o in s.objects:
 if o.name.startswith('eye white'):
  o.scale=(.058,.012,.075); o.location.y=-.307 if o.parent.name=='Dimas head' else -.405
 elif o.name.startswith('pupil'):
  o.scale=(.029,.008,.044);o.location.y=-.32 if o.parent.name=='Dimas head' else -.415
 elif o.name.startswith('eye glint'):
  o.scale=(.009,.005,.012);o.location.y=-.328 if o.parent.name=='Dimas head' else -.425
 elif o.name.startswith('blush'):
  o.scale.x*=.7;o.scale.y*=.65;o.scale.z*=.7
# Tilt the shaft so the curved canopy is centred between the two walkers.
umb=bpy.data.objects['Umbrella']; canopy=bpy.data.objects['Sewn curved canopy']; canopy.location.y=-.73
shaft=bpy.data.objects['umbrella shaft'];shaft.rotation_euler.x=math.atan(.73/1.9);shaft.location.y=-.365
bpy.data.objects['umbrella tip'].location.y=-.73
# Adjust forward walking spacing; retain the original keyed trajectory.
# smooth shading for round geometry, keep cubic geometry's explicit bevel and weighted normals.
for o in s.objects:
 if o.type=='MESH' and (o.name.startswith(('hand','sleeve','hijab','leaf cluster','flower','leaves','hair tuft'))):
  for p in o.data.polygons:p.use_smooth=True
s.render.engine='CYCLES';s.cycles.samples=2;s.cycles.use_denoising=True
s.render.resolution_x=720;s.render.resolution_y=1280;s.render.resolution_percentage=100
s.render.fps=12;s.frame_start=228;s.frame_end=323
s.render.image_settings.file_format='FFMPEG';s.render.ffmpeg.format='MPEG4';s.render.ffmpeg.codec='H264';s.render.ffmpeg.constant_rate_factor='HIGH';s.render.filepath='/home/user/kacaurajxz_project/uji-v4-tanpa-suara.mp4'
s.frame_set(260);bpy.ops.wm.save_as_mainfile(filepath='/home/user/kacaurajxz_project/uji-v4.blend')
if os.environ.get('PREVIEW_ONLY'):
 s.render.image_settings.file_format='PNG';s.render.filepath='/home/user/kacaurajxz_project/uji-v4-preview.png';bpy.ops.render.render(write_still=True)
else:bpy.ops.render.render(animation=True)
