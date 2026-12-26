<p align="center">
  <img src="docs/images/banner.png" alt="Battery puck for the VIVE Tracker 3.0: 67.7 x 67.7 x 16 mm, 1500 mAh, USB-C, about 24 euros in parts" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/status-not%20built%20yet-d6303a" alt="Status: not built yet">
  <img src="https://img.shields.io/badge/tracker-VIVE%203.0-1b1f26" alt="For the VIVE Tracker 3.0">
  <img src="https://img.shields.io/badge/print-PETG%2C%20no%20supports-f08a00" alt="Prints in PETG without supports">
  <img src="https://img.shields.io/badge/license-MIT-2f8f5b" alt="MIT license">
</p>

<p align="center">
  <a href="Vive-Tracker-Puck-V3.zip"><b>Download everything (ZIP)</b></a> ·
  <a href="docs/Build-Guide.pdf"><b>Illustrated build guide (PDF)</b></a> ·
  <a href="print"><b>Print files</b></a>
</p>

---

<table>
<tr>
<td width="46%"><img src="docs/images/assembly.gif" alt="The puck coming apart and going back together" width="100%"></td>
<td>

### What it is

A 3D-printed battery pack that sits between your tracker and its strap.

- **Centered.** An exact square, with the tracker's body over its middle.
- **No cable to the tracker.** Two copper contacts feed 5 V into its pogo pins.
- **Easy to charge.** USB-C on the side, next to a real power switch.
- **Shows its charge.** A window in the side shows the board's four LEDs, even with the tracker on.
- **Strong strap mount.** The 1/4" nut sits inside the case, so it cannot pull out.
- **No glue.** Three screws, a hook, and foam tape under the board and cell.
- **Cheap.** About €24 in parts for one, about €44 for three, plus some shipping.

</td>
</tr>
</table>

> [!WARNING]
> **Nobody has built this puck yet.** It was designed and checked on the computer only. Build one and test it before you make more. It holds a LiPo cell, which can catch fire if it is shorted, crushed or wired the wrong way round. If you have not worked with LiPo cells before, ask someone who has to look over your build before you charge it.

## Print

| File | Print | Walls | Infill | Layer |
|---|---|---|---|---|
| [`case.stl`](print/case.stl) | one per puck | 4 | 40 % | 0.2 mm |
| [`lid.stl`](print/lid.stl) | one per puck | 4 | 100 % | 0.2 mm |
| [`wire-jig.stl`](print/wire-jig.stl) | one for all pucks | 4 | 40 % | 0.2 mm |

Use matte black PETG, about 37 g for all three. No supports. [`all-parts-one-plate.3mf`](print/all-parts-one-plate.3mf) has them on one 220 × 220 mm bed.

**Print the lid first** and set it on your bare tracker, with no wires in it. The pin and the contact block should drop in without force. That tests the fit before you spend money on parts.

## Parts for one puck

Prices were read on 25 December 2026, from shops in the EU.

