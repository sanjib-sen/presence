// LLM sensor-fault diagnosis deck, plain-language version with real records as examples.
// Default font, black on white, editable native shapes. No em dashes anywhere.
const pptxgen = require("pptxgenjs");
const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.333 x 7.5
pres.title = "Can an LLM agent tell a faulty sensor from a real event?";
pres.author = "Sanjib Kumar Sen";

const BLACK = "000000", GREY = "D9D9D9";

function title(s, t) {
  s.addText(t, { x: 0.6, y: 0.45, w: 12.1, h: 0.9, fontSize: 30, bold: true,
    align: "left", valign: "top", isTextBox: true, margin: 0 });
}
function bullets(s, items, o = {}) {
  const fs = o.fontSize || 19;
  s.addText(items.map((it, i) => ({
    text: it.text.replace(/^\s+/, ""),
    options: { bullet: it.nobullet ? false : { indent: 16 }, indentLevel: /^\s/.test(it.text) ? 1 : 0,
      bold: !!it.bold, italic: !!it.italic, fontSize: it.fontSize || (/^\s/.test(it.text) ? fs - 2 : fs),
      paraSpaceAfter: it.gap ?? o.gap ?? 10, breakLine: i < items.length - 1 },
  })), { x: o.x ?? 0.7, y: o.y ?? 1.6, w: o.w ?? 11.9, h: o.h ?? 5.5, align: "left", valign: "top",
    isTextBox: true, margin: 0 });
}
function box(s, x, y, w, h, head, body, o = {}) {
  const runs = [];
  if (head) runs.push({ text: head, options: { bold: true, fontSize: o.headSize || 15, breakLine: !!body, paraSpaceAfter: 3 } });
  if (body) runs.push({ text: body, options: { fontSize: o.fontSize || 13 } });
  s.addText(runs, { shape: o.shape || pres.shapes.RECTANGLE, x, y, w, h, fill: { color: o.fill || "FFFFFF" },
    line: { color: BLACK, width: o.lineW || 1 }, align: o.align || "center", valign: o.valign || "middle", margin: o.margin ?? 5 });
}
function line(s, x1, y1, x2, y2, o = {}) {
  const dx = x2 - x1, dy = y2 - y1;
  s.addShape(pres.shapes.LINE, { x: Math.min(x1, x2), y: Math.min(y1, y2), w: Math.abs(dx), h: Math.abs(dy),
    flipH: dx < 0, flipV: dy < 0,
    line: { color: BLACK, width: o.width || 1.25, dashType: o.dash || "solid", endArrowType: o.arrow === false ? undefined : "triangle" } });
}
function label(s, text, x, y, w, h, o = {}) {
  s.addText(text, { x, y, w, h, fontSize: o.fontSize || 13, bold: !!o.bold, italic: !!o.italic,
    align: o.align || "left", valign: o.valign || "middle", isTextBox: true, margin: 0 });
}
const H = (t) => ({ text: t, options: { bold: true } });
const B = (t) => ({ text: t, options: { bold: true, fill: { color: GREY } } });
function table(s, rows, o) {
  s.addTable(rows, { x: o.x, y: o.y, w: o.w, colW: o.colW, fontSize: o.fontSize || 14,
    border: { type: "solid", pt: 0.75, color: BLACK }, rowH: o.rowH || 0.42, valign: "middle", margin: 0.06 });
}
const notes = (parts) => parts.join("\n\n");


const KEY = "Each row is one reading (2 seconds). t0 = the flagged reading, t-1 = the one before, t+1 = the one after. The numbers are score p (above 0.5 = \"a person is near me\"). \"none\" = no usable data.";
function exTable(s, head, rows, x, y, w) {
  const colW = [1.0].concat(Array(head.length - 1).fill((w - 1.0) / (head.length - 1)));
  table(s, [head.map(H)].concat(rows.map((r) => r.map((c) => (r[0] === "t0" ? { text: c, options: { bold: true, fill: { color: GREY } } } : c)))),
    { x, y, w, colW, fontSize: 13, rowH: 0.38 });
}
function verdicts(s, rows, x, y, w) {
  table(s, [[H("Who"), H("Answer"), H("Right?")]].concat(rows), { x, y, w, colW: [1.5, w - 2.6, 1.1], fontSize: 13, rowH: 0.42 });
}
let s;

// =============================================================== 1. Title
s = pres.addSlide();
s.addText("Can an LLM agent tell a faulty sensor from a real event?", { x: 0.8, y: 2.0, w: 11.7, h: 1.6,
  fontSize: 38, bold: true, align: "left", isTextBox: true, margin: 0 });
s.addText("A test with four Wi-Fi sensing boards and a Cognitum Seed in one room", { x: 0.8, y: 3.65, w: 11.7, h: 0.7,
  fontSize: 20, align: "left", isTextBox: true, margin: 0 });
s.addText("Research update. Sanjib Kumar Sen", { x: 0.8, y: 5.2, w: 11.7, h: 0.5, fontSize: 16, align: "left", isTextBox: true, margin: 0 });
s.addNotes(notes([
  "WHAT THIS IS: We have four cheap Wi-Fi boards in a room that sense whether a person is there. Sometimes one board disagrees with the others. We tested whether an AI language model (an LLM) can work out why, and compared it with a simple hand-written rule, using real recordings from our own room.",
  "SAY: \"This is an update on our project. The question is simple: when one sensor disagrees with the others, can an LLM tell whether that sensor is faulty or whether it is seeing something real? We tested this on real data from our own room.\"",
]));

// =============================================================== 2. Words
s = pres.addSlide();
title(s, "Words used in this talk");
table(s, [
  [H("Word"), H("What it means here")],
  ["Board, or node", "One of our four small Wi-Fi sensor boards. \"Node 2\" is board number 2."],
  ["Reading", "Every 2 seconds, each board's data is summed up in five numbers. One such summary is one reading."],
  ["Score p", "The main number in a reading. It goes from 0 to 1. Above 0.5 means \"I think a person is near me\"."],
  ["Odd reading", "A reading where one board says something different from the other boards, or sends no data."],
  ["Flagged board", "The board that gave the odd reading. It is the one we have to judge."],
  ["Faulty", "The board, or the data it sends, has a problem. Its reading should not be trusted."],
  ["Seed", "The Cognitum Seed: a small computer that receives the data from all boards."],
  ["LLM", "An AI language model that reads text and answers in text. We used Claude Sonnet 5.5."],
  ["Rule", "A short program we wrote by hand, with fixed \"if this, then that\" steps. No AI."],
], { x: 0.6, y: 1.5, w: 12.1, colW: [2.2, 9.9], fontSize: 14, rowH: 0.5 });
s.addNotes(notes([
  "WHAT THIS IS: The few words the rest of the talk depends on. If the audience knows these nine words, every later slide can be followed.",
  "SAY: \"Before I start, a few words I will use. A board or node is one of our four sensors. A reading is a two-second summary from one board. The score p says how sure the board is that a person is near it. An odd reading is when one board disagrees with the others, and we call that board the flagged board.\"",
]));

// =============================================================== 3. The problem
s = pres.addSlide();
title(s, "The problem: one board disagrees with the others");
[["Node 1", "p = 0.05\n\"nobody\""], ["Node 2", "p = 0.08\n\"nobody\""], ["Node 3", "p = 0.80\n\"person!\""], ["Node 4", "p = 0.03\n\"nobody\""]]
  .forEach(([h, b], i) => box(s, 0.8 + i * 1.55, 1.7, 1.35, 1.3, h, b, { fill: i === 2 ? GREY : "FFFFFF", fontSize: 12 }));
label(s, "Two opposite explanations for node 3:", 0.8, 3.2, 6.1, 0.35, { fontSize: 14, bold: true });
box(s, 0.8, 3.6, 2.9, 1.7, "A. Node 3 is right", "A person is standing where only node 3 can sense them", { fontSize: 14 });
box(s, 4.0, 3.6, 2.9, 1.7, "B. Node 3 is wrong", "Node 3 is noisy, frozen, or broken", { fontSize: 14 });
bullets(s, [
  { text: "If we believe node 3 at once and B is true, we raise a false alarm." },
  { text: "If we ignore node 3 and A is true, we miss a real person." },
  { text: "With only 4 boards, one board sensing a person alone is normal. So this happens often.", bold: true },
], { x: 7.6, y: 1.7, w: 5.2, h: 4.2 });
s.addNotes(notes([
  "WHAT THIS MEANS: Each board gives a score p for whether a person is near it. The numbers here are an illustration. Three boards say nobody is there, node 3 says a person is there. There are two opposite explanations. Either the person is near only node 3, so node 3 is right. Or node 3 has a problem, so it is wrong. In a small room a person is often sensed by only one board, so this is a common situation.",
  "SAY: \"Here is the problem. Node 3 says there is a person. The other three boards say nobody. Either a person is standing where only node 3 can sense them, or node 3 has a fault. If we believe it at once we get false alarms. If we ignore it we miss people.\"",
]));

// =============================================================== 4. The idea
s = pres.addSlide();
title(s, "The idea: hold the odd reading, wait, then explain");
const fy = 2.2, fh = 1.0;
box(s, 0.5, fy, 2.3, fh, "A board gives an odd reading", null, { headSize: 14 });
box(s, 3.2, fy, 2.5, fh, "HOLD it", "do not act on it yet");
box(s, 6.1, fy, 2.6, fh, "Wait 6 seconds", "that is 3 more readings from every board");
line(s, 2.8, fy + fh / 2, 3.2, fy + fh / 2, { width: 1.5 });
line(s, 5.7, fy + fh / 2, 6.1, fy + fh / 2, { width: 1.5 });
box(s, 9.3, 1.5, 3.5, 0.95, "Other boards start to agree", "then it was a real person");
box(s, 9.3, 3.15, 3.5, 0.95, "Still only this one board", "then the board is probably faulty");
line(s, 8.7, fy + 0.3, 9.3, 1.97, { width: 1.5 });
line(s, 8.7, fy + 0.7, 9.3, 3.62, { width: 1.5 });
box(s, 3.2, 4.6, 6.9, 1.25, "An LLM reads the readings of all boards",
  "It names the most likely cause, or says \"unknown\", and explains why in one or two sentences", { headSize: 16, fontSize: 14 });
line(s, 7.4, fy + fh, 7.4, 4.6, { width: 1.25, dash: "dash" });
label(s, "Our research question: is the LLM better at naming the cause than a simple hand-written rule?", 0.5, 6.2, 12.3, 0.5, { fontSize: 16, bold: true });
s.addNotes(notes([
  "WHAT THIS MEANS: Instead of deciding at once, the system holds the odd reading and waits for three more readings, which is 6 seconds. If other boards start to sense something too, the odd board was right: a person moved into their reach. If only that board keeps disagreeing, it is probably faulty. An LLM then reads the numbers and explains the most likely cause in words. The question we test is whether the LLM does this better than a simple rule.",
  "SAY: \"The idea is: do not act on the odd reading at once. Hold it. Wait six seconds. If the other boards start to agree, it was a real person. If not, the board is probably faulty. Then an LLM reads the numbers and explains what most likely happened. Our question is whether the LLM does this better than a simple rule.\"",
]));

// =============================================================== 5. What is known
s = pres.addSlide();
title(s, "What other researchers already know");
bullets(s, [
  { text: "Comparing a sensor with its neighbours to find faults is about 20 years old (Krishnamachari and Iyengar, 2004)." },
  { text: "  Its known weak spot: an event that only one sensor can sense. In our small room that is the normal case." },
  { text: "Waiting for more data before deciding is also a standard idea." },
  { text: "Published studies find that LLMs are weak at spotting faults in sensor numbers. Simple statistics do as well or better." },
  { text: "  The usual advice in those studies: let simple rules detect, and let the LLM explain." },
  { text: "What we did not find: a published test of an LLM explaining one board's odd reading on live, low-cost Wi-Fi sensing hardware, compared with a simple rule.", bold: true },
]);
s.addNotes(notes([
  "WHAT THIS MEANS: The basic logic is not new. Sensor network researchers have compared neighbours since the 2000s. Their method has a known weak spot: an event that only one sensor can sense, which in a small room happens all the time. LLM studies show LLMs are not good at spotting faults by themselves. What we did not find is someone testing an LLM for this exact job on real cheap hardware against a simple rule. Our search was limited, so say 'not found', not 'never done'.",
  "SAY: \"The core logic is not new. Comparing neighbours is twenty years old, and its weak spot is exactly our case. Studies also say LLMs are poor at detecting faults directly. What we did not find is a fair test of an LLM explaining a disagreeing sensor on live cheap hardware. That is what we did.\"",
]));

// =============================================================== 6. Setup
s = pres.addSlide();
title(s, "The setup: one room, one router, four boards, one Seed");
s.addShape(pres.shapes.RECTANGLE, { x: 0.6, y: 1.5, w: 6.6, h: 5.5, fill: { color: "FFFFFF" }, line: { color: BLACK, width: 2.5 } });
label(s, "Living room", 0.72, 1.57, 1.5, 0.3, { italic: true, fontSize: 12 });
const RO = { x: 3.2, y: 4.1 };
const NXY = [["Node 1", 6.4, 4.35], ["Node 2/3", 1.3, 3.3], ["Node 3/2", 6.1, 2.05], ["Node 4 (antenna broke)", 3.35, 2.95]];
NXY.forEach(([n, x, y]) => line(s, RO.x, RO.y, x, y, { dash: "dash", arrow: false, width: 1 }));
NXY.forEach(([n, x, y], i) => box(s, x - (i === 3 ? 1.05 : 0.6), y - 0.25, i === 3 ? 2.1 : 1.2, 0.5, n, null,
  { headSize: 11, fill: i === 3 ? GREY : "FFFFFF" }));
box(s, RO.x - 0.65, RO.y - 0.28, 1.3, 0.56, "Router", null, { headSize: 13, shape: pres.shapes.OVAL });
box(s, 3.3, 5.4, 2.3, 0.5, "Laptop table", null, { headSize: 12 });
box(s, 3.1, 6.1, 2.7, 0.5, "Couch (person sits here)", null, { headSize: 12 });
table(s, [
  [H("Item"), H("Its job")],
  ["Home Wi-Fi router", "Sends Wi-Fi signal through the room all the time"],
  ["4 ESP32-S3 boards (about $9 each)", "Each one measures how the router's signal arrives at it, and sends the measurements on"],
  ["Cognitum Seed (small computer)", "Receives the measurements, decides \"empty\" or \"occupied\" every 2 seconds, saves the decision"],
  ["Laptop", "Records what really happened (my key presses), runs the LLM, re-checks the Seed's saved decisions"],
], { x: 7.5, y: 1.5, w: 5.4, colW: [2.1, 3.3], fontSize: 12, rowH: 0.7 });
bullets(s, [
  { text: "Dashed lines: the path of the signal from the router to each board." },
  { text: "A person changes the signal only on the paths near them. So one board can sense a person while another senses nothing." },
], { x: 7.5, y: 5.35, w: 5.4, h: 1.8, fontSize: 14, gap: 6 });
s.addNotes(notes([
  "WHAT THIS SHOWS: The real room. The router is near the middle. The four boards are around it. Each board measures how the router's signal reaches it. The dashed lines are those signal paths. A person changes the signal on the paths they are close to, so a person can be sensed by one board and missed by another. Node 4 (grey) lost its antenna during the work, so it became a real example of a faulty board. The two boards labelled 2/3 need to be checked against the board labels.",
  "SAY: \"This is the room. A normal home router in the middle, four small boards around it, and me on the couch. Each board measures how the router's signal arrives. A person changes the signal on the paths near them. The Seed collects everything and decides. The laptop records what really happened and checks the Seed afterwards.\"",
]));

