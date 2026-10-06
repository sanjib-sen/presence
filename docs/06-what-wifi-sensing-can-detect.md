# WiFi sensing with ESP32-S3 boards: what it can detect, and how to set it up

A design-level summary, independent of the test results in `05-this-device-state-and-findings.md`. Written 2026-10-06.

Where a statement comes from the RuView project, it is marked "(RuView)"; the citations are in
`30-presence-detection-ruview.md`. Where it is a number measured on this setup, it is marked "(measured here)".
Everything else is general reasoning about how this kind of sensor works and has not been tested here.

## 1. Is it a motion sensor or a presence sensor?

By design it is a motion sensor. It can act as a presence sensor only indirectly, and that part is much less reliable.

### Why

The board measures how the WiFi signal from the router arrives, many times a second. A body in the room reflects and
blocks some of that signal, so when the body moves, the measurement changes. The sensor sees change. A person who is
perfectly still changes nothing from one moment to the next, so there is nothing direct to see.

Presence of a still person therefore has to be inferred, in one of two ways:

- **Breathing.** The chest moves a few millimetres every 3–5 seconds, which makes a tiny periodic ripple in the
  signal. If the ripple is found, someone is there.
- **Comparison with an empty-room baseline.** A body changes the signal's overall shape even when still. The catch is
  that moved furniture, an opened door, or temperature drift change it too, so the baseline goes stale.

This is the same limitation an ordinary PIR motion sensor has (the kind that turns lights off on someone sitting
quietly), though WiFi sensing can in principle get further because it can pick up breathing.

## 2. What it can detect, by how dependable it is

| Capability | By design | How dependable |
|---|---|---|
| Movement in the room (walking, standing up, gesturing) | Yes, this is its core function | Good; works with one board |
| Room occupied vs empty, when people move now and then | Yes, as motion plus a hold timer | Good in practice |
| Entry and exit events | Yes, as bursts of motion | Good |
| How much activity there is | Yes, as a rough level | Fair |
| A still person (sitting, sleeping) | Indirectly, through breathing or a baseline | Weak; needs good placement and calibration |
| Breathing rate | Yes, in principle | Only for one still person near the signal path |
| Heart rate | Claimed | Very weak; the firmware itself marks it experimental and not a medical measurement |
| Falls | Claimed, as a sudden large change | Unproven; prone to false alarms |
| Number of people | Claimed | Poor with one board; the project calls its count a heuristic |
| Where someone is in the room | Only roughly, and only with several boards | Needs 3 or more boards |
| Body pose | Claimed by RuView | Does not work live on this hardware by the project's own figures |
| Sensing through a wall | Possible, since WiFi passes through walls | Weaker; also means it picks up movement in the next room |
| Who the person is | No | Not possible with this setup |

Most of the "claimed" rows come from RuView's documentation, which also says no accuracy figures have been measured
for presence, and that the larger claims (pose, counting, through-wall) are unproven or were withdrawn.

## 3. What affects it by design

- **Geometry.** It is most sensitive to movement near the straight line between router and board.
- **Other moving things.** Pets, fans, curtains, and people in adjacent rooms all register as movement.
- **Other WiFi traffic and interference.** These add noise to the measurement.
- **Environment changes.** Anything that alters the room alters the baseline.

## 4. What that means for this project

If the requirement is "detect that someone is moving in the room", this technology does that by design. If it is "know
that a room is occupied even when the person is still", that is the hard, open part. It is an active research problem,
not a feature that is switched on.

## 5. How many ESP32 boards for one room

| Boards | What it gives | Source |
|---|---|---|
| 1 | Motion and presence along one line (router to board). Blind to movement well away from that line. | RuView: "A single node is mainly useful for presence and motion along one RF link." |
| 2 | Two lines at different angles and heights. Fewer blind areas; lets you cross-check one board against the other. | RuView's tutorial uses 2, placed 3–5 m apart at different heights. |
| 3 | Lines crossing the room from three directions. The practical minimum for whole-room coverage and for a rough idea of where movement is. | RuView: "Three or more spatially separated links improve geometry and track separation." |
| 4–6 | Coverage of a large or irregular room, and agreement between several boards before declaring presence. | RuView: "3-6 nodes per room". |

**Recommendation for one ordinary room: 3 boards.** One board works but has blind areas. Two is a clear improvement
and is what is on the desk now. Three covers the room from different directions and allows a "2 of 3 agree" rule, which
is the simplest way to reject a false trigger from a single board. Beyond three, each extra board adds less.

Two cautions on going higher:
- **More boards load the WiFi.** Each board keeps its radio awake and pings the router 50 times a second. RuView's issue
  tracker reports home WiFi degrading with many boards on one channel and recommends a dedicated access point for a
  fleet.
