"""Parts library for the Echo sprites: toon materials, geometry helpers,
one base per shadowClass and the rank parts (armour, gems, aura, crown).

Everything here is procedural (no downloaded meshes). Each base builder
returns anchors (shoulders, chest, head top...) that the rank parts use, so
the same escalation works on every class.

Front of a model is -Y (the camera looks along +Y). Units: a model is ~2.5 tall.
"""

import math

import bmesh
import bpy
from mathutils import Matrix, Vector

STYLE = {"outline_w": 0.028, "outline_col": (0.007, 0.003, 0.009, 1.0)}
SPRITE = "echo_parts"  # collection every part goes into


# ---------------------------------------------------------------- colour


def hex_lin(h):
    h = h.lstrip("#")

    def lin(c):
        c /= 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    return (lin(int(h[0:2], 16)), lin(int(h[2:4], 16)), lin(int(h[4:6], 16)), 1.0)


def mix(a, b, t):
    return tuple(a[i] * (1 - t) + b[i] * t for i in range(3)) + (1.0,)


def shade_of(c):
    """Shadow colour: darker and pushed towards violet, like painted shading."""
    return mix(saturate(tuple(x * 0.22 for x in c[:3]) + (1,), 1.3), (0.02, 0.005, 0.05, 1), 0.2)


def saturate(c, k=1.25):
    g = (c[0] + c[1] + c[2]) / 3
    return tuple(max(0.0, g + (x - g) * k) for x in c[:3]) + (1.0,)


def light_of(c, tint=None, amount=0.28):
    lit = mix(c, (1, 1, 1, 1), amount)
    return saturate(mix(lit, tint, 0.3) if tint else lit, 1.15)


# ---------------------------------------------------------------- materials

_mats = {}


def _mixrgb(nt, fac, a, b, blend="MIX"):
    n = nt.nodes.new("ShaderNodeMix")
    n.data_type = "RGBA"
    n.blend_type = blend
    ins = {s.identifier: s for s in n.inputs}
    for sock, val in (("Factor_Float", fac), ("A_Color", a), ("B_Color", b)):
        if isinstance(val, bpy.types.NodeSocket):
            nt.links.new(val, ins[sock])
        elif isinstance(val, (int, float)):
            ins[sock].default_value = val
        else:
            ins[sock].default_value = val
    return next(s for s in n.outputs if s.identifier == "Result_Color")


def _math(nt, op, a, b=0.0):
    n = nt.nodes.new("ShaderNodeMath")
    n.operation = op
    for i, v in enumerate((a, b)):
        if isinstance(v, bpy.types.NodeSocket):
            nt.links.new(v, n.inputs[i])
        else:
            n.inputs[i].default_value = v
    return n.outputs[0]


def _new_mat(name):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    m.node_tree.nodes.clear()
    return m, m.node_tree


def _emit_out(nt, color, strength=1.0):
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Strength"].default_value = strength
    if isinstance(color, bpy.types.NodeSocket):
        nt.links.new(color, em.inputs["Color"])
    else:
        em.inputs["Color"].default_value = color
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(em.outputs[0], out.inputs["Surface"])
    return em


FILL_DIR = (0.62, -0.72, 0.3)


def _pattern(nt, col, coord, kind, color, scale=4.0):
    """Skin patterns painted over the toon colour.
    stripes: tiger bands; spots: round patches; stars: emissive speckles;
    scales: dark cell lines; bands: soft horizontal rings."""
    color = tuple(color)
    if kind in ("stripes", "bands"):
        w = nt.nodes.new("ShaderNodeTexWave")
        w.inputs["Scale"].default_value = scale
        w.inputs["Distortion"].default_value = 6.0 if kind == "stripes" else 1.0
        w.inputs["Detail"].default_value = 2.0
        w.bands_direction = "Z" if kind == "bands" else "X"
        nt.links.new(coord.outputs["Object"], w.inputs["Vector"])
        r = nt.nodes.new("ShaderNodeMapRange")
        r.inputs["From Min"].default_value = 0.72 if kind == "stripes" else 0.62
        r.inputs["From Max"].default_value = 0.78 if kind == "stripes" else 0.7
        nt.links.new(w.outputs["Fac"], r.inputs["Value"])
        return _mixrgb(nt, _math(nt, "MULTIPLY", r.outputs["Result"], 0.9), col, color)
    vor = nt.nodes.new("ShaderNodeTexVoronoi")
    vor.inputs["Scale"].default_value = scale
    nt.links.new(coord.outputs["Object"], vor.inputs["Vector"])
    r = nt.nodes.new("ShaderNodeMapRange")
    if kind == "spots":
        r.inputs["From Min"].default_value = 0.32
        r.inputs["From Max"].default_value = 0.26
        nt.links.new(vor.outputs["Distance"], r.inputs["Value"])
        return _mixrgb(nt, _math(nt, "MULTIPLY", r.outputs["Result"], 0.85), col, color)
    if kind == "stars":
        r.inputs["From Min"].default_value = 0.09
        r.inputs["From Max"].default_value = 0.04
        nt.links.new(vor.outputs["Distance"], r.inputs["Value"])
        hot = tuple(min(2.0, c * 2.0) for c in color[:3]) + (1,)
        return _mixrgb(nt, r.outputs["Result"], col, hot)
    # scales
    vor.feature = "DISTANCE_TO_EDGE"
    r.inputs["From Min"].default_value = 0.06
    r.inputs["From Max"].default_value = 0.02
    nt.links.new(vor.outputs["Distance"], r.inputs["Value"])
    return _mixrgb(nt, _math(nt, "MULTIPLY", r.outputs["Result"], 0.6), col, color)


def _spec_band(nt, col, light_dir, strength, light):
    """Blinn half-vector highlight. The normal's X is squashed so the highlight
    stretches into a band; it is cut into two hard steps like painted gloss."""
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    sq = nt.nodes.new("ShaderNodeVectorMath")
    sq.operation = "MULTIPLY"
    sq.inputs[1].default_value = (0.45, 1.0, 1.0)
    nt.links.new(geo.outputs["Normal"], sq.inputs[0])
    nn = nt.nodes.new("ShaderNodeVectorMath")
    nn.operation = "NORMALIZE"
    nt.links.new(sq.outputs[0], nn.inputs[0])
    h = nt.nodes.new("ShaderNodeVectorMath")
    h.operation = "ADD"
    h.inputs[1].default_value = Vector(light_dir).normalized()
    nt.links.new(geo.outputs["Incoming"], h.inputs[0])
    hn = nt.nodes.new("ShaderNodeVectorMath")
    hn.operation = "NORMALIZE"
    nt.links.new(h.outputs[0], hn.inputs[0])
    d = nt.nodes.new("ShaderNodeVectorMath")
    d.operation = "DOT_PRODUCT"
    nt.links.new(nn.outputs[0], d.inputs[0])
    nt.links.new(hn.outputs[0], d.inputs[1])
    spec = _math(nt, "POWER", _math(nt, "MAXIMUM", d.outputs["Value"], 0.0), 24.0)
    soft = nt.nodes.new("ShaderNodeMapRange")
    soft.inputs["From Min"].default_value = 0.18
    soft.inputs["From Max"].default_value = 0.22
    nt.links.new(spec, soft.inputs["Value"])
    hard = nt.nodes.new("ShaderNodeMapRange")
    hard.inputs["From Min"].default_value = 0.6
    hard.inputs["From Max"].default_value = 0.64
    nt.links.new(spec, hard.inputs["Value"])
    band = _math(nt, "ADD", _math(nt, "MULTIPLY", soft.outputs["Result"], 0.4),
                 _math(nt, "MULTIPLY", hard.outputs["Result"], 0.6))
    return _mixrgb(nt, _math(nt, "MULTIPLY", band, strength), col,
                   mix(light, (1, 1, 1, 1), 0.65), "SCREEN")


def toon(name, base, rim=None, rim_strength=0.9, glow=0.2, noise=0.12, blotch=None, veins=None, hem=None,
         gloss=0.8, sat=1.25, lit=0.28, top=0.4, pattern=None):
    """Painted toon look, all in the shader:
    - toon ramp from the key light (violet-pushed shadows),
    - body gradient: dark at the feet, light at the top (world Z, so every
      part of one Echo shares it),
    - inner glow towards the centre of each shape, edges darken before the outline,
    - hard banded specular like glossy paint,
    - strong coloured rim light in the Echo's accent,
    - optional emissive cracks (veins), spectral hem and paint noise.
    Output is unlit emission so colours stay saturated under Standard."""
    key = (name, tuple(base), tuple(rim or ()), rim_strength, glow, noise, tuple(blotch or ()),
           tuple(veins or ()), tuple(hem or ()), gloss, sat, lit, top, STYLE.get("fill", 0.0),
           repr(pattern))
    if key in _mats:
        return _mats[key]
    base = saturate(base, sat)
    light = light_of(base, rim, lit)
    shade = shade_of(base)
    m, nt = _new_mat(name)
    diff = nt.nodes.new("ShaderNodeBsdfDiffuse")
    diff.inputs["Color"].default_value = (1, 1, 1, 1)
    s2r = nt.nodes.new("ShaderNodeShaderToRGB")
    nt.links.new(diff.outputs[0], s2r.inputs[0])
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    cr = ramp.color_ramp
    cr.interpolation = "EASE"
    cr.elements[0].position, cr.elements[0].color = 0.06, shade
    cr.elements[1].position, cr.elements[1].color = 0.62, light
    mid = cr.elements.new(0.2)
    mid.color = mix(shade, base, 0.85)
    mid2 = cr.elements.new(0.4)
    mid2.color = base
    bw = nt.nodes.new("ShaderNodeRGBToBW")
    nt.links.new(s2r.outputs["Color"], bw.inputs[0])
    fill = STYLE.get("fill", 0.0)
    if fill:
        geo_f = nt.nodes.new("ShaderNodeNewGeometry")
        dfill = nt.nodes.new("ShaderNodeVectorMath")
        dfill.operation = "DOT_PRODUCT"
        dfill.inputs[1].default_value = FILL_DIR
        nt.links.new(geo_f.outputs["Normal"], dfill.inputs[0])
        lift = _math(nt, "MULTIPLY", _math(nt, "MAXIMUM", dfill.outputs["Value"], 0.0), fill)
        nt.links.new(_math(nt, "ADD", bw.outputs[0], lift), ramp.inputs["Fac"])
    else:
        nt.links.new(bw.outputs[0], ramp.inputs["Fac"])
    col = ramp.outputs["Color"]

    # body gradient over the whole model height
    geo = nt.nodes.new("ShaderNodeNewGeometry")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(geo.outputs["Position"], sep.inputs[0])
    gz = nt.nodes.new("ShaderNodeMapRange")
    gz.inputs["From Min"].default_value = STYLE.get("grad_lo", 0.0)
    gz.inputs["From Max"].default_value = STYLE.get("grad_hi", 2.4)
    nt.links.new(sep.outputs["Z"], gz.inputs["Value"])
    up = gz.outputs["Result"]
    down = _math(nt, "POWER", _math(nt, "SUBTRACT", 1.0, up), 1.5)
    col = _mixrgb(nt, _math(nt, "MULTIPLY", down, 0.75), col, shade)
    col = _mixrgb(nt, _math(nt, "MULTIPLY", _math(nt, "POWER", up, 2.0), top), col, light, "SCREEN")

    lw = nt.nodes.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = 0.4
    facing = lw.outputs["Facing"]
    # inner glow: the centre of each shape lifts towards a light tint
    centre = _math(nt, "POWER", _math(nt, "SUBTRACT", 1.0, facing), 2.0)
    col = _mixrgb(nt, _math(nt, "MULTIPLY", centre, glow), col, light, "SCREEN")
    # edges fall into shadow before the outline
    edge = _math(nt, "POWER", facing, 2.5)
    col = _mixrgb(nt, _math(nt, "MULTIPLY", edge, 0.7), col, shade)
    coord = nt.nodes.new("ShaderNodeTexCoord")
    if hem:
        # spectral fade: the lower part of the object glows in the hem colour
        sepo = nt.nodes.new("ShaderNodeSeparateXYZ")
        nt.links.new(coord.outputs["Object"], sepo.inputs[0])
        r = nt.nodes.new("ShaderNodeMapRange")
        r.inputs["From Min"].default_value = hem[4] if len(hem) > 4 else 0.45
        r.inputs["From Max"].default_value = 0.0
        nt.links.new(sepo.outputs["Z"], r.inputs["Value"])
        f = _math(nt, "POWER", r.outputs["Result"], 1.6)
        col = _mixrgb(nt, f, col, tuple(hem[:4]), "SCREEN")
    if blotch:
        tex = nt.nodes.new("ShaderNodeTexNoise")
        tex.inputs["Scale"].default_value = 3.2
        tex.inputs["Detail"].default_value = 4
        r = nt.nodes.new("ShaderNodeMapRange")
        r.inputs["From Min"].default_value = 0.52
        r.inputs["From Max"].default_value = 0.62
        nt.links.new(tex.outputs["Fac"], r.inputs["Value"])
        col = _mixrgb(nt, _math(nt, "MULTIPLY", r.outputs["Result"], 0.75), col, saturate(blotch, 1.3))
    if gloss:
        # glossy-paint specular from the key light (and the fill light, softer)
        col = _spec_band(nt, col, STYLE.get("key", (-0.4, -0.45, 0.8)), gloss, light)
        if fill:
            col = _spec_band(nt, col, FILL_DIR, gloss * min(1.0, fill * 2.5), light)
    if veins:
        # emissive cracks with a glow bleeding into the surface around them
        vor = nt.nodes.new("ShaderNodeTexVoronoi")
        vor.feature = "DISTANCE_TO_EDGE"
        vor.inputs["Scale"].default_value = veins[4] if len(veins) > 4 else 4.0
        warp = nt.nodes.new("ShaderNodeTexNoise")
        warp.inputs["Scale"].default_value = 2.5
        mixv = nt.nodes.new("ShaderNodeMix")
        mixv.data_type = "VECTOR"
        mixv.inputs[0].default_value = 0.25
        nt.links.new(coord.outputs["Object"], mixv.inputs[4])
        nt.links.new(warp.outputs["Color"], mixv.inputs[5])
        nt.links.new(coord.outputs["Object"], warp.inputs["Vector"])
        nt.links.new(next(o for o in mixv.outputs if o.identifier == "Result_Vector"), vor.inputs["Vector"])
        mask = nt.nodes.new("ShaderNodeTexNoise")
        mask.inputs["Scale"].default_value = 2.2
        nt.links.new(coord.outputs["Object"], mask.inputs["Vector"])
        mr = nt.nodes.new("ShaderNodeMapRange")
        dens = veins[5] if len(veins) > 5 else 0.0
        mr.inputs["From Min"].default_value = 0.42 - dens
        mr.inputs["From Max"].default_value = 0.56 - dens
        nt.links.new(mask.outputs["Fac"], mr.inputs["Value"])
        hot = saturate(tuple(veins[:4]), 1.4)
        # wide soft glow first, then the hot core line on top
        halo_r = nt.nodes.new("ShaderNodeMapRange")
        halo_r.inputs["From Min"].default_value = 0.07
        halo_r.inputs["From Max"].default_value = 0.0
        nt.links.new(vor.outputs["Distance"], halo_r.inputs["Value"])
        hf = _math(nt, "MULTIPLY", _math(nt, "POWER", halo_r.outputs["Result"], 2.0), mr.outputs["Result"])
        col = _mixrgb(nt, _math(nt, "MULTIPLY", hf, 0.6), col, hot, "ADD")
        line = nt.nodes.new("ShaderNodeMapRange")
        line.inputs["From Min"].default_value = 0.03
        line.inputs["From Max"].default_value = 0.008
        nt.links.new(vor.outputs["Distance"], line.inputs["Value"])
        lf = _math(nt, "MULTIPLY", line.outputs["Result"], mr.outputs["Result"])
        col = _mixrgb(nt, lf, col, tuple(min(1.6, c * 1.8) for c in mix(hot, (1, 0.85, 0.4, 1), 0.15)[:3]) + (1,))
    if rim:
        # strong coloured rim: all round the silhouette, brighter on the lit side
        lw2 = nt.nodes.new("ShaderNodeLayerWeight")
        lw2.inputs["Blend"].default_value = 0.5
        fr = nt.nodes.new("ShaderNodeMapRange")
        fr.inputs["From Min"].default_value = 0.6
        fr.inputs["From Max"].default_value = 0.68
        nt.links.new(lw2.outputs["Facing"], fr.inputs["Value"])
        lit = nt.nodes.new("ShaderNodeMapRange")
        lit.inputs["From Min"].default_value = 0.0
        lit.inputs["From Max"].default_value = 0.5
        lit.inputs["To Min"].default_value = 0.35
        nt.links.new(bw.outputs[0], lit.inputs["Value"])
        f = _math(nt, "MULTIPLY", _math(nt, "MULTIPLY", fr.outputs["Result"], lit.outputs["Result"]),
                  rim_strength)
        rimc = saturate(rim, 1.2)
        col = _mixrgb(nt, f, col, tuple(min(2.0, c * 1.6) for c in rimc[:3]) + (1,))
    if pattern:
        col = _pattern(nt, col, coord, *pattern)
    if noise:
        tex = nt.nodes.new("ShaderNodeTexNoise")
        tex.inputs["Scale"].default_value = 9
        tex.inputs["Detail"].default_value = 6
        r = nt.nodes.new("ShaderNodeMapRange")
        r.inputs["To Min"].default_value = 1 - noise
        r.inputs["To Max"].default_value = 1 + noise
        nt.links.new(tex.outputs["Fac"], r.inputs["Value"])
        val = nt.nodes.new("ShaderNodeCombineColor")
        for i in range(3):
            nt.links.new(r.outputs["Result"], val.inputs[i])
        col = _mixrgb(nt, 1.0, col, val.outputs[0], "MULTIPLY")
    _emit_out(nt, col)
    _mats[key] = m
    return m


def glow_mat(name, color, strength=3.0, core=(1, 1, 1, 1)):
    """Emissive eyes and gems: white-hot centre fading to the colour at the rim."""
    key = ("glow", name, tuple(color), strength)
    if key in _mats:
        return _mats[key]
    m, nt = _new_mat(name)
    lw = nt.nodes.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = 0.5
    f = _math(nt, "POWER", _math(nt, "SUBTRACT", 1.0, lw.outputs["Facing"]), 3.0)
    col = _mixrgb(nt, f, color, mix(color, core, 0.85))
    _emit_out(nt, col, strength)
    _mats[key] = m
    return m


def gem_mat(name, color):
    """Faceted gem: flat-shaded toon plus a strong emissive core."""
    key = ("gem", name, tuple(color))
    if key in _mats:
        return _mats[key]
    m, nt = _new_mat(name)
    lw = nt.nodes.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = 0.55
    diff = nt.nodes.new("ShaderNodeBsdfDiffuse")
    s2r = nt.nodes.new("ShaderNodeShaderToRGB")
    nt.links.new(diff.outputs[0], s2r.inputs[0])
    bw = nt.nodes.new("ShaderNodeRGBToBW")
    nt.links.new(s2r.outputs["Color"], bw.inputs[0])
    col = _mixrgb(nt, bw.outputs[0], mix(color, (0.02, 0.0, 0.08, 1), 0.45), light_of(color))
    centre = _math(nt, "POWER", _math(nt, "SUBTRACT", 1.0, lw.outputs["Facing"]), 2.0)
    col = _mixrgb(nt, centre, col, mix(color, (1, 1, 1, 1), 0.7), "SCREEN")
    _emit_out(nt, col, 1.6)
    _mats[key] = m
    return m


def flat_mat(name, color, strength=1.0):
    key = ("flat", name, tuple(color), strength)
    if key in _mats:
        return _mats[key]
    m, nt = _new_mat(name)
    _emit_out(nt, color, strength)
    _mats[key] = m
    return m


def outline_mat():
    key = ("outline", tuple(STYLE["outline_col"]))
    if key in _mats:
        return _mats[key]
    m, nt = _new_mat("outline")
    _emit_out(nt, STYLE["outline_col"])
    m.use_backface_culling = True
    _mats[key] = m
    return m


def halo_mat(name, color, strength=2.0, falloff=2.2):
    """Soft radial glow for planes: emission fading to transparent."""
    key = ("halo", name, tuple(color), strength, falloff)
    if key in _mats:
        return _mats[key]
    m, nt = _new_mat(name)
    coord = nt.nodes.new("ShaderNodeTexCoord")
    grad = nt.nodes.new("ShaderNodeTexGradient")
    grad.gradient_type = "SPHERICAL"
    nt.links.new(coord.outputs["Object"], grad.inputs["Vector"])
    p = _math(nt, "POWER", grad.outputs["Fac"], falloff)
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = color
    em.inputs["Strength"].default_value = strength
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mx = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(p, mx.inputs["Fac"])
    nt.links.new(tr.outputs[0], mx.inputs[1])
    nt.links.new(em.outputs[0], mx.inputs[2])
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(mx.outputs[0], out.inputs["Surface"])
    if hasattr(m, "surface_render_method"):
        m.surface_render_method = "BLENDED"
    else:
        m.blend_method = "BLEND"
    _mats[key] = m
    return m


# ---------------------------------------------------------------- geometry


def _collection():
    col = bpy.data.collections.get(SPRITE)
    if col is None:
        col = bpy.data.collections.new(SPRITE)
        bpy.context.scene.collection.children.link(col)
    elif col.name not in bpy.context.scene.collection.children:
        bpy.context.scene.collection.children.link(col)
    return col


def finish(bm, name, mat, outline=True, subsurf=2, smooth=True, width=None):
    me = bpy.data.meshes.new(name)
    bm.normal_update()
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = smooth
    ob = bpy.data.objects.new(name, me)
    _collection().objects.link(ob)
    me.materials.append(mat)
    if subsurf:
        s = ob.modifiers.new("subsurf", "SUBSURF")
        s.levels = s.render_levels = subsurf
    if outline:
        me.materials.append(outline_mat())
        so = ob.modifiers.new("outline", "SOLIDIFY")
        so.thickness = width if width is not None else STYLE["outline_w"]
        so.offset = 1.0
        so.use_flip_normals = True
        so.use_rim = False
        so.material_offset = 1
    return ob


def ellipsoid(name, center, radii, mat, rot=(0, 0, 0), segs=32, rings=16, **kw):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=segs, v_segments=rings, radius=1.0)
    m = (Matrix.Translation(center) @ _euler(rot) @ Matrix.Diagonal((*radii, 1.0)))
    bmesh.ops.transform(bm, matrix=m, verts=bm.verts)
    return finish(bm, name, mat, **kw)


def _euler(rot):
    from mathutils import Euler
    return Euler(tuple(math.radians(a) for a in rot)).to_matrix().to_4x4()