// =============================================================== 7. Five numbers
s = pres.addSlide();
title(s, "One reading = five numbers per board, every 2 seconds");
table(s, [
  [H("Number"), H("What it measures"), H("Typical values in our room")],
  ["p", "Occupancy score, 0 to 1. Above 0.5 means \"a person is near me\"", "Empty room: 0.01 to 0.1. Person nearby: 0.6 to 1.0"],
  ["shift", "How different the signal is from the empty-room signal", "Empty room: 10 to 25. Person nearby: 70 to 500"],
  ["motion", "How much the signal changes from one moment to the next", "Nobody moving: about 40. Walking: 60 to 400"],
  ["rssi", "How strongly the board hears the router (in dBm, closer to 0 is stronger)", "Healthy board: -26 to -60. Board with no antenna: -77 to -84"],
  ["frames", "How many measurements of the router arrived in the 2 seconds", "Healthy board: 20 to 60. Dead board: 0"],
], { x: 0.6, y: 1.5, w: 12.1, colW: [1.2, 5.7, 5.2], fontSize: 14, rowH: 0.5 });
label(s, "Where does p come from? Calibration.", 0.6, 4.65, 12.1, 0.4, { fontSize: 16, bold: true });
bullets(s, [
  { text: "Before a session the room is left empty for 2 minutes. Each board records its normal empty-room shift. This is called calibration." },
  { text: "Real example: node 1's normal empty-room shift was 8.4. Its threshold is set to twice that: 16.8." },
  { text: "A shift at the threshold gives p = 0.5. A bigger shift gives p closer to 1. A smaller shift gives p closer to 0." },
], { x: 0.7, y: 5.1, w: 12.0, h: 2.1, fontSize: 15, gap: 6 });
s.addNotes(notes([
  "WHAT THIS MEANS: Every 2 seconds the system works out five numbers for each board. That set of five numbers is what we call one reading. The main number is p, a score from 0 to 1 for 'a person is near this board'. Shift says how different the signal is from an empty room. Motion says how fast it is changing. Rssi is signal strength. Frames is how much data arrived.",
  "To compute p, each board first needs to know what the empty room looks like. So before each session the room is left empty for 2 minutes and each board records its normal level. That is calibration. The threshold is twice the normal level. A shift above the threshold means p above 0.5.",
  "SAY: \"Every two seconds, each board gives five numbers. The key one is p, the occupancy score. To get p, each board first records the empty room for two minutes. After that, the more the signal differs from the empty room, the higher p goes.\"",
]));

// =============================================================== 8. A real line decoded
s = pres.addSlide();
title(s, "A real output line from the Seed, explained piece by piece");
label(s, "The Seed printed this line while I was sitting on the couch:", 0.6, 1.45, 12.1, 0.35, { fontSize: 15 });
box(s, 0.6, 1.85, 12.1, 0.65, null,
  "#  79 w 150  D=occupied C=occupied  n1:1.00  n2:0.98  n3:0.99  excluded {'4': 'not calibrated'}  rejected {'bad_mac': 1}",
  { fontSize: 13, align: "left" });
table(s, [
  [H("Piece of the line"), H("What it means")],
  ["# 79", "This is saved decision number 79 of this session."],
  ["w 150", "The Seed's own counter of 2-second time slots."],
  ["n1:1.00  n2:0.98  n3:0.99", "The score p of nodes 1, 2 and 3. All three are near 1, so all three sense a person."],
  ["C=occupied", "Decision by the simple method: the average of the boards' scores is high, so \"occupied\"."],
  ["D=occupied", "Decision by the stricter method: same, but it also needs at least 2 working boards, and no single board may decide alone. This is the decision we use."],
  ["excluded {'4': 'not calibrated'}", "Node 4 was left out. With its antenna broken it received too little signal to calibrate."],
  ["rejected {'bad_mac': 1}", "One packet was thrown away in these 2 seconds because its signature was wrong. It was one of our own test attacks (explained on the next slides)."],
], { x: 0.6, y: 2.7, w: 12.1, colW: [3.4, 8.7], fontSize: 13, rowH: 0.5 });
s.addNotes(notes([
  "WHAT THIS SHOWS: One real line printed by the Seed during the last session, taken apart. The line number, the Seed's time counter, the score p of each working board, two decisions (a simple one called C and a stricter one called D), the board that was left out, and the count of rejected packets. D is the decision we report. It refuses to decide on one board alone.",
  "The last piece, 'rejected bad_mac 1', means one packet failed the signature check. We will see on the attack slides that this was one of our own test attacks.",
  "SAY: \"This is a real line from the Seed. Reading left to right: decision number 79, the scores of boards one to three, all close to one, so the decision is occupied. Board four is left out because its antenna is broken. And one packet was rejected, which I will come back to.\"",
]));

// =============================================================== 9. Routine
s = pres.addSlide();
title(s, "How we recorded: one fixed routine, with the truth marked");
table(s, [
  [H("Step"), H("What I did"), H("How long"), H("True label")],
  ["1", "Left the room and closed the door", "60 to 100 s", "empty"],
  ["2", "Came in and sat still on the couch", "60 s", "still"],
  ["3", "Left the room", "60 s", "empty"],
  ["4", "Came in and sat still at a second spot", "60 s", "still"],
  ["5", "Left the room", "60 s", "empty"],
  ["6", "Came in and walked around", "60 s", "moving"],
  ["7", "Left the room", "60 s", "empty"],
], { x: 0.6, y: 1.5, w: 7.0, colW: [0.8, 3.6, 1.3, 1.3], fontSize: 13, rowH: 0.42 });
bullets(s, [
  { text: "How the truth is recorded", bold: true, nobullet: true, gap: 4 },
  { text: "At every change I pressed a key on the laptop: one key when I went through the door, one when I had sat down, one when I started walking." },
  { text: "The program saves the time of each key press." },
  { text: "So every 2-second reading gets a true label: empty, still, or moving.", bold: true },
  { text: "The boards and the methods never see these labels. We use them only afterwards, to check who was right." },
], { x: 7.9, y: 1.5, w: 5.0, h: 5.4, fontSize: 15, gap: 8 });
label(s, "\"Session\" = one run of this whole routine, recorded from start to end. We recorded four sessions.", 0.6, 5.1, 7.0, 0.7, { fontSize: 14, bold: true });
s.addNotes(notes([
  "WHAT THIS MEANS: To judge any method we must know what really happened at every moment. So every session followed the same routine: out, sit on the couch, out, sit at a second spot, out, walk, out. At each change I pressed a key, and the program saved the time. That gives a true label for every 2-second reading: empty, still or moving. The methods never see these labels.",
  "SAY: \"To know who is right, we need the truth. So every session used the same routine: out, sit on the couch, out, sit somewhere else, out, walk, out. I pressed a key at every change. That gives us the true label for every two seconds.\"",
]));

// =============================================================== 10. Sessions
s = pres.addSlide();
title(s, "The four sessions we recorded");
table(s, [
  [H("Session"), H("Length"), H("Packets"), H("Who received the data"), H("State of node 4"), H("What was special")],
  ["Session 1", "6.3 min", "75,627", "Laptop", "Working", "First test. We unplugged node 4 on purpose for 40 seconds, to see the system notice."],
  ["Session 2", "9.9 min", "121,746", "Laptop", "Antenna loose", "Node 4's readings slowly rose with nobody there. This slow rise is called drift."],
  ["Session 3", "9.9 min", "112,951", "Laptop", "Antenna broken off", "First session with protected (signed) packets, and with our attacker program running."],
  ["Session 4", "12.4 min", "111,522", "Cognitum Seed", "Antenna broken off", "The complete system on the Seed: signed packets, attacker program, and the Seed deciding by itself."],
], { x: 0.6, y: 1.5, w: 12.1, colW: [1.2, 1.0, 1.1, 1.6, 1.7, 5.5], fontSize: 13, rowH: 0.75 });
bullets(s, [
  { text: "Packet = one message from a board to the receiver, carrying one measurement of the router's signal." },
  { text: "Total: about 39 minutes and about 420,000 packets. One room, one person (me)." },
  { text: "Node 4 broke during the work. We kept it, because it is a real faulty board we did not have to fake.", bold: true },
  { text: "\"Signed packets\" and \"attacker program\" are explained on the next three slides." },
], { x: 0.7, y: 5.5, w: 12.0, h: 1.8, fontSize: 14, gap: 5 });
s.addNotes(notes([
  "WHAT THIS MEANS: We ran the routine four times. In sessions 1 to 3 the laptop received the boards' data. In session 4 the Seed received it and did everything by itself. Node 4 went from working, to a loose antenna, to no antenna. That was an accident, but it gave us a real faulty board. From session 3 onward the packets were protected by signing, and we ran an attacker program against the system. Those two things are explained next.",
  "In the files, the sessions are called placement1, interleave1, live1 and seed1.",
  "SAY: \"We recorded four sessions, about 39 minutes in total. In the first three the laptop received the data. In the fourth the Seed did everything. One board, node four, lost its antenna along the way, which gave us a real faulty board to study.\"",
]));

// =============================================================== 11. Signing
s = pres.addSlide();
title(s, "Protecting the data: every packet is signed");
const sx = [0.5, 3.05, 5.6, 8.15, 10.7], sw = 2.15, sy = 1.5, sh = 1.6;
[["1. Seed sends a challenge", "a new random number, every 2 seconds, to all boards"],
 ["2. Board signs each packet", "it adds the challenge and a signature made with its secret key"],
 ["3. Seed checks each packet", "right signature? latest challenge? on time? not seen before?"],
 ["4. Seed saves its decision", "it signs each decision and links it to the one before"],
 ["5. Laptop re-checks later", "a changed or missing decision breaks the chain and is found"]]
  .forEach(([h, b], i) => { box(s, sx[i], sy, sw, sh, h, b, { headSize: 13, fontSize: 12 });
    if (i < 4) line(s, sx[i] + sw, sy + sh / 2, sx[i + 1], sy + sh / 2, { width: 1.5 }); });
table(s, [
  [H("Word"), H("What it means")],
  ["Secret key", "A long random number stored on one board and on the Seed. Nobody else knows it. Each board has its own."],
  ["Signature", "A short code computed from the packet's content and the secret key. Without the key, nobody can compute the right code."],
  ["Challenge", "A random number the Seed sends out every 2 seconds. A packet must carry the newest one. This proves the packet is fresh, not a recording."],
], { x: 0.6, y: 3.35, w: 12.1, colW: [1.7, 10.4], fontSize: 13, rowH: 0.55 });
bullets(s, [
  { text: "Why we did this: the board software we started from (an open-source project called RuView) sends data with no protection. Anyone on the same Wi-Fi could send fake readings to the Seed." },
  { text: "We changed the board software so that every packet is signed." },
], { x: 0.7, y: 5.75, w: 12.0, h: 1.5, fontSize: 15, gap: 6 });
s.addNotes(notes([
  "WHAT THIS MEANS: Before we can reason about odd readings, we must know the data really comes from our boards. The original software sends data unprotected. We changed it. Each board has its own secret key and adds a short code, a signature, to every packet. The Seed sends a new random number, a challenge, every 2 seconds, and each packet must carry the latest one. So a changed packet has a wrong signature, an old packet has an old challenge, and a copied packet is seen twice. All three are rejected. The Seed also signs every decision and links it to the previous one, so nobody can edit the history later without being noticed.",
  "SAY: \"First, security. The original software sends everything unprotected. We changed it so every board signs every packet with its own secret key, and includes a fresh random number from the Seed. A changed, old, or copied packet is rejected. The Seed also signs each decision, and the laptop can check the whole history later.\"",
]));

// =============================================================== 12. Attacks
s = pres.addSlide();
title(s, "We attacked our own system: 342 bad packets sent, 0 accepted");
label(s, "During sessions 3 and 4, a second program on the laptop played the attacker. It listened to the real packets from the boards and sent five kinds of bad packets to the receiver.",
  0.6, 1.4, 12.1, 0.7, { fontSize: 15 });
table(s, [
  [H("Attack"), H("What the attacker does"), H("Why the receiver rejects it"), H("Sent in session 3"), H("Sent in session 4"), H("Accepted")],
  ["Modify", "Changes one byte of a real packet", "The signature no longer fits the content", "39", "30", "0"],
  ["Forge", "Writes its own packet and signs it with a made-up key", "The signature was not made with the board's key", "39", "29", "0"],
  ["Duplicate", "Sends a real packet a second time", "That packet's number was already seen", "39", "29", "0"],
  ["Replay", "Records a real packet and sends it 6 seconds later", "It carries an old challenge, so it is too late", "39", "30", "0"],
  ["Delay", "Holds a real packet back for 4 seconds", "It arrives after its 2-second time limit", "39", "29", "0"],
  [B("Total"), B(""), B(""), B("195"), B("147"), B("0")],
], { x: 0.6, y: 2.2, w: 12.1, colW: [1.2, 3.6, 3.7, 1.25, 1.25, 1.1], fontSize: 13, rowH: 0.52 });
bullets(s, [
  { text: "195 + 147 = 342 bad packets in total. \"Accepted\" would mean the receiver used the bad packet as if it were real data. That happened 0 times.", bold: true },
  { text: "In session 3 the receiver was the laptop. In session 4 it was the Seed." },
], { x: 0.7, y: 6.2, w: 12.0, h: 1.1, fontSize: 14, gap: 4 });
s.addNotes(notes([
  "WHAT THIS MEANS: To test the protection we attacked it ourselves. During sessions 3 and 4 a second program acted as an attacker on the same Wi-Fi. It captured real packets and sent five kinds of bad ones. The table says, for each kind, what the attacker does and why the receiver throws the packet away. In total 342 bad packets were sent and none was accepted.",
  "SAY: \"We then attacked our own system. A second program sent five kinds of bad packets: changed ones, forged ones, copies, old recordings, and delayed ones. 342 in total across two sessions. None was accepted.\"",
]));

