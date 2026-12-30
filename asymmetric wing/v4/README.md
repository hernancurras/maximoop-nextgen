# Asymmetric wing v4 (drawings rev 0, 2026-12-30)

The wing of the model "MaxiMOOP wing v4", by **Prof. Paul H. Miller, U.S. Naval Academy (USNA)**: flatter camber, round edges, rounded tip, and a mast that ends 610 mm up. See the [comparison with V3.2](../README.md#the-two-versions), how it works, the loads and the open points in the [main page of this rig](../README.md).

**Not built or tested. Have someone qualified check the design before you use it.**

<p align="center"><img src="asymmetric_wing_v4.png" alt="Asymmetric wing v4 on the V3 hull: side elevation and view from astern" width="620"></p>
<p align="center"><em>Side elevation, with the wing drawn fore and aft for clarity, and view from astern with the wing across the boat.</em></p>

| File | Content |
|---|---|
| [`MaxiMOOP_V3_asymmetric_wing_v4_A3.pdf`](MaxiMOOP_V3_asymmetric_wing_v4_A3.pdf) | Nine A3 sheets. Print at 100 % ("actual size"). |
| [`MaxiMOOP_V3_asymmetric_wing_v4_1to1.dxf`](MaxiMOOP_V3_asymmetric_wing_v4_1to1.dxf) | Templates, wing outline, foot plate, flange and hub at 1:1, in mm, for laser or CNC cutting. |
| [`MaxiMOOP_wing_v4.step`](MaxiMOOP_wing_v4.step) | Prof. Miller's wing as one closed solid, in mm, converted from his Rhino model "MaxiMOOP wing v4". |

| Sheet | Title | Scale on A3 |
|---|---|---|
| C-01 | General arrangement, rotation and main data | 1:10 |
| C-02 | Wing shape: outline, edge view and offsets | 1:4 |
| C-03 | Sections and offsets | 1:2 |
| C-04 | Structure and lay-up | 1:6, details 1:1 to 4:1 |
| C-05 | Mast, bearing cartridge and deck fit | 1:1, mast 1:4 |
| C-06.1 | Hot-wire templates, lower wing and foot plate | 1:1 |
| C-06.2 | Hot-wire templates, upper wing and tip | 1:1 |
| C-07 | Foam cutting, build sequence and acceptance checks | 1:10, 1:5, 1:2 |
| C-08 | Parts list, masses, loads and open points | – |

**C-06.1 and C-06.2 are templates.** Before cutting, check the 100 mm bar and the 50 x 50 square with a ruler.

The sections were measured on the surfaces of the model. They match its own templates within 0.1 mm.

**About the STEP file**

- It is the outer shape only: no foam split, wooden edges, mast or hub. Those are in the drawings.
- The slot for the mast is 16.3 mm wide and 610 mm high, and it is open on both faces, as in the original.
- The origin is at the foot, on the centreline. X is the thickness, Y the chord and Z points up. The mast axis is at X = -8, Y = 0.
- The surfaces are the original ones, scaled from inches. The gaps between them, up to 0.14 mm at the foot, were closed to make the solid. The solid is 933.2 mm high and has a volume of 3.33 dm³.
- The template curves and the dimensions of the original are not in the STEP. Use the drawings and the DXF for them.

<p align="center"><img src="asymmetric_wing_v4_sections.png" alt="Seven sections of the v4 wing from foot to tip, crescent shaped with round edges and the mast at mid-chord" width="560"></p>
