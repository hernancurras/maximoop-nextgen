# Asymmetric wing sail: two versions (2026-12-30)

A rigid wing with a crescent-shaped section, turned by an actuator at the mast. **The wing is the design of Prof. Paul H. Miller, U.S. Naval Academy (USNA).** The drawings here adapt it to the mast position of this boat. It is a **candidate fourth rig**; the [rigid wing with a tail](../rigid%20wing%20Sail/) is still the first choice.

**There are two alternatives, [V3.2](V3.2/) and [v4](v4/).** They share the idea, the mast, the bearing cartridge and the drive, so either one fits the same boat.

**This is a design study. The versions drawn here have not been built or tested, and the drive that turns the wing is not designed yet. Have someone qualified check the design before you use it.**

<p align="center"><img src="versions_compared.png" alt="Sections and outlines of the two wings on top of each other: V3.2 is deeper and has sharp edges and a flat top, v4 is flatter with round edges and a rounded tip" width="760"></p>
<p align="center"><em>V3.2 in black, v4 in dashed red. Left, sections at the foot and 600 mm up. Right, outlines. The two views are not at the same scale.</em></p>

## The two versions

| Item | [V3.2](V3.2/) | [v4](v4/) |
|---|---|---|
| Source | Wing in the model "MaxiMOOPv3 for Toby 2019" | Model "MaxiMOOP wing v4" |
| Area | 0.296 m² | 0.290 m² |
| Height | 900 mm, flat top | 933 mm, rounded tip |
| Chord, foot / 600 mm up | 420 / 299 mm | 413 / 287 mm |
| Mean camber, foot / 600 / 900 mm up | 6.0 / 9.9 / 11.7 % | 4.3 / 7.2 / 8.6 % |
| Edges | Sharp | Round, about R 2.5 |
| Thickness at the mast | 16 mm | 16 mm |
| Mast inside the wing | Full height, tube of 1155 mm | 610 mm, tube of 865 mm |
| Foam core | Six halves | Four halves, one upper piece and a tip block |
| Turning mass with the hub, estimated | ≈ 0.56 kg | ≈ 0.54 kg |
| Drawings | 5 sheets, D-01 to D-05 | 9 sheets, C-01 to C-08 |
| 3D model | [2019 model, Rhino](https://github.com/hernancurras/maximoop/blob/main/original-designs/MaxiMOOPv3%20for%20Toby%202019.3dm), in the reference repository | [STEP](v4/MaxiMOOP_wing_v4.step) |

"V3.2" and "v4" are versions of the wing, not of the hull. V3.2 is the name used in this repository for the 2019 wing.

**The main difference is the camber.** V3.2 is hollower, which should give more lift and also more drag. The faces differ by up to 8 mm. The two have not been compared by calculation or on the water. The round edges of v4 are easier to build and harder to damage.

**The V3.2 drawings lean on the v4 set** for the cartridge, the hub and the drive (C-05), and for the build sequence and the checks (C-07). Download both.

## How it works

- The section is the same fore and aft, with the mast at mid-chord. Either edge can meet the wind, so the leading edge swaps on each tack.
- The convex face always looks towards the forward half of the boat. The mast needs about 150° of rotation in all.
- Close hauled and reaching, it works as a wing. In the wind tunnel [1] a wing of this family stalled at 12°, with a maximum lift coefficient of 1.10.
- Running, it stands across the boat with the hollow face to the wind, like a square sail. The drag coefficient reached 1.71 [1].
- **It does not swing into the wind by itself.** If the drive stops, the wing stays loaded. The wing with a tail does not have this problem.
- It can be caught aback when the bow goes through the wind, so the control code needs a way to recover.

## Loads, hand calculation

| Case | V3.2 | v4 |
|---|---|---|
| 20 m/s gust, wing across the wind | 124 N, 56 N·m at the deck, 237 MPa in the tube | 122 N, 56 N·m, 234 MPa |
| Knockdown, 1 m/s through the water | ≈ 158 N, ≈ 72 N·m, ≈ 300 MPa | ≈ 155 N, ≈ 71 N·m, ≈ 300 MPa |

**Buy a carbon tube of Ø16 x 1.6 with a stated bending strength of at least 600 MPa.** The section leaves no room for a thicker one. Fatigue, flutter, breaking waves and impact have not been checked.

## Who designed what

| Part | Source |
|---|---|
| Outer shape and mast position in the wing, both versions | Prof. Paul H. Miller, USNA, from the two models |
| Concept, carbon mast Ø16 x 1.6, foam core, 80 g/m² glass on each side | Miller, Judge, Sewell and Williamson, 2017 [1] |
| Split of the foam, wooden edges, plates, patches, bearing cartridge, drive hub and build order | Proposals made for this boat, untested |

## Open points, both versions

- **Drive.** It has to turn the mast 150°, hold about 6 N·m (60 kg·cm) in a 20 m/s gust, and not turn back when the power fails.
- **Fail-safe.** Accept that the wing does not feather, or design a release.
- **Which version.** Sail both on the same mast foot, or compare them by calculation first.
- **Balance.** The lift is expected 20 to 35 mm ahead of the mast, which may give slight lee helm. Test under radio control first.
- **Strong wind.** Both are full size, for lake trials, and cannot be reefed.
- **Mast socket.** The drawings assume a bore of 25.2 mm. Measure it before turning the cartridge. The mast foot has not been checked for the knockdown.
- **Solar panel.** It has to stay below the wing foot inside a radius of 210 mm around the mast.
- **Weight and stability** with this rig have not been calculated.

## Credit and license

Wing design: **Prof. Paul H. Miller, U.S. Naval Academy (USNA)**, with C. Judge, D. Sewell and S. Williamson for the 2017 study.

**License: MIT**, the same as the rest of the repository. See [`LICENSE`](../LICENSE).

- **V3.2:** the 2019 model is public in the reference repository, also under MIT: [`MaxiMOOPv3 for Toby 2019.3dm`](https://github.com/hernancurras/maximoop/blob/main/original-designs/MaxiMOOPv3%20for%20Toby%202019.3dm).
- **v4:** Prof. Miller shared the model for this project. It is here as a [STEP file](v4/MaxiMOOP_wing_v4.step). The MIT license is assumed for it, and his express confirmation is pending.

1. P. Miller, C. Judge, D. Sewell, S. Williamson, "An Alternative Wing Sail Concept for Small Autonomous Sailing Craft", in *Robotic Sailing 2017: Proceedings of the 10th International Robotic Sailing Conference*, Springer, 2018. https://doi.org/10.1007/978-3-319-72739-4_1
