bl_info = {
    "name": "Building Skeleton",
    "author": "You",
    "version": (1, 0),
    "blender": (3, 0, 0),
    "location": "View3D > N-Panel > MyGen",
    "description": "Building and Neighbourhoods Generator",
    "category": "Add Mesh",
}

import bpy

if "bpy" is locals():
    import importlib
    if "generator" in locals():
        importlib.reload(generator)
    if "ui" in locals():
        importlib.reload(ui)
        

from . import generator
from . import ui 

def register():
    generator.register()
    ui.register()
    
def unregister():
    ui.unregister()
    generator.unregister()

if __name__ == "__main__":
    register()
