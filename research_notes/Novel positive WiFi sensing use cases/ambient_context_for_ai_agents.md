# Ambient, non-identifying physical context as an input to AI assistants, agents and robots (state of knowledge, 13 October 2026)

Reading notes for the report writer:

- Verification depth. Four pages were fetched and read directly: the RuView README, RuView ADR-124, the Espressif RainMaker MCP blog post, and the Article 14 page on artificialintelligenceact.eu. Everything else below comes from web-search result summaries of the linked page, not from a full read of the paper. Numbers from those (sample sizes, percentages) should be re-checked against the source before they are quoted in a final report.
- Dates given are the publication date of the source, where known. "As of Oct 2026" means "not found in searches run on 13 Oct 2026".
- A "gap" here means "no result in a small number of targeted searches". It is not proof of absence. Search terms are listed in the last section so the claims can be re-tested.

## 1. Proactive and context-aware assistants: deciding WHEN to speak, interrupt, defer or stay silent

### Takeaway
The interruptibility literature already says that movement between activities and the presence of other people are among the strongest predictors of a good moment for a home assistant to speak, but the 2025 generation of proactive LLM agents gets its context from wearables, AR glasses and cameras, not from room-level camera-free sensing. Cameras and microphones are consistently the least accepted home sensors; RF sensors rank among the most accepted in the one study found that compared them.

