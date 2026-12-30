# Rigid wing: build notes and checks

Notes that go with the [CAD](README.md) and with sheets B-01 to B-06 of the [drawings](../drawing%20plans/). Heights are in mm above the wing foot (rib R0).

**Nothing here has been built or tested. Have someone qualified check the design before you use it.**

## Stub and wing

- The stub is bonded into a socket that is closed at the bottom. Nothing turns through the deck, so there is no seal to leak. The wires go up inside the stub.
- The wing is a separate unit. Unplug the slip ring through the hatch above R3 and lift the wing off the stub. Hull and wing travel apart.
- The upper hatch reaches the upper bearing, the slip ring, the servo and the electronics. The lower one reaches the angle sensor.
- The angle sensor cannot sit on the axis, because the slip ring is there. A printed gear ring on the stub turns a pinion of the same size with the magnet, on R0.

**Why the stub reaches R3 and not R2:**

| | R3, chosen | R2 |
|---|---|---|
| Height of the stub top | 285 | 195 |
| Upper bearing in a 20 m/s gust | 171 N | 250 N |
| Lower bearing in the same gust | 64 N | 143 N |
| Spar stress in the gust, safety factor | 51 MPa, 8.9 | 65 MPa, 6.9 |
| Movement of the wing tip in the gust | 19 mm | 31 mm |
| Heel at which the tail touches calm water, wing across | 42° | 37° |
| Centre of gravity of the wing above the deck | 434 mm | 384 mm |

R2 only makes sense if the wing has to be lighter aloft: it lowers the centre of gravity of the whole boat by about 3–4 mm.

## Ribs and foam

- **G10 ribs (R0 and R3)** go where the bearings and the spar joint are. Birch ply is enough for the rest of the lower wing and for the servo tray.
- **Above R5 the ribs are templates** of 1.5 mm ply. They guide the hot wire, hold the spar and stay in the wing between the foam blocks. See the note on their size in the [README](README.md#before-you-build).
- **The rear web follows 70 % of the chord,** so it bends at R2. Make it in straight pieces that meet on the ribs.
- **EPS dissolves in polyester resin, in cyanoacrylate glue and in most spray paints.** Use epoxy to bond and to laminate, and water-based paint.
- **The foam weighs about 62 g** and keeps the upper wing afloat even if the skin is torn.

## Printed parts

- PETG or ASA, because the parts stay in the sun.
- Four perimeters and 40 % infill for the sockets and the hinge brackets.
- Roughen the surfaces, bond with epoxy, and pin the parts through the tubes.

## Tail and counterweight

- The tail turns on two hinges, one on the boom at +300 and one on the strut at +755. The shaft is held at both ends, so it can be light and the boom carries no twist.
- The tail passes about 67 mm clear of the stern post.
- **The mass of the lead** balances the wing at rest. **Its height** sets how much the wing twists when the boat rolls. That is why it is level with the boom: see [D10](../design-decisions.md#d10-counterweight-level-with-the-tail-boom).
- **Another place for the servo:** the bay between R0 and R1, with a vertical Ø6 carbon tube up to the links. It is easier to reach and lowers the centre of gravity of the wing by about 15 mm, but it adds about 27 g and is the wettest place of the wing.

## In strong wind

- In a knockdown, with the wing dragged through the water at 1 m/s, the stub reaches 97 MPa, a safety factor of 2.5. At higher speed the load grows with the square.
- **Program the tail to centre above about 50° of heel,** so that the wing lets go before it touches the water.

## Checks before the first sail

1. **Balance.** Take the wing off the boat and slide it onto a spare stub held level. With everything fitted, it must stay at any angle. Slide the lead until it does.
2. **Friction.** Fit the wing on the boat, fore and aft, with the tail centred. Heel the boat 5° and stick a 2 g weight on the trailing edge of the tail. The wing must start to turn. That is a torque of about 1 mN·m, the friction assumed in the design.
3. **Failure of the tail drive.** In front of a fan, disconnect the links. The wing must settle pointing into the wind.
4. **Slip ring and sensor.** With the power on, turn the wing five full turns each way. Check the data link and the angle.
5. **On the water.** Sail under radio control first, with a temporary mast step: see [D6](../design-decisions.md#d6-mast-at-u-480).
