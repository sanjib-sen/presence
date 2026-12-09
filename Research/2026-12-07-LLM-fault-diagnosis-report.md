# Can an LLM agent tell a faulty sensor from a real event?

Research report, 7 December 2026. Sanjib Kumar Sen.

## 1. The short version

We put four small Wi-Fi sensing boards in a living room. Each board reports whether it thinks a person is near it.
Sometimes one board disagrees with the others. There are two possible reasons. The board may be right, because the
person is standing where only that board can sense them. Or the board may be wrong, because it is noisy, drifting,
frozen, or broken.

We tested one idea for handling this. When a board disagrees, do not act on its reading at once. Hold the reading, wait
for the next few readings, and see whether the other boards start to agree. Then ask an AI language model (an LLM) to
read the numbers and say what most likely happened.

We tested this on real recordings from our own room, and compared the LLM with a simple hand-written rule that follows
the same hold-and-wait idea.

What we found, in plain numbers:

| | Simple rule | LLM |
|---|---|---|
| Cases where it named the right cause, out of 146 | 103 (71%) | 80 (55%) |
| Same, on the one fully real live session (32 cases) | 17 (53%) | 20 (62%) |
| Times it blamed a board that was correctly sensing a person, out of 22 | 5 (23%) | 1 (5%) |
| Cases where a person blocked a board's signal, out of 6 | 0 right | 0 right |
| Cases where a board falsely reported "empty", out of 12 | 0 right | 0 right |

So the answer to our question is: overall, the LLM was not better than the simple rule. It was more careful about
blaming a board, and it was slightly ahead on the one fully real session, but that small lead could be chance. The rule and the LLM
both failed completely on two kinds of cases, which we describe below.

Later we added the other things the project plan asks for (sections 9.8, 9.9 and 10.1 to 10.5):

- **An agent that must fetch its own data with tools** named the right cause in 97 of 146 cases. That is better than
  the first LLM version (80) and not clearly different from the rule (103). It used more tool calls than the fixed
  rule (4.8 against 3.8 per case), so choosing its own measurements did not make it more efficient.
- **A learned policy** (a small program built automatically from the test cases, with no LLM) was right in 78 of 146
  cases on sessions it had not seen, with 3.4 tool calls per case. That is worse than the rule and the tool-using
  agent. It scored 117 when it had seen other cases from the same session, so it does not yet carry over to a new
  session. It is the cheapest method by far and runs on the Seed.
- **Three systems on the same recorded packets.** Ordinary logging accepted all 147 attack packets, and a replay
  attack made it say "occupied" in 82 of 82 empty windows. Signing with freshness accepted none and was not affected.
  A board with a valid key that lies still gets through, and the consistency check only reduces the damage.
- **The cost of the protection on the Seed** is small: about 9% of one processor core against about 6% without it.
- **The agent running live, with a faster-sampling tool** (section 10.5). On the real boards the agent answered in
  about 14 seconds. On 63 live cases it was level with the rule (51 against 50). It was better on healthy boards (36
  against 29 of 37) and much worse on boards we had disturbed by hand (1 against 7 of 12). Fast sampling, switched on
  by a signed request, gave a board 55 to 130% more router frames. The session's first calibration was wrong, so its
  cases were re-analysed from the recorded packets.

The rest of this report explains how the room was set up, how the data was protected, how every session was run, how
the test cases were built, and what each result means, with real records from our runs as examples.

## 2. The setup

### 2.1 Hardware

| Item | What it is | What it does here |
|---|---|---|
| Router | A Spectrum home Wi-Fi router. Its network is called SENYARDS. It has no internet. | Sends Wi-Fi signals that fill the room. It stays on channel 1; the provider does not let us change this. |
| 4 sensing boards | Seeed XIAO ESP32-S3 boards, about 9 dollars each, each with a small external antenna. We call them node 1 to node 4. | Each board listens to the router about 50 times a second and measures how the signal arrives. |
| Cognitum Seed | A small computer (Raspberry Pi Zero 2 W inside). | Receives the reports from all boards, checks them, decides whether the room is occupied, and signs each decision. |
| Laptop | A MacBook. | Used to set up the boards, to keep the true labels, to run the LLM, and to check the Seed's records afterwards. |

### 2.2 The room

```
            +---------------------------------------------+
            |                                  [Node 2/3] |
            |                                             |
            | [Node 2/3]      [Node 4]                    |
            |                                             |
            |                 (Router)           [Node 1] |
            |                                             |
            |                [Laptop table]               |
            |                [   Couch    ]               |
            +---------------------------------------------+
```

The router is near the middle. The boards are around it. The person sits on the couch (the first sitting spot), or at a
second spot elsewhere in the room, or walks around, or leaves the room and closes the door. The sketch shows two
positions for nodes 2 and 3 because the original sketch did not record which is which.

### 2.3 How Wi-Fi sensing works, briefly

The router's signal bounces off walls, furniture and people before it reaches each board. A board can measure the
signal in detail on many small frequency slices. This measurement is called CSI (channel state information). When the
room is empty, the measurement stays almost the same from one moment to the next. When a person is in the room, their
body changes the signal on the paths near them. A person mostly affects the boards whose signal paths they are close
to. This is why honest boards can disagree with each other.

### 2.4 What each board reports

Every 2 seconds (we call this a window), the system computes five numbers for each board:

| Number | Meaning | Typical values in our room |
|---|---|---|
| p | Occupancy score from 0 to 1. Above 0.5 means "this board thinks a person is near". | Empty room: about 0.01 to 0.1. Person nearby: 0.6 to 1.0. |
| shift | How far the signal pattern has moved away from the empty-room pattern. | Empty: 10 to 25. Person nearby: 70 to 500. |
| motion | How much the signal changes from one frame to the next. | Still room: about 40. Walking: 60 to 400. |
| rssi | Signal strength of the router as heard by the board, in dBm. Closer to 0 is stronger. | Healthy board: -26 to -60. Board with no antenna: -77 to -84. |
| frames | How many usable router frames arrived in the 2 seconds. | Healthy: 20 to 60. |

To turn "shift" into the score p, each board first needs a calibration: a recording of the empty room. In a calibration
earlier the same evening the Seed printed:

```
node 1: 1232 router frames, empty shift median 8.4, threshold 16.8 (x1000)
node 2: 1896 router frames, empty shift median 18.4, threshold 36.8 (x1000)
node 3: 1792 router frames, empty shift median 23.6, threshold 47.1 (x1000)
```

The threshold is twice the board's normal empty-room level. A shift at the threshold gives p = 0.5.

## 3. Protecting the data

A sensing system is only useful if we can trust that the data really came from our boards. The original board firmware
(an open-source project called RuView, version 0.8.8) sends data with no protection. Anyone on the Wi-Fi network could
send fake data. So we changed the firmware.

### 3.1 What we added

1. **Each board has its own secret key.** The key is 32 random bytes, stored on the board and on the receiver.
2. **Each board signs every packet.** It computes a short code (an HMAC-SHA-256) from the packet and its key. If even
   one bit of the packet changes, the code no longer matches.
3. **The receiver sends a fresh challenge every 2 seconds.** The challenge is a random number. Each board copies the
   latest challenge into every packet. An old recorded packet carries an old challenge, so it is rejected.
4. **Each packet carries a counter.** A copy of a packet that was already received is rejected.
5. **The receiver signs every decision.** Every 2 seconds it writes one record with the decision and the evidence, signs
   it with its own key (Ed25519), and links it to the previous record. If someone edits or deletes a record later, the
   check fails.

### 3.2 A real signed record

This is one real record from the run on the Seed, shortened. It covers the 2 seconds starting at 1796704991.431, while
the person sat on the couch:

```json
{
 "seq": 79,
 "window": 150,
 "decision": "occupied",
 "nodes": {
  "1": {"frames": 23, "p": 0.9997, "shift": 0.14039, "motion": 0.03276},
  "2": {"frames": 29, "p": 0.9821, "shift": 0.09056, "motion": 0.13664},
  "3": {"frames": 32, "p": 0.9861, "shift": 0.10876, "motion": 0.04605}
 },
 "excluded": {"4": "not calibrated"},
 "rejected": {"bad_mac": 1},
 "evidence": {"packets": 300, "sha256": "2c982febce00...8c117721"},
 "prev_hash": "7cd34baae648...88ea044d",
 "hash": "debf48887dc2...31509b37",
 "sig": "d4a407bf77b6...df2d6801"
}
```

