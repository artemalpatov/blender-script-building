# Procedural Building & City Block Generator (Blender Add-on)

A lightweight, modular Blender Python add-on (`bpy` + `bmesh`) for generating parametric buildings and city blocks with customizable dimensions, window recesses, roof parapets, and procedural PBR materials.

![Demo Preview](demo.gif)
*(Замените `demo.gif` на скриншот или гифку вашего квартала в Blender)*

## ✨ Features

* **Parametric City Blocks:** Generate grids of buildings along X and Y axes with adjustable street widths and randomized floor counts.
* **Modular Architecture:** Built directly in memory using `bmesh` for fast mesh generation without viewport overhead.
* **Architectural Details:** Automated window insets with 90-degree reveals and roof parapet generation on top floors.
* **Built-in PBR Materials:** Automatically generates and assigns procedural concrete (`Wall_Mat`) and tinted reflective glass (`Glass_Mat`) shaders.
* **Game-Engine Ready:** Merges overlapping floor vertices (`remove_doubles`) to output clean, manifold geometry ready for export to Unity, Unreal Engine, or Godot.
* **Clean N-Panel UI:** Intuitive controls located directly in the 3D Viewport sidebar (`N-Panel > MyGen`).

## 📂 Project Structure

```text
building_process/
├── __init__.py      # Add-on metadata (bl_info) and module registration
├── generator.py     # Core bmesh geometry generation and PBR shader setup
└── ui.py            # N-Panel interface and scene properties
```

## 🚀 Installation

1. Download the latest `building_process.zip` from the [Releases](../../releases) page.
2. Open Blender (`3.0+` / `4.x` / `5.x`).
3. Go to **Edit → Preferences → Add-ons**.
4. Click **Install...** (or *Install from Disk...*), select the downloaded `.zip` file, and enable **Add Mesh: Procedural Building Generator**.

## 🎮 Usage

1. Open the 3D Viewport and press **`N`** to open the sidebar.
2. Navigate to the **MyGen** tab.
3. Adjust building parameters (*Width, Height, Floors, Gap, Building Count X/Y, Street Width*).
4. Click **Create mesh** to generate the block.
5. *(Optional)* Switch to **Material Preview** (`Z`) to inspect the procedural concrete and glass shaders.

## 🛠 Roadmap & Future Improvements

- [ ] Floor instancing (linked duplicates) for large-scale city optimization.
- [ ] Spline-based building placement along Bezier curves.
- [ ] Automated Smart UV projection for custom game textures.
