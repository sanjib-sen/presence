// 15-minute deck: one story. Sensors disagree, an agent investigates. Authenticity is one slide.
// Default font, black on white, editable native shapes. No em dashes anywhere.
const pptxgen = require("pptxgenjs");
const pres = new pptxgen();
pres.layout = "LAYOUT_WIDE"; // 13.333 x 7.5
pres.title = "When Wi-Fi sensors disagree: can an AI agent find out why?";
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


let s;
const C3 = ["000000", "8C8C8C", "D0D0D0"];
function chart(s, cats, series, o) {
  s.addChart(pres.charts.BAR, series.map((x) => ({ name: x.name, labels: cats, values: x.values })), {
    x: o.x, y: o.y, w: o.w, h: o.h, barDir: "col", barGrouping: "clustered", barGapWidthPct: 55,
    chartColors: C3.slice(0, series.length), showValue: true, dataLabelPosition: "outEnd",
    dataLabelFontSize: 10, dataLabelFormatCode: o.fmt || "General", catAxisLabelFontSize: 10, valAxisLabelFontSize: 10, valAxisMinVal: 0, valAxisMaxVal: o.max,
    valGridLine: { color: "D9D9D9", size: 0.5 }, catGridLine: { style: "none" },
    showLegend: series.length > 1, legendPos: "b", legendFontSize: 11,
    showTitle: true, title: o.title, titleFontSize: 12, titleColor: "000000" });
}
function lines(s, cats, series, o) {
  s.addChart(pres.charts.LINE, series.map((x) => ({ name: x.name, labels: cats, values: x.values })), {
    x: o.x, y: o.y, w: o.w, h: o.h, chartColors: ["000000", "6E6E6E", "A8A8A8", "D0D0D0"].slice(0, series.length),
    lineSize: 3, lineDataSymbolSize: 7,
    catAxisLabelFontSize: 11, valAxisLabelFontSize: 10, valAxisMinVal: 0, valAxisMaxVal: 1, valAxisMajorUnit: 0.25,
    valGridLine: { color: "D9D9D9", size: 0.5 }, catGridLine: { style: "none" },
    showLegend: true, legendPos: "b", legendFontSize: 11,
    showTitle: true, title: o.title, titleFontSize: 12, titleColor: "000000" });
}
function code(s, x, y, w, h, text, fs) {
  s.addText(text, { shape: pres.shapes.RECTANGLE, x, y, w, h, fontFace: "Courier New", fontSize: fs || 10.5,
    fill: { color: "F4F4F4" }, line: { color: BLACK, width: 1 }, align: "left", valign: "top", margin: 7 });
}
function next(s, t) {
  s.addText("Next: " + t, { x: 0.6, y: 7.02, w: 12.1, h: 0.35, fontSize: 12, italic: true, align: "right", valign: "middle", isTextBox: true, margin: 0 });
}

// =============================================================== 1. Title
s = pres.addSlide();
s.addText("When Wi-Fi sensors disagree: can an AI agent find out why?", { x: 0.8, y: 1.6, w: 11.7, h: 1.7, fontSize: 36, bold: true, isTextBox: true, margin: 0 });
s.addText("An agent that investigates ambiguous sensor readings by choosing its own next measurement, tested against a fixed procedure and a learned policy on real hardware",
  { x: 0.8, y: 3.5, w: 11.7, h: 1.0, fontSize: 20, isTextBox: true, margin: 0 });
s.addText("Sanjib Kumar Sen\nResearch with Prof. Chandra N. Sekharan, Texas A&M University Corpus Christi",
  { x: 0.8, y: 5.0, w: 11.7, h: 0.9, fontSize: 16, isTextBox: true, margin: 0 });
s.addNotes(notes([
  "SAY: \"Good afternoon. My topic is a small sensing system in which the sensors sometimes disagree with each other. The question is whether an AI agent that can choose what to measure next is better at finding out why than a simple fixed procedure. I will show the problem, what exists, what we built, how we tested it on real hardware, and what we found.\"",
]));

// =============================================================== Room map
s = pres.addSlide();
title(s, "What this research is about: sensing people with Wi-Fi in one room");
s.addShape(pres.shapes.RECTANGLE, { x: 0.6, y: 1.5, w: 6.6, h: 5.3, fill: { color: "FFFFFF" }, line: { color: BLACK, width: 2.5 } });
label(s, "Living room", 0.72, 1.57, 1.5, 0.3, { italic: true, fontSize: 12 });
const RO = { x: 3.2, y: 4.0 };
const NXY = [["Node 1", 6.4, 4.25], ["Node 2/3", 1.3, 3.2], ["Node 3/2", 6.1, 2.05], ["Node 4 (antenna broke)", 3.35, 2.85]];
NXY.forEach(([n, x, y]) => line(s, RO.x, RO.y, x, y, { dash: "dash", arrow: false, width: 1 }));
NXY.forEach(([n, x, y], i) => box(s, x - (i === 3 ? 1.05 : 0.6), y - 0.25, i === 3 ? 2.1 : 1.2, 0.5, n, null,
  { headSize: 11, fill: i === 3 ? GREY : "FFFFFF" }));
box(s, RO.x - 0.65, RO.y - 0.28, 1.3, 0.56, "Router", null, { headSize: 13, shape: pres.shapes.OVAL });
box(s, 3.3, 5.25, 2.3, 0.5, "Laptop table", null, { headSize: 12 });
box(s, 3.1, 5.95, 2.7, 0.5, "Couch (person sits here)", null, { headSize: 12 });
table(s, [
  [H("Device"), H("Its job")],
  ["Home Wi-Fi router", "Sends Wi-Fi signal through the room all the time."],
  ["4 ESP32-S3 boards, called nodes 1 to 4 (about $9 each)", "Each one measures how the router's signal arrives at it, signs the measurement, and sends it on."],
  ["Seed (a small computer, Raspberry Pi Zero class)", "Checks and collects the measurements, decides \"occupied\", \"empty\" or \"unknown\" every 2 seconds, and saves a signed record of each decision."],
  ["Laptop", "Records what really happened (my key presses), watches the Seed's records, and runs the AI agent."],
], { x: 7.5, y: 1.5, w: 5.4, colW: [2.1, 3.3], fontSize: 12, rowH: 0.78 });
bullets(s, [
  { text: "Dashed lines: the path of the signal from the router to each board." },
  { text: "A person changes the signal only on the paths near them. No camera, nothing to wear.", bold: true },
], { x: 7.5, y: 5.6, w: 5.4, h: 1.3, fontSize: 13, gap: 5 });
next(s, "what each board reports.");
s.addNotes(notes([
  "WHAT THIS SHOWS: The real room and the job of each device. A normal home router sends its signal all the time. Four small boards around it each measure how that signal arrives. The dashed lines are those signal paths. A person changes the signal on the paths they are close to. The Seed collects the measurements and decides every 2 seconds. The laptop records what really happened and runs the AI agent. Node 4, in grey, lost its antenna during the work and became a real example of a faulty board. The two boards labelled 2/3 need to be checked against the board labels.",
  "SAY: \"We sense people with ordinary Wi-Fi. This is the room: a home router in the middle, four small boards around it, and me on the couch. Each board measures how the router's signal arrives, and a person changes that signal on the paths near them. A small computer, the Seed, collects everything and decides every two seconds. The laptop runs the AI agent.\"",
]));

// =============================================================== Words
s = pres.addSlide();
title(s, "What a board reports every 2 seconds");
label(s, "Each board turns what it measured into a few numbers. These five words are all that is needed for the rest of the talk.", 0.6, 1.45, 12.1, 0.45, { fontSize: 15 });
table(s, [
  [H("Word used in this talk"), H("What it means")],
  ["Reading", "What one board measured in one 2-second slot."],
  ["Score p", "A number from 0 to 1 for one board. Above 0.5 means \"a person is near me\"."],
  ["Calibration", "One minute of measuring the empty room at the start. Every later reading is compared with it."],
  ["Signal strength", "How strongly a board hears the router, in dBm. Healthy here is -25 to -60."],
  ["Frames", "How many router packets a board measured in one reading. Healthy here is 20 to 60."],
], { x: 0.6, y: 2.1, w: 12.1, colW: [2.8, 9.3], fontSize: 14, rowH: 0.6 });
label(s, "Important: a board senses a person only near its own signal path. So even healthy boards often give different answers.", 0.6, 5.95, 12.1, 0.7, { fontSize: 16, bold: true });
next(s, "what happens when one board gives a different answer.");
s.addNotes(notes([
  "LINK: The map showed where the boards are. This slide says what they report.",
  "WHAT THIS MEANS: Every 2 seconds each board gives one reading. From it we compute a score p between 0 and 1: above one half means the board senses a person near it. The score compares the reading with a calibration, one minute of measuring the empty room at the start. Two more numbers describe the board's health: how strongly it hears the router, and how many router packets it measured.",
  "The last line sets up the whole talk: because each board senses only its own path, healthy boards often disagree.",
  "SAY: \"Every two seconds each board gives a score between zero and one. Above one half means 'a person is near me'. Two more numbers tell us whether the board is healthy: its signal strength and how many packets it measured. And remember: each board senses only a part of the room, so even healthy boards often give different answers.\"",
]));

