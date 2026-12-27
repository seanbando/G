"""Photoreal case desk, rendered with Blender (bpy) in the cloud from CC0 assets.

Assets (saylo/assets/3d): Poly Haven wood_table_worn (photoscanned), desk_lamp_arm_01 model,
reading_room HDRI; ambientCG Paper001 for paper fibre. Documents are image textures, so the real
letter scans drop straight in (DOCS below).

Usage: python3 desk_3d.py <out.png> [--res 1920x1080] [--samples 96]
"""
import math
import os
import sys

import bpy

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.abspath(os.path.join(HERE, "..", "..", "..", "assets", "3d"))
LET = os.path.join(HERE, "..", "media", "letters")
DOCS = [  # (image, width m, height m, x, y, rot deg)  real scans from zodiackiller.com
    (os.path.join(LET, "73169chronicleenvelope.png"), 0.24, 0.126, 0.21, 0.12, 12),
    (os.path.join(LET, "73169chroniclepage1.png"), 0.20, 0.31, 0.0, -0.02, -5),
]
FIBRE = {}  # photocopies are pure white: full multiply with real paper fibre
out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "desk_3d.png")
res = "1920x1080"
samples = 96
if "--res" in sys.argv:
    res = sys.argv[sys.argv.index("--res") + 1]
if "--samples" in sys.argv:
    samples = int(sys.argv[sys.argv.index("--samples") + 1])

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = samples
sc.cycles.use_denoising = True
w, h = map(int, res.split("x"))
sc.render.resolution_x, sc.render.resolution_y = w, h
sc.view_settings.view_transform = "AgX"
sc.view_settings.look = "AgX - Medium High Contrast"


def img(path, nodes, colorspace="sRGB"):
    n = nodes.new("ShaderNodeTexImage")
    n.image = bpy.data.images.load(path)
    n.image.colorspace_settings.name = colorspace
    return n


# world: dim HDRI so the room reads as a dark office
world = bpy.data.worlds.new("W")
sc.world = world
world.use_nodes = True
wn = world.node_tree.nodes
env = wn.new("ShaderNodeTexEnvironment")
env.image = bpy.data.images.load(os.path.join(ASSETS, "hdri", "reading_room_1k.hdr"))
bg = wn["Background"]
bg.inputs["Strength"].default_value = 0.08
world.node_tree.links.new(env.outputs["Color"], bg.inputs["Color"])

# desk top: photoscanned worn wood
bpy.ops.mesh.primitive_plane_add(size=1)
desk = bpy.context.active_object
desk.scale = (1.6, 1.0, 1)
m = bpy.data.materials.new("Wood")
m.use_nodes = True
nt, L = m.node_tree.nodes, m.node_tree.links
bsdf = nt["Principled BSDF"]
tc, mp = nt.new("ShaderNodeTexCoord"), nt.new("ShaderNodeMapping")
mp.inputs["Scale"].default_value = (1.6, 1.0, 1)
L.new(tc.outputs["UV"], mp.inputs["Vector"])
d = img(os.path.join(ASSETS, "wood", "wood_table_worn_diff_2k.jpg"), nt)
r = img(os.path.join(ASSETS, "wood", "wood_table_worn_rough_2k.jpg"), nt, "Non-Color")
n = img(os.path.join(ASSETS, "wood", "wood_table_worn_nor_gl_2k.jpg"), nt, "Non-Color")
nm = nt.new("ShaderNodeNormalMap")
for t in (d, r, n):
    L.new(mp.outputs["Vector"], t.inputs["Vector"])
L.new(d.outputs["Color"], bsdf.inputs["Base Color"])
L.new(r.outputs["Color"], bsdf.inputs["Roughness"])
L.new(n.outputs["Color"], nm.inputs["Color"])
L.new(nm.outputs["Normal"], bsdf.inputs["Normal"])
desk.data.materials.append(m)

