# Rigid wing: computed performance

What the velocity prediction program (VPP) of the project gives for the wing on the V3 hull, how it was computed, and what it leaves out.

**These are computed values. Nothing has been measured on the water. Absolute speeds carry about ±20 %. Comparisons between rigs are more reliable than the values themselves.**

## Conditions

| Item | Value |
|---|---|
| Wing | 1025 span, 440 to 242 chord, NACA 0015, foot cut back, tail 125 x 400, no flap |
| Mast | u 480 |
| Boat | 18.9 kg with 10.5 kg of lead, KG −175 mm, GM 155 mm: the reference schedule in [`weight and stability/`](../weight%20and%20stability/) |
| Heel limit | 25°: above it, the tail eases the wing |
| Wind | True wind, steady, flat water |

The model takes the wing as 0.336 m², without the rounding of the tip. The drawings give 0.331 m².

## Results

<p align="center"><img src="polar_tail_only.png" alt="Polar diagram of the computed boat speed for 3, 5, 8 and 12 m/s of true wind" width="560"></p>

Speeds in knots. VMG is the speed made good straight into the wind or straight downwind. The average is the speed made good towards a target, over all directions from 0° to 180° off the wind, tacking or gybing when that is faster.

| Wind (m/s) | Average | Best VMG upwind | Best VMG downwind | Top speed | Heel | Leeway | Rudder |
|---|---|---|---|---|---|---|---|
| 2 | 0.77 | 0.45 at 45° | 0.61 at 150° | 0.91 at 95° | 2° | 2.5° | −1.4° |
| 3 | 1.12 | 0.68 at 45° | 0.92 at 155° | 1.30 at 95° | 3° | 2.4° | −1.2° |
| 4 | 1.44 | 0.87 at 50° | 1.19 at 150° | 1.67 at 95° | 6° | 2.0° | −0.8° |
| 5 | 1.75 | 1.05 at 40° | 1.46 at 160° | 2.07 at 95° | 10° | 3.2° | −1.1° |
| 6 | 1.98 | 1.20 at 40° | 1.68 at 145° | 2.23 at 100° | 14° | 3.3° | −0.8° |
| 7 | 2.12 | 1.34 at 50° | 1.97 at 165° | 2.33 at 100° | 17° | 2.2° | +0.3° |
| 8 | 2.21 | 1.48 at 45° | 2.10 at 170° | 2.44 at 100° | 23° | 2.9° | +0.5° |
| 10 | 2.35 | 1.42 at 45° | 2.27 at 170° | 2.68 at 105° | 24° | 3.5° | +0.4° |
| 12 | 2.53 | 1.26 at 55° | 2.41 at 165° | 3.11 at 110° | 25° | 2.7° | +1.3° |
| 14 | 2.79 | 1.09 at 60° | 2.60 at 160° | 3.55 at 110° | 24° | 2.7° | +1.2° |

Heel, leeway and rudder are for the best upwind course. Positive rudder is weather helm.

