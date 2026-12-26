<h1 align="center">
<picture>
  <source media="(prefers-color-scheme: light)" srcset="docs/images/title-light.svg">
  <img alt="VIVE Tracker battery puck" src="docs/images/title-dark.svg" width="623">
</picture>
</h1>

<p align="center">A 3D-printed battery pack that sits between your VIVE Tracker 3.0 and its strap and feeds it through its own pogo pins, with no cable to the tracker.</p>

<p align="center">
  <a href="#print">Print</a>
·
  <a href="#parts">Parts</a>
·
  <a href="#wiring">Wiring</a>
·
  <a href="#build">Build</a>
·
  <a href="#pick-your-battery">Battery sizes</a>
·
  <a href="#checks">Checks</a>
·
  <a href="#credits-and-license">License</a>
</p>

<p align="center">
<picture>
  <source media="(prefers-color-scheme: light)" srcset="docs/images/inside-light.webp">
  <img alt="The puck opens up: lid, three screws, LiPo cell, charger board, steel nut, switch and case." src="docs/images/inside-dark.webp" width="100%">
</picture>
</p>

> [!WARNING]
> **Nobody has built this puck yet.** It was designed and checked on the computer only. Build one and test it before you make more. It holds a LiPo cell, which can catch fire if it is shorted, crushed or wired the wrong way round. If you have not worked with LiPo cells before, ask someone who has to look over your build before you charge it.

An exact square with the tracker's body over its middle, 16 mm flat, USB-C and a real power switch on the side, a window that shows the board's four charge LEDs even with the tracker on, a 1/4" strap nut captured inside the case, and no glue — three screws, a hook and foam tape. About €24 in parts for one.

**Turn it yourself:** [the open puck](docs/puck-3d.stl) · [case](print/case.stl) · [lid](print/lid.stl) · [wire jig](print/wire-jig.stl) open in GitHub's 3D viewer.

## Print

> [!TIP]
> **Print the lid first** and set it on your bare tracker, with no wires in it. The pin and the contact block should drop in without force. That tests the fit before you spend money on parts.

| File | Print | Walls | Infill | Layer |
| :--- | :--- | :--- | :--- | :--- |
| [`case.stl`](print/case.stl) | one per puck | 4 | 40 % | 0.2 mm |
| [`lid.stl`](print/lid.stl) | one per puck | 4 | 100 % | 0.2 mm |
| [`wire-jig.stl`](print/wire-jig.stl) | one for all pucks | 4 | 40 % | 0.2 mm |

Matte black PETG, about 37 g for all three, no supports. [`all-parts-one-plate.3mf`](print/all-parts-one-plate.3mf) has them on one 220 × 220 mm bed.

## Parts

About €24 for one puck. Prices were read on 25 December 2026, from shops in the EU.

