# Soft sail: balanced lug and sloop (2026-12-30)

Two soft rigs for the same mast position as the [rigid wing](../rigid%20wing%20Sail/), 480 mm aft of the stem head. The **balanced lug** is the one recommended for long passages. The **sloop** suits lake trials and racing. The rigid wing is still the first-choice rig of the boat.

**These are preliminary designs. Nothing here has been built or tested. Have someone qualified check the design before you use it.**

<p align="center"><img src="balanced_lug.png" alt="Balanced lug on the V3 hull, side view" width="420"> <img src="sloop.png" alt="Sloop on the V3 hull, side view" width="420"></p>

Side views to scale. The dashed outlines are the reduced sails for strong wind.

## Files

| File | Content |
|---|---|
| [`soft_rig_options_A4.pdf`](soft_rig_options_A4.pdf) | The full design document, 12 pages, A4: sails, spars, deck plan, performance, sheet travel, loads and trials. |
| [`balanced_lug.png`](balanced_lug.png) | Side view of the lug. |
| [`sloop.png`](sloop.png) | Side view of the sloop. |
| [`sloop_deck_plan.png`](sloop_deck_plan.png) | Deck plan of the sloop, with numbered items. |

There are no CAD files for these rigs yet.

**Positions:** u is the distance aft of the stem head and y the distance from the centreline, positive to starboard. Heights are above the deck at the mast. Everything is in mm unless noted.

## Comparison

| Item | Balanced lug | Sloop |
|---|---|---|
| Sail area, full / strong wind | 0.45 / 0.34 m² | 0.49 / 0.31 m² |
| Sails to make | 1 | 2, plus a small jib |
| Mast | Unstayed, rotating | Stayed, fixed |
| Standing rigging | None | Forestay, 2 shrouds and a split backstay |
| Actuators | 1 gearmotor at the mast | 2 multi-turn winch servos |
| Deck openings | Mast socket | Mast socket and 2 sheet exits |
| Centre of effort, full sail | u 505, 739 above the DWL | u 501, 630 above the DWL |
| Best use | Long passages | Lake trials and racing |

Computed speed made good upwind, in knots, by true wind speed. Calculated with 10.5 kg of lead and a heel limit of 25°:

| Sail set | 3 m/s | 5 m/s | 8 m/s | 10 m/s | 12 m/s |
|---|---|---|---|---|---|
| Lug, full | 0.88 | 1.32 | 1.45 | 1.35 | 1.20 |
| Lug, reefed | 0.73 | 1.11 | 1.44 | 1.39 | 1.34 |
| Sloop, full | 0.97 | 1.45 | 1.52 | 1.41 | 1.24 |
| Sloop, strong-wind set | 0.76 | 1.15 | 1.51 | 1.50 | 1.40 |

Absolute speeds carry about ±20 %. Comparisons between the rigs are more reliable than the values themselves.

## Balanced lug

One fully battened sail. The sail, boom, yard and mast turn together on a fixed stub, and 22 % of the foot lies ahead of the mast to cancel most of the turning load.

| Item | Value |
|---|---|
| Luff / foot / head | 1100 / 515 / 220, with the yard at 25° |
| Reef | 300 off the luff, set ashore from about 7 m/s |
| Fixed stub | Ø25 x 2 carbon, 513 long, 228 of it below deck |
| Rotating sleeve | Ø40 x 1.5 aluminium, 300 long, on two 6805 bearings |
| Upper mast | Ø20 x 1.5 carbon, 1000 long, up to 1220 above deck |
| Boom / yard | Ø12 x 560 / Ø12 x 260 |
| Drive | Worm gearmotor with a 3:1 gear ring, about 30 kg·cm at the mast to hold the reefed sail square in 12 m/s |
| 20 m/s gust | 132 N on the sail, 77 N·m at deck level |

**Open points**

- The drive mounting is not solved: the sleeve covers the part of the stub that the bracket would clamp.
- The sail does not swing into the wind by itself when power fails, because the worm drive holds it. It needs a release.
- The sail is laced, with a free luff. A luff sleeve or boltrope would avoid point loads.

## Sloop

A main and a self-tacking jib on a mast held by a forestay, two shrouds and a split backstay.

<p align="center"><img src="sloop_deck_plan.png" alt="Deck plan of the sloop with numbered items" width="800"></p>

| No. | Item | u | y |
|---|---|---|---|
| 1 | Stem fitting, to be removed | 45 | 0 |
| 2 | Jib tack | 60 | 0 |
| 3 | Jib pivot | 147 | 0 |
| 4 | Small jib pivot | 194 | 0 |
| 5 | Jib boom | 20–450 | 0 |
| 6 | Jib sheet exit | 300 | 0 |
| 7 | Mast and partner | 480 | 0 |
| 8 | Watertight bulkhead | 500 | ±168 |
| 9 | Spreaders | 537 | ±113 |
| 10 | Chainplates and shrouds | 560 | ±160 |
| 11 | Main boom | 480–950 | 0 |
| 12 | Main hatch, 300 x 200 | 525–825 | ±100 |
| 13 | Main sheet bridle | 850 | ±150 |
| 14 | Main sheet exit | 850 | +150 |
| 15 | Main sheet servo, proposed | ≈ 785 | ≈ +75 |
| 16 | Split backstay | 565–1175 | 0 |
| 17 | Rudder hatch, 120 x 120 | 990–1110 | ±60 |
| 18 | Stern post | 1150 | 0 |
| 19 | Backstay fittings | 1175 | ±120 |
| 20 | Rudder axis | 1205 | 0 |

Orange marks open points and purple is the main sheet. The solar panel is left out of the plan.

| Item | Value |
|---|---|
| Main, luff / foot | 1250 / 430; reefed 950 / 363 |
| Jib, luff / foot | 1000 / 380; small jib 800 / 320 |
| Mast | Ø16 x 1 in 7075, or Ø16 carbon, 1350 above deck, raked 1.5° |
| Booms | Main Ø10 x 470, jib Ø8 x 430 |
| Sheet travel, 0–60° | Main 311, jib 117, small jib 73 |
| Winch servos, Ø24 drum | Main at least 10 kg·cm and 4.1 turns; jib at least 15 kg·cm and 1.6 turns |

Loads for sizing the fittings, estimated for a 20 m/s gust. The proof load is twice the gust load:

| Fitting | Gust (N) | Proof load (N) |
|---|---|---|
| Each shroud chainplate | 500 | 1000 |
| Jib pivot, carrying the forestay | ≈ 150 | 300 |
| Each bridle point | 120 | 240 |
| Whole backstay | 110 | 220 |
| Each backstay fitting | 60 | 120 |

**The deck is 3 mm plywood and cannot take these loads alone.** Pass them to the hull with backing plates or laminated knees.

**Open points**

- The jib boom would hit a forestay fixed at the stem. The proposal is to land the forestay on the jib boom, at the jib tack.
- The jib sheet exit goes through the sealed forward compartment.
- The shrouds stop the main boom at about 62°, so the sail cannot be set square on a run.
- The backstay has to be unhooked to lift the solar panel.
- The fittings are not designed in detail yet.
