bl_info = {
    "name": "Building Skeleton",
    "author": "You",
    "version": (1, 0),
    "blender": (3, 0, 0),
    "location": "View3D > N-Panel > MyGen",
    "category": "Add Mesh",
}

import bpy
import bmesh
import random


class MESH_OT_create_box(bpy.types.Operator):
    bl_idname = "mesh.create_box"
    bl_label = "Create mesh"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        # 1. Read parameters from blender tool
        w = context.scene.my_width
        h = context.scene.my_height
        f = context.scene.my_floors 
        gap = context.scene.my_gap
        count_x = context.scene.my_countx
        count_y = context.scene.my_county
        street = context.scene.my_street
        

        # 2. Create new object in Blender
        mesh = bpy.data.meshes.new("Building_Mesh")
        obj = bpy.data.objects.new("Building", mesh)
        context.collection.objects.link(obj)
        
        # for walls
        mat_wall = bpy.data.materials.get("Wall_Mat")
        if not mat_wall:
             mat_wall = bpy.data.materials.new(name = "Wall_Mat")
             mat_wall.use_nodes = True
             nodes = mat_wall.node_tree.nodes
             links = mat_wall.node_tree.links
             
             bsdf = next((n for n in nodes if n.type == 'BSDF_PRINCIPLED'), None)
             if bsdf:
                bsdf.inputs[0].default_value = (0.22, 0.23, 0.25, 1.0)
                bsdf.inputs[2].default_value = 0.85
                
                noise = nodes.new(type="ShaderNodeTexNoise")
                noise.inputs["Scale"].default_value = 25.0
                noise.inputs["Detail"].default_value = 6.0
                
                bump = nodes.new(type="ShaderNodeBump")
                bump.inputs["Strength"].default_value = 0.15
                
                links.new(noise.outputs["Fac"], bump.inputs["Height"])
                links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
                

        # for windows
        mat_glass = bpy.data.materials.get("Glass_Mat")
        if not mat_glass:
            mat_glass = bpy.data.materials.new(name = "Glass_Mat")
            mat_glass.use_nodes = True
            
            bsdf_glass = mat_glass.node_tree.nodes.get("Principled BSDF")
            if bsdf_glass:
                bsdf_glass.inputs["Base Color"].default_value = (0.04, 0.12, 0.18, 1.0)
                bsdf_glass.inputs["Roughness"].default_value = 0.02
                bsdf_glass.inputs["Metallic"].default_value = 0.25
                bsdf_glass.inputs["IOR"].default_value = 1.52
                bsdf_glass.inputs["Coat Weight"].default_value = 1.0
                bsdf_glass.inputs["Coat Roughness"].default_value = 0.01
                
        
        obj.data.materials.append(mat_wall)  # index 0
        obj.data.materials.append(mat_glass) # index 1
        
        # 3. Create geometry with bmesh (in memory)
        bm = bmesh.new()
        
        for x in range(count_x):
            for y in range(count_y):
                
                pos_x = x * (w + street)
                pos_y = y * (w + street)
                
                current_floors = random.randint(1, f)
                
                for i in range(current_floors):  
                              
                    ret = bmesh.ops.create_cube(bm, size=1.0)
                    verts = ret['verts']
                    
                    # X=width, Y=width, Z=high
                    bmesh.ops.scale(bm, vec=(w, w, h), verts=verts)
                    
                    pos_z = (h / 2) + (i * (h + gap))
                    # Raise the building on its half, in order to Z=0
                    bmesh.ops.translate(bm, vec=(pos_x, pos_y, pos_z), verts=verts)
                    
                    
                    # MAKING WINDOWS
                    floor_faces = set(f for v in verts for f in v.link_faces)
                    wall_faces = [face for face in floor_faces if abs(face.normal.z) < 0.1]
                    
                    bmesh.ops.inset_individual(
                        bm,
                        faces=wall_faces,
                        thickness=0.35,
                        depth=0.0,
                        use_relative_offset=False
                    )
                    
                    # Create window face
                    ext_res = bmesh.ops.extrude_discrete_faces(bm, faces=wall_faces)
                    glass_faces = ext_res['faces']
                    
                    
                    # For every window because they have different directions
                    for face in glass_faces:
                        face.material_index = 1
                        # Write face normal before moving
                        n = face.normal.copy()
                        for v in face.verts:
                            v.co -= n * 0.15
                            
                    
                    if i == current_floors - 1:
                        floor_faces = set(face for v in verts for face in v.link_faces)
                        roof_faces = [face for face in floor_faces if face.normal.z > 0.9]
                        
                        bmesh.ops.inset_individual(
                            bm,
                            faces=roof_faces,
                            thickness = 0.3,
                            depth = 0.0,
                            use_relative_offset=False
                        )
                        
                        ext_res = bmesh.ops.extrude_discrete_faces(bm, faces=roof_faces)
                        roof_inner = ext_res['faces']
                        
                        for face in roof_inner:
                            n = face.normal.copy()
                            for v in face.verts:
                                v.co -= n * 0.4

        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.001) 
        
        # 4. transfer geometry form memory into object in Blender, then clear memory
        bm.to_mesh(mesh)   
        bm.free()

        return {'FINISHED'}

# 2. Panel in Blender
class VIEW3D_PT_my_panel(bpy.types.Panel):
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'MyGen'      # Name in N-panel
    bl_label = 'Script'     # Window header

    def draw(self, context):
        layout = self.layout
        # slider for each variable
        layout.prop(context.scene, "my_width")
        layout.prop(context.scene, "my_height")
        layout.prop(context.scene, "my_floors")
        layout.prop(context.scene, "my_gap")
        layout.prop(context.scene, "my_countx")
        layout.prop(context.scene, "my_county")
        layout.prop(context.scene, "my_street")
        # button calls operator with bl_idname
        layout.operator("mesh.create_box")

def register():
    bpy.utils.register_class(MESH_OT_create_box)
    bpy.utils.register_class(VIEW3D_PT_my_panel)
    
    # Declare variables for the interface
    bpy.types.Scene.my_width = bpy.props.FloatProperty(name="Width", default=4.0, min=1.0)
    bpy.types.Scene.my_height = bpy.props.FloatProperty(name="Height", default=3.0, min=1.0)
    bpy.types.Scene.my_floors = bpy.props.IntProperty(name="Floors", default=1, min=1)
    bpy.types.Scene.my_gap = bpy.props.FloatProperty(name="Gap", default=0.0, min=0.0)
    bpy.types.Scene.my_countx = bpy.props.IntProperty(name="Building Count X", default=1, min=1)
    bpy.types.Scene.my_county = bpy.props.IntProperty(name="Building Count Y", default=1, min=1)
    bpy.types.Scene.my_street = bpy.props.FloatProperty(name="Street Width", default=1.0, min=0.0)

def unregister():
    bpy.utils.unregister_class(MESH_OT_create_box)
    bpy.utils.unregister_class(VIEW3D_PT_my_panel)
    del bpy.types.Scene.my_width
    del bpy.types.Scene.my_height
    del bpy.types.Scene.my_floors
    del bpy.types.Scene.my_gap
    del bpy.types.Scene.my_countx
    del bpy.types.Scene.my_county
    del bpy.types.Scene.my_street

if __name__ == "__main__":
    register()
