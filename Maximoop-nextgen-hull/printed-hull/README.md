# MaxiMOOP V3: printed hull and fin with a solid lead tip (rev. 4, 2026-12-29)

Source: `maximoopv3-2.igs`. True scale, mm. Every STL is turned to its print side, watertight, one body. 13 boat pieces plus 2 casting tools.

- Outer surface sits **1.2 mm inside** the IGES skin, to leave room for the outside laminate. Wall 1.9 mm.
- Cuts: u 248.5, 497, 735, 975 and the centreline; fin at z -118 (root), u 622, and z -350 where the lead starts.
- The ten hull pieces are the same as in rev. 2 (their script needs the rev. 2 set-up). **`fin_upper_fwd` and `fin_upper_aft` changed again**: they are now hollow and open below, and the floor is a separate piece, `fin_floor_hull`. Do not mix revisions.
- Print **`fin_floor_hull` at 100 % infill**: it carries the ballast. The two fin pieces go back to normal settings.
- The lead, studs, bearing strip and way of assembly are the same as in the female mould option. Only the floor differs: this one is narrower, to fit inside the printed fin wall. `fin_floor_mould` does not fit here.
- Pins (hull, root and fin): 2.2 mm holes for stubs of 1.75 mm filament, alignment only.
- B5 is part of hull_03 and fin_upper_fwd: 3 mm web, u 497-500. The mast box is part of hull_02, floor top at z -68. Deck seat 3 mm deep, 12 mm wide.

## The lead tip
- The bottom of the fin is now the lead itself: one casting, 10.5 kg (11.34 kg/L), with no printed section around it. It keeps the V3 fin's own shape, not a wider bulb, and sits 1.2 mm inside the IGES skin so the glass brings it flush.
- 122.6 mm high; its top is at z -350.9, 123.8 mm above the outer fin tip. CG at u 681.5, z -408 (weight schedule: 682, -411).
- **`fin_lead_pattern`** (not a boat part): solid pattern for the casting mould, 1 % oversize for shrinkage. Three 4.2 mm holes in the flat top mark the studs; the two outer ones take M5 pull screws.
  - **Split the casting mould on the fin centreline.** The shape is up to 4 mm wider low down than above in places, so the pattern will not lift straight out of an open mould.
- **`stud_template`** (not a boat part): 176 x 18 x 4 mm, three 8.5 mm holes at u 586, 660, 734; the notch points forward. Use it to drill the steel bar that holds the studs over the casting mould, and to mark the bearing strip. Never let the printed template near the hot lead.

## Joint between lead and fin
- 3 stainless studs, M8 x 130, A4-70, cast into the lead 80 mm deep with a nut and washer on the buried end.
- They pass through 11 mm holes in the solid PETG floor of the fin (the separate piece `fin_floor_hull`, 30 mm thick), then a 176 x 18 x 4 mm bearing strip (316 stainless or G10), washers and nyloc nuts.
- Bed the joint and fill the holes with thickened epoxy. Tighten to about 2 N m only: PETG and lead both creep.
- The laminate runs down over the lead and closes the joint. That is a second load path, and keeps water off the studs.

Hand check, not a simulation. Assumed strengths: studs 450 MPa proof, lead 5 MPa in shear at the threads.

| Assumed peak load | On the joint | Studs alone |
|---|---|---|
| Knockdown or hard roll, 3 g sideways | 18 N m | 549 N per stud, about 16x on the lead thread |
| Boat dropped on its side, 3x half its weight at the tip | 40 N m | 1224 N per stud, about 7x on the lead thread |
| Grounding at 1.5 m/s, stopped in 15 mm, peak 3.4 kN | 338 N m in pitch | 659 N on the forward stud; 8.8 MPa bearing on the lead, which may dent it if the epoxy bed has failed |

Floor bonded into the fin: about 0.02 MPa at 3 g hanging, 0.13 MPa when dropped on its side, 0.16 MPa in the grounding case.

Not checked: fatigue from rolling, epoxy adhesion to lead and PETG, heat, impact on rock, casting voids round the studs.

