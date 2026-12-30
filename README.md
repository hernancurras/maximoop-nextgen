# MaxiMOOP next generation

This repository contains the next generation of the [MaxiMOOP](https://www.sailbot.org/maximoop/) autonomous sailing platform. It is a 1.19 m boat **based on the MaxiMOOP V3**: it keeps the V3 hull and fin shape, and adds new rigs, new construction details and the documentation of the design work done after the V3.

The original designs, plans and electrical diagrams of the V3 are in the reference repository, [hernancurras/maximoop](https://github.com/hernancurras/maximoop). If you have any problem or suggestion on the design please file an issue.

**Status (2026-12-30): this is a design in progress. Nothing here has been printed, cast or tested. Have someone qualified check the design before you use it.**

The V3 remixed for 3D printers, with the mould, is also on Printables: [MaxiMoop v3 Autonomous Sailing open water Platform](https://www.printables.com/model/1989522-maximoop-v3-autonomous-sailing-open-water-platform) [3].

## Repository layout

| Folder | Content |
|---|---|
| [`printed-hull/`](printed-hull/) | Printed hull and fin with glass outside: STL files, build order and a table per piece. |
| [`female-mould/`](female-mould/) | Printed female mould for laminating the hull and fin: STL files, build order and a table per piece. |
| [`generator/`](generator/) | The scripts that made the parts, for reference. They do not run as they are: they use fixed paths and intermediate files that are not included, and they need the source surface. |

Inside each option, `large_printer_300x300x250/` and `small_printer_200x200x200/` give the bed size in mm that each piece fits. Every STL is in millimetres, at true scale and already turned to its print side. PETG is the intended material: PLA softens near 55 °C.

## What comes from the V3

The hull and fin shape. The source is [`maximoopv3-2.igs`](https://github.com/hernancurras/maximoop/blob/main/original-designs/maximoopv3-2.igs), in the reference repository.

| Item | Value |
|---|---|
| Length overall | 1190.3 mm |
| Length waterline | 1088.0 mm |
| Max beam | 355.6 mm (at u ≈ 683) |
| Draft (fin tip) | 474.7 mm |
| Displacement at DWL | ≈ 19.9 kg in sea water (computed) |

### Coordinate convention

The same as in the reference repository, in mm:

- **u** = distance aft of the stem head.
- **z** = height above the design waterline (DWL). The DWL is the lower edge of the transom.
- **y** = half-breadth from the centreline.

## What is new after the V3

### Rigs

Three rigs have been designed around one mast position, 480 mm aft of the stem head:

- **Free-rotating rigid wing with a tail**, the first choice. It trims itself, so the actuator moves only the tail, and it swings into the wind if the actuator fails. A version with a flap is planned for later.
- **Balanced lug**, 0.45 m²: one battened sail on an unstayed rotating mast, the simplest to build.
- **Sport sloop**, 0.49 m²: main and self-tacking jib on a stayed mast.

### Construction details

- **Hull and fin:** two ways to build them, a [printed hull](printed-hull/) with glass outside or a printed [female mould](female-mould/).
- **Ballast:** a 10.5 kg lead casting that forms the tip of the fin, joined with stainless studs.
- **Rudder:** hung on the transom, balanced at 25 %, with no stock through the hull bottom.
- **Rudder drive:** a 120 x 120 mm stern hatch whose lid carries the actuator, so different drives can be swapped.
- **Deck:** a 300 x 200 mm main hatch under a hinged solar panel.
- **Watertight bulkhead** 500 mm aft of the stem head, with a closed mast box. How to protect the aft compartment is still open.
- **Power:** 3S6P lithium-ion battery, 162 Wh, with solar charging. Low consumption is a rule for every design choice.

### Documentation

**Only the print sets are here so far.** The rest is to be added.

| Subject | Status |
|---|---|
| Print sets for the hull, fin and female mould, with build notes | Here |
| Design decisions log | To be added |
| Lines plan, bulkhead templates and hydrostatics | First version in [`plans/`](https://github.com/hernancurras/maximoop/tree/main/plans) of the reference repository |
| Construction drawings, A3 | To be added |
| Wing and soft rig studies and drawings | To be added |
| Rudder, actuator and servo studies | First version of the rudder in the reference repository |
| Weight schedule, ballast and stability | To be added |
| Electrical architecture and solar array | First version in [`diagrams/`](https://github.com/hernancurras/maximoop/tree/main/diagrams) of the reference repository |

Where the two repositories differ, this one is newer. For example, the reference repository shows the rudder with 28 % balance, and here it is 25 %.

## Building the hull and fin

Both options give the same hull and fin, and both end in the same cast lead tip.

| | [Printed hull](printed-hull/) | [Female mould](female-mould/) |
|---|---|---|
| Idea | The print stays in the boat and is glassed on the outside | Glass is laid inside a printed mould, in two halves |
| Surface | 1.2 mm inside the design surface, to leave room for the glass | Exactly on the design surface |
| Pieces | 13 boat parts | 16 mould parts and 1 boat part |
| Print time, PETG, 0.6 mm nozzle | 66 h | 99 h |
| Print time, PETG, 0.4 mm nozzle | 120 h | 167 h |
| Filament | 3.5 kg, stays in the boat | 5.5 kg, 0.3 kg stays in the boat |
| Boat weight | 22.5 kg | 19.5 kg |
| Metacentric height (GM) | 150 mm | 162 mm |
| Second hull | Print everything again | Laminate again, if the mould survives |

All figures are estimates. Print times come from PrusaSlicer with assumed speeds and leave out the two casting tools (about 6 h, printed once).

### Lead tip, the same in both

The bottom of the fin is one 10.5 kg lead casting with three M8 stainless studs. A solid printed floor is bolted to it, and the block is then bonded up into the fin and glassed over. Each folder holds the casting pattern and the stud template, which are identical.

The floors are **not** interchangeable: use `fin_floor_hull` with the printed hull and `fin_floor_mould` with the female mould.

> **Lead:** never pour molten lead into or against a printed part, or into a damp mould. Trapped water can throw molten metal out. Lead fume and dust are toxic. Read the casting section in either folder first.

## Credits

MaxiMOOP is a joint design effort between Prof. Paul Miller, from the U.S. Naval Academy, and Aberystwyth University, specifically for autonomous sailing. The authors of the MaxiMOOP paper [1] are Paul Miller, Matthew Hamlet, Colin Sauzé, Mark Neal, David Capper, Daniel Clark, Ashley Iles and Louis Taylor.

## License

MIT, with the same notice as the reference repository. See [`LICENSE`](LICENSE).

## References

1. P. Miller, M. Hamlet, C. Sauzé, M. Neal, D. Capper, D. Clark, A. Iles, L. Taylor, "MaxiMOOP: A Multi-Role, Low Cost and Small Sailing Robot Platform", in *Robotic Sailing 2014: Proceedings of the 7th International Robotic Sailing Conference* (IRSC 2014), Galway, Ireland, 2014. https://www.sailbot.org/wp-content/uploads/2017/06/irsc2014-maximoop.pdf
2. MaxiMOOP reference designs, plans and diagrams: https://github.com/hernancurras/maximoop
3. MaxiMOOP V3 remixed for 3D printers, with the mould, Printables: https://www.printables.com/model/1989522-maximoop-v3-autonomous-sailing-open-water-platform
4. MaxiMOOP hull family (print-ready STL files and editable STEP files), Printables: https://www.printables.com/model/1305302-maximoop-autonomous-sailing-open-water-platform
