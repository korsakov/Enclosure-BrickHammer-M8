"""
Headless M8 (Teensy 4.1) enclosure for TrimUI Brick Hammer - v8 (90 deg plug board, split rear stop, lid inserts, cylinder-head screws) - v14: thicker lid floor under device-screw heads
Parametric CadQuery model.

Coordinate system (device back facing up):
  X = across device width (0 = left edge when looking at the back, top edge toward you)
  Y = from device top edge (0) toward the step wall (port wall at PORT_Y)
  Z = up from the flat back area (0) ; step top at STEP_H
"""
import cadquery as cq

# ---------------- Device (measured) ----------------
DEV_W = 72.0          # device width (measured ~72.2)
STEP_H = 8.0          # step height (measured)
PORT_Y = 45.0         # step wall / port mouth distance from top edge (measured)
PORT_X = DEV_W / 2    # port assumed centered (CONFIRM)
PORT_Z = 4.0          # port center above flat area (measured)
GAP_W = 14.0          # L2-R2 gap (measured)
BTN_OVERHANG = 11.0   # how far L2/R2 stick out from the step wall (measured)
SCREW_X = 6.75        # device screw center from side edge (measured)
SCREW_Y = 5.0         # device screw center from top edge (measured)

# ---------------- Teensy 4.1 (PJRC) ----------------
T_L, T_W, T_PCB = 60.96, 17.78, 1.6
MCU_FROM_USB_END = 29.0   # heatsink center from USB end of board (from photo)
HS_Y_OFF = 0.3            # heatsink offset on the Teensy (photo said 0.8; v10 test-fit showed 0.5 less)
USB_OVERHANG = 1.7        # micro-B sticks out past board end (photo)
SD_PROTRUDE = 2.3         # inserted card sticks out past board end (photo)
SD_FROM_USB_END = 48.5    # SD socket start
PROG_FROM_USB_END = 42.6  # program button center (photo)
MCU_H, PAD_H = 1.2, 0.3
HS, HS_H = 12.0, 5.0      # copper heatsink 12x12x5

# ---------------- USB-C plug on a 90 deg breakout board ----------------
SHELL_W, SHELL_H = 8.34, 2.56   # USB-C spec
INSERT = 6.65                   # USB-C mating depth (nominal)
B90_W, B90_H, B90_T = 9.0, 5.5, 1.0   # board: 9 across (X), 5.5 tall (Z), 1.0 thick (Y) - measured
B90_SHELL_EDGE = 2.05   # shell center to the board's near long edge (photo) - board installed pad-edge DOWN
B90_COLLAR = 1.0        # plastic between board face and shell (measured ~1)
B90_TO_TIP = 8.6        # board front face to shell tip (photo estimate: 1.0 collar + ~7.6 shell) - CONFIRM
PAD_STRIP_TOP = 2.2     # pads / resistor live below this Z (along the lower long edge)
PLUG_FX, PLUG_FZ = 0.3, 0.25    # plug float (X, Z)
B90_YCLR = 0.15                 # total front/back clearance on the board slot
RES_RELIEF = 0.8                # full-height relief in the front wall face (resistor + shell pin solder rows)
RELIEF_HW = 3.6                 # relief half-width; board front face bears only on the outer "rails"
SD_SCOOP_DEPTH, SD_SCOOP_W, SD_SCOOP_CHAMFER = 5.0, 14.0, 0.8   # lid edge scoop over the SD card
SAC_LAYER = 0.0                 # sacrificial bridge layer over lid recesses (poke through after printing)
REAR_BRIDGE_T = 1.6             # rear stop thickness
REAR_GAP = 6.2                  # open gap between the two rear-stop fingers (pads span ~5.4)