// =============================================================== 13. One attack traced + other checks
s = pres.addSlide();
title(s, "One attack followed from start to end, and three more checks");
label(s, "One real attack from session 4:", 0.6, 1.45, 6.0, 0.35, { fontSize: 15, bold: true });
table(s, [
  [H("Where"), H("What it says"), H("Meaning")],
  ["Attacker's log", "1796704992.846, modify", "At clock time ...4992.8 seconds the attacker sent one modified packet."],
  ["Seed's saved decision number 79", "covers 1796704991.4 to 1796704993.4\n\"rejected\": {\"bad_mac\": 1}", "In exactly those 2 seconds the Seed threw away one packet with a wrong signature. (\"bad_mac\" is the Seed's name for a wrong signature.)"],
], { x: 0.6, y: 1.85, w: 12.1, colW: [2.6, 4.2, 5.3], fontSize: 13, rowH: 0.48 });
label(s, "The two match: the attack falls inside those 2 seconds, and the Seed counted exactly one wrong signature. This is the same line we took apart on slide 8.",
  0.6, 3.58, 12.1, 0.5, { fontSize: 14 });
table(s, [
  [H("Check"), H("What we did"), H("Result")],
  ["Are real packets rejected by mistake?", "Counted rejected real packets in session 4", "80 of 90,261 (0.09%). All arrived after the 2-second time limit."],
  ["Can saved decisions be changed later?", "On a copy, we edited one decision from \"empty\" to \"occupied\", deleted one, and cut off the last 10. Then ran our checking program on the laptop.", "The checking program reported every one of these changes."],
  ["Does a valid signature mean the board works?", "Looked at node 4 after its antenna broke", "No. Its packets were correctly signed and accepted, but it could not sense anything."],
], { x: 0.6, y: 4.15, w: 12.1, colW: [3.3, 4.9, 3.9], fontSize: 13, rowH: 0.5 });
s.addNotes(notes([
  "WHAT THIS SHOWS: The top table follows one real attack. The attacker's log says it sent a modified packet at a certain clock time. The Seed's saved decision number 79 covers the 2 seconds around that time, and it says one packet was rejected for a wrong signature. So we can see the same attack from both sides. The long numbers are clock times in seconds.",
  "The bottom table has three more checks. First, real packets are almost never rejected by mistake: 80 out of 90,261. Second, if someone changes the saved decisions afterwards, our checking program notices. Third, and most important for the rest of the talk: signing proves who sent the data and that it is fresh. It does not prove the board can still sense. Node 4 had no antenna and still passed every security check.",
  "SAY: \"Here is one attack seen from both sides. The attacker's log says a modified packet was sent. The Seed's record for those two seconds says one packet with a wrong signature was rejected. Three more checks: real packets are almost never rejected, changed records are detected, but a valid signature does not mean the board works. The board with no antenna still sent perfectly signed data. That is why we need the next part.\"",
]));

// =============================================================== 14. Six causes
s = pres.addSlide();
title(s, "Why can a reading be odd? Six possible causes");
table(s, [
  [H("Cause"), H("What it means"), H("Is the board OK?"), H("Example from our room")],
  ["Real person", "The board is right. A person is near it, and the other boards cannot sense them yet.", "Yes", "I sat at the second spot. Mainly one board sensed me."],
  ["Not in view", "The board senses nothing because the person is too far from its signal path.", "Yes", "I sat on the couch. A board on the far side stayed near p = 0."],
  ["Brief noise", "A short false reading that goes away by itself.", "Yes", "Empty room: one reading of p = 0.72, then back to 0.09."],
  ["Faulty hardware", "The board itself has a problem.", "No", "Node 4 with a loose antenna, then with no antenna."],
  ["Stuck or replayed", "The board keeps sending the same old reading again and again.", "No", "We could not cause this for real, so we built it from real data (slide 16)."],
  ["False report", "The board looks healthy but reports something untrue.", "No", "Also built from real data: a board reports \"empty\" while a person is next to it."],
], { x: 0.6, y: 1.5, w: 12.1, colW: [1.9, 4.6, 1.3, 4.3], fontSize: 13, rowH: 0.68 });
bullets(s, [
  { text: "For every odd reading, each method must pick one of these six causes. It may also answer \"unknown\"." },
  { text: "The first three mean \"do not blame the board\". The last three mean \"do not trust this board\"." },
], { x: 0.7, y: 6.35, w: 12.0, h: 1.0, fontSize: 14, gap: 4 });
s.addNotes(notes([
  "WHAT THIS MEANS: These are the six answers a method can give for an odd reading. The first three are harmless: the board is fine. The last three mean something is wrong with the board or its data. Four of them happened for real in our room. The last two, a frozen board and a board giving a false report, we could not cause safely in real life, so we built those test cases from copies of real recordings. That is explained two slides later.",
  "SAY: \"We sorted the possible causes into six groups. Three are harmless: a real person, a person out of reach, or brief noise. Three mean trouble: broken hardware, frozen data, or a false report. For every odd reading, each method has to pick one of these.\"",
]));

// =============================================================== 15. Building a test case
s = pres.addSlide();
title(s, "How one test case is made from the recordings");
const by = 1.5, bh = 2.35, bw = 3.85, bg = 0.28;
[["Step 1. Find the odd readings", "A program checks every reading of every board. It flags a board when:\n(a) it is the only board with p above 0.5, or\n(b) its p is below 0.15 while two or more other boards are above 0.5, or\n(c) it has no usable data, or its rssi is weaker than -70."],
 ["Step 2. Cut out 12 seconds", "Around each flagged reading we keep 6 readings of all boards:\nt-2 and t-1 (the two before),\nt0 (the flagged reading),\nt+1, t+2, t+3 (the three after).\nThe three after are the \"wait\" in hold-and-wait."],
 ["Step 3. Write down the true cause", "We know it from two things that do not depend on any method:\nmy key presses (was a person in the room?) and\nour notes on the boards (was this board broken at that time?)."]]
  .forEach(([h, b], i) => { box(s, 0.5 + i * (bw + bg), by, bw, bh, h, b, { headSize: 14, fontSize: 12, align: "left", valign: "top", margin: 8 });
    if (i < 2) line(s, 0.5 + i * (bw + bg) + bw, by + bh / 2, 0.5 + (i + 1) * (bw + bg), by + bh / 2, { width: 1.5 }); });
table(s, [
  [H("What the program flagged"), H("What we knew"), H("True cause we wrote down")],
  ["Board alone above 0.5", "Key presses say a person was in the room", "Real person"],
  ["Board alone above 0.5", "Key presses say the room was empty", "Brief noise"],
  ["Board quiet while others are above 0.5", "Key presses say a person was in the room", "Not in view"],
  ["Any flag on node 4", "Our notes: its antenna was loose or broken", "Faulty hardware"],
], { x: 0.6, y: 4.05, w: 12.1, colW: [4.0, 4.6, 3.5], fontSize: 13, rowH: 0.4 });
label(s, "One test case = 6 readings of all boards + the true cause. The methods get the readings. They never get the true cause.",
  0.6, 6.2, 12.1, 0.4, { fontSize: 15, bold: true });
label(s, "To avoid near-identical cases we kept at most one case per board every 10 seconds, and at most 12 per session for each cause.",
  0.6, 6.65, 12.1, 0.4, { fontSize: 13 });
s.addNotes(notes([
  "WHAT THIS MEANS: We turned the recordings into test cases in three steps. Step 1: a small program went through every reading and flagged a board when it was alone above 0.5, or quiet while others were active, or had no usable data or a very weak signal. Step 2: for each flag we cut out six readings of all boards: two before, the flagged one, three after. That is 12 seconds. Step 3: we wrote down the true cause. The table shows how. For example, if a board was alone above 0.5 and my key presses say I was in the room, the true cause is 'real person'. If the room was empty, it is 'brief noise'.",
  "The important point: the true cause comes from the key presses and our notes. It never comes from what a method answered.",
  "SAY: \"A test case is made in three steps. A program finds the odd readings. We cut out twelve seconds around each one. And we write down the true cause, using my key presses and what we knew about the boards. The methods see the readings, never the true cause.\"",
]));

// =============================================================== 16. Real vs created
s = pres.addSlide();
title(s, "Two kinds of test case: real and created");
box(s, 0.6, 1.5, 5.9, 1.75, "Real case (106 of them)",
  "The 6 readings are exactly as the boards recorded them. Nothing was changed. The odd reading happened by itself in our room.",
  { headSize: 16, fontSize: 14, align: "left", valign: "top", margin: 10 });
box(s, 6.8, 1.5, 5.9, 1.75, "Created case (40 of them)",
  "We took a copy of 6 real readings and changed the numbers of ONE healthy board, to imitate a fault. The other boards' numbers stay real. The original recordings were never changed.",
  { headSize: 16, fontSize: 14, align: "left", valign: "top", margin: 10 });
label(s, "Why create any? Some faults cannot be produced on demand. We cannot make a board freeze, or make it lie, at a chosen moment.", 0.6, 3.4, 12.1, 0.4, { fontSize: 15, bold: true });
table(s, [
  [H("Fault we imitated"), H("How many"), H("Exactly what we changed on that one board")],
  ["Stuck or replayed", "18", "Picked one old reading of that board (with p above 0.6) and put that same reading in all 6 places."],
  ["False report", "12", "Chose a moment when a person was there and the board sensed them (p above 0.5). Replaced its 6 readings with 6 of its own readings from when the room was empty."],
  ["Faulty hardware (drift)", "10", "Chose a moment when the room was empty. Made the board's shift, motion and p grow a little more in each of the 6 readings, like node 4 did when its antenna was loose."],
], { x: 0.6, y: 3.95, w: 12.1, colW: [2.5, 1.2, 8.4], fontSize: 13, rowH: 0.72 });
label(s, "Created cases come from sessions 1 to 3 only. Session 4 (on the Seed) has only real cases.", 0.6, 6.85, 12.1, 0.4, { fontSize: 14 });
s.addNotes(notes([
  "WHAT THIS MEANS: This slide explains the word 'created'. A real case is untouched: the readings are exactly what the boards recorded. A created case starts from real readings too, but we changed the numbers of one healthy board on purpose, to imitate a fault that we cannot make happen on demand. We imitated three faults. For 'stuck' we repeated one old reading six times. For 'false report' we took a board that was truly sensing a person and replaced its readings with empty-room readings from the same board. For 'drift' we made the numbers grow step by step. Everything else in the case stays real.",
  "Why this is honest: we say clearly which cases are created, and session 4 contains none.",
  "SAY: \"There are two kinds of test case. A real case is exactly what the boards recorded. A created case is real data where we changed one board's numbers to imitate a fault we could not cause on demand, such as a frozen board or a board that lies. 106 cases are real, 40 are created.\"",
]));

// =============================================================== 17. A created case example
s = pres.addSlide();
title(s, "Example of a created case: a \"stuck\" board");
label(s, "From session 1, empty room. We made node 1 repeat one of its old readings. Node 2 is shown next to it, unchanged, for comparison.", 0.6, 1.4, 12.1, 0.4, { fontSize: 15 });
table(s, [
  [H("Reading"), H("Node 1: p"), H("Node 1: shift"), H("Node 1: motion"), H("Node 2: p"), H("Node 2: shift"), H("Node 2: motion")],
  ["t-2", "0.807", "82.7", "39.3", "0.008", "19.4", "45.5"],
  ["t-1", "0.807", "82.7", "39.3", "0.007", "18.6", "264.4"],
  ["t0", "0.807", "82.7", "39.3", "0.004", "16.1", "45.8"],
  ["t+1", "0.807", "82.7", "39.3", "0.044", "30.0", "54.9"],
  ["t+2", "0.807", "82.7", "39.3", "0.036", "28.5", "40.1"],
  ["t+3", "0.807", "82.7", "39.3", "0.078", "35.0", "42.6"],
], { x: 0.6, y: 1.95, w: 12.1, colW: [1.3, 1.8, 1.8, 1.8, 1.8, 1.8, 1.8], fontSize: 14, rowH: 0.42 });
label(s, "Node 1 (changed by us)", 1.9, 4.95, 5.4, 0.35, { fontSize: 13, bold: true, align: "center" });
label(s, "Node 2 (real, untouched)", 7.3, 4.95, 5.4, 0.35, { fontSize: 13, bold: true, align: "center" });
bullets(s, [
  { text: "A live board never repeats its numbers exactly. Node 2's numbers change a little every time. Node 1's do not change at all." },
  { text: "True cause of this case: stuck or replayed." },
  { text: "The rule and the LLM both answered \"stuck or replayed\". The LLM wrote: \"Node C reports identical values across all three windows, while every other node's readings vary from window to window.\" (C was its letter for node 1.)" },
], { x: 0.7, y: 5.4, w: 12.0, h: 1.9, fontSize: 14, gap: 5 });
s.addNotes(notes([
  "WHAT THIS SHOWS: One created case, so the audience can see what 'created' looks like. It comes from session 1 with the room empty. We took one old reading of node 1 where p was 0.807 and put it in all six places. Node 2 is real and untouched: its numbers move a little from reading to reading, as a live board's numbers always do. A frozen board is easy to spot because nothing moves. Both the rule and the LLM got all 18 such cases right.",
  "SAY: \"Here is what a created case looks like. We made node one repeat the same reading six times. Next to it, node two is real: its numbers change slightly every time. A frozen board is easy to spot, and both the rule and the LLM caught it.\"",
]));

// =============================================================== 18. The 146 cases
s = pres.addSlide();
title(s, "The full test set: 146 test cases");
table(s, [
  [H("True cause"), H("Real cases"), H("Created cases"), H("Total")],
  ["Real person", "28", "0", "28"],
  ["Not in view", "29", "0", "29"],
  ["Brief noise", "16", "0", "16"],
  ["Faulty hardware", "33", "10", "43"],
  ["Stuck or replayed", "0", "18", "18"],
  ["False report", "0", "12", "12"],
  [B("Total"), B("106"), B("40"), B("146")],
], { x: 0.6, y: 1.5, w: 6.4, colW: [2.5, 1.3, 1.5, 1.1], fontSize: 14, rowH: 0.45 });
table(s, [
  [H("Session"), H("Test cases")],
  ["Session 1", "43"], ["Session 2", "46"], ["Session 3", "25"], ["Session 4 (Seed, real only)", "32"],
  [B("Total"), B("146")],
], { x: 0.6, y: 5.3, w: 6.4, colW: [4.0, 2.4], fontSize: 13, rowH: 0.34 });
bullets(s, [
  { text: "How to read the table", bold: true, nobullet: true, gap: 4 },
  { text: "\"True cause\" is what really happened, known from the key presses and our notes." },
  { text: "\"Real cases\": readings exactly as recorded." },
  { text: "\"Created cases\": one board's readings changed by us to imitate a fault (previous two slides)." },
  { text: "Example: of the 43 faulty hardware cases, 33 are node 4 with its real antenna problem, and 10 are the drift we imitated." },
  { text: "73 cases have a board that is fine (first three rows). 73 have a board with a problem (last three rows).", bold: true },
], { x: 7.3, y: 1.5, w: 5.6, h: 5.6, fontSize: 15, gap: 8 });
s.addNotes(notes([
  "WHAT THIS MEANS: The whole test set. Each row is a true cause. The columns say how many of those cases are untouched recordings and how many we created. 106 are real and 40 are created. By chance the set is balanced: 28 plus 29 plus 16 makes 73 cases where the board is fine, and 43 plus 18 plus 12 makes 73 cases where the board has a problem. The small table shows how many cases come from each session.",
  "SAY: \"In total we have 146 test cases. 106 are real recordings, 40 are created. Half of them, 73, are cases where the flagged board is actually fine. The other 73 are cases where it really has a problem.\"",
]));

