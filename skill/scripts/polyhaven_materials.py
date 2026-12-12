"""Blender: buat tiga material PBR Poly Haven. Opsional terapkan ke objek aktif.
blender -b scene.blend --python scripts/polyhaven_materials.py -- --apply-active brick_wall_04 --output hasil.blend
Tanpa argumen: hanya membuat material di sesi saat ini; simpan file secara manual.
"""
import os, sys, argparse
import bpy

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSET_ROOT = os.path.join(ROOT, 'assets', 'polyhaven')
ASSETS = ('brick_wall_04', 'concrete_floor_01', 'wood_floor_deck')

def create_material(asset, normal_strength=0.65):
    folder = os.path.join(ASSET_ROOT, asset)
    paths = {k: os.path.join(folder, asset + '_' + suffix + '_1k.jpg')
             for k, suffix in [('diff','diff'), ('normal','nor_gl'), ('rough','rough')]}
    for path in paths.values():
        if not os.path.isfile(path):
            raise FileNotFoundError(path)
    mat = bpy.data.materials.get('PolyHaven_' + asset) or bpy.data.materials.new('PolyHaven_' + asset)
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    nodes.clear()
    links = mat.node_tree.links
    out = nodes.new('ShaderNodeOutputMaterial'); out.location = (600, 0)
    bsdf = nodes.new('ShaderNodeBsdfPrincipled'); bsdf.location = (300, 0)
    links.new(bsdf.outputs['BSDF'], out.inputs['Surface'])
    uv = nodes.new('ShaderNodeTexCoord'); uv.location = (-950, 0)
    mapping = nodes.new('ShaderNodeMapping'); mapping.location = (-740, 0)
    links.new(uv.outputs['UV'], mapping.inputs['Vector'])
    images = {}
    for i, (key, path) in enumerate(paths.items()):
        tex = nodes.new('ShaderNodeTexImage'); tex.label = key; tex.location = (-480, 250-i*280)
        tex.image = bpy.data.images.load(path, check_existing=True)
        tex.image.colorspace_settings.name = 'sRGB' if key == 'diff' else 'Non-Color'
        links.new(mapping.outputs['Vector'], tex.inputs['Vector'])
        images[key] = tex
    links.new(images['diff'].outputs['Color'], bsdf.inputs['Base Color'])
    links.new(images['rough'].outputs['Color'], bsdf.inputs['Roughness'])
    normal = nodes.new('ShaderNodeNormalMap'); normal.space = 'TANGENT'; normal.location = (-100, -240)
    normal.inputs['Strength'].default_value = normal_strength
    links.new(images['normal'].outputs['Color'], normal.inputs['Color'])
    links.new(normal.outputs['Normal'], bsdf.inputs['Normal'])
    return mat

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--apply-active', choices=ASSETS)
    parser.add_argument('--output')
    parser.add_argument('--strength', type=float, default=0.65)
    args = parser.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])
    if not 0 <= args.strength <= 1:
        parser.error('--strength harus antara 0 dan 1')
    mats = {a:create_material(a, args.strength) for a in ASSETS}
    if args.apply_active:
        obj = bpy.context.view_layer.objects.active
        if obj is None or obj.type != 'MESH':
            raise RuntimeError('Pilih/aktifkan objek mesh pada file .blend sebelum menjalankan --apply-active.')
        if not obj.data.uv_layers:
            raise RuntimeError('Objek mesh tidak memiliki UV map; unwrap dahulu.')
        if obj.data.materials: obj.data.materials[0] = mats[args.apply_active]
        else: obj.data.materials.append(mats[args.apply_active])
    if args.output:
        bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(args.output))
    print('Poly Haven PBR materials created:', ', '.join(mats))

if __name__ == '__main__':
    main()