# ---------------- Enclosure ----------------
INSET = 0.2           # keep footprint slightly inside device edges
WALL = 1.6
FLOOR = 1.0
X_GROW = 0.25         # test-fit: add 0.25 mm per side in X (PLA shrink compensation)
OUT_X0, OUT_X1 = INSET - X_GROW, DEV_W - INSET + X_GROW
Y_GROW_TOP = 0.5     # test-fit v7: top edge sat ~0.5 mm short of the device top edge
OUT_Y0 = INSET - Y_GROW_TOP
# Teensy bottom-side SMD parts: board rides on ledges under the pin rows, over a thinned floor
COMP_H, COMP_CLR = 1.0, 0.1   # bottom component height + clearance
POCKET_FLOOR = 0.4            # floor left under the Teensy (2 layers at 0.2)
LEDGE_W = 2.0                 # ledge width under each pin row
HS_WIN_CLR = 1.0              # test-fit: heatsink window clearance per side (was 0.5)
RIB_GAP = 0.2                 # test-fit: ribs stop 0.2 mm above the board (lid was deflecting)
FENCE_CLR = 0.05              # test-fit: had ~0.5 mm total play, fences moved in 0.25 each
LID_T = 1.2
TOP_Z = STEP_H                 # flush with step top
LID_Z0 = TOP_Z - LID_T         # 6.8
BTN_FRONT_Y = PORT_Y - BTN_OVERHANG   # where L2/R2 start (=34)
CLR = 0.3             # general fit clearance
SCREW_HOLE = 2.4
SCREW_SLOT = 1.0      # +/-0.5 mm Y adjust: plug seats first, then tighten screws
HEAD_D, HEAD_RECESS = 4.6, 2.5   # cylinder head 4 mm x 2 mm, sits 0.5 below top
BOSS_R = 3.0
BOSS_SPLIT_Z = 4.5    # base boss top / lid boss bottom -> 1.0 mm (5 layers @0.2) under the M2x10 heads
LID_BOSS_R = 3.4      # lid boss around the device-screw counterbore slots (0.6 mm wall at slot ends)
# Lid-to-base heat-set inserts (lid stays closed with or without the device screws).
# Screws: the Brick's original M2 screws - cylinder head ~1 mm tall, ~5 mm thread.
INSERT_POS = [(20.0, 5.0), (52.0, 5.0)]
INS_HOLE_D, INS_DEPTH = 3.2, 4.5   # for 3.6 OD x 4 mm M2 heat-set inserts
INS_BOSS_R = 3.0
INS_SPLIT_Z = 5.8                  # base insert boss top / lid boss bottom -> 2.2 mm of lid under the head recess
INS_HEAD_D, INS_HEAD_H = 4.6, 1.05 # head recess (1 mm head sits flush)
LID_HOLE_D = 2.3

TONGUE_W = 12.2
TONGUE_X0, TONGUE_X1 = PORT_X - TONGUE_W / 2, PORT_X + TONGUE_W / 2

# Derived plug placement (fully seated)
SEAT_CORR = -2.0                     # test-fit (v3 plug): plugs seat ~2 mm shallower than modeled
shell_y1 = PORT_Y + INSERT + SEAT_CORR  # shell tip when fully seated (49.65)
bf_y = shell_y1 - B90_TO_TIP          # board front face
bb_y = bf_y - B90_T                   # board rear face (pads, wires)
shell_y0 = bf_y + B90_COLLAR          # where the metal shell starts
B90_Z1 = PORT_Z + B90_SHELL_EDGE      # board top (6.05)
B90_Z0 = B90_Z1 - B90_H               # board bottom (0.55)
TONGUE_Y1 = 43.35                     # tongue front: v4 test-fit gave ~2 mm to the step wall

# Teensy placement: SD end near right wall, board just past the screw bosses
# Teensy is rotated 180 deg vs v2: USB end on the right (+X), SD on the left.
# That puts the heatsink's 0.8 mm side offset toward the top edge, which lets the window center in Y.
T_X1 = DEV_W / 2 + MCU_FROM_USB_END   # heatsink centered in X
T_X0 = T_X1 - T_L
T_Y0 = SCREW_Y + BOSS_R + 0.4
T_Y1 = T_Y0 + T_W
T_YC = (T_Y0 + T_Y1) / 2
T_Z0 = POCKET_FLOOR + COMP_H + COMP_CLR   # board underside height (1.5)
def ux(d):
    """X position of a point d mm from the Teensy's USB end."""
    return T_X1 - d