// =============================================================== 19. Three methods
s = pres.addSlide();
title(s, "The three methods we compared");
label(s, "All three get the same input: one test case, meaning the five numbers (p, shift, motion, rssi, frames) of every board for the 6 readings. All three must answer the same question: which of the six causes is it?",
  0.6, 1.35, 12.1, 0.7, { fontSize: 14, bold: true });
const mw = 3.9, mg = 0.2, my = 2.15, mh = 4.1;
box(s, 0.6, my, mw, mh, "1. Majority vote",
  "The classic method from large sensor networks.\n\nIt looks only at the flagged reading (t0). It never waits.\n\nIf the flagged board is the only one saying \"person\", or the only one saying \"nobody\", or it has no data:\nanswer \"faulty hardware\".\n\nOtherwise: answer \"unknown\".",
  { headSize: 16, fontSize: 13, valign: "top", align: "left", margin: 10 });
box(s, 0.6 + mw + mg, my, mw, mh, "2. Hold-and-wait rule (ours, no AI)",
  "Step 1, at t0: no data, fewer than 10 frames, or rssi weaker than -70: \"faulty hardware\".\nStep 2: exactly the same numbers twice in a row: \"stuck or replayed\".\nStep 3: wait for t+1, t+2, t+3. Then, if the board was alone above 0.5:\n  another board goes above 0.5: \"real person\"\n  the board drops back to 0.5 or less: \"brief noise\"\n  neither: \"faulty hardware\"\nIf the board was quiet while others were above 0.5: \"not in view\".",
  { headSize: 16, fontSize: 13, valign: "top", align: "left", margin: 10 });
box(s, 0.6 + 2 * (mw + mg), my, mw, mh, "3. LLM agent (Claude Sonnet 5.5)",
  "It gets a written description of the five numbers and the six causes, then the readings t-2, t-1, t0 as text.\n\nIt may answer at once, or say \"hold\". If it says \"hold\" it also gets t+1, t+2, t+3 and must then answer.\n\nIts answer must contain: one cause or \"unknown\", how sure it is (0 to 1), the numbers it relied on, and one or two sentences of explanation.",
  { headSize: 16, fontSize: 13, valign: "top", align: "left", margin: 10 });
label(s, "\"The rule\" in the following slides always means method 2. \"The LLM\" always means method 3.", 0.6, 6.4, 12.1, 0.4, { fontSize: 15, bold: true });
s.addNotes(notes([
  "WHAT THIS MEANS: Three methods, all given exactly the same numbers and the same question. Majority vote is the old classic: the odd one out is faulty, decided at once. The hold-and-wait rule is our own hand-written version of the idea: two quick checks for an obviously dead or frozen board, then wait 6 seconds and see what the other boards do. The LLM gets the same numbers as text. It can answer at once or ask to 'hold' and see the next three readings, which is exactly the hold idea. It must name one cause, say how sure it is, list the numbers it used, and explain briefly.",
  "SAY: \"We compared three methods on the same numbers. Majority vote: the odd one out is faulty, decided at once. Our hold-and-wait rule: two quick checks, then wait six seconds and see who joins. And the LLM: it reads the same numbers, can ask to hold, and must name a cause and explain it. From here on, 'the rule' means method two and 'the LLM' means method three.\"",
]));

// =============================================================== 20. What the LLM sees
s = pres.addSlide();
title(s, "What the LLM actually receives, and what it sends back");
label(s, "1. We send this text (a real case from session 1). Letters instead of board numbers. The star marks the flagged board.", 0.6, 1.35, 12.1, 0.35, { fontSize: 14, bold: true });
box(s, 0.6, 1.72, 12.1, 1.3, null,
  "FLAGGED node: A\n" +
  "t-2: A*: p=0.771 shift=87.8 motion=48.6 rssi=-44.0 frames=43 | B: p=none shift=none motion=none rssi=none frames=0 | C: p=0.734 shift=74.6 motion=42.8 rssi=-44.0 frames=50 | D: p=0.169 shift=85.9 motion=292.4 rssi=-59.0 frames=70\n" +
  "t-1: A*: p=0.781 shift=89.1 motion=48.8 rssi=-45.0 frames=43 | B: p=none ... frames=0 | C: p=0.552 shift=61.0 motion=42.2 rssi=-56.0 frames=31 | D: p=0.274 shift=100.2 motion=282.9 rssi=-59.0 frames=70\n" +
  "t0: A*: p=0.624 shift=73.6 motion=64.9 rssi=-59.0 frames=36 | B: p=none ... frames=0 | C: p=0.437 shift=54.3 motion=43.4 rssi=-45.0 frames=44 | D: p=0.284 shift=101.4 motion=62.9 rssi=-59.0 frames=59\n" +
  "HOLD is allowed: you may answer now or reply with decision \"hold\" to see windows t+1..t+3.",
  { fontSize: 10, align: "left", valign: "top", margin: 6 });
label(s, "2. The LLM replied \"hold\". We sent the same text again with the readings t+1, t+2, t+3 added.", 0.6, 3.08, 12.1, 0.35, { fontSize: 14, bold: true });
label(s, "3. Its final answer:", 0.6, 3.42, 12.1, 0.35, { fontSize: 14, bold: true });
table(s, [
  [H("Part of the answer"), H("What the LLM wrote")],
  ["cause", "real_person"],
  ["node_faulty", "false (the flagged board is not faulty)"],
  ["confidence", "0.7 (how sure it is, on a scale from 0 to 1)"],
  ["evidence (numbers it relied on)", "A at t-2: p = 0.771.  C at t+3: p = 0.81.  B at t+3: shift = 488.7.  A at t+3: frames = 41."],
  ["explanation", "\"Node A's readings vary naturally from window to window ... Its p stays above 0.5 throughout, and node C ... agrees with it.\""],
], { x: 0.6, y: 3.8, w: 12.1, colW: [3.2, 8.9], fontSize: 12, rowH: 0.36 });
bullets(s, [
  { text: "Fairness: the letters are shuffled for every case, and the LLM gets no true labels, no file names and no tools. It cannot look anything up." },
  { text: "Checking: we compared every number in \"evidence\" with the data. In all 146 cases every cited number was really there." },
  { text: "The instruction text was written once, before we saw any result, and never changed." },
], { x: 0.7, y: 6.2, w: 12.0, h: 1.1, fontSize: 12, gap: 2 });
s.addNotes(notes([
  "WHAT THIS SHOWS: Exactly what goes into the LLM and what comes out, for one real case. The input is plain text: one line per reading, with the five numbers of each board. Boards are shown as letters A to D, shuffled differently for every case, so the LLM cannot learn that 'node 4 is the broken one'. The star marks the flagged board. 'Window' in this text is the same as a reading. Here the LLM first replied 'hold', so it received three more readings and then gave its final answer: the cause, whether the board is faulty, how sure it is, the numbers it relied on, and a short explanation.",
  "We checked every number the LLM cited against the real data. It never cited a number that was not there. And we wrote its instruction once and did not tune it afterwards, so we did not fit it to our test.",
  "SAY: \"This is exactly what the LLM gets: a few lines of numbers, with boards shown as letters so it cannot recognise them. Here it asked to hold, got three more readings, and then answered: real person, not faulty, seventy percent sure, with the numbers it used and a short explanation. We checked every number it cited.\"",
]));

// =============================================================== 21. Example 1
s = pres.addSlide();
title(s, "Example 1: a real person. The rule and the LLM were both right");
label(s, "Session 1. I was in the room. Node 2 was flagged because at t0 it was the only board with p above 0.5.", 0.6, 1.35, 12.1, 0.35, { fontSize: 15 });
exTable(s, ["Reading", "Node 2 (flagged)", "Node 1", "Node 3", "Node 4"], [
  ["t-2", "0.77", "0.73", "0.17", "none"], ["t-1", "0.78", "0.55", "0.27", "none"], ["t0", "0.62", "0.44", "0.28", "none"],
  ["t+1", "0.60", "0.76", "0.43", "1.00"], ["t+2", "0.71", "0.65", "0.50", "1.00"], ["t+3", "0.56", "0.81", "0.30", "1.00"],
], 0.6, 1.8, 6.3);
label(s, KEY, 0.6, 4.5, 6.3, 0.85, { fontSize: 11, italic: true });
label(s, "True cause: real person (my key presses say I was in the room).", 7.2, 1.8, 5.6, 0.4, { fontSize: 14, bold: true });
verdicts(s, [
  ["Majority vote", "\"Faulty hardware\". Node 2 is the odd one out at t0.", "Wrong"],
  ["The rule", "Waited. At t+1 node 1 rose to 0.76, so a second board agreed. \"Real person\".", "Right"],
  ["The LLM", "Said \"hold\", then \"real person\", 0.7 sure.", "Right"],
], 7.2, 2.25, 5.6);
box(s, 0.6, 5.45, 12.1, 1.75, "The LLM's explanation, in its own words:",
  "\"Node A's readings vary naturally from window to window, which does not look like frozen data. Its p stays above 0.5 throughout, and node C, which also stays near 0.5 or higher, agrees with it. Node B later reports a very strong shift (about 490), which also points to someone in the room.\"\nIn this case the LLM's letters were: A = node 2, C = node 1, B = node 4. \"Window\" is its word for a reading.",
  { align: "left", valign: "top", headSize: 13, fontSize: 12, margin: 8 });
s.addNotes(notes([
  "WHAT THIS SHOWS: A real case from session 1. Each row is one 2-second reading. The numbers are each board's score p. At the grey row (t0) node 2 was the only board above 0.5, so it was flagged. One reading later node 1 rose to 0.76: a second board joined. So the rule said 'real person', which is correct. The LLM asked to hold, saw the same thing, and also said 'real person'. Majority vote decided at t0, saw node 2 alone, and called it faulty, which is wrong. Node 4 shows 'none' at first because we had just plugged it back in.",
  "SAY: \"Here is a real case. At the grey row, node two is the only board above 0.5. One reading later, node one joins. So the rule says real person, correctly. The LLM asked to wait, then said the same, and you can read its reasoning at the bottom. Majority vote would have blamed node two.\"",
]));

// =============================================================== 22. Example 2
s = pres.addSlide();
title(s, "Example 2: brief noise. The LLM was right, the rule was wrong");
label(s, "Session 4 (on the Seed). The room was empty. Node 1 was flagged because at t0 it jumped to 0.72, alone.", 0.6, 1.35, 12.1, 0.35, { fontSize: 15 });
exTable(s, ["Reading", "Node 1 (flagged)", "Node 2", "Node 3"], [
  ["t-2", "0.30", "0.01", "0.65"], ["t-1", "0.07", "0.07", "0.23"], ["t0", "0.72", "0.08", "0.30"],
  ["t+1", "0.09", "0.11", "0.63"], ["t+2", "0.09", "0.09", "0.70"], ["t+3", "none", "0.11", "0.81"],
], 0.6, 1.8, 6.0);
label(s, KEY + " Node 4 is not shown: it had no antenna and no usable data.", 0.6, 4.5, 6.0, 0.95, { fontSize: 11, italic: true });
label(s, "True cause: brief noise (my key presses say nobody was in the room).", 6.9, 1.8, 5.9, 0.4, { fontSize: 14, bold: true });
verdicts(s, [
  ["Majority vote", "\"Faulty hardware\". Node 1 is the odd one out at t0.", "Wrong"],
  ["The rule", "Waited. At t+1 node 3 was at 0.63, above 0.5. It took that as a second board agreeing. \"Real person\".", "Wrong"],
  ["The LLM", "Said \"hold\", then \"brief noise\", 0.72 sure.", "Right"],
], 6.9, 2.25, 5.9);
label(s, "Why the rule failed: node 3 was giving false high readings of its own in the empty room (0.65, 0.63, 0.70, 0.81). Two false readings at the same time look like two boards agreeing. The rule made this mistake in 11 of the 16 brief noise cases.",
  6.9, 4.35, 5.9, 1.1, { fontSize: 12, bold: true });
box(s, 0.6, 5.6, 12.1, 1.5, "The LLM's explanation, in its own words:",
  "\"A crossed the occupancy threshold for only one window with no rise in motion, then returned to baseline, while its signal strength stayed steady.\"\nIn this case A = node 1. \"Crossed the occupancy threshold\" means p went above 0.5. \"Baseline\" means its normal low level.",
  { align: "left", valign: "top", headSize: 13, fontSize: 12, margin: 8 });
s.addNotes(notes([
  "WHAT THIS SHOWS: A real case from session 4, with the room empty. Node 1 jumped to 0.72 for a single reading and then went back to 0.09. That is brief noise. But node 3 was also giving false readings (0.63, 0.70, 0.81) at the same time. The rule waited, saw node 3 above 0.5, took it as a second board agreeing, and said 'real person'. Wrong. The LLM noticed node 1 was high for only one reading with no change in its motion number, and said 'brief noise'. Correct. This is the rule's typical weakness: two false readings that happen at the same time look like agreement.",
  "SAY: \"Here the room is empty. Node one jumps for one reading, then drops back. But node three happens to be giving false readings too. The rule sees two boards above 0.5 and says real person. The LLM notices the jump lasted one reading with no motion, and says noise. The LLM was right. The rule made this mistake in 11 of the 16 noise cases.\"",
]));