// =============================================================== 3. The problem
s = pres.addSlide();
title(s, "The problem: one board says \"person\", three say \"nobody\"");
[["Node 1", "p = 0.05\n\"nobody\""], ["Node 2", "p = 0.08\n\"nobody\""], ["Node 3", "p = 0.80\n\"person!\""], ["Node 4", "p = 0.03\n\"nobody\""]]
  .forEach(([h, b], i) => box(s, 0.8 + i * 3.0, 1.5, 2.6, 1.3, h, b, { fontSize: 15, headSize: 16, fill: i === 2 ? GREY : "FFFFFF" }));
label(s, "Two opposite explanations for node 3:", 0.8, 3.05, 6.1, 0.35, { fontSize: 15, bold: true });
box(s, 0.8, 3.5, 5.6, 1.3, "A. Node 3 is right", "A person is standing where only node 3 can sense them.", { fontSize: 14 });
box(s, 6.9, 3.5, 5.6, 1.3, "B. Node 3 is wrong", "Node 3 is noisy, frozen, drifting or broken.", { fontSize: 14 });
bullets(s, [
  { text: "If we believe node 3 at once and B is true, we raise a false alarm." },
  { text: "If we outvote node 3 and A is true, we miss a real person. With only four boards this happens all the time.", bold: true },
  { text: "A board that disagrees with the others, or looks unhealthy, is called \"flagged\" in this talk." },
], { x: 0.8, y: 5.05, w: 11.9, h: 1.8, fontSize: 15, gap: 6 });
next(s, "why this is hard. There are more than two possible causes.");
s.addNotes(notes([
  "LINK: The previous slide ended with 'healthy boards often give different answers'. This is what that looks like.",
  "WHAT THIS MEANS: The numbers here are an illustration. Three boards say nobody is there. Node 3 says a person is there. Either the person is near only node 3, or node 3 has a problem. Acting at once is wrong either way: believing it gives false alarms, outvoting it misses people. From here on, the board that disagrees or looks unhealthy is called the flagged board.",
  "SAY: \"Here is the problem. Three boards say nobody, one says person. Either a person is standing where only that board can sense them, or that board has a fault. If we believe it at once we get false alarms. If we let the majority decide, we miss real people, because with four boards a person is often sensed by only one.\"",
]));

// =============================================================== 4. Six causes
s = pres.addSlide();
title(s, "Why it is hard: six different causes can look alike");
table(s, [
  [H("Possible cause for the flagged board"), H("What is really going on"), H("How it looked in our room"), H("Board at fault?")],
  ["Real person", "A person is near only that board. It is right.", "I sat next to node 3. Only node 3 went high.", "No"],
  ["Not in view", "A person is in the room, but far from this board. It stays quiet while others go high.", "I sat at the laptop. Three boards high, one low.", "No"],
  ["Brief noise", "A short false reading that goes away by itself.", "Empty room. One board jumped to 0.72 for 2 seconds.", "No"],
  ["Faulty hardware", "Weak signal, drift, broken antenna, or a board that was moved.", "Node 4's antenna connector broke: signal -80 dBm.", "Yes"],
  ["Stuck or replayed", "The board keeps sending the same old reading.", "The same three numbers, reading after reading.", "Yes"],
  ["False report", "The board looks healthy but reports the wrong thing.", "A board reports \"empty\" while a person sits next to it.", "Yes"],
], { x: 0.6, y: 1.45, w: 12.1, colW: [2.5, 4.0, 4.3, 1.3], fontSize: 13, rowH: 0.6 });
bullets(s, [
  { text: "Looking at one reading cannot tell these apart. A high score can be a real person, brief noise, or a broken board.", bold: true },
  { text: "To tell them apart one needs more measurements: the other boards, the board's health, and what happens in the next seconds." },
], { x: 0.7, y: 5.85, w: 12.0, h: 1.1, fontSize: 15, gap: 6 });
next(s, "how this problem is handled today.");
s.addNotes(notes([
  "LINK: The previous slide had two explanations, right or wrong. In practice there are six.",
  "WHAT THIS MEANS: Six causes that a method must tell apart. In the first three the board is fine. In the last three it is at fault. The third column gives a real example of each from our own room. The task for every method in this talk is: name the cause for the flagged board, or say 'unknown'.",
  "SAY: \"In practice there are six causes. In three of them the board is fine: a real person near it, a person out of its view, or a brief false reading. In three the board is at fault: broken hardware, a frozen board, or a board that reports the wrong thing. One reading cannot tell these apart. You need more measurements. The question is which ones.\"",
]));

// =============================================================== 5. State of the art
s = pres.addSlide();
title(s, "How this is handled today, and what is missing");
table(s, [
  [H("Existing idea"), H("How it works"), H("Its weak spot for us")],
  ["Ask the neighbours (majority vote). About 20 years old: Krishnamachari and Iyengar, 2004.", "A sensor that disagrees with most of its neighbours is treated as faulty.", "An event that only one sensor can sense. In a room with four boards that is the normal case."],
  ["Wait before deciding (sequential tests such as SPRT, CUSUM).", "Collect more readings until the evidence is strong enough.", "Always waits the same way, whatever the situation. It does not say what else to look at."],
  ["LLMs for anomaly detection and fault diagnosis.", "A language model reads the data or the logs and explains the fault.", "Published studies find LLMs weak at spotting anomalies in numbers. Simple statistics do as well. The model is usually handed all the data."],
  ["The open-source board software we started from (RuView).", "Sends the measurements to a server.", "Its developers report the same contradictions between boards. And the data is sent unsigned."],
], { x: 0.6, y: 1.45, w: 12.1, colW: [3.6, 3.6, 4.9], fontSize: 12.5, rowH: 0.85 });
bullets(s, [
  { text: "What we did not find: an agent that chooses additional physical measurements, under a limited budget, to settle a disagreement between sensors, tested on live low-cost hardware.", bold: true },
  { text: "Our search was limited, so this means \"not found\", not \"proven new\"." },
], { x: 0.7, y: 5.85, w: 12.0, h: 1.1, fontSize: 14, gap: 4 });
next(s, "our approach.");
s.addNotes(notes([
  "LINK: We now know the problem needs more measurements. This slide asks what the field already offers.",
  "WHAT THIS MEANS: Three lines of existing work. Neighbour voting is the classic method for telling a sensor fault from a real event, and its known weak spot is exactly our situation. Waiting for more data is also standard, but it is a fixed routine. LLMs have been tried on sensor and log data, and the published results are sober: they are not good at finding anomalies in numbers, and the usual advice is to let rules detect and the LLM explain. What we did not find is an agent that actively chooses which measurement to take next, with a budget, on live devices. The fourth row is practical: the software we started from has the same problem and no protection.",
  "SAY: \"What exists? Majority voting among neighbours is twenty years old, and it fails exactly when only one sensor can see the event, which is our normal case. Waiting for more data is standard but fixed. Language models have been tried, and studies find them weak on raw numbers. What we did not find is an agent that chooses its next physical measurement under a budget, on live low-cost hardware. That is what we built and tested.\"",
]));

// =============================================================== 6. Our approach
s = pres.addSlide();
title(s, "Our approach: do not decide at once. Investigate, then answer.");
const ax = [0.6, 3.1, 5.6, 8.1, 10.6], aw = 2.1, ay = 1.55, ah = 1.7;
[["1. A board is flagged", "it disagrees with the others, or has no usable data"],
 ["2. Hold its reading", "do not use it for the decision yet"],
 ["3. Investigate", "take a few extra measurements with tools, within a budget"],
 ["4. Name the cause", "one of the six causes, or \"unknown\""],
 ["5. Act on it", "trust the board, ignore it, or report it as faulty"]]
  .forEach(([h, b], i) => { box(s, ax[i], ay, aw, ah, h, b, { headSize: 13, fontSize: 12, fill: i === 2 ? GREY : "FFFFFF" });
    if (i < 4) line(s, ax[i] + aw, ay + ah / 2, ax[i + 1], ay + ah / 2, { width: 1.5 }); });
