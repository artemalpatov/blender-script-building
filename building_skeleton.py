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

# 1. ОПЕРАТОР: Вся логика создания 3D-модели живет здесь
class MESH_OT_create_box(bpy.types.Operator):
    bl_idname = "mesh.create_box"
    bl_label = "Create mesh"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        # 1. Читаем параметры из интерфейса
        w = context.scene.my_width
        h = context.scene.my_height
        f = context.scene.my_floors 
        gap = context.scene.my_gap
        count_x = context.scene.my_countx
        count_y = context.scene.my_county
        street = context.scene.my_street
        

        # 2. Создаем пустой объект в Blender
        mesh = bpy.data.meshes.new("Building_Mesh")
        obj = bpy.data.objects.new("Building", mesh)
        context.collection.objects.link(obj)
        
        # 3. Создаем геометрию через bmesh (в памяти)
        bm = bmesh.new()
        
        for x in range(count_x):
            for y in range(count_y):
                
                pos_x = x * (w + street)
                pos_y = y * (w + street)
                
                current_floors = random.randint(1, f)
                
                for i in range(current_floors):  
                              
                    ret = bmesh.ops.create_cube(bm, size=1.0)
                    verts = ret['verts']
                    
                    # Меняем его размер под наши ползунки (X=ширина, Y=ширина, Z=высота)
                    bmesh.ops.scale(bm, vec=(w, w, h), verts=verts)
                    
                    pos_z = (h / 2) + (i * (h + gap))
                    # Поднимаем на половину высоты, чтобы здание стояло ровно на полу (Z=0)
                    bmesh.ops.translate(bm, vec=(pos_x, pos_y, pos_z), verts=verts)
                    
                    floor_faces = set(f for v in verts for f in v.link_faces)
                    wall_faces = [face for face in floor_faces if abs(face.normal.z) < 0.1]
                    
                    bmesh.ops.inset_individual(
                        bm,
                        faces=wall_faces,
                        thickness=0.35,
                        depth=0.0,
                        use_relative_offset=False
                    )
                    
                    # 3. Создаем прямые откосы через экструдирование
                    ext_res = bmesh.ops.extrude_discrete_faces(bm, faces=wall_faces)
                    glass_faces = ext_res['faces']
                    
                    # 4. Задвигаем только новые стекла внутрь на 8 см
                    # Важно: собираем уникальные вершины через set(), чтобы не сдвигать общие углы дважды!
                    
                    
                    # Так как для каждого окна направление свое, двигаем каждое окно отдельно:
                    for face in glass_faces:
                        # Запоминаем направление нормали ДО сдвига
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


        # 4. Переносим геометрию из памяти в объект и чистим память
        bm.to_mesh(mesh)   
        bm.free()

        return {'FINISHED'}

# 2. ПАНЕЛЬ: Отвечает только за отрисовку кнопок и ползунков
class VIEW3D_PT_my_panel(bpy.types.Panel):
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'MyGen'      # Название вкладки в N-панели
    bl_label = 'Script'     # Заголовок окна

    def draw(self, context):
        layout = self.layout
        # Привязываем ползунки к переменным сцены
        layout.prop(context.scene, "my_width")
        layout.prop(context.scene, "my_height")
        layout.prop(context.scene, "my_floors")
        layout.prop(context.scene, "my_gap")
        layout.prop(context.scene, "my_countx")
        layout.prop(context.scene, "my_county")
        layout.prop(context.scene, "my_street")
        # Кнопка вызывает оператор по его bl_idname
        layout.operator("mesh.create_box")

# 3. РЕГИСТРАЦИЯ: Связываем наш код с Blender
def register():
    bpy.utils.register_class(MESH_OT_create_box)
    bpy.utils.register_class(VIEW3D_PT_my_panel)
    
    # Объявляем переменные для интерфейса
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
