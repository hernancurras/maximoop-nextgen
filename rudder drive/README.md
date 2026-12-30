# Rudder drive: stern hatch and three actuator modules

How the actuator turns the transom-hung rudder. The deck pass-through is in the lid of a small stern hatch, so each way of coupling the actuator is a module that can be swapped without touching the hull.

**This is a design in progress. Nothing here has been built or tested. Have someone qualified check the design before you use it.**

<p align="center"><img src="rudder_hatch_modules.png" alt="Stern plan with the rudder hatch, crank, pushrod and tiller, and a section through the lid with modules A, B and C" width="800"></p>

The rudder, the hatch and the servo table are drawn to scale on sheets A-06 and A-07 of the [drawings](../drawing%20plans/). Positions are in mm: **u** aft of the stem head, **z** above the design waterline.

## The three modules

| | A: sealed shaft | B: servo outside | C: magnetic coupling |
|---|---|---|---|
| Actuator | Inside, under the lid | Outside, on top of the rudder stock | Inside, under the lid |
| Through the deck | A turning Ø6 shaft with a lip seal | One sealed connector | Nothing |
| After a hard knock on the blade | Load goes to the gears | Load goes to the gears | The coupling slips and re-engages |
| Parts | All off the shelf | All off the shelf | Hubs have to be made |
| Use | Bench and training | **Build first** | Develop on the bench for long missions |

Scores, 5 is best. They are a judgement, not a measurement:

| Criterion | A | B | C |
|---|---|---|---|
| Watertight hull | 3 | 5 | 5 |
| Actuator survival | 5 | 3 (4 with a depth-rated servo and a guard) | 5 |
| Protection against knocks | 2 | 2 | 5 |
| Parts ready to buy | 4 | 5 | 2 |
| Service, with the stern hatch | 4 | 5 | 4 |
| Energy | 4 | 3 | 4 |
| Mass and trim | 4 | 3 | 4 |
| Building effort | 3 | 5 | 2 |
| Rough cost, US$ | 60–150 | 110 for trials, 400–500 for a mission | 80–150 plus sensor |

**Recommendation:** build B now, and develop C on the bench in parallel. Change to C if B lets water in during the soak test, or before the first passage of several weeks. A is not for missions: it is the only one with a dynamic seal, on a part of the deck that will often be wet.

## Stern hatch

| Item | Value |
|---|---|
| Position | On the centreline, u 990–1110, under the aft end of the solar panel |
| Lid | Flat G10, 120 x 120, corners R20; 3 thick for C, 3–5 for A and B |
| Clear opening | 80 x 80, R10 |
| Frame | G10, 4–6 thick, 135 square, bonded to the deck with a 6 mm ply doubler below |
| Seal | O-ring of about 105 x 2.5, NBR or EPDM, in a groove in the frame, squeezed 20–25 % |
| Fixing | 12 bolts M4 A4 into stainless inserts, and one dowel |
| Space for a module | 78 x 78 x 120 |
| Mass | About 150 g |

A commercial screw-in deck plate does not work here: it holds no fixed position and cannot take the loads of the pushrod.

**Common interface**, the same for every module:

- **Mechanical (A and C):** a 52 mm crank to port at u 1050, z ≈ +150, and a pushrod of about 155 mm to the 60 mm tiller arm. The torque ratio is 1.15. Crank ±40° gives about ±34° of rudder.
- **Electrical:** a 6-pin IP68 connector in the lid and the same 6-pin plug inside, with about 250 mm of spare cable.
- **On the rudder:** mechanical stops at ±40°, firmware limit at ±35°, and an angle sensor on the stock that does not depend on the servo. The crank needs at least ±48° of free travel, so that the tiller stops act first.

**To change a module:**

1. Turn the wing athwartships and lift the panel.
2. Release the pushrod and take out the 12 bolts.
3. Lift the lid with its module and unplug it.
4. Plug in the other module, grease the O-ring, fit the dowel and tighten the bolts evenly.
5. Connect the pushrod and sweep the rudder from end to end to calibrate it.

## Torque needed

Estimated moment at the rudder stock in kg·cm, for the 25 % balance. It grows with the square of the speed. 1 N·m is 10.2 kg·cm.

| Boat speed | 5° | 15° | 30° |
|---|---|---|---|
| 1.0 m/s | 0.2 | 1.5 | 3.6 |
| 1.5 m/s | 0.4 | 3.4 | 8.2 |
| 2.0 m/s | 0.7 | 6.0 | 14.5 |
| 2.5 m/s, surfing | 1.1 | 9.3 | 22.7 |

Going astern the balance reverses and the blade is driven hard over: about 2 kg·cm at 0.5 m/s and 6–10 at 1 m/s.

**For missions:** at least 25 kg·cm at the stock, which is at least 22 at the servo with modules A and C.

## Servos

Stall torques in kg·cm, from the manufacturers. "30° up to" is the boat speed at which 30° of rudder takes half the stall torque, which a servo can hold without overheating as a rule of thumb.