label(s, "Step 3 is the research. Who chooses the measurements?", 0.6, 3.45, 12.1, 0.4, { fontSize: 16, bold: true });
table(s, [
  [H("Who chooses"), H("How")],
  ["A fixed procedure", "Always the same measurements in the same order, written by hand."],
  ["A learned policy", "A small program that learned from examples which measurement to take next."],
  ["An LLM agent", "A language model that looks at each result and decides what to measure next."],
], { x: 0.6, y: 3.95, w: 12.1, colW: [2.6, 9.5], fontSize: 13.5, rowH: 0.45 });
label(s, "Research question: when sensors disagree, can an agent choose a useful next measurement and settle it more efficiently than a fixed procedure?", 0.6, 5.9, 12.1, 0.85, { fontSize: 16, bold: true });
next(s, "before investigating a reading, we must know it is genuine.");
s.addNotes(notes([
  "LINK: The gap on the previous slide was an agent that chooses its own measurements. This is how we frame it.",
  "WHAT THIS MEANS: The idea in five steps. When a board is flagged we hold its reading, investigate with a few extra measurements, name the cause, and only then act. The middle step can be done in three ways, and comparing them is the research: a fixed hand-written procedure, a policy learned from examples, and an LLM agent. The agent is the interesting one, because it can adapt its next measurement to what it just saw. The question is whether that makes it better or cheaper.",
  "SAY: \"Our approach: when a board is flagged, do not decide at once. Hold the reading, take a few extra measurements, name the cause, then act. The research is in the middle step. Who chooses the measurements? A fixed procedure, a small learned program, or a language model agent. Our question: does the agent settle the case more efficiently than the fixed procedure?\"",
]));

// =============================================================== 7. Authenticity (the 10%)
s = pres.addSlide();
title(s, "First, is the data genuine? Every packet is signed and fresh");
const sx = [0.6, 3.75, 6.9, 10.05], sw = 2.7, sy = 1.45, sh = 1.3;
[["1. Seed sends a challenge", "a new random number every 2 seconds"],
 ["2. Board signs each packet", "with its own secret key, and includes that number"],
 ["3. Seed checks each packet", "right signature? newest number? on time? not seen before?"],
 ["4. Seed signs each decision", "and links it to the one before, so later edits are found"]]
  .forEach(([h, b], i) => { box(s, sx[i], sy, sw, sh, h, b, { headSize: 13, fontSize: 12 });
    if (i < 3) line(s, sx[i] + sw, sy + sh / 2, sx[i + 1], sy + sh / 2, { width: 1.5 }); });
table(s, [
  [H("Test"), H("Without protection (ordinary logging)"), H("With signing and freshness")],
  ["342 attack packets of five kinds: changed, forged, copied, replayed, delayed", "not tested live", "0 accepted"],
  ["Replay attack: packets recorded with a person present, sent again into 82 empty-room readings", "Said \"occupied\" in 82 of 82", "All 49,210 replayed packets rejected. No decision changed."],
  ["Cost on the Seed", "about 6% of one processor core", "about 9% of one processor core"],
], { x: 0.6, y: 2.9, w: 12.1, colW: [5.3, 3.2, 3.6], fontSize: 12, rowH: 0.5 });
bullets(s, [
  { text: "We changed the board software to do this. The original sends everything unprotected.", },
  { text: "But a signature only proves who sent the data. It does not prove the reading is true.", bold: true },
  { text: "Real example: node 4's antenna broke. It kept sending correctly signed, fresh packets that could no longer sense anything. And when we let one board lie with its real key, every check passed." },
  { text: "So authenticity is necessary, and the question of this talk remains: is the reading right?", bold: true },
], { x: 0.7, y: 5.3, w: 12.0, h: 1.7, fontSize: 12.5, gap: 3 });
next(s, "the measurements an investigator can take.");
s.addNotes(notes([
  "LINK: Before we investigate what a reading means, we make sure it really comes from our board and is not a recording. This is the only security slide.",
  "WHAT THIS MEANS: Each board has its own secret key and signs every packet. Every 2 seconds the Seed sends a new random number, and a packet must carry the newest one. So a changed packet has a wrong signature, an old packet carries an old number, and a copy is seen twice. We attacked our own system with 342 bad packets and none was accepted. A replay attack that fooled an unprotected logger in 82 of 82 readings did not change a single decision of the signed system. The Seed also signs its own decisions in a chain, and an agent can check them through tools.",
  "The important sentence is the bold one. A signature proves identity and integrity. It does not prove the reading is true. Node 4 with its broken antenna is the proof: perfectly signed, useless data. That is why the rest of the talk is about the readings themselves.",
  "SAY: \"One slide on security. Before we reason about a reading we must know it is genuine. Every board signs every packet with its own key and includes a fresh random number from the Seed. We sent 342 attack packets and none was accepted. A replay attack that fooled an unprotected system every time did nothing here. But note the limit: a signature proves who sent the data, not that the data is true. One of our boards lost its antenna and kept sending perfectly signed nonsense. So we still have to investigate the readings.\"",
]));

// =============================================================== 8. Tools
s = pres.addSlide();
title(s, "The measurements an investigator can take: five tools, six calls");
table(s, [
  [H("Tool (offered to the agent through MCP)"), H("Kind of action"), H("What it returns"), H("What it costs")],
  ["compare_sensors", "look at the other sensors", "The score p of every board, for the readings so far", "1 call"],
  ["get_recent_evidence(node)", "look closely at one sensor", "All five numbers of one board: score, change from the empty room, movement, signal strength, frames", "1 call"],
  ["check_sensor_health(node)", "check one sensor's health", "Signal strength, frames, and whether its readings repeat exactly", "1 call"],
  ["request_observation_window", "collect a longer window", "Nothing by itself. It waits for three more readings", "1 call and 6 seconds"],
  ["request_fast_sampling(node, seconds)", "temporarily increase sampling", "One reading per second for up to 10 seconds, from about twice as many frames", "1 call and up to 15 seconds"],
], { x: 0.6, y: 1.45, w: 12.1, colW: [3.4, 2.5, 4.3, 1.9], fontSize: 12.5, rowH: 0.58 });
bullets(s, [
  { text: "The investigator starts with no numbers at all. It sees a number only by calling a tool. After 6 calls it must answer.", bold: true },
  { text: "MCP (Model Context Protocol) is a standard way to give an AI agent tools it can call." },
  { text: "Fast sampling needed new board software. A board can handle 50 packets per second, and normally only about half are from the router. On request it spends all 50 on the router for a few seconds: 45 to 51 useful frames per reading became about 80 on the real boards." },
  { text: "The fast-sampling request is signed like everything else, and each board is limited to 20 seconds of it per minute." },
], { x: 0.7, y: 5.1, w: 12.0, h: 1.9, fontSize: 13, gap: 4 });
next(s, "three investigators that use these tools.");
s.addNotes(notes([
  "LINK: We said step 3 is 'investigate with a few extra measurements'. These are the measurements.",
  "WHAT THIS MEANS: Five tools, each standing for one kind of action. Three look at data that already exists. Two take time: waiting for three more readings, and asking a board to sample faster. The rules make the actions bounded: nothing is free, and there are six calls in total.",
  "Fast sampling is new. The boards already send at their limit, but only half of what they send measures the router. In fast mode the board drops the rest first. On our boards that almost doubled the useful frames and let the Seed score every second separately.",
  "SAY: \"These are the measurements. Compare all boards. Look closely at one board. Check one board's health. Wait six seconds for more readings. Or ask a board to sample faster for a few seconds, which we added to the board software. The investigator starts blind, every number costs a call, and it has six calls.\"",
]));

// =============================================================== 9. Three methods
s = pres.addSlide();
title(s, "Three investigators with the same measurements");
box(s, 0.6, 1.45, 3.9, 3.4, "1. Fixed rule (written by hand)",
  "Always the same steps:\n1. Check the board's health. Weak signal or too few frames: \"faulty hardware\".\n2. Readings repeat exactly: \"stuck\".\n3. Wait 6 seconds.\n4. Another board now agrees: \"real person\".\n    The board dropped back: \"brief noise\".\n    It stays alone: \"faulty hardware\".\n    It was the quiet one: \"not in view\".",
  { align: "left", valign: "top", headSize: 14, fontSize: 12, margin: 8 });