### Cited Findings
- Cha et al., "Hello There! Is Now a Good Time to Talk?" (IMWUT vol. 4 no. 3, 2020): one-week field study, 40 students in dormitories, 3,572 in-situ reports via a voice experience-sampling smart speaker. Key determinants of opportune moments were personal factors (busyness, mood, dual-task resource conflict) plus home routine factors including user mobility and social presence. Conclusion: smart speakers should manage conversation timing dynamically from context. — [KAIST PDF](https://ic.kaist.ac.kr/files/papers/cha2020hello.pdf); [KAIST record](https://koasas.kaist.ac.kr/handle/10203/277052)
- A 2019 study used a depth camera to detect activity transitions at home and found acceptability of a proactive prompt relates to activity patterns before and after a transition. — [Springer](https://link.springer.com/10.1007/978-3-030-22646-6_39)
- KAIST 2024 follow-up: three-week field study, 28 participants, on opportune moments for longer (over one minute) smart-speaker interactions; states that understanding of such moments "remains limited". — [KAIST PDF](https://ic.kaist.ac.kr/files/papers/kim2024interrupting.pdf)
- ContextAgent (arXiv 2505.14668, May 2025): "context-aware proactive LLM agents with open-world sensory perceptions"; sensing comes from wearables (egocentric video and audio). — [arXiv](https://arxiv.org/html/2505.14668v1)
- ProAgent (arXiv 2512.06721, Dec 2025): tiered sensing (always-on low-cost sensors plus on-demand costly ones) feeding an LLM reasoner; runs on AR glasses with an edge server; reports up to 33.4% higher proactive prediction accuracy than baselines. — [arXiv](https://arxiv.org/abs/2512.06721)
- Sensible Agent (Google, UIST 2025): framework for unobtrusive proactive AR agents that chooses both what to offer and how to deliver it; relies on egocentric cameras and multimodal models; motivated by voice prompts being "disruptive or socially awkward". — [Google Research](https://research.google/pubs/sensible-agent-a-framework-for-unobtrusive-interaction-with-proactive-ar-agent/)
- A Korean UX study (Aug 2025) of LLM-based proactive agents in smart-home automation stresses personalised suggestion delivery and transparent refinement from user feedback. — [Sookmyung repository](https://scholarworks.sookmyung.ac.kr/item/b7fcfd29-1b1c-485e-ac46-f9d56f1558f4)
- Older foundation: Fogarty et al. (CHI 2003) and Ho and Intille (CHI 2005) on sensor-based interruptibility and using activity transitions to reduce interruption burden. — [Fogarty CHI 2003](https://homes.cs.washington.edu/%7Ejfogarty/publications/chi2003.pdf); [Ho and Intille CHI 2005](https://www.interruptions.net/literature/Ho-CHI05-p909-ho.pdf)
- Amazon Echo presence detection (current help pages): some Echo devices emit ultrasound and use their microphones to detect presence nearby; processing is on-device, then "a signal" is sent to the cloud so the feature can run; Echo Show models can add on-device camera-based detection; "Personal Presence Detection" uses Visual ID to start personalised routines; presence detection powers "Adaptive Content" by default on Echo Show. — [Amazon: What is presence detection](https://digprjsurvey.amazon.com/csad/help/node/GSR22RYDWS3KBUYW); [Amazon: Echo Show 8/11 (2025)](https://digprjsurvey.amazon.co.uk/csad/help/node/TCJbOVLXwPOhPDBezd); [Amazon: occupancy routines](https://digprjsurvey.amazon.com/csad/help/node/GCDDK2AGHRZS6N5X)
- Home Assistant 2025.7 (2 July 2025) added a local "Ask Question" action for voice satellites (`assist_satellite.ask_question`); `assist_satellite.start_conversation` lets an automation make a satellite speak first and then listen, and requires an LLM-type conversation agent. So "house speaks first when a presence sensor fires" is a supported building block, with the timing decision left to the user's automation. — [HA 2025.7 release notes](https://www.home-assistant.io/blog/2025/07/02/release-20257/); [start_conversation docs](https://www.home-assistant.io/actions/assist_satellite.start_conversation/); [ask_question docs](https://www.home-assistant.io/actions/assist_satellite.ask_question/)
- Sensor acceptance, home dementia care (Frontiers in Digital Health, Oct 2023): RF sensors (radar) and light sensors rated most acceptable; cameras and audio sensors (microphones, smart speakers) least acceptable. — [DOAJ record](https://doaj.org/article/1b8f8bfc5d2c4ab0a36994f8a8fd2635)
- Japan survey (Sensors, June 2023, n=400 older solo/couple households): cameras and microphones faced "slightly strong resistance"; door/window, temperature, gas/smoke and water-flow sensors did not. — [PMC](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10305305/)
- Gerontechnology study (119 participants): 60% reported privacy or security concerns about unobtrusive in-home monitoring, and concern rose after one year of participation. — [Gerontechnology](https://journal.gerontechnology.org/currentIssueContent.aspx?aid=1816)
- A separate dementia study reported participants did not want cameras at home, and sensor faults led to the system being switched off repeatedly. — [Gerontechnology PDF](https://journal.gerontechnology.org/archives/c1a4d5bd49484152b174d8b81a0cf8a4.pdf)

### Inferences
- The two context features the student's nodes produce natively (doorway crossings with direction, which are transitions; and count greater than one, which is social presence) are the same two home-routine factors Cha et al. found to matter. That is a direct, citable justification for using them as a speak/defer signal.
- The LLM-era proactive-agent papers found are body-worn and camera-first. A room-installed, camera-free timing signal for a stationary home or lab assistant is a different deployment point and was not found.
- Honest limit: the mechanism is not new. Home Assistant users already trigger spoken announcements from PIR or mmWave sensors, and Amazon ships ultrasound presence for adaptive content. Any novelty would have to be in the policy (an LLM deciding speak, defer, batch or stay silent from a transition stream) and in an evaluation of it, not in "presence triggers speech".
- Honest limit: personal factors (busyness, mood) were as important as routine factors in Cha et al. Presence events cannot see those; a phone or wearable sees more of them.
- The acceptance evidence favours RF over cameras and microphones, but no survey found asked about WiFi sensing by name, and concern rising after a year of monitoring is a warning that "camera-free" does not end privacy concern.

### Gaps
- No 2025 to 2026 study found on timing of LLM-driven proactive voice assistants in homes using room-level sensing.
- No acceptance survey found that names WiFi CSI sensing specifically, or that gives side-by-side percentages for camera, microphone, radar and WiFi.
- Google Home / Gemini for Home presence behaviour and guest handling: no results returned; not assessed.
- Alexa+ specific (2025 to 2026) proactive behaviour and how it treats guests: not found.

## 2. LLM-based smart-home and building agents (2023 to 2026): sensor context consumed and failure modes that occupancy context would fix

### Takeaway
Published LLM smart-home agents and benchmarks are overwhelmingly about device state and command execution; occupancy appears as one sensor among many and its weakness is documented (Sasha names "entryway motion used as a proxy for occupancy" as a failure mode). No benchmark found tests whether an agent behaves correctly with respect to who is physically in the room.

### Cited Findings
- Sasha (arXiv 2305.09802, 2023): catalogues seven failure modes of LLM-generated smart-home action plans. One is poor sensor choice for persistent goals, with the example of treating entryway motion as a proxy for occupancy. Others: targeting irrelevant devices, hallucinating devices not in the home, settings that ignore time of day. — [arXiv](https://arxiv.org/pdf/2305.09802)
- SAGE (arXiv 2311.00772, 2023): tiered failure analysis (command understanding, planning, tool selection, tool population) across GPT-4, GPT-4 Turbo, GPT-3.5, Lemur, Claude 2.1; not occupancy-focused. — [arXiv](https://arxiv.org/pdf/2311.00772)
- SimuHome (arXiv 2509.24282; ICLR 2026): Matter-based simulator and benchmark, 600 episodes; error taxonomy includes environment-perception failures, intent-inference errors and temporal-reasoning errors. — [arXiv](https://arxiv.org/pdf/2509.24282); [ICLR 2026 listing](https://mlanthology.org/iclr/2026/seo2026iclr-simuhome/)
- HomeBench (arXiv 2505.19628, 2025): valid and invalid instructions across single and multiple devices; main failure types are unfaithfulness, in-context attention errors and key errors. — [arXiv](https://arxiv.org/pdf/2505.19628)
- SmartBench (arXiv 2603.06636, March 2026): tests whether LLMs detect anomalous device states and behavioural contexts. — [summary listing](https://fugumt.com/fugumt/paper_check/2603.06636v1)
- SMH-Bench (listed as arXiv 2606.01912, June 2026): 1,100 tasks, 7 categories, 22 subcategories, agents acting in simulated homes. — [papers.cool listing](https://papers.cool/arxiv/2606.01912)
- Home Assistant's LLM API exposes to the model exactly the entities the user has marked as exposed; the model cannot do administrative tasks. A forum report describes a model with 300+ exposed entities dumping the entity list instead of answering. — [HA developer docs](https://developers.home-assistant.io/docs/core/llm/); [HA LLM API blog, 20 May 2024](https://developers.home-assistant.io/blog/2024/05/20/llm-api); [HACF forum](https://forum.hacf.fr/t/gerer-programmatiquement-les-entites-exposees-pour-assist-ollama-api-websocket/76784)
- Matter Occupancy Sensing cluster (0x0406) has feature bits for Radar (bit 5) and RF Sensing, "sensing based on RF signal analysis" (bit 6), plus an OccupancyChanged event feature; one binding attributes these to Matter 1.4 section 2.7, another reference cites spec 1.6. A CSA-certified Thread radar presence sensor is listed against spec 1.4. — [matteralpha cluster reference](https://www.matteralpha.com/cluster/occupancy-sensing); [binding docs](https://crystaldoc.info/github/spider-gazelle/matter/develop/Matter/Cluster/OccupancySensingCluster.html); [CSA product listing](https://csa-iot.org/csa_product/radar-presence-sensor/)
- A WiFi-radar patent notes that most existing WiFi presence algorithms rely on detecting any motion, which is the same motionless-person limit the student's nodes have. — [USPTO 12601827](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12601827)

### Inferences
- The standard already has a slot for the student's signal: a Matter occupancy sensor with the RF Sensing feature bit. What Matter carries is a per-device occupied/unoccupied bit; it does not carry count, direction of crossing or a signed history. Those three are what the Seed adds on top.
- Benchmarks treat the home as a set of device states. "Is a person here, how many, did someone just arrive" is not a first-class variable in SimuHome, HomeBench or SMH-Bench as described. A small occupancy-conditioned task set (same instruction, different correct action depending on who is in the room) would be an addition, not a replication.
- The failure modes the brief lists (acting on an empty room, announcing private information with a guest present, appliances running around people) are plausible but were not found documented as measured failure rates in any paper searched. They should be presented as design hazards, not as established findings.

### Gaps
- No paper found that measures how often LLM home agents act wrongly because of missing or wrong occupancy context.
- Robot vacuums and other appliances avoiding occupied rooms via a shared occupancy signal: the search returned nothing on this; not assessed either way.
- Whether Alexa+ or Gemini for Home pass occupancy to the language model as context: not found.
- Exact Matter version that introduced the RF Sensing feature bit: sources disagree (1.4 versus a page citing 1.6); check the CSA specification.

## 3. Privacy-preserving personalisation: "someone else is in the room" as a signal to withhold sensitive output

### Takeaway
The idea is well described in patents and in one camera-based research system, but the shipping products found still use a manual switch or voice identification, and no research prototype was found that uses a camera-free occupancy count to gate what an LLM assistant says or shows. This is one of the stronger openings, with the caveat that the concept itself is patented prior art.

### Cited Findings
- Patent family "System, device and method for enforcing privacy during a communication session with a voice assistant" (US 10831923 and 11651100): enables or disables private-data output depending on whether one or more people are present and whether the environment meets "predetermined privacy criteria", including the case of one person present who is not the authenticated user. — [US 10831923](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10831923); [US 11651100](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11651100)
- Patent "Privacy awareness for personal assistant communications" (US 11494502 and 12314412): detects other people through audio analysis and also says wireless signals can be captured and analysed to determine proximity; a device in a shared space may default to a public setting unless signals show the user is alone. — [US 11494502](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11494502); [US 12314412](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12314412)
- Patent US 10754714: a smart speaker acting on the presence of an unauthorised person, on the premise that private information "should only be provided to a user if they are alone or with a trusted group". — [US 10754714](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10754714)
- Shipping behaviour, Google Home: personal results on speakers and displays are a per-device on/off setting tied to Voice Match; turning Voice Match off turns personal results off. No automatic "other people present" detection is described. — [Google Home help](https://support.google.com/googlehome/answer/16687976)
- EDPS TechDispatch on smart speakers (July 2019): current designs "do not offer yet proper access control to personal data". — [EDPS](https://edps.europa.eu/sites/default/files/publication/19-07-19_techdispatch_smart_speakers_en.pdf)
- Brudy, Ledo and Greenberg, "Is Anyone Looking?" (CHI 2014): senses a passer-by's position relative to user and large display, warns the user, and can black out personal windows or only the regions the onlooker can see; the user can also invite the onlooker in. — [University of Calgary](https://prism.ucalgary.ca/items/9e6cf18f-b4c7-4ce7-8130-3697e82fb9a1/full)
- Sony Ericsson patent (reported by New Scientist): blank the screen when more than one face is in view; face recognition to exempt trusted friends. — [Memex summary](https://memex.naughtons.org/?p=11127)
- USPTO "Viewer authorization for display panels": blur or black out on an unauthorised viewer; notes the misfire case where the second viewer is a wanted collaborator. — [US 12613946](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12613946)
- EyeSpot (Khamis et al., 2018): gaze-following visible spot on a phone, rest masked. — [LMU PDF](https://www.medien.ifi.lmu.de/pubdb/publications/pub/khamis2018mti/khamis2018mti.pdf)
- Bystander norms: a vignette survey of 761 US participants found recipients and purposes matter most; sharing interaction logs was more acceptable than audio or video; smart-speaker data less acceptable than camera or door-lock data. — [NSF PAR](https://par.nsf.gov/biblio/10608302)
- A systematic review of smart-home bystanders (guests, short-term tenants, domestic workers) catalogues concerns and design solutions; listed with public release 14 Oct 2026, so full text may not be open yet. — [NSF PAR](https://par.nsf.gov/biblio/10646652)
- PoPETs 2021 paper on "incidental users" of smart-home devices; findings not retrieved. — [PDF](https://users.cs.northwestern.edu/~srutib/papers/popets2021-incidental-users.pdf)
- Malkin et al. (PoPETs 2019, 116 smart-speaker owners): almost half did not know recordings were stored permanently; about a quarter had reviewed their interactions. — [PoPETs](https://petsymposium.org/popets/2019/popets-2019-0068.pdf)

### Inferences
- Existing approaches detect the extra person with the very sensors people object to (camera face count, microphone voice analysis). A doorway-crossing ledger gives "count is now two or more" without either. That substitution, applied to an LLM agent's output channel, was not found.
- The doorway ledger partly escapes the motionless-person limit: a guest who entered and then sat still is still counted, because the count comes from entries minus exits. The failure case is a missed crossing, which makes the count drift. A sound design fails closed: when the count is uncertain, withhold.
- No identity means the guard cannot tell a spouse from a stranger. Prior art flags this exact tension (trusted-friend exemption, wanted collaborator). A realistic design is "count greater than one means ask before disclosing", not "count greater than one means refuse".
- This is distinct from the excluded "presence as a security permission for agents": it is about audience-appropriate output (what is said aloud or shown), set by the resident for their own comfort, not about authorising agent actions.
- Honest alternative: a phone or earbuds give a private output channel that makes the guard unnecessary for one user. The guard matters only for shared-room outputs: speakers, wall displays, TVs, robots.

### Gaps
- No peer-reviewed prototype found of occupancy-count-gated disclosure for a voice or LLM assistant; no user study of how residents want such a guard to behave.
- Whether any vendor has shipped the patented behaviour: not found; patents are not evidence of products.
- No study found on whether a bystander's presence changes what users ask assistants (self-censorship).

## 4. Consent and recording: meeting transcription, always-on AI devices, all-party consent

### Takeaway
Consent handling for late joiners exists for online meetings (Gong, Teams) but not for physical rooms, where in-room notetakers and always-on wearables have no way of knowing that a new person has walked in. Limitless planned a voice-based "Consent Mode" for this and never shipped it. An arrival event that pauses capture and triggers a consent prompt was not found as a product or paper.

### Cited Findings
- Brewer v. Otter.ai, N.D. Cal., Case No. 5:25-cv-06911-EKL, filed 15 Aug 2025: plaintiff, not an Otter account holder, alleges he was recorded in a Zoom meeting on 24 Feb 2025; claims under federal ECPA and California CIPA; alleges Otter asks only the host for consent, shifts the duty to account holders, and shows no notice to participants; seeks over $5 million. Allegations are unproven; no binding rulings as of the sources' dates. — [Fisher Phillips](https://www.fisherphillips.com/en/news-insights/new-lawsuit-highlights-concerns-about-ai-notetakers.html); [MoFo, 20 Feb 2026](https://www.mofo.com/resources/insights/260220-a-mofo-privacy-minute-q-a-wiretapping-theories-reach-ai-notetakers); [ppc.land](https://ppc.land/otter-ai-faces-class-action-lawsuit-for-unauthorized-meeting-recording/)
- Fireflies.ai faces two separate biometric-privacy suits in Illinois; commentators advise disclosing notetaker use and getting affirmative consent from all participants. — [tl;dv summary](https://tldv.io/blog/ai-meeting-recorder-lawsuits/); [HR Executive](https://hrexecutive.com/a-lawsuit-over-ai-notetakers-should-be-on-every-hr-leaders-radar/)
- One legal-explainer source says eleven US states including California, Florida and Illinois require all-party consent for audio recording. This is a secondary blog source; the count varies between summaries. — [memx blog](https://memx.app/blog/ai-wearable-recording-consent-law/)
- Gong: if a participant declines, recording stops; if a participant joins late and declines, the part recorded before they joined is still analysed and kept. — [Gong help](https://help.gong.io/docs/faqs-for-recording-consent.md)
- Microsoft Teams requires explicit consent from participants when recording or transcription starts; a university IT notice states Teams Rooms are not affected by this change. — [USNH knowledge base](https://td.usnh.edu/TDClient/60/Portal/KB/ArticleDet?ID=5030)
- Fireflies supports pause and resume by chat or voice command and marks the pause in the transcript. — [Fireflies guide](https://guide.fireflies.ai/articles/7003995379-Recording+Consent+and+Meeting+Compliance+in+Fireflies%3A+Opt-In%2C+Opt-Out%2C+and+Controls)
- Limitless pendant: a planned "Consent Mode" that would detect new voices and ask permission before recording never shipped; after Meta's acquisition the service was shut down in the EU, UK, Brazil, South Korea, Israel and Turkey. — [fast.io review, 2026](https://www.fast.io/resources/limitless-ai-review-2026.md)
- Meta was reported (FT, July 2026) to be testing glasses that continuously sample audio; Meta said raw audio would not be stored though metadata could be. — [Let's Data Science summary](https://letsdatascience.com/news/meta-tests-always-on-ai-glasses-for-recall-3f774e8e)
- CISPA "See Me If You Can" (April 2026): multi-layer bystander-privacy protocol with consent-based restoration for camera glasses; 18 wearers and bystanders; bystanders saw opt-in as essential and wanted stronger anonymisation. — [CISPA](https://cispa.de/en/research/publications/105070-see-me-if-you-can-a-multi-layer-protocol-for-bystander-privacy-with-consent-based-restoration)
- A 2026 lifelog-memory benchmark paper notes always-on microphones inherently capture colleagues, family and strangers, and cites GDPR and wiretap law. — [arXiv 2604.11182](https://arxiv.org/pdf/2604.11182)

### Inferences
- The physical-room case is a real hole: the Teams consent change reportedly does not reach Teams Rooms, and online tools key consent to a participant list that a physical room does not have. A doorway "entered" event is the physical equivalent of "participant joined".
- Limitless tried to solve it with voice detection, which needs the microphone to be listening in order to decide whether it may listen. A non-audio arrival signal avoids that circularity. This is the cleanest argument for the student's sensor in this area.
- The signed log adds something specific here: evidence that capture was paused at the arrival and resumed only after a prompt. That is a record of the consent process, not of agent actions, so it is different from the excluded "flight recorder" idea, but the overlap should be acknowledged.
- It also differs from the excluded "physical consent button": the trigger is automatic and comes from the arrival, and the response can be spoken, on screen, or by leaving.
- Limits: no identity, so the system cannot know whether the newcomer already consented earlier; a person who was already in the room and motionless before the session started may be missed unless the entry ledger was already running. Legal sufficiency of any such mechanism is untested and would need legal review.

### Gaps
- No product, patent or paper found that gates in-room recording on occupancy or door events. One search only; room-AV vendor documentation (Teams Rooms, Zoom Rooms, Cisco people-count APIs) was not checked and is the most likely place for counter-evidence.
- No peer-reviewed HCI study found on bystander consent for Friend, Bee or Limitless audio pendants.
- Primary-source list of all-party-consent states not retrieved; state count should be confirmed from a legal primary source.

## 5. Human oversight of AI systems: evidencing that an overseer was actually present

### Takeaway
The EU AI Act requires that high-risk systems can be effectively overseen by people "during the period in which they are in use", and practitioners recommend logging oversight events, but no research was found on evidencing physical presence of an overseer. One commercial product pitches "authenticated human presence" confirmation logs. Because the student's sensor has no identity, it can only show that somebody was in the room, which is weak evidence of oversight; this area ranks low.

### Cited Findings
- Article 14(1): high-risk AI systems shall be designed so that "they can be effectively overseen by natural persons during the period in which they are in use". 14(3): measures "commensurate with the risks, level of autonomy and context of use". 14(4): overseers must be enabled to stay aware of automation bias, to decide not to use the system, and to interrupt it "through a 'stop' button or a similar procedure" that brings it to a halt in a safe state. 14(5): for Annex III point 1(a) systems, no action on an identification unless "separately verified and confirmed by at least two natural persons". — [artificialintelligenceact.eu, Article 14](https://artificialintelligenceact.eu/article/14/)
- Application date conflict: the Article 14 page states 2 December 2027 for Annex III high-risk and 2 August 2028 for Annex I high-risk; a vendor page still headlines enforcement on 2 August 2026 while another page from the same vendor is titled "high-risk enforcement now 02 December 2027". — [artificialintelligenceact.eu](https://artificialintelligenceact.eu/article/14/); contradicted by [Cequence (Aug 2026 version)](https://www.cequence.ai/eu-ai-act.html); consistent with [Cequence (Dec 2027 version)](https://www.cequence.ai/?p=25259)
- Article 26: deployers must assign oversight to people with the necessary competence, training, authority and support, and keep automatically generated logs for at least six months. — [deployer obligations summary](https://aiact.bluenotelogic.com/role-deployers); [euaiact.com commentary](https://www.euaiact.com/blog/eu-ai-act-human-oversight)
- Practitioner recommendation (not a legal requirement): log each oversight event with user, timestamp, tool, task and accept/override decision. — [StackOne](https://www.stackone.com/blog/eu-ai-act-action-layer-logs/)
- Commentary: oversight "is not merely about having a person present" but about giving that person tools and authority; oversight designed for a calm, attentive expert with unlimited time tends to fail in practice. — [Presencis Article 14 guide](https://presencis.com/regulations/eu-ai-act/conformity/article-14-human-oversight)
- Commentary that a regulator would expect oversight records to be "attributable, timestamped and tamper-evident". — [Ontology](https://ont.io/news/human-oversight-documentation/)
- Commercial product "Oversight Log": "independently recorded, append-only confirmation events generated by authenticated human presence". Vendor pitch, not independent research. — [Oversight Log](https://oversightlog.carrd.co)
- Recital 73 on the two-person verification rule. — [EU AI Act Service Desk](https://ai-act-service-desk.ec.europa.eu/en/ai-act/recital-73)
- Legal scholarship on Article 14 exists. — [SSRN 5147196](https://papers.ssrn.com/abstract=5147196)

### Inferences
- The legal text is about capability to oversee, not attendance. Nothing found says an overseer must be physically present, so a presence log answers a question the regulation does not directly ask.
- "Attributable" is the word that hurts: an anonymous presence signal is not attributable to a named overseer. It could at most corroborate a badge or login record ("the operator's session was open and the room was occupied").
- It also sits close to two excluded ideas (the flight recorder and presence as a permission). Recommend not leading with it.
- The one place it might be constructive rather than audit-like: unattended-operation rules in laboratories and workshops, where the useful behaviour is the system slowing or pausing itself when the room empties. That is covered in section 6.

### Gaps
- No academic work found on verifying overseer presence or attentiveness with ambient sensing.
- Sector rules that do require physical attendance (laboratory unattended-experiment policies, machinery supervision) were not searched.
- The current legal status of the high-risk application dates should be confirmed against the Official Journal.

## 6. Embodied and multi-agent settings: robots and automation that need to know whether and where people are, without cameras

### Takeaway
Self-driving laboratories are a concrete setting where robots currently just stop when LiDAR sees an obstruction and where the proposed fixes use cameras. Coarse, camera-free zone occupancy could inform scheduling (which station to use next, when to start a noisy or hazardous step), but cannot be a safety function because of the motionless-person limit.

### Cited Findings
- "Human-Aware Robot Behaviour in Self-Driving Labs" (Liverpool, arXiv 2603.08420, March 2026): mobile robot chemists rely on basic LiDAR obstruction sensing and simply pause when a person is near, causing delays; the paper proposes AI perception that predicts whether a person is waiting or using an instrument. — [arXiv](https://arxiv.org/pdf/2603.08420)
- "Chemist Eye" (Liverpool, arXiv 2508.05148, 2025): RGB, depth and infrared cameras across stations to detect incidents, PPE non-compliance and people in distress. — [arXiv](https://arxiv.org/html/2508.05148v2)
- Camera-free industrial option: Texas Instruments describes a 360-degree mmWave radar "safety bubble" around a moving robot with slow-down and stop zones. — [TI E2E](https://e2e.ti.com/support/sensors/f/1023/t/955041)
- Omron's human-detection module for production settings is camera-based. — [EPDT](https://www.epdtonthenet.net/article/221075/Detection-Module-Enables-Safer-Human-Robot-Interaction-in-Production-Settings.aspx)
- PRISM (arXiv 2605.11534, May 2026): planning and reasoning with intent in simulated embodied home environments. — [arXiv](https://arxiv.org/pdf/2605.11534)

### Inferences
- The Liverpool paper documents a cost (robots idling because a person is nearby) that is a planning problem as much as a perception problem. A room-level signal such as "zone B has had someone in it for ten minutes" or "the lab emptied at 18:40" lets a scheduler reorder tasks before the robot ever drives there. That is a different layer from on-robot perception and does not compete with it.
- Radar already does camera-free close-range safety well, and is the honest better choice near a moving arm. WiFi sensing should be positioned as building-scale context, not as the interlock.
- A lab is a place where cameras are often unwelcome (IP, unions, students), and where a wall-powered ESP32 mesh is cheap to add. That makes it a more defensible testbed than a home for the student.
- "Shared control between agents and occupants" (an agent yields a shared space or resource to a person who walks in) was not found as a studied problem with ambient sensing.

### Gaps
- No work found using WiFi sensing, or any room-level camera-free occupancy feed, as input to a lab-automation scheduler.
- Home robots (vacuums, mowers are outdoor and out of scope) using shared home occupancy to plan around people: search returned nothing.
- HRI venue papers (HRI 2024 to 2026) on non-visual human awareness were not searched specifically.

## 7. Agent memory of the physical world: episodic event logs as retrievable context, and benchmarks for LLM reasoning over occupancy or motion streams

### Takeaway
LLM reasoning over sensor data is an active area (LLMSense, IoT-LLM, SensorQA, activity recognition on CASAS-style logs, the 2026 WorldLines household memory benchmark), but nothing found is built on sparse, camera-free presence events from real WiFi sensing, and nothing found includes provenance for the events. A small real-world event-log question-answering dataset is a feasible student contribution.

### Cited Findings
- LLMSense (arXiv 2403.19857, 2024): LLMs for high-level reasoning over long spatiotemporal sensor traces; over 80% accuracy on two tasks including occupancy tracking from environmental sensor traces. — [arXiv](https://arxiv.org/html/2403.19857v1)
- IoT-LLM (arXiv 2410.02429, revised 2025): benchmark of five IoT sensing tasks including human activity recognition, plus a framework to improve LLM reasoning on real sensor data. — [arXiv](https://arxiv.org/html/2410.02429v4)
- "Leveraging LLMs for Explainable Activity Recognition in Smart Homes: A Critical Evaluation" (arXiv 2503.16622, 2025): converts raw ambient sensor streams to sensor-state intervals, windows them, and formats each window as JSON for the LLM. — [arXiv](https://arxiv.org/pdf/2503.16622)
- SensorQA (SenSys 2025; arXiv 2501.04974): question-answering benchmark for daily-life monitoring from long-duration wearable sensor data; notes prior LLM work was limited to short windows (about 10 seconds) or low-dimensional data. — [arXiv](https://arxiv.org/pdf/2501.04974)
- WorldLines (listed as a 2026 benchmark): long-horizon household assistance; household traces with dialogue, actions and device-state changes turned into Memory QA samples; proposes an observer-grounded memory framework, ObsMem. Only an abstract-level listing was seen. — [benchmarklist](https://benchmarklist.com/benchmarks/worldlines/)
- Episodic-memory benchmark for LLMs (arXiv 2501.13121, 2025): current models struggle with multi-event recall and chronological ordering even with retrieval. — [arXiv](https://arxiv.org/html/2501.13121v1)
- Ambient sensors plus GPT-4 for complex activity tracking in older adults, with low-rate microphone sampling so speech cannot be reconstructed (arXiv 2407.02606, 2024). — [arXiv](https://arxiv.org/pdf/2407.02606)
- Wi-Chat (arXiv 2502.12421, Feb 2025): feeds WiFi CSI to LLMs with sensing principles in the prompt for zero-shot activity recognition. — [arXiv](https://arxiv.org/pdf/2502.12421)
- "Uncertainty Aware and Scalable WiFi CSI Sensing with Large Language Models" (IEEE Internet of Things Journal, 2026). — [FIU record](https://discovery.fiu.edu/display/pub553104)
- CSI-Bench: in-the-wild multi-task WiFi sensing benchmark across 26 indoor environments. — [aitopics tag page](https://aitopics.org/tag/csi%20data)

### Inferences
- WiFi-plus-LLM work found so far puts the LLM inside the sensing pipeline (classifying CSI). The student's stack puts the LLM after the sensing, consuming a clean event stream through tools. That "events as agent context" position is the less crowded one.
- The episodic-memory result (weak chronological ordering, weak multi-event recall) predicts that an agent asked "did anyone come in between the delivery and when I got back?" will make ordering mistakes over a raw event dump. That gives a concrete, measurable research question: what event representation and what tool interface (count queries, interval queries, pre-computed summaries) make these answers reliable.
- Signed events let a benchmark or an assistant distinguish "the log says" from "the model inferred". This is provenance for the physical facts given to an agent, not signed agent memory (excluded), though the distinction is narrow and should be stated carefully.
- Honest limit: for a single resident, a phone's location history already answers most "when did I get home" questions. The home-side log adds value for events that involve no phone: visitors, a child or older relative without a device, a room rather than a building.

### Gaps
- No dataset or benchmark found for LLM question answering over real WiFi-derived occupancy, doorway or zone event streams.
- WorldLines details unverified; it may already cover presence-type events in simulation.
- CASAS and ARAS based LLM question-answering work was not searched by name.

## 8. Accessibility: presence and arrival awareness for deaf or blind users; cognitive support for memory impairment, with non-imaging sensors

### Takeaway
Sound-awareness research for deaf and hard-of-hearing (DHH) people at home is microphone-based and participants raised privacy and activity-tracking concerns; no study was found of non-audio, non-camera awareness that someone has entered the room. Dementia monitoring with ambient sensors is well studied, but LLM-driven routine prompting from presence events was not found.

### Cited Findings
- Jain et al., CHI 2019 formative work: interviews with 12 DHH participants about home sounds and Wizard-of-Oz tablet prototypes with 10 others; broad interest in glanceable, context-aware sound displays; concerns about privacy, activity tracking, cognitive overload and trust; preference for floorplan-based localised views and automatic alerts. — [CHI 2019 PDF](https://faculty.washington.edu/leahkf/pubs/CHI2019_HomeSoundWoZ.pdf); [Makeability Lab project page](https://makeabilitylab.cs.washington.edu/project/smarthomedhh)
- HomeSound (CHI 2020): microphone-and-display devices that sense and visualise sound; three-week deployment in four DHH homes. — [Makeability Lab](https://makeabilitylab.cs.washington.edu/project/homesound/); [CHI 2020 PDF](https://soundability.eecs.umich.edu/img/portfolio/Jain_HomeSound_CHI2020.pdf)
- A talk slide from the same group reports 73.1% of 201 surveyed participants were "extremely" or "very" interested in sound awareness. — [Jain 2021 talk](https://makeabilitylab.cs.washington.edu/media/talks/Jain_SoundSensingAndFeedbackTechniquesForDDeafAndHardOfHearingUsers_2021.pdf)
- Scoping review of ambient and wearable sensing for dementia care (arXiv 2603.05516): implementation principles include personalisation, fit with existing workflows, and proactive privacy and consent. — [arXiv](https://arxiv.org/html/2603.05516v1)
- 2014 non-intrusive system with wireless sensors in each room, no cameras or wearables, classifying daily activities; pilot with 10 healthy participants. — [University of Bern](https://boris.unibe.ch/58321/)
- Habit modelling of day-night rhythm and night-time activity with minimal sensors (IEEE SAS 2018). — [Unpaywall record](https://unpaywall.org/10.1109%2FSAS.2018.8336724)
- Preprint (Algorithms, 2025): non-speech audio events (coughs, cane taps, alarms) fed to an LLM to produce structured home-care reports. — [MDPI](https://www.mdpi.com/1999-4893/18/12/787/xml)

### Inferences
- "Someone has come into the room behind me" is a silent event much of the time, so a sound-awareness system cannot reliably deliver it, while a directional doorway crossing is exactly that event. The DHH participants' preference for floorplan-localised displays matches a zone-level presence signal well.
- The DHH studies' stated worries were about microphones and activity tracking. A camera-free and microphone-free arrival cue addresses the first and still has to answer the second.
- Honest alternative: a PIR sensor on a doorway with a flashing lamp or a smartwatch buzz already does single-door arrival alerting cheaply. WiFi sensing earns its place only if direction, multi-door coverage without per-door hardware, or count ("two people came in") matters to users. That is an open user-research question, not an established need.
- For memory impairment, the plausible constructive use is an assistant that times a prompt to a transition ("you have just come into the kitchen; your tablets are by the kettle") instead of at a clock time. This inherits the timing evidence from section 1 and the acceptance evidence favouring RF sensors, but no study of it was found.

### Gaps
- No study found of visitor-arrival or approaching-person awareness for DHH users with non-audio sensing.
- No work found on presence or arrival awareness for blind users ("is anyone in this room, and roughly where") with non-imaging sensors; not searched in depth.
- No LLM-based routine-prompting system for dementia driven by ambient presence events was found.
- HomeSound deployment findings were cut off in the retrieved summary.

## 9. Wellbeing and behaviour: sedentary breaks, routines, loneliness or social-contact estimation without wearables

### Takeaway
Loneliness and social-isolation estimation from PIR and door sensors is an established research line with small, short studies and good acceptance among older adults; small-number occupancy from WiFi could add the one variable those sensors lack (was a second person here, and for how long). Sedentary-break sensing is a poor fit because a seated, still person is exactly what these nodes cannot see.

### Cited Findings
- CSIRO survey "Sensor-Based Assessment of Social Isolation and Loneliness in Older Adults" (2022): ambient-sensor feasibility studies exist; time out of home and time in different parts of the home show strong associations with isolation and loneliness scores; long-term in-depth studies with older populations are lacking. — [PMC](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9781772/)
- Six-month study of 17 older adults (Philadelphia) with seven sensor types including motion, proximity and TV viewing, linked to the UCLA Loneliness Scale: general acceptance, with privacy and data-security concerns. — [PMC](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11691510/)
- Qualitative study of 15 older adults (seven sensor types including door and bed sensors): all had an overall positive attitude to in-home sensors for assessing loneliness; privacy and accuracy were concerns. — [PMC](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12220912/)
- JMIR mHealth scoping review (2022) of passive sensing for loneliness and social isolation across ambient, smartphone and wearable sensing. — [JMIR mHealth](https://mhealth.jmir.org/2022/4/e34638)
- US patent 11625999: non-obtrusive detection of emotional loneliness using PIR motion and magnetic door-contact sensors, described as non-image and non-audio. Patent, not peer-reviewed evidence. — [USPTO](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11625999)

### Inferences
- PIR and door contacts cannot distinguish one person moving between rooms from two people. A count of two or more sustained over time is a direct proxy for "had company", which is the social-contact variable the cited work infers indirectly from time out of home. This is an incremental but real addition.
- The constructive, agent-facing version is not a loneliness score but an assistant behaviour: a companion or check-in agent that knows "no visitor for nine days" and suggests a call, or that stays quiet while company is present. No such agent behaviour was found, but the sensing side is not new.
- Sedentary breaks should be dropped or handed to a wearable or a chair sensor. The absence of motion events is ambiguous between "sitting still" and "left without being detected".
- Routine regularity (first movement of the day, night-time crossings to the bathroom) is well within the sensor's ability and is well-trodden ground in ambient assisted living; low novelty.

### Gaps
- No study found using WiFi sensing for visitor or social-contact estimation.
- Sedentary behaviour sensing without wearables: the search returned nothing; not assessed.
- No evidence found on whether people want an assistant to act on a social-contact estimate; this is ethically sensitive and would need user research.

## 10. Is device-free WiFi sensing already the context source, and what is the closest prior work to "an MCP-exposed, camera-free, signed presence stream for agents"?

### Takeaway
In every application area above, the context source in the work found is a camera, microphone, wearable, PIR, door contact, ultrasound or radar; WiFi sensing appears only in sensing-method papers (for example Wi-Chat), not as the context feed of an assistant. The closest prior work to the student's stack is RuView itself, which the student's Seed is already part of; Espressif's MCP servers control devices and search documentation and expose no sensing data.

### Cited Findings
- RuView README (fetched 13 Oct 2026): describes "one MCP server, usable over stdio or HTTP for ChatGPT, with a live console widget", and a "Dual-transport MCP server (`@ruvnet/rvagent`) bridging the RuView sensing stack to AI agents" with 6 tools "wired": `ruview.presence.now`, `ruview.vitals.get_breathing`, `ruview.vitals.get_heart_rate`, `ruview.vitals.get_all`, `ruview.bfld.last_scan`, `ruview.bfld.subscribe`; plus a claimed "Full 20-tool Zod schema barrel + 5 RUVIEW-POLICY governance tools" (not named). Install commands shown: `npx @ruvnet/rvagent stdio` and `npx @ruvnet/ruview@0.9.1 mcp start`. Transports: stdio and Streamable HTTP (`POST /mcp`) with origin validation, bearer token and 127.0.0.1 bind; HTTP is read-only. — [RuView README](https://github.com/ruvnet/RuView)
- RuView README on attestation: "Every measurement is cryptographically attested via an Ed25519 witness chain"; the optional Cognitum Seed "adds persistent vector store + kNN + witness chain"; hardware table lists "ESP32-S3 + Cognitum Seed" at about $140 with "persistent vector store, kNN search, witness chain, MCP proxy". — [RuView README](https://github.com/ruvnet/RuView)
- RuView README on presence: "Presence and occupancy — detect people through walls, count them, track entries and exits"; headline presence figure "82.3% held-out temporal-triplet accuracy"; modules named `occupancy-zones` and `perimeter-breach` (multi-zone with entry direction). — [RuView README](https://github.com/ruvnet/RuView)
- RuView ADR-124 (status "Proposed", dated 2026-05-24, implementation checkboxes unchecked): proposes 15 `ruview.*` tools. `ruview.presence.now` returns `present` (boolean), `n_persons`, `confidence`, `timestamp_ms`. Others cover vitals, pose (`pose.latest`, `pose.subscribe`), semantic primitives, BFLD scans (`identity_risk_score`, `privacy_class`), node list/status and pose vector search/store. Five policy tools: `can_access_vitals`, `can_query_presence` (optional `zone` parameter), `can_subscribe`, `redact_identity_fields`, `audit_log`. No dedicated occupancy-count, zone-readout or entry/exit event tool; the ADR does not mention cryptographic signing or witnessing of what the MCP tools return. — [ADR-124](https://github.com/ruvnet/RuView/blob/main/docs/adr/ADR-124-rvagent-mcp-ruvector-npm-integration.md)
- Conflict to note: the README says six rvagent tools are "wired" while ADR-124 is still marked "Proposed" with unchecked acceptance criteria. — [README](https://github.com/ruvnet/RuView); contradicted in status by [ADR-124](https://github.com/ruvnet/RuView/blob/main/docs/adr/ADR-124-rvagent-mcp-ruvector-npm-integration.md)
- A plugin-marketplace listing says the RuView plugin bundles skills for ESP32 setup, presence and vital-sign sensing, model training, mmWave radar and "witness verification", plus an rvAgent MCP server. — [claudepluginhub listing](https://www.claudepluginhub.com/plugins/ruvnet-ruview-plugins-ruview)
- Espressif ESP RainMaker MCP server (blog dated 18 July 2025): local stdio server that "bridges MCP clients with the esp-rainmaker-cli, which in turn communicates with the ESP RainMaker backend"; capabilities are device management, control commands, schedule handling, group management and authentication integration; no sensing, presence or CSI data mentioned; depends on the RainMaker backend. — [Espressif developer blog](https://developer.espressif.com/blog/2025/07/esp-rainmaker-mcp-server/)
- Espressif also lists a hosted RainMaker MCP endpoint, a documentation-search MCP server with one tool `search_espressif_sources(query, language)`, and an ESP-IDF component "mcp-c-sdk" (v2.0.1, Streamable HTTP) that lets an ESP32 itself expose tools to agents. — [Espressif MCP servers page](https://mcp-home-review-srv-107-se-lr13cc.mcp.espressif.com/); [mcp-c-sdk component](https://components.espressif.com/components/espressif/mcp-c-sdk/versions/2.0.1/readme); [Espressif MCP tag](https://developer.espressif.com/tags/mcp/)
- Home Assistant MCP servers (official integration and several community ones) expose entity state, service calls and notifications to LLMs; any occupancy sensor integrated into Home Assistant is therefore already reachable by an agent as an on/off entity. — [Glama Home Assistant MCP list](https://glama.ai/mcp/servers/integrations/home-assistant)
- Wi-Chat (Feb 2025) frames WiFi infrastructure reuse as a way to fit sensing into LLM-powered smart environments, but the LLM is used to classify CSI, not as an agent consuming presence context. — [arXiv 2502.12421](https://arxiv.org/pdf/2502.12421)

### Inferences
- "MCP-exposed camera-free presence for agents" is not itself novel as of Oct 2026: RuView documents it, and Home Assistant's MCP route makes any occupancy entity agent-readable. The student should not claim the plumbing.
- What the documented RuView tool surface lacks, on the evidence of ADR-124, is an event-history interface: no tool for "entries and exits in an interval", "count over time" or "zone history", and no statement that tool results carry the witness signature through to the agent. An agent-facing, verifiable event history is the unclaimed part of the plumbing.
- Espressif has no esp-csi MCP server in the results; its MCP offerings are about controlling devices and reading documentation. The mcp-c-sdk means an ESP32 node could serve presence tools directly, without a Seed. That is a possible competing architecture, minus the signed log and offline store.
- The open territory is therefore in applications and evaluation (sections 3, 4, 7, 8), not in the transport.

### Gaps
- The actual shipped tool list of `@ruvnet/rvagent` and of the Cognitum Seed "MCP proxy" was not verified by installing or reading source; README claims and ADR status disagree.
- No search of npm or the esp-csi repository was run to confirm absence of an Espressif CSI MCP server.
- Whether any commercial WiFi-sensing vendor (for example Origin, Cognitive Systems, Plume) offers an agent or MCP interface was not searched.

## 11. Which constructive applications look both valuable and unbuilt? Ranked candidates and search terms

### Takeaway
The best-supported openings are (1) an arrival-aware consent gate for in-room recording and always-on AI, (2) a company-aware disclosure guard for shared-room assistant output, and (3) a real-world presence event-log question-answering benchmark with an agent tool interface. Each relies on doorway events and count rather than on detecting a still person, and each has cited evidence of an unmet need. All three gap claims rest on one or two searches each and need a deeper prior-art check before being asserted in a report.

### Cited Findings
Ranking is the researcher's judgement; the evidence it rests on is cited in the sections named.

1. Arrival-aware consent gate for in-room recording and always-on assistants (section 4). Need: Otter litigation over participants who never consented; Teams consent change reportedly not reaching Teams Rooms; Limitless "Consent Mode" planned and never shipped. Not found: any system gating in-room capture on door or occupancy events. — [MoFo](https://www.mofo.com/resources/insights/260220-a-mofo-privacy-minute-q-a-wiretapping-theories-reach-ai-notetakers); [USNH on Teams](https://td.usnh.edu/TDClient/60/Portal/KB/ArticleDet?ID=5030); [Limitless review](https://www.fast.io/resources/limitless-ai-review-2026.md)
2. Company-aware disclosure guard for speakers, wall displays and robots (section 3). Need: EDPS says speakers lack proper access control; Google's control is a manual switch. Prior art: patents and a camera-based CHI 2014 system. Not found: a camera-free, count-based research prototype or user study with an LLM assistant. — [EDPS](https://edps.europa.eu/sites/default/files/publication/19-07-19_techdispatch_smart_speakers_en.pdf); [Google Home help](https://support.google.com/googlehome/answer/16687976); [US 10831923](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10831923); [Brudy et al.](https://prism.ucalgary.ca/items/9e6cf18f-b4c7-4ce7-8130-3697e82fb9a1/full)
3. Presence event-log question answering: dataset, tool interface and evaluation (sections 7 and 10). Need: LLMs are weak at multi-event recall and ordering; existing sensor QA is wearable-based or simulated; RuView's documented MCP surface has no event-history tools. — [Episodic memory benchmark](https://arxiv.org/html/2501.13121v1); [SensorQA](https://arxiv.org/pdf/2501.04974); [ADR-124](https://github.com/ruvnet/RuView/blob/main/docs/adr/ADR-124-rvagent-mcp-ruvector-npm-integration.md)
4. Transition-timed speech for proactive assistants, including memory-support prompts (sections 1 and 8). Need: mobility and social presence predict opportune moments; LLM proactive agents found are wearable and camera based. Weakness: the trigger mechanism already exists in Home Assistant and Echo. — [Cha et al.](https://ic.kaist.ac.kr/files/papers/cha2020hello.pdf); [ProAgent](https://arxiv.org/abs/2512.06721); [HA start_conversation](https://www.home-assistant.io/actions/assist_satellite.start_conversation/)
5. Silent-arrival awareness for DHH users (section 8). Need: DHH home awareness work is microphone-based with privacy concerns. Weakness: a PIR and a lamp does the single-door case. — [Jain et al. CHI 2019](https://faculty.washington.edu/leahkf/pubs/CHI2019_HomeSoundWoZ.pdf)
6. People-aware scheduling for laboratory automation (section 6). Need: robot chemists idle when people are near; proposed fixes are camera-based. Weakness: cannot be a safety function; radar is better at close range. — [Liverpool 2026](https://arxiv.org/pdf/2603.08420); [Chemist Eye](https://arxiv.org/html/2508.05148v2)
7. Social-contact estimation for a check-in agent (section 9). Sensing largely done with PIR and door sensors; count adds a visitor variable. — [CSIRO survey](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC9781772/)
8. Overseer-presence evidence (section 5). Weak: the law asks for capability and attributable records, the sensor has no identity, a vendor already sells presence-confirmation logs, and it overlaps with excluded ideas. — [Article 14](https://artificialintelligenceact.eu/article/14/); [Oversight Log](https://oversightlog.carrd.co)

Search terms used for each gap claim (all run 13 Oct 2026, one query each unless stated):

- Candidate 1: "conference room recording automatically pause when new person enters consent prompt occupancy sensor in-person meeting transcription"; "AI meeting notetaker all-party consent lawsuit 2025 Otter in-room recording participants join consent"; "always-on AI wearable recorder bystander consent 2025 2026 Friend pendant Limitless Bee study bystander conversation recording HCI".
- Candidate 2: "voice assistant automatically withholds personal results when multiple people present occupancy count guest detection research prototype privacy-aware smart speaker"; "voice assistant bystander present withhold private information multi-user smart speaker privacy study"; "shared display hides private content when another person detected shoulder surfing presence sensing notifications bystander".
- Candidate 3: "LLM reasoning over ambient sensor event streams smart home activity benchmark motion sensors 2025 arXiv"; "LLM home assistant episodic memory sensor logs what happened question answering smart home sensor data QA benchmark 2025 2026"; "RuView WiFi sensing MCP server tools exposed"; "Espressif MCP server ESP32 esp-csi OR ESP RainMaker MCP tools".
- Candidate 4: "proactive LLM assistant smart home when to interrupt sensor context CHI 2025 interruptibility"; "opportune moments proactive smart speaker home study Cha IMWUT 2020 findings presence activity; LLM proactive voice assistant home 2025 timing study"; "Home Assistant MCP server integration presence sensors LLM mmWave proactive notification Assist start_conversation ask question 2025 release"; "Alexa+ OR Gemini for Home presence detection proactive ultrasound occupancy who is home privacy guests 2025 2026".
- Candidate 5: "deaf hard of hearing sound awareness home someone approaching behind visitor arrival awareness study HomeSound needs presence"; "deaf hard of hearing home awareness someone entered room non-camera sensing study; ambient sensors dementia routine prompting LLM".
- Candidate 6: "self-driving laboratory human presence detection safety robot chemist people in lab without cameras".
- Candidate 7: "loneliness social isolation detection passive ambient sensors visitors home older adults PIR door sensors study; sedentary behaviour ambient sensing without wearable".
- Candidate 8: "EU AI Act Article 14 human oversight evidence overseer present logging Article 26 deployer"; "human oversight AI verify overseer physically present attentive evidence proof of presence OR meaningful human control logging operator presence research".
- WiFi sensing as context source (all areas): "WiFi CSI sensing LLM agent context large language model device-free presence smart home assistant 2025"; "LLM smart home agent occupancy context failure modes Sasha SAGE smart home LLM arXiv"; "Matter 1.4 occupancy sensing cluster radar RF sensing WiFi sensing; robot vacuum avoids occupied rooms presence sensor"; "survey acceptance cameras vs microphones vs radar WiFi sensing in home privacy perception older adults study percent".

### Inferences
- Candidates 1 and 2 share one primitive, "the audience in this room just changed", and could be presented as a single contribution: an audience-change signal that assistants and recorders subscribe to, with the two behaviours as demonstrations. That framing uses direction and count (the sensor's strengths), tolerates no identity (ask, do not decide), and gives the signed log a non-audit role (showing the prompt followed the arrival).
- Candidate 3 is the lowest-risk student deliverable: it needs only the existing nodes, a few weeks of labelled events, and a comparison of tool-interface designs. It also strengthens whichever application is chosen.
- For all top candidates the main technical risk is count drift from missed doorway crossings. Any design should state its behaviour under uncertainty (fail towards withholding or prompting) and should measure crossing miss rate first.
- A phone, wearable or camera already serves these adequately: single-user "when did I get home" (phone); personal interruptibility state such as busyness (phone or wearable); close-range robot safety (radar, LiDAR); identifying which household member is present (voice match, face, phone). The sensor's advantage is confined to shared rooms, people without devices, and settings where cameras and microphones are refused.

### Gaps
- Each gap claim rests on one to three web searches summarised by a search tool; no ACM Digital Library, IEEE Xplore, Google Patents or Google Scholar citation-chasing was done. Candidate 2 has known patent prior art; candidates 1 and 3 could have prior art in room-AV vendor documentation or in 2026 benchmark papers not surfaced here.
- No user-need evidence was found specifically for candidates 1 and 2 in homes (as opposed to offices); whether residents want an automatic guard is untested.
- Robot vacuum, Gemini for Home, Alexa+ guest handling, blind-user presence awareness and sedentary sensing returned no usable results and remain unassessed, not ruled out.
