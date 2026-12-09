"""Render de estudio para NITA con Blender (Cycles).
Uso: python3 render.py <config.json>
config: {"parts":[{"file":..,"mat":..,"z":..,"scale":..,"center":true,"rotx":0}], "out":..., "lit":true,
         "frames":1, "res":[w,h], "samples":64, "bg":"#F2E6DA", "light_z":.., "glow":"#ffd9a8", "cam_h":..}"""
import bpy, json, sys, math, mathutils
cfg = json.load(open(sys.argv[1]))

def hex2lin(h, a=1.0):
    h = h.lstrip("#"); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return (*c, a)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = cfg.get("samples", 64)
sc.cycles.use_denoising = True
sc.cycles.max_bounces = 8; sc.cycles.transmission_bounces = 8; sc.cycles.diffuse_bounces = 3
sc.render.resolution_x, sc.render.resolution_y = cfg.get("res", [900, 1200])
sc.render.film_transparent = False
sc.view_settings.view_transform = "AgX"
sc.view_settings.look = cfg.get("look", "AgX - Medium High Contrast")
sc.render.image_settings.file_format = "PNG"

# ---------- materiales ----------
def mat(name, kind, color):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = hex2lin(color)
    if kind == "shade":       # PETG / PLA traslúcido: deja pasar la luz
        b.inputs["Roughness"].default_value = .38
        b.inputs["Subsurface Weight"].default_value = 1.0
        b.inputs["Subsurface Radius"].default_value = (6, 6, 6)
        b.inputs["Subsurface Scale"].default_value = cfg.get("sss", 1.2)
        b.inputs["Transmission Weight"].default_value = cfg.get("trans", .35)
        b.inputs["Coat Weight"].default_value = .15
    elif kind == "matte":     # PLA mate
        b.inputs["Roughness"].default_value = .55
        b.inputs["Specular IOR Level"].default_value = .35
    if cfg.get("layer", .2) and kind in ("shade","matte"):
        nt = m.node_tree; tc = nt.nodes.new("ShaderNodeTexCoord"); wv = nt.nodes.new("ShaderNodeTexWave")
        wv.wave_type = "BANDS"; wv.bands_direction = "Z"; wv.inputs["Scale"].default_value = .314 / cfg.get("layer", .2)
        wv.inputs["Distortion"].default_value = .6; wv.inputs["Detail"].default_value = 1
        ns = nt.nodes.new("ShaderNodeTexNoise"); ns.inputs["Scale"].default_value = .8
        mx = nt.nodes.new("ShaderNodeMath"); mx.operation = "MULTIPLY_ADD"; mx.inputs[1].default_value = .15
        nt.links.new(tc.outputs["Object"], wv.inputs["Vector"]); nt.links.new(tc.outputs["Object"], ns.inputs["Vector"])
        nt.links.new(ns.outputs["Fac"], mx.inputs[0]); nt.links.new(wv.outputs["Fac"], mx.inputs[2])
        bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = cfg.get("layer_str", .35); bp.inputs["Distance"].default_value = .02
        nt.links.new(mx.outputs[0], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    elif kind == "gloss":
        b.inputs["Roughness"].default_value = .22
        b.inputs["Coat Weight"].default_value = .4
    return m

objs = []
for p in cfg["parts"]:
    bpy.ops.wm.stl_import(filepath=p["file"])
    o = bpy.context.selected_objects[0]
    s = p.get("scale", .001)
    o.scale = (s, s, s)
    if p.get("rotx"): o.rotation_euler[0] = math.radians(p["rotx"])
    if p.get("rotz"): o.rotation_euler[2] = math.radians(p["rotz"])
    bpy.context.view_layer.update()
    # centrar en XY y apoyar en z indicado (en metros)
    bb = [o.matrix_world @ mathutils.Vector(v) for v in o.bound_box]
    cx = (min(v.x for v in bb) + max(v.x for v in bb)) / 2; cy = (min(v.y for v in bb) + max(v.y for v in bb)) / 2
    mz = min(v.z for v in bb)
    o.location.x -= cx; o.location.y -= cy; o.location.z += p.get("z", 0) - mz
    o.location.x += p.get("x", 0); o.location.y += p.get("y", 0)
    bpy.ops.object.shade_auto_smooth(angle=math.radians(p.get("smooth", 35))) if hasattr(bpy.ops.object, "shade_auto_smooth") else None
    o.data.materials.append(mat(o.name + "_m", p.get("mat", "matte"), p.get("color", "#ffffff")))
    objs.append(o)

bpy.context.view_layer.update()
allbb = [o.matrix_world @ mathutils.Vector(v) for o in objs for v in o.bound_box]
H = max(v.z for v in allbb); W = max(max(abs(v.x), abs(v.y)) for v in allbb) * 2

# pivote para girar 360°
piv = bpy.data.objects.new("pivot", None); sc.collection.objects.link(piv)
for o in objs: o.parent = piv

# ---------- estudio: fondo infinito ----------
bpy.ops.mesh.primitive_plane_add(size=1)
bg = bpy.context.active_object; bg.scale = (8, 8, 1)
bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.object.mode_set(mode="OBJECT")
# curva: agregamos una pared con un borde redondeado (cyclorama)
import bmesh
me = bpy.data.meshes.new("cyc"); bm = bmesh.new()
R = 1.2; D = 4
prof = []
for i in range(0, 13):
    a = math.radians(-90 + i * 7.5)
    prof.append((R + R * math.cos(a + math.pi / 2) * -1 if False else 0, 0))
# perfil: piso desde y=-D hasta y=0, curva de radio R, pared hasta z=4
pts = [(y, 0.0) for y in [-D, -2, -1, -.5, 0]]
for i in range(1, 12):
    a = math.radians(i * 90 / 12)
    pts.append((R * math.sin(a), R - R * math.cos(a)))
pts += [(R, R + z) for z in [0, 1, 2, 3]]
vs = []
for x in (-6, 6):
    vs.append([bm.verts.new((x, y + 1.6, z)) for y, z in pts])
for i in range(len(pts) - 1):
    bm.faces.new((vs[0][i], vs[0][i + 1], vs[1][i + 1], vs[1][i]))
bm.to_mesh(me); bm.free()
bpy.data.objects.remove(bg)
cyc = bpy.data.objects.new("cyc", me); sc.collection.objects.link(cyc)
for f in cyc.data.polygons: f.use_smooth = True
cm = bpy.data.materials.new("bg"); cm.use_nodes = True
cb = cm.node_tree.nodes["Principled BSDF"]; cb.inputs["Base Color"].default_value = hex2lin(cfg.get("bg", "#F2E6DA")); cb.inputs["Roughness"].default_value = .85
cyc.data.materials.append(cm)


# ---------- set realista: mesa de yeso + pared ----------
if cfg.get("set") == "table":
    bpy.data.objects.remove(cyc)
    def surf(name, color, rough, bump, scale):
        m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
        b.inputs["Base Color"].default_value = hex2lin(color); b.inputs["Roughness"].default_value = rough
        ns = nt.nodes.new("ShaderNodeTexNoise"); ns.inputs["Scale"].default_value = scale; ns.inputs["Detail"].default_value = 8
        bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump
        nt.links.new(ns.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
        cr = nt.nodes.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color = [x*.93 for x in hex2lin(color)[:3]]+[1]; cr.color_ramp.elements[1].color = hex2lin(color)
        nt.links.new(ns.outputs["Fac"], cr.inputs["Fac"]); nt.links.new(cr.outputs["Color"], b.inputs["Base Color"])
        return m
    th = .045 * (H / .26)
    bpy.ops.mesh.primitive_cube_add(size=1); tb = bpy.context.active_object
    tb.scale = (3 * H / .26 * .5, 3.0 * H / .26 * .5, th); tb.location = (0, -.05 * H / .26, -th / 2)
    bv = tb.modifiers.new("bv", "BEVEL"); bv.width = th * .35; bv.segments = 8
    bpy.ops.object.shade_smooth(); tb.data.materials.append(surf("table", cfg.get("table", "#EFE3D3"), .7, .08, 60))
    bpy.ops.mesh.primitive_plane_add(size=1); wl = bpy.context.active_object
    wl.scale = (8 * H, 4 * H, 1); wl.rotation_euler = (math.radians(90), 0, 0); wl.location = (0, .55 * H / .26 * 1.3, 1.5 * H)
    wl.data.materials.append(surf("wall", cfg.get("bg", "#E9C9C9"), .9, .05, 25))
    bpy.ops.mesh.primitive_plane_add(size=1); fl = bpy.context.active_object; fl.scale = (20 * H, 20 * H, 1); fl.location = (0, 0, -1.2 * H)
    fl.data.materials.append(surf("floor", "#7a5a55", .8, .02, 10))
    if cfg.get("cable", True):  # cable de la lámpara
        cu = bpy.data.curves.new("cable", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = .0028 * (1 if H < .5 else 1.2); cu.bevel_resolution = 6
        sp = cu.splines.new("BEZIER"); P = cfg.get("cable_pts", [[.03, .02, .006], [.12, .08, .003], [.22, .02, .003], [.34, .12, .003], [.5, .3, .003]])
        sp.bezier_points.add(len(P) - 1)
        for bpt, (x, y, z) in zip(sp.bezier_points, P):
            bpt.co = (x * H / .26, y * H / .26, z); bpt.handle_left_type = bpt.handle_right_type = "AUTO"
        co_ = bpy.data.objects.new("cable", cu); sc.collection.objects.link(co_)
        cm2 = bpy.data.materials.new("cable"); cm2.use_nodes = True; cb2 = cm2.node_tree.nodes["Principled BSDF"]
        cb2.inputs["Base Color"].default_value = hex2lin(cfg.get("cable_color", "#f2eee8")); cb2.inputs["Roughness"].default_value = .45
        cu.materials.append(cm2)

# ---------- luces ----------
lit = cfg.get("lit", True)
amb = cfg.get("ambient", .45 if lit else 1.0)
def area(name, loc, size, energy, color="#ffffff", target=(0, 0, H * .45)):
    l = bpy.data.lights.new(name, "AREA"); l.size = size; l.energy = energy; l.color = hex2lin(color)[:3]
    o = bpy.data.objects.new(name, l); sc.collection.objects.link(o); o.location = loc
    d = mathutils.Vector(target) - mathutils.Vector(loc); o.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    return o
k = H / .3
area("key", (-1.1 * k, -1.2 * k, 1.1 * k), 1.6 * k, 260 * k * k * amb, "#fff3e6")
area("fill", (1.4 * k, -.9 * k, .6 * k), 2.2 * k, 90 * k * k * amb, "#ffe9f2")
area("rim", (.3 * k, 1.4 * k, 1.3 * k), 1.0 * k, 160 * k * k * amb, "#ffffff")
if cfg.get("set") == "table":
    area("window", (-2.2 * k, .2 * k, 1.4 * k), 2.5 * k, 420 * k * k * amb, "#fff1df", target=(.6 * k, 1.2 * k, .3 * k))
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = hex2lin(cfg.get("bg", "#F2E6DA"))
w.node_tree.nodes["Background"].inputs[1].default_value = .25 * amb

if lit:  # bombita dentro de la pantalla
    l = bpy.data.lights.new("bulb", "POINT"); l.energy = cfg.get("bulb_w", 25); l.shadow_soft_size = .02
    l.color = hex2lin(cfg.get("glow", "#ffd9a8"))[:3]
    o = bpy.data.objects.new("bulb", l); sc.collection.objects.link(o); o.location = (0, 0, cfg.get("light_z", H * .55)); o.parent = piv

# ---------- cámara ----------
cam = bpy.data.cameras.new("cam"); cam.lens = cfg.get("lens", 85)
co = bpy.data.objects.new("cam", cam); sc.collection.objects.link(co); sc.camera = co
aspect = sc.render.resolution_x / sc.render.resolution_y
fit = max(H, W / aspect) * cfg.get("pad", 1.45)
dist = fit / (2 * math.tan(cam.angle_y / 2)) if aspect < 1 else fit / (2 * math.tan(cam.angle / 2))
dist = (max(H, W / aspect) * cfg.get("pad", 1.45)) / (36 / cam.lens) if aspect < 1 else (max(H * aspect, W) * cfg.get("pad", 1.45)) / (36 / cam.lens)
elev = math.radians(cfg.get("elev", 12))
tgt = mathutils.Vector((0, 0, H * cfg.get("tgt", .46)))
co.location = tgt + mathutils.Vector((0, -dist * math.cos(elev), dist * math.sin(elev)))
co.rotation_euler = (tgt - co.location).to_track_quat("-Z", "Y").to_euler()
cam.dof.use_dof = True; cam.dof.focus_distance = (tgt - co.location).length; cam.dof.aperture_fstop = cfg.get("fstop", 5.6)

# ---------- render ----------
n = cfg.get("frames", 1); start = math.radians(cfg.get("start", 0))
for i in range(n):
    piv.rotation_euler[2] = start + 2 * math.pi * i / n
    sc.render.filepath = cfg["out"] if n == 1 else cfg["out"].replace(".png", f"_{i:03d}.png")
    bpy.ops.render.render(write_still=True)
print("H", H, "W", W)
