"""Renders the Lift-Core chamber, Cassian's body and his weapons from the game's own models. Free. Run by draw.py.

    Blender -b --factory-startup --python stage.py -- <out folder> [plate ...]

Writes <plate>.png and points.json (heads, hands and the core, in picture pixels).
The chamber: x runs left to right, the camera stands at -y, the core is at the middle. Cassian is always left, the captain right.
Workbench has no light, so draw.py adds the core's glow, the cracks and the storm.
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
FLOOR = 1.0
SAIF = "SM_Prop_ArabianSaif"
WIDE = dict(cam=(2.6, -14.2, 2.7), look=(-1.0, -3.0, 2.5), lens=32, roll=4)
# "Surrender+Work" is the legs of one clip with the arms of another, so he kneels with his sword down.
# cast: who: (model, clip, part of the clip 0-1, x, y, turn, right weapon, left weapon). Turn 0 faces the camera, 90 faces right.
PLATES = {
    "wide": dict(WIDE, cast={}),
    "kneel": dict(WIDE, room=False, cast=dict(Cassian=("CassianAdmiral", "Surrender+Work", 0.9, -1.0, -9.6, 60, "SM_Prop_RoyalSabre", ""))),
    "kneel_bare": dict(WIDE, room=False, cast=dict(Cassian=("CassianAdmiral", "Surrender+Work", 0.9, -1.0, -9.6, 60, "", ""))),
    "lunge": dict(WIDE, room=False, cast=dict(Cassian=("CassianUnleashed", "Taunt", 0.5, -1.0, -9.6, 50, SAIF, SAIF))),
    "core_bg": dict(cam=(1.6, -10.4, 2.5), look=(-1.7, 0, 3.3), lens=38, roll=4, cast={}),
    "core_near": dict(cam=(0.7, -8.2, 2.4), look=(-0.9, 0, 3.3), lens=42, roll=4, cast={}),
    "captain_bg": dict(cam=(-2.6, -8.6, 2.5), look=(6.5, 1.5, 3.4), lens=36, roll=4, cast={}),
    "sabre": dict(cam=(0, -2.4, 0.5), look=(0, 0, 0.5), lens=40, roll=0, prop="SM_Prop_RoyalSabre", room=False, cast={}),
    "saif": dict(cam=(0, -2.4, 0.62), look=(0, 0, 0.62), lens=33, roll=0, prop=SAIF, room=False, cast={}),
}


def load(path):
    before = set(bpy.context.scene.objects)
    bpy.ops.import_scene.gltf(filepath=str(MODELS / f"{path}_HQ.glb"))
    return [o for o in bpy.context.scene.objects if o not in before]


def bare_head(mesh):
    """Takes the model's head off. draw.py puts his portrait there."""
    group = mesh.vertex_groups["head"].index
    head = {v.index for v in mesh.data.vertices if any(g.group == group and g.weight > 0.5 for g in v.groups)}
    mask = mesh.vertex_groups.new(name="keep")
    mask.add([v.index for v in mesh.data.vertices if v.index not in head], 1, "REPLACE")
    mesh.modifiers.new("NoHead", "MASK").vertex_group = "keep"


