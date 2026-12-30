# Rigid wing sail: free-rotating wing with a tail (v2, 2026-12-28)

CAD of the first-choice rig: a wing that turns freely on a short fixed stub and trims itself with a tail. This version has **no flap**. True scale, mm, STEP only.

**Nothing here has been built, tested or simulated. Have someone qualified check the design before you use it.**

<p align="center"><img src="rigid_wing_v2.png" alt="Rigid wing v2: ribs, balsa nose and foam upper wing, with the tail aft and the lead counterweight forward" width="520"></p>

The outer glass skin is not shown. Wood and balsa in tan, G10 in green, foam in grey, tip cap and tail blade in orange, tubes and counterweight in dark grey.

## Files

| File | Content |
|---|---|
| [`rigid_wing_v2_assembly.step`](rigid_wing_v2_assembly.step) | The whole wing, 59 named and coloured parts. |
| [`parts/`](parts/) | One STEP file per part, each already in its assembled position. |
| [`performance.md`](performance.md) | Computed speeds, comparison with other rigs, and the method. |
| [`build-notes.md`](build-notes.md) | Build notes and the checks before the first sail. |
| [`polar_tail_only.csv`](polar_tail_only.csv), [`.png`](polar_tail_only.png) | The computed polar, as data and as a plot. |
| [`rigid_wing_v2.png`](rigid_wing_v2.png) | The picture above, rendered from the CAD. |
| [`wing_outer_surface_reference.step`](wing_outer_surface_reference.step) | The outer surface as one solid, for reference. Not a part. |

All 59 parts are closed, valid solids, and a clash check found no part running into another. Cap strips and leading-edge skin touch the ribs by less than 0.1 mm.

**Axes:** Z runs up the wing axis, X points aft, and the origin is on the axis at the bottom of rib R0. The axis stands at u 480 on the boat, so u = 480 + X.

## Main data

| Item | Value |
|---|---|
| Span | 1025 mm |
| Chord, foot / tip | 440 / 242 mm, before the trailing-edge cut at the foot |
| Area | ≈ 0.33 m² |
| Section | NACA 0015; the foot ribs R0 and R1 are NACA 0018 and 0016 |
| Pivot | 22 % of the chord |
| Tail | 125 x 400 mm, NACA 0012, on a carbon shaft of 445 mm |
| Counterweight | 269 g of lead, centred 330 mm ahead of the axis |
| Turning mass | ≈ 1315 g, estimated, with the items listed below as not modelled |

## Changes from the first version of the drawings

The [construction drawings](../drawing%20plans/) have these values since rev 1.9. Drawings of rev 1.8 or older still show the old ones.

| Item | Up to rev 1.8 | Now | Why |
|---|---|---|---|
| Tail shaft | 475 mm | 445 mm | It ran into the 8 mm strut. |
| Counterweight lead | 324 g | 269 g | A 30 x 40 mm cylinder with a 12 mm hole weighs 269 g. |
| Counterweight lever | 280 mm | 330 mm | Balances the wing with the lighter lead. |

## Before you build

- **Balance the finished wing, then fix the lead.** The lever rests on estimated masses: 10 % more weight aft moves the balance point about 30 mm forward, and only 5 mm of tube is left. Cut `counterweight_arm` about 35 mm longer than drawn, and trim it afterwards.
- **The counterweight bracket is not designed.** The arm sits at Z 300, but the sleeve ends at Z 287.
- **Foam templates R6 to TIP are 1.5 mm inside the outer surface.** Foam cut against them comes out 1.5 mm thin per side. The foam here is modelled to the full surface.
- **Stub:** 565 mm from the foot puts its top at Z 290, where the drawings also say 285. The 565 mm is used.
- **Solar panel:** opening it with the wing athwartships has not been checked against the arm.

**Assumed, not in the drawings:** the volume of the tip cap (only its outline is drawn), 0.2 mm radial clearance where tubes pass through skin and webs, and the slots for the tail links.

