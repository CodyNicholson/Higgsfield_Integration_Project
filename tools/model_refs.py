#!/usr/bin/env python3
"""Free full-body costume pictures, rendered from the game's own 3D models.

    python3 tools/model_refs.py Mirren Tobin CassianPirate        # portrait names

Writes bible/models/<Name>_front.png, _side.png (three-quarter) and _back.png with clear backgrounds, and
bible/models/<Name>.png with all three side by side. Reads the game's models and changes nothing there.
They sit in their own folder because a picture in bible/characters/ replaces that character's portrait.
The models are simpler than the portraits: take the face from the portrait and the outfit from here.
"""
import math
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODELS = ROOT.parent / "Ransom_Skies_Unity_Project/Assets/Game/Art/Kit/Models"
OUT = ROOT / "bible/models"
BLENDER = os.environ.get("BLENDER", "/Applications/Blender.app/Contents/MacOS/Blender")
VIEWS = {"front": 0, "side": -38, "back": 180}


def render(names):
    import bpy
    from mathutils import Vector

    for name in names:
        bpy.ops.wm.read_factory_settings(use_empty=True)
        bpy.ops.import_scene.gltf(filepath=str(MODELS / f"SK_{name}_HQ.glb"))
        scene = bpy.context.scene
        rig = next(o for o in scene.objects if o.type == "ARMATURE")
        idle = next(a for a in bpy.data.actions if a.name.lower().startswith("idle"))
        rig.animation_data_create()
        for track in rig.animation_data.nla_tracks:
            track.mute = True
        rig.animation_data.action = idle
        if getattr(rig.animation_data, "action_slot", 1) is None and idle.slots:
            rig.animation_data.action_slot = idle.slots[0]
        scene.frame_set(int(idle.frame_range[0]))
        skinned = [o for o in scene.objects if o.type == "MESH" and any(m.type == "ARMATURE" for m in o.modifiers)]
        for o in scene.objects:
            o.hide_render = o.type == "MESH" and o not in skinned

        for mat in bpy.data.materials:  # Workbench draws the active texture, which is the glow map until it's changed
            shader = next((n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None) if mat.node_tree else None
            colour = shader and shader.inputs["Base Color"].links
            if colour and colour[0].from_node.type == "TEX_IMAGE":
                mat.node_tree.nodes.active = colour[0].from_node

        graph, points = bpy.context.evaluated_depsgraph_get(), []
        for o in skinned:
            posed = o.evaluated_get(graph)
            points += [posed.matrix_world @ v.co for v in posed.data.vertices]
        low, high = (Vector([f(p[i] for p in points) for i in range(3)]) for f in (min, max))
        centre, tall = (low + high) / 2, (high.z - low.z) * 1.04

        scene.render.engine = "BLENDER_WORKBENCH"
        shading = scene.display.shading
        shading.light, shading.color_type, shading.show_cavity = "STUDIO", "TEXTURE", True
        shading.show_object_outline, shading.object_outline_color = True, (0.006, 0.01, 0.035)
        scene.display.render_aa = "16"
        scene.view_settings.view_transform = "Standard"
        scene.render.film_transparent = True
        scene.render.resolution_x, scene.render.resolution_y = 1100, 1200
        scene.render.image_settings.file_format, scene.render.image_settings.color_mode = "PNG", "RGBA"
        cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam"))
        cam.data.type, cam.data.sensor_fit, cam.data.ortho_scale = "ORTHO", "VERTICAL", tall
        scene.collection.objects.link(cam)
        scene.camera = cam
        for view, yaw in VIEWS.items():
            a = math.radians(yaw)
            cam.location = centre + Vector((math.sin(a), -math.cos(a), 0.04)) * tall * 3
            cam.rotation_euler = (centre - cam.location).to_track_quat("-Z", "Y").to_euler()
            scene.render.filepath = str(OUT / f"{name}_{view}.png")
            bpy.ops.render.render(write_still=True)
        print(f"[refs] {name}")


def main():
    names = sys.argv[1:]
    if not names:
        sys.exit(__doc__)
    missing = [n for n in names if not (MODELS / f"SK_{n}_HQ.glb").exists()]
    if missing:
        sys.exit(f"No model in the game for: {', '.join(missing)}")
    OUT.mkdir(parents=True, exist_ok=True)
    run = subprocess.run([BLENDER, "-b", "--factory-startup", "--python-exit-code", "1", "--python", __file__, "--", *names],
                         capture_output=True, text=True)
    if run.returncode:
        sys.exit((run.stdout + run.stderr)[-3000:])
    for name in names:
        views = [str(OUT / f"{name}_{v}.png") for v in VIEWS]
        subprocess.run(["magick", *views, "-background", "#d3d8e0", "-alpha", "remove", "+append", "-resize", "x900", str(OUT / f"{name}.png")], check=True)
        print("Wrote", (OUT / f"{name}.png").relative_to(ROOT))


if __name__ == "__main__":
    if "--" in sys.argv:
        render(sys.argv[sys.argv.index("--") + 1:])
    else:
        main()
