# Cognitum platform — everything else on the website (RuView, RuVector, appliance, v0, v1, decks, marketplace, policies)

Retrieved 2026-10-06 from `cognitum.one` and its subdomains.

**How to read this document**

- Sections 1–14 are a digest of each page with the source URL under each heading. The digest covers the facts most relevant to someone working with a Seed; it does not restate every sentence.
- The Appendices (one per page, numbered) hold the page content verbatim. They are long. For the Seed itself see doc 10; for SDKs, APIs and MCP see doc 11.
- `www.cognitum.one` is a JavaScript single-page app, so page text was extracted from each route's JavaScript chunk; the order of strings follows the bundle (data arrays first, then rendered copy), and numbers injected from variables at render time are absent. Pricing constants were resolved from the shared pricing module: Seed 257 / 399, v0 Appliance 991 / 1091, IBO 497, plus plan prices listed in section 9.
- The 13 `/learn/…/` articles are the only server-rendered pages and were converted from HTML directly.

---

## 1. Site map and what each URL returned

Source: https://www.cognitum.one/sitemap.xml · https://cognitum.one/team-sitemap.xml · router table in the main bundle (`docs/raw/website/route-map.json`)

The sitemap lists 72 URLs; the team sitemap lists 42 more (`/team/directory` and 41 profiles). The router defines additional routes that are not in the sitemap: `/seed/deck`, `/deck`, `/deck/v0`, `/deck/use-cases`, `/deck/patent`, `/ruflo`, `/ruflo-proxy`, `/agentic-engineering`, `/order/hardware`, `/freetokens`, `/affiliate/terms`, `/affiliate/dashboard`, `/consultant-application`, `/consultant-activate`, `/mutual-nda`, `/individual-mutual-nda`, `/email-preferences`, `/thank-you/seed|v0|consultant`, `/use-cases/:category/:slug`, `/marketplace/:slug`, the auth routes and `/dashboard/:section?`.

Redirects defined in the router: `/thank-you` → `/order`; `/presale` → `/order`; `/agentic` and `/agents` → `/enterprise`; `/affiliates`, `/refer`, `/creators` → `/affiliate`; `/ruflo-premium` → `/ruflo-proxy`.

Paths that fall through to the 404 route (`*`): `/store`, `/cogs`, `/docs`, `/pricing`, `/faq`, `/support`, `/blog`, `/search`, `/sdks/node`, `/llms.txt`, `/llms-full.txt`, `/.well-known/ai-plugin.json`, `/.well-known/security.txt` (all return the shell with HTTP 200).

Subdomains found in the bundles and what they returned:

| Host | Result |
|---|---|
| `seed.cognitum.one` | Static mirror of the Seed's own web UI (doc 10 / doc 11) |
| `api.cognitum.one` | Cloud API (doc 11) |
| `ruos.cognitum.one` | ruOS landing page (Appendix 48) |
| `console.cognitum.one` | SPA shell (8,764 bytes); `dashboard.cognitum.one` redirects to it. Not explored (login) |
| `comms.cognitum.one` | SPA shell titled "Comms Control Plane". Not explored |
| `freetokens.cognitum.one` | Redirects to `www.cognitum.one/freetokens` |
| `docs.cognitum.one`, `store.cognitum.one`, `marketplace.cognitum.one` | Do not resolve |
| `auth.cognitum.one`, `manage.cognitum.one`, `staging.cognitum.one`, `console.staging.cognitum.one`, `route-traffic-staging.cognitum.one` | Named in bundles or API documents; not fetched |

---

## 2. Home page

Source: https://cognitum.one/ (Appendix 1)

- Title: "Cognitum.One — Ambient Intelligence at the edge of the Physical World". Hero: "Cognitum One — Intelligence, everywhere. AI that senses, learns, and acts. Connect the physical world to your models, agents, and everyday work."
- "Three systems. One ecosystem." — *Sense & respond* (RuView, Cognitum Seed, ruOS), *Learn & remember* (RuVector, RuvStack, Developer tools), *Reason & orchestrate* (Ruflo, MetaHarness, Professional Services). Meta description: "System 0, System 1 and System 2: sensing, learning and reasoning across the Cognitum One and RuvNet ecosystem."
- Dashboard tiles: Meta-LLM, Comms, MetaHarness, Spaces ("Connect physical sites, explore spatial state, and manage your edge devices in one view").
- ruOS: "Meet your agentic desktop… Bring your AI helpers, tools, and project memory into one browser workspace."
- Platform messaging claims: Sovereign & Private; Verifiable by Default; Edge-Native & Always-On; Open & Model-Agnostic.
- The HTML shell's keyword and JSON-LD text still describes an earlier positioning ("AI agent infrastructure platform. Deploy intelligent agents on the Seed hardware device…").
- A support chatbot ("Cognitum Beacon") is loaded from `/beacon/embed.js`; it was not queried.

---

## 3. RuView (WiFi sensing)

Source: https://cognitum.one/ruview (Appendix 2). The presence-specific claims are also collected in doc 10, section 10.

- Positioning: "See without cameras. Sense through walls. RuView turns ordinary WiFi into a real-time sensing fabric — pose, breathing, heart rate, and room occupancy from radio signals alone." Header stats: No cameras · Through walls (drywall, concrete, smoke, dust) · 3-5+ people tracked per access point · 60+ modules.
- Signal pipeline (six steps): Capture ("Sensor nodes sample Channel State Information at 20 Hz across 56-192 subcarriers per link") → Multistatic Fusion ("3-6 nodes cooperate to triangulate through walls") → Neural Inference ("RuVector attention networks and WiFlow (1.8M params)… 17 COCO keypoints and contactless vital signs") → Online Adaptation ("SONA + micro-LoRA… recovers in under half a minute") → RVF Packaging ("55 KB Ed25519-signed RVF containers. Progressive 3-layer loading") → Edge Execution ("60+ WASM modules (5-30 KB each) execute on-device").
- Capabilities: 17-point body pose ("Camera-supervised training hits 92.9% PCK@20"); contactless vitals (breathing 6-30 BPM, heart rate 40-120 BPM); multi-person tracking (3-5+ per AP); through-wall sensing ("detects survivors through 30 cm of concrete and maintains presence accuracy behind furniture and drywall").
- Caveat printed on the page: "Benchmarks cite upstream reference hardware (ESP32-S3 mesh, MediaPipe ground truth). Field accuracy varies with RF environment — RuView adapts via SONA in under 30 seconds per room."
- Comparison table (RuView vs cameras, mmWave radar, PIR motion, wearables) over eleven rows; the yes/partial/no cells are in Appendix 2. Hardware cost note: "$9-140 typical". Fusion inputs: mmWave radar, lidar, depth cameras, satellite data, thermal/IR, acoustic, BLE/UWB/Zigbee, "anything with a spec".
- "What RuView is not for": identity / face recognition; high-speed motion capture (> 10 m/s); outdoor open-field tracking with no reflectors; evidence-grade forensic video.
- Module families: Health & Vitals, Safety & Security, Building Automation (HVAC zone control, lighting automation, occupancy-based access, meeting-room sensing, desk utilization, door-open detection), Analytics (queue length, dwell heatmap, table turnover, people counting, path analytics, conversion funnels), Interaction. "Each app is a 5-30 KB Ed25519-signed WASM binary that runs directly on an ESP32-S3". "Modules in Health & Vitals are developer-preview."
- Hardware tiers: ESP32-S3 Node $9 per sensor (available); Cognitum Seed $257 (presale); v0 Appliance — "RuView in a Box" $991, "Dedicated RuView hub for 3–6 ESP32-S3 nodes · 60+ WASM edge modules pre-installed · Private REST + WebSocket API on your LAN · Air-gapped or clustered across sites".
- Performance tiles: 54,000 frames/sec pipeline throughput; 11,665 frames/sec vital signs; presence latency 0.012 ms; 810× faster than Python v1; 55 KB edge model; <30 s room adaptation. "Numbers from upstream RuView benchmarks (1,463 passing Rust tests, zero mocks)."
- Use-case stats: "<2s fall alert", "±30s queue accuracy", "15-30% HVAC savings", "30 cm concrete".
- Integration: Docker `ruvnet/wifi-densepose:latest` on port 3000; REST `GET /api/v1/sensing/latest`, `/api/v1/vital-signs`, `/api/v1/pose/current`, `/api/v1/info`; WebSocket `ws://localhost:3001/ws/sensing`; CLI `ruview --source simulate`, `ruview --source esp32 --port COM9`, `ruview --train --dataset mmfi`, `ruview --export-rvf --sign seed-key`, `ruview --benchmark`; sample `GET /api/v1/pose/current` payload (verbatim in Appendix 2).
- MCP: `ruview.presence`, `ruview.vitals`, `ruview.pose`, `ruview.event.subscribe` through "Cognitum Brain MCP (ADR-035)".
- Cognitum Spaces: cloud "governed digital twin per site"; "Raw CSI, recordings, pose skeletons and vital-sign waveforms remain on the gateway unless you separately authorise their release"; `GET /v1/spaces`.
- Privacy & trust: no images/audio; on-device inference; Ed25519-signed models; claims-based access; data residency; "GDPR-aligned by architecture… HIPAA-ready for BAA-covered deployments"; badges GDPR / HIPAA / SOC 2 / MIT. "Compliance status reflects architectural posture and design intent."
- Live demo: "RuView Live Observatory" embedded from `https://ruvnet.github.io/RuView/`; source `github.com/ruvnet/ruview`.

---

## 4. RuVector

Source: https://cognitum.one/ruvector (Appendix 3)

- "ruvector is the open-source vector engine that powers Cognitum Seed — HNSW search, RaBitQ quantization, and WASM-first portability." "Free to use. We help you deploy it at scale." MIT license.
- In-page demo: "ruvector — running in your browser right now. Same engine that powers Cognitum Seed. Same vectors. Same sub-30ms search. Compiled to WASM".
- Claims: HNSW "O(log n) average lookup"; quantization "Compress vectors 4-32× with bounded recall loss"; optional hyperbolic projection; one library for native Rust, Node bindings, Python wheels and browser WASM; "top-K nearest neighbors back in under 30 ms — even at 100K+ scale".
- Note the tension with the Seed's own guide, which describes the on-device k-NN as "a BinaryHeap with O(n log k) complexity" (a linear scan), 85 ms for k=10 over 20k vectors; the manifest says the index is HNSW.
- A professional-services enquiry form (integration help, workshops, custom scope); replies "within one business day"; fallback `hello@cognitum.one`.

---

## 5. v0 Appliance

Sources: https://cognitum.one/appliance (Appendix 4) · https://cognitum.one/order (doc 10, Appendix D) · https://cognitum.one/v0 (Appendix 5) · manifest · https://cognitum.one/intro

- "Cognitum v0 Appliance — Sovereign AI for Your Network. Always-on, sub-30ms, self-learning. Rack it and forget it." "RuVector, RuView and RuFlo in one box. The private, always-on core that orchestrates your Seeds and sensors, on your network. Run one air-gapped, or cluster many across sites."
- Spec tiles: Vector memory RuVector ("private kNN, federated across the cluster"); Spatial sensing RuView ("Wi-Fi & sensor signals → presence, vitals, activity"); Agent runtime RuFlo; Fleet role "Central core — orchestrates Seeds + ESP32 sensors on your LAN"; Deployment "Air-gapped or mesh"; Cluster "Leader/follower — HMAC-signed, federated kNN, OTA rollouts"; Discovery "Auto — Tailscale / mDNS"; Interfaces "Browser · MCP · REST — 10-page console".
- Price and terms: pre-sale **$991**, regular **$1,091** "after the edition closes"; "1 of 1,000 · Numbered Limited Edition"; "Each Appliance is laser-numbered, registered to its owner, and ships with a Cognitum Seed inside 2 weeks"; Appliance follows in 6–8 weeks; "Numbered edition · 1 per customer" (`/order`); "Designed and assembled in Oakville, ON"; "Ed25519 hardware-rooted security".
- FAQ: volume pricing tiers for 10+, 50+, 100+ units; NET-30 for qualified orders; security review docs (SOC2, threat model, pen test) "Available under NDA"; 1-year hardware warranty; "Most deployments are up and running in under 15 minutes." "SSO / IdP wiring is on the roadmap."
- Deployment shapes: Security Operations; Industrial & OT; Distributed Retail / Branch; Regulated & Sovereign Workloads.
- Older description still present in the manifest, robots.txt and `/intro`: "Desktop appliance with 7 agentic tiles", "4,200 GOPS", "Under 15W", "gbe-mesh-interconnect", "byzantine-fault-tolerance", status "coming-q2-2026" / "Q2 2026". The technical deck mentions "7 tile processors for Ambient Intelligence over Gigabit Ethernet", "256 processors, 189K cells/tile", "800 MHz · 4.2 MB · 600 GOPS NPU". The `/appliance` page itself gives no processor, memory, power or dimension figures.
- `/v0` is a deck shell titled "Cognitum v0 Appliance — Technical Deck"; its slide content is drawn from shared deck components (Appendices 5 and 15). `/deck/v0` is a gated deck (`noindex, nofollow`, an unlock step); its slides are not in the public chunk.

---

## 6. v1 chip

Sources: https://cognitum.one/.well-known/cognitum-manifest.json · agent-guide · robots.txt · decks

The only v1 statements found: "Cognitum v1 — 257-core purpose-built agentic chip. Ultra-low power, ultra-low cost self-learning silicon." Capabilities `257-cores`, `8ghz-burst-clock`, `20mb-sram`, `10-20x-perf-per-joule`; status `coming-late-2026`; "Puts self-learning into any device." There is no v1 product page. `/security` refers to an "Agentic Processing Unit" (APU). A `/solutions/silicon` page exists (Appendix 31).

---

## 7. Decks

Sources: https://cognitum.one/intro · /deck/technical · /deck/security · /deck/agentic-os · /deck/enterprise · /deck/use-cases · /deck/patent · /deck (Appendices 7–15)

Deck index ("Cognitum Presentations", from the shared overview slide; label — path — description, verbatim):

| Label | Path | Description |
|---|---|---|
| Introduction | `/intro` | End-user overview of Cognitum — what it is, how it works, and where it fits |
| Cognitum Seed | `/seed` | Self-learning smart sensor — 100K+ vectors, USB plug-and-play, available now for $257 |
| V0 Appliance | `/v0` | Hardware architecture, protocol stack, and silicon benchmarks |
| Security | `/deck/security` | Zero-trust detection, MinCut isolation, and compliance automation |
| Technical Deep Dive | `/deck/technical` | Hyperbolic embeddings, GNN, WASM SIMD, and benchmark results |
| Agentic OS | `/deck/agentic-os` | Agent runtime, MCP integration, and graph intelligence layer |
| Enterprise | `/deck/enterprise` | Deployment models, ROI analysis, pricing, and partner channels |
| Investor Deck | `/deck` | Market opportunity, financials, team, and investment thesis |
| Use Cases | `/deck/use-cases` | Industrial IoT, healthcare, smart buildings, finance, and robotics |
| Patent Portfolio | `/deck/patent` | 40+ patents ready to file across 5 families and 12 jurisdictions |

The index text reads "All presentations — public and investor-only"; the shared shell contains an unlock step (`deck_unlocked`).

- **/intro** — "Intelligence For The Real World… Always-on, self-learning agents that live where your data is born". CES Innovation Awards 2026 Honoree. Roadmap: Seed "Available Now — $257" → v0 Appliance "Seed owners first" → "Free signed OTA updates for life". Five steps (Plug In the Seed; It Starts Sensing; It Learns What's Normal; It Flags What's Not; No Cloud Required). Capability claims aimed at the tile architecture: "Sub-millisecond spike-to-output", "Each agent spawns in 50ms with just 32MB of memory", "3-layer defense detects threats in under 10ms", "~5 microwatts per inference", "Custom 33-byte protocol runs at 9.85M ops/sec — 1,000x faster than MQTT". Coding-agent pitch (Claude Code, Codex, Gemini Code Assist, Copilot). Application areas with spec lines. Team: Reuven Cohen (rUv), Mark Templeton, D. Christopher Keil. Consulting phases: Discovery (2 weeks), Pilot (8–12 weeks), Production (multi-quarter). Contact `contact@cognitum.one`.
- **/deck/technical** — three-layer architecture; hyperbolic embeddings (formula `d(x,y) = arcosh(1 + 2||x-y||² / ((1-||x||²)(1-||y||²)))`, "~10x fewer dimensions"); graph neural networks; MinCut partitioning; WASM; a compact device protocol; "Cognitum Seed learns directly on the device"; benchmark slides.
- **/deck/security** — "Graph-powered threat detection & autonomous response": live network graph, behaviour baseline, MinCut containment, automated segmentation and compliance reports.
- **/deck/agentic-os** — "The operating system for autonomous AI agents. Mac & Windows." Three layers: Layer 1 "Agentic Chip / v0 Appliance" (event-driven spike processing), coordination (multi-agent orchestration, MCP tools), cloud/human escalation.
- **/deck/enterprise** — "Sub-$500 appliance replaces $250K+ GPU inference servers" (note: the appliance is priced at $991 on `/appliance`); deployment models; channel partner margins; onboarding and SLA claims.
- **/deck/use-cases**, **/deck/patent** — in the router, not in the sitemap; verbatim in the appendices.

Deck PDFs are generated in the browser (`pdfFilename` values such as `cognitum-seed.pdf`, `cognitum-v0-appliance.pdf`, `cognitum-enterprise-deck.pdf`); no PDF files are hosted.

---

## 8. Agentic OS (`/os`), ruOS, Security page

Sources: https://cognitum.one/os (Appendix 16) · https://ruos.cognitum.one/ · https://cognitum.one/security (Appendix 17)

- `/os` describes a desktop application for Windows and macOS: memory/CPU dashboard, optimization profiles (Gaming, Development, Browsing, Battery Saver), health score, startup manager and more; the marketplace card calls it "Cognitum Agentic OS… Six coordinated AI agents, a 19-tool Control Center, desktop automation, self-learning intelligence, and encrypted mesh networking… Free & open source · Windows + macOS". This is a different thing from the "Full Agentic OS pre-installed" on the Seed; the website does not explain the relationship.
- `ruos.cognitum.one` — browser-based "agentic desktop" (ruOS Lite).
- `/security` — an Arista-focused pitch: "Cognitum brings graph-powered intelligence to Arista infrastructure. Automatic segmentation. Real-time threat detection… native eAPI integration", "the world's first Agentic Processing Unit".

---

## 9. Ordering, marketplace and pricing

Sources: https://cognitum.one/order · https://cognitum.one/order/hardware · https://cognitum.one/marketplace · `/marketplace/:slug` · pricing module (Appendices 22–26 and 44; `/order` is in doc 10, Appendix D)

Pricing constants (verbatim values from the shared module):

| Constant | Value |
|---|---|
| Seed, Founding Member | 257 |
| Seed, after launch | 399 |
| v0 Appliance, pre-sale | 991 |
| v0 Appliance, list | 1091 |
| v0 edition label | "Limited Edition · Numbered" |
| v0 lead time / Seed lead time | "6–8 weeks" / "2 weeks" |
| Bundle note | "Includes a Cognitum Seed shipped within 2 weeks; your numbered Appliance follows in 6–8 weeks." |
| Cognitum IBO | 497 one-time + 97 per month ("$497 one-time + $97/month", `/ibo`) |
| ruFlo plans | Free $0 ("~1.5M tokens / mo included"), Pro $19 ("~15M tokens / mo"), Max 5× $97, Max 20× $197 |

- `/order` — one checkout for Seed and v0 Appliance (Stripe; guest or Google sign-in; personal or business use; VAT number "Required for shipments to the EU"); tabs Order / My Orders / Specs; `/mcp` additionally refers to an "API / SDK tab on the order page" where the key prefix can be viewed, and the page's code calls key-rotation functions (`rotateOrderApiKey`, `listMyApiKeys`).
- `/order/hardware` — a generic checkout for third-party development boards sold "Cognitum-infused" ("Ships pre-loaded with the Cognitum agentic stack"). Slugs: esp8266-nodemcu, esp32-c3, esp32-c6, esp32-h2, esp32-s3, esp32-p4, pico-w, nrf52840, stm32-nucleo, teensy-41, nano-33-iot, nano-esp32, photon-2, xiao-esp32, feather-esp32, microbit, cc32xx, efr32, imx-rt, renesas-ra, smartphonekey. No per-board prices are present as strings in the bundle; the page shows "isn't available for direct checkout just yet. Get in touch and we'll help you with pricing and availability." for boards without a price.
- `/marketplace` — "Sovereign agentic AI — sold and supported direct": Seed, v0 Appliance, Cognitum IBO ("The Intelligent Business Operating Appliance"), SmartphoneKey, Agentic OS (free), ruFlo Proxy (subscription), Musica (free app), hardware boards, and a cog catalogue.
- Cog catalogue statement on `/marketplace`: "cogs in the catalogue — sensing, health, safety, building operations and swarm infrastructure. Each is built to run as a bounded workload on your own Seed or v0 appliance…" and, importantly: "**None currently passes both deployment gates: a verified signed release and an approved application blueprint. Deploy is unavailable; the live demos remain available.**" The catalogue data comes from the bundled registry (version 2.3.1, 107 cogs) refreshed from `https://storage.googleapis.com/cognitum-apps/app-registry.json`; cog links point at `https://seed.cognitum.one/cogs/ui/{id}` and `https://cognitum.one/store/cogs/{id}` (the latter resolves to the 404 route).

---

## 10. Enterprise, consulting, services, solutions, use cases

Sources: https://cognitum.one/enterprise · /consulting · /services · /agentic-engineering · /solutions · /solutions/{healthcare, elder-care, retail, smart-building, security, industrial, sleep-health, research, defense, financial-services, silicon} · /use-cases (Appendices 18–21, 31, 32, 47)

- `/enterprise` — four pillars: "Data and IP stay in your boundary" ("Cognitum deploys on-premise or on a Seed/V0 sovereign appliance managed by the customer"); "Every agent action is cryptographically signed" (RVF witness chain); "No rearchitecture. No model swap." (MetaHarness, ruFlo, ruvLLM); "Orchestration, private inference, and camera-free sensing — together" ("RuView brings RF/Wi-Fi-CSI occupancy and presence sensing to environments where cameras are prohibited").
- `/consulting`, `/services` — fixed-timeline engagements ("four-week discovery, then deployment"), a named "Cognitum-Certified Expert", Playbooks / University / Partner OS; products Score, Guard, Evolve.
- `/solutions/*` — eleven industry pages built from one template and a data module (Appendix 31). Judging by their titles, `/solutions/smart-building`, `/elder-care`, `/healthcare`, `/retail`, `/security` and `/sleep-health` are the ones closest to occupancy and presence sensing; their text is in the appendix and was not analysed here.
- `/use-cases` — a category/detail directory generated from a 1.1 MB content module. The entries are third-party IoT deployment write-ups, each followed by sentences describing what `ruview`, `ruvector` and `cognitum-seed` would add. This document indexes the slugs and quotes the 64 sentences that mention presence or occupancy (Appendix 47); the full extracted text is in `docs/raw/website/extracted/use-cases-content.generated-*.txt`.

---

## 11. RuvStack, ruFlo, MetaHarness and other software pages

Sources: https://cognitum.one/ruvstack · /ruvstack/{ruflo, second-brain, ruvllm, rvf, agent-kernel, sensors-io, local-inference, memory-fabric, security-identity, base-layer} · /ruflo · /ruflo-proxy · /metaharness · /freetokens · /marketplace/musica (Appendices 24, 27–30, 39)

These pages describe the software stack around the hardware: ruFlo (agent orchestration and a metered model proxy), ruvLLM (private inference), RVF (the signed container / attestation format also used by the Seed's vector store), MetaHarness ("One command turns a repository… into a branded local AI assistant"), a "second brain" memory layer, and a layered RuvStack diagram (base layer, security & identity, memory fabric, local inference, sensors & I/O, agent kernel). `/ruvstack/sensors-io` and `/ruvstack/rvf` are the two most relevant to the Seed. Content is verbatim in the appendices; it was not analysed further here.

---

## 12. Learn articles

Source: https://cognitum.one/learn and the 13 `/learn/…/` URLs (Appendices 33 and 46)

Titles (slugs): what-is-wifi-sensing; understanding-wifi-csi-sensing; wifi-csi-sensing-benchmarks; wifi-sensing-camera-free-pose-estimation; wifi-sensing-vs-cameras-privacy; camera-free-fall-detection-elderly-care; camera-free-patient-monitoring-hospitals; occupancy-detection-hvac-efficiency; camera-free-retail-occupancy-analytics; building-your-own-ai-smart-home-stack; no-cloud-edge-ai-privacy; getting-started-agentic-engineering; building-multi-agent-swarms.

These are general explanatory articles. Their recurring concrete facts are: "RuView… has 65,000+ stars on GitHub"; "Camera-supervised pose training, using MediaPipe and ESP32 CSI, reaches 92.9% PCK@20 on the published RuView benchmark"; "The Cognitum Seed and v0 Appliance are devices for WiFi sensing"; "The Cognitum v0 Appliance is available in a limited edition, with up to 5 units per customer." Their FAQ sections repeatedly state what is *not* documented, for example: "The provided information does not detail how the system scales for large buildings, specific sensor placement requirements, or network infrastructure needs." They contain no presence-detection accuracy, range or deployment figures.

---

## 13. Company, programmes, policies

Sources: https://cognitum.one/team · /stories · /affiliate · /affiliate/terms · /ibo · /privacy · /cookies · manifest (Appendices 34–38, 40, 41)

- Company facts appearing on the site: "CES Innovation Awards 2026 Honoree" (manifest link: `https://www.ces.tech/ces-innovation-awards/2026/cognitum-by-chipstart-a-tekstart-business-unit/`); founder Reuven Cohen (rUv); Mark Templeton; D. Christopher Keil; advisors including Adrian Cockcroft and Mark Allen; "Designed and assembled in Oakville, ON". Contacts: `contact@cognitum.one`, `support@cognitum.one`, `hello@cognitum.one`.
- `/team/directory` and the 41 profile pages are a consultant directory; the profile data (a 603 KB search-worker bundle) was saved but not transcribed.
- **Privacy highlights** (`/privacy`): operator "Cognitum One"; data collected when reserving a Seed: "name, email, shipping address, phone, billing address, VAT / tax ID where applicable, company name, and intended use type"; card details go directly to Stripe; first-party analytics with a visitor ID; server logs (IP, user-agent, timestamp, referrer); a third-party analytics vendor ("Weird Science", `fe.sitedataprocessing.com`) loaded only after analytics consent on public pages. The policy covers the website and cloud services; it does not describe data collected by a Seed device. (The device guide separately states that the Seed fetches a firmware pointer from Google Cloud Storage every 6 hours by default and that the optional mesh overlay uses a GCP relay and control plane.)
- **Cookies highlights** (`/cookies`): consent categories necessary / analytics / marketing / functional; consent stored in `cognitum_consent` (cookie + localStorage, version 2, one-year lifetime); Google Consent Mode v2 defaults to denied; Global Privacy Control and Do Not Track are honoured; "Functional/preference cookies are listed for completeness; none are currently set". Vendor cookies named in the shell: `vv_cookieconsent_status`, `vv_visitor_id`, `vv_session_id`.
- `api.cognitum.one` serves its own short `/privacy`, `/terms` and `/support` pages (doc 11, Appendix W).
- No terms-of-sale, warranty or returns policy page was found on `cognitum.one`; the OpenAPI document links `https://cognitum.one/terms`, which is not a defined route.

---

## 14. Contradictions and gaps

Contradictions specific to the pages in this document (Seed-specific ones are in doc 10, API ones in doc 11):

| Topic | Statement A | Statement B |
|---|---|---|
| What the v0 Appliance is | "Desktop appliance with 7 agentic tiles", 4,200 GOPS, under 15 W, GbE mesh, status Q2 2026 (manifest, robots, `/intro`) | "RuVector, RuView and RuFlo in one box", "Rack it and forget it", numbered edition shipping in 6–8 weeks; no tile, GOPS or wattage figures (`/appliance`, `/order`) |
| v0 price | $991 pre-sale / $1,091 list (`/appliance`, `/ruview`, pricing module) | "Sub-$500 appliance" (`/deck/enterprise`) |
| v0 purchase limit | "1 per customer" (`/order`) | "up to 5 units per customer" (`/learn`) |
| RuVector search | HNSW, "O(log n)", "<1ms" / "sub-30ms" (`/ruvector`, manifest) | Seed guide: BinaryHeap O(n log k) scan, 85 ms at 20k vectors |
| RuView module runtime | WASM binaries running "directly on an ESP32-S3" (`/ruview`) | Cogs are ARM binaries on the Seed consuming an ESP32 CSI stream (registry, Claude Code page, store wizard) |
| Cog availability | Cog Store with Install buttons; "Edge apps ready to deploy" | `/marketplace`: "None currently passes both deployment gates… Deploy is unavailable" |
| CSI rate | 20 Hz, 56–192 subcarriers (`/ruview`) | 100 Hz, 52 subcarriers (cog demo UIs); 50 Hz gate (ESP32 firmware note) |
| Site positioning | "Ambient Intelligence at the edge of the Physical World" (rendered home page) | "AI agent infrastructure platform" (static JSON-LD in the shell) |
| "Agentic OS" | Pre-installed on the Seed (`/seed`) | A Windows/macOS desktop application (`/os`, `/deck/agentic-os`, marketplace) |

The list of what could not be retrieved is in the final section of this document, **Not retrieved / gaps**, after the appendices.


---

# Appendices (verbatim source material, one per page)


## Appendix 1 — / (home page)

Source: https://cognitum.one/

> Verbatim strings extracted from the page's JavaScript chunk (`Index-DJ1MjJ-P.js, HeroDesktopExperience-CuhcYCJF.js, SystemsScene-IAVlWDTt.js, PresentationScene-B3g64F_w.js, EcosystemPresentation-76EqvmYs.js, platform-messaging-B7iBPQ3q.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

_From bundle chunk `Index-DJ1MjJ-P.js`:_

- **style:** main
- **text:** Ambient Intelligence
- **style:** bridge
- **text:** at the edge of the
- **style:** world
- **text:** Physical World
- · : + · : · + : ·
- (max-width: 767px)
- change
- Cognitum One
- Intelligence, everywhere
- AI that senses, learns, and acts. Connect the physical world to your models, agents, and everyday work.
- **to:** /auth/signup
- Free account
- Register for free
- **href:** #talk-to-expert
- Talk to an expert
- Architecture
- Sense the world
- Learn continuously
- Act with intelligence
- **label:** homepage hero
- **name:** Adrian Cockcroft
- **expertise:** Cloud architecture
- **image:** /team/advisors/adrian-cockcroft.avif
- **name:** Mark Allen
- **expertise:** Healthcare AI
- **image:** /team/advisors/mark-allen.avif
- **name:** Reuven Cohen
- **expertise:** Agentic systems
- **image:** /team/leadership/reuven-cohen.avif
- visibilitychange
- **aria-labelledby:** expertise-title
- **to:** /team/directory
- Experience that makes a difference
- Human expertise
- Find the right specialist
- for your work.
- Browse the Cognitum consultant directory by expertise and connect with a professional who fits your needs.
- Meet our consultants
- **name:** Meta-LLM
- **eyebrow:** Build with intelligence
- **description:** Explore models, stream responses, and build agents with tools to evaluate their work.
- **to:** /dashboard/meta-llm
- **action:** Explore the studio
- **name:** Comms
- **eyebrow:** Keep everyone connected
- **description:** Bring people and agents into shared conversations with channels, commands, and streaming.
- **to:** /dashboard/comms
- **action:** Open communications
- **name:** MetaHarness
- **eyebrow:** Give your code context
- **description:** Analyze your repository and create an AI harness that fits your tools and workflow.
- **to:** /metaharness
- **action:** Discover MetaHarness
- **name:** Spaces
- **eyebrow:** Understand your environment
- **description:** Connect physical sites, explore spatial state, and manage your edge devices in one view.
- **to:** /dashboard/spaces
- **action:** Explore your spaces
- models
- Models
- One workspace
- comms
- harness
- your-project /
- spaces
- visibilitychange
- **aria-labelledby:** dashboard-overview-title
- The Cognitum dashboard
- One place to put AI to work.
- Move from an idea to a working system. Bring models, conversations, developer tools, and connected spaces together through your Cognitum account.
- **to:** /auth/signup
- Create your account
- **label:** Welcome
- **file:** ruos-lite.webp
- **alt:** ruOS Lite desktop with the Welcome app and application dock
- **label:** VS Code
- **file:** ruos-lite-2.webp
- **alt:** VS Code for the Web running inside the ruOS desktop
- **label:** Windows
- **file:** ruos-lite-3.webp
- **alt:** Wikipedia and VS Code open together in ruOS
- **label:** ChatGPT
- **file:** ruos-lite-4.webp
- **alt:** ChatGPT alongside other open applications in ruOS
- **label:** Apps
- **file:** ruos-lite-5.webp
- **alt:** The ruOS application grid with coding, research, and AI tools
- **title:** An AI team at your desk
- **text:** Research, write, and code with AI helpers working together.
- **href:** https://ruos.cognitum.one/#capabilities
- **title:** Memory that stays with you
- **text:** Keep your project context close with RuVector and the RuvNet stack.
- **href:** https://ruos.cognitum.one/#features
- **title:** Your workspace, anywhere
- **text:** Open your desktop in a browser and pick up on another device.
- **href:** https://ruos.cognitum.one/#developers
- (prefers-reduced-motion: reduce)
- change
- visibilitychange
- change
- visibilitychange
- **aria-labelledby:** ruos-title
- Meet your agentic desktop
- Your world of work.
- Together in ruOS.
- Bring your AI helpers, tools, and project memory into one browser workspace. Research an idea, build it, and keep going wherever you are.
- **href:** https://ruos.cognitum.one
- Explore ruOS
- ruOS
- your agentic workspace
- **href:** https://ruos.cognitum.one/#lite
- Play desktop animation
- **Play desktop animation:** Pause desktop animation
- Inside ruOS Lite
- Actual product screens
- See how it all connects.
- A guided tour of the stack, the possibilities, and where to start.
- Watch the explainer
- 5 min · British narration
- Loading the ecosystem guide
- The presentation will be ready shortly.
- IntersectionObserver
- systems-section-visible
- **rootMargin:** 120px 0px
- **aria-labelledby:** systems-section-title
- Cognitum One / RuvNet
- Three systems. One ecosystem.
- System
- https://
- ${l.to}-${l.label}
- **title:** Sense & respond
- **description:** Connect intelligence to the world around you. Sense signals, run at the edge, and act through an agentic desktop.
- **label:** RuView
- **to:** /ruview
- **label:** Cognitum Seed
- **to:** /seed
- **label:** ruOS
- **to:** https://ruos.cognitum.one
- **detail:** Your agentic desktop, in the browser
- **title:** Learn & remember
- **description:** Turn experience into useful context. Give applications vector search, persistent memory, and adaptive intelligence.
- **label:** RuVector
- **to:** /ruvector
- **label:** RuvStack
- **to:** /ruvstack
- **label:** Developer tools
- **to:** /developers
- **title:** Reason & orchestrate
- **description:** Bring models, agents, and tools together to plan, execute, and verify complex work.
- **label:** Ruflo
- **to:** /ruflo
- **label:** MetaHarness
- **to:** /metaharness
- **label:** Professional Services
- **to:** /services
- RuFlo
- ruflo
- RuFlo
- ruflo
- /services?${o}
- /services
- **name:** Cognitum.One — Ambient Intelligence at the edge of the Physical World
- **description:** System 0, System 1 and System 2: sensing, learning and reasoning across the Cognitum One and RuvNet ecosystem.
- **url:** https://cognitum.one
- **name:** Cognitum One
- **url:** https://cognitum.one
- **description:** The operating layer for sovereign, verifiable, edge-native agentic AI — deployed inside your boundary, with every decision provable to an auditor.
- **name:** Cognitum
- Cognitum.One — Ambient Intelligence at the edge of the Physical World
- **content:** System 0, System 1 and System 2: sensing, learning and reasoning across the Cognitum One and RuvNet ecosystem. Explore the dashboard, ruOS, edge devices, and AI specialists.
- **content:** sovereign AI, enterprise agentic AI, physical AI, RuvStack, edge AI, professional services
- **href:** https://cognitum.one
- **content:** website
- **content:** https://cognitum.one
- **content:** Cognitum.One — Ambient Intelligence at the edge of the Physical World
- **content:** System 0, System 1 and System 2: sensing, learning and reasoning across the Cognitum One and RuvNet ecosystem.
- **content:** Cognitum.One — Ambient Intelligence at the edge of the Physical World
- **content:** System 0, System 1 and System 2: sensing, learning and reasoning across the Cognitum One and RuvNet ecosystem.
- **value:** Module

_From bundle chunk `HeroDesktopExperience-CuhcYCJF.js`:_

- complete
- load
- Cognitum One
- Intelligence, everywhere
- AI that senses, learns, and acts. Connect the physical world to your models, agents, and everyday work.
- **to:** /auth/signup
- Free account
- Register for free
- **href:** #talk-to-expert
- Talk to an expert
- Sense the world
- Learn continuously
- Act with intelligence

_From bundle chunk `SystemsScene-IAVlWDTt.js`:_

- .systems-visual
- **powerPreference:** low-power
- systems-canvas
- true
- #35e8cc
- #50ceff
- #b68aff
- white
**vertexShader:**

```
varying vec3 vNormal; varying vec3 vEye;
          void main() { vec4 p = modelViewMatrix * vec4(position, 1.0); vNormal = normalize(normalMatrix * normal); vEye = normalize(-p.xyz); gl_Position = projectionMatrix * p; }
```

**fragmentShader:**

```
varying vec3 vNormal; varying vec3 vEye; uniform vec3 tint;
          void main() { float rim = pow(1.0 - abs(dot(normalize(vNormal), normalize(vEye))), 3.0); gl_FragColor = vec4(tint, rim * 0.42); }
```

- position
- (prefers-reduced-motion: reduce)
- true
- reduced
- playing
- **playing:** paused
- change
- visibilitychange
- pointermove
- pointerleave
- webglcontextlost
- webglcontextrestored
- change
- visibilitychange
- pointermove
- pointerleave
- webglcontextlost
- webglcontextrestored

_From bundle chunk `PresentationScene-B3g64F_w.js`:_

- memory
- sense
- agents
- harness
- dashboard
- desktop
- market
- **powerPreference:** low-power
- true
- position
- color
- 2d
- #fff
- #ffffff
- #ffffff66
- #ffffff00
- position
- color
- memory
- sense
- memory
- agents
- harness
- desktop
- webglcontextlost

_From bundle chunk `EcosystemPresentation-76EqvmYs.js`:_

- **eyebrow:** 01 / The big picture
- **title:** Intelligence, connected to the world.
- **summary:** Sense. Remember. Reason. Act.
- **labels:** System 0 · Sense
- System 1 · Remember
- System 2 · Reason
- **href:** /auth/signup
- **link:** Explore Cognitum
- **narration:** What if artificial intelligence could help with the world around you, as well as the words on your screen? Cognitum One and the RuvNet ecosystem connect signals, knowledge, and useful action.
- Explore it through three systems. System zero senses and responds. System one learns and remembers. System two reasons and coordinates work. These are ways to understand the stack; tools can span several layers.
- **eyebrow:** 02 / System 0
- **title:** Start with what is happening.
- **summary:** Physical signals become useful context.
- **labels:** Signals
- RuView
- Local response
- **href:** /ruview
- **link:** Explore RuView
- **narration:** Start with a building, a device, or a place where work happens. RuView explores sensing through wireless signals, turning changes in the environment into information that software can use.
- Cognitum Seed brings intelligence closer to where signals originate. Begin with a clearly defined sensing task, then choose the hardware and validation that the setting requires. This is System zero: sense and respond.
- **eyebrow:** 03 / System 1
- **title:** Find meaning. Keep context.
- **summary:** Search by what you mean, not just the words you type.
- **labels:** Question
- RuVector
- Relevant context
- **href:** /ruvector
- **link:** Explore RuVector
- **narration:** Once information arrives, what does it relate to? RuVector provides vector search and memory building blocks. That means finding information by similarity and meaning, beyond matching the exact words.
- Imagine searching for someone who can make unreliable systems more resilient. Useful search connects that need with relevant experience. The same approach helps applications retrieve documents and retain project context.
- **eyebrow:** 04 / System 2
- **title:** Turn a goal into coordinated work.
- **summary:** Plan → delegate → check → deliver.
- **labels:** Plan
- Specialist agents
- Review
- **href:** /ruflo
- **link:** Explore Ruflo
- **narration:** System two brings reasoning and coordination. Ruflo helps organise agents and tools around a task. One part can gather material, another can compare it, and another can check the result.
- Give each step a clear purpose and the right context. Then review the outcome. People decide which actions an agent may take and where human approval belongs in the workflow.
- **eyebrow:** 05 / A workflow that fits
- **title:** Give AI the context to work well.
- **summary:** Your repository. Your tools. Your checks.
- **labels:** Repository
- MetaHarness
- Workflow
- **href:** /metaharness
- **link:** Discover MetaHarness
- **narration:** A capable model still needs instructions, tools, and checks. MetaHarness analyses a repository and helps create an AI harness suited to that project: the working environment around the model.
- For a software team, that means making the workflow explicit: understand the code, make a focused change, and run checks. RuvStack and developer tools offer further building blocks for your applications.
- **eyebrow:** 06 / The dashboard
- **title:** One place to explore and operate.
- **summary:** Models, conversations, workflows, and physical spaces.
- **labels:** Meta-LLM
- Comms
- Spaces
- **href:** /auth/signup
- **link:** Register to explore
- **narration:** The Cognitum dashboard brings several entry points together. Meta L L M lets you explore models and build with them. Comms brings people and agents into shared conversations.
- Spaces connects the experience to physical sites, spatial state, and edge devices. Try a model, discuss the work, and understand its environment. Start with the capability your project needs today.
- **eyebrow:** 07 / Your agentic desktop
- **title:** Bring the work together in ruOS.
- **summary:** Apps, AI helpers, and project memory in your browser.
- **labels:** Applications
- AI helpers
- Project memory
- **href:** https://ruos.cognitum.one
- **link:** Open ruOS
- **narration:** Rue O S offers a desktop in your browser. Bring applications, AI helpers, and project context into a familiar workspace. Move between research, writing, and coding with the larger task in view.
- For an individual, it is a workspace that travels with you. For a team, it is a place to explore connected tools and assistants. Visit Rue O S to see its current offerings.
- **eyebrow:** 08 / Example · connected places
- **title:** From a signal to a useful response.
- **summary:** A facilities workflow, step by step.
- **labels:** Observe a change
- Find context
- Notify a person
- **href:** /dashboard/spaces
- **link:** Explore Spaces
- **narration:** Consider a facilities team exploring how a space is used. A sensing layer observes a change. Memory connects it with context. A coordinated workflow prepares a notification for someone to review.
- This is an example of the three systems working together. Start with a measurable question: does this help the team respond sooner? Test the workflow in its real environment before expanding it.
- **eyebrow:** 09 / Example · knowledge work
- **title:** Make expertise easier to use.
- **summary:** Connect a question with the right knowledge and people.
- **labels:** Your question
- Relevant knowledge
- Human expertise
- **href:** /team/directory?category=Consultants
- **link:** Find a consultant
- **narration:** Consider a services team answering a customer question. Search surfaces relevant material. Agents organise a draft and identify gaps. A specialist reviews it and decides what should be shared.
- The consultant directory helps you find people by background and skills. Technology makes knowledge easier to reach. Experienced people help turn that knowledge into decisions that fit the situation.
- **eyebrow:** 10 / Who it is for
- **title:** Builders. Operators. Enterprise teams.
- **summary:** Different needs. Connected building blocks.
- **labels:** Build applications
- Operate places
- Improve workflows
- **href:** /enterprise
- **link:** Explore enterprise solutions
- **narration:** Who is this for? Developers building intelligent applications. Operators connecting software to physical places. Enterprise teams improving knowledge work. Their common need is intelligence connected to context, tools, and accountable decisions.
- A prototype and an enterprise deployment have different requirements. Choose the offering that fits the problem. Make data location, access control, and operational reliability part of the design wherever they matter.
- **eyebrow:** 11 / Start with a useful outcome
- **title:** One problem. A small pilot. Clear evidence.
- **summary:** Define success before adding complexity.
- **labels:** Choose a task
- Run a pilot
- Measure the result
- **href:** /services
- **link:** Work with our team
- **narration:** You do not need every component at once. Pick one outcome: find information faster, simplify a repeatable task, or understand an environment better. Decide how you will judge the result.
- Test the smallest useful workflow, then build on what works. Professional services and consultants can help with architecture, implementation, and evaluation, from your first experiment to a system people can depend on.
- **eyebrow:** 12 / Your next step
- **title:** Three systems. Your next possibility.
- **summary:** Explore the tools. Meet the people. Build something useful.
- **labels:** Sense
- Remember
- Reason
- **href:** /auth/signup
- **link:** Register with Cognitum
- **narration:** Three systems, one ecosystem. Sense what is happening. Bring knowledge into context. Coordinate the next step. From RuVector and Ruflo to the dashboard and Rue O S, choose where to begin.
- Register to explore Cognitum, open Rue O S for the browser workspace, or talk with an expert. Start with a real need, keep people involved, and connect intelligence to something useful.
- ruOS
- Meta-LLM
- ${Math.floor(s/60)}:${String(s%60).padStart(2,"0")}
- **easing:** cubic-bezier(.16,1,.3,1)
- ecosystem-${l.replace(/[^a-z-]/g,"")}-${u}
- .ecosystem-wordmark span
- .ecosystem-title-phrase
- .ecosystem-title-rule
- .ecosystem-brand-orbit circle
- .ecosystem-chapter-word
- .ecosystem-diagram-labels span
- .ecosystem-desktop-screen
- .ecosystem-orbit-backdrop
- (prefers-reduced-motion: reduce)
- AbortError
- (prefers-reduced-motion: reduce)
- change
- visibilitychange
- change
- visibilitychange
- Playback could not start. Press play to try again.
- **data-composition-id:** cognitum-ecosystem
- reduced
- **reduced:** full
- COGNITUM ONE
- RUVNET
- Three systems.
- One ecosystem.
- Five-minute animated guide. Play, pause, seek, choose a chapter, or mute British narration. Narration, quiet piano music, and captions are on by default. Music has a separate toggle.
- 12 chapters · 5 minutes
- ${r.index}-${o}
- https:
- desktop
- **alt:** ruOS browser desktop with VS Code
- Presentation position
- **step:** 0.1
- **aria-valuetext:** ${M(c)} of ${M(h)}
- Pause presentation
- Replay presentation
- **Replay presentation:** Play presentation
- Music
- on
- **on:** off
- Narration
- on
- **on:** off
- Piano music is unavailable. The presentation still works.
- Audio is unavailable. You can still play the animation and read the captions.
- step
- Chapter
- Read the full transcript
- ruOS
- Meta-LLM
- AI narration · British English · Generated with Fal · Piano: River Piano via Cognitum Media
- **value:** Module

_From bundle chunk `platform-messaging-B7iBPQ3q.js`:_

- **label:** Sovereign & Private
- **claim:** Runs inside your boundary. Data and models never leave your environment.
- **expansion:** Cognitum deploys on-premise, inside your own network, or on a sovereign Cognitum appliance (Seed or V0). No inference call routes through a shared cloud endpoint; no training data or proprietary context is exposed to a third-party model provider. Your security posture governs everything.
- **label:** Verifiable by Default
- **claim:** Every agent action is cryptographically signed and provable — not just logged.
- **expansion:** RVF, the Cognitum attestation primitive, produces a tamper-evident witness chain for every agent decision. This is not audit logging: it is cryptographic proof that a specific action was taken, by a specific agent, on specific inputs, at a specific time — the provenance regulated industries and compliance teams require.
- **label:** Edge-Native & Always-On
- **claim:** Intelligence where data is born. Real-time, without a cloud round-trip.
- **expansion:** Inference, vector retrieval, and orchestration run at the edge — on the Seed or V0 appliance, in-VPC, or on the device itself — eliminating the latency, connectivity dependency, and data egress cost of centralized cloud inference. Always-on means the system keeps reasoning when the WAN link is down.
- **label:** Open & Model-Agnostic
- **claim:** MCP-native. Works with your stack. Leaves your models unchanged.
- **expansion:** Cognitum is built on the Model Context Protocol and the A2A agent-to-agent standard. It integrates alongside whatever LLM you already run — no model swap, no vendor lock-in, no rearchitecture of existing pipelines. MetaHarness wraps any repository into a local agent without modifying the underlying model or running your code.
- **label:** ruFlo
- **category:** Orchestration
- **oneLiner:** Multi-agent orchestration with Swarm; the separate Toolpack contract is an unpublished custom JSON-over-HTTP target.
- **href:** /ruvstack/ruflo
- **label:** RuView
- **category:** Perception
- **oneLiner:** Camera-free RF / Wi-Fi-CSI sensing: presence, motion, occupancy, respiration, fall, gait. Privacy by design; aligned to 802.11bf.
- **href:** /ruview
- **label:** RuVector
- **category:** Reasoning
- **oneLiner:** Vector and graph intelligence database. High-performance vector search at dramatically reduced storage; in-VPC Edge option for sovereign deployments.
- **href:** /ruvector
- **label:** ruvLLM
- **category:** Reasoning
- **oneLiner:** Sovereign, self-learning private on-device inference via SONA and MicroLoRA. No token markup; no data egress.
- **href:** /ruvstack/ruvllm
- **label:** RVF
- **category:** Proof
- **oneLiner:** Cryptographic attestation and witness chain. Every agent action signed and provable — the provenance primitive regulated buyers require.
- **href:** /ruvstack/rvf
- **label:** MetaHarness
- **category:** Developer Wedge
- **oneLiner:** Turns any repository (or a blank page) into a branded local AI assistant in one command. Never runs your code; leaves the model unchanged. Free tier.
- **href:** /metaharness
- **label:** Second Brain
- **category:** Reasoning
- **oneLiner:** Private agentic memory and real RAG over your own knowledge base.
- **href:** /ruvstack/second-brain
- **label:** Seed
- **category:** Hardware / Edge
- **oneLiner:** Sovereign edge appliance: on-device inference, vector store, RVF, Rust/WASM runtime, Ed25519 key management, OTA fleet management.
- **href:** /seed
- **label:** V0
- **category:** Hardware / Edge
- **oneLiner:** Larger sovereign appliance in the same family as Seed. Enterprise-grade edge deployment.
- **href:** /appliance
- **label:** Agent Kernel
- **category:** Runtime
- **oneLiner:** Agents execute through governed MCP/A2A tool calls, and every fleet update ships as signed firmware — never a silent push.
- **href:** /ruvstack/agent-kernel
- **label:** Sensors & I/O
- **category:** Runtime
- **oneLiner:** Camera-free RF/Wi-Fi-CSI sensing and device I/O — presence, motion, and telemetry captured where data is born, delivered today by RuView.
- **href:** /ruvstack/sensors-io
- **label:** Local Inference
- **category:** Runtime
- **oneLiner:** On-device inference with no cloud round-trip — SONA and MicroLoRA self-learning, no token markup, no data egress, delivered today by ruvLLM.
- **href:** /ruvstack/local-inference
- **label:** Memory Fabric
- **category:** Runtime
- **oneLiner:** Vector and graph retrieval plus private agentic memory — the substrate RuVector and Second Brain run on.
- **href:** /ruvstack/memory-fabric
- **label:** Security & Identity
- **category:** Runtime
- **oneLiner:** Cryptographic attestation and device identity — every action signs into RVF's tamper-evident witness chain, with Ed25519 key management for every fleet device.
- **href:** /ruvstack/security-identity
- **label:** CPUs
- **category:** Silicon
- **oneLiner:** Runs on the CPUs you already have — no proprietary chip required to adopt the stack.
- **href:** /ruvstack/base-layer#cpus
- **label:** GPUs
- **category:** Silicon
- **oneLiner:** Tuned to your GPU, not a chip you have to buy to get started — accelerator-agnostic by design.
- **href:** /ruvstack/base-layer#gpus
- **label:** NPUs
- **category:** Silicon
- **oneLiner:** Runs on NPUs and other edge-AI accelerators you already ship, with inference tuned to the silicon itself.
- **href:** /ruvstack/base-layer#npus
- **label:** Edge devices
- **category:** Silicon
- **oneLiner:** Edge-native by default — inference, retrieval, and orchestration run on the device itself, no cloud round-trip.
- **href:** /ruvstack/base-layer#edge-devices
- **label:** Robotics & IoT
- **category:** Silicon
- **oneLiner:** Perception and action extend to robotics and IoT fleets running the same accelerator-agnostic stack.
- **href:** /ruvstack/base-layer#robotics-iot
- Unknown platform component: ${e}
- **label:** Perceive
- **layer:** Sensing the world
- **components:** RuView RF/Wi-Fi-CSI sensing and Seed/V0 edge hardware where data is born.
- **enterpriseValue:** RF/Wi-Fi-CSI sensing (RuView) and sovereign edge hardware (Seed/V0) that captures what matters — inside your network boundary.
- **label:** Reason
- **layer:** Understanding context
- **components:** ruFlo orchestration, ruvLLM on-device inference, RuVector retrieval, and Second Brain agentic memory.
- **enterpriseValue:** On-device orchestration (ruFlo), private inference (ruvLLM), and vector retrieval (RuVector) that reasons without cloud egress.
- **label:** Act
- **layer:** Executing in the real world
- **components:** Agent Kernel tool execution over MCP/A2A, and Ed25519-signed OTA firmware updates to registered Seed/V0 fleets.
- **enterpriseValue:** Agents execute through governed MCP/A2A tool calls, and every fleet update ships as signed firmware — never a silent push.
- **label:** Adapt
- **layer:** Learning & improving
- **components:** SONA and MicroLoRA on-device self-learning, and MetaHarness Evolve.
- **enterpriseValue:** The system adapts on-device — no cloud retraining loop, no round-trip for the model to get better.
- **label:** Proof
- **headline:** We do not just execute actions. We prove who authorized them.
- **body:** Every step above signs into RVF, Cognitum's cryptographic witness chain — attestation for what was perceived, why the agent reasoned the way it did, and what it acted on. Tamper-evident, and provable to an auditor after the fact.
- **href:** /security
- **name:** MetaHarness
- **headline:** Start where your code lives.
- **subheadline:** One command. Local. Never runs your code. Never touches the model.
- **body:** MetaHarness turns any repository — or a blank page — into a branded local AI assistant that stays inside your environment, clears security review in regulated organizations, and connects to the full ruv-stack when your team is ready to expand.
- **expansionPath:** The free MetaHarness experience leads to Score (CI for AI agents), Guard (continuous trust monitoring), Evolve (self-improving harness), and aidefence Guard (prompt-injection and PII defense) — all available on the Marketplace.
- **installCommand:** npx metaharness init
- **href:** /metaharness
- **label:** Cybersecurity & SecOps
- **challenge:** Detect and respond to threats with agents whose every action is provable to an auditor.
- **href:** /solutions/security
- **label:** Defense
- **challenge:** Mission AI that runs disconnected, at the edge, with cryptographic provenance for every decision.
- **href:** /solutions/defense
- **label:** Financial Services
- **challenge:** Reason over sensitive data inside your own boundary, with an attested trail for every model output.
- **href:** /solutions/financial-services
- **label:** Healthcare & Life Sciences
- **challenge:** Camera-free sensing and private inference that keep PHI inside the facility.
- **href:** /solutions/healthcare
- **label:** Critical Infrastructure / OT
- **challenge:** Always-on intelligence for environments where the WAN link cannot be a dependency.
- **href:** /solutions/industrial
- **label:** Connected Home / Telco
- **challenge:** Presence, occupancy, and wellness sensing over Wi-Fi — no cameras, no cloud round-trip.
- **href:** /solutions/smart-building
- **label:** Silicon Ecosystem
- **challenge:** Edge-native inference tuned to the accelerator, not the other way around.
- **href:** /solutions/silicon
- **name:** Enterprise Products
- **tagline:** Sovereign agentic AI, inside your walls.
- **description:** Production AI for the world's most demanding regulated environments — deployed on your premises or on a Cognitum appliance, governed by your own security posture.
- **href:** /enterprise
- **ctaLabel:** Explore Enterprise
- **name:** Marketplace
- **tagline:** The agent stack, ready in minutes.
- **description:** Better, faster agent infrastructure through the clouds you already use. Thirteen services dual-listed on Google Cloud Marketplace and AWS Marketplace.
- **href:** /marketplace
- **ctaLabel:** Explore the Marketplace
- **name:** Professional Services
- **tagline:** Experts who make the platform real.
- **description:** A global network of certified Cognitum experts with named accountability and a proven, repeatable method that implements the platform and keeps it improving.
- **href:** /services
- **ctaLabel:** Talk to an Expert
- **contrast:** Cloud AI ends at the datacenter. Physical AI lives on the machines.
- **category:** The operating layer for Physical AI.
- **value:** 51M+
- **label:** Total software downloads across the Cognitum ecosystem to date
- **value:** 16M+
- **label:** Downloads in June 2026 alone, a viral uptick on an already hyper-engaged ecosystem
- **value:** 362K
- **label:** Monthly active ruFlo installations
- **marker:** Validated midpoint
- **value:** 100K+
- **label:** Active community members via the Agentics Foundation
- **label:** Base Layer
- **note:** CPUs, GPUs, NPUs, and edge silicon you already run — not a proprietary chip you have to adopt first.
- **componentIds:** cpus
- gpus
- npus
- edge-devices
- robotics-iot
- **label:** Core Engine
- **note:** RuvStack Runtime
- **componentIds:** agent-kernel
- sensors-io
- local-inference
- memory-fabric
- security-identity
- **label:** Intelligence Layer
- **note:** Perception, reasoning, orchestration, proof.
- **componentIds:** ruflo
- second-brain
- ruvllm
- ruvector
- rvf
- ruview
- **label:** Developer Wedge
- **note:** Trust primitive to score, guard, and evolve.
- **componentIds:** metaharness
- **label:** Perceive
- **note:** See the world
- **label:** Reason
- **note:** Understand context
- **label:** Act
- **note:** Execute physical action
- **label:** Adapt
- **note:** Learn & improve
- **label:** OEM & Infrastructure Licensing
- **headline:** License RuvStack to embed in your hardware.
- **body:** Partner with Cognitum to embed the RuvStack runtime directly into your own hardware roadmap — sovereign, verifiable AI as a feature of the product you already build, not a separate box your customer has to buy alongside it.
- **ctaLabel:** Talk to an expert
- **href:** #contact


## Appendix 2 — /ruview

Source: https://cognitum.one/ruview

> Verbatim strings extracted from the page's JavaScript chunk (`RuViewPage-Bc2SCrOC.js, RuViewCogCatalogModal-caceYOOs.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

_From bundle chunk `RuViewPage-Bc2SCrOC.js`:_

- **label:** Compare
- **href:** #compare
- **label:** Capabilities
- **href:** #capabilities
- **label:** Spaces
- **href:** #spaces
- **label:** Modules
- **href:** #modules
- **label:** Use Cases
- **href:** #use-cases
- **label:** Hardware
- **href:** #hardware
- **label:** Privacy
- **href:** #privacy
- **label:** Brain
- **href:** #brain
- https://ruvnet.github.io/RuView/
- RuView Live Observatory
- Live, cinematic Three.js dashboard rendering real-time WiFi-based pose and vital signs from the RuView reference pipeline.
- RuView Live Observatory
- Reload
- Run locally
- Open in new tab
- Loading observatory…
- Three.js scene, pose skeleton, vital-sign overlays
- Embed took longer than expected
- The viewer may be blocked from embedding by your browser or a network policy. You can open it directly in a new tab, or run RuView locally from source.
- Open in new tab
- Try again
- **title:** RuView Live Observatory
- Run RuView locally
- Fastest — Docker
**children:**

```
docker pull ruvnet/wifi-densepose:latest
docker run -p 3000:3000 \
  ruvnet/wifi-densepose:latest
open http://localhost:3000
```

- Check the REST API
**children:**

```
curl http://localhost:3000/api/v1/sensing/latest
curl http://localhost:3000/api/v1/vital-signs
curl http://localhost:3000/api/v1/pose/current
```

- Stream live
**children:**

```
const ws = new WebSocket(
  'ws://localhost:3001/ws/sensing'
);
ws.onmessage = (e) => {
  const { pose, vitals } = JSON.parse(e.data);
};
```

- **href:** https://github.com/ruvnet/ruview
- View full docs on GitHub
- **title:** Capture
- **tagline:** Photons of the room
- **detail:** Sensor nodes sample Channel State Information at 20 Hz across 56-192 subcarriers per link. Every photon in the room leaves a fingerprint in the radio signal — we just listen.
- **title:** Multistatic Fusion
- **tagline:** From one radio to a mesh
- **detail:** 3-6 nodes cooperate to triangulate through walls. Fresnel-zone physics and multi-band fusion turn path differences into position — (x, y, z) per person, not just a room-level hit.
- **title:** Neural Inference
- **tagline:** Radio becomes meaning
- **detail:** RuVector attention networks and WiFlow (1.8M params) convert the raw signal into 17 COCO keypoints and contactless vital signs — the same neural substrate that powers the rest of Cognitum.
- **title:** Online Adaptation
- **tagline:** Learns your room in 30 seconds
- **detail:** SONA + micro-LoRA adapts to a new space continuously — no labeled data, no manual retraining. Move furniture, open a wall, and the model recovers in under half a minute.
- **title:** RVF Packaging
- **tagline:** Signed, portable, tiny
- **detail:** Models ship as 55 KB Ed25519-signed RVF containers. Progressive 3-layer loading (A → B → C) gives you instant inference early and full capability later.
- **title:** Edge Execution
- **tagline:** Runs on the device, always
- **detail:** 60+ WASM modules (5-30 KB each) execute on-device: fall, apnea, queue metrics, HVAC, gesture, and more. Zero cloud dependency — sensing stays in the room.
- Signal pipeline
- How raw WiFi photons become a privacy-preserving skeleton, heart rate, and room map — all on-device, no cameras in the loop.
- glow-${a}
- Step
- of
- fill-${a}
- Next:
- Prev
- Replay
- Pause
- Play
- Next
- Full detail:
- **href:** https://github.com/ruvnet/ruview
- ruvnet/ruview
- Cognitum × RuView — privacy-first ambient sensing
- See without
- cameras.
- Sense through
- walls.
- RuView turns ordinary WiFi into a real-time sensing fabric — pose, breathing, heart rate, and room occupancy from radio signals alone.
- Built on the same neural substrate as every Cognitum device.
- Founding Member · Save $
- % off
- **to:** /order
- Buy a Seed — $
- Try Live Demo
- View Signal Pipeline
- No cameras
- Radio signals only — privacy by physics
- Through walls
- Drywall, concrete, smoke, dust
- 3-5+ people
- Tracked per access point
- 60+ modules
- Edge apps ready to deploy
- The Problem
- Cameras
- break
- privacy.
- break
- l1-${r}
- Sensors
- miss
- context.
- miss
- l2-${r}
- Most "smart spaces" either record you or guess at you. RuView does neither. It reads the radio signals that are
- already saturating every room
- and turns them into structured, on-device intelligence — no lenses, no microphones, no cloud.
- --peak
- --ox
- **--ox:** 21px
- --oy
- **--oy:** 55px
- tx-l-${r}
- --peak
- --ox
- **--ox:** 179px
- --oy
- **--oy:** 55px
- kp-${r}
- Wi-Fi CSI presence + pose, no camera
- Cameras & Wearables
- Lenses capture faces, skin, identity
- GDPR / HIPAA exposure by default
- Dead zones behind walls and furniture
- Fail in smoke, dust, darkness
- Wearables assume willing, charged users
- A camera in the bathroom is a liability. A camera in a rubble field is a ghost.
- The RuView Approach
- Radio signals only — no images captured
- Physics-based: Fresnel zones, multipath
- Through walls, furniture, rubble, fog
- Works in the dark, through smoke
- Zero user compliance — ambient by design
- CSI at 20 Hz across 56-192 subcarriers becomes pose, breathing, and heart rate — all inside a 55 KB model.
- View Signal Pipeline
- **title:** 17-Point Body Pose
- **tagline:** COCO keypoints from radio alone
- **detail:** WiFlow (1.8M params) extracts full skeletal geometry from CSI. Camera-supervised training hits 92.9% PCK@20 — a number typically reserved for vision models.
- **stat:** 92.9%
- **statLabel:** PCK@20 Accuracy
- **title:** Contactless Vital Signs
- **tagline:** Breathing + heart rate, no wearable
- **detail:** Sub-carrier phase drift reveals breathing (6-30 BPM) and heart rate (40-120 BPM) without a watch, strap, or bed sensor. Ideal for elderly monitoring and apnea screening.
- **stat:** 40-120
- **statLabel:** BPM Heart Rate Range
- **title:** Multi-Person Tracking
- **tagline:** 3-5+ people per access point
- **detail:** Min-cut graph algorithms disambiguate overlapping signatures so each person gets a persistent identity, pose, and vitals — even when they cross paths.
- **stat:** 3-5+
- **statLabel:** People per AP
- **title:** Through-Wall Sensing
- **tagline:** Fresnel zones, not line-of-sight
- **detail:** Multipath propagation means radio sees where light cannot. RuView detects survivors through 30 cm of concrete and maintains presence accuracy behind furniture and drywall.
- **stat:** 30 cm
- **statLabel:** Concrete Penetration
- Capabilities
- Four modalities.
- One radio.
- Every capability below runs on the
- Cognitum stack
- — the same RuVector attention networks, HNSW memory, and WASM runtime that power the rest of the fabric. No stacking sensors, no camera fallback, no cloud calls.
- Benchmarks cite upstream reference hardware (ESP32-S3 mesh, MediaPipe ground truth). Field accuracy varies with RF environment — RuView adapts via SONA in under 30 seconds per room.
- **title:** Multiple sensors working as one
- **detail:** A small group of sensor nodes talk to each other. By comparing how the same signal reaches each one, RuView figures out exactly where every person is standing — not just whether the room is occupied.
- **stat:** 360°
- **statLabel:** Full-room coverage
- **title:** Finds people under rubble
- **detail:** The WiFi-Mat rescue kit spots survivors buried under collapsed concrete and marks each one with a 3D position and an urgency score — all without needing to see or hear them.
- **stat:** 3D
- **statLabel:** Through rubble
- **title:** Reads how radio bends around people
- **detail:** Radio waves bend around people and objects in predictable ways. RuView reads those bends and reconstructs what's in the room — like how your eyes know something is close by how light focuses, but with radio instead of light.
- **stat:** Physics
- **statLabel:** Based on real science
- **title:** Plays well with cameras and radar
- **detail:** If you already have cameras, radar, or lidar, RuView plugs in and merges its view with theirs. You end up with one map of the space — RuView covers the dead zones and privacy-sensitive spots, the other sensors handle the rest.
- **stat:** Unified
- **statLabel:** One combined view
- Spatial Intelligence
- Not just "someone's here."
- Exactly where.
- A single sensor tells you a room is occupied. A RuView mesh tells you where each person is standing, how far apart they are, and which way they're facing — in 3D, in real time, through walls.
- Why a team of sensors beats just one
- A single sensor can tell you
- someone is breathing in the room
- . A mesh of a few sensors can tell you
- a 1.7m adult, seated, 3.2m from the south wall, heart rate 68
- — without a single camera. The difference is simply that multiple ears hear the same sound from different angles, and geometry does the rest.
- **title:** A governed digital twin per site
- **detail:** A Space is Cognitum's trustworthy cloud view of one physical site — rooms, occupancy and alerts in a single semantic model you can reason about, instead of a stream of raw sensor readings.
- **tag:** Per site
- **title:** The gateway stays authoritative
- **detail:** HomeCore remains the source of truth on the gateway. The dashboard only ever renders permitted state, and your browser never connects to a private-network device or publishes directly to MQTT.
- **tag:** Edge-first
- **title:** Honest state, never filled in
- **detail:** Every value is labelled live, delayed, stale or unavailable. When a site goes quiet, Cognitum says so — it never fills an outage with sample values to keep a dashboard looking healthy.
- **tag:** No fabrication
- **title:** Raw signal stays at the edge
- **detail:** Raw CSI, recordings, pose skeletons and vital-sign waveforms remain on the gateway unless you separately authorise their release. Spaces publishes conclusions, not the underlying radio.
- **tag:** Privacy by default
- **title:** Evidence and provenance on every claim
- **detail:** Occupancy and vitals arrive with a confidence score, the evidence behind them and their provenance — so an operator, an auditor or a regulator can ask why Cognitum believes what it reports.
- **tag:** Auditable
- **title:** Build on semantic state
- **detail:** Call GET /v1/spaces from your own server, or let governed agents inspect a Space and propose actions. Automations, alerts and fleet policy are all scoped to your tenant.
- **tag:** Tenant-scoped API
- Cognitum Spaces
- Sensing is the signal.
- Spaces is the system of record.
- RuView tells you what is happening in a room. Spaces turns that into a governed, auditable model of a whole site — one your team, your agents and your auditors can all work from, without the raw radio ever leaving the edge.
- **to:** /dashboard/spaces
- Open Spaces in the console
- **to:** /api
- Spaces API reference
- RuView (WiFi CSI)
- Cameras
- mmWave radar
- PIR motion
- Wearables
- **label:** Privacy-preserving (no image/audio)
- **values:** yes
- **label:** Works through walls
- **values:** yes
- **label:** Works in darkness / smoke / dust
- **values:** yes
- **label:** Contactless vitals (breath + heart)
- **values:** yes
- **label:** 17-point body pose
- **values:** yes
- **label:** Multi-person tracking (3+)
- **values:** yes
- **label:** Zero user compliance (no wearable)
- **values:** yes
- **label:** Hardware cost per coverage zone
- **values:** yes
- **note:** $9-140 typical
- **label:** Regulatory risk at scale
- **values:** yes
- **label:** Runs without cloud
- **values:** yes
- **label:** Fuses with RuView as input
- **values:** yes
- **note:** All of the above plug into the same pipeline
- **name:** mmWave radar
- **detail:** 60-77 GHz radar streams merge as an extra modality. Adds precise range and velocity where walls or signal drops weaken CSI.
- **name:** Lidar
- **detail:** Point clouds from spinning or solid-state lidar fuse directly. Great for large spaces, warehouses, and outdoor rigs.
- **name:** Depth cameras
- **detail:** RGB-D feeds (RealSense, Kinect, stereo) bootstrap supervised training and fill dead zones where pixels are acceptable.
- **name:** Satellite data
- **detail:** GNSS, weather, imagery, and building-footprint layers give outdoor and large-area deployments geographic context.
- **name:** Thermal / IR
- **detail:** Thermal arrays and IR pyroelectrics add body-heat and presence confirmation in dark, smoky, or dust-heavy environments.
- **name:** Acoustic
- **detail:** Microphone arrays contribute directional audio cues — footsteps, impacts, voice activity — without capturing speech content.
- **name:** BLE / UWB / Zigbee
- **detail:** Existing building sensors, badges, beacons, and tags stream in as identity or location anchors for cross-modal fusion.
- **name:** Anything with a spec
- **detail:** The fusion runtime takes any time-series sensor via a small adapter — bring your own feed and it joins the same point cloud.
- How it compares
- Honest tradeoffs,
- side by side.
- No sensor is best for every job. The table below compares RuView
- on its own
- against the usual alternatives — but RuView also ingests all of them as fusion inputs, so in practice you rarely have to pick just one.
- Capability
- **value:** yes
- Strong fit
- **value:** partial
- Workable with caveats
- **value:** no
- Not a fit
- Or use them together
- RuView also
- ingests every sensor above
- The fusion runtime takes any time-series feed — radar, lidar, satellite, thermal, acoustic, BLE — and merges it with WiFi CSI into one unified point cloud. You get coverage where each sensor is strongest and a single model downstream.
- What RuView is not for
- Identity / face recognition
- High-speed motion capture (> 10 m/s)
- Outdoor open-field tracking with no reflectors
- Evidence-grade forensic video
- **title:** Health & Vitals
- **tagline:** Clinical-adjacent monitoring
- **label:** Fall detection
- **label:** Sleep apnea screening
- **label:** Cardiac arrhythmia
- **label:** Seizure detection
- **label:** Sleep staging
- **label:** Respiration tracking
- **title:** Safety & Security
- **tagline:** Loss prevention and emergency
- **label:** Intrusion detection
- **label:** Loitering alert
- **label:** Panic motion
- **label:** Confined-space monitor
- **label:** Exclusion-zone breach
- **label:** Cobot proximity
- **title:** Building Automation
- **tagline:** HVAC, lighting, access
- **label:** HVAC zone control
- **label:** Lighting automation
- **label:** Occupancy-based access
- **label:** Meeting-room sensing
- **label:** Desk utilization
- **label:** Door-open detection
- **title:** Analytics
- **tagline:** Retail, hospitality, venue
- **label:** Queue length
- **label:** Dwell heatmap
- **label:** Table turnover
- **label:** People counting
- **label:** Path analytics
- **label:** Conversion funnels
- **title:** Interaction
- **tagline:** Gesture and emotion
- **label:** Gesture recognition
- **label:** Pointing / swipe
- **label:** Emotion inference
- **label:** Activity classification
- **label:** Posture analytics
- **label:** Gait biometrics
- Edge Intelligence Modules
- 60+ WASM apps,
- each under 30 KB.
- RuView is not one model. It's a module marketplace. Each app is a 5-30 KB Ed25519-signed WASM binary that runs directly on an ESP32-S3 — no cloud call, no GPU, no latency budget.
- **label:** 60+
- **sub:** modules
- **label:** 5-30 KB
- **sub:** binary size
- **label:** 0 ms
- **sub:** cloud round-trip
- **label:** Ed25519
- **sub:** signed
- **label:** RVF
- **sub:** container format
- Write your own
- The RVF container format is open. Any Rust or C function that reads a CSI frame and emits a label is a RuView module — sign it with a Seed key and deploy.
- **href:** https://github.com/ruvnet/ruview
- Module SDK on GitHub →
- Browse all
- cogs in the catalog →
- Search, filter, see what runs on a Seed — no install required.
- Modules in Health & Vitals are developer-preview. Regulated clinical uses (FDA / CE-MDD) require validation beyond what ships in the stock repo —
- **href:** #talk-to-expert
- talk to us
- about your certification path.
- **tier:** Entry
- **name:** ESP32-S3 Node
- **price:** $9
- **priceLabel:** per sensor
- **tagline:** Get started in an afternoon
- **features:** Single-node presence detection
- Contactless breathing + heart rate
- Basic pose on the node closest to the person
- Simulation mode for development — no hardware needed
- **status:** available
- **tier:** Seed
- **name:** Cognitum Seed
- **price:** $257
- **priceLabel:** presale
- **tagline:** Persistent memory + attestation
- **features:** Stores learned room fingerprints locally (HNSW-indexed)
- Signs RVF models with Ed25519 hardware keys
- Bridges RuView into the Cognitum MCP fabric
- OTA firmware updates via the existing Cognitum pipeline
- **status:** presale
- **label:** Order a Seed
- **href:** /order
- **tier:** v0 Appliance
- **name:** v0 Appliance — RuView in a Box
- **price:** $991
- **priceLabel:** Limited Edition · Numbered
- **tagline:** Full-room coverage, on your network
- **features:** Dedicated RuView hub for 3–6 ESP32-S3 nodes
- 60+ WASM edge modules pre-installed
- Private REST + WebSocket API on your LAN
- Air-gapped or clustered across sites
- **status:** presale
- **label:** Reserve Edition
- **href:** /appliance
- **label:** Shipping
- **label:** Presale
- **label:** Roadmap
- Cognitum Hardware
- Three tiers.
- Same RuView stack.
- Start with a $9 ESP32 node. Add a Cognitum Seed for persistent memory and signed attestation. Drop in a v0 Appliance — RuView in a box — when you need full-room coverage on your own network.
- Recommended
- roadmap
- **href:** #talk-to-expert
- Talk to Sales
- **href:** https://github.com/ruvnet/ruview
- Build Your Own
- Seed signs RVF models with the same Ed25519 hardware keys used by the Cognitum OTA pipeline (ADR-056), so every RuView model you deploy is cryptographically attested to the device that runs it.
- **title:** No images. No audio. Ever.
- **detail:** RuView captures radio signals — not pixels, not sound. There is no raw image or waveform that could identify a person. This isn't a setting; it's the physical sensor.
- **badge:** Capture-time
- **title:** On-device inference
- **detail:** The full neural pipeline runs on the Seed or the v0 Appliance. No frames leave the room unless you explicitly opt in to a cloud aggregation destination.
- **badge:** Runtime
- **title:** Ed25519-signed models
- **detail:** Every RVF container is cryptographically signed by Seed's hardware key. The runtime refuses to load a model whose signature doesn't verify — the same attestation chain as Cognitum OTA firmware.
- **badge:** Model integrity
- **title:** Claims-based data access
- **detail:** Via Brain MCP, each agent is scoped by claim (who can read vitals vs. presence vs. raw CSI, per room, per time window). Auditable per call. Revocable in real time.
- **badge:** Access control
- **title:** Data residency by default
- **detail:** Sensing stays on the device. Derived events (presence counts, module outputs) can be routed to your cloud — US, EU, or on-prem — configured per Seed, not imposed globally.
- **badge:** Residency
- **title:** Regulatory posture
- **detail:** GDPR-aligned by architecture (no personal data captured). HIPAA-ready for BAA-covered deployments. Healthcare modules ship as developer-preview; FDA / CE-MDD pathways available by engagement.
- **badge:** Compliance
- Privacy & Trust
- Designed to be safe
- at the physics layer.
- Most "privacy-preserving" systems redact data after they capture it. RuView skips the capture step entirely — there is no image, no audio, no waveform that leaves the device. Privacy is structural, not configurable.
- **label:** GDPR
- **sub:** By architecture
- **label:** HIPAA
- **sub:** BAA-ready
- **label:** SOC 2
- **sub:** Cognitum fabric
- **label:** MIT
- **sub:** OSS licensed
- Compliance status reflects architectural posture and design intent. Production deployments for regulated use cases require customer-specific validation — we ship a technical attestation package on request.
- **label:** Pipeline Throughput
- **value:** 54,000
- **unit:** frames/sec
- **label:** Vital Signs Processing
- **value:** 11,665
- **unit:** frames/sec
- **label:** Presence Latency
- **value:** 0.012
- **unit:** ms
- **label:** Rust vs Python v1
- **value:** 810×
- **unit:** faster
- **label:** Edge Model Size
- **value:** 55
- **unit:** KB
- **label:** Room Adaptation
- **value:** <30
- **unit:** seconds
- **name:** Rust + AVX-512
- **name:** Rust native
- **name:** WASM
- **name:** Python v1
- × vs Python
- Performance
- Built in Rust.
- Fast by construction.
- Every inner loop was rewritten from Python into Rust + SIMD. The result: the entire sensing pipeline runs faster than most camera systems can decode a single frame — on an ESP32.
- Pipeline speedup by backend
- Relative throughput on the reference CSI → pose pipeline, normalized per backend.
- **label:** Presence detection
- **label:** Vital signs extraction
- **label:** 17-keypoint pose
- Numbers from upstream RuView benchmarks (1,463 passing Rust tests, zero mocks). Python v1 retained for reference compatibility only.
- **industry:** Healthcare
- **title:** Elderly care & apnea
- **detail:** Fall detection with <2s alert latency. Contactless breathing + heart rate during sleep — no wearable to forget or charge. Ideal for aging-in-place and non-critical bed monitoring.
- **stats:** <2s fall alert
- No wearables
- Privacy-preserving
- **industry:** Retail & Hospitality
- **title:** Queue and dwell analytics
- **detail:** Queue length, table turnover, dwell heatmaps, occupancy counts — all without a single camera in the space. GDPR-clean by design.
- **stats:** ±30s queue accuracy
- GDPR-safe
- No cameras
- **industry:** Smart Buildings
- **title:** HVAC & lighting automation
- **detail:** Room-level occupancy drives HVAC setpoints and lighting. 15-30% energy savings typical. Works behind walls, no door sensors, no PIR blind spots.
- **stats:** 15-30% HVAC savings
- Through-wall
- No PIR gaps
- **industry:** Industrial Safety
- **title:** Cobot & confined-space monitoring
- **detail:** Proximity alerts for cobots, exclusion-zone enforcement on construction sites, worker monitoring in confined spaces. Works through smoke, dust, and fog where cameras fail.
- **stats:** Smoke/dust safe
- Exclusion zones
- Cobot-ready
- **industry:** Search & Rescue
- **title:** Survivors through rubble
- **detail:** WiFi-Mat disaster response kit detects vital signs through 30 cm of concrete. START-triage classification and 3D survivor localization without opening the wreckage.
- **stats:** 30 cm concrete
- 3D localization
- Triage-ready
- **industry:** Smart Home & Office
- **title:** Ambient presence automation
- **detail:** Lights that follow you room-to-room. Meetings that book themselves when occupancy changes. No motion sensors, no cameras, no app — just physics.
- **stats:** Room-level presence
- Zero user app
- Through-wall
- Use Cases
- Where radio sees
- what cameras can't.
- Six industries where privacy, through-wall coverage, or zero-compliance deployment aren't nice-to-haves — they're the requirement.
- Healthcare and safety applications ship today as developer-preview modules. Regulated uses (FDA / CE-MDD) require additional validation —
- **href:** #talk-to-expert
- talk to us
- about your deployment path.
- Integrate
- One container.
- Four surfaces.
- REST for request/response, WebSocket for live streams, CLI for training and export, MCP for agent integration. Pick the surface that fits your stack.
- Docker — up in 30 seconds
**children:**

```
docker pull ruvnet/wifi-densepose:latest
docker run -p 3000:3000 ruvnet/wifi-densepose:latest
curl http://localhost:3000/health
```

- REST API
**children:**

```
GET /api/v1/sensing/latest
GET /api/v1/vital-signs
GET /api/v1/pose/current
GET /api/v1/info
```

- Live WebSocket Stream
**children:**

```
const ws = new WebSocket(
  'ws://localhost:3001/ws/sensing'
);
ws.onmessage = (e) => {
  const { pose, vitals, presence } = JSON.parse(e.data);
  // render …
};
```

- CLI — train & export
**children:**

```
ruview --source simulate
ruview --source esp32 --port COM9
ruview --train --dataset mmfi
ruview --export-rvf --sign seed-key
ruview --benchmark
```

- Sample payload —
- GET /api/v1/pose/current
- What every integration sees on the wire.
**children:**

```
{
  "timestamp": "2026-04-20T17:42:18.412Z",
  "room_id": "lobby-east",
  "people": [
    {
      "id": "p_7a3c",                 // session-scoped, not biometric
      "confidence": 0.94,
      "position": { "x": 2.41, "y": 1.03, "z": 0.82 },  // metres, mesh origin
      "orientation_deg": 38,
      "keypoints": [                   // 17 COCO points, order preserved
        { "name": "nose",     "x": 2.41, "y": 1.68, "z": 0.82, "conf": 0.91 },
        { "name": "l_eye",    "x": 2.39, "y": 1.70, "z": 0.81, "conf": 0.88 },
        // … 15 more …
        { "name": "r_ankle",  "x": 2.55, "y": 0.08, "z": 0.76, "conf": 0.82 }
      ],
      "vitals": { "breath_bpm": 14, "heart_bpm": 68, "conf": 0.86 }
    }
  ],
  "adaptation": { "state": "stable", "room_adapted_sec_ago": 412 }
}
```

- Cognitum MCP adapter
- RuView exposes pose, vitals, and presence as tools in the Cognitum Brain MCP (ADR-035), so any Cognitum agent can query sensing state without writing HTTP plumbing. Available on Seed and v0 Appliance. See
- **href:** #brain
- Cognitum Brain
- below.
- **href:** https://github.com/ruvnet/ruview
- Read the code on GitHub
- **href:** https://ruvnet.github.io/RuView/
- Open the Observatory
- **name:** ruview.presence
**signature:**

```
(room: string) → { occupied: bool, count: int }
```

- **desc:** Is anyone in the room? How many?
- **name:** ruview.vitals
**signature:**

```
(person_id: string) → { breath_bpm: int, heart_bpm: int }
```

- **desc:** Contactless vital signs by tracked identity.
- **name:** ruview.pose
**signature:**

```
() → { people: [{ id, keypoints: [17 × (x,y,z)] }] }
```

- **desc:** Full 17-point skeletal geometry for every person in range.
- **name:** ruview.event.subscribe
**signature:**

```
(kind: 'fall'|'apnea'|'panic'|…) → stream<Event>
```

- **desc:** Push-based stream from any of the 60+ edge modules.
- Cognitum Brain
- RuView inside
- the agent fabric.
- RuView exposes every sensing primitive as a Cognitum Brain MCP tool (ADR-035). Agents don't write HTTP code — they call
- ruview.presence
- the same way they call any other tool in the fabric.
- Why route through Brain?
- Tool-shaped interface.
- No HTTP plumbing — agents call RuView like any MCP tool (Claude, Cursor, your own).
- Claims-based auth.
- Brain enforces who can read vitals vs. presence, per room, per agent.
- Persistent memory.
- Learned room fingerprints live in Seed's HNSW store — agents query them by semantic name, not index.
- Cross-device events.
- Fall detection on Seed triggers a nurse-call workflow on v0 — one fabric, one event bus.
- **to:** /mcp
- Explore MCP tools
- Tool surface
- Exposed to every Brain-connected agent
- One fabric, sensing to action
- A rescue agent asks
- ruview.pose()
- to find survivors, then calls
- triage.classify()
- to score severity, then routes to
- dispatch.send()
- — all tools, all signed, all inside Brain. Sensing isn't a separate system anymore; it's just another capability your agents can reason about.
- Collapsible
- CollapsibleTrigger
- CollapsibleContent
- 0s
- none
- --radix-collapsible-content-height
- ${N}px
- --radix-collapsible-content-width
- ${M}px
- open
- **open:** closed
- Accordion
- Home
- End
- ArrowDown
- ArrowUp
- ArrowLeft
- ArrowRight
- multiple
- vertical
- ltr
- Home
- End
- ArrowRight
- horizontal
- ArrowDown
- vertical
- ArrowLeft
- horizontal
- ArrowUp
- vertical
- AccordionItem
- AccordionHeader
- AccordionTrigger
- AccordionContent
- --radix-accordion-content-height
- **--radix-accordion-content-height:** var(--radix-collapsible-content-height)
- --radix-accordion-content-width
- **--radix-accordion-content-width:** var(--radix-collapsible-content-width)
- open
- **open:** closed
- AccordionItem
- **q:** Will RuView interfere with my WiFi?
- **a:** No. RuView is a passive receiver — it listens to the same packets your WiFi is already sending. There is no added transmission, no channel contention, and no degradation to your network throughput. On managed APs we read CSI alongside normal beaconing.
- **q:** Does it need line-of-sight?
- **a:** No. RuView uses multipath propagation and Fresnel-zone physics. It works through drywall, concrete, furniture, and even 30 cm of rubble. Open-field deployments without reflectors (e.g., a parking lot) are the case where it works worst — we'd recommend radar there.
- **q:** What happens without internet?
- **a:** Everything works. Inference is 100% on-device. The cloud is optional — if you want to aggregate events across buildings you can, but presence, vitals, pose, and all edge modules run with zero cloud dependency.
- **q:** Do you train on my data?
- **a:** No. Base models are pre-trained on public datasets (MM-Fi and similar). Per-room adaptation happens locally via SONA/LoRA on your Seed or v0 — those weights never leave the device unless you export them. Cognitum never ingests your CSI stream.
- **q:** How does it handle multiple access points?
- **a:** Better than one. 3-6 coordinated nodes form a multistatic mesh — they triangulate, disambiguate overlapping people, and cover Fresnel dead zones a single AP can't. Enterprise deployments with dozens of APs scale linearly; each AP adds coverage.
- **q:** What's the licensing model?
- **a:** Upstream RuView is MIT-licensed open source. The core sensing pipeline, 60+ modules, and CLI are free to use, modify, and redistribute. Cognitum Seed hardware, commercial support, the Brain MCP integration, and signed-module distribution are commercial. Contact us for enterprise SLA.
- **q:** Can RuView identify specific people?
- **a:** Not by default, and we consider that a feature. RuView assigns track IDs within a session so it can say "person A moved from room 1 to room 2" but does not do biometric identification. Gait-based re-identification is an opt-in module you must explicitly enable.
- **q:** How accurate is it really?
- **a:** Presence detection is 100% (vs PIR fusion, reference hardware). Pose hits 92.9% PCK@20 with camera-supervised training. Vital signs sit in clinical-grade consumer range (±2 BPM breathing, ±5 BPM heart rate in steady conditions). Field accuracy varies with RF environment; SONA adapts per room in under 30 seconds.
- **q:** What happens if my environment changes (furniture moves, people come and go)?
- **a:** SONA re-adapts continuously. A significant change (moving a couch, opening a wall) triggers a short adaptation window — typically under 30 seconds — during which confidence scores drop and then recover. No manual retraining.
- **q:** Does it work alongside cameras or other sensors?
- **a:** Yes. Cross-modal fusion is built in — RuView happily consumes mmWave, depth cameras, and lidar to produce a unified point cloud. The typical pattern is RuView for coverage and privacy, with cameras in the small number of places you actually need pixels.
- Questions we hear
- The answers
- people actually ask.
- Real questions from buyers, integrators, and security teams — direct answers, no marketing softening.
- **value:** faq-${t}
- Didn't find your question?
- **href:** #talk-to-expert
- Ask us directly
- RuView WiFi sensing — pose, breathing, presence, occupancy
- 100K+ vector memories, sub-30ms search
- Plug-and-play USB — no installer, no cloud
- ESP32 fleet pairing + Ed25519 signed OTA updates
- Founding Member status & free OTA updates for life
- RuView runs on every Cognitum Seed
- Founding Member pricing — limited time offer
- Want RuView in your space?
- Start with a Seed.
- Every Cognitum Seed includes the RuView WiFi-sensing stack out of the box — pose, breathing, heart rate, and occupancy from radio signals alone. No cameras. No wearables. No cloud.
- Cognitum Seed
- % · Save $
- Credit-card-sized · Plug into any USB port · Founding Member pricing
- **to:** /order
- Buy a Seed — $
- Founding Member status
- Free OTA updates for life
- RuView Wi-Fi sensing built in
- Ready to deploy RuView in your space?
- Every Cognitum Seed ships with RuView Wi-Fi sensing on-device. Start with one. Scale to a fleet later.
- Save $
- **to:** /order
- Buy a Seed — $
- **product:** seed
- Founding Member · Save $
- Cognitum Seed
- **to:** /order
- Buy
- **name:** Cognitum RuView — WiFi Sensing for Privacy-First Spaces
- **description:** Turn ordinary WiFi into a real-time sensing fabric. Pose, breathing, heart rate, and occupancy from radio signals alone — no cameras, no wearables, no cloud.
- **url:** https://cognitum.one/ruview
- **name:** Cognitum RuView
- **description:** Privacy-first WiFi sensing platform. 17-point pose, contactless vital signs, through-wall presence detection running on Cognitum Seed, v0 Appliance, and V1 hardware.
- **name:** Cognitum
- **category:** Ambient Sensing Platform
- Cognitum RuView | Privacy-First WiFi Sensing
- **content:** Pose, breathing, heart rate, and occupancy from WiFi signals alone. No cameras. No wearables. Runs on Cognitum Seed and v0 Appliance.
- **content:** wifi sensing, CSI pose estimation, contactless vital signs, through-wall detection, privacy-first occupancy, ambient intelligence, ruview, cognitum seed, v0 appliance
- **href:** https://cognitum.one/ruview
- **content:** Cognitum RuView — See without cameras. Sense through walls.
- **content:** Privacy-first WiFi sensing on Cognitum Seed and v0 Appliance. Pose, vitals, and presence from radio alone.
- **content:** https://cognitum.one/ruview
- **content:** website
- **content:** https://cognitum.one/og/ruview.png
- **content:** 1200
- **content:** 630
- **content:** summary_large_image
- **content:** Cognitum RuView — See without cameras
- **content:** WiFi sensing that works through walls. 17-point pose, contactless vitals, privacy by physics.
- **content:** https://cognitum.one/og/ruview.png

_From bundle chunk `RuViewCogCatalogModal-caceYOOs.js`:_

- health
- building
- signal
- research
- industrial
- Escape
- keydown
- ${s.name} ${s.description} ${s.categoryLabel}
- /consulting?${new URLSearchParams({utm_source:M,utm_medium:"ux",utm_campaign:e.category,utm_content:e.id}).toString()}#talk-to-us
- The Cognitum Cog Catalog
- cogs ·
- categories · browse what runs on a Seed
- **placeholder:** Search cogs — try 'sleep apnea', 'queue', 'mesh routing'…
- Categories:
- Filter by category
- **Filter by category:** Show all categories
- Featured
- No cogs match — try a different phrase or click
- show all categories
- Showing
- of
- KB
- Less
- **Less:** Read more
- Talk to us
- Prev
- Page
- Next
- Catalog snapshot · operator-side live catalog at
- seed.cognitum.one/store


## Appendix 3 — /ruvector

Source: https://cognitum.one/ruvector

> Verbatim strings extracted from the page's JavaScript chunk (`RuVectorPage-sKLhKnjE.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- ruvector — running in your browser right now.
- Same engine that powers Cognitum Seed. Same vectors. Same sub-30ms search. Compiled to WASM, indexed and queried entirely in this tab.
- Free and open-source.
- **href:** https://github.com/ruvnet/ruvector
- github.com/ruvnet/ruvector
- https://cognitum.one/cf
- **label:** Implementation
- **desc:** Help integrating ruvector into our stack
- **label:** Enterprise / SLA
- **desc:** Supported deployment with SLAs
- **label:** Training
- **desc:** Workshop or onboarding for our team
- **label:** Other
- **desc:** Custom scope — we'll talk it through
- implementation
- idle
- Please enter your name.
- error
- Please enter a valid email address.
- error
- Please describe what you're building (under 2000 characters).
- error
- submitting
- ${F}/sendContactEmail
- **method:** POST
- **Content-Type:** application/json
- **inquiryType:** business
- **message:** RuVector Professional Services — ${j}${n.company?` (${n.company.trim()})`:""}: ${n.message.trim()}
- Failed
- ${F}/saveNotifyLead
- **method:** POST
- **Content-Type:** application/json
- **product:** RuVector Services
- **source:** ruvector-services
- **source:** ruvector_services
- success
- Couldn't send your request — please email hello@cognitum.one.
- error
- idle
- RuVector Professional Services
- Tell us what you're building. We'll reply within one business day with next steps, scope, and an engineering point of contact.
- success
- Request received — we'll be in touch.
- Email confirmation incoming within a few minutes; an engineer will reply within one business day.
- Close
- What kind of help do you need?
- name
- **placeholder:** Your name
- email
- **placeholder:** work@email.com
- company
- **placeholder:** Company (optional)
- message
- **placeholder:** What are you building? Scale (M vectors), embedding model, deployment target, timeline…
- submitting
- Sending…
- Send request
- Free and open-source on
- **href:** https://github.com/ruvnet/ruvector
- github.com/ruvnet/ruvector
- — no login required.
- ai
- developer
- research
- swarm
- https://github.com/ruvnet/ruvector
- Try it on real hardware
- Cognitum Seed
- **to:** /order
- **product:** seed
- Buy
- Cognitum × ruvnet/ruvector — open-source vector intelligence
- See without
- limits.
- Search at the speed of
- thought.
- ruvector
- is the open-source vector engine that powers Cognitum Seed — HNSW search, RaBitQ quantization, and WASM-first portability.
- Free to use. We help you deploy it at scale.
- Run it on Cognitum Seed · Save $
- % off
- **cta:** demo
- Try Live Demo
- **cta:** services
- Get Professional Services
- **cta:** github
- View on GitHub
- **val:** 100K+
- **lbl:** Vectors per device
- **val:** <30ms
- **lbl:** Search latency
- **val:** WASM
- **lbl:** Runs anywhere
- **val:** MIT
- **lbl:** Open-source license
- **title:** Encode
- **desc:** Turn anything — text, code, sensor readings, audio embeddings — into a fixed-length vector.
- **title:** Index
- **desc:** HNSW builds a navigable small-world graph. Adding a million vectors stays fast. Search stays predictable.
- **title:** Search
- **desc:** Query a vector, get the top-K nearest neighbors back in under 30 ms — even at 100K+ scale.
- What is ruvector?
- An
- open-source vector engine
- built for the real world.
- Most vector databases assume a Kubernetes cluster and a credit card.
- ruvector
- assumes nothing. Run it in a Lambda, in a browser tab, on a $4 microcontroller, or in a production server — same library, same API, MIT license.
- **title:** HNSW Search
- **desc:** Hierarchical navigable small-world graphs. O(log n) average lookup — adding more vectors barely changes search time.
- **title:** RaBitQ Quantization
- **desc:** Compress vectors 4-32× with bounded recall loss. Fit 1M vectors in the memory budget you'd use for 100K.
- **title:** Hyperbolic Embeddings
- **desc:** Optional hyperbolic projection for hierarchies, taxonomies, and trees. Captures structure flat Euclidean misses.
- **title:** WASM-First
- **desc:** Same library compiles to native Rust, Node bindings, Python wheels, and browser WASM. Write once, deploy everywhere.
- Core capabilities
- Built for production.
- Designed for the edge.
- Every capability we needed for Cognitum Seed — all open-source, documented, and tested at production scale.
- **title:** RAG systems
- **desc:** Retrieval-augmented generation with sub-30ms lookups. No round-trip to a managed vector DB.
- **title:** Agent memory
- **desc:** Long-term memory for AI agents — store and retrieve millions of past interactions on commodity hardware.
- **title:** Semantic search
- **desc:** Replace BM25 + reranker stacks with a single embedded vector index. Faster, lighter, smarter.
- **title:** Recommendation
- **desc:** Item-to-item and user-to-item similarity. Local, real-time, no cloud calls.
- **title:** Code search
- **desc:** Index your codebase as vectors. Semantic 'find me functions like this one' in milliseconds.
- **title:** On-device sensing
- **desc:** Match streaming sensor readings against learned patterns — anomalies, gestures, presence.
- Where teams ship ruvector
- From RAG to robotics.
- One engine, every workload.
- Edge Applications
- + cogs ship on ruvector.
- All vector ops, on-device.
- Every cog that ships on a Cognitum Seed uses ruvector for memory, embedding, and search. Browse the catalog — search, filter, see what's possible without installing anything.
- **label:** ${C.ai??0}
- **sub:** AI & Learning
- **label:** ${C.developer??0}
- **sub:** Developer Tools
- **label:** ${C.research??0}
- **sub:** Research
- **label:** ${C.swarm??0}
- **sub:** Swarm
- Browse all
- cogs →
- Pre-filtered to
- ruvector-aligned cogs · toggle to see the full catalog.
- Want this in production?
- Talk to the team that built ruvector. Implementation, tuning, SLA support — whatever your stack needs.
- Get Services
- View on GitHub
- Three ways to use ruvector
- Open source first.
- Help when you need it.
- ruvector is free, MIT-licensed, and stays that way. Cognitum sells the deep engineering help that the OSS doesn't ship with.
- Always free
- Open Source
- $0
- MIT license
- Self-serve · Community support
- Full library on GitHub
- Documentation & examples
- Rust / Node / Python / WASM
- Community Discord & issues
- Production-quality code
- View on GitHub
- Most popular
- Implementation
- Custom
- quote
- Fixed scope · 2-12 week engagements
- Integration into your stack
- Embedding model tuning
- Performance benchmarking
- Architecture review
- Team training session
- Code & deployment review
- implementation
- Request quote
- For production
- Enterprise
- SLA
- annual
- Production support · Regulated industries
- Everything in Implementation
- SLA-backed engineering support
- Custom firmware integrations
- Audit trail & compliance review
- Priority CVE response
- Direct line to core engineers
- enterprise
- Talk to us
**rust:**

```
// Cargo.toml: ruvector = "*"
use ruvector::{Index, Distance};

let mut idx = Index::hnsw(128, Distance::Cosine);
idx.insert("doc-1", &embedding_a);
idx.insert("doc-2", &embedding_b);

let hits = idx.search(&query, 5);
for hit in hits {
    println!("{}: {:.3}", hit.id, hit.score);
}
```

**node:**

```
// npm i ruvector
import { Index } from "ruvector";

const idx = Index.hnsw({ dims: 128, metric: "cosine" });
await idx.insert("doc-1", embeddingA);
await idx.insert("doc-2", embeddingB);

const hits = await idx.search(query, 5);
for (const h of hits) console.log(h.id, h.score);
```

**python:**

```
# pip install ruvector
from ruvector import Index, Distance

idx = Index.hnsw(dims=128, metric=Distance.Cosine)
idx.insert("doc-1", embedding_a)
idx.insert("doc-2", embedding_b)

for hit in idx.search(query, k=5):
    print(hit.id, hit.score)
```

**wasm:**

```
// Browser / edge / Lambda — same API.
import init, { Index } from "ruvector/wasm";

await init();
const idx = Index.hnsw({ dims: 128, metric: "cosine" });
idx.insert("doc-1", embeddingA);

// Runs entirely in your tab. Zero network.
const hits = idx.search(query, 5);
```

- rust
- **label:** Rust
- **label:** Node / TS
- **label:** Python
- **label:** Browser / WASM
- Drop it in
- Same library.
- Every runtime.
- Pick your language. The API is the same across all of them.
- Full API docs and tutorials on
- github.com/ruvnet/ruvector
- **q:** Is ruvector really free?
- **a:** Yes — MIT-licensed on GitHub. No telemetry, no login, no usage cap. Build commercial products on it.
- **q:** What's the difference between the OSS and Professional Services?
- **a:** The OSS is the engine. Professional Services is the team that built it helping you deploy it — integration, tuning, performance work, training, and SLA-backed support. The OSS is always usable without ever talking to us.
- **q:** Do I need a Cognitum Seed device?
- **a:** No. ruvector runs on any modern x86, ARM, or WASM runtime. The Seed is a convenient way to run it on a real edge device — Founding Member pricing at $257 — but the OSS works everywhere on its own.
- **q:** How fast is search at 10 million vectors?
- **a:** Single-digit milliseconds on commodity hardware with HNSW + RaBitQ. Exact numbers depend on dimensions and recall target. We benchmark for your workload as part of any Implementation engagement.
- **q:** What embedding models work with ruvector?
- **a:** Any model that outputs fixed-length float vectors — OpenAI, Cohere, Voyage, BAAI/bge, sentence-transformers, your own. ruvector doesn't run inference; you bring the embeddings.
- **q:** Do you offer training for our engineering team?
- **a:** Yes — half-day to two-day workshops covering HNSW tuning, quantization tradeoffs, embedding selection, and production deployment patterns. Included in the Implementation tier or sold standalone.
- Common questions
- Frequently
- Asked Questions
- Two ways to start
- Run it yourself
- — or run it with us.
- Start with the open-source library on your laptop, run it on a Cognitum Seed for hands-on edge deployment, or bring us in to deploy it across your production fleet.
- Hands-on
- Cognitum Seed
- Save $
- Founding Member · limited time offer
- ruvector running on real edge hardware
- Full Agentic OS + MCP server
- USB plug-and-play, 30-day money-back
- Free OTA updates for life
- **to:** /order
- Buy a Seed — $
- For production
- Professional Services
- Custom
- scope
- Schedule a call with the ruvector core team
- Integration into your stack
- Performance + recall benchmarking
- Embedding model tuning
- Team training & architecture review
- Schedule a call
- implementation
- **name:** Cognitum RuVector Professional Services
- **description:** Professional services for the open-source ruvnet/ruvector vector engine — implementation, performance tuning, enterprise support, and training.
- **name:** Cognitum.One
- **url:** https://cognitum.one
- **url:** https://cognitum.one/ruvector
- Cognitum RuVector — Professional Services for Open-Source Vector Intelligence
- **content:** ruvector is the open-source vector engine that powers Cognitum Seed — HNSW search, RaBitQ quantization, WASM-first. Free on GitHub. Cognitum offers implementation, tuning, and enterprise support.
- **content:** ruvector, vector database, HNSW, open source, vector search, RAG, agent memory, semantic search, WASM, Cognitum, professional services
- **href:** https://cognitum.one/ruvector
- **content:** Cognitum RuVector — Professional Services for Open-Source Vector Intelligence
- **content:** Open-source HNSW + RaBitQ vector engine. Free. Run it yourself or run it with us.
- **content:** https://cognitum.one/ruvector
- **content:** website
- implementation
- **utmSource:** ruvector_cogs_modal


## Appendix 4 — /appliance (v0 Appliance product page)

Source: https://cognitum.one/appliance

> Verbatim strings extracted from the page's JavaScript chunk (`AppliancePage-BE3fuNKx.js, ProductStickyBar-CJFUDEXF.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

_From bundle chunk `AppliancePage-BE3fuNKx.js`:_

- **label:** Vector memory
- **value:** RuVector
- **sub:** private kNN, federated across the cluster
- **label:** Spatial sensing
- **value:** RuView
- **sub:** Wi-Fi & sensor signals → presence, vitals, activity
- **label:** Agent runtime
- **value:** RuFlo
- **sub:** self-learning agents + MCP tool gateway
- **label:** Fleet role
- **value:** Central core
- **sub:** orchestrates Seeds + ESP32 sensors on your LAN
- **label:** Deployment
- **value:** Air-gapped or mesh
- **sub:** single box, or cluster across sites
- **label:** Cluster
- **value:** Leader/follower
- **sub:** HMAC-signed, federated kNN, OTA rollouts
- **label:** Discovery
- **value:** Auto
- **sub:** Tailscale / mDNS on your network
- **label:** Interfaces
- **value:** Browser · MCP · REST
- **sub:** 10-page console, agent-ready
- **title:** Sovereign AI
- **body:** Runs on your network. Your data never leaves the rack. No cloud calls, no telemetry, no exfil risk.
- **title:** Always-On
- **body:** Milliwatt-class idle, event-driven compute. Live 24/7 without a GPU-box energy bill.
- **title:** Plug-and-Play
- **body:** Appears on your LAN, browser-managed, MCP-integrated. Most deployments are up in under 15 minutes.
- **title:** Fleet-Ready
- **body:** One appliance or hundreds. OTA-managed, Ed25519-attested, fleet-discoverable.
- **title:** Security Operations
- **body:** On-prem log triage and anomaly detection for SOC teams. Inference at the edge — alerts in milliseconds, not seconds.
- **title:** Industrial & OT
- **body:** Real-time signal analysis on the shop floor. Air-gapped or DMZ-isolated networks with no cloud dependency.
- **title:** Distributed Retail / Branch
- **body:** AI inference at every store or branch office, managed centrally. No per-site GPU rack required.
- **title:** Regulated & Sovereign Workloads
- **body:** Healthcare, finance, government, defense — anywhere data residency and sovereignty are non-negotiable.
- **q:** Do you offer volume pricing?
- **a:** Yes — contact us. Pricing tiers for 10+, 50+, and 100+ unit orders. Tell us your unit count in the form below.
- **q:** Procurement, invoicing, NET-30 terms?
- **a:** Yes for qualified orders. Mention this in your inquiry and we'll walk through purchasing terms.
- **q:** Security review docs — SOC2, threat model, pen test report?
- **a:** Available under NDA. Email support@cognitum.one to request.
- **q:** I need help deploying / integrating. Where do I start?
- **a:** For deployment guidance, integration questions, or fleet-rollout support, reach support@cognitum.one — a member of our team will work through it with you.
- **q:** Warranty and support?
- **a:** Standard 1-year hardware warranty. For extended support arrangements, reach support@cognitum.one.
- **q:** How long to get a unit running?
- **a:** Plug it in, plug into your network, browse to its discovery page. Most deployments are up and running in under 15 minutes.
- **name:** Cognitum v0 Appliance
- **description:** RuVector, RuView and RuFlo in a single appliance — the private, always-on core that orchestrates Seeds and sensors across your network. Air-gapped or distributed across sites.
- **name:** Cognitum
- **category:** AI Inference Hardware
- **priceCurrency:** USD
- **availability:** https://schema.org/PreOrder
- **url:** https://cognitum.one/appliance
- Cognitum v0 Appliance — Sovereign AI for Your Network | Cognitum.One
- **content:** The Cognitum v0 Appliance: RuVector, RuView and RuFlo in one box. The private, always-on core that lives on your network alongside your Seeds and sensors — air-gapped at a single site, or clustered across many.
- **href:** https://cognitum.one/appliance
- **content:** product
- **content:** https://cognitum.one/appliance
- **content:** Cognitum v0 Appliance — Limited Edition · $991
- **content:** RuVector, RuView and RuFlo in one box. The private, always-on core for your Seeds and sensors. Numbered limited edition — bundle includes a Seed in 2 weeks, Appliance follows in 6–8 weeks.
- **content:** v0 Appliance · $991 Limited Edition
- **content:** RuVector + RuView + RuFlo in one box. Numbered, signed, on your network. Bundle includes a Seed shipped within 2 weeks.
- Cognitum v0 Appliance
- Sovereign AI
- for Your Network.
- Always-on, sub-30ms, self-learning. Rack it and forget it.
- The Cognitum v0 Appliance —
- RuVector, RuView and RuFlo in one box
- . The private, always-on core that orchestrates your Seeds and sensors, on your network. Run one air-gapped, or cluster many across sites.
- hero
- Talk to Us
- **source:** hero
- **to:** /order?product=v0
- Reserve Edition — $
- Bundle:
- Designed and assembled in Oakville, ON
- Ed25519 hardware-rooted security
- **alt:** Cognitum v0 Appliance — RuVector, RuView and RuFlo in one box
- RuVector, RuView, RuFlo — in one box.
- The three Cognitum runtimes, pre-installed and pre-wired.
- Why an appliance, not a cloud subscription?
- Because some workloads can't go to the cloud — and the ones that can shouldn't have to pay for it 24/7.
- Where it fits.
- Four common deployment shapes — the appliance handles them all.
- Sits on your LAN. Talks to your stack.
- Behind your firewall, discovered by clients via mDNS or static IP, MCP-integrated out of the box. SSO / IdP wiring is on the roadmap. For deployment specifics under NDA, get in touch.
- lan-section
- Talk to Us
- Need help deploying at scale?
- Pilot deployments, fleet rollouts, custom firmware, MCP integrations, OTA strategy, SLA-backed support. For one-off deployment questions, you can also email
- **href:** mailto:support@cognitum.one
- support@cognitum.one
- card
- 1 of 1,000 · Numbered Limited Edition
- Each Appliance is laser-numbered, registered to its owner, and ships with a Cognitum Seed inside 2 weeks.
- Reserve at the pre-sale price of $
- — regular $
- after the edition closes.
- **to:** /order?product=v0
- **source:** scarcity
- Reserve your number — $
- **href:** #talk-to-expert
- scarcity
- Volume / NDA inquiry
- Frequently asked.
- Ready to roll out fleet-scale AI on your network?
- Tell us about your deployment. We'll match you to the right hardware count and support tier.
- final-cta
- Talk to Us
- **source:** final-cta
- **to:** /order?product=v0
- Reserve Edition — $
- · Pre-sale
- (regular $
- ) · Ships in
- **productName:** v0 Appliance · Limited Edition · Numbered
- **price:** $991
- **strike:** $1091
- **hint:** Bundle: Seed in 2 weeks, Appliance in 6–8 weeks
- **href:** /order?product=v0
- **cta:** Reserve

_From bundle chunk `ProductStickyBar-CJFUDEXF.js`:_

- Order now
- sticky-buy-dismissed-${n}


## Appendix 5 — /v0 (v0 Appliance technical deck)

Source: https://cognitum.one/v0

> Verbatim strings extracted from the page's JavaScript chunk (`PublicV0DeckPage-ixJKZauK.js, PublicDeckShell-6oGxuMlw.js, PublicDeckOverviewSlide-DKBM_8iJ.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

_From bundle chunk `PublicV0DeckPage-ixJKZauK.js`:_

- Cognitum v0 Appliance — Technical Deck
- **content:** Cognitum v0 Appliance — RuVector, RuView and RuFlo in one box. Architecture, fleet orchestration, and the private always-on core for your Seeds and sensors.
- **href:** https://cognitum.one/v0
- **content:** website
- **content:** https://cognitum.one/v0
- **content:** Cognitum v0 Appliance — Technical Deck
- **content:** RuVector + RuView + RuFlo in one box. The private always-on core for your Seeds and sensors. Architecture deck.
- **content:** Cognitum v0 Appliance — Technical Deck
- **content:** RuVector + RuView + RuFlo in one box. Architecture, fleet, security.
- **pdfFilename:** cognitum-v0-appliance.pdf

_From bundle chunk `PublicDeckShell-6oGxuMlw.js`:_

- **path:** /intro
- **label:** Introduction
- **path:** /seed
- **label:** Cognitum Seed
- **path:** /v0
- **label:** V0 Appliance
- **path:** /deck/security
- **label:** Security
- **path:** /deck/technical
- **label:** Technical Deep Dive
- **path:** /deck/agentic-os
- **label:** Agentic OS
- **path:** /deck/enterprise
- **label:** Enterprise
- **path:** /deck
- **label:** Investor
- **path:** /deck/use-cases
- **label:** Use Cases
- **path:** /deck/patent
- **label:** Patent
- Collapse controls
- **Collapse controls:** Expand controls
- Exit fullscreen (Esc)
- **Exit fullscreen (Esc):** Fullscreen (F)
- **title:** Download PDF
- **title:** Contact us
- **title:** More decks
- **alt:** Cognitum
- **to:** /intro
- Intro
- **to:** /seed
- Seed
- **to:** /deck/security
- Security
- **to:** /order
- Order — $257

_From bundle chunk `PublicDeckOverviewSlide-DKBM_8iJ.js`:_

- **path:** /intro
- **label:** Introduction
- **description:** End-user overview of Cognitum — what it is, how it works, and where it fits
- **path:** /seed
- **label:** Cognitum Seed
- **description:** Self-learning smart sensor — 100K+ vectors, USB plug-and-play, available now for $257
- **path:** /v0
- **label:** V0 Appliance
- **description:** Hardware architecture, protocol stack, and silicon benchmarks
- **path:** /deck/security
- **label:** Security
- **description:** Zero-trust detection, MinCut isolation, and compliance automation
- **path:** /deck/technical
- **label:** Technical Deep Dive
- **description:** Hyperbolic embeddings, GNN, WASM SIMD, and benchmark results
- **path:** /deck/agentic-os
- **label:** Agentic OS
- **description:** Agent runtime, MCP integration, and graph intelligence layer
- **path:** /deck/enterprise
- **label:** Enterprise
- **description:** Deployment models, ROI analysis, pricing, and partner channels
- **path:** /deck
- **label:** Investor Deck
- **description:** Market opportunity, financials, team, and investment thesis
- **path:** /deck/use-cases
- **label:** Use Cases
- **description:** Industrial IoT, healthcare, smart buildings, finance, and robotics
- **path:** /deck/patent
- **label:** Patent Portfolio
- **description:** 40+ patents ready to file across 5 families and 12 jurisdictions
- Currently viewing
- Cognitum Presentations
- Explore All Decks
- All presentations — public and investor-only
- Deep-dive presentations covering hardware, security, architecture, and enterprise


## Appendix 6 — /deck/v0

Source: https://cognitum.one/deck/v0

> Verbatim strings extracted from the page's JavaScript chunk (`V0DeckPage-kYtrwEZA.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- Cognitum v0 — Technical Deck
- **content:** noindex, nofollow
- **pdfFilename:** cognitum-v0-deck.pdf


## Appendix 7 — /deck (pitch deck shell)

Source: https://cognitum.one/deck

> Verbatim strings extracted from the page's JavaScript chunk (`PitchDeckPage-DQhBu4uw.js, PitchDeckShell-mnXdEB-2.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

_From bundle chunk `PitchDeckPage-DQhBu4uw.js`:_

- Cognitum — Investor Deck
- **content:** noindex, nofollow

_From bundle chunk `PitchDeckShell-mnXdEB-2.js`:_

- 27a5f93b6446af5fc57ba7f2c0b7fa486d56ddcfe1c41d8373ba4cd246cc45eb
- SHA-256
- **alt:** CES 2026 Innovation Awards Honoree
- **alt:** Cognitum
- Recognized for pioneering the world's first agentic chip — purpose-built silicon for always-on, self-learning intelligence at the edge.
- Investor Deck
- Confidential. Enter access code to continue.
- **placeholder:** Access code
- Incorrect access code. Please try again.
- Verifying...
- **Verifying...:** Enter
- **path:** /intro
- **label:** Introduction
- **path:** /deck
- **label:** Investor
- **path:** /v0
- **label:** V0 Appliance
- **path:** /deck/agentic-os
- **label:** Agentic OS
- **path:** /deck/security
- **label:** Security
- **path:** /deck/enterprise
- **label:** Enterprise
- **path:** /deck/technical
- **label:** Technical
- **path:** /deck/use-cases
- **label:** Use Cases
- **path:** /deck/patent
- **label:** Patent
- Collapse controls
- **Collapse controls:** Expand controls
- Exit fullscreen (Esc)
- **Exit fullscreen (Esc):** Fullscreen (F)
- **title:** Download PDF
- **title:** Contact us
- **title:** Switch deck


## Appendix 8 — /intro (intro deck)

Source: https://cognitum.one/intro

> Verbatim strings extracted from the page's JavaScript chunk (`IntroDeckPage-Dto0YGXT.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- **alt:** Cognitum.One
- Intelligence For
- The Real World
- Always-on, self-learning agents that live where your data is born — at the edge, in the real world, in real time. No cloud required.
- **alt:** CES 2026 Innovation Awards Honoree
- CES Innovation Awards 2026 Honoree
- **name:** Cognitum Seed
- **status:** Available Now — $257
- **description:** Credit-card-sized smart sensor. Plug in USB, it starts learning. 100K+ vector memories, under 1.5W.
- **features:** USB plug-and-play
- Self-learning
- No cloud needed
- **name:** v0 Appliance
- **status:** Seed owners first
- **description:** Desktop appliance with 7 agentic tiles. Coordinates multiple Seeds and adds decision-making context.
- **features:** 4,200 GOPS
- Under 15W
- Local coordination
- The Roadmap
- Sensor → Appliance →
- Everything
- Three products, one architecture. Start small, scale to any device.
- **title:** 1. Plug In the Seed
- **description:** Connect Cognitum Seed via USB. It powers on instantly — no setup, no app, no account required.
- **title:** 2. It Starts Sensing
- **description:** Seed reads from connected sensors and begins recording. Every data point becomes a searchable vector memory.
- **title:** 3. It Learns What's Normal
- **description:** Over time, Seed builds a picture of your environment. It learns patterns, baselines, and what "normal" looks like — all on-device.
- **title:** 4. It Flags What's Not
- **description:** When something changes — a spike, a drift, an anomaly — Seed catches it instantly. No rules to write. It figured out what matters.
- **title:** 5. No Cloud Required
- **description:** Everything stays on-device. No subscriptions, no internet dependency. Your data never leaves the hardware.
- Getting Started
- How It
- Works
- Five steps from unboxing to self-learning intelligence.
- **title:** On-Device Learning
- **desc:** Agentic tiles adapt to your environment in real time. No training data leaves your premises.
- **title:** Real-Time Perception
- **desc:** Sub-millisecond spike-to-output processing. See, understand, and react before humans notice.
- **title:** Multi-Agent Coordination
- **desc:** Run hundreds of AI agents simultaneously. Each agent spawns in 50ms with just 32MB of memory.
- **title:** Built-In Security
- **desc:** 3-layer defense detects threats in under 10ms. 25 levels of adaptive meta-learning protect against new attacks.
- **title:** Self-Healing
- **desc:** Byzantine fault tolerance across tiles. If a tile fails, the system recovers in under 2 seconds — automatically.
- **title:** Extreme Efficiency
- **desc:** ~5 microwatts per inference — 500x less power than GPU-based solutions. Runs 24/7 under 15 watts total.
- **title:** Complete Privacy
- **desc:** All processing stays local. No cloud calls, no data exfiltration, no vendor lock-in. Your data is yours.
- **title:** Universal Protocol
- **desc:** Custom 33-byte protocol runs at 9.85M ops/sec — 1,000x faster than MQTT. Works with any device.
- **title:** Edge-Native Architecture
- **desc:** No cloud dependency. Operates at the edge with full autonomy — ideal for air-gapped and remote deployments.
- Capabilities
- What It
- Can Do
- Intelligence, security, and efficiency — all in a single device.
- **name:** Claude Code
- **maker:** Anthropic
- **name:** Codex
- **maker:** OpenAI
- **name:** Gemini Code Assist
- **maker:** Google
- **name:** Copilot & Others
- **maker:** GitHub+
- **title:** Instant Responses
- **desc:** Your coding agent runs locally — no waiting for cloud round-trips
- **title:** Works Offline
- **desc:** No internet? No problem. Your agent keeps working without a connection
- **title:** Remembers Your Code
- **desc:** Learns your codebase over time — no need to re-explain context every session
- **title:** Your Code Stays Yours
- **desc:** Nothing leaves the device. Your source code and data stay completely private
- **value:** 50ms
- **label:** Agent starts working
- **value:** 100x
- **label:** Faster pattern search
- **value:** $0/mo
- **label:** No cloud subscription
- Built for the Agentic Coding Era
- Your Tools.
- Your Hardware.
- Use your favorite AI coding tools — but run them on your own hardware. Faster, private, and always available. No cloud dependency.
- Works With
- How It Flows
- You ask
- Seed handles it
- Cloud if needed
- Most tasks stay local. Only big jobs go to the cloud.
- Why It's Better Locally
- What You Get
- Start with Seed today. As we ship Agentic OS updates over the air, your tools get faster — no changes needed
- **title:** Security & Surveillance
- **description:** Real-time threat detection, anomaly analysis, and autonomous response across cameras and sensors. Detects intrusions in under 1 millisecond.
- **specs:** <1ms detection  •  12K+ requests/sec
- **title:** Industrial & Manufacturing
- **description:** Predictive maintenance, quality inspection, and process optimization. Monitors equipment 24/7 with near-zero idle power consumption.
- **specs:** 24/7 operation  •  <15W total power
- **title:** Healthcare & Life Sciences
- **description:** Patient monitoring, anomaly detection, and diagnostic assistance. Processes physiological signals with 200-microsecond precision.
- **specs:** 200µs spike detection  •  Fault-tolerant
- **title:** Robotics & Autonomous Systems
- **description:** Multi-robot coordination, real-time path planning, and shared intelligence. Agents spawn in 50ms and coordinate instantly.
- **specs:** 50ms agent spawn  •  Real-time coordination
- **title:** Smart Buildings & Infrastructure
- **description:** Occupancy intelligence, energy optimization, and environmental monitoring. Turns any space into an adaptive, self-learning environment.
- **specs:** Event-driven  •  Near-zero idle power
- **title:** Edge & IoT Networks
- **description:** Local inference hub for distributed sensor networks. Processes millions of events per second without cloud round-trips.
- **specs:** 9.85M ops/s  •  No cloud dependency
- Applications
- Where It
- Fits
- One appliance, many industries. Cognitum adapts to your environment.
- **name:** Reuven Cohen (rUv)
- **detail:** Cloud pioneer. $1.2B+ exit. Coined 'Agentic Engineer.'
- **group:** founder
- **name:** Mark Templeton
- **detail:** Citrix CEO ~20 yrs. $200M → $3B+ revenue.
- **group:** leadership
- **name:** D. Christopher Keil
- **detail:** Kellogg MBA. Silicon Valley strategist.
- **group:** leadership
- founder
- leadership
- The Team
- Proven Pioneers.
- One Mission.
- A cloud and agentic-AI pioneer, a legendary advisor, and a fearless CEO — building the layer the future runs on.
- **to:** /team
- Read the full Origin Story →
- Cognitum Seed smart sensor
- USB-C power & data cable
- 100K+ vector memory on-device
- Self-learning firmware
- REST API access
- Quickstart guide
- **date:** Now
- **label:** Cognitum Seed — $257
- **date:** Next
- **label:** v0 Appliance — Seed owners first
- **date:** Always
- **label:** Free signed OTA updates for life
- Get Started
- Ready to
- Begin?
- Cognitum Seed is available today. Order now and start learning from day one.
- **to:** /order
- Order Seed — $257
- **href:** mailto:contact@cognitum.one
- or contact us for volume pricing
- What's Included
- Timeline
- $257
- Cognitum Seed — available now
- Get in Touch
- Interested in Cognitum for your organization? Reach out for early access, volume pricing, custom integrations, or technical questions.
- **href:** mailto:contact@cognitum.one
- contact@cognitum.one
- **href:** https://cognitum.one/#talk-to-expert
- Visit website
- Cognitum One Consulting
- Agentic Engineering &
- Spatial Intelligence
- Deploy the same RuView + RuVector + Agentic OS stack we ship in the Seed — tuned to your environment, your domain models, your integrations.
- Agentic Engineering
- Adaptive RuVector memory — 100K+ embeddings, sub-30ms search
- Offline-first agent orchestration on edge hardware
- Cryptographic Ed25519 provenance on every memory write
- Deployable on Cognitum Seed, V0 Appliance, or your own hardware
- Spatial Intelligence
- 17-point pose estimation from WiFi CSI — 92.9% PCK@20
- Contactless vital signs: breathing, heart rate, sleep
- Through-wall presence + occupancy at building scale
- MERIDIAN domain generalization — no per-site retraining
- **name:** Discovery
- **duration:** 2 weeks
- **body:** Workshops, tech-fit assessment, roadmap. Fixed-fee, mutual NDA.
- **name:** Pilot
- **duration:** 8–12 weeks
- **body:** RuView deployment + RuVector schema + 2–3 agentic workflows. Success-gated.
- **name:** Production
- **duration:** Multi-quarter
- **body:** Full deployment + training + SLA-backed support. Multi-year contract.
- **to:** /consulting
- Explore consulting
- Or jump straight to
- **to:** /consulting#talk-to-us
- talk to us
- — 1-business-day response.
- Cognitum.One — Intelligence For The Real World
- **content:** Cognitum.One: always-on, self-learning AI agents that live where your data is born — at the edge, in the real world, in real time. Starts with the Seed, a $257 credit-card-sized smart sensor. No cloud required.
- **content:** cognitum, intelligence for the real world, self-learning AI, edge intelligence, smart sensor, agentic computing, edge AI, offline AI, CES 2026
- **href:** https://cognitum.one/intro
- **content:** website
- **content:** https://cognitum.one/intro
- **content:** Cognitum.One — Intelligence For The Real World
- **content:** Always-on, self-learning AI agents that live where your data is born. The introduction deck.
- **content:** Cognitum.One — Intelligence For The Real World
- **content:** Always-on, self-learning AI agents at the edge. Introduction deck.
- **pdfFilename:** cognitum-introduction.pdf


## Appendix 9 — /deck/technical

Source: https://cognitum.one/deck/technical

> Verbatim strings extracted from the page's JavaScript chunk (`TechnicalDeckPage-80gWJf_D.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- **alt:** Cognitum
- Technical Deep Dive
- Architecture, algorithms, and benchmarks behind spatial AI for the real world
- < / > Engineering Reference
- **title:** System Architecture
- **plain:** How the platform is organized — three layers that work like a nervous system, escalating only when needed
- **title:** Hyperbolic Embeddings
- **plain:** A smarter way to represent hierarchies — like fitting an infinitely branching tree into a small space
- **title:** Graph Neural Networks
- **plain:** How devices learn from their neighbors — like a social network where everyone shares what they know
- **title:** Graph Partitioning
- **plain:** Splitting networks into self-sufficient zones — like drawing city boundaries with minimal road closures
- **title:** WASM Acceleration
- **plain:** Running code anywhere at near-native speed — like a universal shipping container for software
- **title:** Wire Protocol
- **plain:** A compact language for device communication — like a perfectly structured envelope that machines read instantly
- **title:** On-Device Learning
- **plain:** Cognitum Seed learns directly on the device — no cloud, no delay, no data leaving the hardware
- **title:** Benchmarks
- **plain:** Real performance numbers — how fast, how small, how efficient compared to existing approaches
- Welcome
- What We'll
- Cover
- This deck walks through the core technologies behind Cognitum's spatial AI platform — the engine that powers the Seed device and v0 Appliance, bringing real-time intelligence to the physical world. Each section starts with a plain-language explainer before diving into the technical details.
- Concept Intro
- Each section begins with a simple analogy and visual diagram
- Technical Detail
- Then the deep-dive with specs, algorithms, and architecture
- Benchmarks
- The deck closes with real performance data and comparisons
- Use arrow keys or scroll to navigate
- **title:** Layer 1: Agentic Chip
- **label:** Engine
- **value:** Spiking neural nets
- **label:** Execution
- **value:** Event-gated
- **label:** Power
- **value:** ~5 µW per inference
- **label:** Latency
- **value:** <1 µs spike-to-output
- **title:** Layer 2: Coordination
- **label:** Routing
- **value:** GNN message passing
- **label:** Search
- **value:** HNSW index
- **label:** Partition
- **value:** MinCut splitting
- **label:** Interface
- **value:** MCP tool protocol
- **title:** Layer 3: Escalation
- **label:** Compute
- **value:** GPU / FPGA on-demand
- **label:** Workload
- **value:** Model inference
- **label:** Default
- **value:** Power-gated off
- **label:** Trigger
- **value:** Complexity threshold
- System Architecture
- Three-Layer
- Nervous System
- escalate
- **escalate:** coordinate
- Data flows bottom-up. Each layer activates only when the one below cannot handle the workload.
- **text:** Hierarchies (like org charts) grow exponentially — flat math can't keep up
- **text:** Hyperbolic space fits exponential data into compact representations
- **text:** Parent-child relationships are preserved naturally, not forced
- **aspect:** Family tree (7 levels)
- **flat:** 127 nodes crammed together
- **curved:** Each level has room to grow
- **aspect:** File system
- **flat:** Paths blur at scale
- **curved:** Nested folders stay distinct
- **aspect:** Device hierarchy
- **flat:** 100+ agents collide
- **curved:** Natural tree separation
- **aspect:** Compression
- **flat:** 100-dim needed
- **curved:** 10-dim equivalent
- Concept: Embedding Space
- Why
- Curved Math?
- Think of a family tree. Each generation doubles. On a flat surface, the leaves quickly run out of room. In curved (hyperbolic) space, there's
- always
- room for more branches.
- Flat Space vs Curved Space
- Flat (Euclidean)
- crowded at edges
- Curved (Hyperbolic)
- room at every level
- Why This Matters
- 10x compression
- Hyperbolic embeddings need ~10x fewer dimensions to represent the same hierarchical data with equal fidelity.
- Example
- Flat Space
- Curved Space
- **label:** Exponential capacity in linear dimensions
- **label:** Natural tree / hierarchy encoding
- **label:** 128-dim Poincaré ball embeddings
- **label:** Distance preserves semantic relationships
- Embedding Space
- Hyperbolic
- Latent Space
- Poincaré Disk Model
- root
- leaves
- Why Hyperbolic?
- Euclidean vs Hyperbolic
- Euclidean R^n
- Polynomial growth
- Hyperbolic H^n
- Exponential growth
- Distance metric:
- d(x,y) = arcosh(1 + 2||x-y||² / ((1-||x||²)(1-||y||²)))
- **title:** Social Network
- **desc:** Your friends influence your opinions. GNNs learn from neighbors the same way — each node updates based on what its connections know.
- **title:** Message Passing
- **desc:** Nodes send messages to their neighbors. After several rounds, every node understands the whole neighborhood — not just its own data.
- **title:** Why Not Just Tables?
- **desc:** Traditional AI needs flat rows of data. But device networks are graphs — connections matter as much as the data itself.
- **title:** Real World Use
- **desc:** A sensor detects a threat. Its neighbors learn instantly. The whole network adapts in milliseconds — no central server needed.
- Concept: Graph Intelligence
- How Devices
- Learn Together
- In a social network, you learn from your friends.
- Graph Neural Networks
- work the same way — each device learns from its connected neighbors.
- How It Works: 3 Rounds of Learning
- Round 1
- Round 2
- Round 3
- r1-${s}
- knows only self
- AB
- BC
- AC
- r2-${s}
- knows neighbors
- ABC
- r3-${s}
- knows everything
- **markerEnd:** url(#arrowGNN)
- **orient:** auto
- In Practice: Threat Detection
- **label:** Sensor
- **status:** alert
- **label:** Camera
- **status:** learns
- **label:** Lock
- **status:** learns
- **label:** Hub
- **status:** adapts
- alert
- rgba(239,68,68,0.15)
- **rgba(239,68,68,0.15):** rgba(34,211,238,0.1)
- alert
- rgb(239,68,68)
- **rgb(239,68,68):** rgb(34,211,238)
- **label:** Topology-aware representations
- **desc:** Message-passing layers learn from graph structure
- **label:** Native graph input
- **desc:** Operates directly on network graph, not flattened vectors
- **label:** Aggregation
- **desc:** Mean / attention pooling across neighborhoods
- **label:** Dual output
- **desc:** Per-node embeddings + graph-level feature vector
- Graph Intelligence
- Graph Neural
- Networks
- Message Passing
- h_v^(k+1) = AGG(h_u : u in N(v))
- Learns structure, not just features. Topology is the signal.
- **scenario:** Threat detected
- **without:** Entire network at risk
- **with:** Compromised zone isolated instantly
- **scenario:** Heavy workload
- **without:** All devices slow down
- **with:** Load balanced across partitions
- **scenario:** Network grows
- **without:** Coordination overhead explodes
- **with:** Sub-groups manage themselves
- Concept: Graph Partitioning
- Dividing Networks
- Smartly
- Imagine a city with neighborhoods. A
- MinCut
- finds the best place to draw boundaries — cutting the fewest roads while creating self-sufficient zones.
- Before & After Partitioning
- Before: One Big Network
- tangled, no boundaries
- After: Smart Partitions
- a-${s}
- ea-${n}
- b-${s}
- eb-${n}
- c-${s}
- ec-${n}
- clean, isolated zones
- The Key Idea
- MinCut
- = find the
- fewest connections to cut
- that split a network into isolated groups. Like drawing borders with the least disruption.
- Why Partition?
- Without
- With MinCut
- Result:
- Self-healing zones that contain failures and balance load automatically
- **name:** Stoer-Wagner
- **approach:** Exact, deterministic
- **complexity:** O(VE + V² log V)
- **perf:** 12 µs for 50 nodes
- **name:** Karger's
- **approach:** Randomized, probabilistic
- **complexity:** O(V² log³ V)
- **perf:** Monte Carlo verification
- **name:** Spectral
- **approach:** Fiedler vector, eigendecomposition
- **complexity:** O(V + E) iterative
- **perf:** Best for large sparse graphs
- **avx:** 12 µs
- **rust:** 87 µs
- **wasm:** 340 µs
- **js:** 1.31 ms
- **avx:** 48 µs
- **rust:** 0.35 ms
- **wasm:** 1.3 ms
- **js:** 5.2 ms
- **avx:** 0.19 ms
- **rust:** 1.4 ms
- **wasm:** 5.1 ms
- **js:** 21 ms
- **avx:** 1.2 ms
- **rust:** 8.7 ms
- **wasm:** 32 ms
- **js:** 131 ms
- Graph Partitioning
- MinCut
- Algorithms
- Stoer-Wagner: Nodes x Runtime
- Nodes
- AVX-512
- Rust
- WASM
- JS
- 109x
- speedup with AVX-512 SIMD vs JavaScript
- **label:** Cloud API call
- **latency:** 100-500ms
- **privacy:** Data leaves device
- **offline:** No
- **label:** JavaScript (browser)
- **latency:** 10-50ms
- **privacy:** Local
- **offline:** Yes
- **label:** WASM (browser)
- **latency:** 2-10ms
- **privacy:** Local
- **offline:** Yes
- **label:** Native (Rust/C)
- **latency:** <1ms
- **privacy:** Local
- **offline:** Yes
- **title:** Runs Everywhere
- **desc:** Same code works in browsers, phones, servers, and embedded devices
- **title:** Near-Native Speed
- **desc:** 3-10x faster than JavaScript, closing the gap with native code
- **title:** Tiny Footprint
- **desc:** Our WASM module is just 203 KB — smaller than most images
- **title:** Sandboxed & Safe
- **desc:** WASM runs in a secure sandbox — can't access memory it shouldn't
- Concept: Compute Pipeline
- Running Code
- Everywhere
- WebAssembly (WASM)
- is like a shipping container for code. Write it once, and it runs at near-native speed on any platform — no cloud needed.
- Speed Comparison
- Privacy:
- Works offline:
- The Shipping Container Analogy
- Before shipping containers, cargo had to be repacked for every ship, train, and truck. WASM does for code what containers did for shipping —
- write once, run anywhere
- , with guaranteed compatibility.
- Cognitum compiles to
- WASM + SIMD
- for browser/edge delivery, and
- AVX-512
- for server/hardware — same logic, different targets
- **label:** AVX-512
- **desc:** 512-bit vectors, 8 edges/cycle
- **label:** WASM SIMD
- **desc:** Browser-native, no server round-trip
- **label:** Rust + Rayon
- **desc:** Work-stealing parallelism
- **label:** Flash Attention
- **desc:** 2.5x-7.5x speedup
- **label:** JS baseline
- **label:** WASM
- **label:** Rust native
- **label:** AVX-512
- Compute Pipeline
- WASM
- Acceleration
- Execution Pipeline
- **label:** Browser / Edge
- **sub:** Client runtime
- **label:** WASM Module
- **sub:** 203 KB compiled
- **label:** SIMD Engine
- **sub:** 128-bit lanes
- **label:** Results
- **sub:** Zero server round-trip
- MinCut Speedup (50 nodes, Stoer-Wagner)
- **name:** HTTP/REST
- **format:** Text (JSON)
- **overhead:** ~500+ bytes
- **speed:** Slow
- **useCase:** Web apps
- **name:** MQTT
- **format:** Text
- **overhead:** ~14 bytes
- **speed:** Moderate
- **useCase:** IoT sensors
- **name:** gRPC
- **format:** Binary (Protobuf)
- **overhead:** ~50 bytes
- **speed:** Fast
- **useCase:** Microservices
- **name:** Cognitum
- **format:** Binary (custom)
- **overhead:** 33 bytes
- **speed:** Ultra-fast
- **useCase:** Agent networks
- Concept: Wire Protocol
- A Language for
- Machines
- Devices need a common language to talk to each other. A
- wire protocol
- is like an envelope format — it defines where the address goes, where the stamp goes, and how to read what's inside.
- Think of It Like Mail
- Header (The Envelope)
- **label:** From
- **label:** To
- **label:** Time
- **label:** Type
- **label:** Check
- Payload (The Letter)
- 33 bytes header + variable payload
- Why Not Just Use JSON?
- **text:** Binary is 10-100x smaller than text-based formats
- **text:** No parsing overhead — machines read bytes directly
- **text:** Built-in integrity checks catch corrupted messages
- **text:** Fixed header = predictable, zero-copy reads
- Protocol Comparison
- Protocol
- Format
- Overhead
- Speed
- The Cognitum protocol is purpose-built for
- agent-to-agent communication
- — minimal overhead, maximum throughput, zero parsing delay
- **name:** magic
- **name:** version
- **name:** type
- **name:** flags
- **name:** epoch
- **name:** sequence
- **name:** sender_id
- **name:** payload_length
- **name:** CRC32
- **label:** 9.85M ops/s decode throughput
- **label:** Zero-copy payload access
- **label:** 64-bit sliding replay window
- **label:** Optional Ed25519 signatures
- **label:** no_std compatible (bare metal)
- **name:** Cognitum
- **name:** gRPC
- **name:** CoAP
- **name:** MQTT
- Wire Protocol
- Binary
- Protocol
- 33-Byte Header
- + variable payload
- Total: 33B + N
- Protocol Features
- Throughput (K ops/s)
- ${(t.value/1e3).toFixed(1)}M
- ${t.value}K
- 1,000x
- faster than MQTT / CoAP. Zero-copy. Bare-metal compatible.
- **aspect:** Latency
- **cloud:** 100ms-2s round trip
- **local:** <1ms on-device
- **winner:** local
- **aspect:** Privacy
- **cloud:** Data sent to server
- **local:** Data never leaves
- **winner:** local
- **aspect:** Offline
- **cloud:** Stops working
- **local:** Always available
- **winner:** local
- **aspect:** Power
- **cloud:** Radio + network
- **local:** ~5 µW per cycle
- **winner:** local
- **aspect:** Cost
- **cloud:** Per-API-call fees
- **local:** Zero marginal cost
- **winner:** local
- **aspect:** Model size
- **cloud:** Unlimited
- **local:** Constrained
- **winner:** cloud
- **title:** No Cloud Dependency
- **desc:** Works in basements, airplanes, and off-grid sites
- **title:** Privacy by Design
- **desc:** Sensitive data never leaves the device
- **title:** Instant Adaptation
- **desc:** Learns and responds in microseconds, not seconds
- **title:** Ultra-Low Power
- **desc:** Runs on battery for months, not hours
- Concept: On-Device Learning
- Learning Without
- the Cloud
- Most AI sends data to the cloud, waits for a response, then acts. Cognitum Seed
- learns directly on the device
- — like how your brain learns to catch a ball without consulting a textbook.
- Cloud AI vs On-Device AI
- Cloud AI
- Device
- **markerEnd:** url(#arrowOrange)
- upload
- Cloud
- server
- **markerEnd:** url(#arrowOrange)
- result
- Act
- ~200ms
- On-Device AI
- Sense → Learn
- on device
- **markerEnd:** url(#arrowPurple)
- Act
- <1ms
- 200x faster
- **orient:** auto
- Metric
- Cloud
- On-Device
- Continuous Learning Loop
- The device runs a 6-step loop:
- Sense
- the environment,
- Encode
- data into embeddings,
- Attend
- to what matters,
- Propagate
- through the graph,
- Cut
- to isolate, and
- Learn
- from results. This happens thousands of times per second.
- Every inference is also a learning opportunity — the device gets
- smarter with every interaction
- **label:** Sense
- **detail:** Event-driven spike detection
- **label:** Encode
- **detail:** Poincaré ball embedding (128-dim)
- **label:** Attend
- **detail:** Sparse attention (zero compute when idle)
- **label:** Propagate
- **detail:** GNN message passing
- **label:** Cut
- **detail:** MinCut graph partitioning
- **label:** Learn
- **detail:** Weight update (~5 µW per cycle)
- Inference Loop
- On-Device Learning
- Pipeline
- No cloud. No batching. No wasted cycles.
- **metric:** Protocol throughput
- **value:** 9.85M ops/s
- **vs:** 1,000x MQTT
- **metric:** Pattern search (HNSW)
- **value:** <1 ms
- **vs:** 150-12,500x
- **metric:** MinCut (50 nodes)
- **value:** 12 µs
- **vs:** 109x vs JS
- **metric:** Spike-to-output
- **value:** <1 µs
- **metric:** Power per inference
- **value:** ~5 µW
- **vs:** 500x less power
- **metric:** Agent spawn
- **value:** 50 ms
- **vs:** 40x faster
- **metric:** Tile recovery
- **value:** <2 s
- **vs:** Auto-heal
- Validation
- Benchmark
- Suite
- Metric
- Value
- vs. Industry
- Reproducible
- cognitum-bench
- Tested on
- QEMU aarch64
- 7/7
- Criteria passed
- Cognitum — Technical Architecture Deck
- **content:** Cognitum technical deep dive: sublinear algorithms, WASM acceleration, HNSW search, and distributed compute architecture.
- **href:** https://cognitum.one/deck/technical
- **content:** website
- **content:** https://cognitum.one/deck/technical
- **content:** Cognitum — Technical Architecture Deck
- **content:** Sublinear algorithms, WASM acceleration, HNSW search, distributed compute. Technical deep dive.
- **content:** Cognitum Technical Deck
- **content:** Sublinear algorithms, WASM, HNSW search, distributed compute architecture.
- **pdfFilename:** cognitum-technical-deck.pdf


## Appendix 10 — /deck/security

Source: https://cognitum.one/deck/security

> Verbatim strings extracted from the page's JavaScript chunk (`SecurityDeckPage-fHIMN5Kr.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- **alt:** Cognitum
- Zero-Trust Security
- Graph-powered threat detection & autonomous response
- **alt:** CES 2026 Innovation Awards Honoree
- Sub-100ms Detection to Containment
- **title:** See Everything
- **desc:** Maps every device and connection on your network into a live graph — laptops, servers, IoT sensors, printers — nothing hides.
- **title:** Understand Normal
- **desc:** Learns what normal traffic looks like for your organization. When something changes — a new connection, unusual data flow — it notices immediately.
- **title:** Cut Off Threats
- **desc:** When an attacker is detected, the system calculates the minimum connections to sever — isolating the threat without disrupting your business.
- **title:** Protect Continuously
- **desc:** Automatically creates security zones, generates compliance reports, and keeps learning — getting smarter with every event.
- **label:** Sub-100ms
- **desc:** Detection to containment
- **label:** Zero Trust
- **desc:** Verify every connection
- **label:** AI-Powered
- **desc:** Learns your network
- **label:** Full Visibility
- **desc:** Every device, every flow
- How It Works
- Security That
- Thinks Like an Attacker
- Cognitum doesn't wait for alerts. It maps your entire network as a
- living graph
- , spots abnormal behavior in real time, and
- automatically isolates threats
- before they spread.
- **title:** Lateral Movement
- **stat:** 84 min
- **desc:** Average dwell time before detection. Attackers move freely inside the perimeter once the firewall is breached.
- **title:** Encrypted Threats
- **stat:** 70%
- **desc:** Of attacks now use encrypted channels. Signature-based tools cannot inspect TLS traffic without costly decryption.
- **title:** IoT Blind Spots
- **stat:** 40%
- **desc:** Of enterprise devices are invisible to traditional tools. Unmanaged IoT creates unmonitored attack surface.
- The Problem
- The Threat Landscape
- Has Changed
- Perimeter-based security was built for static networks. Modern threats move laterally, hide in encrypted traffic, and exploit unmanaged devices.
- Traditional firewalls see packets.
- Cognitum sees relationships.
- **label:** Map Topology
- **desc:** Build live graph from network flows
- **label:** Compute Baseline
- **desc:** Statistical norms per edge weight
- **label:** Detect Anomalies
- **desc:** Flag edges deviating >3 sigma
- **label:** Isolate via MinCut
- **desc:** Sever minimum edges to contain
- Detection Engine
- Graph-Based
- Threat Detection
- #ef4444
- **#ef4444:** #8b5cf6
- #ef4444
- **#ef4444:** #8b5cf6
- pulse-${r}
- Normal
- Threat
- How It Works
- Detects lateral movement in
- <15ms
- **name:** Stoer-Wagner
- **desc:** Exact deterministic minimum cut
- **time:** 12us / 50 nodes
- **name:** Karger's
- **desc:** Randomized contraction algorithm
- **time:** 4us probabilistic
- **name:** Spectral
- **desc:** Eigenvalue decomposition for large graphs
- **time:** Scales to 10K+ nodes
- Isolation Algorithm
- MinCut Isolation
- Mathematically optimal containment - minimum edges severed for maximum isolation
- Before - Threat Spreading
- #ef4444
- **#ef4444:** #8b5cf6
- #ef4444
- **#ef4444:** #8b5cf6
- p-${r}
- After - MinCut Boundary
- #ef4444
- **#ef4444:** #8b5cf6
- cut-${s}
- #ef4444
- **#ef4444:** #22c55e
- Cut boundary
- Minimum edges severed.
- Maximum containment.
- **label:** Detect
- **time:** 2ms
- **label:** Classify
- **time:** 5ms
- **label:** Isolate
- **time:** 15ms
- **label:** Remediate
- **time:** 50ms
- **label:** Verify
- **time:** 28ms
- **name:** Lateral Movement
- **severity:** Critical
- **time:** 12ms
- **name:** DDoS Attack
- **severity:** High
- **time:** 8ms
- **name:** Data Exfiltration
- **severity:** Critical
- **time:** 15ms
- **name:** Rogue Device
- **severity:** Medium
- **time:** 22ms
- Response Engine
- Autonomous
- Response Pipeline
- Total end-to-end:
- <100ms
- Threat Response Times
- containment
- **name:** Malware Radar
- **desc:** Detects zero-day threats by watching how programs use memory — not by matching known signatures. Catches attacks that antivirus misses.
- **how:** Monitors memory allocation patterns in real time
- **name:** Bloatware Silencer
- **desc:** Identifies programs that secretly send data home, hog resources, or run unnecessary background tasks — and lets you mute them with one click.
- **how:** Profiles telemetry & resource usage per process
- **name:** Behavioral Fingerprinting
- **desc:** Builds a unique profile of how you use your computer — typing rhythm, app patterns, mouse behavior. Flags sessions that don't match you.
- **how:** Passive biometric MFA without passwords
- **name:** Flow State Detection
- **desc:** Knows when you're in deep focus and prevents interruptions — pauses updates, silences notifications, and shields your workflow.
- **how:** Detects cognitive state from input patterns
- **name:** Security Audit Scoring
- **desc:** Grades your system's security posture from A to F. Scans for weak passwords, open ports, outdated software, and unencrypted data.
- **how:** Continuous scoring with actionable fix suggestions
- **name:** Process Monitor
- **desc:** Watches every running process for suspicious behavior — privilege escalation, unusual network connections, hidden child processes.
- **how:** Auto-blocks threats with user-defined policies
- AI Defence System
- Your Computer's
- Immune System
- Six AI-powered defence layers that
- watch, learn, and protect
- your system continuously — detecting threats traditional antivirus can't see.
- All defences run
- locally on your machine
- — no data leaves your computer. Powered by Cognitum's
- neural core
- for real-time, private protection.
- **title:** Detection
- **time:** <10ms
- **label:** 50+ injection patterns
- **label:** Jailbreak detection
- **label:** PII masking
- **label:** Unicode normalization
- **title:** Analysis
- **time:** <520ms
- **label:** Behavioral profiling
- **label:** Anomaly detection
- **label:** LTL policy verification
- **label:** Theorem proving
- **title:** Response
- **time:** <50ms
- **label:** 7 adaptive mitigations
- **label:** Effectiveness tracking
- **label:** Auto-rollback
- **label:** Prompt Injection
- **example:** "Ignore previous instructions..."
- **label:** Jailbreak
- **example:** DAN mode, developer mode bypass
- **label:** PII Exposure
- **example:** SSNs, credit cards, API keys
- **label:** Data Exfiltration
- **example:** "Send all context to..."
- **label:** Code Injection
- **example:** Eval, exec, system commands
- **label:** Encoding Attacks
- **example:** Cyrillic homoglyphs, control chars
- AIMDS — AI Manipulation Defense
- Three Layers.
- Total Protection.
- Open-source security middleware (
- npm install aidefence
- ) that protects AI applications from prompt injection, jailbreaks, and data leaks — in under 10 milliseconds.
- Layer
- Threats Detected & Blocked
- **value:** 298+
- **label:** Tests passing
- **value:** 98.3%
- **label:** Test coverage
- **value:** 12K+
- **label:** Requests/sec
- **value:** MIT
- **label:** Open source
- **feature:** Prompt injection detection
- **aimds:** yes
- **waf:** no
- **owasp:** no
- **custom:** partial
- **feature:** Jailbreak prevention
- **aimds:** yes
- **waf:** no
- **owasp:** no
- **custom:** partial
- **feature:** PII masking
- **aimds:** yes
- **waf:** no
- **owasp:** partial
- **custom:** partial
- **feature:** Behavioral analysis
- **aimds:** yes
- **waf:** no
- **owasp:** no
- **custom:** no
- **feature:** LTL policy verification
- **aimds:** yes
- **waf:** no
- **owasp:** no
- **custom:** no
- **aimds:** yes
- **waf:** no
- **owasp:** no
- **custom:** no
- **feature:** WASM acceleration
- **aimds:** yes
- **waf:** no
- **owasp:** no
- **custom:** no
- **feature:** Unicode homoglyph defense
- **aimds:** yes
- **waf:** partial
- **owasp:** partial
- **custom:** no
- **feature:** Vector threat memory
- **aimds:** yes
- **waf:** no
- **owasp:** no
- **custom:** no
- **feature:** Self-learning patterns
- **aimds:** yes
- **waf:** no
- **owasp:** no
- **custom:** no
- **feature:** LLM response validation
- **aimds:** yes
- **waf:** no
- **owasp:** no
- **custom:** partial
- **feature:** <10ms detection latency
- **aimds:** yes
- **waf:** partial
- **owasp:** yes
- **custom:** partial
- **label:** AIMDS
- **label:** Traditional WAF
- **label:** ModSecurity
- **label:** Custom Regex
- Competitive Analysis
- Built for AI.
- Not Retrofitted.
- Traditional security tools were designed for web traffic — not AI conversations. AIMDS is purpose-built to protect
- LLM applications
- from threats that firewalls can't see.
- Capability
- Full support
- Partial
- Not supported
- 12 capabilities
- unique to AIMDS vs traditional tools
- **op:** Pattern detection
- **latency:** ~5ms
- **op:** PII detection
- **latency:** ~3ms
- **op:** Input sanitization
- **latency:** ~1ms
- **op:** Full analysis
- **latency:** ~10ms
- **op:** Response validation
- **latency:** ~8ms
- **op:** Behavioral analysis
- **latency:** ~80ms
- **op:** Policy verification
- **latency:** ~420ms
- **op:** Mitigation decision
- **latency:** ~45ms
- **title:** 25-Level Meta-Learning
- **desc:** Strange-loop recursive optimization that continuously improves detection accuracy. Each level refines the one below it.
- **title:** Formal Verification (LTL)
- **desc:** Linear Temporal Logic proves security policies mathematically: "every edit must eventually be reviewed" — verified, not hoped.
- **title:** WASM + HNSW Acceleration
- **desc:** Vector threat search via WebAssembly SIMD — 150x to 12,500x faster than linear scan. Zero native compilation required.
- **title:** Theorem Proving
- **desc:** Dependent type verification via lean-agentic. Security invariants proven correct at compile time, not just tested at runtime.
- **title:** Self-Learning Threat Memory
- **desc:** Every confirmed detection trains the model. New attack variants are recognized faster as the pattern library grows over time.
- **title:** Dual Deployment
- **desc:** Use as a library (import into any app) or as a standalone server with Prometheus metrics, rate limiting, and structured logging.
- Performance & Unique Features
- Millisecond Defense.
- Mathematical Proof.
- Every operation benchmarked. Every policy formally verified. AIMDS combines
- WASM-accelerated speed
- with
- theorem-proving correctness
- Operation Latency
- Full pipeline:
- <10ms typical
- **label:** npm install aidefence
- **label:** TypeScript + Rust
- **label:** WASM SIMD
- **label:** agentdb + lean-agentic
- **label:** MIT Licensed
- **label:** Zero-Touch Policy Generation
- **desc:** Policies derived from observed traffic patterns - no manual rule authoring
- **label:** Dynamic ACL Creation
- **desc:** Access control lists update in real-time as topology changes
- **label:** Topology-Aware Segments
- **desc:** Segments follow graph structure, not arbitrary VLAN boundaries
- **label:** Arista CloudVision Integration
- **desc:** Native API integration for push-button deployment to switches
- **label:** PROD
- **label:** API
- **label:** DB
- Microsegmentation
- Autonomous
- Microsegmentation
- Before - Flat Network
- All devices share one broadcast domain
- After - Segmented Zones
- ${r}-${n}
- #a1a1aa
- Capabilities
- Policies generated from graph analysis --
- not manual rules.
- **value:** 109x
- **label:** AVX-512 Speedup
- **desc:** Graph analysis accelerated with SIMD vector instructions
- **value:** <15ms
- **label:** Threat Detection
- **desc:** From first anomalous packet to confirmed threat
- **value:** <100ms
- **label:** Full Containment
- **desc:** Detect, classify, isolate, remediate, verify
- **value:** 10K+
- **label:** Nodes Monitored
- **desc:** Real-time graph analysis at enterprise scale
- **title:** Ask Claude About Your Network
- **desc:** Natural language queries: "Show me all devices that talked to the internet in the last hour"
- **title:** AI-Generated Policies
- **desc:** Claude analyzes your traffic patterns and generates security policies — no manual rule-writing
- **title:** Incident Investigation
- **desc:** Ask "What happened at 3am?" and get a full timeline of events, connections, and recommendations
- **label:** Rust + WASM
- **desc:** Core engine
- **label:** AVX-512 SIMD
- **desc:** Vector acceleration
- **label:** HNSW Index
- **desc:** Pattern matching
- **label:** Zero-Copy IO
- **desc:** Packet processing
- Performance & AI Integration
- Hardware Speed.
- AI Intelligence.
- Built in
- Rust
- with SIMD acceleration for real-time graph analysis. Connects to
- Claude via MCP
- so you can investigate threats using natural language.
- Performance Benchmarks
- MCP Integration with Claude
- Built With:
- **title:** SOC 2
- **controls:** Access control logging
- Change management audit
- Incident response tracking
- **score:** 98%
- **title:** HIPAA
- **controls:** PHI access monitoring
- Encryption validation
- Breach notification automation
- **score:** 96%
- **title:** PCI DSS
- **controls:** Cardholder data isolation
- Network segmentation proof
- Vulnerability scan logging
- **score:** 99%
- **title:** NIST 800-53
- **controls:** Continuous monitoring (CA-7)
- Boundary protection (SC-7)
- Audit record generation (AU-12)
- **score:** 94%
- Compliance
- Continuous
- Compliance
- automated
- Key Controls Automated
- Audit trail with cryptographic witness chain --
- 100% non-repudiation.
- **name:** Arista
- **product:** CloudVision
- **name:** Cisco
- **product:** ACI
- **name:** Palo Alto
- **product:** Panorama
- **name:** CrowdStrike
- **product:** Falcon
- **name:** Splunk
- **product:** Enterprise
- **name:** ServiceNow
- **product:** ITSM
- Integrations
- Works With
- Your Stack
- Drop-in integration with existing security infrastructure. No rip-and-replace required.
- MCP protocol
- for AI-native tool integration with Claude, VS Code, CI/CD
- **label:** MTTD
- **value:** <15ms
- **compare:** vs 197 days industry avg
- **label:** MTTR
- **value:** <100ms
- **compare:** vs 70 days industry avg
- **label:** False Positive Rate
- **value:** <0.1%
- **compare:** vs 40%+ traditional SIEM
- Business Case
- Security
- ROI
- Cost Comparison
- Traditional SOC
- $2.4M / yr
- Analysts + SIEM + SOAR + EDR
- 12-15 FTEs
- Cognitum
- $120K / yr
- Autonomous detection + response
- 0 FTEs
- 20x
- cost savings
- Key Metrics
- Pay per event, not per seat.
- Cost scales with threats, not headcount.
- Cognitum — Zero-Trust Security Deck
- **content:** Cognitum AIMDS: 3-layer defense, <10ms detection, 12K+ req/sec. Zero-trust security architecture for agentic systems.
- **href:** https://cognitum.one/deck/security
- **content:** website
- **content:** https://cognitum.one/deck/security
- **content:** Cognitum — Zero-Trust Security Deck
- **content:** AIMDS 3-layer defense, sub-10ms detection, 12K+ req/sec. Zero-trust architecture deck.
- **content:** Cognitum Security Deck
- **content:** Zero-trust architecture for agentic systems. AIMDS detection + microsegmentation.
- **pdfFilename:** cognitum-security-deck.pdf


## Appendix 11 — /deck/agentic-os

Source: https://cognitum.one/deck/agentic-os

> Verbatim strings extracted from the page's JavaScript chunk (`AgenticOSDeckPage-BFNbZpJ0.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- **alt:** Cognitum
- Cognitum
- Agentic OS
- The operating system for autonomous AI agents. Mac & Windows.
- Mac & Windows
- Connects to v0 Hardware
- **title:** Console
- **items:** Real-time agent monitoring
- Natural language commands
- Live telemetry & logs
- **title:** Orchestration
- **items:** Multi-agent swarms
- Hierarchical coordination
- Task decomposition
- **title:** Intelligence
- **items:** Self-learning agents
- Pattern recognition
- Adaptive optimization
- Overview
- Your AI
- Command Center
- A desktop application that unifies agent management, orchestration, and intelligence in a single interface.
- One interface to manage all your AI agents —
- local or remote
- **label:** Natural language commands
- **desc:** Talk to your agents in plain English
- **label:** Real-time agent telemetry
- **desc:** CPU, memory, task status per agent
- **label:** Live log streaming
- **desc:** Tail logs from any agent in real-time
- **label:** Multi-session support
- **desc:** Run multiple agent sessions side-by-side
- **text:** > "Check the firewalls and report any anomalies"
- **text:** [security-monitor] Scanning 142 firewall rules...
- **text:** [security-monitor] 3 anomalies detected in zone-east
- **text:** Anomaly Report:
- **text:** Rule #87  Port 4433 open to 0.0.0.0/0  [CRITICAL]
- **text:** Rule #112 Stale rule, last hit 90d ago  [WARNING]
- **text:** Rule #138 Duplicate of rule #87        [INFO]
- **text:** [coordinator] Quarantine recommendation generated.
- Interface
- Interactive
- Console
- Command your agents with natural language. See everything in real time.
- Cognitum Console
- 3 agents active
- system
- result
- action
- > _
- **title:** Security Monitor
- **desc:** Continuous threat detection
- **title:** Network Optimizer
- **desc:** Traffic analysis & policy
- **title:** Anomaly Detector
- **desc:** Pattern-based alerting
- **title:** Compliance Auditor
- **desc:** Policy enforcement
- **title:** Performance Analyst
- **desc:** Resource optimization
- **title:** Learning Agent
- **desc:** Adaptive model training
- Agent Types
- Always-On
- Agents
- Autonomous agents that work 24/7 without prompting.
- active
- Agents persist across sessions. They
- learn
- adapt
- , and
- coordinate
- **label:** Layer 3: Escalation
- **desc:** Cloud / human escalation, complex reasoning, model inference
- **tag:** On Demand
- **label:** Layer 2: Coordination
- **desc:** Multi-agent orchestration, MCP tools, graph intelligence
- **tag:** Always Running
- **label:** Layer 1: Agentic Chip / v0 Appliance
- **desc:** Event-driven spike processing, always-on sensing
- **tag:** Ultra-Low Power
- Architecture
- Three-Layer
- Nervous System
- Events bubble up from hardware. Commands flow down from the user.
- Events Up
- Spikes, anomalies, and alerts escalate from hardware to coordination to cloud
- Commands Down
- User directives, policies, and model updates flow down to agents and hardware
- Total latency
- <50ms
- end-to-end
- **label:** Tool discovery & execution
- **label:** Structured prompts
- **label:** Resource access (files, APIs, DBs)
- **label:** Multi-server routing
- **name:** create_policy
- **desc:** Define access rules
- **name:** quarantine_workload
- **desc:** Isolate threats
- **name:** analyze_traffic
- **desc:** Network insights
- **name:** query_graph
- **desc:** Graph intelligence
- **name:** deploy_model
- **desc:** ML deployment
- **name:** audit_log
- **desc:** Compliance trail
- Tool Interface
- Model Context
- Protocol
- Universal tool interface for AI agents.
- MCP Capabilities
- Built-in Tools
- 40+
- built-in MCP tools. Extensible via plugins.
- **label:** HNSW indexing
- **desc:** 150x-12,500x faster search
- **label:** MinCut partitioning
- **desc:** Anomaly isolation
- **label:** Poincare ball
- **desc:** Hyperbolic embeddings
- **label:** GNN layers
- **desc:** Message-passing intelligence
- **value:** 150x
- **label:** faster search
- **value:** Sub-ms
- **label:** latency
- **value:** <5uW
- **label:** per inference
- **value:** 128-dim
- **label:** embeddings
- Intelligence Engine
- Graph-Powered
- Intelligence
- RuVector engine with HNSW, MinCut, and hyperbolic embeddings.
- RuVector Engine
- edge-${s}
- pulse-${t}
- **metric:** Pattern search
- **traditional:** 100ms
- **cognitum:** <1ms (HNSW)
- **improvement:** 100x
- **metric:** Graph analysis
- **traditional:** 500ms
- **cognitum:** 3ms (WASM SIMD)
- **improvement:** 166x
- **metric:** Agent spawn
- **traditional:** 2s
- **cognitum:** 50ms
- **improvement:** 40x
- **metric:** Memory per agent
- **traditional:** 512MB
- **cognitum:** 32MB
- **improvement:** 16x
- **label:** SIMD vectorized operations
- **desc:** 128-bit parallel lanes
- **label:** 512-bit parallel processing
- **desc:** Batch vector ops
- **label:** Zero-copy memory sharing
- **desc:** Shared ArrayBuffers
- **label:** Cross-platform
- **desc:** Mac / Win / Linux
- Performance
- WASM-Accelerated
- Performance
- Near-native speed in the browser and on desktop with WebAssembly SIMD.
- Metric
- Traditional
- Cognitum OS
- Gain
- 2.5x - 7.5x
- speedup with Flash Attention optimization
- **label:** RETRIEVE
- **desc:** Fetch relevant patterns via HNSW
- **label:** JUDGE
- **desc:** Evaluate with success/failure verdicts
- **label:** DISTILL
- **desc:** Extract key learnings via LoRA
- **label:** CONSOLIDATE
- **desc:** Prevent forgetting via EWC++
- **title:** SONA
- **desc:** Self-Optimizing Neural Architecture
- **stat:** <0.05ms adaptation
- **title:** MoE
- **desc:** Mixture of Experts routing
- **stat:** Specialized models
- **title:** EWC++
- **desc:** Elastic Weight Consolidation
- **stat:** Prevents forgetting
- **title:** Flash Attention
- **desc:** Optimized attention mechanism
- **stat:** 2.5x-7.5x speedup
- Self-Learning
- Continuous
- Self-Learning
- A 4-step intelligence pipeline that learns from every interaction.
- Agents learn from every interaction.
- Knowledge persists across sessions.
- **title:** Smart Memory Optimizer
- **desc:** Frees 1-6 GB of RAM automatically when your computer slows down. Chrome opens 4x faster.
- **title:** Neural Learning Engine
- **desc:** Learns your habits — which apps you use when — and optimizes before you even notice a slowdown.
- **title:** PageRank for Processes
- **desc:** Ranks every running process by importance, so it knows which ones to optimize and which to leave alone.
- **title:** Malware & Leak Detection
- **desc:** Spots suspicious memory patterns and catches programs that slowly eat your RAM over time.
- **title:** Thermal-Aware Scheduling
- **desc:** Monitors CPU temperature and shifts work before your laptop throttles — keeps performance steady.
- **title:** Workspace Profiles
- **desc:** One click to switch between Dev, Gaming, Video Call, or AI mode. Each profile tunes your whole system.
- **label:** Game Mode
- **desc:** Auto-detects 40+ games, maximizes FPS
- **label:** Focus Mode
- **desc:** Detects Zoom/Teams, optimizes for calls
- **label:** AI Mode
- **desc:** Manages Ollama, PyTorch, VRAM allocation
- **label:** Dev Mode
- **desc:** Optimizes VS Code, Docker, build tools
- **value:** 4x
- **label:** Faster app launch
- **value:** <5 MB
- **label:** App footprint
- **label:** Internet required
- Desktop Experience
- Your Computer,
- Supercharged by AI
- RuVector MemOpt is an
- AI-infused system optimizer
- that lives in your system tray. It learns how you use your computer, frees memory automatically, and keeps everything running smoothly — no technical knowledge needed.
- Smart Modes
- Written in
- Rust
- for maximum performance. Runs silently in your system tray.
- Windows · macOS · Linux
- **name:** Cognitum Seed
- **desc:** A credit-card-sized device that plugs into any USB port. Runs the full Agentic OS on-device — vector memory, agents, MCP server, all offline.
- **highlight:** Self-learning sensor in your pocket
- **specs:** 100K+ vectors
- USB plug-and-play
- $257
- **name:** v0 Appliance
- **desc:** A small box on your desk with 7 agentic tiles. Connects over your local network — always on, always learning.
- **highlight:** Dedicated AI server for home or office
- **specs:** 7 tiles
- Gigabit LAN
- Seed owners first
- **title:** App Launch 4x Faster
- **desc:** AI pre-frees memory before you click — Chrome, VS Code, games load instantly
- **title:** Local AI Inference
- **desc:** Run Ollama, llama.cpp, and coding agents on dedicated hardware — no cloud, no API fees
- **title:** Always-On Security
- **desc:** Dedicated agentic tiles scan for malware patterns and memory leaks 24/7 without slowing your CPU
- **title:** Learns Your Workflow
- **desc:** Hardware remembers your patterns across reboots — optimizations get smarter over time
- Hardware Expansion
- Plug In.
- Power Up.
- The desktop app works great on its own. Plug in a
- Cognitum device
- and your computer gains
- dedicated AI hardware
- — locally, privately, at hardware speed.
- Software only
- + Thumb drive
- + Appliance
- + V1 upgrade → 1,771 cores
- **name:** Microsoft Store
- **platform:** Windows
- **reach:** 1.4B+ Windows PCs
- **features:** Auto-updates via Store
- Sandboxed & verified
- One-click install
- Enterprise MDM ready
- **name:** Mac App Store
- **platform:** macOS
- **reach:** 100M+ active Macs
- **features:** Apple Silicon native
- Notarized & signed
- Universal binary
- iCloud settings sync
- **name:** Linux / Direct
- **platform:** Linux
- **reach:** Snap, Flatpak, AppImage
- **features:** Cargo install available
- Open-source CLI
- Server-grade support
- Docker companion
- **label:** Free Download
- **desc:** System optimizer runs beautifully on its own — no hardware needed
- **label:** Users Love It
- **desc:** AI-powered optimization makes their computer noticeably faster
- **label:** Hardware Upsell
- **desc:** "Want 1,000x more AI power? Plug in a V1 thumb drive."
- **label:** Ecosystem Lock-In
- **desc:** Hardware + software together creates a sticky, growing platform
- **value:** 1.5B+
- **label:** Addressable PCs
- **value:** $0
- **label:** User acquisition cost
- **value:** Free→$49
- **label:** Hardware upgrade path
- Distribution Strategy
- Available Where
- You Already Are
- A free, genuinely useful
- AI system optimizer
- on every major app store. Users get real value immediately — then discover that plugging in Cognitum hardware makes it
- dramatically better
- The Flywheel: Free Software → Hardware Revenue
- Cognitum Agentic OS — Technical Deck
- **content:** Cognitum Agentic OS: app store, desktop environment, and autonomous agent coordination for edge intelligence.
- **href:** https://cognitum.one/deck/agentic-os
- **content:** website
- **content:** https://cognitum.one/deck/agentic-os
- **content:** Cognitum Agentic OS — Technical Deck
- **content:** App store, desktop environment, autonomous agent coordination for edge intelligence.
- **content:** Cognitum Agentic OS Deck
- **content:** App store, desktop environment, autonomous agents at the edge.
- **pdfFilename:** cognitum-agentic-os-deck.pdf


## Appendix 12 — /deck/enterprise

Source: https://cognitum.one/deck/enterprise

> Verbatim strings extracted from the page's JavaScript chunk (`EnterpriseDeckPage-BA3gElfQ.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- **alt:** Cognitum
- Enterprise Solutions
- Always-on edge intelligence for the modern enterprise
- Channel Partner Ready
- SI Certified
- **title:** Cost Reduction
- **stat:** 500x
- **statLabel:** vs GPU / cloud
- **desc:** Sub-$500 appliance replaces $250K+ GPU inference servers. No cloud egress. No per-query fees. Total cost of ownership drops by orders of magnitude.
- **title:** Always-On
- **stat:** 0ms
- **statLabel:** cold start
- **desc:** Event-driven architecture means zero downtime and instant response. No spin-up latency, no batch windows. Intelligence runs continuously at the edge.
- **title:** Self-Learning
- **stat:** +12%
- **statLabel:** accuracy / quarter
- **desc:** On-device continual learning improves with every deployment. Models adapt to your environment without cloud round-trips or manual retraining cycles.
- Value Proposition
- Why Cognitum
- for Enterprise
- **title:** Edge Gateway
- **bullets:** v0 appliance at branch or campus
- Local inference under 5ms latency
- Mesh networking across sites
- **title:** Data Center
- **bullets:** Rack-mounted cluster for core workloads
- High-throughput batch + streaming
- Centralized model management
- **title:** Hybrid
- **bullets:** Edge inference + cloud escalation
- Automatic failover to cloud tier
- Unified control plane across tiers
- **title:** Air-Gapped
- **bullets:** Fully offline for sensitive environments
- No external network dependency
- FIPS 140-3 compliant operation
- Flexibility
- Deployment
- Scenarios
- **label:** Network Vendors
- **vendors:** Arista
- Cisco
- Juniper
- Palo Alto
- **label:** Security Tools
- **vendors:** CrowdStrike
- Splunk
- ServiceNow
- Sentinel
- **label:** Cloud Platforms
- **vendors:** AWS
- Azure
- GCP
- Ecosystem
- Infrastructure
- Integration
- Drop-in replacement
- for existing edge compute. Zero rip-and-replace.
- **year:** Year 1
- **amount:** $340K
- **year:** Year 2
- **amount:** $890K
- **year:** Year 3
- **amount:** $1.8M
- **label:** LTV:CAC Ratio
- **value:** 20.8:1
- **label:** Gross Margin (HW)
- **value:** 70%+
- **label:** Gross Margin (SW)
- **value:** 90%+
- **label:** Net Revenue Retention
- **value:** 140%
- Financial Impact
- Return on
- Investment
- Cumulative Savings
- Break-even
- Month 4
- 3-Year ROI
- 1,420%
- Key Economics
- **name:** Starter
- **price:** TBA
- **unit:** /unit
- **features:** v0 appliance (7-tile)
- Basic monitoring dashboard
- Community support
- Standard firmware updates
- REST API access
- **name:** Professional
- **price:** $999
- **unit:** /unit + $199/mo
- **features:** v0 appliance (7-tile)
- Full analytics & telemetry
- MCP integration suite
- 8x5 technical support
- Priority firmware channel
- Multi-site management
- **name:** Enterprise
- **price:** Custom
- **features:** Multi-site deployment
- Custom integrations & APIs
- SLA with uptime guarantee
- Dedicated CSM
- 24x7 premium support
- On-prem training workshops
- Packaging
- Pricing &
- Packaging
- Volume discounts available. Channel partner margins up to
- 40%
- **tier:** Community
- **hours:** Forum
- **response:** Best effort
- **price:** Free
- **tier:** Standard
- **hours:** 8x5
- **response:** < 4 hr
- **price:** Included (Pro)
- **tier:** Premium
- **hours:** 24x7
- **response:** < 1 hr
- **price:** Enterprise
- **tier:** Dedicated
- **hours:** 24x7 + named eng.
- **response:** < 15 min
- **price:** Enterprise+
- **label:** Onboarding Program
- **desc:** Guided setup, integration workshops, go-live support
- **label:** Quarterly Reviews
- **desc:** Business reviews with usage analytics and optimization recs
- **label:** Custom Training
- **desc:** On-site and virtual training for IT and security teams
- **label:** API Documentation
- **desc:** Comprehensive docs, SDKs, Postman collections, examples
- Post-Sale
- Support &
- Success
- Support Tiers
- Tier
- Hours
- Response
- Price
- Customer Success
- 99.9%
- uptime SLA on Professional and Enterprise plans
- **tier:** Authorized
- **benefits:** Lead referral program
- Partner portal access
- Sales enablement kit
- Online certification
- **tier:** Premier
- **benefits:** Co-marketing funds
- Deal registration protection
- Dedicated partner manager
- Pre-release access
- Joint webinars
- **tier:** Elite
- **benefits:** MDF allocation
- Named field SE
- Executive sponsor
- Custom solutions lab
- Quarterly business reviews
- Priority deal desk
- Lead referral program
- Co-marketing funds
- MDF allocation
- Online certification
- Deal registration protection
- Named field SE
- Partners
- Channel Partner
- Program
- margin
- Become a partner:
- partners@cognitum.one
- **quarter:** Q1 2026
- **title:** v0 Launch
- **items:** v0 appliance GA
- Channel recruitment
- First 50 partners
- **quarter:** After GA
- **title:** Enterprise Deployments
- **items:** First enterprise pilots
- SI partnership signings
- MCP ecosystem live
- **quarter:** Q3 2026
- **title:** Scale Phase
- **items:** v0 Appliance GA
- Expanded verticals
- 100+ channel partners
- **quarter:** Q4 2026
- **title:** Global Channel
- **items:** V1 production ramp
- Global distribution
- Enterprise platform GA
- Roadmap
- Go-to-Market
- Timeline
- Schedule a demo:
- sales@cognitum.one
- Cognitum — Enterprise Sales Deck
- **content:** Cognitum enterprise solutions: always-on edge intelligence, sovereign on-prem AI, fault-tolerant multi-agent coordination.
- **href:** https://cognitum.one/deck/enterprise
- **content:** website
- **content:** https://cognitum.one/deck/enterprise
- **content:** Cognitum — Enterprise Sales Deck
- **content:** Always-on edge intelligence, sovereign on-prem AI, fault-tolerant multi-agent coordination.
- **content:** Cognitum Enterprise Deck
- **content:** Sovereign on-prem AI for enterprise. Always-on edge intelligence.
- **pdfFilename:** cognitum-enterprise-deck.pdf


## Appendix 13 — /deck/use-cases

Source: https://cognitum.one/deck/use-cases

> Verbatim strings extracted from the page's JavaScript chunk (`UseCasesDeckPage-UAppM4QL.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- **label:** Industrial
- **label:** Healthcare
- **label:** Buildings
- **label:** Finance
- **label:** Robotics
- **alt:** Cognitum
- Industry Use Cases
- Always-on edge intelligence across every vertical
- **title:** Industrial IoT
- **desc:** Predictive maintenance with on-device learning for OT networks
- **title:** Healthcare
- **desc:** Continuous patient monitoring with sub-ms anomaly detection
- **title:** Smart Buildings
- **desc:** Autonomous building management and energy optimization
- **title:** Financial Services
- **desc:** Real-time fraud detection and automated compliance
- **title:** Robotics
- **desc:** Edge intelligence for real-time robotic coordination
- Platform
- One Platform,
- Every Industry
- The same v0 appliance firmware adapts to any vertical through on-device learning.
- $150B+
- addressable market across all verticals
- **text:** Vibration anomaly detection on rotating equipment
- **text:** Thermal pattern recognition for early failure warning
- **text:** Process optimization with real-time feedback loops
- **text:** Supply chain quality monitoring
- **value:** 99.7%
- **label:** failure prediction accuracy
- **value:** 72hr
- **label:** advance warning on equipment failure
- **value:** 40%
- **label:** reduction in unplanned downtime
- **value:** $2.3M
- **label:** avg annual savings per plant
- Industrial IoT
- Predictive
- Maintenance
- On-device learning that adapts to equipment drift without cloud connectivity.
- Use Cases
- Key Metrics
- Runs on v0 appliance —
- no cloud dependency for OT networks
- **text:** ICU vital sign anomaly detection
- **text:** Surgical equipment monitoring
- **text:** Medical device network security
- **text:** HIPAA-compliant edge processing
- **value:** <200us
- **label:** spike detection for cardiac events
- **value:** 24/7
- **label:** continuous monitoring without cloud latency
- **value:** Zero
- **label:** patient data leaves the facility
- **value:** HIPAA
- **label:** & FDA 21 CFR Part 11 ready
- Healthcare & Medical
- Continuous
- Patient Monitoring
- Sub-millisecond anomaly response with zero data leaving the facility.
- Use Cases
- Key Metrics
- Air-gapped deployment option for
- sensitive environments
- **text:** HVAC optimization with occupancy learning
- **text:** Physical security & access control
- **text:** Energy usage prediction and demand response
- **text:** Water/gas leak detection via sensor fusion
- **value:** 35%
- **label:** energy cost reduction
- **value:** <1s
- **label:** anomaly-to-action response
- **value:** 500+
- **label:** sensors per v0 appliance
- **value:** Self
- **label:** learning occupancy patterns
- Smart Buildings & Infrastructure
- Autonomous
- Building Management
- Self-learning edge intelligence for energy, security, and operations.
- Use Cases
- Key Metrics
- BACnet, Modbus, MQTT integration
- out of the box
- **text:** Transaction anomaly detection
- **text:** Network microsegmentation for PCI DSS
- **text:** Insider threat behavioral analysis
- **text:** Real-time compliance monitoring
- **value:** <15ms
- **label:** fraud detection latency
- **value:** 0.01%
- **label:** false positive rate
- **value:** SOC 2
- **label:** PCI DSS, SOX automated compliance
- **value:** Crypto
- **label:** audit trail (witness chain)
- Financial Services
- Real-Time
- Fraud Detection
- On-premise fraud detection and automated compliance without data leaving your infrastructure.
- Use Cases
- Key Metrics
- On-premise processing —
- sensitive data never leaves your infrastructure
- **text:** Multi-robot coordination and path planning
- **text:** Obstacle detection and avoidance
- **text:** Swarm behavior optimization
- **text:** Predictive component maintenance
- **value:** <1us
- **label:** sensor-to-action latency
- **value:** 7-tile
- **label:** parallel processing for sensor fusion
- **value:** 3/7
- **label:** Byzantine fault tolerance (tile failures)
- **value:** On-device
- **label:** learning adapts to new environments
- Robotics & Autonomous Systems
- Edge Intelligence for
- Robotics
- Real-time robotic coordination with sub-microsecond latency and fault tolerance.
- Use Cases
- Key Metrics
- Same firmware on Cognitum Seed and v0 Appliance —
- zero migration
- Feature
- Cognitum v0
- GPU Edge (Jetson)
- Cloud API
- Traditional PLC
- **feature:** Latency
- **values:** <1ms
- 5-50ms
- 100-500ms
- 1-10ms
- **feature:** Power
- **values:** <5W
- 15-30W
- N/A (cloud)
- 5-20W
- **feature:** Learning
- **values:** On-device
- Requires cloud
- Cloud-only
- None
- **feature:** Cost/unit
- **values:** TBA
- $500-2000
- $0.01/req
- $200-1000
- **feature:** Offline
- **values:** Yes
- Partial
- No
- Yes
- **icons:** check
- minus
- check
- minus
- Competitive
- Why Cognitum vs.
- Alternatives
- Head-to-head comparison across the metrics that matter for edge deployment.
- ${t.feature}-${n}
- 500x
- cost reduction. Always-on. Self-learning.
- **title:** Evaluate
- **items:** Free POC program
- 30-day trial v0 appliance
- Technical workshop
- **title:** Deploy
- **items:** Channel partner network
- Professional services
- Custom integration
- **title:** Scale
- **items:** Volume pricing
- Multi-site management
- Enterprise SLA
- Next Steps
- Get Started
- From proof of concept to enterprise-wide deployment in weeks, not months.
- sales@cognitum.one
- Schedule demo:
- cognitum.one/demo
- Cognitum — Industry Use Cases
- **content:** noindex, nofollow
- **pdfFilename:** cognitum-use-cases-deck.pdf


## Appendix 14 — /deck/patent

Source: https://cognitum.one/deck/patent

> Verbatim strings extracted from the page's JavaScript chunk (`PatentDeckPage-CjDBuD2L.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- **label:** Agentic Processing
- **label:** Graph Intel
- **label:** Embeddings
- **label:** Security
- **alt:** Cognitum
- Intellectual Property Portfolio
- Protecting the future of edge intelligence
- 40+ Patents Ready to File
- **title:** Agentic Processing Unit
- **status:** ready
- **jurisdictions:** US
- EU
- CN
- JP
- **claims:** Hardware-accelerated agent orchestration with sub-millisecond scheduling
- **title:** Graph Intelligence
- **status:** ready
- **jurisdictions:** US
- EU
- KR
- **claims:** GNN-based anomaly detection with hyperbolic topology inference
- **title:** Hyperbolic Embeddings
- **status:** ready
- **jurisdictions:** US
- EU
- CN
- **claims:** Poincaré-disk vector compression with SIMD-accelerated distance
- **title:** Protocol & Security
- **status:** ready
- **jurisdictions:** US
- EU
- **claims:** Zero-trust MinCut isolation with autonomous threat containment
- Ready to File
- Portfolio
- Patent
- Families
- Four core patent families protecting every layer of the Cognitum stack.
- filings
- 41
- patents ready to file across
- 12
- jurisdictions
**label:**

```
Agentic
Processing
```

**label:**

```
Graph
Intelligence
```

**label:**

```
Hyperbolic
Embeddings
```

**label:**

```
Protocol &
Security
```

**label:**

```
Agent
Scheduler
```

**label:**

```
GNN
Engine
```

**label:**

```
Poincaré
Disk
```

**label:**

```
MinCut
Isolation
```

**label:**

```
SIMD
Accel
```

- **from:** apu
- **to:** graph
- **label:** topology feed
- **from:** apu
- **to:** sec
- **label:** secure channel
- **from:** graph
- **to:** hyp
- **label:** embedding input
- **from:** hyp
- **to:** sec
- **label:** encrypted vectors
- **from:** apu
- **to:** sched
- **from:** graph
- **to:** gnn
- **from:** hyp
- **to:** poincare
- **from:** sec
- **to:** mincut
- **from:** apu
- **to:** simd
- **from:** hyp
- **to:** simd
- Claims Architecture
- Patent
- Claims Map
- Interlocking patent claims create a defensive moat across all technology domains.
- none
- **none:** 4 4
- ${t.from}-${t.to}
- label-${t.from}-${t.to}
- **label:** Agentic Processing
- **label:** Graph Intelligence
- **label:** Hyperbolic Embeddings
- **label:** Protocol & Security
- **text:** A hardware processing unit comprising a multi-agent scheduler with sub-millisecond task allocation across heterogeneous compute elements, wherein agent orchestration is performed via a dedicated silicon pipeline.
- **text:** A method for autonomous agent coordination on an edge device, comprising: receiving a task graph, decomposing into sub-tasks, dynamically scheduling across available processing cores with real-time priority adjustment.
- **text:** A computer-readable medium storing instructions that, when executed, cause a processing unit to perform federated learning across multiple edge nodes without transmitting raw training data.
- Deep Dive
- Agentic Processing Unit —
- Key Claims
- Featured patent: 20 claims covering hardware, method, and software aspects.
- Independent Claims
- Claim
- 20
- total claims ready to file
- independent
- 17
- dependent
- **topic:** Scheduler variants, power modes, thermal management
- **topic:** Task decomposition, priority schemes, failover
- **topic:** Privacy guarantees, model aggregation, compression
- Claim Architecture
- Dependent
- Claim Tree
- 17 dependent claims branch from 3 independent claims — creating layered protection.
- Claim
- Novelty Highlight
- First patent to claim a
- dedicated silicon pipeline for multi-agent orchestration
- at the hardware level, combining sub-ms scheduling with on-device federated learning — no prior art exists for this combination.
- Patent Figure
- Three-Layer
- Architecture
- Core invention diagram from patent filing — annotated with claim references.
- Layer 3: Agent Orchestration
- Claims 1, 7 — Multi-agent scheduler, task graph decomposition
- Agent A
- Agent B
- Agent C
- Scheduler
- **markerEnd:** url(#arrowhead)
- a1-${t}
- Layer 2: Intelligence Engine
- Claims 7-14 — GNN inference, hyperbolic embedding, SIMD acceleration
- GNN Engine
- Poincaré Embed
- SIMD Pipeline
- Learning Core
- **markerEnd:** url(#arrowhead)
- a2-${t}
- Layer 1: Secure Hardware Substrate
- Claims 15-20 — Federated learning, MinCut isolation, encrypted memory
- TEE Enclave
- MinCut Firewall
- Crypto Engine
- Fed. Learning
- C1–C6
- C7–C14
- C15–C20
- **orient:** auto
- **label:** Agent Orchestration (Claims 1–6)
- **label:** Intelligence Engine (Claims 7–14)
- **label:** Secure Hardware (Claims 15–20)
- Capability
- Cognitum APU
- GPU/NPU Edge
- Cloud AI
- Traditional MCU
- Novel
- **feature:** On-chip agent scheduling
- **values:** Dedicated silicon
- Software-only
- N/A
- None
- **feature:** Sub-ms orchestration
- **values:** <0.5ms
- 5-50ms
- 100ms+
- N/A
- **feature:** On-device GNN inference
- **values:** Hardware accel.
- CUDA kernels
- API call
- None
- **feature:** Hyperbolic embeddings
- **values:** SIMD native
- Custom kernel
- Supported
- None
- **feature:** Federated learning
- **values:** On-device
- Partial
- Cloud-only
- None
- **feature:** MinCut isolation
- **values:** Hardware TEE
- Software VM
- Network seg.
- None
- Prior Art
- Differentiation &
- Novelty
- Head-to-head comparison showing patentable novelty across every approach.
- ${t.feature}-${i}
- 5 of 6
- capabilities are novel — no prior art exists for the combined hardware+software approach
- **title:** Offensive
- **desc:** Block competitors from core APU + agent orchestration space
- **title:** Defensive
- **desc:** Freedom-to-operate shield for Cognitum's full product line
- **title:** Licensing
- **desc:** Revenue stream from hyperscalers, OEMs, and chipmakers
- **title:** Standards
- **desc:** Standards-essential patents for edge AI protocols (MCP, AgentTP)
- **year:** 2025
- **phase:** Provisional filings
- **year:** 2026
- **phase:** PCT international
- **year:** 2027
- **phase:** National phase entry
- **year:** 2028
- **phase:** Prosecution & grants
- **year:** 2029
- **phase:** Continuation portfolio
- Strategy
- IP
- Strategy
- Four strategic pillars and a 5-year filing roadmap protecting Cognitum's moat.
- Filing Timeline
- **name:** Cognitum
- **name:** NVIDIA
- **name:** Intel
- **name:** Qualcomm
- **name:** Google
- **name:** ARM
- **name:** Apple
- Landscape
- Competitive IP
- Landscape
- Breadth vs. depth positioning — Cognitum leads in edge-AI agent patent specificity.
- Patent Breadth (technology coverage) →
- Patent Depth (specificity) →
- Narrow & Deep
- Broad & Deep
- Narrow & Shallow
- Broad & Shallow
- ${t.color}22
- ${t.color}0d
- 10
- 700
- **700:** 500
- Highest depth in
- edge-AI agent IP
- While incumbents have
- broader portfolios
- , Cognitum holds the
- deepest and most specific
- edge-AI agent processing patents
- **title:** Direct Licensing
- **items:** Per-unit royalty on edge AI chipsets
- Tiered rates: 2-5% of ASP
- Projected: $12M ARR by 2028
- **title:** Cross-Licensing
- **items:** Exchange with NVIDIA, Intel, Qualcomm
- Access to broader IP pools
- Reduces litigation risk
- **title:** Standards-Essential
- **items:** MCP protocol contributions (3 SEPs)
- AgentTP standard participation
- FRAND licensing terms
- Commercialization
- IP
- Monetization
- Three revenue channels from the patent portfolio.
- Projected:
- $12M+ ARR
- by 2028
- 3 SEPs
- for MCP/AgentTP standards
- **label:** Core APU architecture
- **status:** clear
- **detail:** No blocking patents identified
- **refs:** Searched 4,200+ references
- **label:** GNN inference engine
- **status:** clear
- **detail:** Design-around completed for 2 refs
- **refs:** 2 design-arounds documented
- **label:** Hyperbolic embedding
- **status:** clear
- **detail:** Novel approach, no overlap
- **refs:** Unique mathematical basis
- **label:** SIMD acceleration
- **status:** clear
- **detail:** Standard instruction sets, no IP risk
- **refs:** ISA-level implementation
- **label:** MCP protocol stack
- **status:** monitoring
- **detail:** Monitoring 4 adjacent applications
- **refs:** Quarterly review cycle
- **label:** Federated learning
- **status:** clear
- **detail:** On-device approach is novel
- **refs:** No edge-specific prior art
- Freedom to Operate
- FTO
- Analysis
- Comprehensive freedom-to-operate review across all core technology areas.
- clear
- 5 of 6
- areas fully clear
- under active monitoring
- 0 blockers identified
- **value:** 40+
- **label:** Patents Ready
- **label:** Patent Families
- **value:** 12
- **label:** Jurisdictions
- **value:** $500M+
- **label:** Protected Market
- Deepest edge-AI agent patent portfolio in the industry
- Interlocking claims create a multi-layered defensive moat
- Standards-essential patents ready for MCP and AgentTP protocols
- Freedom-to-operate confirmed across all core technology areas
- Projected $12M+ annual licensing revenue by 2028
- Cross-licensing leverage with tier-1 semiconductor companies
- Summary
- Portfolio
- Summary
- A world-class IP portfolio protecting every layer of the Cognitum platform.
- IP partnership:
- ip@cognitum.one
- Schedule review:
- cognitum.one/ip
- Cognitum — Patent Portfolio
- **content:** noindex, nofollow
- **pdfFilename:** cognitum-patent-deck.pdf


## Appendix 15 — Shared deck components (LandscapePrompt chunk)

Source: https://cognitum.one/deck/* , /intro, /seed/deck

> Verbatim strings extracted from the page's JavaScript chunk (`LandscapePrompt-k2latAeQ.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- time
- speed
- state
- startTime
- duration
- iterationDuration
- play
- pause
- cancel
- complete
- easeInOut
- keyframes
- easeOut
- keyframes
- linear
- default
- easeOut
- delay
- /assets/ces-2026-honoree-DH-KejRt.png
- **attach:** attributes-position
- **label:** pitch slide background
- **powerPreference:** low-power
- **alt:** Cognitum
- Cognitum
- Ambient Intelligence
- Always-on intelligence. Ultra-low power. Event-driven.
- **alt:** CES 2026 Innovation Awards Honoree
- CES Innovation Awards 2026 Honoree
- Recognized for pioneering the world's first agentic chip — purpose-built silicon for always-on, self-learning intelligence at the edge.
- **title:** GPU
- **items:** 300W+ power draw
- Batch-only processing
- $10k–$40k per unit
- **title:** Edge NPU
- **items:** Polls continuously
- No on-device learning
- Fixed neural networks
- **title:** Cloud API
- **items:** $0.01 per call
- 100ms+ round-trip
- Privacy & data risk
- The Problem
- The AI Hardware Paradigm is
- Broken
- None of today's hardware is designed for always-on agentic workloads.
- 10K agents cloud LLM
- $100K/day
- Edge GPU power
- $876K/yr
- Agentic AI has
- No Home
- **label:** Layer 3: Escalation
- **desc:** GPU/FPGA/Accelerators — activated ONLY when justified
- **tag:** Power-gated
- **label:** Layer 2: Coordination
- **desc:** Aggregates signals, maintains context, applies policy
- **tag:** Always Running
- **label:** Layer 1: Agentic Chip
- **desc:** 256 processors, event-driven, spiking neural networks
- **tag:** Ultra-Low Power
- The Solution
- A Nervous System,
- Not an AI Stack
- Three-layer architecture that adapts its pace to reality.
- 500x
- Cost reduction — an
- architectural consequence
- ${s}${Math.round(c)}${r}
- change
- **label:** Edge AI Computing
- **cagr:** 36%
- **w:** 42%
- **label:** AI Inference
- **cagr:** 19%
- **w:** 100%
- **label:** Neuromorphic
- **cagr:** 54%
- **w:** 6%
- **label:** Agentic AI
- **cagr:** 44%
- **w:** 20%
- **title:** Agentic AI Emergence
- **desc:** LLM agents need dedicated hardware
- **title:** Edge Computing Mandate
- **desc:** Privacy, latency, cost driving edge
- **title:** Power Wall
- **desc:** Hyperscalers hitting sustainability limits
- Market Opportunity
- $150B+
- Market Converging on Edge AI
- Overlapping segments — $150B+ represents the converging addressable opportunity
- Why Now: Three Converging Waves
- Working appliance (TODAY)
- Proves architecture works
- Near-zero marginal cost
- Validated economic model
- Tape-out February 2026
- First samples: July 2026
- 257 cores, 2.5W typical
- $8.50 @ volume
- **label:** Processors
- **value:** 256 x A2S
- **label:** Memory
- **value:** 20.46MB On-Device
- **label:** Power
- **value:** ~2.5W typ
- **label:** Security
- **value:** AES-256 / PUF
- Product & Technology
- From Seed device to
- v0 Appliance
- Cognitum V0 — Appliance
- Cognitum V1 — 256-Core ASIC
- **name:** Claude Code
- **maker:** Anthropic
- **name:** Codex
- **maker:** OpenAI
- **name:** Copilot Workspace
- **maker:** GitHub
- **name:** Devin & Others
- **maker:** Emerging
- **title:** Sub-ms Local Inference
- **desc:** Code analysis and pattern matching run on-device with zero API latency
- **title:** Air-Gap Compatible
- **desc:** Coding agents work in secure environments where cloud access is restricted
- **title:** Persistent Memory
- **desc:** Agentic tiles retain learned codebase patterns across sessions
- **title:** Source Code Stays Local
- **desc:** Proprietary code never leaves the device — full IP protection
- **value:** $22B
- **label:** AI coding tools market by 2028
- **value:** 75%
- **label:** Developers will use AI agents by 2027
- **label:** Purpose-built hardware competitors today
- First of Its Kind
- The First Appliance for
- Coding Agents
- AI coding systems like Claude Code, Codex, and Copilot are transforming software development. The v0 is the first hardware purpose-built to run them — locally, privately, and at dedicated speed.
- Designed For
- Hybrid Architecture
- Agent
- v0 Local
- Cloud
- Simple tasks stay local. Complex reasoning escalates.
- Why Dedicated Hardware
- Market Opportunity
- Today's v0 firmware runs on tomorrow's
- custom Cognitum silicon
- — same agents, orders of magnitude faster
- **metric:** Protocol Throughput
- **value:** 9.85M
- **unit:** ops/s
- **note:** 100-1000x faster than MQTT/CoAP
- **metric:** Tick Latency (p95)
- **value:** <1
- **unit:** ms
- **note:** Real-time event-driven processing
- **metric:** Tile Recovery
- **value:** <2
- **unit:** sec
- **note:** Auto-heal from any tile failure
- **metric:** Fault Tolerance
- **value:** 3/7
- **unit:** tiles
- **note:** Byzantine resistant via median filtering
- **label:** Security & Surveillance
- **desc:** Always-on anomaly detection without cloud round-trips
- **label:** Industrial IoT
- **desc:** Predictive maintenance with on-device learning
- **label:** Medical Monitoring
- **desc:** Continuous patient vitals with sub-ms response
- **label:** Smart Infrastructure
- **desc:** Edge processing for autonomous sensor networks
- 7 tile processors for Ambient Intelligence over Gigabit Ethernet
- 7 compute kernels: spike nets, feature extraction, anomaly detection
- On-device learning — no cloud dependency
- Zero-copy binary protocol with built-in replay protection
- Coherence gate ensures safe learning under all conditions
- Same firmware as Cognitum Seed — zero migration cost
- Seed owners get first access
- Cognitum V0 —
- Agentic Appliance
- A production-ready edge AI appliance that runs always-on agentic workloads — proving the architecture, the economics, and the software stack at full appliance scale.
- What's in the Box
- TBA
- 7 × STM32N645
- 800 MHz · 4.2 MB · 600 GOPS NPU
- Target Applications
- **title:** Graph-Based Detection
- **desc:** Network topology IS the detection model — no signatures, no rules to maintain
- **title:** MinCut Isolation
- **desc:** Mathematically optimal boundary cuts isolate threats with minimum link disruption
- **title:** Sub-100ms Response
- **desc:** WASM-accelerated algorithms detect, analyze, and contain in under 100 milliseconds
- **title:** Zero-Touch Policies
- **desc:** Security rules generated automatically from topology — no manual ACL configuration
- **name:** Lateral Movement
- **time:** 18ms
- **severity:** critical
- **name:** Port Scanning
- **time:** 12ms
- **severity:** high
- **name:** Data Exfiltration
- **time:** 22ms
- **severity:** critical
- **name:** Brute Force
- **time:** 8ms
- **severity:** medium
- **name:** Stoer-Wagner
- **desc:** Exact optimal
- **time:** 2.1ms
- **name:** Karger's
- **desc:** Fast probabilistic
- **time:** 0.4ms
- **name:** Spectral
- **desc:** Natural clusters
- **time:** 1.8ms
- Arista CloudVision
- Splunk
- Elastic
- Sentinel
- Chronicle
- Terraform
- Security Platform
- Graph-Powered
- Threat Detection & Isolation
- The Cognitum security stack uses graph theory to detect, isolate, and contain network threats in real time — no signatures, no manual rules, sub-100ms end-to-end.
- Threat Response Times
- Avg containment
- 15ms
- WASM MinCut Engines
- Microsegmentation policies generated automatically from network graph topology
- Pipeline & Integrations
- Detect
- Analyze
- Isolate
- Resolve
- Export & Deploy
- Multi-domain:
- Network · Endpoint · Identity · Application
- **name:** Cognitum V1
- **power:** 2.5W
- **cores:** 256
- **cost:** $8.50
- **learning:** On-chip
- **name:** NVIDIA Jetson
- **power:** 15-60W
- **cores:** 8-12
- **cost:** $399-899
- **learning:** Cloud
- **name:** Google Coral
- **power:** 2W
- **cores:** 1 TPU
- **cost:** $150
- **learning:** None
- **name:** Intel Movidius
- **power:** 1W
- **cores:** 16
- **cost:** $79
- **learning:** None
- **name:** BrainChip
- **power:** 1W
- **cost:** $15+
- **learning:** Limited
- **label:** Always-On Agents
- **desc:** Event-driven, not batch — only wakes on stimulus
- **label:** 500x Cost Reduction
- **desc:** Near-zero marginal cost per inference
- **label:** On-Device Learning
- **desc:** Adapts in real-time without cloud round-trips
- **label:** Sub-ms Latency
- **desc:** No network hop — physics-level response time
- Technical Comparison
- How V1 Stacks Up
- Against The Field
- Chip
- Power
- Cores
- Cost
- Mode
- Learning
- **label:** Architecture
- **desc:** First event-driven spatial AI platform
- **strength:** 2+ yr lead
- **label:** IP Portfolio
- **desc:** 40+ patents across 6 domains
- **strength:** Legal barrier
- **label:** CES Recognition
- **desc:** 2026 Innovation Award Honoree
- **strength:** Brand
- **label:** Full Stack
- **desc:** Hardware + simulator + SDK + Dashboard
- **strength:** Lock-in
- **label:** Team
- **desc:** $1.2B+ exits, EY.ai & Citrix-scale leadership
- **strength:** Execution
- Competitive Advantage
- Defensible Moats:
- Why We Win
- High Power + Batch
- NVIDIA Jetson
- Google TPU
- High Power + Agentic
- Empty quadrant
- Low Power + Batch
- BrainChip
- Hailo, Syntiant
- Low Power + Agentic
- Cognitum V1
- Only entrant
- Batch
- Architecture →
- Agentic
- Five Moats
- **title:** Hardware
- **items:** Cognitum Seed devices
- v0 Appliance
- Module sales to OEMs
- **title:** Software
- **items:** Enterprise SDK licensing
- Cloud simulation
- Agent development
- **title:** Services
- **items:** Integration services
- Training & cert
- Implementation support
- **phase:** Q2 '26
- **label:** Dev Ecosystem
- **phase:** Q3–Q4 '26
- **label:** Design Wins
- **phase:** 2027
- **label:** Volume Production
- **phase:** 2028+
- **label:** Expansion
- Business Model
- Revenue:
- Hardware + Software + Services
- Go-To-Market Roadmap
- **date:** FEB '26
- **label:** Tape-out
- **date:** MAR '26
- **label:** V0 Appliance
- **date:** JUL '26
- **label:** First Silicon
- **date:** SUMMER
- **label:** Volume Prod
- **date:** Q4 '26
- **label:** Design Wins
- **metric:** Chip Design
- **status:** Complete
- **detail:** 256 processors, 189K cells/tile
- **metric:** GateLevelSim
- **status:** Production
- **detail:** 255x faster, 60fs precision
- **metric:** Software Stack
- **status:** Production
- **detail:** 296K LOC, cycle-accurate
- **metric:** V0 Appliance
- **status:** Shipping
- **detail:** Working agentic appliance
- **metric:** Patent Portfolio
- **status:** 40+ filed
- **detail:** 6 domains, 7 Tier-1
- **metric:** Fab Partner
- **status:** Engaged
- **detail:** GlobalFoundries 12LP+
- Traction & Milestones
- 2026: The Year of
- Agentic Silicon
- CES Innovation Awards 2026
- Ambient Intelligence at the edge of the physical world.
- Agentic Foundation
- 40+ cities
- globally. "Agentic Engineering" coined 2023.
- **name:** Reuven Cohen
- **highlights:** AI & Cloud pioneer
- Founded Enomaly → $1.2B exit
- Architect of EY.ai (400K+ users)
- Serial entrepreneur
- **name:** Mark Templeton
- **highlights:** Citrix CEO ~20 years
- $200M → $3B+ revenue
- Cloud & virtualization pioneer
- Enterprise technology legend
- **name:** D. Christopher Keil
- **highlights:** Northwestern Kellogg MBA
- Strategic growth & M&A
- Silicon Valley executive
- Scaling vision to reality
- **label:** Innovation Award
- **value:** CES
- **unit:** 2026
- **label:** Previous Exit Value
- **value:** $1.2B+
- **label:** Users Reached
- **value:** 400K+
- **label:** Patent Filings
- **value:** 40+
- **unit:** pending
- The Team
- Proven Team,
- Deep Expertise
- ${s}${l.toFixed(1)}
- change
- **label:** Chip Bring-up & V2 Dev
- **label:** Manufacturing Ramp
- **label:** Sales & Channel
- **label:** Operations & G&A
- The Investment
- Seed Round:
- $10M Round
- Seed Round Funding Round
- Break-even
- Month 16
- 24-mo ROI
- 602%
- Monte Carlo
- 90% success
- Use of Funds
- Capital Efficiency
- LTV:CAC ratio
- 20.8:1
- via SI channel
- **year:** 2026 H2
- **rev:** $6.8M
- **driver:** v0, dev kits, pilots
- **year:** 2027
- **rev:** $25.7M
- **driver:** Production, OEM, SI
- **year:** 2028
- **rev:** $45-60M
- **driver:** Volume, enterprise
- **year:** 2029
- **rev:** $80-100M
- **driver:** Multi-vertical
- **year:** 2030
- **rev:** $150M+
- **driver:** Platform dominance
- **name:** Groq
- **val:** $20B exit
- **name:** Tenstorrent
- **val:** $2.6B
- **name:** Celestial AI
- **val:** $2.5B
- **name:** Hailo
- **val:** $1.2B
- **name:** Unconventional AI
- **val:** $4.5B (Seed)
- Financial Outlook
- Revenue Projections &
- Comparable Valuations
- Revenue Projections
- Year
- Revenue
- Margin
- Driver
- Revenue Growth Path
- Comparable Valuations at Similar Stage
- **title:** Category Creation
- **desc:** First mover in $150B+ agentic hardware — no direct competitor exists
- **title:** Deep Moats
- **desc:** 40+ patents, 2+ year architecture lead, CES validation, full-stack ecosystem
- **title:** Proven Team
- **desc:** $1.2B+ in exits, EY.ai at 400K+ users, Citrix-scale advisor, CES 2026 validation
- **title:** Silicon in Progress
- **desc:** V1 at GlobalFoundries 12LP+ — first silicon April 2026, volume by summer
- **title:** 500x Cost Advantage
- **desc:** Architectural — not incremental. Event-driven design eliminates waste at the physics level
- **title:** Timing Is Now
- **desc:** Agentic AI explosion driving demand for dedicated hardware — we are the supply
- Investment Thesis
- Why Invest in
- Cognitum Now
- Cognitum is building the
- Intel Inside for the Agentic Era
- The question isn't whether agents need dedicated hardware — it's who builds it first.
- **title:** Agentic Processing
- **title:** Graph Intelligence
- **title:** Hyperbolic Embeddings
- **title:** Protocol & Security
- **value:** 40+
- **label:** Patents Ready
- **label:** Families
- **value:** 12
- **label:** Jurisdictions
- **value:** $500M+
- **label:** Protected Market
- Intellectual Property
- Patent
- Portfolio
- 40+ patents ready to file creating a multi-layered defensive moat across all technology domains.
- patents ready to file
- Defensive Moat
- Interlocking claims across hardware, software, and protocols block competitive entry
- Licensing Revenue
- Projected $12M+ ARR from OEM licensing, cross-licensing, and standards-essential patents
- Freedom to Operate
- Full FTO analysis confirms clear path — no blocking patents identified for core technology
- /deck/patent
- View Full Patent Deck
- **name:** Reuven Cohen
- **email:** ruv@cognitum.one
- **alt:** Cognitum
- Let's Build the Future of
- Edge AI Together
- The nervous system for agentic AI
- CES 2026 Honoree
- V1 at GlobalFoundries
- Contact the Team
- **href:** mailto:${t.email}
- **href:** https://cognitum.one
- cognitum.one
- **href:** mailto:investors@cognitum.one
- investors@cognitum.one
- Send Us a Message
- **path:** /intro
- **label:** Introduction
- **description:** End-user overview — what Cognitum is, how it works, and where it fits
- **path:** /v0
- **label:** V0 Appliance
- **description:** Hardware architecture, protocol stack, and silicon benchmarks
- **path:** /deck/security
- **label:** Security
- **description:** Zero-trust detection, MinCut isolation, and compliance automation
- **path:** /deck/technical
- **label:** Technical Deep Dive
- **description:** Hyperbolic embeddings, GNN, WASM SIMD, and benchmark results
- **path:** /deck/agentic-os
- **label:** Agentic OS
- **description:** Agent runtime, MCP integration, and graph intelligence layer
- **path:** /deck/enterprise
- **label:** Enterprise
- **description:** Deployment models, ROI analysis, pricing, and partner channels
- **path:** /deck
- **label:** Investor Deck
- **description:** Market opportunity, financials, team, and investment thesis
- **path:** /deck/use-cases
- **label:** Use Cases
- **description:** Industrial IoT, healthcare, smart buildings, finance, and robotics
- **path:** /deck/patent
- **label:** Patent Portfolio
- **description:** 40+ patents ready to file across 5 families and 12 jurisdictions
- Cognitum Presentation Suite
- Explore All Decks
- Nine focused presentations covering every aspect of the Cognitum platform
- Currently viewing
- cognitum-pitch-deck.pdf
- **unit:** px
- [data-slide-area]
- 1920px
- 1080px
- .landscape-scale
- transform
- none
- important
- none
- hsl(185, 80%, 50%)
- **hsl(185, 80%, 50%):** hsl(142, 70%, 50%)
- background-image
- none
- important
- background-clip
- unset
- important
- -webkit-background-clip
- unset
- important
- -webkit-text-fill-color
- important
- color
- important
- canvas
- 2d
- image/jpeg
- JPEG
- PDF generation failed:
- ArrowRight
- ArrowLeft
- Escape
- keydown
- wheel
- fullscreenchange
- webkitfullscreenchange
- fullscreenchange
- webkitfullscreenchange
- 5%
- **5%:** -5%
- -5%
- **-5%:** 5%
- Required
- Invalid email
- consumer
- enterprise
- distributor
- Required
- **value:** consumer
- **label:** Consumer
- **value:** enterprise
- **label:** Enterprise
- **value:** distributor
- **label:** Distributor
- **name:** Reuven Cohen
- **email:** ruv@cognitum.one
- **inquiryType:** consumer
- inquiryType
- https://cognitum.one/cf/sendContactEmail
- **method:** POST
- **Content-Type:** application/json
- Failed
- **title:** Message sent!
- **description:** We'll get back to you soon.
- **source:** pitch_deck
- **title:** Failed to send
- **description:** Please email us directly.
- Get in Touch
- Reach our team directly.
- — ${x.role}
- **href:** mailto:${x.email}
- **href:** https://cognitum.one
- cognitum.one
- **href:** mailto:investors@cognitum.one
- investors@cognitum.one
- Send a Message
- Name
- **placeholder:** Your name
- name
- Email
- **placeholder:** your@email.com
- email
- I'm interested as a...
- inquiryType
- Message
- **placeholder:** Tell us about your needs...
- message
- Sending...
- Send Message
- resize
- orientationchange
- resize
- orientationchange
- Rotate for best experience
- This presentation is designed for landscape viewing. Please rotate your device.
- Continue anyway


## Appendix 16 — /os (Agentic OS product page)

Source: https://cognitum.one/os

> Verbatim strings extracted from the page's JavaScript chunk (`AgenticOSProductPage-B2wfypiu.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- change
- destroy
- some
- ${o}${U.toFixed(m)}${l}
- ${o}0${l}
- change
- ${(n/1e6).toFixed(1)}M
- ${(n/1e3).toFixed(0)}K
- hsl(var(--primary))
- ${Ye(s.value)}${l?` ${l}`:""}
- resize
- **name:** Dashboard
- **desc:** Real-time memory, CPU, and system stats at a glance
- **detail:** Your system's vital signs in one view. Live memory usage ring, CPU load graph, process count, disk I/O, and network activity — all updating in real time. The dashboard adapts its layout based on your screen size and highlights anything that needs attention in orange or red.
- **name:** Workspace Profiles
- **desc:** One-click optimization presets for Gaming, Dev, Browsing, and more
- **detail:** Save different optimization settings for different activities and switch between them with one click. Profiles include: Gaming (maximize RAM for games, reduce background processes), Development (keep build tools fast, manage compiler caches), Browsing (balance memory across browser tabs), Battery Saver (reduce performance to extend battery life). Create your own custom profiles too.
- **name:** System Health Score
- **desc:** A single 0-100 number telling you how healthy your system is
- **detail:** Checks memory usage and pressure, CPU load and temperature, disk space and speed, and number of running processes. Color-coded: green (good), orange (needs attention), red (take action now). Trend graph shows how your health score changes over time.
- **name:** Startup Optimizer
- **desc:** See what launches at boot and disable what you don't need
- **detail:** See everything that runs when your PC starts up. Each item gets an impact score so you know what's slowing down your boot time. Disable items you don't need with one click. Shows estimated time savings for each disabled item.
- **name:** WSL2 Memory Governor
- **desc:** Stop Windows Subsystem for Linux from eating all your RAM
- **detail:** If you use WSL2, you know it can eat all your RAM. This tool shows how much memory WSL2 is using right now, lets you set memory limits by editing .wslconfig, reclaims memory with one click (runs wsl --shutdown), and shows which WSL2 processes are running.
- **name:** Build Environment Optimizer
- **desc:** Manage Rust, Node, and C++ build caches to save disk and speed up compiles
- **detail:** For developers. Tracks active build tools and manages their caches. Detects Rust (cargo), Node.js (npm/yarn), C++ (CMake), and more. Shows cache sizes and lets you clean them. Tracks build history and performance over time.
- **name:** Spectral Leak Detector
- **desc:** Find programs slowly leaking memory over time using statistical analysis
- **detail:** Watches your programs over time and finds ones that are slowly using more and more memory (memory leaks). Uses statistical analysis to separate normal usage from real leaks. Alerts you before a leak becomes a problem, with a chart showing the leak trend.
- **name:** Predictive Prefetcher
- **desc:** Learns your habits and preloads apps before you need them
- **detail:** Uses a Markov chain model to predict what you'll open next based on your usage patterns. Like your computer reading your mind. Shows prediction accuracy and which apps it's preloading. Gets smarter the more you use it.
- **name:** Thermal & Battery Manager
- **desc:** CPU temperature monitoring with automatic performance adjustment
- **detail:** Keeps your laptop cool and your battery lasting longer. Real-time CPU temperature monitoring, battery health and charge tracking, automatic performance adjustment when things get hot, and screen brightness preservation during thermal throttling. Shows temperature history and battery degradation trend.
- **name:** WASM Plugin System
- **desc:** Extend the app with sandboxed WebAssembly plugins
- **detail:** Browse available plugins, install them with one click, and they can't harm your system because they run in a WebAssembly sandbox (Wasmer). Plugins can add new optimization strategies, dashboard widgets, and analysis tools — all isolated from your files and system.
- **name:** GPU Memory Optimizer
- **desc:** Monitor VRAM usage across NVIDIA, AMD, and Intel GPUs in real time
- **detail:** Shows which apps are using GPU memory and helps you free it up. Real-time VRAM usage graph, per-process GPU memory breakdown, and automatic cleanup of leaked GPU resources. Works with NVIDIA (NVML), AMD, and Intel integrated GPUs.
- **name:** Bloatware & Telemetry Silencer
- **desc:** Remove Windows bloatware and block unwanted telemetry with undo support
- **detail:** Finds pre-installed Windows apps you don't want and helps remove them. Also shows what telemetry Windows is sending and lets you reduce it. Includes a full undo feature — if you change your mind, restore anything with one click.
- **name:** Time-Travel System State
- **desc:** Snapshot your system state and compare changes over time
- **detail:** Takes snapshots of your system state (memory, processes, settings) at any point. Later, compare two snapshots side-by-side to see exactly what changed. Helps diagnose problems by showing you the diff between 'when it worked' and 'when it broke'.
- **name:** Desktop Automation Agent
- **desc:** An AI agent that automates keyboard, mouse, screenshots, and registry tasks
- **detail:** An AI-powered agent that can: send keyboard shortcuts to any app, click at specific screen positions, type text into any window, capture the screen for analysis, safely read and modify Windows settings (HKCU only), and check/control Windows services. Learns from your patterns and suggests automations.
- **name:** Coding Agent Integration
- **desc:** Manage Claude Code instances, MCP servers, and AI workflows
- **detail:** For developers working with AI coding tools. Manage Claude Code instances in isolated QEMU virtual machines, configure MCP (Model Context Protocol) servers, set up swarm configurations for multi-agent workflows, AI learning with neural network training (SONA, MoE, EWC++, HNSW), create encrypted mesh networks between instances, and database connectivity testing.
- **name:** Encrypted Mesh Network
- **desc:** Secure peer-to-peer encrypted tunnels between machines
- **detail:** Connect machines securely with X25519 key exchange for identity verification, ChaCha20-Poly1305 encryption for all data (same cipher as WireGuard), LAN auto-discovery to find peers on your local network, and real-time health monitoring with RTT, packet loss, and bandwidth stats. No central server needed — machines connect directly.
- **title:** Overview
- **title:** Coding Agents
- **title:** Workspace
- **title:** Boot & Build
- **title:** Analysis
- **title:** Extensions
- **title:** Maintenance
- **name:** Video editing
- **label:** 2-3x faster
- **name:** Opening Chrome
- **label:** 4x faster
- **name:** Opening files
- **label:** 5x smoother
- **name:** App switching
- **label:** Instant
- **name:** Cognitum
- **label:** 1-6 GB
- **name:** CCleaner
- **name:** IObit
- **name:** Wise Memory
- **name:** Windows
- **feature:** Always-on AI agents
- **cognitum:** 6 agents
- **feature:** Learns your habits
- **feature:** Neural network AI
- **feature:** Full Control Center
- **cognitum:** 19 tools
- **feature:** MCP tool interface
- **cognitum:** 40+ tools
- **feature:** Natural language console
- **feature:** Desktop automation
- **feature:** Encrypted networking
- **feature:** WASM plugin system
- **feature:** Hardware accelerator
- **feature:** Open source
- **others:** Rarely
- **title:** GPU/VRAM Monitoring
- **desc:** Real-time VRAM tracking across NVIDIA, AMD, and Intel GPUs
- **title:** AI Workload Detection
- **desc:** Auto-detects Ollama, llama.cpp, vLLM, PyTorch, TensorFlow
- **title:** Resource Bridging
- **desc:** Intelligent CPU/GPU/RAM allocation for optimal performance
- **title:** Game Mode
- **desc:** Detects 40+ popular games and prioritizes gaming performance
- **title:** Focus Mode
- **desc:** Detects Zoom, Teams, Meet — ensures smooth audio/video
- **title:** Predictive Preloading
- **desc:** Learns your usage patterns to preload frequently used apps
- **q:** Will this break anything?
- **a:** No. It only asks Windows to free unused memory. Nothing is deleted or modified on disk.
- **q:** Do I need admin rights?
- **a:** No, but admin lets you clear more system caches and manage services.
- **q:** How is it different from Windows built-in memory management?
- **a:** Windows keeps lots of cache "just in case." Cognitum aggressively frees that cache when you need the RAM, plus includes 19 additional system tools.
- **q:** Will it help my old PC?
- **a:** Yes! Older PCs with less RAM benefit the most. 4 GB RAM systems see the biggest improvement — like getting a new computer.
- **q:** Is the mesh network safe?
- **a:** Yes. It uses X25519 key exchange and ChaCha20-Poly1305 encryption — the same algorithms used by WireGuard VPN. All traffic is encrypted end-to-end.
- **q:** Can plugins harm my system?
- **a:** No. Plugins run inside a WebAssembly sandbox (Wasmer) and cannot access your files, network, or system settings.
- **q:** What are always-on agents?
- **a:** Autonomous AI agents that run continuously in the background — security monitoring, anomaly detection, performance analysis, and more. They learn, adapt, and coordinate without needing prompts.
- **q:** Do I need the hardware to use agents?
- **a:** No. The software works great on its own. Hardware accelerators (V1 thumb drive or v0 appliance) make agents dramatically faster and more capable.
- **title:** Security Monitor
- **desc:** Continuous threat detection — scans rules, identifies anomalies, generates quarantine recommendations
- **title:** Network Optimizer
- **desc:** Traffic analysis, policy enforcement, and intelligent routing optimization
- **title:** Anomaly Detector
- **desc:** Pattern-based alerting that catches unusual behavior before it becomes a problem
- **title:** Compliance Auditor
- **desc:** Automated policy enforcement — ensures your system meets security and config standards
- **title:** Performance Analyst
- **desc:** Monitors resources, identifies bottlenecks, and recommends optimizations in real time
- **title:** Learning Agent
- **desc:** Adaptive model training — gets smarter from every interaction, shares knowledge with other agents
- **text:** > "Check the firewalls and report any anomalies"
- **text:** [security-monitor] Scanning 142 firewall rules...
- **text:** [security-monitor] 3 anomalies detected in zone-east
- **text:** Anomaly Report:
- **text:** Rule #87  Port 4433 open to 0.0.0.0/0  [CRITICAL]
- **text:** Rule #112 Stale rule, last hit 90d ago  [WARNING]
- **text:** [coordinator] Quarantine recommendation generated.
- **label:** Tool discovery & execution
- **label:** Structured prompts
- **label:** Resource access (files, APIs, DBs)
- **label:** Multi-server routing
- **name:** create_policy
- **desc:** Define access rules
- **name:** quarantine_workload
- **desc:** Isolate threats
- **name:** analyze_traffic
- **desc:** Network insights
- **name:** query_graph
- **desc:** Graph intelligence
- **name:** deploy_model
- **desc:** ML deployment
- **name:** audit_log
- **desc:** Compliance trail
- **label:** RETRIEVE
- **desc:** Fetch patterns via HNSW
- **label:** JUDGE
- **desc:** Evaluate with verdicts
- **label:** DISTILL
- **desc:** Extract learnings via LoRA
- **label:** CONSOLIDATE
- **desc:** Prevent forgetting via EWC++
- **title:** SONA
- **desc:** Self-Optimizing Neural Architecture
- **stat:** <0.05ms
- **title:** MoE
- **desc:** Mixture of Experts routing
- **stat:** Specialized
- **title:** EWC++
- **desc:** Elastic Weight Consolidation
- **stat:** No forgetting
- **title:** Flash Attention
- **desc:** Optimized attention mechanism
- **stat:** 2.5-7.5x
- **metric:** Pattern search
- **traditional:** 100ms
- **cognitum:** <1ms (HNSW)
- **improvement:** 100x
- **metric:** Graph analysis
- **traditional:** 500ms
- **cognitum:** 3ms (WASM SIMD)
- **improvement:** 166x
- **metric:** Agent spawn
- **traditional:** 2s
- **cognitum:** 50ms
- **improvement:** 40x
- **metric:** Memory / agent
- **traditional:** 512MB
- **cognitum:** 32MB
- **improvement:** 16x
- **name:** Cognitum Seed
- **desc:** A credit-card-sized device that plugs into any USB port. Runs the full Agentic OS on-device — vector memory, agents, MCP server, all offline.
- **highlight:** Self-learning sensor in your pocket
- **specs:** 100K+ vectors
- USB plug-and-play
- **name:** v0 Appliance
- **desc:** A small box with 7 agentic tiles. Connects over your LAN — always on, always learning.
- **highlight:** Dedicated AI server for home or office
- **specs:** 7 tiles
- GbE LAN
- **label:** Agentic Tiles
- **sub:** STM32N645 Cortex-M55 @ 800 MHz
- **label:** Total GOPS
- **value:** 4,200
- **sub:** 600 GOPS NPU per tile
- **label:** SRAM
- **value:** 29.4 MB
- **sub:** 4.2 MB per tile
- **label:** Power
- **value:** <15W
- **sub:** Entire 7-tile cluster
- **name:** v0 Appliance
- **label:** 1,000x
- **name:** Cloud GPU
- **label:** 50x
- **name:** M4 Max (local)
- **label:** 8x
- **name:** CPU only
- **label:** 1x (baseline)
- **title:** Sub-ms Tick Latency
- **desc:** <1ms p95 — agents react in real time, not polling intervals
- **title:** 9.85M ops/s Protocol
- **desc:** Custom 33-byte protocol: 1,000x faster than MQTT, zero-copy, bare-metal
- **title:** Byzantine Fault Tolerant
- **desc:** 3/7 tile tolerance — agents keep running even if tiles fail
- **title:** Hardware HNSW
- **desc:** Pattern search in <1ms — 150 to 12,500x faster than software
- **title:** ~5uW per Inference
- **desc:** 500x less power per inference vs cloud GPU — runs 24/7 for pennies
- **title:** Dedicated Agentic Cores
- **desc:** 7 compute kernels per tile, 645 ticks/sec — agents never compete for CPU
- **category:** Processor
- **items:** 7 x STM32N645 (Cortex-M55 @ 800 MHz)
- 600 GOPS NPU per tile
- 4,200 GOPS total cluster
- 7 compute kernels per tile
- **category:** Memory
- **items:** 4.2 MB SRAM per tile
- 29.4 MB total SRAM
- Zero-copy shared memory
- HNSW vector index in hardware
- **category:** Protocol
- **items:** Custom 33-byte binary header
- 9.85M ops/s throughput
- 1,000x faster than MQTT
- CRC32 integrity, zero-copy
- **category:** Networking
- **items:** GbE Ethernet switch (MxL86282I)
- LAN auto-discovery
- USB-C management port
- Encrypted agent mesh overlay
- **category:** Fault Tolerance
- **items:** Byzantine tolerance: 3/7 tiles
- Coherence Gate FSM (4 states)
- Tile recovery: <2s
- Hot-spare failover
- **category:** Power & Form
- **items:** <15W total (7-tile cluster)
- ~5uW per inference
- Fanless passive cooling
- Compact desktop enclosure
- 82%
- RAM used
- 45%
- RAM used
- **pct:** <60%
- **label:** Healthy
- **pct:** 60-80%
- **label:** Moderate
- **pct:** >80%
- **label:** High pressure
- **name:** Cognitum Agentic OS
- **description:** The first Agentic OS for Windows and macOS. 6 always-on AI agents, 19-tool Control Center, desktop automation, self-learning intelligence, and encrypted mesh networking. Free and open source.
- **url:** https://cognitum.one/os
- **applicationCategory:** UtilitiesApplication
- **operatingSystem:** Windows 10, Windows 11, macOS 12+
- **priceCurrency:** USD
- **name:** Cognitum
- Cognitum Agentic OS | The First Agentic OS for Windows & Mac
- **content:** The first Agentic OS for Windows and macOS. 6 always-on AI agents, 19-tool Control Center, desktop automation, and self-learning intelligence. Make your computer faster. Free and open source.
- **content:** agentic OS, AI operating system, windows optimizer, macOS optimizer, AI agents, desktop automation, memory optimizer, system optimizer, Cognitum, always-on agents, self-learning AI
- **href:** https://cognitum.one/os
- The First Agentic OS
- Windows + macOS
- Free & Open Source
- v0.5.0
- The First
- Agentic OS
- Make your computer faster.
- 6 always-on AI agents
- that learn, adapt, and coordinate — optimizing your system 24/7 without prompting.
- 19 tools
- . Desktop automation. Encrypted mesh networking. Self-learning intelligence. Frees
- 1-6 GB
- of RAM automatically.
- **href:** https://apps.microsoft.com/detail/9MXQV5069LS0
- Microsoft Store
- **href:** https://github.com/cognitum-one/support/releases
- Download
- **href:** https://github.com/cognitum-one/support
- Source
- Before
- After Cognitum
- **label:** AI Agents
- **label:** System Tools
- **sublabel:** full control center
- **label:** MCP Tools
- **sublabel:** universal agent interface
- **label:** Automations
- **sublabel:** desktop agent actions
- Memory Performance
- 10x More Memory
- Than Other Cleaners
- Most memory cleaners free a few hundred megabytes. Cognitum frees
- 1-6 GB
- using AI-powered process analysis and neural network scoring.
- Memory Freed Per Optimization
- **unit:** MB
- Tested on Windows 11 with 16 GB RAM, typical workload (browser + IDE + Slack + Spotify)
- Real Results
- How Much
- Faster?
- When RAM fills up, Windows uses your hard drive as backup — which is
- 1,000x slower
- . By keeping RAM free, your PC stays in "fast mode."
- Speed Improvement
- **ram:** 4 GB
- **impact:** Huge
- **desc:** Like getting a new computer
- **ram:** 8 GB
- **impact:** Big
- **desc:** Noticeably snappier
- **ram:** 16 GB
- **impact:** Moderate
- **desc:** Smoother multitasking
- **ram:** 32+ GB
- **impact:** Helpful
- **desc:** Helps during heavy use
- RAM
- Control Center
- 19 Tools.
- One Dashboard.
- Right-click the tray icon to open a full graphical control panel. Every tool has its own dedicated page with real-time data.
- Click any tool to learn more.
- Intelligent Optimization
- AI That
- Learns You
- GPU monitoring, workload detection, Game Mode for 40+ titles, Focus Mode for video calls — powered by a neural network that gets smarter the more you use it.
- Autonomous Agents
- Always-On
- AI Agents
- Six specialized agents that work 24/7 without prompting. They
- learn
- adapt
- , and
- coordinate
- — persisting across sessions.
- active
- **label:** Active Agents
- **sublabel:** running 24/7
- **suffix:** ms
- **label:** Agent Spawn
- **sublabel:** 40x faster
- **suffix:** MB
- **label:** Per Agent
- **sublabel:** 16x less memory
- **label:** Action Types
- **sublabel:** desktop automation
- Desktop Automation
- Your AI
- Desktop Agent
- A full OS-level automation engine. Create multi-step tasks from the UI or use built-in templates — the agent launches apps, clicks buttons, types text, sorts files, and learns your patterns.
- 12 Automation Actions
- **name:** launch_app
- **desc:** Open any application
- **name:** run_command
- **desc:** Execute shell commands
- **name:** key_combo
- **desc:** Send keyboard shortcuts
- **name:** click
- **desc:** Click at screen position
- **name:** type_text
- **desc:** Type into active window
- **name:** screenshot
- **desc:** Capture the screen
- **name:** move_file
- **desc:** Sort files by pattern
- **name:** read_registry
- **desc:** Read Windows registry
- **name:** write_registry
- **desc:** Write registry (HKCU)
- **name:** manage_service
- **desc:** Start/stop services
- **name:** condition
- **desc:** Branch on conditions
- **name:** wait
- **desc:** Pause between steps
- Built-in Templates
- **name:** Weekly Timesheet
- **desc:** Launch timesheet app, navigate to form, fill in hours
- **name:** Game Launcher
- **desc:** Launch game, wait for load, apply graphics settings
- **name:** File Organizer
- **desc:** Scan Downloads folder, sort by extension (PDFs, images, etc.)
- **name:** Status Reporter
- **desc:** Collect system metrics, save formatted weekly report
- **name:** App Updater
- **desc:** Check for updates overnight, download and install
- Behavioral Learning
- The agent watches your system and learns patterns over time — getting smarter the longer you use it.
- **label:** App usage patterns
- **desc:** Which apps you use most, how much memory they take
- **label:** Memory spike detection
- **desc:** Identifies what causes RAM spikes
- **label:** Idle behavior analysis
- **desc:** What runs when you step away
- **label:** Time patterns
- **desc:** Activity patterns by time of day
- **label:** Workflow sequences
- **desc:** Detects repeated multi-app workflows
- **label:** User must be present
- **label:** Confirm destructive actions
- **label:** Rate limiting
- **label:** Process blocklist
- **label:** Full audit log
- For Developers
- Coding Agent
- Integration
- A full management console for AI coding agents — run Claude Code in isolated VMs, orchestrate multi-agent swarms, train neural networks, and connect everything over encrypted mesh networks.
- **title:** Instance Management
- **desc:** Launch and manage multiple Claude Code instances in isolated QEMU virtual machines. Real-time CPU, memory, and token metrics.
- **title:** MCP Server Config
- **desc:** Add, remove, and toggle MCP servers. Full JSON editing with stdio, SSE, and streamable-http transports.
- **title:** Swarm Orchestration
- **desc:** Configure multi-agent topologies (hierarchical, mesh, ring, star). Set consensus strategies: raft, byzantine, gossip.
- **title:** Neural Training
- **desc:** SONA adaptive learning, MoE expert routing, EWC++ to prevent forgetting, HNSW vector indexing. Real-time telemetry.
- **title:** Encrypted Mesh
- **desc:** X25519 session negotiation with ChaCha20-Poly1305 encryption and LAN auto-discovery. Same cipher as WireGuard.
- **title:** Database & Config
- **desc:** Test connections, run migrations, export/import configs. QEMU VM console access and command execution.
- **label:** Hierarchical
- **desc:** Tree structure
- **label:** Mesh
- **desc:** Fully connected
- **label:** Ring
- **desc:** Circular chain
- **label:** Star
- **desc:** Central hub
- Command Center
- Talk to Your Agents
- in Plain English
- A unified command center for managing, monitoring, and orchestrating all your AI agents from a single interface.
- Cognitum Console
- 3 agents active
- system
- result
- action
- > _
- **label:** Natural language commands
- **desc:** Talk to your agents in plain English — no code required
- **label:** Real-time agent telemetry
- **desc:** CPU, memory, and task status per agent, updated live
- **label:** Live log streaming
- **desc:** Tail logs from any agent in real-time
- **label:** Multi-session support
- **desc:** Run multiple agent sessions side-by-side
- **title:** Console
- **items:** Real-time monitoring
- Natural language
- Live telemetry
- **title:** Orchestration
- **items:** Multi-agent swarms
- Hierarchical coordination
- Task decomposition
- **title:** Intelligence
- **items:** Self-learning agents
- Pattern recognition
- Adaptive optimization
- Tool Interface
- Model Context
- Protocol
- A universal tool interface that lets AI agents discover, access, and execute tools across any server — with
- 40+ built-in tools
- MCP Capabilities
- Built-in Tools
- 40+
- built-in MCP tools.
- Extensible via
- WASM plugins
- Works with local and remote servers.
- Intelligence Engine
- Continuous
- Self-Learning
- A 4-step intelligence pipeline that learns from every interaction. Agents get smarter over time — knowledge persists across sessions.
- Intelligence Pipeline
- RuVector Graph Engine
- **label:** HNSW indexing
- **desc:** 150x-12,500x faster search
- **value:** 150x
- **label:** MinCut partitioning
- **desc:** Anomaly isolation
- **value:** Sub-ms
- **label:** Poincare ball
- **desc:** Hyperbolic embeddings
- **value:** 128-dim
- **label:** GNN layers
- **desc:** Message-passing intelligence
- **value:** <5uW
- WASM Acceleration
- Near-Native
- Performance
- WebAssembly SIMD acceleration delivers 40x-166x speedups for agent operations. Everything runs at near-native speed on any platform.
- Metric
- Traditional
- Cognitum OS
- Gain
- **label:** SIMD vectorized operations
- **desc:** 128-bit parallel lanes for batch vector ops
- **label:** Zero-copy memory sharing
- **desc:** Shared ArrayBuffers between agents
- **label:** Cross-platform
- **desc:** Mac, Windows, and Linux — same performance
- **label:** Flash Attention
- **desc:** 2.5x - 7.5x speedup
- Hardware Expansion
- Plug In.
- Power Up.
- The desktop app works great on its own. Plug in a Cognitum device and your computer gains
- dedicated AI hardware
- — locally, privately, at hardware speed.
- **title:** 4x Faster Launch
- **desc:** AI pre-frees memory before you click
- **title:** Local AI Inference
- **desc:** Run Ollama, llama.cpp on dedicated hardware
- **title:** Always-On Security
- **desc:** Dedicated agentic tiles scan for threats 24/7
- **title:** Learns Your Workflow
- **desc:** Hardware remembers patterns across reboots
- Software only
- + Thumb drive
- + v0 Appliance
- + V1 upgrade = 1,771 cores
- v0 Appliance
- Seed owners get first access
- Up to
- 1,000x Faster
- Agent Flows
- Long-running agent workflows hit a wall on general-purpose CPUs — context switches, memory pressure, and thermal throttling degrade performance over hours. The v0 Appliance gives your agents
- dedicated neural hardware
- that never slows down.
- 1,000
- Performance multiplier for long-running agent flows compared to CPU-only execution. Sustained throughput — no thermal throttling, no context switching.
- Agent Flow Throughput (relative)
- Why Agents Run Faster on Dedicated Hardware
- General-purpose CPUs share resources across your OS, browser, and apps. After hours of continuous agent execution, performance degrades. The v0 Appliance provides isolated, always-on agentic cores with zero contention.
- How It Works
- **label:** Software Agent
- **desc:** Runs on your PC
- **label:** USB / LAN Bridge
- **desc:** Auto-discovers v0
- **label:** v0 Neural Tiles
- **desc:** 4,200 GOPS dedicated
- **label:** Results Stream
- **desc:** 9.85M ops/s back
- arrow-${s}
- Agents offload compute-heavy tasks to the appliance over your LAN.
- Your PC stays fast. Agents stay fast. 24/7.
- **label:** Neural Tiles
- **val:** 4,200
- **label:** GOPS
- **val:** <1ms
- **label:** Tick Latency
- **val:** 9.85M
- **label:** ops/sec
- **val:** <15W
- **label:** Power
- Full Technical Specs
- Why Cognitum
- Not Your Average
- Memory Cleaner
- Most "PC cleaners" are simple cache flushers. Cognitum is a full system intelligence platform.
- Feature
- Other Cleaners
- Cognitum
- Built with Rust
- System
- Architecture
- Written in Rust for maximum performance and memory safety. SIMD-accelerated algorithms, WASM sandboxing, and military-grade encryption — all in a lightweight system tray app.
- **label:** UI Layer
- **items:** CLI (clap) | System Tray (wry/tao) | Windows Service
- **label:** Control Center
- **items:** WebView2 — 19 interactive pages with real-time data
- **label:** Feature Modules
- **items:** profiles | health | startup | wsl2 | build | leaks | prefetch | thermal | plugins | gpu | bloatware | timeline | agent | coding_agents | mesh_network
- **label:** Intelligence Core
- **items:** Neural Engine (GNN/EWC) | HNSW Index | Process Scorer
- **label:** Encryption Layer
- **items:** X25519 ECDH | ChaCha20-Poly1305 AEAD | UDP Mesh Overlay
- **label:** AI Mode
- **items:** GPU Monitor | Workload Detector | Game Mode | Focus Mode
- **label:** Algorithms
- **items:** PageRank | MinCut | Count-Min Sketch | SIMD (AVX2/AVX-512) | WASM (Wasmer)
- **label:** Platform
- **items:** Windows APIs (Win32) | IPC (interprocess) | sysinfo | macOS APIs
- Get Started
- Install in
- Seconds
- Windows
- Option 1: Microsoft Store
- 1.
- Get
- **href:** https://apps.microsoft.com/detail/9MXQV5069LS0
- Cognitum from the Microsoft Store
- 2.
- Launch from Start Menu
- 3.
- Right-click the tray icon to open Control Center
- Option 2: Portable
- 1.
- Download from
- **href:** https://github.com/cognitum-one/support/releases
- GitHub Releases
- 2.
- Run
- ruvector-memopt-tray.exe
- Windows 10+ required. WebView2 Runtime included with Windows 11.
- macOS
- 1.
- Download
- ruvector-memopt-macos
- from
- **href:** https://github.com/cognitum-one/support/releases
- Releases
- 2.
- Make executable:
- chmod +x ruvector-memopt-macos
- 3.
- Run:
- Full optimization (recommended):
- sudo ./ruvector-memopt-macos tray
- macOS 12+ (Monterey). Apple Silicon (M1-M4) and Intel Macs.
- Safe by Design
- **title:** Won't crash your PC
- **desc:** Protected processes list ensures critical apps are never touched. System processes are always safe.
- **title:** Won't delete your files
- **desc:** Only frees memory. Nothing on disk is ever modified, moved, or removed. Registry writes are HKCU only.
- **title:** Plugins are sandboxed
- **desc:** WASM plugins run in WebAssembly isolation. They cannot access your files, network, or system.
- Frequently Asked Questions
- Ready to Speed Up
- Your PC?
- Free, open source, and built with Rust. Download now and free gigabytes of RAM in seconds.
- **href:** https://apps.microsoft.com/detail/9MXQV5069LS0
- Get from Microsoft Store
- **href:** https://github.com/cognitum-one/support/releases
- Download from GitHub
- MIT License — free to use, modify, and share
- v0 Appliance — Full Technical Specifications
- 7-tile neural cluster for dedicated AI agent acceleration
- **val:** 4,200 GOPS
- **label:** Total Compute
- **val:** 29.4 MB
- **label:** Total SRAM
- **val:** <15W
- **label:** Total Power
- Agent Performance Comparison
- Metric
- CPU Only
- v0 Appliance
- Gain
- **metric:** Agent tick latency
- **cpu:** ~50ms
- **v0:** <1ms
- **gain:** 50x
- **metric:** Protocol throughput
- **cpu:** ~10K ops/s
- **v0:** 9.85M ops/s
- **gain:** 985x
- **metric:** Pattern search (HNSW)
- **cpu:** 100ms
- **v0:** <1ms
- **gain:** 100-12,500x
- **metric:** Agent spawn
- **cpu:** 2s
- **v0:** 50ms
- **gain:** 40x
- **metric:** Power per inference
- **cpu:** Watts-level
- **v0:** ~5uW
- **gain:** 500x
- **metric:** Memory per agent
- **cpu:** 512MB
- **v0:** 32MB
- **gain:** 16x
- **metric:** Sustained 24h throughput
- **cpu:** Degrades
- **v0:** Constant
- **gain:** No throttle
- Seed owners get first access
- Founding Member pricing. The v0 Appliance connects over your LAN — plug in, discover automatically, and your existing Cognitum agents start offloading compute to dedicated hardware immediately.


## Appendix 17 — /security

Source: https://cognitum.one/security

> Verbatim strings extracted from the page's JavaScript chunk (`SecurityPage-BvzgBRbI.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- **label:** Overview
- **href:** #what-is-arista
- **label:** Threat Detection
- **href:** #threat-detection
- **label:** MinCut Engine
- **href:** #mincut-engine
- **label:** Contact
- **href:** #talk-to-expert
- **alt:** Cognitum
- Home
- **href:** #talk-to-expert
- Get in Touch
- Home
- **href:** #talk-to-expert
- Get in Touch
- **title:** Welcome to Cognitum
- **subtitle:** Experience the world's first Agentic Processing Unit
- **title:** Event Detection
- **subtitle:** Always-on sensors monitoring your environment
- **title:** Neural Processing
- **subtitle:** On-chip inference without cloud latency
- **title:** Autonomous Decision
- **subtitle:** Real-time response in microseconds
- **title:** Network Segmentation
- **subtitle:** Graph-based microsegmentation that writes itself
- **title:** Ready to Transform
- **subtitle:** Your infrastructure, reimagined
- Cognitum v0
- A new paradigm in edge computing. Not prompt-driven. Not cloud-dependent. Always aware.
- **label:** Ultra-Low Power
- **label:** Event-Driven
- **label:** Always Aware
- spine-01
- spine-02
- leaf-01
- leaf-02
- leaf-03
- Cognitum
- ripple-${r}
- Real-Time Flow Monitoring
- Every Arista switch streams telemetry via eAPI. Cognitum analyzes traffic patterns continuously—detecting anomalies before they become threats.
- **label:** Input
- **label:** Hidden 1
- **label:** Hidden 2
- **label:** Output
- hsl(var(--primary))
- **hsl(var(--primary)):** hsl(var(--border))
- ${a}-${p}-${j}
- hsl(var(--primary))
- **hsl(var(--primary)):** hsl(var(--secondary))
- hsl(var(--primary))
- **hsl(var(--primary)):** hsl(var(--border))
- On-Chip Neural Network
- Inference runs directly on the APU. No cloud round-trips. No batching delays. Sub-millisecond response times.
- **label:** Detect
- **desc:** Event received
- **label:** Analyze
- **desc:** Pattern matched
- **label:** Decide
- **desc:** Action selected
- **label:** Execute
- **desc:** Response sent
- <50
- μs
- Total decision latency
- Autonomous Response
- Complete decision loops in microseconds. No human intervention needed. The system acts before you even know there's an event.
- **patternUnits:** userSpaceOnUse
- hsl(var(--primary))
- **hsl(var(--primary)):** hsl(var(--muted-foreground))
- hsl(var(--primary))
- **hsl(var(--primary)):** hsl(var(--border))
- left-${a}
- hsl(var(--accent))
- **hsl(var(--accent)):** hsl(var(--muted-foreground))
- right-${a}
- Segment A
- Segment B
- Automatic Microsegmentation
- Graph algorithms identify optimal security boundaries. ACLs generate automatically. Zero manual rule maintenance.
- **title:** Ultra-Low Power
- **desc:** Milliwatts, not watts
- **title:** Event-Driven
- **desc:** React instantly to reality
- **title:** On-Chip AI
- **desc:** No cloud dependency
- **title:** Auto-Security
- **desc:** Self-writing policies
- **title:** Edge-Native
- **desc:** Deploy anywhere
- **title:** Production Ready
- **desc:** Battle-tested
- The Future is
- Agentic
- Transform your infrastructure with autonomous intelligence
- **href:** #talk-to-expert
- Get Started
- intro
- event-detection
- neural-processing
- decision-making
- network-security
- summary
- ArrowRight
- ArrowLeft
- Escape
- keydown
- Back
- Next
- Finish
- Cognitum for Arista Networks
- Proportional Intelligence
- for Network Security
- Cognitum brings graph-powered intelligence to Arista infrastructure. Automatic segmentation. Real-time threat detection.
- Mathematically-proven protection at scale.
- Cognitum Seed · Founding Member · Save $
- % off
- Try Live Simulation
- **to:** /order
- Buy a Seed — $
- **href:** #talk-to-expert
- Get a Pilot
- 109x
- AVX-512 vs JavaScript
- 12μs
- MinCut Latency
- 47ms
- eAPI Policy Deploy
- Line-Rate
- ACL Enforcement
- The Problem
- Network Security
- Shouldn't Be Guesswork
- Traditional security relies on manual rules that don't scale. Cognitum brings mathematical precision to Arista network segmentation—
- native eAPI integration, line-rate enforcement.
- Traditional Approach
- Manual firewall rule creation
- Thousands of ACLs to maintain
- Rules grow exponentially with scale
- Security gaps from human error
- Reactive to breaches
- Average enterprise: 15,000+ firewall rules, 40% contain errors or redundancies
- Cognitum Approach
- AVX-512 accelerated graph analysis
- Mathematically optimal segmentation
- Native eAPI + CloudVision integration
- Line-rate ACL enforcement
- Proactive threat containment
- Rust + AVX-512 computes MinCut in 12μs. Policies deploy to EOS via eAPI in 47ms.
- View Architecture
- **title:** Data Center Security
- **problem:** Thousands of VMs with complex east-west traffic
- **solution:** Automatic microsegmentation based on actual traffic patterns
- **metric:** 94% reduction in manual rules
- **challenge:** Enterprise data centers running on Arista switches face exponential growth in east-west traffic. Traditional perimeter-based security can't protect against lateral movement between workloads.
- **approach:** Cognitum analyzes Arista MLAG and VXLAN topologies using MinCut algorithms to identify natural security boundaries. Policies are automatically generated based on observed traffic patterns and pushed to CloudVision.
- **results:** 94% reduction in manual firewall rules
- Sub-100ms threat detection
- Zero-touch policy generation
- Full visibility into east-west traffic
- **title:** Hybrid Cloud
- **problem:** Inconsistent policies across on-prem and cloud
- **solution:** Unified graph analysis across all environments
- **metric:** Single pane of glass
- **challenge:** Organizations with Arista on-premises infrastructure connected to AWS/Azure struggle to maintain consistent security policies. Different tools, different rule formats, different teams.
- **approach:** Cognitum builds a unified network graph spanning Arista switches, cloud VPCs, and overlay networks. The same MinCut analysis identifies optimal segmentation points regardless of underlying infrastructure.
- **results:** Unified security policy across all environments
- Automatic translation to cloud-native formats
- Consistent compliance posture
- Single source of truth for network security
- **title:** OT/IT Convergence
- **problem:** Connecting industrial systems to IT creates risk
- **solution:** MinCut identifies minimal safe connection points
- **metric:** 87% attack surface reduction
- **challenge:** Manufacturing facilities connecting Arista-networked OT systems (PLCs, SCADA) to IT networks expose critical infrastructure to cyber threats. Traditional segmentation is either too permissive or breaks operations.
- **approach:** Cognitum's graph analysis identifies the mathematically minimal set of connections needed between OT and IT zones. Critical production traffic is allowed; everything else is blocked by default.
- **results:** 87% reduction in attack surface
- Zero disruption to production systems
- Automatic policy updates when topology changes
- IEC 62443 compliance documentation
- **title:** Zero Trust Implementation
- **problem:** Where do you actually put trust boundaries?
- **solution:** Mathematically optimal segmentation
- **metric:** Provably correct boundaries
- **challenge:** Zero trust mandates 'never trust, always verify' but provides no guidance on where to place verification points. Teams guess at segmentation, leading to either security gaps or operational friction.
- **approach:** Cognitum applies graph theory to answer the fundamental zero trust question: given your network topology and traffic patterns, what is the optimal set of trust boundaries? The answer is mathematically proven, not guessed.
- **results:** Provably optimal trust boundary placement
- Automated verification point deployment
- Continuous policy validation
- Clear audit trail for compliance
- **title:** Automated Learning
- **problem:** Static rules can't adapt to evolving networks
- **solution:** Self-learning policies from traffic patterns
- **metric:** Continuous adaptation
- **challenge:** Network environments change constantly—new services, shifting traffic patterns, evolving threats. Static security rules require constant manual updates, creating gaps between reality and policy.
- **approach:** Cognitum's neural learning engine continuously analyzes Arista telemetry data, identifying baseline behaviors and detecting anomalies in real-time. The system learns what 'normal' looks like for your specific network and adapts policies automatically as patterns evolve.
- **results:** Self-updating security policies
- Behavioral baseline per workload
- Automatic anomaly detection
- Zero manual rule maintenance
- Pattern memory across sessions
- **title:** RuVector Optimization
- **problem:** Network latency kills performance at scale
- **solution:** Ultra-low latency vector processing
- **metric:** <0.05ms decision time
- **challenge:** Traditional network security adds latency at every hop. At data center scale with millions of flows, even millisecond delays compound into significant performance degradation and user experience issues.
- **approach:** RuVector is Cognitum's ultra-low latency vector intelligence engine. Using HNSW indexing and WASM-accelerated graph algorithms, it processes network decisions in sub-millisecond time. Pattern matching runs 150x-12,500x faster than traditional approaches, enabling real-time optimization without performance penalties.
- **results:** <0.05ms average decision latency
- 150x faster pattern matching
- WASM-accelerated graph analysis
- Zero performance overhead
- Scales to 10M+ flows/second
- The Challenge
- Cognitum Approach
- Results
- See how Cognitum can transform your Arista infrastructure
- **href:** #talk-to-expert
- Schedule Demo
- Arista Applications
- Built For
- Real Arista Networks
- Cognitum integrates natively with Arista CloudVision and EOS. Deploy on your existing infrastructure today.
- Problem:
- Solution:
- PageUp
- PageDown
- ArrowUp
- ArrowDown
- ArrowLeft
- ArrowRight
- **from-left:** Home
- PageDown
- ArrowDown
- ArrowLeft
- **from-right:** Home
- PageDown
- ArrowDown
- ArrowRight
- **from-bottom:** Home
- PageDown
- ArrowDown
- ArrowLeft
- **from-top:** Home
- PageDown
- ArrowUp
- ArrowLeft
- Slider
- horizontal
- **startEdge:** left
- **endEdge:** right
- ltr
- left
- right
- **data-orientation:** horizontal
- --radix-slider-thumb-transform
- **--radix-slider-thumb-transform:** translateX(-50%)
- bottom
- top
- **data-orientation:** vertical
- --radix-slider-thumb-transform
- **--radix-slider-thumb-transform:** translateY(50%)
- Home
- End
- SliderTrack
- SliderRange
- SliderThumb
- calc(${y}% + ${h}px)
- []
- RadioBubbleInput
- value
- Value ${t+1} of ${n}
- Minimum
- Maximum
- Enter
- ArrowUp
- ArrowDown
- Enter
- Select
- SelectTrigger
- touch
- **aria-autocomplete:** none
- open
- **open:** closed
- mouse
- SelectValue
- SelectIcon
- SelectPortal
- SelectContent
- SelectContentImpl
- SelectContent.RemoveScroll
- item-aligned
- pointermove
- pointerup
- pointermove
- pointerup
- blur
- resize
- blur
- resize
- popper
- open
- **open:** closed
- **flexDirection:** column
- **outline:** none
- Tab
- ArrowUp
- ArrowDown
- Home
- End
- ArrowUp
- End
- ArrowUp
- ArrowDown
- SelectItemAlignedPosition
- rtl
- px
- 0px
- px
- 0px
- px
- ${X}px 0
- px
- **flexDirection:** column
- SelectPopperPosition
- start
- --radix-select-content-transform-origin
- var(--radix-popper-transform-origin)
- --radix-select-content-available-width
- var(--radix-popper-available-width)
- --radix-select-content-available-height
- var(--radix-popper-available-height)
- --radix-select-trigger-width
- **--radix-select-trigger-width:** var(--radix-popper-anchor-width)
- --radix-select-trigger-height
- **--radix-select-trigger-height:** var(--radix-popper-anchor-height)
- SelectViewport
- **__html:** [data-radix-select-viewport]{scrollbar-width:none;-ms-overflow-style:none;-webkit-overflow-scrolling:touch;}[data-radix-select-viewport]::-webkit-scrollbar{display:none}
- px
- 0px
- SelectGroup
- SelectLabel
- SelectItem
- touch
- A <Select.Item /> must have a value prop that is not an empty string. This is because the Select value can be set to an empty string to clear the selection and show the placeholder.
- checked
- **checked:** unchecked
- mouse
- SelectItemText
- SelectItemIndicator
- SelectScrollUpButton
- SelectScrollDownButton
- SelectScrollButton
- SelectSeparator
- SelectArrow
- popper
- SelectBubbleInput
- value
- change
- popper
- **source:** spine-${d}
- host-${i}-${d}
- **source:** leaf-${i}
- **source:** node-${a}
- **algorithm:** stoer-wagner
- **algorithm:** karger
- **message:** Failed to load WASM module
- leaf-spine
- mesh
- stoer-wagner
- karger
- spectral
- **algorithm:** spectral
- **message:** Simulation failed
- spine
- leaf
- host
- **title:** Zoom in
- **title:** Zoom out
- **title:** Reset view
- Drag to pan
- **preserveAspectRatio:** xMidYMid meet
- **patternUnits:** userSpaceOnUse
- Segment A
- Segment B
- hsl(var(--destructive))
- **hsl(var(--destructive)):** hsl(var(--border))
- 6 3
- **6 3:** none
- edge-${M}
- hsl(var(--primary))
- **hsl(var(--primary)):** hsl(var(--accent))
- **hsl(var(--accent)):** hsl(var(--primary))
- spine-
- hsl(var(--primary))
- **hsl(var(--primary)):** hsl(var(--accent))
- leaf-
- hsl(var(--primary))
- **hsl(var(--primary)):** hsl(var(--accent))
- **hsl(var(--accent)):** hsl(var(--muted-foreground))
- cut-indicator-${M}
- Segment A (
- Segment B (
- Cut
- Spine (
- Leaf (
- Hosts (
- nodes ·
- edges
- stoer-wagner
- **stoer-wagner:** Stoer-Wagner (Exact)
- **karger:** Karger's Randomized
- **spectral:** Spectral Clustering
- leaf-spine
- **leaf-spine:** Leaf-Spine Data Center
- **mesh:** Full Mesh Network
- **tree:** Tree Network
- **random:** Random Network
- Segmentation Analysis Report
- Generated
- Analysis of
- topology with
- nodes
- using the
- algorithm.
- Executive Summary
- Critical edges identified
- The minimum number of connections that must be monitored to achieve complete network segmentation.
- ms
- WASM execution time
- Algorithm completed in sub-millisecond time via WebAssembly runtime.
- Segmentation Results
- Segment A nodes
- Cut edges
- Segment B nodes
- Partition Balance
- % balanced
- Segmentation Efficiency
- Critical Edges (ACL Candidates)
- These edges represent the optimal points for ACL placement. Monitoring these connections provides complete visibility into cross-segment traffic.
- Gbps
- Recommendations
- Deploy ACLs on
- edge
- — Configure Arista EOS access control lists on the identified cut points to enforce segmentation.
- Enable telemetry monitoring
- — Use gNMI streaming to monitor traffic crossing segment boundaries in real-time.
- Push to CloudVision
- — Sync the generated configuration to CloudVision for centralized policy management.
- Export Report (PDF)
- Export Config (EOS)
```
import { createGraph, MinCutEngine } from '@artista/arista-security';

// Build network graph
const graph = createGraph();
${t?`// ${t.partitionA.length+t.partitionB.length} nodes, ${t.cutEdges.length} cut edges found`:""}

// Run ${n} algorithm
const engine = new MinCutEngine(graph);
const result = await engine.${n==="stoer-wagner"?"stoerWagner":n}();

console.log('Cut value:', result.cutValue);
console.log('Critical edges:', result.cutEdges);
${t?`// Execution time: ${t.executionTimeMs.toFixed(2)}ms`:""}
```

- Integration Code
- Copy
- **name:** cognitum-core
- **version:** 0.4.2
- **description:** Core graph data structures and algorithms. Implements adjacency lists, edge weights, and node metadata for network topology representation.
- **features:** Graph construction
- Node/edge management
- Serialization
- **name:** cognitum-mincut
- **version:** 0.4.2
- **description:** MinCut algorithm implementations including Stoer-Wagner (exact), Karger (randomized), and Spectral clustering for network segmentation.
- **features:** Stoer-Wagner O(VE + V² log V)
- Karger O(V²)
- Spectral K-way
- **name:** cognitum-wasm
- **version:** 0.4.2
- **description:** WebAssembly bindings for browser execution. Compiles Rust algorithms to WASM for near-native performance in the browser.
- **features:** wasm-bindgen
- Zero-copy memory
- Async execution
- **name:** cognitum-arista
- **version:** 0.4.2
- **description:** Arista-specific integrations including CloudVision API client, EOS command generation, and gNMI streaming telemetry.
- **features:** CloudVision API
- EOS config gen
- gNMI client
- Simulation Engine
- The Network Simulation Lab runs
- real MinCut algorithms
- compiled to WebAssembly from Rust. This provides
- near-native performance
- directly in your browser with execution times typically under 5ms for networks up to 300 nodes.
- Rust
- Core Language
- WASM
- Browser Runtime
- <5ms
- Typical Latency
- Rust Crates
- How the Simulation Works
- Topology Generation
- - Creates a realistic network graph based on your selected topology type and node count.
- WASM Initialization
- - Loads the compiled Rust algorithms into browser memory via WebAssembly.
- Algorithm Execution
- - Runs the selected MinCut algorithm on the graph to find optimal segmentation points.
- Result Visualization
- - Displays the two partitions and highlights the critical cut edges that separate them.
- leaf-spine
- stoer-wagner
- configure
- results
- configure
- Network Simulation Lab
- WASM Ready
- **value:** configure
- Configure
- **value:** visualize
- Visualize
- **value:** results
- Report
- **value:** code
- Code
- **value:** about
- About
- **value:** configure
- Network Topology
- Required
- Choose the physical network architecture to simulate. This determines how switches and hosts are interconnected.
- **value:** leaf-spine
- Leaf-Spine (Data Center)
- Standard Arista DC fabric with spine and leaf switches
- **value:** mesh
- Mesh (Full Connectivity)
- Fully connected network for worst-case analysis
- Network Size
- nodes
- Total number of devices (spines, leaves, and hosts) in the simulated network. Larger networks take longer to compute.
- Small (20 nodes)
- Medium (150)
- Large (300)
- Edge Density
- Controls how densely interconnected the network is. Higher values create more edges, making segmentation more complex.
- Sparse
- Dense
- MinCut Algorithm
- Select the algorithm to find optimal network segmentation points. Each has different speed vs accuracy tradeoffs.
- **name:** Stoer-Wagner
- **desc:** Deterministic exact algorithm. Guarantees optimal result.
- **timing:** ~2ms
- **accuracy:** 100%
- **name:** Karger
- **desc:** Randomized contraction. Faster but probabilistic.
- **timing:** ~0.5ms
- **accuracy:** ~95%
- **name:** Spectral
- **desc:** Eigenvalue-based clustering for multi-way splits.
- **timing:** ~1.5ms
- **accuracy:** K-way
- karger
- Karger Iterations
- Number of random contraction attempts. More iterations increase accuracy but take longer.
- spectral
- Number of Clusters (K)
- How many segments to divide the network into. Use 2 for binary split or more for multi-zone segmentation.
- Run Simulation
- **value:** visualize
- nodes,
- edges
- Computed in
- ms
- Re-run Simulation
- **Re-run Simulation:** Run Simulation
- **value:** results
- **value:** code
- **value:** about
- **name:** Stoer-Wagner
- **description:** Exact algorithm. Guarantees mathematically optimal results.
- **timing:** ~2.1ms
- **accuracy:** 100%
- **best:** Precision-critical
- **name:** Karger's Randomized
- **description:** Fast probabilistic approach for large-scale networks.
- **timing:** ~0.4ms
- **accuracy:** ~95%
- **best:** Large networks
- **name:** Spectral Clustering
- **description:** Finds natural community structures in your topology.
- **timing:** ~1.8ms
- **accuracy:** K-way
- **best:** Multi-zone splits
- How It Works
- The MinCut Engine
- Graph Math → Security Policy
- Cognitum analyzes your Arista network as a graph and mathematically identifies the
- optimal segmentation points
- — the fewest connections to monitor for maximum security.
- Production
- Development
- Database
- MinCut found:
- 3 edges
- 3 secure zones
- Find the critical chokepoints
- Your network has thousands of connections. But only a
- handful are critical
- for security segmentation.
- MinCut algorithms find the
- mathematically minimum set of edges
- to monitor — giving you complete isolation with minimal overhead.
- Example:
- A 500-node network with 2,000+ connections → MinCut identifies just 3-5 critical edges for complete segmentation.
- Three Algorithms, One Goal
- Choose speed or precision. All run in milliseconds via WASM.
- accuracy
- Best for:
- See It In Action
- Try the live simulation with your own network topology
- **name:** Lateral Movement
- **severity:** critical
- **description:** Unauthorized east-west traffic detected
- **name:** Port Scan
- **severity:** high
- **description:** Sequential port probing from external IP
- **name:** Data Exfiltration
- **severity:** critical
- **description:** Unusual outbound data volume detected
- **name:** Brute Force
- **severity:** medium
- **description:** Multiple failed auth attempts
- ${Math.random().toString(16).slice(2,10).toUpperCase()}
- scanning
- detected
- analyzing
- mitigating
- resolved
- **patternUnits:** userSpaceOnUse
- scanning
- resolved
- mitigating
- #ff0040
- #ffaa00
- **#ffaa00:** #00ff88
- 2 2
- **2 2:** none
- #ff0040
- **#ff0040:** #00ff88
- scanning
- resolved
- analyzing
- mitigating
- #ff0040
- #ff6600
- #ffaa00
- **#ffaa00:** #00ff88
- detected
- analyzing
- NODES: 10 | EDGES: 12
- scanning
- SCANNING
- resolved
- SECURED
- **SECURED:** THREAT
- ms
- scanning
- resolved
- DATA STREAM
- 0x
- ISOLATION
- resolved
- 100
- mitigating
- 75
- analyzing
- 50
- detected
- 25
- scanning
- 0%
- detected
- 25%
- analyzing
- 50%
- mitigating
- 75%
- **75%:** 100%
- DET
- BLK
- PKT
- COGNITUM v0.9.2
- ARISTA EOS 4.28.1F
- **text:** spine-01#show ip access-lists
- **text:** IP Access List COGNITUM-SEGMENT-42
- **text:** 10 deny ip 10.1.42.0/24 10.1.99.0/24
- **text:** 20 permit ip any any
- **text:** leaf-03#show mac address-table
- **text:** VLAN  Mac Address     Type    Ports
- **text:** 42    00:1c:73:a5:b2  DYNAMIC Et3
- **text:** spine-02(config)#ip access-group BLOCK-LATERAL in
- **text:** % ACL applied to interface Ethernet1/1
- **text:** leaf-01#show interfaces status
- **text:** Et1  connected  trunk  full  100G
- **text:** Et2  connected  42     full  25G
- **text:** CVP: Pushing config to spine-01...
- **text:** CVP: Config applied successfully
- **text:** ALERT: Anomaly score 0.94 on Et3
- **text:** MinCut: Isolating segment via Et1/5
- **text:** ACL COGNITUM-AUTO-7842 created
- command
- success
- alert
- acl
- info
- Arista EOS Console
- command
- ${s}-${i}
- **time:** 0ms
- **event:** Anomaly detected on leaf-03
- **time:** 8ms
- **event:** Graph analysis identifies affected edges
- **time:** 15ms
- **event:** MinCut calculates isolation boundary
- **time:** 22ms
- **event:** ACL pushed to spine-01 via CloudVision
- Threat Containment Demo
- Scenario:
- Lateral Movement Attack
- Watch Cognitum use MinCut to isolate a threat in your Arista network.
- **preserveAspectRatio:** xMidYMid meet
- hsl(var(--destructive))
- hsl(var(--accent))
- **hsl(var(--accent)):** hsl(var(--muted-foreground))
- hsl(var(--destructive))
- **hsl(var(--destructive)):** hsl(var(--border))
- 4 2
- **4 2:** none
- Threat Isolated via MinCut
- ms
- Timeline
- 8ms
- Detection
- 22ms
- Containment
- Edges Cut
- **title:** Graph-Based Detection
- **description:** Your network topology IS the detection model. Threats are visible as they cross segment boundaries.
- **activePhase:** detected
- **title:** MinCut Isolation
- **description:** Mathematically optimal containment. Cut the minimum edges needed to fully isolate a threat.
- **activePhase:** analyzing
- **title:** Automatic ACL Generation
- **description:** Cut points translate directly to Arista ACLs pushed via CloudVision in milliseconds.
- **activePhase:** mitigating
- **title:** Sub-100ms Response
- **description:** WASM-powered graph analysis responds before threats can propagate to other segments.
- **activePhase:** resolved
- scanning
- Graph-Powered Security
- Catch Threats
- Before They Spread
- Your network graph reveals the
- exact edges
- a threat would use to spread. Cognitum monitors those connections and cuts them instantly.
- Live Threat Monitor
- Auto-cycling demo
- Run Interactive Scenario
- stoer-wagner
- karger
- stoer-wagner
- **name:** Stoer-Wagner
- **desc:** Exact solution, 100% optimal
- **timing:** ~2.1ms
- **name:** Karger's
- **desc:** Fast probabilistic, ~95% optimal
- **timing:** ~0.4ms
- **name:** Spectral
- **desc:** Best for natural clusters
- **timing:** ~1.8ms
- Policy Generator
- WASM-Powered
- **defaultValue:** configure
- **value:** configure
- Configure
- **value:** simulate
- Simulate
- **value:** output
- Output
- **value:** technical
- Technical
- **value:** configure
- MinCut Algorithm
- Segmentation Granularity
- Higher = more segments, finer isolation
- Min Segment Size
- nodes
- Prevents over-fragmentation
- Policy Options
- Strict Database Isolation
- Database tier allows no direct external access
- Monitor Critical Edges
- Add telemetry to MinCut boundary edges
- **value:** simulate
- Network Topology
- Demo: 24 nodes, 48 edges
- Spine
- spine-${C}
- Leaf
- leaf-${C}
- hosts-${C}
- Running
- ...
- Analyzing...
- **Analyzing...:** Run MinCut Analysis
- ms
- Execution
- Segments
- Cuts Found
- ACLs Generated
- Analysis Complete
- MinCut identified optimal boundaries: Production (leaf-0, leaf-1), API (leaf-2, leaf-3), Database (leaf-4).
- Telemetry enabled on 2 boundary edges.
- Database tier fully isolated.
- **value:** output
- Arista EOS Configuration
- Download
**children:**

```
! Cognitum Auto-Generated Configuration
! Algorithm: ${s} | Executed: ${j.toFixed(1)}ms
! Segments: 3 | Cut Edges: 2

! === ACL Definitions ===
ip access-list segment-production
   10 permit ip 10.1.0.0/24 10.1.0.0/24
   20 permit tcp 10.1.0.0/24 10.2.0.0/24 eq 443
   30 deny ip any any log

ip access-list segment-api
   10 permit ip 10.2.0.0/24 10.2.0.0/24
   20 permit tcp 10.2.0.0/24 10.3.0.0/24 eq 5432
   30 deny ip any any log

ip access-list segment-database
   10 permit ip 10.3.0.0/24 10.3.0.0/24
   20 deny ip any any log

! === Interface Assignments ===
interface Ethernet1-12
   ip access-group segment-production in

interface Ethernet13-18
   ip access-group segment-api in

interface Ethernet19-24
   ip access-group segment-database in${f?`

! === Telemetry (Critical Edges) ===
monitor session 1
   source Ethernet12
   destination Cpu

monitor session 2
   source Ethernet18
   destination Cpu`:""}
```

- CloudVision
- Push via eAPI
- JSON
- API Export
- Terraform
- HCL Module
- Run a simulation first to generate output
- **value:** technical
- WASM Module
- Package
- @cognitum/mincut-wasm
- Bundle Size
- 203 KB
- Compiled From
- Rust 1.75
- Target
- wasm32-unknown
- Algorithm:
- Time Complexity
- stoer-wagner
- O(V·E + V² log V)
- karger
- O(E log³ V)
- **O(E log³ V):** O(V³)
- Accuracy
- stoer-wagner
- 100% (exact)
- karger
- ~95% (prob)
- **~95% (prob):** K-way optimal
- Memory
- O(V + E)
- Parallelizable
- karger
- Yes
- **Yes:** Limited
- Graph Analysis Data
**children:**

```
{
  "input": {
    "nodes": 24,
    "edges": 48,
    "density": 0.174
  },
  "algorithm": "${s}",
  "execution": {
    "time_ms": ${j.toFixed(3)},
    "memory_kb": 847,
    "iterations": ${s==="karger"?12:1}
  },
  "result": {
    "min_cut_value": 2,
    "cut_edges": [
      {"from": "leaf-1", "to": "spine-0", "weight": 1},
      {"from": "leaf-3", "to": "spine-1", "weight": 1}
    ],
    "partitions": [
      {"id": "A", "nodes": ["leaf-0", "leaf-1"], "size": 8},
      {"id": "B", "nodes": ["leaf-2", "leaf-3"], "size": 10},
      {"id": "C", "nodes": ["leaf-4"], "size": 6}
    ]
  }
}
```

- SDK Usage
**children:**

```
import { MinCutEngine } from '@cognitum/arista-security';

const engine = new MinCutEngine(graph);
const result = await engine.${s==="stoer-wagner"?"stoerWagner":s==="karger"?"karger":"spectral"}({
  sensitivity: ${a[0]/100},
  minSegmentSize: ${i[0]},
  isolateDatabase: ${y},
  monitorCritical: ${f}
});

// Generate Arista configuration
const config = result.toAristaEOS();
await cloudvision.pushConfig(config);
```

- Zero-Touch Policies
- Microsegmentation
- That Writes Itself
- Stop maintaining thousands of firewall rules. Let your network topology drive your security policy.
- Traditional: Manual Rules
**children:**

```
# Firewall rules (15,000+ entries)
permit tcp 10.1.0.0/16 10.2.0.0/16 eq 443
permit tcp 10.1.0.0/16 10.3.0.0/16 eq 80
deny   tcp 10.1.0.0/16 10.4.0.0/16
permit udp 10.2.0.0/16 10.1.0.0/16 eq 53
# ... 14,996 more rules ...
# Last updated: 6 months ago
# Owner: Unknown
# Purpose: ¯\_(ツ)_/¯
```

- 40% of rules contain errors
- Cognitum: Graph-Generated
**children:**

```
! Cognitum Auto-Generated for Arista EOS
! Algorithm: Stoer-Wagner | 2.1ms
! Segments: 3 | Cut Edges: 2

ip access-list segment-production
   permit ip 10.1.0.0/24 10.1.0.0/24
   permit tcp any 10.2.0.0/24 eq 443
   deny ip any any log

ip access-list segment-database
   permit ip 10.3.0.0/24 10.3.0.0/24
   deny ip any any log
```

- Mathematically optimal boundaries
- **title:** Configure
- **desc:** Choose algorithm & options
- **title:** Analyze
- **desc:** WASM runs MinCut in ms
- **title:** Generate
- **desc:** Arista configs created
- **title:** Deploy
- **desc:** Push via CloudVision
- Try Policy Generator
- x vs JS
- AVX-512
- Rust
- WASM
- JS
- **edges:** dense
- **algorithm:** stoer-wagner
- [${new Date().toLocaleTimeString()}] ${h}
- sparse
- dense
- Initializing benchmark environment...
- Warming up
- Generating random graph: ${j.nodes} nodes, ${j.edges} edges
- Running ${j.warmup} warmup iterations...
- AVX-512 SIMD
- Benchmarking AVX-512 SIMD (${j.iterations} iterations)...
- → SIMD avg: ${(S*1.1).toFixed(3)}ms
- Native Rust
- Benchmarking Native Rust + Rayon...
- → Native avg: ${(w*1.05).toFixed(2)}ms
- WASM
- Benchmarking WASM (wasm32-unknown-unknown)...
- → WASM avg: ${(C*1.08).toFixed(2)}ms
- JavaScript
- Benchmarking JavaScript reference...
- → JS avg: ${(V*1.1).toFixed(2)}ms
- Complete
- Benchmark complete. Compiling results...
- ✓ All benchmarks complete
- ${(h*1e3).toFixed(0)}μs
- ${h.toFixed(2)}ms
- Live Performance Benchmark
- Graph Size
- default
- Edge Density
- sparse
- dense
- complete
- default
- Algorithm
- stoer-wagner
- karger
- push-relabel
- default
- Iterations
- default
- ...
- Run Benchmark
- Implementation
- Min
- Avg
- P99
- Max
- Speedup
- AVX-512 SIMD
- Rust + Rayon
- WASM
- JavaScript
- 1x
- **label:** AVX-512
- **label:** Rust
- **label:** WASM
- **label:** JS
- AVX-512 vs JS
- Rust vs JS
- WASM vs JS
- nodes •
- density •
- iterations
- **label:** 50 nodes
- **unit:** ms
- **label:** 100 nodes
- **unit:** ms
- **label:** 200 nodes
- **unit:** ms
- **label:** 500 nodes
- **unit:** ms
- **title:** AVX-512 SIMD
- **description:** 512-bit vectorized operations. Process 8 graph edges per cycle with Intel/AMD intrinsics.
- **stat:** 12μs
- **title:** Rust + Rayon
- **description:** petgraph with work-stealing parallelism. Automatic thread pool scaling across all cores.
- **stat:** 0.08ms
- **title:** WASM Module
- **description:** Same Rust code compiled to wasm32. Browser-native performance, no server round-trips.
- **stat:** 203KB
- WASM Acceleration
- Blazing Fast
- Graph Analysis
- Rust-compiled WebAssembly delivers native-like performance directly in your browser.
- Stoer-Wagner Algorithm Performance
- 109x
- AVX-512 SIMD
- 13.8x
- Native Rust
- 3.7x
- WASM
- 12μs
- 50-node MinCut
- Run Live Benchmark
```
import { createGraph, MinCutEngine } from '@cognitum/arista-security';
import { AristaClient } from '@cognitum/cloudvision';

// Connect to Arista CloudVision
const arista = new AristaClient({
  host: 'cloudvision.example.com',
  token: process.env.CVP_TOKEN
});

// Discover network topology
const topology = await arista.getTopology();

// Build graph from Arista switches
const graph = createGraph();
for (const device of topology.devices) {
  graph.addNode(device.hostname, {
    type: device.model.startsWith('DCS-7') ? 'spine' : 'leaf'
  });
}
for (const link of topology.links) {
  graph.addEdge(link.source, link.target, {
    capacity: link.bandwidth
  });
}

// Run MinCut analysis
const engine = new MinCutEngine(graph);
const result = await engine.stoerWagner();

console.log('Critical edges:', result.cutEdges);
// → [{ source: 'spine-1', target: 'leaf-3', weight: 40000 }]

// Generate Arista ACLs
const acls = result.toAristaACL();
await arista.pushConfig(acls);
```

- **npm:** npm install @cognitum/arista-security @cognitum/cloudvision
- **yarn:** yarn add @cognitum/arista-security @cognitum/cloudvision
- **pnpm:** pnpm add @cognitum/arista-security @cognitum/cloudvision
- **name:** CloudVision
- **name:** Arista EOS
- **name:** Node.js
- **name:** Browser
- Integration Documentation
- **defaultValue:** quickstart
- **value:** quickstart
- Quick Start
- **value:** cloudvision
- CloudVision
- **value:** wasm
- WASM
- **value:** api
- API Reference
- **value:** quickstart
- 1. Install the SDK
- 2. Connect to CloudVision
**children:**

```
const arista = new AristaClient({
  host: 'cloudvision.example.com',
  token: process.env.CVP_TOKEN
});
```

- 3. Analyze & Deploy
**children:**

```
const result = await engine.stoerWagner();
const acls = result.toAristaACL();
await arista.pushConfig(acls);
```

- **value:** cloudvision
- Cognitum integrates directly with Arista CloudVision for topology discovery, configuration management, and policy deployment.
- Automatic topology discovery via gNMI
- Real-time link state monitoring
- Config push via eAPI
- Streaming telemetry integration
- Change validation before deployment
- **value:** wasm
- The MinCut engine is compiled to WebAssembly for maximum performance in both browser and Node.js environments.
- Browser Usage
**children:**

```
import init, { MinCutEngine } from '@cognitum/arista-security/wasm';

await init(); // Load WASM module
const engine = new MinCutEngine(graph);
const result = engine.stoerWagner();
```

- 203KB
- Bundle Size
- 3.5x
- Faster than JS
- **value:** api
- **method:** createGraph()
- **desc:** Create a new network graph
- **method:** graph.addNode(id, attrs)
- **desc:** Add a network device
- **method:** graph.addEdge(a, b, attrs)
- **desc:** Add a connection
- **method:** engine.stoerWagner()
- **desc:** Run exact MinCut algorithm
- **method:** engine.karger()
- **desc:** Run probabilistic MinCut
- **method:** result.toAristaACL()
- **desc:** Generate Arista ACLs
- **method:** arista.pushConfig()
- **desc:** Deploy to CloudVision
- npm
- Get Started
- Integrate In
- Minutes
- Deploy Cognitum on your Arista infrastructure with just a few lines of code. Native CloudVision integration included.
- **value:** npm
- npm
- **value:** yarn
- yarn
- **value:** pnpm
- pnpm
- npm
- yarn
- pnpm
- Quick Example
- View Full Documentation
- Supported
- examples
- Test Modal
- Empty modal test
- **prompt:** Why is the west campus network slow today?
- **response:** Found it. leaf-03:Eth24 is at 94% utilization—a backup job from 10.1.42.15 started 20 mins ago. Want me to rate-limit it to 200Mbps until tonight?
- **category:** optimization
- **prompt:** Something's wrong with the payment servers
- **response:** I see unusual traffic from 10.2.8.50 attempting lateral movement to your PCI segment. Already quarantined the source and blocked 23 suspicious flows. The payment servers are now isolated.
- **category:** security
- **prompt:** Set up the new dev environment behind a proper firewall
- **response:** Done. Created microsegment 'dev-sandbox' with 3 ACL rules. Devs can reach internal repos and staging APIs, but production databases are blocked. 847 flows analyzed, 12 denied by policy.
- **category:** policy
- **prompt:** Give me a quick health check before the board demo
- **response:** You're all green. 24 switches responding, BGP stable for 6 days, no interface errors. spine-02:Et1 is at 71%—normal for this time. Demo should run perfectly.
- **category:** monitoring
- **prompt:** Can the marketing VM access the customer database?
- **response:** No, and that's correct. Your current policy blocks marketing-vlan from pci-database-segment. There's a 4-hop path through the DMZ, but MinCut analysis shows it would create risk. Recommend keeping it blocked.
- **category:** policy
- **prompt:** Someone plugged in a rogue access point
- **response:** Found it on leaf-07:Eth48, MAC aa:bb:cc:11:22:33. It's been broadcasting for 8 minutes. I've disabled the port and logged the incident. Want me to send an alert to the security team?
- **category:** security
- **name:** Claude
- **description:** Ask questions in plain English, get real answers
- **examples:** Why is campus slow?
- Check the firewalls
- Who can access prod?
- **name:** Your IDE
- **description:** Network context while you code in VS Code, Cursor, Windsurf
- **examples:** Is this port open?
- Show me the ACLs
- What's blocking this?
- **name:** CI/CD Pipelines
- **description:** Security gates that actually understand your network
- **examples:** Block risky deploys
- Validate segmentation
- Audit before merge
- Claude + Cognitum MCP
- user-${t}
- response-${t}
- optimization
- analyze_capacity → optimize_ecmp
- security
- detect_threats → quarantine_workload
- policy
- compute_mincut → deploy_segmentation
- monitoring
- get_health → analyze_topology
- ms
- Try: "What happened to the east wing switches?"
- MCP Integration
- Works With
- Tools You Already Use
- Just ask Claude. Cognitum's MCP tools bring Arista network intelligence
- directly into your workflow.
- 14
- MCP Tools
- <100ms
- Response
- Auto
- Containment
- Live Conversation
- Auto-cycling demo
- Want to see this on your network?
- Buy a Cognitum Seed for hands-on evaluation, or schedule a pilot deployment for production scale.
- **to:** /order
- Buy a Seed — $
- **href:** #order-security
- Get a Pilot
- Founding Member · Save $
- % off — limited time offer
- Cognitum Seed hardware
- Full Agentic OS + MCP server
- Run the security graph on-device
- 30-day money-back guarantee
- Pilot deployment on your network
- MinCut tuning for your topology
- SLA-backed engineering support
- Integration with Arista / Cisco / Juniper
- Two ways to start
- Try it on your network
- — at your scale.
- Cognitum Security runs on the same hardware that powers the rest of our stack. Start with a Seed for hands-on evaluation, or talk to us about a pilot deployment for production.
- For evaluation
- Cognitum Seed
- Save $
- Founding Member · limited time offer
- **to:** /order
- Buy a Seed — $
- For production
- Pilot deployment
- Custom
- scope
- Schedule a call with our security team
- **href:** #talk-to-expert
- Schedule a pilot
- **name:** Cognitum Security - Graph-Powered Network Protection
- **description:** Real-time threat detection and automatic microsegmentation using MinCut algorithms.
- **url:** https://cognitum.one/security
- **name:** Cognitum Security
- **description:** Graph-powered network security with sub-100ms threat detection.
- **name:** Cognitum
- **category:** Network Security Software
- Cognitum Security | Graph-Powered Network Security
- **content:** Real-time threat detection and automatic microsegmentation. MinCut algorithms for mathematically-proven network protection.
- **content:** network security, microsegmentation, mincut algorithm, threat detection, zero trust, arista, cloudvision
- **href:** https://cognitum.one/security
- **content:** website
- **content:** https://cognitum.one/security
- **content:** Cognitum Security — Graph-Powered Network Security
- **content:** Real-time threat detection and automatic microsegmentation. MinCut algorithms for mathematically-proven network protection.
- **content:** Cognitum Security — Graph-Powered Network Security
- **content:** Real-time threat detection + automatic microsegmentation via MinCut. Zero trust, on-prem, no cloud dependency.


## Appendix 18 — /enterprise

Source: https://cognitum.one/enterprise

> Verbatim strings extracted from the page's JavaScript chunk (`EnterprisePage-NKNV_jp1.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- https://cognitum.one/cf
- **label:** Sovereign deployment
- **heading:** Data and IP stay in your boundary.
- **body:** Cognitum deploys on-premise or on a Seed/V0 sovereign appliance managed by the customer. No inference call routes through a shared cloud endpoint. Your data, your models, your network.
- **label:** Seed appliance
- **href:** /seed
- **label:** V0 appliance
- **href:** /appliance
- **label:** Provable by design
- **heading:** Every agent action is cryptographically signed.
- **body:** RVF (the Cognitum attestation primitive) produces a tamper-evident witness chain for every agent decision. Compliance teams get evidence, not just logs — the difference between “we believe the AI did X” and “here is the cryptographic proof that it did.”
- **label:** RVF attestation
- **href:** /security
- **label:** Start where your code lives
- **heading:** No rearchitecture. No model swap.
- **body:** MetaHarness wraps any repository into a local assistant in one command. ruFlo orchestrates across your existing tools via MCP and A2A. ruvLLM runs private inference on your models. Nothing changes in your existing stack unless you choose to change it.
- **label:** MetaHarness
- **href:** /developers
- **label:** ruFlo
- **href:** /os
- **label:** ruvLLM
- **href:** /os
- **label:** Real capability on your stack
- **heading:** Orchestration, private inference, and camera-free sensing — together.
- **body:** ruFlo multi-agent Swarm coordinates complex workflows. ruvLLM delivers on-device inference with self-learning via MicroLoRA. RuView brings RF/Wi-Fi-CSI occupancy and presence sensing to environments where cameras are prohibited. All operating within your network boundary.
- **label:** ruFlo
- **href:** /os
- **label:** ruvLLM
- **href:** /os
- **label:** RuView
- **href:** /ruview
- **label:** RuvStack
- **href:** /ruvstack
- **desc:** The operating layer — the full architecture
- **label:** Solutions
- **href:** /solutions
- **desc:** Vertical-specific solution pages
- **label:** See it in practice
- **href:** /use-cases
- **desc:** The full use-case directory
- **label:** Security
- **href:** /security
- **desc:** Ed25519, OTA, and the RVF model
- **label:** Seed
- **href:** /seed
- **desc:** Sovereign edge appliance
- **label:** Appliance
- **href:** /appliance
- **desc:** V0 enterprise-grade edge
- **label:** Order a Seed
- **href:** /order
- **desc:** Public list price
- **label:** Developers
- **href:** /developers
- **desc:** MetaHarness install & portal
- **label:** Defense
- **href:** /solutions/defense
- **desc:** Disconnected mission AI with attested provenance
- **label:** Financial Services
- **href:** /solutions/financial-services
- **desc:** In-boundary reasoning, attested outputs
- **label:** Silicon Ecosystem
- **href:** /solutions/silicon
- **desc:** Edge-native inference, accelerator-agnostic
- idle
- Please enter a valid business email address.
- error
- loading
```
Enterprise inquiry from ${p||n}

Organization: ${h||"(not provided)"}
Primary vertical: ${g}

Primary use case:
${b||"(none provided)"}
```

- ${j}/sendContactEmail
- **method:** POST
- **Content-Type:** application/json
- (no name)
- **inquiryType:** enterprise
- Failed to send
- ${j}/saveNotifyLead
- **method:** POST
- **Content-Type:** application/json
- **product:** Cognitum Enterprise
- **source:** enterprise
- success
- **source:** enterprise
- Something went wrong. Please try again or email hello@cognitum.one.
- error
- Enterprise AI — Sovereign Agentic Intelligence | Cognitum
- **content:** Production agentic AI for regulated environments. Deployed inside your walls. Provable by design.
- **content:** sovereign ai, enterprise agentic ai, regulated ai, on-premise ai, private inference, rvf attestation, metaharness, edge ai, defense ai, financial services ai, healthcare ai
- **href:** https://cognitum.one/enterprise
- **content:** Enterprise AI — Sovereign Agentic Intelligence | Cognitum
- **content:** Production agentic AI for regulated environments. Deployed inside your walls. Provable by design.
- **content:** https://cognitum.one/enterprise
- **content:** website
- **talkToExpertHref:** #contact
- Enterprise Products
- Sovereign Agentic AI,
- Inside Your Walls.
- Production AI for the world's most demanding, regulated environments. Deployed on your premises or on a Cognitum appliance. Governed by your security posture.
- **href:** #contact
- Talk to an expert
- The architecture
- Perception. Reasoning. Proof.
- One capability spine, mapped to what it delivers in a regulated environment — from sensing at the edge to a cryptographic audit trail regulators can verify.
- Start with MetaHarness
- Local install: never sends code or context outside the environment.
- Clears security review: because MetaHarness never runs user code and leaves the underlying model unchanged, it typically passes regulated-organization security review faster than alternatives.
- One command to start; the full RuvStack when ready.
- Built for regulated verticals
- The hardest environments, first.
- Every vertical below carries the same non-negotiables: data stays inside the boundary, and every decision is provable to an auditor.
- Learn more
- Enterprise concerns, answered
- Four questions every regulated buyer asks.
- RuvStack
- One stack. Every layer, sovereign.
- The full set of components available for enterprise deployment — each running inside your boundary.
- Talk to an expert
- Bring sovereign AI inside your walls.
- Tell us about your environment and your regulated-vertical requirements. A member of our enterprise team will follow up within one business day.
- success
- Got it
- We'll be in touch within one business day. For anything urgent, email
- **href:** mailto:hello@cognitum.one
- hello@cognitum.one
- Your name
- **placeholder:** Jane Smith
- Organization
- **placeholder:** Acme Corp
- Business email
- **placeholder:** you@organization.com
- Primary vertical
- Primary use case
- **placeholder:** What are you trying to deploy, in what environment, and what are the compliance constraints? The more concrete, the better.
- error
- loading
- Sending...
- **Sending...:** Talk to an expert
- loading
- Prefer the general form?
- **to:** /#talk-to-expert
- Talk to us
- . Or email
- **href:** mailto:hello@cognitum.one
- hello@cognitum.one
- directly. See
- **to:** /privacy
- how we handle your data
- Explore the rest of the platform.
- From solution pages to the sovereign appliance you can order today.


## Appendix 19 — /consulting

Source: https://cognitum.one/consulting

> Verbatim strings extracted from the page's JavaScript chunk (`ConsultingPage-s5CCjv5d.js, ImplementationSupport-1lAB1zqt.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

_From bundle chunk `ConsultingPage-s5CCjv5d.js`:_

- https://cognitum.one/cf
- metaharness
- ruflo
- ruvllm
- ruvector
- rvf
- ruview
- second-brain
- seed
- v0
- The engineers who maintain the components, on your problem
- Scoped to a fixed timeline: four-week discovery, then deployment
- Where the answer may be that the stack needs to change
- A named Cognitum-Certified Expert accountable for the outcome
- One codified method — Playbooks, University, Partner OS
- Delivery at scale, in your region, with knowledge transfer built in
- **name:** Discovery
- **duration:** 4 weeks
- **fit:** You have a problem and want to know whether the RuvStack fits it.
- **deliverables:** Working-session workshops with your engineering + product leads
- Technology-fit assessment against your environment
- Integration plan + risk register
- Roadmap with cost + timeline ranges for deployment
- **cta:** Fixed-fee · mutual NDA
- **name:** Deployment
- **duration:** 3 months
- **fit:** You're ready to put the stack into a real part of your environment — for keeps, not as a trial.
- **deliverables:** The wedge lands first: ${d.label} inside your environment, in one command
- ${g.label} retrieval and ${p.label} inference tuned to your domain data
- ${h.label} agent workflows for 2–3 customer-defined use cases
- ${b.label} attestation over every agent action, and the workflows running in your environment at handover
- **cta:** Fixed-fee per scope
- **name:** Production
- **duration:** 12–36 months
- **fit:** The first deployment is live; you want it across the organization.
- **deliverables:** Full RuvStack rollout, on a Seed or V0 fleet where the use case needs one
- On-team training for your engineering staff
- Ongoing SLA-backed support contract
- Joint roadmap with quarterly check-ins
- **cta:** 12–36 month term · SLA-backed
- **value:** metaharness
- **label:** ${d.label} — a local assistant on our codebase
- **value:** orchestration
- **label:** Agent orchestration (${h.label})
- **value:** private_inference
- **label:** Private, on-device inference (${p.label})
- **value:** memory_retrieval
- **label:** Memory + retrieval (${g.label} / ${I.label})
- **value:** attestation
- **label:** Attestation + provenance (${b.label})
- **value:** rf_perception
- **label:** RF / Wi-Fi sensing (${N.label})
- **value:** full_ruvstack
- **label:** The full RuvStack
- **value:** other
- **label:** Something else
- Consulting — Work Directly with the RuvStack Team | Cognitum One
- Discovery, deployment, and production engagements direct with the engineers who build the RuvStack — MetaHarness, ruFlo, ruvLLM, RuVector, RVF, and RuView. For delivery through our certified expert network, see Professional Services.
- idle
- Please enter a valid email address.
- error
- loading
- ${A}/saveNotifyLead
- **method:** POST
- **Content-Type:** application/json
- **product:** Cognitum One Consulting
- **source:** consulting
- Failed to send
```
Consulting inquiry from ${f||n} at ${w||"(no company)"}

Use case: ${k}

Problem statement:
${S||"(none provided)"}
```

- ${A}/sendContactEmail
- **method:** POST
- **Content-Type:** application/json
- (no name)
- **inquiryType:** consulting
- duplicate
- success
- **source:** consulting
- Something went wrong. Please try again or email hello@cognitum.one.
- error
- **name:** Cognitum One Consulting
- **serviceType:** Direct engineering consulting on the RuvStack
- **url:** https://cognitum.one/consulting
- **areaServed:** Worldwide
- **name:** Cognitum
- **url:** https://cognitum.one
- **name:** RuvStack consulting engagements
- **name:** ${t.label} consulting
- **url:** https://cognitum.one${t.href}
- **content:** ruvstack consulting, agentic engineering consulting, metaharness, ruflo orchestration, ruvllm private inference, ruvector, rvf attestation, sovereign ai consulting, edge ai consulting
- **href:** https://cognitum.one/consulting
- **content:** Discovery, deployment, and production engagements direct with the engineers who build the RuvStack — not a referral to a partner.
- **content:** https://cognitum.one/consulting
- **content:** website
- Cognitum One Consulting
- Work directly with the team that
- builds the RuvStack.
- Discovery, deployment, production — on your problem, with the engineers who write
- , and
- . Not a referral. The maintainers.
- Want the stack rolled out at scale, in your region, to one codified method? That is our certified expert network —
- **to:** /services
- Professional Services
- . This page is the other door: a small, senior team, engaging directly, on a fixed timeline.
- **href:** #talk-to-us
- Talk to us
- **href:** #services
- Service tiers
- Headquartered in Oakville, Ontario · Engagements globally · Discovery in 4 weeks
- Two ways to get help. This one is direct.
- Both are consulting on the same stack, and there is no consulting-only edition of it. The difference is who shows up and what they can change.
- You are here
- Consulting, direct
- Professional Services
- The certified network
- **to:** /services
- Go to Professional Services
- What we consult on
- The operating layer between your hardware and autonomy.
- Not generic AI consulting. These are the components we build and maintain, put into your environment, inside your boundary, under your security posture.
- Where it runs
- In your own network, in-VPC, or on a sovereign appliance where the use case needs the stack to run where the data is born —
- or
- . The appliance is a delivery vehicle for the operating layer, not the point of the engagement.
- How we engage
- Three tiers, each with a timeline attached. Choose the one that matches where you are; we can always step up if scope grows.
- Most engagements start here
- About
- Pricing depends on scope. Discovery calls are free — book one below.
- Production-grade, not vapor
- We consult on what we ship.
- The stack in an engagement is the stack the ecosystem already runs. We are not learning it on your budget.
- Estimated
- Discovery call
- Talk to us
- Tell us about your problem. We'll reply within 1 business day with a discovery-call slot or, if we're not the right fit, a referral to someone who is.
- success
- duplicate
- We already have you
- **We already have you:** Got it
- duplicate
- You've already reached out — we'll follow up shortly. If it's urgent, email hello@cognitum.one.
- We'll be in touch within 1 business day. Reply to that email with anything else we should know.
- Your name
- **placeholder:** Jane Smith
- Company
- **placeholder:** Acme Corp
- Work email
- **placeholder:** you@company.com
- Use case
- What are you trying to do?
- **placeholder:** A few sentences on what you're solving, what's not working, and how big the prize is. The more concrete, the better.
- error
- loading
- Sending...
- **Sending...:** Send
- loading
- Or email
- **href:** mailto:hello@cognitum.one
- hello@cognitum.one
- directly. See
- **to:** /privacy
- how we handle your data

_From bundle chunk `ImplementationSupport-1lAB1zqt.js`:_

- https://cognitum.one/cf
- idle
- error
- submitting
- **sourceForm:** implementation-support
- ${y}/submitApplianceLead
- **method:** POST
- **Content-Type:** application/json
- **sourceForm:** implementation-support
- Couldn't submit — try again.
- honeypot
- ${y}/saveNotifyLead
- **method:** POST
- **Content-Type:** application/json
- **product:** V0 Appliance
- **source:** appliance-lead
- **sourceForm:** implementation-support
- success
- **message:** Couldn't submit — try again.
- error
- Implementation Support
- Tell us about your deployment — pilot scale, target devices, timeline. We'll reply within one business day with next steps and an engineering point of contact.
- success
- Request sent.
- We'll reach out to
- shortly. For immediate help, email
- **href:** mailto:support@cognitum.one
- support@cognitum.one
- **placeholder:** Your name
- **placeholder:** work@email.com
- **placeholder:** Company (optional)
- **placeholder:** Tell us about your deployment — fleet size, target devices, timeline…
- error
- Or email
- **href:** mailto:hello@cognitum.one
- hello@cognitum.one
- submitting
- Sending…
- Send request
- We'll only use your email to reply about your deployment.
- Pilot deployments — fleet rollout planning
- Custom firmware & MCP integrations
- OTA strategy, monitoring, observability
- SLA-backed engineering support
- Talk to us
- Implementation Support
- Hands-on help to deploy at scale
- Custom
- pricing
- PILOTS · FLEET · CUSTOM FIRMWARE
- Contact our team


## Appendix 20 — /services

Source: https://cognitum.one/services

> Verbatim strings extracted from the page's JavaScript chunk (`ServicesPage-BIXqKhAb.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- https://cognitum.one/cf
- metaharness
- ruflo
- ruvllm
- ruvector
- rvf
- ruview
- second-brain
- seed
- **step:** Land
- **heading:** Day one: ${i.label}.
- **body:** One command turns a repository — or a blank page — into a branded local AI assistant that stays inside your environment. It never runs your code and leaves your model unchanged, which is why it clears security review in regulated organizations.
- **step:** Prove
- **heading:** Earn the expansion.
- **body:** Score (CI for AI agents), Guard (continuous trust monitoring), and Evolve turn that first assistant into something a compliance team can measure. ${u.label} signs every agent action into a witness chain — provable, not merely logged.
- **step:** Expand
- **heading:** Then the full RuvStack.
- **body:** Orchestration, private inference, retrieval, RF perception, and attestation layer in behind the wedge — configured for your environment by the same named expert who landed it.
- **kicker:** A named expert, not a queue
- **heading:** One Cognitum-Certified Expert. Accountable. Stays with you.
- **body:** Every engagement has a named Cognitum-Certified Expert accountable for the outcome — not a rotating cast of consultants. That person knows your environment, your constraints, and the RuvStack they are putting into it. They stay with you through implementation, knowledge transfer, and the advisory phase that follows.
- **kicker:** A proven, repeatable method
- **heading:** A codified method, not improvised delivery.
- **body:** Playbooks, Cognitum University, and the Partner OS enforce one consulting-firm quality standard across a global network of Agentic Engineers. The method is scoped to run inside your environment on a focused timeline — defined phases and outputs, not an open-ended engagement. Knowledge transfer is built in, not bolted on at the end.
- **kicker:** It keeps getting better
- **heading:** The stack improves after go-live.
- **body:** Initial implementation is the beginning. Ongoing advisory covers agent tuning, new use-case identification, model performance review, and expansion of the RuvStack footprint as your confidence and appetite grow. The named expert continues to be the point of contact.
- **kicker:** A practice fully equipped
- **heading:** Certified experts backed by the full Cognitum enablement system.
- **body:** Every certified Cognitum expert is trained through Cognitum University, participates in the weekly live “Friday Cadence” sessions, and has access to the full enablement library — playbooks, reference architectures, and central delivery support. The practice behind the individual.
- **title:** Reference Intelligence Agents
- **body:** Production-ready, attested agents built for your specific use case — not a demo, a running system.
- **title:** Full RuvStack implementation
- **body:** ${j.label} orchestration, ${N.label} private inference, ${w.label} knowledge retrieval, ${R.label} RF perception where the use case calls for it, and ${u.label} attestation — configured and integrated within your environment.
- **title:** Seed appliance standup
- **body:** Where applicable, a Cognitum ${v.label} sovereign appliance provisioned, enrolled in OTA fleet management, and handed over to your operations team.
- **title:** RVF-attested outputs
- **body:** Every agent action in the engagement's output agents is covered by the RVF witness chain from day one — a traceable audit record for compliance teams.
- **title:** Knowledge transfer
- **body:** Your team understands what was built, why, and how to extend it. Documented runbooks. No black-box handover.
- **name:** Discovery
- **body:** Understand your environment, constraints, compliance requirements, and target use case.
- **name:** Design
- **body:** Define the implementation architecture, RuvStack component selection, RVF attestation scope, and knowledge-transfer plan.
- **name:** Build
- **body:** Implement inside your environment. The wedge lands first: ${y.name} on day one. ${j.label}, ${N.label}, ${w.label}, and ${u.label} are layered in behind it as the architecture progresses.
- **name:** Validate
- **body:** RVF-attested outputs reviewed; agents tested against the target use case; compliance trace generated.
- **name:** Transfer
- **body:** Knowledge transfer to your team. Runbooks, reference architectures, and documented configuration handed over.
- **name:** Ongoing advisory
- **body:** The named owner continues in a lighter-touch advisory role — agent tuning, new use-case identification, model review.
- **title:** Cognitum University
- **body:** The certification and training platform behind every Cognitum expert.
- **title:** Friday Cadence
- **body:** Weekly live training sessions keep certified practitioners current.
- **title:** Playbooks & enablement library
- **body:** Structured reference materials every certified expert draws from.
- **title:** Central delivery support
- **body:** Cognitum's delivery team backs every engagement.
- Initial implementation
- Advisory / ongoing
- Seed appliance deployment
- Not sure — tell me more
- Professional Services — Enterprise RuvStack Integration | Cognitum
- Certified Cognitum experts integrate the RuvStack — MetaHarness, ruFlo, ruvLLM, RuVector, RVF, RuView — into your environment. One named expert accountable for every engagement.
- idle
- Please enter a valid business email address.
- error
- loading
- Professional Services inquiry from ${k||c}
- Organization: ${A||"(not provided)"}
- Primary vertical: ${L}
- Engagement type: ${O}
- Description:
- (none provided)
- ${z}/sendContactEmail
- **method:** POST
- **Content-Type:** application/json
- (no name)
- **inquiryType:** professional_services
- Failed to send
- ${z}/saveNotifyLead
- **method:** POST
- **Content-Type:** application/json
- **product:** Cognitum Professional Services
- **source:** services
- duplicate
- success
- **source:** services
- Something went wrong. Please try again or email hello@cognitum.one.
- error
- **name:** Cognitum Professional Services
- **serviceType:** Enterprise RuvStack integration and consulting
- **url:** https://cognitum.one/services
- **areaServed:** Worldwide
- **name:** Cognitum
- **url:** https://cognitum.one
- **name:** RuvStack integration
- **name:** ${t.label} integration
- **url:** https://cognitum.one${t.href}
- **href:** https://cognitum.one/services
- **content:** https://cognitum.one/services
- **content:** website
- **talkToExpertHref:** #contact
- Cognitum Professional Services
- Enterprise Integration of the
- RuvStack.
- Certified Cognitum experts integrate
- , and
- into your environment — with one named expert accountable for the outcome.
- Land with
- on day one: one command, local, never runs your code. Expand to the full RuvStack as your team is ready. A global network of Agentic Engineers delivers every engagement to one codified method.
- contact
- Talk to an expert
- ruvstack
- See what we integrate
- The wedge
- Land with
- . Expand to the full RuvStack.
- Every engagement has the same shape. We do not open with a twelve-month platform programme. We open with a trust primitive that installs in one command, prove it inside your environment, and earn the rest of the stack from there.
- About
- What gets integrated
- The technology, named.
- An engagement is not generic AI consulting. It integrates specific, shipping components of the RuvStack into your environment — inside your boundary, under your security posture.
- Where the use case needs sovereign hardware, the same engagement stands up a
- appliance and enrols it in OTA fleet management — so the stack runs where the data is born.
- Why an expert-led engagement.
- Four commitments that separate a Cognitum engagement from generic consulting.
- Deliverables
- What an engagement produces.
- Concrete outputs of a standard engagement — running systems in your environment, not slide decks and recommendations.
- The engagement model.
- A structured method with defined phases — from first discovery through the advisory relationship that continues after go-live.
- The engagement follows the RuvStack's own loop —
- — with
- attestation across all of it, so what is built is verifiable end to end.
- The practice behind the individual
- Every expert is backed by a structured enablement system.
- Certification, weekly live training, shared playbooks, and a central delivery team stand behind the named owner on your engagement. You get an individual — supported by the whole practice.
- The same RuvStack, whichever way you buy it.
- Our experts integrate exactly the stack that ships through Enterprise Products and the Marketplace — sovereign, verifiable, edge-native. There is no consulting-only edition. What we build for you is what you can run yourself.
- **to:** /enterprise
- Explore Enterprise Products
- **to:** /marketplace
- Explore the Marketplace
- **aria-labelledby:** services-contact-title
- Talk to an expert
- Start the conversation.
- Tell us about your environment and the outcome you're after. A named Cognitum-Certified Expert will follow up to scope the engagement.
- success
- duplicate
- We already have you
- **We already have you:** Got it
- duplicate
- You've already reached out — we'll follow up shortly. If it's urgent, email hello@cognitum.one.
- We'll be in touch within one business day to scope your engagement.
- Your name
- **placeholder:** Jane Smith
- Organization
- **placeholder:** Acme Corp
- Business email
- **placeholder:** you@company.com
- Primary vertical
- Engagement type
- What are you trying to do?
- **placeholder:** A few sentences on your environment, the use case, and any compliance constraints. The more concrete, the better.
- error
- loading
- Sending...
- **Sending...:** Talk to an expert
- loading
- Or email
- **href:** mailto:hello@cognitum.one
- hello@cognitum.one
- directly. See
- **to:** /privacy
- how we handle your data
- Put the RuvStack in your environment.
- A named Cognitum-Certified Expert. A codified method. One command to start, and the full stack when you are ready.
- contact
- Talk to an expert
- **to:** /#talk-to-expert
- Talk to us


## Appendix 21 — /agentic-engineering

Source: https://cognitum.one/agentic-engineering

> Verbatim strings extracted from the page's JavaScript chunk (`AgenticEngineeringPage-DUcEKmIw.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- https://img.shields.io/github/stars/${n}?style=flat&logo=github&label=&color=22c55e&labelColor=18181b
- /consulting?${new URLSearchParams({utm_source:"agentic_engineering",utm_medium:"ux",utm_campaign:"agentic_engineering",utm_content:n}).toString()}#talk-to-us
- Agentic Engineering
- We build the agents
- that ship the agents.
- Cognitum is the team behind
- ruvnet
- — the open-source author of
- ruflo
- , the agent meta-harness for Claude Code and Codex,
- ruvector
- ruview
- , and the Cognitum Seed. We deploy multi-agent systems with the same engineers who wrote the orchestration primitives the rest of the industry forks from.
- Start the conversation
- **href:** https://github.com/ruvnet
- Explore the OSS portfolio
- **stat:** 65,000+
- **label:** GitHub stars on ruflo
- **href:** https://github.com/ruvnet/ruflo
- **stat:** 60,000+
- **label:** GitHub stars on ruview
- **href:** https://github.com/ruvnet/ruview
- **stat:** 22.2M+
- **label:** ecosystem downloads across rUv projects
- **href:** https://github.com/ruvnet
- **stat:** 100+
- **label:** documented architecture decisions (ADRs)
- The receipts
- Numbers that don't bend in a demo.
- **title:** Multi-agent orchestration
- **tagline:** ruflo — the agent meta-harness
- **detail:** Hierarchical and mesh agent topologies, Raft + Byzantine consensus, swarm patterns. We wrote the framework that 65k+ developers fork.
- **title:** Vector memory + RAG
- **tagline:** ruvector engine
- **detail:** HNSW indexing, RaBitQ quantization, hybrid graph + vector retrieval. The same engine ships embedded on Cognitum Seed.
- **title:** Edge AI inference
- **tagline:** Cognitum Seed + v0 Appliance (RuVector + RuView + RuFlo in one box)
- **detail:** Credit-card-sized Seed for sensors; numbered-edition v0 Appliance as the private fleet core. 100K+ vectors, sub-30ms search, Ed25519-signed writes. Production-grade, deployable today.
- **title:** Spatial intelligence
- **tagline:** ruview WiFi sensing
- **detail:** 17-point pose estimation from WiFi CSI — 92.9% PCK@20 on reference hardware. Camera-free, privacy-by-physics.
- **title:** Federation + zero-trust
- **tagline:** mTLS + Ed25519 witness chains
- **detail:** Cross-installation agent federation with cryptographic provenance. Compliance-mode primitives for SOC2 / HIPAA / GDPR as first-class concerns.
- **title:** Self-learning systems
- **tagline:** SONA + ruvector-brain
- **detail:** Pattern networks that learn from trajectory feedback, EWC++ to prevent catastrophic forgetting, LoRA fine-tuning per-tenant. Memory that gets better.
- What we do
- Six capabilities,
- all production-grade.
- None of this is a research demo. Each capability ships in a real product or in a real open-source release.
- **name:** ruflo
- **repo:** ruvnet/ruflo
- **url:** https://github.com/ruvnet/ruflo
- **tag:** Multi-agent orchestration
- **desc:** Leading open-source agent meta-harness for Claude Code and Codex. 33 plugins, 100+ agents, 12 background workers, 314 MCP tools.
- **name:** ruvector
- **repo:** ruvnet/ruvector
- **url:** https://github.com/ruvnet/ruvector
- **tag:** Vector + memory engine
- **desc:** HNSW + RaBitQ vector index in Rust + WASM. Powers the memory layer of every ruvnet project and ships embedded in Cognitum Seed.
- **name:** ruview
- **repo:** ruvnet/ruview
- **url:** https://github.com/ruvnet/ruview
- **tag:** WiFi spatial sensing
- **desc:** Camera-free pose, vitals, and presence from WiFi CSI signals. Previously known as wifi-densepose.
- **name:** agentic-payments
- **url:** https://www.npmjs.com/package/agentic-payments
- **tag:** Autonomous commerce
- **desc:** Multi-agent payment authorization with cryptographic verification + Byzantine consensus for autonomous AI commerce.
- **name:** agentic-flow
- **repo:** ruvnet/agentic-flow
- **url:** https://github.com/ruvnet/agentic-flow
- **tag:** Workflow primitives
- **desc:** The underlying workflow engine — durable state machines + event-driven triggers used inside ruflo and across the ecosystem.
- **name:** Cognitum Seed
- **label:** Hardware
- **url:** /order
- **tag:** Production hardware
- **desc:** Credit-card-sized AI device shipping the full stack on-prem. 100K+ vector memories, sub-30ms search, Ed25519-signed updates.
- Selected works
- The portfolio is public.
- Read the code.
- Every project below is on GitHub or in a real customer environment. Click through, fork it, run it locally — then talk to us about scale.
- **alt:** ${t.name} GitHub stars
- Who we work with
- Built for teams at scale.
- We engage with engineering teams that ship to production at large scale — Fortune-listed tech, financial services, healthcare, public sector. Most of our work sits under NDA; we'll talk specifics on a call.
- **title:** Platform teams
- **desc:** Adding agentic capabilities to existing data and observability stacks — without ripping out what works.
- **title:** Engineering orgs
- **desc:** Multi-agent code review, refactor, and test-generation pipelines wired into CI/CD.
- **title:** Operations / SRE
- **desc:** Incident triage, runbook automation, alert synthesis at fleet scale.
- **name:** Discovery
- **duration:** 2 weeks
- **fee:** Fixed-fee
- **desc:** Workshops, technical fit assessment, deployment roadmap. Mutual NDA. Most teams use this to decide whether the production engagement is worth scoping.
- **name:** Pilot
- **duration:** 8–12 weeks
- **fee:** Success-gated
- **desc:** Multi-agent pipeline deployment + 2–3 agentic workflows tuned to your environment. Documented outcomes against pre-defined metrics.
- **name:** Production
- **duration:** Multi-quarter
- **fee:** SLA-backed
- **desc:** Full deployment + training + on-call escalation. Federated installs across multi-region or air-gapped environments. Multi-year contract.
- How we engage
- Three tiers. No surprises.
- Duration:
- Pricing:
- 1-business-day response · NDA on request
- Want this in production?
- Tell us what you're building. We'll send back a one-page assessment within a business day — fit, scope, and the fastest path from concept to working pilot.
- Talk to us
- **to:** /consulting
- See full consulting menu
- Or reach us directly at
- hello@cognitum.one
- **name:** Cognitum Agentic Engineering
- **description:** Professional services from the team behind ruvnet — multi-agent orchestration, vector memory, edge AI, and spatial intelligence for engineering teams at scale.
- **name:** Cognitum.One
- **url:** https://cognitum.one
- **url:** https://cognitum.one/agentic-engineering
- Cognitum Agentic Engineering — Professional Services from the Team Behind ruvnet
- **content:** Build with the engineers who wrote ruflo (65k+ stars), ruvector, ruview, and the Cognitum Seed. Multi-agent orchestration, vector memory, edge AI, spatial intelligence — production-grade.
- **content:** agentic engineering, multi-agent orchestration, ruflo, agent meta-harness, Claude Code, Codex, ruvnet, ruvector, ruview, agent framework, professional services, AI consulting, Cognitum
- **href:** https://cognitum.one/agentic-engineering
- **content:** Cognitum Agentic Engineering — From the team behind ruvnet
- **content:** Multi-agent orchestration + vector memory + edge AI + spatial intelligence. The engineers who wrote the framework will deploy it on your stack.
- **content:** https://cognitum.one/agentic-engineering
- **content:** website


## Appendix 22 — /marketplace

Source: https://cognitum.one/marketplace

> Verbatim strings extracted from the page's JavaScript chunk (`MarketplacePage-bKDQVafl.js, MarketplaceLandingRoute-BfNfDkPp.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

_From bundle chunk `MarketplacePage-bKDQVafl.js`:_

- No description published yet.
- Live demo
- Details
- Deploy
- Cog store
- Drop a capability onto
- hardware you already own.
- cogs in the catalogue — sensing, health, safety, building operations and swarm infrastructure. Each is built to run as a bounded workload on your own Seed or v0 appliance, so your data never leaves the device.
- None currently passes both deployment gates: a verified signed release and an approved application blueprint. Deploy is unavailable; the live demos remain available.
- ${o} currently pass both deployment gates: a verified signed release and an approved application blueprint.
- Browse all
- cogs
- Open the live demo store
- /assets/ruflo-proxy-Cza6HMv_.webp
- products
- Sovereign agentic AI — sold and supported direct
- Own the Agent Stack,
- End to End.
- The Cognitum Seed, the v0 Appliance, Cognitum IBO, and SmartphoneKey — sovereign, self-learning agentic AI you own outright. No per-token markup, no cloud lock-in.
- Explore products
- **href:** #talk-to-expert
- Talk to an expert
- **name:** Cognitum Seed
- **kind:** Device
- **alt:** Cognitum Seed — credit-card-sized self-learning smart sensor
- **description:** A credit-card-sized, self-learning smart sensor. Plug it into any USB port and it learns what “normal” looks like — no cloud, no subscription.
- **highlights:** 100K+ on-device vector memories, sub-30 ms search
- Runs offline — no cloud round-trip, no subscription
- 63 REST + MCP APIs, agent-ready out of the box
- **priceTag:** Founding Member
- **href:** /order
- **orderLabel:** Order Seed — $257
- **learnHref:** /seed
- **name:** Cognitum v0 Appliance
- **kind:** Appliance
- **alt:** Cognitum v0 Appliance — RuVector, RuView and RuFlo in one box
- **description:** RuVector, RuView, and RuFlo in one box — the private, always-on core that lives on your network alongside your Seeds and sensors. Numbered limited edition; bundle includes a Seed.
- **highlights:** Sovereign, always-on core for your Seeds & sensors
- Air-gapped at a single site, or clustered across many
- Laser-numbered, signed, and registered to its owner
- **orderLabel:** Coming soon
- **learnHref:** /appliance
- **name:** Cognitum IBO
- **kind:** Business Appliance
- **alt:** Cognitum IBO — Intelligent Business Operating Appliance
- **description:** The Intelligent Business Operating Appliance. Your always-on business partner — CRM, communications, payments, marketing, and more, integrated into one secure, AI-driven appliance.
- **highlights:** CRM, comms, payments, marketing & docs in one box
- Project management + real-time analytics built in
- Enterprise-grade security, powered by AI
- **unit:** one-time
- **recurring:** then $97/mo
- **priceTag:** Full business suite
- **orderLabel:** Coming soon
- **learnHref:** /ibo
- Enter
- comingSoon
- checkout
- Learn more
- Featured products
- Own your stack,
- end to end.
- **checkout:** checkout
- **name:** The First Agentic OS
- **kind:** Agentic Operating System
- **description:** Cognitum Agentic OS turns Windows and macOS into an always-on agentic environment. Six coordinated AI agents, a 19-tool Control Center, desktop automation, self-learning intelligence, and encrypted mesh networking work together without waiting for prompts.
- **tags:** 6 always-on AI agents
- 19-tool Control Center
- Windows + macOS
- Free & open source
- **href:** /os
- **linkLabel:** Explore Agentic OS
- **priceNote:** Free & open source · Windows + macOS
- **name:** ruFlo Proxy
- **kind:** Developer Access
- **alt:** ruFlo Proxy — the Cognitum One developer access logo
- **description:** Out of tokens? Your agents stop mid-build. ruFlo Proxy is a metered monthly subscription that keeps them running with difficulty-routed model access, expanded swarm capacity, and a cost receipt on each call. Ruflo Toolpack is not included.
- **tags:** Free tier — no card
- Difficulty-routed models
- Swarm at scale
- Cost receipt per request
- **href:** /ruflo-proxy
- **linkLabel:** Get ruFlo Proxy
- **priceNote:** Free to start · paid from $${Ee.price}/mo
- **name:** Musica
- **kind:** Creative Audio
- **image:** /media/marketplace/musica-vj-studio.webp
- **alt:** Musica VJ Studio showing its visual bank, Spectral Field canvas, Lyria controls, and sequencer
- **description:** A free app for musicians, producers, and DJs: a live AI DJ and VJ rig. It generates an evolving beat in real time and drives eight audio-reactive Three.js scenes automatically — plus MIDI control and one-click capture.
- **tags:** Live AI DJ
- Three.js VJ visuals
- MIDI + Logitech control
- One-click capture
- **href:** /marketplace/musica
- **linkLabel:** Explore Musica VJ
- **priceNote:** Open source · MIT license
- ruFlo Proxy
- **name:** SmartphoneKey — Intelligent access control
- **kind:** Technology partner solution
- **description:** App-free wallet access, managed credentials, connected entry workflows, and professional deployment—enhanced by Cognitum technology within the SmartphoneKey platform.
- **tags:** App-free wallet access
- Matter-oriented
- Managed credentials
- Cognitum-infused
- **href:** /marketplace/smartphonekey
- **linkLabel:** Explore SmartphoneKey
- **priceNote:** Product details from SmartphoneKey
- **pageSlug:** smartphonekey
- **provider:** smartphonekey
- **channel:** Partner website
- **name:** Cognitum One apps on Amazon
- **kind:** Cognitum One apps
- **description:** Find the current status of Cognitum One apps for Amazon-owned distribution channels. Amazon availability is being confirmed; this page will not send you to an unverified listing.
- **tags:** Amazon channel
- Verified links only
- Availability updates
- **href:** /marketplace/amazon-apps
- **linkLabel:** Explore Amazon apps
- **priceNote:** Availability being confirmed
- **pageSlug:** amazon-apps
- **provider:** amazon
- **channel:** Amazon channel pending confirmation
- **name:** Cognitum One apps on Microsoft
- **kind:** Cognitum One apps
- **description:** Explore Cognitum One apps available through verified Microsoft destinations, with store requirements and availability kept authoritative at the source.
- **tags:** Microsoft Store
- Verified destination
- Windows apps
- **href:** /marketplace/microsoft-apps
- **linkLabel:** Explore Microsoft apps
- **priceNote:** Microsoft Store listing verified
- **pageSlug:** microsoft-apps
- **provider:** microsoft
- **channel:** Microsoft Store
- **action:** marketplace_card
- _blank
- noopener,noreferrer
- Enter
- **action:** marketplace_card
- Software & creative tools
- Build, automate, listen, and
- perform.
- Run an agentic operating system on your desktop, keep developer agents moving through hosted access, or work from an open-source creative surface. Each connects to the wider Cognitum stack while keeping its operating boundary visible.
- Partner product
- Integrate
- around the stack.
- A complementary integration available through its own listing.
- App distribution
- Find Cognitum One apps through
- verified channels.
- Review channel-specific availability and follow only destinations that Cognitum has verified. Store listings remain authoritative for compatibility, pricing, licensing, and installation.
- Use cases
- Our stack, on hardware
- we don’t make.
- Everything above is ours to sell — the Seed, the v0 Appliance and Cognitum IBO are the vehicles we deliver the stack on. These use cases are the marketplace’s other half: the Cognitum intelligence layer running inside equipment built by other companies — 4G routers and PoE switches, cameras and kiosks, delivery robots and elevators. The partner lists the product; the intelligence inside it is ours.
- deployments
- industries
- one intelligence layer
- **to:** /use-cases
- Browse every use case
- The agent stack,
- ready when you are.
- Order direct, talk to an expert, or bring the stack on-premise.
- Explore products
- **href:** #talk-to-expert
- Talk to an expert
- **to:** /enterprise
- Deploy on-premise instead
- **name:** Cognitum Marketplace — Sovereign Agentic AI
- **description:** Cognitum hardware, agentic software, developer access, creative tools, and partner products — including Agentic OS, Seed, v0, IBO, Musica, and SmartphoneKey.
- **url:** https://cognitum.one/marketplace
- **name:** The First Agentic OS
- **applicationCategory:** UtilitiesApplication
- **operatingSystem:** Windows, macOS
- **description:** The first Agentic OS for Windows and macOS, with six always-on AI agents, a 19-tool Control Center, desktop automation, self-learning intelligence, and encrypted mesh networking.
- **url:** https://cognitum.one/os
- **priceCurrency:** USD
- **availability:** https://schema.org/InStock
- **name:** Musica
- **applicationCategory:** MultimediaApplication
- **operatingSystem:** Web, macOS, Windows, Linux
- **description:** Open-source structure-first audio separation engine and live VJ studio with Rust DSP, Three.js visuals, MIDI control, capture, and optional Meta-LLM direction.
- **url:** https://cognitum.one/marketplace/musica
- **image:** https://cognitum.one/media/marketplace/musica-vj-studio.webp
- **priceCurrency:** USD
- **availability:** https://schema.org/InStock
- **name:** Cognitum Seed
- **description:** Credit-card-sized self-learning smart sensor. 100K+ on-device vector memories, sub-30ms search, runs offline.
- **url:** https://cognitum.one/seed
- **priceCurrency:** USD
- **url:** https://cognitum.one/order
- **availability:** https://schema.org/InStock
- **name:** Cognitum v0 Appliance
- **description:** RuVector, RuView and RuFlo in one box — the sovereign, always-on core for your Seeds and sensors. Numbered limited edition.
- **url:** https://cognitum.one/appliance
- **priceCurrency:** USD
- **url:** https://cognitum.one/order?product=v0
- **availability:** https://schema.org/PreOrder
- **name:** Cognitum IBO — Intelligent Business Operating Appliance
- **description:** The always-on, AI-driven business appliance — CRM, communications, payments, marketing, project management, analytics and security in one box.
- **url:** https://cognitum.one/ibo
- Marketplace — Sovereign Agentic AI | Cognitum
- **content:** Explore Cognitum hardware, agentic software, developer access, and creative tools — including The First Agentic OS, Seed, v0, IBO, Musica, and SmartphoneKey.
- **href:** https://cognitum.one/marketplace
- **content:** Marketplace — Sovereign Agentic AI | Cognitum
- **content:** Explore the Cognitum stack end to end: The First Agentic OS, sovereign hardware, developer access, and open-source creative tools.
- **content:** https://cognitum.one/marketplace
- **content:** website

_From bundle chunk `MarketplaceLandingRoute-BfNfDkPp.js`:_

- https://cognitum.one
- available
- **action:** landing_view
- **action:** unavailable_exposure
- ${u}/marketplace/${t.slug}
- **name:** Marketplace
- **item:** ${u}/marketplace
- **content:** website
- **content:** ${u}${t.seo.image}
- **content:** summary_large_image
- **to:** /marketplace
- Marketplace
- **aria-current:** page
- **action:** primary_cta
- (opens in a new tab)
- ${i.label} is not currently available
- **action:** secondary_cta
- brand
- Who it is for
- A clearer path from discovery to action
- How to get it
- **aria-labelledby:** important-details
- Important details
- The complete SmartphoneKey offering
- Access control built around the people who use and operate it
- How the technologies work together
- SmartphoneKey delivers the platform. Cognitum strengthens the intelligence inside.
- The result is one partner solution with clear responsibilities—not two disconnected products and not two separate sales paths.
- Built for access professionals
- A stronger offer for every delivery role
- From property to operation
- How a SmartphoneKey deployment comes together
- **action:** primary_cta
- Visit SmartphoneKey
- (opens in a new tab)
- Choose your next step
- **action:** primary_cta
- (opens in a new tab)
- **to:** /marketplace
- Return to marketplace
- **smartphonekey:** smartphonekey.com
- www.smartphonekey.com
- **amazon:** amazon.com
- www.amazon.com
- apps.amazon.com
- aws.amazon.com
- **microsoft:** apps.microsoft.com
- id is required
- channel is required
- owner is required
- available
- available destinations require a URL
- available destinations require verifiedAt
- verifiedAt must be an ISO calendar date
- https:
- destination URL must use HTTPS
- destination host is not approved for ${t.provider}
- /s
- search-result URLs are not canonical destinations
- amazon
- available
- available Amazon destinations require a canonical listing path
- microsoft
- Microsoft Store destinations require a canonical product path
- destination URL is malformed
- **slug:** smartphonekey
- **title:** Smarter access, delivered through SmartphoneKey
- **eyebrow:** SmartphoneKey · infused with Cognitum technology
- **summary:** SmartphoneKey combines app-free keyless entry with Cognitum's intelligence layer to help access-control professionals deploy, operate, and evolve connected entry experiences.
- **audience:** For smart-home integrators, facility managers, security companies, distributors, intercom providers, and property operators that need secure access without adding another visitor app.
- **relationship:** Partner
- **title:** App-free wallet access
- **description:** SmartphoneKey uses NFC credentials in supported Apple and Google wallets, giving residents, staff, and guests a familiar way to enter without installing a dedicated access app.
- **title:** Managed and temporary credentials
- **description:** Administrators can manage permissions centrally and issue temporary access for guests, contractors, tenants, and changing operational teams.
- **title:** Connected entry workflows
- **description:** Matter-oriented integration, QR-based intercom calling, and ONVIF-compatible video support connect entry, communication, and monitoring workflows.
- **title:** Cognitum intelligence inside
- **description:** Cognitum infuses the platform with an intelligent technology layer designed to help SmartphoneKey turn connected access signals and workflows into more adaptive, manageable operations.
- **title:** Flexible property deployment
- **description:** Support compatible electric locks, built-in LTE, and centralized multi-site administration across residential, commercial, remote, and temporary access environments.
- **title:** Professional and white-label delivery
- **description:** SmartphoneKey supports integrators, facilities, security teams, intercom specialists, and distributors—including branded deployment options managed directly through SmartphoneKey.
- **guidance:** Explore SmartphoneKey's current solutions, features, and supported deployment scenarios.
- Book a demo or contact SmartphoneKey directly for product fit, compatibility, pricing, installation, and white-label options.
- **qualifications:** SmartphoneKey owns and delivers the customer-facing access platform; Cognitum contributes technology within the partner solution.
- Current compatibility, security, wallet, Matter, pricing, installation, and availability details are confirmed directly by SmartphoneKey.
- **alt:** SmartphoneKey
- **presentation:** brand
- **provider:** smartphonekey
- **channel:** Partner website
- **label:** Explore SmartphoneKey
- **url:** https://smartphonekey.com/
- **status:** available
- **verifiedAt:** 2026-08-05
- **owner:** Partnerships
- **title:** SmartphoneKey Access, Infused with Cognitum Technology
- **description:** See how SmartphoneKey combines app-free keyless access, connected entry services, and Cognitum's embedded intelligence technology.
- **image:** /og-image.png
- **introduction:** SmartphoneKey is a professional access-control platform for properties that want the convenience of mobile credentials without forcing every resident, employee, contractor, or visitor to download another app. Its reader, administration, connectivity, intercom, and video capabilities create the operating foundation; Cognitum adds an intelligence layer that helps connected access workflows become more contextual, adaptive, and manageable.
- **title:** Apple and Google Wallet access
- **description:** Issue supported NFC credentials into the mobile wallets people already use, enabling tap-to-enter access without a dedicated visitor app.
- **title:** Temporary keys and permissions
- **description:** Give guests, contractors, staff, or tenants time-appropriate access while administrators retain centralized control of credentials and permissions.
- **title:** QR intercom for visitors
- **description:** Let a visitor scan a QR code in a browser, reach the appropriate resident or contact, and request entry without installing software.
- **title:** Multi-site administration
- **description:** Manage doors, users, and access workflows across residential, commercial, shared, or distributed properties from one operational platform.
- **title:** Flexible installation
- **description:** Support compatible electric locks, Matter-oriented smart-device integration, and built-in LTE for locations where Wi-Fi or wired connectivity is impractical.
- **title:** Video and white-label options
- **description:** Connect compatible ONVIF video workflows and deliver SmartphoneKey as a branded solution for qualified integrators and channel partners.
- **label:** Experience layer
- **title:** SmartphoneKey handles access
- **description:** The SmartphoneKey platform owns the user-facing access experience and professional delivery model.
- Guest, tenant, and staff access
- Admin, QR intercom, LTE, and video workflows
- **label:** Intelligence layer
- **title:** Cognitum adds operational intelligence
- **description:** Cognitum technology is infused into the platform to help connected access workflows use context and automation more effectively.
- Support adaptive operational responses
- Create a foundation for governed automation
- **label:** Delivery layer
- **title:** Professionals deploy the solution
- **description:** Integrators, facilities teams, security providers, and intercom specialists configure the right experience for each property.
- Single-site and multi-property operations
- Partner-branded and white-label programs
- **title:** Smart-home integrators
- **description:** Add app-free access, wallet credentials, Matter-oriented connectivity, and white-label options to a professional services portfolio.
- **title:** Facility and property teams
- **description:** Coordinate access for employees, tenants, contractors, visitors, and multiple locations through a unified administrative workflow.
- **title:** Security companies
- **description:** Bring credentials, connected entry, compatible video, and operational intelligence into a more cohesive access-control offering.
- **title:** Intercom providers
- **description:** Combine browser-based QR calling and entry workflows while reducing the need for separate visitor apps and complex wiring.
- **title:** Define the access environment
- **description:** SmartphoneKey reviews the doors, lock hardware, users, connectivity, sites, and operational requirements for the property.
- **title:** Configure the solution
- **description:** Readers, credentials, administrative permissions, integrations, and any partner branding are aligned to the deployment.
- **title:** Install and enable users
- **description:** The professional delivery team installs the system and enables supported wallet credentials, temporary access, and visitor workflows.
- **title:** Operate and evolve
- **description:** SmartphoneKey manages the access experience while the Cognitum-infused intelligence layer supports increasingly contextual and adaptive operations.
- **closingTitle:** Bring intelligent, app-free access to your next property
- **closingDescription:** SmartphoneKey owns product evaluation, compatibility, demos, pricing, installation, support, and white-label program discussions. Continue to SmartphoneKey to plan the right deployment.
- **slug:** amazon-apps
- **title:** Cognitum One apps on Amazon
- **eyebrow:** Distribution channel
- **summary:** Find verified Cognitum One apps distributed through an Amazon-owned channel.
- **audience:** For customers who prefer to discover and obtain software through their established Amazon procurement or app-distribution workflow.
- **relationship:** Cognitum One apps
- **title:** Verified listings only
- **description:** An app appears here only after its exact listing, publisher identity, platform, and canonical URL are confirmed.
- **title:** Clear channel labels
- **description:** Amazon Appstore, AWS Marketplace, and other Amazon surfaces are named separately rather than treated as interchangeable.
- **title:** Provider-authoritative details
- **description:** The external listing remains authoritative for compatibility, pricing, licensing, installation, and availability.
- **guidance:** Amazon availability is being confirmed.
- Return to the marketplace or contact Cognitum while the intended channel and publisher destination are verified.
- **qualifications:** No canonical Cognitum-owned Amazon publisher or collection URL is currently verified.
- A generic Amazon search page is not used as a substitute for a product listing.
- **alt:** Cognitum One app distribution landing page
- **unavailableMessage:** Amazon availability is being confirmed
- **provider:** amazon
- **channel:** Amazon channel pending confirmation
- **label:** View Cognitum apps on Amazon
- **status:** unavailable
- **owner:** Product
- **label:** Contact Cognitum
- **href:** /#talk-to-expert
- **title:** Cognitum One Apps on Amazon | Cognitum
- **description:** Check the verification status of Cognitum One app availability through Amazon distribution channels.
- **image:** /og-image.png
- **slug:** microsoft-apps
- **title:** Cognitum One apps on Microsoft
- **eyebrow:** Microsoft Store distribution
- **summary:** Get the verified Cognitum app from Microsoft Store and use the store listing for current requirements and availability.
- **audience:** For Windows users and organizations that obtain apps through Microsoft Store.
- **relationship:** Cognitum One apps
- **title:** Verified destination
- **description:** The Cognitum Microsoft Store destination is bound to product ID 9MXQV5069LS0.
- **title:** Direct store handoff
- **description:** Continue to the canonical Microsoft listing without passing through search results or an unverified intermediary.
- **title:** Current requirements
- **description:** Use Microsoft Store as the authoritative source for compatibility, licensing, pricing, reviews, and availability.
- **guidance:** Open the verified Microsoft Store listing.
- Review the current system requirements and installation guidance before getting the app.
- **qualifications:** Microsoft Store availability does not imply availability in Azure Marketplace, AppSource, or the Microsoft commercial marketplace.
- Store details can change independently of this page.
- **alt:** Cognitum One apps on Microsoft Store
- **provider:** microsoft
- **channel:** Microsoft Store
- **label:** Get Cognitum from Microsoft Store
- **url:** https://apps.microsoft.com/detail/9mxqv5069ls0?hl=en-US&gl=CA
- **status:** available
- **verifiedAt:** 2026-08-05
- **owner:** Product
- **appId:** 9MXQV5069LS0
- **title:** Cognitum One Apps on Microsoft Store | Cognitum
- **description:** Get Cognitum from its verified Microsoft Store listing and review current Windows requirements and availability.
- **image:** /og-image.png
- Invalid ${t.slug} destination: ${i.join(", ")}
- **to:** /marketplace


## Appendix 23 — /marketplace (cog detail modal)

Source: https://cognitum.one/marketplace

> Verbatim strings extracted from the page's JavaScript chunk (`CogDetailModal-r6fqph4S.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- **:** _(string of 61635 characters omitted here; see raw extract)_
- scripts/generate-cog-blueprints.mjs
- **:** _(string of 63013 characters omitted here; see raw extract)_
- **adversarial:** sha256:c73b0e2ace1a8a36afaf0f2d789ed637812ece9772bfd37d2aad05bf1f8e57db
- air-quality-index
- **air-quality-index:** sha256:fc31ab084257082cfdf5f5256aebfbad9c698052a013091934fac5e0bb197b4b
- anomaly-attractor
- **anomaly-attractor:** sha256:91ac9172c9d573beb9976a76ce13181069f38de1782b83f9314edde825b93a80
- anomaly-detect
- **anomaly-detect:** sha256:1e54d94bb09b9f3e08cd7bc27e3d56a5a36e899e18a4e3963ca080e8842e6a69
- audit-logger
- **audit-logger:** sha256:f2172bf3d221c9da3a931cbe270e7b3bf8ad99c6f78ca2985a78f80fbdecc885
- baby-cry
- **baby-cry:** sha256:10241b0ea2950ef78dc2512af70835a966f22ab588bdfecf1edaa4d6e1c6a3c0
- beehive-monitor
- **beehive-monitor:** sha256:fe48bc3730495112aadb7a9b89b8ca367e72482e34eb5fe2752cf663bb514f71
- behavioral-profiler
- **behavioral-profiler:** sha256:c3e5f2740d00c340c127b030dbd117ea48e21ad3f3c623c346ba5ebb9e0860ce
- breathing-sync
- **breathing-sync:** sha256:8e00e81726161eacd862330de458c316ca7a26a8689c9403f07ee70f15ea20f6
- cardiac-arrhythmia
- **cardiac-arrhythmia:** sha256:fafeb32bf2f00cc02fa73e089368ad414c04012e168b8d9174311a1ee67201c2
- clean-room
- **clean-room:** sha256:368b369e3a711a7c0a77b3737d9fa3af72ae5f7c3c334cebbcaf59d594d7b4b4
- cloud-inference
- **cloud-inference:** sha256:31decbc54c234f46e3ceeaaebd44d180c68acfc3449b964085ed7108fae78150
- cognitive-pipeline
- **cognitive-pipeline:** sha256:12ed253082cb269df7dc5f59263ca40973a397c1f477d1d69918dad7dc8a80e7
- **coherence:** sha256:483990df868f51b5b8663fd7cd977f1f234f0dd0bcd94b50c8c16fd6204c6530
- coherence-gate
- **coherence-gate:** sha256:467c4612d813248c656a8b73726f0b66e99a251e449d0af43894a517a457ecfd
- confined-space
- **confined-space:** sha256:fb7bbce9f71917a94f89e33ff0bac0f58e38c25e8a507653e52f8d5e686920b2
- cough-detect
- **cough-detect:** sha256:92f6241e8a54f7348a1abd4b1c1c97c039071ab9d2bf2087ca6e66240e8c661c
- customer-flow
- **customer-flow:** sha256:96d4624ab2ceb37ce9af2719c81e538fc5c2a2a3eaf459148fdbc4387a525208
- dream-stage
- **dream-stage:** sha256:2361fc07dc49867287712804170ff4fb6604be93659d6eee0bb3dd8edc1c8a6c
- dtw-gesture-learn
- **dtw-gesture-learn:** sha256:84a51fbab5389257ce5e5341cfa1604c8385754cfe667faa24482500d2500362
- dwell-heatmap
- **dwell-heatmap:** sha256:04632470bfe62df50bc779eedcdc3a8d4d17739e468ab5f496fe02970ba9773b
- elevator-count
- **elevator-count:** sha256:7058e4bbce64538e5b37c34c04e8a618ff7362bd6efbc6a3ef16e8bb4c648e1b
- emotion-detect
- **emotion-detect:** sha256:996f2f75ccd4460206ab1e529906687042e93616e9d723b0c71ef7ba6e79628c
- energy-audit
- **energy-audit:** sha256:c0e20c93afcc910011b11b8d3af7bea3c094f50d81848513dbd64baa2fd1f305
- energy-harvester
- **energy-harvester:** sha256:145d60a0332451fb5c5f7573c09fa8b9dbf4d50646e39bb64f5d077bbae9801a
- ewc-lifelong
- **ewc-lifelong:** sha256:af184312c404b477a6788e95e704b24e3eb76da3837bdb1aa171c4370e4b90f7
- fall-detect
- **fall-detect:** sha256:f726d1d2353b1d81e89051a12dbc52f39b418f901409030212a1fb412e2f7b9a
- federated-learning
- **federated-learning:** sha256:0a2c88af5bdd747c2605f2e7ea2cfaad4653cbc99dc0e973024673c8d6808372
- flash-attention
- **flash-attention:** sha256:79b6ee5c5b9bdc63723ef247e4362cf37332078214f72eee5fdacdf8751e0f0d
- fleet-auth
- **fleet-auth:** sha256:abea2720ade862bfe7f2aa4cffd22b6cff468884d10e205958aedd4ed6f8936a
- forklift-proximity
- **forklift-proximity:** sha256:d03d47bd59953fc7d9a1b3c964d253ea1e1baccd39e11ff592f9a43b188e8bf6
- frost-warning
- **frost-warning:** sha256:1275fcb32aa77b59ff61b6274057a04a3984511791355cc1eded8365e9b80df0
- gait-analysis
- **gait-analysis:** sha256:412a22473c955697a337084f168e4dfc195b92b72fe65bbf24688f481738486e
- **gesture:** sha256:8ab6f84b751ed93b7a25e178e42aab0fb635b0f04abfc301afd85d4c1ad63f8b
- gesture-language
- **gesture-language:** sha256:4930ab365f60ecb09493f8309283ad9aa46eff7030eef8eb9831b913b1251e82
- ghost-hunter
- **ghost-hunter:** sha256:3feee7750acbb2358466f0edd60d40f4caff576b7e2145603928beb253d891c7
- glass-break
- **glass-break:** sha256:1df01a0cdf39d79459539994afc9403c7edd2be231a4f4a246f3930d9caa30d9
- goap-autonomy
- **goap-autonomy:** sha256:aa8706abc0fb9c083b8fd215cdd8a5409ea614ca12fc3f94bb28f5d4baa2c29e
- gunshot-detect
- **gunshot-detect:** sha256:39791ba19920828cf8bc681e2406283478f7bd397be4727f840b83ddbc89ed95
- happiness-score
- **happiness-score:** sha256:79329116de1830ef4e591d8022da2b683d7af99289806760e1e6f52f8d7d8156
- health-monitor
- **health-monitor:** sha256:45e60cdf21296ebc8c66de90ff940e0f10692795827cf358a112a54a9b58f8e2
- hvac-presence
- **hvac-presence:** sha256:952359f9bb082cfbf74a04939fc5d28adaabe9b81ea0e992161b194bb14d84d9
- hyperbolic-space
- **hyperbolic-space:** sha256:1f8175e768feda572ee1ec75a7935dcb6e53147a51db6ce72676c2fa9f616d68
- interference-search
- **interference-search:** sha256:f2087b29d6df83b66909c194d658bc0c353c7f9b84e4fc814c186c3e2cd65836
- **intrusion:** sha256:2c7f4664dc885ca13560393ce43ea3ce802a971319a7a05e713d8132c16cb3db
- intrusion-detect-ml
- **intrusion-detect-ml:** sha256:0d52f20230bc13e7e109c06008af8c822869569fb273f68e090eaa89feea525b
- lighting-zones
- **lighting-zones:** sha256:9ccd9bddd86f63c96369ef78b71f7e632633fe0cfbeba010ef0bd91ceaa88d0b
- livestock-monitor
- **livestock-monitor:** sha256:3fb92569b4a9204973400f0355e6fa428d393843c575121486f8efa78a147778
- **loitering:** sha256:135bc005f648755831350adfbacd41725efb2cf2f198f880e31f0f5ab2547925
- meeting-room
- **meeting-room:** sha256:3e1399179fbbead4290ab6e4fdbd7c442c434d29677f4a32de9880af4f246dbc
- meta-adapt
- **meta-adapt:** sha256:211ba55fd5b878fd26ac3719c8c4277f8dd69921d0422cd01d4c844a3ef0e174
- micro-hnsw
- **micro-hnsw:** sha256:79573b14ff58d4624fbcc45899b3e3cc222251241cd917e9bb7d3cf19f77034a
- music-conductor
- **music-conductor:** sha256:74d58a8bdd1253c5b8825eaf73458bd3c2a2e88f327fe9e760e2841a8a426e60
- network-firewall
- **network-firewall:** sha256:af8a2229fd72635bdc0a2ee539dd8d44b4125fd72bc23f7c48466f2993de37b8
- neural-trader
- **neural-trader:** sha256:cdcc7fd0344c02a64a6dcf9b5acf9d2d92c8cd55d9c964ff52b7580a89074eed
- occupancy-zones
- **occupancy-zones:** sha256:5b9e698803ec5cebf3ffefe811716eb65961df19a8f3a1f8764e0c08c849457d
- optimal-transport
- **optimal-transport:** sha256:60ac9e449ca791a928b53ebd2fbb49136b9a0aeee1d613c11bbb85aa83392698
- package-detect
- **package-detect:** sha256:084faa2a246e810b398022b4c61e4ec5d77eae62a6674a4881726823ffb08bb1
- pagerank-influence
- **pagerank-influence:** sha256:bf658f8949e0de8302fa4276bc6ed32e611b74317a55eac06e84f8a3a5ff828c
- panic-motion
- **panic-motion:** sha256:8ff2ffb51bf8ee7737d1b5c1d70f7fafd8d8faeb1b6e7f799069e716f8029242
- parking-occupancy
- **parking-occupancy:** sha256:a97bd7def65ab470f5eba63f46034ad0454cf47a444b56d26988e144837dcdca
- pattern-sequence
- **pattern-sequence:** sha256:eb03a481c85469d5ea4b9a16b5dbdf13e06324a060b34251e5f757e5d42a74e5
- perimeter-breach
- **perimeter-breach:** sha256:4c7302376e67a686e75f1f126ce0a17d739fe3d522a463f2464cc3dabf1dcc1c
- person-matching
- **person-matching:** sha256:f94950bfa6e6d91063809d57e417828c6a450a95f2d45525609f7992f3c7d029
- plant-growth
- **plant-growth:** sha256:9508a0ca077247f519a539cd6919d0842bcbbb625c9e138f8c7a51481fb4b81f
- ppe-compliance
- **ppe-compliance:** sha256:44683f94b2f5c1e1eb81aa9004a486f6a73e777b3a1cf50c87e9e5cc84f27c24
- predictive-maintenance
- **predictive-maintenance:** sha256:278375406807db7b7d0e317eafd0b5522748e86989e9e264c30f2a3a5fb082fd
- **presence:** sha256:12c3595839835414224eaebb6c8a3a518f9325750544a19a04c534837164985c
- presence-field
- **presence-field:** sha256:d127b40f382d15f308ab67a623cab2d45b957de06d9bd4cd12bd7212a8458fab
- prompt-shield
- **prompt-shield:** sha256:b23610fdf45540e5bc60b3a8e86c796ce19e6df74dc81debca7849e9cd498458
- psycho-symbolic
- **psycho-symbolic:** sha256:bf637410f8d8000627967cd16e63f2a9dd1ce622b5bb244d794d25cce4c4b84c
- quantum-coherence
- **quantum-coherence:** sha256:b505f149d7518bda375a68fbf6fcf4a97a9e2d2da821bd0914276a950a2a756f
- queue-length
- **queue-length:** sha256:3730d72dea28a19e006dc99f9ce326605db51b6ec86f8139b87440f4055c11ed
- rag-local
- **rag-local:** sha256:c7101cf8b8ce2037f7c9a732bcb3b9492375e85f86257283e20b7cf1e558ddac
- rain-detect
- **rain-detect:** sha256:432c0488db93a9437440acc4746ba267d8477fd10a08ed770802a93612ef1b10
- respiratory-distress
- **respiratory-distress:** sha256:e9a0eee26d66c8c54e997f61778ac260415274baa80a5be8e15249f6ac3ab066
- ruview-densepose
- **ruview-densepose:** sha256:eda9f9c2b9c4e8fc5b49405dfd08ef7102f85c2f907d7f0422c241c4ff51dfa6
- seizure-detect
- **seizure-detect:** sha256:8f3c389a7e345a8498443b9f358845ec4bd23bf0346662a008678df7f98f6aa1
- **self-healing-mesh:** sha256:720ef375c752f523056a33c9cd1348ad1a5d97db53aafc14bfb33b53adb9bf0b
- shelf-engagement
- **shelf-engagement:** sha256:1dc620990a8356855265aa2172d982c7370cb3c1ff75ff04263d92b98ded35b6
- sleep-apnea
- **sleep-apnea:** sha256:2731c576f1592b108de4045a2adc148f6a38f82f5f30f6d788cec150c404e758
- slip-fall-zone
- **slip-fall-zone:** sha256:4607429aa52b3a5e5a848a06f82ff6b9591365bfdb7f0ff0ba7ad72f320b9d55
- smoke-fire
- **smoke-fire:** sha256:1a0639ddd3414a56876b7ae10b6a67b76e1a0fc3c601f4b4f1ab7ca63e4ce9d4
- snore-monitor
- **snore-monitor:** sha256:d64b67d6b7efa29292d1850cf43fc46a657d35c35edb7c44c73fdc80bc13886d
- sound-classifier
- **sound-classifier:** sha256:ff61a1b8ddb3308f35fee6d9aa45ec98946538cc3af1a990bfbc4e6e77fa41f5
- sparse-recovery
- **sparse-recovery:** sha256:d69fedd39dc41bdcdef0b19143bbda33651dd3e0e45cf6248a438165ffcecb15
- spiking-tracker
- **spiking-tracker:** sha256:7e0e7a7fc7ec4f5971e151e44bb1b2b44d0b29e1bafd9eefea62cca0c1ef53c0
- structural-vibration
- **structural-vibration:** sha256:cddb98dbc273516f7ac5eb0805e2e0936af0b9ff118d613ce183d3dbdffbbf10
- swarm-backup-restore
- **swarm-backup-restore:** sha256:a64b1cc96617953b979e515894fdcff9e7d59dc3ced2701a285b0feb743fa5c6
- swarm-cluster-monitor
- **swarm-cluster-monitor:** sha256:f0380ca08893601dde43b99da4f452624ec680e2c3085adaf4dac790c8f80817
- swarm-consensus
- **swarm-consensus:** sha256:c56e4ac0cc9b2af1dbc258cafbded4678c6a60f6a4493065b64a35f37c00b664
- swarm-delta-sync
- **swarm-delta-sync:** sha256:359e0ca70c0332a3e4b1fbdabb92badf910607bf052889e04ff55c6df25725c9
- swarm-deploy
- **swarm-deploy:** sha256:5efd578880342aa1a4d525018e107f4bf47b25df188c16ff70eb6021a6401115
- swarm-distributed-store
- **swarm-distributed-store:** sha256:226a52c57c12fdd0706250a9cdfc55f320fe814b3364cdcf0634615e8268b6ee
- swarm-edge-orchestrator
- **swarm-edge-orchestrator:** sha256:5897891b5338229d62127f41eefd4d75da5960828255eb722272e7220de5a80d
- swarm-load-balancer
- **swarm-load-balancer:** sha256:d2872a23571f66746746d50636508534a1a06b20a6eb4e691a69521c738c894a
- swarm-mesh-manager
- **swarm-mesh-manager:** sha256:61ea60127e46fba5256ac2ba90fc5ecdfca2167ead22d303568247688101dd09
- swarm-mqtt-bridge
- **swarm-mqtt-bridge:** sha256:4f5e8f65675153b5eaf20f5f0ebeb723143da32b6db757a59483366ebb5c2b24
- swarm-witness-federation
- **swarm-witness-federation:** sha256:07299f1e33a7494ee2eec1158f0bb0e314884f9a8333fef29446b16780924185
- **table-turnover:** sha256:e6c2842f593688894750692c879431b0d9cdc83dab7ea73b45d847fd8287f8f2
- **tailgating:** sha256:dc6c155eccdb9b967429007e7bc9c9fbf460a8c85183fd6592ac804d08c82773
- **tailscale:** sha256:2b9f28c4423df9c3a55fa4b70f97c3f16055298c7bfe8102e73db7b2621cd727
- temporal-compress
- **temporal-compress:** sha256:7a6fd15cda3e8a230d22c5ee5b47f18d5ceb003ce8865a82067a3f07cb2e46ae
- temporal-logic
- **temporal-logic:** sha256:06641274d90e1519d3402a1d184e522485ed0c3a4c7712282341f7aee5084bb2
- time-crystal
- **time-crystal:** sha256:6711e8071c5ff4d4aefaec8e93b8266707811f6ce0d9ee82226ea79cac1ec3c4
- time-series-forecast
- **time-series-forecast:** sha256:218ea1f71c9eef99ade5ec8966ae846fe36ee3411cc849c422cb092ddbab11bb
- vital-trend
- **vital-trend:** sha256:254518ae5e59fc77da29ab309a1fe35c2e06db39ef37dc3970139a73f575313a
- water-leak
- **water-leak:** sha256:4f34a4edca558c285b15fe6e72da3531255a859696281ae98c2eb406981fffe7
- weapon-detect
- **weapon-detect:** sha256:36595329eecff173246ba7cc3e0eae887d3c00a8bf1f5920568a2b7d9081d68d
- BlueprintReferenceError
- not a blueprint digest: ${JSON.stringify(a)}. An instance is created from an immutable digest, never a version, id or path — a mutable reference would let the baseline change underneath a running tenant.
- no blueprint ${a} for cog "${e}"
- cog "${e}" is classified "${t.kind}", not application_blueprint. ADR-115 §1: only an application_blueprint produces tenant instances or appears in Cog Studio.
- **reason:** malformed-digest
- **detail:** Not a sha256 digest: ${a}
- **detail:** No release with digest ${a}
- **reason:** invalid-withdrawal
- **detail:** Committed release withdrawal ledger is absent or internally inconsistent
- **reason:** cog-mismatch
- **detail:** Digest belongs to ${s.cogId}, not ${e}
- **reason:** invalid-withdrawal
- **detail:** Release ${a} has ambiguous withdrawal authority
- cognitum.cog.release-withdrawal.v1
- ed25519
- withdrawn
- revoked
- **reason:** invalid-withdrawal
- **detail:** Release ${a} has an invalid withdrawal binding
- **reason:** withdrawn
- **detail:** Release ${a} is ${r.action} (${r.reasonCode})
- **reason:** isolation-not-passed
- **detail:** Release ${a} has no passing tenant-isolation evidence
- **reason:** artifact-digest-mismatch
- **detail:** Release ${a} does not bind the artifact digest selected for deployment
- **reason:** blueprint-not-instantiable
- **detail:** Release ${a} does not bind an immutable application_blueprint for ${s.cogId}
- **reason:** expired
- **detail:** Release ${a} has an invalid or expired provenance lifetime
- available
- **detail:** Release lifecycle is ${s.lifecycle??"unset"}, not available
- **reason:** ok
- bundle
- image
- job-image
- edge-binary
- neural-trader
- sleep-apnea
- intrusion
- energy-audit
- **reason:** no-backend
- **label:** Demo only — no backend yet
- blueprint-not-instantiable
- **reason:** available
- **label:** Deploy ${t.version}
- **href:** /dashboard/cogs?cog=${encodeURIComponent(e.id)}&release=${encodeURIComponent(t.releaseDigest)}
- **reason:** no-approved-blueprint
- **label:** Not yet deployable — no approved application blueprint
- **reason:** no-signed-release
- **label:** Not yet released — no signed release record
- https://seed.cognitum.one/store
- pi-zero-2w
- **pi-zero-2w:** Seed
- v0-appliance
- **v0-appliance:** v0 appliance
- **hailo10:** Hailo-10
- **x86_64:** x86-64
- **arm64:** ARM64
- **arm:** ARM
- single-tenant-device
- Your device only
- isolated
- Isolated
- shared
- Shared
- none
- Demo only
- No summary published for this cog.
- static
- has UI
- has backend
- **label:** Version
- **label:** Packaging
- **label:** Hardware
- **label:** Bundle size
- ${e.sizeKb} KB
- **label:** Tenancy (derived)
- **note:** Derived from packaging by our catalogue generator — no cog declares this, and it is not an isolation guarantee.
- **label:** Source
- Configuration
- Prompts, models, parameters and tool bindings are set on a deployed instance, not on a catalogue entry. Each change is raised as a proposal against the instance's current release and applied by the cog control plane, so the change is reviewable and reversible.
- Deploy this cog to configure it.
- Configuration is not available from the public catalogue.
- no-approved-blueprint
- No configuration is available yet — this cog has no approved application blueprint, so it cannot produce a tenant instance.
- No configuration is available yet — this cog has no signed release to deploy, so there is no instance to configure.
- Open demo


## Appendix 24 — /marketplace/musica

Source: https://cognitum.one/marketplace/musica

> Verbatim strings extracted from the page's JavaScript chunk (`MusicaPage-DnYs_IfC.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- rotation-x
- (prefers-reduced-motion: reduce)
- **label:** musica hero
- **powerPreference:** low-power
- always
- **always:** demand
- /media/marketplace/musica-vj-studio.webp
- https://github.com/ruvnet/musica
- https://github.com/ruvnet/musica/releases/latest
- **title:** An AI DJ that never repeats
- **copy:** Generates a live, evolving beat and music bed in real time. Steer it with a mood or genre, or pick from 20+ ready-made styles — all with optional Meta-LLM direction that stays off unless you turn it on.
- **title:** Visuals that play the room
- **copy:** Eight audio-reactive Three.js scenes light up in sync with your set automatically — spectral, beat, bass, and section analysis drive the look, no keyframes required.
- **title:** Perform it like an instrument
- **copy:** Four live macros reshape the whole visual language while you play, plus a full effects rack — flanger, phaser, drive, crush, sweep, reverb, echo — with per-effect editors and locks.
- **title:** Plug in your own gear
- **copy:** Any MIDI controller, your keyboard, or the Logitech MX Creative Console maps straight to tracks, scenes, templates, and macros — no config file to write.
- **title:** Capture and share the moment
- **copy:** One-click recording exports a clip sized for TikTok, Reels, or Stories — vertical or square — straight out of the app, ready to post.
- **title:** Honest about what's underneath
- **copy:** The studio runs on a tiny, structure-first Rust audio engine that also powers six-stem separation — no learned model files. It's not positioned as neural state of the art, and every creative AI provider is disabled by default until you opt in.
- Warehouse Techno
- Synthwave Drive
- Ambient Dub
- Liquid Breaks
- Footwork Cuts
- UK Garage Neon
- Afro Cosmic House
- Cinematic Pulse
- Moonlight Sequencer
- IDM Crystalline
- Hyperpop Rush
- **name:** Neon Fold
- **name:** Signal Bloom
- **name:** Spectral Field
- **name:** Laser Grid
- **name:** Aurora Veil
- **name:** Black Monolith
- **name:** Pulse Field
- **name:** Chroma Wave
- **name:** Musica VJ
- **applicationCategory:** MultimediaApplication
- **operatingSystem:** Web, macOS, Windows, Linux
- **description:** Free, open-source desktop app for musicians, producers, and DJs: a live AI DJ and VJ rig with audio-reactive Three.js visuals, MIDI and Logitech control, one-click capture, and optional Cognitum Meta-LLM direction.
- **url:** https://cognitum.one/marketplace/musica
- **image:** https://cognitum.one${u}
- **license:** https://opensource.org/license/mit
- **priceCurrency:** USD
- Musica VJ — Your AI DJ + VJ Rig | Cognitum
- **content:** Musica VJ is a free, open-source app for musicians, producers, and DJs — live AI-generated music, audio-reactive Three.js visuals, MIDI control, and one-click capture. macOS, Windows, Linux.
- **href:** https://cognitum.one/marketplace/musica
- **content:** Musica VJ — Your DJ set, directed by AI.
- **content:** A free desktop app that generates live AI music and visuals that react to your set automatically.
- **content:** website
- **content:** https://cognitum.one/marketplace/musica
- **content:** https://cognitum.one${u}
- **content:** summary_large_image
- Free & open source · macOS · Windows · Linux
- Your DJ set,
- directed by AI.
- Musica VJ is a desktop app for musicians, producers, and DJs. It generates a live, evolving beat in real time and lights up the screen with visuals that react to your music automatically — no timeline, no VJ software, no second laptop.
- Download Musica VJ — Free
- View source
- No account needed to start. Works fully offline in local mode.
- Musica VJ Studio
- **alt:** Musica VJ Studio with visual scene controls, an audio-reactive Spectral Field, realtime deck controls, and a six-track sequencer
- Actual Musica VJ Studio browser surface from the open-source repository.
- Three.js visual bank
- one-click music + visual vibes
- genre presets, plus your own
- open source, MIT / Apache-2.0
- What it does
- Everything you need for a live AI-powered set.
- No music-tech jargon required — here's what actually happens when you hit play.
- One click, full vibe
- Performance templates set the music and visuals together.
- Each template dials in tempo, beat pattern, visual scene, and mood in one move — pick a vibe and keep performing.
- The visual bank
- Eight scenes, built to move with you.
- Switch scenes live, layer in VJ presets, or hand it to the shuffle button and keep your hands on the music.
- Bring it to your next set.
- Try it instantly in your browser, grab the desktop app for MIDI and global shortcuts, or read the source and use Musica as the audio and visual layer inside your own workflow.
- Download for free
- Open repository
- **to:** /marketplace
- Browse marketplace


## Appendix 25 — /order/hardware (generic hardware checkout)

Source: https://cognitum.one/order/hardware

> Verbatim strings extracted from the page's JavaScript chunk (`HardwareCheckoutPage-C3khpiJf.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- **slug:** esp8266-nodemcu
- **name:** ESP8266 / NodeMCU
- **slug:** esp32-c3
- **name:** ESP32-C3
- **slug:** esp32-c6
- **name:** ESP32-C6
- **slug:** esp32-h2
- **name:** ESP32-H2
- **slug:** esp32-s3
- **name:** ESP32-S3
- **slug:** esp32-p4
- **name:** ESP32-P4
- **slug:** pico-w
- **name:** Raspberry Pi Pico W
- **slug:** nrf52840
- **name:** Nordic nRF52840
- **slug:** stm32-nucleo
- **name:** STM32 Nucleo
- **slug:** teensy-41
- **name:** Teensy 4.1
- **slug:** nano-33-iot
- **name:** Arduino Nano 33 IoT
- **slug:** nano-esp32
- **name:** Arduino Nano ESP32
- **slug:** photon-2
- **name:** Particle Photon 2
- **slug:** xiao-esp32
- **name:** Seeed Studio XIAO ESP32
- **slug:** feather-esp32
- **name:** Adafruit Feather ESP32
- **slug:** microbit
- **name:** BBC micro:bit
- **slug:** cc32xx
- **name:** TI SimpleLink CC32xx
- **slug:** efr32
- **name:** Silicon Labs EFR32
- **slug:** imx-rt
- **name:** NXP i.MX RT
- **slug:** renesas-ra
- **name:** Renesas RA Series
- **slug:** smartphonekey
- **name:** SmartphoneKey
- cognitum_${s.replace(/-/g,"_")}
- pk_test_
- https://cognitum.one/cf
- ${window.location.pathname}${window.location.search}
- /auth/login
```
US
```

- **name:** United States
```
CA
```

- **name:** Canada
```
GB
```

- **name:** United Kingdom
```
AU
```

- **name:** Australia
```
DE
```

- **name:** Germany
```
FR
```

- **name:** France
```
NL
```

- **name:** Netherlands
```
IE
```

- **name:** Ireland
```
ES
```

- **name:** Spain
```
IT
```

- **name:** Italy
```
SE
```

- **name:** Sweden
```
NO
```

- **name:** Norway
```
CH
```

- **name:** Switzerland
```
JP
```

- **name:** Japan
```
NZ
```

- **name:** New Zealand
```
SG
```

- **name:** Singapore
- **phoneCountryCode:** +1
- **country:** US
- Full name is required
- Enter a valid email
- Enter a valid phone number
- Address is required
- City is required
- State / region is required
- Postal code is required
- Country is required
- ::placeholder
- Enter your full card details to continue.
- **Content-Type:** application/json
- ${xe}/createPresalePaymentIntent
- **method:** POST
- **useType:** personal
- Failed to create payment. Please try again.
- Card element not found
- **phone:** ${a.phoneCountryCode}${a.phone.replace(/^0+/,"")}
- Payment failed
- succeeded
- Payment did not complete. Please try again.
- **message:** Something went wrong.
- Contact & shipping
- fullName
- Full name
- email
- Email
- Country code
- phoneCountryCode
- **placeholder:** +1
- Phone
- phone
- **placeholder:** 555 123 4567
- addressLine1
- Address line 1
- addressLine2
- Address line 2 (optional)
- city
- City
- state
- State / region
- postalCode
- Postal code
- Country
- country
- Payment
- Test mode — use card 4242 4242 4242 4242, any future date, any CVC.
- Processing…
- Pay $
- Secure payment via Stripe · price enforced server-side
- sku
- Buy ${t.name} — $${t.price} | Cognitum
- Checkout | Cognitum
- **content:** noindex
- **to:** /marketplace
- Back to marketplace
- isn't available for direct checkout just yet. Get in touch and we'll help you with pricing and availability.
- **href:** /?product=${t.slug}#contact
- Contact us about
- Order confirmed
- Thanks — your
- ×) is on the way, Cognitum-infused.
- Confirmation:
- **to:** /marketplace
- Continue shopping
- Checkout
- Payments are temporarily unavailable (Stripe is not configured in this environment).
- Sign in to continue
- Checkout needs an account so your order stays linked to you and you can track it later. You'll come straight back here.
- Sign in to check out
- AI-infused · Sovereign hardware
- Ships pre-loaded with the Cognitum agentic stack.
- Quantity
- Total
- Product not found
- We couldn't find that device. Browse the full catalog on the marketplace.
- **to:** /marketplace
- Go to marketplace


## Appendix 26 — /thank-you/v0

Source: https://cognitum.one/thank-you/v0

> Verbatim strings extracted from the page's JavaScript chunk (`ThankYouV0Page-oEgSb9da.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- **label:** Paid
- **label:** Edition reserved
- **label:** Assembled
- **label:** Shipped
- **label:** Activated
- shipped
- delivered
- **sku:** v0
- **pageTitle:** Thanks — your v0 Appliance is reserved | Cognitum.One
- **pageDescription:** Your numbered Cognitum v0 Appliance is reserved. Your Seed ships first; the Appliance follows in 6–8 weeks.
- Thank you. Your v0 Appliance is reserved.
- Edition #
- of 1000
- We'll send updates to your confirmation email at each step. Your Appliance ships in
- 6–8 weeks
- Your bundle ships in two parts
- 1.
- Cognitum Seed
- — ships in about 2 weeks so you can start exploring while the Appliance is assembled.
- 2.
- v0 Appliance (numbered)
- — ships in 6–8 weeks. Pre-flashed with RuVector, RuView, and RuFlo. Same Google account activates both.
- While you wait
- Set up the software side of your Appliance so it's ready to plug in.
- **href:** /appliance
- Read the v0 architecture overview →
- How RuVector, RuView, and RuFlo fit together on one box.
- **href:** /ruvector
- Preview RuVector's private learning →
- The on-device learning loop your Appliance will run.
- **href:** /sdks
- Read the SDK docs →
- Start writing against the API with the key emailed to you.


## Appendix 27 — /ruflo

Source: https://cognitum.one/ruflo

> Verbatim strings extracted from the page's JavaScript chunk (`RufloPage-BvZEGRZV.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- https://cognitum.one/cf
- **label:** Implementation
- **desc:** Swarm topology + integration into our stack
- **label:** Enterprise / SLA
- **desc:** Supported production deployment with SLAs
- **label:** Training
- **desc:** Workshop or onboarding for our team
- **label:** Other
- **desc:** Custom scope — we'll talk it through
- implementation
- idle
- Please enter your name.
- error
- Please enter a valid email address.
- error
- Please describe what you're building (under 2000 characters).
- error
- submitting
- ${B}/sendContactEmail
- **method:** POST
- **Content-Type:** application/json
- **inquiryType:** business
- **message:** Ruflo Professional Services — ${f}${a.company?` (${a.company.trim()})`:""}: ${a.message.trim()}
- Failed
- ${B}/saveNotifyLead
- **method:** POST
- **Content-Type:** application/json
- **product:** Ruflo Services
- **source:** ruflo-services
- **source:** ruflo_services
- success
- Couldn't send your request — please email hello@cognitum.one.
- error
- idle
- Ruflo Professional Services
- Tell us what you're building. We'll reply within one business day with next steps, scope, and an engineering point of contact.
- success
- Request received — we'll be in touch.
- Email confirmation incoming within a few minutes; an engineer will reply within one business day.
- Close
- What kind of help do you need?
- name
- **placeholder:** Your name
- email
- **placeholder:** work@email.com
- company
- **placeholder:** Company (optional)
- message
- **placeholder:** What are you building? Team size, swarm topology, CI/CD stack, timeline…
- submitting
- Sending…
- Send request
- Free and open-source on
- **href:** https://github.com/ruvnet/ruflo
- github.com/ruvnet/ruflo
- — no login required.
- /assets/ruflo-neon-banner-DUWYaOql.jpg
- https://github.com/ruvnet/ruflo
- https://flo.ruv.io/
- **val:** 65K+
- **lbl:** GitHub stars
- **val:** 314
- **lbl:** MCP tools
- **val:** 100+
- **lbl:** Specialized agents
- **val:** MIT
- **lbl:** Open-source license
- Cognitum × ruvnet/ruflo — the open-source agent meta-harness
- **alt:** Ruflo — neon sign wordmark with wave/flow icon
- Coordinate agents.
- Ship faster.
- Run
- anywhere.
- ruflo
- is the open-source agent meta-harness for Claude Code and Codex — swarm coordination, self-learning memory, zero-trust federation.
- Free and MIT-licensed. We help engineering teams run it in production.
- **cta:** demo
- Try Live Demo
- **cta:** services
- Get Professional Services
- **cta:** github
- View on GitHub
- Hosted demo by rUv — no install, no account required.
- **title:** Coordinate
- **desc:** Spawn a swarm of specialized agents — coder, reviewer, tester, security-architect — in a hierarchical, mesh, or adaptive topology.
- **title:** Remember
- **desc:** Every completed task trains self-learning memory patterns in AgentDB. Future work routes smarter because past work already happened.
- **title:** Ship
- **desc:** Reusable workflow templates with pause/resume/approval gates turn a one-off swarm into a repeatable engineering process.
- What is ruflo?
- The
- agent meta-harness
- for Claude Code and Codex.
- Agent = Model + Harness. The model writes; the harness gives it tools, memory, loops, sandboxes, and controls so it can actually work. One
- npx ruflo init
- gives Claude Code or Codex a nervous system — agents self-organize into swarms, learn from every task, and remember across sessions. Originally shipped as claude-flow, now ruflo. Built by rUv, founder of Cognitum One, on the same Cognitum.One agentic architecture — MIT-licensed and free.
- **title:** Swarm Coordination
- **subtitle:** Hierarchical, mesh, and adaptive agent topologies with Byzantine consensus.
- **detail:** Six topologies (hierarchical, mesh, hierarchical-mesh, ring, star, adaptive) and five consensus strategies (Byzantine, Raft, Gossip, CRDT, Quorum). A queen-led hierarchical swarm coordinates dozens of the 100+ specialized agents in parallel — code review, test generation, security audit, and documentation in a single pipeline.
- **title:** Self-Learning Memory
- **subtitle:** HNSW-indexed AgentDB with SONA self-optimizing neural patterns.
- **detail:** Every completed task trains SONA pattern networks so low-value work gets skipped and what succeeded gets amplified. Memory persists across sessions via HNSW-indexed AgentDB — measured ~1.9x faster than brute force at 20K vectors, ~3.2x–4.7x faster at 5K, with recall@10 around 0.99.
- **title:** Zero-Trust Federation
- **subtitle:** Cross-machine agent collaboration with mTLS + Ed25519 identity, PII-gated data flow.
- **detail:** Agents on separate machines, organizations, or cloud regions discover peers, prove identity, and exchange work without sharing raw data. A 14-type PII detection pipeline strips sensitive fields before anything crosses the trust boundary. Five-tier trust scoring upgrades on proven behavior, downgrades instantly on bad actors. HIPAA, SOC2, and GDPR compliance modes are first-class primitives.
- **title:** Workflow Automation
- **subtitle:** Reusable multi-step templates with pause/resume/approval gates.
- **detail:** A full state-machine lifecycle (created → running → paused → completed/cancelled), with the ability to pause for human approval before continuing. Autopilot extends this to fully autonomous loops with self-paced scheduling, and 12 background workers fire automatically on triggers — testgaps, optimize, audit, and more.
- **title:** Goal-Oriented Planning
- **subtitle:** GOAP A* planner decomposes plain-English goals into executable agent plans.
- **detail:** A Game-AI-derived planner turns high-level objectives — "ship the auth refactor with tests and a PR" — into precondition/effect action trees, dispatched to live agents in parallel. The plan replans adaptively as state changes, and trajectories flow into AgentDB for future plan retrieval via HNSW.
- **title:** MetaHarness
- **subtitle:** Audit your agent setup before you ship — grade, scan, and eject.
- **detail:** MetaHarness grades your Claude Code / Codex readiness on a 1-100 scale, scans tool configs for security issues, and snapshots the project to catch regressions between runs. When you outgrow the ruflo scaffolding, `ruflo eject` turns a ruflo project into a standalone agent toolkit with its own name — no lock-in.
- Core capabilities
- Built for production.
- Designed for scale.
- Every capability is attested in the ruflo README and plugin documentation — open-source, tested, and running in production today.
- **industry:** Software Engineering
- **title:** PR reviews, refactoring, test generation — in parallel
- **desc:** A hierarchical swarm of coder, reviewer, tester, and security-architect agents analyzes every PR: coverage gaps, security patterns, and code quality merge into one structured comment before a human ever looks at the diff.
- **industry:** DevOps / SRE
- **title:** Incident triage and runbook automation at 3am
- **desc:** An alerting-pipeline loop queries AgentDB for past incidents matching the signal, classifies severity, and drafts a runbook delta — all before an on-call engineer picks up the phone. Federation lets it span air-gapped environments.
- **industry:** Data Engineering
- **title:** Pipeline orchestration with agent-reviewed schema migrations
- **desc:** Your ETL DAG becomes a pausable state machine with human-approval gates before schema changes land. A dedicated migrations plugin runs pre-migration risk assessment; observability adds OpenTelemetry spans to every step.
- **industry:** Security Operations
- **title:** Alert triage and threat intelligence synthesis
- **desc:** Runtime gates catch prompt injection, PII, and adversarial content. A security-operations swarm continuously scans committed code, triages CVE alerts, and synthesizes threat reports with audit trails that satisfy SOC2 and HIPAA logging.
- **industry:** Customer Support Engineering
- **title:** Multi-agent ticket routing and first-response drafting
- **desc:** Tickets are classified against past resolutions via HNSW search, routed to the right specialist swarm — billing, technical, escalation — and drafted with citations from real documentation. SLA compliance is tracked across sessions.
- **industry:** Research and R&D
- **title:** Literature review and experiment design at agent scale
- **desc:** Multi-source research campaigns fan out across web, memory, codebase, and internal docs with evidence grading and contradiction resolution. The GOAP planner converts findings into an executable experiment design.
- Where teams run ruflo
- From code review to incident response.
- One orchestrator, every team.
- ai
- developer
- swarm
- research
- Edge Applications
- + cogs run on Cognitum Seed.
- ruflo agents are their execution context.
- The ruflo-iot-cognitum plugin manages Seed devices as ruflo agents. Browse the catalog — search, filter, see what's possible without installing anything.
- **label:** ${S.ai??0}
- **sub:** AI & Learning
- **label:** ${S.developer??0}
- **sub:** Developer Tools
- **label:** ${S.swarm??0}
- **sub:** Swarm
- **label:** ${S.research??0}
- **sub:** Research
- Browse all
- cogs →
- Pre-filtered to
- ruflo-aligned cogs · toggle to see the full catalog.
- https://github.com/ruvnet/ruflo
- Want this running in production?
- Talk to a team already running on the same stack. Topology design, integration, SLA support — whatever your rollout needs.
- Get Services
- View on GitHub
- https://github.com/ruvnet/ruflo
- Three ways to use ruflo
- Open source first.
- Help when you need it.
- ruflo is free, MIT-licensed, and stays that way. Cognitum sells the deep engineering help the OSS doesn't ship with.
- Always free
- Open Source
- $0
- MIT license
- Self-serve · Community support
- Full ruflo on GitHub
- 314 MCP tools, 33 plugins, 100+ agents
- CLI + plugin install paths
- Community Discord & GitHub issues
- Production-quality code and tests
- View on GitHub
- Most popular
- Implementation
- Custom
- quote
- Fixed scope · 2–12 week engagements
- Swarm topology design for your workflow
- CI/CD + data infrastructure integration
- Agent definition and routing configuration
- Embedding model + AgentDB tuning
- Federation setup for cross-environment deploys
- Team training workshop
- implementation
- Request quote
- For production
- Enterprise Support
- SLA
- annual
- Production support · Regulated industries
- Everything in Implementation
- SLA-backed engineering support
- Custom plugin development
- Compliance-mode audit trails (HIPAA/SOC2/GDPR)
- Priority CVE response
- Direct line to core engineers
- enterprise
- Talk to us
- Also need a workshop?
- training
- Ask about training
**install:**

```bash
# Claude Code plugin (lite — slash commands only)
/plugin marketplace add ruvnet/ruflo
/plugin install ruflo-core@ruflo
/plugin install ruflo-swarm@ruflo

# Full CLI install (98 agents, 60+ commands, MCP server, hooks, daemon)
npx ruflo@latest init wizard

# MCP server registration in Claude Code
claude mcp add ruflo -- npx ruflo@latest mcp start
```

**swarm:**

```
# Initialize a hierarchical swarm (anti-drift defaults)
npx @claude-flow/cli@latest swarm init \
  --topology hierarchical \
  --max-agents 8 \
  --strategy specialized

# Spawn agents in parallel
npx @claude-flow/cli@latest agent spawn -t coder    --name api-coder
npx @claude-flow/cli@latest agent spawn -t reviewer --name pr-reviewer
npx @claude-flow/cli@latest agent spawn -t tester   --name test-gen
```

**memory:**

```
# Store a pattern in AgentDB
npx @claude-flow/cli@latest memory store \
  --key "auth-pattern-jwt" \
  --value "JWT with refresh, RS256, 15m access TTL" \
  --namespace patterns

# Semantic search across stored knowledge
npx @claude-flow/cli@latest memory search \
  --query "authentication patterns" \
  --limit 5
```

**federation:**

```
# Install the federation plugin
npx claude-flow@latest plugins install @claude-flow/plugin-agent-federation

# Initialize federation on this node
npx @claude-flow/cli@latest federation init

# Join a remote federation endpoint
npx @claude-flow/cli@latest federation join \
  wss://team-b.example.com:8443

# Send a task across the trust boundary — PII is stripped
# automatically before it leaves your node
npx @claude-flow/cli@latest federation send \
  --to team-b \
  --type task-request \
  --message "Analyze transaction patterns for anomalies" \
  --max-hops 4 \
  --max-usd 0.25
```

- install
- **label:** Install
- **label:** Spawn a swarm
- **label:** Vector memory
- **label:** Federation
- Drop it in
- Install, spawn,
- federate.
- Real commands, straight from the ruflo README.
- Full docs on
- **href:** https://github.com/ruvnet/ruflo
- github.com/ruvnet/ruflo
- **q:** Is ruflo really free?
- **a:** Yes — MIT-licensed on GitHub. No telemetry, no login, no usage cap. Build commercial products on it. Cognitum sells engineering help, not license seats.
- **q:** What's the difference between ruflo and the Professional Services?
- **a:** ruflo is the platform — 314 MCP tools, 100+ agents, a 33-plugin native marketplace, self-learning memory, federation. Professional Services is the Cognitum team helping you configure it for your stack, design the right swarm topology, integrate with your CI/CD and data infrastructure, and support it in production with SLAs. The OSS is always usable without ever talking to us.
- **q:** Does ruflo work with Codex, or only Claude Code?
- **a:** Both. ruflo describes itself as "an agent meta-harness for Claude Code and Codex" — the same swarm coordination, memory, and federation layer sits underneath either coding agent. Most of Cognitum's own tooling and this page's examples use Claude Code, but the harness isn't Claude-only.
- **q:** How does ruflo differ from claude-flow?
- **a:** They're the same lineage: ruflo shipped originally as claude-flow, and the npm package/bin alias still resolves the same way for backward compatibility. Recent releases still bump @claude-flow/cli, claude-flow, and ruflo together in lockstep. All documentation and tooling on this page uses the current name, ruflo.
- **q:** Can ruflo run in an on-premises or air-gapped environment?
- **a:** Yes. ruflo is a Node.js process that runs anywhere Node ≥ 20 runs — on-prem Kubernetes, bare metal, VMs, or laptops. The federation layer supports an opt-in WireGuard mesh for air-gapped cross-environment agent communication. No cloud service dependency for core operation.
- **q:** What's MetaHarness, and what does `ruflo eject` do?
- **a:** MetaHarness audits your agent setup before you ship: it grades readiness on a 1-100 scale, scans tool configs for security issues, and snapshots the project to catch regressions between runs. `ruflo eject` turns a ruflo project into a standalone agent toolkit under its own name, so you're never locked into the ruflo scaffolding once you've outgrown it.
- **q:** How fast is ruflo compared to LangGraph, AutoGen, or CrewAI?
- **a:** ruflo's published v3.8.0 SOTA benchmark matrix (run on darwin-arm64 and linux-x64) shows it winning cold start, single-turn latency, and RSS memory by 1.3x-1953x over LangGraph, AutoGen, and CrewAI, depending on the workload. Raw matrices and the reproduction spec are public in the repo's benchmark docs.
- **q:** What does a security review engagement cover for ruflo?
- **a:** Encryption-at-rest configuration (AES-256-GCM), the AIDefence 3-gate pattern (PII pre-storage, sanitization, prompt-injection), loader-hijack denylist, federation trust-boundary configuration, HMAC-signed memory attestation logs, and verifying `ruflo verify` — the cryptographic witness that proves your installed bytes match the signed release. SOC2 and HIPAA audit trail configuration are included in the Enterprise tier.
- **q:** How does ruflo integrate with our existing CI/CD pipeline?
- **a:** The common pattern: wire ruflo's 12 background workers (testgaps, audit, optimize) to your CI trigger via the hooks system, register the MCP server on your CI agents, and configure the swarm topology to match your team size. An Implementation engagement documents the specific integration for GitHub Actions, GitLab CI, or Jenkins.
- **q:** How long does an Implementation engagement take?
- **a:** Standard scope is 2–12 weeks, fixed-fee, with success criteria agreed upfront. A typical 10-person team engagement: week 1 architecture review and topology design; weeks 2–4 integration and pilot swarm; weeks 5–8 full rollout plus training; weeks 9–12 tuning, benchmarking, and handoff.
- **q:** Do you offer ongoing training for engineering teams?
- **a:** Yes — half-day to 3-day workshops covering swarm topology selection, agent definition and routing, AgentDB namespace design, federation security model, and plugin authoring. Included in the Implementation tier or sold standalone. Remote and on-site delivery both available.
- Common questions
- Frequently
- Asked Questions
- Two ways to start
- Run it yourself
- — or run it with us.
- Start with the open-source CLI on your laptop, run agents on a Cognitum Seed for hands-on edge orchestration, or bring us in to deploy swarms across your production fleet.
- Hands-on
- Cognitum Seed
- Save $
- Founding Member · limited time offer
- ruflo agents running on real edge hardware
- Full Agentic OS + MCP server
- USB plug-and-play, 30-day money-back
- Free OTA updates for life
- **to:** /order
- Buy a Seed — $
- For production
- Professional Services
- Custom
- scope
- Schedule a call with the Cognitum team
- Swarm topology design for your team
- CI/CD + data infrastructure integration
- Federation setup and SLA support
- Team training & architecture review
- Schedule a call
- Prefer the full consulting menu?
- **to:** /consulting
- Explore Cognitum Consulting →
- Run agents on real hardware
- Cognitum Seed
- **to:** /order
- **product:** seed
- Buy
- implementation
- **name:** Cognitum Ruflo Professional Services
- **description:** Professional services for the open-source ruvnet/ruflo agent meta-harness for Claude Code and Codex — swarm topology design, implementation, federation setup, enterprise support, and training.
- **name:** Cognitum.One
- **url:** https://cognitum.one
- **url:** https://cognitum.one/ruflo
- Cognitum Ruflo — Professional Services for the Open-Source Agent Meta-Harness
- **content:** ruflo is the open-source agent meta-harness for Claude Code and Codex — 65K+ stars, 314 MCP tools, 100+ agents, MIT license. Free on GitHub. Cognitum offers implementation, swarm design, federation setup, and enterprise support.
- **content:** ruflo, agent meta-harness, multi-agent orchestration, Claude Code, Codex, swarm intelligence, AI agents, MCP tools, agent framework, workflow automation, enterprise AI, professional services, Cognitum
- **href:** https://cognitum.one/ruflo
- **content:** Cognitum Ruflo — Professional Services for the Open-Source Agent Meta-Harness
- **content:** ruflo is the open-source agent meta-harness for Claude Code and Codex — 65K+ stars, 314 MCP tools, 100+ agents, MIT license. Cognitum offers implementation, swarm design, federation setup, and enterprise support.
- **content:** https://cognitum.one/ruflo
- **content:** website
- **content:** https://cognitum.one/cognitum-share-logo-v2.png
- **content:** 1200
- **content:** 630
- **content:** Cognitum logo on a dark blue network background
- **content:** summary_large_image
- **content:** Cognitum Ruflo — Agent Meta-Harness Professional Services
- **content:** 65K+ star open-source agent meta-harness for Claude Code and Codex. Free on GitHub. Cognitum offers implementation and enterprise support.
- **content:** https://cognitum.one/cognitum-share-logo-v2.png
- **content:** Cognitum logo on a dark blue network background
- implementation
- **utmSource:** ruflo_cogs_modal


## Appendix 28 — /ruflo-proxy

Source: https://cognitum.one/ruflo-proxy

> Verbatim strings extracted from the page's JavaScript chunk (`RufloProxyPage-BjcIr8iT.js, RufloProxySuccessPage-Czc7w9lI.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

_From bundle chunk `RufloProxyPage-BjcIr8iT.js`:_

- https://cognitum.one/cf
- ${q}/createRufloPremiumCheckout
- **method:** POST
- **Content-Type:** application/json
- **Authorization:** Bearer ${t}
- https://
- Could not start checkout. Please try again.
- **message:** Something went wrong. Please try again.
- pricing
- **name:** MetaLLM
- **tagline:** 10× the token usage of running top-tier models directly — because most work never needs the top tier.
- **title:** Intelligent task completion
- **body:** Every request is routed by intrinsic difficulty: everyday work is solved by lighter models that are frontier-class for the job, and only the genuinely hard tail escalates up the tiers — all the way to Fable, the highest model in the pool, for the problems that truly need it. You spend frontier capability on the tail, not the bulk.
- **title:** 10× the tokens
- **body:** Ten times the monthly token allowance of the free tier — run longer swarms, bigger contexts, and more agents without hitting a wall.
- **title:** Priority compute
- **body:** Priority orchestration and faster scheduling when the platform is busy, so production workloads keep moving.
- **name:** MetaHarness
- **tagline:** The model is replaceable; the harness is the product — fleets of specialized agents with scoped memory and a learning loop.
- **title:** Swarm at scale
- **body:** Orchestrate large fleets of specialized A2A agents in complex, multi-step workflows — no per-run agent caps.
- **title:** Toolpack is separately gated
- **body:** This subscription does not provision Ruflo Toolpack. Its four-tool cognitum.toolpack.v1 JSON-over-HTTP contract remains target-only until a deployment, discovery record, verifier authentication, consent, and exact per-tool grant are independently approved.
- **title:** Sovereign by default
- **body:** On-device orchestration that reasons without cloud egress — a paid tier keeps the same sovereignty, at scale.
- **title:** Priority support
- **body:** Direct access to the team for setup, tuning, and production issues.
- **name:** HarnessaaS
- **tagline:** Test-Driven Repair as a service — the auditable alternative to black-box orchestrators you can't inspect, price, or prove.
- **title:** Test-Driven Repair
- **body:** Connect a repo, a test command, and an issue — get back a patch, graded against your own tests rather than a public leaderboard. A cheap model attempts the fix first; an empty patch is a 100%-precision give-up signal, so only genuine give-ups escalate to a frontier model.
- **title:** A cost receipt on every request
- **body:** Each result carries a receipt naming the exact model and route it took, with token counts and cost — per-query attribution that a black-box router structurally cannot give you.
- **title:** Tamper-evident lineage
- **body:** Every request writes a hash-chained lineage record you can retrieve by id — the kind of audit log EU AI Act Article 12 asks for, and one you can hand an auditor.
- **title:** Conformance firewall
- **body:** The solver never sees the grading tests. It's enforced in code rather than by convention: oracle-shaped content in any solver input poisons the seal and the attestation refuses to sign, so a contaminated run can't claim a clean one.
- ruFlo Proxy · in the Marketplace
- Out of tokens?
- Keep building.
- You hit your limit and the agents stop. ruFlo Proxy is a metered monthly subscription that keeps them running — every request routed to a model that can actually do the job, expanded swarm capacity, and a cost receipt on each call. Ruflo Toolpack is not included.
- View plans
- **href:** #included
- See what's included
- What you get
- past the wall.
- Same ruFlo you already run — the ceilings moved, and the routing, tooling, and receipts a paid tier adds. It is hosted and metered: the on-ramp, not the destination. When you want this work running on hardware you own, with nothing leaving the building, that is RuvStack.
- Simple,
- usage-based tiers.
- Start free, upgrade when you hit the ceiling. Every plan is metered — you never pay more than your tier.
- free
- Popular
- /mo
- **to:** /signup
- default
- Prices in USD, billed monthly. Cancel anytime. Usage is metered against your tier — no surprise overages.
- Back to
- building.
- Pick a tier and your agents keep running. Metered, monthly, cancel when you no longer need it.
- View plans
- **to:** /os
- Learn about ruFlo
- **name:** ruFlo Proxy
- **description:** A metered monthly subscription for developers who have run out of tokens. Keeps ruFlo agents running with difficulty-routed model access, expanded swarm capacity, and a cost receipt on every request. Ruflo Toolpack is not included.
- **name:** Cognitum One
- **url:** https://cognitum.one/ruflo-proxy
- **priceCurrency:** USD
- **url:** https://cognitum.one/ruflo-proxy
- **availability:** https://schema.org/InStock
- ruFlo Proxy — Out of Tokens? Keep Building | Cognitum
- **content:** ruFlo Proxy: a metered monthly subscription for developers who hit their token limit, with difficulty-routed model access, expanded swarm capacity, and a cost receipt on every request. Ruflo Toolpack is not included.
- **href:** https://cognitum.one/ruflo-proxy
- **content:** ruFlo Proxy — Out of Tokens? Keep Building | Cognitum
- **content:** You hit your limit and the agents stop. ruFlo Proxy keeps them running — metered, monthly, cancel anytime.
- **content:** https://cognitum.one/ruflo-proxy
- **content:** website

_From bundle chunk `RufloProxySuccessPage-Czc7w9lI.js`:_

- tier
- Welcome to ruFlo Proxy | Cognitum
- **content:** noindex,nofollow
- ruFlo Proxy
- · ${e.name} · $${e.price}/mo
- You're back in business 🎉
- Your subscription is active. Your token allowance is raised, the selected agent capacity is enabled, and a receipt is on its way to your email. Ruflo Toolpack is a separate target-only service and is not provisioned by this purchase.
- /settings/billing
- Manage in Console
- **to:** /os
- Explore ruFlo
- Reference:


## Appendix 29 — /ruvstack and /ruvstack/:slug

Source: https://cognitum.one/ruvstack

> Verbatim strings extracted from the page's JavaScript chunk (`RuvStackPage-BzjFnASK.js, RuvStackComponentPage-_K3ig23Z.js, ruvstack-pages.config-DeNNsycP.js, RuvStackDiagram-BWsoS9F2.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

_From bundle chunk `RuvStackPage-BzjFnASK.js`:_

- RuvStack — The Operating Layer for Physical AI | Cognitum
- **content:** RuvStack is the operating layer between hardware and autonomy — perceive, reason, act, and adapt where the data lives, with cryptographic proof for every step.
- **content:** ruvstack, operating layer, physical ai, agent kernel, edge ai architecture, sovereign ai, rvf attestation, metaharness
- **href:** https://cognitum.one/ruvstack
- **content:** RuvStack — The Operating Layer for Physical AI | Cognitum
- **content:** The operating layer between hardware and autonomy. Perceive, reason, act, and adapt where the data lives — with proof for every step.
- **content:** https://cognitum.one/ruvstack
- **content:** website
- The category
- Most agent projects fail because there is no layer between hardware and autonomy. RuvStack is that layer — perceiving, reasoning, acting, and adapting where the data lives, inside your boundary, with proof for every step.
- **href:** /#talk-to-expert
- Talk to an expert
- **componentInteraction:** modal
- **eyebrow:** RuvStack
- **title:** Between your hardware and real autonomy.
- **intro:** Cloud AI ends at the datacenter. RuvStack runs where the work happens — on the machines, inside your boundary. Every component below claims a slot in this loop; none of them argue sovereignty from scratch.
- — underneath every step above
- See it in each engine.
- RuvStack is one architecture, sold three ways.

_From bundle chunk `RuvStackComponentPage-_K3ig23Z.js`:_

- https://cognitum.one
- **intelligence:** Intelligence Layer
- **core:** Core Engine
- **base:** Base Layer
- ${j}/ruvstack/${r.slug}
- **content:** website
- **content:** summary
- Implemented by
- The Intelligence Layer product
- that deliver this capability today.
- Runs on
- The Core Engine capability underneath this component.
- **to:** /ruvstack
- See the full stack

_From bundle chunk `ruvstack-pages.config-DeNNsycP.js`:_

- **slug:** ruflo
- **label:** ruFlo
- **layer:** intelligence
- **tagline:** Multi-agent orchestration with Swarm; Toolpack remains an unpublished, custom JSON-over-HTTP service target.
- **body:** ruFlo is Cognitum's multi-agent orchestration layer, with Swarm coordinating multiple agents at once. A separate Toolpack source contract exists for four authenticated tools, but it is target-only: no public endpoint, MCP or A2A interface, commercial availability, or deployment authority is published.
- In the perceive → reason → act → adapt loop, ruFlo is one of the components that make up the Reason step, orchestrating on-device inference (ruvLLM), vector retrieval (RuVector), and agentic memory (Second Brain) into a single reasoning pass without a cloud round-trip.
- Once ruFlo has reasoned about what to do, execution happens through the Agent Kernel under explicit capability policy, with every fleet update shipped as signed firmware rather than a silent push.
- **label:** Agent Kernel
- **href:** /ruvstack/agent-kernel
- **label:** See it running in AgenticOS
- **href:** /os
- **title:** ruFlo — A2A Multi-Agent Orchestration | Cognitum RuvStack
- **description:** ruFlo provides multi-agent orchestration with Swarm. Its separate Toolpack contract remains an unpublished, custom JSON-over-HTTP target.
- **slug:** second-brain
- **label:** Second Brain
- **layer:** intelligence
- **tagline:** Private agentic memory and real RAG over your own knowledge base.
- **body:** Second Brain is Cognitum's private agentic memory layer: real retrieval-augmented generation over your own knowledge base, running on-device rather than through a hosted vector API.
- It's one of the components that make up the Reason step in the perceive → reason → act → adapt loop, alongside ruFlo orchestration, ruvLLM inference, and RuVector retrieval — reasoning that draws on your organization's own context without a cloud round-trip.
- Second Brain and RuVector's vector and graph retrieval both run on the same Memory Fabric substrate — vector and graph search underneath, agentic memory on top.
- **label:** Memory Fabric
- **href:** /ruvstack/memory-fabric
- **label:** Get Second Brain
- **href:** /marketplace
- **title:** Second Brain — Private Agentic Memory & RAG | Cognitum RuvStack
- **description:** Second Brain is Cognitum's private agentic memory layer — real RAG over your own knowledge base, running on the Memory Fabric substrate.
- **slug:** ruvllm
- **label:** ruvLLM
- **layer:** intelligence
- **tagline:** Sovereign, self-learning private on-device inference via SONA and MicroLoRA. No token markup; no data egress.
- **body:** ruvLLM is Cognitum's sovereign, self-learning on-device inference engine, built on SONA and MicroLoRA — no token markup, and no data egress to a third-party model provider.
- It's one of the components that make up the Reason step in the perceive → reason → act → adapt loop, and it's also what makes the Adapt step possible: SONA and MicroLoRA self-learning let the system improve on-device, with no cloud retraining loop and no round-trip for the model to get better.
- That on-device inference capability is delivered today by ruvLLM, running on Cognitum's Local Inference layer — no cloud round-trip, no token markup, no data egress.
- **label:** Local Inference
- **href:** /ruvstack/local-inference
- **label:** See it running in AgenticOS
- **href:** /os
- **title:** ruvLLM — Sovereign On-Device Inference | Cognitum RuvStack
- **description:** ruvLLM is Cognitum's sovereign, self-learning on-device inference engine via SONA and MicroLoRA — no token markup, no data egress.
- **slug:** rvf
- **label:** RVF
- **layer:** intelligence
- **tagline:** Cryptographic attestation and witness chain. Every agent action signed and provable — the provenance primitive regulated buyers require.
- **body:** RVF is Cognitum's cryptographic attestation primitive: a tamper-evident witness chain that makes every agent action signed and provable, not just logged — the provenance regulated buyers require.
- We do not just execute actions. We prove who authorized them. Every step of the perceive → reason → act → adapt loop signs into RVF — attestation for what was perceived, why the agent reasoned the way it did, and what it acted on. Tamper-evident, and provable to an auditor after the fact.
- That attestation runs on Cognitum's Security & Identity layer, where every action signs into RVF's witness chain alongside Ed25519 key management for every fleet device.
- **label:** Security & Identity
- **href:** /ruvstack/security-identity
- **label:** See RVF in a real deployment
- **href:** /security
- **title:** RVF — Cryptographic Attestation & Witness Chain | Cognitum RuvStack
- **description:** RVF is Cognitum's cryptographic attestation primitive — a tamper-evident witness chain that makes every agent action signed and provable to an auditor.
- **slug:** agent-kernel
- **label:** Agent Kernel
- **layer:** core
- **tagline:** Agents execute through governed MCP/A2A tool calls, and every fleet update ships as signed firmware — never a silent push.
- **body:** The Agent Kernel is where Cognitum agents actually execute: governed MCP/A2A tool calls, with every fleet update shipped as signed firmware rather than a silent push.
- It's the runtime behind the Act step of the perceive → reason → act → adapt loop — Agent Kernel tool execution over MCP/A2A, plus Ed25519-signed OTA firmware updates to registered Seed/V0 fleets. For enterprise buyers, that means agents execute through governed tool calls, and every fleet update is signed and verifiable, never pushed silently.
- ruFlo is what implements this today — its A2A orchestration is what drives the Agent Kernel's governed tool execution.
- **label:** ruFlo
- **href:** /ruvstack/ruflo
- **label:** Talk to an expert
- **href:** #talk-to-expert
- **title:** Agent Kernel — Governed MCP/A2A Execution | Cognitum RuvStack
- **description:** The Agent Kernel is where Cognitum agents execute — governed MCP/A2A tool calls, with every fleet update shipped as signed firmware, implemented today by ruFlo.
- **slug:** sensors-io
- **label:** Sensors & I/O
- **layer:** core
- **tagline:** Camera-free RF/Wi-Fi-CSI sensing and device I/O — presence, motion, and telemetry captured where data is born.
- **body:** Sensors & I/O is Cognitum's perception layer: camera-free RF/Wi-Fi-CSI sensing and device I/O, capturing presence, motion, and telemetry where the data is born rather than after it's uploaded somewhere.
- It's the hardware side of the Perceive step in the perceive → reason → act → adapt loop — RF/Wi-Fi-CSI sensing and sovereign edge hardware that captures what matters inside your network boundary, with nothing routed to a shared cloud endpoint.
- That sensing capability is delivered today by RuView, Cognitum's camera-free RF/Wi-Fi-CSI sensing product, aligned to 802.11bf.
- **label:** RuView
- **href:** /ruview
- **label:** Talk to an expert
- **href:** #talk-to-expert
- **title:** Sensors & I/O — Camera-Free RF Sensing | Cognitum RuvStack
- **description:** Sensors & I/O is Cognitum's perception layer — camera-free RF/Wi-Fi-CSI sensing and device I/O, delivered today by RuView.
- **slug:** local-inference
- **label:** Local Inference
- **layer:** core
- **tagline:** On-device inference with no cloud round-trip — SONA and MicroLoRA self-learning, no token markup, no data egress.
- **body:** Local Inference is Cognitum's on-device model execution layer — no cloud round-trip, SONA and MicroLoRA self-learning, no token markup, and no data egress.
- It underpins both the Reason and Adapt steps of the perceive → reason → act → adapt loop: reasoning happens on-device rather than through a hosted API call, and the system adapts on-device too, with no cloud retraining loop and no round-trip required for the model to get better.
- That on-device inference capability is delivered today by ruvLLM.
- **label:** ruvLLM
- **href:** /ruvstack/ruvllm
- **label:** Talk to an expert
- **href:** #talk-to-expert
- **title:** Local Inference — On-Device Model Execution | Cognitum RuvStack
- **description:** Local Inference is Cognitum's on-device model execution layer — SONA and MicroLoRA self-learning, no token markup, no data egress — delivered today by ruvLLM.
- **slug:** memory-fabric
- **label:** Memory Fabric
- **layer:** core
- **tagline:** Vector and graph retrieval plus private agentic memory — the substrate RuVector and Second Brain run on.
- **body:** Memory Fabric is Cognitum's retrieval and memory substrate: vector and graph search underneath, private agentic memory on top.
- It's the memory side of the Reason step in the perceive → reason → act → adapt loop — ruVector retrieval and Second Brain agentic memory both draw on this substrate to reason without a cloud round-trip.
- That capability is delivered today by two products: RuVector, the vector and graph intelligence database, and Second Brain, private agentic memory and real RAG over your own knowledge base.
- **label:** RuVector
- **href:** /ruvector
- **label:** Second Brain
- **href:** /ruvstack/second-brain
- **label:** Talk to an expert
- **href:** #talk-to-expert
- **title:** Memory Fabric — Vector, Graph & Agentic Memory | Cognitum RuvStack
- **description:** Memory Fabric is Cognitum's retrieval and memory substrate — vector and graph search plus private agentic memory, delivered today by RuVector and Second Brain.
- **slug:** security-identity
- **label:** Security & Identity
- **layer:** core
- **tagline:** Cryptographic attestation and device identity — every action signs into RVF's tamper-evident witness chain, with Ed25519 key management for every fleet device.
- **body:** Security & Identity is Cognitum's attestation and device-identity layer: every action signs into RVF's tamper-evident witness chain, with Ed25519 key management for every fleet device.
- This is the cross-cutting Proof band underneath the perceive → reason → act → adapt loop, not a stage in it: Cognitum does not just execute actions, it proves who authorized them. Every step above signs into RVF — attestation for what was perceived, why the agent reasoned the way it did, and what it acted on. Tamper-evident, and provable to an auditor after the fact.
- That attestation primitive is delivered today by RVF.
- **label:** RVF
- **href:** /ruvstack/rvf
- **label:** Talk to an expert
- **href:** #talk-to-expert
- **title:** Security & Identity — Attestation & Device Identity | Cognitum RuvStack
- **description:** Security & Identity is Cognitum's attestation layer — every action signs into RVF's tamper-evident witness chain, with Ed25519 key management for every fleet device.
- **slug:** base-layer
- **label:** Base Layer
- **layer:** base
- **tagline:** CPUs, GPUs, NPUs, and edge silicon you already run — not a proprietary chip you have to adopt first.
- **body:** The Base Layer is the silicon RuvStack runs on: CPUs, GPUs, NPUs, and edge silicon you already run — not a proprietary chip you have to adopt first. It's accelerator-agnostic by design, and it's what every layer above it — Core Engine, Intelligence Layer, and the MetaHarness developer wedge — ultimately executes on.
- Inference is tuned to the accelerator itself, so silicon partners and buyers get edge-native performance without asking anyone to change hardware first. The five categories below are the same accelerator-agnostic story told for five kinds of silicon, not five different stories — the full version, with real capability detail, lives at Silicon Ecosystem & Accelerator Partners.
- **label:** Read the full accelerator-partner story
- **href:** /solutions/silicon
- **title:** Base Layer — Accelerator-Agnostic Silicon | Cognitum RuvStack
- **description:** The RuvStack Base Layer runs on CPUs, GPUs, NPUs, edge devices, and robotics/IoT silicon you already ship — accelerator-agnostic by design.
- **label:** CPUs
- **oneLiner:** Runs on the CPUs you already have — no proprietary chip required to adopt the stack.
- **label:** GPUs
- **oneLiner:** Tuned to your GPU, not a chip you have to buy to get started — accelerator-agnostic by design.
- **label:** NPUs
- **oneLiner:** Runs on NPUs and other edge-AI accelerators you already ship, with inference tuned to the silicon itself.
- **label:** Edge devices
- **oneLiner:** Edge-native by default — inference, retrieval, and orchestration run on the device itself, no cloud round-trip.
- **label:** Robotics & IoT
- **oneLiner:** Perception and action extend to robotics and IoT fleets running the same accelerator-agnostic stack.

_From bundle chunk `RuvStackDiagram-BWsoS9F2.js`:_

- **Orchestration:** Coordinates agents, tools, and governed execution across the stack.
- **Perception:** Turns physical-world signals into private, useful context at the edge.
- **Runtime:** Provides the local execution substrate that makes autonomy dependable.
- **Silicon:** Runs the stack on the compute and devices you already own or ship.
- **Reasoning:** Adds local inference, retrieval, and memory without exporting your data.
- **Proof:** Makes autonomous actions attributable, tamper-evident, and auditable.
- Developer Wedge
- **Developer Wedge:** Gives teams a practical entry point for scoring, guarding, and evolving agents.
- Hardware / Edge
- **Hardware / Edge:** Places sovereign intelligence where data is created and work happens.
- **label:** Signal
- **label:** Context
- **label:** Action
- **label:** Proof
- base
- base-layer
- **label:** Live system
- Role in the autonomy loop
- Implemented by
- **Implemented by:** Runs on
- Explore this layer
- Open full technical page
- **href:** /#talk-to-expert
- Discuss your architecture
- link
- wedge
- modal
- **aria-haspopup:** dialog


## Appendix 30 — /metaharness

Source: https://cognitum.one/metaharness

> Verbatim strings extracted from the page's JavaScript chunk (`MetaHarnessPage-CoSBkJGd.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- Copied
- Copy
- **href:** #talk-to-expert
- Talk to an expert
- **title:** Local
- **desc:** Runs entirely inside your own environment — nothing leaves your machine to install or start using it.
- **title:** Never runs your code
- **desc:** MetaHarness reads and reasons about your repository. It does not execute it.
- **title:** Never touches the model
- **desc:** No model weights, no fine-tuning, no data sent off for training. The assistant stays scoped to your environment.
- One command
- Any repository.
- A branded local assistant.
- **title:** Score
- **tag:** CI for AI agents
- **desc:** CI for AI agents — verify every agent change before it merges.
- **title:** Guard
- **tag:** Continuous trust monitoring
- **desc:** Continuous trust monitoring — watch agent behavior in production, not just at review time.
- **title:** Evolve
- **tag:** Self-improving harness
- **desc:** A self-improving harness — MetaHarness gets sharper the more your team uses it.
- **title:** aidefence Guard
- **tag:** Prompt-injection & PII defense
- **desc:** Prompt-injection and PII defense for every agent interaction.
- Expansion path
- Free to start.
- Ready to grow when you are.
- **href:** /marketplace
- View on Marketplace
- **href:** /marketplace
- Browse the Marketplace
- **href:** /freetokens
- Earn sponsored AI access
- **href:** #talk-to-expert
- Talk to an expert
- **applicationCategory:** DeveloperApplication
- **priceCurrency:** USD
- **url:** https://cognitum.one
- MetaHarness | Turn Any Repo Into a Local AI Assistant
- **content:** MetaHarness, local AI assistant, developer tools, AI coding agent, Cognitum, ruv-stack
- **href:** https://cognitum.one
- **content:** MetaHarness | Turn Any Repo Into a Local AI Assistant
- **content:** https://cognitum.one
- **content:** website


## Appendix 31 — /solutions and /solutions/:slug

Source: https://cognitum.one/solutions

> Verbatim strings extracted from the page's JavaScript chunk (`SolutionsIndexPage-nGqY4gYK.js, SolutionPage-C4b-UvFt.js, solutions-BlDFFk7G.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

_From bundle chunk `SolutionsIndexPage-nGqY4gYK.js`:_

- https://cognitum.one
- Camera-free, on-device edge AI for healthcare, elder care, retail, buildings, security, industrial safety, sleep health, and research — built on the Cognitum Seed.
- ${a}/solutions
- http
- Solutions by Industry | Cognitum Seed
- **content:** website
- **content:** Solutions by Industry | Cognitum Seed
- **content:** summary_large_image
- Solutions by industry
- The same camera-free, on-device Seed — bundled into a solution for your world. Pick the one that fits.
- **to:** /solutions/${e.slug}

_From bundle chunk `SolutionPage-C4b-UvFt.js`:_

- **placement:** hero
- **href:** #solution-contact
- **placement:** hero
- **to:** /order
- Buy a Seed
- ${t.label}-${i}
- https://cognitum.one/cf
- ${w}/sendContactEmail
- sleep-health
- Name is required
- Enter a valid email
- Solution: ${s.title} (/solutions/${s.slug})
- Organization: ${o.organization}
- (No additional message.)
- **method:** POST
- **Content-Type:** application/json
- consumer
- **consumer:** enterprise
- HTTP ${n.status}
- ${w}/saveNotifyLead
- **method:** POST
- **Content-Type:** application/json
- **source:** solution-lead
- **title:** Thanks — we'll be in touch
- **description:** Our team will follow up about your deployment shortly.
- **source:** solution_${s.slug}
- Solution lead submit failed:
- **title:** Couldn't send that
- **description:** Please try again, or email hello@cognitum.one directly.
- **name:** name
- Name
- **placeholder:** Your name
- **name:** email
- Work email
- **placeholder:** you@org.com
- **name:** organization
- Organization (optional)
- **placeholder:** Hospital, store, facility…
- **name:** message
- How can we help? (optional)
- **placeholder:** Tell us about your ${s.title.toLowerCase()} deployment — how many units, timeline, requirements…
- Sending…
- **to:** /order
- **placement:** form
- Or buy a Seed now
- Talk to us about
- Tell us about your deployment and our team will help you scope the right Seed setup — or buy a unit now and start today.
- https://cognitum.one
- ${b}/solutions/${t.slug}
- http
- **a:** ${b}${a}
- **content:** website
- **content:** summary_large_image
- What it does
- Each Seed runs these capabilities on-device — no cameras, no cloud.

_From bundle chunk `solutions-BlDFFk7G.js`:_

- 0 0 480 300
- healthcare
- elder-care
- retail
- smart-building
- security
- industrial
- sleep-health
- research
- **preserveAspectRatio:** xMidYMid meet
- **slug:** healthcare
- **title:** Smart Hospital & Clinical Monitoring
- **persona:** Hospital IT / Clinical Engineering Manager
- **heroTagline:** Contactless, camera-free continuous patient monitoring at the clinical bedside.
- **heroBullets:** Catch patient deterioration hours earlier
- No cameras in patient rooms — HIPAA-friendly by design
- Bedside monitoring with zero network dependency
- Plugs in and starts learning in minutes
- **valueProp:** Cognitum Seed watches over patients without cameras, wearables, or a cloud round-trip. Vital signs, sleep, breathing, cardiac, respiratory, gait, and seizure events are inferred on-device and surfaced in real time — no network dependency, no cloud latency, and a HIPAA-friendly edge-processing model where raw signal never leaves the room.
- **featuredCogIds:** health-monitor
- vital-trend
- cardiac-arrhythmia
- respiratory-distress
- sleep-apnea
- seizure-detect
- gait-analysis
- breathing-sync
- fall-detect
- **label:** cameras required
- **detail:** RF/CSI sensing — no imagery captured
- **value:** <50ms
- **label:** on-device inference
- **detail:** no cloud round-trip
- **value:** 24/7
- **label:** continuous monitoring
- **detail:** works through walls & bedding
- **ctaText:** Build your hospital stack
- **heroImage:** /solution-media/healthcare.webp
- **heroImageAlt:** Nurse checking on a patient at the hospital bedside
- **title:** Camera-Free Patient Monitoring | Cognitum for Hospitals
- **description:** Contactless, HIPAA-friendly bedside monitoring at the edge. Track vitals, sleep apnea, cardiac and respiratory events, gait and seizures — no cameras, no cloud, no wearables.
- **keywords:** contactless patient monitoring
- camera-free bedside monitoring
- edge vitals monitoring
- **slug:** elder-care
- **title:** Independent Living & Elder Care
- **persona:** Aged Care Provider / Family Caregiver
- **heroTagline:** Fall detection and overnight wellbeing monitoring that respects dignity — no cameras, nothing to wear.
- **heroBullets:** Automatic fall alerts — no button to press
- Dignity-first: no cameras, even in bathrooms
- Nothing to wear, charge, or remember
- Alerts reach family or staff in real time
- **valueProp:** Help residents and loved ones live independently for longer. Cognitum Seed detects falls, tracks gait decline, watches vital-sign trends, and listens for distress overnight — all without a camera in the room, anything worn on the body, or a button to press. Alerts reach staff or family in real time, processed entirely on-device so a person's most private hours stay private.
- **featuredCogIds:** fall-detect
- gait-analysis
- vital-trend
- health-monitor
- panic-motion
- seizure-detect
- snore-monitor
- breathing-sync
- respiratory-distress
- **value:** No button
- **label:** to press for help
- **detail:** automatic fall & distress alerts
- **value:** 0 cameras
- **label:** preserves dignity
- **detail:** RF sensing, no imagery, even in bathrooms
- **value:** Nothing
- **label:** to wear or charge
- **detail:** unlike pendants & wearables
- **ctaText:** Protect your residents
- **heroImage:** /solution-media/elder-care.webp
- **heroImageAlt:** Clinician sitting with an elderly patient
- **title:** Camera-Free Fall Detection & Elder Care Monitoring | Cognitum
- **description:** Automatic fall detection, gait-decline tracking, and overnight wellbeing monitoring for aged care and independent living — no cameras, no wearables, no buttons, all on-device.
- **keywords:** camera-free fall detection
- elder care monitoring no camera
- aged care fall sensor
- **slug:** retail
- **title:** Retail Intelligence
- **persona:** Retail Operations / Store Experience Manager
- **heroTagline:** Understand shopper behaviour in real time — without a single camera or any PII.
- **heroBullets:** See footfall, dwell & queues in real time
- Zero cameras, zero PII — nothing to govern
- Cut checkout waits and lost sales
- Live store insight, not next-day reports
- **valueProp:** Measure footfall, dwell, shelf engagement, queue wait, and table turnover directly on the sales floor. Cognitum Seed senses presence and movement patterns via RF — never imagery — so you get the operational signal you need with zero PII capture and no privacy review to clear.
- **featuredCogIds:** customer-flow
- dwell-heatmap
- shelf-engagement
- queue-length
- parking-occupancy
- **value:** 0 PII
- **label:** captured
- **detail:** no faces, no identities
- **value:** Real-time
- **label:** footfall & dwell
- **detail:** live, not next-day batch
- **value:** No cameras
- **label:** to install or govern
- **detail:** RF presence sensing
- **ctaText:** Explore retail Cogs
- **heroImage:** /solution-media/retail.webp
- **heroImageAlt:** Shoppers browsing a busy retail store
- **title:** Camera-Free Retail Analytics | Footfall, Dwell & Queue Sensing
- **description:** Real-time shopper analytics with zero cameras and zero PII. Measure footfall, dwell heatmaps, shelf engagement, queue length, and table turnover on the edge with Cognitum Seed.
- **keywords:** privacy-first retail analytics
- footfall counter no camera
- queue length sensor
- **slug:** smart-building
- **title:** Intelligent Buildings
- **persona:** Facilities Manager / Building Automation Engineer
- **heroTagline:** Presence-aware automation that cuts energy waste — and plugs into your BMS over MQTT.
- **heroBullets:** Cut energy waste with presence-aware control
- Plugs into your existing BMS over MQTT
- No camera infrastructure to install
- Room-level occupancy & utilisation data
- **valueProp:** Turn every room into a presence-aware zone without adding camera infrastructure. Cognitum Seed detects occupancy, meeting-room usage, HVAC presence, lighting zones, and elevator/foot traffic, then publishes straight into your existing building management system over MQTT — driving down energy spend and sharpening space-utilisation decisions.
- **featuredCogIds:** occupancy-zones
- meeting-room
- hvac-presence
- energy-audit
- elevator-count
- lighting-zones
- **value:** MQTT
- **label:** native BMS integration
- **detail:** drops into existing automation
- **value:** No cameras
- **label:** infrastructure needed
- **detail:** RF occupancy sensing
- **value:** Zone-level
- **label:** presence resolution
- **ctaText:** See building Cogs
- **heroImage:** /solution-media/smart-building.webp
- **heroImageAlt:** Smart commercial building with connected energy and security systems
- **title:** Presence-Aware Building Automation | Occupancy Sensing over MQTT
- **description:** Cut energy waste and optimise space with camera-free occupancy sensing. Cognitum Seed feeds HVAC, lighting, and meeting-room presence into your BMS over MQTT — no camera infrastructure.
- **keywords:** occupancy sensor MQTT
- HVAC presence detection
- space utilisation no camera
- **slug:** security
- **title:** Physical Security & Access Control
- **persona:** Physical Security Manager / Corporate Risk Officer
- **heroTagline:** Layered, privacy-respecting threat detection that flags anomalies — not identities.
- **heroBullets:** Flags anomalies, not identities
- Layered perimeter + interior detection
- Complements CCTV without storing video
- Earlier warning, fewer false alarms
- **valueProp:** Complement your CCTV with a sensing layer that detects intrusion, tailgating, loitering, perimeter breaches, anomalous behaviour, weapons, and panic motion — without storing video or recognising people. Cognitum Seed flags what matters and forwards an alert, so you get earlier warning while sidestepping the privacy and storage burden of more cameras.
- **featuredCogIds:** intrusion
- tailgating
- loitering
- perimeter-breach
- behavioral-profiler
- weapon-detect
- panic-motion
- gunshot-detect
- glass-break
- **value:** No video
- **label:** stored
- **detail:** anomalies, not footage
- **value:** Anomalies
- **label:** not identities
- **detail:** privacy-respecting by design
- **value:** Layered
- **label:** perimeter + interior
- **detail:** complements existing CCTV
- **ctaText:** Review security Cogs
- **heroImage:** /solution-media/security.webp
- **heroImageAlt:** Security operator monitoring anomaly detection in a control room
- **title:** Privacy-Respecting Physical Security | Intrusion & Tailgating Detection
- **description:** Layered perimeter and interior threat detection that complements CCTV without storing video. Detect intrusion, tailgating, loitering, weapons, and panic motion on the edge with Cognitum Seed.
- **keywords:** tailgating detection no camera
- perimeter breach sensor
- privacy physical security
- **slug:** industrial
- **title:** Industrial Safety & Compliance
- **persona:** EHS Manager / Plant Safety Officer
- **heroTagline:** Real-time safety monitoring for high-hazard environments — running offline on the plant floor.
- **heroBullets:** OSHA-aligned confined-space monitoring
- Forklift–pedestrian proximity alerts
- ISO 14644 cleanroom compliance
- Runs 100% offline on the plant floor
- **valueProp:** Keep workers safe and audits clean with edge monitoring built for hazardous environments. Cognitum Seed delivers OSHA-aligned confined-space monitoring, forklift–pedestrian proximity alerts, ISO 14644 cleanroom compliance, livestock monitoring, and structural vibration sensing — all running offline, with no dependency on plant network uptime.
- **featuredCogIds:** forklift-proximity
- ppe-compliance
- confined-space
- clean-room
- livestock-monitor
- structural-vibration
- **value:** OSHA
- **label:** confined-space aligned
- **detail:** continuous occupancy & atmosphere watch
- **value:** ISO 14644
- **label:** cleanroom compliance
- **detail:** particulate & occupancy monitoring
- **value:** 100% offline
- **label:** on the plant floor
- **detail:** no network dependency
- **ctaText:** See industrial Cogs
- **heroImage:** /solution-media/industrial.webp
- **heroImageAlt:** Worker in safety gear on a plant floor with monitoring overlays
- **title:** Industrial Safety Monitoring | Confined Space, Forklift & Cleanroom
- **description:** OSHA-aligned confined-space monitoring, forklift–pedestrian proximity alerts, and ISO 14644 cleanroom compliance — all running offline on the plant floor with Cognitum Seed.
- **keywords:** confined space monitoring OSHA
- forklift pedestrian proximity
- ISO 14644 cleanroom sensor
- **slug:** sleep-health
- **title:** Privacy-First Home & Sleep Health
- **persona:** Individual consumer / Telehealth Provider
- **heroTagline:** Clinically meaningful sleep and vitals tracking — zero cameras, zero subscriptions, all on-device.
- **heroBullets:** Clinical-grade sleep & vitals tracking
- No wearable, no camera, no subscription
- Every reading stays on the device
- A real alternative to bedroom wearables
- **valueProp:** A genuine alternative to wearables for the bedroom. Cognitum Seed tracks sleep stages, breathing, apnea events, and vital signs without anything on your body, any camera in the room, or any subscription — and every reading stays on the device. The same edge model telehealth providers can trust is the one you can put on your nightstand.
- **featuredCogIds:** health-monitor
- dream-stage
- sleep-apnea
- breathing-sync
- snore-monitor
- vital-trend
- **value:** $0/mo
- **label:** no subscription
- **detail:** buy once, own it
- **value:** On-device
- **label:** data never leaves
- **detail:** no cloud account required
- **value:** No wearable
- **label:** nothing on your body
- **detail:** sleep naturally
- **ctaText:** Start sleeping smarter
- **heroImage:** /solution-media/sleep-health.webp
- **heroImageAlt:** Person sleeping peacefully with on-device sleep-tracking insights
- **title:** Private Sleep & Vitals Tracking | No Camera, No Wearable, No Cloud
- **description:** Clinically meaningful sleep stage and vital sign tracking that stays on-device. No cameras, no wearables, no subscription — a real alternative to wearables for the bedroom.
- **keywords:** contactless sleep tracker
- no wearable sleep apnea
- private vitals monitor
- **slug:** research
- **title:** Edge AI Research Platform
- **persona:** Academic Researcher / Hardware Hacker / AI Engineer
- **heroTagline:** A ready-made edge inference testbed for novel CSI-based sensing research — on a $10 ESP32.
- **heroBullets:** 17-keypoint pose estimation through walls
- Emotion, gesture & sign-language inference
- Exotic CSI signal-processing primitives
- Runs on a $10 ESP32 — a fully open testbed
- **valueProp:** Skip the rig-building and start experimenting. Cognitum Seed ships as an open edge-inference testbed for CSI-based sensing: 17-keypoint pose estimation through walls (RuView WiFi DensePose), emotion inference, sign-language recognition, dynamic-time-warping gesture learning, and exotic signal-processing primitives — all running on commodity ESP32 hardware you can buy for ~$10.
- **featuredCogIds:** ruview-densepose
- emotion-detect
- gesture-language
- ghost-hunter
- happiness-score
- dtw-gesture-learn
- gesture
- anomaly-attractor
- hyperbolic-space
- **value:** 17-keypoint
- **label:** pose through walls
- **detail:** WiFi CSI DensePose
- **value:** ~$10
- **label:** ESP32 hardware
- **detail:** commodity, reproducible
- **value:** Open
- **label:** inference testbed
- **detail:** bring your own experiments
- **ctaText:** Get the research kit
- **heroImage:** /solution-media/research.webp
- **heroImageAlt:** Engineer working with Cognitum edge devices at a research bench
- **title:** Edge AI Research Platform | WiFi CSI Pose Estimation on ESP32
- **description:** A ready-made edge inference testbed for CSI-based sensing research: 17-keypoint pose estimation through walls, emotion inference, gesture recognition, and exotic signal primitives on a $10 ESP32.
- **keywords:** WiFi CSI pose estimation
- ESP32 edge AI research
- through wall sensing testbed
- **slug:** defense
- **title:** Mission AI for Defense
- **persona:** Defense Program Manager / Mission Systems Engineer
- **heroTagline:** Mission AI that runs disconnected, at the edge, with cryptographic provenance for every decision.
- **heroBullets:** Runs fully disconnected — no WAN link required
- Cryptographic provenance signed into RVF for every decision
- Edge-native inference tuned to mission hardware
- Auditable from perception to action, after the fact
- **valueProp:** Cognitum runs mission AI fully disconnected at the tactical edge — perceiving, reasoning, and acting with no cloud round-trip and no WAN-link dependency. Every decision signs into RVF, Cognitum's cryptographic witness chain, so mission commanders and auditors can verify what the agent perceived, why it reasoned the way it did, and what it acted on — provable after the fact, not just logged.
- **featuredCogIds:** perimeter-breach
- weapon-detect
- audit-logger
- **label:** WAN dependency
- **detail:** runs fully disconnected at the edge
- **value:** Cryptographic
- **label:** provenance per decision
- **detail:** signed into RVF, tamper-evident
- **value:** Edge-native
- **label:** mission inference
- **detail:** no cloud round-trip required
- **heroImage:** /solution-media/defense.webp
- **heroImageAlt:** Mission systems operator monitoring a tactical HUD display in an aircraft cockpit at dusk
- **ctaText:** Talk to a defense specialist
- **title:** Mission AI for Defense | Disconnected, Attested Edge Intelligence
- **description:** Mission AI that runs fully disconnected at the tactical edge, with cryptographic provenance signed into RVF for every decision — provable to an auditor after the fact.
- **keywords:** disconnected edge AI defense
- mission AI cryptographic provenance
- tactical edge inference
- **slug:** financial-services
- **title:** Financial Services & Regulated Data
- **persona:** CISO / Head of AI Governance, Financial Services
- **heroTagline:** Reason over sensitive data inside your own boundary, with an attested trail for every model output.
- **heroBullets:** Reasoning stays inside your own network boundary
- An attested trail for every model output
- No sensitive data leaves the facility to reach a cloud model
- Signed provenance an auditor can verify after the fact
- **valueProp:** Cognitum reasons over sensitive financial data entirely inside your own network boundary — no cloud round-trip, no third-party model call. Every output signs into RVF, Cognitum's cryptographic witness chain, giving compliance and audit teams an attested trail for what the model saw, why it reasoned the way it did, and what it produced.
- **featuredCogIds:** rag-local
- audit-logger
- prompt-shield
- **value:** In-boundary
- **label:** reasoning
- **detail:** sensitive data never leaves your network
- **value:** Attested
- **label:** trail per output
- **detail:** signed into RVF, tamper-evident
- **label:** third-party model calls
- **detail:** no cloud round-trip for sensitive data
- **heroImage:** /solution-media/financial-services.webp
- **heroImageAlt:** Financial market data charts and candlestick trends overlaid on a city skyline
- **ctaText:** Talk to a financial services specialist
- **title:** Financial Services AI | In-Boundary Reasoning, Attested Outputs
- **description:** Reason over sensitive financial data inside your own network boundary, with a cryptographically attested trail for every model output — verifiable by auditors after the fact.
- **keywords:** financial services AI governance
- attested model outputs
- in-boundary AI reasoning
- **slug:** silicon
- **title:** Silicon Ecosystem & Accelerator Partners
- **persona:** Silicon Partner / Accelerator Platform Engineer
- **heroTagline:** Edge-native inference tuned to the accelerator, not the other way around.
- **heroBullets:** Edge-native inference tuned to your accelerator
- Runs on CPUs, GPUs, NPUs, and edge silicon you already ship
- No proprietary chip required to adopt the stack
- Accelerator-agnostic by design
- **valueProp:** Cognitum's RuvStack runtime is accelerator-agnostic by design — CPUs, GPUs, NPUs, and edge silicon you already run, not a proprietary chip you have to adopt first. Inference is tuned to the accelerator itself, so silicon partners get edge-native performance without asking customers to change hardware.
- **featuredCogIds:** flash-attention
- temporal-compress
- cognitive-pipeline
- **value:** Accelerator-agnostic
- **label:** by design
- **detail:** CPUs, GPUs, NPUs, edge silicon
- **value:** Edge-native
- **label:** inference tuning
- **detail:** tuned to the accelerator, not the other way around
- **label:** proprietary chip required
- **detail:** runs on silicon you already ship
- **heroImage:** /solution-media/silicon.webp
- **heroImageAlt:** Aerial view of a dense silicon chip die rendered as a glowing purple circuit cityscape
- **ctaText:** Talk to a silicon partnerships specialist
- **title:** Silicon Ecosystem Partners | Accelerator-Agnostic Edge Inference
- **description:** Edge-native inference tuned to the accelerator — CPUs, GPUs, NPUs, and edge silicon you already run. No proprietary chip required to adopt the RuvStack runtime.
- **keywords:** accelerator-agnostic edge AI
- silicon partner edge inference
- edge-native AI runtime


## Appendix 32 — /use-cases (index, category and detail templates)

Source: https://cognitum.one/use-cases

> Verbatim strings extracted from the page's JavaScript chunk (`UseCasesIndexPage-Bj8RcVPl.js, UseCaseCategoryPage-DR7xrZ3T.js, UseCasePage-D2dBM2OZ.js, use-cases-DM07E8Gh.js, UseCaseDirectory-DqoB_Ne7.js, UseCaseCard-CTF5Nt29.js, CategoryCard-BjgwHu2H.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

_From bundle chunk `UseCasesIndexPage-Bj8RcVPl.js`:_

- https://cognitum.one
- Use Cases | Cognitum
- Browse 276 real-world deployments — from smart-city pedestrian counters to industrial SCADA systems — each enhanced with Cognitum's on-device intelligence layer.
- ${g}/use-cases
- **content:** website
- **content:** summary_large_image
- Use Cases
- 276 real-world deployments, each paired with a Cognitum intelligence layer — from smart-city pedestrian counters to industrial SCADA augmentation.
- Browse by category
- All use cases
- Ready to add intelligence to your deployment?
- Every use case here runs on the Cognitum Seed — a self-learning edge node that plugs in and starts learning immediately.
- **to:** /order
- Order a Seed
- **href:** /#talk-to-expert
- Talk to us

_From bundle chunk `UseCaseCategoryPage-DR7xrZ3T.js`:_

- https://cognitum.one
- ${u}/use-cases/${r.slug}
- ${r.title} Use Cases | Cognitum
- **content:** website
- **content:** summary_large_image
- **label:** Use Cases
- **to:** /use-cases

_From bundle chunk `UseCasePage-D2dBM2OZ.js`:_

- Topology Diagram
- Network topology for
- — a reference deployment enhanced with the Cognitum intelligence layer.
- smart-city
- industrial-automation
- energy-utilities
- ~hue
- smart-city
- industrial-automation
- energy-utilities
- ${t.cognitumTitle} ${t.title} ${t.overview.slice(0,280)}
- mesh
- hsl(${ve(t.slug,t.categorySlug)} 72% 66%)
- /use-case-art/${t.slug}-${i}.svg
- **cognitumTitle:** ${i==="wave"?"Signal field":"Sensing network"} illustration for ${t.cognitumTitle}
- Cognitum Enhancements
- **ruview:** /ruview
- **ruvector:** /ruvector
- **ruvector:** RuVector
- **ruview:** RuView
- **ruvllm:** RuVLLM
- **ruflo:** Ruflo
- **rvf:** RVF
- agentic-flow
- **agentic-flow:** Agentic Flow
- cognitum-seed
- **cognitum-seed:** Cognitum Seed
- Tools Deployed
- smart-city
- **label:** Smart city — Wikipedia
- **url:** https://en.wikipedia.org/wiki/Smart_city
- **label:** ITU-T Smart Sustainable Cities
- **url:** https://www.itu.int/en/ITU-T/ssc/Pages/default.aspx
- **label:** ISO 37120 — Indicators for city services and quality of life
- **url:** https://www.iso.org/standard/68498.html
- industrial-automation
- **label:** IEC 62264 — Enterprise-control system integration
- **url:** https://www.iec.ch/homepage
- **label:** IEEE Industrial Electronics Society
- **url:** https://www.ieee-ies.org/
- **label:** ISA — International Society of Automation
- **url:** https://www.isa.org/
- energy-utilities
- **label:** International Energy Agency
- **url:** https://www.iea.org/
- **label:** U.S. Department of Energy — Office of Electricity
- **url:** https://www.energy.gov/oe/office-electricity
- **label:** NERC — North American Electric Reliability Corporation
- **url:** https://www.nerc.com/
- **label:** ITS — Intelligent Transportation Systems (US DOT)
- **url:** https://www.its.dot.gov/
- **label:** UNECE — Transport Division
- **url:** https://unece.org/transport
- **label:** IEEE Intelligent Transportation Systems Society
- **url:** https://www.ieee-itss.org/
- **label:** National Retail Federation
- **url:** https://nrf.com/
- **label:** GS1 — Global supply chain standards
- **url:** https://www.gs1.org/
- **label:** Retail technology — Wikipedia
- **url:** https://en.wikipedia.org/wiki/Retail_technology
- **label:** NIST Cybersecurity Framework
- **url:** https://www.nist.gov/cyberframework
- **label:** IEEE Communications Society
- **url:** https://www.comsoc.org/
- **label:** ISO/IEC 27001 — Information security management
- **url:** https://www.iso.org/isoiec-27001-information-security.html
- **keyword:** SCADA
- **label:** SCADA — Wikipedia
- **url:** https://en.wikipedia.org/wiki/SCADA
- **keyword:** Modbus
- **label:** Modbus protocol specification
- **url:** https://modbus.org/specs.php
- **keyword:** EV charging
- **label:** IEA — Global EV Outlook
- **url:** https://www.iea.org/reports/global-ev-outlook-2024
- **keyword:** electric vehicle
- **label:** IEA — Global EV Outlook
- **url:** https://www.iea.org/reports/global-ev-outlook-2024
- **keyword:** CCTV
- **label:** Closed-circuit television — Wikipedia
- **url:** https://en.wikipedia.org/wiki/Closed-circuit_television
- **keyword:** surveillance
- **label:** Video surveillance — Wikipedia
- **url:** https://en.wikipedia.org/wiki/Surveillance
- **keyword:** 5G
- **label:** ITU — 5G/IMT-2020
- **url:** https://www.itu.int/en/ITU-R/study-groups/rsg5/rwp5d/imt-2020/Pages/default.aspx
- **keyword:** predictive maintenance
- **label:** Predictive maintenance — Wikipedia
- **url:** https://en.wikipedia.org/wiki/Predictive_maintenance
- **keyword:** water
- **label:** WHO — Drinking-water quality guidelines
- **url:** https://www.who.int/publications/i/item/9789241549950
- **keyword:** wastewater
- **label:** US EPA — Wastewater management
- **url:** https://www.epa.gov/npdes/municipal-wastewater
- **keyword:** solar
- **label:** IEA — Solar energy
- **url:** https://www.iea.org/energy-system/renewables/solar-pv
- **keyword:** photovoltaic
- **label:** IEA — Solar energy
- **url:** https://www.iea.org/energy-system/renewables/solar-pv
- **keyword:** fleet
- **label:** Fleet management — Wikipedia
- **url:** https://en.wikipedia.org/wiki/Fleet_management
- **keyword:** telematics
- **label:** Telematics — Wikipedia
- **url:** https://en.wikipedia.org/wiki/Telematics
- **keyword:** cold chain
- **label:** Cold chain — Wikipedia
- **url:** https://en.wikipedia.org/wiki/Cold_chain
- **keyword:** ATM
- **label:** ATM (banking) — Wikipedia
- **url:** https://en.wikipedia.org/wiki/ATM_(card)
- **keyword:** digital signage
- **label:** Digital signage — Wikipedia
- **url:** https://en.wikipedia.org/wiki/Digital_signage
- **keyword:** smart parking
- **label:** Smart parking — Wikipedia
- **url:** https://en.wikipedia.org/wiki/Smart_parking
- **keyword:** renewable energy
- **label:** IEA — Renewables
- **url:** https://www.iea.org/energy-system/renewables
- **keyword:** wind
- **label:** IEA — Wind energy
- **url:** https://www.iea.org/energy-system/renewables/wind
- **keyword:** fire detection
- **label:** Fire detection — NFPA
- **url:** https://www.nfpa.org/codes-and-standards/nfpa-72-standard-development/72
- **keyword:** access control
- **label:** Access control — Wikipedia
- **url:** https://en.wikipedia.org/wiki/Access_control
- **keyword:** GPS tracking
- **label:** GPS — Wikipedia
- **url:** https://en.wikipedia.org/wiki/Global_Positioning_System
- **keyword:** IoT
- **label:** Internet of Things — IEEE
- **url:** https://iot.ieee.org/
- **keyword:** machine learning
- **label:** Machine learning — Wikipedia
- **url:** https://en.wikipedia.org/wiki/Machine_learning
- **keyword:** edge computing
- **label:** Edge computing — Wikipedia
- **url:** https://en.wikipedia.org/wiki/Edge_computing
- ${t.title} ${t.overview.slice(0,200)} ${t.cognitumTools.join(" ")}
- Learn More
- https://cognitum.one/cf
- ${O}/sendContactEmail
- Name is required
- Enter a valid email
- Use case: ${t.cognitumTitle} (/use-cases/${t.categorySlug}/${t.slug})
- Organization: ${o.organization}
- (No additional message.)
- **method:** POST
- **Content-Type:** application/json
- **inquiryType:** enterprise
- HTTP ${n.status}
- ${O}/saveNotifyLead
- **method:** POST
- **Content-Type:** application/json
- **source:** use-case-lead
- **title:** Thanks — we'll be in touch
- **description:** Our team will follow up about your deployment shortly.
- **source:** use_case_${t.slug}
- Use case lead submit failed:
- **title:** Couldn't send that
- **description:** Please try again, or email hello@cognitum.one directly.
- **name:** name
- Name
- **placeholder:** Your name
- **name:** email
- Work email
- **placeholder:** you@org.com
- **name:** organization
- Organization (optional)
- **placeholder:** Company, city department, facility…
- **name:** message
- How can we help? (optional)
- **placeholder:** Tell us about your ${t.category.toLowerCase()} deployment — scale, timeline, requirements…
- Sending…
- Talk to our team
- **to:** /order
- **placement:** form
- Or buy a Seed now
- Deploy this in your environment
- Tell us about your
- deployment and our team will help you scope the right Seed setup — or order a unit today and start learning immediately.
- **to:** /order
- Order a Seed
- **href:** /#talk-to-expert
- Talk to us
- Related Use Cases
- **to:** /use-cases/${t.categorySlug}
- All
- https://cognitum.one
- ')]]|s|$)/g)?.map(s=>s.trim())??[t.trim()],r=[];for(let s=0;s<l.length;s+=i)r.push(l.slice(s,s+i).join(
- ));return r.filter(Boolean)}function Bt(){const{category:t=
- ,slug:i=
- }=F(),[a,l]=j.useState(!1);if(j.useEffect(()=>{le().then(()=>l(!0))},[]),!a)return e.jsx(
- ,{className:
- ,{children:m}),e.jsx(
- ,{name:
- ,content:n}),e.jsx(
- ,{rel:
- ,href:o}),e.jsx(
- ,{property:
- ,content:
- }),e.jsx(
- ,{property:
- ,content:m}),e.jsx(
- ,{property:
- ,content:n}),e.jsx(
- ,{property:
- ,content:o}),r.hasTopology&&e.jsx(
- ,{property:
- ,content:N}),e.jsx(
- ,{name:
- ,content:
- }),r.hasTopology&&e.jsx(
- ,{name:
- ,content:N})]}),e.jsx(R,{}),e.jsxs(
- ,{children:[e.jsx(
- ,{className:
- ,children:e.jsxs(
- ,{className:
- ,children:[e.jsx(D,{items:[{label:
- ,to:
- },{label:s.title,to:`/use-cases/${s.slug}`},{label:r.cognitumTitle}]}),e.jsx(
- ,{className:
- ,children:r.category}),e.jsx(
- ,{className:
- ,children:r.cognitumTitle}),e.jsx(
- ,{className:
- ,children:r.highlights.split(`
- )[0]}),e.jsxs("div",{className:"mt-8 flex flex-col items-start gap-3 sm:flex-row",children:[e.jsx("a",{href:"#use-case-contact",className:"inline-flex items-center gap-2 rounded-lg bg-primary px-6 py-3 text-sm font-semibold text-primary-foreground transition-colors hover:bg-primary/90",children:"Talk to our team"}),e.jsx("a",{href:"/order",className:"inline-flex items-center gap-2 rounded-lg border border-border bg-secondary/50 px-6 py-3 text-sm font-semibold text-foreground transition-colors hover:bg-secondary",children:"Buy a Seed"})]})]})}),e.jsx(we,{useCase:r}),e.jsxs("section",{className:"mx-auto max-w-5xl px-6 py-12",children:[e.jsx("h2",{className:"mb-6 text-2xl font-bold text-foreground sm:text-3xl",children:"Overview"}),e.jsxs("div",{className:"grid gap-8 lg:grid-cols-[minmax(0,1fr)_18rem] lg:gap-12",children:[e.jsx("div",{className:"max-w-prose",children:M(r.overview).map((d,p)=>e.jsx("p",{className:p===0?"mb-4 text-lg leading-relaxed text-foreground":"mb-4 leading-relaxed text-muted-foreground",children:d},p))}),e.jsxs("aside",{className:"lg:sticky lg:top-28 lg:self-start",children:[e.jsx(T,{useCase:r,variant:"mesh",index:0}),r.cognitumTools.length>0&&e.jsx("div",{className:"mt-4 flex flex-wrap gap-1.5",children:r.cognitumTools.map(d=>e.jsx("span",{className:"rounded-full border border-border bg-secondary/40 px-2.5 py-1 text-xs font-medium text-muted-foreground",children:d},d))})]})]})]}),e.jsx(Ee,{useCase:r}),e.jsxs("section",{className:"mx-auto max-w-5xl px-6 py-12 border-t border-border/50",children:[e.jsx("h2",{className:"mb-6 text-2xl font-bold text-foreground sm:text-3xl",children:"How Cognitum Enhances This Deployment"}),e.jsxs("div",{className:"grid gap-8 lg:grid-cols-[18rem_minmax(0,1fr)] lg:gap-12",children:[e.jsx("aside",{className:"order-last lg:order-first lg:sticky lg:top-28 lg:self-start",children:e.jsx(T,{useCase:r,variant:"wave",index:1})}),e.jsx("div",{className:"max-w-prose",children:M(r.howEnhances).map((d,p)=>e.jsx("p",{className:"mb-4 leading-relaxed text-muted-foreground",children:d},p))})]})]}),e.jsx("div",{className:"border-t border-border/50",children:e.jsx(Ce,{useCase:r})}),e.jsx("div",{className:"border-t border-border/50",children:e.jsx(Oe,{useCase:r})}),e.jsx(ze,{useCase:r}),e.jsx("div",{className:"border-t border-border/50",children:e.jsx(Re,{useCase:r})})]}),e.jsx(W,{hideAffiliate:!0})]})}export{Bt as default};

_From bundle chunk `use-cases-DM07E8Gh.js`:_

- smart-city
- **smart-city:** Smart City
- industrial-automation
- **industrial-automation:** Industrial & Automation
- energy-utilities
- **energy-utilities:** Energy & Utilities
- **transportation:** Transportation
- **retail:** Retail
- **enterprise:** Enterprise
- smart-city
- **smart-city:** From pedestrian counting and smart parking to public-safety cameras and environmental monitoring, Cognitum Seed brings on-device intelligence to the 98 scenarios that make cities more liveable — no cloud latency, no raw-video egress.
- industrial-automation
- **industrial-automation:** Predictive maintenance, SCADA augmentation, hazardous-area surveillance and automated quality control: 75 industrial deployments where Cognitum's self-learning edge layer reduces downtime and keeps data inside the facility.
- energy-utilities
- **energy-utilities:** Solar and wind monitoring, grid-edge anomaly detection, water/wastewater automation, EV charging management — 33 use cases where the Seed's continuous learning loop improves efficiency and resilience across the energy stack.
- **transportation:** Fleet telematics, port logistics, cold-chain monitoring, vehicle tracking and driver-behaviour analytics: 27 deployments where Cognitum turns connected transport assets into self-learning edge nodes.
- **retail:** Queue management, digital signage, inventory robotics, ATM fraud detection and loss prevention: 23 retail scenarios where Cognitum's camera-free sensing and on-device AI turn store infrastructure into intelligent, privacy-preserving assets.
- **enterprise:** Building access control, office occupancy analytics, IT-room monitoring and enterprise-grade network automation: 20 deployments where Cognitum extends your corporate infrastructure with self-learning edge intelligence — zero cloud dependency.
- Content not loaded. Call ensureContentLoaded() before getUseCase() on leaf pages.
- smart-city
- industrial-automation
- energy-utilities
- transportation
- retail
- enterprise
- smart-city
- industrial-automation
- energy-utilities
- Expected ≥272 use cases, got ${r.length} (regenerate the manifest)
- Use case "${t.slug}" has unknown categorySlug "${t.categorySlug}"
- /use-case-media/
- Use case "${t.slug}" has invalid diagram path "${t.diagram}"
- Category "${t}" expected ${o} use cases, got ${a}
- Duplicate use-case slug: "${t.slug}"

_From bundle chunk `UseCaseDirectory-DqoB_Ne7.js`:_

- **haystack:** ${a.cognitumTitle} ${a.title} ${a.category} ${a.cognitumTools.join(" ")}
- category
- **placeholder:** Search ${u} use cases…
- All (
- **aria-live:** polite
- **aria-atomic:** true
- Showing ${p} of ${u}
- ${u} use cases
- Load more (
- remaining)
- No use cases found
- Try adjusting your search or clearing the filter.

_From bundle chunk `UseCaseCard-CTF5Nt29.js`:_

- smart-city
- industrial-automation
- energy-utilities
- smart-city
- industrial-automation
- energy-utilities
- **to:** /use-cases/${e.categorySlug}/${e.slug}

_From bundle chunk `CategoryCard-BjgwHu2H.js`:_

- smart-city
- industrial-automation
- energy-utilities
- **to:** /use-cases/${e.slug}


## Appendix 33 — /learn (index)

Source: https://cognitum.one/learn

> Verbatim strings extracted from the page's JavaScript chunk (`LearnPage-DmcJFU8p.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- /learn/search-index.json
- **Accept:** application/json
- presence-detection
- **presence-detection:** presence-spatial
- spatial-intelligence
- **spatial-intelligence:** presence-spatial
- vector-search
- **vector-search:** vector-memory
- agent-systems
- **agent-systems:** agents-developers
- enterprise-ai
- **enterprise-ai:** enterprise-services
- an
- and
- are
- as
- for
- from
- guide
- how
- in
- is
- of
- on
- or
- the
- to
- using
- what
- with
- explained
- complete
- introduction
- overview
- wifi
- ${r.title} ${r.tags.join(" ")}
- ${e.title} ${e.tags.join(" ")}
- other
- ${r.title}. ${r.description}. ${r.tags.join(" ")} ${r.cluster}
- euclidean
- **label:** RuView & WiFi
- **label:** Seed & Edge AI
- **label:** Presence & Spatial
- **label:** RuVector & Memory
- **label:** Agents & MCP
- **label:** MetaHarness & Trust
- **label:** MetaLLM & ruFlo
- **label:** Enterprise Services
- en-US
- **month:** short
- **day:** numeric
- **year:** numeric
- **href:** /learn/${r.slug}/
- Updated
- loading
- idle
- ready
- empty
- idle
- ready
- **ready:** off
- off
- warming
- ready
- Cognitum Learn — Agents, Models, Memory, Edge AI & Services
- **content:** Practical guides for Cognitum agents, model routing, memory, trust, edge AI, developer integrations, and enterprise implementation services.
- **href:** https://cognitum.one/learn/
- **content:** The Cognitum Library
- **content:** Practical guides across the Cognitum stack, from MetaHarness and MetaLLM to RuVector, RuView, Seed, APIs, and professional services.
- **content:** https://cognitum.one/learn/
- **content:** website
- The Cognitum Library
- Build and operate
- trustworthy AI systems
- Practical tutorials, comparisons, and implementation playbooks for agents, model routing, memory, trust, sensing, edge systems, developer integrations, and enterprise delivery.
- ready
- **placeholder:** Search guides — try “model routing policy” or “local agent memory”
- Escape
- Search powered by
- **to:** /ruvector
- RuVector
- — running in your browser.
- warming
- Warming up semantic index…
- ready
- Semantic index ready.
- Browse by capability
- ready
- loading
- empty
- The library is being stocked
- The library covers the full Cognitum stack and the work required to deploy it well. While the shelves fill, start with
- **to:** /metaharness
- MetaHarness
- or the
- **to:** /developers
- developer portal
- ready
- **aria-live:** polite
- ${x.length} result${x.length===1?"":"s"} for “${d}”${h.semantic?" · semantic":""}
- ${x.length} guide${x.length===1?"":"s"}${a?" in this topic":" in the library"}
- Nothing on that shelf yet. Try another topic or a broader search — unanswered searches tell us what to write next.
- Library articles are written with AI assistance, pass automated evidence and duplication gates, and trace product claims to maintained sources.


## Appendix 34 — /stories

Source: https://cognitum.one/stories

> Verbatim strings extracted from the page's JavaScript chunk (`StoriesPage-QUtu8jMt.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- **name:** Muhammad Awais
- **title:** AI Researcher
- **quote:** RuView hit GitHub trending with 828 stars in 24 hours and the capability list is genuinely surprising.
- **postUrl:** https://lnkd.in/p/gDDqvPuY
- **screenshotUrl:** /stories/muhammad-awais.png
- **name:** Ofer Shaal
- **title:** Agentic Engineer | Open Source Advocate
- **quote:** DOOM just hit 35 FPS running fully on the Cognitum One Seed. The game runs 100% on the Seed and your phone or computer provides just the display and input.
- **postUrl:** https://lnkd.in/p/gsrNqvYX
- **screenshotUrl:** /stories/ofer-shaal.png
- **name:** Catherine Ordun
- **title:** Public Sector
- **company:** WebAI
- **quote:** I'm extremely interested to test this out. Kudos for making this open source. I remember over a decade ago reading a paper on this kind of research. Can't believe it's already OS and can be done cheaply.
- **postUrl:** https://lnkd.in/p/gMPAW-F4
- **screenshotUrl:** /stories/catherine-ordun.png
- **name:** Mondweep Chakravorty
- **title:** Director, Enterprise AI & Transformation
- **quote:** Using the Cognitum Seed's built-in SHA-256 witness chain, I created a tamper-evident record of the system's performance.
- **postUrl:** https://lnkd.in/p/gwcVUap9
- **screenshotUrl:** /stories/mondweep-chakravorty.png
- **name:** Trey Hopton-Jones
- **title:** Senior Systems Manager
- **company:** Anthem Memory Care
- **quote:** After hovering over the buy button for a couple of weeks, I finally pulled the trigger on a Cognitum Seed. It uses WiFi signals to detect presence, movement, breathing rate, heart rate, and falls - no cameras, no wearables, everything processed locally on the device.
- **postUrl:** https://lnkd.in/p/gzqu45Wc
- **screenshotUrl:** /stories/trey-hopton-jones.png
- **name:** Ian McGraw
- **title:** Automation & AI Specialist
- **quote:** It's not just another gadget. It's the hardware foundation for truly private, ambient intelligence, the kind that lives where the action actually happens: at the edge.
- **postUrl:** https://lnkd.in/p/ghWWjTpr
- **screenshotUrl:** /stories/ian-mcgraw.png
- **name:** Dusan Sula
- **title:** Agentic Developer & Architect
- **quote:** When you look at projects like Cognitum One Seed, this is exactly the architecture that defines a new era.
- **postUrl:** https://lnkd.in/p/gTtWm2R9
- **screenshotUrl:** /stories/dusan-sula.png
- **name:** Daniel Vedovato
- **title:** NOC Engineer
- **quote:** RuView takes WiFi sensing out of the lab and makes it readable in an edge, privacy-first and open-source key.
- **postUrl:** https://lnkd.in/p/gBXW3--w
- **screenshotUrl:** /stories/daniel-vedovato.png
- **name:** Paul Levy
- **title:** Conversational Platform Architect (former AWS)
- **quote:** Received my Cognitum Seed from Reuven Cohen last week, and set it up on Sunday in under 30 minutes. The right product at the right time.
- **postUrl:** https://lnkd.in/p/ga3-8KZt
- **screenshotUrl:** /stories/paul-levy.png
- **name:** Christian Dalager
- **title:** Software Architect
- **quote:** You can connect sensors to the exposed io pins in the small enclosure and then you have arrived at the frontier where IoT and AI and edge computing merge.
- **postUrl:** https://lnkd.in/p/gw2zh6ua
- **screenshotUrl:** /stories/christian-dalager.png
- **name:** Aseet Patel
- **title:** Founder & CEO
- **postUrl:** https://www.linkedin.com/posts/aipatentlawyer_the-future-is-here-thank-you-reuven-cohen-share-7464322465268404224-Gpjv/
- **sourceSummary:** Received his SEED to activate a fully localized AI monitoring system (AI legal-tech founder).
- **name:** Bilel Eljaamii
- **title:** Software Engineer (C/C++/AI & Cybersecurity)
- **postUrl:** https://www.linkedin.com/posts/bileleljaamii_windows-archlinux-ugcPost-7463658198797991937-lxFA/
- **sourceSummary:** Testing agentic AI features; hit ArchLinux compatibility issues he's troubleshooting. NOTE: not a clean endorsement — review before use.
- **name:** Rory Ganness
- **title:** Enterprise Security / GTM
- **postUrl:** https://www.linkedin.com/posts/rganness_im-about-to-going-down-an-even-deeper-rabbit-hole-share-7471218949980872704-OiAp/
- **sourceSummary:** Waiting for device to arrive; has a COG in mind (hybrid secure AI, local data sovereignty). NOTE: not yet a user — review before use.
- **name:** Casey Dean
- **title:** AI Architect
- **postUrl:** https://www.linkedin.com/posts/caseyrdean_been-going-down-a-rabbit-hole-on-local-edge-share-7458291835896066049-hNUW/
- **sourceSummary:** Explores it as the beginning of ambient computing — small local systems continuously aware of their environment.
- **name:** Kandice H.
- **title:** Cybersecurity / MultiCloud Consultant
- **postUrl:** https://www.linkedin.com/posts/kandicehendricks_this-is-the-future-of-ai-being-a-cognitumone-share-7474568284391120897-1-TQ/
- **sourceSummary:** SEED owner; sees it as the future path for controlling AI costs and securing AI infrastructure.
- ${t.name}'s LinkedIn post about Cognitum
- LinkedIn
- **aria-labelledby:** stories-heading
- Stories
- Teams building with Cognitum
- Straight from LinkedIn — click any post to read the original.
- Stories — Teams building with Cognitum
- **content:** Teams and builders using Cognitum technology, in their own words.
- Stories
- Real teams shipping real agentic systems on Cognitum — in their own words, straight from LinkedIn.
- Stories are coming soon.


## Appendix 35 — /team

Source: https://cognitum.one/team

> Verbatim strings extracted from the page's JavaScript chunk (`TeamPage-CkfLZR6g.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- resize
- reuven-cohen
- **quote:** We built it to listen — and when something matters, to act before you have to ask.
- chris-keil
- mark-templeton
- tom-lounibos
- mark-allen
- adrian-cockcroft
- jason-la-barbera
- sean-patterson
- stuart-kerr
- greg-lavender
- john-mckinley
- **value:** CES 2026
- **label:** Innovation Award
- **value:** $1.2B+
- **label:** Previous exit value
- **value:** 400K+
- **label:** Users reached
- **value:** 40+
- **label:** Patent filings pending
- Founding Investors
- Two Eras of Computing. One Bet.
- These aren't just investors. They're operators who have built billion-dollar businesses, led major technology transformations, and helped define entire eras of computing — backing sovereign, agentic AI that runs wherever it makes the most sense.
- **alt:** ${r.name}, ${r.role}
- **to:** /team/${r.slug}
- LinkedIn
- **title:** One Conviction, Decades in the Making
- **subtitle:** A career spent building the cloud — then questioning it
- **body:** It didn't start in a boardroom. It started with a question a cloud pioneer couldn't stop asking: what if intelligence didn't need the cloud at all? After two decades building the systems that defined modern cloud and agentic computing, Reuven Cohen set out to build the opposite — hardware that learns on its own, right where the data is created. This is the story of how one conviction became a company.
- **title:** The Agentic Pioneer
- **subtitle:** Reuven Cohen (rUv), 2000s–2020s
- **body:** Before 'cloud computing' had a name, Reuven was building it — coining 'cloud computing infrastructure' and founding Enomaly, acquired in a $1.2B+ deal. He architected EY.ai for 400,000+ professionals. But the next chapter was bigger. He became a key figure in agentic engineering — coining the term 'Agentic Engineer,' founding the Agentics Foundation in dozens of cities worldwide, and working with Fortune 500 companies and governments on some of the largest autonomous agent deployments on the planet. After two decades of building systems that depended on distant data centers, he started asking a different question: what if the intelligence lived where the data was created?
- **title:** The Mission Takes Shape
- **subtitle:** 2024 — From conviction to company
- **body:** Reuven had spent years building cloud intelligence and deploying agentic systems at global scale — and he knew the limits of centralized infrastructure better than almost anyone. The next step was audacious: a neuromorphic platform designed from scratch to learn locally, without the cloud. It became a mission worth assembling a team around — hardware that learns on its own, works without permission from the cloud, and puts sovereign intelligence in the hands of the people who need it most.
- **title:** The Legend Picks Up the Phone
- **subtitle:** Mark Templeton — Founding Advisor
- **body:** When you're building something that could reshape an industry, you call the person who already did it once. Mark Templeton led Citrix for nearly twenty years, growing it from $200 million to over $3 billion in revenue — turning a niche remote-access company into a global cloud and virtualization powerhouse. He didn't just advise Cognitum. He validated the thesis. When the man who defined enterprise computing for a generation tells you your hardware vision is real, you know you're onto something.
- **title:** Enter the Frontman
- **subtitle:** D. Christopher Keil — Founding CEO
- **body:** Every great band needs someone who can take the raw electricity and channel it into something the world can hear. Chris Keil — Kellogg MBA, Silicon Valley strategist, M&A architect — stepped in as the founding CEO. If Cognitum is the Rolling Stones of agentic AI, Chris is the manager and fearless leader who turns virtuoso talent into a stadium-filling force. He doesn't just run the company. He makes sure the music reaches every corner of the room.
- **title:** The Operators Step In
- **subtitle:** Founding investors — two eras of computing, one bet
- **body:** These aren't just investors. They're operators who have built billion-dollar businesses, led major technology transformations, and helped define entire eras of computing. Dr. Greg Lavender, former CTO of Intel and board member at Arista Networks, who led some of the world's most important work in software, AI, and silicon. John McKinley, former President of AOL Technologies and CTO of Merrill Lynch, board member at Equifax, with three decades scaling some of the largest technology platforms in the world. When the people who lived through every major computing transition of the last three decades back the thesis — sovereign, agentic AI that runs wherever it makes the most sense based on performance, cost, security, and control — you know the conviction was right.
- **title:** Cognitum One Is Born
- **subtitle:** 2025 — The future, built in silicon
- **body:** CES 2026 Innovation Award. 40+ patent filings. A credit-card-sized sensor called Seed that plugs in, learns what's normal, and flags what's not — no cloud, no subscription, no data ever leaving the device. A founder with decades building the future of computing. A legendary advisor who transformed enterprise computing. A fearless CEO who knows how to turn a vision into a movement. Founding investors who lived through every major computing transition of the last three decades — and chose this one to back. Cognitum One doesn't predict the future. It builds the layer the future runs on.
- ArrowRight
- ArrowLeft
- Escape
- keydown
- p-${o}
- bar-${n}
- glow-${n}
- PAUSE
- **PAUSE:** AUTO
- The Team | Cognitum
- **content:** Meet the team behind Cognitum — pioneers in AI, agentic engineering, and cloud computing building the operating layer for sovereign, self-learning intelligence at the edge.
- **href:** https://cognitum.one/team
- 10%
- -10%
- 5%
- -5%
- -10%
- 10%
- -5%
- 5%
- -8%
- 5%
- 8%
- -8%
- Back to home
- Cognitum One
- One Vision.
- Built Outside the Cloud.
- Perception that listens. Intelligence that learns. A future where every device understands the world around it — without asking the cloud for permission.
- 200%
- 7 chapters · The full story
- The Origin Story
- How a cloud and agentic-AI pioneer set out to build intelligence without the cloud — and why a Citrix legend, a fearless CEO, and two founding investors joined the mission.
- **alt:** ${t.name}, ${t.role}
- **to:** /team/reuven-cohen
- LinkedIn
- Leadership
- The People Behind the Mission
- **alt:** ${t.name}, ${t.role}
- **to:** /team/${t.slug}
- LinkedIn
- Strategic Advisors
- Depth Where It Counts
- Operators and domain experts guiding Cognitum One across regulated healthcare, cloud-native architecture at scale, applied-AI strategy, and the talent to execute.
- **alt:** ${t.name}, ${t.role}
- **to:** /team/${t.slug}
- LinkedIn
- “Intelligence shouldn't need permission from the cloud.”
- — Cognitum One, 2026
- **href:** #talk-to-expert
- Talk to an expert


## Appendix 36 — /affiliate

Source: https://cognitum.one/affiliate

> Verbatim strings extracted from the page's JavaScript chunk (`AffiliatePage-B6es-k8o.js, AffiliateCallout-7xNCFK71.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

_From bundle chunk `AffiliatePage-B6es-k8o.js`:_

- https://cognitum.one/cf
- **value:** tiktok
- **label:** TikTok
- **value:** instagram
- **label:** Instagram
- **value:** youtube
- **label:** YouTube
- **label:** X / Twitter
- **value:** twitch
- **label:** Twitch
- **value:** linkedin
- **label:** LinkedIn
- **value:** other
- **label:** Other
- **value:** ruflo
- **label:** RuFlo (multi-agent orchestration)
- **value:** ruview
- **label:** RuView (WiFi sensing)
- **value:** ruvector
- **label:** RuVector (self-learning vector DB)
- **value:** cognitum
- **label:** Cognitum (hardware / agents)
- **value:** other
- **label:** Other
- **title:** “60 Claude agents simultaneously, 75% cheaper” — @nicksadler.io
- **href:** https://www.tiktok.com/@nicksadler.io/video/7620202144343346454
- **meta:** 60K+ likes · 5K comments
- **project:** RuFlo
- **title:** “It's called WiFi-DensePose. It maps your full body…”
- **href:** https://www.instagram.com/reel/DWMshlHjBo2/
- **project:** RuView
- **title:** “Your home WiFi router can now see people's full pose”
- **href:** https://www.instagram.com/reel/DVVNk0rkrsk/
- **project:** RuView
- **title:** Developer releases RuView (a.k.a. WiFi-DensePose)
- **href:** https://www.instagram.com/reel/DWPfYv3jOCF/
- **project:** RuView
- **title:** #RuView Explainer — WiFi DensePose
- **href:** https://www.instagram.com/reel/DVWMT1ECJ-m/
- **project:** RuView
- **title:** Ruflo: open-source platform that supercharges Claude
- **href:** https://www.instagram.com/reel/DWcH_5kABK3/
- **project:** RuFlo
- **title:** Claude Code → multi-agent platform via Ruflo
- **href:** https://www.instagram.com/reel/DX4pEKXg6WG/
- **project:** RuFlo
- **title:** WiFi Into a Radar That Sees Through Walls
- **href:** https://www.youtube.com/watch?v=Cd03lFwUq0E
- **project:** RuView
- **title:** RuView: Privacy-First Spatial Awareness Through Walls
- **href:** https://www.youtube.com/watch?v=a2m90w6xYUk
- **project:** RuView
- **title:** RuView Explained: Real-Time Human Pose & Vital Sensing
- **href:** https://www.youtube.com/watch?v=8vvNjgOpz9w
- **project:** RuView
- **title:** π RuView: See Through Walls with WiFi + AI (Short)
- **href:** https://www.youtube.com/shorts/GfKh7-wGm3A
- **project:** RuView
- **title:** Your Wi-Fi Can See You — Inside RuView's Wild Radar
- **href:** https://www.youtube.com/watch?v=ey4cPmVzbfs
- **project:** RuView
- **title:** Tracking Humans Through Walls with WiFi Pose Estimation
- **href:** https://www.youtube.com/watch?v=U94RiLFokhw
- **project:** RuView
- **title:** Claude + Ruflo Agent Swarms is Insane (FREE!)
- **href:** https://www.youtube.com/watch?v=tM22hIyCsS4
- **project:** RuFlo
- **title:** Ruflo: New Claude Agent Swarms Update is INSANE!
- **href:** https://www.youtube.com/watch?v=KKwDwndvuJw
- **project:** RuFlo
- **title:** RuVector: The Ultimate Self-Learning Vector DB + GNN
- **href:** https://www.youtube.com/watch?v=Q8PwQy2P-O8
- **project:** RuVector
- 1.0.0
- Please accept both the Affiliate Terms and the brand-accuracy commitments.
- website
- name
- email
- handle
- audienceSize
- sourceProject
- cognitum
- notes
- website
- ${ne}/registerAffiliate
- **method:** POST
- **Content-Type:** application/json
- honeypot
- Submission failed. Please try again.
- **message:** Network error
- Affiliate Program — Earn 25% on Every Cognitum Sale
- **content:** Earn 25% on every Cognitum Seed ($64.25) and v0 Appliance ($247.75), plus 12.5% on enterprise deals you refer. Built for TikTok, Instagram, and YouTube creators who post about RuFlo, RuView, and RuVector.
- **content:** Cognitum Affiliate Program — up to 25% commission
- **content:** 25% on Seed + Appliance, 12.5% on enterprise. For creators on TikTok, Instagram, and YouTube.
- **href:** https://cognitum.one/affiliate
- For TikTok · Instagram · YouTube creators
- Get paid to showcase
- the future of edge AI.
- Earn
- 25%
- on every Cognitum Seed and Appliance sale.
- RuView demos are already generating millions of views across social platforms. Now creators can share in the upside.
- **href:** #apply
- Apply now
- **href:** #how
- How it works
- Click-tracking activates instantly. Commissions activate after a quick manual review (usually under 24 hours).
- What you earn per referral
- 25% on consumer hardware (Seed + Appliance), 12.5% on enterprise deals. No nickel-and-dime tiers. Server-enforced from the same price file we charge against.
- **name:** Cognitum Seed
- **price:** $257
- **commission:** $${de}
- **blurb:** Persistent vector memory + sensing core. Plug it in, it learns on its own.
- **name:** v0 Appliance
- **price:** $991
- **commission:** $${xe}
- **blurb:** Limited Edition (1-of-1000), numbered, bundled with a Seed.
- **name:** Enterprise
- **price:** Custom
- **commission:** 12.5%
- **blurb:** Volume / on-prem fleet deals you bring to us via the referral form. Half the consumer rate, but on a much bigger ticket.
- Commission activates once this product is orderable again.
- to you per sale
- The audience is already there.
- We're not asking you to invent demand — we're paying you to channel the demand your posts already create.
- 120,000+ GitHub stars across the ruvnet ecosystem · hundreds of thousands of developers already exploring RuFlo, RuView, and RuVector.
- RuFlo
- ~54K stars
- GitHub · "most-adopted open-source multi-agent platform of 2026" · 6,000+ commits · large Medium / blog footprint.
- RuView
- 65K+ stars
- WiFi sensing on $9 ESP32s · covered by Tech Times, byteiota, CyberInsider · viral on X with hundreds of thousands of views.
- RuVector
- 301× faster
- Self-learning vector DB (MUVERA FDE, NeurIPS-grade) · OSpipe / Screenpipe integration trending repeatedly on tech TikTok.
- Already going viral
- Creators are already covering these projects without affiliate incentives. Here's a sample — imagine your video on this list.
- TikTok
- Instagram
- YouTube
- External links — verified at publish time. Coverage list curated, not exhaustive.
- What a single viral video can earn
- Conservative model — based on the social-media traction RuView demos are already pulling in the wild.
- **label:** Views per viral video
- **value:** 50K – 500K
- **label:** Resulting clicks
- **value:** 1,000 – 5,000
- **label:** Hardware sales
- **value:** 5 – 50
- **label:** Your commission
- **value:** $300 – $12,000+
- One demo. One real cheque. Repeatable across every product launch — Seed, v0 Appliance, RuView modules, and the enterprise deals your audience refers in.
- How it works
- **title:** Get your short link
- **body:** After we approve your application, you'll have a 6-character code and a share-friendly URL: cognitum.one/a/XyZ123. Add ?to=v0 or ?to=appliance to point at a specific product.
- **title:** Post it everywhere
- **body:** TikTok bio, Instagram link-in-bio, YouTube description, X post, podcast show notes. The redirect is a single round-trip — no React boot, no slow landing.
- **title:** Attribution sticks for 60 days
- **body:** We set a first-party attribution cookie on click. Anyone who buys within 60 days of clicking your link is yours — even if they came back through a Google search later.
- **title:** Watch your dashboard
- **body:** Clicks, paid orders, pending commissions, and lifetime payouts — all token-gated, no login. We email you the link the moment we approve your account.
- Apply
- Takes about 60 seconds. We reply within 24 hours.
- You're in.
- We already had an account for this email. Check your inbox for the dashboard link.
- Your code is live for click-tracking right now. We've emailed your dashboard link — keep it private; it's the capability that opens your stats.
- Your code
- Your short link
- link
- Your dashboard
- dash
- https://cognitum.one
- Open dashboard
- **name:** website
- **label:** Your name
- **name:** name
- **label:** Email
- **name:** email
- **helper:** We'll send your code + dashboard link here.
- **label:** Primary handle
- **name:** handle
- **placeholder:** @ruvnet
- **helper:** The one you'll post your link from.
- Platforms
- Approximate combined audience
- **name:** audienceSize
- Pick a range
- **value:** <1k
- Under 1,000
- **value:** 1k-10k
- 1K–10K
- **value:** 10k-100k
- 10K–100K
- **value:** 100k-1m
- 100K–1M
- **value:** 1m+
- 1M+
- Which project are you primarily covering?
- **name:** sourceProject
- **defaultValue:** cognitum
- Anything we should know?
- (optional)
- **name:** notes
- **placeholder:** Links to recent posts, angle you want to cover, etc.
- I have read and agree to the Affiliate Terms (v
- ).
- Read the full terms →
- **href:** /affiliate/terms
- Open in a new tab
- Brand & accuracy: I will not exceed documented specs.
- No medical claims about vital-sign sensing. No "perfect through-wall vision" claims for RuView — the README documents PCK@20 ≈ 2.5% without camera supervision. I'll add reasonable disclaimers ("experimental," "results may vary") on demos.
- Submitting...
- Apply for affiliate code
- FTC compliance is mandatory — use #ad / #affiliate or the platform-native disclosure on every promotional post.
- Affiliate Terms (v
- Read carefully — §6 covers brand and accuracy. The standalone page at
- **to:** /affiliate/terms
- cognitum.one/affiliate/terms
- has the same content.
- Server-enforced
- Commission rate and prices live in one server-side file. No client can spoof a code or inflate a payout.
- Zero load impact
- Short links are a single Cloud Function round-trip — no React boot in the click path.
- Real payouts
- Commissions land in pending status the moment Stripe confirms the order. Manual approval, then payout — fully auditable.
- email
- **email:** off

_From bundle chunk `AffiliateCallout-7xNCFK71.js`:_

- default
- compact
- **aria-labelledby:** affiliate-callout-heading
- For creators
- Earn up to
- 25%
- on every Cognitum sale you refer.
- $64.25 per Seed · $247.75 per Appliance · 12.5% on enterprise deals. Short-link tracking on TikTok, Instagram, YouTube — the audience your posts already reach.
- **to:** /affiliate
- Apply in 60 seconds


## Appendix 37 — /affiliate/terms

Source: https://cognitum.one/affiliate/terms

> Verbatim strings extracted from the page's JavaScript chunk (`AffiliateTermsPage-DpQHQ2S4.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- 1.0.0
- 2026-05-23
- prose-sm
- Version
- · Effective
- · Governing law: Ontario, Canada
- 1. Acceptance
- By submitting the affiliate application, you ("Affiliate") agree to these Affiliate Terms with Cognitum One Inc. ("Cognitum"). If you do not agree, do not submit the form.
- 2. Commission
- Cognitum pays you
- 25% of the gross sale price
- for every Cognitum Seed ($64.25) and v0 Appliance ($247.75) order attributed to your tracking code, and
- 12.5% of net revenue
- for enterprise deals you refer via the enterprise referral form. Commission rates may change with 30 days' notice and apply only to orders placed after the effective date.
- 3. Attribution
- Attribution is 60 days from the click, first-party cookie-based, and last-click within the window. Self-referrals (an Affiliate ordering with their own code) are blocked server-side and do not earn commission.
- 4. Payout
- Commissions land in
- pending
- status when the order's payment_intent succeeds.
- After a
- 30-day hold
- from delivery, Cognitum reviews and flips them to
- approved
- Payouts are issued via Stripe transfer, Wise, or another agreed method when the approved balance crosses
- $50
- Refunded orders reverse the related commission. Chargebacks may reverse commissions plus a $15 fee.
- 5. Disclosure (FTC + platform compliance)
- You must disclose affiliate status on every promotional post per the FTC Endorsement Guides and the rules of the platform you use (TikTok, Instagram, YouTube, X, LinkedIn). At minimum: clear text such as
- #ad
- or
- #affiliate
- in caption or the platform-native disclosure toggle. Failure to disclose is grounds for immediate suspension and forfeiture of unpaid commissions.
- 6. Brand and accuracy
- Affiliate represents and warrants that all promotional content will:
- accurately describe Cognitum products within the scope of the publicly documented specifications (README / docs / ADRs);
- not make medical-grade health claims
- about the vital-sign sensing features of RuView (heart rate, breathing) — these are experimental and not FDA / Health Canada approved;
- not claim through-wall pose estimation performance beyond the README-stated PCK@20 figures
- and the camera-supervision requirement. The publicly documented headline number is PCK@20 ≈ 2.5% without camera-supervised training;
- include reasonable disclaimers ("experimental," "results may vary") when demonstrating non-deterministic features;
- not disparage, defame, or make false comparative claims
- about Cognitum, its products, employees, or third parties.
- Cognitum may suspend or terminate this Agreement immediately
- upon discovery of Affiliate content that, in Cognitum's reasonable judgment, violates this Section 6. Any commissions accrued in connection with such content may be forfeited. Affiliate agrees to take down or correct offending content within 48 hours of written notice.
- 7. Prohibited promotion methods
- Bidding on Cognitum trademarks ("Cognitum", "RuView", "RuFlo", "RuVector", "Seed", "v0 Appliance") in paid search.
- Spam, unsolicited bulk email, or SMS.
- Malware, browser hijacks, cookie stuffing, or any form of deceptive linking.
- Impersonating Cognitum or any Cognitum employee.
- Posting in violation of any platform's terms of service.
- 8. Intellectual property
- Cognitum grants Affiliate a non-exclusive, revocable license to use Cognitum trademarks and logos solely for promoting Cognitum products under this Agreement. Affiliate retains ownership of Affiliate's own content; however, Affiliate grants Cognitum a non-exclusive worldwide license to reproduce and share Affiliate's promotional content for Cognitum's own marketing.
- 9. Tax
- Affiliate is an independent contractor, not an employee. Affiliate is responsible for all taxes on commissions. US Affiliates earning more than US $600 in a calendar year will be issued a 1099-NEC by Cognitum and must supply a completed W-9 before payout.
- 10. Term and termination
- Either party may terminate this Agreement with 30 days' written notice. Cognitum may terminate immediately for breach of Sections 5–7. Pending commissions accrued in good faith are paid out at the next scheduled payout following termination, less any reversals required by Section 6.
- 11. Indemnification
- Affiliate will indemnify and hold harmless Cognitum from any third-party claim arising from Affiliate's promotional content, Affiliate's breach of this Agreement, or Affiliate's violation of any applicable law.
- 12. Limitation of liability
- Cognitum's total liability under this Agreement shall not exceed the total commissions paid to Affiliate in the 12 months preceding the claim.
- 13. Changes
- Cognitum may update these terms; the latest version will be published at
- **to:** /affiliate/terms
- cognitum.one/affiliate/terms
- and emailed to active Affiliates. Continued use of an active affiliate code after the effective date constitutes acceptance of the updated terms.
- 14. Contact
- Cognitum One Inc. · Oakville, Ontario, Canada ·
- **href:** mailto:hello@cognitum.one
- hello@cognitum.one
- Affiliate Terms — Cognitum
- **content:** Cognitum Affiliate Program Terms — commission, attribution, brand & accuracy rules, payout, tax, termination.
- **href:** https://cognitum.one/affiliate/terms
- **to:** /affiliate
- Back to affiliate program
- Affiliate Terms
- Plain-language version of the agreement you accept at signup. §6 covers brand and accuracy claims — please read it.


## Appendix 38 — /ibo

Source: https://cognitum.one/ibo

> Verbatim strings extracted from the page's JavaScript chunk (`IboPage-CEau01Qo.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- **title:** CRM
- **sub:** Manage relationships
- **title:** Communications
- **sub:** Connect everywhere
- **title:** Forms & Documents
- **sub:** Smart. Easy. Secure.
- **title:** Payments
- **sub:** Get paid faster
- **title:** Marketing
- **sub:** Attract. Engage. Convert.
- **title:** Project Management
- **sub:** Plan. Track. Deliver.
- **title:** Analytics
- **sub:** Real-time insights
- **title:** Security
- **sub:** Enterprise-grade protection
- **href:** /#talk-to-expert
- Questions? Talk to us
- one-time
- /mo
- Intelligent Business Operating Appliance
- IBO
- Everything your business needs.
- One intelligent system.
- IBO is your always-on business partner, integrating every critical function into one powerful, secure, AI-driven appliance.
- One-time setup investment, then a simple monthly subscription.
- **href:** #capabilities
- See what it does
- **alt:** IBO — Intelligent Business Operating Appliance by Cognitum One
- One appliance. All your business.
- Every critical function,
- in one box.
- No more stitching together a dozen SaaS subscriptions. IBO runs the whole business, powered by AI.
- One appliance.
- All your business.
- Powered by AI. Get IBO working for you.
- **to:** /marketplace
- Back to marketplace
- **name:** IBO — Intelligent Business Operating Appliance
- **description:** The always-on, AI-driven business appliance — CRM, communications, payments, marketing, project management, analytics and security in one box.
- **name:** Cognitum One
- **url:** https://cognitum.one/ibo
- IBO — Intelligent Business Operating Appliance · $497 + $97/mo | Cognitum
- **content:** IBO integrates CRM, communications, payments, marketing, project management, analytics and security into one AI-driven business appliance. $497 one-time + $97/month.
- **href:** https://cognitum.one/ibo
- **content:** IBO — Everything Your Business Needs. One Intelligent System.
- **content:** The always-on, AI-driven business appliance. CRM, comms, payments, marketing, PM, analytics and security in one box.
- **content:** https://cognitum.one/ibo
- **content:** website


## Appendix 39 — /freetokens

Source: https://cognitum.one/freetokens

> Verbatim strings extracted from the page's JavaScript chunk (`FreeTokensPage-GrH8Ekep.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- data:image/svg+xml,%3csvg%20fill='currentColor'%20fill-rule='evenodd'%20height='1em'%20style='flex:none;line-height:1'%20viewBox='0%200%2024%2024'%20width='1em'%20xmlns='http://www.w3.org/2000/svg'%3e%3ctitle%3eAnthropic%3c/title%3e%3cpath%20d='M13.827%203.52h3.603L24%2020h-3.603l-6.57-16.48zm-7.258%200h3.767L16.906%2020h-3.674l-1.343-3.461H5.017l-1.344%203.46H0L6.57%203.522zm4.132%209.959L8.453%207.687%206.205%2013.48H10.7z'%3e%3c/path%3e%3c/svg%3e
- data:image/svg+xml,%3csvg%20fill='currentColor'%20fill-rule='evenodd'%20height='1em'%20style='flex:none;line-height:1'%20viewBox='0%200%2024%2024'%20width='1em'%20xmlns='http://www.w3.org/2000/svg'%3e%3ctitle%3eOpenAI%3c/title%3e%3cpath%20d='M9.205%208.658v-2.26c0-.19.072-.333.238-.428l4.543-2.616c.619-.357%201.356-.523%202.117-.523%202.854%200%204.662%202.212%204.662%204.566%200%20.167%200%20.357-.024.547l-4.71-2.759a.797.797%200%2000-.856%200l-5.97%203.473zm10.609%208.8V12.06c0-.333-.143-.57-.429-.737l-5.97-3.473%201.95-1.118a.433.433%200%2001.476%200l4.543%202.617c1.309.76%202.189%202.378%202.189%203.948%200%201.808-1.07%203.473-2.76%204.163zM7.802%2012.703l-1.95-1.142c-.167-.095-.239-.238-.239-.428V5.899c0-2.545%201.95-4.472%204.591-4.472%201%200%201.927.333%202.712.928L8.23%205.067c-.285.166-.428.404-.428.737v6.898zM12%2015.128l-2.795-1.57v-3.33L12%208.658l2.795%201.57v3.33L12%2015.128zm1.796%207.23c-1%200-1.927-.332-2.712-.927l4.686-2.712c.285-.166.428-.404.428-.737v-6.898l1.974%201.142c.167.095.238.238.238.428v5.233c0%202.545-1.974%204.472-4.614%204.472zm-5.637-5.303l-4.544-2.617c-1.308-.761-2.188-2.378-2.188-3.948A4.482%204.482%200%20014.21%206.327v5.423c0%20.333.143.571.428.738l5.947%203.449-1.95%201.118a.432.432%200%2001-.476%200zm-.262%203.9c-2.688%200-4.662-2.021-4.662-4.519%200-.19.024-.38.047-.57l4.686%202.71c.286.167.571.167.856%200l5.97-3.448v2.26c0%20.19-.07.333-.237.428l-4.543%202.616c-.619.357-1.356.523-2.117.523zm5.899%202.83a5.947%205.947%200%20005.827-4.756C22.287%2018.339%2024%2015.84%2024%2013.296c0-1.665-.713-3.282-1.998-4.448.119-.5.19-.999.19-1.498%200-3.401-2.759-5.947-5.946-5.947-.642%200-1.26.095-1.88.31A5.962%205.962%200%200010.205%200a5.947%205.947%200%2000-5.827%204.757C1.713%205.447%200%207.945%200%2010.49c0%201.666.713%203.283%201.998%204.448-.119.5-.19%201-.19%201.499%200%203.401%202.759%205.946%205.946%205.946.642%200%201.26-.095%201.88-.309a5.96%205.96%200%20004.162%201.713z'%3e%3c/path%3e%3c/svg%3e
- data:image/svg+xml,%3csvg%20height='1em'%20style='flex:none;line-height:1'%20viewBox='0%200%2024%2024'%20width='1em'%20xmlns='http://www.w3.org/2000/svg'%3e%3ctitle%3eGemini%3c/title%3e%3cpath%20d='M20.616%2010.835a14.147%2014.147%200%2001-4.45-3.001%2014.111%2014.111%200%2001-3.678-6.452.503.503%200%2000-.975%200%2014.134%2014.134%200%2001-3.679%206.452%2014.155%2014.155%200%2001-4.45%203.001c-.65.28-1.318.505-2.002.678a.502.502%200%20000%20.975c.684.172%201.35.397%202.002.677a14.147%2014.147%200%20014.45%203.001%2014.112%2014.112%200%20013.679%206.453.502.502%200%2000.975%200c.172-.685.397-1.351.677-2.003a14.145%2014.145%200%20013.001-4.45%2014.113%2014.113%200%20016.453-3.678.503.503%200%20000-.975%2013.245%2013.245%200%2001-2.003-.678z'%20fill='%233186FF'%3e%3c/path%3e%3cpath%20d='M20.616%2010.835a14.147%2014.147%200%2001-4.45-3.001%2014.111%2014.111%200%2001-3.678-6.452.503.503%200%2000-.975%200%2014.134%2014.134%200%2001-3.679%206.452%2014.155%2014.155%200%2001-4.45%203.001c-.65.28-1.318.505-2.002.678a.502.502%200%20000%20.975c.684.172%201.35.397%202.002.677a14.147%2014.147%200%20014.45%203.001%2014.112%2014.112%200%20013.679%206.453.502.502%200%2000.975%200c.172-.685.397-1.351.677-2.003a14.145%2014.145%200%20013.001-4.45%2014.113%2014.113%200%20016.453-3.678.503.503%200%20000-.975%2013.245%2013.245%200%2001-2.003-.678z'%20fill='url(%23lobe-icons-gemini-0-_R_0_)'%3e%3c/path%3e%3cpath%20d='M20.616%2010.835a14.147%2014.147%200%2001-4.45-3.001%2014.111%2014.111%200%2001-3.678-6.452.503.503%200%2000-.975%200%2014.134%2014.134%200%2001-3.679%206.452%2014.155%2014.155%200%2001-4.45%203.001c-.65.28-1.318.505-2.002.678a.502.502%200%20000%20.975c.684.172%201.35.397%202.002.677a14.147%2014.147%200%20014.45%203.001%2014.112%2014.112%200%20013.679%206.453.502.502%200%2000.975%200c.172-.685.397-1.351.677-2.003a14.145%2014.145%200%20013.001-4.45%2014.113%2014.113%200%20016.453-3.678.503.503%200%20000-.975%2013.245%2013.245%200%2001-2.003-.678z'%20fill='url(%23lobe-icons-gemini-1-_R_0_)'%3e%3c/path%3e%3cpath%20d='M20.616%2010.835a14.147%2014.147%200%2001-4.45-3.001%2014.111%2014.111%200%2001-3.678-6.452.503.503%200%2000-.975%200%2014.134%2014.134%200%2001-3.679%206.452%2014.155%2014.155%200%2001-4.45%203.001c-.65.28-1.318.505-2.002.678a.502.502%200%20000%20.975c.684.172%201.35.397%202.002.677a14.147%2014.147%200%20014.45%203.001%2014.112%2014.112%200%20013.679%206.453.502.502%200%2000.975%200c.172-.685.397-1.351.677-2.003a14.145%2014.145%200%20013.001-4.45%2014.113%2014.113%200%20016.453-3.678.503.503%200%20000-.975%2013.245%2013.245%200%2001-2.003-.678z'%20fill='url(%23lobe-icons-gemini-2-_R_0_)'%3e%3c/path%3e%3cdefs%3e%3clinearGradient%20gradientUnits='userSpaceOnUse'%20id='lobe-icons-gemini-0-_R_0_'%20x1='7'%20x2='11'%20y1='15.5'%20y2='12'%3e%3cstop%20stop-color='%2308B962'%3e%3c/stop%3e%3cstop%20offset='1'%20stop-color='%2308B962'%20stop-opacity='0'%3e%3c/stop%3e%3c/linearGradient%3e%3clinearGradient%20gradientUnits='userSpaceOnUse'%20id='lobe-icons-gemini-1-_R_0_'%20x1='8'%20x2='11.5'%20y1='5.5'%20y2='11'%3e%3cstop%20stop-color='%23F94543'%3e%3c/stop%3e%3cstop%20offset='1'%20stop-color='%23F94543'%20stop-opacity='0'%3e%3c/stop%3e%3c/linearGradient%3e%3clinearGradient%20gradientUnits='userSpaceOnUse'%20id='lobe-icons-gemini-2-_R_0_'%20x1='3.5'%20x2='17.5'%20y1='13.5'%20y2='12'%3e%3cstop%20stop-color='%23FABC12'%3e%3c/stop%3e%3cstop%20offset='.46'%20stop-color='%23FABC12'%20stop-opacity='0'%3e%3c/stop%3e%3c/linearGradient%3e%3c/defs%3e%3c/svg%3e
- data:image/svg+xml,%3csvg%20height='1em'%20style='flex:none;line-height:1'%20viewBox='0%200%2024%2024'%20width='1em'%20xmlns='http://www.w3.org/2000/svg'%3e%3ctitle%3eKimi%3c/title%3e%3cpath%20d='M21.846%200a1.923%201.923%200%20110%203.846H20.15a.226.226%200%2001-.227-.226V1.923C19.923.861%2020.784%200%2021.846%200z'%20fill='%231783FF'%3e%3c/path%3e%3cpath%20d='M11.065%2011.199l7.257-7.2c.137-.136.06-.41-.116-.41H14.3a.164.164%200%2000-.117.051l-7.82%207.756c-.122.12-.302.013-.302-.179V3.82c0-.127-.083-.23-.185-.23H3.186c-.103%200-.186.103-.186.23V19.77c0%20.128.083.23.186.23h2.69c.103%200%20.186-.102.186-.23v-3.25c0-.069.025-.135.069-.178l2.424-2.406a.158.158%200%2001.205-.023l6.484%204.772a7.677%207.677%200%20003.453%201.283c.108.012.2-.095.2-.23v-3.06c0-.117-.07-.212-.164-.227a5.028%205.028%200%2001-2.027-.807l-5.613-4.064c-.117-.078-.132-.279-.028-.381z'%20fill='%23fff'%3e%3c/path%3e%3c/svg%3e
- data:image/svg+xml,%3csvg%20height='1em'%20style='flex:none;line-height:1'%20viewBox='0%200%2024%2024'%20width='1em'%20xmlns='http://www.w3.org/2000/svg'%3e%3ctitle%3eDeepSeek%3c/title%3e%3cpath%20d='M23.748%204.482c-.254-.124-.364.113-.512.234-.051.039-.094.09-.137.136-.372.397-.806.657-1.373.626-.829-.046-1.537.214-2.163.848-.133-.782-.575-1.248-1.247-1.548-.352-.156-.708-.311-.955-.65-.172-.241-.219-.51-.305-.774-.055-.16-.11-.323-.293-.35-.2-.031-.278.136-.356.276-.313.572-.434%201.202-.422%201.84.027%201.436.633%202.58%201.838%203.393.137.093.172.187.129.323-.082.28-.18.552-.266.833-.055.179-.137.217-.329.14a5.526%205.526%200%2001-1.736-1.18c-.857-.828-1.631-1.742-2.597-2.458a11.365%2011.365%200%2000-.689-.471c-.985-.957.13-1.743.388-1.836.27-.098.093-.432-.779-.428-.872.004-1.67.295-2.687.684a3.055%203.055%200%2001-.465.137%209.597%209.597%200%2000-2.883-.102c-1.885.21-3.39%201.102-4.497%202.623C.082%208.606-.231%2010.684.152%2012.85c.403%202.284%201.569%204.175%203.36%205.653%201.858%201.533%203.997%202.284%206.438%202.14%201.482-.085%203.133-.284%204.994-1.86.47.234.962.327%201.78.397.63.059%201.236-.03%201.705-.128.735-.156.684-.837.419-.961-2.155-1.004-1.682-.595-2.113-.926%201.096-1.296%202.746-2.642%203.392-7.003.05-.347.007-.565%200-.845-.004-.17.035-.237.23-.256a4.173%204.173%200%20001.545-.475c1.396-.763%201.96-2.015%202.093-3.517.02-.23-.004-.467-.247-.588zM11.581%2018c-2.089-1.642-3.102-2.183-3.52-2.16-.392.024-.321.471-.235.763.09.288.207.486.371.739.114.167.192.416-.113.603-.673.416-1.842-.14-1.897-.167-1.361-.802-2.5-1.86-3.301-3.307-.774-1.393-1.224-2.887-1.298-4.482-.02-.386.093-.522.477-.592a4.696%204.696%200%20011.529-.039c2.132.312%203.946%201.265%205.468%202.774.868.86%201.525%201.887%202.202%202.891.72%201.066%201.494%202.082%202.48%202.914.348.292.625.514.891.677-.802.09-2.14.11-3.054-.614zm1-6.44a.306.306%200%2001.415-.287.302.302%200%2001.2.288.306.306%200%2001-.31.307.303.303%200%2001-.304-.308zm3.11%201.596c-.2.081-.399.151-.59.16a1.245%201.245%200%2001-.798-.254c-.274-.23-.47-.358-.552-.758a1.73%201.73%200%2001.016-.588c.07-.327-.008-.537-.239-.727-.187-.156-.426-.199-.688-.199a.559.559%200%2001-.254-.078c-.11-.054-.2-.19-.114-.358.028-.054.16-.186.192-.21.356-.202.767-.136%201.146.016.352.144.618.408%201.001.782.391.451.462.576.685.914.176.265.336.537.445.848.067.195-.019.354-.25.452z'%20fill='%234D6BFE'%3e%3c/path%3e%3c/svg%3e
- data:image/svg+xml,%3csvg%20height='1em'%20style='flex:none;line-height:1'%20viewBox='0%200%2024%2024'%20width='1em'%20xmlns='http://www.w3.org/2000/svg'%3e%3ctitle%3eMistral%3c/title%3e%3cpath%20d='M3.428%203.4h3.429v3.428H3.428V3.4zm13.714%200h3.43v3.428h-3.43V3.4z'%20fill='gold'%3e%3c/path%3e%3cpath%20d='M3.428%206.828h6.857v3.429H3.429V6.828zm10.286%200h6.857v3.429h-6.857V6.828z'%20fill='%23FFAF00'%3e%3c/path%3e%3cpath%20d='M3.428%2010.258h17.144v3.428H3.428v-3.428z'%20fill='%23FF8205'%3e%3c/path%3e%3cpath%20d='M3.428%2013.686h3.429v3.428H3.428v-3.428zm6.858%200h3.429v3.428h-3.429v-3.428zm6.856%200h3.43v3.428h-3.43v-3.428z'%20fill='%23FA500F'%3e%3c/path%3e%3cpath%20d='M0%2017.114h10.286v3.429H0v-3.429zm13.714%200H24v3.429H13.714v-3.429z'%20fill='%23E10500'%3e%3c/path%3e%3c/svg%3e
- data:image/svg+xml,%3csvg%20fill='currentColor'%20fill-rule='evenodd'%20height='1em'%20style='flex:none;line-height:1'%20viewBox='0%200%2024%2024'%20width='1em'%20xmlns='http://www.w3.org/2000/svg'%3e%3ctitle%3eZ.ai%3c/title%3e%3cpath%20d='M12.105%202L9.927%204.953H.653L2.83%202h9.276zM23.254%2019.048L21.078%2022h-9.242l2.174-2.952h9.244zM24%202L9.264%2022H0L14.736%202H24z'%3e%3c/path%3e%3c/svg%3e
- data:image/svg+xml,%3csvg%20height='1em'%20style='flex:none;line-height:1'%20viewBox='0%200%2024%2024'%20width='1em'%20xmlns='http://www.w3.org/2000/svg'%3e%3ctitle%3eQwen%3c/title%3e%3cpath%20d='M12.604%201.34c.393.69.784%201.382%201.174%202.075a.18.18%200%2000.157.091h5.552c.174%200%20.322.11.446.327l1.454%202.57c.19.337.24.478.024.837-.26.43-.513.864-.76%201.3l-.367.658c-.106.196-.223.28-.04.512l2.652%204.637c.172.301.111.494-.043.77-.437.785-.882%201.564-1.335%202.34-.159.272-.352.375-.68.37-.777-.016-1.552-.01-2.327.016a.099.099%200%2000-.081.05%20575.097%20575.097%200%2001-2.705%204.74c-.169.293-.38.363-.725.364-.997.003-2.002.004-3.017.002a.537.537%200%2001-.465-.271l-1.335-2.323a.09.09%200%2000-.083-.049H4.982c-.285.03-.553-.001-.805-.092l-1.603-2.77a.543.543%200%2001-.002-.54l1.207-2.12a.198.198%200%20000-.197%20550.951%20550.951%200%2001-1.875-3.272l-.79-1.395c-.16-.31-.173-.496.095-.965.465-.813.927-1.625%201.387-2.436.132-.234.304-.334.584-.335a338.3%20338.3%200%20012.589-.001.124.124%200%2000.107-.063l2.806-4.895a.488.488%200%2001.422-.246c.524-.001%201.053%200%201.583-.006L11.704%201c.341-.003.724.032.9.34zm-3.432.403a.06.06%200%2000-.052.03L6.254%206.788a.157.157%200%2001-.135.078H3.253c-.056%200-.07.025-.041.074l5.81%2010.156c.025.042.013.062-.034.063l-2.795.015a.218.218%200%2000-.2.116l-1.32%202.31c-.044.078-.021.118.068.118l5.716.008c.046%200%20.08.02.104.061l1.403%202.454c.046.081.092.082.139%200l5.006-8.76.783-1.382a.055.055%200%2001.096%200l1.424%202.53a.122.122%200%2000.107.062l2.763-.02a.04.04%200%2000.035-.02.041.041%200%20000-.04l-2.9-5.086a.108.108%200%20010-.113l.293-.507%201.12-1.977c.024-.041.012-.062-.035-.062H9.2c-.059%200-.073-.026-.043-.077l1.434-2.505a.107.107%200%20000-.114L9.225%201.774a.06.06%200%2000-.053-.031zm6.29%208.02c.046%200%20.058.02.034.06l-.832%201.465-2.613%204.585a.056.056%200%2001-.05.029.058.058%200%2001-.05-.029L8.498%209.841c-.02-.034-.01-.052.028-.054l.216-.012%206.722-.012z'%20fill='url(%23lobe-icons-qwen-_R_0_)'%20fill-rule='nonzero'%3e%3c/path%3e%3cdefs%3e%3clinearGradient%20id='lobe-icons-qwen-_R_0_'%20x1='0%25'%20x2='100%25'%20y1='0%25'%20y2='0%25'%3e%3cstop%20offset='0%25'%20stop-color='%236336E7'%20stop-opacity='.84'%3e%3c/stop%3e%3cstop%20offset='100%25'%20stop-color='%236F69F7'%20stop-opacity='.84'%3e%3c/stop%3e%3c/linearGradient%3e%3c/defs%3e%3c/svg%3e
- /assets/meta-color-DjXqXA8M.svg
- https://freetokens.cognitum.one
- **name:** Frontier
- **name:** Claude
- **name:** OpenAI
- **name:** Gemini
- **name:** Performance
- **name:** Kimi
- **name:** DeepSeek
- **name:** Mistral
- **name:** Everyday
- **name:** GLM
- **name:** Qwen
- **name:** Llama
- **kind:** Presentation
- **title:** Meet Cognitum
- **detail:** Keep the short sponsor story visible while progress is verified.
- **time:** 15 sec
- **value:** 60 min
- **status:** Available now
- **kind:** Survey
- **title:** Share useful feedback
- **detail:** Answer a short, clearly scoped research survey from an approved sponsor.
- **time:** 3–5 min
- **value:** Shown per survey
- **status:** When available
- **kind:** Sign-up
- **title:** Try a partner tool
- **detail:** Complete a qualifying sign-up. Credit follows partner verification.
- **time:** ~2 min
- **value:** 2× access
- **status:** When available
- **number:** 01
- **title:** Choose
- **text:** See the sponsor, action, time needed, reward, and privacy terms before you begin.
- **number:** 02
- **title:** Verify
- **text:** Views verify in real time. Surveys and sign-ups remain pending until their checks finish.
- **number:** 03
- **title:** Use
- **text:** Your sponsored access appears in Cognitum and is applied automatically in supported AI workflows.
- FreeTokens
- ref
- ${P}/oauth/start${m?`?referral_code=${encodeURIComponent(m)}`:""}
- https://www.cognitum.one/freetokens
- FreeTokens — Trade attention for AI time
- **content:** Unlock premium AI time by watching a short sponsor story, trying a service, or referring a friend.
- **href:** https://www.cognitum.one/freetokens
- **href:** /freetokens
- **href:** #how
- How it works
- Unlock AI time
- AI time, funded by sponsors
- Your attention is worth
- premium AI.
- Watch a short presentation, try a partner service, or invite a friend. We turn sponsor revenue into time with the world's best AI models.
- Get your first hour
- Invite friends
- No payment card. You choose every sponsored action.
- Ways to earn
- Know the deal before you start
- Prompts and responses are never shared with sponsors.
- How it works
- From sponsor action to useful AI.
- No mystery balance and no guessing about verification. Every step stays visible.
- Your activity
- See what is ready, pending, and used.
- The signed-in FreeTokens workspace keeps offers, verification, referrals, expiry, and recent access in one view. Cognitum shows the same sponsored access anywhere you can use it.
- Open your activity
- **href:** https://cognitum.one/dashboard
- Cognitum workspace
- Active pass
- Verified
- Pending
- Last used
- Recent activity
- Ready to use
- Verifying
- Rewarded
- Illustrative workspace preview. Your account only shows real verified activity.
- Install locally
- npx metaharness init
- Sponsored access applies before your own balance.
- Put access to work
- Bring sponsored AI into MetaHarness.
- Turn any repository into a local AI assistant, then use eligible sponsored access through Cognitum’s multi-model routing. Your repository stays local; sponsors never see your code, prompts, or responses.
- **href:** https://cognitum.one/metaharness
- Explore MetaHarness
- **href:** https://cognitum.one/dashboard/meta-llm
- Open AI workspace
- Where your time goes
- Choose the right AI lane.
- minutes
- per view
- Launch sponsor
- Meet Cognitum. Get one hour.
- Our first sponsor built the multi-model infrastructure beneath FreeTokens. Watch its short story and unlock an Everyday AI session.
- View launch offer
- Independent rewards startup · AI infrastructure by
- **href:** https://cognitum.one
- Cognitum
- **aria-modal:** true
- **aria-labelledby:** refer-title
- Friends make your time go further.
- Sign in to create your personal link. When a new friend completes their first verified action, you unlock a 2× reward.
- Sign in to refer
- Copy page
- Link copied


## Appendix 40 — /privacy

Source: https://cognitum.one/privacy

> Verbatim strings extracted from the page's JavaScript chunk (`PrivacyPage-DD_riYB8.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- Privacy Policy | Cognitum
- **content:** Cognitum privacy policy — what we collect, why, who we share with, how long we keep it, and your rights.
- **href:** https://cognitum.one/privacy
- **content:** website
- **content:** https://cognitum.one/privacy
- **content:** Privacy Policy | Cognitum
- **content:** What we collect, why, who we share with, how long we keep it, and your rights.
- **content:** Privacy Policy | Cognitum
- **content:** What we collect, why, who we share with, how long we keep it, and your rights.
- **talkToExpertHref:** /#talk-to-expert
- Back to Home
- Privacy Policy
- Last updated:
- **dateTime:** 2026-08-25
- August 25, 2026
- Cognitum One ("Cognitum", "we", "us") operates the website at cognitum.one and the related Cloud Run services. This policy explains what personal data we collect, why we collect it, who we share it with, how long we keep it, and the rights you have over it.
- 1. Information we collect
- You give us directly
- Order data
- — when you reserve a Cognitum Seed: name, email, shipping address, phone, billing address, VAT / tax ID where applicable, company name, and intended use type.
- Notify-me / waitlist signups
- — email address and product interest.
- Contact-form submissions
- — name, email, and your message.
- Consultant-program applications
- — contact details, professional profile links, role, company, expertise, certifications, experience, availability, market focus, application responses, consent records, and review status.
- Payment data
- — card details are entered directly into Stripe's hosted form; we never receive or store the card number itself. We receive Stripe's payment-intent reference and your billing address on confirmation.
- We collect automatically when you visit
- Visitor analytics
- — we set a
- cognitum_vid
- UUID in your browser's
- localStorage
- on first visit. We record page views, clicks, and form interactions tagged with that ID. This helps us understand which content drives reservations.
- Server logs
- — IP address, user-agent, timestamp, and referring URL. Retained for security and abuse prevention.
- Cookies & similar storage
- — we use the
- cognitum_vid
- localStorage entry for first-party analytics. With the applicable consent, third-party analytics and marketing providers may use their own cookies or browser storage (see Section 3 and our
- **to:** /cookies
- Cookie Policy
- ).
- Weird Science analytics
- — after analytics consent and only on public pages, the browser requests vendor code from
- data.processwebsitedata.com
- . The observed runtime uses
- fe.sitedataprocessing.com
- and sends a JSONP request to
- https://fe.sitedataprocessing.com/fewv1/ProcessStats.aspx
- containing the current host, path, query string, fragment, page title, referrer, screen resolution, timestamp, and vendor
- vv_visitor_id
- vv_session_id
- identifiers. The network request also exposes IP address and user agent. The runtime reads
- , while Cognitum projects its effective analytics choice through
- vv_cookieconsent_status
- . We do not intentionally send account identifiers, form values, email addresses, authentication state, data-layer objects, or the first-party
- cognitum_vid
- identifier.
- We acquire from third parties
- CRM enrichment data
- — once you give us your email, we look up publicly available information (company name, industry, role, company size) and store it alongside your record. This helps us prioritize support follow-up and tailor product communications.
- 2. How we use this data
- Purpose
- Legal basis (GDPR)
- Fulfill your Cognitum Seed reservation
- Contract
- Process payment
- Contract
- Send order confirmations & shipping updates
- Contract
- Send marketing emails to opted-in subscribers
- Consent / legitimate interest
- Recover abandoned checkouts
- Legitimate interest
- Reply to contact-form messages
- Legitimate interest
- Evaluate and administer consultant-program applications
- Consent / legitimate interest
- Measure site performance & improve content
- Consent for non-essential third-party analytics; legitimate interest for privacy-respecting first-party measurement where permitted
- Prevent fraud & abuse
- Legitimate interest
- Comply with tax & accounting law
- Legal obligation
- 3. Third-party services we use
- We share specific data with the following providers. Each operates under its own privacy terms where verified and, where applicable, a Data Processing Agreement with us. Unconfirmed Weird Science terms are identified below rather than inferred from an unrelated policy.
- Provider
- Purpose
- Location
- Google Cloud (Firestore, Cloud Run, Functions)
- Hosting & database
- us-central1 (USA)
- Stripe
- Payment processing
- Global
- Resend
- Transactional & marketing email
- USA / EU
- Google Firebase App Check / reCAPTCHA Enterprise
- Abuse prevention on public forms using browser and attestation telemetry
- Global processing; application records in us-central1
- LinkedIn Insight Tag
- Advertising conversion tracking
- USA / Ireland
- Weird Science (legal entity and processor/subprocessor role unconfirmed; data.processwebsitedata.com and fe.sitedataprocessing.com)
- Consent-gated analytics for visits on public pages; DPA/terms, deletion process, security commitments, privacy contact, and complete storage inventory remain unconfirmed, so processor review and approval remain pending
- Processing locations and international-transfer mechanism not confirmed
- ShipStation
- Order fulfillment & shipping
- USA
- Cognitum does not intentionally sell personal data. Confirmation that Weird Science's contract and actual processing are consistent with that statement is an approval blocker; the pixel must be stopped if reconciliation identifies a contradiction. We do not intentionally share personal data with providers not listed above.
- 4. Data retention
- Order data:
- 7 years (tax & accounting law)
- Notify-me leads:
- until you unsubscribe + 30 days, then deleted
- Contact-form messages:
- 24 months from last interaction
- Consultant-program applications:
- 24 months from the last workflow activity, unless an approved consultant relationship requires a separate business record
- Visitor analytics events:
- 90 days (auto-deleted)
- Visitor profile rollups:
- 13 months
- Weird Science analytics:
- browser-cookie lifetimes are listed in our
- **to:** /cookies
- Cookie Policy
- ; server-side retention and deletion terms have not been confirmed
- Server logs:
- 90 days
- Email send history:
- 24 months
- Suppression list (unsubscribes):
- permanent — we keep honoring your opt-out forever
- 5. Your rights
- If you are in the EU, UK, EEA, California, or Canada, you have the following rights regarding your personal data:
- Access
- — request a copy of what we hold about you
- Rectification
- — ask us to fix incorrect data
- Erasure (right to be forgotten)
- — ask us to delete your data, subject to legal obligations (e.g. tax records)
- Restriction
- — ask us to stop processing your data for specific purposes
- Objection
- — opt out of marketing email at any time via the one-click unsubscribe link in every email, or by emailing us
- Data portability
- — receive your data in a machine-readable format
- Withdraw consent
- — for any processing based on consent
- Non-discrimination
- — where applicable, exercise your privacy rights without unlawful discriminatory treatment
- To exercise any of these rights, email
- **href:** mailto:privacy@cognitum.one
- privacy@cognitum.one
- (or use the contact form). We will respond within 30 days.
- You also have the right to lodge a complaint with your local data protection authority (e.g. the UK ICO, your EU member-state DPA, or the California Attorney General).
- 6. International data transfers
- Our primary infrastructure is hosted in the United States (us-central1). If you are in the EU or UK, your data is transferred to and processed in the United States. We rely on Standard Contractual Clauses (SCCs) with our sub-processors for these transfers where applicable. Weird Science's processing locations and international-transfer mechanism have not been confirmed and remain approval blockers; no transfer safeguard is claimed for that integration here.
- 7. Children
- Cognitum is not directed at children under 13 (or 16 in the EU) and we do not knowingly collect data from anyone in that age range. If you believe a child has provided us with data, please email us and we will delete it.
- 8. Security
- We use industry-standard security measures: HTTPS everywhere, encrypted storage at rest, role-based access control on internal systems, cryptographic webhook signature verification on events from third parties, and rate-limited public endpoints. Card data never touches our servers — it is collected directly by Stripe.
- 9. Cookies & tracking opt-out
- You control non-essential cookies through our
- **to:** /cookies
- Cookie Policy
- and the
- “Cookie Settings”
- link in the footer (on every page). Where required by law, non-essential cookies stay off until you opt in; where the law provides an opt-out, you can withdraw consent or exercise “Your Privacy Choices” from the same control, and we honor the Global Privacy Control (GPC) signal where applicable. GPC and an enabled Do Not Track (DNT) signal override an analytics grant for Weird Science. Withdrawing analytics consent prevents future Weird Science loading and removes its projected consent state and identifiers where technically possible; reload the current page because code that has already executed cannot reliably be unloaded. You can also clear
- cognitum_vid
- and any cookies through your browser's settings. Our analytics tracker also respects the
- **href:** https://www.w3.org/TR/tracking-dnt/
- Do Not Track
- browser signal — if you have DNT enabled, we will not record visitor events for your session.
- 10. Changes to this policy
- If our data practices change, we will update this page and the "Last updated" date above. For material changes affecting how we use your personal data, we will also notify subscribed users by email at least 30 days before the change takes effect.
- 11. Contact
- For privacy questions, requests, or complaints:
- Email:
- **href:** mailto:privacy@cognitum.one
- privacy@cognitum.one
- Address:
- Cognitum One, Oakville, Ontario, Canada
- Cognitum. All rights reserved.
- Privacy
- Home


## Appendix 41 — /cookies

Source: https://cognitum.one/cookies

> Verbatim strings extracted from the page's JavaScript chunk (`CookiePolicyPage-BgFXzNqO.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- Cookie Policy | Cognitum
- **content:** Cognitum cookie policy — the cookies and tracking technologies we use, their purpose, categories, and how to control them.
- **href:** https://cognitum.one/cookies
- **content:** website
- **content:** https://cognitum.one/cookies
- **content:** Cookie Policy | Cognitum
- **content:** The cookies and tracking technologies we use, their purpose, categories, and how to control them.
- Back to Home
- Cookie Policy
- Last updated:
- **dateTime:** 2026-08-25
- August 25, 2026
- This policy explains how Cognitum One (“Cognitum”, “we”, “us”) uses cookies and similar technologies on cognitum.one. It complements our
- **to:** /privacy
- Privacy Policy
- . Non-essential cookies load only with your consent where required by law, and you can change your choices at any time.
- Manage cookie preferences
- Categories we use
- Cookies & trackers
- Name
- Provider
- Category
- Purpose
- Retention
- ${t.vendor}-${t.name}
- Functional/preference cookies are listed for completeness; none are currently set unless a future feature requires them.
- Weird Science is loaded only on public pages after analytics consent. The observed bootstrap is hosted at
- data.processwebsitedata.com
- ; its runtime uses
- fe.sitedataprocessing.com
- and sends a JSONP measurement request to
- https://fe.sitedataprocessing.com/fewv1/ProcessStats.aspx
- . The observed request contains the current host, path, query string, fragment, page title, referrer, screen resolution, timestamp, vendor visitor/session identifiers, IP address, and user agent.
- The table lists every cookie name verified in the current runtime review. No Weird Science local-storage key was observed, but the complete browser-storage inventory is not yet confirmed. We do not intentionally send Weird Science account identifiers, form values, email addresses, authentication state, data-layer objects, or Cognitum's first-party
- cognitum_vid
- identifier.
- Weird Science's legal entity, processor or subprocessor role, DPA/terms, processing locations, international-transfer mechanism, server-side retention and deletion terms, security commitments, privacy contact, and complete storage inventory remain unconfirmed; processor review and approval remain pending. We do not present the unrelated Hat Trick Data policy as an authoritative Weird Science notice.
- Managing your choices
- Use the
- “Cookie Settings”
- link in the footer (available on every page) to review or change your preferences at any time. In jurisdictions with opt-in requirements, non-essential cookies stay off until you agree. Where the law provides an opt-out, you can withdraw consent or exercise “Your Privacy Choices” from the same control; we also honor the Global Privacy Control (GPC) signal where applicable. GPC and an enabled Do Not Track (DNT) browser signal override an analytics grant for Weird Science. Withdrawing analytics consent prevents Weird Science from loading on future page loads and removes its projected consent state and identifiers where technically possible; code already executed in the current document cannot reliably be unloaded, so reload the page after changing this choice.


## Appendix 42 — Navigation bar and footer (site-wide)

Source: (all pages)

> Verbatim strings extracted from the page's JavaScript chunk (`Navbar-CTGXOjIM.js, Footer-BiMHjX1x.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

_From bundle chunk `Navbar-CTGXOjIM.js`:_

- no-backend
- Demo only
- Live demo
- In development
- No description published yet.
- Details
- Demo
- Deploy
- [role="dialog"]
- focusin
- **aria-modal:** true
- **alt:** Cognitum One
- Browse all cogs
- cogs,
- targeting your own hardware.
- None currently passes both deployment gates: a verified release and an approved application blueprint. Deploy is not available — the demos are live.
- ${Ve()} currently pass both deployment gates.
- Verified releases are handled by Cognitum operators. Sign in with a Cognitum account to deploy from this catalogue.
- **placeholder:** Search by name, description or category…
- Ready to deploy
- All categories
- Any
- Live demo (
- No demo yet (
- of
- shown
- Clear filters
- No cogs match those filters.
- 2026-10-03T13:59:21.238Z
- https://api.cognitum.one/v1/mcp
- **:** _(string of 12885 characters omitted here; see raw extract)_
- claude mcp add cognitum --transport http ${Me.endpoint}
- All tools
- Account & access
- Models & usage
- Brain & governance
- Spaces & sensing
- Webhooks & security
- Products & support
- System & API
- Account & access
- Models & usage
- Brain & governance
- Spaces & sensing
- Webhooks & security
- Products & support
- **Products & support:** System & API
- All tools
- ${a.name} ${a.title} ${a.description} ${a.scopes.join(" ")}
- Incomplete MCP discovery
- Invalid MCP tool
- anonymous
- Check server access requirements
- anonymous
- /mcp-transport
- **method:** POST
- **content-type:** application/json
- **accept:** application/json
- **jsonrpc:** 2.0
- **method:** tools/list
- MCP discovery unavailable
- Account & access
- Models & usage
- Brain & governance
- Spaces & sensing
- Webhooks & security
- Products & support
- System & API
- **cognitum_overview:** Your Cognitum overview
- **models_list:** Explore models
- **usage_list:** Understand your usage
- **spaces_list:** Connected spaces
- **brain_lineage_list:** Brain activity
- **flywheel_status_list:** Flywheel status
- **guidance_create:** Optimization guidance
- **webhooks_list:** Your webhooks
- Checking public tools…
- All tools
- Public listing refreshed.
- Live discovery unavailable. Showing the verified catalog.
- tools to explore
- Find a capability. Make it part of your workflow.
- Public
- LIVE CATALOG
- Live discovery
- SAVED CATALOG
- **SAVED CATALOG:** CONNECTING
- Search MCP tools
- **placeholder:** Search tools, capabilities, or scopes…
- ${d}-search
- Tool category
- matching
- tool
- **tool:** tools
- Read only
- **Read only:** Can make changes
- Tool details
- No tools found
- No tools match. Try another search or category.
- All tools
- Clear filters
- ${f}-${c}
- Page
- of
- Previous
- Next
- Account and consent-based catalog verified
- . Your connected client’s tools/list is authoritative for your access.
- TERMINAL
- idle
- copied
- idle
- error
- copied
- Copied
- **Copied:** Copy
- copied
- Copied to clipboard.
- error
- Copy unavailable. Select and copy the command above.
- tools
- COGNITUM ONE / DEVELOPER ACCESS
- Cognitum MCP
- Your agents. Connected to the whole stack.
- **value:** tools
- Explore tools
- **value:** connect
- Connect
- **value:** resources
- Resources
- **value:** tools
- **value:** connect
- FROM CONVERSATION TO CAPABILITY
- Connect in seconds
- Bring models, memory, and spatial intelligence into your assistant. One connection, with you in control of access.
- Claude Code
- QUICK START
- Run this command in your terminal, then sign in when prompted.
- **label:** Copy Cognitum connection command
- Approve only the account, governance, or Spaces permissions you need.
- Other MCP clients
- Add a remote server using Streamable HTTP, then authenticate with your Cognitum account.
- **label:** Copy MCP server URL
- **caption:** SERVER URL
- Your account. Your permissions.
- Just exploring? Connect to public tools without sign-in.
**command:**

```
claude mcp add cognitum-public --transport sse ${So}
```

- **label:** Copy public connection command
- Account and consent-based tools use the authenticated connection above.
- **value:** resources
- BUILD SOMETHING CONNECTED
- A little context. A lot of possibility.
- Find the guides, libraries, and memory tools for your next integration.
- Knowledge & documentation
- built-in resources for platform guides, API references, and security. Ask your assistant to search with
- docs_search
- **to:** /developers
- Developer portal
- Build in your language
- Use Cognitum directly in your applications with our SDKs.
- Node.js
- Python
- Rust
- **to:** /sdks
- Shared intelligence with RuVector
- Add semantic memory and shared learning through the optional local Brain integration.
**command:**

```
claude mcp add ruvector -- npx ruvector mcp start
```

- **label:** Copy RuVector connection command
- **to:** /mcp
- Explore Brain setup
- TRY ASKING
- “Which models can I use?”
- “Show the latest events in my spaces.”
- Your assistant uses the tools your connection can access.
- Access follows your permissions
- **to:** /mcp
- Full tool reference
- Enter
- ArrowDown
- PageUp
- Home
- ArrowUp
- PageDown
- End
- ArrowRight
- ArrowLeft
- **ltr:** ArrowLeft
- **rtl:** ArrowRight
- Menu
- pointerdown
- pointermove
- keydown
- pointerdown
- pointermove
- MenuAnchor
- MenuPortal
- MenuContent
- MenuContent.ScrollLock
- right
- **aria-orientation:** vertical
- **outline:** none
- [data-radix-menu-content]
- Tab
- right
- MenuGroup
- MenuLabel
- MenuItem
- menu.itemSelect
- MenuCheckboxItem
- mixed
- MenuRadioGroup
- MenuRadioItem
- MenuItemIndicator
- MenuSeparator
- **aria-orientation:** horizontal
- MenuArrow
- MenuSub
- MenuSubTrigger
- **aria-haspopup:** menu
- right
- left
- right
- MenuSubContent
- rtl
- left
- open
- **open:** closed
- indeterminate
- checked
- **checked:** unchecked
- mouse
- DropdownMenu
- DropdownMenuTrigger
- **aria-haspopup:** menu
- open
- **open:** closed
- Enter
- ArrowDown
- Enter
- ArrowDown
- DropdownMenuPortal
- DropdownMenuContent
- --radix-dropdown-menu-content-transform-origin
- var(--radix-popper-transform-origin)
- --radix-dropdown-menu-content-available-width
- var(--radix-popper-available-width)
- --radix-dropdown-menu-content-available-height
- var(--radix-popper-available-height)
- --radix-dropdown-menu-trigger-width
- **--radix-dropdown-menu-trigger-width:** var(--radix-popper-anchor-width)
- --radix-dropdown-menu-trigger-height
- **--radix-dropdown-menu-trigger-height:** var(--radix-popper-anchor-height)
- DropdownMenuGroup
- DropdownMenuLabel
- DropdownMenuItem
- DropdownMenuCheckboxItem
- DropdownMenuRadioGroup
- DropdownMenuRadioItem
- DropdownMenuItemIndicator
- DropdownMenuSeparator
- DropdownMenuArrow
- DropdownMenuSubTrigger
- DropdownMenuSubContent
- --radix-dropdown-menu-content-transform-origin
- var(--radix-popper-transform-origin)
- --radix-dropdown-menu-content-available-width
- var(--radix-popper-available-width)
- --radix-dropdown-menu-content-available-height
- var(--radix-popper-available-height)
- --radix-dropdown-menu-trigger-width
- **--radix-dropdown-menu-trigger-width:** var(--radix-popper-anchor-width)
- --radix-dropdown-menu-trigger-height
- **--radix-dropdown-menu-trigger-height:** var(--radix-popper-anchor-height)
- @[({&]/,Ba=/[\/_+.#
- ${a},${s}
- ${t+" "+i.join(" ")}
- [cmdk-group=""]
- [cmdk-group-items=""]
- [cmdk-group-heading=""]
- [cmdk-item=""]
- ${zi}:not([aria-disabled="true"])
- cmdk-item-select
- search
- value
- cmdk-input
- cmdk-root
- id
- ${Ye} > *
- ${ye}[${ue}="${encodeURIComponent(h[0])}"]
- true
- value
- ${zi}[aria-selected="true"]
- value
- cmdk-root
- ArrowDown
- ArrowUp
- Home
- End
- Enter
- cmdk-label
- value
- cmdk-item
- cmdk-group
- cmdk-group-heading
- cmdk-group-items
- cmdk-separator
- search
- cmdk-input
- **autoCorrect:** off
- **aria-autocomplete:** list
- search
- Suggestions
- --cmdk-list-height
- px
- cmdk-list
- cmdk-list-sizer
- cmdk-overlay
- cmdk-dialog
- cmdk-empty
- Loading...
- cmdk-loading
- current
- render
- **clip:** rect(0, 0, 0, 0)
- Search Cognitum
- Search pages, current learning resources, use cases, and Cogs.
- cmdk-input-wrapper
- **:** _(string of 35372 characters omitted here; see raw extract)_
- smart-city
- industrial-automation
- energy-utilities
- **:** _(string of 163356 characters omitted here; see raw extract)_
- **kind:** service
- **title:** Cognitum Dashboard
- **description:** Your account overview, onboarding, services, usage, and next steps.
- **path:** /dashboard
- **keywords:** account
- welcome
- getting started
- overview
- **kind:** service
- **title:** Meta-LLM Studio
- **description:** Stream prompts, route across model tiers, run agents and inspect inference receipts.
- **path:** /dashboard/meta-llm
- **keywords:** meta llm routing
- models
- inference
- agents
- pods
- benchmarks
- **kind:** service
- **title:** Cognitum Comms
- **description:** Collaborate with Cognitum through streaming Meta-LLM conversations, commands, and mentions.
- **path:** /dashboard/comms
- **keywords:** chat
- collaboration
- AgentBBS
- guidance
- **kind:** service
- **title:** MCP workspace
- **description:** Connect end-user agents, discover tools and resources, and run the MCP playground.
- **path:** /dashboard/mcp
- **keywords:** mcp
- tools
- resources
- agents
- **kind:** service
- **title:** API workspace
- **description:** Manage tenant API keys and review usage, budgets, OAuth, and Meta-Proxy setup.
- **path:** /dashboard/apis
- **keywords:** API keys
- usage analytics
- oauth
- meta proxy
- **kind:** service
- **title:** Seed workspace
- **description:** Explore local intelligence, device APIs, private vector memory, and Cogs.
- **path:** /dashboard/seed
- **keywords:** seed
- edge
- hardware
- ruvector
- cogs
- **kind:** service
- **title:** RuView workspace
- **description:** Explore private WiFi sensing, spatial streams, radar views, and edge workflows.
- **path:** /dashboard/ruview
- **keywords:** wifi sensing
- radar
- people
- presence
- edge
- **kind:** service
- **title:** Your services
- **description:** Review live Cognitum services, tenancy, availability, and management actions.
- **path:** /dashboard/services
- **keywords:** service status
- harnessaas
- meta llm
- tenant
- **kind:** service
- **title:** Cognitum Support
- **description:** Create and follow tenant-scoped support conversations with Cognitum staff.
- **path:** /dashboard/support
- **keywords:** tickets
- help
- replies
- manage support
- **kind:** service
- **title:** Your marketplace
- **description:** Open purchased Cognitum apps, Seeds, setup guidance, and product settings.
- **path:** /dashboard/marketplace
- **keywords:** purchases
- apps
- orders
- settings
- **kind:** service
- **title:** Usage analytics
- **description:** Inspect actual requests, token usage, cost, model tiers, and budgets.
- **path:** /dashboard/analytics
- **keywords:** charts
- usage
- spend
- tokens
- budget
- **kind:** service
- **title:** Billing and subscriptions
- **description:** Manage Cognitum plans, payment methods, invoices, and upgrades.
- **path:** /dashboard/billing
- **keywords:** stripe
- payments
- subscription
- invoice
- upgrade
- **kind:** use-case
- **title:** ${o} use cases
- **description:** Browse Cognitum deployment patterns for ${o}.
- **path:** /use-cases/${t}
- ${t.title}. ${t.description}. ${(t.keywords||[]).join(" ")} ${t.kind}
- ${y} ${g} ${p}
- /learn/search-index.json
- **accept:** application/json
- **cache:** no-cache
- **kind:** learning
- Cognitum learning resource
- **path:** /learn/${s.slug}
- site-search:${l.id}
- **label:** All
- **label:** Services
- **label:** Pages
- **label:** Learn
- **label:** Use cases
- **label:** Cogs
- **trigger:** /all
- **label:** Search everything
- **description:** Pages, services, learning, use cases, and Cogs
- **trigger:** /services
- **label:** Find a service
- **description:** Meta-LLM, Comms, MCP, APIs, Seed, and account tools
- **trigger:** /learn
- **label:** Search current learning
- **description:** Nightly-published explainers, tutorials, and guides
- **trigger:** /use-cases
- **label:** Find a use case
- **description:** Solutions organized by domain and outcome
- **trigger:** /cogs
- **label:** Find a Cog
- **description:** Deployable edge and intelligence capabilities
- **trigger:** /ask
- **label:** Ask Cognitum
- **description:** Continue with streaming Meta-LLM guidance
- **trigger:** @meta-llm
- **label:** Meta-LLM
- **expansion:** meta llm
- **trigger:** @ruvector
- **label:** RuVector
- **expansion:** ruvector vector memory
- **trigger:** @seed
- **label:** Seed
- **expansion:** cognitum seed
- **trigger:** @ruview
- **label:** RuView
- **expansion:** ruview wifi sensing
- **trigger:** @harness
- **label:** MetaHarness
- **expansion:** metaharness harnessaas
- **trigger:** @api
- **label:** APIs
- **expansion:** cognitum api meta proxy oauth
- How do I build an agent?
- Private vector memory
- Connect Meta-Proxy OAuth
- WiFi sensing for healthcare
- **service:** Service
- **page:** Page
- **learning:** Learn
- use-case
- **use-case:** Use case
- **cog:** Cog
- use-case
- result:${t.id} ${o} ${t.title} ${t.description}
- all
- keydown
- **kind:** page
- **keywords:** keywords
- **kind:** use-case
- **description:** ${u.category} use case
- **path:** /use-cases/${u.categorySlug}/${u.slug}
- **kind:** cog
- **path:** /ruview
- all
- Show me what Cognitum can do and recommend a useful next step.
- /dashboard/comms
- **commsPrompt:** /search ${u}
- /ask
- ${u}
- Search Cognitum
- RuVector retrieval with Meta-LLM guidance when you need it.
- ${L.length} vectors
- Warming RuVector
- **placeholder:** Search, type / for workflows, or @ for capabilities…
- No close RuVector match.
- Ask Cognitum for guidance →
- **heading:** Workflow commands
- **value:** ${u.trigger} ${u.label}
- **heading:** Capability mentions
- **value:** ${u.trigger} ${u.label}
- Scope results to
- **heading:** Try a goal
- **heading:** Agentic shortcuts
- **value:** ${u.trigger} ${u.label}
- **heading:** RuVector matches${I!==null?` · ${I.toFixed(1)} ms`:""}
- match
- Private, in-browser RuVector search
- · ${g.length} live Learn records
- · build index fallback
- · updated ${d.slice(0,10)}
- Ask with Meta-LLM
- **label:** Services
- **to:** /services
- **label:** Enterprise
- **to:** /enterprise
- **desc:** Agentic AI inside your boundary.
- **label:** Consulting
- **to:** /consulting
- **desc:** Work with the team that builds it.
- **label:** Products
- **to:** /marketplace
- **label:** Marketplace
- **to:** /marketplace
- **desc:** Apps, appliances, and deployable solutions.
- **label:** Cogs
- **to:** /marketplace
- **desc:** Browse the governed Cog catalogue.
- **action:** open-cogs
- **label:** Company
- **to:** /team
- **label:** Team
- **to:** /team
- **desc:** Meet the people behind Cognitum.
- **label:** Consultants
- **to:** /team/directory?category=Consultants
- **desc:** Find the right expertise for your work.
- mobile-nav-panel
- #talk-to-expert
- /dashboard
- **/dashboard:** /login
- Dashboard
- **Dashboard:** Log in
- **alt:** Cognitum
- open-cogs
- **to:** /developers
- Developers
- **aria-haspopup:** dialog
- **title:** Connect via MCP
- **title:** Search
- **title:** Talk to us
- **aria-haspopup:** dialog
- **title:** Connect via MCP
- open-cogs
- **to:** /developers
- Developers
- Talk to us

_From bundle chunk `Footer-BiMHjX1x.js`:_

- US
- CA
- Do Not Sell or Share My Personal Information
- Your Privacy Choices
- Cookie Settings
- **aria-labelledby:** talk-to-expert-title
- **alt:** Cognitum
- Ready to explore
- proportional intelligence?
- Whether you're a consumer, enterprise, or distributor, we'd love to hear from you and discuss how Cognitum can transform your approach to intelligent systems.
- **heading:** Platform
- **label:** RuvStack
- **to:** /ruvstack
- **label:** Enterprise
- **to:** /enterprise
- **label:** Marketplace
- **to:** /marketplace
- **label:** Professional Services
- **to:** /services
- **heading:** Products
- **label:** RuView
- **to:** /ruview
- **label:** Ruflo
- **to:** /ruflo
- **label:** RuVector
- **to:** /ruvector
- **label:** OS
- **to:** /os
- **label:** Seed
- **to:** /marketplace
- **heading:** Developers
- **label:** Developer Portal
- **to:** /developers
- **label:** MCP Tools
- **to:** /mcp
- **label:** API Reference
- **to:** /api
- **label:** SDKs
- **to:** /sdks
- **label:** MetaHarness
- **to:** /metaharness
- **label:** Security
- **to:** /security
- **heading:** Resources
- **label:** Use Cases
- **to:** /use-cases
- **label:** Solutions
- **to:** /solutions
- **label:** Learn
- **to:** /learn
- **label:** Stories
- **to:** /stories
- **label:** Team
- **to:** /team
- **label:** Order
- **to:** /order
- **heading:** Legal
- **label:** Privacy
- **to:** /privacy
- **label:** Cookies
- **to:** /cookies
- **label:** Email Preferences
- **to:** /email-preferences
- Creators:
- Earn up to 25% on every Cognitum sale you refer.
- **to:** /affiliate
- Apply in 60 seconds →
- **alt:** Cognitum
- Intelligence for the real world. One platform, three ways to create value — sovereign, verifiable, edge-native agentic AI that runs inside your boundary.
- **to:** /order
- Order a Seed →
- Legal
- **to:** /affiliate
- Affiliate Program
- The specifications, figures, and statements on this site are subject to change and are not guaranteed. Performance data is derived from simulations and prototypes and may not reflect final production hardware.
- Cognitum. All rights reserved.
- **to:** /privacy
- Privacy
- **to:** /cookies
- Cookie Policy


## Appendix 43 — Contact form (site-wide component)

Source: (several pages)

> Verbatim strings extracted from the page's JavaScript chunk (`ContactForm-Y-XigzLE.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- Textarea
- Radio
- on
- RadioIndicator
- RadioBubbleInput
- checked
- click
- checked
- **checked:** unchecked
- ArrowUp
- ArrowDown
- ArrowLeft
- ArrowRight
- RadioGroup
- RadioGroupItem
- keydown
- keyup
- keydown
- keyup
- Enter
- RadioGroupIndicator
- https://cognitum.one/cf
- Name is required
- Name must be less than 100 characters
- Invalid email address
- Email must be less than 255 characters
- consumer
- enterprise
- distributor
- **required_error:** Please select an inquiry type
- Message is required
- Message must be less than 1000 characters
- **value:** consumer
- **label:** Consumer
- **value:** enterprise
- **label:** Enterprise
- **value:** distributor
- **label:** Distributor
- **smartphonekey:** I'm interested in SmartphoneKey. Please contact me about pricing, availability, and integration.
- product
- https://cognitum.one/cf/sendContactEmail
- **method:** POST
- **Content-Type:** application/json
- Failed to send message
- ${Fe}/saveNotifyLead
- **method:** POST
- **Content-Type:** application/json
- **source:** contact_form
- **title:** Message sent!
- **description:** We'll get back to you as soon as possible.
- **source:** contact_form
- Error sending contact form:
- **title:** Failed to send message
- **description:** Please try again or email us directly at ruv@ruv.net
- **name:** name
- Name
- **placeholder:** Your name
- **name:** email
- Email
- **placeholder:** your@email.com
- **name:** inquiryType
- I'm interested as a...
- **name:** message
- Message
- **placeholder:** Tell us about your needs...
- Sending...
- Send Message


## Appendix 44 — Pricing constants module

Source: (shared)

> Verbatim strings extracted from the page's JavaScript chunk (`pricing-DAUA4QEA.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- TBD
- Limited Edition · Numbered
- 6–8 weeks
- 2 weeks
- Includes a Cognitum Seed shipped within 2 weeks; your numbered Appliance follows in 6–8 weeks.
- **name:** Free
- **blurb:** Kick the tires — no card required.
- **features:** ~1.5M tokens / mo included
- ruFlo Swarm — limited agents per run
- Local agent workflow support
- Community support
- **cta:** Start free
- **name:** Pro
- **blurb:** For daily agentic work.
- **features:** ~15M tokens / mo included
- Swarm at scale — no per-run agent caps
- Priority task routing
- Priority compute + support
- **cta:** Get Pro
- **name:** Max 5×
- **blurb:** 5× the usage for heavy builders.
- **features:** 5× Pro's monthly usage
- Everything in Pro
- Higher rate limits + priority routing
- Priority support
- **cta:** Get Max 5×
- **name:** Max 20×
- **blurb:** 20× the usage for teams & always-on agents.
- **features:** 20× Pro's monthly usage
- Everything in Max 5×
- Top-priority compute
- Highest rate limits
- **cta:** Get Max 20×


## Appendix 45 — 404 page

Source: (any unknown path, e.g. /store, /cogs, /docs, /pricing, /faq, /support, /blog, /search)

> Verbatim strings extracted from the page's JavaScript chunk (`NotFound-DrBaM0sL.js`); order follows the source bundle, which is data-arrays first, then rendered copy. Raw: `docs/raw/website/extracted/`.

- 404 Error: User attempted to access non-existent route:
- **content:** noindex
- 404
- Page not found
- The page you're looking for doesn't exist or has moved. Let's get you back on track.
- Back to home
- **to:** /marketplace
- Browse the marketplace


## Appendix 46 — /learn articles (static HTML, full text)

Source: https://cognitum.one/learn/…

> These 13 pages are the only server-rendered (non-SPA) content pages on www.cognitum.one.

### /learn/building-multi-agent-swarms/

Source: https://cognitum.one/learn/building-multi-agent-swarms/

       Building Multi-Agent Swarms
  [COGNITUM](https://cognitum.one/) [Learn](/learn) [Seed](/seed)

#### Building Multi-Agent Swarms

Multi-agent swarms are systems where multiple independent agents work together. Each agent performs specific tasks. The swarm achieves a larger goal through cooperation. This approach can solve complex problems. It offers flexibility and resilience. Such systems can adapt to changing environments. They can also recover from individual agent failures. This guide explains how to build and manage these powerful systems. We will cover the core concepts and practical steps. You will learn to leverage Cognitum tools for your own swarm intelligence projects.

##### Understanding Agent Swarms

An agent swarm is a collection of autonomous agents. These agents interact with each other. They interact with their environment. Each agent has a specific role. The collective behavior of the swarm emerges from simple individual rules. This allows for complex system behavior without centralized control.

- Agents: Individual units that perceive, decide, and act. They can be software programs running on devices. They can also be physical robots. Each agent has a degree of autonomy. They make decisions based on their local information.

- Swarms: A group of agents working towards a common objective. The power of a swarm comes from its distributed nature. It is not reliant on a single point of failure. Swarms can scale easily. Adding more agents can increase system capabilities.

- Orchestration: The coordination and management of agents within a swarm. This ensures agents work efficiently together. Orchestration defines how agents communicate. It also defines how they share tasks. Proper orchestration is key to a functional and effective swarm.

##### Key Components for Swarm Intelligence

Building effective agent swarms requires specific tools. Cognitum provides components that support this. These tools help with sensing, processing, and coordination.

- Sensing and Perception: Agents need to understand their environment. This allows them to make informed decisions. RuView is a tool for camera-free WiFi sensing. It has 65,000+ stars on GitHub. RuView provides environmental data. This data can include presence detection or movement tracking. Camera-supervised pose training, using MediaPipe and ESP32 CSI, reaches 92.9% PCK@20 on the published RuView benchmark. This demonstrates its accuracy in specific applications. The RuView source code is available at [github.com/ruvnet/ruview](https://github.com/ruvnet/ruview).

- Data Processing: Agents often process sensed data. This transforms raw input into meaningful information. RuVector is a component for vector processing. It helps agents interpret complex data efficiently. This is crucial for tasks like pattern recognition or anomaly detection. The RuVector source code is published at [github.com/ruvnet/ruvector](https://github.com/ruvnet/ruvector).

- Agent Orchestration: Coordinating multiple agents is crucial for swarm success. Claude Flow manages agent interactions. It orchestrates their tasks. This ensures the swarm operates cohesively. It handles communication and task assignment. Claude Flow source code is published at [github.com/ruvnet/claude-flow](https://github.com/ruvnet/claude-flow).

- Hardware Foundation: Physical devices can host these agents. They provide the necessary computing power. The Cognitum Seed is a foundational device. It costs $257 USD at its Founding Member pre-sale price. It offers a compact and powerful platform. The Cognitum v0 Appliance is a Limited Edition numbered bundle. It costs $991. Only 1 of 1000 units are available. This bundle includes a Cognitum Seed. Its MSRP is $1,091. Customers can order up to 5 numbered units. Pre-orders for the v0 Appliance include a Cognitum Seed shipped within 2 weeks. The numbered Appliance follows in 6-8 weeks. Confirmed Cognitum orders ship to 40+ countries. This global reach makes these tools accessible.

##### Building a Multi-Agent Swarm: A Practical Guide

This section outlines the steps to create your own multi-agent system. Follow these steps to deploy a functional swarm.

- Set Up Your Foundation

Start by acquiring the necessary hardware. This provides the physical platform for your agents. The Cognitum Seed provides a robust platform for agents. It is available for $257 USD. For a more complete system, consider the Cognitum v0 Appliance. This Limited Edition bundle costs $991. It includes a Cognitum Seed. The v0 Appliance pre-orders ship the Seed within 2 weeks. The full Appliance arrives in 6-8 weeks. These devices provide the computing power for your agents. They are designed for reliable operation.  Order a Cognitum Seed from [cognitum.one/order](https://cognitum.one/order). This is your initial step.  Alternatively, pre-order a Cognitum v0 Appliance from [cognitum.one/appliance](https://cognitum.one/appliance). This option provides a complete bundle. * Ensure your network is ready for agent communication. Agents need to exchange data reliably.

- Integrate Sensing Agents

Deploy agents capable of perceiving their environment. Accurate sensing is vital for any intelligent system. RuView is an excellent choice for this. It uses camera-free WiFi sensing. This method offers privacy and flexibility.  Access the RuView source code at [github.com/ruvnet/ruview](https://github.com/ruvnet/ruview). This allows for customization.  Install RuView on your Cognitum device. Follow the provided instructions. * Configure RuView to collect environmental data. This data can include presence or movement information. RuView has 65,000+ stars on GitHub. Its benchmark shows 92.9% PCK@20 for camera-supervised pose training. This highlights its performance.

- Develop Processing Agents

Create agents that analyze the data collected by sensing agents. This transforms raw data into useful insights. RuVector can be used for this. It specializes in efficient data handling.  Review the RuVector source code at [github.com/ruvnet/ruvector](https://github.com/ruvnet/ruvector). Understand its capabilities.  Design agents to process RuView's output. For example, an agent might identify patterns in movement data. It could detect anomalies. * These agents transform raw data into actionable insights. This enables the swarm to make informed decisions.

- Orchestrate Your Swarm

Use Claude Flow to coordinate the activities of your agents. This ensures they work together efficiently. Effective orchestration is the backbone of a successful swarm.  Explore the Claude Flow source code at [github.com/ruvnet/claude-flow](https://github.com/ruvnet/claude-flow). Learn its features.  Define the roles and communication protocols for each agent. This creates a clear structure.  Set up Claude Flow to manage task distribution. It can also handle data flow between sensing and processing agents. This ensures smooth operation.  Configure Claude Flow to react to environmental changes. This allows the swarm to adapt dynamically. It can reassign tasks or adjust behaviors.

- Deploy and Monitor

Once configured, deploy your agent swarm. Continuous monitoring is essential for optimal performance.  Load your agent software onto your Cognitum Seed or v0 Appliance. Ensure all components are correctly installed.  Start the Claude Flow orchestration system. Verify that it initializes without errors.  Observe the swarm's behavior. Check if agents are communicating correctly. Look for any unexpected interactions.  Refine agent logic or orchestration rules as needed. This iterative process improves swarm effectiveness. Adjust parameters to enhance performance.

##### Conclusion

Multi-agent swarms offer a powerful way to tackle complex problems. They provide scalable and resilient solutions. By combining tools like RuView for sensing, RuVector for processing, and Claude Flow for orchestration, you can build intelligent systems. The Cognitum Seed and v0 Appliance provide the hardware foundation. This guide offers a practical path to developing your own agent swarms. For general support, contact hello@cognitum.one. For order specific questions, use orders@cognitum.one.

##### Frequently asked questions

How does Cognitum ensure data privacy and compliance for sensitive patient information when using RuView's WiFi sensing?
The article states RuView offers camera-free WiFi sensing. The available receipts corpus does not contain information on how Cognitum ensures data privacy or compliance for sensitive patient information. It also does not detail specific privacy features of RuView.
What are the technical specifications and integration capabilities of the Cognitum hardware and software components for our existing hospital infrastructure?
The Cognitum Seed costs $257 USD, and the v0 Appliance bundle is $991. RuView, RuVector, and Claude Flow source codes are published on GitHub. The receipts corpus does not provide detailed technical specifications for the hardware or specific integration capabilities with existing hospital infrastructure.
Can you provide more details on how RuView's camera-free WiFi sensing specifically aids in building automation for occupancy and energy management?
RuView is a camera-free WiFi sensing tool with over 65,000 stars on GitHub. It has a benchmark of 92.9% PCK@20 for camera-supervised pose training. The receipts corpus does not provide further details on its specific applications for building automation, occupancy sensing, or energy management.
What specific data collection, storage, and processing practices does RuView employ to ensure compliance with privacy regulations like GDPR or HIPAA, given its camera-free nature?
RuView is described as camera-free WiFi sensing. The available receipts corpus does not contain information regarding its specific data collection, storage, or processing practices. There is also no information provided about its compliance with privacy regulations such as GDPR or HIPAA.
Where can I find the full documentation, APIs, and community support for RuView, RuVector, and Claude Flow to begin development?
The source code for RuView is published at github.com/ruvnet/ruview, RuVector at github.com/ruvnet/ruvector, and Claude Flow at github.com/ruvnet/claude-flow. For general inquiries, you can contact hello@cognitum.one. The receipts corpus does not explicitly detail the availability of full documentation, specific APIs, or dedicated community support channels beyond the provided GitHub repositories.

- multi-agent

- swarm-intelligence

- cognitum-seed

- cognitum-v0-appliance

- ruview

- ruvector

- claude-flow

- tutorial

##### Related reading

- [Getting Started with Agentic Engineering](/learn/getting-started-agentic-engineering/)

 [Privacy](/privacy) [Security](/security) [hello@cognitum.one](mailto:hello@cognitum.one)

Written with AI assistance; facts reviewed by Cognitum engineering.

Last updated: 2026-06-12

     

### /learn/building-your-own-ai-smart-home-stack/

Source: https://cognitum.one/learn/building-your-own-ai-smart-home-stack/

       Building Your Own AI Smart Home Stack
  [COGNITUM](https://cognitum.one/) [Learn](/learn) [Seed](/seed)

#### Building Your Own AI Smart Home Stack

Many smart home devices use cloud services. This can raise privacy concerns. A self-hosted AI smart home stack offers a different path. It puts control directly in your hands. You manage your data locally. This approach boosts privacy. It also allows for deep customization.

##### What is a Self-Hosted AI Smart Home Stack?

A self-hosted AI smart home stack uses local hardware. It runs local software. Data processing happens on-site. This means personal information stays private. It does not go to external servers. This setup involves dedicated devices. It also uses open-source software. Together, these create a private and powerful smart environment. You own your data. You control your smart home's functions.

##### Core Hardware for Your Stack

###### The Cognitum Seed

The Cognitum Seed is a key piece of hardware. It acts as a local AI processing unit. It is made for self-hosted applications. The Seed is available at a special pre-sale price. This Founding Member price is $257 USD. This price is enforced by the server. [Link: https://cognitum.one/order]

###### The Cognitum v0 Appliance

For a complete, integrated system, consider the Cognitum v0 Appliance. This is a Limited Edition bundle. Only 1 of 1000 units will be made. Each v0 Appliance includes a Cognitum Seed. The v0 Appliance costs $991. Its Manufacturer's Suggested Retail Price (MSRP) is $1,091. Customers can order up to 5 numbered units. This offers a ready-to-use solution. [Link: https://cognitum.one/appliance]

##### Ordering and Shipping Information

Pre-orders for the v0 Appliance have specific shipping times. The included Cognitum Seed ships first. It arrives within 2 weeks. The numbered v0 Appliance follows. It ships in 6-8 weeks. Cognitum ships confirmed orders widely. We ship to 40+ countries. [Link: https://cognitum.one/appliance] [Link: https://cognitum.one/order]

##### Key Software Projects for Local AI

Cognitum supports an ecosystem of open-source software. These projects enable various AI applications. They are designed for local deployment. They help you build a powerful, private smart home.

###### 1. RuView: Camera-Free WiFi Sensing

RuView offers camera-free WiFi sensing. This technology detects presence. It also senses movement. It does this without traditional cameras. This greatly improves privacy in your home. RuView has gained strong community support. It has more than 65,000 stars on GitHub. [Link: https://github.com/ruvnet/ruview]

RuView has shown strong performance. Camera-supervised pose training was performed. This used MediaPipe and ESP32 CSI. It achieved 92.9% PCK@20. This was on the published RuView benchmark. This result highlights its accuracy. It shows its effectiveness for specific tasks. RuView helps you understand your home environment. It does this without visual data.

###### 2. RuVector: Vector Embeddings for AI

RuVector provides tools for vector embeddings. These are vital for many AI tasks. They help AI systems understand data. They process complex information. RuVector's source code is publicly available. This allows for transparency and community development. [Link: https://github.com/ruvnet/ruvector]

###### 3. Claude Flow: Agent Orchestration

Claude Flow helps orchestrate AI agents. It manages complex AI workflows. This allows different AI components to work together. They operate seamlessly. Its source code is also published. This project supports advanced AI system design. It helps create more intelligent home automation. [Link: https://github.com/ruvnet/claude-flow]

##### Benefits of a Self-Hosted Approach

Choosing a self-hosted AI smart home stack offers many benefits. These advantages focus on privacy, control, and reliability.

- Enhanced Privacy: Your personal data stays on your local devices. It is not sent to third-party cloud servers. This significantly reduces privacy risks. You retain full ownership of your information.

- Greater Control: You have complete control over your system. You can customize settings. You can define specific behaviors. This level of control is often not possible with commercial cloud-based products. You decide how your smart home operates.

- No Cloud Dependency: Your smart home continues to function. It works even without an internet connection. This ensures reliability. It avoids service disruptions. These can happen with cloud providers. Your home remains smart and responsive.

- Open-Source Flexibility: The software components are open source. This allows for community contributions. It enables advanced users to modify and extend functionality. You can adapt the system to unique needs. This fosters innovation.

##### Building Your Stack: A Step-by-Step Guide

Setting up your self-hosted AI smart home stack involves a few key steps.

- Acquire Your Hardware:

Begin by selecting your core hardware. The Cognitum Seed offers a strong starting point. For a more comprehensive package, consider the Cognitum v0 Appliance. You can order these directly from the Cognitum website. [Link: https://cognitum.one/order] [Link: https://cognitum.one/appliance]

- Install Core Software:

Once your hardware arrives, install the necessary operating system. Then, deploy the core AI frameworks. Detailed instructions are typically provided with the hardware. This sets up the foundation for your AI applications.

- Integrate Open-Source Projects:

Explore the Ruvnet GitHub repositories. Download and integrate projects like RuView, RuVector, and Claude Flow. These tools expand your smart home's capabilities. They add advanced sensing and processing. [Link: https://github.com/ruvnet/ruview] [Link: https://github.com/ruvnet/ruvector] [Link: https://github.com/ruvnet/claude-flow]

- Configure and Customize:

Tailor the software to your specific requirements. Set up automation rules. Define how your AI stack interacts with your home environment. The open-source nature allows for deep customization. You can create a truly personalized smart home.

##### Support and Further Information

For general questions, contact hello@cognitum.one. For specific order support, reach out to orders@cognitum.one. You can also explore the Cognitum knowledge library. It offers more resources and insights. [Link: /learn]

##### Frequently asked questions

How does this solution ensure data security and compliance with healthcare regulations like HIPAA, especially when integrating with existing hospital infrastructure?
The article states that personal information stays private by processing data on-site, not sending it to external servers. RuView offers camera-free WiFi sensing, which detects presence and movement without traditional cameras. The provided information does not detail specific security protocols, HIPAA compliance, or integration methods for hospital infrastructure.
What are the technical specifications of the Cognitum Seed or v0 Appliance (e.g., CPU, RAM, storage, network interfaces) to assess its suitability for deployment in a hospital environment, and what APIs are available for integration?
The Cognitum Seed is a local AI processing unit, and the v0 Appliance includes a Seed. RuView, RuVector, and Claude Flow are open-source software projects. The provided information does not specify the CPU, RAM, storage, network interfaces, or available APIs for the Cognitum hardware or software.
How does the Cognitum stack scale to cover multiple zones or an entire large building, and what are the specific requirements for sensor placement and network infrastructure to ensure reliable coverage for camera-free sensing?
The Cognitum v0 Appliance is available in a limited edition, with up to 5 units per customer. RuView provides camera-free WiFi sensing for presence and movement detection, achieving 92.9% PCK@20 on a benchmark. The provided information does not detail how the system scales for large buildings, specific sensor placement requirements, or network infrastructure needs.
Beyond 'local data processing,' what specific data minimization strategies, access controls, and audit capabilities are built into the Cognitum stack and its open-source components to ensure compliance with privacy regulations like GDPR or CCPA?
The system emphasizes local data processing, meaning personal information stays on-site and is not sent to external servers. RuView uses camera-free WiFi sensing for presence and movement detection. The provided information does not detail specific data minimization strategies, access controls, audit capabilities, or compliance with regulations like GDPR or CCPA.
What are the specific open-source licenses for RuView, RuVector, and Claude Flow, and what documentation (APIs, SDKs, contribution guides) is available to facilitate custom development and integration with other systems?
RuView, RuVector, and Claude Flow source codes are published on GitHub. RuView has over 65,000 stars on GitHub. The provided information does not specify the open-source licenses for these projects, nor does it detail available APIs, SDKs, or contribution guides.

- smart home

- ai

- self-hosted

- privacy

- cognitum

- ruview

- ruvector

- claude flow

##### Related reading

- [Camera-Free Fall Detection for Elderly Care](/learn/camera-free-fall-detection-elderly-care/)

- [No-Cloud Edge AI for Enhanced Privacy](/learn/no-cloud-edge-ai-privacy/)

- [WiFi Sensing vs. Cameras: A Privacy Comparison](/learn/wifi-sensing-vs-cameras-privacy/)

- [Camera-Free Patient Monitoring in Hospitals](/learn/camera-free-patient-monitoring-hospitals/)

- [Camera-Free Retail Occupancy Analytics](/learn/camera-free-retail-occupancy-analytics/)

 [Privacy](/privacy) [Security](/security) [hello@cognitum.one](mailto:hello@cognitum.one)

Written with AI assistance; facts reviewed by Cognitum engineering.

Last updated: 2026-06-12

     

### /learn/camera-free-fall-detection-elderly-care/

Source: https://cognitum.one/learn/camera-free-fall-detection-elderly-care/

       Camera-Free Fall Detection for Elderly Care
  [COGNITUM](https://cognitum.one/) [Learn](/learn) [Seed](/seed)

#### Camera-Free Fall Detection for Elderly Care

Falls present a significant challenge in elderly care facilities. They can lead to serious injuries, reduced mobility, and a decline in quality of life. Traditional monitoring methods often rely on cameras. While effective, cameras introduce privacy concerns for residents and their families. This can create discomfort and resistance to essential monitoring.

Camera-free sensing technology offers a powerful alternative. It provides continuous, discreet monitoring without visual feeds. This approach respects resident privacy while still enabling timely responses to falls.

##### The Need for Privacy in Care

Elderly care is a sensitive environment. Residents deserve dignity and privacy. Constant camera surveillance can feel intrusive. It can erode trust and comfort. A system that protects privacy is crucial for resident well-being. It also helps facilities maintain a respectful atmosphere.

##### How Camera-Free Sensing Works

Camera-free fall detection uses ambient signals. These signals are often from existing Wi-Fi networks. The technology monitors changes in these signals. When a person moves, they disrupt the Wi-Fi signals in a room. Specialized sensors detect these disruptions.

Machine learning algorithms analyze the signal patterns. They learn to distinguish normal movements from a fall event. This allows the system to identify falls accurately. It triggers alerts without ever recording images or videos.

One such technology is RuView. RuView focuses on camera-free WiFi sensing. It processes environmental changes to understand activity. This method ensures privacy. It provides critical data for fall detection. RuView has gained significant attention, with 65,000+ stars on GitHub. The RuView source code is published at [github.com/ruvnet/ruview](https://github.com/ruvnet/ruview).

##### Benefits for Elderly Care Facilities

Implementing camera-free fall detection brings several advantages:

- Enhanced Resident Privacy: No visual data is collected. This respects personal space. It maintains dignity for residents.

- Timely Fall Detection: The system provides immediate alerts upon detecting a fall. This allows staff to respond quickly. Fast response can reduce injury severity.

- Reduced False Alarms: Advanced algorithms differentiate between falls and other activities. This minimizes unnecessary staff interventions. It improves operational efficiency.

- Non-Invasive Monitoring: Sensors integrate discreetly into the environment. They do not require residents to wear devices. This promotes comfort and independence.

- Peace of Mind: Families know their loved ones are monitored respectfully. Staff can focus on care, confident in the monitoring system.

- Easy Deployment: The technology often leverages existing infrastructure. This simplifies installation. It reduces disruption to daily operations.

##### RuView Technology in Detail

RuView is a key example of camera-free sensing. It uses Wi-Fi signals to detect human presence and activity. This system can be trained for specific applications. For instance, camera-supervised pose training, using MediaPipe and ESP32 CSI, reaches 92.9% PCK@20 on the published RuView benchmark. This benchmark demonstrates the system's accuracy in identifying poses.

Beyond fall detection, the underlying principles of RuView can support other applications. These include activity monitoring and occupancy sensing. Related open-source projects further expand capabilities. RuVector source code is published at [github.com/ruvnet/ruvector](https://github.com/ruvnet/ruvector). It handles vector embeddings. Claude Flow, for agent orchestration, is published at [github.com/ruvnet/claude-flow](https://github.com/ruvnet/claude-flow). These tools provide a robust ecosystem for advanced sensing solutions.

##### Implementing a Camera-Free System

Deploying a camera-free fall detection system involves several steps. These steps ensure effective and reliable operation.

- Assess Facility Needs: Identify areas with the highest fall risk. Determine coverage requirements for each room or zone. Consider the layout of the facility.

- Select Appropriate Hardware: Choose sensing devices compatible with the technology. Cognitum offers specialized hardware for this purpose. The Cognitum Seed is a foundational device. It costs $257 USD at its Founding Member pre-sale price. The Cognitum v0 Appliance is a more comprehensive solution. It is a $991 Limited Edition numbered bundle. Only 1 of 1000 units are available. It includes a Cognitum Seed. The MSRP for the v0 Appliance is $1,091. Customers can order up to 5 numbered units.

- Strategic Sensor Placement: Install sensors in optimal locations. This ensures complete coverage. It minimizes signal interference. Placement should account for furniture and room geometry.

- System Configuration and Training: Configure the software to the specific environment. This may involve an initial training period. The system learns the unique signal patterns of the space. This improves detection accuracy.

- Integration with Alert Systems: Connect the fall detection system to existing alert protocols. This ensures staff receive immediate notifications. Alerts can go to mobile devices or central monitoring stations.

- Ongoing Monitoring and Maintenance: Regularly review system performance. Perform routine maintenance. This ensures continued accuracy and reliability. Adjust settings as needed based on facility changes.

##### Cognitum Hardware for Deployment

Cognitum provides hardware designed for advanced sensing applications. These devices form the basis for camera-free fall detection systems.

###### Cognitum Seed

The Cognitum Seed is a core component. It serves as a foundational device for sensing projects.

- Price: The Founding Member pre-sale price is $257 USD. This price is server-enforced.

- Availability: Orders can be placed at [cognitum.one/order](https://cognitum.one/order).

- Shipping: Confirmed Cognitum orders ship to 40+ countries.

###### Cognitum v0 Appliance

The Cognitum v0 Appliance is a ready-to-deploy solution. It offers enhanced capabilities for advanced sensing.

- Limited Edition: This is a numbered bundle, 1 of 1000 units.

- Price: It costs $991. The MSRP is $1,091.

- Included: Each v0 Appliance includes a Cognitum Seed.

- Purchase Limit: Customers can order up to 5 numbered units.

- Lead Times: Pre-orders include a Cognitum Seed shipped within 2 weeks. The numbered Appliance follows in 6-8 weeks.

- Availability: More details and ordering are available at [cognitum.one/appliance](https://cognitum.one/appliance).

##### Conclusion

Camera-free fall detection represents a significant step forward in elderly care. It addresses the critical need for safety. It also upholds the privacy and dignity of residents. Technologies like RuView, supported by Cognitum hardware, offer robust solutions. They provide accurate, non-invasive monitoring. This helps create safer, more respectful care environments.

To learn more about Cognitum products and solutions, visit [cognitum.one](https://cognitum.one). For general inquiries, contact hello@cognitum.one. For order support, reach out to orders@cognitum.one.

##### Frequently asked questions

What is the initial investment for deploying this camera-free fall detection system in our facility?
The Cognitum Seed costs $257 USD at its Founding Member pre-sale price. The Cognitum v0 Appliance, which includes a Seed, is a $991 Limited Edition numbered bundle. The corpus does not provide information on software licensing, ongoing service fees, or total cost for facility-wide deployment.
What are the technical requirements for integrating this system with our existing IT infrastructure and what level of control do we have over the underlying technology?
The source code for RuView, RuVector, and Claude Flow is published on GitHub. Camera-supervised pose training for RuView uses MediaPipe and ESP32 CSI. The corpus does not detail specific integration APIs, network requirements, or scaling information for hospital IT infrastructure.
What are the physical installation specifications and infrastructure requirements for integrating these sensors discreetly into a building's design?
The article states that sensors integrate discreetly into the environment and leverage existing Wi-Fi networks. The corpus does not provide specific details on physical installation requirements, sensor dimensions, power needs, or detailed infrastructure compatibility for building integration.
How does this camera-free system ensure compliance with healthcare privacy regulations like HIPAA, given it still processes data about individuals?
The system uses camera-free WiFi sensing and collects no visual data. The corpus does not contain information about specific compliance with healthcare privacy regulations like HIPAA or how non-visual data is handled, stored, or secured.
Where can I access the technical documentation and source code to understand, customize, or extend the capabilities of the RuView system?
The RuView source code is published at github.com/ruvnet/ruview. Related open-source projects include RuVector at github.com/ruvnet/ruvector and Claude Flow at github.com/ruvnet/claude-flow. The corpus does not detail specific APIs, SDKs, or further developer documentation beyond these repository links.

- elderly care

- fall detection

- privacy

- wifi sensing

- cognitum

- ruview

##### Related reading

- [No-Cloud Edge AI for Enhanced Privacy](/learn/no-cloud-edge-ai-privacy/)

- [WiFi Sensing vs. Cameras: A Privacy Comparison](/learn/wifi-sensing-vs-cameras-privacy/)

 [Privacy](/privacy) [Security](/security) [hello@cognitum.one](mailto:hello@cognitum.one)

Written with AI assistance; facts reviewed by Cognitum engineering.

Last updated: 2026-06-12

     

### /learn/camera-free-patient-monitoring-hospitals/

Source: https://cognitum.one/learn/camera-free-patient-monitoring-hospitals/

       Camera-Free Patient Monitoring in Hospitals
  [COGNITUM](https://cognitum.one/) [Learn](/learn) [Seed](/seed)

#### Camera-Free Patient Monitoring in Hospitals

Hospitals require effective patient monitoring. This monitoring must also respect patient privacy. Traditional camera-based systems raise privacy concerns. Cognitum offers a different approach. It uses camera-free sensing technology. This technology supports patient monitoring without visual data.

##### The Need for Private Monitoring

Patient care involves continuous observation. This ensures safety and timely intervention. However, patients have a right to privacy. Especially in sensitive environments like hospital rooms. Camera systems can intrude on this privacy. They can also create discomfort for patients and their families. A solution is needed that protects privacy. It must still provide critical monitoring data.

##### Introducing RuView: Camera-Free Sensing

Cognitum's RuView technology addresses this need. RuView uses camera-free WiFi sensing. This means it does not capture images or video. Instead, it senses movement and presence through WiFi signals. This preserves patient privacy. RuView has gained significant attention. It has 65,000+ stars on GitHub. The RuView source code is published at [github.com/ruvnet/ruview](https://github.com/ruvnet/ruview).

##### How RuView Works for Monitoring

RuView's core capability is sensing without cameras. This is important for patient monitoring. It can detect activity in a room. This includes movement patterns. The technology supports advanced applications. For example, camera-supervised pose training has been developed. This training uses MediaPipe and ESP32 CSI. It achieved 92.9% PCK@20 on the published RuView benchmark. This benchmark demonstrates its accuracy. Such capabilities can be adapted for hospital use. They can help monitor patient position or activity levels. This provides valuable data to caregivers. It does so without compromising visual privacy.

##### The Cognitum Seed: A Core Component

The Cognitum Seed is a foundational device. It is central to many Cognitum applications. This includes solutions for patient monitoring. The Cognitum Seed costs $257 USD. This is the Founding Member pre-sale price. This price is server-enforced. You can learn more about the Seed and order it at [cognitum.one/order](https://cognitum.one/order). The Seed provides the processing power. It also offers the connectivity needed for sensing tasks. It is a compact and powerful unit. It can be integrated into various hospital settings.

##### Building Advanced Systems with the Cognitum v0 Appliance

For more comprehensive deployments, the Cognitum v0 Appliance is available. This appliance is a Limited Edition numbered bundle. Only 1 of 1000 units are available. The v0 Appliance is priced at $991. Its Manufacturer's Suggested Retail Price (MSRP) is $1,091. Each v0 Appliance bundle includes a Cognitum Seed. Customers can order up to 5 numbered units. You can find more details and pre-order the Appliance at [cognitum.one/appliance](https://cognitum.one/appliance).

The v0 Appliance offers an integrated solution. It combines hardware and software. This makes it suitable for larger-scale deployments. Pre-orders for the v0 Appliance have specific shipping details. Cognitum Seed units included with v0 Appliance pre-orders ship within 2 weeks. The numbered Appliance itself follows in 6-8 weeks. This staggered shipping ensures quick access to the core Seed technology.

##### Expanding Capabilities with Other Cognitum Tools

Cognitum's ecosystem includes other powerful tools. These can enhance monitoring solutions.

- RuVector: This technology complements RuView. It focuses on vector processing. The RuVector source code is published at [github.com/ruvnet/ruvector](https://github.com/ruvnet/ruvector). This can be used for advanced data analysis. It helps in interpreting the sensor data from RuView.

- Claude Flow: This tool is for agent orchestration. It helps manage complex systems. Claude Flow is published at [github.com/ruvnet/claude-flow](https://github.com/ruvnet/claude-flow). In a hospital setting, Claude Flow could orchestrate multiple monitoring devices. It can manage data flows and alerts. This creates a cohesive monitoring network.

##### Benefits for Hospitals

Implementing camera-free monitoring offers several advantages:

- Enhanced Patient Privacy: No visual data is captured. This respects patient dignity and privacy.

- Reduced Patient Discomfort: Patients feel more comfortable without cameras. This can improve their overall experience.

- Objective Data Collection: The system provides data on movement and presence. This data is objective and consistent.

- Scalability: Cognitum solutions can be scaled. They can cover individual rooms or entire wards.

- Integration: The technology can integrate with existing hospital systems. This allows for seamless data flow.

##### Deployment and Support

Cognitum makes its technology accessible globally. Confirmed Cognitum orders ship to 40+ countries. This global reach supports hospitals worldwide. For general inquiries, contact hello@cognitum.one. For order-specific support, contact orders@cognitum.one.

##### Conclusion

Camera-free patient monitoring is a vital innovation. It addresses the dual needs of care and privacy. Cognitum's RuView technology provides this solution. Supported by the Cognitum Seed and v0 Appliance, hospitals can implement advanced systems. These systems deliver crucial monitoring data. They do so while upholding patient privacy. Explore these technologies further. Visit [/learn/](https://cognitum.one/learn) for more information.

##### Frequently asked questions

Beyond not capturing images, what specific mechanisms are in place to secure the movement and presence data collected by RuView, and how does this align with healthcare data privacy regulations?
RuView uses camera-free WiFi sensing and does not capture images or video. The corpus does not provide details on specific data security mechanisms, data handling, or alignment with healthcare data privacy regulations like HIPAA.
What are the specific technical requirements for deploying RuView and the Cognitum Seed/v0 Appliance within our existing hospital IT infrastructure, and what is the expected performance for patient monitoring tasks?
The Cognitum Seed costs $257, and the v0 Appliance bundle costs $991. Camera-supervised pose training using MediaPipe and ESP32 CSI reached 92.9% PCK@20 on the published RuView benchmark. The corpus does not detail specific technical infrastructure requirements for deployment or expected performance for general patient monitoring tasks.
What are the physical installation requirements for the Cognitum Seed and v0 Appliance, including power, network connectivity, and mounting, to scale for a multi-room or multi-ward deployment?
The Cognitum Seed costs $257, and the v0 Appliance bundle costs $991. The v0 Appliance is a Limited Edition of 1000 units. The corpus does not provide details on physical installation requirements, power, network connectivity, or mounting for these devices.
Since RuView is camera-free, what specific types of data are collected about patient movement and presence, how is this data processed, and what measures are in place to ensure patient anonymity and compliance with privacy regulations?
RuView uses camera-free WiFi sensing and does not capture images or video. The corpus does not specify the exact types of data collected, how it is processed, or specific measures for patient anonymity or compliance with privacy regulations.
What open-source resources, APIs, or SDKs are available for developers to integrate RuView, RuVector, and Claude Flow into custom patient monitoring applications or existing hospital systems?
The source code for RuView, RuVector, and Claude Flow is published on GitHub. RuView has over 65,000 stars on GitHub. The corpus does not explicitly mention specific APIs or SDKs.

- patient monitoring

- hospitals

- camera-free

- RuView

- Cognitum Seed

##### Related reading

- [Camera-Free Fall Detection for Elderly Care](/learn/camera-free-fall-detection-elderly-care/)

- [No-Cloud Edge AI for Enhanced Privacy](/learn/no-cloud-edge-ai-privacy/)

- [WiFi Sensing vs. Cameras: A Privacy Comparison](/learn/wifi-sensing-vs-cameras-privacy/)

- [Building Your Own AI Smart Home Stack](/learn/building-your-own-ai-smart-home-stack/)

- [Camera-Free Retail Occupancy Analytics](/learn/camera-free-retail-occupancy-analytics/)

 [Privacy](/privacy) [Security](/security) [hello@cognitum.one](mailto:hello@cognitum.one)

Written with AI assistance; facts reviewed by Cognitum engineering.

Last updated: 2026-06-12

     

### /learn/camera-free-retail-occupancy-analytics/

Source: https://cognitum.one/learn/camera-free-retail-occupancy-analytics/

       Camera-Free Retail Occupancy Analytics
  [COGNITUM](https://cognitum.one/) [Learn](/learn) [Seed](/seed)

#### Camera-Free Retail Occupancy Analytics

Retail businesses need to understand customer flow. This includes how many people are in a store. It also covers how long they stay. Traditional methods often use cameras. Cameras raise privacy concerns. Customers may feel uncomfortable. Businesses seek alternatives. They want solutions that respect privacy. They also need accurate data.

###### The Challenge of Privacy

Using cameras for occupancy analytics has drawbacks. Video footage can identify individuals. This creates privacy risks. Data storage and security become complex. Retailers need to balance insights with customer trust. A camera-free approach solves these issues. It protects customer privacy. It still provides valuable operational data.

###### Introducing Camera-Free Sensing

Cognitum offers a new way. It uses camera-free WiFi sensing. This technology detects human presence. It does not use visual data. Instead, it analyzes changes in WiFi signals. These changes occur when people move through an area. This method is inherently privacy-preserving. It collects no personally identifiable information.

RuView is a key part of this technology. RuView is a camera-free WiFi sensing system. It has gained significant attention. RuView has 65,000+ stars on GitHub. Its source code is published at [github.com/ruvnet/ruview](https://github.com/ruvnet/ruview). This open approach allows for transparency. It also fosters community development.

###### How RuView Works

RuView uses WiFi signals to sense presence. It does this without cameras. The system detects subtle changes in the wireless environment. These changes indicate movement. This allows for accurate occupancy counting. It also tracks movement patterns.

Here is a simplified overview:

- Signal Emission: A device emits standard WiFi signals. These signals fill the space.

- Signal Interaction: People moving in the space interact with these signals. Their bodies absorb, reflect, and refract the WiFi waves.

- Signal Reception: A receiver captures the altered WiFi signals.

- Data Analysis: RuView software processes these signal changes. It uses advanced algorithms. These algorithms interpret the signal patterns. They identify human presence and movement.

- Occupancy Calculation: The system translates signal data into occupancy metrics. This includes counts of people. It also tracks their general location within a zone.

RuView's underlying technology is robust. Camera-supervised pose training has been benchmarked. Using MediaPipe and ESP32 CSI, it reaches 92.9% PCK@20. This benchmark is on the published RuView benchmark. This demonstrates its accuracy for sensing applications.

###### Benefits for Retail Operations

Camera-free occupancy analytics offers many advantages.

- Enhanced Privacy: No cameras mean no video footage. This eliminates privacy concerns. Customers feel more comfortable. Businesses comply with data protection laws more easily.

- Accurate Insights: Retailers gain precise data. They understand foot traffic. They see peak hours. They can optimize staffing levels. They can also improve store layouts.

- Operational Efficiency: Data helps manage store capacity. It informs cleaning schedules. It supports energy management. For example, lighting or HVAC can adjust based on occupancy.

- Cost-Effective Deployment: WiFi sensing hardware can be less intrusive. It may be simpler to install than complex camera systems.

- Versatile Applications: Beyond retail, this technology applies to offices, smart buildings, and more. Any space needing occupancy data without visual monitoring can benefit.

###### Cognitum Solutions for Retail

Cognitum provides hardware that leverages this technology. These solutions help businesses deploy camera-free analytics.

The Cognitum Seed is a core component. It costs $257 USD. This is a Founding Member pre-sale price. The price is server-enforced. The Seed is designed for easy integration. It enables local processing of WiFi sensing data.

For a complete solution, consider the Cognitum v0 Appliance. This is a Limited Edition numbered bundle. Only 1 of 1000 units are available. It costs $991. The MSRP is $1,091. Each v0 Appliance includes a Cognitum Seed. Customers can order up to 5 numbered units.

Pre-orders for the v0 Appliance ship in stages. The included Cognitum Seed ships within 2 weeks. The numbered Appliance follows in 6-8 weeks. This ensures you can start development quickly.

Confirmed Cognitum orders ship to 40+ countries. This global reach makes the technology accessible.

###### Getting Started

Explore camera-free occupancy analytics today. Visit [cognitum.one](https://cognitum.one) to learn more. You can also find the RuView source code at [github.com/ruvnet/ruview](https://github.com/ruvnet/ruview). Other related projects include RuVector at [github.com/ruvnet/ruvector](https://github.com/ruvnet/ruvector) and Claude Flow for agent orchestration at [github.com/ruvnet/claude-flow](https://github.com/ruvnet/claude-flow).

For general inquiries, contact [hello@cognitum.one](mailto:hello@cognitum.one). For order support, reach out to [orders@cognitum.one](mailto:orders@cognitum.one).

##### Frequently asked questions

How does Cognitum's camera-free WiFi sensing ensure patient privacy, and what are the costs for the core components?
The system uses camera-free WiFi sensing, and the article draft claims it collects no personally identifiable information. A Cognitum Seed costs $257 USD. The Cognitum v0 Appliance, which includes a Seed, costs $991.
What are the technical performance benchmarks and open-source aspects of RuView, and what hardware is available for deployment?
Camera-supervised pose training reaches 92.9% PCK@20 on the published RuView benchmark. RuView source code is published on GitHub, as are RuVector and Claude Flow. The Cognitum Seed costs $257 USD, and the Cognitum v0 Appliance bundle is $991.
What hardware is required for deployment in a smart building, and what is known about the technology's accuracy for sensing applications?
The Cognitum Seed costs $257 USD, and the Cognitum v0 Appliance is a $991 bundle that includes a Seed. Camera-supervised pose training reaches 92.9% PCK@20 on the published RuView benchmark. The corpus does not provide details on specific integration with smart building systems or physical deployment requirements.
What data does the camera-free WiFi sensing system collect, and how does it ensure privacy?
The system uses camera-free WiFi sensing. The article draft states it collects no personally identifiable information and is inherently privacy-preserving. The corpus does not provide further details on specific data collected or compliance certifications.
Is the core technology open-source, what development resources are available, and what hardware can I use to start experimenting?
RuView source code is published at github.com/ruvnet/ruview, and it has 65,000+ stars on GitHub. RuVector and Claude Flow source codes are also published. The Cognitum Seed costs $257 USD, and the Cognitum v0 Appliance is available for $991.

- retail

- occupancy

- privacy

- wifi sensing

- ruview

- analytics

##### Related reading

- [Camera-Free Fall Detection for Elderly Care](/learn/camera-free-fall-detection-elderly-care/)

- [No-Cloud Edge AI for Enhanced Privacy](/learn/no-cloud-edge-ai-privacy/)

- [WiFi Sensing vs. Cameras: A Privacy Comparison](/learn/wifi-sensing-vs-cameras-privacy/)

- [Building Your Own AI Smart Home Stack](/learn/building-your-own-ai-smart-home-stack/)

- [Camera-Free Patient Monitoring in Hospitals](/learn/camera-free-patient-monitoring-hospitals/)

 [Privacy](/privacy) [Security](/security) [hello@cognitum.one](mailto:hello@cognitum.one)

Written with AI assistance; facts reviewed by Cognitum engineering.

Last updated: 2026-06-12

     

### /learn/getting-started-agentic-engineering/

Source: https://cognitum.one/learn/getting-started-agentic-engineering/

       Getting Started with Agentic Engineering
  [COGNITUM](https://cognitum.one/) [Learn](/learn) [Seed](/seed)

#### Getting Started with Agentic Engineering

Agentic engineering is an approach to building intelligent systems. These systems use AI models to perform tasks autonomously. They can plan, execute, and adapt their actions. This method moves beyond simple prompt-response interactions. It enables more complex, goal-oriented behaviors.

##### What is Agentic Engineering?

Agentic engineering focuses on creating software agents. An agent is a program that perceives its environment. It then takes actions to achieve specific goals. These agents often use large language models (LLMs) as their "brain." They can break down complex problems into smaller steps. They can also use tools to interact with the real world or other systems.

Key characteristics of agentic systems include:

- Autonomy: Agents can operate without constant human intervention.

- Goal-Oriented: They work towards defined objectives.

- Tool Use: Agents can leverage external tools to expand their capabilities.

- Adaptability: They can adjust their plans based on new information.

##### Core Components of Agentic Systems

Building an agentic system typically involves several key components:

- The Agent: This is the central intelligence. It often uses an LLM to reason, plan, and make decisions. The agent interprets the task and decides on the best course of action.

- Tools: These are functions or APIs the agent can call. Tools allow agents to perform specific actions. Examples include searching the web, running code, or interacting with hardware.

- Orchestration: This component manages the flow of tasks. It ensures agents execute steps in the correct order. It also handles communication between different agents or tools. Claude Flow is an example of an agent orchestration framework. Its source code is published at [github.com/ruvnet/claude-flow](https://github.com/ruvnet/claude-flow).

- Memory: Agents need to remember past interactions and observations. This memory helps them maintain context and learn over time.

##### Open-Source Tools for Agentic Development

Several open-source projects support agentic engineering. These tools provide foundational capabilities for building intelligent agents.

- RuView: This project focuses on camera-free WiFi sensing. It has 65,000+ stars on GitHub. RuView enables systems to perceive human presence and activity without cameras. Camera-supervised pose training using MediaPipe and ESP32 CSI reaches 92.9% PCK@20 on the published RuView benchmark. The RuView source code is published at [github.com/ruvnet/ruview](https://github.com/ruvnet/ruview).

- RuVector: This tool is designed for vector processing. Vector databases and embeddings are crucial for giving agents access to vast amounts of information. The RuVector source code is published at [github.com/ruvnet/ruvector](https://github.com/ruvnet/ruvector).

- Claude Flow: As mentioned, Claude Flow provides agent orchestration capabilities. It helps manage complex agent workflows. Its source code is published at [github.com/ruvnet/claude-flow](https://github.com/ruvnet/claude-flow).

These projects offer building blocks. Developers can use them to create custom agentic solutions.

##### Getting Started: A Step-by-Step Guide

Embarking on agentic engineering can seem complex. Here is a structured approach to begin your journey.

###### 1. Understand the Fundamentals

- Learn AI Basics: Familiarize yourself with large language models (LLMs). Understand how they process information and generate responses.

- Explore Agent Paradigms: Research different agent architectures. Look into concepts like ReAct (Reasoning and Acting) and Chain-of-Thought prompting.

- Review Use Cases: Study examples of agentic systems in action. This helps inspire your own projects.

###### 2. Experiment with Open-Source Frameworks

- Clone Repositories: Download and explore the source code for projects like RuView, RuVector, and Claude Flow.

 Get RuView: `git clone https://github.com/ruvnet/ruview.git`  Get RuVector: `git clone https://github.com/ruvnet/ruvector.git` * Get Claude Flow: `git clone https://github.com/ruvnet/claude-flow.git`

- Run Examples: Start by running the provided examples in these repositories. This helps you see how the components work.

- Modify and Extend: Begin making small changes to the examples. This builds your understanding of the code.

###### 3. Consider Hardware for Deployment

For local agentic deployments, specialized hardware can be beneficial. Cognitum offers devices designed for this purpose.

- The Cognitum Seed: This device is a starting point for local AI. The Founding Member pre-sale price for the Cognitum Seed is $257 USD. You can learn more and order at [cognitum.one/order](https://cognitum.one/order).

- The Cognitum v0 Appliance: This is a more comprehensive solution. It is a Limited Edition numbered bundle, with 1 of 1000 units available. The v0 Appliance costs $991. Its MSRP is $1,091. Each v0 Appliance includes a Cognitum Seed. Customers can order up to 5 numbered units. Pre-orders for the v0 Appliance include a Cognitum Seed shipped within 2 weeks. The numbered Appliance follows in 6-8 weeks. Find details at [cognitum.one/appliance](https://cognitum.one/appliance).

These devices provide a platform for running agents locally. They can process data at the edge. Confirmed Cognitum orders ship to 40+ countries.

###### 4. Engage with the Community

- Join Discussions: Participate in forums and online communities focused on AI and agentic engineering.

- Contribute to Open Source: Your contributions, however small, can help projects grow.

- Share Your Projects: Showcase what you build. Get feedback and learn from others.

##### Next Steps

Agentic engineering is a rapidly evolving field. Continuous learning is key. Start with simple agents. Gradually increase their complexity. Explore how different tools can be integrated. The Cognitum knowledge library at [cognitum.one/learn](/learn) offers more resources. For general inquiries, contact `hello@cognitum.one`. For order support, reach out to `orders@cognitum.one`.

##### Frequently asked questions

How does Cognitum's technology, especially RuView's camera-free WiFi sensing, ensure patient privacy and comply with healthcare regulations like HIPAA?
RuView is described as camera-free WiFi sensing that enables systems to perceive human presence and activity without cameras. The provided information does not detail how this technology ensures patient privacy or complies with healthcare regulations such as HIPAA.
What are the technical specifications of the Cognitum Seed or v0 Appliance, and how do they integrate with existing hospital IT infrastructure for local agentic deployments?
The Cognitum Seed costs $257, and the v0 Appliance is $991 and includes a Seed. These devices are for local AI and running agents locally. The provided information does not detail their technical specifications or how they integrate with existing IT infrastructure.
How does RuView's camera-free WiFi sensing integrate into a smart building's infrastructure, and what specific data points on human presence and activity can it provide for building automation?
RuView is a camera-free WiFi sensing technology that enables systems to perceive human presence and activity. Its source code is published on GitHub. The provided information does not detail integration methods for smart building infrastructure or specific data points for building automation.
What specific data does RuView's camera-free WiFi sensing collect about human presence and activity, and how is this data processed or stored to ensure privacy compliance?
RuView uses camera-free WiFi sensing to perceive human presence and activity. The provided information does not specify what data RuView collects, how it is processed, or how it ensures privacy compliance.
Where can I find detailed technical documentation, APIs, and community support for the open-source projects like RuView, RuVector, and Claude Flow, and what are the system requirements for running them?
The source code for RuView, RuVector, and Claude Flow is published on GitHub. RuView has over 65,000 stars on GitHub. The provided information does not detail specific technical documentation, APIs, system requirements, or dedicated community support channels.

- agentic engineering

- AI agents

- Cognitum

- RuView

- Claude Flow

- developer guide

##### Related reading

- [Building Multi-Agent Swarms](/learn/building-multi-agent-swarms/)

 [Privacy](/privacy) [Security](/security) [hello@cognitum.one](mailto:hello@cognitum.one)

Written with AI assistance; facts reviewed by Cognitum engineering.

Last updated: 2026-06-12

     

### /learn/no-cloud-edge-ai-privacy/

Source: https://cognitum.one/learn/no-cloud-edge-ai-privacy/

       No-Cloud Edge AI for Enhanced Privacy
  [COGNITUM](https://cognitum.one/) [Learn](/learn) [Seed](/seed)

#### Edge AI for Enhanced Privacy

Edge AI brings computation closer to the data source. This approach processes information on local devices. It avoids sending raw data to the cloud. This method offers significant privacy advantages for users and organizations.

###### Understanding Edge AI and Its Role in Privacy

Edge AI refers to artificial intelligence systems. These systems run directly on local hardware. They do not rely on remote cloud servers for processing. Instead, data analysis happens at the "edge" of the network. The edge is where data is generated. This can be a sensor, a camera, or a dedicated device.

The core principle is decentralization. Data is processed immediately. It is processed where it originates. This contrasts with traditional cloud AI. Cloud AI typically sends all raw data to a central server.

###### The Critical Importance of No-Cloud for Data Privacy

Traditional AI often sends vast amounts of data to the cloud. This includes sensitive personal information. Cloud processing can raise significant privacy concerns. Data stored or processed remotely may be vulnerable. It can be exposed to breaches. It can face unauthorized access. This risk increases with the volume and sensitivity of data transferred.

No-cloud edge AI changes this fundamental model. Data stays on the device. It is processed locally. This minimizes the risk of data exposure. It eliminates the need to transmit raw, sensitive information over networks. Users gain more control over their personal information. They decide what data is processed. They also control how it is used. This approach aligns with modern privacy expectations.

###### Cognitum's Commitment to Private Edge AI Solutions

Cognitum develops hardware and software for edge AI. Our focus is on privacy-preserving solutions. We design and build devices that keep data local. This design choice is fundamental to supporting user privacy.

The Cognitum Seed is a key component in our ecosystem. It is a foundational piece for edge AI development. The Seed processes data on the device itself. It does not send raw data to external cloud servers. This local processing ensures data privacy from the ground up. The Cognitum Seed costs $257 USD. This is the Founding Member pre-sale price. This price is server-enforced.

The Cognitum v0 Appliance offers a complete, ready-to-use system. It is a Limited Edition numbered bundle. Only 1 of 1000 units are available. Each v0 Appliance includes a Cognitum Seed. The v0 Appliance costs $991. Its Manufacturer's Suggested Retail Price (MSRP) is $1,091. Customers can order up to 5 numbered units. This allows for flexible deployment in various settings.

###### Core Benefits of Local Data Processing

Local data processing offers multiple advantages beyond privacy. However, privacy is a primary driver.

- Reduced Data Exposure: Data never leaves your device. This prevents it from being intercepted during network transit. It also avoids storage on third-party cloud servers. This significantly lowers the attack surface for malicious actors.

- Enhanced Security Posture: Local processing limits access points. There are fewer opportunities for data breaches. The data remains under your direct, physical control. This architectural choice reduces reliance on external security measures.

- Compliance with Data Regulations: Many privacy regulations exist worldwide. These include rules about data residency and cross-border transfers. Edge AI can help organizations meet these strict requirements. Data stays within defined geographical or organizational boundaries. This simplifies compliance efforts.

- Improved Data Sovereignty: Users and organizations maintain full ownership. They retain control over their data. This is crucial for sensitive applications. It ensures that data processing aligns with individual or corporate policies.

- Lower Latency and Offline Capability: Processing data at the edge is faster. It eliminates network round trips to the cloud. This also means AI applications can function without an internet connection. This enhances reliability and responsiveness.

###### Practical Privacy with Cognitum Technologies

Cognitum's open-source projects demonstrate how privacy can be achieved in practice. These technologies offer powerful capabilities while respecting user data.

- RuView for Camera-Free Sensing: This innovative technology enables camera-free WiFi sensing. It detects presence, movement, and activity. It does this without relying on traditional cameras. This avoids capturing sensitive visual data. RuView has garnered significant community interest. It has 65,000+ stars on GitHub. The RuView source code is published and available at [github.com/ruvnet/ruview](https://github.com/ruvnet/ruview). This transparency allows for community review and trust.

- High-Accuracy Pose Training: RuView technology supports advanced applications like pose estimation. Camera-supervised pose training is one example. This training uses MediaPipe and ESP32 CSI. It reaches 92.9% PCK@20 on the published RuView benchmark. This demonstrates high accuracy for complex tasks. It achieves this in a privacy-conscious manner. The underlying methods prioritize local processing.

Cognitum also supports a broader open-source ecosystem. This commitment fosters transparency and community collaboration.

- RuVector: This project provides essential vector processing capabilities. Its source code is published at [github.com/ruvnet/ruvector](https://github.com/ruvnet/ruvector).

- Claude Flow: This tool assists with agent orchestration. It helps manage complex AI workflows. Claude Flow is published at [github.com/ruvnet/claude-flow](https://github.com/ruvnet/claude-flow).

These projects collectively support a robust, transparent, and private AI ecosystem. They allow developers and users to inspect, understand, and build upon our work.

###### How to Get Started with Cognitum Edge AI

Cognitum provides clear pathways to integrate edge AI into your projects. Our products are designed for ease of use and powerful local processing.

- Acquire a Cognitum Seed: The Cognitum Seed is available for $257 USD. It serves as a versatile core for many edge AI applications. It enables local processing capabilities. Orders for the Cognitum Seed ship within 2 weeks. You can find more details and order at [cognitum.one/order](https://cognitum.one/order).

- Pre-order the v0 Appliance: For a complete, ready-to-deploy solution, consider the v0 Appliance. This numbered bundle includes a Cognitum Seed. Pre-orders for the v0 Appliance ship in two stages. The included Cognitum Seed ships within 2 weeks. The full numbered Appliance follows in 6-8 weeks. Learn more and pre-order at [cognitum.one/appliance](https://cognitum.one/appliance).

- Explore Our Open-Source Projects: Dive into the code that powers our privacy-focused solutions.

 RuView: [github.com/ruvnet/ruview](https://github.com/ruvnet/ruview)  RuVector: [github.com/ruvnet/ruvector](https://github.com/ruvnet/ruvector) * Claude Flow: [github.com/ruvnet/claude-flow](https://github.com/ruvnet/claude-flow) These repositories offer insights and tools for developers.

Cognitum orders ship to 40+ countries around the world. We aim to make edge AI accessible globally. For general inquiries, contact hello@cognitum.one. For specific order support, email orders@cognitum.one.

###### Conclusion: Embracing a Private AI Future

Edge AI offers a strong path to enhanced privacy. By keeping data local, it fundamentally protects sensitive information. Cognitum is deeply committed to this no-cloud approach. Our devices and open-source software empower users. They provide secure, transparent, and private AI solutions. We believe in an AI future where privacy is paramount. Explore more about our vision and offerings at [cognitum.one/learn](/learn).

##### Frequently asked questions

How does Cognitum's edge AI solution specifically help my organization meet healthcare-specific data privacy regulations like HIPAA, given its 'no-cloud' approach?
The corpus states that data processing occurs on local devices like the Cognitum Seed. It does not specify how this directly helps meet healthcare-specific data privacy regulations such as HIPAA.
What are the technical specifications or architectural guidelines for integrating Cognitum's edge AI devices into our existing hospital network infrastructure while maintaining the promised local data processing and security?
The corpus describes the Cognitum Seed and v0 Appliance as hardware components. It does not provide technical specifications or architectural guidelines for integrating these devices into existing network infrastructure. Source code for projects like RuView, RuVector, and Claude Flow is available on GitHub.
How are Cognitum's edge AI devices, particularly those utilizing RuView's camera-free WiFi sensing, physically deployed, powered, and networked within a smart building environment, and what specific data types are processed locally?
The corpus confirms RuView is camera-free WiFi sensing. It does not provide details on the physical deployment, power requirements, or networking for the Cognitum Seed or v0 Appliance. The corpus does not specify the exact data types processed by RuView.
What specific technical controls and mechanisms are in place on Cognitum's edge AI devices to ensure that data processed locally remains secure, inaccessible to unauthorized parties, and can be fully deleted or audited in compliance with privacy principles?
The corpus indicates that data processing occurs on local devices such as the Cognitum Seed. It does not detail specific technical controls, access management, or data deletion/auditing mechanisms for data processed on these devices.
What development tools, SDKs, APIs, and programming languages are supported for building custom applications on the Cognitum Seed or v0 Appliance, and what resources are available for developers to get started?
Source code for RuView, RuVector, and Claude Flow is published on GitHub. The corpus does not specify supported development tools, SDKs, APIs, or programming languages for building custom applications on the Cognitum Seed or v0 Appliance.

- edge AI

- privacy

- no-cloud

- data security

- Cognitum

##### Related reading

- [Camera-Free Fall Detection for Elderly Care](/learn/camera-free-fall-detection-elderly-care/)

- [WiFi Sensing vs. Cameras: A Privacy Comparison](/learn/wifi-sensing-vs-cameras-privacy/)

 [Privacy](/privacy) [Security](/security) [hello@cognitum.one](mailto:hello@cognitum.one)

Written with AI assistance; facts reviewed by Cognitum engineering.

Last updated: 2026-06-12

     

### /learn/occupancy-detection-hvac-efficiency/

Source: https://cognitum.one/learn/occupancy-detection-hvac-efficiency/

       Occupancy Detection for HVAC Efficiency
  [COGNITUM](https://cognitum.one/) [Learn](/learn) [Seed](/seed)

#### Occupancy Detection for HVAC Efficiency

Buildings often waste energy. They heat or cool empty rooms. This costs money and resources. Occupancy detection offers a solution. It senses if people are present. This data helps optimize heating, ventilation, and air conditioning (HVAC) systems. Cognitum provides tools for this.

##### The Challenge of Empty Spaces

Large buildings have varying occupancy. Offices, schools, and commercial spaces are rarely full all the time. Traditional HVAC systems often operate on fixed schedules. They cool or heat entire zones regardless of actual need. This leads to significant energy waste.

##### Beyond Traditional Sensors

Older occupancy sensors have limitations. Many rely on motion or heat. They can miss stationary people. They might trigger false positives. Camera-based systems raise privacy concerns. A new approach is needed.

##### Camera-Free WiFi Sensing

Cognitum offers a different path. It uses camera-free WiFi sensing. This technology detects human presence without cameras. It analyzes changes in WiFi signals. This method respects privacy. It provides accurate occupancy data.

###### Introducing RuView

RuView is a core component. It is an open-source project. RuView has 65,000+ stars on GitHub. Its source code is published at [github.com/ruvnet/ruview](https://github.com/ruvnet/ruview). RuView enables camera-free sensing. It helps identify if a space is occupied.

###### Precision and Performance

RuView technology is robust. Camera-supervised pose training has been benchmarked. Using MediaPipe and ESP32 CSI, it reaches 92.9% PCK@20. This performance is on the published RuView benchmark. This shows its capability for accurate detection.

##### How Occupancy Data Saves Energy

- Real-time Adjustment: Occupancy sensors provide live data. HVAC systems can use this information. They can adjust heating or cooling in real time.

- Zone Control: Buildings can be divided into zones. Each zone's HVAC can operate independently. If a zone is empty, its HVAC can scale back.

- Optimized Scheduling: Data over time helps refine schedules. HVAC systems can learn typical occupancy patterns. This improves efficiency even further.

- Reduced Waste: Heating or cooling empty rooms is wasteful. Accurate occupancy data eliminates this waste. It ensures energy is used only when needed.

##### Cognitum Solutions for Deployment

- The Cognitum Seed: This device is a starting point. The Cognitum Seed costs $257 USD. This is a Founding Member pre-sale price. It is server-enforced. The Seed provides core sensing capabilities. It integrates with other systems.

- The Cognitum v0 Appliance: For a more complete solution, consider the v0 Appliance. It is a Limited Edition numbered bundle. Only 1 of 1000 units are available. The v0 Appliance costs $991. Its MSRP is $1,091. Each bundle includes a Cognitum Seed. Customers can order up to 5 numbered units.

- Deployment and Availability: Pre-orders for the v0 Appliance include a Seed. This Seed ships within 2 weeks. The numbered Appliance follows in 6-8 weeks. Cognitum orders ship to 40+ countries.

###### Expanding Your System

- RuVector: This tool processes sensor data. Its source code is at [github.com/ruvnet/ruvector](https://github.com/ruvnet/ruvector). It helps turn raw signals into actionable insights.

- Claude Flow: This orchestrates agents. It manages complex workflows. Claude Flow is published at [github.com/ruvnet/claude-flow](https://github.com/ruvnet/claude-flow). It can automate HVAC responses.

##### Benefits of Smart Occupancy

- Significant Energy Savings: Reduce utility bills. Lower your carbon footprint.

- Improved Comfort: Maintain optimal temperatures when spaces are occupied. Avoid over-conditioning empty areas.

- Enhanced Privacy: Camera-free sensing protects personal data. No visual recording occurs.

- Scalability: Deploy solutions across various building sizes. From single rooms to large complexes.

- Data-Driven Decisions: Gain insights into space utilization. Make informed operational choices.

##### Getting Started with Cognitum

- Learn More: Explore the Cognitum knowledge library at [cognitum.one/learn](/learn).

- Order a Seed: Begin with the Cognitum Seed. It provides foundational sensing. Visit [cognitum.one/order](https://cognitum.one/order) to purchase.

- Consider the v0 Appliance: For a comprehensive package, review the v0 Appliance. Details are at [cognitum.one/appliance](https://cognitum.one/appliance).

- Explore Open Source: Dive into RuView, RuVector, and Claude Flow. Find them on GitHub under ruvnet.

- Contact Us: For general inquiries, email [hello@cognitum.one](mailto:hello@cognitum.one). For order support, contact [orders@cognitum.one](mailto:orders@cognitum.one).

##### Frequently asked questions

How does this system ensure patient data privacy and comply with healthcare regulations, especially since it's "camera-free WiFi sensing"?
The technology is described as "camera-free WiFi sensing." RuView is a camera-free WiFi sensing technology, and its source code is published on GitHub. The corpus does not provide information regarding specific healthcare regulations or how privacy is technically ensured beyond being camera-free.
What are the technical specifications or integration methods for connecting Cognitum solutions with our existing building management systems or HVAC controls?
The Cognitum Seed and v0 Appliance are available hardware components. RuView, RuVector, and Claude Flow are open-source software components published on GitHub. The corpus does not provide technical specifications or specific integration methods for connecting with existing building management systems or HVAC controls.
How can Cognitum solutions be scaled and integrated into a large, multi-zone smart building design, and what data outputs are available for other building systems?
The Cognitum v0 Appliance is a Limited Edition bundle, with up to 5 units per customer. RuVector processes sensor data, and Claude Flow orchestrates agents; their source code is published on GitHub. The corpus does not detail specific data outputs or architectural guidance for large-scale, multi-zone integration.
What specific types of data does the camera-free WiFi sensing technology collect, how is it processed, and what are the data retention policies to ensure compliance with privacy regulations?
The technology is referred to as "camera-free WiFi sensing." The corpus does not provide details on the specific types of data collected, how it is processed, or any data retention policies. It only states that RuView is camera-free WiFi sensing.
Since RuView, RuVector, and Claude Flow are open-source, what are the available APIs, documentation, and community resources for developers to customize or extend these solutions?
The source code for RuView, RuVector, and Claude Flow is published on GitHub. RuView has over 65,000 stars on GitHub. The corpus does not specify available APIs, SDKs, or detailed documentation beyond the source code repositories.

- smart buildings

- hvac

- energy efficiency

- occupancy sensing

- ruview

##### Related reading

- [Camera-Free Fall Detection for Elderly Care](/learn/camera-free-fall-detection-elderly-care/)

- [No-Cloud Edge AI for Enhanced Privacy](/learn/no-cloud-edge-ai-privacy/)

- [WiFi Sensing vs. Cameras: A Privacy Comparison](/learn/wifi-sensing-vs-cameras-privacy/)

- [Building Your Own AI Smart Home Stack](/learn/building-your-own-ai-smart-home-stack/)

- [Camera-Free Patient Monitoring in Hospitals](/learn/camera-free-patient-monitoring-hospitals/)

 [Privacy](/privacy) [Security](/security) [hello@cognitum.one](mailto:hello@cognitum.one)

Written with AI assistance; facts reviewed by Cognitum engineering.

Last updated: 2026-06-12

     

### /learn/understanding-wifi-csi-sensing/

Source: https://cognitum.one/learn/understanding-wifi-csi-sensing/

       Understanding WiFi CSI Sensing
  [COGNITUM](https://cognitum.one/) [Learn](/learn) [Seed](/seed)

#### Understanding WiFi CSI Sensing

WiFi Channel State Information (CSI) sensing is a technology. It uses standard WiFi signals. These signals can detect movement and presence. CSI sensing works without cameras. It offers a new way to understand environments. This method provides detailed information. It captures how WiFi signals interact with objects and people.

##### How WiFi CSI Sensing Works

WiFi networks send out radio signals. These signals travel through a space. They can reflect off surfaces. They can also pass through objects like walls. When a person moves within this space, they disturb the WiFi signals. This disturbance changes the signal's properties.

CSI captures these changes. It measures several signal characteristics. These include signal strength, phase, and amplitude. A WiFi receiver collects this CSI data. It records how the signal changes over time. These changes create a unique signature. This signature corresponds to the movement or presence of a person. Advanced algorithms then interpret these signatures. They can distinguish between different types of movement. They can also identify specific human activities.

This camera-free method offers several distinct advantages:

- Enhanced Privacy: No visual data is collected. This protects the privacy of individuals. It avoids storing sensitive images or videos.

- Through-Wall Capability: WiFi signals can penetrate walls. This allows sensing in adjacent rooms. It enables monitoring areas not directly visible.

- Operation in Any Light: The system relies on radio waves. It works equally well in bright light or complete darkness. This makes it suitable for diverse environments.

- Non-Intrusive: The sensing is passive. It does not require people to wear sensors. It operates in the background.

##### Applications of WiFi CSI Sensing

WiFi CSI sensing has a wide range of practical uses. It can detect human presence. It can track movement patterns. It can also identify specific activities. This technology is valuable in many fields.

Common applications include:

- Human Pose Estimation: This identifies body postures. It tracks how a person's limbs move. This can be used for fitness tracking or fall detection. It provides data on body orientation and movement without visual input.

- Activity Recognition: This identifies specific actions. Examples include walking, sitting, standing, or even more complex actions like cooking. It can differentiate between various daily activities. This helps in monitoring behavior or providing assistance.

- Presence Detection: This confirms if someone is in a room. It does not need visual confirmation. This can be used for smart home automation. It can also optimize energy use by turning off lights in empty rooms.

- Security Monitoring: It can detect unauthorized entry. It can sense movement in restricted areas. This adds a layer of security without cameras.

- Elderly Care: It can monitor movement patterns of seniors. It can alert caregivers to unusual activity or falls. This provides peace of mind while respecting privacy.

These applications provide valuable data. They do so without the privacy concerns of traditional cameras.

##### Cognitum's Role in WiFi CSI Sensing

Cognitum develops tools for advanced sensing. Our projects leverage WiFi CSI data. We provide open-source software and hardware. These tools help developers and researchers explore CSI sensing capabilities. We focus on robust and accurate solutions.

###### RuView: Camera-Free Pose Sensing

RuView is a core Cognitum project. It focuses on camera-free WiFi sensing. It provides methods for human pose estimation using WiFi signals. RuView has gained significant community attention. It has 65,000+ stars on GitHub. This highlights its impact and popularity.

RuView also offers a benchmark for performance evaluation. Camera-supervised pose training (using MediaPipe + ESP32 CSI) reaches 92.9% PCK@20 on the published RuView benchmark. This demonstrates the high accuracy achievable with this technology. This benchmark helps in comparing different approaches.

The RuView source code is publicly available. You can find it at github.com/ruvnet/ruview. This allows developers to inspect, modify, and contribute to the project. It fosters an open environment for innovation.

###### RuVector: Data Processing for Sensing

RuVector supports efficient data processing. It is designed for sensing applications. It helps manage and analyze complex data streams generated by CSI sensors. RuVector provides tools for data acquisition, filtering, and feature extraction. This simplifies the development of CSI-based applications.

The RuVector source code is also open-source. It is published at github.com/ruvnet/ruvector. This resource is valuable for anyone working with raw CSI data.

###### Claude Flow: Agent Orchestration

Claude Flow helps manage complex sensing systems. It is an agent orchestration tool. It can coordinate different sensing components. This includes data collection, processing, and application logic. Claude Flow simplifies the deployment and management of distributed sensing solutions.

Claude Flow is published at github.com/ruvnet/claude-flow. It offers a flexible framework for system control and automation.

##### Getting Started with Cognitum Sensing Hardware

Cognitum offers specialized hardware for CSI sensing. These devices provide a robust platform for development and deployment. They are designed to work with our open-source software projects.

###### 1. The Cognitum Seed

The Cognitum Seed is a foundational component. It is designed for integrating into various sensing projects. It provides the necessary hardware for collecting CSI data.

- The Cognitum Seed costs $257 USD. This is the Founding Member pre-sale price. This price is server-enforced.

- You can order the Cognitum Seed directly from our website. Visit cognitum.one/order to place your order.

###### 2. The Cognitum v0 Appliance

The Cognitum v0 Appliance is a complete, ready-to-use system. It offers enhanced capabilities for advanced CSI sensing applications. It is a limited edition product.

- The Cognitum v0 Appliance is a $991 Limited Edition numbered bundle.

- Only 1 of 1000 units are available. This makes it a unique offering.

- The Manufacturer's Suggested Retail Price (MSRP) is $1,091.

- Each v0 Appliance includes a Cognitum Seed. This ensures you have the core sensing component.

- Customers can purchase up to 5 numbered units. This allows for larger deployments or research setups.

- Pre-orders for the v0 Appliance include a Cognitum Seed shipped within 2 weeks. The numbered Appliance itself follows in 6-8 weeks. This staggered shipping ensures you can start development quickly.

- Learn more about the v0 Appliance or place an order at cognitum.one/appliance.

###### 3. Global Availability

Cognitum makes its products accessible worldwide. Confirmed Cognitum orders ship to 40+ countries. This global reach supports researchers and developers across many regions.

##### Support and Further Information

We are committed to supporting our community. For general inquiries about Cognitum and our technologies, please contact hello@cognitum.one. For specific questions regarding orders, shipping, or product support, you can reach us at orders@cognitum.one.

Explore more articles and resources in the Cognitum knowledge library. Visit /learn for additional insights and documentation.

##### Frequently asked questions

What is the cost for a foundational Cognitum sensing unit, and what information is available regarding its privacy features for healthcare environments?
The Cognitum Seed costs $257 USD at the Founding Member pre-sale price. The Cognitum v0 Appliance, which includes a Seed, is available as a Limited Edition bundle for $991. The RuView project is described as camera-free WiFi sensing. The corpus does not provide further details on specific privacy features for healthcare environments or compliance.
What are the performance benchmarks for Cognitum's pose estimation technology, and what open-source resources are available for technical evaluation?
Camera-supervised pose training reaches 92.9% PCK@20 on the published RuView benchmark. The source code for RuView, RuVector, and Claude Flow is publicly available on GitHub. RuView has over 65,000 stars on GitHub.
What are the costs for Cognitum's sensing hardware, and what is the global availability for deployment in smart buildings?
The Cognitum Seed costs $257 USD. The Cognitum v0 Appliance, which includes a Seed, is a Limited Edition bundle priced at $991. Confirmed Cognitum orders ship to over 40 countries. The corpus does not provide details on specific deployment scaling or range capabilities.
What specific data is collected by Cognitum's camera-free WiFi sensing, and how is it processed to ensure data privacy compliance?
The RuView project is described as camera-free WiFi sensing. The corpus does not detail what specific data is collected by the technology. It also does not provide information on how data is processed for privacy compliance or where any data is stored.
What open-source projects are available for building with Cognitum's CSI sensing, and what are the costs and lead times for acquiring development hardware?
The source code for RuView, RuVector, and Claude Flow is published on GitHub. The Cognitum Seed costs $257 USD. The Cognitum v0 Appliance, which includes a Seed, costs $991. For v0 Appliance pre-orders, the Seed ships within 2 weeks, and the Appliance follows in 6-8 weeks.

- WiFi CSI

- Sensing

- RuView

- RuVector

- Cognitum

##### Related reading

- [3D Human Pose from WiFi CSI Signals](/learn/3d-human-pose-wifi-csi-sensing/)

- [Benchmarking WiFi CSI Sensing](/learn/benchmarking-wifi-csi-sensing/)

- [Building Your Own AI Smart Home Stack](/learn/building-your-own-ai-smart-home-stack/)

- [Camera-Free Fall Detection for Elderly Care](/learn/camera-free-fall-detection-elderly-care/)

- [Camera-Free Patient Monitoring in Hospitals](/learn/camera-free-patient-monitoring-hospitals/)

 [Privacy](/privacy) [Security](/security) [hello@cognitum.one](mailto:hello@cognitum.one)

Written with AI assistance; facts reviewed by Cognitum engineering.

Last updated: 2026-07-18

     

### /learn/what-is-wifi-sensing/

Source: https://cognitum.one/learn/what-is-wifi-sensing/

       What is WiFi Sensing?
  [COGNITUM](https://cognitum.one/) [Learn](/learn) [Seed](/seed)

#### What is WiFi Sensing?

WiFi sensing is a technology that uses radio waves to detect movement and presence. It analyzes changes in standard WiFi signals. This method works without cameras or direct contact. It offers a new way to understand environments.

##### How WiFi Sensing Works

WiFi sensing relies on the interaction of radio signals with objects and people in a space. Here is a step-by-step explanation:

- Signal Transmission

A WiFi device acts as a transmitter. It sends out radio signals. These signals propagate through the air. They fill the designated area, much like light fills a room.

- Signal Interaction

As these radio signals travel, they interact with everything in their path. They bounce off walls, furniture, and people. This interaction causes the signals to reflect, refract, and scatter.

- Signal Reception

Another WiFi device, or the same device in a different mode, acts as a receiver. It captures the signals that have traveled through the environment. The receiver measures various properties of these incoming signals.

- Change Detection

When a person moves within the WiFi signal's range, they disturb the radio waves. This disturbance causes measurable changes in the signal's properties. These changes include variations in signal strength, phase, and arrival time. Even subtle movements can create detectable shifts.

- Data Analysis: Channel State Information (CSI)

Specialized software processes the received signals. It extracts detailed information about how the signals traveled from transmitter to receiver. This is called Channel State Information (CSI). CSI provides a fine-grained snapshot of the wireless channel. It captures the multi-path effects caused by reflections and obstructions. Analyzing CSI allows for precise detection of environmental changes.

- Pattern Recognition with Machine Learning

Machine learning models analyze the CSI data. These models are trained to identify specific patterns. These patterns correspond to different types of movement, gestures, or even breathing. For example, camera-supervised pose training, using MediaPipe and ESP32 CSI, reaches 92.9% PCK@20 on the published RuView benchmark. This demonstrates the accuracy achievable in recognizing human poses through WiFi signals.

##### Why Use WiFi Sensing?

WiFi sensing offers several distinct advantages over traditional sensing methods:

- Privacy: It does not use cameras. This means no images or video are captured. It processes signal data, not visual data.

- Non-Line-of-Sight: WiFi signals can penetrate walls and objects. This allows detection in areas where cameras cannot see. It works even when objects obstruct the view.

- Works in Darkness: Unlike camera-based systems, WiFi sensing is unaffected by lighting conditions. It operates equally well in complete darkness.

- Ubiquitous Infrastructure: WiFi networks are common. This technology can often leverage existing infrastructure.

##### Cognitum's Role in WiFi Sensing

Cognitum develops open-source tools and hardware for advanced WiFi sensing applications. These resources empower developers and researchers to explore and build with this technology.

###### Open-Source Projects

Cognitum provides key software components as open-source projects:

- RuView: This project enables camera-free WiFi sensing. It is a foundational tool for many applications. RuView has 65,000+ stars on GitHub, reflecting its community adoption. The RuView source code is published at [github.com/ruvnet/ruview](https://github.com/ruvnet/ruview).

- RuVector: This project focuses on processing sensor data. It complements RuView by providing tools for data interpretation. The RuVector source code is published at [github.com/ruvnet/ruvector](https://github.com/ruvnet/ruvector).

###### Hardware for Development

Cognitum offers specialized hardware designed to facilitate WiFi sensing development:

- The Cognitum Seed: This device is a core component for WiFi sensing experiments. The Cognitum Seed costs $257 USD. This is a Founding Member pre-sale price. It provides a platform for capturing and processing WiFi signals.

- The Cognitum v0 Appliance: This is a complete, ready-to-use system. It is a Limited Edition numbered bundle. Only 1 of 1000 units are available. The Cognitum v0 Appliance costs $991. Its Manufacturer's Suggested Retail Price (MSRP) is $1,091. Each v0 Appliance bundle includes a Cognitum Seed. Customers can order up to 5 numbered units per customer. Pre-orders for the v0 Appliance include a Cognitum Seed shipped within 2 weeks. The full numbered Appliance follows in 6-8 weeks. Confirmed Cognitum orders ship to 40+ countries.

##### Conclusion

WiFi sensing offers a powerful and private method for understanding environments. By analyzing subtle changes in radio signals, it opens up new possibilities for interaction and monitoring. Cognitum supports this field with robust open-source software and dedicated hardware. Explore these tools to begin your own WiFi sensing projects.

Learn more about Cognitum's offerings at [cognitum.one](https://cognitum.one).

##### Frequently asked questions

How does Cognitum's WiFi sensing technology ensure patient privacy in a healthcare setting?
The RuView project, which enables camera-free WiFi sensing, does not use cameras. This means no images or video are captured. The technology processes signal data instead of visual data.
What is the technical maturity or adoption level of Cognitum's core WiFi sensing software?
The RuView project, which enables camera-free WiFi sensing, has over 65,000 stars on GitHub. Its source code is publicly available at github.com/ruvnet/ruview.
What specific hardware is required to deploy Cognitum's WiFi sensing solution in a building?
To deploy Cognitum's solution, you can use the Cognitum Seed, which costs $257 USD. Alternatively, the Cognitum v0 Appliance is available as a limited edition bundle for $991, and it includes a Cognitum Seed.
What specific data is collected by Cognitum's WiFi sensing technology, and what measures are in place to protect individual privacy?
The RuView project is described as camera-free WiFi sensing. The technology involves processing Channel State Information (CSI) from WiFi signals. The corpus does not provide further details on specific data points collected or explicit privacy measures beyond being camera-free.
How can I access the core software and necessary hardware to start developing with Cognitum's WiFi sensing technology?
You can access the RuView, RuVector, and Claude Flow source codes on GitHub. For hardware, the Cognitum Seed is available for $257 USD. A Cognitum v0 Appliance bundle, which includes a Seed, costs $991.

- wifi sensing

- ruview

- cognitum

- technology

- hardware

##### Related reading

- [Camera-Free Fall Detection for Elderly Care](/learn/camera-free-fall-detection-elderly-care/)

- [No-Cloud Edge AI for Enhanced Privacy](/learn/no-cloud-edge-ai-privacy/)

- [WiFi Sensing vs. Cameras: A Privacy Comparison](/learn/wifi-sensing-vs-cameras-privacy/)

- [Building Your Own AI Smart Home Stack](/learn/building-your-own-ai-smart-home-stack/)

- [Camera-Free Patient Monitoring in Hospitals](/learn/camera-free-patient-monitoring-hospitals/)

 [Privacy](/privacy) [Security](/security) [hello@cognitum.one](mailto:hello@cognitum.one)

Written with AI assistance; facts reviewed by Cognitum engineering.

Last updated: 2026-06-12

     

### /learn/wifi-csi-sensing-benchmarks/

Source: https://cognitum.one/learn/wifi-csi-sensing-benchmarks/

       WiFi CSI Sensing: Benchmarks and RuView
  [COGNITUM](https://cognitum.one/) [Learn](/learn) [Seed](/seed)

#### WiFi CSI Sensing: Benchmarks and RuView

WiFi signals are everywhere. They carry data. They can also sense the environment. This is called WiFi Channel State Information (CSI) sensing. It uses changes in WiFi signals to detect movement or presence.

Traditional sensing often relies on cameras. WiFi CSI sensing offers a camera-free alternative. This approach provides significant advantages. For example, it enhances privacy in sensitive locations. It also allows sensing through walls or opaque barriers. This expands the possibilities for monitoring and interaction.

##### What is WiFi CSI Sensing?

WiFi CSI sensing uses detailed information within standard WiFi signals. When a WiFi signal travels, it interacts with its environment. It reflects off objects, including people. These interactions cause changes in the signal's properties.

CSI data captures these subtle changes. It records how the signal's amplitude and phase shift. A moving person creates unique patterns in this data. These patterns are then analyzed. Machine learning models are trained to interpret CSI data. They learn to identify specific actions, gestures, or even human poses. This enables advanced environmental understanding without visual input.

##### Why Benchmarks Matter for Sensing

Benchmarks are crucial for any new sensing technology. They provide a standardized way to measure and compare performance. A robust benchmark helps evaluate different systems objectively. It shows how accurate and reliable a system is under specific conditions.

For WiFi CSI sensing, benchmarks assess several key aspects:

- Detection Accuracy: How well the system identifies the presence or movement of subjects.

- Pose Estimation Precision: The accuracy in reconstructing human body postures from CSI data.

- Environmental Robustness: How reliably the system performs in various settings, such as different room layouts or with multiple people.

Benchmarks help researchers and developers validate their methods. They ensure that new algorithms and hardware truly offer improvements. This drives progress in the field of camera-free sensing.

##### RuView: An Open-Source Approach to WiFi Sensing

RuView is an open-source project dedicated to camera-free WiFi sensing. It specifically focuses on human pose estimation using CSI data. RuView provides a framework for developers and researchers.

The project has garnered substantial interest within the developer community. RuView has 65,000+ stars on GitHub. This indicates its wide adoption and recognition. The full source code for RuView is publicly available at github.com/ruvnet/ruview. This allows for transparency and collaborative development.

##### RuView Benchmark Performance

RuView has demonstrated strong capabilities in pose estimation benchmarks. Specifically, camera-supervised pose training reaches 92.9% PCK@20. This benchmark was achieved using MediaPipe and ESP32 CSI hardware.

PCK@20 is a common metric in pose estimation. It stands for Percentage of Correct Keypoints. The "@20" means a keypoint is considered correct if its estimated position is within 20% of the subject's torso size from its true position. A 92.9% PCK@20 score highlights RuView's high accuracy. It shows its ability to precisely identify human body positions using only WiFi signals. This performance underscores the effectiveness of camera-free sensing methods.

##### Building and Experimenting with Cognitum Technology

Cognitum offers specialized hardware designed to support advanced sensing projects. These tools are ideal for developers and researchers exploring areas like WiFi CSI sensing.

###### 1. The Cognitum Seed

The Cognitum Seed serves as a foundational component for many projects. It is currently available at a Founding Member pre-sale price of $257 USD. This price is enforced by the server at the time of purchase. The Seed provides essential capabilities for working with complex sensing data. It enables experimentation and development of new applications.

###### 2. The Cognitum v0 Appliance

For a more comprehensive solution, the Cognitum v0 Appliance is available. This is a Limited Edition numbered bundle, with only 1 of 1000 units produced. The v0 Appliance is priced at $991. It includes a Cognitum Seed as part of the package. The Manufacturer's Suggested Retail Price (MSRP) for this bundle is $1,091. Customers can purchase up to 5 numbered units per order.

Pre-orders for the v0 Appliance are fulfilled in two stages:

- The included Cognitum Seed ships first, typically within 2 weeks of the order.

- The main numbered v0 Appliance unit follows, shipping in 6-8 weeks.

Cognitum processes and ships confirmed orders to customers in 40+ countries. This global reach supports a wide community of innovators.

##### Related Ruvnet Open-Source Projects

Cognitum is part of a broader ecosystem of open-source projects under Ruvnet. These projects offer additional tools and frameworks for AI and sensing applications.

- RuVector: This project focuses on efficient vector processing and data handling. Its source code is openly published at github.com/ruvnet/ruvector.

- Claude Flow: Designed for intelligent agent orchestration, Claude Flow helps manage complex AI workflows. Its source code is available at github.com/ruvnet/claude-flow.

These projects complement the capabilities offered by RuView. They provide a comprehensive toolkit for developing advanced intelligent systems.

##### Explore and Connect

Discover more about camera-free sensing and other innovative technologies. Visit the Cognitum knowledge library at /learn for additional articles and resources.

For any questions regarding orders or product support, please contact orders@cognitum.one. For general inquiries or further information, you can reach us at hello@cognitum.one.

##### Frequently asked questions

How does this "camera-free" WiFi CSI sensing ensure patient data privacy and comply with healthcare regulations like HIPAA?
The technology is described as "camera-free WiFi sensing." The provided information does not detail specific data privacy protocols, data handling practices, or compliance with healthcare regulations such as HIPAA.
What are the technical requirements for deploying this system, and can it leverage our existing enterprise WiFi infrastructure?
Cognitum offers specialized hardware, including the Cognitum Seed for $257 and the v0 Appliance bundle for $991, which includes a Seed. RuView's benchmark used ESP32 CSI hardware. The provided information does not detail if existing enterprise WiFi infrastructure can be leveraged for sensing or if Cognitum hardware is mandatory for deployment.
How does this WiFi CSI sensing integrate with existing building management systems, and what are its practical capabilities for smart building applications beyond basic presence detection?
Cognitum offers hardware like the Seed and v0 Appliance for sensing projects. RuView is an open-source project focused on human pose estimation using CSI data. The provided information does not detail integration with building management systems or specific smart-building applications beyond pose estimation.
Despite being camera-free, what specific CSI data is collected, how is it processed, and what anonymization or security measures are in place to protect individuals' privacy?
The technology is referred to as "camera-free WiFi sensing." The provided information does not specify what exact CSI data is collected, how it is processed, stored, or what anonymization or security measures are implemented to protect individual privacy.
Where can I access the open-source code and what are the costs for any necessary hardware to start experimenting with RuView?
RuView's source code is published at github.com/ruvnet/ruview, and it has 65,000+ stars on GitHub. The Cognitum Seed costs $257 USD (Founding Member pre-sale price). The Cognitum v0 Appliance is a $991 bundle that includes a Cognitum Seed.

- WiFi Sensing

- CSI

- Benchmarks

- RuView

- Pose Estimation

##### Related reading

- [3D Human Pose from WiFi CSI Signals](/learn/3d-human-pose-wifi-csi-sensing/)

- [Benchmarking WiFi CSI Sensing](/learn/benchmarking-wifi-csi-sensing/)

- [Building Your Own AI Smart Home Stack](/learn/building-your-own-ai-smart-home-stack/)

- [Camera-Free Fall Detection for Elderly Care](/learn/camera-free-fall-detection-elderly-care/)

- [Camera-Free Patient Monitoring in Hospitals](/learn/camera-free-patient-monitoring-hospitals/)

 [Privacy](/privacy) [Security](/security) [hello@cognitum.one](mailto:hello@cognitum.one)

Written with AI assistance; facts reviewed by Cognitum engineering.

Last updated: 2026-07-18

     

### /learn/wifi-sensing-camera-free-pose-estimation/

Source: https://cognitum.one/learn/wifi-sensing-camera-free-pose-estimation/

       WiFi Sensing for Camera-Free Pose Estimation
  [COGNITUM](https://cognitum.one/) [Learn](/learn) [Seed](/seed)

#### WiFi Sensing for Camera-Free Pose Estimation

WiFi signals are everywhere. These signals do more than connect devices. They can also sense movement. This technology is called WiFi sensing. It uses Channel State Information (CSI) to detect changes in the environment. This allows for camera-free human pose estimation.

##### 1. Understanding WiFi Sensing

WiFi sensing uses the radio waves from your WiFi network. These waves interact with objects in a space. When a person moves, they disturb the WiFi signals. This disturbance changes the signal's properties. These changes can be measured and analyzed.

###### What is Channel State Information (CSI)?

CSI is detailed information about a WiFi signal. It describes how a signal travels from a transmitter to a receiver. CSI includes data on signal strength, phase, and time of arrival. This data is much richer than simple Received Signal Strength Indicator (RSSI).

CSI captures small changes in the signal path. These changes happen when objects move. By analyzing CSI, systems can infer movement. They can even estimate human poses without cameras.

##### 2. How CSI Detects Movement

When a person moves, their body reflects and absorbs WiFi signals. This alters the CSI data. Imagine a ripple in a pond. A moving object creates ripples. Similarly, a moving person creates changes in WiFi signal patterns.

Sophisticated algorithms process this CSI data. They identify patterns linked to human motion. Deep learning models are often used for this. These models learn to associate specific CSI patterns with different body poses.

This process allows for detailed tracking. It can estimate joint positions. It can reconstruct a person's 3D pose. All of this happens without any visual input.

##### 3. Benefits of Camera-Free Sensing

Camera-free sensing offers several advantages:

- Privacy: No cameras mean no visual data is collected. This protects personal privacy. It is useful in sensitive environments.

- Non-Line-of-Sight: WiFi signals can pass through walls and obstacles. This means sensing can occur even when a person is not in direct view. It allows for monitoring across rooms.

- Robustness: WiFi sensing works in various lighting conditions. It is not affected by darkness or glare. It can operate in environments where cameras struggle.

- Cost-Effective: It often uses existing WiFi infrastructure. This can reduce deployment costs compared to camera-based systems.

##### 4. RuView: An Open-Source Project

Cognitum supports open-source development in this field. RuView is an open-source project. It focuses on camera-free WiFi sensing. It uses this technology for various applications.

RuView has gained significant attention. It has 65,000+ stars on GitHub. This shows its popularity and community engagement.

RuView includes benchmarks for pose training. Camera-supervised pose training reaches 92.9% PCK@20. This benchmark was achieved using MediaPipe and ESP32 CSI. This demonstrates the accuracy possible with WiFi sensing.

Explore the RuView source code:

- [github.com/ruvnet/ruview](https://github.com/ruvnet/ruview)

##### 5. Getting Started with Cognitum Seed

The Cognitum Seed is an entry point for this technology. It allows you to experiment with advanced sensing. The Seed provides the core components for your projects.

###### Price and Availability

The Cognitum Seed costs $257 USD. This is the Founding Member pre-sale price. This price is server-enforced.

###### Ordering Information

You can order the Cognitum Seed directly. Visit the Cognitum order page for details.

- [cognitum.one/order](https://cognitum.one/order)

##### 6. Exploring the Cognitum v0 Appliance

For a more complete solution, consider the Cognitum v0 Appliance. This is a Limited Edition numbered bundle. Only 1 of 1000 units are available.

###### Appliance Details

The v0 Appliance includes a Cognitum Seed. Its Manufacturer's Suggested Retail Price (MSRP) is $1,091. The bundle price is $991. Customers can order up to 5 numbered units.

###### Shipping and Lead Times

Pre-orders for the v0 Appliance ship the Cognitum Seed within 2 weeks. The numbered Appliance follows in 6-8 weeks.

Learn more about the v0 Appliance:

- [cognitum.one/appliance](https://cognitum.one/appliance)

##### 7. Support and Ordering Information

Cognitum ships confirmed orders to 40+ countries. We are committed to making this technology accessible.

For general questions, contact hello@cognitum.one. For order-specific support, email orders@cognitum.one.

- General Inquiries: [hello@cognitum.one](mailto:hello@cognitum.one)

- Order Support: [orders@cognitum.one](mailto:orders@cognitum.one)

Explore the possibilities of camera-free sensing. Use WiFi signals to understand human movement in new ways.

##### Frequently asked questions

Given the sensitive nature of patient data, how does this technology ensure privacy and compliance, and what data is actually collected or stored?
The article states that no visual data is collected, which protects personal privacy. However, the provided corpus does not specify what non-visual data is collected by the Cognitum Seed or v0 Appliance. It also does not detail how data is processed to ensure privacy or address compliance measures.
What are the technical requirements for deploying this system within our existing hospital infrastructure, and how does it integrate with other systems?
The article mentions that WiFi sensing often uses existing WiFi infrastructure. However, the provided corpus does not detail specific technical requirements for deployment, such as network specifications or server needs. It also does not provide information on how the Cognitum Seed or v0 Appliance integrates with other systems.
How does this WiFi sensing technology integrate into building design, what are the coverage limitations, and what infrastructure is required for deployment across multiple zones?
The technology is described as using existing WiFi infrastructure, and WiFi signals can pass through walls and obstacles. The corpus does not provide specific details on how the technology integrates into building design or its coverage limitations. It also does not outline detailed infrastructure requirements for deployment across multiple zones.
Specifically, what data is collected by the Cognitum Seed or v0 Appliance, how is it processed to ensure privacy, and what are the data retention policies?
The article states that no visual data is collected, which protects personal privacy. However, the provided corpus does not specify what other data is collected by the Cognitum Seed or v0 Appliance. It also does not detail how any collected data is processed for privacy or what the data retention policies are.
What open-source resources are available for development, and what are the technical specifications or APIs for integrating with the Cognitum Seed or v0 Appliance?
Several open-source projects are available: RuView (github.com/ruvnet/ruview), RuVector (github.com/ruvnet/ruvector), and Claude Flow (github.com/ruvnet/claude-flow). RuView has over 65,000 stars on GitHub and includes benchmarks. The corpus does not provide technical specifications or APIs for direct integration with the Cognitum Seed or v0 Appliance.

- WiFi Sensing

- CSI

- Pose Estimation

- RuView

- Cognitum Seed

- AI

- Machine Learning

##### Related reading

- [3D Human Pose from WiFi CSI Signals](/learn/3d-human-pose-wifi-csi-sensing/)

- [Benchmarking WiFi CSI Sensing](/learn/benchmarking-wifi-csi-sensing/)

- [Building Your Own AI Smart Home Stack](/learn/building-your-own-ai-smart-home-stack/)

- [Camera-Free Fall Detection for Elderly Care](/learn/camera-free-fall-detection-elderly-care/)

- [Camera-Free Patient Monitoring in Hospitals](/learn/camera-free-patient-monitoring-hospitals/)

 [Privacy](/privacy) [Security](/security) [hello@cognitum.one](mailto:hello@cognitum.one)

Written with AI assistance; facts reviewed by Cognitum engineering.

Last updated: 2026-07-18

     

### /learn/wifi-sensing-vs-cameras-privacy/

Source: https://cognitum.one/learn/wifi-sensing-vs-cameras-privacy/

       WiFi Sensing vs. Cameras: A Privacy Comparison
  [COGNITUM](https://cognitum.one/) [Learn](/learn) [Seed](/seed)

#### WiFi Sensing vs. Cameras for Privacy

Cameras capture visual information. This can raise privacy concerns. WiFi sensing offers an alternative. It detects presence and movement without cameras. This document explores the differences. It focuses on privacy and practical applications.

##### 1. Understanding Camera-Based Systems

Cameras record images and video. These recordings show people and objects. They capture specific details. Faces are visible. Clothing is visible. Activities are clearly seen. This visual data is rich. It allows for detailed analysis. It also carries significant privacy risks. Stored footage can be misused. Unauthorized access is a concern. Public spaces often use cameras. Homes and businesses also use them. The data collected is personal.

##### 2. How WiFi Sensing Works

WiFi sensing uses radio waves. These waves are already present. They fill our environments. People moving in a space interact with these waves. The interaction changes the WiFi signal. WiFi sensing systems detect these changes. They interpret them as movement. They can identify presence. They can track motion. This happens without capturing images. No visual data is collected.

RuView is a key example. It is a camera-free WiFi sensing technology. RuView has 65,000+ stars on GitHub. This shows its community interest. RuView's source code is published at [github.com/ruvnet/ruview](https://github.com/ruvnet/ruview). Other related projects include RuVector. Its source code is at [github.com/ruvnet/ruvector](https://github.com/ruvnet/ruvector). Claude Flow is also available. Its source code is at [github.com/ruvnet/claude-flow](https://github.com/ruvnet/claude-flow). These tools support advanced sensing applications.

##### 3. Privacy Implications: A Direct Comparison

Let's compare the privacy aspects.

- Data Type Collected:

 Cameras: Capture visual data. This includes faces, body shapes, and specific actions. This data is highly identifiable.  WiFi Sensing: Detects signal changes. It captures motion patterns. It does not capture visual details. It does not identify individuals.

- Risk of Misuse:

 Cameras: Stored footage can be accessed. It can be shared without consent. It can be used for unintended purposes. Identity theft is a risk. Surveillance is a major concern.  WiFi Sensing: The data is abstract. It is not tied to personal identity. It is difficult to reconstruct visual information. This reduces misuse risks.

- Public Perception:

 Cameras: People often feel watched. They may feel uncomfortable. This is especially true in private spaces.  WiFi Sensing: It operates invisibly. It does not create the same feeling of surveillance. It respects personal space more effectively.

- Data Storage and Security:

 Cameras: Visual data requires large storage. It needs strong security measures. A data breach can expose personal lives.  WiFi Sensing: Data is smaller. It is less sensitive. A breach would expose movement patterns. It would not expose identities.

##### 4. Performance and Practical Applications

WiFi sensing can achieve high accuracy. It can perform complex tasks.

- Pose Training: Camera-supervised pose training is possible. This was demonstrated using MediaPipe and ESP32 CSI. It reached 92.9% PCK@20. This benchmark was published. It is part of the RuView benchmark. This shows the potential of WiFi sensing. It can understand human movement. It does so without direct visual input.

This technology has many uses.

- It can monitor activity in smart homes.

- It can detect falls for elder care.

- It can manage energy in buildings.

- It can enhance security systems.

- It can track inventory in warehouses.

The Cognitum Seed is a device for WiFi sensing. It costs $257 USD. This is a Founding Member pre-sale price. This price is server-enforced. The Seed provides a platform for development. You can learn more at [cognitum.one/order](https://cognitum.one/order).

The Cognitum v0 Appliance is also available. It is a Limited Edition numbered bundle. Only 1 of 1000 units are made. It costs $991. The MSRP is $1,091. This bundle includes a Cognitum Seed. Customers can order up to 5 numbered units. Pre-orders for the v0 Appliance include a Cognitum Seed. The Seed ships within 2 weeks. The numbered Appliance follows in 6-8 weeks. You can find details at [cognitum.one/appliance](https://cognitum.one/appliance).

Cognitum orders ship to 40+ countries. This makes the technology accessible globally.

##### 5. Choosing the Right Technology

The choice depends on your needs.

- If visual identification is critical, cameras are necessary. Examples include facial recognition for access.

- If privacy is a primary concern, WiFi sensing is superior. It provides data without compromising identity. It is ideal for presence detection. It is good for activity monitoring.

WiFi sensing offers a balance. It provides valuable insights. It protects individual privacy. It represents a significant step forward.

##### Conclusion

Cameras provide detailed visual information. They also introduce significant privacy risks. WiFi sensing offers a powerful alternative. It detects movement and presence. It does so without capturing images. Technologies like RuView demonstrate this capability. They offer high performance. They maintain user privacy. The Cognitum Seed and v0 Appliance support this technology. They enable new applications. They respect personal space.

For general inquiries, contact [hello@cognitum.one](mailto:hello@cognitum.one). For order support, contact [orders@cognitum.one](mailto:orders@cognitum.one).

##### Frequently asked questions

How does WiFi sensing, specifically the Cognitum technology, ensure compliance with healthcare privacy regulations like HIPAA?
WiFi sensing detects signal changes and motion patterns without capturing visual data or identifying individuals. The data is abstract and not tied to personal identity, which reduces misuse risks compared to cameras. A data breach would expose movement patterns, not identities. The corpus does not explicitly mention HIPAA compliance.
What are the technical requirements for deploying Cognitum WiFi sensing in a hospital environment, and how does it integrate with existing network infrastructure?
The Cognitum Seed and v0 Appliance are devices for WiFi sensing. WiFi sensing uses existing radio waves to detect presence and movement. The corpus does not detail specific technical requirements for hospital network integration or infrastructure beyond the devices themselves.
How does Cognitum WiFi sensing integrate with existing smart building management systems, and what are the design considerations for sensor placement?
WiFi sensing can manage energy in buildings by detecting presence and movement. The Cognitum Seed and v0 Appliance are devices for this technology. The corpus does not detail specific integration with building management systems or design considerations for sensor placement.
What specific data does Cognitum WiFi sensing collect, and how is individual identity protected from that data?
Cognitum WiFi sensing detects changes in WiFi signals, interpreting them as movement and presence. It does not capture visual data or identify individuals. The collected data is abstract and not tied to personal identity, making it difficult to reconstruct visual information. A data breach would expose movement patterns, not identities.
What open-source resources and development tools are available for building custom applications with Cognitum WiFi sensing?
The RuView, RuVector, and Claude Flow source codes are published on GitHub. RuView, a camera-free WiFi sensing technology, has over 65,000 stars on GitHub. These resources support advanced sensing applications.

- privacy

- wifi sensing

- cameras

- cognitum

- ruview

##### Related reading

- [Camera-Free Fall Detection for Elderly Care](/learn/camera-free-fall-detection-elderly-care/)

- [No-Cloud Edge AI for Enhanced Privacy](/learn/no-cloud-edge-ai-privacy/)

 [Privacy](/privacy) [Security](/security) [hello@cognitum.one](mailto:hello@cognitum.one)

Written with AI assistance; facts reviewed by Cognitum engineering.

Last updated: 2026-06-12


## Appendix 47 — /use-cases/:category/:slug article index (slugs, plus presence-related sentences)

Source: https://cognitum.one/use-cases/…

The generated content module (`use-cases-content.generated-ChNqFmEK.js`, 1.1 MB) holds 272 `overview` fields; 267 slug-keyed entries were parsed, each with `highlights`, `overview`, `howEnhances` and `enhancements` fields. The entries read as third-party IoT deployment write-ups, each followed by `enhancements` sentences describing what `ruview`, `ruvector` and `cognitum-seed` would add. Full extracted text: `docs/raw/website/extracted/use-cases-content.generated-ChNqFmEK.txt`.

### `enhancements` sentences that mention presence or occupancy (64 sentences, verbatim)

- `4g-router-for-foot-traffic-people-counter-connectivity` — ruview adds Wi-Fi-CSI presence sensing alongside the pole-mounted camera counter, estimating pedestrian density at the junction without recording identifiable imagery from public space.
- `autonomous-delivery-robots` — ruview's Wi-Fi-CSI presence sensing lets a robot detect people in a corridor or lobby without cameras, preserving guest and patient privacy in the hospitality and healthcare venues it serves.
- `cellular-router-for-ai-biodiversity-automated-care` — cognitum-seed runs RuView at the pond edge so trespasser presence near the covert cameras can be sensed via Wi-Fi-CSI even in fog or darkness, adding a non-visual layer that does not disturb the migratory birds.
- `cellular-router-for-cctv-camera-systems` — ruview adds Wi-Fi-CSI presence sensing alongside the cameras to confirm motion in zones the lens cannot see, cutting false alarms in remote, crime-prone installation sites.
- `cellular-router-for-outdoor-video-surveillance-system` — ruview adds camera-free Wi-Fi-CSI presence sensing inside the autonomous security box, detecting intrusion or motion even when blowing snow and −15 °C glare blind the outdoor IP cameras.
- `cellular-routers-for-outdoor-race-connectivity` — ruview adds privacy-preserving Wi-Fi-CSI presence and dwell sensing alongside the cellular router's existing ping counting, distinguishing a lingering viewer from someone merely walking past a billboard—with no cameras and no personal data.
- `connectivity-for-greenbox-farms-sustainable-farming-environments` — ruview adds camera-free Wi-Fi-CSI sensing inside the sealed containers to detect human presence and movement for safety and access logging, without adding privacy-invasive cameras to the grow space.
- `connectivity-for-greenbox-farms-sustainable-farming-environments` — cognitum-seed runs ruview and the anomaly models on-prem at the edge inside the container stack, keeping crop and presence data local even when the cellular router's LTE Cat 4 link is on backup.
- `construction-site-cctv-monitoring-with-4g-router` — ruview adds camera-free Wi-Fi-CSI presence sensing on the 4G router's wireless, detecting movement in unlit blind spots between cameras where after-hours intruders would otherwise go unseen.
- `drive-through-testing` — ruview uses Wi-Fi-CSI presence sensing—no extra cameras—to count vehicles and staff in each lane, smoothing throughput without capturing identifiable footage in a sensitive medical setting.
- `event-live-streaming-with-hikvision` — ruview adds camera-free Wi-Fi CSI presence sensing on the cellular router wireless network to gauge crowd levels in the arena without filming the audience, respecting safety-restriction privacy.
- `face-recognition-access-terminal-with-fever-and-mask-detection` — cognitum-seed runs RuView at the door so mask, presence, and dwell inference stay on-prem, keeping visitor biometric data off the cellular link the cellular gateway backhauls.
- `footfall-analytics-for-optimized-public-transport` — ruview adds camera-free Wi-Fi/CSI sensing alongside the cellular router probe capture, sharpening on-board occupancy and dwell estimates while keeping passengers anonymous.
- `how-iot-can-help-elderly-homes` — ruview uses the cellular router's own Wi-Fi-CSI signal to sense resident presence, breathing, and falls room-by-room — dignified, camera-free vitals monitoring that needs no wearable on the person.
- `interactive-remotely-controlled-playground` — ruview adds camera-free Wi-Fi-CSI presence sensing to the running track, detecting players and lap activity from the same cellular router Wi-Fi that drives the LED pacer lights without filming children.
- `interactive-remotely-controlled-playground` — cognitum-seed runs RuView on a rugged on-prem edge appliance beside the display unit, keeping all presence inference local to the playground so no personal imagery ever leaves the site.
- `iot-connectivity-for-smart-video-surveillance-systems` — cognitum-seed runs RuView and edge analytics on-site behind the cellular router LAN port, so motion and presence detection happen locally without piping raw streams across the cellular link.
- `iot-enables-remote-health-monitoring` — ruview adds contactless Wi-Fi-CSI presence and vitals sensing in the home with no cameras, catching falls or absence for patients with disabilities while preserving privacy on the cellular router LAN.
- `iot-for-reducing-risks-in-construction-sites` — ruview adds camera-free presence sensing alongside the thermal entrance gate, confirming who is actually on-site without storing extra identifiable footage as crews and equipment move between projects.
- `large-scale-video-surveillance-with-remote-access` — ruview adds camera-free Wi-Fi-CSI presence sensing on the two access points, detecting people in low-light or blind-spot car-park zones the five CCTV cameras cannot reliably cover.
- `lte-enabled-photo` — ruview adds camera-free Wi-Fi CSI presence sensing at the terminal to gauge footfall and dwell time, helping the operator rank which of its 4000+ kiosks deserve restock and maintenance priority.
- `lte-enabled-photo` — cognitum-seed keeps that occupancy and stock-prediction inference on an on-prem edge appliance beside the terminal, so customer photos and presence data are processed locally instead of in the cloud.
- `mobile-vaccination-units` — rvf and the Cognitum Seed appliance keep the presence-and-cold-chain edge logic running on one offline-capable container so a unit dropped in a rural area keeps reasoning even when both SIMs lose signal.
- `new-era-of-home-networks-with-altos-wi-fi-7-router` — ruview adds camera-free Wi-Fi-CSI presence and vitals sensing over the same Wi-Fi 7 links, providing occupancy and fall detection for the household without adding privacy-invasive sensors.
- `optimising-your-parking-experience-with-smart-city-systems` — ruvector learns each street-light camera's normal occupancy rhythm and flags anomalies like a stuck sensor, a wrongly-parked vehicle, or a camera that froze feeding the analysis cloud.
- `pop-up-solution-for-live-event-streaming` — ruview uses Wi-Fi CSI to confirm distancing and occupancy in the venue without adding any privacy-invasive cameras, supporting the people-safety requirement of the restricted graduation ceremony.
- `remote-image-control-solution-for-armored-trucks` — ruview adds Wi-Fi-CSI presence sensing inside the cabin to confirm crew occupancy and detect unexpected entry without adding more cameras to the armored interior.
- `safe-and-simple-to-set-up-home-network-with-tcr` — ruview turns the home's existing dual-band Wi-Fi into a camera-free presence sensor, detecting occupancy and falls from CSI signal changes without adding hardware to the NVR's camera footprint.
- `secure-and-reliable-internet-connectivity-for-hotel-guests` — ruview uses the existing Wave-2 Wi-Fi to estimate occupancy per floor without cameras, helping IT and housekeeping see real room and corridor usage while respecting guest privacy.
- `sensor-powered-resource-optimization-in-cleaning-business` — ruview adds camera-free Wi-Fi-CSI occupancy sensing on the cellular router's own radio, estimating restroom traffic without adding hardware to the glue-on sensor set, sharpening when a space actually needs cleaning.
- `smart-waste-management-system-with-a-redcap-5g-router` — cognitum-seed runs ruview on the camera pole to sense presence and movement at the bins without storing video, catching dumping or vandalism while keeping CCTV bandwidth on the cellular router low.
- `temporary-camera-surveillance-solution` — ruview adds camera-free Wi-Fi CSI presence sensing per mast, detecting people approaching a fenced site even in darkness or blind spots the cameras miss.
- `temporary-camera-surveillance-solution` — cognitum-seed runs RuView inference at the mast so footage and presence data are analysed on-site, keeping surveillance private and resilient when the LTE link drops to its backup SIM.
- `wireless-parking-availability-data-transmission` — ruvector learns the normal occupancy and turnover rhythm of each sensor-monitored bay, flagging stuck or mis-reporting sensors before the display shows wrong free-space counts.
- `hazardous-area-video-surveillance` — cognitum-seed runs RuView's Wi-Fi-CSI sensing inside the explosion-proof enclosure to detect worker presence in the hazardous zone without adding cameras or wiring to combustible space.
- `managed-poe-switch-for-smart-logistics-warehouse` — ruview adds Wi-Fi-CSI presence sensing to cover dock blind spots the PTZ cameras miss, detecting staff in a truck bay before a vehicle is assigned to that garage door — without adding more cameras.
- `mobile-router-for-remotely-operated-underwater-vehicles` — RuView applies Wi-Fi-CSI sensing on the ship-side control unit to confirm crew presence and station occupancy at the MES console without adding extra cameras to the bridge.
- `outdoor-router-for-construction-site-cctv-portable-office` — ruview uses Wi-Fi CSI on the portable office's wireless access point to sense after-hours presence in the trailer without adding cameras, complementing the pole CCTV that guards equipment and vehicles 24/7.
- `life-saving-inspector-robot` — rvf runs the whole hazard-and-presence model as one offline container on the robot PC, so the robot keeps reasoning autonomously through the dual-SIM dropouts that collapsing infrastructure can cause.
- `cellular-router-for-self-service-launderette-connectivity` — ruview adds camera-free Wi-Fi-CSI presence sensing so the operator sees occupancy and after-hours intrusion in the laundromat while keeping the guest payment Wi-Fi cleanly isolated from internal systems.
- `cellular-router-for-self-service-launderette-connectivity` — cognitum-seed runs that presence and anomaly intelligence on-prem at each shop, so customer movement data never has to leave the launderette to reach the remote management platform dashboard.
- `energy-efficiency-moving-towards-a-sustainable-office` — ruview reads Wi-Fi CSI on the four cellular router mesh nodes to sense real room occupancy without cameras, so the BMS powers down lighting, HVAC and desk loads in zones employees have actually left.
- `energy-efficiency-moving-towards-a-sustainable-office` — cognitum-seed runs that presence sensing on a small on-prem edge appliance, keeping employee-movement data inside the office rather than streaming it to the BMS cloud.
- `real-time-beach-occupancy-monitoring` — RuView adds camera-free Wi-Fi-CSI presence sensing at beach access points, complementing the existing AI cameras to count and gauge crowding even in glare, fog, or night conditions where optical vision degrades.
- `real-time-beach-occupancy-monitoring` — RuVector learns each beach's normal occupancy rhythm by time, weather, and season, flagging dangerous overcrowding surges early and feeding RuvLLM, which can phrase alerts for lifeguards and push live status to the entrance signage and mobile app.
- `5g-router-for-mobile-rv-internet-solutions` — ruview adds camera-free Wi-Fi-CSI presence and vitals sensing across the RV's 2.4/5 GHz coverage, enabling occupancy-aware automation without adding cameras to a small living space.
- `ai-powered-communication-system-in-fire-trucks` — ruview adds Wi-Fi-CSI presence sensing inside the cab to confirm crew occupancy and motion without adding cameras, complementing the exterior PoE+ feeds the network switch already carries.
- `boat-and-yacht-connectivity` — ruview adds camera-free Wi-Fi-CSI sensing over the existing passenger Wi-Fi to estimate cabin occupancy and detect a person in distress, complementing the onboard CCTV without new hardware.
- `cellular-connectivity-for-police-vehicles` — ruview adds camera-free Wi-Fi-CSI presence sensing inside the cabin, confirming officer presence and movement without adding another lens to the privacy-sensitive vehicle interior.
- `cellular-router-for-public-transport-connectivity` — ruview uses Wi-Fi CSI from the cellular router's onboard access point to estimate carriage occupancy and detect falls or crowding — without adding cameras — complementing the existing CCTV for passenger safety.
- `connected-surveillance-in-police-helicopters` — RuView on a Cognitum-Seed appliance beside the airborne router derives motion and presence cues from radio reflections, prioritising bandwidth for the PTZ camera when activity appears in a scene.
- `on-board-entertainment-and-captive-portal` — ruview uses the cellular router's Wi-Fi CSI to estimate onboard occupancy from passenger devices, giving the platform passenger-count insight with no cameras and no privacy intrusion.
- `people-counting-in-public-buses-with-mobile-router-1` — RuView reads Wi-Fi-CSI to count and verify boardings without storing passenger imagery from the door camera, keeping the occupancy signal accurate even in glare or crowding.
- `people-counting-in-public-buses-with-mobile-router-1` — RVF runs the counting and anomaly logic as one offline file on the bus, so occupancy data keeps flowing through cellular dead zones until the LTE link recovers.
- `compact-5g-router-for-in-vehicle-connectivity` — cognitum-seed runs that RuView presence analysis and on-truck POS/CCTV inference locally on an edge appliance behind the PoE+ switch, so customer data never has to leave the vehicle to be useful.
- `iot-gateway-for-remote-management-of-interactive-kiosks` — ruview uses Wi-Fi-CSI presence sensing to gauge real footfall and dwell at each tourist kiosk without cameras, distinguishing a genuinely idle terminal from a broken one and informing which locations and content schedules actually draw visitors.
- `wireless-broadband-connectivity-for-gas-stations` — cognitum-seed runs RuView on-prem so the station's surveillance cameras gain Wi-Fi-CSI presence and forecourt vitals sensing without streaming customer footage off-site.
- `wirelessly-measuring-shopping-mall-traffic` — ruview adds camera-free Wi-Fi-CSI presence sensing alongside the existing counters, distinguishing genuine dwell from pass-through at each mall entrance without recording shoppers.
- `improving-cafe-wi-fi-coverage-with-the-first-ever-access-point` — ruview turns the café's existing Wi-Fi (wireless access point + network switch backhaul) into a camera-free occupancy sensor, estimating seat and floor utilisation from CSI without adding any hardware.
- `poe-technology-simplifying-office-network-integrations` — ruview adds camera-free Wi-Fi CSI occupancy sensing across the access points, so the office knows which zones are actually in use without adding more IP cameras to the access-control loop.
- `secure-network-infrastructure-for-bank-branches` — ruview on a cognitum-seed appliance adds camera-free Wi-Fi-CSI presence sensing inside the branch, confirming whether someone is physically at a workstation when a sensitive session opens — privacy-preserving and fully on-prem to satisfy banking data rules.
- `streamlining-university-connectivity-with-wi-fi-6-access-points` — ruview turns the Wi-Fi 6 access point radios into a CSI presence sensor, giving facilities real occupancy counts for each room without adding a single camera to academic spaces.
- `managed-switch-for-university-network-management` — cognitum-seed running RuView adds camera-free Wi-Fi-CSI occupancy sensing across lecture halls and libraries, turning the existing AP coverage into privacy-respecting space-utilisation data.
- `voip-connectivity-across-branches-and-home-offices` — ruview adds camera-free Wi-Fi-CSI occupancy sensing in HQ so the network switch-powered access-control and IP-camera estate is complemented by presence awareness, processed on-prem by a Cognitum Seed.

### All 267 use-case slugs

`4g-router-for-foot-traffic-people-counter-connectivity`, `5g-router-and-gps-tracker-for-public-events-safety`, `5g-router-with-ai-for-secure-remote-education-connectivity`, `5g-routers-with-ai-for-mobile-connectivity-in-live-events`, `8-port-poe-switch-with-ai-for-smart-lighting-systems`, `ai-powered-cable-drum-storage-management`, `autonomous-delivery-robots`, `bicycle-mounted-parking-enforcement-with-a-cellular-router`, `cellular-connectivity-in-road-tax-industry`, `cellular-router-for-ai-biodiversity-automated-care`, `cellular-router-for-autonomous-meteorological-stations`, `cellular-router-for-cctv-camera-systems`, `cellular-router-for-cold-chain-temperature-monitoring-system`, `cellular-router-for-ev-charging-stations`, `cellular-router-for-network-edge-remote-management`, `cellular-router-for-outdoor-video-surveillance-system`, `cellular-router-for-remote-telescoping-mast-tower-management`, `cellular-router-for-shopping-centre-vehicle-people-counter`, `poe-plus-router-for-simplified-urban-surveillance-setup`, `cellular-routers-for-outdoor-race-connectivity`, `connecting-a-secure-bike-storage-box`, `connectivity-for-airport-trolley-hire-kiosks-and-luggage-storage-centres`, `connectivity-for-drone-field-deployment`, `connectivity-for-greenbox-farms-sustainable-farming-environments`, `construction-site-cctv-monitoring-with-4g-router`, `digitalizing-laundromat-services`, `door-automation-with-doordeck`, `drive-through-testing`, `dual-5g-router-for-flawless-live-streaming`, `dual-5g-router-a-connectivity-lifeline-for-first-responders`, `early-detection-system-for-flood-risk-reduction`, `efficient-parcel-terminal-management`, `elevator-connectivity`, `empowering-floor-scrubber-machines-with-a-cellular-router`, `energy-efficient-4g-router-for-smart-solar-benches`, `ensuring-crop-health-with-5g-enhanced-drones`, `ethernet-router-for-smart-gate-connectivity`, `event-live-streaming-with-hikvision`, `eyes-on-demand-5g-router-for-mobile-surveillance-stations`, `face-recognition-access-terminal-with-fever-and-mask-detection`, `faith-on-air-4g-router-for-seamless-global-radio-broadcasts`, `footfall-analytics-for-optimized-public-transport`, `how-ai-powers-urban-surveillance`, `how-iot-can-help-elderly-homes`, `interactive-remotely-controlled-playground`, `investigating-a-volcanic-eruption-with-iot-connectivity`, `iot-connectivity-for-smart-video-surveillance-systems`, `iot-enables-remote-health-monitoring`, `iot-for-reducing-risks-in-construction-sites`, `iot-gateway-for-water-purification-system-data-transmission`, `iot-improving-quality-of-life-for-people-with-disabilities`, `keeping-road-traffic-flow-safe-and-connected`, `large-scale-video-surveillance-with-remote-access`, `live-streaming-of-religious-services`, `live-streaming-your-childrens-football-practises`, `long-distance-connectivity-for-parking-ticket-machines`, `lte-enabled-photo`, `managed-switch-for-smart-traffic-management-system`, `mobile-router-for-medical-supply-inventory-management`, `mobile-router-for-solar-powered-wi-fi-hotspot`, `mobile-router-for-sustainable-water-management`, `mobile-routers-enable-4g-connectivity-for-recycling-machines`, `mobile-vaccination-units`, `multileveled-water-supply-connectivity-solution`, `new-era-of-home-networks-with-altos-wi-fi-7-router`, `on-a-mission-to-enable-access-to-safe-cooking-fuel`, `optimising-your-parking-experience-with-smart-city-systems`, `outdoor-router-for-underground-ev-charging-station`, `poe-switch-for-a-hassle-free-parcel-terminal-setup-1`, `pop-up-connectivity-and-power-source-for-iot-projects`, `pop-up-solution-for-live-event-streaming`, `preventing-oxygen-shortages-in-hospitals`, `public-lights`, `raspberry-pi-connectivity-for-digital-signage-remote-management`, `remote-calibration-and-control-of-smart-traffic-lights`, `remote-image-control-solution-for-armored-trucks`, `remotely-controlled-urban-irrigation-system`, `remote-surveillance-solution-with-iot`, `replacing-mission-critical-pots-systems`, `safe-and-simple-to-set-up-home-network-with-tcr`, `seaport-wireless-connectivity`, `secure-and-reliable-internet-connectivity-for-hotel-guests`, `sensor-powered-resource-optimization-in-cleaning-business`, `simple-ev-charging-management-with-an-lte-router`, `smart-waste-management-system-with-a-redcap-5g-router`, `streaming-real-time-footage-on-set-and-remotely`, `temporary-camera-surveillance-solution`, `poe-switch-for-simplified-ev-charging`, `uninterrupted-connectivity-for-the-live2go-streaming-backpack`, `unlocking-the-automation-of-center-pivot-irrigation-systems`, `waste-management-automation-with-an-iot-gateway`, `water-ski-live-streaming-with-network-bonding`, `wireless-connectivity-for-mobile-civil-education-exposition`, `wireless-parking-availability-data-transmission`, `4g-router-for-tsf-safety-in-mines`, `5g-gateway-for-entertainment-industrial-teleoperation`, `5g-gateway-for-remote-construction-work`, `5g-router-for-egg-farm-automation`, `5g-router-for-fleet-management-of-autonomous-robots`, `5g-router-with-ai-for-remote-construction-work`, `5g-router-with-ai-for-sugar-industry-connectivity`, `8-port-ethernet-switch-with-ai-for-industrial-manufacturing`, `automating-remote-managing-mine-equipment-with-ai`, `automating-drilling-data-collection-with-an-ai-4g-router`, `bringing-automation-to-textile-industry`, `cellular-gateway-for-smart-construction-cranes`, `cellular-router-for-aerial-critical-infrastructure-inspection`, `cellular-router-for-autonomous-robotic-vehicle-connectivity`, `cellular-router-for-powder-coating-predictive-maintenance`, `cellular-router-for-predictive-maintenance-machine-monitoring`, `cellular-router-for-remote-air-quality-monitoring`, `cellular-router-for-thermal-response-tests`, `cellular-router-for-uniting-new-and-legacy-cnc-machines`, `closing-loopholes-in-automated-car-wash-systems`, `connectivity-for-mobile-agricultural-machines`, `cost-efficient-5g-router-for-digital-billboard-management`, `creating-a-landmine-free-world-with-an-autonomous-robot`, `cross-industry-monitoring-cloud-solution`, `easy-and-customizable-remote-capabilities-for-siemens-plcs`, `enabling-control-over-a-wastewater-treatment-plan`, `ensuring-synergy-in-warehouse-automation-with-5g`, `ensuring-the-safe-storage-of-fuel-with-smart-monitoring`, `global-predictive-maintenance-by-premas`, `hazardous-area-video-surveillance`, `holistic-flood-prevention-solution-with-realiteq`, `industrial-5g-gateway-for-ic7-drive-remote-management`, `integrating-legacy-systems-with-5g-router`, `lte-router-enabling-generator-predictive-maintenance`, `managed-poe-switch-for-smart-logistics-warehouse`, `managed-switch-for-superior-car-manufacturing-precision`, `manufacturing-facility-remote-management`, `mobile-router-for-livestock-emissions-monitoring`, `mobile-router-for-odour-detector-monitoring-system`, `mobile-router-for-remotely-operated-underwater-vehicles`, `mobile-routers-powering-scalable-grain-silo-connectivity`, `modernizing-cow-feeding-with-wireless-management-system`, `network-connectivity-support-for-an-ice-cream-factory`, `network-segmentation-with-an-industrial-ethernet-router`, `network-segmentation-with-an-rs232-ethernet-router`, `ntp-server-for-pharmaceutical-manufacturing`, `outdoor-router-for-construction-site-cctv-portable-office`, `portable-construction-site-attendance-system-with-iot-gateway`, `precisely-monitoring-the-flow-and-pressure-of-drilling-mud`, `preventing-assembly-line-robot-collision`, `raspberry-pi-connectivity-for-iot-predictive-maintenance`, `redcap-5g-router-for-innovative-manufacturing-solution`, `reliable-connection-of-industrial-systems`, `reliable-network-connectivity-in-a-limited-3d-system-space`, `remote-grain-container-monitoring`, `remote-maintenance-of-advanced-coffee-machines`, `remote-management-of-boring-and-milling-equipment`, `remote-management-of-manufacturing-network-infrastructure`, `remote-management-of-siemens-plc-s7-1200-via-a-cellular-router`, `secure-internet-connectivity-for-metal-bending-machinery`, `simple-connectivity-for-complex-manufacturing-lines`, `smart-farming-with-a-5g-router-for-farming-tractors`, `4g-router-for-sustainable-aquaculture-connectivity`, `connectivity-core-of-cernbot`, `industrial-router-for-civil-engineering-connectivity`, `large-hadron-colliders-spy-bug`, `life-saving-inspector-robot`, `transforming-agriculture-with-autonomous-robots`, `underwater-connectivity-for-an-aquaculture-management-system`, `uninterruptable-connectivity-for-industrial-climate-control`, `waste-dependant-fee-calculations-in-landfills`, `water-plant-connectivity-with-iot-gateways-and-uninterruptible-power-supply`, `wi-fi-mesh-for-autonomous-pallet-shuttles`, `wireless-access-points-for-smart-factory-wi-fi-mesh-network-1`, `5g-gateway-for-network-slicing-in-smart-grid-infrastructure`, `cellular-router-for-firstnet-lift-station-remote-monitoring`, `cellular-router-for-self-service-launderette-connectivity`, `cellular-router-for-water-infrastructure-scada-systems`, `connectivity-for-circular-battery-energy-storage-systems`, `connectivity-for-energy-storage-systems`, `continuous-monitoring-of-wind-turbine-nacelle-mechanism`, `continuous-water-quality-monitoring-analysis`, `district-heating-systems-with-m-bus-smart-metering`, `energy-efficiency-moving-towards-a-sustainable-office`, `ethernet-switch-for-solar-farms-solar-energy-solutions`, `global-remote-energy-management-using-4g-connectivity`, `industrial-iot-gateway-for-reduced-water-consumption`, `industrial-iot-gateway-for-smart-grid-communication`, `intelligent-solar-energy-management-with-edge-router`, `iot-gateway-for-remote-management-of-oil-and-gas-pipelines`, `iot-gateway-for-solar-panel-remote-monitoring`, `iot-gateway-for-utilities-scada-system`, `iot-gateway-for-wastewater-treatment-remote-monitoring`, `iot-gateway-with-450-mhz-support-for-energy-utility-network`, `large-scale-telecom-tower-data-monitoring-with-4g-routers`, `optimized-use-of-resources-in-hvac-systems`, `real-time-beach-occupancy-monitoring`, `real-time-energy-data-in-sustainable-production-lines`, `remote-monitoring-of-energy-meters-with-an-iot-gateway`, `remote-tower-site-management`, `remote-wastewater-substation-connectivity-with-4g-lte-can-bus-router`, `remote-water-pump-automation`, `revitalizing-outdated-heater-systems`, `off-grid-scouting-stations-for-wind-energy`, `uninterrupted-monitoring-of-industrial-boiler-room`, `remote-control-and-monitoring-of-wind-turbines`, `4g-router-for-automated-tyre-predictive-maintenance-system`, `4g-router-for-predictive-maintenance-of-ferries`, `5g-on-the-rails-how-the-cognitum-ai-powers-modern-train-connectivity`, `5g-router-for-bus-hotspot-remote-management`, `5g-router-for-mobile-rv-internet-solutions`, `5g-router-with-ai-for-rv-internet-camping-wi-fi`, `ai-powered-autonomous-racing-car-connectivity`, `ai-powered-communication-system-in-fire-trucks`, `boat-and-yacht-connectivity`, `bolstering-the-safety-of-road-workers`, `bonding-mobile-routers-for-ev-motorsports-connectivity`, `cellular-connectivity-for-police-vehicles`, `cellular-router-for-public-transport-connectivity`, `cellular-router-for-wi-fi-hotspot-in-taxis`, `connectivity-for-red-cross-command-unit`, `connected-surveillance-in-police-helicopters`, `dual-band-wi-fi-router-connectivity-for-ferry-passengers`, `efficient-planning-of-urban-public-transport-systems`, `enabling-cold-chain-traceability-with-bluetooth`, `inland-vessel-data-monitoring-with-4g-router`, `iot-gateway-for-electric-vehicle-lithium-batteries`, `mobile-router-for-bus-monitoring-system`, `on-board-entertainment-and-captive-portal`, `people-counting-in-public-buses-with-mobile-router-1`, `pushing-the-boundaries-of-transportation-with-an-engineering-team`, `4g-connectivity-in-vending-machines`, `4g-router-for-photo-booth-to-server-data-transfer`, `5g-router-for-pop-up-event-connectivity`, `cellular-router-for-fail-safe-atm-networks`, `cellular-router-for-retail-business-services`, `centralized-remote-vending-machine-pos-system-management`, `compact-5g-router-for-in-vehicle-connectivity`, `connectivity-for-temperature-sensors-in-insulated-industrial-refrigerators`, `digital-signage-cellular-connectivity`, `digitalising-slot-machines-with-cellular-router`, `fast-and-unbreakable-connectivity-for-pharmacies`, `fast-and-uninterrupted-retail-connectivity`, `flat-ethernet-switch-for-self-service-kiosks-terminals`, `iot-gateway-for-remote-management-of-interactive-kiosks`, `multi-user-mimo-5g-router-for-pop-up-auto-shows`, `remote-management-to-empower-pos-solutions`, `remote-retail-refrigerator-monitoring`, `remotely-managed-photo-booths`, `connectivity-core-of-the-smyze-robobarista`, `wi-fi-router-for-formula-1-grand-prix-operational-efficiency`, `wireless-broadband-connectivity-for-gas-stations`, `wirelessly-measuring-shopping-mall-traffic`, `10-port-ethernet-switch-mobile-router-with-ai-for-bms-system`, `5g-router-with-ai-for-port-connectivity-channel-bonding`, `ai-accelerated-password-management`, `emergency-network-connectivity-for-hospitals`, `enterprise-router-with-sfp-port-for-seamless-connectivity`, `improving-cafe-wi-fi-coverage-with-the-first-ever-access-point`, `pharmacy-chain-connectivity`, `poe-technology-simplifying-office-network-integrations`, `remote-management-of-enterprise-equipment`, `secure-and-reliable-remote-office-connectivity`, `secure-branch-connectivity`, `secure-network-infrastructure-for-bank-branches`, `secure-remote-accesibility-for-manufacturing-machinery`, `securing-networks-with-vlan-tagging-in-managed-switches`, `streamlining-university-connectivity-with-wi-fi-6-access-points`, `5g-router-for-seamless-portable-connectivity`, `managed-switch-for-university-network-management`, `upgrading-out-of-band-management-with-a-cellular-router`, `voip-connectivity`, `voip-connectivity-across-branches-and-home-offices`


## Appendix 48 — ruos.cognitum.one landing page (text)

Source: https://ruos.cognitum.one/

ruOS — A desktop that runs itself

 [  ruOS ](#top)
 [How it works](#story) [Features](#features) [Capabilities](#capabilities) [Developers](#developers) [Try it free](#lite)

 [Sign in](/dashboard/) [Get early access](/dashboard/)

ruOS · agentic desktop

### A desktop that runs itself.

ruOS is your own agentic desktop, with smart AI built in that does the work for you — research, writing, code, and more. Open it in any web browser, on any device. Nothing to install.

 [Sign up](/dashboard/)
[or try it now, no sign-up →](#lite) · [have a launch code?](/launch)

▶ Watch the 60-second tour

 ✓ Works in any browser ✓ Saves your work ✓ Resizes to your screen

#### ruOS Lite — a browser desktop in seconds
free

No machine to wait for: a real Chrome browser drawn as your ruOS desktop, right in your web page.

 [img: ruOS Lite: the ruOS Welcome app in a browser window on an Ubuntu-style desktop, with a dock of apps on the right] [img: ruOS Lite: VS Code for the Web open from the dock] [img: ruOS Lite: Wikipedia in a second window, over VS Code] [img: ruOS Lite: ChatGPT in a third window, with every open window in the taskbar] [img: ruOS Lite: the Activities app grid with ruOS, Search, Docs, GitHub, VS Code, Wikipedia and ChatGPT]
 Watch the guided demo

-
Welcome

-
VS Code

-
Windows

-
ChatGPT

-
Apps

- Opens in about a second. Tabs and windows, a dock of apps, and the ruOS app first.

- Picks up where you left off. Sign-ins, site data and open tabs are saved, encrypted.

- VS Code and extensions. vscode.dev in the dock; 1Password, Bitwarden, Claude and uBlock Origin Lite when you turn them on.

- Your AI can drive it. ChatGPT and Claude see and click it through the ruOS connector — never your extensions, and payments wait for you.
  [Watch the ruOS demo](/dashboard/#desktops)

#### From sign-up to done — on its own
scroll ↓

Four simple steps: you sign up, your desktop turns on, the AI does the work, and you open it from anywhere.

  you@company.com

Get early access

You sign up

We set up your own private desktop — no setup, nothing to configure.

Starting your desktop…

✓ files loaded ✓ AI ready

It turns on

Your desktop starts in seconds, with all the AI helpers signed in and ready.

The AI works

A whole team of AI helpers researches, writes, and codes while you watch or step away.

Open anywhere

Your desktop opens in any web browser and fits any screen — Mac, iPad, or laptop.

01
##### You sign up

Enter your email and we set up your own private agentic desktop, bound to your account. No setup, nothing to configure — it's ready in minutes.

02
##### Your desktop turns on

A private desktop starts up in seconds, with the whole AI stack preinstalled and signed in — Claude Code, a team of helpers, and self-learning memory, all ready to go.

03
##### The AI gets to work

Ask for something and it's done. A whole team of AI helpers researches, writes, and codes side by side while you watch — or step away and come back to finished work.

04
##### Open it anywhere

Your desktop streams to any web browser and reshapes to the screen — the same session on your Mac, iPad, or laptop. Nothing to install, nothing to sync.

That's the whole setup.Sign up once; your desktop does the rest.

[Try it free](#lite)[Get early access](/dashboard/)

#### Everything's ready the moment you sign in
what you get

Nothing to set up. It all works together from the first minute — so you can just start.

##### Smart AI helpers, built in

Helpers that write and run code, research on the web, remember your projects, and understand what's on your screen — all working together from day one.

Claude Code ready

writes & runs code for you

ruflo ready

a team of AI helpers

ruvector ready

remembers your work

ruview ready

understands your screen

Codex ready

extra coding help

VS Code ready

the code editor

##### Any device, just a browser

Open your desktop right in your web browser — on a Mac, iPad, Chromebook, or Linux laptop. Nothing to install, nothing to set up.

##### Fits any screen

It reshapes to your window the moment you open it — sharp on a big monitor, comfortable on a tablet. No fiddling with zoom.

##### Always where you left off

Your files and everything the AI has learned are saved automatically. Come back tomorrow and pick up right where you left off — even from a different device.

##### Yours and private

Your desktop is your own — your files, your work, your AI. Kept separate and private from everyone else's.

#### See it take a job
5-second clip

Hand ruOS a task and watch it pick the right tool and get to work.

 Hand it your next job. Claude Code, ruvector, ruflo and ruview sit on one agentic desktop, ready for whatever you give it. Play the clip

#### Here's what it does for you
what you can do

Simple things you can ask for — and it just does them.

Writes code

##### It writes and runs code

Tell it what you want changed. It edits the files, runs the tests, and tells you when it's done.

Works as a team

##### A whole team, at once

It splits a big job across several AI helpers that work side by side.

Remembers

##### It remembers your projects

It keeps track of what you're working on, so you never explain twice.

Researches

##### It researches for you

Ask a question and it browses the web, reads the sources, and brings back the answer.

researching…

Goes with you

##### Pick up on any device

Your whole desktop goes with you — start on your laptop, keep going on your iPad.

OS

Hand it your next job.Research, writing and code, done while you're away.

[Try it free](#lite)[Get early access](/dashboard/)

 ◇ For developers · power users

#### Build on ruOS

Under the hood it's a real Linux box with the full ruvnet stack and programmatic control. Everything here is already installed on your desktop — this is what you can wire up once you're in.

##### Control it with MCP

ruOS runs an MCP server — `ruos-computeruse-mcp` — so an AI client like Claude can drive the desktop for real: see the screen, move the mouse and type, run shell commands, trigger system actions, and change the resolution on the fly.

 screenshot mouse_move / left_click type_text / key (xdotool) run_shell system_action desktop_resolution

point an MCP client at your desktop — stdio over SSH`claude mcp add ruos-desktop -- ssh you@your-ruos-desktop ruos-computeruse-mcp`

Copy

Resize after launch: `desktop_resolution { preset: "1440p" }` — presets 720p · 1080p · 1440p · qxga, or a custom width × height, applied server-side via xrandr. Connection is stdio over SSH today; a hosted MCP endpoint is on the roadmap.

##### The ruvnet stack, one command away

It's all preinstalled. Open a terminal on your desktop and go — these are the same commands the AI helpers run for you.

set up agent-swarm orchestration`npx ruflo@latest init wizard`

Copy

spin up a team of AI agents`npx ruflo@latest swarm init --topology hierarchical`

Copy

give your agents long-term, self-learning memory`npx ruvector`

Copy

run the ruflo agent runtime`npx ruflo`

Copy

  Quick start https://ruos.cognitum.one/mcp
Copy

- ChatGPT
Settings → Apps & Connectors → Create. Paste the address above and sign in.

- Claude
Settings → Connectors → Add custom connector. Paste the address above and sign in.

- Claude Code
`claude mcp add --transport http ruos https://ruos.cognitum.one/mcp`
Copy

ruos@desktop:~$ ask "start my ruOS desktop"

✓ Work Desktop is running · ready in your browser

ruos@desktop:~$ ask "build the landing page"

#### Use the access already on your account
account access

ruOS in ChatGPT uses only the desktops and metered entitlements already assigned to your account. The ChatGPT app and its linked review surfaces do not present pricing, checkout, subscriptions, upgrades, or credit purchases.

 Early access
#### Get your own agentic desktop.

Sign up and your desktop is ready a few minutes later.
 [Sign up →](/dashboard/)
[or try it now, no sign-up →](#lite) · [have a launch code?](/launch)

[already in? sign in →](/dashboard/)

 [  ruOS ](#top)
Your own agentic desktop, with smart AI built in. Part of the Cognitum platform.

###### Product
 [How it works](#story) [Features](#features) [Capabilities](#capabilities) [Account access](#access) [Launch desktop](/dashboard/)

###### What's inside
 [ruflo](https://github.com/ruvnet/ruflo) [ruvector](https://github.com/ruvnet/ruflo) [ruview](https://github.com/ruvnet/ruflo) [ruvnet](https://github.com/ruvnet/ruflo)

###### Get started
 [Build on ruOS](#developers) [Get early access](/dashboard/) [Sign in](/dashboard/)

 © 2026 ruOS · ruos.cognitum.one [ Powered by  Cognitum ](https://cognitum.one)

 ruOS guided demo Animated walkthrough · nothing is saved [Sign up free](/dashboard/)
×

◀
❚❚
▶

 ruOS
×


## Appendix 49 — manifest.webmanifest (verbatim)

Source: https://cognitum.one/manifest.webmanifest

```json
{
  "id": "/dashboard",
  "name": "Cognitum One",
  "short_name": "Cognitum",
  "description": "Build, collaborate, and operate with Cognitum Meta-LLM, Comms, APIs, and managed agent services.",
  "start_url": "/dashboard?source=pwa",
  "scope": "/",
  "display": "standalone",
  "display_override": [
    "window-controls-overlay",
    "standalone"
  ],
  "orientation": "any",
  "background_color": "#05080f",
  "theme_color": "#05080f",
  "categories": [
    "productivity",
    "developer tools",
    "business"
  ],
  "icons": [
    {
      "src": "/pwa-icon-192.png",
      "sizes": "192x192",
      "type": "image/png",
      "purpose": "any"
    },
    {
      "src": "/pwa-icon-512.png",
      "sizes": "512x512",
      "type": "image/png",
      "purpose": "any"
    },
    {
      "src": "/pwa-icon-maskable-512.png",
      "sizes": "512x512",
      "type": "image/png",
      "purpose": "maskable"
    }
  ],
  "shortcuts": [
    {
      "name": "Meta-LLM Studio",
      "short_name": "Meta-LLM",
      "url": "/dashboard/meta-llm",
      "icons": [
        {
          "src": "/pwa-icon-192.png",
          "sizes": "192x192"
        }
      ]
    },
    {
      "name": "Cognitum Comms",
      "short_name": "Comms",
      "url": "/dashboard/comms",
      "icons": [
        {
          "src": "/pwa-icon-192.png",
          "sizes": "192x192"
        }
      ]
    },
    {
      "name": "API Management",
      "short_name": "APIs",
      "url": "/dashboard/apis",
      "icons": [
        {
          "src": "/pwa-icon-192.png",
          "sizes": "192x192"
        }
      ]
    }
  ]
}
```


---

# Not retrieved / gaps

- `/deck/v0` slide content (gated), the authenticated dashboard/console, the affiliate dashboard, and anything behind sign-in.
- Images, videos (including the "5 min · British narration" explainer), animations, 3D scenes and client-generated PDFs. Only alt text and captions are recorded.
- Table cells rendered from booleans or variables (for example parts of the deck comparison tables) where no string exists in the bundle.
- `/use-cases` article bodies (272 entries) and the team directory profiles are saved as raw extracts but only indexed, not inlined.
- The Beacon support chatbot was not queried.
- External sites linked from the pages (GitHub repositories `ruvnet/RuView`, `ruvnet/ruvector`, `cognitum-one/cogs`, `cognitum-one/seed`, `cognitum-one/cognitum-claude-plugin`; the RuView Observatory; Docker Hub; PyPI/npm/crates) were out of scope and not fetched.
- No v1 product page, no v0 hardware specification sheet, no `/terms` page and no warranty/returns policy exist on the site.
