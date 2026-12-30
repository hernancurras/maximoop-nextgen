# Points to define

Questions raised by the experience of other small autonomous sailing boats. **None of them is decided here, and none changes the design yet.** Each one lists what is known, the options, and what would settle it. When a point is settled, the answer goes to the [design decisions](design-decisions.md).

Most of the reports come from posts on the Microtransat mailing list, 2022 to 2026. They are the experience of single builders, not measurements on this boat. Figures for this boat are computed or estimated.

| No. | Point | Touches | Status |
|---|---|---|---|
| [P1](#p1-evidence-for-the-symmetric-wing) | Evidence for the symmetric wing | D4 | To define |
| [P2](#p2-servo-inside-the-mission-unit) | Servo inside the mission unit | D14 | To define |
| [P3](#p3-overload-protection-in-module-b) | Overload protection in module B | D12, D14 | To define |
| [P4](#p4-weed-on-the-rudder) | Weed on the rudder | D1, D13 | To define |
| [P5](#p5-place-of-the-reserve-buoyancy) | Place of the reserve buoyancy | D8 | To define |
| [P6](#p6-raspberry-pi-on-missions) | Raspberry Pi on missions | D2, D3 | To define |

## P1. Evidence for the symmetric wing

**Question:** does a free wing with a symmetric section and a tail drive this boat well enough, compared with a soft sail?

- The 0.3 m² wing tried on a MaxiMOOP by the U.S. Naval Academy [1] had a cambered section, symmetric about mid-chord, and no tail. It supports the size of our wing, not its section or the way it is trimmed.
- Reports on symmetric wings are mixed. One builder got almost no drive and went back to cloth. Another boat reached Ireland from North America in 2019 with one, which also had a flap: heavy, but it worked. A third sailed a free wing with a tail on a lake: it worked, but it was complicated and rather heavy.

**Options:** keep the wing as it is, add the flap planned for later, or build the [asymmetric wing](asymmetric%20wing/) with the cambered section, now drawn in two versions as a candidate fourth rig.

**What would settle it:** sail the wing and the [balanced lug](soft%20Sail/#balanced-lug) on the same mast foot, on the same day, in 4–8 m/s of wind, and compare the speed made good upwind and across the wind.

## P2. Servo inside the mission unit

**Question:** which servo is inside the SER-2010 and the SER-2020, and how long does it last?

- These units are a waterproof housing around a standard servo, so their life depends on the servo inside.
- Endurance reported for servos of this class goes from a few hours, with seized gears, to almost two years of cycling without load.

**Options:** the unit as sold, or the same housing with a servo chosen by its endurance.

**What would settle it:** the answer of the maker on model, voltage and endurance, and a bench test under load, for example two weeks cycling ±15° at 10 kg·cm.

## P3. Overload protection in module B

**Question:** should something slip between the blade and the gears when a wave or an object hits the rudder?

- In module B the servo sits directly on the stock, and the load of a knock goes to the gears. Only module C slips.
- Several builders recommend a spring, a clutch or a separate brake that gives way before the gears break.
- A coupling that is too soft has its own cost: one boat with a magnetic coupling did not hold a straight course.

**Options:** leave it as it is, a spring-loaded coupler (servo saver) on the stock, or a slipping clutch.

**What would settle it:** the pendulum test already listed in [`rudder drive/`](rudder%20drive/#tests-before-choosing), with and without the coupler. It has to hold the 23 kg·cm of the surfing peak and slip below the load that damages the gears, which is not known yet.

## P4. Weed on the rudder

**Question:** does the rudder need protection against weed and lines?

- Part of the blade lies ahead of the axis, with nothing in front of it, so weed can catch on the leading edge and in the gap.
- One builder with two boats sent to the Atlantic recommends a skeg ahead of the rudder and a support at the bottom of the shaft.

**Options:** no protection, a small skeg fixed to the hull or the transom, or a swept leading edge that sheds weed. A skeg changes the flow over the balanced part, so the 25 % of D13 would have to be checked again.

**What would settle it:** a trial in water with weed, before the pintles and gudgeons are final.

## P5. Place of the reserve buoyancy

**Question:** where do the 7 L aft of the main hatch go?

- One boat carries a closed-cell foam board 50 mm thick under its solar panel. It supports the panel and adds buoyancy when the boat capsizes.
- Under our lid of 640 x 269, 50 mm of foam is about 8.6 L. Only about 4.4 L of it is aft of the main hatch, before the cut-outs for the rudder hatch, the crank and the pushrod.
- That foam is above the deck, so it works only once the deck is under water.

**Options:** foam under the panel, foam or sealed boxes inside the hull at the sides, or both.

**What would settle it:** the flotation and the righting arm with the centre compartment flooded, for each option.

## P6. Raspberry Pi on missions

**Question:** does the Raspberry Pi stay on during a mission, wake up now and then, or stay ashore?

- One builder measured about 500 mA for a Pi. At 5 V that is about 60 Wh per day, against a battery of 162 Wh. The microcontroller on the same builder's boat runs at about 1 mA.
- PC13 [2], the first boat to cross the Atlantic in the autonomous division of the Microtransat, lists an STM32 microcontroller as its computer.

**Options:**

- Pi always on.
- A microcontroller steers all the time and wakes the Pi a few times a day for the route and the messages.
- Microcontroller only, with the Pi for trials.

**What would settle it:** the measured consumption of the real boards, and a list of what the Pi does that the microcontroller cannot.

## References

1. P. Miller, C. Judge, D. Sewell, S. Williamson, "An Alternative Wing Sail Concept for Small Autonomous Sailing Craft", in *Robotic Sailing 2017*. https://doi.org/10.1007/978-3-319-72739-4_1
2. Oshen C-Star PC13, Microtransat 2026: https://www.microtransat.org/content.php?p=2026_oshen_cstar
