"""Render the Echo (shadow) sprites for LifUp from tools/blender/echoes.json.

Headless:
    blender -b --factory-startup -P tools/blender/render_echoes.py -- [--only id,id] [--variant full|icon] [--size N] [--out DIR]

Rank and class are read from app/src/main/assets/content/shadows.json and
checked against the spec. The studio (camera angle, key light, outline,
colour management) is set here once and is the same for every Echo; the
camera only re-frames so each sprite fills the canvas like the Core sprites.
Output: echo_<id>.webp, 320 px, RGBA, into drawable-nodpi (big emblems, the reveal).
--variant icon: echo_<id>_icon.webp, 192 px, figure only (no sparkles, aura or
orbiting bits), tighter framing and a heavier outline, for emblems of 46 dp and less.
"""

import argparse
import json
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
import echo_parts  # noqa: E402

FILL = 0.82        # share of the canvas the sprite's longest side takes (Core: ~0.82)
ICON_FILL = 0.96   # the icon variant (small emblems) fills the canvas
ICON_OUTLINE = 1.35  # and draws a heavier outline so it survives 36 dp
TILT = 6           # camera looks down this many degrees
KEY_DIR = (-35, 0, -30)  # sun rotation (deg): from the upper left, slightly in front


def parse_args():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    p = argparse.ArgumentParser()
    p.add_argument("--only", default="")
    p.add_argument("--size", type=int, default=0, help="default 320 (full), 192 (icon)")
    p.add_argument("--samples", type=int, default=32)
    p.add_argument("--out", default=str(ROOT / "app" / "src" / "main" / "res" / "drawable-nodpi"))
    p.add_argument("--variant", choices=("full", "icon"), default="full",
                   help="icon: no sparkles/aura/orbiting bits, tighter framing, thicker outline (echo_<id>_icon)")
    return p.parse_args(argv)


# ---------------------------------------------------------------- studio


def setup_studio(scene, size, samples):
    r = scene.render
    try:
        r.engine = "BLENDER_EEVEE_NEXT"
    except TypeError:
        r.engine = "BLENDER_EEVEE"
    r.resolution_x = r.resolution_y = size
    r.resolution_percentage = 100
    r.film_transparent = True
    r.filter_size = 1.2
    scene.eevee.taa_render_samples = samples
    scene.view_settings.view_transform = "Standard"
    try:
        scene.view_settings.look = "None"
    except TypeError:
        pass
    fmts = [i.identifier for i in bpy.types.ImageFormatSettings.bl_rna.properties["file_format"].enum_items]
    r.image_settings.file_format = "WEBP" if "WEBP" in fmts else "PNG"
    r.image_settings.color_mode = "RGBA"
    if r.image_settings.file_format == "WEBP":
        r.image_settings.quality = 92

    world = bpy.data.worlds.get("echo_world") or bpy.data.worlds.new("echo_world")
    world.use_nodes = True
    bg = next(n for n in world.node_tree.nodes if n.type == "BACKGROUND")
    bg.inputs["Color"].default_value = (0.06, 0.06, 0.08, 1)
    bg.inputs["Strength"].default_value = 1.0
    scene.world = world

    cam = scene.objects.get("echo_cam")
    if cam is None:
        cd = bpy.data.cameras.new("echo_cam")
        cd.type = "ORTHO"
        cam = bpy.data.objects.new("echo_cam", cd)
        scene.collection.objects.link(cam)
    cam.rotation_euler = (math.radians(90 - TILT), 0, 0)
    scene.camera = cam

    sun = scene.objects.get("echo_key")
    if sun is None:
        ld = bpy.data.lights.new("echo_key", "SUN")
        ld.energy = 3.2
        sun = bpy.data.objects.new("echo_key", ld)
        scene.collection.objects.link(sun)
    sun.rotation_euler = tuple(math.radians(a) for a in KEY_DIR)
    # direction towards the key light, for the shader-side specular
    echo_parts.STYLE["key"] = tuple(sun.rotation_euler.to_matrix() @ Vector((0, 0, 1)))
    return cam


def frame(cam, scene, fill=None):
    """Centre the ortho camera on the solid parts and scale to FILL."""
    bpy.context.view_layer.update()
    inv = cam.matrix_world.inverted()
    xs, ys = [], []
    dg = bpy.context.evaluated_depsgraph_get()
    for ob in bpy.data.collections[echo_parts.SPRITE].objects:
        if ob.get("halo") or ob.type != "MESH":
            continue
        me = ob.evaluated_get(dg).to_mesh()
        for v in me.vertices:
            p = inv @ (ob.matrix_world @ v.co)
            xs.append(p.x)
            ys.append(p.y)
        ob.evaluated_get(dg).to_mesh_clear()
    cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    span = max(max(xs) - min(xs), max(ys) - min(ys))
    cam.data.ortho_scale = span / (fill or FILL)
    w = cam.matrix_world @ Vector((cx, cy, 0))
    back = cam.matrix_world.to_quaternion() @ Vector((0, 0, 1))
    cam.location = w - back * w.dot(back) + back * 20


def clear():
    col = bpy.data.collections.get(echo_parts.SPRITE)
    if col:
        for ob in list(col.objects):
            bpy.data.objects.remove(ob, do_unlink=True)
    for coll in (bpy.data.meshes, bpy.data.materials):
        for item in list(coll):
            if item.users == 0:
                coll.remove(item)
    echo_parts._mats.clear()


# ---------------------------------------------------------------- spec


def load_spec():
    spec = json.loads((HERE / "echoes.json").read_text(encoding="utf-8"))
    shadows = json.loads((ROOT / "app/src/main/assets/content/shadows.json").read_text(encoding="utf-8"))
    by_id = {s["id"]: s for s in shadows}
    for e in spec["echoes"]:
        s = by_id.get(e["id"])
        if s is None:
            raise SystemExit(f"{e['id']}: not in shadows.json")
        if s["shadowClass"] != e["class"]:
            raise SystemExit(f"{e['id']}: spec class {e['class']} != shadows.json {s['shadowClass']}")
        if e["class"] not in spec["bases"]:
            raise SystemExit(f"{e['id']}: no base for class {e['class']}")
        e["rank"] = s["rank"]
    o = spec["outline"]
    echo_parts.STYLE["outline_w"] = o["width"]
    echo_parts.STYLE["outline_col"] = echo_parts.hex_lin(o["color"])
    return spec


def render_one(spec, echo, scene, cam, out, variant="full"):
    clear()
    icon = variant == "icon"
    echo_parts.STYLE["icon"] = icon
    width = spec["outline"]["width"]
    echo_parts.STYLE["outline_w"] = width * (ICON_OUTLINE if icon else 1.0)
    echo_parts.build(echo, spec["ranks"][echo["rank"]], spec["bases"])
    frame(cam, scene, ICON_FILL if icon else FILL)
    ext = ".webp" if scene.render.image_settings.file_format == "WEBP" else ".png"
    suffix = "_icon" if icon else ""
    scene.render.filepath = str(Path(out) / f"echo_{echo['id']}{suffix}{ext}")
    bpy.ops.render.render(write_still=True)
    print("rendered", scene.render.filepath)


def main():
    args = parse_args()
    spec = load_spec()
    only = {i for i in args.only.split(",") if i}
    Path(args.out).mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    size = args.size or (192 if args.variant == "icon" else 320)
    cam = setup_studio(scene, size, args.samples)
    for echo in spec["echoes"]:
        if only and echo["id"] not in only:
            continue
        render_one(spec, echo, scene, cam, args.out, args.variant)


if __name__ == "__main__":
    main()