| Qty | Part | Shop | Price |
| :--- | :--- | :--- | :--- |
| 1 | **LiPo cell 103048**, 1500 mAh, protection board, JST-PH 2.0 | [Soldered](https://soldered.com/products/li-po-battery-1500mah-3-7v-103048-jst) or [AM Electronics](https://amelectronics.pl/p/2531) | €6.50 / 29.90 PLN |
| 1 | **IP5305 USB-C** charger and 5 V board | [androegg.de](https://www.androegg.de/shop/ip-5305-5v-power-bank-modul-usb-c-boost-step-down-2in1-laderegler/) | €1.98 |
| 1 | **JST-PH 2.0 lead**, 300 mm + socket | [androegg.de](https://www.androegg.de/shop/jst-ph-2-0-30cm-adapterkabel-buchse/) | €1.38 |
| 1 | **Slide switch SS12D00**, pack of 5 | [androegg.de](https://www.androegg.de/shop/5-stueck-pcs-1p2t-schiebeschalter/) | €2.49 |
| 1 | **Screw 1/4"-20 UNC × 5/16"**, button head, pack of 5 | [zollschraubendirekt.de](https://zollschraubendirekt.de/Linsenkopfschraube-mit-ISK-1-4-20-UNC-x-5-16-Edelstahl-A2-18-8_5) | €2.49 |
| 1 | **Hex nut 1/4"-20 UNC**, pack of 10 | [zollschraubendirekt.de](https://zollschraubendirekt.de/Sechskantmutter-1-4-20-UNC-Edelstahl-A2_4) | €2.49 |
| 3 | **Screw M3 × 8**, countersunk | [eBay](https://www.ebay.de/itm/385733258418) | from €1.19 |

Also: 4 cm of stiff copper core from 1.5 mm² house cable, 40 cm of flexible 26 AWG cable, 1 mm foam tape, Kapton or electrical tape, heat-shrink and solder.

<details>
<summary><b>Do not swap these parts without checking</b></summary>

- **Board.** IP5306 and RBS18626 boards charge at 2.1 to 2.4 A, too fast for this cell. The J5019 is set to 9 V and can destroy the tracker. Any other board must put out 4.75 to 5.25 V.
- **Cell.** Only with a protection board, rated for 1.2 A charging. Measure it before you print: the bay takes at most 30.7 × 51.5 × 10.1 mm.
- **Tracker screw.** Never longer than 5/16" (7.94 mm).

</details>

## Wiring

<p align="center">
<picture>
  <source media="(prefers-color-scheme: light)" srcset="docs/images/wiring-light.svg">
  <img alt="Wiring plan: cell to board through a plug, board plus through the switch to the plus contact, board minus to the minus contact." src="docs/images/wiring-dark.svg" width="100%">
</picture>
</p>

> [!CAUTION]
> Go by your meter, not by the cable colours. Sellers wire JST-PH plugs both ways, and a reversed cell can burn the board.

## Build

18 steps in four parts. The [build guide (PDF)](docs/Build-Guide.pdf) has every step in full, plus the tools list and help if something goes wrong. Build from the PDF; this is the short version.

<details>
<summary><b>A · Make the contacts</b> (steps 1–4)</summary>
<br>

<table>
<tr>
<td width=50% valign="top"><img src="docs/images/step-01.webp" alt="Wire jig and two 20 mm copper wires" width="100%"><br><b>1. Cut two wires</b><br>Bare, stiff core of 1.5 mm² house cable, 20 mm each.</td>
<td width=50% valign="top"><img src="docs/images/step-02.webp" alt="Bending a wire over the edge of the jig" width="100%"><br><b>2. Bend them on the jig</b><br>One end into the hole, press into the groove, bend the rest down over the edge.</td>
</tr>
<tr>
<td width=50% valign="top"><img src="docs/images/step-03.webp" alt="Pushing the two contacts into the lid" width="100%"><br><b>3. Push them into the lid</b><br>The long leg goes toward the middle. Both lie flat in the raised block.</td>
<td width=50% valign="top"><img src="docs/images/step-04.webp" alt="Soldering the lid cables to the legs" width="100%"><br><b>4. Solder and fold</b><br>Solder 10 cm of cable to each long leg. Fold the legs flat into their grooves, then tape over.</td>
</tr>
</table>

</details>

<details>
<summary><b>B · Wire it on the table</b> (steps 5–8)</summary>
<br>

<table>
<tr>
<td width=50% valign="top"><img src="docs/images/step-06.webp" alt="Meter on the plug of the cell showing 3.7 V" width="100%"><br><b>5. Check the battery plug</b><br>Solder cables to the loose socket, plug it into the cell and measure. Red must be plus.</td>
<td width=50% valign="top"><img src="docs/images/step-07.webp" alt="Socket cables on the BAT pads of the board" width="100%"><br><b>6. Connect the board</b><br>Cell unplugged: red to BAT +, black to BAT −. Then wake the board with USB and mark the plus output.</td>
</tr>
<tr>
<td width=50% valign="top"><img src="docs/images/step-08.webp" alt="Board, switch and lid wired together" width="100%"><br><b>7. Wire switch and lid</b><br>Output + through the switch to the red lid cable, output − to the black one.</td>
<td width=50% valign="top"><img src="docs/images/step-09.webp" alt="Meter on the lid contacts showing 5.0 V" width="100%"><br><b>8. Test it</b><br>Between the contacts you want 4.75 to 5.25 V, plus on the side marked +.</td>
</tr>
</table>

</details>

<details>
<summary><b>C · Fill and close the case</b> (steps 9–16)</summary>
<br>

<table>
<tr>
<td width=50% valign="top"><img src="docs/images/step-10.webp" alt="Nut dropping into its pocket" width="100%"><br><b>9. Drop in the nut</b><br>From the inside, so a pull on the strap cannot take it out.</td>
<td width=50% valign="top"><img src="docs/images/step-11.webp" alt="Charger board going onto its foam tape" width="100%"><br><b>10. Tape in the board</b><br>The four LEDs must sit at the window in the side wall.</td>
</tr>
<tr>
<td width=50% valign="top"><img src="docs/images/step-12.webp" alt="Switch dropping into its cradle" width="100%"><br><b>11. Drop in the switch</b><br>The lever points out through the slot.</td>
<td width=50% valign="top"><img src="docs/images/step-13.webp" alt="Cell lying on two strips of foam tape" width="100%"><br><b>12. Lay in the cell</b><br>Two strips of foam tape, press with a flat hand only. Never force a cell.</td>
</tr>
<tr>
<td width=50% valign="top"><img src="docs/images/step-15.webp" alt="Lid tipping under the hook" width="100%"><br><b>13–14. Screw and hook the lid</b><br>Tracker screw head down on the nut; switch off, plug the cell in, tape the cables, hook the lid on flat.</td>
<td width=50% valign="top"><img src="docs/images/step-17.webp" alt="Meter on the closed puck showing 5.0 V" width="100%"><br><b>15–16. Screw and measure</b><br>Three M3 screws snug by hand, then about 5 V across the contacts, plus on the side marked +.</td>
</tr>
</table>

</details>

<details>
<summary><b>D · Screw on the tracker and charge</b> (steps 17–18)</summary>
<br>

<table>
<tr>
<td width=50% valign="top"><img src="docs/images/step-18.webp" alt="Hex key turning the center screw from below" width="100%"><br><b>17. Screw the tracker on</b><br>5/32" hex key from below. After about 4 turns the rubber pad lies on the puck. Your strap screw may reach 9 mm into the puck at most.</td>
<td width=50% valign="top"><img src="docs/images/step-19.webp" alt="USB-C port and LED window in the side of the puck" width="100%"><br><b>18. Charge it</b><br>Off your body, in a LiPo bag or on stone or metal. Stay near it, and unplug it if it gets hot.</td>
</tr>
</table>

</details>

## LEDs

<p align="center">
<picture>
  <source media="(prefers-color-scheme: light) and (max-width: 640px)" srcset="docs/images/leds-light-phone.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/leds-light.svg">
  <source media="(prefers-color-scheme: dark) and (max-width: 640px)" srcset="docs/images/leds-dark-phone.svg">
  <img alt="The four LEDs while charging and while running, one state after the other. The table below has the same information." src="docs/images/leds-dark.svg" width="100%">
</picture>
</p>

<details>
<summary><b>The same as a table</b></summary>
<br>

| | Charging | Running |
| :--- | :--- | :--- |
| 1 LED | blinks: below 25 % | steady: 3–25 %, blinking: nearly empty |
| 2 LEDs | second blinks: 25–50 % | 25–50 % |
| 3 LEDs | third blinks: 50–75 % | 50–75 % |
| 4 LEDs | fourth blinks: above 75 %, all steady: full | above 75 % |

</details>

From the data sheet of the board's IP5305 chip. A strip of clear tape over the window, from inside, keeps sweat out.

## Pick your battery

The cell sets the size of the case. All four versions have the LED window, use the same other parts, are exact squares 16 mm flat, and passed the same fit checks.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: light) and (max-width: 640px)" srcset="docs/images/sizes-light-phone.svg">
  <source media="(prefers-color-scheme: light)" srcset="docs/images/sizes-light.svg">
  <source media="(prefers-color-scheme: dark) and (max-width: 640px)" srcset="docs/images/sizes-dark-phone.svg">
  <img alt="The four versions to scale: 64.5 mm with 2000 mAh and the tracker 5.6 mm off the middle, 67.7 mm with 1500 mAh, 71.7 mm with 1600 mAh and 75.7 mm with 2000 mAh, these three with the tracker centered." src="docs/images/sizes-dark.svg" width="100%">
</picture>
</p>

| Version | Size | Tracker | Cell |
| :--- | :--- | :--- | :--- |
| **[`print/`](print)** | 67.7 mm | centered | 103048, 1500 mAh |
| [`variants/centered-1600mAh-71.7mm/`](variants/centered-1600mAh-71.7mm) | 71.7 mm | centered | 953248, 1600 mAh |
| [`variants/centered-2000mAh-75.7mm/`](variants/centered-2000mAh-75.7mm) | 75.7 mm | centered | 103450, 2000 mAh |
| [`variants/compact-2000mAh-64.5mm/`](variants/compact-2000mAh-64.5mm) | 64.5 mm | 5.6 mm off | 103450, 2000 mAh |

For a 1600 or 2000 mAh cell, measure yours first and confirm it may be charged at 1.2 A; the 2000 mAh versions fit the [EREMIT 103450](https://www.eremit.de/p/eremit-3-7v-2000mah-lipo-akku-103450).

## Checks

The exported print files were measured against HTC's own 3D model of the Tracker 3.0:

| | Result |
| :--- | :--- |
| Tracker body over the puck's middle | off by 0.01 mm |
| Stabilizing pin in its hole | at least 0.36 mm free all round |
| Contact block in its recess | at least 0.43 mm free all round |
| Tracker's spring pins | pressed in 0.68 to 1.18 mm of 1.58 mm |
| Screw in the tracker's thread | about 4 turns, 2.4 mm short of the bottom |
| The four charge LEDs, tracker mounted | in view from level to 66° above |

> [!IMPORTANT]
> **Not proven yet:** everything a real print shows (tolerances, strength, how the contacts hold up), the board and cell sizes (measured from seller photos), the radio (the cell sits about 18 mm from the tracker's antenna, HTC recommends 30 mm), runtime, and idle switch-off.

Built one? Please [open an issue](https://github.com/Hemiize/vive-tracker-battery-puck/issues/new) and say how it went.

## Change it

| Folder | What is in it |
| :--- | :--- |
| [`print/`](print) | STL and 3MF files, and [`assembly.step`](print/assembly.step) for any CAD program |
| [`cad/`](cad) | The parametric source (Partdown text). `cell_w` and `cell_l` set the size; the square and centering follow |
| [`tools/`](tools) | Python scripts that check the fit and draw the guide and these pictures |
| [`docs/`](docs) | The build guide, the pictures and the model for the 3D viewer |

```
pip install numpy scipy trimesh shapely networkx rtree manifold3d
python tools/fit_check_t3.py
python tools/screw_check.py
```

`tools/tracker_fit.py` and `tools/led_check.py` also need HTC's 3D model of the tracker, which is not in this repository.

## Credits and license

The idea comes from [BreadDoesStuff/vive-tracker-pogo-battery](https://github.com/BreadDoesStuff/vive-tracker-pogo-battery). The parts here are drawn from scratch, and none of that project's files are included.

[MIT](LICENSE). You build and use this at your own risk. This project is not affiliated with or endorsed by HTC. VIVE is a trademark of HTC Corporation; the tracker appears in the pictures only to show how the puck fits.