// =============================================================== 23. Example 3
s = pres.addSlide();
title(s, "Example 3: a quiet board. The rule was right, the LLM was wrong");
label(s, "Session 1. I sat still at the laptop. Node 3 was flagged because its p stayed below 0.15 while the other three boards were above 0.5.", 0.6, 1.35, 12.1, 0.35, { fontSize: 15 });
exTable(s, ["Reading", "Node 3 (flagged)", "Node 1", "Node 2", "Node 4"], [
  ["t-2", "0.15", "0.56", "0.70", "0.68"], ["t-1", "0.27", "0.59", "0.62", "0.64"], ["t0", "0.14", "0.62", "0.68", "0.68"],
  ["t+1", "0.30", "0.60", "0.68", "0.68"], ["t+2", "0.12", "0.58", "0.70", "0.65"], ["t+3", "0.11", "0.55", "0.67", "0.67"],
], 0.6, 1.8, 6.3);
label(s, KEY, 0.6, 4.5, 6.3, 0.85, { fontSize: 11, italic: true });
label(s, "True cause we wrote down: not in view (a person was there, and node 3 was not known to be broken).", 7.2, 1.75, 5.6, 0.5, { fontSize: 13, bold: true });
verdicts(s, [
  ["Majority vote", "\"Faulty hardware\". Node 3 is the odd one out.", "Wrong"],
  ["The rule", "A quiet board while others sense a person: \"not in view\".", "Right"],
  ["The LLM", "Said \"hold\", then \"faulty hardware\", 0.55 sure.", "Wrong"],
], 7.2, 2.3, 5.6);
label(s, "The LLM made this kind of mistake often: it called a quiet but healthy board faulty in 10 of the 29 \"not in view\" cases.",
  7.2, 4.3, 5.6, 0.8, { fontSize: 12, bold: true });
box(s, 0.6, 5.45, 12.1, 1.8, "The LLM's explanation, in its own words:",
  "\"B's motion stays near 285 for the last two windows while A, C and D remain near 40, so the noise is local to B and not shared by the room.\"\nIn this case B = node 3. The LLM looked at node 3's motion number (285, against about 40 on the other boards) and decided the board was unhealthy.\nA twist: node 3 really was unusually noisy in sessions 1 and 2. So the LLM noticed something real that our own label had missed.",
  { align: "left", valign: "top", headSize: 13, fontSize: 12, margin: 8 });
s.addNotes(notes([
  "WHAT THIS SHOWS: A real case from session 1. I was sitting at the laptop. Three boards sensed me, with p around 0.6 to 0.7. Node 3 stayed low. We labelled this 'not in view': the board is fine, it just cannot sense me from where it is. The rule answered 'not in view', matching our label. The LLM answered 'faulty hardware'. Its reason was node 3's motion number, which was about 285 while the others were about 40.",
  "This is the LLM's typical mistake: it distrusts boards that are quiet or noisy. But there is a twist. Node 3 really was unusually noisy in the first two sessions, so the LLM had a point, and our label may have been too kind to node 3.",
  "SAY: \"Now the opposite. I sat at the laptop. Three boards sensed me, node three did not. That is normal, it is just out of reach, and the rule said so. The LLM said faulty hardware, because node three's motion number was much higher than the others. The LLM made this mistake often. But in fairness, node three really was noisy in those sessions.\"",
]));

// =============================================================== 24. Example 4
s = pres.addSlide();
title(s, "Example 4: a blocked board. The rule and the LLM were both wrong");
label(s, "Session 4. I sat still at the second spot, right next to node 2. Node 2 delivered no usable data for that whole minute.", 0.6, 1.35, 12.1, 0.35, { fontSize: 15 });
exTable(s, ["Reading", "Node 2 (flagged)", "Node 1", "Node 3"], [
  ["t-2", "none (0 frames)", "1.00", "0.94"], ["t-1", "none (0 frames)", "none", "0.96"], ["t0", "none (0 frames)", "1.00", "none"],
  ["t+1", "none (0 frames)", "1.00", "0.95"], ["t+2", "none (0 frames)", "none", "0.94"], ["t+3", "none (0 frames)", "none", "0.82"],
], 0.6, 1.8, 6.0);
label(s, KEY + " \"0 frames\" = no measurement of the router arrived at all.", 0.6, 4.5, 6.0, 0.95, { fontSize: 11, italic: true });
label(s, "True cause: real person. Node 2 was not broken. It worked normally before I sat down and again after I left.", 6.9, 1.75, 5.9, 0.5, { fontSize: 13, bold: true });
verdicts(s, [
  ["Majority vote", "\"Faulty hardware\". No data.", "Wrong"],
  ["The rule", "Step 1: no data means \"faulty hardware\".", "Wrong"],
  ["The LLM", "\"Faulty hardware\" at once, without holding, 0.82 sure.", "Wrong"],
], 6.9, 2.3, 5.9);
label(s, "What really happened: my body, right next to the board, changed its signal so much that the board's data fell outside the range our software accepts. In the numbers, a board silenced by a person looks exactly like a dead board. There were 6 such cases. The rule and the LLM got all 6 wrong.",
  6.9, 4.2, 5.9, 1.2, { fontSize: 12, bold: true });
box(s, 0.6, 5.6, 12.1, 1.5, "The LLM's explanation, in its own words:",
  "\"D received no router frames for three consecutive windows while A and B kept receiving them, so its receive path is failing.\"\nIn this case D = node 2, A = node 1, B = node 3. The explanation sounds convincing, and it is wrong.",
  { align: "left", valign: "top", headSize: 13, fontSize: 12, margin: 8 });
s.addNotes(notes([
  "WHAT THIS SHOWS: The most interesting case, and it happened for real. When I sat at the second spot, close to node 2, node 2 stopped delivering usable data for the whole minute. Before and after, it worked normally. So node 2 was not broken: my body changed its signal so much that our software threw its data away. But in the numbers, this looks exactly like a dead board. The rule said faulty hardware. The LLM said faulty hardware too, with high confidence, and gave a convincing explanation that was wrong. Both failed in all 6 such cases.",
  "SAY: \"This one fooled everybody. When I sat next to node two, it went completely silent. It was not broken. My body was blocking its signal. But a board silenced by a person looks exactly like a dead board. The rule said faulty. The LLM said faulty, 82 percent sure, with a very convincing explanation. Both were wrong, in all six cases like this.\"",
]));

// =============================================================== 25. Results overall
s = pres.addSlide();
title(s, "Result 1: how often each method named the true cause");
s.addChart(pres.charts.BAR, [
  { name: "Named the true cause (%)", labels: ["Majority vote\n33 of 146 cases", "The rule\n103 of 146 cases", "The LLM\n80 of 146 cases"], values: [23, 71, 55] },
], { x: 0.5, y: 1.4, w: 5.9, h: 4.3, barDir: "col", chartColors: ["595959"],
  showValue: true, dataLabelPosition: "outEnd", dataLabelFormatCode: "0\"%\"", dataLabelFontSize: 14,
  valAxisMaxVal: 100, valAxisHidden: true, valGridLine: { style: "none" }, catAxisLabelFontSize: 13,
  showLegend: false, catAxisLabelFontFace: "+mn-lt", dataLabelFontFace: "+mn-lt" });
label(s, "A method is \"right\" on a test case when the cause it names is the true cause we wrote down.", 0.6, 5.8, 5.8, 0.7, { fontSize: 13, italic: true });
table(s, [
  [H("Session"), H("Test cases"), H("Rule right"), H("LLM right")],
  ["Session 1", "43", "35 (81%)", "24 (56%)"],
  ["Session 2", "46", "29 (63%)", "18 (39%)"],
  ["Session 3", "25", "22 (88%)", "18 (72%)"],
  ["Session 4 (Seed, real cases only)", "32", "17 (53%)", "20 (62%)"],
  [B("All four"), B("146"), B("103 (71%)"), B("80 (55%)")],
], { x: 6.7, y: 1.5, w: 6.1, colW: [2.6, 1.1, 1.2, 1.2], fontSize: 13, rowH: 0.45 });
bullets(s, [
  { text: "Is the rule's lead just luck? In 32 cases only the rule was right. In 9 cases only the LLM was right. If the two were equally good, these two counts would be about equal. A standard test (McNemar) says a gap like 32 against 9 happens by luck about 4 times in 10,000.", bold: false },
  { text: "So overall the rule is really better.", bold: true },
  { text: "In session 4 the LLM is 3 cases ahead (20 against 17). With only 32 cases, a gap that small happens by luck about 45 times in 100. So we cannot say who is better there." },
], { x: 6.7, y: 4.35, w: 6.1, h: 3.0, fontSize: 12, gap: 5 });
s.addNotes(notes([
  "WHAT THIS MEANS: Out of 146 test cases, the rule named the true cause 103 times (71%), the LLM 80 times (55%), and majority vote 33 times (23%). The table shows the same count for each session.",
  "To check that the rule's lead is not luck, we counted the cases where only one of the two was right: 32 for the rule, 9 for the LLM. A standard statistical test for this situation, the McNemar test, says a gap this large would appear by chance about 4 times in 10,000. So the lead is real.",
  "The exception is session 4, the only session with real cases only. There the LLM was right 20 times and the rule 17. But with only 32 cases, a 3-case gap can easily be chance.",
  "Majority vote does badly because it blames every board that disagrees, including boards that were correctly sensing a person.",
  "SAY: \"The main result. Out of 146 cases, the simple rule was right 103 times, the LLM 80 times, majority vote 33. The rule's lead is not luck. But look at the last session, the one with only real cases on the Seed: there the LLM was slightly ahead, 20 against 17. That is too few cases to be sure.\"",
]));

// =============================================================== 26. By cause
s = pres.addSlide();
title(s, "Result 2: the same counts, split by true cause");
table(s, [
  [H("True cause"), H("Test cases"), H("Rule right"), H("LLM right"), H("The most common wrong answer")],
  ["Real person", "28", "15", "14", "\"Faulty hardware\": the rule 11 times, the LLM 7 times (6 of these are the blocking cases of Example 4)"],
  ["Not in view", "29", "29", "8", "The LLM said \"faulty hardware\" 10 times (Example 3)"],
  ["Brief noise", "16", "4", "8", "The rule said \"real person\" 11 times (Example 2)"],
  ["Faulty hardware", "43", "37", "32", "The LLM said \"real person\" 11 times"],
  ["Stuck or replayed", "18", "18", "18", "None. Both always right"],
  ["False report", "12", "0", "0", "Both said \"not in view\" or \"unknown\""],
  [B("Total"), B("146"), B("103"), B("80"), B("")],
], { x: 0.6, y: 1.5, w: 12.1, colW: [2.1, 1.2, 1.3, 1.3, 6.2], fontSize: 13, rowH: 0.5 });
bullets(s, [
  { text: "How to read a row: of the 29 cases whose true cause was \"not in view\", the rule named that cause 29 times and the LLM 8 times." },
  { text: "The rule's weak spot is brief noise (4 of 16). Two false readings at the same time look like two boards agreeing." },
  { text: "The LLM's weak spot is \"not in view\" (8 of 29). It is too suspicious of a quiet board." },
  { text: "Nobody catches a false report (0 of 12). A board that falsely says \"empty\" looks exactly like a board that cannot sense the person." },
], { x: 0.7, y: 5.65, w: 12.0, h: 1.7, fontSize: 13, gap: 4 });
s.addNotes(notes([
  "WHAT THIS MEANS: The same result as the previous slide, split by what the true cause was. Read each row like this: there were 29 cases where the true cause was 'not in view'. The rule answered 'not in view' in all 29. The LLM did so in only 8, and in 10 of the others it said 'faulty hardware'.",
  "The rule is perfect on 'not in view' and good on faulty hardware, but poor on brief noise, because it mistakes two coincident false readings for agreement. The LLM is better on brief noise but poor on 'not in view', because it distrusts quiet boards. Both catch every frozen board. Neither catches a single false report.",
  "SAY: \"Split by cause, the picture is clearer. The rule is strong when a board is simply out of reach, and weak on brief noise. The LLM is the opposite. Both catch frozen data every time. And neither catches a false report, not once.\"",
]));

// =============================================================== 27. Blame
s = pres.addSlide();
title(s, "Result 3: a simpler question. Did the method blame the board?");
label(s, "Here we ignore the exact cause. We only ask: did the method say \"this board is faulty\" (any of the three fault causes), and was that correct?",
  0.6, 1.4, 12.1, 0.7, { fontSize: 15 });
table(s, [
  [H("Question"), H("The rule"), H("The LLM"), H("Better is")],
  ["Of the 73 cases where the board really had a problem: how many did the method call faulty?", "55 (75%)", "50 (68%)", "higher"],
  ["Of the 73 cases where the board was fine: how many did the method wrongly call faulty?", "12 (16%)", "19 (26%)", "lower"],
  ["Of the 22 cases where the board was correctly sensing a real person: how many did the method wrongly call faulty? (The 6 blocking cases are counted separately.)", "5 (23%)", "1 (5%)", "lower"],
  ["Of the 6 blocking cases (Example 4): how many did the method wrongly call faulty?", "6", "6", "lower"],
], { x: 0.6, y: 2.2, w: 12.1, colW: [7.6, 1.5, 1.5, 1.5], fontSize: 13, rowH: 0.6 });
bullets(s, [
  { text: "The rule finds a few more of the real faults (55 against 50) and blames fewer healthy boards overall (12 against 19)." },
  { text: "But in the case that matters most for the original problem, a board that is alone because it really senses a person, the LLM almost never blames it: 1 of 22, against 5 of 22 for the rule.", bold: true },
], { x: 0.7, y: 6.1, w: 12.0, h: 1.3, fontSize: 14, gap: 5 });
s.addNotes(notes([
  "WHAT THIS MEANS: A simpler way to score. Forget which of the six causes was named. Just ask whether the method said the board is faulty, and whether that was true. Row 1: of 73 cases with a real problem, the rule caught 55 and the LLM 50. Row 2: of 73 cases with a healthy board, the rule wrongly blamed 12 and the LLM 19. So overall the rule is still ahead.",
  "Row 3 is the one point in the LLM's favour. Take the cases from the very first slide: a board alone because it really senses a person. Leaving out the 6 blocking cases that fooled everybody, there are 22. The rule blamed the board in 5. The LLM blamed it in only 1.",
  "SAY: \"A simpler question: did the method blame the board, and was that fair? The rule catches slightly more real faults and blames fewer healthy boards. But when a board is alone because it really senses a person, which was our starting problem, the LLM almost never blames it: once in 22 cases, against five for the rule.\"",
]));