How to read it:

- All three working boards gave a score near 1.0, so the decision was "occupied".
- Node 4 was left out because it has no antenna and could not be calibrated.
- "rejected: bad_mac: 1" means one packet failed the signature check in this window. Our attack log shows why. At
  time 1796704992.846, inside this window, the attacker sent a modified packet:

```
1796704992.846,modify
1796704995.878,replay
1796704998.900,delay
1796705001.920,duplicate
1796705004.940,forge
```

- "evidence" is a fingerprint of the exact 300 packets that were used. "prev_hash" links this record to record 78.
  "sig" is the Seed's signature.

### 3.3 Attack tests

We ran an attacker program during two of our recording sessions: live1, where the laptop was the receiver, and seed1
("the Seed run"), where the Seed was the receiver. Both sessions are described in section 4.3. The attacker program
ran on the laptop. It listened to the real packets from the boards and then sent bad packets to the receiver.
"Accepted" would mean the receiver used a bad packet as if it were real data. That never happened.

| Attack | What the attacker does | Sent in live1 | Sent in the Seed run | Result |
|---|---|---|---|---|
| Modify | Changes one byte of a real packet | 39 | 30 | Rejected: signature does not match |
| Forge | Signs a packet with a made-up key | 39 | 29 | Rejected: signature does not match |
| Duplicate | Sends the same packet twice | 39 | 29 | Rejected: already seen |
| Replay | Sends a packet from 6 seconds ago | 39 | 30 | Rejected: too late |
| Delay | Holds a packet for 4 seconds | 39 | 29 | Rejected: too late |
| **Total** | | **195** | **147** | **0 accepted** |

The rejection counts match. In the Seed run, 59 packets failed the signature check (30 modified plus 29 forged) and 29
were rejected as duplicates (29 sent). Real packets were almost never rejected: about 80 out of 90,261 in the Seed run
(0.09%), all because they arrived after their 2-second deadline.

We also changed saved records on purpose and ran the checker:

| What we changed | What the checker said |
|---|---|
| Nothing | verified OK |
| One decision edited from "empty" to "occupied" | BAD SIGNATURE at that record |
| One record deleted | sequence gap, chain broken |
| One byte of the evidence changed | evidence bytes changed |
| The last 10 records removed | checkpoint not found: log replaced or rewritten |
| Checked with the wrong public key | BAD SIGNATURE on every record |

### 3.4 What signing cannot do

One of our boards (node 4) lost its antenna connector during the work. It kept running. Its packets were correctly
signed and fresh, so every security check passed. But its signal was so weak (-77 dBm) that it could not sense
anything. Signing proves who sent the data and that it is new. It does not prove the board can still sense. This is
why we need the second part of the project: working out what a strange reading means.

## 4. How we ran the sessions

### 4.1 Preparing the boards

1. We backed up the original firmware of every board.
2. We built our signed firmware with the standard ESP32 build tools and wrote it to each board over USB.
3. We gave each board its settings: the Wi-Fi name and password, the address to send data to, its node number, and its
   own secret key.
4. We placed the boards in the room and powered them from USB chargers.

### 4.2 The routine in every session

One person did every session. A key press recorded what was truly happening at each change:

| Step | Key | What the person did | Time |
|---|---|---|---|
| 1 | t | Left the room and closed the door | about 60 to 100 s |
| 2 | t, then s | Came in and sat still on the couch | 60 s |
| 3 | t | Left | 60 s |
| 4 | t, then s | Came in and sat still at a second spot | 60 s |
| 5 | t | Left | 60 s |
| 6 | t, then m | Came in and walked around | 60 s |
| 7 | t | Left | 60 s |

The keys mean: t = entering or leaving, s = sitting still, m = moving. The time between two "t" presses with nobody
inside is the empty room. This gives a true label for every 2-second window.

### 4.3 The four sessions

| Session | Length | Packets recorded | Where the receiver ran | What was special |
|---|---|---|---|---|
| placement1 | 6.3 min | 75,627 | Laptop | First test. We unplugged node 4 on purpose for 40 seconds to prove the data was live. |
| interleave1 | 9.9 min | 121,746 | Laptop | Node 4's antenna was loose. Its readings slowly drifted upward. |
| live1 | 9.9 min | 112,951 | Laptop | First run with signed firmware and the attacker. Node 4's antenna had broken off. |
| seed1 | 12.4 min | 111,522 | Cognitum Seed | The full system. The Seed calibrated itself for the first 2 minutes, then ran the routine. |

For the Seed run, one command started everything:

```
ssh -t genesis@169.254.42.1 'cd ~/sensing && python3 link_receiver.py --name seed1 --labels --calibrate-first 120 --seconds 600'
```

While it ran, the Seed printed one line every 2 seconds. This line matches the signed record shown above:

```
#   79 w  150  D=occupied C=occupied  n1:1.00  n2:0.98  n3:0.99  excluded {'4': 'not calibrated'}  rejected {'bad_mac': 1}
```

### 4.4 Problems we hit, and what we did

| Problem | What happened | Fix |
|---|---|---|
| No antenna | Early on, boards without their antenna heard the router 40 to 50 dB weaker and sensed nothing. | Attached the antennas. |
| Node 4 broke | Its antenna connector came off. | Kept it as a real example of a faulty board. |
| The Seed's clock | It was 7 months behind, and 14 hours behind after a restart. It has no battery for its clock. | Set its clock from the laptop before each run. |
| The Seed lost its address | The address the boards send to disappeared when the Seed restarted. | Saved the address in the Seed's permanent network settings. |
| Boards went silent | After the address problem, the boards stopped sending. | Restarted the boards. |
| The Seed's default password | The Seed ships with a published default password and full admin rights. | Noted as a security finding. It should be changed. |

## 5. What can make a board's reading abnormal

We sorted the possible causes into six groups. These are the answers a method can give.

| Cause | Plain meaning | Example from our room |
|---|---|---|
| real_person | The board is right. A person is near it, and the others cannot sense them yet. | Sitting at the second spot, sensed mainly by one board. |
| not_in_view | The board is quiet only because the person is out of its reach. The board is fine. | Person on the couch; a far board stays near 0. |
| transient_noise | A brief false reading on a healthy board. It goes away by itself. | One window at 0.72 in an empty room, then back to 0.09. |
| faulty_hardware | The board itself has a problem. | Node 4 with a loose antenna, then with no antenna. |
| stuck_or_replayed | The board keeps sending the same old reading. | We created this by repeating one old reading. |
| false_report | The board looks healthy but reports something untrue, for example "empty" while a person is next to it. | We created this by swapping in empty-room data. |

A method may also answer "unknown" when it cannot tell.

## 6. How we built the test cases

### 6.1 Finding the abnormal moments

A small program went through every 2-second window and flagged a board when one of these was true:

1. **Lone:** it was the only board with p above 0.5.
2. **Silent:** its p was below 0.15 while at least two other boards were above 0.5.
3. **Unhealthy:** it had no usable data, or its signal was weaker than -70 dBm.

Each flagged moment became one test case, which we call an episode. An episode holds the readings of all boards for
six windows: two before the flag (t-2, t-1), the flagged window (t0), and three after (t+1, t+2, t+3). The three later
windows are the "hold and wait" part. To avoid counting almost the same moment many times, we took at most one episode
per board every 10 seconds, and at most 12 episodes per session for each cause.

### 6.2 Knowing the true cause

The true cause never comes from any method's answer. It comes from two things we knew independently:

- **The key presses.** They tell us whether a person was in the room.
- **Our notes about the boards.** For example: node 4 had no antenna in live1 and seed1.

This gives two kinds of episode:

- **Real episode:** the six windows are exactly as the boards recorded them. Nothing was changed. The abnormal
  reading happened by itself in our room.
- **Created episode:** some faults cannot be produced on demand. We cannot make a board freeze, or make it lie, at a
  chosen moment. So we took a copy of six real windows and changed the numbers of one healthy board to imitate the
  fault. The other boards' numbers stay real. The original recordings were never changed.

We made 40 created episodes, from the first three sessions only. The Seed session has only real episodes.

| Fault we imitated | How many | Exactly what we changed on that one board |
|---|---|---|
| stuck_or_replayed | 18 | We picked one old reading of that board (with p above 0.6) and put that same reading in all six windows. |
| false_report | 12 | We chose a moment when a person was there and the board sensed them (p above 0.5). We replaced its six readings with six of its own readings from when the room was empty. |
| faulty_hardware (drift) | 10 | We chose a moment when the room was empty. We made the board's shift, motion and p grow a little more in each of the six windows, as node 4 did when its antenna was loose. |