def actor(name, clip, part, x, y, turn, right, left):
    actions = set(bpy.data.actions)
    new = load(f"SK_{name}")
    rig = next(o for o in new if o.type == "ARMATURE")
    for o in new:
        if o.type == "MESH" and any(m.type == "ARMATURE" for m in o.modifiers):
            bare_head(o)
        elif o.type == "MESH":
            o.hide_render = True
    for track in rig.animation_data.nla_tracks:
        track.mute = True
    poses = []
    for one in clip.split("+"):
        action = next(a for a in bpy.data.actions if a not in actions and a.name.split("_")[0].split(".")[0] == one)
        rig.animation_data.action = action
        if rig.animation_data.action_slot is None:
            rig.animation_data.action_slot = action.slots[0]
        start, end = action.frame_range
        bpy.context.scene.frame_set(round(start + (end - start) * part))
        poses.append({b.name: b.matrix_basis.copy() for b in rig.pose.bones})
    rig.animation_data.action = None
    for bone in rig.pose.bones:
        arm = any(k in bone.name.lower() for k in ("arm", "hand", "weapon", "shoulder", "clav"))
        bone.matrix_basis = poses[-1 if arm else 0][bone.name]
    rig.location = (x, y, FLOOR)
    rig.rotation_mode, rig.rotation_euler = "XYZ", (0, 0, math.radians(turn))
    bpy.context.view_layer.update()
    for side, prop in (("R", right), ("L", left)):
        if prop:
            hold = rig.matrix_world @ rig.pose.bones[f"weapon.{side}"].matrix @ Matrix.Rotation(-math.pi / 2, 4, "X")
            for o in load(prop):
                if o.parent is None:
                    o.matrix_world = hold @ o.matrix_world
    return rig


def build(name, plate, out):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    if plate.get("room", True):
        load("SM_Env_LiftCoreChamber")
    if plate.get("prop"):
        load(plate["prop"])
    rigs = {who: actor(*spec) for who, spec in plate["cast"].items()}
    for mat in bpy.data.materials:
        shader = next((n for n in mat.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None) if mat.node_tree else None
        links = shader and shader.inputs["Base Color"].links
        if links and links[0].from_node.type == "TEX_IMAGE":
            mat.node_tree.nodes.active = links[0].from_node
    cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam"))
    scene.collection.objects.link(cam)
    scene.camera, cam.data.lens = cam, plate["lens"]
    cam.location = plate["cam"]
    aim = (Vector(plate["look"]) - cam.location).to_track_quat("-Z", "Y")
    cam.rotation_euler = (aim.to_matrix() @ Matrix.Rotation(math.radians(plate["roll"]), 3, "Z")).to_euler()  # the ship is listing
    scene.render.engine = "BLENDER_WORKBENCH"
    shading = scene.display.shading
    shading.light, shading.color_type, shading.show_cavity, shading.show_shadows = "STUDIO", "TEXTURE", True, True
    shading.show_object_outline, shading.object_outline_color = True, (0.006, 0.01, 0.035)
    scene.display.render_aa = "16"
    scene.view_settings.view_transform = "Standard"
    scene.view_settings.exposure = 0.4
    scene.render.film_transparent = True
    scene.render.resolution_x, scene.render.resolution_y = 1280, 720
    scene.render.image_settings.file_format, scene.render.image_settings.color_mode = "PNG", "RGBA"
    scene.render.filepath = str(out / f"{name}.png")
    bpy.context.view_layer.update()
    bpy.ops.render.render(write_still=True)
    spots = {f"core_{z}": Vector((0, -2.6, FLOOR + z)) for z in (0, 3, 6)}
    for who, rig in rigs.items():
        bone = lambda n: rig.matrix_world @ rig.pose.bones[n].head
        spots |= {who: bone("head") + Vector((0, 0, 0.1)), who + "_up": bone("head") + Vector((0, 0, 1.1)), who + "_R": bone("weapon.R"), who + "_L": bone("weapon.L"), who + "_chest": bone("chest")}
    seen = {who: world_to_camera_view(scene, cam, at) for who, at in spots.items()}
    return {who: [round(p.x * 1280, 1), round((1 - p.y) * 720, 1)] for who, p in seen.items()}


args = sys.argv[sys.argv.index("--") + 1:]
folder = Path(args[0])
folder.mkdir(parents=True, exist_ok=True)
found = {n: build(n, PLATES[n], folder) for n in (args[1:] or PLATES)}
old = folder / "points.json"
known = json.loads(old.read_text()) if old.exists() else {}
old.write_text(json.dumps(known | found, indent=1))
