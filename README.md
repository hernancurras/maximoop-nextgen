# MaxiMOOP next generation

<p align="center"><img src="images/maximoop-v3-rigid-wing.png" alt="MaxiMOOP V3 with the free-rotating rigid wing, solar panel on deck and transom-hung rudder" width="480"></p>
<p align="center"><em>MaxiMOOP V3 with the rigid wing, rendered from the CAD. The outer glass skin of the wing and the rudder fittings are not shown.</em></p>

This repository contains the next generation of the [MaxiMOOP](https://www.sailbot.org/maximoop/) autonomous sailing platform for blue waters. It is a 1.19 m boat **based on the MaxiMOOP V3**: it keeps the V3 hull and fin shape, and adds new rigs, new construction details and the documentation of the design work done after the V3.

The original designs, plans and electrical diagrams of the V3 are in the reference repository, [hernancurras/maximoop](https://github.com/hernancurras/maximoop). If you have any problem or suggestion on the design please file an issue.

The original MaxiMOOP is a small boat designed as a joint project between the U.S. Naval Academy and Aberystwyth University specifically for autonomous sailing.

**Authors and Thanks:** Paul Miller, Matthew Hamlet, Colin Sauzé, Mark Neal, David Capper, Daniel Clark, Ashley Iles, Louis Taylor.

**Status (2026-12-30): this is a design in progress. Nothing here has been printed, cast or tested. Have someone qualified check the design before you use it.**

The V3 remixed for 3D printers, with the mould, is also on Printables: [MaxiMoop v3 Autonomous Sailing open water Platform](https://www.printables.com/model/1989522-maximoop-v3-autonomous-sailing-open-water-platform) [3].

## Repository layout

| Folder | Content |
|---|---|
| [`Maximoop-nextgen-hull/printed-hull/`](Maximoop-nextgen-hull/printed-hull/) | Printed hull and fin with glass outside: STL files, build order and a table per piece. |
| [`Maximoop-nextgen-hull/female-mould/`](Maximoop-nextgen-hull/female-mould/) | Printed female mould for laminating the hull and fin: STL files, build order and a table per piece. |
| [`Maximoop-nextgen-hull/generator/`](Maximoop-nextgen-hull/generator/) | The scripts that made the parts, for reference. They do not run as they are: they use fixed paths and intermediate files that are not included, and they need the source surface. |
| [`rigid wing Sail/`](rigid%20wing%20Sail/) | Free-rotating rigid wing with a tail: STEP files of the whole wing and of each of its 59 parts, main data, computed performance, build notes and open points. |
| [`soft Sail/`](soft%20Sail/) | Two soft rigs, balanced lug and sloop: A4 design document, side views, sloop deck plan and sheet loop, anchorages, mast foot, resins, main data and open points. |
| [`asymmetric wing/`](asymmetric%20wing/) | Crescent-section rigid wing designed by Prof. Paul H. Miller, USNA, adapted to this boat, in two alternatives, [V3.2](asymmetric%20wing/V3.2/) and [v4](asymmetric%20wing/v4/): A3 construction drawings, 1:1 templates as DXF, the v4 shape as STEP, comparison, loads and open points. |
| [`drawing plans/`](drawing%20plans/) | Construction drawings, rev 1.9: 26 sheets for the hull, the appendages and the first three rigs, as an A3 PDF to scale and an A4 PDF. |
| [`rudder drive/`](rudder%20drive/) | Stern hatch and three actuator modules for the rudder: comparison, torques, servos, tests and open points. |
| [`weight and stability/`](weight%20and%20stability/) | Weight schedule, righting arm for the moulded and the printed hull, trim and flooding, and the hull tables as CSV files. |
| [`solar power/`](solar%20power/) | The solar panel: why 36 small cells, a 10 W panel for trials, shade, energy and charge controllers. |
| [`design-decisions.md`](design-decisions.md) | The 16 design decisions, D1 to D16, with the reason for each one. |
| [`open-points.md`](open-points.md) | Six points still to define, P1 to P6, with the options and what would settle each one. |

Inside each hull option, `large_printer_300x300x250/` and `small_printer_200x200x200/` give the bed size in mm that each piece fits. Every STL is in millimetres, at true scale and already turned to its print side. PETG is the intended material: PLA softens near 55 °C.

## What comes from the V3

The hull and fin shape. The source is [`maximoopv3-2.igs`](https://github.com/hernancurras/maximoop/blob/main/original-designs/maximoopv3-2.igs), in the reference repository.

| Item | Value |
|---|---|
| Length overall | 1190.3 mm |
| Length waterline | ≈ 1093 mm |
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

- **[Free-rotating rigid wing with a tail](rigid%20wing%20Sail/)**, the first choice, 0.33 m². It trims itself, so the actuator moves only the tail, and it swings into the wind if the actuator fails. A version with a flap is planned for later.
- **[Balanced lug](soft%20Sail/#balanced-lug)**, 0.45 m²: one battened sail on an unstayed rotating mast, the simplest to build and the soft rig recommended for long passages.
- **[Sloop](soft%20Sail/#sloop)**, 0.49 m²: main and self-tacking jib on a mast with shrouds and a split backstay, for lake trials and racing.

A fourth rig is a candidate, on the same mast position:

- **[Asymmetric wing](asymmetric%20wing/)**, ≈ 0.29 m², designed by Prof. Paul H. Miller, U.S. Naval Academy: a rigid wing with a crescent-shaped section and no tail, turned by an actuator at the mast. There are two alternatives, [V3.2](asymmetric%20wing/V3.2/), with deeper camber, and [v4](asymmetric%20wing/v4/), flatter and with round edges. The construction drawings are here; the drive is not designed yet.

<p align="center"><a href="rigid%20wing%20Sail/"><img src="rigid%20wing%20Sail/rigid_wing_v2.png" alt="Rigid wing v2: ribs, balsa nose and foam upper wing, with the tail aft and the lead counterweight forward" width="420"></a></p>
<p align="center"><em>The rigid wing v2, rendered from the CAD. The outer glass skin is not shown.</em></p>

<p align="center"><a href="soft%20Sail/"><img src="soft%20Sail/balanced_lug.png" alt="Balanced lug on the V3 hull, side view" width="380"> <img src="soft%20Sail/sloop.png" alt="Sloop on the V3 hull, side view" width="380"></a></p>
<p align="center"><em>The two soft rigs, balanced lug and sloop, to scale on the V3 hull.</em></p>

### Construction details

- **Hull and fin:** two ways to build them, a [printed hull](Maximoop-nextgen-hull/printed-hull/) with glass outside or a printed [female mould](Maximoop-nextgen-hull/female-mould/).
- **Ballast:** a 10.5 kg lead casting that forms the tip of the fin, joined with stainless studs.
- **Rudder:** hung on the transom, balanced at 25 %, with no stock through the hull bottom.
- **Rudder drive:** a 120 x 120 mm stern hatch whose lid carries the actuator, so [different drives](rudder%20drive/) can be swapped.
- **Deck:** a 300 x 200 mm main hatch under a hinged solar panel.
- **Watertight bulkheads** 500 mm aft of the stem head, with a closed mast box, and 1125 mm aft, behind the rudder hatch. The aft end also needs reserve buoyancy.
- **Power:** 3S6P lithium-ion battery, 162 Wh, with solar charging. Low consumption is a rule for every design choice.

### Documentation

**Still to be added: the updated electrical architecture.**

| Subject | Status |
|---|---|
| Print sets for the hull, fin and female mould, with build notes | Here |
| Rigid wing CAD (STEP), version without flap | [Here](rigid%20wing%20Sail/) |
| Soft rig design, balanced lug and sloop (A4 document, no CAD yet) | [Here](soft%20Sail/) |
| Construction drawings, rev 1.9 (A3 to scale, and A4): hull, appendages and the first three rigs | [Here](drawing%20plans/) |
| Asymmetric wing, V3.2 and v4: construction drawings (A3) and 1:1 templates (DXF); v4 also as STEP | [Here](asymmetric%20wing/) |
| Design decisions log | [Here](design-decisions.md) |
| Lines plan, bulkheads and hydrostatics | On sheets A-02 to A-04 and A-08 of the [drawings](drawing%20plans/), and as [CSV files](weight%20and%20stability/#hull-data). First version, with bulkhead templates, in [`plans/`](https://github.com/hernancurras/maximoop/tree/main/plans) of the reference repository |
| Wing study | [Computed performance](rigid%20wing%20Sail/performance.md) and [build notes](rigid%20wing%20Sail/build-notes.md) |
| Rudder, actuator and servo studies | [Here](rudder%20drive/). Rudder drawing on sheet A-06 of the [drawings](drawing%20plans/) |
| Weight schedule and stability | [Here](weight%20and%20stability/). Ballast table on sheet A-05 of the [drawings](drawing%20plans/) |
| Solar array | [Here](solar%20power/) |
| Electrical architecture | First version in [`diagrams/`](https://github.com/hernancurras/maximoop/tree/main/diagrams) of the reference repository |

Where the two repositories differ, this one is newer. For example, the reference repository shows the rudder with 28 % balance, and here it is 25 %. It also gives 1088.0 mm for the length on the waterline. The drawings here, measured on the same surface, give about 1093 mm.

## Credits

MaxiMOOP is a joint design effort between Prof. Paul Miller, from the U.S. Naval Academy, and Aberystwyth University, specifically for autonomous sailing. The authors of the MaxiMOOP paper [1] are Paul Miller, Matthew Hamlet, Colin Sauzé, Mark Neal, David Capper, Daniel Clark, Ashley Iles and Louis Taylor.

The [asymmetric wing](asymmetric%20wing/) is the design of Prof. Paul H. Miller, U.S. Naval Academy. The concept was published with C. Judge, D. Sewell and S. Williamson [5].

## License

MIT, with the same notice as the reference repository. See [`LICENSE`](LICENSE).

## References

1. P. Miller, M. Hamlet, C. Sauzé, M. Neal, D. Capper, D. Clark, A. Iles, L. Taylor, "MaxiMOOP: A Multi-Role, Low Cost and Small Sailing Robot Platform", in *Robotic Sailing 2014: Proceedings of the 7th International Robotic Sailing Conference* (IRSC 2014), Galway, Ireland, 2014. https://www.sailbot.org/wp-content/uploads/2017/06/irsc2014-maximoop.pdf
2. MaxiMOOP reference designs, plans and diagrams: https://github.com/hernancurras/maximoop
3. MaxiMOOP V3 remixed for 3D printers, with the mould, Printables: https://www.printables.com/model/1989522-maximoop-v3-autonomous-sailing-open-water-platform
4. MaxiMOOP hull family (print-ready STL files and editable STEP files), Printables: https://www.printables.com/model/1305302-maximoop-autonomous-sailing-open-water-platform
5. P. Miller, C. Judge, D. Sewell, S. Williamson, "An Alternative Wing Sail Concept for Small Autonomous Sailing Craft", in *Robotic Sailing 2017: Proceedings of the 10th International Robotic Sailing Conference*, Springer, 2018. https://doi.org/10.1007/978-3-319-72739-4_1