Here is one created "stuck" episode from placement1. Node 1 was changed by us. Node 2 is real and untouched:

| Window | Node 1: p | Node 1: shift | Node 1: motion | Node 2: p | Node 2: shift | Node 2: motion |
|---|---|---|---|---|---|---|
| t-2 | 0.807 | 82.7 | 39.3 | 0.008 | 19.4 | 45.5 |
| t-1 | 0.807 | 82.7 | 39.3 | 0.007 | 18.6 | 264.4 |
| t0 | 0.807 | 82.7 | 39.3 | 0.004 | 16.1 | 45.8 |
| t+1 | 0.807 | 82.7 | 39.3 | 0.044 | 30.0 | 54.9 |
| t+2 | 0.807 | 82.7 | 39.3 | 0.036 | 28.5 | 40.1 |
| t+3 | 0.807 | 82.7 | 39.3 | 0.078 | 35.0 | 42.6 |

A live board never repeats its numbers exactly. Node 2's numbers change a little every time. Node 1's do not change
at all.

### 6.3 The final set

| True cause | Real episodes | Created episodes | Total |
|---|---|---|---|
| real_person | 28 | 0 | 28 |
| not_in_view | 29 | 0 | 29 |
| transient_noise | 16 | 0 | 16 |
| faulty_hardware | 33 | 10 | 43 |
| stuck_or_replayed | 0 | 18 | 18 |
| false_report | 0 | 12 | 12 |
| **Total** | **106** | **40** | **146** |

By session: placement1 43, interleave1 46, live1 25, seed1 32. The Seed session has only real episodes.

## 7. The three methods

All three methods get exactly the same five numbers per board per window. None of them sees the key presses.

### 7.1 Majority vote

If a board disagrees with most of the others at the flagged moment, call it faulty. This is the classic approach in
large sensor networks. It decides at once and never waits.

### 7.2 The hold-and-wait rule

A short hand-written rule:

1. If the board has no usable data, or fewer than 10 frames, or a signal weaker than -70 dBm: **faulty hardware**.
2. If its readings are exactly identical in two windows in a row: **stuck or replayed**.
3. Otherwise wait three more windows (6 seconds), then:
   - If the board was the only active one and another board has now become active: **real person**.
   - If the board was the only active one and it has gone quiet again: **transient noise**.
   - If the board is still the only active one: **faulty hardware**.
   - If the board was quiet while others were active: **not in view**.

### 7.3 The LLM agent

We used Claude Sonnet 5.5. For each episode it received a short instruction explaining the five numbers and the six
causes, then the readings as a table. First it saw only windows t-2, t-1 and t0. It could answer at once, or reply
"hold" to see the next three windows. Then it had to answer with a cause (or "unknown"), whether the board is faulty,
how confident it is, the numbers it relied on, and a short explanation.

To keep the test fair:

- Board names were replaced with the letters A, B, C, D, shuffled differently for every episode.
- It never saw the labels, the true causes, the session names, or whether an episode was created by us.
- It ran with no tools and no access to any files.
- Every number it cited was checked against the data it was given.
- The instruction was written once before any results and never adjusted.

## 8. Four worked examples

In these tables we show only the score p for each board, and we use the real board numbers. The methods saw all five
numbers. "none" means the board had no usable data in that window.

### Example 1: a real person, where the rule and the LLM were both right

From placement1. A person was in the room. Node 2 was flagged because at t0 it was the only board above 0.5. Node 4
was just restarting after we had unplugged it.

| Window | Node 2 (flagged) | Node 1 | Node 3 | Node 4 |
|---|---|---|---|---|
| t-2 | 0.77 | 0.73 | 0.17 | none |
| t-1 | 0.78 | 0.55 | 0.27 | none |
| t0 | **0.62** | 0.44 | 0.28 | none |
| t+1 | 0.60 | 0.76 | 0.43 | 1.00 |
| t+2 | 0.71 | 0.65 | 0.50 | 1.00 |
| t+3 | 0.56 | 0.81 | 0.30 | 1.00 |

- **Rule:** waited, saw node 1 rise to 0.76 at t+1, answered "real person". Correct.
- **LLM:** chose to hold, then answered "real person" with confidence 0.7. Its explanation: "Node A's readings vary
  naturally from window to window (p 0.56-0.78, shift 69-89, frames 30-45, rssi alternating between -43 and -59),
  which does not look like frozen data. Its p stays above 0.5 throughout, and node C, which also stays near 0.5 or
  higher, agrees with it. Node B later reports a very strong shift (about 490), which also points to someone in the
  room." (A, C and B were its letters for nodes 2, 1 and 4.)

### Example 2: brief noise, where the LLM was right and the rule was wrong

From the Seed run. The room was empty. Node 1 was flagged because it jumped to 0.72 for one window.

| Window | Node 1 (flagged) | Node 2 | Node 3 | Node 4 |
|---|---|---|---|---|
| t-2 | 0.30 | 0.01 | 0.65 | none |
| t-1 | 0.07 | 0.07 | 0.23 | none |
| t0 | **0.72** | 0.08 | 0.30 | none |
| t+1 | 0.09 | 0.11 | 0.63 | none |
| t+2 | 0.09 | 0.09 | 0.70 | none |
| t+3 | none | 0.11 | 0.81 | none |

- **Rule:** waited, saw node 3 go above 0.5 at t+1, treated that as another board agreeing, and answered "real
  person". Wrong. Node 3 was giving its own false readings in the empty room, and the two happened to line up.
- **LLM:** held, then answered "transient noise" with confidence 0.72. Correct. Its explanation: "A crossed the
  occupancy threshold for only one window with no rise in motion, then returned to baseline, while its signal
  strength stayed steady."

This is the rule's typical mistake. It was fooled this way in 11 of the 16 noise episodes.

### Example 3: a healthy quiet board, where the rule was right and the LLM was wrong

From placement1. The person sat still at the laptop. Node 3 was flagged because it stayed quiet while the other three
boards sensed the person.

| Window | Node 3 (flagged) | Node 1 | Node 2 | Node 4 |
|---|---|---|---|---|
| t-2 | 0.15 | 0.56 | 0.70 | 0.68 |
| t-1 | 0.27 | 0.59 | 0.62 | 0.64 |
| t0 | **0.14** | 0.62 | 0.68 | 0.68 |
| t+1 | 0.30 | 0.60 | 0.68 | 0.68 |
| t+2 | 0.12 | 0.58 | 0.70 | 0.65 |
| t+3 | 0.11 | 0.55 | 0.67 | 0.67 |

- **Rule:** a quiet board while others are active means "not in view". This matches our label.
- **LLM:** answered "faulty hardware" with confidence 0.55. It pointed at node 3's motion number, which was about 285
  while the others were about 40.

This is the LLM's typical mistake: it distrusts quiet or noisy boards. But there is a twist. Node 3 really was unusually
noisy in the first two sessions (see section 9.5), so here the LLM noticed something real that our label missed.

### Example 4: a person blocking a board, where the rule and the LLM were both wrong

From the Seed run. The person sat still at the second spot, close to node 2. Node 2 stopped delivering usable data
for the whole minute. Before and after that minute it worked normally.

| Window | Node 2 (flagged) | Node 1 | Node 3 | Node 4 |
|---|---|---|---|---|
| t-2 | none (0 frames) | 1.00 | 0.94 | none |
| t-1 | none (0 frames) | none | 0.96 | none |
| t0 | **none (0 frames)** | 1.00 | none | none |
| t+1 | none (0 frames) | 1.00 | 0.95 | none |
| t+2 | none (0 frames) | none | 0.94 | none |
| t+3 | none (0 frames) | none | 0.82 | none |

- **Rule:** no usable data means "faulty hardware". Wrong.
- **LLM:** answered "faulty hardware" at once, with confidence 0.82. Wrong. Its explanation: "D received no router
  frames for three consecutive windows while A and B kept receiving them, so its receive path is failing."

Why this happened: the person's body changed node 2's signal strength so much that its frames fell outside the range
our filter accepts. In these numbers, a board silenced by a person next to it looks exactly like a dead board. The rule and the LLM
both got all 6 such episodes wrong.

## 9. Results

### 9.1 Overall

