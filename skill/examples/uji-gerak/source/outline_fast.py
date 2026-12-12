import bpy,os
s=bpy.context.scene;s.render.use_freestyle=False;bpy.context.view_layer.use_pass_normal=True;s.use_nodes=True
n=s.node_tree.nodes;n.clear();links=s.node_tree.links
rl=n.new('CompositorNodeRLayers');edge=n.new('CompositorNodeFilter');edge.filter_type='SOBEL';links.new(rl.outputs['Normal'],edge.inputs['Image'])
ramp=n.new('CompositorNodeValToRGB');ramp.color_ramp.elements[0].position=.25;ramp.color_ramp.elements[0].color=(1,1,1,1);ramp.color_ramp.elements[1].position=.70;ramp.color_ramp.elements[1].color=(.25,.22,.2,1);links.new(edge.outputs['Image'],ramp.inputs[0])
mix=n.new('CompositorNodeMixRGB');mix.blend_type='MULTIPLY';mix.inputs[0].default_value=.42;links.new(rl.outputs['Image'],mix.inputs[1]);links.new(ramp.outputs[0],mix.inputs[2]);out=n.new('CompositorNodeComposite');links.new(mix.outputs[0],out.inputs[0])
s.frame_set(80);bpy.ops.wm.save_as_mainfile(filepath='/home/user/kacaurajxz_project/uji-v5-fast.blend')
if os.environ.get('PREVIEW'):
 s.render.image_settings.file_format='PNG';s.render.filepath='/home/user/kacaurajxz_project/uji-v5-fast-preview.png';bpy.ops.render.render(write_still=True)