- **None of these counts comes with a measured accuracy.** They are the project's design guidance.

Boards must be ESP32-S3 with 8 MB flash. The two here are Seeed XIAO ESP32-S3, which need their external antenna
attached.

### Locating a person, not just detecting one

Telling which part of the room a person is in needs more than coverage. If every board measures only its link to one
router, all the lines start at the router like the spokes of a wheel: that shows which spoke a person is near, but not
how far along it. To locate someone, the lines have to cross, which means either boards that also measure each other
or a second access point on the opposite side of the room. With 4 to 6 boards and crossing lines, a realistic target
is telling apart roughly 4 to 9 zones for one person. This is proposed work and has not been tested here; see
direction D in `Research/2026-10-06-update.md`.

## 6. Setting up the room for the best result

### Hardware
1. **Attach the antenna to every board** and keep the flat antenna strip clear of metal, the laptop and the board's
   own pins. Without the antenna the boards here received 40–50 dB weaker and detected nothing (measured here).
2. **Fix each board in place.** Moving a board changes the signal more than a person does. Tape or mount it.
3. **Power each board from a USB charger or power bank.** Data travels over WiFi, so only the first flashing needs
   the Mac.
4. **Leave boards in the open.** RuView warns against stacking or enclosing compact boards because they run warm.

### Placement
5. **Put the router on one side of the room and the boards on the other sides,** so the straight lines from router to
   each board cross the area where people sit and walk.
6. **Spread the boards out:** 3–5 m apart, at different heights, for example one at about 1.5 m on a shelf and one at
   about 0.8 m on a desk (RuView).
7. **Keep each board 2–5 m from the router.** Right beside the router the path is too short for a person to enter it.
   For still-person or breathing work, RuView says the person should be within about 3–5 m of the access point.
8. **Check the signal strength at each board.** Around -40 to -60 dBm is a reasonable target. The motion result here
   was obtained at about -41 and -45 dBm (measured here). Below about -70 dBm the frame rate dropped (measured here).
9. **For a still person, put a line through where they will be,** such as across the bed or the desk chair. Breathing
   is only visible close to a line.

### WiFi network
10. **Use 2.4 GHz.** The boards do not join 5 GHz networks.
11. **Fix the router's 2.4 GHz channel** (1, 6 or 11) instead of leaving it on automatic. The boards follow the
    router's channel, and a channel change resets what "normal" looks like.
12. **Best: a dedicated access point for sensing,** separate from the one carrying household traffic. Other devices
    on the same channel add frames that are not from the router; here they were a quarter to nearly half of all frames
    and had to be filtered out (measured here).
13. **Keep the Mac (or whatever collects the data) on the same network,** with inbound UDP port 5006 allowed.

### The room
14. **Remove or switch off other moving things** during tests: fans, swinging curtains, pets, robot vacuums.
15. **Close the door.** WiFi passes through walls, so movement in the next room or corridor can register.
16. **Keep furniture where it is** between calibration and use. If something large moves, calibrate again.

### Calibration and checking
17. **Restart the boards with the room empty and keep it empty for at least a minute.** The firmware learns its
    baseline in the first 60 seconds after power-up (RuView).
18. **Record an empty-room reference** for the raw-signal measure as well: a few minutes with nobody inside. On this
    setup the still level was about 0.045 and movement was 0.15–0.35 (measured here, one run).
19. **Give each board its own node ID** so the readings can be told apart.
20. **Test against a known script,** with clock times: empty, walking, sitting still, empty again. Repeat it. One run
    proves little.

## 7. A workable layout for one room with three boards

```
        wall
  ┌───────────────────────────────────────────┐
  │ [board 2]                       [board 3] │   boards 2 and 3 in the far corners,
  │  shelf, ~1.5 m                 desk, ~0.8 m│   at different heights
  │                                           │
  │              (chair / bed)                │   the place a still person will be
  │                                           │
  │                                           │
  │ [board 1]                                 │   board 1 on a side wall
  │  ~1.2 m                                   │
  │                  [router]                 │   router on the near wall
  └───────────────────────────────────────────┘
        door
```

The three lines from the router fan out across the room, and at least one passes close to the chair or bed.
This layout follows the guidance above; it has not been tested here.

## 8. What to expect

- **Movement:** detectable with one or two boards once antennas and placement are right.
- **Occupied vs empty for normal activity:** achievable as "movement seen in the last N minutes".
- **A motionless person:** not solved. It needs the breathing-rate analysis or a maintained empty-room baseline, and
  it will be sensitive to placement.
- **Accuracy figures:** none exist for this hardware. They have to be measured with timed, repeated tests.