| Method | Right cause, out of 146 | Percent |
|---|---|---|
| Majority vote | 33 | 23% |
| Hold-and-wait rule | **103** | **71%** |
| LLM agent | 80 | 55% |

Is the gap between the rule and the LLM real, or luck? In 32 episodes only the rule was right. In 9 episodes only the
LLM was right. A standard statistical test for paired results (the McNemar test) gives p = 0.0004. That means a gap
this large would appear by chance about 4 times in 10,000, so we treat it as real.

Majority vote does badly because it blames every board that disagrees, including every board that was correctly
sensing a person.

### 9.2 By session

| Session | Episodes | Rule right | LLM right |
|---|---|---|---|
| placement1 | 43 | 35 (81%) | 24 (56%) |
| interleave1 | 46 | 29 (63%) | 18 (39%) |
| live1 | 25 | 22 (88%) | 18 (72%) |
| seed1 (fully real, on the Seed) | 32 | 17 (53%) | **20 (62%)** |

On the Seed session the LLM was ahead by 3 episodes. With only 32 episodes this could easily be chance (p = 0.45).

### 9.3 By cause

| True cause | Episodes | Rule right | LLM right | Main mistake |
|---|---|---|---|---|
| real_person | 28 | 15 | 14 | Rule called it faulty 11 times; LLM 7 times |
| not_in_view | 29 | **29** | 8 | LLM called the quiet board faulty 10 times |
| transient_noise | 16 | 4 | **8** | Rule called it a real person 11 times |
| faulty_hardware | 43 | **37** | 32 | LLM called it a real person 11 times |
| stuck_or_replayed | 18 | 18 | 18 | None |
| false_report | 12 | 0 | 0 | Both said "not in view" or "unknown" |

### 9.4 Blaming boards

A different way to score: forget the exact cause and ask only "did the method say the board is faulty?"

| Question | Rule | LLM |
|---|---|---|
| Of 73 episodes where the board really had a problem, how many were called faulty? | 55 (75%) | 50 (68%) |
| Of 73 episodes where the board was fine, how many were wrongly called faulty? | 12 (16%) | 19 (26%) |
| Of 22 episodes with a real person (leaving out the 6 blocking cases), how many were called faulty? | 5 (23%) | **1 (5%)** |
| Of the 6 blocking cases, how many were called faulty? | 6 | 6 |

### 9.5 A problem with our own labels: node 3

In the first two sessions, node 3's motion number was far higher than the other boards', even in an empty room:

| Session | Node 3 motion (median) | Other boards |
|---|---|---|
| placement1 | 276 | 43 to 49 |
| interleave1 | 275 | 44 to 94 |
| live1 (after re-flashing) | 85 | 52 to 82 |

Node 3 was probably picking up frames from a second transmitter. We had labelled it "healthy". The LLM kept calling it
faulty, and we counted those answers as wrong: 18 of the LLM's 66 wrong answers are on node 3 in those two sessions.
If we leave out the 19 disputed episodes, the rule scores 67% and the LLM 62%. The rule is still ahead, but by much
less.

### 9.6 How the LLM behaved

| Measure | Result |
|---|---|
| Chose to hold and see the next three windows | 84 of 146 episodes (58%) |
| Answered "unknown" | 14 of 146 |
| Cited a number that did not match the data | 0 of 146 |
| Gave the same answer when asked three times | 29 of 30 episodes |
| Confidence when right / when wrong (median) | 0.71 / 0.60 |
| Cost | 2.55 dollars in total, about 1.7 cents per episode |
| Time | about 8 seconds per episode |

The LLM never invented numbers and was very consistent. Its weakness is not carelessness. It builds a reasonable
story from the numbers, and sometimes the story is wrong. A wrong answer that is clearly explained is more convincing
than a bare wrong answer, and that is a risk.

The LLM is too heavy to run on the Seed. It ran on the laptop, and only on flagged moments.

### 9.7 An extra test: the LLM as a second opinion

After seeing the results we tried one more design. The rule decides, but just before it blames a board after
waiting, the LLM is asked. If the LLM says the board is fine or says "unknown", the board is not blamed.

| | Rule alone | Rule with LLM second opinion |
|---|---|---|
| Fine boards wrongly blamed, out of 73 | 12 | 6 |
| Real faults caught, out of 73 | 55 | 49 |

It halved the wrong blame but missed 6 more real faults. Because we designed this after seeing the data, it is only
an idea to test on new recordings. It is not a result.

### 9.8 A tool-using agent: the LLM chooses what to measure

In the test above the LLM was handed all the numbers and could only choose between "answer" and "hold". The
professor's second question is different: when sensors disagree, can an agent choose a useful next measurement? So we
built a second version, where the LLM starts with no numbers at all and has to call tools.

The tools are an MCP server, `mcp_diagnose.py`. It serves one recorded test case at a time:

| Tool | What the agent gets |
|---|---|
| `compare_sensors()` | The score p of every board, for the readings that exist so far. Only p. |
| `get_recent_evidence(node)` | All five numbers of one board. |
| `check_sensor_health(node)` | Signal strength, frame count, and whether the board's readings repeat exactly. |
| `request_observation_window()` | Waits 6 seconds, so that the readings t+1, t+2, t+3 exist. Once only. It returns no numbers: the agent must call the other tools again to see them. |

At the start only t-2, t-1 and t0 exist. The agent is told only the board letters and which board is flagged. It has
a budget of 6 tool calls. The server writes down every call and exactly which numbers it showed. An answer counts as
unsupported if it cites a number that is wrong, or a number that no tool call had shown.

For a fair comparison we also wrote the fixed rule as a procedure of tool calls: check health, look at the flagged
board, wait, look again, compare all boards. It stops early when a step already decides.

We ran the agent once on the same 146 test cases.

| | Fixed rule | LLM handed all numbers (section 9.1) | Tool-using agent |
|---|---|---|---|
| Named the right cause, out of 146 | 103 (71%) | 80 (55%) | 97 (66%) |
| Tool calls per case (average) | 3.8 | none | 4.8 |
| Chose to wait 6 seconds | 98 cases | 84 cases | 134 cases |
| Answered "unknown" | 5 | 14 | 6 |
| Unsupported answers | none | 0 | 0 |
| LLM time per case | none | 7.6 s | 8.3 s |
| LLM cost for all 146 | none | $2.55 | $2.40 |

Is the difference real?

- Agent against rule: in 17 cases only the rule was right, in 11 only the agent. A gap like that happens by luck
  about 34 times in 100. So we cannot say the agent is worse than the rule, or better.
- Agent against the LLM that was handed everything: in 26 cases only the agent was right, in 9 only the other. That
  happens by luck about 6 times in 1,000. So the tool-using agent is really better than the first LLM version.

By true cause:

| True cause | Cases | Rule right | LLM handed all numbers | Tool-using agent |
|---|---|---|---|---|
| real_person | 28 | 15 | 14 | 15 |
| not_in_view | 29 | 29 | 8 | **29** |
| transient_noise | 16 | 4 | 8 | 8 |
| faulty_hardware | 43 | 37 | 32 | 27 |
| stuck_or_replayed | 18 | 18 | 18 | 18 |
| false_report | 12 | 0 | 0 | 0 |

By session: 32 of 43, 27 of 46, 17 of 25, and 21 of 32 on the Seed session (rule 17, first LLM 20).

Blaming boards:

| Question | Rule | LLM handed all numbers | Tool-using agent |
|---|---|---|---|
| Of 73 cases with a real problem, how many were called faulty? | 55 | 50 | 45 |
| Of 73 cases with a fine board, how many were wrongly called faulty? | 12 | 19 | **6** |
| Of 22 cases with a board correctly sensing a person, how many were called faulty? | 5 | 1 | **0** |
| Of the 6 blocking cases, how many were called faulty? | 6 | 6 | 6 |

How the agent used its tools:

- It always started with `compare_sensors`. Then it nearly always looked at the flagged board, waited, and looked
  again. It waited in 134 of 146 cases. In effect it followed almost the same fixed routine every time.
- It used `check_sensor_health` only 16 times in 146 cases.
- It used 5 calls in 87 cases, 6 in 30, 4 in 17, and 2 in 12. It never ran out of budget.
- The rule is cheaper where the answer is obvious. For a dead board the rule stops after 1 call (30 cases). The agent
  still spent 4 to 6.

What this means for the professor's question:

- **Choosing measurements did not make the agent more efficient than the fixed procedure.** It used more calls
  (4.8 against 3.8) and waited more often, and it was not more accurate.
- **Having to fetch the data helped the LLM.** The agent no longer called quiet boards faulty: all 29 "not in view"
  cases were right, against 8 before. It blamed fewer fine boards than any other method (6 of 73). The price is that
  it missed more real faults (45 of 73 found). It called 12 faulty boards a "real person".
- **The two hard cases stay unsolved:** blocking (0 of 6) and false report (0 of 12).

Two cautions. We wrote the agent's instruction and tool descriptions after we had seen the first results, on the same
146 cases, so this is not an independent test. And each case was run once. Both mean the agent's numbers should be
confirmed on new recordings.

### 9.9 A learned policy: a small program that learns which tool to call

The professor's plan compares three kinds of method: a fixed rule, an LLM agent, and a learned policy. A learned
policy is a small program that nobody writes by hand and that is not an LLM. It is built automatically from example
cases where the true cause is known. Ours is `learned_policy.py`.

**What it is.** A decision tree: a chain of yes/no questions about the numbers, ending in an answer. The special part
is that every question needs a tool call, and the tools are the same four the LLM agent has. While the tree is built
from the training cases, a question is only added if what it gains is worth more than the tool calls it costs. So the
finished tree is a policy: at each step it says which tool to call next, and when to stop and answer.

Part of the policy we got when training on all 146 cases, in words:

1. Call `compare_sensors`. Is the flagged board's score more than 0.46 below the highest other board?
2. If yes: wait 6 seconds and look at the flagged board again. If its signal shift is very low, answer "false report".
   Otherwise answer "not in view".
3. If no: call `check_sensor_health`. Do its readings repeat exactly? Then answer "stuck or replayed".
4. Is its signal weaker than -71 dBm? Then answer "faulty hardware".
5. Otherwise look at the other boards' average score and the flagged board's own numbers to choose between "real
   person", "brief noise" and "faulty hardware".

Nobody wrote these steps or the numbers 0.46 and -71. The program found them. It did find the same two early checks
we had put into the hand-written rule (exact repeats, weak signal).

**How we tested it.** A learned program must be tested on cases it has not seen. We did it two ways.

- **A session it never saw.** Train on three sessions, test on the fourth, and repeat for each session. This is the
  honest test, because a new day or a new placement is what the policy would meet in real use.
- **Random split.** Train on nine tenths of all cases, test on the other tenth, repeated 20 times. Here cases from the
  same session are in both parts, so this is the easier test.

| | Right cause, out of 146 | Tool calls per case |
|---|---|---|
| Learned policy, tested on a session it never saw | **78 (53%)** | 3.4 |
| Learned policy, random split | 117 (80%) on average, between 114 and 120 | 3.4 |
| Fixed rule | 103 (71%) | 3.8 |
| Tool-using LLM agent | 97 (66%) | 4.8 |
| LLM handed all numbers | 80 (55%) | none |

Is the difference real? On the honest test:

- Against the rule: only the rule right in 37 cases, only the policy in 12. That happens by luck about 5 times in
  10,000. The rule is really better.
- Against the tool-using agent: 31 against 12, luck about 5 times in 1,000. The agent is really better.
- Against the LLM handed all numbers: 34 against 32. No difference.

By session (never seen in training): 26 of 43, 27 of 46, 13 of 25, and 12 of 32 on the Seed session.

By true cause, on the honest test:

| True cause | Cases | Learned policy | Rule | Tool-using agent |
|---|---|---|---|---|
| real_person | 28 | 10 | 15 | 15 |
| not_in_view | 29 | 22 | 29 | 29 |
| transient_noise | 16 | **0** | 4 | 8 |
| faulty_hardware | 43 | 22 | 37 | 27 |
| stuck_or_replayed | 18 | 18 | 18 | 18 |
| false_report | 12 | **6** | 0 | 0 |

Blaming boards: it found 50 of 73 real faults, wrongly blamed 20 of 73 fine boards and 5 of 22 boards that were
correctly sensing a person, and got all 6 blocking cases wrong.

How the number of tool calls trades against accuracy (the cost setting is how much one tool call is "charged" while
the tree is built):

| Cost setting | 0 | 0.005 | 0.01 | 0.02 | 0.03 | 0.05 |
|---|---|---|---|---|---|---|
| Right, out of 146 | 69 | 74 | 74 | 74 | 76 | 78 |
| Tool calls per case | 3.9 | 3.5 | 3.5 | 3.2 | 2.9 | 2.8 |

What this means:

- **The learned policy does not carry over to a new session.** It is right in 80% of cases when it has seen other
  cases from the same session, and in only 53% on a session it has not seen. It learned details of particular sessions,
  such as the signal levels of that evening, instead of general rules. With four sessions and 146 cases there is not
  enough variety to learn from.
- **It is the cheapest method.** It needs 3.4 tool calls per case (2.8 with a higher cost setting), no LLM, and no
  money. One diagnosis takes about 0.6 thousandths of a second on the Seed, and the whole policy is a 4 KB file.
  Charging more for tool calls made it use fewer calls without losing accuracy.
- **It is the only method that caught any false report** (6 of 12). We do not trust this much. All false-report cases
  are ones we created, so the policy may have learned how we created them. It also wrongly called 11 healthy or broken
  boards "false report".
- **It got no brief-noise case right** on unseen sessions.
- So for this project the order is: hand-written rule first, LLM agent with tools second, learned policy third. The
  learned policy is the one that would gain most from more recorded sessions.

Two things to be open about. First, our first version scored 70 of 146 and got 0 of 32 on the Seed session. The
cause was a design mistake: when a board had no usable data, the missing number was stored as -999 and always treated
as "very low". We changed it so the tree learns which way a missing number should go, which gave 78. That change was
made after seeing the first score. Second, we chose which numbers each tool gives the tree after we knew the earlier
results. For both reasons, and because of the small data set, this result is exploratory.

## 10. The live run on the Seed

In the last session the whole system ran as designed. The boards sent signed packets over Wi-Fi to the Seed. The Seed
checked them, decided every 2 seconds, and signed each decision. The laptop was on a different network and only
checked the Seed's records afterwards.

The Seed makes two decisions for every 2-second window. The simple decision averages the boards' scores. The
stricter decision does the same, but it also needs at least two usable boards, and it answers "unknown" when one board
alone would change the answer. The stricter one is what the Seed writes as its decision.

| Period | Windows | Simple decision said "occupied" | Stricter decision said "occupied" | Stricter decision said "unknown" |
|---|---|---|---|---|
| Empty room, first time | 71 | 20 (28%) | 20 | 32 |
| Sitting still on the couch | 28 | **28 (100%)** | 28 | 0 |
| Empty room, second time | 37 | 12 (32%) | 10 | 20 |
| Sitting still at the second spot | 30 | **29 (97%)** | 15 | 15 |
| Empty room, third time | 45 | 26 (58%) | 22 | 18 |
| Walking | 29 | **29 (100%)** | 25 | 4 |

Typical scores: on the couch, nodes 1, 2 and 3 were at 1.00, 0.97 and 0.99. At the second spot node 2 was silent.

What this shows:

- **Finding a person worked well with the simple decision:** "occupied" in 86 of the 87 windows where a person was
  really there. The stricter decision said "occupied" in 68 of them and "unknown" in the other 19. It never said
  "empty" while a person was there. Most of the 19 are from the second spot, where node 2 was silent and only one or
  two boards were left.
- **The empty room was the weak point.** The simple decision wrongly said "occupied" in 58 of 153 empty windows, and
  it got worse over time: 28%, then 32%, then 58%. The stricter decision was wrong in 52. The empty-room signal slowly
  drifted away from the calibration. For example, node 3's empty-room shift went from 19 to 24 to 36. A 2-minute
  calibration goes stale within minutes.
- **Node 2 went silent at the second spot.** This is Example 4 above.
- **Security held.** 147 attacks, 0 accepted. All 301 signed decisions passed the independent check on the laptop.