def lathe(name, profile, mat, center=(0, 0, 0), segs=48, depth=1.0, jag=None, rot=(0, 0, 0), **kw):
    """Revolve [(radius, z)] around Z. depth squashes Y. jag(angle) -> dz is
    applied to the first ring (a ragged hem)."""
    bm = bmesh.new()
    rings = []
    for i, (r, z) in enumerate(profile):
        if r < 1e-4:
            rings.append([bm.verts.new((0, 0, z))])
            continue
        ring = []
        for k in range(segs):
            a = 2 * math.pi * k / segs
            dz = jag(a) if (jag and i == 0) else 0.0
            ring.append(bm.verts.new((r * math.sin(a), -r * math.cos(a) * depth, z + dz)))
        rings.append(ring)
    for a, b in zip(rings, rings[1:]):
        if len(a) == 1 and len(b) == 1:
            continue
        for k in range(segs):
            k2 = (k + 1) % segs
            if len(a) == 1:
                bm.faces.new((a[0], b[k2], b[k]))
            elif len(b) == 1:
                bm.faces.new((a[k], a[k2], b[0]))
            else:
                bm.faces.new((a[k], a[k2], b[k2], b[k]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    m = Matrix.Translation(center) @ _euler(rot)
    bmesh.ops.transform(bm, matrix=m, verts=bm.verts)
    return finish(bm, name, mat, **kw)


def tube(name, path, radii, mat, segs=16, flat=1.0, cap=True, **kw):
    """Sweep a circle along path points; radii per point (0 = pointed tip).
    flat squashes the cross-section (for ears, claws, blades)."""
    path = [Vector(p) for p in path]
    bm = bmesh.new()
    rings = []
    up = Vector((0, -1, 0))
    for i, p in enumerate(path):
        t = (path[min(i + 1, len(path) - 1)] - path[max(i - 1, 0)]).normalized()
        side = t.cross(up)
        if side.length < 1e-4:
            side = t.cross(Vector((1, 0, 0)))
        side.normalize()
        nrm = side.cross(t).normalized()
        r = radii[i]
        if r < 1e-4:
            rings.append([bm.verts.new(p)])
            continue
        rings.append([bm.verts.new(p + side * math.cos(2 * math.pi * k / segs) * r
                                   + nrm * math.sin(2 * math.pi * k / segs) * r * flat)
                      for k in range(segs)])
    for a, b in zip(rings, rings[1:]):
        for k in range(segs):
            k2 = (k + 1) % segs
            if len(a) == 1:
                bm.faces.new((a[0], b[k], b[k2]))
            elif len(b) == 1:
                bm.faces.new((a[k], b[0], a[k2]))
            else:
                bm.faces.new((a[k], b[k], b[k2], a[k2]))
    if cap:
        for ring in (rings[0], rings[-1]):
            if len(ring) > 2:
                bm.faces.new(ring)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return finish(bm, name, mat, **kw)


def ring(name, center, radius, thick, mat, axis="Y", squash=1.0, segs=20, **kw):
    """A closed ring (torus) around `axis` through center; squash stretches it along Z (or X for axis Z)."""
    cx, cy, cz = center
    pts = []
    for k in range(segs + 1):
        a = 2 * math.pi * k / segs
        u, v = math.cos(a) * radius, math.sin(a) * radius * squash
        pts.append((cx + u, cy + v, cz) if axis == "Z" else (cx + u, cy, cz + v) if axis == "Y" else (cx, cy + u, cz + v))
    return tube(name, pts, [thick] * (segs + 1), mat, segs=8, cap=False, **kw)


def bezier(p0, p1, p2, n=8):
    p0, p1, p2 = Vector(p0), Vector(p1), Vector(p2)
    return [((1 - t) ** 2) * p0 + 2 * (1 - t) * t * p1 + t * t * p2
            for t in (i / (n - 1) for i in range(n))]


def gem(name, center, size, color, rot=(0, 0, 0), stretch=1.35):
    """Octahedral gem, faceted (no subsurf, flat shading)."""
    bm = bmesh.new()
    pts = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, stretch), (0, 0, -stretch)]
    v = [bm.verts.new(p) for p in pts]
    for a, b in ((0, 2), (2, 1), (1, 3), (3, 0)):
        bm.faces.new((v[a], v[b], v[4]))
        bm.faces.new((v[b], v[a], v[5]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    m = Matrix.Translation(center) @ _euler(rot) @ Matrix.Scale(size, 4)
    bmesh.ops.transform(bm, matrix=m, verts=bm.verts)
    return finish(bm, name, gem_mat(name, color), subsurf=0, smooth=False,
                  width=STYLE["outline_w"] * 0.8)


def halo(name, center, size, color, strength=2.0, falloff=2.2, squash=1.0):
    """Camera-facing glow disc (a plane in XZ)."""
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=1.0)
    bmesh.ops.rotate(bm, verts=bm.verts, matrix=Matrix.Rotation(math.radians(90), 3, "X"))
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(name, me)
    _collection().objects.link(ob)
    me.materials.append(halo_mat(name, color, strength, falloff))
    ob.location = center
    ob.scale = (size, 1, size * squash)
    ob["halo"] = True
    ob["falloff"] = falloff
    return ob


def star(name, center, size, color):
    """Flat four-point sparkle facing the camera, with a soft glow."""
    bm = bmesh.new()
    c = bm.verts.new((0, 0, 0))
    pts = []
    for k in range(8):
        a = math.pi / 2 * (k // 2) + (math.pi / 4 if k % 2 else 0)
        r = 1.0 if k % 2 == 0 else 0.22
        pts.append(bm.verts.new((math.sin(a) * r, 0, math.cos(a) * r)))
    for k in range(8):
        bm.faces.new((c, pts[k], pts[(k + 1) % 8]))
    bmesh.ops.transform(bm, matrix=Matrix.Translation(center) @ Matrix.Scale(size, 4), verts=bm.verts)
    ob = finish(bm, name, flat_mat("sparkle", mix(color, (1, 1, 1, 1), 0.55), 2.5),
                outline=False, subsurf=0, smooth=False)
    ob["halo"] = True
    halo(name + "_glow", (center[0], center[1] - 0.02, center[2]), size * 2.6, color, strength=1.5)
    return ob


def sparkles(anchors, color, count):
    """Sparkles around the silhouette, at fixed slots so they never cover the face."""
    cx, _, cz = anchors["center"]
    slots = [(-0.82, 0.55, 0.09), (0.86, 0.15, 0.07), (-0.7, -0.55, 0.06), (0.72, 0.85, 0.06),
             (0.95, -0.45, 0.05), (-0.95, 0.05, 0.05), (-0.4, 1.05, 0.045)]
    for dx, dz, s in slots[:count]:
        star("sparkle", (cx + dx, -0.7, cz + dz), s, color)


def embers(anchors, count):
    """A boss's embers: small hot sparks rising around it, in place of sparkles."""
    cx, _, cz = anchors["center"]
    hot = glow_mat("ember", hex_lin("#FF5A1E"), 3.0, core=hex_lin("#FFD28A"))
    slots = [(-0.7, 0.45), (0.72, 0.2), (-0.55, -0.4), (0.6, 0.75), (0.75, -0.3)]
    for k, (dx, dz) in enumerate(slots[:count]):
        sz = 0.035 + 0.015 * (k % 3)
        ellipsoid("ember", (cx + dx, -0.7, cz + dz), (sz, sz, sz * 1.6), hot, outline=False, subsurf=1)
        halo("ember_glow", (cx + dx, -0.75, cz + dz), sz * 4, hex_lin("#FF3A1E"), strength=1.4)


def box(name, center, half, mat, bevel=0.15, rot=(0, 0, 0), **kw):
    """Rounded box: half extents, bevel as a fraction of the smallest half extent."""
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=2.0)
    bmesh.ops.transform(bm, matrix=Matrix.Diagonal((*half, 1.0)), verts=bm.verts)
    if bevel:
        bmesh.ops.bevel(bm, geom=list(bm.edges) + list(bm.verts), offset=bevel * min(half), segments=3,
                        profile=0.5, affect="EDGES")
    bmesh.ops.transform(bm, matrix=Matrix.Translation(center) @ _euler(rot), verts=bm.verts)
    kw.setdefault("subsurf", 0)
    return finish(bm, name, mat, **kw)


def lantern(center, p, metal):
    """Small hanging lantern with a glowing core."""
    x, y, z = center
    ellipsoid("lantern_glass", (x, y, z), (0.1, 0.1, 0.13), glow_mat("lantern", p["accent"], 2.6),
              width=STYLE["outline_w"] * 0.6)
    lathe("lantern_cap", [(0.0, z + 0.1), (0.13, z + 0.11), (0.06, z + 0.2), (0.0, z + 0.22)], metal,
          center=(x, y, 0), segs=16, subsurf=1)
    lathe("lantern_base", [(0.0, z - 0.16), (0.12, z - 0.15), (0.12, z - 0.11), (0.0, z - 0.1)], metal,
          center=(x, y, 0), segs=16, subsurf=1)
    for k in range(4):
        a = math.pi / 4 + k * math.pi / 2
        tube("lantern_bar", [(x + 0.11 * math.cos(a), y + 0.11 * math.sin(a), z - 0.12),
                             (x + 0.11 * math.cos(a), y + 0.11 * math.sin(a), z + 0.11)], [0.015, 0.015], metal,
             segs=6, subsurf=0, width=STYLE["outline_w"] * 0.5)
    halo("lantern_glow", (x, y - 0.25, z), 0.55, p["accent"], strength=2.0)


def zigzag(a, b, n, amp, seed=0):
    a, b = Vector(a), Vector(b)
    side = (b - a).cross(Vector((0, 1, 0))).normalized()
    return [a.lerp(b, i / (n - 1)) + side * (amp * (1 if (i + seed) % 2 else -1) if 0 < i < n - 1 else 0)
            for i in range(n)]


# ---------------------------------------------------------------- shared face


def face(center, size, accent, eyes="round", lip=None):
    """Dark face disc with two glowing eyes, the Core's signature. lip: material
    of a hood rim drawn around the face (the opening the face looks out of)."""
    cx, cy, cz = center
    if lip is not None:
        ring = [(cx + math.sin(a) * size * 1.08, cy + 0.02 - 0.06 * math.cos(a) ** 2, cz + math.cos(a) * size * 0.95)
                for a in (2 * math.pi * k / 24 for k in range(25))]
        tube("hood_lip", ring, [size * 0.17] * 25, lip, segs=12, cap=False)
    dark = toon("face", (0.012, 0.008, 0.02, 1), rim=mix(accent, (0, 0, 0, 1), 0.4),
                rim_strength=0.5, glow=0.0, noise=0.0)
    ellipsoid("face", center, (size, size * 0.5, size * 0.85), dark, width=STYLE["outline_w"] * 0.6)
    if STYLE.get("boss"):
        # bosses glare: hostile eyes, slanted down to the middle under a heavy brow
        accent = STYLE["boss_eye"]
        if eyes not in ("single", "visor", "three"):
            eyes = "angry"
    eye = glow_mat("eye", accent, 3.0)
    if eyes == "angry":
        for s in (-1, 1):
            ex, ez = cx + s * size * 0.4, cz + size * 0.04
            ellipsoid("eye", (ex, cy - size * 0.42, ez), (size * 0.26, size * 0.09, size * 0.15), eye,
                      rot=(0, s * 24, 0), outline=False)
            box("brow", (cx + s * size * 0.36, cy - size * 0.5, ez + size * 0.2),
                (size * 0.34, size * 0.05, size * 0.07), dark, bevel=0.3, rot=(0, s * 24, 0), outline=False)
            halo("eye_glow", (ex, cy - size * 0.6, ez), size * 0.6, accent, strength=2.0, falloff=2.4)
        return
    if eyes in ("single", "three"):
        ellipsoid("eye", (cx, cy - size * 0.42, cz + size * 0.05), (size * 0.3, size * 0.12, size * 0.32), eye,
                  outline=False)
        halo("eye_glow", (cx, cy - size * 0.6, cz), size * 0.8, accent, strength=1.6, falloff=2.6)
        if eyes == "single":
            return
    if eyes == "visor":
        box("eye", (cx, cy - size * 0.45, cz + size * 0.08), (size * 0.62, size * 0.06, size * 0.09), eye,
            bevel=0.5, outline=False)
        halo("eye_glow", (cx, cy - size * 0.6, cz), size * 0.9, accent, strength=1.4, falloff=2.6, squash=0.4)
        return
    for s in (-1, 1):
        if eyes == "three":
            break
        ex = cx + s * size * 0.42
        if eyes == "closed":
            ez = cz + size * 0.05
            arc = [(ex + math.cos(a) * size * 0.18, cy - size * 0.45, ez + math.sin(a) * size * 0.1)
                   for a in (math.pi * (0.15 + 0.7 * k / 6) for k in range(7))]
            tube("eye", arc, [size * 0.05] * 7, eye, segs=8, subsurf=1, outline=False)
            halo("eye_glow", (ex, cy - size * 0.6, ez), size * 0.45, accent, strength=1.2, falloff=2.6)
            continue
        ez = cz + size * 0.08
        if eyes == "slit":
            ellipsoid("eye", (ex, cy - size * 0.42, ez), (size * 0.24, size * 0.08, size * 0.11), eye,
                      rot=(0, s * -18, 0), outline=False)
        else:
            ellipsoid("eye", (ex, cy - size * 0.42, ez), (size * 0.2, size * 0.1, size * 0.24), eye,
                      outline=False)
        halo("eye_glow", (ex, cy - size * 0.6, ez), size * 0.55, accent, strength=1.6, falloff=2.6)
    if eyes == "three":
        for s in (-1, 1):
            ellipsoid("eye", (cx + s * size * 0.45, cy - size * 0.4, cz - size * 0.05),
                      (size * 0.17, size * 0.1, size * 0.2), eye, outline=False)
        ellipsoid("eye", (cx, cy - size * 0.4, cz + size * 0.45), (size * 0.12, size * 0.08, size * 0.17), eye,
                  outline=False)


# ---------------------------------------------------------------- bases


def skin(p, parts, name="body", base_key="body", **kw):
    """Body material from parts["skin"]: plain, cracks, stripes, spots, stars, scales, bands.
    The pattern colour is palette["pattern"] (default: a dark tone of the body)."""
    kind = parts.get("skin", "plain")
    base = p[base_key]
    pat = p.get("pattern", mix(base, (0, 0, 0, 1), 0.65))
    if kind == "cracks":
        # near-black hide, the light lives only in the cracks
        return toon(name, base, rim=p["accent"], rim_strength=0.8, glow=0.05, noise=0.05,
                    veins=(*p["accent"], 3.2, 0.12), sat=1.1, lit=0.1, top=0.08, gloss=0.5, **kw)
    if kind in ("stripes", "spots", "scales", "bands"):
        sc = {"stripes": 2.2, "spots": 5.0, "scales": 9.0, "bands": 3.0}[kind]
        return toon(name, base, rim=p["accent"], pattern=(kind, pat, sc), **kw)
    if kind == "stars":
        return toon(name, base, rim=p["accent"], pattern=("stars", p["accent"], 7.0), **kw)
    return toon(name, base, rim=p["accent"], **kw)


def _beast_head(p, parts, body, dark, c, r=1.0, face_on=True):
    """Big chibi head with the Core face; ears / horns from parts."""
    x, y, z = c
    ellipsoid("head", (x, y, z), (0.44 * r, 0.4 * r, 0.37 * r), body)
    ellipsoid("brow", (x, y - 0.06 * r, z + 0.16 * r), (0.4 * r, 0.3 * r, 0.15 * r), body)
    ears = parts.get("ears", "pointed")
    for s in (-1, 1):
        if ears == "pointed":
            path = bezier((x + s * 0.26 * r, y + 0.1 * r, z + 0.2 * r), (x + s * 0.42 * r, y + 0.18 * r, z + 0.44 * r),
                          (x + s * 0.48 * r, y + 0.28 * r, z + 0.66 * r), 6)
            rad = [0.17, 0.15, 0.11, 0.075, 0.035, 0.0]
        elif ears == "long":
            path = bezier((x + s * 0.16 * r, y + 0.1 * r, z + 0.25 * r), (x + s * 0.3 * r, y + 0.15 * r, z + 0.8 * r),
                          (x + s * 0.42 * r, y + 0.25 * r, z + 1.1 * r), 7)
            rad = [0.12, 0.15, 0.16, 0.15, 0.12, 0.07, 0.0]
        elif ears == "round":
            path = bezier((x + s * 0.3 * r, y + 0.1 * r, z + 0.22 * r), (x + s * 0.42 * r, y + 0.12 * r, z + 0.38 * r),
                          (x + s * 0.4 * r, y + 0.14 * r, z + 0.48 * r), 5)
            rad = [0.12, 0.17, 0.18, 0.14, 0.0]
        elif ears == "mouse":
            ellipsoid("ear", (x + s * 0.4 * r, y + 0.05 * r, z + 0.36 * r), (0.3 * r, 0.07 * r, 0.3 * r), body,
                      rot=(0, s * -25, 0))
            ellipsoid("ear_in", (x + s * 0.4 * r, y - 0.02 * r, z + 0.36 * r), (0.2 * r, 0.03 * r, 0.2 * r),
                      toon("ear_pink", hex_lin("#F2A0B8"), rim=p["accent"], glow=0.4), rot=(0, s * -25, 0), outline=False)
            continue
        elif ears == "tufts":
            path = bezier((x + s * 0.28 * r, y + 0.1 * r, z + 0.2 * r), (x + s * 0.4 * r, y + 0.15 * r, z + 0.42 * r),
                          (x + s * 0.5 * r, y + 0.2 * r, z + 0.78 * r), 6)
            rad = [0.15, 0.12, 0.08, 0.05, 0.025, 0.0]
        else:
            break
        tube("ear", [Vector(v) for v in path], [q * r for q in rad], body, flat=0.45)
        tube("ear_in", [Vector(v) + Vector((0, -0.05 * r, 0)) for v in path[1:-1]],
             [q * r * 0.55 for q in rad[1:-1]], dark, flat=0.3, outline=False)
    if face_on:
        face((x, y - 0.27 * r, z - 0.04 * r), 0.34 * r, p["accent"], parts.get("eyes", "round"))


def _tail(kind, root, body, accent_mat, dark, side=1.0):
    x, y, z = root
    if kind == "bushy":
        path = bezier((x, y, z), (x + 0.1 * side, y + 0.45, z + 0.2), (x + 0.15 * side, y + 0.3, z + 0.85), 9)
        tube("tail", path, [0.1, 0.15, 0.19, 0.21, 0.2, 0.17, 0.13, 0.07, 0.0], body)
    elif kind == "spiked":
        path = bezier((x, y, z), (x + 0.05 * side, y + 0.4, z + 0.15), (x + 0.1 * side, y + 0.3, z + 0.75), 8)
        tube("tail", path, [0.1, 0.12, 0.12, 0.1, 0.08, 0.06, 0.035, 0.0], body)
        for k in (2, 4, 6):
            q = Vector(path[k])
            tube("tail_spike", [q, q + Vector((0, 0.15, 0.05))], [0.05, 0.0], dark, subsurf=1)
    elif kind == "scorpion":
        # a chain of shrinking plates arching over the back, ending in a hooked stinger
        path = bezier((x, y, z), (x, y + 0.75, z + 0.55), (x, y + 0.15, z + 1.3), 9)
        for k, q in enumerate(path):
            r = 0.15 - 0.009 * k
            ellipsoid("tail_seg", tuple(q), (r, r, r * 0.8), body if k % 2 == 0 else dark, segs=20, rings=10)
        q = Vector(path[-1])
        ellipsoid("stinger_bulb", tuple(q + Vector((0, -0.08, 0.06))), (0.13, 0.13, 0.11), accent_mat)
        tube("stinger", bezier(q + Vector((0, -0.12, 0.08)), q + Vector((0, -0.38, 0.1)), q + Vector((0, -0.42, -0.12)), 6),
             [0.08, 0.065, 0.05, 0.035, 0.02, 0.0], accent_mat)
    elif kind == "rat":
        path = bezier((x, y, z - 0.1), (x + 0.75 * side, y + 0.45, z - 0.6), (x + 1.15 * side, y + 0.1, z + 0.05), 11)
        tube("tail", path, [0.07, 0.065, 0.06, 0.05, 0.045, 0.04, 0.032, 0.025, 0.02, 0.014, 0.0], accent_mat)
    elif kind == "thin":
        path = bezier((x, y, z), (x + 0.55 * side, y + 0.45, z - 0.05), (x + 0.7 * side, y + 0.2, z + 0.55), 9)
        tube("tail", path, [0.08, 0.075, 0.07, 0.06, 0.05, 0.04, 0.03, 0.02, 0.0], body)
    elif kind == "flame":
        path = bezier((x, y, z), (x + 0.1 * side, y + 0.5, z + 0.2), (x + 0.2 * side, y + 0.35, z + 0.9), 8)
        tube("tail", path, [0.12, 0.15, 0.17, 0.16, 0.13, 0.09, 0.05, 0.0], accent_mat)
    elif kind == "stub":
        ellipsoid("tail", (x, y + 0.1, z + 0.05), (0.13, 0.13, 0.13), body)
    elif kind == "fan":
        for k, a in enumerate((-40, -20, 0, 20, 40)):
            ra = math.radians(a)
            tip = (x + math.sin(ra) * 0.55, y + 0.25, z + 0.25 + math.cos(ra) * 0.5)
            tube("feather", [(x, y, z), tip], [0.1, 0.02], accent_mat if k % 2 else body, flat=0.35)


def base_beast(p, parts):
    plan = parts.get("body", "quadruped")
    return {"quadruped": _quadruped, "brute": _brute, "bird": _bird, "owl": _owl, "arachnid": _arachnid,
            "insect": _insect}[plan](p, parts)


def _quadruped(p, parts):
    """Dog / cat / horse: one smooth torso, four thick legs, a tail in the
    silhouette. Turned so all four legs and the tail read; the head looks at us."""
    body = skin(p, parts)
    dark = toon("dark", mix(p["body"], (0.0, 0.0, 0.0, 1), 0.6), rim=p["accent"], gloss=0.0)
    acc = toon("accent_part", p.get("second", p["accent"]), rim=p["accent"], glow=0.4)
    lz = {"long": 0.15, "short": -0.2}.get(parts.get("legs"), 0.0)
    # torso: one swept mass from chest to rump
    tube("torso", [(0, -0.36, 0.7 + lz), (0, -0.2, 0.72 + lz), (0, 0.15, 0.72 + lz), (0, 0.5, 0.68 + lz),
                   (0, 0.74, 0.64 + lz), (0, 0.86, 0.62 + lz)],
         [0.22, 0.33, 0.36, 0.36, 0.3, 0.16], body, flat=0.92)
    leg_r = [0.15, 0.14, 0.125, 0.115, 0.11]
    for s in (-1, 1):
        tube("leg", bezier((s * 0.2, -0.16, 0.66 + lz), (s * 0.23, -0.2, 0.3), (s * 0.21, -0.22, 0.05), 5), leg_r, body)
        tube("leg_h", bezier((s * 0.21, 0.62, 0.66 + lz), (s * 0.27, 0.75, 0.3), (s * 0.22, 0.6, 0.05), 5),
             [0.2, 0.16, 0.13, 0.115, 0.11], body)
        for y0 in (-0.22, 0.6):
            for dx in (-0.05, 0.05):
                tube("claw", [(s * 0.21 + dx, y0 - 0.08, 0.05), (s * 0.21 + dx, y0 - 0.2, 0.02)], [0.035, 0.0], dark,
                     subsurf=1, width=STYLE["outline_w"] * 0.6)
    tk = parts.get("tail", "bushy")
    _tail(tk, (0, 0.84, 0.72 + lz), body, acc, dark, side=-1 if tk == "rat" else 1)
    if parts.get("mane"):
        mane = toon("mane", p.get("second", mix(p["body"], (1, 1, 1, 1), 0.4)), rim=p["accent"], glow=0.4)
        for k in range(9):
            a = math.radians(-100 + k * 25)
            tube("mane", [(0, -0.4, 1.0 + lz), (math.sin(a) * 0.62, -0.25, 1.0 + lz + math.cos(a) * 0.58)],
                 [0.16, 0.0], mane, flat=0.5)
    # head(s): looks at the camera (tagged so the body yaw does not turn it)
    heads = [(0, -0.5, 1.02 + lz, 1.0)]
    if parts.get("heads") == 3:
        heads = [(-0.72, -0.28, 0.86 + lz, 0.74), (0.72, -0.28, 0.86 + lz, 0.74)] + heads
    before = set(bpy.data.collections[SPRITE].objects)
    tube("neck", [(0, -0.28, 0.78 + lz), (0, -0.42, 0.95 + lz)], [0.24, 0.22], body)
    for hx, hy, hz, r in heads:
        if hx:
            tube("neck", bezier((0, -0.24, 0.8 + lz), (hx * 0.5, -0.3, 0.9 + lz), (hx * 0.85, hy, hz), 4),
                 [0.22, 0.2, 0.18, 0.16], body)
        _beast_head(p, parts, body, dark, (hx, hy, hz), r)
    for ob in set(bpy.data.collections[SPRITE].objects) - before:
        ob["head"] = True
    hz = 1.02 + lz
    return {"shoulders": [(-0.26, -0.15, 0.95 + lz), (0.26, -0.15, 0.95 + lz)], "chest": (0, -0.5, 0.62 + lz),
            "head_top": (0, -0.5, hz + 0.36), "head_r": 0.42, "head_c": (0, -0.5, hz),
            "waist": (0, 0.25, 0.72 + lz, 0.38), "center": (0, 0.1, 0.75 + lz * 0.5), "back": (0, 0.3, 1.0 + lz),
            "hand_r": (0.3, -0.3, 0.3), "hand_l": (-0.3, -0.3, 0.3), "yaw": 42, "head_yaw": 12}


def _brute(p, parts):
    """Troll / ape / minotaur / wendigo: big hunched torso, long arms, short legs."""
    body = skin(p, parts)
    dark = toon("dark", mix(p["body"], (0.0, 0.0, 0.0, 1), 0.6), rim=p["accent"], gloss=0.0)
    belly = toon("belly", p.get("second", mix(p["body"], (1, 1, 1, 1), 0.3)), rim=p["accent"], glow=0.4)
    ellipsoid("torso", (0, 0.05, 0.8), (0.62, 0.48, 0.55), body, rot=(-12, 0, 0))
    ellipsoid("belly", (0, -0.3, 0.68), (0.4, 0.2, 0.36), belly)
    for s in (-1, 1):
        tube("leg", [(s * 0.26, 0.05, 0.4), (s * 0.3, -0.02, 0.18), (s * 0.3, -0.05, 0.05)], [0.18, 0.16, 0.15], body)
        ellipsoid("foot", (s * 0.3, -0.14, 0.05), (0.17, 0.22, 0.07), dark)
        tube("arm", bezier((s * 0.55, 0.0, 1.1), (s * 0.85, -0.1, 0.75), (s * 0.78, -0.2, 0.22), 6),
             [0.2, 0.2, 0.19, 0.18, 0.18, 0.17], body)
        ellipsoid("fist", (s * 0.78, -0.24, 0.16), (0.2, 0.2, 0.17), dark)
    before = set(bpy.data.collections[SPRITE].objects)
    hz = 1.32
    _beast_head(p, parts, body, dark, (0, -0.18, hz), 0.95)
    if parts.get("tusks"):
        tusk = toon("tusk", p.get("metal", (0.9, 0.85, 0.7, 1)), rim=p["accent"])
        for s in (-1, 1):
            tube("tusk", bezier((s * 0.16, -0.5, hz - 0.22), (s * 0.24, -0.6, hz - 0.1), (s * 0.2, -0.58, hz + 0.08), 5),
                 [0.06, 0.05, 0.04, 0.025, 0.0], tusk)
    for ob in set(bpy.data.collections[SPRITE].objects) - before:
        ob["head"] = True
    return {"shoulders": [(-0.55, -0.05, 1.12), (0.55, -0.05, 1.12)], "chest": (0, -0.5, 0.95),
            "head_top": (0, -0.18, hz + 0.36), "head_r": 0.42, "head_c": (0, -0.18, hz),
            "waist": (0, 0.05, 0.55, 0.56), "center": (0, 0, 0.85), "back": (0, 0.4, 1.1),
            "hand_r": (0.8, -0.5, 0.2), "hand_l": (-0.8, -0.5, 0.2)}  # in front of the fists, so props show


def _owl(p, parts):
    """Owl: upright round body, wings folded against the sides, short ear tufts and a pale
    facial disc round the dark face."""
    body = skin(p, parts)
    pale = toon("owl_disc", p.get("disc", hex_lin("#E8D8B8")), rim=p["accent"], glow=0.4)
    wing = toon("owl_wing", p.get("second", p["body"]), rim=p["accent"], glow=0.3)
    beak = toon("beak", p.get("metal", (1.0, 0.7, 0.2, 1)), rim=p["accent"])
    ellipsoid("body", (0, 0, 0.78), (0.52, 0.46, 0.72), body)
    ellipsoid("breast", (0, -0.3, 0.62), (0.34, 0.2, 0.42), pale)
    for k, (bx, bz) in enumerate(((-0.12, 0.72), (0.12, 0.72), (0.0, 0.56), (-0.14, 0.42), (0.14, 0.42))):
        tube("breast_mark", [(bx - 0.05, -0.49, bz), (bx, -0.5, bz - 0.04), (bx + 0.05, -0.49, bz)], [0.018] * 3,
             wing, segs=6, subsurf=0, outline=False)
    for s in (-1, 1):
        # folded wing: a long feathered blade lying along the side, tip down by the tail
        ellipsoid("wing", (s * 0.46, -0.02, 0.7), (0.15, 0.32, 0.5), wing, rot=(8, s * -8, s * 6))
        for k in range(3):
            tube("wing_tip", [(s * 0.5, 0.05 + 0.06 * k, 0.32), (s * 0.48, 0.12 + 0.06 * k, 0.12 - 0.03 * k)],
                 [0.06, 0.0], wing, flat=0.5, subsurf=1)
        tube("leg", [(s * 0.16, -0.12, 0.14), (s * 0.17, -0.16, 0.03)], [0.06, 0.05], beak, subsurf=1)
        for dx in (-0.06, 0.0, 0.06):
            tube("toe", [(s * 0.17, -0.16, 0.03), (s * 0.17 + dx, -0.28, 0.0)], [0.03, 0.0], beak, subsurf=1)
        # short tufts of feathers, not horns
        tube("crest", bezier((s * 0.3, -0.05, 1.32), (s * 0.38, -0.02, 1.45), (s * 0.46, 0.02, 1.52), 4),
             [0.09, 0.07, 0.04, 0.0], wing, flat=0.45)
    tube("tail", [(0, 0.35, 0.35), (0, 0.5, 0.12)], [0.14, 0.0], wing, flat=0.4)
    hz = 1.08
    # facial disc: a pale heart-shaped rim the dark face sits in
    disc = [(math.sin(a) * 0.5 * (1 + 0.12 * math.cos(2 * a)), -0.4, hz + math.cos(a) * 0.43 - 0.05 * math.cos(2 * a))
            for a in (2 * math.pi * k / 28 for k in range(29))]
    tube("owl_disc", disc, [0.1] * 29, pale, segs=10, cap=False, flat=0.55)
    face((0, -0.42, hz), 0.34, p["accent"], parts.get("eyes", "round"))
    tube("beak", [(0, -0.62, hz - 0.08), (0, -0.66, hz - 0.22)], [0.06, 0.0], beak, subsurf=1)
    return {"shoulders": [(-0.42, -0.05, 1.05), (0.42, -0.05, 1.05)], "chest": (0, -0.52, 0.66),
            "head_top": (0, 0, 1.45), "head_r": 0.45, "head_c": (0, 0, hz), "waist": (0, 0, 0.45, 0.5),
            "center": (0, 0, 0.8), "back": (0, 0.45, 0.95), "hand_r": (0.6, -0.25, 0.5), "hand_l": (-0.6, -0.25, 0.5)}


def _bird(p, parts):
    """Round chick / lark / phoenix: egg body, wing stubs, fan tail, crest."""
    body = skin(p, parts)
    acc = toon("accent_part", p.get("second", p["accent"]), rim=p["accent"], glow=0.45)
    beak = toon("beak", p.get("metal", (1.0, 0.7, 0.2, 1)), rim=p["accent"])
    _tail("fan", (0, 0.35, 0.55), body, acc, acc)
    ellipsoid("body", (0, 0, 0.72), (0.55, 0.5, 0.6), body)
    ellipsoid("breast", (0, -0.3, 0.58), (0.36, 0.2, 0.36), acc)
    for s in (-1, 1):
        tube("wing", bezier((s * 0.45, 0.05, 0.95), (s * 0.85, 0.0, 0.75), (s * 0.8, 0.05, 0.35), 6),
             [0.14, 0.18, 0.18, 0.15, 0.1, 0.0], body, flat=0.45)
        for k in range(3):
            tube("wing_tip", [(s * (0.72 + 0.04 * k), 0.02, 0.5 - 0.06 * k), (s * (0.82 + 0.06 * k), 0.0, 0.25 - 0.1 * k)],
                 [0.06, 0.0], acc, flat=0.4)
        tube("leg", [(s * 0.18, -0.05, 0.2), (s * 0.2, -0.1, 0.02)], [0.05, 0.045], beak, subsurf=1)
        for dx in (-0.06, 0.0, 0.06):
            tube("toe", [(s * 0.2, -0.1, 0.02), (s * 0.2 + dx, -0.24, 0.0)], [0.03, 0.0], beak, subsurf=1)
    hz = 1.0
    face((0, -0.42, hz), 0.32, p["accent"], parts.get("eyes", "round"))
    tube("beak", [(0, -0.6, hz - 0.2), (0, -0.78, hz - 0.26)], [0.08, 0.0], beak, flat=0.7, subsurf=1)
    crest = parts.get("crest", "tuft")
    for k, a in enumerate((-30, 0, 30) if crest == "tuft" else (-50, -25, 0, 25, 50)):
        ra = math.radians(a)
        L = 0.45 if crest == "tuft" else 0.6
        tube("crest", bezier((0, 0.0, 1.25), (math.sin(ra) * L * 0.5, 0.05, 1.25 + L * 0.7),
                             (math.sin(ra) * L, 0.15, 1.3 + L * 0.8), 5),
             [0.08, 0.07, 0.05, 0.03, 0.0], acc if k % 2 == 0 else body)
    return {"shoulders": [(-0.42, -0.05, 1.0), (0.42, -0.05, 1.0)], "chest": (0, -0.5, 0.6),
            "head_top": (0, 0, 1.6), "head_r": 0.5, "waist": (0, 0, 0.45, 0.5), "center": (0, 0, 0.8),
            "back": (0, 0.45, 0.9), "hand_r": (0.8, -0.2, 0.5), "hand_l": (-0.8, -0.2, 0.5)}


def _arachnid(p, parts):
    """Spider: face on the front body, abdomen behind and above, eight bent legs."""
    body = skin(p, parts)
    dark = toon("dark", mix(p["body"], (0.0, 0.0, 0.0, 1), 0.55), rim=p["accent"])
    acc = toon("accent_part", p.get("second", p["accent"]), rim=p["accent"], glow=0.5)
    ellipsoid("abdomen", (0, 0.45, 1.0), (0.6, 0.55, 0.55), body, rot=(-25, 0, 0))
    ellipsoid("mark", (0, 0.2, 1.32), (0.22, 0.12, 0.2), acc, rot=(-50, 0, 0), outline=False)
    ellipsoid("cephalo", (0, -0.15, 0.62), (0.45, 0.4, 0.36), body)
    for s in (-1, 1):
        for k in range(4):
            a = math.radians(-50 + k * 32)
            bx, by = s * 0.32 * math.cos(a), -0.15 + 0.3 * math.sin(a)
            kx, ky = s * (0.8 + 0.05 * k) * math.cos(a * 0.7), -0.2 + 0.7 * math.sin(a)
            fx, fy = s * (1.0 + 0.04 * k) * math.cos(a * 0.6), -0.3 + 0.8 * math.sin(a)
            tube("leg", [(bx, by, 0.65), (kx, ky, 1.0 - 0.05 * k), (fx, fy, 0.02)], [0.09, 0.08, 0.035], dark,
                 subsurf=2)
    face((0, -0.48, 0.66), 0.3, p["accent"], parts.get("eyes", "round"))
    for s in (-1, 1):
        tube("fang", bezier((s * 0.12, -0.5, 0.42), (s * 0.15, -0.6, 0.3), (s * 0.08, -0.58, 0.18), 4),
             [0.06, 0.05, 0.03, 0.0], acc)
        ellipsoid("eye_small", (s * 0.17, -0.52, 0.9), (0.045, 0.03, 0.045), glow_mat("eye", p["accent"], 3.0),
                  outline=False)
    return {"shoulders": [(-0.4, -0.1, 0.85), (0.4, -0.1, 0.85)], "chest": (0, -0.55, 0.36),
            "head_top": (0, 0.3, 1.55), "head_r": 0.5, "waist": (0, -0.15, 0.62, 0.45), "center": (0, 0, 0.8),
            "back": (0, 0.5, 1.2), "hand_r": (0.6, -0.4, 0.3), "hand_l": (-0.6, -0.4, 0.3)}


def _insect(p, parts):
    """Moth or ant: fuzzy body, big wings or six legs, antennae."""
    body = skin(p, parts)
    dark = toon("dark", mix(p["body"], (0.0, 0.0, 0.0, 1), 0.55), rim=p["accent"])
    acc = toon("accent_part", p.get("second", p["accent"]), rim=p["accent"], glow=0.5)
    kind = parts.get("insect", "moth")
    hz = 1.15
    if kind == "moth":
        wing = toon("wing", p.get("second", p["accent"]), rim=p["accent"], glow=0.5,
                    pattern=("spots", p["body"], 3.0))
        for s in (-1, 1):
            ellipsoid("wing_up", (s * 0.62, 0.15, 1.15), (0.5, 0.05, 0.4), wing, rot=(0, s * -25, 0))
            ellipsoid("wing_lo", (s * 0.5, 0.18, 0.55), (0.36, 0.05, 0.3), wing, rot=(0, s * 30, 0))
            ellipsoid("wing_eye", (s * 0.68, 0.09, 1.2), (0.13, 0.03, 0.13), glow_mat("wing_eye", p["accent"], 2.0),
                      outline=False)
        ellipsoid("ruff", (0, -0.05, 0.92), (0.42, 0.36, 0.22), acc)
        ellipsoid("body", (0, 0.05, 0.55), (0.3, 0.28, 0.45), body)
        ellipsoid("head", (0, -0.05, hz), (0.4, 0.36, 0.34), body)
        for s in (-1, 1):
            path = bezier((s * 0.12, -0.15, hz + 0.28), (s * 0.3, -0.1, hz + 0.65), (s * 0.55, 0.0, hz + 0.72), 6)
            tube("antenna", path, [0.03, 0.03, 0.03, 0.03, 0.03, 0.03], dark, subsurf=1)
            for k in range(1, 6):
                q = Vector(path[k])
                tube("antenna_comb", [q, q + Vector((s * 0.05, 0, 0.1))], [0.02, 0.0], dark, subsurf=0,
                     outline=False)
    else:  # ant
        ellipsoid("abdomen", (0, 0.5, 0.55), (0.42, 0.5, 0.42), body, rot=(20, 0, 0))
        ellipsoid("thorax", (0, 0.0, 0.62), (0.3, 0.3, 0.28), body)
        ellipsoid("head", (0, -0.25, hz - 0.05), (0.42, 0.36, 0.36), body)
        for s in (-1, 1):
            for k, y in enumerate((-0.12, 0.02, 0.16)):
                tube("leg", [(s * 0.22, y, 0.6), (s * 0.62, y - 0.1 + 0.1 * k, 0.75), (s * 0.7, y - 0.25 + 0.15 * k, 0.02)],
                     [0.07, 0.06, 0.035], dark, subsurf=2)
            path = bezier((s * 0.14, -0.35, hz + 0.25), (s * 0.3, -0.45, hz + 0.6), (s * 0.5, -0.4, hz + 0.65), 6)
            tube("antenna", path, [0.035, 0.03, 0.03, 0.03, 0.035, 0.05], dark, subsurf=1)
            tube("mandible", bezier((s * 0.16, -0.55, hz - 0.32), (s * 0.2, -0.68, hz - 0.38), (s * 0.06, -0.7, hz - 0.42), 4),
                 [0.06, 0.05, 0.035, 0.0], acc)
    face((0, -0.32 if kind == "moth" else -0.52, hz - (0.0 if kind == "moth" else 0.06)), 0.3, p["accent"],
         parts.get("eyes", "round"))
    return {"shoulders": [(-0.32, -0.1, 0.92), (0.32, -0.1, 0.92)], "chest": (0, -0.4, 0.62),
            "head_top": (0, -0.1, hz + 0.36), "head_r": 0.4, "waist": (0, 0.05, 0.45, 0.34), "center": (0, 0, 0.85),
            "back": (0, 0.4, 1.0), "hand_r": (0.5, -0.3, 0.4), "hand_l": (-0.5, -0.3, 0.4)}


def base_mage(p, parts):
    robe = toon("robe", p["body"], rim=p["accent"])
    trim = toon("trim", light_of(p["body"]), rim=p["accent"], glow=0.5)
    # bell robe
    prof = [(0.7, 0.02), (0.66, 0.2), (0.55, 0.5), (0.42, 0.85), (0.36, 1.05), (0.0, 1.12)]
    lathe("robe", prof, robe, depth=0.85, jag=lambda a: 0.05 * math.sin(a * 7))
    lathe("hem", [(0.71, 0.0), (0.72, 0.09), (0.66, 0.18), (0.0, 0.19)], trim, depth=0.86)
    for s in (-1, 1):
        path = bezier((s * 0.34, 0, 0.98), (s * 0.62, -0.12, 0.8), (s * 0.5, -0.32, 0.55), 6)
        tube("sleeve", path, [0.15, 0.17, 0.2, 0.23, 0.25, 0.24], robe, flat=0.9)
        ellipsoid("cuff_dark", (s * 0.5, -0.36, 0.52), (0.17, 0.08, 0.15),
                  toon("cuff", (0.01, 0.01, 0.02, 1), noise=0), outline=False)
    # hood
    hz = 1.42
    lathe("hood", [(0.0, hz - 0.5), (0.4, hz - 0.42), (0.55, hz - 0.15), (0.55, hz + 0.12),
                   (0.42, hz + 0.38), (0.0, hz + 0.5)], robe, depth=0.95)
    face((0, -0.4, hz - 0.03), 0.34, p["accent"], parts.get("eyes", "round"), lip=robe)
    top = (0, 0, hz + 0.45)
    if parts.get("hat") == "witch":
        hat = toon("hat", mix(p["body"], (0.02, 0.0, 0.06, 1), 0.45), rim=p["accent"])
        lathe("brim", [(0.0, -0.02), (0.82, -0.04), (0.86, 0.0), (0.0, 0.05)], hat,
              center=(0, 0, hz + 0.32), rot=(-8, 6, 0))
        path = bezier((0, 0, hz + 0.32), (0.05, 0.05, hz + 1.05), (0.42, 0.15, hz + 1.2), 9)
        tube("hat_cone", path, [0.46, 0.4, 0.33, 0.26, 0.19, 0.13, 0.08, 0.04, 0.0], hat)
        tube("hat_band", [(0, 0, hz + 0.34), (0, 0, hz + 0.44)], [0.47, 0.44], trim, subsurf=1)
        top = (0.02, 0, hz + 0.95)
    if parts.get("staff"):
        wood = toon("staff", hex_lin("#5A3A2A"), rim=p["accent"])
        tube("staff", [(0.62, -0.38, 0.02), (0.6, -0.4, 1.0), (0.58, -0.42, 1.7)], [0.045, 0.05, 0.05], wood)
        ellipsoid("orb", (0.58, -0.44, 1.82), (0.14, 0.14, 0.14), glow_mat("orb", p["accent"], 2.5),
                  width=STYLE["outline_w"] * 0.7)
        for k in range(3):
            a = math.radians(120 * k + 30)
            tube("prong", bezier((0.58, -0.42, 1.66), (0.58 + 0.16 * math.cos(a), -0.42 + 0.1 * math.sin(a), 1.78),
                                 (0.58 + 0.07 * math.cos(a), -0.42 + 0.05 * math.sin(a), 1.97), 5),
                 [0.035, 0.03, 0.025, 0.02, 0.0], wood, flat=0.7, subsurf=1)
        halo("orb_glow", (0.58, -0.6, 1.82), 0.42, p["accent"], strength=2.0)
    if parts.get("aura") == "fog":
        for x, z, r in ((-0.55, 0.1, 0.55), (0.1, 0.02, 0.6), (0.7, 0.12, 0.5)):
            halo("fog", (x, -0.75, z), r, p["fog"], strength=1.3, falloff=1.4, squash=0.38)
    return {
        "shoulders": [(-0.38, -0.04, 1.02), (0.38, -0.04, 1.02)],
        "chest": (0, -0.4, 0.82),
        "head_top": top,
        "head_c": (0, 0, hz - 0.03),
        "head_r": 0.5,
        "waist": (0, 0, 0.62, 0.43),
        "center": (0, 0, 1.1),
    }


def base_undead(p, parts):
    cloak = toon("cloak", p["body"], rim=p["accent"], rim_strength=0.7,
                 hem=(*mix(p["accent"], p["body"], 0.35)[:3], 1.0, 0.55))
    inner = toon("cloak_in", mix(p["body"], (0, 0, 0, 1), 0.7), rim=p["accent"])
    # hovering tattered cloak
    prof = [(0.72, 0.18), (0.62, 0.45), (0.5, 0.75), (0.4, 1.0), (0.34, 1.1), (0.0, 1.16)]
    lathe("cloak", prof, cloak, depth=0.82,
          jag=lambda a: -0.18 * abs(math.sin(a * 4.5)) ** 0.6 - 0.04 * math.sin(a * 11))
    if parts.get("aura") == "wisps":
        ellipsoid("void", (0, 0.0, 0.25), (0.52, 0.4, 0.1), inner, outline=False)
        wisp = glow_mat("wisp", p["accent"], 2.2)
        for x, z, s in ((-0.35, 0.0, 0.07), (0.05, -0.08, 0.09), (0.42, 0.02, 0.06)):
            path = bezier((x, -0.2, z + 0.25), (x - 0.12, -0.3, z + 0.08), (x + 0.05, -0.35, z - 0.12), 6)
            tube("wisp", path, [s, s * 1.1, s, s * 0.7, s * 0.4, 0.0], wisp, outline=False)
            halo("wisp_glow", (x, -0.5, z + 0.02), 0.22, p["accent"], strength=1.4)
    for s in (-1, 1):
        path = bezier((s * 0.32, 0, 1.0), (s * 0.75, -0.15, 0.95), (s * 0.78, -0.35, 0.62), 6)
        tube("sleeve", path, [0.14, 0.16, 0.19, 0.21, 0.22, 0.2], cloak)
        if parts.get("hands") == "claws":
            bone = toon("bone", p["metal"], rim=p["accent"])
            base_c = Vector((s * 0.78, -0.4, 0.55))
            for k, dx in enumerate((-0.07, 0.0, 0.07)):
                tube("claw", bezier(base_c + Vector((dx, 0, 0)), base_c + Vector((dx * 1.6, -0.1, -0.18)),
                                    base_c + Vector((dx * 1.3 + s * 0.02, -0.22, -0.3 - 0.03 * (k == 1))), 6),
                     [0.04, 0.038, 0.032, 0.024, 0.014, 0.0], bone, subsurf=1)
    hz = 1.45
    lathe("hood", [(0.0, hz - 0.5), (0.42, hz - 0.42), (0.56, hz - 0.12), (0.54, hz + 0.15),
                   (0.36, hz + 0.42), (0.0, hz + 0.5)], cloak, depth=0.95)
    tube("hood_tip", bezier((0, 0.12, hz + 0.38), (0.05, 0.3, hz + 0.6), (0.3, 0.45, hz + 0.62), 6),
         [0.2, 0.16, 0.12, 0.08, 0.04, 0.0], cloak)
    face((0, -0.4, hz - 0.03), 0.35, p["accent"], parts.get("eyes", "round"), lip=cloak)
    top = (0, 0, hz + 0.45)
    if parts.get("horns") == "swept":
        bone = toon("bone", p["metal"], rim=p["accent"])
        for s in (-1, 1):
            path = bezier((s * 0.36, -0.05, hz + 0.25), (s * 0.85, 0.05, hz + 0.45), (s * 0.7, 0.1, hz + 0.98), 8)
            tube("horn", path, [0.13, 0.12, 0.1, 0.085, 0.065, 0.045, 0.025, 0.0], bone)
        top = (0, 0, hz + 0.5)
    return {
        "shoulders": [(-0.38, -0.05, 1.05), (0.38, -0.05, 1.05)],
        "chest": (0, -0.38, 0.86),
        "head_top": top,
        "head_c": (0, 0, hz - 0.03),
        "head_r": 0.5,
        "waist": (0, 0, 0.7, 0.42),
        "center": (0, 0, 1.1),
    }


def _hood(hz, mat, tip=None):
    lathe("hood", [(0.0, hz - 0.5), (0.42, hz - 0.42), (0.56, hz - 0.12), (0.54, hz + 0.15),
                   (0.38, hz + 0.4), (0.0, hz + 0.48)], mat, depth=0.95)
    if tip:
        tube("hood_tip", bezier(*tip, 6), [0.2, 0.16, 0.12, 0.08, 0.04, 0.0], mat)


def base_construct(p, parts):
    form = parts.get("form", "golem")
    if form == "golem":
        return _golem(p, parts)
    metal = toon("plate", p["body"], rim=p["accent"], glow=0.35)
    trim = toon("trim_c", p["metal"], rim=(1, 1, 1, 1), glow=0.45)
    if form == "pawn":
        lathe("pawn", [(0.0, 0.0), (0.55, 0.02), (0.55, 0.16), (0.36, 0.26), (0.3, 0.5), (0.36, 0.72), (0.0, 0.76)],
              metal)
        tube("pawn_ring", [(0, 0, 0.7), (0, 0, 0.78)], [0.4, 0.4], trim, subsurf=1)
        hz = 1.12
        ellipsoid("head", (0, 0, hz), (0.42, 0.4, 0.4), metal)
        face((0, -0.3, hz - 0.02), 0.3, p["accent"], parts.get("eyes", "round"))
        tube("key", [(0, 0.38, hz), (0, 0.62, hz)], [0.04, 0.04], trim, subsurf=1)
        for s in (-1, 1):
            ellipsoid("key_bow", (s * 0.12, 0.65, hz), (0.12, 0.03, 0.09), trim)
        return {"shoulders": [(-0.34, -0.02, 0.8), (0.34, -0.02, 0.8)], "chest": (0, -0.36, 0.45),
                "head_top": (0, 0, hz + 0.4), "head_r": 0.42, "head_c": (0, 0, hz), "waist": (0, 0, 0.26, 0.4),
                "center": (0, 0, 0.7), "hand_r": (0.6, -0.3, 0.55), "hand_l": (-0.6, -0.3, 0.55)}
    if form == "orb":
        hz = 0.95
        ellipsoid("shell", (0, 0, hz), (0.6, 0.56, 0.56), metal)
        ellipsoid("lens_ring", (0, -0.42, hz), (0.36, 0.14, 0.36), trim)
        face((0, -0.5, hz), 0.28, p["accent"], parts.get("eyes", "single"))
        for s in (-1, 1):
            tube("fin", bezier((s * 0.5, 0.1, hz), (s * 0.85, 0.15, hz + 0.1), (s * 0.95, 0.25, hz + 0.4), 5),
                 [0.12, 0.1, 0.07, 0.04, 0.0], trim, flat=0.3)
        tube("thruster", [(0, 0, hz - 0.5), (0, 0, hz - 0.7)], [0.18, 0.1], trim)
        halo("thrust_glow", (0, -0.1, hz - 0.8), 0.3, p["accent"], strength=1.6, squash=1.5)
        tube("antenna", [(0.2, 0, hz + 0.5), (0.3, 0, hz + 0.85)], [0.025, 0.02], trim, subsurf=0)
        ellipsoid("antenna_tip", (0.3, 0, hz + 0.88), (0.05, 0.05, 0.05), glow_mat("ant_tip", p["accent"], 2.2),
                  outline=False)
        return {"shoulders": [(-0.5, -0.05, 1.2), (0.5, -0.05, 1.2)], "chest": (0, -0.58, hz - 0.3),
                "head_top": (0, 0, hz + 0.56), "head_r": 0.55, "head_c": (0, 0, hz), "waist": (0, 0, hz, 0.58),
                "center": (0, 0, hz), "hand_r": (0.85, -0.3, 0.7), "hand_l": (-0.85, -0.3, 0.7)}
    if form == "top":
        lathe("top", [(0.0, 0.0), (0.1, 0.12), (0.5, 0.5), (0.68, 0.7), (0.6, 0.82), (0.0, 0.86)], metal,
              jag=None)
        lathe("top_band", [(0.0, 0.62), (0.7, 0.64), (0.7, 0.74), (0.0, 0.76)], trim, segs=48)
        hz = 1.18
        ellipsoid("head", (0, 0, hz), (0.38, 0.36, 0.34), metal)
        face((0, -0.28, hz - 0.02), 0.28, p["accent"], parts.get("eyes", "round"))
        tube("winder", [(0, 0, hz + 0.3), (0, 0, hz + 0.55)], [0.05, 0.05], trim, subsurf=1)
        tube("wing_key", [(-0.2, 0, hz + 0.6), (0.2, 0, hz + 0.6)], [0.07, 0.07], trim, flat=0.4)
        for k in range(3):
            a = math.radians(200 + 30 * k)
            tube("spin_line", [(math.cos(a) * 0.85, -0.3, 0.45 + 0.1 * k), (math.cos(a + 0.6) * 0.85, -0.35, 0.5 + 0.1 * k)],
                 [0.02, 0.0], glow_mat("spin", p["accent"], 1.6), segs=6, subsurf=0, outline=False)
        return {"shoulders": [(-0.5, -0.05, 0.8), (0.5, -0.05, 0.8)], "chest": (0, -0.55, 0.55),
                "head_top": (0, 0, hz + 0.34), "head_r": 0.38, "head_c": (0, 0, hz), "waist": (0, 0, 0.69, 0.7),
                "center": (0, 0, 0.75), "hand_r": (0.7, -0.3, 0.9), "hand_l": (-0.7, -0.3, 0.9)}
    # vault: a walking safe
    box("vault", (0, 0, 0.78), (0.56, 0.45, 0.6), metal, bevel=0.2)
    for s in (-1, 1):
        box("leg", (s * 0.28, 0, 0.1), (0.14, 0.18, 0.12), trim, bevel=0.3)
        box("arm", (s * 0.68, -0.05, 0.75), (0.12, 0.14, 0.22), trim, bevel=0.4)
    lathe("dial", [(0.0, -0.04), (0.16, -0.03), (0.17, 0.03), (0.0, 0.05)], trim, center=(0.3, -0.48, 0.55), rot=(90, 0, 0))
    tube("handle", [(0.3, -0.5, 0.82), (0.3, -0.6, 0.82)], [0.03, 0.03], trim, subsurf=1)
    face((-0.12, -0.45, 1.0), 0.26, p["accent"], parts.get("eyes", "round"))
    return {"shoulders": [(-0.55, -0.05, 1.3), (0.55, -0.05, 1.3)], "chest": (-0.12, -0.5, 0.55),
            "head_top": (0, 0, 1.4), "head_r": 0.5, "head_c": (0, 0, 1.0), "waist": (0, 0, 0.3, 0.75),
            "center": (0, 0, 0.8), "hand_r": (0.7, -0.3, 0.55), "hand_l": (-0.7, -0.3, 0.55)}


def base_ancient(p, parts):
    form = parts.get("form", "slab")
    if form == "slab":
        return _slab(p, parts)
    if form == "robed":
        return base_mage(p, parts)
    # orb: an eclipse, a dark sphere with a burning corona and a ring
    hz = 1.0
    body = toon("orb", p["body"], rim=p["accent"], rim_strength=1.0, glow=0.1, lit=0.15,
                pattern=("stars", p["accent"], 6.0))
    ellipsoid("orb", (0, 0, hz), (0.72, 0.68, 0.72), body)
    halo("corona", (0, 0.6, hz), 1.25, p["accent"], strength=2.2, falloff=1.4)
    tilt, rr = math.radians(16), 1.08
    pts = [(math.cos(a) * rr, -math.sin(a) * rr * math.cos(tilt), hz - math.sin(a) * rr * math.sin(tilt) + math.cos(a) * 0.12)
           for a in (2 * math.pi * k / 48 for k in range(49))]
    tube("ring", pts, [0.045] * 49, _m("ring", p["metal"], p, glow=0.5), segs=8, cap=False, flat=0.5)
    face((0, -0.55, hz + 0.05), 0.4, p["accent"], parts.get("eyes", "round"))
    return {"shoulders": [(-0.62, -0.1, 1.45), (0.62, -0.1, 1.45)], "chest": (0, -0.7, hz - 0.35),
            "head_top": (0, 0, hz + 0.72), "head_r": 0.6, "head_c": (0, 0, hz), "waist": (0, 0, hz, 0.75),
            "center": (0, 0, hz), "hand_r": (0.9, -0.3, 0.7), "hand_l": (-0.9, -0.3, 0.7)}


def base_spirit(p, parts):
    form = parts.get("form", "wisp")
    if form == "wisp":
        return _wisp(p, parts)
    if form == "robed":
        return base_mage(p, parts)
    # book: a floating open tome with a face on the left page
    cover = toon("cover", p["body"], rim=p["accent"])
    paper = toon("paper", hex_lin("#F2E6C8"), rim=p["accent"], glow=0.4)
    for s in (-1, 1):
        box("cover", (s * 0.42, 0.05, 0.95), (0.42, 0.05, 0.55), cover, bevel=0.3, rot=(0, 0, s * 12))
        box("pages", (s * 0.4, -0.02, 0.97), (0.38, 0.05, 0.5), paper, bevel=0.3, rot=(0, 0, s * 12))
    tube("spine", [(0, 0.05, 0.42), (0, 0.05, 1.5)], [0.08, 0.08], cover)
    face((-0.38, -0.12, 1.0), 0.28, p["accent"], parts.get("eyes", "round"))
    rune = glow_mat("rune", p["accent"], 2.0)
    for k in range(4):
        box("line", (0.4, -0.08, 1.25 - 0.15 * k), (0.25 - 0.03 * (k % 2), 0.01, 0.02), rune, bevel=0.0, outline=False,
            rot=(0, 0, 12))
    tube("bookmark", bezier((0, -0.05, 0.5), (0.05, -0.1, 0.2), (-0.05, -0.12, -0.05), 5), [0.04] * 5,
         toon("ribbon", p["accent"], rim=p["accent"]), flat=0.3)
    return {"shoulders": [(-0.7, -0.1, 1.45), (0.7, -0.1, 1.45)], "chest": (0, -0.15, 0.45),
            "head_top": (-0.38, 0, 1.4), "head_r": 0.3, "head_c": (-0.38, 0, 1.0), "waist": (0, 0.05, 0.95, 0.15),
            "center": (0, 0, 0.95), "hand_r": (0.95, -0.3, 0.7), "hand_l": (-0.95, -0.3, 0.7)}


def _wisp(p, parts):
    body = toon("body", p["body"], rim=p["accent"], glow=0.35,
                hem=(*mix(p["accent"], (1, 1, 1, 1), 0.2)[:3], 1.0, 0.75))
    metal = toon("metal_s", p["metal"], rim=p["accent"], glow=0.4)
    # floating teardrop whose top curls like a flame
    lathe("body", [(0.0, 0.25), (0.4, 0.3), (0.56, 0.55), (0.56, 0.88), (0.46, 1.15), (0.27, 1.36), (0.0, 1.46)],
          body, depth=0.9)
    tube("flame_tip", bezier((0, 0, 1.36), (0.02, 0.0, 1.78), (0.38, 0.05, 1.86), 7),
         [0.24, 0.2, 0.15, 0.11, 0.07, 0.035, 0.0], body)
    tube("tail", bezier((0, 0.05, 0.38), (0.05, 0.0, 0.0), (-0.4, -0.05, -0.08), 7),
         [0.32, 0.25, 0.19, 0.13, 0.08, 0.04, 0.0], body)
    for s in (-1, 1):
        tube("arm", bezier((s * 0.5, -0.05, 0.78), (s * 0.7, -0.15, 0.72), (s * 0.74, -0.25, 0.55), 5),
             [0.11, 0.1, 0.085, 0.065, 0.04], body)
    face((0, -0.36, 0.9), 0.34, p["accent"], parts.get("eyes", "round"))
    if parts.get("lantern"):
        tube("lantern_hook", bezier((0.74, -0.26, 0.56), (0.8, -0.3, 0.5), (0.76, -0.3, 0.42), 4),
             [0.02, 0.02, 0.02, 0.02], metal, segs=6, subsurf=0, width=STYLE["outline_w"] * 0.5)
        lantern((0.76, -0.3, 0.22), p, metal)
    return {"shoulders": [(-0.42, -0.05, 1.08), (0.42, -0.05, 1.08)], "chest": (0, -0.5, 0.55),
            "head_top": (0, 0, 1.5), "head_r": 0.45, "waist": (0, 0, 0.45, 0.5), "center": (0, 0, 0.85)}


def base_warrior(p, parts):
    armor = toon("armor", p["body"], rim=p["accent"])
    metal = toon("metal_w", p["metal"], rim=p["accent"], glow=0.4)
    under = toon("under", mix(p["body"], (0, 0, 0, 1), 0.72), rim=p["accent"], gloss=0.0)
    for s in (-1, 1):
        tube("leg", [(s * 0.2, 0, 0.55), (s * 0.22, -0.02, 0.28), (s * 0.23, -0.05, 0.08)], [0.13, 0.12, 0.1], under)
        ellipsoid("boot", (s * 0.23, -0.1, 0.07), (0.14, 0.2, 0.08), metal)
        tube("arm", bezier((s * 0.36, 0, 1.0), (s * 0.56, -0.08, 0.82), (s * 0.48, -0.26, 0.62), 5),
             [0.11, 0.105, 0.1, 0.095, 0.09], under)
        ellipsoid("hand", (s * 0.47, -0.3, 0.6), (0.1, 0.1, 0.1), metal)
    lathe("skirt", [(0.0, 0.3), (0.44, 0.32), (0.46, 0.38), (0.36, 0.72), (0.0, 0.74)], armor, depth=0.85,
          jag=lambda a: 0.05 * (1 if math.sin(a * 6) > 0 else 0))
    lathe("torso", [(0.0, 0.6), (0.34, 0.62), (0.41, 0.86), (0.36, 1.06), (0.0, 1.1)], armor, depth=0.8)
    hz = 1.42
    lathe("helm", [(0.0, hz - 0.38), (0.43, hz - 0.32), (0.51, hz - 0.05), (0.46, hz + 0.2), (0.28, hz + 0.36),
                   (0.0, hz + 0.4)], armor, depth=0.95)
    lathe("neckguard", [(0.0, hz - 0.12), (0.47, hz - 0.14), (0.64, hz - 0.42), (0.6, hz - 0.46), (0.0, hz - 0.3)],
          metal, center=(0, 0.06, 0), depth=0.9)
    face((0, -0.4, hz - 0.04), 0.32, p["accent"], parts.get("eyes", "round"), lip=metal)
    if parts.get("helm") == "kabuto":
        for s in (-1, 1):
            tube("horn", bezier((s * 0.08, -0.44, hz + 0.2), (s * 0.5, -0.5, hz + 0.3), (s * 0.55, -0.42, hz + 0.78), 7),
                 [0.06, 0.07, 0.07, 0.06, 0.045, 0.03, 0.0], metal, flat=0.35)
    if parts.get("weapon") == "katana":
        blade = toon("blade", hex_lin("#D9E2F0"), rim=p["accent"], glow=0.5)
        tube("grip", [(0.47, -0.32, 0.5), (0.5, -0.36, 0.78)], [0.04, 0.04], under, subsurf=1)
        ellipsoid("guard", (0.5, -0.36, 0.8), (0.09, 0.09, 0.025), metal, subsurf=1)
        tube("blade", bezier((0.5, -0.36, 0.82), (0.58, -0.38, 1.4), (0.78, -0.4, 1.9), 8),
             [0.045, 0.045, 0.044, 0.042, 0.04, 0.035, 0.025, 0.0], blade, flat=0.25)
    return {"shoulders": [(-0.38, -0.02, 1.05), (0.38, -0.02, 1.05)], "chest": (0, -0.34, 0.86),
            "head_top": (0, 0, hz + 0.4), "head_r": 0.5, "waist": (0, 0, 0.64, 0.4), "center": (0, 0, 0.95)}


def _golem(p, parts):
    crystal = parts.get("skin") == "crystal"
    stone = toon("stone", p["body"], rim=p["accent"], lit=0.2,
                 veins=(*p["accent"], 2.5, 0.05) if crystal else None)
    joint = toon("joint", mix(p["body"], (0, 0, 0, 1), 0.6), rim=p["accent"], gloss=0.0)
    box("torso", (0, 0.05, 0.86), (0.52, 0.38, 0.42), stone, bevel=0.35)
    box("pelvis", (0, 0.05, 0.42), (0.34, 0.28, 0.14), stone, bevel=0.3)
    for s in (-1, 1):
        box("leg", (s * 0.22, 0.05, 0.17), (0.15, 0.17, 0.17), stone, bevel=0.3)
        ellipsoid("joint", (s * 0.56, 0.05, 1.0), (0.15, 0.15, 0.15), joint)
        box("arm", (s * 0.7, 0.0, 0.8), (0.15, 0.16, 0.22), stone, bevel=0.35, rot=(0, s * -8, 0))
        box("fist", (s * 0.76, -0.05, 0.42), (0.2, 0.2, 0.18), stone, bevel=0.35)
    box("head", (0, -0.08, 1.4), (0.3, 0.26, 0.22), stone, bevel=0.35)
    face((0, -0.32, 1.38), 0.24, p["accent"], parts.get("eyes", "round"))
    if crystal:
        for (x, y, z, sz, rx, ry) in ((-0.36, 0.25, 1.32, 0.16, 15, -25), (0.0, 0.3, 1.38, 0.2, 18, 0),
                                      (0.36, 0.25, 1.32, 0.16, 15, 25), (-0.66, 0.1, 1.1, 0.11, 0, -40),
                                      (0.66, 0.1, 1.1, 0.11, 0, 40)):
            gem("shard", (x, y, z), sz, p["accent"], rot=(rx, ry, 0), stretch=2.3)
    return {"shoulders": [(-0.6, 0.0, 1.12), (0.6, 0.0, 1.12)], "chest": (0, -0.34, 0.86),
            "head_top": (0, -0.08, 1.62), "head_r": 0.3, "waist": (0, 0.05, 0.5, 0.42), "center": (0, 0, 0.9)}


def base_elemental(p, parts):
    body = toon("body", p["body"], rim=p["accent"], glow=0.35,
                hem=(*mix(p["accent"], p["body"], 0.3)[:3], 1.0, 0.75))
    # vortex lower body twisting into a point
    lathe("vortex", [(0.0, 0.0), (0.12, 0.1), (0.3, 0.35), (0.47, 0.65), (0.54, 0.9), (0.0, 0.96)], body, depth=0.9)
    for k in range(2):
        pts = [(math.sin(t * 5.5 + k * math.pi) * (0.14 + 0.42 * t), -math.cos(t * 5.5 + k * math.pi) * (0.14 + 0.42 * t) * 0.9 - 0.02,
                0.1 + 0.8 * t) for t in (i / 13 for i in range(14))]
        tube("swirl", pts, [0.03 + 0.025 * (i / 13) for i in range(14)], toon("swirl", mix(p["body"], p["accent"], 0.45),
             rim=p["accent"], glow=0.5), segs=8, subsurf=1)
    hz = 1.3
    ellipsoid("head", (0, 0, hz), (0.48, 0.44, 0.44), body)
    face((0, -0.34, hz - 0.02), 0.33, p["accent"], parts.get("eyes", "round"))
    if parts.get("element") == "storm":
        cloud = toon("cloud", p["cloud"], rim=mix(p["cloud"], (1, 1, 1, 1), 0.3), rim_strength=0.35, glow=0.1, lit=0.12, gloss=0.3)
        for x, y, z, r in ((-0.32, 0.08, hz + 0.32, 0.22), (0.3, 0.08, hz + 0.34, 0.24), (0.0, 0.1, hz + 0.44, 0.27),
                           (-0.55, 0.12, hz + 0.12, 0.17), (0.56, 0.12, hz + 0.14, 0.18)):
            ellipsoid("cloud", (x, y, z), (r * 1.2, r, r), cloud)
        bolt = glow_mat("bolt", p["accent"], 1.5)
        for s, seed in ((-1, 0), (1, 1)):
            tube("bolt", zigzag((s * 0.62, -0.25, 1.45), (s * 0.78, -0.3, 0.45), 6, 0.1, seed),
                 [0.05, 0.045, 0.04, 0.035, 0.025, 0.0], bolt, segs=6, subsurf=0, flat=0.5,
                 width=STYLE["outline_w"] * 0.6)
            halo("bolt_glow", (s * 0.7, -0.5, 0.95), 0.32, p["accent"], strength=0.5, squash=1.8, falloff=3.0)
    el = parts.get("element")
    if el == "fire":
        for k, (dx, h) in enumerate(((-0.3, 0.45), (-0.12, 0.7), (0.1, 0.8), (0.3, 0.55), (0.0, 0.5))):
            fm = toon("flame", p["accent"] if k % 2 else p.get("second", p["accent"]), rim=(1, 0.9, 0.5, 1), glow=0.7,
                      hem=(1.0, 0.95, 0.6, 1.0, hz + 0.6))
            tube("flame", bezier((dx, 0.05, hz + 0.2), (dx * 1.3, 0.05, hz + 0.2 + h * 0.6), (dx * 0.6 + 0.1, 0.1, hz + 0.25 + h), 6),
                 [0.17, 0.15, 0.12, 0.08, 0.04, 0.0], fm)
        halo("fire_glow", (0, -0.3, hz + 0.5), 0.8, p["accent"], strength=0.8)
    elif el == "water":
        wm = toon("water", p.get("second", p["accent"]), rim=(1, 1, 1, 1), glow=0.6)
        tube("wave", bezier((-0.4, 0.05, hz + 0.25), (0.0, 0.1, hz + 0.95), (0.45, 0.1, hz + 0.5), 8),
             [0.16, 0.2, 0.2, 0.18, 0.14, 0.1, 0.06, 0.0], wm)
        ellipsoid("drop_crest", (-0.25, 0.0, hz + 0.45), (0.13, 0.12, 0.16), wm)
    elif el == "star":
        sm = glow_mat("star_pt", mix(p["accent"], (1, 1, 1, 1), 0.3), 2.0)
        for k in range(5):
            a = math.radians(-72 + 36 * k)
            tube("star_pt", [(math.sin(a) * 0.4, 0.1, hz + math.cos(a) * 0.4), (math.sin(a) * 0.82, 0.12, hz + math.cos(a) * 0.82)],
                 [0.11, 0.0], sm, flat=0.4, width=STYLE["outline_w"] * 0.7)
        halo("star_glow", (0, 0.3, hz + 0.2), 1.0, p["accent"], strength=1.0)
    elif el == "wind":
        wm = toon("wind", p.get("second", mix(p["body"], (1, 1, 1, 1), 0.5)), rim=p["accent"], glow=0.5)
        for k in range(3):
            pts = [(math.sin(t * 4 + k * 2) * (0.25 + 0.35 * t), 0.15, hz + 0.15 + 0.7 * t) for t in (i / 9 for i in range(10))]
            tube("gust", pts, [0.06 - 0.005 * i for i in range(10)], wm, segs=8)
    elif el == "door":
        # a stone doorway behind it: posts, lintel arch, keystone, and a glowing portal filling it
        dm = _m("door", p["metal"], p, glow=0.4)
        w, top = 0.82, 1.35
        for sx in (-1, 1):
            box("door_post", (sx * w, 0.45, top / 2), (0.13, 0.13, top / 2 + 0.02), dm, bevel=0.3)
            box("door_base", (sx * w, 0.45, 0.06), (0.17, 0.16, 0.07), dm, bevel=0.3)
        arc = [(math.sin(a) * w, 0.45, top + math.cos(a) * w * 0.7) for a in (math.radians(-90 + 180 * k / 16) for k in range(17))]
        tube("door_arch", arc, [0.13] * 17, dm, segs=10, flat=0.8)
        box("door_key", (0, 0.4, top + w * 0.7 + 0.02), (0.1, 0.12, 0.13), _m("gold_p", _GOLD, p, glow=0.5), bevel=0.3)
        bm = bmesh.new()
        pts = [(-w + 0.1, 0.0), (w - 0.1, 0.0)] + [(math.sin(a) * (w - 0.1), top + math.cos(a) * (w - 0.1) * 0.7)
                                                  for a in (math.radians(90 - 180 * k / 12) for k in range(13))]
        bm.faces.new([bm.verts.new((px, 0.5, pz)) for px, pz in pts])
        finish(bm, "door_portal", flat_mat("portal", mix(p["accent"], p["body"], 0.55), 1.4), outline=False, subsurf=0)
        halo("door_glow", (0, 0.42, top * 0.75), 0.75, p["accent"], strength=1.2, squash=1.4)
    return {"shoulders": [(-0.46, -0.04, 1.0), (0.46, -0.04, 1.0)], "chest": (0, -0.48, 0.7),
            "head_top": (0, 0.05, hz + 0.68), "head_r": 0.48, "waist": (0, 0, 0.55, 0.44), "center": (0, 0, 0.95)}


def _slab(p, parts):
    stone = toon("stone", p["body"], rim=p["accent"], lit=0.18, veins=(*p["accent"], 2.2, 0.0))
    box("slab", (0, 0, 1.0), (0.42, 0.3, 0.92), stone, bevel=0.25)
    box("cap", (0, 0, 1.98), (0.5, 0.36, 0.1), stone, bevel=0.4)
    box("plinth", (0, 0, 0.1), (0.55, 0.4, 0.1), stone, bevel=0.4)
    face((0, -0.3, 1.4), 0.3, p["accent"], parts.get("eyes", "round"))
    rune = glow_mat("rune", p["accent"], 2.2)
    for z, w in ((0.98, 0.2), (0.78, 0.12), (0.6, 0.2)):
        box("rune", (0, -0.31, z), (w, 0.015, 0.025), rune, bevel=0.0, outline=False)
    for x, z, sz, r in ((-0.78, 0.55, 0.12, 20), (0.8, 0.95, 0.14, -15), (-0.75, 1.45, 0.1, 35), (0.72, 1.7, 0.09, -30)):
        box("fragment", (x, 0.0, z), (sz, sz * 0.8, sz * 1.2), stone, bevel=0.3, rot=(10, r, r))
    return {"shoulders": [(-0.42, -0.05, 1.82), (0.42, -0.05, 1.82)], "chest": (0, -0.34, 0.4),
            "head_top": (0, 0, 2.08), "head_r": 0.42, "waist": (0, 0, 0.38, 0.56), "center": (0, 0, 1.05)}


def base_artisan(p, parts):
    cloth = toon("cloth", p["body"], rim=p["accent"])
    apron = toon("apron", p["apron"], rim=p["accent"])
    metal = toon("tool", p["metal"], rim=(1, 1, 1, 1), glow=0.4)
    dark = toon("boots", mix(p["apron"], (0, 0, 0, 1), 0.6), rim=p["accent"], gloss=0.0)
    ellipsoid("body", (0, 0.05, 0.64), (0.52, 0.45, 0.52), cloth)
    ellipsoid("apron", (0, -0.28, 0.55), (0.38, 0.15, 0.42), apron)
    for s in (-1, 1):
        tube("leg", [(s * 0.22, 0, 0.3), (s * 0.24, -0.04, 0.06)], [0.14, 0.12], cloth)
        ellipsoid("boot", (s * 0.24, -0.1, 0.06), (0.15, 0.2, 0.08), dark)
        tube("arm", bezier((s * 0.44, 0, 0.92), (s * 0.66, -0.12, 0.7), (s * 0.56, -0.3, 0.52), 5),
             [0.14, 0.15, 0.15, 0.14, 0.13], cloth)
        ellipsoid("fist", (s * 0.55, -0.34, 0.5), (0.12, 0.12, 0.12), dark)
    hz = 1.34
    _hood(hz, cloth)
    face((0, -0.4, hz - 0.03), 0.33, p["accent"], parts.get("eyes", "round"), lip=cloth)
    for s in (-1, 1):
        ellipsoid("goggle", (s * 0.15, -0.47, hz + 0.24), (0.09, 0.05, 0.07), metal, subsurf=1)
        ellipsoid("lens", (s * 0.15, -0.51, hz + 0.24), (0.06, 0.025, 0.045), glow_mat("lens", p["accent"], 1.6),
                  outline=False)
    if parts.get("tool") == "hammer":
        hot = toon("hammer", p["metal"], rim=p["accent"], veins=(*p["accent"], 7.0, 0.1))
        tube("handle", [(0.56, -0.36, 0.42), (0.62, -0.38, 0.9), (0.68, -0.4, 1.28)], [0.04, 0.04, 0.04],
             toon("wood", hex_lin("#5A3A2A"), rim=p["accent"]))
        box("hammer_head", (0.69, -0.4, 1.34), (0.24, 0.13, 0.13), hot, bevel=0.3, rot=(0, -12, 0))
    return {"shoulders": [(-0.42, 0.0, 1.0), (0.42, 0.0, 1.0)], "chest": (0, -0.44, 0.72),
            "head_top": (0, 0, hz + 0.45), "head_r": 0.5, "waist": (0, 0.05, 0.42, 0.5), "center": (0, 0, 0.9)}


def base_assassin(p, parts):
    cloak = toon("cloak", p["body"], rim=p["accent"])
    wrap = toon("wrap", p["scarf"], rim=p["accent"], glow=0.4)
    metal = toon("blade", p["metal"], rim=p["accent"], glow=0.5)
    dark = toon("under", mix(p["body"], (0, 0, 0, 1), 0.7), rim=p["accent"], gloss=0.0)
    for s in (-1, 1):
        tube("leg", bezier((s * 0.18, 0, 0.4), (s * 0.3, -0.12, 0.22), (s * 0.3, -0.25, 0.03), 5),
             [0.12, 0.11, 0.09, 0.07, 0.05], dark)
    lathe("cloak", [(0.56, 0.16), (0.5, 0.42), (0.38, 0.8), (0.3, 0.98), (0.0, 1.02)], cloak, depth=0.8,
          jag=lambda a: -0.14 * abs(math.sin(a * 3)))
    for s in (-1, 1):
        tube("arm", bezier((s * 0.3, 0, 0.95), (s * 0.6, -0.15, 0.82), (s * 0.56, -0.3, 0.62), 5),
             [0.1, 0.1, 0.095, 0.09, 0.085], cloak)
        ellipsoid("hand", (s * 0.56, -0.33, 0.6), (0.08, 0.08, 0.08), dark)
        if parts.get("weapon") == "daggers":
            tube("dagger", bezier((s * 0.57, -0.36, 0.56), (s * 0.66, -0.4, 0.4), (s * 0.78, -0.42, 0.26), 6),
                 [0.045, 0.05, 0.045, 0.035, 0.02, 0.0], metal, flat=0.3)
    hz = 1.3
    _hood(hz, cloak, tip=((0, 0.1, hz + 0.36), (0.0, 0.2, hz + 0.75), (-0.25, 0.4, hz + 0.8)))
    face((0, -0.4, hz - 0.04), 0.33, p["accent"], parts.get("eyes", "slit"), lip=cloak)
    lathe("collar", [(0.0, hz - 0.62), (0.4, hz - 0.6), (0.48, hz - 0.45), (0.44, hz - 0.36), (0.0, hz - 0.4)],
          wrap, depth=0.95)
    if parts.get("scarf"):
        tube("scarf", bezier((0.25, -0.2, 1.05), (0.8, 0.0, 1.3), (1.0, 0.3, 0.95), 8),
             [0.12, 0.12, 0.11, 0.1, 0.09, 0.08, 0.06, 0.03], wrap, flat=0.35)
    return {"shoulders": [(-0.32, -0.02, 0.98), (0.32, -0.02, 0.98)], "chest": (0, -0.42, 0.74),
            "head_top": (0, -0.1, hz + 0.6), "head_r": 0.5, "waist": (0, 0, 0.55, 0.46), "center": (0, 0, 0.85)}


def base_tank(p, parts):
    armor = toon("armor", p["body"], rim=p["accent"])
    metal = toon("metal_t", p["metal"], rim=(1, 1, 1, 1), glow=0.45)
    lathe("body", [(0.0, 0.15), (0.55, 0.2), (0.7, 0.55), (0.64, 0.95), (0.46, 1.12), (0.0, 1.15)], armor, depth=0.85)
    for s in (-1, 1):
        ellipsoid("foot", (s * 0.34, -0.05, 0.12), (0.22, 0.26, 0.15), metal)
    hz = 1.3
    lathe("helm", [(0.0, hz - 0.3), (0.36, hz - 0.26), (0.42, hz - 0.02), (0.36, hz + 0.2), (0.0, hz + 0.3)],
          metal, depth=0.95)
    face((0, -0.33, hz - 0.02), 0.27, p["accent"], parts.get("eyes", "slit"), lip=metal)
    tube("helm_crest", bezier((0, -0.25, hz + 0.24), (0, 0.05, hz + 0.5), (0, 0.4, hz + 0.3), 6),
         [0.05, 0.08, 0.09, 0.08, 0.06, 0.03], armor, flat=0.4)
    for s_ in (-1, 1):
        tube("arm", bezier((s_ * 0.6, -0.05, 0.9), (s_ * 0.82, -0.15, 0.7), (s_ * 0.72, -0.35, 0.5), 5),
             [0.17, 0.17, 0.16, 0.15, 0.15], armor)
        ellipsoid("fist", (s_ * 0.72, -0.4, 0.48), (0.15, 0.15, 0.15), metal)
    if parts.get("shield") == "tower":
        # held low at the right side so the face stays clear
        box("shield", (0.82, -0.5, 0.5), (0.26, 0.05, 0.36), metal, bevel=0.6, rot=(0, 0, -28))
        box("shield_face", (0.845, -0.545, 0.5), (0.19, 0.02, 0.28), armor, bevel=0.6, rot=(0, 0, -28))
        gem("shield_gem", (0.86, -0.58, 0.52), 0.07, p["accent"], rot=(0, 0, -28))
    return {"shoulders": [(-0.56, 0.0, 1.05), (0.56, 0.0, 1.05)], "chest": (0, -0.58, 0.72),
            "head_top": (0, 0, hz + 0.35), "head_r": 0.42, "waist": (0, 0, 0.42, 0.68), "center": (0, 0, 0.8)}


def base_explorer(p, parts):
    poncho = toon("poncho", p["body"], rim=p["accent"])
    hat = toon("hat", p["hat"], rim=p["accent"])
    metal = toon("metal_e", p["metal"], rim=p["accent"], glow=0.4)
    dark = toon("boots", mix(p["hat"], (0, 0, 0, 1), 0.6), rim=p["accent"], gloss=0.0)
    for s in (-1, 1):
        tube("leg", [(s * 0.16, 0, 0.45), (s * 0.18, -0.04, 0.06)], [0.1, 0.09], dark)
        ellipsoid("boot", (s * 0.19, -0.1, 0.06), (0.12, 0.17, 0.07), dark)
    box("pack", (0, 0.42, 0.82), (0.34, 0.2, 0.34), hat, bevel=0.4)
    tube("bedroll", [(-0.38, 0.45, 1.2), (0.38, 0.45, 1.2)], [0.11, 0.11], poncho)
    lathe("poncho", [(0.5, 0.36), (0.53, 0.44), (0.42, 0.76), (0.3, 0.96), (0.0, 1.0)], poncho, depth=0.85,
          jag=lambda a: 0.035 * math.sin(a * 14))
    hz = 1.28
    _hood(hz, poncho)
    face((0, -0.4, hz - 0.03), 0.33, p["accent"], parts.get("eyes", "round"), lip=poncho)
    if parts.get("hat_base", True):
        lathe("brim", [(0.0, -0.02), (0.78, -0.05), (0.82, 0.0), (0.0, 0.04)], hat, center=(0, 0, hz + 0.3),
              rot=(-10, 0, 0))
        lathe("crown", [(0.0, hz + 0.3), (0.36, hz + 0.31), (0.3, hz + 0.56), (0.0, hz + 0.6)], hat)
        tube("hat_band", [(0, 0, hz + 0.33), (0, 0, hz + 0.41)], [0.37, 0.35], metal, subsurf=1)
    if parts.get("staff") == "lantern":
        wood = toon("staff", hex_lin("#6A4A30"), rim=p["accent"])
        tube("staff", bezier((-0.6, -0.3, 0.02), (-0.62, -0.32, 0.9), (-0.55, -0.34, 1.62), 5),
             [0.04, 0.045, 0.045, 0.045, 0.04], wood)
        tube("staff_hook", bezier((-0.55, -0.34, 1.6), (-0.72, -0.34, 1.75), (-0.82, -0.34, 1.58), 5),
             [0.035, 0.03, 0.03, 0.025, 0.02], wood, subsurf=1)
        lantern((-0.82, -0.34, 1.36), p, metal)
    return {"shoulders": [(-0.36, 0.0, 0.95), (0.36, 0.0, 0.95)], "chest": (0, -0.42, 0.78),
            "head_top": (0, 0, hz + 0.6), "head_r": 0.5, "waist": (0, 0, 0.58, 0.44), "center": (0, 0, 0.9)}


BASES = {"beast": base_beast, "mage": base_mage, "undead": base_undead, "spirit": base_spirit,
         "warrior": base_warrior, "construct": base_construct, "elemental": base_elemental,
         "ancient": base_ancient, "artisan": base_artisan, "assassin": base_assassin, "tank": base_tank,
         "explorer": base_explorer}


# ---------------------------------------------------------------- rank parts


def rank_parts(anchors, rank, p):
    """Escalation shared by every class: trim -> pauldrons -> gems -> aura -> crown."""
    metal = toon("metal", p["metal"], rim=(1, 1, 1, 1), rim_strength=0.8, glow=0.45)
    gem_col = p["accent"]
    if rank["armor"] >= 1:
        # collar / harness band at the waist anchor
        x, y, z, r = anchors["waist"]
        tube("belt", [(x, y, z - 0.04), (x, y, z + 0.04)], [r + 0.04, r + 0.03], metal, subsurf=1)
    if rank["armor"] >= 2:
        for s, (sx, sy, sz) in zip((-1, 1), anchors["shoulders"]):
            ellipsoid("pauldron", (sx * 1.08, sy - 0.02, sz + 0.02), (0.24, 0.24, 0.15), metal,
                      rot=(0, s * -22, 0))
            if rank["armor"] >= 3:
                path = bezier((sx * 1.15, sy, sz + 0.1), (sx * 1.35, sy, sz + 0.25), (sx * 1.45, sy + 0.05, sz + 0.42), 5)
                tube("spike", path, [0.07, 0.06, 0.045, 0.025, 0.0], metal, subsurf=1)
    if rank["gems"] >= 1:
        c = anchors["chest"]
        ellipsoid("gem_mount", (c[0], c[1] + 0.04, c[2]), (0.15, 0.06, 0.15), metal, rot=(0, 45, 0), subsurf=1)
        gem("gem_chest", (c[0], c[1] - 0.05, c[2]), 0.11, gem_col)
        halo("gem_glow", (c[0], c[1] - 0.25, c[2]), 0.35, gem_col, strength=1.5)
    if rank["gems"] >= 3:
        for sx, sy, sz in anchors["shoulders"]:
            gem("gem_shoulder", (sx * 1.08, sy - 0.25, sz + 0.06), 0.065, gem_col)
    if rank["gems"] >= 5 and not STYLE.get("icon"):
        cx, cy, cz = anchors["center"]
        for k in range(4):
            a = math.radians(45 + 90 * k)
            gem("gem_orbit", (cx + 1.05 * math.cos(a), cy - 0.3, cz + 0.85 * math.sin(a)), 0.07, gem_col)
    if rank["crown"]:
        # gold circlet floating above the head: five rounded points with gem tips
        gold = toon("gold", hex_lin("#FFC83D"), rim=(1, 1, 1, 1), rim_strength=0.8, glow=0.5, sat=1.3)
        x, y, z = anchors["head_top"]
        z += 0.16
        cr = 0.3
        ring = [(x + math.sin(a) * cr, y - math.cos(a) * cr * 0.55, z) for a in (2 * math.pi * k / 24 for k in range(25))]
        tube("crown_band", ring, [0.05] * 25, gold, segs=10, cap=False)
        for k in range(5):
            a = math.radians(-60 + k * 30)
            bx, by = x + math.sin(a) * cr, y - math.cos(a) * cr * 0.55
            h = 0.26 if k == 2 else 0.18
            tube("crown_point", [(bx, by, z), (bx, by - 0.01, z + h)], [0.06, 0.012], gold, subsurf=1)
            ellipsoid("crown_pearl", (bx, by - 0.01, z + h + 0.03), (0.035, 0.035, 0.035),
                      glow_mat("pearl", gem_col, 2.0), outline=False)
        gem("crown_gem", (x, y - cr * 0.55 - 0.04, z + 0.07), 0.06, gem_col)
        halo("crown_glow", (x, y - 0.4, z + 0.1), 0.5, hex_lin("#FFC83D"), strength=1.0)
    if STYLE.get("icon"):
        return  # the small icon keeps the figure only: no sparkles, no aura
    if STYLE.get("boss"):
        embers(anchors, 2 + rank["gems"] // 2)
    else:
        sparkles(anchors, gem_col, 3 + rank["gems"])
    if rank["aura"] > 0 and not STYLE.get("boss"):  # a boss's smoke is its aura
        cx, cy, cz = anchors["center"]
        halo("aura", (cx, cy + 1.2, cz), 1.05 + 0.3 * rank["aura"], gem_col,
             strength=0.6 + 1.4 * rank["aura"], falloff=2.0)



# ---------------------------------------------------------------- accessories
#
# Generic parts that go on any base through its anchors, so Echoes of the
# same class differ: held props, hats, horns, wings, back pieces, orbiting
# bits and a beard. parts keys: hold / hold_l, hat, horns, wings, back,
# orbit, beard.

HANDS = {  # where each base's hands are, when the base does not say
    "mage": ((0.5, -0.42, 0.52), (-0.5, -0.42, 0.52)),
    "undead": ((0.78, -0.45, 0.6), (-0.78, -0.45, 0.6)),
    "spirit": ((0.74, -0.3, 0.55), (-0.74, -0.3, 0.55)),
    "warrior": ((0.47, -0.34, 0.6), (-0.47, -0.34, 0.6)),
    "construct": ((0.76, -0.3, 0.42), (-0.76, -0.3, 0.42)),
    "elemental": ((0.78, -0.3, 0.85), (-0.78, -0.3, 0.85)),
    "ancient": ((0.78, -0.25, 1.0), (-0.78, -0.25, 1.0)),
    "artisan": ((0.55, -0.38, 0.5), (-0.55, -0.38, 0.5)),
    "assassin": ((0.56, -0.36, 0.6), (-0.56, -0.36, 0.6)),
    "tank": ((0.72, -0.45, 0.48), (-0.72, -0.45, 0.48)),
    "explorer": ((0.48, -0.38, 0.62), (-0.48, -0.38, 0.62)),
}

_GOLD = "#FFC83D"
_WOOD = "#6A4A30"
_STEEL = "#D3DAE6"


def _m(name, hexcol, p, **kw):
    return toon(name, hex_lin(hexcol) if isinstance(hexcol, str) else hexcol, rim=p["accent"], **kw)


def prop(kind, hand, p, side=1):
    """A held prop, standing roughly upright at the hand."""
    x, y, z = hand
    steel = _m("steel", _STEEL, p, glow=0.5)
    wood = _m("wood", _WOOD, p)
    gold = _m("gold_p", _GOLD, p, glow=0.5)
    metal = toon("metal_p", p["metal"], rim=p["accent"], glow=0.45)
    acc = glow_mat("prop_glow", p["accent"], 2.2)
    up = lambda dz, dx=0.0: (x + dx * side, y, z + dz)
    if kind in ("staff_orb", "staff_crystal", "staff_crook", "staff_moon"):
        tube("staff", [up(-0.5), up(0.3), up(1.05)], [0.045, 0.05, 0.05], wood)
        if kind == "staff_orb":
            ellipsoid("orb", up(1.17), (0.13, 0.13, 0.13), acc, width=STYLE["outline_w"] * 0.7)
            halo("orb_glow", (x, y - 0.2, z + 1.17), 0.4, p["accent"], strength=1.8)
        elif kind == "staff_crystal":
            gem("staff_gem", up(1.2), 0.11, p["accent"], stretch=2.0)
            halo("orb_glow", (x, y - 0.2, z + 1.2), 0.38, p["accent"], strength=1.5)
        elif kind == "staff_crook":
            tube("crook", bezier(up(1.05), up(1.35, 0.05), up(1.2, -0.22), 6), [0.05] * 6, wood)
        else:
            arc = [(x + side * math.cos(a) * 0.18, y, z + 1.22 + math.sin(a) * 0.18)
                   for a in (math.radians(60 + 240 * k / 10) for k in range(11))]
            tube("moon", arc, [0.02, 0.04, 0.055, 0.065, 0.07, 0.07, 0.07, 0.065, 0.055, 0.04, 0.02], gold)
    elif kind in ("sword", "greatsword"):
        L = 1.0 if kind == "sword" else 1.4
        tube("grip", [up(-0.12), up(0.12)], [0.04, 0.04], wood, subsurf=1)
        tube("guard", [up(0.13, -0.18), up(0.13, 0.18)], [0.04, 0.04], gold, subsurf=1)
        tube("blade", [up(0.15), up(0.15 + L * 0.85), up(0.15 + L)], [0.07, 0.06, 0.0], steel, flat=0.25)
    elif kind == "katana":
        tube("grip", [up(-0.15), up(0.15)], [0.035, 0.035], wood, subsurf=1)
        ellipsoid("tsuba", up(0.16), (0.08, 0.08, 0.02), gold, subsurf=1)
        tube("blade", bezier(up(0.18), up(0.75, 0.04), up(1.25, 0.18), 7), [0.04] * 6 + [0.0], steel, flat=0.25)
    elif kind in ("axe", "hammer", "mace", "gavel"):
        L = {"axe": 1.0, "hammer": 0.95, "mace": 0.85, "gavel": 0.5}[kind]
        tube("handle", [up(-0.25), up(L)], [0.045, 0.045], wood)
        if kind == "axe":
            # a flat bearded blade: narrow at the haft, flaring to a curved steel edge
            k = 1.35
            outline = [(0.0, 0.08), (0.16, 0.06), (0.3, 0.2)]
            outline += [(0.3 + 0.13 * math.sin(math.pi * t / 6), 0.2 - 0.6 * t / 6) for t in range(1, 6)]
            outline += [(0.3, -0.4), (0.16, -0.2), (0.0, -0.18)]
            outline = [(dx * k, dz * k) for dx, dz in outline]
            bm = bmesh.new()
            vs = [bm.verts.new((x + dx * side, y - 0.1, z + L - 0.12 + dz)) for dx, dz in outline]
            f = bm.faces.new(vs if side > 0 else list(reversed(vs)))
            ext = bmesh.ops.extrude_face_region(bm, geom=[f])
            bmesh.ops.translate(bm, vec=(0, 0.07, 0), verts=[g for g in ext["geom"] if isinstance(g, bmesh.types.BMVert)])
            bmesh.ops.translate(bm, vec=(0, -0.035, 0), verts=bm.verts[:])
            bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
            finish(bm, "axe_head", toon("axe_iron", mix(p["metal"], (0.1, 0.1, 0.12, 1), 0.5), rim=p["accent"], glow=0.3),
                   subsurf=1, smooth=False)
            edge = [(x + (0.3 + 0.13 * math.sin(math.pi * t / 8) + 0.015) * 1.35 * side, y - 0.145,
                     z + L - 0.12 + (0.2 - 0.6 * t / 8) * 1.35) for t in range(9)]
            tube("axe_edge", edge, [0.02, 0.03, 0.035, 0.035, 0.035, 0.035, 0.035, 0.03, 0.02], steel, segs=8, subsurf=1)
            tube("axe_cap", [up(L - 0.02), up(L + 0.1)], [0.06, 0.0], steel, subsurf=1)
        elif kind == "mace":
            ellipsoid("mace_head", up(L + 0.1), (0.17, 0.17, 0.17), metal)
            for k in range(6):
                a = math.radians(60 * k)
                c = Vector(up(L + 0.1))
                d = Vector((math.cos(a), 0.3 * math.sin(a), math.sin(a)))
                tube("mace_spike", [c + d * 0.15, c + d * 0.28], [0.05, 0.0], steel, subsurf=0)
        elif kind == "hammer":
            c = Vector(up(L + 0.05))
            d = Vector((math.cos(math.radians(25)) * side, -math.sin(math.radians(25)), 0))
            tube("hammer_head", [c - d * 0.28, c - d * 0.1, c + d * 0.1, c + d * 0.28], [0.15, 0.13, 0.13, 0.15],
                 metal, segs=16, flat=1.0)
            for e in (-1, 1):
                tube("hammer_face", [c + d * e * 0.26, c + d * e * 0.33], [0.17, 0.17], steel, segs=16, subsurf=1)
                tube("hammer_band", [c + d * e * 0.12, c + d * e * 0.16], [0.145, 0.145], steel, segs=16, subsurf=1)
            tube("hammer_spike", [c + Vector((0, 0, 0.12)), c + Vector((0, 0, 0.34))], [0.06, 0.0], steel, subsurf=1)
        else:
            box("hammer_head", up(L + 0.05), (0.18, 0.12, 0.12), wood, bevel=0.3)
    elif kind in ("spear", "trident"):
        tube("shaft", [up(-0.55), up(1.1)], [0.035, 0.035], wood)
        tips = (0,) if kind == "spear" else (-0.14, 0, 0.14)
        for dx in tips:
            tube("tip", [up(1.05, dx), up(1.38 if dx == 0 else 1.26, dx)], [0.06, 0.0], steel, flat=0.4)
        if kind == "trident":
            tube("prongbar", [up(1.05, -0.15), up(1.05, 0.15)], [0.035, 0.035], steel, subsurf=1)
    elif kind == "scythe":
        tube("snath", bezier(up(-0.55), up(0.4, 0.05), up(1.15, -0.05), 5), [0.04] * 5, wood)
        tube("blade", bezier(up(1.12, -0.05), up(1.25, -0.5), up(0.85, -0.75), 8),
             [0.09, 0.11, 0.11, 0.1, 0.08, 0.06, 0.035, 0.0], steel, flat=0.2)
    elif kind == "anchor":
        tube("shank", [up(-0.3), up(0.6)], [0.05, 0.05], metal)
        arc = [(x + math.sin(a) * 0.3, y, z - 0.25 - math.cos(a) * 0.12) for a in
               (math.radians(-90 + 180 * k / 10) for k in range(11))]
        tube("arms", arc, [0.05] * 11, metal)
        tube("stock", [up(0.45, -0.2), up(0.45, 0.2)], [0.04, 0.04], metal)
        tube("ring", [(x + math.sin(a) * 0.08, y, z + 0.7 + math.cos(a) * 0.08) for a in
                      (2 * math.pi * k / 12 for k in range(13))], [0.03] * 13, metal, cap=False, segs=8)
    elif kind == "book":
        box("book", up(0.0), (0.22, 0.09, 0.28), _m("cover", p.get("second", "#7A2A3A"), p), bevel=0.25)
        box("pages", (x, y - 0.012, z), (0.19, 0.08, 0.25), _m("paper", "#F2E6C8", p), bevel=0.2, outline=False)
        gem("book_gem", (x, y - 0.11, z + 0.02), 0.05, p["accent"])
    elif kind == "scroll":
        tube("scroll", [up(-0.22), up(0.22)], [0.1, 0.1], _m("paper", "#F2E6C8", p))
        for dz in (-0.25, 0.25):
            tube("scroll_end", [up(dz - 0.02), up(dz + 0.02)], [0.12, 0.12], wood, subsurf=1)
    elif kind == "flask":
        ellipsoid("flask", up(0.0), (0.17, 0.17, 0.17), acc, width=STYLE["outline_w"] * 0.7)
        tube("flask_neck", [up(0.14), up(0.32)], [0.06, 0.05], _m("glass", "#CFE8F0", p), subsurf=1)
        ellipsoid("cork", up(0.34), (0.06, 0.06, 0.04), wood, subsurf=1)
        halo("flask_glow", (x, y - 0.2, z), 0.45, p["accent"], strength=1.6)
    elif kind == "bell":
        lathe("bell", [(0.0, z - 0.2), (0.2, z - 0.2), (0.17, z - 0.12), (0.12, z + 0.1), (0.0, z + 0.14)], gold,
              center=(x, y, 0), segs=24)
        tube("bell_handle", [up(0.12), up(0.42)], [0.04, 0.04], wood)
    elif kind == "umbrella":
        tube("umb_shaft", [up(-0.35), up(1.0)], [0.03, 0.03], wood)
        lathe("canopy", [(0.0, 0.0), (0.55, -0.02), (0.5, 0.12), (0.3, 0.24), (0.0, 0.28)],
              toon("canopy", p.get("second", p["accent"]), rim=p["accent"]), center=(x, y, z + 0.72), segs=8,
              jag=lambda a: -0.06 * abs(math.sin(a * 4)))
        tube("umb_hook", bezier(up(-0.35), up(-0.5), up(-0.42, -0.12), 4), [0.03] * 4, wood)
    elif kind == "brush":
        tube("brush_handle", [up(-0.3), up(0.45)], [0.035, 0.03], wood)
        tube("brush_tip", [up(0.45), up(0.6), up(0.72)], [0.06, 0.06, 0.0], acc)
    elif kind == "quill":
        # a feather pen: curved vane with barb notches, a shaft and a metal nib with ink at the tip
        vane = _m("feather", "#F4F0FF", p, glow=0.4)
        tube("quill", bezier(up(0.05, 0.0), up(0.42, 0.1), up(0.85, 0.24), 7), [0.03, 0.1, 0.13, 0.13, 0.11, 0.07, 0.0],
             vane, flat=0.25)
        for k in range(3):
            q = Vector(up(0.3 + 0.17 * k, 0.07 + 0.05 * k))
            tube("quill_notch", [q + Vector((side * 0.06, -0.035, 0.02)), q + Vector((side * 0.13, -0.035, -0.04))],
                 [0.012, 0.0], flat_mat("barb", hex_lin("#9AA0B8"), 1.0), segs=4, subsurf=0, outline=False)
        tube("quill_shaft", bezier(up(-0.12), up(0.4, 0.09), up(0.9, 0.25), 6), [0.018] * 6,
             _m("shaft", "#D8D0C0", p), segs=6, subsurf=1)
        tube("quill_nib", [up(-0.1), up(-0.3, -0.02)], [0.035, 0.0], gold, segs=8, subsurf=1)
        ellipsoid("quill_ink", up(-0.31, -0.02), (0.025, 0.025, 0.03), glow_mat("ink", p["accent"], 1.6), outline=False)
    elif kind == "teapot":
        ellipsoid("teapot", up(0.0), (0.22, 0.18, 0.17), toon("porcelain", p.get("second", hex_lin("#E8F0EA")),
                                                             rim=p["accent"]))
        tube("spout", bezier(up(-0.02, 0.18), up(0.05, 0.32), up(0.16, 0.38), 4), [0.05, 0.04, 0.035, 0.03], gold)
        tube("pot_handle", bezier(up(0.08, -0.18), up(0.05, -0.34), up(-0.08, -0.2), 4), [0.03] * 4, gold)
        ellipsoid("lid", up(0.17), (0.1, 0.1, 0.04), gold)
    elif kind == "dice":
        for dx, dz, rot in ((-0.05, 0.0, (20, 30, 10)), (0.18, 0.2, (-15, 45, 30))):
            box("die", up(dz, dx), (0.11, 0.11, 0.11), _m("die", "#F6F2EA", p), bevel=0.35, rot=rot)
            ellipsoid("pip", (x + dx * side, y - 0.13, z + dz), (0.025, 0.01, 0.025),
                      toon("pip", p["accent"], glow=0.0), outline=False)
    elif kind == "hourglass":
        for dz in (-0.25, 0.25):
            ellipsoid("hg_cap", up(dz), (0.17, 0.17, 0.04), gold)
        lathe("hg_glass", [(0.0, z - 0.22), (0.12, z - 0.2), (0.03, z), (0.12, z + 0.2), (0.0, z + 0.22)],
              glow_mat("sand", p["accent"], 1.6), center=(x, y, 0), segs=16, width=STYLE["outline_w"] * 0.6)
        for dx in (-0.14, 0.14):
            tube("hg_post", [up(-0.24, dx), up(0.24, dx)], [0.02, 0.02], gold, subsurf=0)
    elif kind == "key":
        tube("key_shaft", [up(-0.35), up(0.3)], [0.035, 0.035], gold)
        tube("key_bow", [(x + math.sin(a) * 0.12, y, z + 0.42 + math.cos(a) * 0.12)
                         for a in (2 * math.pi * k / 14 for k in range(15))], [0.035] * 15, gold, cap=False, segs=8)
        box("key_bit", up(-0.28, 0.07), (0.07, 0.025, 0.06), gold, bevel=0.3)
    elif kind == "lute":
        ellipsoid("lute_body", up(0.0), (0.24, 0.12, 0.3), wood)
        ellipsoid("lute_hole", (x, y - 0.12, z + 0.05), (0.07, 0.01, 0.07), toon("hole", (0.01, 0.01, 0.01, 1)),
                  outline=False)
        tube("lute_neck", [up(0.25), up(0.75, 0.08)], [0.05, 0.04], wood)
        tube("lute_strings", [up(-0.15), up(0.7, 0.07)], [0.008, 0.008], acc, segs=4, outline=False, subsurf=0)
    elif kind == "ladle":
        tube("ladle", [up(-0.1), up(0.7, 0.05)], [0.03, 0.03], steel)
        ellipsoid("ladle_bowl", up(-0.15), (0.13, 0.13, 0.08), steel)
    elif kind == "net":
        # hangs from the fist and spreads as it falls: rope in both directions, weights on the hem
        rope = _m("rope", "#D8C08A", p)

        def at(u, v):  # u across (-1..1), v down (0..1): a wide sheet of net fanning out as it hangs
            w = 0.1 + 0.42 * v
            return Vector((x + side * (0.2 + u * w + 0.08 * v), y - 0.22 - 0.1 * (1 - u * u) * v,
                           z + 0.75 - 0.72 * v + 0.06 * u * u * v))
        # big open diamonds: rope running both diagonals, a heavy hem with weights
        for k in range(-2, 3):
            for sgn in (-1, 1):
                pts = []
                for t in range(13):
                    v = t / 12
                    u = sgn * (k / 1.6 + (v * 2 - 1) * 1.1)
                    if -1 <= u <= 1:
                        pts.append(at(u, v))
                if len(pts) > 2:
                    tube("net_line", pts, [0.02] * len(pts), rope, segs=6, subsurf=0, width=STYLE["outline_w"] * 0.55)
        tube("net_hem", [at(u / 6 - 1, 1.0) for u in range(13)], [0.03] * 13, rope, segs=6, subsurf=0)
        for u in (-1, -0.33, 0.33, 1):
            ellipsoid("net_weight", tuple(at(u, 1.0) + Vector((0, 0, -0.05))), (0.05, 0.05, 0.05), steel, subsurf=1)
    elif kind == "round_shield":
        c = (x, y - 0.05, z + 0.1)
        face_m = toon("rshield", p.get("second", mix(p["body"], p["accent"], 0.25)), rim=p["accent"], glow=0.3)
        lathe("rshield", [(0.0, -0.05), (0.36, -0.03), (0.38, 0.0), (0.0, 0.05)], face_m, center=c, rot=(90, 0, 0))
        ring("rshield_rim", (x, y - 0.1, z + 0.1), 0.37, 0.045, metal)
        emb = toon("emblem", p["accent"], rim=(1, 1, 1, 1), glow=0.5)
        for a in (0, 90):  # a cross of bands from the boss to the rim
            ra = math.radians(a)
            d = Vector((math.cos(ra), 0, math.sin(ra))) * 0.3
            tube("rshield_band", [Vector((x, y - 0.11, z + 0.1)) - d, Vector((x, y - 0.11, z + 0.1)) + d],
                 [0.035, 0.035], emb, segs=8, subsurf=1, flat=0.5)
        ellipsoid("rshield_boss", (x, y - 0.14, z + 0.1), (0.11, 0.07, 0.11), metal, subsurf=1)
        gem("rshield_gem", (x, y - 0.2, z + 0.1), 0.05, p["accent"], rot=(90, 0, 0))
    elif kind == "chain":
        for k in range(6):
            q = (x + side * 0.05 * k, y, z - 0.12 * k)
            ellipsoid("link", q, (0.06, 0.03, 0.09) if k % 2 else (0.03, 0.06, 0.09), steel, subsurf=1)
    elif kind == "mask":
        ellipsoid("mask", up(0.1), (0.2, 0.06, 0.24), _m("mask", "#F4EEE4", p, glow=0.4))
        for dx in (-0.08, 0.08):
            ellipsoid("mask_eye", (x + dx, y - 0.06, z + 0.16), (0.04, 0.01, 0.03), toon("hole", (0.01, 0.01, 0.01, 1)),
                      outline=False)
        tube("mask_smile", [(x + math.cos(a) * 0.09, y - 0.06, z + 0.02 + math.sin(a) * 0.05)
                            for a in (math.pi * (1.1 + 0.8 * k / 6) for k in range(7))], [0.015] * 7,
             toon("hole", (0.01, 0.01, 0.01, 1)), segs=6, subsurf=0, outline=False)
    elif kind == "coin_bag":
        ellipsoid("bag", up(-0.05), (0.2, 0.18, 0.2), _m("sack", "#8A6A3A", p))
        tube("bag_neck", [up(0.13), up(0.22)], [0.07, 0.09], _m("sack", "#8A6A3A", p), subsurf=1)
        for k in range(3):
            lathe("coin", [(0.0, -0.012), (0.08, -0.01), (0.08, 0.01), (0.0, 0.012)], gold,
                  center=(x + side * (0.08 * k - 0.08), y - 0.1, z + 0.28 + 0.03 * k), rot=(70, 20 * k, 0), segs=16,
                  subsurf=1, width=STYLE["outline_w"] * 0.6)
    elif kind == "wand":
        tube("wand", [up(-0.1), up(0.55)], [0.025, 0.02], wood, subsurf=1)
        star("wand_star", (x, y - 0.03, z + 0.65), 0.12, p["accent"])
    elif kind == "scales":
        tube("scale_post", [up(-0.3), up(0.45)], [0.03, 0.03], gold)
        tube("scale_beam", [up(0.42, -0.3), up(0.42, 0.3)], [0.025, 0.025], gold)
        for dx in (-0.3, 0.3):
            tube("scale_str", [up(0.42, dx), up(0.18, dx)], [0.008, 0.008], gold, segs=4, outline=False, subsurf=0)
            ellipsoid("pan", up(0.16, dx), (0.12, 0.12, 0.03), gold)
    elif kind == "lantern":
        tube("lantern_hook", [up(0.1), up(-0.05)], [0.02, 0.02], metal, segs=6, subsurf=0)
        lantern((x, y, z - 0.25), p, metal)
    elif kind == "trumpet":
        tube("trumpet", bezier(up(0.0), up(0.25, 0.15), up(0.45, 0.35), 6), [0.03, 0.035, 0.04, 0.05, 0.08, 0.14], gold,
             cap=False)
    elif kind == "fan":
        for k in range(7):
            a = math.radians(-60 + 20 * k)
            tube("fan_rib", [up(0.0), up(math.cos(a) * 0.4, math.sin(a) * 0.4)], [0.07, 0.11], 
                 toon("fan", p.get("second", p["accent"]), rim=p["accent"]) if k % 2 else gold, flat=0.15)
    elif kind == "rolling_pin":
        tube("pin", [up(-0.1, -0.3), up(0.1, 0.3)], [0.09, 0.09], wood)
        for dx, dz in ((-0.45, -0.15), (0.45, 0.15)):
            tube("pin_handle", [up(dz * 0.7, dx * 0.7), up(dz, dx)], [0.04, 0.04], wood, subsurf=1)
    elif kind == "cup":
        lathe("cup", [(0.0, z - 0.08), (0.1, z - 0.08), (0.14, z + 0.06), (0.0, z + 0.04)],
              toon("porcelain", hex_lin("#E8F0EA"), rim=p["accent"]), center=(x, y, 0), segs=20)
        halo("steam", (x, y - 0.1, z + 0.25), 0.2, (1, 1, 1, 1), strength=0.6)
    else:
        raise ValueError(f"unknown prop {kind}")


def hat(kind, top, r, p):
    """Head wear placed on the head_top anchor (r: head radius)."""
    x, y, z = top
    hatm = toon("hat", p.get("hat", p.get("second", p["body"])), rim=p["accent"])
    gold = _m("gold_h", _GOLD, p, glow=0.5)
    if kind == "witch":
        lathe("brim", [(0.0, -0.02), (0.82 * r / 0.5, -0.04), (0.86 * r / 0.5, 0.0), (0.0, 0.05)], hatm,
              center=(x, y, z - 0.12), rot=(-8, 6, 0))
        path = bezier((x, y, z - 0.12), (x + 0.05, y + 0.05, z + 0.6), (x + 0.42, y + 0.15, z + 0.75), 9)
        tube("hat_cone", path, [0.46, 0.4, 0.33, 0.26, 0.19, 0.13, 0.08, 0.04, 0.0], hatm)
    elif kind == "wide":
        lathe("brim", [(0.0, -0.02), (0.8, -0.05), (0.84, 0.0), (0.0, 0.04)], hatm, center=(x, y, z - 0.12),
              rot=(-10, 0, 0))
        lathe("crown", [(0.0, z - 0.12), (0.36, z - 0.11), (0.3, z + 0.14), (0.0, z + 0.18)], hatm, center=(x, y, 0))
    elif kind == "top":
        lathe("brim", [(0.0, -0.02), (0.5, -0.03), (0.52, 0.01), (0.0, 0.03)], hatm, center=(x, y, z - 0.08))
        lathe("crown", [(0.0, z - 0.08), (0.3, z - 0.07), (0.33, z + 0.45), (0.0, z + 0.47)], hatm, center=(x, y, 0))
        tube("hat_band", [(x, y, z), (x, y, z + 0.08)], [0.31, 0.315], gold, subsurf=1)
    elif kind == "chef":
        tube("chef_band", [(x, y, z - 0.1), (x, y, z + 0.08)], [0.36, 0.36], _m("white", "#F6F4EE", p), subsurf=1)
        for dx, dz, rr in ((-0.18, 0.25, 0.24), (0.18, 0.25, 0.24), (0.0, 0.34, 0.28)):
            ellipsoid("chef_puff", (x + dx, y, z + dz), (rr, rr * 0.9, rr * 0.8), _m("white", "#F6F4EE", p))
    elif kind == "jester":
        for s, col in ((-1, hatm), (1, toon("hat2", p["accent"], rim=p["accent"]))):
            path = bezier((x + s * 0.1, y, z - 0.05), (x + s * 0.55, y, z + 0.35), (x + s * 0.7, y - 0.05, z - 0.15), 7)
            tube("jester", path, [0.3, 0.25, 0.2, 0.15, 0.1, 0.06, 0.03], col)
            ellipsoid("jester_bell", tuple(Vector(path[-1]) + Vector((0, 0, -0.06))), (0.07, 0.07, 0.07), gold)
    elif kind == "turban":
        ellipsoid("turban", (x, y, z), (0.48, 0.44, 0.26), hatm)
        ellipsoid("turban_top", (x, y, z + 0.15), (0.34, 0.3, 0.18), hatm)
        gem("turban_gem", (x, y - 0.44, z + 0.04), 0.07, p["accent"])
        tube("turban_plume", bezier((x, y - 0.38, z + 0.1), (x + 0.05, y - 0.3, z + 0.45), (x + 0.2, y - 0.15, z + 0.6), 5),
             [0.04, 0.07, 0.07, 0.05, 0.0], _m("plume", "#F4F0FF", p), flat=0.4)
    elif kind == "nightcap":
        path = bezier((x, y, z - 0.08), (x + 0.1, y + 0.05, z + 0.55), (x + 0.6, y + 0.1, z + 0.2), 9)
        tube("nightcap", path, [0.42, 0.38, 0.32, 0.25, 0.19, 0.14, 0.1, 0.07, 0.05], hatm)
        ellipsoid("pompom", tuple(path[-1]), (0.1, 0.1, 0.1), _m("white", "#F6F4EE", p))
    elif kind in ("laurel", "flowers", "leaves"):
        ring = [(x + math.sin(a) * 0.42, y - math.cos(a) * 0.38, z - 0.05) for a in (2 * math.pi * k / 24 for k in range(25))]
        tube("wreath", ring, [0.035] * 25, _m("vine", "#3F7A3A", p), segs=8, cap=False)
        for k in range(10):
            a = 2 * math.pi * k / 10
            c = (x + math.sin(a) * 0.43, y - math.cos(a) * 0.39, z - 0.02)
            if kind == "flowers":
                ellipsoid("flower", c, (0.08, 0.08, 0.06), toon("petal", p.get("second", p["accent"]), rim=p["accent"],
                                                                 glow=0.5))
                ellipsoid("flower_c", (c[0], c[1] - 0.05, c[2] + 0.02), (0.03, 0.02, 0.03), gold, outline=False)
            else:
                col = _m("leaf", "#6FBF4A" if kind == "leaves" else _GOLD, p, glow=0.4)
                ellipsoid("leaf", c, (0.04, 0.04, 0.1), col, rot=(0, 30 if k % 2 else -30, 0))
    elif kind == "halo":
        ring = [(x + math.sin(a) * 0.34, y + 0.05 - math.cos(a) * 0.12, z + 0.25) for a in (2 * math.pi * k / 24 for k in range(25))]
        tube("halo_ring", ring, [0.035] * 25, glow_mat("halo_ring", hex_lin("#FFE9A0"), 2.4), segs=8, cap=False,
             outline=False)
        halo("halo_glow", (x, y - 0.3, z + 0.25), 0.55, hex_lin("#FFE9A0"), strength=1.0, squash=0.5)
    elif kind == "helmet_crest":
        lathe("helm", [(0.0, z - 0.35), (0.44, z - 0.3), (0.5, z - 0.05), (0.4, z + 0.12), (0.0, z + 0.16)],
              toon("helm_m", p["metal"], rim=p["accent"], glow=0.45), center=(x, y, 0), depth=0.95)
        tube("crest", bezier((x, y - 0.35, z + 0.1), (x, y, z + 0.55), (x, y + 0.5, z + 0.05), 9),
             [0.05, 0.1, 0.12, 0.12, 0.12, 0.11, 0.09, 0.07, 0.04], toon("plume", p.get("second", p["accent"]),
                                                                         rim=p["accent"]), flat=0.35)
    elif kind == "plague":
        lathe("brim", [(0.0, -0.02), (0.7, -0.04), (0.74, 0.0), (0.0, 0.04)], hatm, center=(x, y, z - 0.1))
        lathe("crown", [(0.0, z - 0.1), (0.33, z - 0.09), (0.3, z + 0.3), (0.0, z + 0.32)], hatm, center=(x, y, 0))
    elif kind == "hood_point":
        tube("hood_tip", bezier((x, y + 0.05, z - 0.1), (x, y + 0.2, z + 0.35), (x - 0.3, y + 0.45, z + 0.45), 7),
             [0.3, 0.24, 0.18, 0.13, 0.08, 0.04, 0.0], toon("hood2", p["body"], rim=p["accent"]))
    elif kind == "tiara":
        ring = [(x + math.sin(a) * 0.36, y - math.cos(a) * 0.32, z - 0.05) for a in (math.pi * (-0.6 + 1.2 * k / 12) for k in range(13))]
        tube("tiara", ring, [0.03] * 13, gold, segs=8)
        gem("tiara_gem", (x, y - 0.36, z + 0.04), 0.07, p["accent"])
    elif kind == "beret":
        ellipsoid("beret", (x + 0.08, y, z + 0.02), (0.46, 0.42, 0.14), hatm, rot=(0, -12, 0))
        tube("beret_stem", [(x + 0.08, y, z + 0.14), (x + 0.1, y, z + 0.22)], [0.03, 0.0], hatm, subsurf=1)
    elif kind == "tricorn":
        lathe("tricorn", [(0.0, -0.02), (0.62, 0.0), (0.66, 0.12), (0.0, 0.08)], hatm, center=(x, y, z - 0.1), segs=3,
              rot=(0, 0, 60))
        lathe("crown", [(0.0, z - 0.1), (0.34, z - 0.09), (0.3, z + 0.2), (0.0, z + 0.24)], hatm, center=(x, y, 0))
        ellipsoid("skull_badge", (x, y - 0.36, z + 0.05), (0.07, 0.02, 0.07), _m("bone", "#E8E0C8", p), outline=False)
    else:
        raise ValueError(f"unknown hat {kind}")


def horns(kind, top, r, mat):
    x, y, z = top
    for s in (-1, 1):
        if kind == "swept":
            path = bezier((x + s * 0.3, y, z - 0.15), (x + s * 0.75, y + 0.1, z + 0.05), (x + s * 0.6, y + 0.15, z + 0.55), 8)
            rad = [0.12, 0.11, 0.095, 0.08, 0.06, 0.04, 0.02, 0.0]
        elif kind == "ram":
            path = [(x + s * (0.3 + 0.22 * math.sin(a) + 0.04 * a), y + 0.1, z - 0.05 + 0.2 * math.cos(a))
                    for a in (k * 0.55 for k in range(10))]
            rad = [0.12, 0.12, 0.11, 0.1, 0.09, 0.08, 0.07, 0.06, 0.04, 0.02]
        elif kind == "bull":
            path = bezier((x + s * 0.32, y, z - 0.12), (x + s * 0.7, y - 0.05, z - 0.1), (x + s * 0.75, y - 0.1, z + 0.3), 7)
            rad = [0.11, 0.1, 0.085, 0.07, 0.05, 0.03, 0.0]
        elif kind == "small":
            path = bezier((x + s * 0.2, y, z - 0.05), (x + s * 0.28, y, z + 0.12), (x + s * 0.36, y + 0.05, z + 0.22), 5)
            rad = [0.07, 0.06, 0.045, 0.025, 0.0]
        elif kind == "antlers":
            path = bezier((x + s * 0.22, y, z - 0.05), (x + s * 0.45, y + 0.05, z + 0.35), (x + s * 0.55, y + 0.1, z + 0.75), 7)
            rad = [0.06, 0.055, 0.05, 0.045, 0.04, 0.03, 0.0]
            for k, (dx, dz) in enumerate(((0.25, 0.15), (0.22, 0.12))):
                q = Vector(path[2 + 2 * k])
                tube("antler_tine", [q, q + Vector((s * dx, 0.02, dz))], [0.035, 0.0], mat, subsurf=1)
            tube("antler_tine", [Vector(path[3]), Vector(path[3]) + Vector((-s * 0.05, 0, 0.3))], [0.035, 0.0], mat,
                 subsurf=1)
        elif kind == "single":
            if s < 0:
                continue
            path = bezier((x, y - 0.25, z - 0.05), (x, y - 0.35, z + 0.25), (x, y - 0.3, z + 0.5), 5)
            rad = [0.1, 0.08, 0.055, 0.03, 0.0]
        elif kind == "antennae":
            path = bezier((x + s * 0.12, y - 0.1, z - 0.05), (x + s * 0.25, y - 0.1, z + 0.4), (x + s * 0.45, y, z + 0.5), 6)
            rad = [0.03] * 6
            ellipsoid("antenna_tip", tuple(path[-1]), (0.06, 0.06, 0.06), glow_mat("ant_tip", mat_color(mat), 2.0),
                      outline=False)
        else:
            raise ValueError(f"unknown horns {kind}")
        tube("horn", path, rad, mat)


def mat_color(mat):
    em = next(n for n in mat.node_tree.nodes if n.type == "EMISSION")
    return tuple(em.inputs["Color"].default_value)


def wings(kind, back, p):
    x, y, z = back
    if kind in ("bat", "dragon"):
        mem = toon("membrane", p.get("second", mix(p["body"], (0, 0, 0, 1), 0.3)), rim=p["accent"], glow=0.3)
        bone = toon("wing_bone", mix(p["body"], (0, 0, 0, 1), 0.5), rim=p["accent"])
        for s in (-1, 1):
            tube("wing_arm", bezier((x + s * 0.2, y, z), (x + s * 0.7, y + 0.05, z + 0.55), (x + s * 1.05, y + 0.1, z + 0.35), 6),
                 [0.06, 0.055, 0.05, 0.045, 0.04, 0.0], bone)
            for k, (fx, fz) in enumerate(((1.0, -0.25), (0.82, -0.4), (0.6, -0.42))):
                tip = (x + s * fx, y + 0.12, z + fz)
                tube("wing_finger", [(x + s * 0.85, y + 0.08, z + 0.5), tip], [0.03, 0.0], bone, subsurf=0)
                ellipsoid("wing_web", ((x + s * (0.55 + fx) / 2), y + 0.14, z + 0.2 + fz / 3),
                          (0.24, 0.025, 0.3), mem, rot=(0, s * (30 + 15 * k), 0))
    elif kind == "raised":
        # feathered wings lifted up and out on both sides, like a sphinx's
        fm = toon("feathers", p.get("second", p["body"]), rim=p["accent"], glow=0.5)
        for s in (-1, 1):
            for k in range(5):
                a = math.radians(28 + 11 * k)  # out to the side and up, clear of the head
                L = 1.2 - 0.09 * k
                tube("feather", bezier((x + s * 0.3, y + 0.05, z + 0.1), (x + s * (0.45 + math.cos(a) * L * 0.45), y + 0.08, z + 0.2 + math.sin(a) * L * 0.5),
                                       (x + s * (0.4 + math.cos(a) * L), y + 0.1, z + 0.15 + math.sin(a) * L), 5),
                     [0.08, 0.12, 0.12, 0.08, 0.0], fm, flat=0.35)
    elif kind in ("feather", "angel", "fire"):
        col = {"feather": p.get("second", p["body"]), "angel": hex_lin("#F4F2FF"),
               "fire": p["accent"]}[kind]
        fm = toon("feathers", col, rim=p["accent"], glow=0.5,
                  hem=(*p["accent"][:3], 1.0, 0.6) if kind == "fire" else None)
        for s in (-1, 1):
            for k in range(5):
                a = math.radians(-10 + 24 * k)
                L = 1.05 - 0.1 * k
                tube("feather", bezier((x + s * 0.25, y + 0.1, z + 0.1), (x + s * (0.45 + math.cos(a) * L * 0.5), y + 0.15, z + 0.55),
                                       (x + s * (0.35 + math.cos(a) * L), y + 0.18, z + 0.75 - math.sin(a) * L * 0.9), 5),
                     [0.08, 0.13, 0.13, 0.09, 0.0], fm, flat=0.35)
    elif kind in ("fairy", "petal"):
        fm = toon("fairy", p.get("second", p["accent"]), rim=p["accent"], glow=0.6)
        for s in (-1, 1):
            ellipsoid("wing_up", (x + s * 0.5, y + 0.15, z + 0.35), (0.38, 0.03, 0.22), fm, rot=(0, s * -35, 0))
            ellipsoid("wing_lo", (x + s * 0.4, y + 0.17, z - 0.1), (0.26, 0.03, 0.15), fm, rot=(0, s * 30, 0))
    else:
        raise ValueError(f"unknown wings {kind}")


def back_piece(kind, back, center, p):
    x, y, z = back
    if kind == "cape":
        cm = toon("cape", p.get("second", p["accent"]), rim=p["accent"])
        lathe("cape", [(0.62, 0.15), (0.52, 0.5), (0.4, 0.9), (0.3, z), (0.0, z + 0.05)], cm,
              center=(x, y + 0.12, 0), depth=0.6, jag=lambda a: 0.05 * math.sin(a * 5))
    elif kind == "gear":
        gm = _m("gear", _GOLD, p, glow=0.4)
        cx, cy, cz = center
        teeth = []
        for k in range(48):
            a = 2 * math.pi * k / 48
            rr = 0.85 if (k // 3) % 2 else 0.72
            teeth.append((cx + math.sin(a) * rr, cy + 0.55, cz + math.cos(a) * rr))
        teeth.append(teeth[0])
        tube("gear", teeth, [0.06] * 49, gm, segs=8, cap=False, subsurf=0)
    elif kind == "sun_disc":
        cx, cy, cz = center
        ring = [(cx + math.sin(a) * 0.8, cy + 0.6, cz + 0.25 + math.cos(a) * 0.8) for a in (2 * math.pi * k / 32 for k in range(33))]
        tube("sun_ring", ring, [0.05] * 33, _m("gold_s", _GOLD, p, glow=0.5), segs=8, cap=False)
        for k in range(12):
            a = 2 * math.pi * k / 12
            tube("sun_ray", [(cx + math.sin(a) * 0.85, cy + 0.6, cz + 0.25 + math.cos(a) * 0.85),
                             (cx + math.sin(a) * 1.02, cy + 0.6, cz + 0.25 + math.cos(a) * 1.02)], [0.06, 0.0],
                 _m("gold_s", _GOLD, p, glow=0.5), subsurf=0)
    elif kind == "shell":
        ellipsoid("shell", (x, y + 0.2, z - 0.1), (0.62, 0.35, 0.55), toon("shell", p.get("second", p["metal"]),
                                                                          rim=p["accent"], pattern=("scales", mix(p["metal"], (0, 0, 0, 1), 0.6), 4.0)))
    elif kind == "pack":
        box("pack", (x, y + 0.15, z - 0.15), (0.34, 0.2, 0.34), _m("pack", "#6B4A30", p), bevel=0.4)
        tube("bedroll", [(x - 0.38, y + 0.18, z + 0.25), (x + 0.38, y + 0.18, z + 0.25)], [0.11, 0.11],
             toon("bedroll", p.get("second", p["accent"]), rim=p["accent"]))
    elif kind == "flag":
        px, py = x + 0.25, y + 0.15
        tube("flag_pole", [(px, py, z - 0.2), (px, py, z + 1.05)], [0.03, 0.03], _m("wood", _WOOD, p))
        ellipsoid("flag_finial", (px, py, z + 1.1), (0.05, 0.05, 0.06), _m("gold_p", _GOLD, p, glow=0.5), subsurf=1)
        cloth = toon("flag", p.get("flag", p["accent"]), rim=p["accent"], glow=0.35)
        trim = toon("flag_trim", p["metal"], rim=(1, 1, 1, 1), glow=0.4)
        # the cloth: a wavy strip from the pole, cut in a swallowtail
        bm = bmesh.new()
        cols = 7
        top, bot = [], []
        for i in range(cols + 1):
            t = i / cols
            wx = px + 0.68 * t
            wy = py - 0.06 * math.sin(t * math.pi * 1.6)
            sag = 0.05 * t
            top.append(bm.verts.new((wx, wy, z + 1.0 - sag)))
            notch = 0.1 if i == cols else 0.0
            bot.append(bm.verts.new((wx - notch, wy, z + 0.55 - sag + (0.12 if i == cols else 0))))
        for i in range(cols):
            bm.faces.new((top[i], top[i + 1], bot[i + 1], bot[i]))
        hem = [tuple(v.co + Vector((0, -0.03, 0))) for v in bot[:-1]]
        mid = (top[3].co + bot[3].co) / 2 + Vector((0, -0.05, 0))
        bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=0.03)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
        finish(bm, "flag", cloth, subsurf=1)
        tube("flag_trim", hem, [0.025] * cols, trim, segs=6, subsurf=0)
        ellipsoid("flag_emblem", tuple(mid), (0.09, 0.02, 0.09), trim, subsurf=1)
        gem("flag_gem", tuple(mid + Vector((0, -0.03, 0))), 0.045, p["accent"], rot=(90, 0, 0))
    elif kind == "tank":
        for s in (-1, 1):
            tube("tank", [(x + s * 0.18, y + 0.2, z - 0.4), (x + s * 0.18, y + 0.2, z + 0.25)], [0.15, 0.15],
                 _m("tank", "#9AA6B2", p))
        tube("tube", bezier((x + 0.18, y + 0.2, z + 0.25), (x + 0.5, y - 0.1, z + 0.5), (x + 0.4, y - 0.3, z), 6),
             [0.04] * 6, glow_mat("tube", p["accent"], 1.6))
    else:
        raise ValueError(f"unknown back {kind}")


def orbit(kind, center, p, n=5, spread=1.0):
    """Small things floating around the Echo; spread pushes them further out from the body."""
    cx, cy, cz = center
    slots = [(-0.92, 0.75), (0.95, 0.55), (-1.0, -0.1), (1.0, -0.25), (-0.78, -0.62), (0.82, -0.7)]
    slots = [(dx * spread, dz * spread) for dx, dz in slots]
    made = []
    for k, (dx, dz) in enumerate(slots[:n]):
        c = Vector((cx + dx, -0.65, cz + dz))
        rot = (10 * k, 25 * k - 40, 15 * k)
        if kind == "pages":
            # a parchment leaf with lines of ink and a coloured initial
            R = _euler(rot)
            box("page", c, (0.12, 0.01, 0.15), _m("paper", "#E8D2A0", p), bevel=0.2, rot=rot)
            ink = flat_mat("ink", hex_lin("#3A2A1E"), 1.0)
            for j in range(4):
                w = 0.08 if j else 0.05
                a = c + R @ Vector((-0.02 + (0.03 if j == 0 else 0), -0.015, 0.08 - 0.05 * j))
                tube("page_ink", [a - R @ Vector((w, 0, 0)), a + R @ Vector((w, 0, 0))], [0.008, 0.008], ink, segs=4,
                     subsurf=0, outline=False)
            box("page_initial", tuple(c + R @ Vector((-0.07, -0.015, 0.08))), (0.025, 0.004, 0.025),
                glow_mat("initial", p["accent"], 1.5), bevel=0.3, rot=rot, outline=False)
        elif kind == "bones":
            bm = _m("bone", "#E8E0C8", p)
            d = Vector((0.12, 0, 0.06))
            tube("bone", [c - d, c + d], [0.035, 0.035], bm, subsurf=1)
            for e in (c - d, c + d):
                ellipsoid("bone_end", e, (0.05, 0.05, 0.05), bm, subsurf=1)
        elif kind == "coins":
            lathe("coin", [(0.0, -0.015), (0.09, -0.012), (0.09, 0.012), (0.0, 0.015)], _m("gold_c", _GOLD, p, glow=0.5),
                  center=tuple(c), rot=(70 + 10 * k, 20 * k, 0), segs=16, subsurf=1)
        elif kind in ("petals", "leaves"):
            col = p.get("second", p["accent"]) if kind == "petals" else hex_lin("#6FBF4A")
            ellipsoid("petal", c, (0.08, 0.02, 0.13), toon("petal", col, rim=p["accent"], glow=0.5), rot=rot)
        elif kind == "gears":
            teeth = []
            for t in range(25):
                a = 2 * math.pi * t / 24
                rr = 0.12 if (t // 2) % 2 else 0.09
                teeth.append((c.x + math.sin(a) * rr, c.y, c.z + math.cos(a) * rr))
            tube("gear_s", teeth, [0.025] * 25, _m("gold_g", _GOLD, p, glow=0.4), segs=6, cap=False, subsurf=0)
        elif kind == "notes":
            nm = glow_mat("note", p["accent"], 1.8)
            ellipsoid("note", c, (0.07, 0.03, 0.055), nm, rot=(0, -20, 0), width=STYLE["outline_w"] * 0.6)
            tube("note_stem", [c + Vector((0.06, 0, 0)), c + Vector((0.06, 0, 0.22))], [0.015, 0.015], nm,
                 subsurf=0, segs=6, width=STYLE["outline_w"] * 0.5)
        elif kind == "snow":
            star("snowflake", tuple(c), 0.07, hex_lin("#E8F6FF"))
        elif kind in ("bubbles", "embers", "wisps"):
            col = {"bubbles": hex_lin("#BFF2FF"), "embers": p["accent"], "wisps": p["accent"]}[kind]
            ellipsoid("bubble", c, (0.06, 0.06, 0.06), glow_mat("bubble", col, 2.0), outline=kind == "bubbles",
                      width=STYLE["outline_w"] * 0.5)
            halo("bubble_glow", tuple(c + Vector((0, -0.05, 0))), 0.18, col, strength=1.2)
        elif kind == "runes":
            # a dark stone tablet with a glowing glyph cut into it
            rot = (0, 0, 12 * k - 20)
            R = _euler(rot)
            box("rune", c, (0.1, 0.03, 0.13), toon("rune_stone", mix(p["body"], (0.05, 0.05, 0.07, 1), 0.5),
                                                    rim=p["accent"], glow=0.2), bevel=0.35, rot=rot)
            gm = glow_mat("rune", p["accent"], 2.2)
            glyphs = [[(-0.04, 0.07), (0.0, -0.07), (0.04, 0.07)], [(0.0, 0.08), (0.0, -0.08), (0.05, -0.03)],
                      [(-0.04, -0.07), (-0.04, 0.07), (0.04, 0.0), (-0.04, 0.0)], [(-0.05, 0.05), (0.05, -0.05)],
                      [(0.04, 0.07), (-0.04, 0.0), (0.04, -0.07)], [(-0.04, 0.06), (0.04, 0.06), (0.0, -0.07)]]
            g = glyphs[k % len(glyphs)]
            pts = [c + R @ Vector((gx, -0.035, gz)) for gx, gz in g]
            tube("rune_glyph", pts, [0.014] * len(pts), gm, segs=6, subsurf=0, outline=False)
            halo("rune_glow", tuple(c + Vector((0, -0.06, 0))), 0.22, p["accent"], strength=0.9)
        elif kind == "moons":
            arc = [(c.x + math.cos(a) * 0.1, c.y, c.z + math.sin(a) * 0.1)
                   for a in (math.radians(60 + 240 * t / 8) for t in range(9))]
            tube("moon", arc, [0.015, 0.03, 0.04, 0.045, 0.045, 0.045, 0.04, 0.03, 0.015],
                 glow_mat("moon", hex_lin("#FFF2B0"), 1.8), segs=8)
        elif kind == "dice":
            box("die", c, (0.07, 0.07, 0.07), _m("die", "#F6F2EA", p), bevel=0.35, rot=rot)
        elif kind == "cards":
            box("card", c, (0.08, 0.008, 0.12), _m("card", "#F6F2EA", p), bevel=0.2, rot=rot)
            ellipsoid("card_pip", (c.x, c.y - 0.03, c.z), (0.03, 0.01, 0.035), toon("pip", p["accent"], glow=0.0),
                      outline=False)
        elif kind == "stars":
            star("star_o", tuple(c), 0.08, mix(p["accent"], (1, 1, 1, 1), 0.3))
        elif kind == "hearts":
            hm = glow_mat("heart", p["accent"], 1.6)
            for s in (-1, 1):
                ellipsoid("heart", (c.x + s * 0.04, c.y, c.z + 0.03), (0.05, 0.03, 0.05), hm, outline=False)
            tube("heart_tip", [c + Vector((0, 0, 0.02)), c + Vector((0, 0, -0.08))], [0.07, 0.0], hm, outline=False,
                 subsurf=1)
        elif kind == "chains":
            # a short broken chain of interlocking oval links
            sm = _m("steel", _STEEL, p, glow=0.5)
            d = Vector((0.45, 0, -0.9)).normalized()  # the chain hangs down-slant
            n = Vector((-d.z, 0, d.x))
            for t in range(5):
                lc = c + Vector((0, 0, 0.2)) + d * (0.11 * t)
                # links alternate: one seen flat (an oval), the next edge-on (a bar), overlapping
                side = n if t % 2 == 0 else Vector((0, 1, 0))
                pts = [lc + d * (math.cos(a) * 0.085) + side * (math.sin(a) * 0.045)
                       for a in (2 * math.pi * k / 16 for k in range(17))]
                tube("link", pts, [0.02] * 17, sm, segs=8, cap=False, subsurf=1, width=STYLE["outline_w"] * 0.6)
        elif kind == "drops":
            dm = glow_mat("drop", hex_lin("#9FE3FF"), 1.4)
            ellipsoid("drop", c, (0.05, 0.05, 0.06), dm, width=STYLE["outline_w"] * 0.5)
            tube("drop_tip", [c + Vector((0, 0, 0.04)), c + Vector((0, 0, 0.13))], [0.045, 0.0], dm,
                 width=STYLE["outline_w"] * 0.5, subsurf=1)
        else:
            raise ValueError(f"unknown orbit {kind}")
    return made


def beard(head_c, r, p):
    x, y, z = head_c
    bm = toon("beard", p.get("beard", hex_lin("#E8E4DC")), rim=p["accent"], glow=0.4)
    path = bezier((x, y - r * 1.12, z - r * 0.68), (x, y - r * 1.3, z - r * 1.15), (x + 0.05, y - r * 1.15, z - r * 1.7), 7)
    tube("beard", path, [0.2, 0.24, 0.23, 0.19, 0.14, 0.08, 0.0], bm, flat=0.5)


def accessories(base, anchors, p, parts):
    """Apply the generic parts. Head pieces are tagged "head" so they turn with the head."""
    col = bpy.data.collections[SPRITE]
    hr, hl = HANDS.get(base, (anchors.get("hand_r"), anchors.get("hand_l")))
    hr = anchors.get("hand_r", hr)
    hl = anchors.get("hand_l", hl)
    if parts.get("reach"):  # hold the props further out and forward, so the body does not hide them
        k = parts["reach"]
        hr, hl = [(h[0] * k, h[1] - 0.25 * (k - 1), h[2]) if h else h for h in (hr, hl)]
    for key, hand, side in (("hold", hr, 1), ("hold_l", hl, -1)):
        if parts.get(key):
            held = set(col.objects)
            prop(parts[key], hand, p, side)
            for ob in set(col.objects) - held:
                ob["held"] = key  # the render check measures how much of it shows
    back = anchors.get("back", (0, 0.4, anchors["center"][2] + 0.25))
    if parts.get("wings"):
        wings(parts["wings"], back, p)
    if parts.get("back"):
        back_piece(parts["back"], back, anchors["center"], p)
    if parts.get("orbit") and not STYLE.get("icon"):
        orbit(parts["orbit"], anchors["center"], p, parts.get("orbit_n", 4), parts.get("orbit_r", 1.0))
    if parts.get("tail") and base != "beast":
        tm = toon("tail", p.get("second", p["body"]), rim=p["accent"])
        _tail(parts["tail"], (back[0], back[1] + 0.1, anchors["center"][2] - 0.35), tm, tm, tm)
    before = set(col.objects)
    top, r = anchors["head_top"], anchors.get("head_r", 0.45)
    if parts.get("horns") and not (base == "undead" and parts["horns"] == "swept"):
        horns(parts["horns"], top, r, toon("horn", p.get("horn", p["metal"]), rim=p["accent"], glow=0.4))
    if parts.get("hat") and not (base == "mage" and parts["hat"] == "witch"):
        hat(parts["hat"], top, r, p)
    if parts.get("ears") and base != "beast":
        ears_m = toon("ears", p.get("second", p["body"]), rim=p["accent"])
        x, y, z = top
        for sgn in (-1, 1):
            k = parts["ears"]
            if k == "tufts":
                path = bezier((x + sgn * r * 0.55, y, z - 0.12), (x + sgn * r * 0.75, y + 0.05, z + 0.1), (x + sgn * r * 0.95, y + 0.1, z + 0.3), 5)
                rad = [0.12, 0.1, 0.07, 0.04, 0.0]
            elif k == "round":
                path = bezier((x + sgn * r * 0.6, y, z - 0.1), (x + sgn * r * 0.85, y, z + 0.05), (x + sgn * r * 0.8, y, z + 0.15), 4)
                rad = [0.1, 0.15, 0.13, 0.0]
            else:
                path = bezier((x + sgn * r * 0.7, y, z - 0.25), (x + sgn * r * 1.2, y, z - 0.15), (x + sgn * r * 1.5, y + 0.05, z + 0.05), 5)
                rad = [0.1, 0.08, 0.06, 0.03, 0.0]
            tube("ear", path, rad, ears_m, flat=0.45)
    if parts.get("beard"):
        hc = anchors.get("head_c", (top[0], top[1], top[2] - r))
        beard(hc, r, p)
    if parts.get("scarf"):
        hx, hy, hz = anchors.get("head_c", (top[0], top[1], top[2] - r))
        sm = toon("scarf", p.get("scarf", p["accent"]), rim=p["accent"], glow=0.3)
        ring("scarf", (hx, hy, hz - r * 0.85), r * 0.62, 0.09, sm, axis="Z", squash=0.85, segs=18)
        tube("scarf_tail", bezier((hx + r * 0.3, hy - r * 0.45, hz - r * 0.9), (hx + r * 0.6, hy - r * 0.3, hz - r * 1.2),
                                  (hx + r * 0.75, hy - r * 0.1, hz - r * 1.55), 5), [0.08, 0.075, 0.07, 0.065, 0.05], sm,
             flat=0.4)
    if parts.get("blindfold"):
        x, y, z = anchors.get("head_c", (top[0], top[1], top[2] - r))
        cloth = toon("cloth", p.get("second", p["accent"]), rim=p["accent"], glow=0.3)
        ez = z + r * 0.02
        band = [(x + math.sin(a) * r * 1.06, y - math.cos(a) * r * 1.1, ez + 0.03 * math.cos(a)) for a in
                (math.radians(-100 + 200 * k / 16) for k in range(17))]
        tube("blindfold", band, [0.085] * 17, cloth, segs=12, flat=0.45, cap=False)
        ink = glow_mat("seer_eye", p["accent"], 1.8)
        eye = [(x + math.sin(a) * 0.13, y - r * 1.2, ez + math.cos(a) * 0.05) for a in
               (2 * math.pi * k / 16 for k in range(17))]
        tube("seer_eye", eye, [0.014] * 17, ink, segs=6, subsurf=0, cap=False, outline=False)
        ellipsoid("seer_pupil", (x, y - r * 1.2, ez), (0.035, 0.01, 0.035), ink, outline=False, subsurf=1)
        kx = x + r * 1.0
        ellipsoid("blindfold_knot", (kx, y + r * 0.2, ez), (0.08, 0.07, 0.07), cloth)
        for dz, dx in ((-0.05, 0.12), (0.03, 0.2)):
            tube("blindfold_tail", bezier((kx, y + r * 0.25, ez), (kx + dx, y + r * 0.35, ez - 0.1 + dz),
                                          (kx + dx * 1.3, y + r * 0.4, ez - 0.35 + dz), 4), [0.05, 0.045, 0.035, 0.02],
                 cloth, flat=0.4)
    for ob in set(col.objects) - before:
        ob["head"] = True


def proportions(anchors, shape):
    """Per-Echo proportions without new geometry: the body scales by width (x, y)
    and height (z) from the ground; everything wholly above the neck is the head,
    which scales by "head" about its centre and rides on the new body top."""
    w, h, hs = shape.get("width", 1.0), shape.get("height", 1.0), shape.get("head", 1.0)
    r = anchors.get("head_r", 0.45)
    top = Vector(anchors["head_top"])
    hc = Vector(anchors.get("head_c", top - Vector((0, 0, r))))
    neck = hc.z - r * 1.0
    new_hc = Vector((hc.x * w, hc.y * w, neck * h + (hc.z - neck) * hs))
    B = Matrix.Diagonal((w, w, h, 1.0))
    H = Matrix.Translation(new_hc) @ Matrix.Scale(hs, 4) @ Matrix.Translation(-hc)
    def heady(ob):
        zmin = min((ob.matrix_world @ Vector(c)).z for c in ob.bound_box)
        return (ob.location.z > neck) if ob.get("halo") else (zmin > neck - 0.02)

    obs = list(bpy.data.collections[SPRITE].objects)
    face_ob = next((o for o in obs if o.name.split(".")[0] == "face"), None)
    face_head = heady(face_ob) if face_ob else None
    for ob in obs:
        # eyes and brows ride with the face, wherever the face sits
        if face_ob is not None and ob.name.split(".")[0] in ("eye", "eye_glow", "eye_small", "brow", "hood_lip"):
            is_head = face_head
        else:
            is_head = heady(ob)
        M = H if is_head else B
        if ob.get("halo"):
            ob.location = M @ ob.location
            k = hs if is_head else (w + h) / 2
            ob.scale = (ob.scale.x * k, ob.scale.y, ob.scale.z * k)
        else:
            ob.matrix_world = M @ ob.matrix_world
    for k, v in list(anchors.items()):
        if k in ("head_top", "head_c"):
            anchors[k] = tuple(H @ Vector(v))
        elif k == "head_r":
            anchors[k] = v * hs
        elif k == "shoulders":
            anchors[k] = [tuple(B @ Vector(q)) for q in v]
        elif k == "waist":
            anchors[k] = (*tuple(B @ Vector(v[:3])), v[3] * w)
        elif isinstance(v, tuple) and len(v) == 3:
            anchors[k] = tuple(B @ Vector(v))


def build(echo, rank, bases):
    p = {k: (hex_lin(v) if isinstance(v, str) else v) for k, v in echo["palette"].items()}
    if STYLE.get("boss"):
        p["accent"] = STYLE["boss_acc"]
    STYLE["fill"] = echo.get("light", {}).get("fill", 0.0)
    # "base" lets the name win over the class: a fox assassin is built as a beast
    base = echo.get("base") or bases[echo["class"]]["builder"]
    parts = echo.get("parts", {})
    anchors = BASES[base](p, parts)
    if "yaw" in parts:  # turn less (or more) than the base does, e.g. to show both wings
        anchors["yaw"] = parts["yaw"]
        anchors["head_yaw"] = min(anchors.get("head_yaw", parts["yaw"]), parts["yaw"])
    accessories(base, anchors, p, parts)
    if echo.get("shape"):
        proportions(anchors, echo["shape"])
    yaw = anchors.pop("yaw", 0)
    head_yaw = anchors.pop("head_yaw", yaw)
    head_c = Vector(anchors.pop("head_c", (0, 0, 0)))
    if yaw:
        R = Matrix.Rotation(math.radians(yaw), 4, "Z")
        # the head travels with the body but only turns head_yaw itself
        H = (Matrix.Translation(R @ head_c) @ Matrix.Rotation(math.radians(head_yaw), 4, "Z")
             @ Matrix.Translation(-head_c))
        for ob in bpy.data.collections[SPRITE].objects:
            M = H if ob.get("head") else R
            if ob.get("halo"):
                ob.location = M @ ob.location
            else:
                ob.matrix_world = M @ ob.matrix_world
        for k, v in anchors.items():
            if k == "shoulders":
                anchors[k] = [tuple(R @ Vector(q)) for q in v]
            elif k == "waist":
                anchors[k] = (*tuple(R @ Vector(v[:3])), v[3])
            elif isinstance(v, tuple) and len(v) == 3:
                anchors[k] = tuple(R @ Vector(v))
    rank_parts(anchors, rank, p)
    STYLE["_anchors"] = anchors


# ---------------------------------------------------------------- bosses
#
# A boss is the hostile form of the Echo it turns into (bosses.json shadowId):
# same base and parts, but darker and heavier, glaring red eyes, a jagged dark
# corona behind it, embers instead of sparkles and a dark red aura. Boss rank
# (A, S) adds spikes to the corona, a jagged crown and a stronger aura.

BOSS_EYE = "#FF3A1E"
BOSS_HEAT = "#FF2A3A"


def _bounds():
    xs, zs = [], []
    for ob in bpy.data.collections[SPRITE].objects:
        if ob.get("halo") or ob.type != "MESH":
            continue
        for c in ob.bound_box:
            w = ob.matrix_world @ Vector(c)
            xs.append(w.x)
            zs.append(w.z)
    return min(xs), max(xs), min(zs), max(zs)


def menace_aura(n, length, color, seed, canvas):
    """Dark red smoke behind the figure with irregular dark thorns breaking out of it.
    n thorns of up to `length` (share of the figure's half size); both grow with rank.
    canvas = (x, z, half, dzdy): the framed canvas in world units on the y = 0 plane, and how its
    centre shifts in z per unit of depth, so nothing is cut off."""
    import random
    rnd = random.Random(seed)
    x0, x1, z0, z1 = _bounds()
    cx, cz = (x0 + x1) / 2, (z0 + z1) / 2
    rx, rz = (x1 - x0) / 2, (z1 - z0) / 2
    R = max(rx, rz)
    kx, kz0, half, dzdy = canvas
    H = half * 0.92

    def room(px, pz, a_cos, a_sin, y=1.2):
        kz = kz0 + dzdy * y
        """Distance from (px, pz) along the direction to the canvas margin."""
        tx = ((kx + H) - px) / a_cos if a_cos > 1e-3 else ((kx - H) - px) / a_cos if a_cos < -1e-3 else 1e9
        tz = ((kz + H) - pz) / a_sin if a_sin > 1e-3 else ((kz - H) - pz) / a_sin if a_sin < -1e-3 else 1e9
        return min(tx, tz)
    if not STYLE.get("icon"):
        # smoke: a lumpy ring of soft puffs around a dark core, darker inside, redder out
        def fit(px, pz, size, falloff, y=1.65):  # shrink a puff until its visible glow stays on the canvas
            kz = kz0 + dzdy * y
            reach = 1 - 0.02 ** (1 / falloff)  # puffs overlap and their alpha adds up: stay well clear
            gap = min(kx + H - px, px - (kx - H), kz + H - pz, pz - (kz - H))
            return max(0.05, min(size, gap / reach))
        halo("smoke_core", (cx, 1.7, cz), fit(cx, cz, R * 1.1, 1.3), hex_lin("#5A0814"), strength=2.0, falloff=1.3)
        for k in range(11):
            a = 2 * math.pi * (k + rnd.uniform(-0.3, 0.3)) / 11
            d = rnd.uniform(0.6, 0.85)
            px, pz = cx + math.cos(a) * rx * d, cz + math.sin(a) * rz * d
            halo("smoke", (px, 1.6 + 0.01 * k, pz), fit(px, pz, R * rnd.uniform(0.4, 0.58), 1.5),
                 hex_lin(rnd.choice(("#A0142A", "#7A0E1E", "#C01E30"))), strength=rnd.uniform(1.4, 2.0), falloff=1.5)
    mat = toon("thorn", (0.012, 0.006, 0.01, 1.0), rim=hex_lin(BOSS_HEAT), rim_strength=1.6, glow=0.0, noise=0.2,
               lit=0.12, top=0.15, gloss=0.5)
    # thorns fan over the top and sides, never straight down, at uneven angles and lengths
    span = 250.0
    for k in range(n):
        a = math.radians(90 - span / 2 + span * (k + 0.5) / n + rnd.uniform(-0.35, 0.35) * span / n)
        c, sn = math.cos(a), math.sin(a)
        start = 0.75 / math.hypot(c / rx, sn / rz)  # just inside the silhouette's ellipse
        reach = room(cx + c * start, cz + sn * start, c, sn) - R * 0.06  # room for the tip's width
        ln = min(R * length * rnd.uniform(0.6, 1.0), reach)
        if ln < R * 0.12:
            continue
        bend = rnd.uniform(-0.25, 0.25)
        p0 = Vector((cx + c * start, 1.2, cz + sn * start))
        tip = Vector((cx + c * (start + ln), 1.2, cz + sn * (start + ln)))
        mid = (p0 + tip) / 2 + Vector((-sn, 0, c)) * ln * bend
        w = R * rnd.uniform(0.09, 0.13)
        ob = tube("thorn", bezier(p0, mid, tip, 6), [w, w * 0.8, w * 0.55, w * 0.32, w * 0.14, 0.0], mat, segs=10,
                  flat=0.6, subsurf=1)
        ob["frame"] = False


def dark_crown(top, color, heat):
    x, y, z = top
    mat = toon("dark_crown", color, rim=heat, rim_strength=1.2, glow=0.3)
    cr = 0.34
    ring = [(x + math.sin(a) * cr, y - math.cos(a) * cr * 0.55, z + 0.08) for a in (2 * math.pi * k / 24 for k in range(25))]
    tube("crown_band", ring, [0.055] * 25, mat, segs=10, cap=False)
    for k in range(7):
        a = math.radians(-75 + k * 25)
        bx, by = x + math.sin(a) * cr, y - math.cos(a) * cr * 0.55
        h = 0.42 - abs(k - 3) * 0.07
        tube("crown_spike", [(bx, by, z + 0.08), (bx + math.sin(a) * 0.08, by, z + 0.08 + h)], [0.07, 0.0], mat,
             subsurf=1)


def build_boss(echo, brank, bases):
    """Build the Echo it comes from, in its hostile form."""
    pal = dict(echo["palette"])
    p_heat = hex_lin(BOSS_HEAT)
    e = dict(echo)
    # darker, heavier body; rim and gems run hot
    for k in ("body", "second", "metal", "pattern"):
        if k in pal:
            pal[k] = mix(hex_lin(pal[k]), (0.0, 0.0, 0.0, 1.0), brank["dark"])
    acc = mix(hex_lin(pal["accent"]), p_heat, 0.55)
    e["palette"] = {k: v for k, v in pal.items()}
    shape = dict(echo.get("shape", {}))
    for k, v in brank["shape"].items():
        shape[k] = shape.get(k, 1.0) * v
    e["shape"] = shape
    STYLE["boss"] = True
    STYLE["boss_eye"] = hex_lin(BOSS_EYE)
    STYLE["boss_acc"] = acc
    try:
        build(e, brank, bases)
    finally:
        STYLE["boss"] = False
    anchors = STYLE.pop("_anchors")
    dark = mix(hex_lin(echo["palette"]["body"]), (0.0, 0.0, 0.0, 1.0), 0.85)
    if brank.get("dark_crown"):
        dark_crown(anchors["head_top"], dark, acc)
    STYLE["_menace"] = (brank["thorns"], brank["thorn_len"], dark, echo["id"])  # added once framed
