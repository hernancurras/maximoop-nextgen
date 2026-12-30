# Soft sail: balanced lug and sloop

Two soft rigs for the same mast position as the [rigid wing](../rigid%20wing%20Sail/), 480 mm aft of the stem head. The **balanced lug** is the one recommended for long passages. The **sloop** suits lake trials and racing. The rigid wing is still the first-choice rig of the boat.

**These are preliminary designs. Nothing here has been built or tested. Have someone qualified check the design before you use it.**

<p align="center"><img src="balanced_lug.png" alt="Balanced lug on the V3 hull, side view" width="420"> <img src="sloop.png" alt="Sloop on the V3 hull, side view" width="420"></p>

Side views to scale. The dashed outlines are the reduced sails for strong wind.

## Files

| File | Content |
|---|---|
| [`soft_rig_options_A4.pdf`](soft_rig_options_A4.pdf) | The full design document, 16 pages, A4: sails, spars, deck plan, performance, sheet travel, loads, sloop anchorages, mast foot, resins and trials. |
| [`balanced_lug.png`](balanced_lug.png) | Side view of the lug. |
| [`sloop.png`](sloop.png) | Side view of the sloop. |
| [`sloop_deck_plan.png`](sloop_deck_plan.png) | Deck plan of the sloop, with numbered items. |
| [`sloop_anchorages.png`](sloop_anchorages.png) | Sections of the four sloop anchorages. |
| [`mast_foot.png`](mast_foot.png) | Sections of the mast foot, for both rigs. |

There are no CAD files for these rigs yet.

**Positions:** u is the distance aft of the stem head and y the distance from the centreline, positive to starboard. Heights are above the deck at the mast. Everything is in mm unless noted.

## Comparison

| Item | Balanced lug | Sloop |
|---|---|---|
| Sail area, full / strong wind | 0.45 / 0.34 m² | 0.49 / 0.31 m² |
| Sails to make | 1 | 2, plus a small jib |
| Mast | Unstayed, rotating | Stayed, fixed |
| Standing rigging | None | Forestay, 2 shrouds and a split backstay |
| Actuators | 1 gearmotor at the mast | 1 multi-turn sail winch servo for both sheets |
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
| 6 | Jib sheet turning block | 447 | 0 |
| 7 | Mast and partner | 480 | 0 |
| 8 | Watertight bulkhead | 500 | ±168 |
| 9 | Spreaders | 537 | ±113 |
| 10 | Chainplates and shrouds | 560 | ±160 |
| 11 | Main boom, sheeted at 330 | 480–950 | 0 |
| 12 | Main hatch, 300 x 200 | 525–825 | ±100 |
| 13 | Main sheet bridle | 850 | ±150 |
| 14 | Main sheet exit | 850 | 0 |
| 15 | Sail winch servo, below deck | 930 | 0 |
| 16 | Return pulley, below deck | 535 | 0 |
| 17 | Jib sheet exit | 512 | +25 |
| 18 | Split backstay | 565–1175 | 0 |
| 19 | Rudder hatch, 120 x 120 | 990–1110 | ±60 |
| 20 | Aft watertight bulkhead | 1125 | ±147 |
| 21 | Stern post | 1150 | 0 |
| 22 | Backstay fittings | 1175 | ±120 |
| 23 | Rudder axis | 1205 | 0 |

Orange marks open points and the sheet loop, which is below deck. Purple is the sheets. The solar panel is left out of the plan.

| Item | Value |
|---|---|
| Main, luff / foot | 1250 / 430; reefed 950 / 363 |
| Jib, luff / foot | 1000 / 380; small jib 800 / 320 |
| Mast | Ø16 x 1 in 7075, or Ø16 carbon, 1350 above deck, raked 1.5° |
| Booms | Main Ø10 x 470, jib Ø8 x 430 |
| Sheet travel | 274 for both sheets, main from 5° to 60° |
| Sail winch servo, Ø24 drum | At least 25 kg·cm and 3.6 turns |

### Sheet loop

One winch servo drives a closed loop on the centreline, below deck, as on radio-controlled yachts, with a return pulley and an elastic that keeps it tight. Each run of the loop carries a ring: the jib ring hauls in going aft and the main ring going forward. The sheeting points, 330 aft of the mast on the main boom and 300 aft of the pivot on the jib boom, are placed so that both sheets need the same travel.

| Travel of the rings (mm) | 0 | 18 | 67 | 120 | 199 | 274 |
|---|---|---|---|---|---|---|
| Main boom angle | 5° | 10° | 20° | 30° | 45° | 60° |
| Jib boom angle | 8° | 12° | 23° | 34° | 50° | 67° |
| Small jib boom angle | 8° | 14° | 26° | 39° | 59° | 80° |

