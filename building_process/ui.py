import bpy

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
    bpy.utils.unregister_class(VIEW3D_PT_my_panel)
    del bpy.types.Scene.my_width
    del bpy.types.Scene.my_height
    del bpy.types.Scene.my_floors
    del bpy.types.Scene.my_gap
    del bpy.types.Scene.my_countx
    del bpy.types.Scene.my_county
    del bpy.types.Scene.my_street