# Enclosure-BrickHammer-M8

A parametric enclosure for attaching Teensy 4.1 with heatsink onto the back of TrimUI Brick Hammer so you can have Headless Dirtywave M8 on the go.

It fits the original metal Brick Hammer and plugs straight into the Hammer's rear USB-C port, so there's no cable between the two.

![Assembled](images/assembled.png)

## Features

- Fills the stepped area on the Hammer's back, ending flush with the top of the step. Only the heatsink sticks up, through a centered window.
- Plugs directly into the rear USB-C port through a 90° USB-C plug board. The board is held front and back, and can wiggle a bit so the port sets its final position.
- Two ways to attach:
  - **Screwed down:** (recommended) M2×10 screws go into the Hammer's own back-screw holes. Use this for travel.
  - **Plug only:** (expedient) no screws into the device, which is viable for undisturbed desk use or with an extension cable.
- The lid is held by snap tabs plus 2-4 screws, so it stays closed in either mode.
- MicroSD access from the side, with a chamfered finger scoop in the lid and a fingernail scoop below the card.
- Pinhole over the Teensy program button.
- Shoulder buttons (L1/L2/R1/R2) stay largely reachable.
- Prints in PLA. The base needs no supports.
- Fully parametric [CadQuery](https://github.com/CadQuery/cadquery) source.

![Exploded](images/exploded.png)

## Bill of materials

| Qty | Part | Notes |
|---|---|---|
| 1 | TrimUI Brick Hammer | Original metal version |
| 1 | Teensy 4.1, **no headers** | Flashed with M8 headless firmware |
| 1 | Copper heatsink, 12 × 12 × 5 mm | With thermal tape/pad - the kind common for Raspberry Pi 4/5|
| 1 | microSD card | For M8 |
| 1 | USB-C male plug on a 90° breakout board | Board 9 × 5.5 × 1 mm, shell ~2 mm from one long edge, pads along the other long edge, CC resistor on board. You can find them on Amazon or AliExpress, see reference below. |
| ~25 cm | 30 AWG wire | 4 conductors: VBUS, GND, D+, D− |
| 2 | M2 heat-set inserts, 3.6 mm OD × 4 mm | Lid retention - Ruthex RX-M2x4 or similar|
| 2 | M2 cylinder-head screws, ~5 mm thread, ≤ 4.2 mm head diameter, ~1 mm head height | The Hammer's original back screws fit |
| 2 | M2 × 10 cylinder-head screws, ≤ 4.2 mm head | Mounting to the Hammer |
| 1 | Printed base | `stl/m8_base.stl` |
| 1 | Printed lid | `stl/m8_lid.stl` |

### USB-C Plug Reference

![These USB-C plugs might not say the PCB is at 90°, but as along as you know what to look for, you should be able to.](images/usbc-reference.png)

## Tools

- 3D printer
- Soldering iron with conventional and heat-set insert tips
- Screwdriver with T6 bit

## Printing

Tested on a Prusa i3 MK3S+ with a 0.4 mm nozzle, 0.2 mm layers and Prusa-brand PLA.

- **Base:** print as oriented (floor down). No supports.
- **Lid:** print as oriented (top face down). Paint supports onto the four screw recesses only. Alternatively, set `SAC_LAYER = 0.2` in the script to add sacrificial bridge layers instead, then push them out with a screw or a 2 mm drill bit after printing.
- The test-fit values in the script assume a little PLA shrinkage. If your parts come out a different size, see [Customizing](#customizing).

## Assembly

1. **Inserts:** heat-set the two M2 inserts into the bosses along the base's top-edge wall.
2. **Wiring:** solder four short 30 AWG wires to the plug board's pads:
   - VBUS → Teensy **VIN**
   - GND → **GND**
   - D+ / D− → the Teensy's micro-USB data lines (at the micro-B connector pins)

   Keep D+/D− short, equal length and lightly twisted. It may be easier for cable routing to solder VBUS and GND from the top of Teensy rather than from below. I did it from below.
3. **Teensy:** press it into the base. It snaps between the fences, with the pin rows resting on the ledges. The SD slot goes toward the side opening.
4. **Plug board:** drop it into the tongue slot **pad edge down**. The wires fall into the gap between the two rear-stop fingers and run along the channel to the Teensy's USB end.
5. **Lid:** hook the two snap tabs on the step side first, lower the lid, then fit the two short M2 screws into the inserts.
6. **Mounting:**
   - **Screwed down:** remove the Hammer's two back screws near its top edge (keep them, they're the lid screws). Slide the enclosure toward the step until the plug seats fully, then fit two M2×10 screws through the slots into the Hammer. The slots give ±0.5 mm of adjustment.
   - **Plug only:** just plug it in. Fine on a desk. For travel, use the screws, because levering forces would otherwise go into the Hammer's USB-C receptacle.

**Firmware updates:** flash through the USB-C plug (either directly or via extension cable), or take the lid off and use the Teensy's micro-USB. Never connect both at once.

### Assembly Picture
![Open view](images/open.jpg)


## Customizing

`src/m8_mount.py` builds everything from named parameters. You need Python 3 and CadQuery:

```bash
pip install cadquery
cd src
python m8_mount.py   # writes m8_base.stl, m8_lid.stl (print-oriented) and m8_assembly.step
```

Parameters you're most likely to change:

| Parameter | What it does |
|---|---|
| `SEAT_CORR` | How deep the plug seats in the Hammer's port. Adjust if the enclosure's top edge doesn't come out flush. |
| `X_GROW`, `Y_GROW_TOP` | Outline growth to compensate for shrinkage. |
| `FENCE_CLR` | How tightly the Teensy fits in the base. |
| `HS_Y_OFF`, `MCU_FROM_USB_END`, `HS_WIN_CLR` | Position of the heatsink window and the clearance around it. |
| `B90_*`, `PLUG_FX/FZ`, `RELIEF_HW` | Plug board size, plug float and front-wall relief, for other 90° plug boards. |
| `RIB_GAP` | Height of the lid's hold-down ribs above the Teensy. |
| `SD_SCOOP_*` | Size of the SD card finger scoop. |
| `SAC_LAYER` | Sacrificial bridge layers over the lid recesses: 0 for supports, 0.2 for bridging. |

## Credits

Designed, iteratively prototyped, assembled and test-fitted by me, with CAD modeling and design iterations by [Claude](https://claude.ai) (Anthropic).

## License

[CC BY-SA 4.0](LICENSE). You're free to share and adapt it, including commercially, as long as you give attribution and release your adaptations under the same license.