## Casting, a warning
- Lead melts at 327 C. Mould, studs, nuts and tools must be **completely dry**; preheat the studs and the mould. Any trapped water can throw molten lead out.
- Never pour lead into or against a printed part. Work outdoors with face shield, gloves, leather or cotton clothing and a respirator for lead fume. Lead dust is toxic: wet-sand it, and wash before eating.

`fin_floor_hull` slides up into the fin from below, with 0.6 mm of side clearance for adhesive, and ends flush with the bottom of the fin. The inner rim at the u 622 joint fades out above it.

## Build order
1. Make the split mould from the pattern, cast the lead with its studs, let it cool, clean and weigh it.
2. Bolt and bond `fin_floor_hull` onto the lead, with the strip and nuts on top. The nuts are open to reach: check them now, because the fin closes over them.
3. Glue the two fin pieces together, the hull pieces, then the fin to the hull. Dry-fit the floor in the fin.
4. Turn the boat upside down, held in a cradle. Lower the lead and floor into the fin with thickened epoxy on both sides of the floor, and fill the small gaps ahead of it and behind it. The lead weighs 10.5 kg: use two people or a hoist. Keep the boat upside down until it cures.
5. Abrade lead and PETG, clean, and glass over everything in one go, down round the tip. Coat the lead with epoxy straight after abrading, before it oxidises.

## Weight and stability (same method as the project weight schedule, which it reproduces: 18.9 kg, GM 155)
- Boat about 22.5 kg, waterline about 11 mm above design, KG -155, **GM about 150 mm**. 
- LCG about 18 mm aft of the LCB.
- The fin trailing edge ends about 12 mm short of the plan because of the 1.2 mm inset; build it up with glass and filler.

| Piece | Printer | Size on bed (mm) | PETG 0.6 (h) | PETG 0.4 (h) | PETG (g) |
|---|---|---|---|---|---|
| fin_floor_hull | large | 249.9 x 249.9 x 30.0 | 4.2 | 7.5 | 258 |
| fin_lead_pattern | large | 268.2 x 268.2 x 123.8 | 5.3 | 8.4 | 337 |
| fin_upper_aft | large | 261.8 x 38.0 x 232.0 | 5.6 | 9.9 | 303 |
| fin_upper_fwd | large | 268.4 x 40.6 x 232.0 | 5.1 | 9.0 | 270 |
| hull_01_port | large | 262.4 x 118.9 x 246.1 | 4.0 | 7.4 | 186 |
| hull_01_stbd | large | 262.5 x 118.9 x 246.2 | 3.8 | 7.1 | 186 |
| hull_02_port | large | 287.3 x 168.3 x 248.5 | 6.1 | 10.8 | 308 |
| hull_02_stbd | large | 287.3 x 168.3 x 248.5 | 5.8 | 10.8 | 308 |
| hull_03_port | large | 275.6 x 176.7 x 238.0 | 6.8 | 11.7 | 369 |
| hull_03_stbd | large | 275.6 x 176.6 x 238.0 | 6.7 | 11.5 | 370 |
| hull_04_port | large | 264.5 x 176.1 x 240.0 | 4.8 | 8.7 | 252 |
| hull_04_stbd | large | 264.5 x 176.0 x 240.0 | 4.8 | 9.2 | 252 |
| hull_05_port | large | 222.6 x 162.3 x 214.8 | 4.4 | 8.1 | 220 |
| hull_05_stbd | large | 222.7 x 162.4 x 214.8 | 4.2 | 7.8 | 220 |
| stud_template | large | 176.0 x 18.0 x 4.0 | 0.3 | 0.6 | 16 |
| **Total without the casting tools** | | | **66** | **120** | **3502** |

Hours: PrusaSlicer estimate, not measured. 0.6 nozzle: 0.3 mm layers, 3 walls, 100/150 mm/s, 4000 mm/s2, flow limit 17 mm3/s. 0.4 nozzle: 0.2 mm layers, 4 walls, 11 mm3/s. Infill 15 % grid, except 100 % for `fin_floor_hull` and the template, 10 % for the pattern. Brim 4 mm. No supports. PLA softens near 55 C and may deform in the sun or under a hot-curing laminate.

Nothing here has been printed, cast or tested. Have someone qualified check the design before it is used.