// =============================================================== 28. LLM behaviour
s = pres.addSlide();
title(s, "How the LLM behaved as a tool");
table(s, [
  [H("What we measured"), H("Result"), H("What this tells us")],
  ["How often it said \"hold\" to see 3 more readings", "84 of 146 cases (58%)", "It used the wait option in more than half of the cases."],
  ["How often it answered \"unknown\"", "14 of 146 cases", "It sometimes admits it cannot tell."],
  ["How often it cited a number that was not in the data", "0 of 146 cases", "It never made up numbers."],
  ["Same case asked three times: same answer each time?", "29 of 30 cases tried", "Its answers are stable."],
  ["How sure it said it was (0 to 1), typical value", "0.71 when right, 0.60 when wrong", "A little less sure when wrong, but not much. Its confidence is only a weak warning sign."],
  ["Cost", "$2.55 for everything, about 1.7 cents per case", "Cheap, but not free."],
  ["Time per case", "about 8 seconds", "Slower than the 6-second wait itself."],
], { x: 0.6, y: 1.5, w: 12.1, colW: [4.6, 3.3, 4.2], fontSize: 13, rowH: 0.55 });
bullets(s, [
  { text: "Its mistakes are not careless. It builds a sensible story from the numbers, and sometimes the story is wrong (Examples 3 and 4)." },
  { text: "A wrong answer with a clear explanation is more convincing than a wrong answer alone. That is a risk.", bold: true },
  { text: "The LLM is too heavy to run on the Seed. It ran on the laptop, and only on the flagged readings." },
], { x: 0.7, y: 6.0, w: 12.0, h: 1.4, fontSize: 13, gap: 4 });
s.addNotes(notes([
  "WHAT THIS MEANS: How the LLM behaved, apart from being right or wrong. It asked to hold in more than half of the cases. It said 'unknown' 14 times. It never cited a number that was not in its data. When we asked 30 of the cases three times each, it gave the same answer all three times in 29 of them. It reports how sure it is as a number from 0 to 1: typically 0.71 when it was right and 0.60 when it was wrong, so the number helps only a little. It cost about 1.7 cents and 8 seconds per case.",
  "Its mistakes are not sloppy. It builds a reasonable story, and sometimes the story is wrong, as in Example 4. Because the explanation reads well, people may trust a wrong answer more.",
  "SAY: \"As a tool the LLM behaved well. It often chose to wait, it never invented numbers, and it was consistent. Its mistakes are reasonable stories that turn out wrong. And that is a risk, because a clear explanation makes a wrong answer more believable.\"",
]));

// =============================================================== 30. Tool-using agent: setup
s = pres.addSlide();
title(s, "Second LLM test: the agent must fetch its own data with tools");
label(s, "So far the LLM was handed all the numbers. Now it starts with no numbers. It only knows which board is flagged. To see anything, it must call a tool. The tools are offered through MCP, a standard way to give an AI agent tools.",
  0.6, 1.35, 12.1, 0.75, { fontSize: 14 });
table(s, [
  [H("Tool the agent can call"), H("What it gets back")],
  ["compare_sensors()", "The score p of every board, for the readings that exist so far. Only p."],
  ["get_recent_evidence(board)", "All five numbers of one board."],
  ["check_sensor_health(board)", "Signal strength, frame count, and whether the board's readings repeat exactly."],
  ["request_observation_window()", "Waits 6 seconds, so the readings t+1, t+2, t+3 exist. Once only. It returns no numbers: the agent must call the other tools again to see them."],
], { x: 0.6, y: 2.2, w: 12.1, colW: [3.6, 8.5], fontSize: 13, rowH: 0.5 });
bullets(s, [
  { text: "Budget: at most 6 tool calls per test case. At the start only t-2, t-1 and t0 exist." },
  { text: "The tool server writes down every call and exactly which numbers it showed. An answer is \"unsupported\" if it cites a number that is wrong, or that no tool call had shown." },
  { text: "To compare, we wrote the fixed rule as tool calls too: check health, look at the flagged board, wait, look again, compare all boards. It stops as soon as a step decides." },
  { text: "A real run (true cause: stuck or replayed): compare_sensors, get_recent_evidence(A), request_observation_window, get_recent_evidence(A). Answer: \"stuck or replayed\", because all five of A's values were identical in six readings. Correct, 4 calls.", bold: true },
], { x: 0.7, y: 5.0, w: 12.0, h: 2.4, fontSize: 13, gap: 5 });
s.addNotes(notes([
  "WHAT THIS MEANS: This is the second research question from the project plan: when sensors disagree, can an agent choose a useful next measurement? In the first test the LLM got all numbers for free. Here it gets none. It must decide what to look at: compare all boards, look at one board in detail, check one board's health, or wait 6 seconds for more readings. It has a budget of 6 calls. The tools are served by a small MCP server we wrote. The data behind the tools is one recorded test case at a time, so this is a replay, not a live run.",
  "The last bullet is a real run. The agent compared the boards, looked at the flagged board, waited, looked again, and saw that all its numbers were identical. That is 4 tool calls and a correct answer.",
  "SAY: \"The second question is whether an agent can choose its own measurements. So we took the numbers away. The LLM now starts with nothing and has four tools: compare all boards, look at one board, check a board's health, or wait six seconds. It may make at most six calls. We log every call, so we know exactly what it looked at.\"",
]));

// =============================================================== 31. Tool-using agent: results
s = pres.addSlide();
title(s, "Result: the tool-using agent, on the same 146 test cases");
table(s, [
  [H(""), H("The rule"), H("LLM handed all numbers"), H("Tool-using agent")],
  ["Named the true cause, out of 146", "103 (71%)", "80 (55%)", "97 (66%)"],
  ["Tool calls per case, on average", "3.8", "no tools", "4.8"],
  ["Chose to wait 6 seconds", "98 cases", "84 cases", "134 cases"],
  ["Fine boards wrongly called faulty, out of 73", "12", "19", "6"],
  ["Real faults found, out of 73", "55", "50", "45"],
  ["\"Not in view\" cases right, out of 29", "29", "8", "29"],
  ["Blocking cases right (of 6), false report right (of 12)", "0 and 0", "0 and 0", "0 and 0"],
  ["Unsupported answers", "none", "0", "0"],
  ["LLM cost for all 146 cases", "none", "$2.55", "$2.40"],
], { x: 0.6, y: 1.5, w: 12.1, colW: [5.2, 2.1, 2.5, 2.3], fontSize: 13, rowH: 0.4 });
bullets(s, [
  { text: "Agent against the rule: only the rule right in 17 cases, only the agent right in 11. A gap like that happens by luck about 34 times in 100. So we cannot say which is better." },
  { text: "Agent against the first LLM: 26 against 9. That happens by luck about 6 times in 1,000. Fetching its own data really helped the LLM.", bold: true },
  { text: "But choosing its own measurements did not make it more efficient: it used more calls than the fixed rule (4.8 against 3.8). It always started with compare_sensors and nearly always waited. For a dead board the rule stops after 1 call. The agent still used 4 to 6.", bold: true },
  { text: "Caution: we wrote the agent's tools and instruction after seeing the first results, and ran each case once." },
], { x: 0.7, y: 5.65, w: 12.0, h: 1.8, fontSize: 12, gap: 3 });
s.addNotes(notes([
  "WHAT THIS MEANS: The agent named the true cause in 97 of 146 cases. The rule got 103 and the first LLM version 80. Against the rule the difference is small enough to be luck. Against the first LLM version it is a real improvement. The biggest change is in the 'not in view' cases: the first LLM called quiet boards faulty and got only 8 of 29, the agent got all 29. It also blamed the fewest healthy boards, 6 of 73. The price is that it missed more real faults: it found 45 of 73.",
  "On the professor's actual question, efficiency, the answer is no. The agent used more tool calls than the fixed procedure, 4.8 against 3.8, and waited in 134 of 146 cases. It behaved almost like a fixed routine itself: compare, look, wait, look again. The rule is cheaper when the answer is obvious. The two hard cases, blocking and false report, stayed unsolved.",
  "Be open about the caution: the agent was designed after we knew the first results, on the same cases, and each case ran once. It needs confirming on new recordings.",
  "SAY: \"With tools, the LLM got better: 97 right instead of 80, and it stopped blaming quiet boards. But it did not beat the simple rule, and it was not more efficient. It used more tool calls than the fixed procedure, and it waited almost every time. So in our data, letting the LLM plan its own measurements did not add value over a fixed procedure.\"",
]));


// =============================================================== 32. Learned policy
s = pres.addSlide();
title(s, "Third method: a learned policy (no LLM, not written by hand)");
label(s, "A learned policy is a small program built automatically from example cases with known causes. Ours is a chain of yes/no questions. Each question needs one of the same four tools, and a question is only kept if what it gains is worth the tool call it costs. So it learns which tool to call next and when to stop.",
  0.6, 1.3, 12.1, 0.9, { fontSize: 13 });
box(s, 0.6, 2.3, 5.6, 2.75, "Part of the policy it learned (in words):",
  "1. Call compare_sensors. Is the flagged board far below the others (more than 0.46)?\n2. If yes: wait 6 seconds, look at the board again. Very low shift: \"false report\". Otherwise: \"not in view\".\n3. If no: call check_sensor_health. Readings repeat exactly: \"stuck or replayed\".\n4. Signal weaker than -71 dBm: \"faulty hardware\".\n5. Otherwise decide between real person, brief noise and faulty hardware from the remaining numbers.\nNobody wrote these steps or numbers. The program found them.",
  { align: "left", valign: "top", headSize: 12, fontSize: 11, margin: 8 });
table(s, [
  [H("Method"), H("Right cause, of 146"), H("Tool calls per case")],
  ["Learned policy, tested on a session it never saw", "78 (53%)", "3.4"],
  ["Learned policy, tested on cases mixed from all sessions", "117 (80%)", "3.4"],
  ["The rule", "103 (71%)", "3.8"],
  ["Tool-using LLM agent", "97 (66%)", "4.8"],
  ["LLM handed all numbers", "80 (55%)", "no tools"],
], { x: 6.5, y: 2.3, w: 6.3, colW: [3.6, 1.5, 1.2], fontSize: 12, rowH: 0.42 });
bullets(s, [
  { text: "How it was tested: train on three sessions, test on the fourth, and repeat for each session. That is the honest test, because real use means a new day.", },
  { text: "It does not carry over to a new session: 53% there, 80% when it had seen other cases from the same session. It learned details of single evenings. Four sessions are not enough variety.", bold: true },
  { text: "It is really worse than the rule (37 cases against 12) and than the tool-using agent (31 against 12). Both gaps are far beyond luck." },
  { text: "It is the cheapest: no LLM, no money, a 4 KB file, about 0.6 thousandths of a second per diagnosis on the Seed.", bold: true },
  { text: "It caught 6 of 12 false reports, which no other method did. We do not trust this: those cases were created by us, and it may have learned how we made them. It got 0 of 16 brief-noise cases." },
  { text: "Open note: the first version scored 70 (0 of 32 on session 4) because of a mistake in how missing numbers were handled. We fixed that after seeing the score. Treat this result as a first look." },
], { x: 0.7, y: 5.15, w: 12.1, h: 2.3, fontSize: 11, gap: 2 });
s.addNotes(notes([
  "WHAT THIS MEANS: The project plan asks for three kinds of method: a fixed rule, an LLM agent, and a learned policy. A learned policy is a small program that is not written by hand and is not an LLM. We give it example cases with the true cause, and it builds a chain of yes/no questions by itself. Each question needs a tool call, and it only keeps a question if the gain is worth the call. The box shows part of what it learned. Notice it found the same two early checks we had written by hand in the rule: exact repeats and a weak signal.",
  "The key result is the gap between the two tests. When tested on a session it had never seen, it was right in 78 of 146 cases, 53%. When cases from all sessions were mixed, it was right in about 117, 80%. So it learned things that are true for one evening but not for the next. With only four sessions that is not surprising. It is clearly worse than the rule and the agent on the honest test.",
  "Its strength is cost: no LLM, 3.4 tool calls, and it runs on the Seed in well under a thousandth of a second. Be open about the two weak points: the false-report result may be an artefact of how we created those cases, and we fixed a design mistake after seeing the first score.",
  "SAY: \"The third method is a learned policy: a small program that learns from examples which tool to call and when to stop. Nobody writes it. On a session it had never seen it was right in 53 percent of cases, clearly worse than the rule and the agent. When it had seen similar cases it reached 80 percent. So it does not carry over to a new day yet. We need more sessions for it. But it is by far the cheapest method, and it runs on the Seed.\"",
]));

// =============================================================== 33. Live on the Seed
s = pres.addSlide();
title(s, "Session 4: the complete system running on the Seed");
label(s, "In session 4 the Seed received the signed packets, rejected the attacks, and decided \"empty\" or \"occupied\" every 2 seconds by itself. Here is how good those decisions were.",
  0.6, 1.35, 12.1, 0.7, { fontSize: 14 });
table(s, [
  [H("What I was really doing"), H("2-second readings"), H("Simple decision: \"occupied\""), H("Stricter decision: \"occupied\" / \"unknown\""), H("Correct answer")],
  ["Out of the room, 1st time", "71", "20 (28%)", "20 / 32", "empty"],
  ["Sitting still on the couch", "28", "28 (100%)", "28 / 0", "occupied"],
  ["Out of the room, 2nd time", "37", "12 (32%)", "10 / 20", "empty"],
  ["Sitting still at the second spot", "30", "29 (97%)", "15 / 15", "occupied"],
  ["Out of the room, 3rd time", "45", "26 (58%)", "22 / 18", "empty"],
  ["Walking around", "29", "29 (100%)", "25 / 4", "occupied"],
], { x: 0.6, y: 2.1, w: 8.3, colW: [2.6, 1.2, 1.5, 1.8, 1.2], fontSize: 12, rowH: 0.5 });
bullets(s, [
  { text: "Simple decision = average of the boards' scores. Stricter decision = also needs 2 boards, and says \"unknown\" if one board alone would change the answer (slide 8)." },
  { text: "Person in the room: the simple decision said \"occupied\" in 86 of 87 readings. The stricter one in 68, and \"unknown\" in the other 19. It never said \"empty\".", bold: true },
  { text: "Empty room: wrongly \"occupied\" in 58 of 153 readings (stricter: 52). It got worse with time: 28%, 32%, 58%.", bold: true },
  { text: "Why: the empty-room signal slowly moves away from the 2-minute calibration (drift). Node 3's empty-room shift went from 19 to 24 to 36." },
], { x: 9.1, y: 2.1, w: 3.8, h: 4.2, fontSize: 11, gap: 5 });
bullets(s, [
  { text: "Security in this session: 147 bad packets sent, 0 accepted. The Seed saved 301 signed decisions, and all 301 passed the re-check on the laptop." },
], { x: 0.7, y: 6.55, w: 12.0, h: 0.7, fontSize: 13 });
s.addNotes(notes([
  "WHAT THIS MEANS: In the last session the whole system ran on the Seed. The table follows the routine. The Seed makes two decisions every 2 seconds: a simple one (the average of the boards) and a stricter one (which needs two boards and says 'unknown' when one board alone would change the answer). When I was in the room, the simple decision said 'occupied' in 86 of 87 readings. The stricter one said 'occupied' in 68 and 'unknown' in 19, mostly at the second spot where node 2 went silent. The weak point was the empty room: wrongly 'occupied' in 58 of 153 readings, and the error grew from 28% to 32% to 58%.",
  "The reason is drift. The Seed calibrated for 2 minutes at the start. After that the empty-room signal slowly moved away from the calibration, so the boards' scores crept up with nobody there. Security held: 147 attacks, none accepted, and all 301 saved decisions passed the check.",
  "SAY: \"Finally, the whole system on the Seed. When I was in the room it found me in 86 of 87 readings. Its weak point was the empty room: false alarms grew from 28 to 58 percent in twelve minutes, because the signal drifts away from the calibration. Security held: 147 attacks, none accepted.\"",
]));