box(s, 4.7, 1.45, 3.9, 3.4, "2. Learned policy (no LLM)",
  "A chain of yes/no questions that a program built by itself from example cases with known causes.\nEach question needs a tool call, and a question is kept only if what it gains is worth the call. So it learns which tool to call next and when to stop.\nIt is a 4 KB file. It runs on the Seed itself and answers in 0.6 thousandths of a second.",
  { align: "left", valign: "top", headSize: 14, fontSize: 12, margin: 8 });
box(s, 8.8, 1.45, 3.9, 3.4, "3. LLM agent (Claude Sonnet)",
  "Gets a description of the six causes and of the tools. It decides by itself which tool to call, in which order, and when to stop.\nIt must name a cause, or say \"unknown\", and cite the numbers it used.\nIf it cites a number that no tool showed it, we count the answer as an unsupported conclusion.",
  { align: "left", valign: "top", headSize: 14, fontSize: 12, margin: 8 });
table(s, [
  [H("What we measure for each investigator"), H("Meaning")],
  ["Right cause", "Did it name the true cause of the flagged board?"],
  ["Calls and time", "How many measurements, and how many seconds from the flag to the answer?"],
  ["Unsupported conclusions", "Did it claim something no measurement had shown?"],
], { x: 0.6, y: 5.0, w: 12.1, colW: [3.6, 8.5], fontSize: 12.5, rowH: 0.36 });
label(s, "Only the LLM agent calls the tools through MCP. The rule and the learned policy are small ordinary programs: they read the same numbers directly. We count every look at a tool's numbers as one call, so the three can be compared.", 0.6, 6.45, 12.1, 0.55, { fontSize: 12, bold: true });
next(s, "what the learned policy looks like inside.");
s.addNotes(notes([
  "LINK: The tools are fixed. Now the three ways of using them, from the approach slide.",
  "WHAT THIS MEANS: The fixed rule is a hand-written procedure. It checks health first, then waits six seconds and looks whether another board has joined. The learned policy is a small decision tree that a program built from example cases. Nobody wrote its steps and it is not an LLM. It is light enough to run on the Seed. The LLM agent gets the same tools and chooses freely. We used Claude Sonnet over the internet. A local model on the laptop was not tested.",
  "A point of precision: only the agent uses MCP. The rule and the learned policy are plain programs that read the same data. To compare cost fairly we count how many of the tools' outputs each one needs. For example the rule needs one look if the health check already decides, and five if it has to wait and look again.",
  "SAY: \"Three investigators. A fixed rule that always runs the same steps. A learned policy: a small program that learned from examples which tool to call. And an LLM agent that decides for itself. For each we measure four things: did it name the right cause, how many tool calls, how much time, and did it claim anything it had not measured.\"",
]));

// =============================================================== Policy code
s = pres.addSlide();
title(s, "The learned policy is a few lines that a program wrote by itself");
code(s, 0.6, 1.45, 7.4, 4.75,
  "# the saved policy, written out as code\n" +
  "p = compare_sensors()                         # call 1\n" +
  "if my_score - highest_other <= -0.46:         # far below the others\n" +
  "    wait(); e = get_recent_evidence(me)       # calls 2 and 3\n" +
  "    if e.mean_shift <= 22.4: return \"false report\"\n" +
  "    return \"not in view\"\n" +
  "h = check_sensor_health(me)                   # call 2\n" +
  "if h.exact_repeats > 1:      return \"stuck or replayed\"\n" +
  "if h.weakest_signal <= -71:  return \"faulty hardware\"\n" +
  "if mean_score_of_others <= 0.17:              # the others are quiet\n" +
  "    e = get_recent_evidence(me)               # call 3\n" +
  "    if e.score_spread <= 0.26:                # my score is steady\n" +
  "        return \"faulty hardware\" if my_score <= 0.97 else \"real person\"\n" +
  "    return \"brief noise\" if my_score <= 0.82 else \"real person\"\n" +
  "wait(); e = get_recent_evidence(me)           # calls 3 and 4\n" +
  "if e.mean_shift <= 38.8:     return \"brief noise\"\n" +
  "return \"real person\" if e.mean_motion <= 182 else \"faulty hardware\"", 11.5);
label(s, "The file it is stored in (episodes/learned_policy.json, first lines):", 8.2, 1.4, 4.6, 0.35, { fontSize: 12, bold: true });
code(s, 8.2, 1.8, 4.6, 2.3,
  "{\"cost\": 0.05,\n" +
  " \"tree\": {\n" +
  "  \"ask\": \"C.mine_minus_others\",\n" +
  "  \"threshold\": -0.4585,\n" +
  "  \"missing\": \"high\", \"n\": 146,\n" +
  "  \"low\":  {\"ask\": \"E2.shift_mean\",\n" +
  "           \"threshold\": 22.3667, ...},\n" +
  "  \"high\": {\"ask\": \"H.exact_repeats\",\n" +
  "           \"threshold\": 1.0, ...}}}", 10);
bullets(s, [
  { text: "Nobody wrote these steps or numbers. A program built them from the 146 recorded cases with known causes.", bold: true },
  { text: "Each question needs a tool's numbers. A question was kept only if what it gains is worth one more call." },
  { text: "C, H and E stand for the tools compare, health and evidence. E2 means: evidence after waiting 6 seconds." },
  { text: "On its own it found two checks we had also written by hand: exact repeats mean \"stuck\", and a signal weaker than -71 dBm means \"faulty hardware\"." },
], { x: 8.2, y: 4.2, w: 4.6, h: 2.7, fontSize: 11.5, gap: 4 });
label(s, "The whole file is 4 KB. One diagnosis takes 0.6 thousandths of a second on the Seed.", 0.6, 6.3, 7.4, 0.45, { fontSize: 13, bold: true });
next(s, "we first tried all three on recordings.");
s.addNotes(notes([
  "LINK: The previous slide described the learned policy in words. This is the thing itself.",
  "WHAT THIS SHOWS: On the left is the complete learned policy, written out as code. It is a chain of yes/no questions. First it compares the boards. If the flagged board is far below the others, it waits and decides between a false report and a board that is simply out of view. Otherwise it checks the board's health: exact repeats mean stuck, a very weak signal means faulty hardware. Then it looks at whether the other boards are quiet and how steady the flagged board's score is. On the right are the first lines of the file it is stored in. The left is a faithful rewriting of that file. Only the handling of missing numbers is left out.",
  "The thresholds, such as minus 0.46 or minus 71, were found by the program from the recorded cases. That is also its weakness: numbers that fit four evenings do not have to fit a fifth.",
  "SAY: \"This is the entire learned policy. Nobody wrote it. A program built this chain of questions from the recorded cases and chose every number in it. Compare the boards first. If I am far below the others, wait and decide between false report and not in view. Otherwise check health, and so on. It is four kilobytes and answers in under a thousandth of a second on the Seed. Its weakness, as we will see, is that these numbers were tuned to the sessions it learned from.\"",
]));

// =============================================================== Earlier work
s = pres.addSlide();
title(s, "What we did first: 146 cases from recordings");
chart(s, ["Fixed rule", "LLM agent with tools", "LLM handed all numbers, no tools", "Learned policy", "Majority vote"],
  [{ name: "Right cause, of 146", values: [103, 97, 80, 78, 33] }],
  { x: 0.6, y: 1.4, w: 6.4, h: 3.9, max: 146, title: "Recorded cases with the right cause, out of 146" });
