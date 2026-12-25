"""Renders the War Room, the guards, Cassian from behind and the captured Gale from the game's own models. Free. Run by draw.py.

    Blender -b --factory-startup --python stage.py -- <out folder> [plate ...]

Writes <plate>.png and points.json (where the winch chains join the ships, in picture pixels).
Room: x runs left to right, the camera stands at -y, the windows are at +y. Cassian is always left, the captain right.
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
FLOOR = 0.9
# who: (model, clip, part of the clip 0-1, x, y, turn[, twist]). Turn 0 faces the camera, 90 faces right, 180 faces away.
# The captain is not posed here: draw.py adds him from the prologue movie's own pictures. So are all the portraits.
WIDE = dict(cam=(3.3, -5.9, 2.9), look=(-0.35, 2.0, 2.15), lens=30)
PLATES = {
    "room": dict(WIDE, cast={}),
    "closing_start": dict(WIDE, cast=dict(guard_a=("ArmadaSoldier", "Idle", 0, -4.6, 0.6, 62), guard_b=("ArmadaSoldier", "Idle", 0, -3.5, 1.9, 58), Cassian=("CassianAdmiral", "Walk", 0.1, -0.9, 3.35, 172))),
    "closing_end": dict(WIDE, cast=dict(guard_a=("ArmadaSoldier", "Idle", 0, -1.9, -1.0, 66), guard_b=("ArmadaSoldier", "Idle", 0, -1.0, 0.5, 62), Cassian=("CassianAdmiral", "Idle", 0, -1.3, 3.8, 180))),
    "desk_bg": dict(cam=(1.0, -1.9, 2.7), look=(-0.35, 4.0, 2.45), lens=42, cast={}),
    "window_bg": dict(cam=(1.2, -0.9, 2.35), look=(-1.9, 4.4, 2.95), lens=40, cast={}),
    "captain_bg": dict(cam=(0.6, -1.4, 2.5), look=(8.2, 1.9, 2.9), lens=34, cast={}),
    "gale": dict(ships=True, cam=(6, -104, 0), look=(0, 0, 17), lens=36, cast={}),
}
WEAPON = {"ArmadaSoldier": "SM_Prop_Cutlass"}
# ship: (model, x, y, z, yaw, nose down). Chains run between the named points, given in each ship's own space.
SHIPS = {"gale": ("SovereignGaleWrecked", 0, 0, -3, 62, 9), "left": ("ArmadaFrigate", -30, 14, 30, 74, 0), "right": ("ArmadaFrigate", 29, 18, 33, 70, 0)}
POINTS = {"left": ("left", (0, 0, 1)), "right": ("right", (0, 0, 1)), "bow": ("gale", (0, -19, 10)), "stern": ("gale", (0, 18, 10))}

def load(name):
    before = set(bpy.context.scene.objects)
    bpy.ops.import_scene.gltf(filepath=str(MODELS / f"{name}_HQ.glb"))
    return [o for o in bpy.context.scene.objects if o not in before]


def bare_head(rig, mesh):
    """Takes Cassian's hat off. His portrait has none, and the movie puts it on the table."""
    group, uv = mesh.vertex_groups["head"].index, mesh.data.uv_layers.active.data
    head = {v.index for v in mesh.data.vertices if any(g.group == group and g.weight > 0.5 for g in v.groups)}
    mask = mesh.vertex_groups.new(name="keep")
    mask.add([v.index for v in mesh.data.vertices if v.index not in head], 1, "REPLACE")
    mesh.modifiers.new("NoHead", "MASK").vertex_group = "keep"


def actor(name, clip, part, x, y, turn, twist=0):
    actions = set(bpy.data.actions)
    new = load(f"SK_{name}")
    rig = next(o for o in new if o.type == "ARMATURE")
    for o in new:
        if o.type == "MESH" and not any(m.type == "ARMATURE" for m in o.modifiers):
            o.hide_render = True
        elif o.type == "MESH":
            if name == "CassianAdmiral":
                bare_head(rig, o)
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
    for o in load(WEAPON[name]) if name in WEAPON else []:
        if o.parent is None:
            o.matrix_world = hold @ o.matrix_world
    return rig


def build(name, plate, out):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene, rigs, hulls = bpy.context.scene, {}, {}
    if plate.get("ships"):
        for who, (model, x, y, z, yaw, dip) in SHIPS.items():
            hulls[who] = bpy.data.objects.new(who, None)
            scene.collection.objects.link(hulls[who])
            for o in load(f"SM_Ship_{model}"):
                if o.parent is None:
                    o.parent = hulls[who]
            hulls[who].matrix_world = Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(yaw), 4, "Z") @ Matrix.Rotation(math.radians(dip), 4, "X")
    else:
        load("SM_Env_WarRoom")
        rigs = {who: actor(*spec) for who, spec in plate["cast"].items()}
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
    scene.view_settings.exposure = 1.0
    scene.render.film_transparent = True
    scene.render.resolution_x, scene.render.resolution_y = 1280, 720
    scene.render.image_settings.file_format, scene.render.image_settings.color_mode = "PNG", "RGBA"
    scene.render.filepath = str(out / f"{name}.png")
    bpy.context.view_layer.update()
    bpy.ops.render.render(write_still=True)
    spots = {who: hulls[ship].matrix_world @ Vector(at) for who, (ship, at) in POINTS.items()} if hulls else {}
    for who, rig in rigs.items():
        spots[who] = rig.matrix_world @ rig.pose.bones["head"].head + Vector((0, 0, 0.1))
        spots[who + "_up"] = spots[who] + Vector((0, 0, 1))
    seen = {who: world_to_camera_view(scene, cam, at) for who, at in spots.items()}
    return {who: [round(p.x * 1280, 1), round((1 - p.y) * 720, 1)] for who, p in seen.items()}


args = sys.argv[sys.argv.index("--") + 1:]
folder = Path(args[0])
folder.mkdir(parents=True, exist_ok=True)
found = {n: build(n, PLATES[n], folder) for n in (args[1:] or PLATES)}
old = folder / "points.json"
known = json.loads(old.read_text()) if old.exists() else {}
old.write_text(json.dumps(known | found, indent=1))