// =============================================================== 33. Overhead
s = pres.addSlide();
title(s, "What does the protection cost? Measured on the Seed");
label(s, "We ran two receivers on the Seed with the boards sending, 60 seconds per run, three runs each. \"Ordinary logging\" does everything except the checks and signatures.",
  0.6, 1.35, 12.1, 0.7, { fontSize: 14 });
table(s, [
  [H("Receiver"), H("Processor use (share of one core)"), H("Processor time per packet"), H("Memory")],
  ["Ordinary logging: receive, decide, write. No checks, no signatures", "6.1% to 6.3%", "about 630 microseconds", "20 MB"],
  ["Full signed receiver", "8.6% to 9.0%", "about 920 microseconds", "21 MB"],
  [B("Cost of the protection"), B("about 2.7 points of one core"), B("about 290 microseconds"), B("about 1 MB")],
], { x: 0.6, y: 2.1, w: 12.1, colW: [5.3, 2.8, 2.6, 1.4], fontSize: 13, rowH: 0.5 });
table(s, [
  [H("Single step, timed on 29,987 real packets"), H("Cost")],
  ["Size of one packet", "348 bytes, of which 72 are the signature part (26% larger than unsigned)"],
  ["Reading the signal data out of one packet (any system must do this)", "280 microseconds"],
  ["All link checks on one packet: signature, challenge, time limit, copy", "96 microseconds"],
  ["One signed record every 2 seconds: hash the saved packets, then sign", "1.8 + 1.4 milliseconds"],
], { x: 0.6, y: 4.3, w: 8.3, colW: [5.0, 3.3], fontSize: 12, rowH: 0.42 });
bullets(s, [
  { text: "A microsecond is a millionth of a second. The Seed has 4 cores, so the cost is small.", bold: true },
  { text: "Only nodes 2 and 3 were sending during this measurement (about 96 packets per second)." },
  { text: "Not measured: the signing time on the boards. Their sending rate did not drop (about 50 packets per second before signing, 49 with it)." },
], { x: 9.1, y: 4.3, w: 3.8, h: 3.0, fontSize: 12, gap: 5 });
s.addNotes(notes([
  "WHAT THIS MEANS: The project plan asks for the overhead of the protection. We measured it on the Seed itself. The top table compares two whole programs running live: one that only receives, decides and writes, and our full signed receiver. The signed one uses about 8.8% of one processor core against about 6.2%. The Seed has four cores, so that is a small cost. The lower table breaks it down: checking one packet takes about 96 millionths of a second, less than just reading the data out of it. Signing a record takes about 1.4 thousandths of a second, once every 2 seconds.",
  "Honest limits: only two boards were sending at the time, and we could not time the signing on the boards themselves, because that needs a board on a USB cable.",
  "SAY: \"What does the protection cost? On the Seed, the full signed receiver uses about nine percent of one processor core, against about six percent with no protection. Checking a packet takes less time than reading it. So the cost is small. We have not yet timed the boards themselves.\"",
]));

// =============================================================== 34. Asking the records
s = pres.addSlide();
title(s, "Asking the records: was someone there, and what proves it?");
label(s, "Question to the system: \"Was the room occupied for the 30 seconds from 22:43:15 on 7 December?\" (I was sitting on the couch at that time.)",
  0.6, 1.35, 12.1, 0.4, { fontSize: 14, bold: true });
table(s, [
  [H("Before answering, the program checks again on the laptop"), H("Result for this question")],
  ["1. Every saved decision: is the signature the Seed's, is the chain unbroken?", "All 301 correct"],
  ["2. Do the saved decisions cover the whole 30 seconds?", "Yes: 16 decisions (numbers 80 to 95), no gap"],
  ["3. The packets behind those 16 decisions: do they match, and is each one signed by its board and fresh?", "All 4,824 packets correct"],
  [B("Answer"), B("Occupied for the whole interval: all 16 say \"occupied\". Scores: node 1 at 1.00, node 2 at 0.96 to 0.99, node 3 at 0.98 to 0.99")],
], { x: 0.6, y: 1.85, w: 12.1, colW: [6.6, 5.5], fontSize: 12, rowH: 0.45 });
table(s, [
  [H("Same question on a changed copy of the records"), H("Answer")],
  ["One decision edited from \"occupied\" to \"empty\"", "Cannot be verified"],
  ["One decision deleted", "Cannot be verified"],
  ["One byte changed in one saved packet", "Cannot be verified"],
], { x: 0.6, y: 4.55, w: 5.9, colW: [3.9, 2.0], fontSize: 12, rowH: 0.38 });
box(s, 6.8, 4.55, 5.9, 2.05, "An AI agent asking through MCP tools (its real answer, shortened):",
  "\"Yes, the sensors read the room as occupied: all 16 records say occupied, with no gaps. Verified: signatures on all 301 records, and all 4,824 saved packets. Not verified: that the decision is actually correct, since there is no camera or other independent check.\"",
  { align: "left", valign: "top", headSize: 12, fontSize: 12, margin: 8 });
bullets(s, [
  { text: "The five MCP tools: list_recording, get_events, inspect_evidence, verify_records, was_occupied. The agent used one call, 6.6 seconds, about 3 cents." },
  { text: "For an empty half minute (22:44:40) the answer was \"not occupied in any record\": 3 decisions say \"empty\", 13 say \"unknown\"." },
], { x: 0.7, y: 6.7, w: 12.0, h: 0.8, fontSize: 11, gap: 2 });
s.addNotes(notes([
  "WHAT THIS MEANS: This is the example question from the project plan, 'was the room occupied between 7:00 and 7:15, and what evidence supports that?', asked on our own recording for a 30-second interval. Before answering, the program re-checks three things on the laptop: the signatures and chain of all saved decisions, whether the interval is fully covered, and every saved packet behind the decisions. Only then it answers. Here: occupied for the whole half minute, which is true, because I was on the couch.",
  "The lower left table shows that the answer is refused when someone has changed the records. The box on the right is a real AI agent using our MCP tools. Notice that it keeps two things apart: the records are genuine, but that does not prove the decision is right.",
  "SAY: \"The plan's example question is: was the room occupied in this time, and what proves it? We can now ask that. The program re-checks every signature and every packet, and then answers: occupied for the whole thirty seconds. If the records were changed, it refuses to answer. An AI agent can ask the same thing through MCP tools, and it correctly says what was verified and what was not.\"",
]));

// =============================================================== 35. Three systems, test A
s = pres.addSlide();
title(s, "Three systems, same packets (1): the traffic as recorded");
label(s, "The Seed saved every packet of session 4 before checking it: 90,261 real packets and our 147 attack packets. We replayed that same file through three receivers.",
  0.6, 1.35, 12.1, 0.7, { fontSize: 14 });
table(s, [
  [H("System"), H("What it does")],
  ["1. Ordinary logging", "Uses every packet it can read. No signature check, no freshness check. Simple decision."],
  ["2. Signing + freshness", "Uses only packets that pass the link checks. Simple decision."],
  ["3. Signing + freshness + consistency", "Same packets as system 2. Stricter decision: needs 2 boards, says \"unknown\" if one board alone would change the answer."],
], { x: 0.6, y: 2.1, w: 12.1, colW: [3.4, 8.7], fontSize: 12, rowH: 0.42 });
table(s, [
  [H("Measured"), H("System 1"), H("System 2"), H("System 3")],
  ["Attack packets accepted, out of 147", "147", "0", "0"],
  ["Real packets rejected, out of 90,261", "0", "80 (0.09%)", "80 (0.09%)"],
  ["Person present, 87 readings: right / unknown / wrong", "86 / 1 / 0", "86 / 1 / 0", "68 / 19 / 0"],
  ["Room empty, 153 readings: right / unknown / wrong", "28 / 68 / 57", "31 / 64 / 58", "31 / 70 / 52"],
  ["Processor use on the Seed", "about 6.2%", "about 8.8%", "about 8.8%"],
], { x: 0.6, y: 4.0, w: 12.1, colW: [5.5, 2.2, 2.2, 2.2], fontSize: 13, rowH: 0.42 });
bullets(s, [
  { text: "Check of the replay: in all 301 readings it accepted the same packets and reached the same decisions as the Seed did live." },
  { text: "System 1 took all 147 attack packets. Its decisions hardly changed, because our attacker only re-sent real packets. The next slide shows attacks that try to change the answer.", bold: true },
], { x: 0.7, y: 6.6, w: 12.0, h: 0.85, fontSize: 12, gap: 3 });
s.addNotes(notes([
  "WHAT THIS MEANS: The project plan asks us to compare three systems: ordinary logging, signing plus freshness, and signing plus freshness plus a consistency check. We did it by replay. In session 4 the Seed saved every packet before checking it, including our attack packets. We fed that same file to three receivers. First we confirmed the replay is faithful: it reproduces the Seed's own live results in all 301 readings.",
  "Results on the traffic as recorded: ordinary logging accepted all 147 attack packets, the other two none. The signed systems rejected 80 real packets out of 90,261, all because they were late. Decision accuracy is about the same for systems 1 and 2. System 3 says 'unknown' more often and is wrong slightly less often. This is a replay of recorded packets, not a live run.",
  "SAY: \"The plan asks for three systems compared. We replayed the same recorded packets through all three. Ordinary logging accepted every one of the 147 attack packets. The signed systems accepted none, at the price of rejecting 80 real packets out of ninety thousand. On this traffic the decisions are about the same, because our attacker was not trying to change the answer. On the next slide it is.\"",
]));

// =============================================================== 36. Three systems, tests B and C
s = pres.addSlide();
title(s, "Three systems, same packets (2): attacks on the answer");
label(s, "Test B. An attacker WITHOUT a key records packets while a person is in the room, and sends them again when the room is empty (a replay attack).",
  0.6, 1.35, 12.1, 0.4, { fontSize: 13, bold: true });
table(s, [
  [H("Room empty, the 82 readings we could attack"), H("System 1"), H("System 2"), H("System 3")],
  ["Replayed packets accepted, out of 49,210", "37,574 used", "0", "0"],
  ["Wrongly said \"occupied\" under attack", "82 of 82", "38", "32"],
  ["Wrongly said \"occupied\" with no attack", "38", "38", "32"],
], { x: 0.6, y: 1.8, w: 12.1, colW: [5.5, 2.2, 2.2, 2.2], fontSize: 12, rowH: 0.38 });
label(s, "Test C. One board WITH a valid key sends wrong readings, correctly signed and fresh. (Room empty, 153 readings, the board reports \"person\".)",
  0.6, 3.45, 12.1, 0.4, { fontSize: 13, bold: true });
table(s, [
  [H("Wrongly said \"occupied\", out of 153"), H("No lying board"), H("Node 1 lies"), H("Node 2 lies"), H("Node 3 lies")],
  ["Systems 1 and 2 (simple decision)", "58", "129", "111", "98"],
  ["System 3 (with consistency check)", "52", "103", "62", "39"],
  ["System 3 said \"unknown\" instead", "70", "37", "79", "108"],
], { x: 0.6, y: 3.9, w: 12.1, colW: [5.1, 1.75, 1.75, 1.75, 1.75], fontSize: 12, rowH: 0.38 });
bullets(s, [
  { text: "Signing with freshness stops an outsider completely. Ordinary logging was fooled in every reading.", bold: true },
  { text: "It does nothing against a board that has a valid key. All of the lying board's packets passed the link checks, as they must.", bold: true },
  { text: "The consistency check reduces the damage (for example 111 down to 62) mostly by saying \"unknown\". It does not remove it." },
  { text: "The other direction is harmless here: a board falsely saying \"empty\" never made any system say \"empty\" while a person was present." },
  { text: "Honest limits: these are replays, with packets we rearranged or re-signed ourselves. And the starting point is already poor (58 false \"occupied\") because of drift." },
], { x: 0.7, y: 5.55, w: 12.0, h: 1.9, fontSize: 12, gap: 3 });
s.addNotes(notes([
  "WHAT THIS MEANS: Two attacks that try to change the decision. In test B the attacker has no key. It records packets while a person is in the room and sends them again later, when the room is empty. Ordinary logging used those packets and said 'occupied' in all 82 attacked readings. The signed systems rejected every replayed packet as too late, and their decisions did not change at all.",
  "In test C the attacker is one of our own boards. It has a valid key and sends wrong readings, correctly signed and fresh. This is the case the project plan stresses: authenticated but false data. The link checks accept all of it. With the simple decision, false 'occupied' rose from 58 to between 98 and 129 readings out of 153. The consistency check in system 3 cut that to between 39 and 103, mostly by answering 'unknown'. So it helps, but it does not solve the problem, and how much it helps depends on which board lies.",
  "SAY: \"Now two attacks that try to change the answer. First, an outsider replays old packets. Ordinary logging was fooled every single time, 82 of 82. The signed systems were not affected at all. Second, one of our own boards lies, with a valid key. Signing cannot stop that, because the packets are authentic. The consistency check cuts the damage, but it does not remove it. This is exactly the plan's central point: a signature proves who sent the data, not that the data is true.\"",
]));

