# MaxiMOOP next generation

A 1.19 m autonomous sailing boat **based on the MaxiMOOP V3**. It keeps the V3 hull and fin shape, and adds new rigs, new construction details and the documentation of the design work done after the V3.

**Status (2026-12-30): this is a design in progress. Nothing here has been printed, cast or tested. Have someone qualified check the design before you use it.**

## What comes from the V3

The hull and fin shape: 1190 mm long, 356 mm maximum beam, 475 mm draft, flat deck. The source is the V3 surface model, `maximoopv3-2.igs`.

## What is new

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

Work done after the V3, to be added to this repository. **Only the print sets are here so far.**

- [x] Print sets for the hull, fin and female mould, with build notes
- [ ] Design decisions log
- [ ] Lines plan, bulkhead templates and hydrostatics
- [ ] Construction drawings, A3
- [ ] Wing and soft rig studies and drawings
- [ ] Rudder, actuator and servo studies
- [ ] Weight schedule, ballast and stability
- [ ] Electrical architecture and solar array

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

## Files

- `printed-hull/` and `female-mould/`: a README with the build order and a table per piece, and the STL files sorted by printer.
- `large_printer_300x300x250/` and `small_printer_200x200x200/`: the bed size in mm that each piece fits. Every STL is in millimetres, at true scale and already turned to its print side.
- `generator/`: the scripts that made the parts, for reference. They do not run as they are: they use fixed paths and intermediate files that are not included, and they need the source surface.

PETG is the intended material. PLA softens near 55 °C.

## Coordinates

`u` is the distance aft of the stem head and `z` the height above the design waterline, both in mm.

## Source and credit

The hull and fin geometry comes from `maximoopv3-2.igs`, in [hernancurras/maximoop](https://github.com/hernancurras/maximoop). MaxiMOOP: Prof. Paul Miller, U.S. Naval Academy, and Aberystwyth University.
