# Design decisions

The decisions behind the next generation MaxiMOOP, with the reason for each one. The numbers D1 to D16 are the ones used on the [drawings](drawing%20plans/).

**This is a design in progress. Nothing here has been built or tested. Figures are computed or estimated.**

Positions are in mm: **u** aft of the stem head, **z** above the design waterline (DWL).

| No. | Decision | Status |
|---|---|---|
| [D1](#d1-rudder-hung-on-the-transom) | Balanced rudder hung on the transom | Decided |
| [D2](#d2-electrical-architecture) | Electrical architecture: 3S6P battery, MPPT, 5 V at 5 A | Decided, two points open |
| [D3](#d3-low-energy-is-a-requirement) | Low energy is a requirement for every choice | Decided |
| [D4](#d4-first-choice-rig-free-rotating-wing-with-a-tail) | First-choice rig: free-rotating wing with a tail | Decided |
| [D5](#d5-main-hatch-under-a-hinged-solar-panel) | Main hatch 300 x 200 under a hinged solar panel | Decided |
| [D6](#d6-mast-at-u-480) | Mast at u 480 | Decided, to confirm on the water |
| [D7](#d7-solar-array-of-36-small-cells) | Solar array of 36 small cells, or a 10 W panel for trials | Decided |
| [D8](#d8-watertight-bulkheads) | Watertight bulkheads at u 500 and u 1125, and reserve buoyancy | Decided, position of the buoyancy open |
| [D9](#d9-wing-on-a-fixed-stub-with-the-foot-cut-back) | Wing on a fixed stub, with the foot cut back | Decided |
| [D10](#d10-counterweight-level-with-the-tail-boom) | Counterweight level with the tail boom | Decided |
| [D11](#d11-tail-of-125-x-400) | Tail of 125 x 400 | Decided |
| [D12](#d12-stern-hatch-for-the-rudder-drive) | Stern hatch for the rudder drive | Decided |
| [D13](#d13-rudder-balance-of-25-) | Rudder balance of 25 % | Decided |
| [D14](#d14-a-rudder-servo-for-each-stage) | A rudder servo for each stage | Decided |
| [D15](#d15-split-backstay-for-the-sloop) | Split backstay, sloop only | Decided, if the sloop is built |
| [D16](#d16-hull-laminated-in-glass) | Hull laminated in glass | Decided for the first hull |

## D1. Rudder hung on the transom

The rudder hangs on the transom, on a vertical axis at u 1205, and part of the blade lies ahead of the axis to reduce the load on the servo. It replaces the spade rudder of the 2019 model of the V3.

- **Why:** there is no tube through the bottom of the hull and no bearing under water. The rudder comes off for transport. The MaxiMOOP Dewi, of Aberystwyth University, already used a transom-hung rudder.
- **Blade:** NACA 0012, 270 span, chord 140 to 100, 0.0324 m². Sheet A-06.
- **Open:** pintles, gudgeons and the core of the blade. Protection against weed is [P4](open-points.md#p4-weed-on-the-rudder).

## D2. Electrical architecture

Corrections to the first version of the diagrams, which is in [`diagrams/`](https://github.com/hernancurras/maximoop/tree/main/diagrams) of the reference repository.

| Subject | Decision |
|---|---|
| Battery | Li-ion 3S6P, 18 cells 18650: 10.8 V, 15 Ah, 162 Wh |
| 5 V supply | 5 A instead of 1 A. The Raspberry Pi alone needs a 2.5 A supply |
| Solar charging | An MPPT controller for 3S between the panel and the battery. A BMS does not regulate charging |
| LoRa radio | 915 MHz in Argentina, on the boat and on shore. 868 MHz is the European band |
| Serial ports of the Arduino Mega | The environment sensors move to I²C, so the three free ports are enough |
| 12 V supply | Optional, only for a wind sensor that needs it. No actuator uses 12 V |
| WiFi | Only for debugging and loading code. Off during missions |

**Open:** the separate supply for the servos (8.4 V at most) and the logic level between the Pi and the microcontrollers. Whether the Pi stays on during a mission is [P6](open-points.md#p6-raspberry-pi-on-missions).

## D3. Low energy is a requirement

Every load has to justify its consumption, and whatever is not needed to navigate can be switched off. Actuators should not use energy to hold a position if it can be avoided. This is behind the balanced rudder, the self-trimming wing and the panel voltage.

## D4. First-choice rig: free-rotating wing with a tail

- **Why:** the actuator moves only the tail, not the whole load of the sail. If it fails, the wing swings into the wind. A wing of 0.3 m², of another section and without a tail, was already tried on a MaxiMOOP by the U.S. Naval Academy (Robotic Sailing 2017).
- **Version to build:** tail only. A flap of 30 % linked to the tail would add about 5–20 % to the average speed towards a target in the prediction model, most in light wind. It stays as a later version, and the ribs carry its hinge line.
- **Alternatives kept:** the two [soft rigs](soft%20Sail/), on the same mast position. The [asymmetric wing](asymmetric%20wing/) of Prof. Paul H. Miller, USNA, is a candidate that is not decided. It has two versions, V3.2 and v4.
- **Open:** power and signal across the rotating joint. A slip ring is drawn. The evidence for a symmetric section is [P1](open-points.md#p1-evidence-for-the-symmetric-wing).

CAD in [`rigid wing Sail/`](rigid%20wing%20Sail/), with the [computed performance](rigid%20wing%20Sail/performance.md) and the [build notes](rigid%20wing%20Sail/build-notes.md).

## D5. Main hatch under a hinged solar panel

One hatch of 300 x 200 with R20 corners, at u 525–825, over the battery and the electronics. The clear opening is 270 x 170, and every module must pass through it.

- **Why one panel over it:** the panel covers most of the deck aft of the mast and opens like the bonnet of a car, with the hinge near the mast. It is only a cover: the seal is on the hatch below, so the boat stays watertight if the panel is damaged.
- **Rounded corners** avoid the stress peak of a square corner in a 3 mm deck, and bend the gasket evenly.
- **Rejected:** a removable deck of 710 x 269, too large to seal.
- **To open it:** turn the wing athwartships first.

## D6. Mast at u 480

All the rigs use the same foot, on the centreline at u 480.

- **Why:** the centre of lateral resistance is at about u 545–575, and the sail force should act 3–7 % of the waterline length ahead of it. The prediction model gives the best results between u 460 and 500.
- **Limit:** with the bulkhead of D8 the mast can still move forward, to u 465, but not aft.
- **Check before bonding the foot:** sail under radio control with a temporary step. Aim for 0 to +2° of rudder (slight weather helm) in 4–6 m/s of wind.

## D7. Solar array of 36 small cells

36 cells of 62 x 62 in one series string, on a panel of 640 x 269 at u 510–1150: about 27 Wp and 19 V.

- **Why small cells:** the total power hardly changes with the size of the cell, but the voltage does. Ten whole cells of 125 mm give 5.7 V. With 36 small ones the panel stays near 17 V when it is hot, above the 12.6 V of the full battery, so an ordinary step-down MPPT works.
- **Shade:** the wing sweeps over the first four of the nine rows of cells, and one shaded cell limits the whole string. It needs bypass diodes every two or three cells.
- **Controller:** a CN3722 module for lake trials and a Genasun GV-5 for a mission. The open-circuit voltage, 23 V, is above the 22 V recommended for the GV-5, so use 34 cells with it.
- **For trials and short passages (D7-B):** one commercial 10 W, 12 V panel on the aft end of the same lid, at u 809–1150. It uses the same controller and wiring. It weighs about 1.1 kg, high and aft.

Details in [`solar power/`](solar%20power/).

## D8. Watertight bulkheads

- **Forward, at u 500,** with a closed box around the mast foot. A leak at the mast stays in the box or in the forward compartment, which has no hatch.
- **Aft, at u 1125,** behind the rudder hatch. It isolates the fittings of the transom, but it holds only about 1.7 L.
- **Reserve buoyancy of about 7 L** aft of the main hatch, because the aft bulkhead does not limit the flooding of the centre. Its place is still open, see [P5](open-points.md#p5-place-of-the-reserve-buoyancy).
- **Why not a bulkhead at u 800 or 900:** both were studied and hold more buoyancy, but they get in the way of the sheet loop of the sloop, and the one at u 800 also of the main hatch.

Volumes in [`weight and stability/`](weight%20and%20stability/).

## D9. Wing on a fixed stub, with the foot cut back

- **Stub:** an aluminium tube Ø25 x 2.5 fixed in the hull up to rib R3, 285 above the wing foot. The wing turns on it and lifts off for transport. Nothing turns through the deck, so there is no seal to leak.
- **Why up to R3 and not R2:** the bearings are further apart. In a 20 m/s gust the upper one takes 171 N instead of 250 N, and the wing tip moves 19 mm instead of 31.
- **Foot:** the trailing edge is cut from 200 aft of the axis at the foot up to rib R2. With the wing across the boat, the uncut foot touched the water at 31° of heel. Now it touches at 46°, after the tail. It costs 4.7 % of the area.

## D10. Counterweight level with the tail boom

The lead goes at the height of the tail boom, at R3. It is 269 g, 330 ahead of the axis.

- **Why:** the mass of the lead balances the wing at rest, but its height matters when the boat rolls. With the lead low and the tail high, every roll twists the wing. At the height of the boom the effect is less than half of that with the lead at the foot. Placing it higher, at R5, would cancel it, at the cost of more weight aloft.

## D11. Tail of 125 x 400

- **Why:** the tail has more than enough force to move the wing. Its size sets how firmly the wing holds its angle. A shorter and wider tail lowers the top by 125 mm against the first version of 117 x 525.
- **Cost:** about 25 % less stiffness. The wing should settle within about 0.35° in light wind instead of 0.26°.

The options are on sheet B-03.

## D12. Stern hatch for the rudder drive

A second hatch, 120 x 120 with R20 corners, at u 990–1110. Its lid carries the rudder actuator, as one of three modules: A, sealed shaft; B, servo outside; C, magnetic coupling.

- **Why:** the choice of actuator can change without touching the hull, and each module can be tested on the bench with its own lid. The hatch also gives access to the stern.
- **Use:** B first, C on the bench for long missions, A only for bench and training.

Details in [`rudder drive/`](rudder%20drive/).

## D13. Rudder balance of 25 %

The axis goes at 25 % of the chord instead of 28 %. The blade and the area do not change.

Estimated moment at the stock at 1.5 m/s. Positive means that the blade returns to the centre:

| Balance | 5° | 15° | 30° |
|---|---|---|---|
| 0 % | +0.36 | +1.31 | +1.98 N·m |
| 20 % | +0.10 | +0.52 | +1.04 N·m |
| **25 %** | **+0.04** | **+0.33** | **+0.80 N·m** |
| 28 % | 0.00 | +0.21 | +0.66 N·m |
| 40 % | −0.16 | −0.25 | +0.09 N·m |

- **Why:** at 28 % the blade has no tendency to centre at small angles, where it spends most of the time, and an error of 2 mm in the axis is enough to reverse it. At 25 % it returns on its own, so a servo without power leaves the rudder near the centre.
- **Cost:** a stronger servo. The peak is about 2.2 N·m at 30°, surfing at 2.5 m/s.

## D14. A rudder servo for each stage

| Stage | Servo | Module |
|---|---|---|
| Bench and training | TowerPro MG996R | A |
| Training with the servo outside | Hitec HS-646WP | B |
| Lake trials in wind | Savöx SW-1210SGP at 7.4 V | B, or A and C |
| Mission | Blue Trail SER-2010 or SER-2020 | B |

- **Why:** a mission needs at least 25 kg·cm at the stock, to stay above the surfing peak. The two first servos give about half of that peak. They are cheap and enough for light wind, with limits on angle and speed.

- **Open:** the servo inside the mission units, [P2](open-points.md#p2-servo-inside-the-mission-unit), and the overload protection of module B, [P3](open-points.md#p3-overload-protection-in-module-b).

Limits and torques in [`rudder drive/`](rudder%20drive/#servos).

## D15. Split backstay for the sloop

Only for the [sloop](soft%20Sail/#sloop): a backstay from the masthead that splits in two and lands at u 1175, 120 to each side.

- **Why:** the shrouds hold the mast badly against forward loads. Running in a 20 m/s gust the backstay carries about 110 N. Without it each shroud would see about 430 N.
- **Cost:** it has to be unhooked to lift the solar panel. The other rigs do not use it, because they must turn freely.

## D16. Hull laminated in glass

- **Laminate assumed:** 800 g/m² of glass, about 1.2 mm.
- **Resins for the first hull:** polyester for the hull laminate, to cut the cost, and epoxy for the deck, the bulkheads, every bond and the barrier coats below the waterline. Always epoxy over cured and sanded polyester, never the other way round.
- **For ocean passages,** epoxy throughout is the better choice.
- **First, test polyester on a sample of the printed PETG mould.** The [printed hull](Maximoop-nextgen-hull/printed-hull/) stays as another way to build it.
- The [anchorages of the sloop](soft%20Sail/#anchorages-in-a-laminated-glass-hull) are designed for this hull, not for the printed one.
