import bpy, bmesh
sc = bpy.context.scene
print('scene', sc.name)
root = sc.objects['Runner']
def anc(o):
    while o.parent:
        o = o.parent
        if o == root: return True
    return False
n = 0
for o in sc.objects:
    if anc(o):
        o.hide_render = True; o.hide_viewport = True; n += 1
print('hidden', n)
m = bpy.data.materials.new('blob'); m.use_nodes = True
b = next((x for x in m.node_tree.nodes if x.type == 'BSDF_PRINCIPLED'), None)
if b is None:
    b = m.node_tree.nodes.new('ShaderNodeBsdfPrincipled')
    out = next((x for x in m.node_tree.nodes if x.type == 'OUTPUT_MATERIAL'), None) or m.node_tree.nodes.new('ShaderNodeOutputMaterial')
    m.node_tree.links.new(b.outputs['BSDF'], out.inputs['Surface'])
b.inputs['Base Color'].default_value = (0.9, 0.5, 0.4, 1); b.inputs['Roughness'].default_value = 0.8
bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=20, radius=1)
me = bpy.data.meshes.new('blob'); bm.to_mesh(me); bm.free()
for p in me.polygons: p.use_smooth = True
me.materials.append(m)
ob = bpy.data.objects.new('Blob', me); sc.collection.objects.link(ob)
ob.parent = root; ob.scale = (0.24, 0.24, 0.84); ob.location = (0, 0, 0.84)
sc.render.filepath = '//frames_blob/f_'