// =============================================================== Live 1. Fast sampling
s = pres.addSlide();
title(s, "New tool: fast sampling, switched on by a signed request");
bullets(s, [
  { text: "A board may process at most 50 frames per second. Normally about half of them are router frames. The rest come from the other boards and are thrown away by the Seed." },
  { text: "Fast sampling: for a few seconds the board drops the non-router frames first, so all 50 slots go to router frames. The 50 per second limit is not raised.", bold: true },
  { text: "The request travels inside the Seed's signed challenge (slide 11). The board confirms with a flag inside its own signed packets. The Seed's signed record stores both." },
  { text: "It is bounded: at most 10 seconds per request, at most 20 seconds per board per minute, and the board switches it off by itself after 3 seconds without a request." },
  { text: "While a board samples fast, the Seed scores every 2-second reading also as two 1-second readings. The agent gets readings twice as often." },
], { x: 0.7, y: 1.4, w: 12.0, h: 3.0, fontSize: 14, gap: 5 });
table(s, [
  [H("Board"), H("Router frames per 2 s, normal"), H("Router frames per 2 s, fast"), H("1-second readings that were usable")],
  ["Node 1", "45", "79", "229 of 230"],
  ["Node 2", "50", "84", "197 of 230"],
  ["Node 3", "51", "79", "229 of 230"],
  ["Node 4 (no antenna, -82 dBm)", "54", "54", "199 of 230"],
], { x: 0.7, y: 4.5, w: 12.0, colW: [3.3, 2.9, 2.9, 2.9], fontSize: 13, rowH: 0.4 });
bullets(s, [
  { text: "Measured in the live session of 8 December on the real boards. A reading needs 20 router frames to be usable." },
  { text: "Every packet sent during fast sampling carried the board's signed flag. In the empty-room run the gain was larger: about 33 frames became about 75." },
  { text: "Node 4 gained nothing: with its weak signal it hears almost only the router anyway." },
], { x: 0.7, y: 6.6, w: 12.0, h: 0.9, fontSize: 11, gap: 1 });
s.addNotes(notes([
  "WHAT THIS MEANS: The project plan asks for a tool that can temporarily increase sampling. We found that the boards already send at their limit of 50 packets per second, and the board software warns that it crashes above that. But only about half of those 50 are frames from the router, which are the only ones we use. So fast sampling does not raise the limit. It makes the board use all 50 slots for router frames for a short time.",
  "It is a bounded action in the sense of the plan. Only the Seed can ask for it, because the request is inside the signed challenge. The board says in its signed packets that it is in fast mode, and the signed record keeps that. There are limits on how long and how often.",
  "The table is measured on our boards. Router frames per reading went from about 45 to 50 up to about 80. Because there are now enough frames, the Seed can also score each second separately.",
  "SAY: \"The plan asks for a tool to temporarily increase sampling. Our boards already send at their limit, but only half of what they send is useful. Fast sampling makes a board spend all its slots on the router for a few seconds. The request is signed, the board's confirmation is signed, and there are time limits. On the real boards it raised the useful frames from about 45 to about 80 per reading, and gave readings every second.\"",
]));

// =============================================================== Live 2. The agent live
s = pres.addSlide();
title(s, "The agent running live on the real boards");
box(s, 0.6, 1.45, 2.7, 1.2, "Boards", "send signed packets", { fontSize: 12 });
box(s, 3.9, 1.45, 2.7, 1.2, "Seed", "one signed record every 2 seconds", { fontSize: 12 });
box(s, 7.2, 1.45, 2.7, 1.2, "Laptop: live_agent", "copies each record, checks it with the flag rule", { fontSize: 12 });
box(s, 10.5, 1.45, 2.3, 1.2, "LLM agent", "starts when a board is flagged", { fontSize: 12 });
line(s, 3.3, 2.05, 3.9, 2.05); line(s, 6.6, 2.05, 7.2, 2.05); line(s, 9.9, 2.05, 10.5, 2.05);
bullets(s, [
  { text: "The flag rule is the one that picked the 146 test cases: a board is flagged when it is the only one above 0.5, or quiet while two others are high, or has no usable data." },
  { text: "The agent has 5 tools and a budget of 6 calls: the four tools of slide 29, now on live data, plus request_fast_sampling. \"Wait for three more readings\" now really waits.", bold: true },
  { text: "On the same six readings the hand-written rule and the learned policy also answer. So the three methods are compared on the same live cases." },
], { x: 0.7, y: 2.85, w: 12.1, h: 1.6, fontSize: 13, gap: 4 });
table(s, [
  [H("Live session, 8 December (611 signed records, all verified)"), H("Value")],
  ["Investigations the agent made", "80"],
  ["Time per investigation", "14.5 s on average, 32 s at most"],
  ["Tool calls per investigation", "4.5"],
  ["Investigations in which it chose fast sampling", "40 of 80"],
  ["Answers that cited a number no tool had shown", "0"],
  ["Cost of all 80", "$1.50"],
], { x: 0.7, y: 4.5, w: 7.0, colW: [4.7, 2.3], fontSize: 12, rowH: 0.36 });
box(s, 8.0, 4.5, 4.8, 2.52, "One live answer (node 4, no antenna)",
  "Tools: compare_sensors, get_recent_evidence, request_observation_window, get_recent_evidence, get_recent_evidence. Time: 11 s.\n\"The signal is persistently very weak (-82 dBm, well outside the healthy -25 to -60 range) and its motion noise is about 4 to 5 times that of another node, which points to a receive or antenna problem.\" Answer: faulty hardware. Correct.",
  { align: "left", valign: "top", headSize: 12, fontSize: 11, margin: 8 });
s.addNotes(notes([
  "WHAT THIS MEANS: This is the live version of the tool-using agent. The Seed writes one signed record every 2 seconds. A program on the laptop copies each record as it is written and applies the same flag rule that we used to pick the 146 test cases. When a board is flagged, the LLM agent starts. It has the same four tools as before, but they now return live measurements, and waiting is real waiting. It also has the new fast sampling tool.",
  "The table shows it keeps up: about 14 seconds per investigation and never more than 32. It never cited a number it had not been shown. It chose fast sampling in half of its investigations. An investigation with fast sampling takes about twice as long, because it has to wait for the fast readings.",
  "SAY: \"This is the agent on live devices. The Seed writes a signed record every two seconds, the laptop checks each one, and when a board is flagged the agent starts and calls its tools on live data. In our live session it made 80 investigations, about 14 seconds each, and never cited a number it had not seen.\"",
]));

// =============================================================== Live 3. Live results
s = pres.addSlide();
title(s, "Live cases: the rule and the agent are level, with opposite weak spots");
label(s, "83 investigations: 60 from the live session and 23 from a 6-minute empty-room run. 63 had a clear true cause and are scored here. True cause comes from the keys the experimenter pressed (in the room or not, fault caused on board 1, 2 or 3), never from a method's answer.",
  0.6, 1.3, 12.1, 0.75, { fontSize: 12 });
table(s, [
  [H("Cases"), H("Rule"), H("Learned policy"), H("LLM agent")],
  [B("All 63"), B("50"), B("36"), B("51")],
  ["Healthy boards (37): real person, not in view, brief noise", "29", "31", "36"],
  ["Node 4, no antenna (14)", "14", "5", "14"],
  ["Boards 1 to 3 after we disturbed them by hand (12)", "7", "0", "1"],
  ["Tool calls per case", "3.9", "3.2", "4.8"],
  ["Seconds to an answer", "4.3", "3.7", "13.3"],
], { x: 0.6, y: 2.15, w: 12.1, colW: [6.4, 1.9, 1.9, 1.9], fontSize: 13, rowH: 0.38 });
bullets(s, [
  { text: "Healthy boards: the agent was right in 36 of 37, the rule in 29. The rule's extra misses were brief noise on two boards at once in the empty room, which it took for a real person. The agent blamed no healthy board.", bold: true },
  { text: "Disturbed boards: the agent was right in 1 of 12, the rule in 7. After we touched a board it kept saying \"a person is near me\". With a person really in the room, the agent believed it 11 times.", bold: true },
  { text: "The learned policy again did not carry over to a new session: 36 of 63. It missed node 4 in 9 of 14 cases." },
  { text: "Rule against agent: 7 cases only the rule got right, 8 only the agent. That is no difference." },
  { text: "Honest note: the live session started with a wrong calibration (it began while the experimenter was still leaving). We replayed its recorded packets through the same receiver and agent with a calibration taken from two clean empty stretches of the same recording, without fast sampling. The empty-room run was scored exactly as it ran live." },
], { x: 0.7, y: 4.95, w: 12.0, h: 2.5, fontSize: 11.5, gap: 3 });
s.addNotes(notes([
  "WHAT THIS MEANS: This is the comparison the project plan asks for, on live cases: a fixed rule, a learned policy, and an LLM agent. Overall the rule and the agent are level, 50 and 51 of 63. But they are right in different places.",
  "On healthy boards the agent was clearly better. In the empty room, two boards sometimes gave a false reading at the same moment. The rule saw that as agreement and said 'real person'. The agent said 'brief noise', correctly, 18 times out of 18. On boards that we had disturbed by hand, it was the other way round. A disturbed board keeps reporting a person. The agent believed it. The rule blames a board that stays alone for three more readings, so it caught 7 of 12.",
  "Be open about the note at the bottom. The calibration of the live session was wrong because of a mistake in our start script. All packets were saved, so we replayed them with a corrected calibration from the same recording. That means the empty-room truth for that session is not independent. The empty-room run afterwards was clean and is scored as it ran.",
  "SAY: \"On live cases the rule and the agent are level, 50 and 51 out of 63. The agent is much better on healthy boards, because it does not mistake two noisy readings for a person. The rule is much better on boards we had disturbed, because a disturbed board looks exactly like a board that sees a person, and the agent believes it. The learned policy again failed on a new session. One honest note: the first calibration of this session was wrong, so we re-analysed the recorded packets.\"",
]));

// =============================================================== 37. What we learned
s = pres.addSlide();
title(s, "What we learned");
bullets(s, [
  { text: "1. Overall, our simple rule named the true cause more often than the LLM: 103 against 80, out of 146 cases.", nobullet: true, bold: true },
  { text: "2. The LLM is more careful about blaming a board that is really sensing a person: it did so in 1 of 22 cases, the rule in 5 of 22.", nobullet: true },
  { text: "3. Each has a clear weak spot. The rule is fooled when two false readings happen together. The LLM is too suspicious of quiet boards.", nobullet: true },
  { text: "4. Two situations fooled both: a person sitting right next to a board (6 of 6 wrong), and a board falsely reporting \"empty\" (12 of 12 wrong).", nobullet: true },
  { text: "5. Signing is needed, but it is not enough. Node 4 sent correctly signed packets with no antenna.", nobullet: true },
  { text: "6. A 2-minute calibration goes out of date within minutes. False \"occupied\" in the empty room grew from 28% to 58%.", nobullet: true },
  { text: "7. When the LLM had to fetch its own data with tools, it got better (97 right against 80) and stopped blaming quiet boards. It still did not beat the rule, and it used more tool calls (4.8 against 3.8).", nobullet: true },
  { text: "8. A learned policy (no LLM) was right in only 53% of cases on a session it had not seen, 80% otherwise. It needs more sessions. Order on our data: rule, then LLM agent with tools, then learned policy.", nobullet: true },
  { text: "9. Ordinary logging accepted all 147 attack packets and was fooled by a replay in 82 of 82 readings. The signed link accepted none.", nobullet: true },
  { text: "10. A lying board with a valid key gets through. The consistency check only reduces the damage. The protection itself is cheap: about 9% of one core against 6%.", nobullet: true },
  { text: "11. The agent works on live devices: about 14 seconds per answer, no unsupported conclusion. On 63 live cases it was level with the rule (51 against 50), better on healthy boards (36 against 29 of 37), worse on boards we had disturbed (1 against 7 of 12).", nobullet: true },
  { text: "12. Fast sampling works as a bounded, signed action: about 80 router frames per reading instead of 45 to 50. Whether it improves the diagnosis is still open.", nobullet: true },
], { fontSize: 14, gap: 5 });
s.addNotes(notes([
  "WHAT THIS MEANS: The twelve takeaways, each with its number. Numbers 7 to 12 come from the later additions: the tool-using agent, the learned policy, the three-system comparison, the overhead measurement, and the live run with fast sampling. The answer to the research question is number 1: overall the LLM was not better than a simple rule. Numbers 2 to 4 say where each method is strong and weak. Number 5 is the security lesson from node 4. Number 6 is the drift we saw on the Seed.",
  "SAY: \"To sum up. The simple rule beat the LLM overall. The LLM is more careful about blaming a good board. Each has a clear weakness. Two kinds of cases fooled both. Signing is necessary but does not tell you a board still works. Calibration goes out of date fast.\"",
]));

// =============================================================== 32. Limits and next
s = pres.addSlide();
title(s, "Limits of this study, and next steps");
bullets(s, [
  { text: "Limits", bold: true, nobullet: true, fontSize: 20, gap: 6 },
  { text: "One room, one person. Four recorded sessions (about 39 minutes), one live session and one empty-room run." },
  { text: "40 of the 146 test cases were created by us, not recorded as they happened." },
  { text: "Only one LLM (Claude Sonnet 5.5) and one instruction text were tried." },
  { text: "The three-system comparison, the 146-case tests and the learned policy use recordings. The live session had a wrong calibration and was re-analysed from its recorded packets." },
  { text: "Fast sampling was shown to work. Its effect on accuracy was not measured." },
  { text: "So the numbers show where each method fails. They are not general accuracy figures." },
], { x: 0.7, y: 1.5, w: 5.6, h: 4.5, fontSize: 16 });
bullets(s, [
  { text: "Next steps", bold: true, nobullet: true, fontSize: 20, gap: 6 },
  { text: "Record in more rooms, with more people, and with real physical faults." },
  { text: "Tell the methods where each board is. Then \"silent because a person sits next to it\" can be told apart from \"silent because broken\"." },
  { text: "Recalibrate automatically whenever the room has been quiet for a while, to fix the drift." },
  { text: "Test the LLM as a second opinion: the rule decides, but before it blames a board, the LLM is asked, and the board is blamed only if the LLM agrees. In a first try this cut wrongly blamed healthy boards from 12 to 6, but it also missed 6 real faults (55 found became 49)." },
  { text: "Repeat the live session with a clean calibration, and measure whether fast sampling makes the agent more accurate." },
  { text: "Record many more sessions and train the learned policy again." },
  { text: "Replace node 4. Time the signing step on the boards." },
], { x: 6.7, y: 1.5, w: 6.1, h: 5.0, fontSize: 14, gap: 6 });
s.addText("Questions?", { x: 0.7, y: 6.3, w: 5, h: 0.6, fontSize: 24, bold: true, isTextBox: true, margin: 0 });
s.addNotes(notes([
  "WHAT THIS MEANS: Be open about the limits: this is one room and one person, so the numbers show where each method fails. They are not general accuracy figures. The next steps follow from what went wrong: more varied data, telling the methods where each board is so that a blocked board can be told apart from a dead one, automatic recalibration for drift, and a proper test of the LLM as a second opinion. We tried the second opinion idea once on the same data: it halved the wrongly blamed boards but missed 6 more real faults. Because we designed it after seeing the results, it must be tested on new recordings before we can claim anything.",
  "SAY: \"The limits: one room, one person, and some cases were created. Next we want more rooms and real faults, methods that know where each board is, automatic recalibration, and a proper test of the LLM as a second opinion to the rule. Thank you. Questions?\"",
  "LIKELY QUESTIONS. 'Why did the LLM lose?' It reads the numbers well but distrusts quiet or noisy boards, and it builds convincing stories from coincidences. 'Why not improve its instruction?' We did not, to avoid fitting it to the test data. 'Is 146 cases enough?' Enough to show where each method fails, not to give general rates. 'How would you catch a false report?' You need extra knowledge, such as where the board is and how it normally agrees with its neighbours. 'Why does majority vote fail?' With four boards a person is often sensed by only one, and majority vote always blames that one.",
]));

pres.writeFile({ fileName: "/Users/sanjib/codes/cognitum/research/LLM-fault-diagnosis-presentation.pptx" }).then((f) => console.log("wrote", f));
