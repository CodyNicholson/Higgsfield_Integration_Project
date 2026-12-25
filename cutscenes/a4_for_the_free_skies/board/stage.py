"""Renders the game's own ships and decks as cut-out plates for draw.py. Free.

    Blender -b --factory-startup --python stage.py -- <out folder> [plate ...]

Writes <plate>.png, 1280x720 with a clear background. Models face -y, so turn 90 points a bow at screen right.
The Gale is always on the left and flies towards the camera, so the guns on her near side point right, at Ria.
"""
import math
import sys
from pathlib import Path

import bpy
from mathutils import Matrix, Vector

ROOT = Path(__file__).resolve().parents[4]
MODELS = ROOT / "Ransom_Skies_Unity_Project/Assets/Game/Art/Kit/Models"
PALETTES = ROOT / "Blender_Assets_Project/assets/textures/production"
RUNNER, GALE = "SM_Ship_SmugglerRunner", "SM_Ship_SovereignGaleGoldBlackRed"
# cast: (model, palette or None, position, turn, pitch, roll)
PLATES = {
    "runner": dict(cam=(4, -34, 7), look=(0, 0, 5.2), lens=50, cast=[(RUNNER, "Crimson", (0, 0, 0), 90, 0, 0)]),
    "runner_hit": dict(cam=(4, -34, 7), look=(0, 0, 5.2), lens=50, cast=[(RUNNER, "Crimson", (0, 0, 0), 84, 17, 9)]),
    "runner_fall": dict(cam=(2, -40, 28), look=(0, 0, 5), lens=46, cast=[(RUNNER, "Crimson", (0, 0, 0), 78, 48, 16)]),
    "free_a": dict(cam=(4, -34, 7), look=(0, 0, 5.2), lens=50, cast=[(RUNNER, "Scrap", (0, 0, 0), 84, 0, 0)]),
    "free_b": dict(cam=(4, -34, 7), look=(0, 0, 5.2), lens=50, cast=[(RUNNER, "Emerald", (0, 0, 0), 96, 0, 0)]),
    "gale": dict(cam=(4, -80, 10), look=(0, 0, 13), lens=62, cast=[(GALE, None, (0, 0, 0), -42, 0, 0)]),
    "gale_guns": dict(cam=(19, -27, 7.5), look=(6.5, 0, 6.2), lens=40, cast=[(GALE, None, (0, 0, 0), -14, 0, 0)]),
    "gale_ahead": dict(cam=(2, -74, 3), look=(0, 0, 13), lens=62, cast=[(GALE, None, (0, 0, 0), 16, 0, 0)]),
    "quarterdeck": dict(cam=(1.2, -4.6, 2.3), look=(-1.2, 2, 3.0), lens=30, cast=[("SM_Env_GaleQuarterdeck", None, (0, 0, 0), 0, 0, 0)]),
    "helm": dict(cam=(0.4, -4.7, 2.2), look=(0.4, 2, 2.6), lens=30, cast=[("SM_Env_Deck_SmugglerRunner", "Crimson", (0, 0, 0), 0, 0, 0)]),
}


def build(name, plate, out):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    for model, palette, at, turn, pitch, roll in plate["cast"]:
        before = set(scene.objects)
        bpy.ops.import_scene.gltf(filepath=str(MODELS / f"{model}_HQ.glb"))
        middle = Vector((0, 0, 5))
        spin = Matrix.Translation(Vector(at) + middle) @ Matrix.Rotation(math.radians(turn), 4, "Z") @ Matrix.Rotation(math.radians(pitch), 4, "X") @ Matrix.Rotation(math.radians(roll), 4, "Y") @ Matrix.Translation(-middle)
        for o in set(scene.objects) - before:
            if o.parent is None:
                o.matrix_world = spin @ o.matrix_world
        if palette:
            image = bpy.data.images.load(str(PALETTES / f"T_Palette_{palette}_HQ.png"), check_existing=True)
            for mat in {s.material for o in set(scene.objects) - before if o.type == "MESH" for s in o.material_slots}:
                for node in mat.node_tree.nodes:
                    if node.type == "TEX_IMAGE" and "Palette" in node.image.name:
                        node.image = image
    for mat in bpy.data.materials:
        shader = next((n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None) if mat.node_tree else None
        links = shader and shader.inputs["Base Color"].links
        if links and links[0].from_node.type == "TEX_IMAGE":
            mat.node_tree.nodes.active = links[0].from_node
    cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam"))
    scene.collection.objects.link(cam)
    scene.camera, cam.data.lens, cam.data.clip_end = cam, plate["lens"], 500
    cam.location = plate["cam"]
    cam.rotation_euler = (Vector(plate["look"]) - cam.location).to_track_quat("-Z", "Y").to_euler()
    scene.render.engine = "BLENDER_WORKBENCH"
    shading = scene.display.shading
    shading.light, shading.color_type, shading.show_cavity, shading.show_shadows = "STUDIO", "TEXTURE", True, True
    shading.show_object_outline, shading.object_outline_color = True, (0.006, 0.01, 0.035)
    scene.display.render_aa = "16"
    scene.view_settings.view_transform = "Standard"
    scene.view_settings.exposure = 0.5
    scene.render.film_transparent = True
    scene.render.resolution_x, scene.render.resolution_y = 1280, 720
    scene.render.image_settings.file_format, scene.render.image_settings.color_mode = "PNG", "RGBA"
    scene.render.filepath = str(out / f"{name}.png")
    bpy.ops.render.render(write_still=True)


args = sys.argv[sys.argv.index("--") + 1:]
folder = Path(args[0])
folder.mkdir(parents=True, exist_ok=True)
for n in args[1:] or PLATES:
    build(n, PLATES[n], folder)