| Servo | Supply | Stall | At the stock | Stall / surfing peak | 30° up to | Water | Use |
|---|---|---|---|---|---|---|---|
| TowerPro MG996R | 6 V | 11 | 12.7 (A) | 0.56 | 1.3 m/s | Not sealed | Bench and training, module A |
| Hitec HS-646WP | 7.4 V | 11.6 | 11.6 (B) | 0.51 | 1.25 m/s | IP67 | Training with the servo outside |
| Savöx SW-1210SGP | 7.4 V | 32 | 32 (B) | 1.41 | 2.1 m/s | IP67 | Lake trials in wind |
| Blue Trail SER-2010 | To confirm | 29 | 29 (B) | 1.28 | 2.0 m/s | 200 m | Mission |
| Blue Trail SER-2020 | To confirm | 34 | 34 (B) | 1.50 | 2.2 m/s | 200 m | Long mission |

- **MG996R:** the servo rail can reach 8.4 V and would destroy it. Put a 6 V, 3 A regulator inside the module. Limit the rudder to ±20° above 1.3 m/s, and do not surf with it: the rudder would drive the servo back.
- **IP67** means 1 m of water for 30 minutes. On a long mission such a servo is a consumable.
- **Dynamixel XW540** was rejected: it needs 10–14.8 V, more than a discharged 3S battery gives, and draws about 0.4–0.5 W at rest.

## Notes for each module

**A, sealed shaft**

- Ø6 shaft in 316, PTFE bushing, double-lip FKM seal 6 x 12 x 4 with marine grease, and a rubber boot on top.
- The bushing takes the side load of the crank, not the servo.
- The seal wears with the cycles, and salt scratches the shaft. Change it on the bench.
- Any dry actuator fits, including a worm drive that holds the rudder without power.

**B, servo outside**

- The servo sits on the stock, in a stern bracket that also carries the upper bearing. There is no pushrod and no backlash.
- Add a low guard with drain holes against lines, sun and knocks.
- Insulate stainless screws from aluminium cases, with nylon washers or an anti-corrosion paste.
- Limit the current in the firmware, with a finite number of retries.
- Every 0.1 kg at u 1205 adds about 0.056 kg·m of trim by the stern.

**C, magnetic coupling**

| N45 magnets per hub | Slips at the coupling (kg·cm) | At the stock | Goes with |
|---|---|---|---|
| 4 x Ø15 x 6 at radius 18 | 6.1 | 7.1 | MG996R |
| 4 x Ø20 x 5 at radius 22, steel plates behind | 15–20 | 17–23 | Savöx at 7.4 V. The design choice |
| 4 x Ø20 x 10 at radius 22, no plates | 24 | 28 | Savöx at 7.4 V, if the design choice slips when surfing |

- The slip torque must be above the normal load and below the stall torque of the servo. These values come from a magnetic model with a 5 mm gap, and the steel plates are an estimate. **Measure them on the bench.**
- Four magnets make two pole pairs. With the stops at ±40° the hubs can only come back to the right position. With three pairs or more they could latch one pole off.
- Bearings take the pull between the hubs, about 100 N, or 200 N with the thicker magnets.
- Pot the magnets fully in epoxy: nickel plating does not survive sea water.
- Keep magnetometers at least 0.5 m away. The model gives less than 0.05 µT there.

**For all three:** fittings only in 316, G10 or POM, with no brass or bronze, and one identical spare servo. Move the rudder less with a dead band and a duty cycle.

## Tests before choosing

1. Build a second hatch frame on a test tank, so that every module is tested with its own lid.
2. Soak each module for two weeks in salt water, cycling the rudder ±30°, then open it.
3. For C, measure the slip torque with a hanging scale.
4. Hit the blade at 30° with a sandbag pendulum and check the servo afterwards.
5. Measure the magnetic field at the position of the IMU.
6. Weigh every module and update the [weight schedule](../weight%20and%20stability/).

## What other boats found

| Boat | Rudder drive | Lesson |
|---|---|---|
| MOOP [1] | Servo inside, magnetic linkage | No hole for the rudder, but the assembly was hard and slow to build |
| Breizh Spirit 1 [2] | Actuators outside the hull | They were torn off and lost in a sea trial. Breizh Spirit 3 moved them into a box under the deck |
| Peruagus [3] | Two rudders on linear actuators | The team names failed rudder servos and lost rudders as the main causes of failure of small ocean craft |
| SeaLeon [4] | Worm drive with a slipping clutch | The clutch limited the peak loads, and the software stopped retrying after a set time |
| Dewi, a MaxiMOOP [5] | RC servo | A rudder servo failed, apparently burnt out. The one before had lasted more than three years |

## Open points

- Height of the panel above the hatch: at least 30 mm, or a recess for the crank and the pushrod.
- Connector, angle sensor and the bracket of module B.
- Supply voltage of the Blue Trail servos, against a servo rail of 8.4 V at most.
- Pintles and gudgeons of the rudder.

## References

1. C. Sauzé, M. Neal, "MOOP: A Miniature Sailing Robot Platform", in *Robotic Sailing 2011*.
2. "Breizh Spirit, a Reliable Boat for Crossing the Atlantic Ocean", in *Robotic Sailing 2011*.
3. The Peruagus paper, section "Vessel Development & Modelling", in *Robotic Sailing 2018*.
4. *Applied Sciences* 2021, 11, 8046.
5. AberSailbot, https://github.com/abersailbot/dewi-hardware/issues/72

Servo data: manufacturer sheets and shops, checked on 2026-12-03 and 2026-12-09. Prices are from the same dates.