**Not modelled, because the drawings do not define them:** boom, counterweight and tail hinge brackets, slip ring cover, sensor gear, node box, horns, fairings, the collar that holds the lead and the G10 web between sleeve and spar. The servo, the 3 x 3 spruce strips, the 49 g/m² glass skin and the deck socket are also left out.

## Parts

Size is the bounding box, X x Y x Z. Mass is computed from the solid; blank where it was not computed.

| Part | Material | Size (mm) | Mass (g) |
|---|---|---|---|
| `rib_R0` | G10, 1.6 mm | 280.8 x 50.4 x 1.6 | 25.4 |
| `rib_R1` | birch ply, 3 mm | 336.0 x 54.9 x 3.0 | 21.6 |
| `rib_R2` | birch ply, 3 mm | 383.6 x 57.3 x 3.0 | 25.7 |
| `rib_R3` | G10, 1.6 mm | 366.0 x 54.7 x 1.6 | 33.7 |
| `rib_R4` | birch ply, 3 mm | 345.8 x 51.7 x 3.0 | 23.0 |
| `rib_R5` | birch ply, 3 mm | 328.1 x 49.1 x 3.0 | 20.7 |
| `rib_R6` | birch ply, 1.5 mm | 310.9 x 46.5 x 1.5 | 9.9 |
| `rib_R7` | birch ply, 1.5 mm | 293.3 x 43.9 x 1.5 | 8.8 |
| `rib_R8` | birch ply, 1.5 mm | 276.1 x 41.3 x 1.5 | 7.8 |
| `rib_R9` | birch ply, 1.5 mm | 258.4 x 38.7 x 1.5 | 6.8 |
| `rib_TIP` | birch ply, 1.5 mm | 241.6 x 36.1 x 1.5 | 6.2 |
| `servo_tray` | birch ply, 3 mm | 133.7 x 52.9 x 3.0 | 10.6 |
| `dbox_skin_R0_R5` | balsa, 1.5 mm | 123.2 x 60.3 x 481.5 | 25.7 |
| `cap_strip_R1_side_A` | balsa, 1.5 x 6 | 221.8 x 27.4 x 6.0 | 0.3 |
| `cap_strip_R1_side_B` | balsa, 1.5 x 6 | 221.8 x 27.4 x 6.0 | 0.3 |
| `cap_strip_R2_side_A` | balsa, 1.5 x 6 | 272.5 x 28.6 x 6.0 | 0.4 |
| `cap_strip_R2_side_B` | balsa, 1.5 x 6 | 272.5 x 28.6 x 6.0 | 0.4 |
| `cap_strip_R3_side_A` | balsa, 1.5 x 6 | 260.2 x 27.3 x 6.0 | 0.4 |
| `cap_strip_R3_side_B` | balsa, 1.5 x 6 | 260.2 x 27.3 x 6.0 | 0.4 |
| `cap_strip_R4_side_A` | balsa, 1.5 x 6 | 245.6 x 25.8 x 6.0 | 0.4 |
| `cap_strip_R4_side_B` | balsa, 1.5 x 6 | 245.6 x 25.8 x 6.0 | 0.4 |
| `rear_web_R0_R1` | balsa, 3 mm | 45.9 x 31.6 x 101.9 | 1.4 |
| `rear_web_R1_R2` | balsa, 3 mm | 39.7 x 33.1 x 87.0 | 1.3 |
| `rear_web_R2_R3` | balsa, 3 mm | 11.1 x 33.1 x 87.7 | 1.3 |
| `rear_web_R3_R4` | balsa, 3 mm | 12.5 x 31.6 x 102.7 | 1.3 |
| `rear_web_R4_R5` | balsa, 3 mm | 11.1 x 29.7 x 87.0 | 1.1 |
| `rear_web_R5_R6` | balsa, 3 mm | 11.1 x 28.1 x 87.8 | 1.1 |
| `rear_web_R6_R7` | balsa, 3 mm | 11.2 x 26.6 x 88.5 | 1.0 |
| `rear_web_R7_R8` | balsa, 3 mm | 11.2 x 25.0 x 88.5 | 1.0 |
| `rear_web_R8_R9` | balsa, 3 mm | 11.2 x 23.4 x 88.5 | 0.9 |
| `rear_web_R9_TIP` | balsa, 3 mm | 11.0 x 21.8 x 86.2 | 0.8 |
| `trailing_edge_R0_R2` | balsa | 128.4 x 6.2 x 195.0 | 1.4 |
| `trailing_edge_R2_to_boom` | balsa | 32.5 x 6.2 x 99.6 | 0.8 |
| `trailing_edge_boom_to_strut` | balsa | 84.7 x 6.2 x 446.8 | 3.6 |
| `trailing_edge_strut_to_TIP` | balsa | 43.1 x 6.2 x 169.8 | 1.4 |
| `foam_R5_R6_fwd` | EPS, 15 kg/m3 | 241.4 x 52.0 x 87.8 | 12.7 |
| `foam_R5_R6_aft` | EPS, 15 kg/m3 | 93.1 x 31.1 x 87.8 | 2.0 |
| `foam_R6_R7_fwd` | EPS, 15 kg/m3 | 229.3 x 49.4 x 88.5 | 11.5 |
| `foam_R6_R7_aft` | EPS, 15 kg/m3 | 88.2 x 29.6 x 88.5 | 1.8 |
| `foam_R7_R8_fwd` | EPS, 15 kg/m3 | 217.2 x 46.8 x 88.5 | 10.2 |
| `foam_R7_R8_aft` | EPS, 15 kg/m3 | 82.7 x 28.0 x 88.5 | 1.6 |
| `foam_R8_R9_fwd` | EPS, 15 kg/m3 | 205.0 x 44.2 x 88.5 | 8.9 |
| `foam_R8_R9_aft` | EPS, 15 kg/m3 | 77.7 x 26.4 x 88.5 | 1.4 |
| `foam_R9_TIP_fwd` | EPS, 15 kg/m3 | 192.8 x 41.6 x 86.2 | 8.1 |
| `foam_R9_TIP_aft` | EPS, 15 kg/m3 | 71.9 x 24.8 x 86.2 | 1.2 |
| `tip_cap` | printed PETG, 0.8 mm shell | 260.7 x 39.1 x 96.6 | 45.6 |
| `fixed_stub` | 6061-T6 tube, 25 x 2.5 | 25.0 x 25.0 x 565.0 | 269.5 |
| `sleeve` | glass/epoxy tube, 40 x 1.5 | 40.0 x 40.0 x 287.0 | 98.9 |
| `bearing_6805_lower` | 6805ZZ bearing, envelope only | 37.0 x 37.0 x 7.0 |  |
| `bearing_6805_upper` | 6805ZZ bearing, envelope only | 37.0 x 37.0 x 7.0 |  |
| `upper_spar` | glass/epoxy tube, 20 x 2 | 20.0 x 20.0 x 645.0 | 138.5 |
| `tail_boom` | carbon tube, 12 x 1 | 451.6 x 12.0 x 12.0 | 24.2 |
| `tail_strut` | carbon tube, 8 x 1 | 467.6 x 8.0 x 8.0 | 15.9 |
| `tail_shaft` | carbon tube, 6 x 1 | 6.0 x 6.0 x 445.0 | 10.8 |
| `tail_blade` | XPS core, glass skin | 125.0 x 15.0 x 400.0 |  |
| `link_A` | carbon rod, 2 mm | 433.0 x 2.0 x 2.0 |  |
| `link_B` | carbon rod, 2 mm | 433.0 x 2.0 x 2.0 |  |
| `counterweight_arm` | carbon tube, 12 x 1 | 333.0 x 12.0 x 12.0 | 17.8 |
| `counterweight_lead` | lead, 30 x 40 | 40.0 x 30.0 x 30.0 | 269.2 |
