# Weight and stability

Where every kilogram goes, how the boat floats with it, and how strongly it comes back upright.

**Most masses are estimates and nothing has been weighed, tilted or tested. Replace them with scale weights as you build, and have someone qualified check the result.**

## Files

| File | Content |
|---|---|
| [`weight_schedule.csv`](weight_schedule.csv) | The reference schedule, with a range and the source of each mass. |
| [`gz_curves.csv`](gz_curves.csv) | KN and GZ every 5° of heel for the three conditions below. |
| [`gz_curves.png`](gz_curves.png) | The plot of the two hull options. |
| [`data/`](data/) | Offsets, waterlines, hydrostatics, lead and cross curves of the V3: see [below](#hull-data). |

Coordinates are the ones used in the whole repository, in mm: **u** aft of the stem head, **z** above the design waterline (DWL).

## Three conditions

| | Reference schedule | [Moulded hull](../Maximoop-nextgen-hull/female-mould/) | [Printed hull](../Maximoop-nextgen-hull/printed-hull/) |
|---|---|---|---|
| Displacement | 18.9 kg | 19.5 kg | 22.5 kg |
| Lead | 10.5 kg inside the fin | 10.5 kg as the fin tip | 10.5 kg as the fin tip |
| Waterline, from the DWL | −4 mm | −1 mm | +11 mm |
| KG | −175 | −179 | −155 |
| GM | 155 mm | 162 mm | 150 mm |
| LCG aft of the LCB | 33 mm | 30 mm | 18 mm |
| Largest GZ | 233 mm at 87° | 237 mm at 87° | 210 mm at 88° |
| Largest righting moment | 4.4 kg·m | 4.6 kg·m | 4.7 kg·m |

The reference schedule is the one on sheet A-08 of the [drawings](../drawing%20plans/), dated 2026-12-03. The two hull options add the fin-tip casting with its studs, strip and floor. Their masses and centres of gravity come from their own READMEs.

## Righting arm

<p align="center"><img src="gz_curves.png" alt="Righting arm GZ against heel for the moulded and the printed hull. Both stay positive up to 180 degrees and peak near 90 degrees" width="720"></p>

| GZ (mm) at | 10° | 20° | 30° | 45° | 60° | 90° | 120° | 150° | 170° |
|---|---|---|---|---|---|---|---|---|---|
| Moulded hull, 19.5 kg | 28 | 56 | 83 | 122 | 155 | 235 | 184 | 89 | 30 |
| Printed hull, 22.5 kg | 26 | 52 | 77 | 114 | 141 | 209 | 164 | 82 | 28 |

GZ stays positive at every angle, so the computed boat rights itself from any heel **as long as it is watertight**. The arm gets small near 180°.

**How it was computed:** GZ = KN − KG · sin φ, with KN and KG measured from the DWL. The V3 mesh is cut at each heel for the given displacement, with the trim held fixed. The KN values were checked against the ones on sheet A-03, which come from a separate grid model, and agree within 0.5 mm.

**Not included:** water inside the hull, free surfaces, trim changes with heel, the volume of the wing and mast, waves and wind.

## Reference schedule

| Item | kg | Range | u | z |
|---|---|---|---|---|
| Cast lead | 10.5 | 8–14.8 | 682 | −411 |
| Turning wing, with counterweight | 1.37 | 1.30–1.47 | 480 | +591 |
| Fixed mast parts in the hull | 0.36 | 0.30–0.45 | 480 | +40 |
| Hull and fin laminate, 800 g/m² | 1.80 | 1.50–2.20 | 636 | −75 |
| Deck, 3 mm ply and glass | 0.70 | 0.60–0.85 | 670 | +149 |
| Bulkhead B5, mast box, doublers | 0.40 | 0.30–0.60 | 500 | 0 |
| Main hatch | 0.25 | 0.20–0.35 | 675 | +160 |
| Solar panel on the hinged lid | 0.70 | 0.60–0.80 | 830 | +160 |
| Battery 3S6P and BMS | 1.00 | 0.90–1.10 | 650 | −70 |
| Electronics and tray | 0.60 | 0.40–0.80 | 675 | +20 |
| Wiring and connectors | 0.40 | 0.30–0.50 | 700 | 0 |
| Rudder: blade, stock, gudgeons | 0.30 | 0.20–0.40 | 1205 | −110 |
| Rudder servo and pushrod | 0.12 | 0.10–0.15 | 1150 | +150 |
| Stern post: antennas, light | 0.40 | 0.30–0.50 | 1150 | +350 |
| Payload | 0 | 0–3 | 650 | 0 |
| **Total** | **18.9** | | **680** | **−175** |

A 10 W framed panel for trials, 1.1 kg at u 980 and z +165, can take the place of the 0.70 kg panel.

**Not in the schedule yet:**

- The rudder hatch: about 0.15 kg at u 1050.
- The sloop anchorages: about 0.3 kg, only with that rig.
- The aft bulkhead at u 1125, the floor web of the mast foot and the reserve buoyancy.
- The lighter turning wing: about 1.32 kg.

## Trim: the open problem

With the reference schedule the boat trims about 42 mm by the stern, and the transom sits about 15 mm in the water. It takes 0.62 kg·m to level it. The lead alone already sits aft of the centre of buoyancy, because of the shape of the fin.

Moving the battery and the electronics to u 420 would leave about 16 mm. That place is in the forward compartment, which has no hatch, so it is not a solution as the boat is drawn. The other ways are a small trim weight forward or a different shape of the lead.

## Hull data

The tables of the V3 as drawn, in [`data/`](data/), to use in a spreadsheet or a program. An empty cell means that the line does not cut the hull there.

| File | Content |
|---|---|
| [`offsets.csv`](data/offsets.csv) | Half-breadths on 10 waterlines and heights on 6 buttocks, at stations 0 to 11. |
| [`waterlines.csv`](data/waterlines.csv) | Half-breadths every 50 mm of length, on the same waterlines. |
| [`hydrostatics.csv`](data/hydrostatics.csv) | Displacement, centres, metacentres and coefficients, every 2 mm from z −120 to +124. Upright, level trim, sea water of 1025 kg/m³. |
| [`lead_in_fin.csv`](data/lead_in_fin.csv) | Volume, mass and centre of cast lead inside the fin, every 5 mm of height, for a 1 mm skin and 11.34 kg/L. |
| [`cross_curves_KN.csv`](data/cross_curves_KN.csv) | KN from 16 to 30 kg and from 0° to 90° of heel, measured from the DWL. |

- They come from a grid of the V3 surface, 10 mm along the hull and 2.5 mm in height. Lengths are good to about ±10 mm: the grid gives 1100 mm on the waterline, and the surface about 1093.
- `z_bottom` includes the fin. At the edges of the fin it is up to 8 mm too deep: sheet A-03 has the true values.
- `lead_in_fin.csv` is for lead cast inside the fin. The fin-tip casting of the two hull options leaves 1.2 mm all round, and is 122.6 mm high for the same 10.5 kg.
- To build, use the drawings and the 1:1 templates, not these tables.

## Flooding

Volumes are estimates, ±10 %.

| Compartment | u | Volume under the deck |
|---|---|---|
| Forward, no openings | 0–500 | ≈ 17.6 L |
| Centre, with the hatches | 500–1125 | ≈ 38 L |
| Aft, closed | 1125–1176 | ≈ 1.7 L |

With the centre flooded, the two closed compartments hold about 19 L against the 18 L needed, so the boat would float nearly awash and down by the stern. That is why about **7 L of reserve buoyancy** is needed aft of the main hatch. Its place is still to be chosen.
