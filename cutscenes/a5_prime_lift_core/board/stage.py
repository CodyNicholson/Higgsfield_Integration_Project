"""Renders the game's throne hall, the Sun-Throne and small figures as cut-out plates for draw.py. Free.

    Blender -b --factory-startup --python stage.py -- <out folder> [plate ...]

Writes <plate>.png, 1280x720 with a clear background, and points.json: where each head is, and how many pixels a metre is there.
Models face -y. The throne stands in front of the Prime Core, at the back of the hall. The Emperor is always on the left.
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
HALL = dict(cam=(1.7, -7.4, 2.7), look=(1.7, 3, 2.75), lens=34)
LOW = dict(cam=(0.5, -4.4, 1.6), look=(0.3, 3, 3.0), lens=30)
# cast: model: (clip, part of the clip 0-1, x, y, lift, turn). Turn 0 faces the camera, 90 faces right.
PLATES = {
    "hall": dict(HALL),
    "hall_low": dict(LOW),
    "hall_left": dict(cam=(1.2, -4.6, 2.0), look=(-1.0, 3, 2.7), lens=40),
    "hall_right": dict(cam=(-1.0, -4.0, 2.0), look=(5.5, 3, 2.9), lens=34),
    "emperor": dict(HALL, room=False, cast={"Emperor": ("Idle", 0, 0.1, 0.2, 0, 24)}),
    "ascendant": dict(HALL, room=False, cast={"EmperorAscendant": ("Taunt", .5, 0.1, 0.4, 0.75, 16)}),
    "emperor_low": dict(LOW, room=False, cast={"Emperor": ("Taunt", .5, 0.2, 0.6, 0, 8)}),
    "ascendant_low": dict(LOW, room=False, cast={"EmperorAscendant": ("Taunt", .5, 0.2, 0.6, 0.55, 8)}),
    "rachit_back": dict(cam=(0, -5, 1.5), look=(0, 0, 1.1), lens=50, room=False, cast={"Rachit": ("Idle", 0, 0, 0, 0, 205)}),
    "sun_throne": dict(cam=(30, -78, 8), look=(0, 0, 12), lens=50, room=False, ship=True),
}


def load(name):
    before = set(bpy.context.scene.objects)
    bpy.ops.import_scene.gltf(filepath=str(MODELS / f"{name}_HQ.glb"))
    return [o for o in bpy.context.scene.objects if o not in before]


def drop_head(mesh):
    """Hides the model's own head, so none of it shows round the portrait."""
    group = mesh.vertex_groups["head"].index
    keep = [v.index for v in mesh.data.vertices if not any(g.group == group and g.weight > .5 for g in v.groups)]
    mesh.vertex_groups.new(name="keep").add(keep, 1, "REPLACE")
    mesh.modifiers.new("NoHead", "MASK").vertex_group = "keep"


def actor(name, clip, part, x, y, lift, turn, floor):
    actions = set(bpy.data.actions)
    new = load(f"SK_{name}")
    rig = next(o for o in new if o.type == "ARMATURE")
    for o in new:
        if o.type == "MESH" and not any(m.type == "ARMATURE" for m in o.modifiers):
            o.hide_render = True
        elif o.type == "MESH" and abs(turn) < 90:
            drop_head(o)
    action = next(a for a in bpy.data.actions if a not in actions and a.name.split("_")[0].split(".")[0] == clip)
    for track in rig.animation_data.nla_tracks:
        track.mute = True
    rig.animation_data.action = action
    if rig.animation_data.action_slot is None:
        rig.animation_data.action_slot = action.slots[0]
    start, end = action.frame_range
    bpy.context.scene.frame_set(round(start + (end - start) * part))
    rig.location, rig.rotation_mode, rig.rotation_euler = (x, y, floor + lift), "XYZ", (0, 0, math.radians(turn))
    bpy.context.view_layer.update()
    return rig


def build(name, plate, out):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    room = load("SM_Ship_SunThrone" if plate.get("ship") else "SM_Env_ThroneRoom") if plate.get("room", True) or plate.get("ship") or "rachit" not in name else []
    bpy.context.view_layer.update()
    rigs = {}
    for who, (clip, part, x, y, lift, turn) in plate.get("cast", {}).items():
        found, spot, *_ = scene.ray_cast(bpy.context.evaluated_depsgraph_get(), Vector((x, y, 3)), Vector((0, 0, -1)))
        rigs[who] = actor(who, clip, part, x, y, lift, turn, spot.z if found else 0)
    if not plate.get("room", True) and not plate.get("ship"):
        for o in room:
            o.hide_render = True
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
    scene.view_settings.exposure = 0.55
    scene.render.film_transparent = True
    scene.render.resolution_x, scene.render.resolution_y = 1280, 720
    scene.render.image_settings.file_format, scene.render.image_settings.color_mode = "PNG", "RGBA"
    scene.render.filepath = str(out / f"{name}.png")
    bpy.ops.render.render(write_still=True)
    heads = {}
    for who, rig in rigs.items():
        eyes = rig.matrix_world @ rig.pose.bones["head"].head + Vector((0, 0, .12))
        low, high = (world_to_camera_view(scene, cam, eyes + Vector((0, 0, dz))) for dz in (0, 1))
        heads[who] = [round(v, 1) for v in (low.x * 1280, (1 - low.y) * 720, math.hypot((high.x - low.x) * 1280, (high.y - low.y) * 720))]
    return heads


args = sys.argv[sys.argv.index("--") + 1:]
folder = Path(args[0])
folder.mkdir(parents=True, exist_ok=True)
found = {n: build(n, PLATES[n], folder) for n in (args[1:] or PLATES)}
old = folder / "points.json"
known = json.loads(old.read_text()) if old.exists() else {}
old.write_text(json.dumps(known | found, indent=1))