bullets(s, [
  { text: "Four recorded sessions of about 10 minutes each. A program picked every reading in which a board was flagged: 146 cases. 106 happened as recorded, 40 are faults we injected into copies of real readings (a frozen board, a false report, a slow drift)." },
  { text: "The four tools worked on the recorded data. Fast sampling did not exist yet." },
  { text: "The fixed rule was best: 103 right (71%). The agent had 97 (66%). That gap is within luck." , bold: true },
  { text: "The agent used more calls than the rule: 4.8 against 3.8 per case." , bold: true },
  { text: "Giving the LLM tools helped it: 97 right, against 80 when it was handed all numbers at once." },
  { text: "The learned policy got 78 (53%) on sessions it had not seen. Majority vote, the classic method, got 33." },
], { x: 7.2, y: 1.45, w: 5.6, h: 4.6, fontSize: 12.5, gap: 6 });
label(s, "But recordings are not the real thing. Waiting costs nothing in a recording, a tool cannot change what a board does, and 40 cases were made by us. So we moved to live devices.", 0.6, 5.55, 6.4, 1.2, { fontSize: 14, bold: true });
next(s, "the same three investigators on live devices.");
s.addNotes(notes([
  "LINK: Before going live we tested the idea on recordings. This one slide is that earlier stage.",
  "WHAT THIS MEANS: We first recorded four sessions and built 146 test cases from them. 40 of those contain faults that we injected by changing copies of real readings. On these cases the fixed rule named the right cause 103 times, the tool-using agent 97 times, and the learned policy 78 times on sessions it had not seen. An earlier LLM version without tools got 80, and plain majority voting got 33. The agent also needed more calls than the rule.",
  "These results pointed in one direction, but they have a weakness. In a recording nothing is real: waiting is free, and no tool can change what a board does. That is why the rest of the talk uses live devices only.",
  "SAY: \"We first tested this on recordings: 146 cases from four sessions, 40 of them with faults we injected. The fixed rule was right 103 times, the agent 97, the learned policy 78. The agent needed more calls than the rule. That was a first answer, but a recording is not the real thing. Waiting costs nothing and a tool cannot change a board. So we built the live version, and everything from here on is live.\"",
]));

// =============================================================== 15. Live setup + fast sampling
s = pres.addSlide();
title(s, "Going live: the agent runs while the boards are sending");
box(s, 0.6, 1.45, 2.7, 1.05, "Boards", "send signed packets", { fontSize: 12 });
box(s, 3.9, 1.45, 2.7, 1.05, "Seed", "one signed record every 2 seconds", { fontSize: 12 });
box(s, 7.2, 1.45, 2.7, 1.05, "Laptop", "copies each record and checks whether a board is flagged", { fontSize: 12 });
box(s, 10.5, 1.45, 2.3, 1.05, "LLM agent", "starts, calls its tools on live data", { fontSize: 12 });
line(s, 3.3, 1.97, 3.9, 1.97); line(s, 6.6, 1.97, 7.2, 1.97); line(s, 9.9, 1.97, 10.5, 1.97);
bullets(s, [
  { text: "The Seed writes one signed record every 2 seconds. The laptop copies each one as it is written." },
  { text: "The same flag rule as before checks every record. When a board is flagged, the agent starts by itself.", bold: true },
  { text: "\"Wait for three more readings\" is now real waiting. Fast sampling is a real request to a real board." },
  { text: "The rule and the learned policy answer on the same six readings, so the three are compared on the same cases." },
  { text: "In the 20-minute session the Seed wrote 611 signed records, all verified afterwards, and the agent was started 80 times. It chose fast sampling in 40 of them." },
], { x: 0.6, y: 2.75, w: 6.0, h: 3.0, fontSize: 12.5, gap: 5 });
chart(s, ["Node 1", "Node 2", "Node 3"],
  [{ name: "Normal sampling", values: [45, 50, 51] }, { name: "Fast sampling", values: [79, 84, 79] }],
  { x: 6.8, y: 2.65, w: 6.0, h: 2.9, max: 100, title: "Useful (router) frames per 2-second reading" });
label(s, "Fast sampling worked on all three healthy boards: about 80 useful frames per reading instead of about 50, and one usable reading per second. Node 4 has no antenna and gained nothing.", 0.6, 5.9, 12.2, 0.7, { fontSize: 13, bold: true });
next(s, "how a live case is made, and how we know the true cause.");
s.addNotes(notes([
  "LINK: The previous slide ended with: recordings are not the real thing. This is the live version.",
  "WHAT THIS MEANS: The Seed writes one signed record every 2 seconds. A program on the laptop copies each record as it is written and checks whether a board is flagged, with the same rule that picked the 146 cases. If so, the LLM agent starts. Its tools now return live measurements. Waiting really waits, and fast sampling really switches a board into fast mode.",
  "The chart shows fast sampling on the real boards: from about 45 to 51 useful frames per reading up to about 80. In the 20-minute session the agent was started 80 times and chose fast sampling in half of them.",
  "SAY: \"Now live. The Seed writes a record every two seconds, the laptop watches for a flagged board, and the agent starts and calls its tools on live data. In a 20-minute session it was started 80 times. Fast sampling worked on the real boards: about 80 useful frames per reading instead of about 50. The agent chose it half of the time.\"",
]));

// =============================================================== Live cases
s = pres.addSlide();
title(s, "The live test: 63 cases with a known true cause");
bullets(s, [
  { text: "Two live runs: a 20-minute session (outside, sitting near each board, walking, outside, then three faults by hand) and a 6-minute run with the room empty." },
  { text: "A case starts when a board is flagged. It covers six readings of all boards: two before (t-2, t-1), the flagged one (t0), and three after (t+1 to t+3). The three later ones are seen only by an investigator that waits.", bold: true },
  { text: "The true cause comes from what I did, never from an investigator: keys I pressed (in the room, still, moving, outside, \"I am causing a fault on board 2\"), and knowing that node 4 has no antenna." },
  { text: "83 investigations in total. 63 have a clear true cause. The other 20 fell on a moment where I was changing what I did, so they are not scored." },
  { text: "A board I disturbed never went back to normal, so it counts as faulty from that moment on." },
], { x: 0.6, y: 1.45, w: 6.5, h: 5.4, fontSize: 13, gap: 8 });
chart(s, ["Real person", "Not in view", "Brief noise", "Faulty hardware"],
  [{ name: "Live cases", values: [4, 15, 18, 26] }],
  { x: 7.3, y: 1.4, w: 5.5, h: 3.6, max: 30, title: "The 63 live cases by true cause" });
table(s, [
  [H("Faulty hardware, 26 cases"), H("Cases")],
  ["Node 4, no antenna (signal -82 dBm)", "14"],
  ["Boards 1 to 3 after I disturbed them (antenna, power, cover)", "12"],
], { x: 7.3, y: 5.15, w: 5.5, colW: [4.5, 1.0], fontSize: 12, rowH: 0.4 });
label(s, "Frozen boards and false reports cannot be caused by hand, so they do not occur in the live set.", 7.3, 6.4, 5.5, 0.55, { fontSize: 11.5 });
next(s, "what one flagged reading looks like as data.");
s.addNotes(notes([
  "LINK: The agent ran live. To score it we need cases where we know the true cause.",
  "WHAT THIS MEANS: How a live test case is made. During the live runs I pressed a key at each change: entering, sitting still, moving, leaving, and causing a fault on a board. A case begins when a board is flagged. It covers six readings: two before, the flagged one, and three after. The true cause follows from my key presses and from the known state of the hardware, never from what an investigator answered.",
  "Of 83 investigations, 63 have a clear true cause. The chart shows the mix: 4 real person, 15 not in view, 18 brief noise, 26 faulty hardware. The faulty cases are of two kinds: node 4 with no antenna, and boards 1 to 3 after I had disturbed them.",
  "SAY: \"To score the investigators we need the true cause. During the live runs I pressed a key at every change: sitting, walking, leaving, and causing a fault on a board. A case starts when a board is flagged and covers six readings. We have 63 live cases with a clear true cause: real person, not in view, brief noise, and faulty hardware, which includes node 4 without antenna and three boards I disturbed by hand.\"",
]));

