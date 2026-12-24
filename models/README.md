# Corne Choc Pro tenting stand

[Both stands in the viewer](corne_choc_pro_stand_print_plate.stl) · [Generator](../cad/work/generate_corne_choc_pro_stand.py)

A left and a right stand for the Keebart Corne Choc Pro, the 6-column version with the
extra Tab / Shift / Esc column. They tent each half at 20°, with the inner (thumb) edge
50 mm up. No magnets, no supports.

- The stand follows the outline of the case and is as long as the case. All four rubber
  feet of the keyboard stand on their own post.
- A 7 mm lip along the outer edge and round the front outer corner stops the half
  sliding down. The back and the inner edge stay open, so both USB-C plugs are free.
- Keebart gives 139 × 98 mm per half. The aluminium case in their 3D model is 3.1 mm
  bigger, but only at the back and the inner edge, so the same stand fits both.
- Recesses underneath take stick-on rubber feet up to 10.6 mm across. Without them the
  stand can slide on a smooth desk.

Files:

- `corne_choc_pro_stand_a1mini_bambu.3mf`: Bambu Studio project for the A1 mini with both
  stands on one plate (0.20 mm Strength, PLA, no supports, about 3.5 h and 100 g).
- `corne_choc_pro_stand_print_plate.stl`: the same plate as an STL, 171 × 171 mm.
- `corne_choc_pro_stand_left.stl`, `corne_choc_pro_stand_right.stl`: one stand each,
  153 × 88 × 50 mm.
- `corne_choc_pro_stand_dimensions.json`: sizes and the fit checks.

This is a CAD prototype that has not yet been printed. The keyboard was measured from
Keebart's own 3D models, which they call illustrative.

`corne_tent_stand_20deg.stl` and `corne_tent_stand_a1mini_bambu.3mf` are the earlier
stand, a plain 136 × 80 mm wedge that does not follow the case.

# Flat and suspended attachment

[New model page](../dual.html) · [Print and fit guide](../cad/outputs/corne_dual/README.md)

`corne_puck_dual_print_kit.zip` and `corne_puck_dual_print_plate.stl` contain the
new version for both desk and suspended use. Its 1.2 mm lip and 0.5 mm pad clear
the desk on the assumed 2 mm keyboard feet; permanent puck legs carry desk loads.
The same assembly stays attached in both positions. Use two M3 × 12 clamp bolts
and three M3 × 20 ring bolts. Print `corne_puck_dual_fit_coupon.stl` first and
measure your actual feet. This is a CAD prototype requiring physical testing.
`*_flat_*`, `*_suspended_*` and `*_preview_*` are reference-only meshes.

# Suspended, angled attachment

[New model page](../suspended.html) · [Print and fit guide](../cad/outputs/corne_suspended/README.md)

`corne_puck_suspended_print_kit.zip` contains the new three-part mechanical
attachment: a padded case clamp, 15° angled carrier and bolted retaining ring.
Start with `corne_puck_suspended_fit_coupon.stl`. The full plate is
`corne_puck_suspended_print_plate.stl`; five M3 bolts, nuts, washers and rubber
pads are required. Check the 56 mm case edge, bare 4 mm upper ledge and clear
14 mm underside before printing. This is a CAD prototype, not a tested load rating.
All `*_preview_*` and `*_suspended_suspended_*` files are reference-only meshes.

The existing designs below are retained.

# Corne magnetic dock

[Website preview](../dock.html) · [Print and fit guide](../cad/outputs/corne_dock/README.md)

`corne_puck_dock_print.stl` is a separate magnetic cradle for the V6 puck, with a
straight face beside the Corne, a foot-clearance opening, and a rear USB notch.
Start with `corne_puck_dock_fit_coupon.stl`. The default fits a 46 mm body with
0.25 mm clearance per side; physical Keebart measurements still need confirmation.

