# MaxiMOOP V3: printed female mould for hull and fin, ending at the lead tip (rev. 3, 2026-12-29)

An option beside the printed hull, not a replacement. Laminate straight onto the inside of the print.

Source: `maximoopv3-2.igs`. True scale, mm. Inner face = the exact IGES skin, no laminate allowance. Every STL is turned to its print side, watertight, one body. 16 mould pieces (8 starboard, 8 port, mirror images), 1 boat part (`fin_floor_mould`) and 2 casting tools.

- Two halves parted on the centreline (y = 0). Each half: 5 hull lengths, 1 transom plate, 2 fin panels.
- **The mould's fin ends at z -350, where the lead tip starts.** Its lower edge is the trim line. The four `mould_fin_lower` pieces of rev. 1 are gone and the four `mould_fin_upper` pieces changed: do not mix revisions.
- Wall 3 mm. Bolting flanges 16 mm wide, 6 mm thick on the centreline, 5 mm at the other joints.
- Cuts: u 225, 466, 707, 948 and the transom plane; fin at z -118; u 622.
- Bolts: M4, holes 4.4 mm, seats for 9 mm washers. 99 in all.
- The top edge follows the deck and wraps the rounded sheer. The mould does not form a deck flange; the hull-to-deck joint is still to be defined.

## The lead tip
- The bottom of the fin is now the lead itself: one casting, 10.5 kg (11.34 kg/L), with no printed section around it. It keeps the V3 fin's own shape, not a wider bulb, and sits 1.2 mm inside the IGES skin so the glass brings it flush.
- 122.6 mm high; its top is at z -350.9, 123.8 mm above the outer fin tip. CG at u 681.5, z -408 (weight schedule: 682, -411).
- **`fin_lead_pattern`** (not a boat part): solid pattern for the casting mould, 1 % oversize for shrinkage. Three 4.2 mm holes in the flat top mark the studs; the two outer ones take M5 pull screws.
  - **Split the casting mould on the fin centreline.** The shape is up to 4 mm wider low down than above in places, so the pattern will not lift straight out of an open mould.
- **`stud_template`** (not a boat part): 176 x 18 x 4 mm, three 8.5 mm holes at u 586, 660, 734; the notch points forward. Use it to drill the steel bar that holds the studs over the casting mould, and to mark the bearing strip. Never let the printed template near the hot lead.

## Joint between lead and fin
- 3 stainless studs, M8 x 130, A4-70, cast into the lead 80 mm deep with a nut and washer on the buried end.
- They pass through 11 mm holes in the solid PETG floor of the fin (the separate piece `fin_floor_mould`, 30 mm thick), then a 176 x 18 x 4 mm bearing strip (316 stainless or G10), washers and nyloc nuts.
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

`fin_floor_mould` is a solid block that plugs the open bottom of the laminated fin. Print it at 100 % infill. It replaces `fin_floor` of rev. 2, which would have caught the laminate by up to 3.6 mm on its way in from below. It allows for a 1.2 mm laminate and 0.6 mm of adhesive: check it against the real laminate and sand it to fit.

## How it is meant to be used
1. Bolt up each half, fill and sand the inside joints and layer lines, prime, sand, then release agent. Any unsealed joint can leak resin or lock the laminate.
2. Laminate each half on its own, open side up. Trim it flush with the centreline flange and with the lower edge of the fin.
3. Bolt the halves together and bond the seam from inside. The fin is now open at both ends and 232 mm deep, so its seam can be reached from the top and from below.
4. To release: transom plates first, then slide each half off sideways.
5. Bolt and bond `fin_floor_mould` onto the lead, with the strip and nuts on top. Check the nuts now, because the fin closes over them. Turn the hull upside down in a cradle and lower the lead and floor into the fin with thickened epoxy. The lead weighs 10.5 kg: use two people or a hoist.
6. Taper the last 30 mm of the fin laminate and glass from there down round the lead.

