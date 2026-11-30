bl_info = {
    "name": "Open File Folder",
    "author": "hsuehyt",
    "version": (1, 1, 0),
    "blender": (4, 2, 0),
    "location": "File > Open File Folder (below Open...) / 3D Viewport > Sidebar (N) > Shelf",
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


# --- File menu: insert the item right below "Open..." -----------------------
# Blender menus only support append/prepend, so we wrap the File menu's own
# draw function with a layout proxy that adds our item after "wm.open_mainfile".
# If that fails (e.g. the File menu changes in a future Blender), we fall back
# to appending the item at the bottom of the menu.

class _LayoutProxy:
    def __init__(self, layout):
        object.__setattr__(self, "_layout", layout)

    def __getattr__(self, name):
        return getattr(self._layout, name)

    def __setattr__(self, name, value):
        setattr(self._layout, name, value)

    def operator(self, idname, *args, **kwargs):
        result = self._layout.operator(idname, *args, **kwargs)
        if idname == "wm.open_mainfile":
            self._layout.operator(WM_OT_open_file_folder.bl_idname, icon='FOLDER_REDIRECT')
        return result


class _MenuProxy:
    def __init__(self, menu):
        self._menu = menu
        self.layout = _LayoutProxy(menu.layout)

    def __getattr__(self, name):
        return getattr(self._menu, name)


_wrapped = None   # (index, original draw function)


def _noop(self, context):
    pass


def _find_file_menu_draw():
    funcs = getattr(bpy.types.TOPBAR_MT_file.draw, "_draw_funcs", None)
    if not funcs:
        # The draw-function list only exists once something has been appended.
        bpy.types.TOPBAR_MT_file.append(_noop)
        funcs = getattr(bpy.types.TOPBAR_MT_file.draw, "_draw_funcs", None)
    if not funcs:
        return None, None
    for i, f in enumerate(funcs):
        if getattr(f, "__qualname__", "") == "TOPBAR_MT_file.draw":
            return funcs, i
    return None, None


def _make_wrapper(original):
    def draw_with_open_file_folder(self, context):
        original(_MenuProxy(self), context)
    draw_with_open_file_folder._open_file_folder_original = original
    return draw_with_open_file_folder


def menu_func(self, context):
    self.layout.separator()
    self.layout.operator(WM_OT_open_file_folder.bl_idname, icon='FOLDER_REDIRECT')


def _install_menu():
    global _wrapped
    funcs, i = _find_file_menu_draw()
    if funcs is not None:
        original = funcs[i]
        funcs[i] = _make_wrapper(original)
        _wrapped = (i, original)
    else:
        bpy.types.TOPBAR_MT_file.append(menu_func)


def _uninstall_menu():
    global _wrapped
    if _wrapped is not None:
        funcs = getattr(bpy.types.TOPBAR_MT_file.draw, "_draw_funcs", [])
        for j, f in enumerate(funcs):
            original = getattr(f, "_open_file_folder_original", None)
            if original is not None:
                funcs[j] = original
        _wrapped = None
        try:
            bpy.types.TOPBAR_MT_file.remove(_noop)
        except Exception:
            pass
    else:
        try:
            bpy.types.TOPBAR_MT_file.remove(menu_func)
        except Exception:
            pass


classes = (WM_OT_open_file_folder, VIEW3D_PT_open_file_folder_shelf)


def register():
    for c in classes:
        bpy.utils.register_class(c)
    _install_menu()


def unregister():
    _uninstall_menu()
    for c in reversed(classes):
        bpy.utils.unregister_class(c)


if __name__ == "__main__":
    register()