- **Up to about 7 m/s the sail area sets the speed.** From 8 m/s upwind the limit is the heel, and the best VMG upwind stops growing.
- **The boat does not sail closer than about 35° to the wind** in this model.
- **The helm stays light**, with a slight lee helm up to 6 m/s. Moving the mast 20 mm changes it by about 0.4°. See D6 in the [design decisions](../design-decisions.md#d6-mast-at-u-480).
- **With the hull options:** the moulded hull (19.5 kg) and the printed hull (22.5 kg) give the same average within about 5 %. Both do 5–12 % better upwind in 10 m/s or more, because they have more righting moment.

The full polar is in [`polar_tail_only.csv`](polar_tail_only.csv), for 10 wind speeds and every 5°. The small steps in the curves come from the wave resistance of the hull, which grows unevenly with the speed.

## Against other rigs

Best VMG upwind, in knots:

| Rig | 3 m/s | 5 m/s | 8 m/s | 10 m/s | 12 m/s |
|---|---|---|---|---|---|
| **Wing to build**, 0.34 m², tail only | 0.68 | 1.05 | 1.48 | 1.42 | 1.26 |
| Same wing with a 30 % flap | 0.82 | 1.23 | 1.48 | 1.38 | 1.21 |
| 0.30 m² wing, NACA 0012 | 0.59 | 0.94 | 1.34 | 1.45 | 1.32 |
| 0.30 m² wing, lift as measured by the USNA | 0.74 | 1.13 | 1.51 | 1.45 | 1.32 |
| [Lug](../soft%20Sail/#balanced-lug), full, 0.45 m² | 0.88 | 1.32 | 1.45 | 1.35 | 1.20 |
| Lug, reefed, 0.34 m² | 0.73 | 1.11 | 1.44 | 1.39 | 1.34 |
| [Sloop](../soft%20Sail/#sloop), full, 0.49 m² | 0.97 | 1.45 | 1.52 | 1.41 | 1.24 |
| Sloop, strong-wind set, 0.31 m² | 0.76 | 1.15 | 1.51 | 1.50 | 1.40 |

Average speed towards any direction, in knots:

| Rig | 3 m/s | 5 m/s | 8 m/s | 10 m/s | 12 m/s |
|---|---|---|---|---|---|
| **Wing to build**, 0.34 m², tail only | 1.12 | 1.75 | 2.21 | 2.35 | 2.53 |
| Same wing with a 30 % flap | 1.29 | 1.97 | 2.31 | 2.51 | 2.81 |
| 0.30 m² wing, NACA 0012 | 1.02 | 1.55 | 2.14 | 2.29 | 2.41 |
| 0.30 m² wing, lift as measured by the USNA | 1.19 | 1.85 | 2.26 | 2.41 | 2.67 |

- **The soft rigs are faster in light wind** because they have more area. From about 8 m/s all of them are limited by the heel and come close.
- **The flap** adds 5–19 % to the average speed, most in light wind. It adds nothing upwind from 8 m/s, and it needs a hinge and a linkage. It is left for a later version.
- **The U.S. Naval Academy (USNA) wing** of 2017 has 0.30 m² and a cambered section that is the same forward and backward [1]. The third row has its size, but a plain NACA 0012, so it does **not** represent that wing. The fourth row uses the lift measured in its wind tunnel, a maximum coefficient of 1.10. With it, the smaller wing beats this one in the model at every wind speed shown. The drag is assumed, so read it as a sign that the section matters, not as a result.

The wing values on sheet B-11 of the [drawings](../drawing%20plans/) come from an earlier version of the wing. The ones here replace them.

## Method

| Part | Model |
|---|---|
| Hull | Displacement, waterline and righting arm from the V3 surface |
| Friction | ITTC-57 line with form factors |
| Waves | Michell's thin-ship integral, times 0.75. Above a Froude number of 0.5 a steep increase stands in for squat and trim |
| Side force | Fin of 0.148 m², hull as a slender body, and the rudder of 0.0324 m². Leeway and rudder angle come from the balance of side force and yaw |
| Wing | Lifting line, with the deck as a partial end plate. Effective aspect ratio 4.1. Maximum lift coefficient 0.855, reached at about 13° |
| Flap | Adds 0.35 to the maximum lift coefficient |
| Tail | Angle from the self-trimming relation used by Åland Sailing Robots [2] |
| Equilibrium | At each wind angle, the angle of attack that gives most speed with the heel under the limit |

**Assumed, not measured:** the maximum lift of the sections at a Reynolds number of about 100 000, the 0.75 on the waves and the windage.

**Not modelled:** waves, rolling, surfing, gusts, and the flow between the wing and the hull. On the water, sails of low aspect ratio did better on a MaxiMOOP than a VPP predicted, which its authors put down to rolling [3].

**One check from outside:** in 13 knots of wind the USNA measured an average of 1.5 knots close-hauled with its wing on a V2, where its own VPP gave 1.3 [1].

## References

1. P. Miller, C. Judge, D. Sewell, S. Williamson, "An Alternative Wing Sail Concept for Small Autonomous Sailing Craft", in *Robotic Sailing 2017*. https://doi.org/10.1007/978-3-319-72739-4_1
2. T. Enqvist, A. Friebe, F. Haug, "Free Rotating Wingsail Arrangement for Åland Sailing Robots", in *Robotic Sailing 2016*. https://doi.org/10.1007/978-3-319-45453-5_1
3. P. Miller et al., "MaxiMOOP: A Multi-Role, Low Cost and Small Sailing Robot Platform", in *Robotic Sailing 2014*.