MCU_X = ux(MCU_FROM_USB_END)
HS_Y = T_YC - HS_Y_OFF        # offset flips with the 180 deg rotation
PROG_X = ux(PROG_FROM_USB_END)
SD_TIP_X = T_X0 - SD_PROTRUDE
# body front chosen so the lid's main rectangle is centered on the heatsink in Y
BODY_Y1 = 32.78   # frozen at the v3-v10 value (was 2*HS_Y - INSET); button gap and test-fit are good


def box(x0, x1, y0, y1, z0, z1):
    return (cq.Workplane("XY")
            .box(x1 - x0, y1 - y0, z1 - z0, centered=False)
            .translate((x0, y0, z0)))


def cyl(x, y, z0, z1, r):
    return cq.Workplane("XY").workplane(offset=z0).center(x, y).circle(r).extrude(z1 - z0)


def slot(x, y, z0, z1, w, extra_len):
    """Y-oriented slot (stadium) of width w, total length w+extra_len."""
    return (cq.Workplane("XY").workplane(offset=z0).center(x, y)
            .slot2D(w + extra_len, w, angle=90).extrude(z1 - z0))


SLOT_W, SLOT_H = SHELL_W + 2 * PLUG_FX, SHELL_H + 2 * PLUG_FZ


def shell_slot(y0, y1):
    """Racetrack (USB-C shell outline + float) prism running along Y from y0 to y1."""
    p = (cq.Workplane("XZ", origin=(0, (y0 + y1) / 2, 0)).center(PORT_X, PORT_Z)
         .slot2D(SLOT_W, SLOT_H).extrude((y1 - y0) / 2, both=True))
    return p


screws = [(SCREW_X, SCREW_Y), (DEV_W - SCREW_X, SCREW_Y)]
snap_xs = [16.0, DEV_W - 16.0]


