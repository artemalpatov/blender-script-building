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

# 1. ОПЕРАТОР: Вся логика создания 3D-модели живет здесь
class MESH_OT_create_box(bpy.types.Operator):
    bl_idname = "mesh.create_box"
    bl_label = "Создать коробку"
    bl_options = {'REGISTER', 'UNDO'}

    def execute(self, context):
        # 1. Читаем параметры из интерфейса
        w = context.scene.my_width
        h = context.scene.my_height

        # 2. Создаем пустой объект в Blender
        mesh = bpy.data.meshes.new("Building_Mesh")
        obj = bpy.data.objects.new("Building", mesh)
        context.collection.objects.link(obj)

        # 3. Создаем геометрию через bmesh (в памяти)
        bm = bmesh.new()
        bmesh.ops.create_cube(bm, size=1.0) # Базовый куб 1x1x1 метр
        
        # Меняем его размер под наши ползунки (X=ширина, Y=ширина, Z=высота)
        bmesh.ops.scale(bm, vec=(w, w, h), verts=bm.verts)
        
        # Поднимаем на половину высоты, чтобы здание стояло ровно на полу (Z=0)
        bmesh.ops.translate(bm, vec=(0, 0, h / 2), verts=bm.verts)

        # 4. Переносим геометрию из памяти в объект и чистим память
        bm.to_mesh(mesh)
        bm.free()

        return {'FINISHED'}

# 2. ПАНЕЛЬ: Отвечает только за отрисовку кнопок и ползунков
class VIEW3D_PT_my_panel(bpy.types.Panel):
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = 'MyGen'      # Название вкладки в N-панели
    bl_label = 'Генератор'     # Заголовок окна

    def draw(self, context):
        layout = self.layout
        # Привязываем ползунки к переменным сцены
        layout.prop(context.scene, "my_width")
        layout.prop(context.scene, "my_height")
        # Кнопка вызывает оператор по его bl_idname
        layout.operator("mesh.create_box")

# 3. РЕГИСТРАЦИЯ: Связываем наш код с Blender
def register():
    bpy.utils.register_class(MESH_OT_create_box)
    bpy.utils.register_class(VIEW3D_PT_my_panel)
    
    # Объявляем переменные для интерфейса
    bpy.types.Scene.my_width = bpy.props.FloatProperty(name="Ширина", default=4.0, min=1.0)
    bpy.types.Scene.my_height = bpy.props.FloatProperty(name="Высота", default=3.0, min=1.0)

def unregister():
    bpy.utils.unregister_class(MESH_OT_create_box)
    bpy.utils.unregister_class(VIEW3D_PT_my_panel)
    del bpy.types.Scene.my_width
    del bpy.types.Scene.my_height

if __name__ == "__main__":
    register()