// =============================================================== Record JSON
s = pres.addSlide();
title(s, "The raw data: one signed record from the Seed");
label(s, "Record 62 of the empty-room run, exactly as the Seed wrote it (one line of JSON, shortened). In this reading node 2 is flagged.", 0.6, 1.35, 12.2, 0.4, { fontSize: 13 });
code(s, 0.6, 1.85, 7.3, 4.95,
  "{\"seq\": 62, \"session\": \"6b464d03\", \"window\": 106,\n" +
  " \"t_start\": 1796731454.377, \"t_end\": 1796731456.377,\n" +
  " \"nodes\": {\n" +
  "  \"1\": {\"p\": 0.0176, \"shift\": 0.00709, \"motion\": 0.03991, \"frames\": 34},\n" +
  "  \"2\": {\"p\": 0.8339, \"shift\": 0.0579,  \"motion\": 0.05208, \"frames\": 29},\n" +
  "  \"3\": {\"p\": 0.0176, \"shift\": 0.00555, \"motion\": 0.04331, \"frames\": 27},\n" +
  "  \"4\": {\"p\": 0.031,  \"shift\": 0.02905, \"motion\": 0.19167, \"frames\": 27}},\n" +
  " \"health\": {\"1\": {\"packets\": 103, \"rssi\": -56.0, \"fast_packets\": 0},\n" +
  "            \"2\": {\"packets\": 103, \"rssi\": -55.0, \"fast_packets\": 0},\n" +
  "            \"3\": {\"packets\": 102, \"rssi\": -70.0, \"fast_packets\": 0},\n" +
  "            \"4\": {\"packets\": 34,  \"rssi\": -83,   \"fast_packets\": 0}},\n" +
  " \"decision\": \"unknown\", \"p_bar\": 0.223, \"loo\": 0.2013,\n" +
  " \"excluded\": {}, \"rejected\": {}, \"fast_asked\": [],\n" +
  " \"model\": \"shift-logistic v1\", \"calibration\": \"b02325d428ff\",\n" +
  " \"evidence\": {\"file\": \"empty1.evidence.bin\", \"packets\": 342,\n" +
  "              \"sha256\": \"72e86e2d730db6f9...\"},\n" +
  " \"prev_hash\": \"299060b3f6ce10f0...\",\n" +
  " \"hash\": \"eabefbf7b34f52bf...\", \"sig\": \"cb14df4488fa7e48...\"}", 11);
table(s, [
  [H("Field"), H("Meaning")],
  ["nodes", "The numbers of each board in these 2 seconds. Node 2 has p = 0.83, the others are below 0.05."],
  ["health", "Packets received and signal strength (rssi) of each board. Node 4: only 34 packets at -83 dBm."],
  ["decision", "The Seed's answer for the room. Here \"unknown\": one board alone must not decide."],
  ["fast_asked", "Boards that were asked to sample fast in this reading. None here."],
  ["model, calibration", "Which scoring method and which empty-room measurement were used."],
  ["evidence", "Fingerprint of the 342 packets this record is based on. The packets are saved too."],
  ["prev_hash, hash, sig", "The link to the record before, and the Seed's signature."],
], { x: 8.1, y: 1.85, w: 4.7, colW: [1.5, 3.2], fontSize: 11, rowH: 0.55 });
next(s, "what the three investigators did with exactly this reading.");
s.addNotes(notes([
  "LINK: The previous slide said a case starts when a board is flagged. This is one such flagged reading as raw data.",
  "WHAT THIS SHOWS: One real record from the live empty-room run, as the Seed wrote it. Everything the tools return comes from records like this. Under 'nodes' are the numbers of each board: node 2 has a score of 0.83 while the other three are near zero. That is why node 2 is flagged. Under 'health' are the packet counts and signal strengths: node 4 delivers only 34 packets at minus 83 dBm, because it has no antenna. The Seed's decision is 'unknown', because one board alone must not decide. The last lines are the security part: a fingerprint of the 342 packets used, the link to the previous record, and the signature.",
  "SAY: \"This is what the raw data looks like: one signed record, as the Seed wrote it. Each board's numbers for these two seconds. Node 2 has a score of 0.83, the others are near zero, so node 2 is flagged. Below that, health numbers, the Seed's decision, and the signature that protects the record. The next slide shows what each investigator did with exactly this reading.\"",
]));

// =============================================================== Live example 1
s = pres.addSlide();
title(s, "That reading, step by step: the agent investigates node 2");
lines(s, ["t-2", "t-1", "t0 (flagged)", "t+1", "t+2", "t+3"],
  [{ name: "Node 2 (flagged)", values: [0.02, 0.01, 0.83, 0.69, 0.59, 0.09] }, { name: "Node 1", values: [0.02, 0.01, 0.02, 0.75, 0.04, 0.05] }, { name: "Node 3", values: [0.03, 0.04, 0.02, 0.53, 0.05, 0.03] }],
  { x: 0.6, y: 1.4, w: 5.5, h: 3.0, title: "Score p of each board over six readings (room empty)" });
table(s, [
  [H("Call"), H("What the agent did"), H("What it saw")],
  ["1", "compare_sensors", "Node 2 at 0.83, all others below 0.05"],
  ["2", "get_recent_evidence(node 2)", "Signal -55 dBm, 29 frames: healthy"],
  ["3", "request_fast_sampling(all, 6 s)", "Six 1-second readings per board. Node 2: 0.00, 0.07, 0.21, 0.92, 0.37, 0.00. All boards confirmed fast mode"],
  ["4", "get_recent_evidence(node 2)", "Node 2 back at 0.09"],
], { x: 6.3, y: 1.45, w: 6.5, colW: [0.6, 2.8, 3.1], fontSize: 11, rowH: 0.4 });
label(s, "The agent's answer as it was logged (JSON, evidence list shortened):", 0.6, 4.45, 6.1, 0.3, { fontSize: 11.5, bold: true });
code(s, 0.6, 4.78, 6.1, 2.15,
  "{\"cause\": \"transient_noise\", \"node_faulty\": false,\n" +
  " \"confidence\": 0.65,\n" +
  " \"evidence\": [\n" +
  "  {\"node\": \"B\", \"window\": \"t0\", \"field\": \"p\", \"value\": 0.834},\n" +
  "  {\"node\": \"B\", \"window\": \"f4\", \"field\": \"p\", \"value\": 0.921},\n" +
  "  {\"node\": \"B\", \"window\": \"f6\", \"field\": \"p\", \"value\": 0.003},\n" +
  "  {\"node\": \"B\", \"window\": \"t+3\", \"field\": \"p\", \"value\": 0.089}],\n" +
  " \"explanation\": \"B's high score faded by itself and a second\n" +
  "  brief spike during fast sampling also cleared ...\"}", 10);
table(s, [
  [H("Investigator"), H("Answer"), H("Right?")],
  ["True cause", "Brief noise. Nobody was in the room.", ""],
  ["Fixed rule (5 calls, 6 s)", "\"Real person\". At t+1 it saw node 1 at 0.75 and node 3 at 0.53 and took that as other boards agreeing.", "Wrong"],
  ["Learned policy (3 calls)", "\"Real person\".", "Wrong"],
  ["LLM agent (4 calls, 19.8 s)", "\"Brief noise\" (transient_noise in the log).", "Right"],
], { x: 6.9, y: 4.0, w: 5.9, colW: [1.9, 3.2, 0.8], fontSize: 11, rowH: 0.42 });
label(s, "The agent sees boards as shuffled letters, so it cannot know which board is which. Here B = node 2. Every number it cites was checked against what its tools had returned.", 6.9, 6.3, 5.9, 0.65, { fontSize: 10.5 });
next(s, "this is one case. What happens over all 63?");
s.addNotes(notes([
  "LINK: The record on the previous slide is reading t0 of this case. Here is what happened around it and what each investigator answered.",
  "WHAT THIS SHOWS: A real case from the empty-room run. Nobody was in the room. Node 2, the black line, jumped to 0.83. In the next reading two other boards also spiked for a moment, and then everything fell back.",
  "The agent made four calls. It compared the boards, looked at node 2's numbers, and then asked all boards for six seconds of fast sampling. The boards switched to fast mode and returned one reading per second. Node 2 spiked once more and dropped again. The agent concluded: brief noise. That is correct. It took about 20 seconds. The grey box is its answer exactly as logged: the cause, whether the board is faulty, a confidence, the numbers it relies on, and a short explanation. The windows f4 and f6 are fast-sampling readings. We check every cited number against what the tools returned.",
  "The fixed rule waited six seconds, saw two other boards above one half in one reading, counted that as agreement, and answered real person. Several false readings at the same moment look like agreement. That is the rule's weak spot.",
  "SAY: \"Here is one live case. The room is empty. Node 2, the black line, jumps to 0.83. The agent compares the boards, checks node 2, and then asks all boards to sample fast for six seconds. It sees one more short spike that clears by itself, and answers 'brief noise'. Correct. The fixed rule is fooled: while it waited, two other boards spiked for a moment, and it took that as agreement that a person is there.\"",
]));

// =============================================================== 16. Live results
s = pres.addSlide();
title(s, "Result on the 63 live cases: the rule and the agent are level");
chart(s, ["Fixed rule", "LLM agent", "Learned policy"],
  [{ name: "Right cause, of 63", values: [50, 51, 36] }],
  { x: 0.6, y: 1.4, w: 6.0, h: 4.0, max: 63, title: "Live cases with the right cause, out of 63" });
