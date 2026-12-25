"""Poses the game's own models on the Iron Maw's deck and renders one plate per panel. Free. Run by draw.py.

    Blender -b --factory-startup --python stage.py -- <out folder> [plate ...]

Writes <plate>.png and heads.json: where each head is in the picture, and how big, so draw.py can put the portraits there.
Deck: x runs left to right, the camera stands at -y. The captain is always left, Krag right, the open bay doors behind him.
"""
import json
import math
import sys
from pathlib import Path

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Matrix, Vector

ROOT = Path(__file__).resolve().parents[4]
MODELS = ROOT / "Ransom_Skies_Unity_Project/Assets/Game/Art/Kit/Models"
FLOOR = 0.6
# who: (clip, part of the clip 0-1, x, y, turn[, twist]). Turn 0 faces the camera, 90 faces right, -90 faces left.
# Twist turns the weapon round its own shaft, so the anchor never shows edge-on. Heads that get a portrait are left out.
SLAM = dict(cam=(-0.3, -7.6, 1.5), look=(-0.3, 0.2, 2.05), lens=34)
# The captain is not posed here: his 3D model is too stocky to match the prologue movie. draw.py adds him from hero.py.
PLATES = {
    "maw": dict(ship=True, cam=(-24, -36, 1), look=(2.5, 0, 9), lens=44, cast={}),
    "wide_start": dict(cam=(-3.75, -4.1, 2.3), look=(0.6, 0.2, 1.75), lens=33, cast=dict(Krag=("Idle", 0, 1.9, 0.3, -48, 75))),
    "wide_end": dict(cam=(-3.35, -3.75, 2.2), look=(0.75, 0.2, 1.8), lens=34, cast=dict(Krag=("Idle", 0, 1.9, 0.3, -48, 75))),
    "krag_bg": dict(cam=(0.4, -3.6, 1.0), look=(3.1, 1.0, 2.5), lens=38, cast={}),
    "captain_bg": dict(cam=(-0.8, -3.4, 1.7), look=(-3.0, 1.0, 2.2), lens=40, cast={}),
    "slam_start": dict(SLAM, cast=dict(Krag=("AnchorSlam", 0.42, 1.35, 0.2, -66))),
    "slam_end": dict(SLAM, cast=dict(Krag=("AnchorSlam", 0.62, 0.95, 0.2, -66))),
    "clash": dict(cam=(0.05, -4.2, 1.9), look=(0.05, 0.1, 2.0), lens=40, cast=dict(Krag=("Idle", 0, 1.05, 0.1, -46))),
    "taunt": dict(cam=(-0.2, -3.1, 1.6), look=(1.45, 0.4, 2.1), lens=36, cast=dict(Krag=("Idle", 0, 1.9, 0.3, -42))),
    "square_off": dict(cam=(1.9, -7.2, 4.1), look=(1.75, 0.3, 1.15), lens=29, cast=dict(Krag=("Idle", 0, 3.0, 0.2, -52))),
}
WEAPON = {"Vane": "SM_Prop_ScrapCutlass", "Krag": "SM_Prop_AnchorHammer"}


def load(name):
    before = set(bpy.context.scene.objects)
    bpy.ops.import_scene.gltf(filepath=str(MODELS / f"{name}_HQ.glb"))
    return [o for o in bpy.context.scene.objects if o not in before]


