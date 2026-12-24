"""Tenting stand for the Keebart Corne Choc Pro (3x6, wired), left and right half. Units: mm.

Four posts carry the keyboard's own rubber feet; thin walls that follow the case outline tie
them together. A lip along the outer edge (Tab / Shift / Esc column) and round the front outer
corner stops the half sliding down. The back and the inner edge stay open: the USB-C plugs are
there, and it is where the aluminium case is 3.1 mm bigger than the plastic one, so one stand
fits both. No magnets, no supports.

Keyboard frame, LEFT half seen from above:
    u   0 at the outer edge, growing towards the other half
    v   0 at the tip of the thumb cluster, growing away from you
    w   0 on the plane the rubber feet stand on, growing upwards
The stand is drawn flat in (u, v), pulled down along -w, tilted and cut off at the desk. The
right stand is its mirror image.

    python generate_corne_choc_pro_stand.py            # writes ../../models/corne_choc_pro_stand_*

Needs numpy, manifold3d and trimesh (no CadQuery).
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np
import trimesh
from manifold3d import CrossSection, JoinType, Manifold, Mesh, OpType

ROOT = Path(__file__).resolve().parents[2]
PREFIX = "corne_choc_pro_stand"

TILT = 20.0                     # degrees, inner edge up
H0 = 3.0                        # height of the foot plane above the desk at u = 0
WALL = 3.0
INSET = 1.0                     # the walls stay this far inside the edge of the case
FAR = 90.0                      # nothing reaches further back than this
FAR_WALL = (78.0, 81.0)         # set back between the posts, so two stands nest on one plate
POST_R = 9.5
POSTS = [(8.8, 37.2), (8.8, 83.5), (122.4, 10.6), (131.35, 83.5)]    # between both cases' feet
LIP_GAP, LIP_T, LIP_H, LIP_BEVEL = 0.8, 3.0, 7.0, 1.0
FILLET, CORNER = 4.0, 2.5       # inside and outside corners of the plan
BUMPER_D, BUMPER_DEPTH = 10.6, 0.8                      # recesses for optional stick-on feet
RAIL, HEAD, ROOF = 5.0, 7.5, 40.0                       # window: bottom rail, material above, roof angle from vertical
FAR_WINDOWS = [(43.5, 9.0), (59.5, 12.5), (78.0, 13.0), (96.5, 13.0), (115.0, 13.0)]    # x at the rail, width
NEAR_WINDOWS = [(43.5, 9.0), (85.0, 13.0), (103.5, 13.0)]
SIDE_WINDOWS = [(39.5, 17.5), (63.5, 17.5)]             # v, width

# Both stands on a 180 x 180 mm bed (Bambu A1 mini), each turned by 180 degrees: front left
# corner of its bounding box. Leaves X156-180 / Y152-180 free, where the printer checks the
# nozzle for blobs.
PLATE = {"right": (4.8, 3.5), "left": (22.3, 86.15)}

# Measured from Keebart's own (illustrative) 3D models; their published size is 139 x 98 mm.
# `under`: underside of the case above the foot plane. Ports: middle of the USB-C opening.
CASES = {
    "plastic": dict(
        under=1.5, thick=8.4, feet=[(129.95, 82.21), (121.33, 10.65), (8.6, 82.21), (8.6, 37.06)],
        back_port=(128.43, 5.85), inner_port=(34.83, 5.85),
        outline=[[125, 0], [126, 0.6], [126.5, 1.1], [138.4, 27.8], [138.5, 28.6], [138.5, 88.6], [138.2, 89.7], [137.5, 90.4],
                 [137, 90.7], [119.5, 90.8], [119.2, 91.9], [118.6, 92.7], [117.9, 93], [100.5, 93.1], [100.2, 94.3], [99.5, 95.1],
                 [98.3, 95.5], [81.4, 95.5], [81.1, 96.7], [80.8, 97.1], [79.8, 97.8], [59.1, 97.9], [58, 97.4], [57.3, 96.3],
                 [57.1, 95.5], [40.2, 95.5], [39.2, 95.2], [38.5, 94.5], [38.2, 93.9], [38.1, 90.8], [2.1, 90.8], [1.1, 90.4],
                 [0.3, 89.6], [0, 88.6], [0, 30.4], [0.15, 29.65], [0.6, 29], [1.25, 28.55], [2, 28.4], [58.2, 28.4], [67.2, 12.8],
                 [68, 12], [68.7, 11.8], [106.3, 7.9], [123.8, 0.1]]),
    "aluminium": dict(
        under=1.0, thick=9.0, feet=[(132.75, 84.88), (123.54, 10.54), (9.0, 84.88), (9.0, 37.33)],
        back_port=(130.03, 6.23), inner_port=(36.34, 6.23),
        outline=[[126.2, 0], [127.5, 0.3], [128.6, 0.9], [129.5, 1.9], [141.5, 29], [141.7, 30.4], [141.3, 32.5], [141.3, 39.9],
                 [141.7, 42.2], [141.7, 90], [141.4, 91.3], [140.7, 92.4], [139.8, 93.3], [138.5, 93.8], [136, 93.9], [134, 93.5],
                 [126.5, 93.4], [124.2, 93.9], [122.3, 93.9], [120.9, 95.5], [119.1, 96.2], [103.2, 96.3], [101.8, 97.9],
                 [100.1, 98.6], [84.2, 98.6], [83.5, 99.7], [81.3, 100.9], [60.1, 100.8], [59, 100.3], [57.5, 98.6], [41.6, 98.6],
                 [40.4, 98.2], [39.3, 97.4], [38.5, 96.4], [38.1, 93.9], [3.9, 93.9], [2.6, 93.6], [1.5, 92.9], [0.6, 91.9],
                 [0.1, 90.7], [0.1, 31.9], [0.5, 30.6], [1.2, 29.6], [2.3, 28.8], [3.5, 28.4], [58.9, 28.3], [67.6, 13.2],
                 [68.6, 12.3], [69.8, 11.8], [107.5, 7.8], [124.6, 0.2]]),
}
FOOT_D = 10.0

T, S, C = (f(math.radians(TILT)) for f in (math.tan, math.sin, math.cos))


# ------------------------------------------------------------------ 2D and 3D helpers

def outline(case):
    cs = CrossSection([CASES[case]["outline"]])
    return cs if cs.area() > 0 else CrossSection([CASES[case]["outline"][::-1]])


def rect(u0, v0, u1, v1):
    return CrossSection.square((u1 - u0, v1 - v0)).translate((u0, v0))


def grow(cs, d, seg=64):
    return cs.offset(d, JoinType.Round, 2.0, seg)


def rounded(cs, r):
    """Round the outside corners."""
    return grow(grow(cs, -r), r)


def filleted(cs, r):
    """Round the inside corners."""
    return grow(grow(cs, r), -r)


def prism(cs, w0, w1):
    return cs.extrude(w1 - w0).translate((0, 0, w0))


def bevelled(cs, w0, w1, c):
    """Prism whose top edge is bevelled by c: a slimmer prism swept with a cone."""
    core = prism(grow(cs, -c, 32).simplify(0.02), w0, w1 - c)
    return core.minkowski_sum(Manifold.cylinder(c, c, 0.0, 24)).simplify(0.002)


def tilt(m):
    """Keyboard frame -> desk frame (x away from the outer edge, y = v, z up)."""
    return m.rotate((0, -TILT, 0)).translate((0, 0, H0))


def untilt(m):
    return m.translate((0, 0, -H0)).rotate((0, TILT, 0))


def solid(mesh):
    return Manifold(Mesh(mesh.vertices.astype(np.float32), mesh.faces.astype(np.uint32)))


# ------------------------------------------------------------------ the stand

def plan():
    case = outline("plastic")                                                # the smaller case
    inside = rounded(grow(case, -INSET) ^ rect(-10, -10, 200, FAR), CORNER)
    ring = (inside - grow(case, -INSET - WALL)) ^ rect(-10, -10, 200, FAR_WALL[0] + 1)
    ring += rect(POSTS[1][0], FAR_WALL[0], POSTS[3][0], FAR_WALL[1])
    for u, v in POSTS:
        ring += CrossSection.circle(POST_R, 96).translate((u, v)) ^ inside

    zone = rect(-10, 15, 2.5, 87.5) + rect(-10, 15, 26, 34)                  # outer edge, front outer corner
    outer = grow(case, LIP_GAP + LIP_T)
    room = grow(case, LIP_GAP) + rect(-LIP_GAP, 28.4 - LIP_GAP, 4, 34)       # square inside corner: the
    lip = rounded((outer - room) ^ zone, 1.0)                                # case meets the straight edges first
    under = rounded((outer - grow(case, -INSET - WALL)) ^ zone, 1.4) + lip
    body = filleted(ring + under, FILLET) ^ (inside + (outer ^ (zone + inside)))
    return body.simplify(1e-3), lip.simplify(1e-3)


def window_along_u(xc, width):
    """(x, z) profile: sides lean with the posts, both roof slopes carry themselves."""
    roof = width / 2 / math.tan(math.radians(ROOF))
    apex = (H0 + T * xc + T * T * (roof + RAIL) - HEAD) / (1 + T * T)        # HEAD below the sloping top
    shoulder = apex - roof
    assert shoulder > RAIL, f"window at {xc} does not fit"
    d = T * (shoulder - RAIL)
    h = width / 2
    return rounded(CrossSection([[(xc - h, RAIL), (xc + h, RAIL), (xc + h - d, shoulder), (xc - d, apex), (xc - h - d, shoulder)]]), 1.2)


def window_along_v(vc, width, apex):
    roof, h = width / 2 / math.tan(math.radians(ROOF)), width / 2
    return rounded(CrossSection([[(vc - h, RAIL), (vc + h, RAIL), (vc + h, apex - roof), (vc, apex), (vc - h, apex - roof)]]), 1.2)


def left_stand():
    body, lip = plan()
    m = tilt(prism(body, -80, 0) + bevelled(lip, -80, LIP_H, LIP_BEVEL)).trim_by_plane((0, 0, 1), 0)
    cut = []
    for windows, y0, y1 in ((FAR_WINDOWS, 70, 100), (NEAR_WINDOWS, -10, 45)):
        cut += [window_along_u(x, w).extrude(y1 - y0).rotate((90, 0, 0)).translate((0, y1, 0)) for x, w in windows]
    apex = H0 + 134.0 * S - HEAD
    cut += [window_along_v(v, w, apex).extrude(52).rotate((90, 0, 0)).rotate((0, 0, 90)).translate((118, 0, 0)) for v, w in SIDE_WINDOWS]
    for u, v in POSTS:
        w = -(H0 + u * S) / C                                                # where the post meets the desk
        cut.append(Manifold.cylinder(BUMPER_DEPTH + 1, BUMPER_D / 2, circular_segments=96).translate((u * C - w * S, v, -1)))
    return m - Manifold.batch_boolean(cut, OpType.Add)


# ------------------------------------------------------------------ checks

def checks(stand, meshes, plate):
    out = []

    def add(name, ok, detail):
        out.append({"name": name, "pass": bool(ok), "detail": detail})

    k = untilt(stand)
    top = k.slice(-0.05)
    disc = CrossSection.circle(FOOT_D / 2, 96)
    for name, c in CASES.items():
        o = outline(name)
        b = o.bounds()
        body = prism(o, c["under"], c["under"] + c["thick"])
        worst = max((k ^ body.translate((du, dv, 0))).volume() for du in (-0.5, 0, 1.5) for dv in (-0.5, 0, 1.5))
        add(f"{name} case only touches at its feet and the lip", worst < 1e-3, f"{b[2] - b[0]:.1f} x {b[3] - b[1]:.1f} mm case, {worst:.3f} mm3 overlap, also 0.5 mm off position")
        held = min((k ^ body.translate(d)).volume() for d in ((-1.2, 0, 0), (0, -1.2, 0)))
        add(f"{name} case is stopped by the lip", held > 1, "down the slope and towards you")
        on = min((top ^ disc.translate((u + du, v + dv))).area() for u, v in c["feet"] for du in (-0.6, 0, 0.6) for dv in (-0.6, 0, 0.6)) / disc.area()
        add(f"{name} case: all four feet land on their posts", on > 0.9, f"at least {100 * on:.0f} % of each foot, also 0.6 mm off position")
        (bu, bw), (iv, iw) = c["back_port"], c["inner_port"]
        gap = min(k.min_gap(Manifold.cube((12.5, 40, 7)).translate((bu - 6.25, b[3] - 8, bw - 3.5)), 30),
                  k.min_gap(Manifold.cube((40, 12.5, 7)).translate((b[2] - 0.5, iv - 6.25, iw - 3.5)), 30))
        add(f"{name} case: both USB-C plugs are clear", gap > 1, f"{gap:.1f} mm around a 12.5 x 7 mm plug")

    hull = np.array(stand.slice(0.02).hull().to_polygons()[0])
    edge = np.roll(hull, -1, 0) - hull
    side = math.copysign(1, np.sum(hull[:, 0] * np.roll(hull[:, 1], -1) - hull[:, 1] * np.roll(hull[:, 0], -1)))

    def margin(p):
        d = np.asarray(p) - hull
        return float((side * (edge[:, 0] * d[:, 1] - edge[:, 1] * d[:, 0]) / np.linalg.norm(edge, axis=1)).min())

    tip = 1e9
    for u, v in ((9.7, 80), (9.7, 42), (47.7, 88), (124, 80), (124, 57), (125, 15.4), (76, 19)):     # outermost keys
        x, z = u * C - 16 * S, H0 + u * S + 16 * C                                                   # top of the keycap
        tip = min(tip, margin((x, v)), margin((x + z * T, v)))                                       # pressed straight down, along the switch
    add("cannot tip over while typing", tip > 0, f"every key press lands at least {tip:.1f} mm inside the footprint")

    for name, m in meshes.items():
        add(f"{name} stand is one closed solid", m.is_watertight and len(solid(m).decompose()) == 1, f"{m.volume / 1000:.1f} cm3")
    t = meshes["left"]
    n, z = t.face_normals, t.triangles_center[:, 2]
    steep = (n[:, 2] < -math.sin(math.radians(50.5))) & (z > 0.01) & (np.abs(z - BUMPER_DEPTH) > 0.02)
    add("prints without supports", t.area_faces[steep].sum() < 60, f"only the rounded window tips ({t.area_faces[steep].sum():.0f} mm2) are flatter than 40 degrees")
    a, b = map(solid, plate)
    lo, hi = np.min([m.bounds[0] for m in plate], 0), np.max([m.bounds[1] for m in plate], 0)
    corner = Manifold.cube((24, 28, 100)).translate((156, 152, 0))
    ok = a.min_gap(b, 20) > 2.5 and lo[:2].min() > 3 and hi[:2].max() < 177 and (a ^ corner).is_empty() and (b ^ corner).is_empty()
    add("both stands fit one A1 mini plate", ok, f"{hi[0] - lo[0]:.0f} x {hi[1] - lo[1]:.0f} mm, {a.min_gap(b, 20):.1f} mm apart")
    return out


# ------------------------------------------------------------------ export

def to_trimesh(m):
    """The mesh as an STL reader will see it: 32-bit corners, equal ones joined."""
    me = m.simplify(0.002).to_mesh()
    t = trimesh.Trimesh(np.asarray(me.vert_properties, np.float32)[:, :3].astype(float), np.asarray(me.tri_verts), process=True)
    assert t.is_watertight and t.is_winding_consistent and t.volume > 0
    return t


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", type=Path, default=ROOT / "models")
    out = ap.parse_args().out
    out.mkdir(parents=True, exist_ok=True)

    left = left_stand()
    meshes = {"left": to_trimesh(left), "right": to_trimesh(left.mirror((1, 0, 0)))}
    plate = []
    for name, m in meshes.items():
        m.apply_translation(-m.bounds[0])
        m.export(out / f"{PREFIX}_{name}.stl")
        p = m.copy().apply_transform(np.diag([-1.0, -1, 1, 1]))
        plate.append(p.apply_translation([*(np.array(PLATE[name]) - p.bounds[0][:2]), 0]))
    trimesh.util.concatenate(plate).export(out / f"{PREFIX}_print_plate.stl")

    result = checks(left, meshes, plate)
    report = {
        "status": "CAD prototype, not yet test-printed; keyboard measured from Keebart's illustrative 3D models",
        "units": "mm",
        "derived": {"stand_size": meshes["left"].extents.round(1).tolist(), "tilt_degrees": TILT,
                    "inner_edge_height": round(H0 + 137.5 * S, 1), "volume_cm3_each": round(meshes["left"].volume / 1000, 1),
                    "stick_on_foot_max_diameter": BUMPER_D},
        "checks": result,
    }
    (out / f"{PREFIX}_dimensions.json").write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    for c in result:
        print("ok  " if c["pass"] else "FAIL", c["name"], "-", c["detail"])
    print(json.dumps(report["derived"]))
    if not all(c["pass"] for c in result):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