table(s, [
  [H("Investigator"), H("Right, of 63"), H("Share")],
  ["Fixed rule", "50", "79%"],
  ["LLM agent", "51", "81%"],
  ["Learned policy", "36", "57%"],
], { x: 6.9, y: 1.5, w: 5.9, colW: [3.3, 1.5, 1.1], fontSize: 14, rowH: 0.5 });
bullets(s, [
  { text: "Rule and agent: no difference. In 7 cases only the rule was right, in 8 only the agent.", bold: true },
  { text: "The learned policy is clearly behind both. That gap is far beyond luck." },
  { text: "The same order as on the recordings, where the rule had 71% and the agent 66%." },
], { x: 6.9, y: 3.7, w: 5.9, h: 1.7, fontSize: 13, gap: 6 });
label(s, "Honest note: 19 of the 63 cases are from the empty-room run, scored exactly as it ran. 44 are from the 20-minute session. Its first calibration was wrong (it started while I was still leaving the room), so we replayed its recorded packets at their real pace through the same receiver and agent, with a calibration taken from two clean empty stretches of the same recording, and without fast sampling.", 0.6, 5.6, 12.2, 1.2, { fontSize: 11.5 });
next(s, "level in total, but not in the same places. Split by true cause.");
s.addNotes(notes([
  "LINK: That was one case. This is the count over all 63.",
  "WHAT THIS MEANS: Out of 63 live cases the fixed rule named the right cause 50 times and the agent 51 times. That is no difference: there are 7 cases only the rule got right and 8 only the agent. The learned policy got 36, clearly behind.",
  "Be open about the note. 19 cases come from the empty-room run and are scored exactly as it ran. 44 come from the 20-minute session. Our start script began its calibration too early, so we replayed its saved packets at their real pace with a corrected calibration. Because fast sampling cannot be replayed, we do not know yet whether it makes the diagnosis better.",
  "SAY: \"Over all 63 live cases the rule was right 50 times and the agent 51. No difference. The learned policy got 36. One honest note: for the 20-minute session the first calibration was wrong, so those cases were re-analysed from the recorded packets with a corrected calibration. Now, the totals are level, but the two are right in different places.\"",
]));

// =============================================================== Live by cause
s = pres.addSlide();
title(s, "By true cause: each investigator fails somewhere else");
chart(s, ["Real person (4)", "Not in view (15)", "Brief noise (18)", "Faulty: node 4, no antenna (14)", "Faulty: disturbed boards (12)"],
  [{ name: "Fixed rule", values: [3, 15, 11, 14, 7] }, { name: "LLM agent", values: [4, 14, 18, 14, 1] }, { name: "Learned policy", values: [2, 12, 17, 5, 0] }],
  { x: 0.6, y: 1.4, w: 12.2, h: 3.5, max: 20, title: "Live cases with the right cause, by true cause (number of cases in brackets)" });
table(s, [
  [H("Where it went wrong"), H("What the investigator answered instead")],
  ["Fixed rule, brief noise: 7 of 18 wrong", "\"Real person\" in all 7. Another board happened to spike in the same seconds."],
  ["LLM agent, disturbed boards: 11 of 12 wrong", "\"Real person\" in all 11. The disturbed board looked healthy and confident."],
  ["Learned policy, node 4: 9 of 14 wrong", "\"Not in view\" in 9. It had learned thresholds that fit the earlier sessions only."],
], { x: 0.6, y: 5.0, w: 12.2, colW: [4.4, 7.8], fontSize: 12.5, rowH: 0.42 });
label(s, "Node 4 is easy for the rule and the agent: its weak signal (-82 dBm) gives it away in one look.", 0.6, 6.7, 12.1, 0.3, { fontSize: 12 });
next(s, "accuracy is one half. The question was about efficiency.");
s.addNotes(notes([
  "LINK: The totals were level. Split by true cause, the differences appear.",
  "WHAT THIS MEANS: The same 63 live cases by true cause. The number in brackets is how many cases there are. For a real person and for a board that is simply out of view, the rule and the agent are both good. Brief noise is the rule's weak spot: 11 of 18, against 18 of 18 for the agent. Node 4 is easy for both. Disturbed boards are the agent's weak spot: 1 of 12, against 7 for the rule.",
  "The table says what each one answered instead. The rule's seven misses are all 'real person': another board spiked in the same seconds. The agent's eleven misses are also all 'real person': it believed the disturbed board. The learned policy called node 4 'not in view' nine times.",
  "SAY: \"Split by true cause. For a real person or a board out of view, rule and agent are both good. Brief noise fools the rule: 11 of 18, against 18 of 18 for the agent. Disturbed boards fool the agent: 1 of 12, against 7 for the rule. And in both cases the wrong answer was the same: 'real person'. The rule believes a coincidence. The agent believes a confident board.\"",
]));

// =============================================================== Live efficiency
s = pres.addSlide();
title(s, "Efficiency: the agent needed more measurements and more time");
chart(s, ["1 call", "2 calls", "3 calls", "4 calls", "5 calls", "6 calls"],
  [{ name: "Fixed rule", values: [18, 0, 0, 0, 45, 0] }, { name: "LLM agent", values: [0, 3, 2, 10, 41, 7] }, { name: "Learned policy", values: [0, 5, 43, 15, 0, 0] }],
  { x: 0.6, y: 1.4, w: 6.3, h: 3.4, max: 50, title: "How many calls a live case needed (number of cases, of 63)" });
chart(s, ["Fixed rule", "LLM agent", "Learned policy"],
  [{ name: "Seconds", values: [4.3, 13.3, 3.7] }],
  { x: 7.1, y: 1.4, w: 5.7, h: 3.4, max: 16, fmt: "0.0", title: "Seconds from the flag to the answer (average)" });
table(s, [
  [H("63 live cases"), H("Fixed rule"), H("LLM agent"), H("Learned policy")],
  ["Calls per case (average)", "3.9", "4.8", "3.2"],
  ["Cases in which it waited for more readings", "45", "47", "39"],
  ["Cost per case", "none", "about 1.8 cents", "none"],
  ["Conclusions citing a number no tool had shown", "none possible", "0", "none possible"],
], { x: 0.6, y: 4.9, w: 7.6, colW: [3.6, 1.3, 1.4, 1.3], fontSize: 12, rowH: 0.36 });
bullets(s, [
  { text: "The rule stops after 1 call when the health check already decides (18 cases). The agent never stopped after 1 call.", bold: true },
  { text: "The agent began with compare_sensors in 60 of 63 cases and mostly followed one routine: compare, look, wait, look again." },
  { text: "The rule's time is pure waiting for readings. The agent also needs time to think, and fast sampling adds about 10 seconds when it is used (15 of 63 cases)." },
  { text: "What the agent gives in return is caution: it called no healthy board faulty (the rule 1, the learned policy 3 of 37)." },
], { x: 8.4, y: 4.9, w: 4.4, h: 2.1, fontSize: 11, gap: 3 });
next(s, "one of the cases the agent got wrong.");
s.addNotes(notes([
  "LINK: The research question is about efficiency, so this is the central slide.",
  "WHAT THIS MEANS: The left chart shows how many calls each live case needed. The fixed rule, in black, needs one look in 18 cases, when the health check already decides, and five otherwise. The agent, in grey, used five or six calls in 48 of 63 cases and never stopped after one. On average 4.8 against 3.9. In time the gap is larger: 13 seconds from flag to answer against 4, because the language model itself needs time to think.",
  "A reminder on counting: only the agent really calls tools through MCP. For the rule and the learned policy we count how many of the same tool outputs they read.",
  "The right chart is time: 13 seconds from the flag to the answer for the agent, about 4 for the other two. For the rule that time is only the six seconds of waiting, in the cases where it waits. What the agent gives in return is caution: it did not call a single healthy board faulty.",
  "SAY: \"Now the actual question: efficiency. The answer is no. The fixed rule needs one look when the case is obvious. The agent never stopped that early: it used five or six calls in most cases. 4.8 calls against 3.9, and 13 seconds against 4. What the agent does better is caution: it did not blame a single healthy board, and it never claimed anything it had not measured.\"",
]));