## Weight and stability (same method as the project weight schedule, which it reproduces: 18.9 kg, GM 155)
- Boat about 19.5 kg, waterline about 1 mm below design, KG -179, **GM about 162 mm**.
- LCG about 30 mm aft of the LCB: the trim by the stern found in the weight schedule remains.

## Checked on the model
- Every hull and fin piece slides out sideways with no undercut beyond meshing noise (under 1 mm3 of contact).
- The transom plates and the fin edges have little or no draft along that direction.
- No overlaps between pieces; washers seat on solid material.

## Not tested
Stiffness while laminating, heat of cure, release, bolt and seam fit, resin on PETG. Make a small sample with the full primer, release, gelcoat and glass system first.

| Piece | Printer | Size on bed (mm) | PETG 0.6 (h) | PETG 0.4 (h) | PETG (g) |
|---|---|---|---|---|---|
| fin_floor_mould | large | 258.6 x 258.6 x 30.0 | 5.0 | 8.7 | 309 |
| mould_fin_upper_aft_port | large | 290.4 x 50.5 x 232.0 | 5.9 | 9.9 | 335 |
| mould_fin_upper_aft_stbd | large | 290.4 x 50.5 x 232.0 | 6.2 | 10.3 | 336 |
| mould_fin_upper_fwd_port | large | 287.0 x 50.9 x 232.0 | 4.8 | 8.3 | 263 |
| mould_fin_upper_fwd_stbd | large | 287.0 x 50.9 x 232.0 | 4.8 | 8.4 | 263 |
| mould_hull_01_port | large | 280.6 x 129.2 x 241.0 | 4.9 | 8.3 | 267 |
| mould_hull_01_stbd | large | 280.6 x 129.2 x 241.0 | 4.9 | 8.3 | 267 |
| mould_hull_02_port | large | 293.6 x 182.3 x 241.0 | 7.2 | 12.3 | 397 |
| mould_hull_02_stbd | large | 293.6 x 182.3 x 241.0 | 7.1 | 12.3 | 397 |
| mould_hull_03_port | large | 282.3 x 178.4 x 241.0 | 7.7 | 12.7 | 427 |
| mould_hull_03_stbd | large | 282.3 x 178.4 x 241.0 | 7.7 | 12.7 | 427 |
| mould_hull_04_port | large | 271.0 x 193.7 x 241.0 | 7.8 | 13.1 | 421 |
| mould_hull_04_stbd | large | 271.0 x 193.7 x 241.0 | 8.0 | 13.1 | 421 |
| mould_hull_05_port | large | 259.1 x 182.0 x 242.6 | 6.5 | 10.7 | 352 |
| mould_hull_05_stbd | large | 259.1 x 182.0 x 242.6 | 6.5 | 10.7 | 352 |
| mould_transom_port | small 200 | 153.5 x 34.7 x 153.0 | 2.1 | 3.6 | 111 |
| mould_transom_stbd | small 200 | 153.5 x 34.7 x 153.0 | 2.1 | 3.6 | 111 |
| fin_lead_pattern | large | 268.2 x 268.2 x 123.8 | 5.3 | 8.4 | 337 |
| stud_template | large | 176.0 x 18.0 x 4.0 | 0.3 | 0.6 | 16 |
| **Total without the casting tools** | | | **99** | **167** | **5456** |

Hours: PrusaSlicer estimate, not measured. 0.6 nozzle: 0.3 mm layers, 3 walls, 100/150 mm/s, 4000 mm/s2, flow limit 17 mm3/s. 0.4 nozzle: 0.2 mm layers, 4 walls, 11 mm3/s. Infill 15 % grid, except 100 % for `fin_floor_mould` and the template, 10 % for the pattern. Brim 3 mm. No supports. PLA softens near 55 C and may deform in the sun or under a hot-curing laminate.

Nothing here has been printed, cast or tested. Have someone qualified check the design before it is used.