(An earlier version of this report gave only the simple decision's numbers in this table without saying so.)

Compared with the earlier live session on the laptop (live1), the Seed run found the person far more often (99% of
windows against 24%). The difference was the calibration: this time the boards had warmed up and the person was truly
outside during calibration.

### 10.1 What the protection costs (measured on the Seed, 8 December)

We measured the cost of signing and checking in two ways, both on the Seed itself (a Raspberry Pi Zero 2 W class
computer with 4 processor cores).

**Step by step, on 29,987 real packets from the Seed session:**

| Step | Cost |
|---|---|
| Size of one packet | 348 bytes, of which 72 bytes are the signature part. Without signing it would be 276 bytes, so signing adds 26%. |
| Reading the signal data out of one packet (any system must do this) | 280 microseconds |
| Checking one packet's signature | 81 microseconds |
| All link checks on one packet (signature, session, challenge, time limit, copy) | 96 microseconds |
| Hashing the saved packets of one 2-second window (300 packets) | 1.8 milliseconds |
| Building and signing one record | 1.4 milliseconds |
| Writing the window to disk safely (any careful logger must do this) | 18 milliseconds |

A microsecond is a millionth of a second. At 150 packets per second, the link checks use about 29 milliseconds of
processor time in every 2-second window, and the signed record about 3 milliseconds. Together that is under 2% of one
core.

**Whole program, live, with the boards sending (two boards, about 96 packets per second, 60 seconds per run, three
runs each):**

| Receiver | Processor use (share of one core) | Processor time per packet | Memory |
|---|---|---|---|
| Ordinary logging: receive, decide, write. No checks, no signatures | 6.1% to 6.3% | about 630 microseconds | 20 MB |
| Full signed receiver | 8.6% to 9.0% | about 920 microseconds | 21 MB |

So the protection adds about 2.7 percentage points of one core, or about 290 microseconds per packet. The Seed has
four cores, so this is small. Three notes:

- Only nodes 2 and 3 were sending during this measurement. Node 1 was not sending, and node 4 has no antenna.
- Each time the receiver starts, about 200 real packets (the first 2 to 4 seconds) are rejected, because the boards
  are still answering the previous session's challenge.
- In an earlier set of five signed runs, one run showed far higher processor use than the others (68 seconds of
  processor time in 61 seconds). We could not reproduce it in six later runs and do not know the cause.

We could not time the signing step on the boards themselves, because that needs a board connected by USB. Indirectly:
the boards sent about 50 packets per second each before signing (sessions 1 and 2) and about 49 per second with
signing (Seed session), so signing did not slow them in any way we can see.

### 10.2 Asking the records a question

The professor's example question is "was this room occupied between 7:00 and 7:15, and what evidence supports that?"
We built this as a program, `evidence_query.py`, and asked it about 30-second intervals of the Seed session. Before it
answers, it checks three things again on the laptop:

1. Every record: is the signature from the Seed's key, does the content match its hash, is the link to the previous
   record intact?
2. Do the records cover the whole interval, with none missing?
3. For each record in the interval: do the saved packets still match the record's digest, is every packet correctly
   signed by its board, and does it answer the right challenge?

**Question 1: was the room occupied from 22:43:15 to 22:43:45?** (By the key presses, a person was sitting on the
couch.)

- 16 records cover the interval (numbers 80 to 95). All 16 say "occupied".
- Board scores in every record: node 1 at 1.00, node 2 between 0.96 and 0.99, node 3 between 0.98 and 0.99.
- 4,824 saved packets were re-checked. All match their record and are correctly signed and fresh.
- The Seed had rejected 10 packets in that half minute (4 wrong signatures, 2 copies, 4 late). These were our own
  test attacks.
- Node 4 was left out of all 16 records (not calibrated). Node 1 was left out of 4 records (too few frames).
- Answer: **occupied for the whole interval.** This matches the truth.

**Question 2: was the room occupied from 22:44:40 to 22:45:10?** (By the key presses, the room was empty.)

- 16 records cover the interval (numbers 123 to 138). 3 say "empty" and 13 say "unknown". None says "occupied".
- 4,772 saved packets re-checked, all good.
- Answer: **not occupied in any record.** "Unknown" means the Seed did not have enough agreement to say "empty".

**What happens when the records were changed.** We asked question 1 again on changed copies:

| What we changed | Answer of the program |
|---|---|
| One decision inside the interval edited from "occupied" to "empty" | Cannot be verified (signature and link broken) |
| One record inside the interval deleted | Cannot be verified (2 seconds not covered, chain broken) |
| One byte changed in one saved packet | Cannot be verified (packets do not match the record's digest) |
| Checked with a different public key | Cannot be verified (all 301 signatures fail) |

A verified answer proves that the records are the Seed's own, unchanged and complete, and that the packets behind
them came from our boards and were fresh. It does not prove the decision is right. It is the sensors' reading.

### 10.3 Three systems compared on the same packets

The professor's plan asks for a comparison of three systems. We built it by replaying the Seed session. During that
session the Seed saved every packet it received, before any checking, with its arrival time. That file contains the
real packets and our 147 attack packets. We fed the same file to three receivers:

| | What it does |
|---|---|
| System 1: ordinary logging | Uses every packet it can read. No signature check, no freshness check. Simple decision. |
| System 2: signing and freshness | Uses only packets that pass the link checks. Simple decision. |
| System 3: signing, freshness and consistency | Same packets as system 2. Stricter decision (needs two boards, and says "unknown" when one board alone would change the answer). |

First we checked that the replay is faithful. For all 301 windows, the replayed system 2 and 3 accepted exactly the
same number of packets as the Seed did live, and reached exactly the same two decisions.

**Test A: the traffic exactly as recorded, with our 147 attacks.**

| | System 1 | System 2 | System 3 |
|---|---|---|---|
| Attack packets accepted, out of 147 | **147** | 0 | 0 |
| Real packets rejected, out of 90,261 | 0 | 80 (0.09%) | 80 (0.09%) |
| Person present (87 windows): right / unknown / wrong | 86 / 1 / 0 | 86 / 1 / 0 | 68 / 19 / 0 |
| Room empty (153 windows): right / unknown / wrong | 28 / 68 / 57 | 31 / 64 / 58 | 31 / 70 / 52 |
| Processor use on the Seed (section 10.1) | about 6.2% of one core | about 8.8% | about 8.8% |

System 1 has no way to reject anything, so it took all 147 attack packets. 112 of them carried usable signal data and
went into its decisions. Its decisions hardly changed, because our attacker only re-sent or slightly changed real
packets. It was not trying to change the answer. The next test does try.

**Test B: an attacker without a key tries to change the answer.** The attacker records packets while a person is in
the room and sends them again later when the room is empty, at the same rate as the real boards (and at three times
that rate). This is a replay attack. We could attack 82 empty windows this way. (The first 71 empty windows are left
out, because the attacker had not yet recorded anything with a person in the room.)

| Room empty, 82 attacked windows | System 1 | System 2 | System 3 |
|---|---|---|---|
| Replayed packets accepted, out of 49,210 | 37,574 used in decisions | 0 | 0 |
| Wrongly said "occupied" | **82 of 82** | 38 | 32 |
| Wrongly said "occupied" without the attack | 38 | 38 | 32 |

Ordinary logging was fooled in every single window. Systems 2 and 3 rejected every replayed packet as too late, and
their decisions did not change at all. At three times the rate the result was the same. We also tried the other
direction, replaying empty-room packets while a person was present. That did not fool any system: system 1 still said
"occupied" in 86 or 87 of 87 windows.

**Test C: one board with a valid key sends wrong readings.** This is the case the professor's plan stresses: the
readings are correctly signed and fresh, and still false. We replaced one board's readings with its own readings from
the opposite room state, and signed them correctly with that board's real key. We did this for nodes 1, 2 and 3 in
turn.

| Room empty, one board reports "person" (153 windows) | No lying board | Node 1 lies | Node 2 lies | Node 3 lies |
|---|---|---|---|---|
| Systems 1 and 2: wrongly "occupied" | 58 | 129 | 111 | 98 |
| System 3: wrongly "occupied" | 52 | 103 | 62 | 39 |
| System 3: "unknown" | 70 | 37 | 79 | 108 |

| Person present, one board reports "empty" (87 windows) | No lying board | Node 1 lies | Node 2 lies | Node 3 lies |
|---|---|---|---|---|
| Systems 1 and 2: right | 86 | 85 | 86 | 87 |
| System 3: right | 68 | 70 | 68 | 42 |
| System 3: wrong | 0 | 0 | 0 | 0 |

(Systems 1 and 2 differ by at most three windows here, so we show system 2.) The link checks accepted every one of
the lying board's packets, as they must: the packets are authentic and fresh. So:

- **Signing and freshness stop an outsider completely.** They do nothing against a board that has a valid key.
- **One lying board can make an empty room look occupied.** With the simple decision, false "occupied" rose from 58
  to between 98 and 129 windows out of 153.
- **The consistency check reduces the damage but does not remove it.** It cut those numbers to between 39 and 103,
  mostly by answering "unknown". How much it helps depends on which board lies.
- **A board that falsely says "empty" cannot hide a person here.** The other boards outvote it.
- The starting point is already poor because of drift (58 false "occupied" with no lying board), so these numbers
  mix two problems.

These are replays of real recorded packets, not live runs. Tests B and C use packets we rearranged or re-signed
ourselves.

### 10.4 MCP tools: an AI agent asks the records

MCP (Model Context Protocol) is a standard way to give an AI agent tools it can call. We wrapped the checks of
section 10.2 as an MCP server, `mcp_evidence.py`, with five tools:

| Tool | What it does |
|---|---|
| `list_recording` | Says what period the signed records cover. |
| `get_events(start, seconds)` | Returns the records that cover a time interval. |
| `inspect_evidence(seq)` | Re-checks the saved packets behind one record. |
| `verify_records` | Re-checks every record's signature, hash and chain link. |
| `was_occupied(start, seconds)` | Gives the full answer, and refuses if any check fails. |

We tested the server in two ways. First with a plain MCP test client: all five tools returned correct results.
Then with a real agent (Claude Sonnet) that had no other tools. We asked: "Was the room occupied for the 30 seconds
starting at 2026-12-07 22:43:15? What evidence supports the answer, and how far can it be trusted?" The agent called
`was_occupied` once and answered (shortened):

> Yes, the sensors read the room as occupied: all 16 two-second records (80 to 95) say "occupied", with no gaps.
> Nodes 1 to 3 scored 0.96 to 1.00. Node 4 was not calibrated, so it did not contribute. Verified: signatures, hashes
> and links on all 301 records are correct, and all 4,824 saved packets match their records, are validly signed by
> the boards and answer the right challenge. The Seed rejected 10 packets at the time. Not verified: that the decision
> is actually correct, since there is no camera or other independent check.

It took 6.6 seconds and cost about 3 cents. For the empty-room interval (22:44:40) the agent answered "not confirmed
either way": no record says occupied, but 13 of the 16 records say "unknown" and only 3 say "empty". That is a fair
reading of the evidence. In both answers the agent kept "the records are genuine" apart from "the decision is right".

### 10.5 The agent running live, and a faster-sampling tool (8 December)

The project plan asks for an agent that works on live devices, and for a tool that can "temporarily increase
sampling". We built both and ran them on the real boards.

**The faster-sampling tool.** A board may process at most 50 frames per second. Normally it spends those on whatever
it hears: the router, but also the other boards. Only the router frames are useful to us, and they are about half.
We changed the board software so that, when asked, a board drops every frame that is not from the router before the
50 per second limit. All 50 slots then go to router frames. The 50 per second limit itself is not raised.

- The request travels inside the Seed's signed challenge, so only the Seed can switch it on.
- The board confirms it with a flag inside its own signed packets, and the Seed's signed record stores both.
- It is bounded: at most 10 seconds per request and 20 seconds per board per minute. The board also switches it off
  by itself 3 seconds after the last request.
- While a board samples fast, the Seed also scores each 2-second reading in two 1-second halves. So the agent gets
  readings twice as often.

The agent sees this as a fifth tool, `request_fast_sampling(node, seconds)`.

**The live agent.** `live_agent.py` copies the Seed's signed records to the laptop while they are written. For every
new record it runs the same flag rule that picked the 146 test cases. When a board is flagged, it starts the LLM agent
with the live tools (`mcp_live.py`): the four tools of section 9.8 plus fast sampling, and the same budget of 6 tool
calls. "Wait for three more readings" now really waits. On the same six readings it also runs the hand-written rule
and the learned policy, so all three can be compared on the same live cases.

**What we ran.**

| Run | What happened | Records |
|---|---|---|
| Live session | One person: outside, sitting near boards 1, 2 and 3 in turn, walking, outside again. Then three faults caused by hand: board 1 (antenna), board 2 (power removed and restored), board 3 (covered). | 611 |
| Empty-room run | Nobody in the room for 6 minutes, right after the live session. | 177 |

All records of both runs passed the signature and chain check. Node 4 still has no antenna (-82 dBm).

**Result 1: fast sampling works on the real boards.**

| Board | Router frames per 2 s, normal | Router frames per 2 s, fast | Usable 1-second readings |
|---|---|---|---|
| 1 | 45 | 79 | 229 of 230 |
| 2 | 50 | 84 | 197 of 230 |
| 3 | 51 | 79 | 229 of 230 |
| 4 (no antenna) | 54 | 54 | 199 of 230 |

These are from the live session. In the empty-room run the gain was larger: about 33 frames became about 75. Every
packet sent during fast sampling carried the board's signed flag. Node 4 gained nothing, because with its weak signal
it hears almost only the router anyway.

**Result 2: the agent keeps up with live data.** In the live session it made 80 investigations. Each took 14.5
seconds on average and 32 seconds at most, with 4.5 tool calls. No answer cited a number that a tool had not shown.
It chose fast sampling in 40 of the 80. An investigation with fast sampling took about twice as long (22 seconds
against 11 in the empty-room run), because the agent has to wait for the fast readings. The 80 investigations cost
$1.50.

**A problem in the live session, and how we handled it.** The empty-room calibration at the start was wrong. The
script started its timer when it was launched, not when the experimenter pressed the "I am leaving" key, so the
calibration began while he was still walking out. As a result the empty room read as occupied: only 10 of about 150
empty-room records said "empty". The agent's live answers were therefore based on badly calibrated scores.

We did not repeat the session. All packets were saved, so we replayed them at their recorded pace through the same
receiver and the same agent (`replay_live.py`), with a corrected calibration:

- The recording contains two stretches in which the room was clearly empty and steady: 55 seconds during the first
  time outside and 50 seconds during the second. Each gave one calibration. The first is used for the first half of
  the session, the second for the second half. This is what "recalibrate whenever the room is known to be empty"
  would do.
- "Empty" counts as the truth only inside those stretches. The scores began to rise 20 to 50 seconds before each
  "I am back" key press, so the rest of the time outside is not trusted.
- A board on which a fault was caused counts as faulty from that key press until the end. Its readings never came
  back: boards 1, 2 and 3 each stayed at a score of about 1.00, also in the empty room at the end.
- Fast sampling was switched off in the replay, because a recording cannot give real fast readings.

The script is fixed: the timer now starts at the key press.

**Result 3: the three methods on live cases.** 83 investigations in total (60 from the replayed session, 23 from the
empty-room run, which was live). 63 had a clear true cause and were scored.

| Cases | Rule | Learned policy | LLM agent |
|---|---|---|---|
| All 63 | 50 | 36 | 51 |
| Healthy boards (37) | 29 | 31 | 36 |
| Node 4, no antenna (14) | 14 | 5 | 14 |
| Faults we caused on boards 1 to 3 (12) | 7 | 0 | 1 |
| Tool calls per case | 3.9 | 3.2 | 4.8 |
| Seconds to an answer | 4.3 | 3.7 | 13.3 |

By true cause:

| True cause | Cases | Rule | Learned policy | LLM agent |
|---|---|---|---|---|
| Real person | 4 | 3 | 2 | 4 |
| Not in view | 15 | 15 | 12 | 14 |
| Brief noise | 18 | 11 | 17 | 18 |
| Faulty hardware | 26 | 21 | 5 | 15 |

What this shows:

- **The rule and the agent are level overall** (50 and 51). The rule alone was right in 7 cases, the agent alone in 8.
- **On healthy boards the agent was clearly better: 36 of 37 against 29.** All of the rule's 7 extra misses were brief
  noise in the empty room. Two boards gave a false reading at the same time, and the rule took that as a real person.
  This is the rule's known weak point (lesson 3), now seen live. The agent blamed no healthy board (0 of 37). The
  rule blamed 1.
- **On the faults we caused, the agent failed: 1 of 12.** A disturbed board keeps reporting "a person is near me".
  With a person really in the room, that looks exactly like a board that is right. The agent answered "real person"
  11 times. The rule did better (7 of 12), because it blames a board that stays alone for three more readings.
- **The learned policy again did not carry over** to a new session (36 of 63). It missed node 4 in 9 of 14 cases.
- **The agent is three times slower** than the rule (13 seconds against 4) and used more tool calls.
- **In the empty room the system rarely says "empty".** Over 5 clean minutes: 26 "empty", 101 "unknown" and 23
  "occupied" out of 150 records. The boards stayed low (average score about 0.1) and did not drift in that time.

Cautions. This is one session and one empty-room run. The method comparison for the session comes from a replay with
a calibration made afterwards from the same recording, so its empty-room truth is not independent. Whether fast
sampling makes the agent more accurate is not known: in the live session the calibration was wrong, and in the
replay it was switched off. We only know that it works and what it costs in time.

## 11. What we learned

1. **A simple rule beat the LLM overall** (103 against 80 right, out of 146).
2. **The LLM was more careful about blaming a board** that was correctly sensing a person (1 of 22 against 5 of 22).
3. **The rule's weak point is coincidence.** Two boards giving false readings at the same time look like agreement.
4. **The LLM's weak point is suspicion.** It often calls quiet or noisy boards faulty.
5. **Some cases cannot be solved from these numbers by either method:** a person blocking a board's signal, and a
   board that falsely reports "empty".
6. **Signing is necessary but not enough.** A signed, fresh packet can come from a board that can no longer sense.
7. **Calibration goes stale quickly.** The empty-room level drifts within minutes.
8. **Letting the LLM fetch its own data with tools made it better** (97 right against 80), and it stopped blaming
   quiet boards. But it did not beat the fixed rule, and it used more tool calls, not fewer.
9. **A learned policy needs more data than we have.** It was right in 53% of cases on a session it had not seen and
   80% otherwise. Order on our data: hand-written rule, then LLM agent with tools, then learned policy.
10. **Signing with freshness is what stops an outsider.** Ordinary logging took every attack packet and was fooled by
   a replay in 82 of 82 windows. The signed link took none.
11. **A lying board with a valid key gets through the link checks.** The consistency check cut false "occupied" from
    98 to 129 windows down to 39 to 103, but did not remove it.
12. **The protection is cheap on the Seed:** about 2.7 extra percentage points of one processor core.
13. **The agent works on live devices.** It answered in about 14 seconds with no unsupported conclusion. On live cases
    it was level with the rule overall (51 against 50 of 63) and better on healthy boards (36 against 29 of 37).
14. **A disturbed board looks like a real person.** After we touched a board it kept saying "a person is near me".
    The agent caught 1 of 12 such cases and the rule 7. Only a new calibration brings such a board back.
15. **Faster sampling is possible as a bounded, signed action.** It gave 55 to 130% more router frames and readings
    twice as often. Whether it improves the diagnosis is still open.

## 12. Limits

- One room and one person. Four recorded sessions (about 39 minutes in total), plus one live session of 20 minutes
  and one empty-room run of 6 minutes.
- 40 of the 146 episodes were created by changing copies of real data. Real physical faults would be harder.
- Our labels are not perfect, as node 3 shows.
- One LLM and one instruction text. Other models or instructions could do better or worse.
- The router's channel could not be changed, so channel changes were not tested.
- The three-system comparison is a replay of recorded packets, not a live run, and tests B and C use packets we
  rearranged or re-signed ourselves.
- The live session had a wrong calibration. Its method comparison comes from a replay of the recorded packets with a
  calibration made afterwards from the same recording. Only the empty-room run was scored exactly as it ran.
- Fast sampling was shown to work, but its effect on accuracy was not measured.
- The tool-using agent was designed after the first results were known and was run once per case.
- The learned policy was built from only 146 cases in four sessions, and one design mistake was fixed after its first
  score was seen.
- The results show where each method fails. They are not general accuracy figures.

## 13. Next steps

1. Record in more rooms, with more people, and with real physical faults (antenna removed, board moved, a fan, a
   restart).
2. Tell the agent where each board is and how it normally behaves, so it can tell "silent because a person is next to
   it" from "silent because it is broken".
3. Recalibrate automatically whenever the room has been quiet for a while, to handle drift.
4. Test the second-opinion design on new recordings.
5. Fix the hardware: replace node 4, filter node 3's frames to the router only.
6. Change the Seed's default password and give it a reliable clock.
7. Try a small LLM that runs on the laptop without the internet, for cost and privacy.
8. Repeat the live session with a clean calibration, and measure whether fast sampling makes the agent more accurate.
9. Record many more sessions (other days, other board positions) and train the learned policy again. It is the method
   that should gain most from more data.
10. Time the signing step on the boards themselves (needs a board on USB).

## 14. Background reading

The full literature review is in `reports/LLM agent sensor fault diagnosis.md`. The main points:

- Checking whether neighbouring sensors agree, to tell a fault from a real event, is about 20 years old
  (Krishnamachari and Iyengar, IEEE Transactions on Computers, 2004). Its known weak spot is an event that only one
  sensor can sense. In a room with four boards, that is the normal case.
- Waiting for more data before deciding is also a standard idea (sequential tests such as SPRT and CUSUM).
- Published studies find that LLMs are weak at spotting anomalies directly, and that simple statistics do as well or
  better. The usual advice is: let rules detect, let the LLM explain.
- We did not find published work that tests an LLM on explaining one board's disagreement in a multi-board Wi-Fi
  sensing system, with a held decision, on live low-cost hardware. Our search was limited, so this means "not found",
  not "proven new".
- The RuView project reports the same kind of contradiction in a live four-board installation (its design record
  ADR-346) and still sends sensor data unsigned in its latest release (signing is planned in ADR-305).

## 15. Word list

| Word | Meaning |
|---|---|
| Board, node | One ESP32 sensing board. |
| CSI | Channel state information: the detailed measurement of how the Wi-Fi signal arrives. |
| Window | One 2-second slice of time. |
| Calibration | A recording of the empty room, used as the reference. |
| Drift | A slow change in the readings with no real cause in the room. |
| HMAC | A short code that proves a packet came from the holder of a secret key and was not changed. |
| Challenge | A fresh random number from the receiver that every packet must carry. |
| Episode | One test case: all boards' readings for six windows around a flagged moment. |
| LLM | Large language model, here Claude Sonnet 5.5. |
| Seed | The Cognitum Seed, the small computer that receives, checks, decides and signs. |

## 16. How to repeat this

```bash
# build the test cases from the four sessions
uv run --with numpy --with cryptography fault_episodes.py
# run the rule and the LLM, and print all scores (LLM answers are cached in episodes/llm_results.jsonl)
uv run --with numpy diagnose.py --llm --runs-subset 30
# check the signed records of the two live runs
uv run --with cryptography verify_events.py events/live1 --pubkey events/receiver_public_key.hex
uv run --with cryptography verify_events.py events/seed/seed1 --pubkey events/seed/receiver_public_key.hex
# ask the records a question (section 10.2)
uv run --with cryptography evidence_query.py events/seed/seed1 --pubkey events/seed/receiver_public_key.hex --from "2026-12-07 22:43:15" --seconds 30
# three systems on the same recorded packets (section 10.3)
uv run --with numpy --with cryptography replay_systems.py
# the tool-using agent on all test cases (section 9.8; answers are cached in episodes/agent_results.jsonl)
uv run --with numpy diagnose_agent.py --run
# the learned policy: train, test on unseen sessions, compare (section 9.9)
python3 learned_policy.py
# overhead, on the Seed (section 10.1)
python3 overhead_bench.py micro events/seed1 && python3 overhead_bench.py live-plain 60 && python3 overhead_bench.py live-signed 60
```

Live (section 10.5):

```bash
firmware/flash_fast_sampling.sh /dev/cu.usbmodemXXXX        # once per board, over USB
./live_start.sh live3                                       # terminal 1: receiver on the Seed, takes the key presses
uv run live_agent.py --name live3 --slow 4                  # terminal 2: the live agent
uv run --with cryptography live_score.py --name live3 --faulty 4
# replay a recorded session as if it were live, and the re-analysis of the 8 December session
uv run --with cryptography --with numpy replay_live.py --name replay1
uv run rescore_live2.py
```

The MCP servers are `mcp_evidence.py` (records), `mcp_diagnose.py` (measurement tools for one test case) and
`mcp_live.py` (the same tools on live data, plus fast sampling).
Start either with `uv run --with "mcp<2" --with cryptography --with numpy python <file>`.

Files: recordings in `esp32/sessions/` and `events/`, test cases and every LLM answer in `episodes/`, firmware in
`firmware/signed-csi-node/`.