# documents: image texture multiplied by real paper fibre
paper_col = os.path.join(ASSETS, "paper", "Paper001_2K-JPG_Color.jpg")
paper_nrm = os.path.join(ASSETS, "paper", "Paper001_2K-JPG_NormalGL.jpg")
for i, (path, pw, ph, x, y, rot) in enumerate(DOCS):
    bpy.ops.mesh.primitive_plane_add(size=1, location=(x, y, 0.0006 + i * 0.0004))
    p = bpy.context.active_object
    p.scale = (pw, ph, 1)
    p.rotation_euler[2] = math.radians(rot)
    mat = bpy.data.materials.new(f"Doc{i}")
    mat.use_nodes = True
    nt, L = mat.node_tree.nodes, mat.node_tree.links
    b = nt["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.85
    doc = img(path, nt)
    fib = img(paper_col, nt)
    mix = nt.new("ShaderNodeMix")
    mix.data_type, mix.blend_type = "RGBA", "MULTIPLY"
    mix.inputs["Factor"].default_value = FIBRE.get(os.path.basename(path), 1.0)
    L.new(doc.outputs["Color"], mix.inputs["A"])
    L.new(fib.outputs["Color"], mix.inputs["B"])
    L.new(mix.outputs["Result"], b.inputs["Base Color"])
    nn = img(paper_nrm, nt, "Non-Color")
    nmap = nt.new("ShaderNodeNormalMap")
    nmap.inputs["Strength"].default_value = 0.4
    L.new(nn.outputs["Color"], nmap.inputs["Color"])
    L.new(nmap.outputs["Normal"], b.inputs["Normal"])
    p.data.materials.append(mat)

# desk lamp model (real-world scale), back left
bpy.ops.import_scene.gltf(filepath=os.path.join(ASSETS, "lamp", "desk_lamp_arm_01_1k.gltf"))
lamp_objs = [o for o in bpy.context.selected_objects]
root = [o for o in lamp_objs if o.parent is None]
for o in root:
    o.location = (-0.42, 0.30, 0)
    o.rotation_euler[2] = math.radians(-35)

# key light: warm spot from the lamp's direction, tight pool on the documents
bpy.ops.object.light_add(type="SPOT", location=(-0.30, 0.22, 0.55))
spot = bpy.context.active_object
spot.data.energy = 45
spot.data.color = (1.0, 0.72, 0.42)
spot.data.spot_size = math.radians(60)
spot.data.spot_blend = 0.6
spot.data.shadow_soft_size = 0.05
tgt = bpy.data.objects.new("T", None)
sc.collection.objects.link(tgt)
tgt.location = (0.04, 0.0, 0)
c = spot.constraints.new("TRACK_TO")
c.target, c.track_axis, c.up_axis = tgt, "TRACK_NEGATIVE_Z", "UP_Y"
# faint cool fill from the "window"
bpy.ops.object.light_add(type="AREA", location=(0.9, -0.6, 0.9))
fill = bpy.context.active_object
fill.data.energy, fill.data.size, fill.data.color = 12, 1.2, (0.6, 0.75, 0.9)
fc = fill.constraints.new("TRACK_TO")
fc.target, fc.track_axis, fc.up_axis = tgt, "TRACK_NEGATIVE_Z", "UP_Y"

# camera: 45 degrees down, 50mm, shallow depth of field on the front envelope
bpy.ops.object.camera_add(location=(0.10, -0.52, 0.46))
cam = bpy.context.active_object
cam.data.lens = 50
cam.data.dof.use_dof = True
cam.data.dof.focus_object = tgt
cam.data.dof.aperture_fstop = 2.2
cc = cam.constraints.new("TRACK_TO")
cc.target, cc.track_axis, cc.up_axis = tgt, "TRACK_NEGATIVE_Z", "UP_Y"
sc.camera = cam

sc.render.filepath = out
bpy.ops.render.render(write_still=True)
print("wrote", out)