// =============================================================== 17. Example 2
s = pres.addSlide();
title(s, "A live case the agent got wrong: a board I had just disturbed");
lines(s, ["t-2", "t-1", "t0 (flagged)", "t+1", "t+2", "t+3"],
  [{ name: "Node 1 (flagged, antenna disturbed)", values: [0.94, 0.94, 0.95, 0.98, 0.99, 0.97] }, { name: "Node 2", values: [0.61, 0.61, 0.28, 0.20, 0.27, 0.26] }, { name: "Node 3", values: [0.09, 0.55, 0.31, 0.38, 0.29, 0.37] }, { name: "Node 4 (no antenna)", values: [0.06, 0.09, 0.01, 0.03, 0.29, 0.05] }],
  { x: 0.6, y: 1.4, w: 6.0, h: 3.7, title: "Score p of each board over six readings" });
bullets(s, [
  { text: "I had pulled node 1's antenna a little earlier and was sitting still in the middle of the room." },
  { text: "Node 1 stays at 0.94 to 0.99. The other boards are below 0.5 from t0 on. Node 1 is alone." },
  { text: "Node 1's health looks perfect: signal -43 dBm, 42 to 76 frames, values that change a little each time.", bold: true },
], { x: 6.9, y: 1.5, w: 5.9, h: 2.3, fontSize: 13, gap: 6 });
table(s, [
  [H("Investigator"), H("Answer"), H("Right?")],
  ["True cause", "Faulty hardware: node 1 had been disturbed and never returned to normal.", ""],
  ["Fixed rule", "\"Faulty hardware\". Node 1 stayed alone for three more readings.", "Right"],
  ["LLM agent (5 calls, 11 s)", "\"Real person\". Node 1 \"stays high across all six readings, with values that vary naturally, normal signal strength and ample frames, so a person near its path is the most likely cause\".", "Wrong"],
], { x: 0.6, y: 5.2, w: 12.2, colW: [2.4, 8.6, 1.2], fontSize: 12, rowH: 0.42 });
label(s, "From these numbers alone, a disturbed board and a board with a person next to it look the same.", 6.9, 3.9, 5.9, 0.9, { fontSize: 14, bold: true });
next(s, "what all of this adds up to.");
s.addNotes(notes([
  "LINK: The agent found fewer real faults because it believed disturbed boards. This is one of those eleven cases.",
  "WHAT THIS SHOWS: A real live case. I had disturbed node 1's antenna and was sitting in the middle of the room. Node 1, the black line, reports a steady high score. The other boards are low. The agent made five calls and saw a board with normal signal strength, plenty of frames and naturally varying values. Everything about it looks healthy. It concluded that a person must be next to node 1.",
  "The fixed rule has a blunt test: a board that is alone and stays alone for three more readings is called faulty. Here that was right. But the same test is wrong when a person really sits next to one board, which is why the rule blamed real-person cases in the recorded data. The numbers themselves do not separate the two situations. One would need to know where the person is, or recalibrate.",
  "SAY: \"Here is one of the cases the agent missed. I had just disturbed node 1's antenna. Node 1, the black line, reports a steady high score, alone. Its signal strength and frame count look perfectly healthy. The agent reasoned: healthy board, steady reading, so a person is next to it. Wrong. The rule's blunt test, alone for three more readings means faulty, was right here. From these numbers the two situations simply look the same.\"",
]));

// =============================================================== 18. What we found
s = pres.addSlide();
title(s, "What we found");
table(s, [
  [H("Question"), H("What the live test says")],
  ["Can an agent settle a disagreement between sensors by choosing its own measurements?", "Yes. It named the right cause in 81% of the live cases and never claimed a number it had not measured."],
  ["Is it more efficient than a fixed procedure?", "No. Same accuracy, more calls, about three times the time, and it needs the internet and money."],
  ["Does language-model planning add value at all?", "Yes, as caution. It is not fooled by coincidences and it does not blame healthy boards."],
  ["Where does it fail?", "It believes a confident board. A board we had disturbed fooled it almost every time."],
  ["Is a learned policy an alternative?", "Not yet. It is the cheapest and runs on the Seed, but what it learned did not carry over to a new session."],
], { x: 0.6, y: 1.45, w: 12.2, colW: [4.6, 7.6], fontSize: 14, rowH: 0.72 });
label(s, "What follows from this: let the cheap fixed rule decide, and ask the agent only before a board is blamed. Their weak spots are opposite, so they can cover each other.", 0.6, 5.95, 12.2, 0.8, { fontSize: 15, bold: true });
next(s, "the limits of this study.");
s.addNotes(notes([
  "LINK: Accuracy, weak spots, efficiency and one failure have been shown. This slide turns them into answers.",
  "WHAT THIS MEANS: The findings as answers to five questions, without repeating the numbers. The agent can do the job: it is as accurate as the fixed procedure and it never made an unsupported claim. But it is not more efficient, which was our research question. Its value is caution. Its weakness is that it trusts a board that looks healthy and confident. The learned policy is not ready.",
  "The last line is a design suggestion that follows from the opposite weak spots. We tried it once on the recorded cases: wrongly blamed healthy boards went from 12 to 6, but 6 real faults were missed. It needs a proper test on new data.",
  "SAY: \"So what did we find? Can an agent settle these disagreements by choosing its own measurements? Yes. Is it more efficient than a fixed procedure? No: same accuracy, more calls, three times the time. Does it add value? Yes, as caution. Where does it fail? It believes a confident board. And the learned policy is not ready yet. What follows: let the cheap rule decide, and ask the agent only before a board is blamed.\"",
]));

// =============================================================== 19. Limits and next
s = pres.addSlide();
title(s, "Limits, and what comes next");
bullets(s, [
  { text: "Limits", bold: true, nobullet: true, fontSize: 20, gap: 6 },
  { text: "One room, one person, six runs. The numbers show where each method fails. They are not general accuracy figures." },
  { text: "40 of the 146 recorded cases are faults we created from real readings." },
  { text: "The live session had a wrong first calibration and was re-analysed from its recorded packets." },
  { text: "One LLM (Claude Sonnet) over the internet, with one instruction text. A local LLM on the laptop was not tested." },
  { text: "Fast sampling works, but we have not measured whether it improves the diagnosis." },
], { x: 0.7, y: 1.5, w: 5.8, h: 4.7, fontSize: 14.5, gap: 8 });
bullets(s, [
  { text: "Next steps", bold: true, nobullet: true, fontSize: 20, gap: 6 },
  { text: "Repeat the live session with a clean calibration and measure the effect of fast sampling." },
  { text: "Give the investigators more to go on: where each board is, and similar past cases to compare with." },
  { text: "Test the combination: the rule decides, the agent is asked before a board is blamed." },
  { text: "Recalibrate automatically when the room is known to be empty. A disturbed board only recovers that way." },
  { text: "Record many more sessions and train the learned policy again." },
  { text: "Try a local LLM with the same tools." },
], { x: 6.8, y: 1.5, w: 6.0, h: 5.0, fontSize: 14.5, gap: 7 });
s.addText("Questions?", { x: 0.7, y: 6.4, w: 5, h: 0.6, fontSize: 24, bold: true, isTextBox: true, margin: 0 });
s.addNotes(notes([
  "WHAT THIS MEANS: The limits, stated plainly, and the next steps that follow from the results. Everything is from one room with one person. The most useful next experiment is a clean live session that measures whether fast sampling helps. The second next step answers the two unsolved situations: with knowledge of where each board is, or with similar past cases, a method could tell a disturbed board from a board with a person next to it.",
  "SAY: \"The limits: one room, one person, some cases we created, and one language model over the internet. Next: a clean live session to measure whether fast sampling helps, giving the investigators knowledge of where the boards are, testing the combination of rule and agent, and recording many more sessions. Thank you. Questions?\"",
  "LIKELY QUESTIONS. 'Why did the agent not save tool calls?' It followed a habit: compare, look, wait, look again. It asked to wait in 134 of 146 cases, also when the health check alone would have been enough. 'Why did the agent fail on disturbed boards?' A disturbed board reports a steady high score with healthy signal strength, exactly like a board with a person next to it. 'Why not a local LLM?' Time. The tools are standard MCP, so a local model can be connected without changing them. 'How do you know the true cause?' From my key presses during the sessions and from knowing which board was broken when. 'Is the data protected?' Yes: every packet is signed and fresh, 342 attack packets were all rejected, and the Seed signs its decisions in a chain an agent can verify through MCP tools.",
]));

pres.writeFile({ fileName: "/Users/sanjib/codes/cognitum/research/Two-projects-15min-presentation.pptx" }).then((f) => console.log("wrote", f));