Both sheets leave the hull close to the centreline, through sealed tubes at least 25 tall, so they stay clear of the water when the boat heels. The forward compartment is not pierced.

Loads for sizing the fittings, estimated for a 20 m/s gust. The proof load is twice the gust load:

| Fitting | Gust (N) | Proof load (N) |
|---|---|---|
| Each shroud chainplate | 500 | 1000 |
| Jib pivot, carrying the forestay | ≈ 150 | 300 |
| Each bridle point | 120 | 240 |
| Whole backstay | 110 | 220 |
| Each backstay fitting | 60 | 120 |

**The deck is 3 mm plywood and cannot take these loads alone.** They go to the hull through the anchorages below.

### Anchorages in a laminated glass hull

These details are for a hull laminated in fibreglass, for example in the [female mould](../Maximoop-nextgen-hull/female-mould/), not for the [printed hull](../Maximoop-nextgen-hull/printed-hull/). They assume 800 g/m² of glass in polyester, about 1.2 mm thick, and a deck of 3 mm plywood with 200 g/m² on each face in epoxy.

<p align="center"><img src="sloop_anchorages.png" alt="Sections of the shroud chainplate, jib pivots, main sheet bridle and backstay fitting" width="800"></p>

Every anchorage is bonded to the inside of the hull, so the rig loads do not depend on the hull-to-deck joint.

| Detail | Quantity | Parts |
|---|---|---|
| A. Shroud chainplate | 2 | G10 knee 4 thick, 316 strap 12 x 1.5, 2 bolts M4 A4, tabs of 2 x 200 g/m² on each face with 25 of overlap |
| B. Jib pivots | 1 doubler | 6 mm birch ply across the full beam, u 125–215, 2 studs M5 A4 with washers |
| C. Main sheet bridle | 2 | 6 mm birch ply doubler 60 x 45, 316 padeye, 2 bolts M4 A4 |
| D. Backstay fitting | 2 | 6 mm birch ply doubler, G10 knee 3 thick tabbed to the transom, 316 padeye, 2 bolts M4 A4 |

Add a local patch of 2 x 200 g/m², 150 long and 120 high, to the hull behind each chainplate knee. The anchorages add about 0.3 kg in all.

**Bond the knees and doublers to the hull before the deck goes on**: the forward compartment has no hatch, so it cannot be reached later. Seal every hole and slot in the deck with epoxy. The PDF gives the full build order and the stresses.

See [Resins](#resins) before you bond anything.

**Open points**

- The jib boom would hit a forestay fixed at the stem. The proposal is to land the forestay on the jib boom, at the jib tack.
- The loop lines cross the middle of the main hatch. The return pulley hangs on a quick hook so they can be moved aside.
- If the loop fails, control of both sails is lost.
- With the aft bulkhead at u 1125, the central compartment is most of the interior. About 7 L of reserve buoyancy is needed aft.
- The shrouds stop the main boom at about 62°, so the sail cannot be set square on a run.
- The solar panel needs an opening on the centreline for the main sheet exit, and the backstay has to be unhooked to lift it.
- The masthead crane that holds the backstay is not designed yet.

## Mast foot, both rigs

The sloop's mast pushes down with about 750 N in a 20 m/s gust. The unstayed mast of the lug pushes sideways at its foot with about 340 N. The same foot takes both.

<p align="center"><img src="mast_foot.png" alt="Mast foot, section at u 480 and section on the centreline" width="800"></p>

| Part | Size |
|---|---|
| Socket | Ø30 outside, closed foot, 228 deep, set in a groove about 1 deep in the bulkhead and bonded with a full-height epoxy fillet |
| Pad | 9 mm birch ply, 60 x 40 |
| Floor web | 9 mm birch ply, cut to the hull section from 79 to 115 below the DWL, tabbed on both faces with 2 x 200 g/m² |
| Partner doubler | 6 mm birch ply under the deck, around the socket |

The downward load has two paths, the bond to the bulkhead and the floor web. Each one was checked alone for 1500 N, twice the gust load. Fit all of it before the deck.

## Resins

To cut cost, the first hull uses polyester for the laminate and epoxy for everything bonded to it. **Epoxy throughout is the better choice, above all for a boat meant for ocean passages.**

| Work | Resin |
|---|---|
| Hull and fin laminate, local patches | Polyester laminating resin |
| Knees, doublers, tabs, bulkhead and mast foot | Epoxy |
| Deck faces and hull-to-deck joint | Epoxy |
| Lead joint and the glass over it | Epoxy |
| Barrier coats below the waterline | Epoxy, several coats |

- Apply epoxy over cured polyester, never polyester over cured epoxy.
- Remove any wax with solvent and sand to a dull surface before each bond.
- If you use the printed PETG mould, test polyester on a sample first, with the real barrier and release agent. Styrene may attack PETG.