# ======================= BASE =======================
def make_base():
    x0, x1 = OUT_X0, OUT_X1
    y0, y1 = OUT_Y0, BODY_Y1
    b = box(x0, x1, y0, y1, 0, LID_Z0).edges("|Z").fillet(1.0)
    b = b.cut(box(x0 + WALL, x1 - WALL, y0 + WALL, y1 - WALL, FLOOR, LID_Z0 + 1))

    # tongue (carries the plug through the L2/R2 gap)
    b = b.union(box(TONGUE_X0, TONGUE_X1, y1 - WALL, TONGUE_Y1, 0, LID_Z0))

    # screw bosses
    for sx, sy in screws:
        b = b.union(cyl(sx, sy, 0, BOSS_SPLIT_Z, BOSS_R))
    for ix, iy in INSERT_POS:   # insert bosses, flush with the base top
        b = b.union(cyl(ix, iy, 0, INS_SPLIT_Z, INS_BOSS_R))

    # Teensy locating fences (long edges) and USB-end stops
    fz1 = T_Z0 + T_PCB
    b = b.union(box(T_X0 + 10, T_X1 - 10, T_Y0 - FENCE_CLR - 0.8, T_Y0 - FENCE_CLR, 0, fz1))
    b = b.union(box(T_X0 + 10, T_X1 - 10, T_Y1 + FENCE_CLR, T_Y1 + FENCE_CLR + 0.8, 0, fz1))
    # ledges under the pin rows (board sits on these, bottom SMD parts hang over the pocket)
    b = b.union(box(T_X0 + 0.5, T_X1 - 0.5, T_Y0 - FENCE_CLR, T_Y0 + LEDGE_W, 0, T_Z0))
    b = b.union(box(T_X0 + 0.5, T_X1 - 0.5, T_Y1 - LEDGE_W, T_Y1 + FENCE_CLR, 0, T_Z0))
    for yy in (T_Y0 + 0.5, T_Y1 - 3.0):
        b = b.union(box(T_X1 + CLR, T_X1 + CLR + 0.8, yy, yy + 2.5, 0, fz1))

    # ---- cuts ----
    # thinned floor pocket under the Teensy, between the ledges
    b = b.cut(box(T_X0 - 0.5, T_X1 + 0.5, T_Y0 + LEDGE_W, T_Y1 - LEDGE_W, POCKET_FLOOR, FLOOR + 0.01))
    # --- 90 deg plug board pocket ---
    s0, s1 = bb_y - B90_YCLR / 2, bf_y + B90_YCLR / 2       # board slot (Y)
    hw = B90_W / 2 + PLUG_FX                                 # board slot half-width
    # wire channel from the body into the tongue, ending at the board slot
    b = b.cut(box(PORT_X - hw, PORT_X + hw, y1 - WALL - 1, s1, POCKET_FLOOR, LID_Z0 + 1))
    # shell + collar passage through the front wall (racetrack), open above the axis for the lid ridge
    b = b.cut(shell_slot(s1 - 0.05, TONGUE_Y1 + 1))
    b = b.cut(box(PORT_X - SLOT_W / 2, PORT_X + SLOT_W / 2, s1 - 0.05, TONGUE_Y1 + 1, PORT_Z, LID_Z0 + 1))
    # relief in the front wall face over the pad / resistor strip
    b = b.cut(box(PORT_X - RELIEF_HW, PORT_X + RELIEF_HW, s1 - 0.05, s1 + RES_RELIEF,
                  POCKET_FLOOR, LID_Z0 + 1))
    # rear stop: two fingers off the tongue walls, open in the middle so wires drop in from above
    for xa, xb in ((PORT_X - hw - 0.01, PORT_X - REAR_GAP / 2), (PORT_X + REAR_GAP / 2, PORT_X + hw + 0.01)):
        b = b.union(box(xa, xb, s0 - REAR_BRIDGE_T, s0, PAD_STRIP_TOP + 0.6, LID_Z0))
    # screw slots (through)
    for sx, sy in screws:
        b = b.cut(slot(sx, sy, -1, BOSS_SPLIT_Z + 1, SCREW_HOLE, SCREW_SLOT))
    for ix, iy in INSERT_POS:
        b = b.cut(cyl(ix, iy, INS_SPLIT_Z - INS_DEPTH, LID_Z0 + 1, INS_HOLE_D / 2))
    # SD card opening in right wall
    b = b.cut(box(x0 - 1, x0 + WALL + 1, T_YC - 7, T_YC + 7, FLOOR, LID_Z0 + 1))
    # fingernail scoop under the SD card
    b = b.cut(cyl(x0, T_YC, FLOOR - 0.6, FLOOR + 0.1, 5.5))  # fingernail scoop
    # snap windows in front wall
    for sx in snap_xs:
        b = b.cut(box(sx - 3.2, sx + 3.2, y1 - WALL - 1, y1 + 1, 3.4, 4.6))
    return b