`*_preview_*` files contain assembled components and an explicitly labelled
upstream reference outline. **They are not print downloads.** The generator
records actual checks and dimensions in `corne_puck_dock_dimensions.json`.

# Round Cirque puck V6

The V5 internals inside the round-puck hull: a pure Ø46 cylinder — no port flat, no 45° slope cutoff.

- Body: **Ø46 × 13.5 mm**, flat adhesive-foot pads with shallow placement outlines—no deep foot recesses
- **Two parts, top and bottom, screwed**: top shell with four wall-buried M2 heat-set insert bosses, bottom plate with countersunk holes for four M2×6 screws
- Same verified single-layer V5 layout inside: KB2040 and the measured 11.5 × 13.75 × 1.6 mm adapter side by side, identical internal heights
- Top: borderless — the sensor drops in from above through the Ø40.5 opening and rests flush in a self-supporting double-45° seat; four small printable ribs provide light retention
- USB-C: the **first design's port verbatim** — one 10.2 × 4.6 opening at the same height, straight through the curved wall. The plug face sits 4.2 mm behind the curved surface, the same gap the round stacked puck had.
- The single public `print_plate` STL contains both parts beside each other: top seam/open-side down with its smooth face upward, bottom exterior down
- `assembled` shows the closed case with the trackpad resting in the conical seat
- 57 automated dimension checks pass: shell/component interference, actual 4.10 mm Cirque connector, conical seat, four screw/insert margins, four foot locations, radial packing, original port fit, and wall-integrity probes

# Flat Cirque puck V5

Single-layer follow-up to the stacked puck, using the measured 11.5 × 13.75 × 1.6 mm I²C adapter instead of the old 28.5 × 19 mm proxy envelope.

- Body: **Ø46 × 13.5 mm** without rubber feet — 5.7 mm thinner than the stacked puck
- KB2040 and adapter sit side by side on the bottom plate; no stacked shelf
- Borderless top: the sensor drops in **from above** through a Ø40.5 opening and rests flush on a continuous 360° ring ledge; a thin ring of double-sided tape on the ledge keeps it seated
- Closure: three M2 screws with M2×4 heat-set inserts
- USB-C port: flush — a local flat on the case side brings the wall to 0.7 mm from the connector face; snug 9.8 × 4.1 plug hole, full latch, overmold stays outside
- Maximum assembled adapter height (PCB + FFC connector + header): **6.0 mm** — clip the header pins or solder wires directly; test-fit before a final print
- `print_plate` is both parts print-ready on one bed: top shell face-down, bottom plate beside it

The `cutaway` files are a half-section with every purchased component modeled at real size (Cirque incl. underside envelope, KB2040 with USB-C, adapter with FFC connector and header, inserts, feet). Boolean interference checks between shell and components pass with zero overlap.

# Round stacked Cirque puck

This version follows the circular sensor instead of wrapping it in a rectangular body.

- Body: **Ø46 × 19.2 mm** without rubber feet
- Cirque: centered, flush, Ø38.8 mm visible opening
- Controller: KB2040 directly beneath the Cirque
- Adapter: stacked above the KB2040 on eight small support posts
- Closure: four M2 screws and four M2×4 heat-set inserts
- Wiring: one central vertical path and one 8 mm bottom groove
- USB-C: side opening aligned with the horizontally mounted KB2040

The footprint is approximately **29% smaller** than the 47 × 50 mm rounded-rectangle version, but the enclosure is **5.5 mm taller** because the adapter and controller occupy separate vertical layers.

The small internal blocks are support posts, not cable slots. The KB2040 rests on the bottom plate; the adapter sits on the upper posts. Keep exposed solder joints clear of the posts and use short, flat AWG30 wiring.

Before a full print, measure the delivered Keycapsss adapter. This model reserves a conservative 28.5 × 19 mm plan envelope, but assembled connector height is not consistently published. Confirm the stack closes without pressure on the Cirque underside. Print in PETG with 0.20 mm layers, four perimeters, and 25–35% infill.
