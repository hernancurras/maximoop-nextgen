# Asymmetric wing sail (rev 0, 2026-12-30)

A rigid wing with a crescent-shaped section, turned by an actuator at the mast. **The wing is the design of Prof. Paul H. Miller, U.S. Naval Academy (USNA).** The drawings here adapt it to the mast position of this boat. It is a **candidate fourth rig**; the [rigid wing with a tail](../rigid%20wing%20Sail/) is still the first choice.

**This is a design study. The version drawn here has not been built or tested, and the drive that turns the wing is not designed yet. Have someone qualified check the design before you use it.**

<p align="center"><img src="asymmetric_wing.png" alt="Asymmetric wing on the V3 hull: side elevation and view from astern" width="620"></p>
<p align="center"><em>Side elevation, with the wing drawn fore and aft for clarity, and view from astern with the wing across the boat.</em></p>

## Files

| File | Content |
|---|---|
| [`MaxiMOOP_V3_asymmetric_wing_A3.pdf`](MaxiMOOP_V3_asymmetric_wing_A3.pdf) | Nine A3 sheets. Print at 100 % ("actual size"). |
| [`MaxiMOOP_V3_asymmetric_wing_1to1.dxf`](MaxiMOOP_V3_asymmetric_wing_1to1.dxf) | Templates, wing outline, foot plate, flange and hub at 1:1, in mm, for laser or CNC cutting. |
| [`asymmetric_wing.png`](asymmetric_wing.png) | The picture above. |
| [`asymmetric_wing_sections.png`](asymmetric_wing_sections.png) | The seven sections of sheet C-03. |

## Sheets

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

## Who designed what

| Part | Source |
|---|---|
| Outer shape and mast slot | Prof. Paul H. Miller, USNA, model "MaxiMOOP wing v4" |
| Concept, carbon mast Ø16 x 1.6, foam core, 80 g/m² glass on each side | Miller, Judge, Sewell and Williamson, 2017 [1] |
| Split of the foam, wooden edges, foot plate, patches, bearing cartridge, drive hub and build order | Proposals made for this boat, untested |

The sections were measured on the surfaces of the model. They match its own templates within 0.1 mm.

## How it works

<p align="center"><img src="asymmetric_wing_sections.png" alt="Seven sections of the wing from foot to tip, all crescent shaped, with the mast at mid-chord" width="560"></p>

- The section is the same fore and aft, with the mast at mid-chord. Either edge can meet the wind, so the leading edge swaps on each tack.
- The convex face always looks towards the forward half of the boat. The mast needs about 150° of rotation in all.
- Close hauled and reaching, it works as a wing. In the wind tunnel [1] it stalled at 12°, with a maximum lift coefficient of 1.10.
- Running, it stands across the boat with the hollow face to the wind, like a square sail. The drag coefficient reached 1.71 [1].
- **It does not swing into the wind by itself.** If the drive stops, the wing stays loaded. The wing with a tail does not have this problem.
- It can be caught aback when the bow goes through the wind, so the control code needs a way to recover.

## Main data

| Item | Value |
|---|---|
| Area / aspect ratio | 0.290 m² / 3.0 |
| Span | 933 mm |
| Chord, foot / 610 up / 900 up | 413 / 284 / 172 mm |
| Mean camber, foot / 610 up / 900 up | 4.3 / 7.2 / 8.6 % of the chord |
| Thickness at the mast | 16 mm |
| Mast | Carbon Ø16 x 1.6, 865 mm long, 610 of it inside the wing |
| Position | Mast at u 480, foot 47 mm above the deck |
| Turning mass, estimated | ≈ 0.54 kg with the hub. The 0.3 m² wing of the paper weighed 0.68 kg |

## Loads, hand calculation

| Case | Force | Moment at the deck | Stress in the tube |
|---|---|---|---|
| 20 m/s gust, wing across the wind | 122 N | 56 N·m | 234 MPa |
| Knockdown, 1 m/s through the water | ≈ 155 N | ≈ 71 N·m | ≈ 300 MPa |

**Buy a tube with a stated bending strength of at least 600 MPa.** The section leaves no room for a thicker one. Fatigue, flutter, breaking waves and impact have not been checked.

## Open points

- **Drive.** It has to turn the mast 150°, hold about 6 N·m (60 kg·cm) in a 20 m/s gust, and not turn back when the power fails.
- **Fail-safe.** Accept that the wing does not feather, or design a release.
- **Balance.** The lift is expected 20 to 35 mm ahead of the mast, which may give slight lee helm. Test under radio control first.
- **Strong wind.** This is the full size, for lake trials, and it cannot be reefed.
- **Mast socket.** The drawings assume a bore of 25.2 mm. Measure it before turning the cartridge. The mast foot has not been checked for the knockdown.
- **Solar panel.** It has to stay below the wing foot inside a radius of 207 mm around the mast.
- **Weight and stability** with this rig have not been calculated.

## Credit and license

Wing design: **Prof. Paul H. Miller, U.S. Naval Academy (USNA)**, with C. Judge, D. Sewell and S. Williamson for the 2017 study.

**License: MIT**, the same as the rest of the repository. See [`LICENSE`](../LICENSE). Prof. Miller shared the wing model for this project. The MIT license is assumed for its shape, and his express confirmation is pending.

1. P. Miller, C. Judge, D. Sewell, S. Williamson, "An Alternative Wing Sail Concept for Small Autonomous Sailing Craft", in *Robotic Sailing 2017: Proceedings of the 10th International Robotic Sailing Conference*, Springer, 2018. https://doi.org/10.1007/978-3-319-72739-4_1
