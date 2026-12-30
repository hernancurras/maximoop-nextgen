# Solar power: panel, cells and charging

How the solar panel was chosen: 36 small cells for long passages, and one commercial 10 W panel for trials.

**This is a design in progress. Nothing here has been built or measured on the boat.**

Positions are in mm: **u** aft of the stem head.

## Two options, one interface

Both charge the same battery (Li-ion 3S6P, 12.6 V when full, 162 Wh) with the same controller and wiring. The trials with the small panel test the whole charging chain.

| | Long passages | Trials and short passages |
|---|---|---|
| Panel | 36 cells of 62 x 62 in one series string, laminated on a light board | Renogy RNG-10D-SS, glass and aluminium |
| Size | 640 x 269 | 341 x 270 x 25 |
| Position | u 510–1150 | u 809–1150 |
| Rated power | 27 W | 10 W |
| Voltage at maximum power (Vmp) | 19.4 V, about 17 V hot | 17.5–18 V |
| Open-circuit voltage (Voc) | 23.0 V, about 25 V at 0 °C | 21.6 V |
| Mass | 0.6–0.8 kg, estimated | 1.1–1.2 kg |

The panel is the hinged cover of the main hatch: see [D5](../design-decisions.md#d5-main-hatch-under-a-hinged-solar-panel).

**Check the exact Renogy model.** The RNG-10D-SS has 32 cells and fits. An older RNG-10D has 36 cells, measures 415 x 185 and weighs 1.6 kg [1, 2].

## Why small cells

The deck behind the mast takes a panel of 640 x 269. Cutting the cells smaller hardly changes the power, but it raises the voltage. For cells cut from 125 mm ones, at about 0.5 V each:

| Cell | Cells that fit | Voltage | Result with a 12.6 V battery |
|---|---|---|---|
| Whole, 125 x 125 | 10 | 5 V | Needs a step-up charger, and drops below its 5 V start when hot |
| Half, 125 x 62.5 | 20 | 10 V | Below the battery |
| Third, 125 x 41.7 | 30 | 15 V | No margin when hot |
| **Quarter, 62.5 x 62.5** | **36** | **18 V** | **Works with an ordinary step-down MPPT charger** |

A dark panel flat on the deck can reach about 60 °C, and the voltage falls by some 0.4 % per degree.

**Cell used for the numbers:** MR WATT SC1M2-62x62, monocrystalline, 0.75 W, Vmp 0.54 V, Voc 0.64 V, Imp 1.41 A, 3 g. Values noted from its data sheet on 2026-12-02. The 36 cells weigh 108 g and leave 60 mm spare along the panel.

**Rejected:** polycrystalline cells, with less power on the same deck; cells on the wing, which stand vertical, turn away from the sun and add mass aloft; and framed glass for the large panel, because of its weight.

## Shade from the wing

The wing turns over the front of the panel. With the wing fore and aft, its trailing edge reaches u 794, over the first four of the nine rows of cells. The tail passes over the rest, higher up.

In one series string, a shaded cell limits all the others. **Fit bypass diodes every two or three cells.** The grouping is still to be decided.

The small panel starts at u 809, about 15 mm behind the reach of the wing. The shadow of the tail, and of the wing when the sun is low, still falls on it.

## Energy

On the water a MaxiMOOP collected about 42 % of the rated power of its panel, with an MPPT charger. On shore it was 63 %, and tilting the panel made no visible difference [3].

| | 27 W panel | 10 W panel |
|---|---|---|
| Power at 42 % | 11 W | 4.2 W |
| Winter day, 3 hours of full sun | ≈ 34 Wh | ≈ 13 Wh |
| Summer day, 6 hours of full sun | ≈ 68 Wh | ≈ 25 Wh |
| Average consumption it can feed, winter / summer | 1.4 / 2.8 W | 0.5 / 1.1 W |

These assume that the 42 % applies to the hours of full sun, which the paper does not say. **Take them as an upper estimate until the boat is measured.**

The battery alone lasts about 7 days at 1 W, or 2 days at 3.5 W, with the Raspberry Pi running.

## Charge controller

| | CN3722 module | Genasun GV-5-Li-12.5V |
|---|---|---|
| Use | Lake trials | Missions |
| Price, 2026-12-02 | About US$5 | About US$150–180 |
| Input voltage | Chip: 7.5–28 V [4] | 27 V at most; panel Voc of 22 V or less recommended [5] |
| Output for 3S Li-ion | 12.6 V, 3 A on the usual board | 12.5 V, 5 A |
| Consumption at night | Measure it | 0.125 mA |
| Protection from water | None: coat it | Not sealed: keep it inside the box |

- **With the GV-5, use 34 cells:** Voc 21.8 V, 25.5 W. With 36 the Voc is above the recommended 22 V. The GV-10 is the other way, with 27 V recommended.
- **CN3722: check the set point.** The chip holds the panel at a voltage fixed by two resistors on the board. Many boards come set for about 18 V, and some shops give 18 V as the lowest input. Set it for this panel, near 19 V at 25 °C.
- **CN3722: check the rating of the board** as well as that of the chip. Some are sold for 25 V at most, which this panel reaches on a cold morning.
- **Rejected:** Victron SmartSolar 75/10, because it uses about 20 mA all day and night, 0.24 W, and weighs 500 g.

## Open points

- Grouping of the bypass diodes.
- How to laminate the panel, and its real weight.
- Consumption of the CN3722 board.
- The opening on the centreline for the main sheet, only with the [sloop](../soft%20Sail/#sloop). It takes space from the cells.
- The panel must stand at least 30 mm above the [rudder hatch](../rudder%20drive/), or have a recess.

## References

1. Renogy RNG-10D-SS data sheet: https://solartown.com/content/renogy/batteries/10D-SS-Datasheet.pdf
2. Renogy RNG-10D data sheet: https://cdn.enf.com.cn/Product/pdf/Crystalline/58c89c95244b8.pdf
3. P. Miller et al., "MaxiMOOP: A Multi-Role, Low Cost and Small Sailing Robot Platform", in *Robotic Sailing 2014*. https://www.sailbot.org/wp-content/uploads/2017/06/irsc2014-maximoop.pdf
4. CN3722 data sheet: https://www.mikrocontroller.net/attachment/563792/CN3722-CONSONANCE.pdf
5. Genasun GV-5 data sheet: https://sunforgellc.com/wp-content/uploads/2022/04/GV-5_Datasheet-Rev-1.0_-2021_PD.pdf