# ======================= LID =======================
def make_lid():
    x0, x1 = OUT_X0, OUT_X1
    y0, y1 = OUT_Y0, BODY_Y1
    l = box(x0, x1, y0, y1, LID_Z0, TOP_Z).edges("|Z").fillet(1.0)
    l = l.faces(">Z").edges(">Y").chamfer(0.8)
    l = l.union(box(TONGUE_X0, TONGUE_X1, y1 - 1, TONGUE_Y1, LID_Z0, TOP_Z))

    # bosses down to meet base bosses
    for sx, sy in screws:
        l = l.union(cyl(sx, sy, BOSS_SPLIT_Z, LID_Z0 + 0.1, LID_BOSS_R)
                    .intersect(box(x0 + WALL + 0.1, x1 - WALL - 0.1, y0 + WALL + 0.1, y1, 0, TOP_Z)))

    # --- 90 deg plug board: lid parts ---
    s0, s1 = bb_y - B90_YCLR / 2, bf_y + B90_YCLR / 2
    hw = B90_W / 2 + PLUG_FX
    # hold-down over the board slot
    l = l.union(box(PORT_X - hw + 0.05, PORT_X + hw - 0.05, s0, s1, B90_Z1 + PLUG_FZ, LID_Z0 + 0.1))
    # upper half of the front wall (bears on the board above the shell)
    ridge = box(PORT_X - SLOT_W / 2 + 0.05, PORT_X + SLOT_W / 2 - 0.05, s1, TONGUE_Y1,
                PORT_Z, LID_Z0 + 0.1)
    l = l.union(ridge.cut(shell_slot(s1 - 1, TONGUE_Y1 + 1)))
    # same full-height relief in the lid ridge, so only the outer rails touch the board face
    l = l.cut(box(PORT_X - RELIEF_HW, PORT_X + RELIEF_HW, s1 - 0.05, s1 + RES_RELIEF, 0, LID_Z0 + 0.1))

    # Teensy hold-down ribs (long edges, pad area only, clear of heatsink and SD socket)
    rz0 = T_Z0 + T_PCB + RIB_GAP
    for xa, xb in ((ux(MCU_FROM_USB_END - HS / 2 - 1.5), ux(4)),
                   (ux(SD_FROM_USB_END - 1.0), ux(MCU_FROM_USB_END + HS / 2 + 1.5))):
        for ya, yb in ((T_Y0 + 0.2, T_Y0 + 1.0), (T_Y1 - 1.0, T_Y1 - 0.2)):
            l = l.union(box(xa, xb, ya, yb, rz0, LID_Z0 + 0.1))

    # snap tabs
    ty = y1 - WALL - 0.15
    for sx in snap_xs:
        l = l.union(box(sx - 3.0, sx + 3.0, ty - 1.0, ty, 3.2, LID_Z0 + 0.1))
        l = l.union(box(sx - 3.0, sx + 3.0, ty - 0.1, ty + 0.6, 3.6, 4.4))

    # ---- cuts ----
    # heatsink window
    l = l.cut(box(MCU_X - HS / 2 - HS_WIN_CLR, MCU_X + HS / 2 + HS_WIN_CLR,
                  HS_Y - HS / 2 - HS_WIN_CLR, HS_Y + HS / 2 + HS_WIN_CLR, 0, TOP_Z + 1))
    # finger scoop in the lid edge over the SD card (arc: 5 mm deep, ~13 mm wide at the edge)
    half = SD_SCOOP_W / 2
    sc_c = (half ** 2 - SD_SCOOP_DEPTH ** 2) / (2 * SD_SCOOP_DEPTH)   # center offset outside the edge
    sc_r = SD_SCOOP_DEPTH + sc_c
    sc_x = x0 - sc_c
    l = l.cut(cyl(sc_x, T_YC, LID_Z0 - 0.1, TOP_Z + 1, sc_r))
    ch = SD_SCOOP_CHAMFER
    cone = cq.Solid.makeCone(sc_r, sc_r + ch + 0.2, ch + 0.2, cq.Vector(sc_x, T_YC, TOP_Z - ch))
    l = l.cut(cq.Workplane("XY").add(cone))
    # pinhole for the program button
    l = l.cut(cyl(PROG_X, T_YC, 0, TOP_Z + 1, 1.0))
    # insert screws: lid boss down to the insert boss, through hole + flat head recess
    for ix, iy in INSERT_POS:
        l = l.union(cyl(ix, iy, INS_SPLIT_Z, LID_Z0 + 0.1, INS_BOSS_R))
        l = l.cut(cyl(ix, iy, 0, TOP_Z - INS_HEAD_H - SAC_LAYER, LID_HOLE_D / 2))
        l = l.cut(cyl(ix, iy, TOP_Z - INS_HEAD_H, TOP_Z + 1, INS_HEAD_D / 2))
    # screw slots + counterbore slots
    for sx, sy in screws:
        l = l.cut(slot(sx, sy, 0, TOP_Z - HEAD_RECESS - SAC_LAYER, SCREW_HOLE, SCREW_SLOT))
        l = l.cut(slot(sx, sy, TOP_Z - HEAD_RECESS, TOP_Z + 1, HEAD_D, SCREW_SLOT))
    return l


# ======================= MOCKS (render / clearance only) =======================
def make_device():
    d = box(0, DEV_W, 0, PORT_Y, -12, 0)
    d = d.union(box(0, DEV_W, PORT_Y, 110, -12, STEP_H))
    d = d.cut(box(PORT_X - 4.4, PORT_X + 4.4, PORT_Y - 0.1, PORT_Y + 8,
                  PORT_Z - 1.6, PORT_Z + 1.6))
    return d


