# blender-open-file-folder

A tiny **Blender** add-on that opens the current `.blend` file's folder in **Explorer** (Windows) or **Finder** (macOS) with the file already selected. It's like a one-click button on a Maya custom shelf.

> Tested on Windows 11 with Blender 5.3.0 (November 2026). It should work on Blender 4.2 or newer.

---

## Where the button appears

**File → Open File Folder**, right below **Open…**.

![Open File Folder in Blender's File menu](images/file-menu.png)

If the file hasn't been saved yet, Blender shows the warning "Save the file first" instead.

---

## Install

1. Download [`open_file_folder.py`](https://raw.githubusercontent.com/hsuehyt/blender-open-file-folder/main/open_file_folder.py). Right-click the link → **Save link as…**
2. In Blender, open **Edit → Preferences → Add-ons**.
3. Click the **⌄** dropdown at the top right → **Install from Disk…** and choose `open_file_folder.py`.
4. Make sure **Open File Folder** is ticked.

If **Auto-Save Preferences** is on (it is by default), the add-on stays on after you restart Blender. If it's off, click **Save Preferences** at the bottom left of the Preferences window.

---

## Tip: make it a shelf button with Quick Favorites

Open the **File** menu, right-click **Open File Folder** → **Add to Quick Favorites**. From then on, press **Q** in the 3D Viewport to open your Quick Favorites menu from anywhere. It works like a Maya shelf, and you can add any other button or menu item the same way.

---

## How it works

| Platform | Command |
|---|---|
| Windows | `explorer /select,<file>` (opens the folder with the file selected) |
| macOS | `open -R <file>` (reveals the file in Finder) |
| Linux | `bpy.ops.wm.path_open` on the folder |

---

## Uninstall

**Edit → Preferences → Add-ons**, find **Open File Folder**, click **⌄** → **Uninstall**.

---

## License

[MIT](LICENSE)
