# MaxiMOOP next generation

Print-ready parts for the MaxiMOOP V3, a 1.19 m autonomous sailing boat. There are two ways to build the same hull and fin, and both end in the same cast lead tip.

**Status (2026-12-30): nothing here has been printed, cast or tested. Have someone qualified check the design before you use it.**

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

## Lead tip, the same in both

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

The geometry comes from `maximoopv3-2.igs`, in [hernancurras/maximoop](https://github.com/hernancurras/maximoop). MaxiMOOP: Prof. Paul Miller, U.S. Naval Academy, and Aberystwyth University.