def navy_jacket(mesh):
    """The movies put the captain in his portrait's navy jacket, but the model wears a brown jerkin over white sleeves."""
    navy = bpy.data.materials.new("Navy")
    navy.diffuse_color = (0.022, 0.032, 0.085, 1)
    mesh.data.materials.append(navy)
    slot, uv = len(mesh.data.materials) - 1, mesh.data.uv_layers.active.data
    shader = next(n for n in mesh.data.materials[0].node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    image = shader.inputs["Base Color"].links[0].from_node.image
    w, h = image.size
    pixels = image.pixels[:]
    for face in mesh.data.polygons:
        u = sum(uv[i].uv.x for i in face.loop_indices) / len(face.loop_indices)
        v = sum(uv[i].uv.y for i in face.loop_indices) / len(face.loop_indices)
        k = 4 * (int(v % 1 * h) * w + int(u % 1 * w))
        r, g, b = pixels[k:k + 3]
        up, side = face.center.z, abs(face.center.x)
        leather, linen = r < 0.45 and r > b * 1.3, min(r, g, b) > 0.55
        if (0.97 < up < 1.42 and side < 0.24 and leather) or (up > 1.0 and side > 0.17 and up < 1.45 and linen):
            face.material_index = slot


def drop_head(rig, mesh):
    """Hides the model's own head, so none of it shows round the portrait."""
    group = mesh.vertex_groups["head"].index
    gone = {v.index for v in mesh.data.vertices if any(g.group == group and g.weight > 0.5 for g in v.groups)}
    mask = mesh.vertex_groups.new(name="keep")
    mask.add([v.index for v in mesh.data.vertices if v.index not in gone], 1, "REPLACE")
    mesh.modifiers.new("NoHead", "MASK").vertex_group = "keep"


def actor(name, clip, part, x, y, turn, twist=0):
    actions = set(bpy.data.actions)
    new = load(f"SK_{name}")
    rig = next(o for o in new if o.type == "ARMATURE")
    for o in new:
        if o.type == "MESH" and not any(m.type == "ARMATURE" for m in o.modifiers):
            o.hide_render = True
        elif o.type == "MESH":
            if name == "Vane":
                navy_jacket(o)
            if turn < 90:
                drop_head(rig, o)
    action = next(a for a in bpy.data.actions if a not in actions and a.name.split("_")[0].split(".")[0] == clip)
    for track in rig.animation_data.nla_tracks:
        track.mute = True
    rig.animation_data.action = action
    if rig.animation_data.action_slot is None:
        rig.animation_data.action_slot = action.slots[0]
    start, end = action.frame_range
    bpy.context.scene.frame_set(round(start + (end - start) * part))
    pose = {b.name: b.matrix.copy() for b in rig.pose.bones}
    rig.animation_data.action = None  # Each actor holds its own frame, whatever the others are doing.
    for bone in rig.pose.bones:
        bone.matrix = pose[bone.name]
        bpy.context.view_layer.update()
    rig.location = (x, y, FLOOR)
    rig.rotation_mode, rig.rotation_euler = "XYZ", (0, 0, math.radians(turn))
    bpy.context.view_layer.update()
    hold = rig.matrix_world @ rig.pose.bones["weapon.R"].matrix @ Matrix.Rotation(-math.pi / 2, 4, "X") @ Matrix.Rotation(math.radians(twist), 4, "Z")
    for o in load(WEAPON[name]):
        if o.parent is None:
            o.matrix_world = hold @ o.matrix_world
    return rig


def build(name, plate, out):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    for o in load("SM_Ship_IronMaw" if plate.get("ship") else "SM_Env_ScrapDeck"):
        if o.parent is None and not plate.get("ship"):
            o.location.z -= 3.6  # The file starts at the bottom of the hanging doors; the deck itself belongs at FLOOR.
    rigs = {who: actor(who, *spec) for who, spec in plate["cast"].items()}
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
    scene.view_settings.exposure = 0.7
    scene.render.film_transparent = True
    scene.render.resolution_x, scene.render.resolution_y = 1280, 720
    scene.render.image_settings.file_format, scene.render.image_settings.color_mode = "PNG", "RGBA"
    scene.render.filepath = str(out / f"{name}.png")
    bpy.context.view_layer.update()
    bpy.ops.render.render(write_still=True)
    heads = {}
    for who, rig in rigs.items():
        eyes = rig.matrix_world @ rig.pose.bones["head"].head + Vector((0, 0, 0.1))
        low, high = (world_to_camera_view(scene, cam, eyes + Vector((0, 0, dz))) for dz in (0, 1))
        metre = math.hypot((high.x - low.x) * 1280, (high.y - low.y) * 720)
        heads[who] = [round(v, 1) for v in (low.x * 1280, (1 - low.y) * 720, metre)]  # eyes x, eyes y, pixels per metre
    return heads


args = sys.argv[sys.argv.index("--") + 1:]
folder = Path(args[0])
folder.mkdir(parents=True, exist_ok=True)
found = {n: build(n, PLATES[n], folder) for n in (args[1:] or PLATES)}
old = folder / "heads.json"
known = json.loads(old.read_text()) if old.exists() else {}
old.write_text(json.dumps(known | found, indent=1))