| Qty | Part | Shop | Price |
|---|---|---|---|
| 1 | **LiPo cell 103048**, 1500 mAh, protection board, JST-PH 2.0 plug, at most 10.05 × 30.5 × 50.5 mm | [Soldered](https://soldered.com/products/li-po-battery-1500mah-3-7v-103048-jst) (sold out that day) or [AM Electronics](https://amelectronics.pl/p/2531) | €6.50 or 29.90 PLN |
| 1 | **IP5305 USB-C** charger and 5 V board | [androegg.de](https://www.androegg.de/shop/ip-5305-5v-power-bank-modul-usb-c-boost-step-down-2in1-laderegler/) | €1.98 |
| 1 | **JST-PH 2.0 lead**, "2 polig 300 mm + Buchse" | [androegg.de](https://www.androegg.de/shop/jst-ph-2-0-30cm-adapterkabel-buchse/) | €1.38 |
| 1 | **Slide switch SS12D00**, "4mm", pack of 5 | [androegg.de](https://www.androegg.de/shop/5-stueck-pcs-1p2t-schiebeschalter/) | €2.49 |
| 1 | **Screw 1/4"-20 UNC × 5/16"**, button head, pack of 5 | [zollschraubendirekt.de](https://zollschraubendirekt.de/Linsenkopfschraube-mit-ISK-1-4-20-UNC-x-5-16-Edelstahl-A2-18-8_5) | €2.49 |
| 1 | **Hex nut 1/4"-20 UNC**, pack of 10 | [zollschraubendirekt.de](https://zollschraubendirekt.de/Sechskantmutter-1-4-20-UNC-Edelstahl-A2_4) | €2.49 |
| 3 | **Screw M3 × 8**, countersunk, hex socket | [eBay](https://www.ebay.de/itm/385733258418) | from €1.19 |

Also: 4 cm of stiff copper core from 1.5 mm² house cable, 40 cm of flexible 26 AWG cable, 1 mm foam tape, Kapton or electrical tape, heat-shrink tube and solder.

<details>
<summary><b>Do not swap these parts without checking</b></summary>

- **Board.** IP5306 and RBS18626 boards charge at 2.1 to 2.4 A, too fast for this cell. The J5019 is set to 9 V in the shop and can destroy the tracker. Any other board must put out 4.75 to 5.25 V.
- **Cell.** Only with a protection board, and rated for 1.2 A charging. Soldered's data sheet allows 1.5 A. AM Electronics states no limit, so ask first. Measure the cell before you print the case: the bay takes at most 30.7 × 51.5 × 10.1 mm.
- **Tracker screw.** Never longer than 5/16" (7.94 mm).

</details>

## Wiring

<p align="center"><img src="docs/images/wiring.svg" alt="Wiring plan: cell to board, board plus through the switch to the plus contact, board minus to the minus contact" width="760"></p>

Go by your meter, not by the cable colours. Sellers wire JST-PH plugs both ways, and a reversed cell can burn the board.

## Build

The [build guide](docs/Build-Guide.pdf) has 18 steps with a picture for each, a tools list, checks with your meter, and help if something goes wrong.

<table>
<tr>
<td><a href="docs/Build-Guide.pdf"><img src="docs/images/guide-page-5.png" alt="Guide page 5: make the contacts"></a></td>
<td><a href="docs/Build-Guide.pdf"><img src="docs/images/guide-page-6.png" alt="Guide page 6: wiring plan"></a></td>
<td><a href="docs/Build-Guide.pdf"><img src="docs/images/guide-page-9.png" alt="Guide page 9: everything in its place"></a></td>
<td><a href="docs/Build-Guide.pdf"><img src="docs/images/guide-page-10.png" alt="Guide page 10: close the puck"></a></td>
</tr>
</table>

1. **Contacts.** Bend two copper wires on the jig, push them into the lid, solder, fold and tape over.
2. **Electronics.** Wire the cell's socket, the board and the switch on the table. Test for 5 V.
3. **Case.** Nut, board, switch, cell and tracker screw go in. Hook the lid on and drive three screws.
4. **Tracker.** Turn the center screw from below, through the nut, with a 5/32" hex key.

**In use:** charge the puck off your body, in a LiPo bag or on stone or metal, and stay near it. Stop using it if it swells, gets crushed or gets wet.

### What the LEDs mean

| | Charging | Running |
|---|---|---|
| 1 LED | blinks: below 25 % | steady: 3 to 25 %, blinking: nearly empty |
| 2 LEDs | second one blinks: 25 to 50 % | 25 to 50 % |
| 3 LEDs | third one blinks: 50 to 75 % | 50 to 75 % |
| 4 LEDs | fourth one blinks: above 75 %, all steady: full | above 75 % |

This is from the data sheet of the board's IP5305 chip. A strip of clear tape over the window, from inside, keeps sweat out.

## Other battery sizes

The cell sets the size of the case. All four versions have the LED window, use the same other parts and passed the same fit checks. `wire-jig.stl` is the same for all of them.

| Version | Size | Tracker | Cell |
|---|---|---|---|
| **[`print/`](print)** | 67.7 × 67.7 × 16 mm | centered | 103048, 1500 mAh |
| [`variants/centered-1600mAh-71.7mm/`](variants/centered-1600mAh-71.7mm) | 71.7 × 71.7 × 16 mm | centered | 953248 (9.5 × 32 × 50 mm), 1600 mAh |
| [`variants/centered-2000mAh-75.7mm/`](variants/centered-2000mAh-75.7mm) | 75.7 × 75.7 × 16 mm | centered | 103450, 2000 mAh |
| [`variants/compact-2000mAh-64.5mm/`](variants/compact-2000mAh-64.5mm) | 64.5 × 64.5 × 16 mm | 5.6 mm off the middle | 103450, 2000 mAh |

The 1600 mAh version takes a cell of at most 32.7 × 51.5 × 10.1 mm, protection board included. Its size comes from a seller's picture, so measure yours first, and check that it may be charged at 1.2 A.

The 2000 mAh versions fit the [EREMIT 103450](https://www.eremit.de/p/eremit-3-7v-2000mah-lipo-akku-103450). Its data sheet gives no charge limit, so ask the shop whether 1.2 A is fine. The guide's pictures show the 1500 mAh version.

## Checked on the computer

The exported print files were measured against HTC's own 3D model of the Tracker 3.0:

| | Result |
|---|---|
| Tracker body over the puck's middle | off by 0.01 mm |
| Stabilizing pin in its hole | at least 0.36 mm free all round |
| Contact block in its recess | at least 0.43 mm free all round |
| Tracker's spring pins | pressed in 0.68 to 1.18 mm of 1.58 mm |
| Screw in the tracker's thread | about 4 turns, 2.4 mm short of the bottom |
| Closing the lid, hex key, strap screw | nothing in the way |
| The four charge LEDs, tracker mounted | in view from level to 66° above |

### Not proven yet

- **Everything a real print shows:** tolerances, strength, and how well the contacts hold up.
- **Board and cell sizes.** The board and its LEDs were measured from the seller's photos.
- **Radio.** The cell sits about 18 mm from the tracker's antenna, and HTC recommends 30 mm. Watch for dropouts.
- **Runtime.** The cell holds 5.55 Wh, before losses.
- **Idle switch-off.** The board turns off when it feeds less than about 45 mA for 32 seconds. A full, idle tracker might fall below that.

Built one? Please open an issue and say how it went.

## Change it

| Folder | What is in it |
|---|---|
| [`print/`](print) | STL and 3MF files, and [`assembly.step`](print/assembly.step) for any CAD program |
| [`cad/`](cad) | The parametric source (Partdown text). `cell_w` and `cell_l` in `case.part.txt` set the cell size, and the square and the centering follow |
| [`tools/`](tools) | Python scripts that check the fit and draw the guide |
| [`docs/`](docs) | The build guide and pictures |

After a change, export new STL files and run the checks:

```
pip install numpy scipy trimesh shapely networkx rtree manifold3d
python tools/fit_check_t3.py
python tools/screw_check.py
```

`tools/tracker_fit.py` and `tools/led_check.py` also need HTC's 3D model of the tracker, which is not in this repository.

## Credits and license

The idea comes from [BreadDoesStuff/vive-tracker-pogo-battery](https://github.com/BreadDoesStuff/vive-tracker-pogo-battery). The parts here are drawn from scratch, and none of that project's files are included.

[MIT](LICENSE). You build and use this at your own risk. This project is not affiliated with or endorsed by HTC. VIVE is a trademark of HTC Corporation. The tracker appears in the pictures only to show how the puck fits.