def make_buttons():
    by0 = PORT_Y - BTN_OVERHANG
    g0, g1 = PORT_X - GAP_W / 2, PORT_X + GAP_W / 2
    bt = box(0.6, 17.5, by0, PORT_Y, 1.0, 7.0)
    bt = bt.union(box(18.0, g0, by0, PORT_Y, 1.0, 7.0))
    bt = bt.union(box(g1, DEV_W - 18.0, by0, PORT_Y, 1.0, 7.0))
    bt = bt.union(box(DEV_W - 17.5, DEV_W - 0.6, by0, PORT_Y, 1.0, 7.0))
    return bt


def make_teensy():
    t = box(T_X0, T_X1, T_Y0, T_Y1, T_Z0, T_Z0 + T_PCB)
    top = T_Z0 + T_PCB
    t = t.union(box(ux(5.0), T_X1 + USB_OVERHANG, T_YC - 3.8, T_YC + 3.8, top, top + 2.9))     # micro-B
    t = t.union(box(T_X0, ux(SD_FROM_USB_END), T_YC - 5.6, T_YC + 5.6, top, top + 1.9))        # SD socket
    t = t.union(box(SD_TIP_X, T_X0 + 12, T_YC - 5.5, T_YC + 5.5, top + 0.5, top + 1.3))         # card
    t = t.union(box(MCU_X - 5, MCU_X + 5, HS_Y - 5, HS_Y + 5, top, top + MCU_H))
    t = t.union(box(PROG_X - 1.7, PROG_X + 1.7, T_YC - 1.7, T_YC + 1.7, top, top + 1.5))       # button
    t = t.union(box(T_X0 + 3, T_X1 - 3, T_Y0 + LEDGE_W + 0.3, T_Y1 - LEDGE_W - 0.3, T_Z0 - COMP_H, T_Z0))  # bottom SMD envelope
    return t


def make_heatsink():
    z0 = T_Z0 + T_PCB + MCU_H + PAD_H
    return box(MCU_X - HS / 2, MCU_X + HS / 2, HS_Y - HS / 2, HS_Y + HS / 2, z0, z0 + HS_H)


def make_plug():
    p = (cq.Workplane("XZ", origin=(0, (shell_y0 + shell_y1) / 2, 0)).center(PORT_X, PORT_Z)
         .slot2D(SHELL_W, SHELL_H).extrude((shell_y1 - shell_y0) / 2, both=True))
    p = p.union(cq.Workplane("XZ", origin=(0, (bf_y + shell_y0) / 2, 0)).center(PORT_X, PORT_Z)
                .slot2D(SHELL_W - 0.3, SHELL_H - 0.2).extrude(B90_COLLAR / 2, both=True))   # collar
    p = p.union(box(PORT_X - B90_W / 2, PORT_X + B90_W / 2, bb_y, bf_y, B90_Z0, B90_Z1))      # board
    p = p.union(box(PORT_X - 3.0, PORT_X + 3.0, bb_y - 0.8, bb_y, B90_Z0 + 0.4, PAD_STRIP_TOP - 0.1))  # solder blobs
    return p


if __name__ == "__main__":
    import json
    base, lid = make_base(), make_lid()
    cq.exporters.export(base, "m8_base.stl", tolerance=0.02, angularTolerance=0.1)
    # lid printed upside down: flip so the top face sits on the bed
    lid_print = lid.rotate((0, 0, 0), (1, 0, 0), 180).translate((0, 0, TOP_Z))
    cq.exporters.export(lid_print, "m8_lid.stl", tolerance=0.02, angularTolerance=0.1)
    cq.exporters.export(base.union(lid), "m8_assembly.step")
    print(json.dumps({
        "teensy_x": [round(T_X0, 2), round(T_X1, 2)], "teensy_y": [round(T_Y0, 2), round(T_Y1, 2)],
        "mcu_x": round(MCU_X, 2), "tongue_y1": round(TONGUE_Y1, 2),
        "board_y": [round(bb_y, 2), round(bf_y, 2)], "board_z": [round(B90_Z0, 2), round(B90_Z1, 2)], "body_y1": round(BODY_Y1, 2),
    }, indent=1))
