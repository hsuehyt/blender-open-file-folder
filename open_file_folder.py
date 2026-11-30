bl_info = {
    "name": "Open File Folder",
    "author": "hsuehyt",
    "version": (1, 0, 0),
    "blender": (4, 2, 0),
    "location": "File menu / 3D Viewport > Sidebar (N) > Shelf",
    "description": "Open the current .blend file's folder in Explorer/Finder, with the file selected",
    "doc_url": "https://github.com/hsuehyt/blender-open-file-folder",
    "category": "System",
}

import os
import subprocess
import sys

import bpy


class WM_OT_open_file_folder(bpy.types.Operator):
    bl_idname = "wm.open_file_folder"
    bl_label = "Open File Folder"
    bl_description = "Open the folder of the current .blend file, with the file selected"

    def execute(self, context):
        fp = bpy.data.filepath
        if not fp:
            self.report({'WARNING'}, "Save the file first")
            return {'CANCELLED'}
        fp = os.path.normpath(fp)
        try:
            if sys.platform == "win32":
                subprocess.Popen(["explorer", "/select,", fp])
            elif sys.platform == "darwin":
                subprocess.Popen(["open", "-R", fp])
            else:
                bpy.ops.wm.path_open(filepath=os.path.dirname(fp))
        except Exception as e:
            self.report({'ERROR'}, f"Could not open folder: {e}")
            return {'CANCELLED'}
        return {'FINISHED'}


class VIEW3D_PT_open_file_folder_shelf(bpy.types.Panel):
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Shelf"
    bl_label = "My Shelf"

    def draw(self, context):
        self.layout.operator(WM_OT_open_file_folder.bl_idname, icon='FILE_FOLDER')


def menu_func(self, context):
    self.layout.separator()
    self.layout.operator(WM_OT_open_file_folder.bl_idname, icon='FILE_FOLDER')


classes = (WM_OT_open_file_folder, VIEW3D_PT_open_file_folder_shelf)


def register():
    for c in classes:
        bpy.utils.register_class(c)
    bpy.types.TOPBAR_MT_file.append(menu_func)


def unregister():
    bpy.types.TOPBAR_MT_file.remove(menu_func)
    for c in reversed(classes):
        bpy.utils.unregister_class(c)


if __name__ == "__main__":
    register()
