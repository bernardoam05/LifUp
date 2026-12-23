"""Render the Echo (shadow) sprites for LifUp from tools/blender/echoes.json.

Headless:
    blender -b --factory-startup -P tools/blender/render_echoes.py -- [--set echoes|bosses] [--check] [--only id,id] [--variant full|icon] [--size N] [--out DIR]

Rank and class are read from app/src/main/assets/content/shadows.json and
checked against the spec. The studio (camera angle, key light, outline,
colour management) is set here once and is the same for every Echo; the
camera only re-frames so each sprite fills the canvas like the Core sprites.
--set bosses: the bosses in tools/blender/bosses.json, each the hostile form of
the Echo it turns into, to boss_<id>.webp (ids keep a single boss_ prefix).
--check: render (to a temp dir unless --out is given) and fail when a sprite's alpha
touches the canvas edge, or a held prop shows too little (rendered with, without and
alone, compared); exits 1 listing the failures.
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
BIG_HALO = 0.6     # glows bigger than this (auras, smoke) are not framed
ICON_OUTLINE = 1.35  # and draws a heavier outline so it survives 36 dp
TILT = 6           # camera looks down this many degrees
CHECK = False      # set by --check (or by hand in a live session)
BOSS_TILT = -5     # bosses are seen from below, so they loom
BOSS_FILL = 0.86   # the figure takes more of the canvas; the corona spikes reach the edges
KEY_DIR = (-35, 0, -30)  # sun rotation (deg): from the upper left, slightly in front


def parse_args():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    p = argparse.ArgumentParser()
    p.add_argument("--only", default="")
    p.add_argument("--size", type=int, default=0, help="default 320 (full), 192 (icon)")
    p.add_argument("--samples", type=int, default=32)
    p.add_argument("--out", default=str(ROOT / "app" / "src" / "main" / "res" / "drawable-nodpi"))
    p.add_argument("--set", choices=("echoes", "bosses"), default="echoes",
                   help="bosses: render tools/blender/bosses.json to boss_<id>.webp")
    p.add_argument("--check", action="store_true",
                   help="render to a temp dir and report sprites touching the canvas edge or held props hidden")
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
    """Centre the ortho camera on the solid parts and scale to FILL. Only when a small glow
    (eyes, gems, sparkles) would then be cut by the canvas does the frame widen to keep it."""
    bpy.context.view_layer.update()
    inv = cam.matrix_world.inverted()
    xs, ys, gx, gy = [], [], [], []
    dg = bpy.context.evaluated_depsgraph_get()
    for ob in bpy.data.collections[echo_parts.SPRITE].objects:
        if ob.get("frame") is False or ob.type != "MESH":
            continue
        if ob.get("halo") and "falloff" in ob:
            # a glow reaches out to where it fades below the edge check's alpha;
            # big auras are left out, or they would shrink the figure
            size = max(ob.scale.x, ob.scale.z)
            if size > BIG_HALO:
                continue
            core = (1 - EDGE_ALPHA ** (1 / ob["falloff"])) * size
            for dx, dz in ((-core, -core), (core, core)):
                p = inv @ (ob.location + Vector((dx, 0, dz)))
                gx.append(p.x)
                gy.append(p.y)
            continue
        # glowing meshes (sparkles, orbiting stars) only widen the frame if cut, like glows
        tx, ty = (gx, gy) if ob.get("halo") else (xs, ys)
        me = ob.evaluated_get(dg).to_mesh()
        for v in me.vertices:
            p = inv @ (ob.matrix_world @ v.co)
            tx.append(p.x)
            ty.append(p.y)
        ob.evaluated_get(dg).to_mesh_clear()
    cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    scale = max(max(xs) - min(xs), max(ys) - min(ys)) / (fill or FILL)
    half = scale / 2 * 0.98
    if gx and (min(gx) < cx - half or max(gx) > cx + half or min(gy) < cy - half or max(gy) > cy + half):
        ux, uy = xs + gx, ys + gy
        cx, cy = (min(ux) + max(ux)) / 2, (min(uy) + max(uy)) / 2
        scale = max(scale, max(max(ux) - min(ux), max(uy) - min(uy)) / 0.98)
    cam.data.ortho_scale = scale
    w = cam.matrix_world @ Vector((cx, cy, 0))
    back = cam.matrix_world.to_quaternion() @ Vector((0, 0, 1))
    cam.location = w - back * w.dot(back) + back * 20
    # the canvas in world units (x, z of its centre on the y = 0 plane, half size), for parts
    # that must fit it, like a boss's thorns
    centre = cam.location - back * (cam.location.y / back.y) if abs(back.y) > 1e-6 else w
    # a tilted camera sees things further back (larger y) shifted in z by dzdy per unit of y
    dzdy = back.z / back.y if abs(back.y) > 1e-6 else 0.0
    echo_parts.STYLE["canvas"] = (centre.x, centre.z, cam.data.ortho_scale / 2, dzdy)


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


# ---------------------------------------------------------------- check

EDGE_ALPHA = 0.08      # any border pixel above this alpha = the sprite is cut by the canvas
MIN_HELD_SHARE = 0.006  # a held prop must change at least this share of the canvas
MIN_HELD_SEEN = 0.6     # and show at least this share of its own silhouette


def _pixels(path):
    import numpy as np
    img = bpy.data.images.load(str(path), check_existing=False)
    w, h = img.size
    px = np.array(img.pixels[:], dtype=np.float32).reshape(h, w, 4)
    bpy.data.images.remove(img)
    return px


def _touches_edge(path):
    import numpy as np
    a = _pixels(path)[..., 3]
    return max(a[0].max(), a[-1].max(), a[:, 0].max(), a[:, -1].max()) > EDGE_ALPHA


def render_fitted(scene, cam, tries=4):
    """Render; while the sprite touches the canvas edge, widen the frame a little and render again."""
    for k in range(tries):
        bpy.ops.render.render(write_still=True)
        if k == tries - 1 or not _touches_edge(scene.render.filepath):
            return
        cam.data.ortho_scale *= 1.06


def check_render(scene, path):
    """Problems in the sprite just rendered to path: a list of strings, empty when fine."""
    import numpy as np
    probs = []
    px = _pixels(path)
    a = px[..., 3]
    border = np.concatenate([a[0], a[-1], a[:, 0], a[:, -1]])
    if border.max() > EDGE_ALPHA:
        sides = [n for n, row in (("bottom", a[0]), ("top", a[-1]), ("left", a[:, 0]), ("right", a[:, -1]))
                 if row.max() > EDGE_ALPHA]
        probs.append("touches the edge: " + ",".join(sides))
    sprite = list(bpy.data.collections[echo_parts.SPRITE].objects)
    held = [ob for ob in sprite if ob.get("held")]

    def render_to(name):
        tmp = Path(path).with_name(f"_check_{name}_" + Path(path).name)
        old = scene.render.filepath
        scene.render.filepath = str(tmp)
        bpy.ops.render.render(write_still=True)
        scene.render.filepath = old
        out = _pixels(tmp)
        tmp.unlink()
        return out

    for key in sorted({ob["held"] for ob in held}):
        obs = [ob for ob in held if ob["held"] == key]
        # 1) without the prop: what it changes is what shows of it
        for ob in obs:
            ob.hide_render = True
        shown = (np.abs(render_to("without") - px).max(axis=2) > 0.12).sum()
        for ob in obs:
            ob.hide_render = False
        # 2) the prop alone: its whole silhouette
        others = [ob for ob in sprite if ob not in obs and not ob.hide_render]
        for ob in others:
            ob.hide_render = True
        whole = (render_to("alone")[..., 3] > 0.3).sum()
        for ob in others:
            ob.hide_render = False
        share = shown / a.size
        seen = shown / max(whole, 1)
        print(f"HELD {Path(path).stem} {key} {share:.4f} seen={seen:.2f}")
        if share < MIN_HELD_SHARE or seen < MIN_HELD_SEEN:
            probs.append(f"{key} barely visible ({share:.2%} of the canvas, {seen:.0%} of its silhouette)")
    return probs


def load_bosses(spec):
    """Boss specs, each resolved to the Echo it is built from and checked against the app."""
    bspec = json.loads((HERE / "bosses.json").read_text(encoding="utf-8"))
    content = {b["id"]: b for b in json.loads((ROOT / "app/src/main/assets/content/bosses.json").read_text(encoding="utf-8"))}
    echoes = {e["id"]: e for e in spec["echoes"]}
    ids = {b["id"] for b in bspec["bosses"]}
    if ids != set(content):
        raise SystemExit(f"bosses.json spec/app mismatch: {sorted(ids ^ set(content))}")
    for b in bspec["bosses"]:
        c = content[b["id"]]
        if c["shadowId"] != b["from"]:
            raise SystemExit(f"{b['id']}: from {b['from']} != shadowId {c['shadowId']}")
        e = json.loads(json.dumps(echoes[b["from"]]))
        e["palette"].update(b.get("palette", {}))
        e["parts"] = {**e.get("parts", {}), **b.get("parts", {})}
        b["echo"], b["rank"] = e, c["rank"]
    return bspec


def boss_file(bid):
    return "boss_" + bid.removeprefix("boss_")


def render_boss(spec, bspec, boss, scene, cam, out, variant="full"):
    clear()
    icon = variant == "icon"
    echo_parts.STYLE["icon"] = icon
    echo_parts.STYLE["outline_w"] = spec["outline"]["width"] * (ICON_OUTLINE if icon else 1.0)
    cam.rotation_euler = (math.radians(90 - BOSS_TILT), 0, 0)
    try:
        echo_parts.build_boss(boss["echo"], bspec["ranks"][boss["rank"]], spec["bases"])
        frame(cam, scene, ICON_FILL if icon else BOSS_FILL)
        echo_parts.menace_aura(*echo_parts.STYLE.pop("_menace"), echo_parts.STYLE["canvas"])
        ext = ".webp" if scene.render.image_settings.file_format == "WEBP" else ".png"
        scene.render.filepath = str(Path(out) / f"{boss_file(boss['id'])}{'_icon' if icon else ''}{ext}")
        render_fitted(scene, cam)
        probs = check_render(scene, scene.render.filepath) if CHECK else []
    finally:
        cam.rotation_euler = (math.radians(90 - TILT), 0, 0)
    print("rendered", scene.render.filepath)
    return probs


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
    render_fitted(scene, cam)
    print("rendered", scene.render.filepath)
    return check_render(scene, scene.render.filepath) if CHECK else []


def main():
    global CHECK
    args = parse_args()
    CHECK = args.check
    spec = load_spec()
    only = {i for i in args.only.split(",") if i}
    out = args.out
    if args.check and "--out" not in sys.argv:
        import tempfile
        out = tempfile.mkdtemp(prefix="echo_check_")
    Path(out).mkdir(parents=True, exist_ok=True)
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    size = args.size or (192 if args.variant == "icon" else 320)
    cam = setup_studio(scene, size, args.samples)
    failed = {}
    if args.set == "bosses":
        bspec = load_bosses(spec)
        for boss in bspec["bosses"]:
            if not only or boss["id"] in only:
                failed[boss["id"]] = render_boss(spec, bspec, boss, scene, cam, out, args.variant)
    else:
        for echo in spec["echoes"]:
            if not only or echo["id"] in only:
                failed[echo["id"]] = render_one(spec, echo, scene, cam, out, args.variant)
    if args.check:
        bad = {k: v for k, v in failed.items() if v}
        for k, v in bad.items():
            print(f"CHECK FAIL {k}: {'; '.join(v)}")
        print(f"CHECK {len(failed) - len(bad)}/{len(failed)} ok ({args.set}, {args.variant})")
        if bad:
            sys.exit(1)


if __name__ == "__main__":
    main()
