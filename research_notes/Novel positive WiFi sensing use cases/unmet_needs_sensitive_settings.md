# Unmet needs for camera-free, wearable-free indoor presence/motion sensing in sensitive settings (state of knowledge: 13 October 2026)

Method note for the report writer: about 19 search/fetch calls. Only one primary document was read in full (the Elise Sebastian Prevention of Future Deaths report, PDF). Two primary pages (CQC brief guide, Health Affairs Forefront article) returned HTTP 403 and are cited only via search-result snippets. Everything else is taken from search-result summaries of the linked pages and should be treated as "reported by the source, not independently verified by me". Items labelled "vendor claim" or "trade press" are exactly that. Settings in the brief that I did not manage to research are listed under Gaps rather than filled in.

## 1. For each setting: what exactly needs to be known, how quickly, and with what tolerance for false alarms and misses?

### Takeaway
The best-documented information needs are event-level, not physiological: "this person went into a bedroom/bathroom alone at time T", "nobody has moved since the door locked", "the required check was (not) physically made at time T", and "this person is on the floor and cannot summon help". Timing requirements range from about 2-3 minutes (overdose, ligature) to about an hour (long lie after a fall); I found almost no published false-alarm tolerances for any setting.

### Cited Findings

Psychiatric inpatient units
- Elise Sebastian, aged 16, tied a fatal ligature on 17 April 2021 on Longview Ward, St Aubyn's Centre (Essex Partnership University NHS Trust). The coroner records that imaging showed her "entering her bedroom alone at approximately 18:10" and remaining there until found unresponsive at about 18:29, while she "was required to be on constant eyesight observations whilst in her bedroom". The decisive unknown was therefore a room-entry event, with a response window of well under 19 minutes. Report dated 8 February 2026. — [Regulation 28 report, Elise Sebastian, 2026-0078](https://www.judiciary.uk/wp-content/uploads/2026/02/Elise-Sebastian-Prevention-of-future-deaths-report-2026-0078_Published.pdf)
- Same report: the staff member allocated to observations "was required to conduct approximately 66 observations within an hour. This was not logistically possible", and management knew staffing was insufficient. — [Regulation 28 report, Elise Sebastian](https://www.judiciary.uk/wp-content/uploads/2026/02/Elise-Sebastian-Prevention-of-future-deaths-report-2026-0078_Published.pdf)
- Paul Perrott was on 15-minute observations which were not recorded; nobody noticed he was missing until 15 minutes after his death (PFD report, 2023). The need here is "is the patient still where we think he is". — [Paul Perrott PFD report 2023-0522](https://www.judiciary.uk/wp-content/uploads/2023/12/Paul-Perrott-Prevention-of-future-deaths-report-2023-0522_Published.pdf)
- A Joint Commission study of US hospital suicides (2018, reported in trade press) estimated 49-65 inpatient suicides a year, 75-80% among psychiatric inpatients; hanging over 70%; about half occurred in a bathroom and one third in a bedroom; the most common fixture point was a door, door handle or hinge (53.8%). — [Health Facilities Management magazine](https://hfmmagazine.com/node/698986); [AHA reprint, Dec 2018](https://www.aha.org/system/files/2019-01/2018-dec-hfm-ligature-risk.pdf)
- A hardware vendor argues that 15-minute suicide watches "can allow a patient sufficient time to harm themselves" (vendor claim, used to sell ligature-resistant hardware). — [Allegion article](https://commercial.schlage.com/content/dam/allegion-us-2/web-files/allegion/information-documents/Allegion_Healthcare_Ligature_Resistance_Solutions_Article_113138.pdf)

Custody and corrections
- US DOJ breakdown of local jail deaths quoted in trade press: 46.1% illness, 26.9% suicide, 15.3% drug or alcohol intoxication (year of data not captured in the snippet). — [Corrections1](https://www.corrections1.com/correctional-healthcare/inmate-health-monitoring-advance-helps-stop-emergencies-faster)
- The recurring need in the litigation and audit record is proof that an officer actually looked into the cell at the logged time (see section 2 and 4 for cases). — [GovExec on DOJ OIG, Feb 2024](https://govexec.com/oversight/2024/02/federal-prison-employees-falsified-logs-case-where-inmate-committed-suicide-ig-says/394345)

Single-occupancy bathrooms (shelters, clinics, supportive housing)
- The "reverse motion detector" built for Boston Health Care for the Homeless Program in 2017 alarms when no movement has been detected for 2 minutes 45 seconds after the door locks. This is the clearest published specification of the information need: door locked + no motion for under 3 minutes. — [WBUR Here and Now, 16 Jan 2024](https://www.wbur.org/hereandnow/2024/01/16/overdose-proof-bathrooms); [Boston Globe, 23 Jan 2024](https://www.bostonglobe.com/2024/01/23/metro/electrician-develops-safe-bathroom-technology)
- Overdose deaths concentrate in housing where people are alone: San Francisco medical examiner data reported 246 overdose deaths in city-funded facilities across 2020-2021, 203 of them in long-term single-room-occupancy residences. — [SF Standard, 20 Apr 2022](https://sfstandard.com/2022/04/20/overdose-deaths-at-sfs-city-funded-facilities-totalled-246-over-two-years/)
- A body lay undiscovered for 11 days after an overdose death in a Canadian supportive housing complex (CBC, 2025), showing that the "nobody has been seen moving for N hours/days" need also exists at a much slower timescale. — [CBC](https://www.cbc.ca/lite/story/1.7526729)

Older adults at home and in care homes
- Cambridge cohort of people over 90 (Fleming and Brayne, BMJ 2008, n=110): 54% of fall reports described the person as found on the floor; 82% of falls occurred when the person was alone; of the 60% who fell, 80% were unable to get up after at least one fall and 30% had lain on the floor for an hour or more. Long lies were associated with serious injury, hospital admission and moves into long-term care. — [BMJ 2008;337:a2227 via PMC](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2590903/)
- A 1997 JAGS review reported only 49% of community-dwelling fallers can get up unaided and up to 20% remain on the floor for an hour or more. — [J Am Geriatr Soc 1997](https://deepblue.lib.umich.edu/bitstream/2027.42/111267/1/j.1532-5415.1997.tb03088.x.pdf)
- One UK care home reported that 50% of its falls happened at night while residents were heading to the toilet (single-home anecdote, press). — [SWNS](https://stories.swns.com/news/care-home-cuts-number-of-falls-with-luminous-loos-82969/)

Hospitals
- REFINE trial background: more than half of inpatient falls in older people in acute care occur at the bedside, during transfers or while getting up to go to the toilet, and most are unwitnessed. — [REFINE RCT, PMC](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2753618/)

Workplaces (lone working)
- Westin Peachtree Plaza, Atlanta, 2016: a 61-year-old kitchen worker entered a walk-in freezer at about 8 pm (per surveillance video) and was found dead about 13 hours later. OSHA fined the hotel just over $12,000; in a later inspection the exit device failed again and trapped the inspector. — [ISHN](https://www.ishn.com/articles/104992-worker-freezes-to-death-in-atlanta-hotel); [SCMP/AP](https://amp.scmp.com/news/world/united-states-canada/article/2041607/they-suffered-nightmarish-deaths-trapped-giant)
- Ontario restaurant, 2006: a lone worker was trapped when ice blocked the freezer door handle and was found unconscious three hours later with hypothermia and frostbite. — [WorkSafeNB hazard alert](https://worksafenb.ca/hazard-alerts/en/frozen-mushroom-cap-handle-traps-worker-inside-freezer.html)
- HSE INDG73 (rev4, March 2020) requires employers to provide training, supervision, monitoring and support for lone workers and to keep in touch with them; it leaves the choice of mechanism to the risk assessment. — [HSE INDG73](https://www.hse.gov.uk/PUBNS/indg73.htm)

### Inferences
- Summary of the "what must be known" per setting, derived from the cases above (my synthesis, not stated in any single source):
  - Psychiatric bedroom/bathroom: entry event, entered-alone flag, dwell time, and independent timing of staff presence at the door. Response window: minutes.
  - Single-occupancy bathroom: occupied + no motion for 2-3 minutes; and dwell time since entry.
  - Supportive housing room / older adult at home: no motion anywhere, or no doorway crossings, for an unusually long period (hours), plus night-time bathroom trip that does not return.
  - Walk-in freezer / cold store / plant room: one person entered and has not exited after N minutes. Response window: tens of minutes.
  - Custody cell: evidence that the round was physically made; anomalous stillness. Response window: minutes.
- In none of the cases above was heart rate or breathing the missing datum at the moment that mattered; the missing datum was location/entry, elapsed time, or the truth of the check record. That favours a sensor limited to motion, crossings and dwell.

### Gaps
- No source gave a quantified acceptable false-alarm or miss rate for any setting. The Boston 2 min 45 s threshold is the only concrete alarm parameter found, and no false-alarm data for it was located.
- I did not find the current text of Joint Commission or CMS observation-interval requirements; the 15-minute interval is documented here only through UK coroner reports and a US vendor article.
- Not researched to a citable standard: schools (lockdown/evacuation accounting, changing rooms, medical emergencies in restrooms), isolation rooms and hand-hygiene/rounding compliance, clean rooms, data centres and the two-person rule, confined-space entry rules, epilepsy/diabetes at home, post-discharge monitoring, and religious/cultural/gender-segregated spaces. No sources were found for these in the time available; do not infer demand.
- No lone-worker fatality statistics were found (HSE/RIDDOR or BLS); the freezer evidence is case reports only. A law-firm article estimates up to 8 million UK lone workers but is not a primary source. — [Ashfords](https://www.ashfords.co.uk/insights/articles/alone-but-safe-how-can-employers-protect-their-lone-workers)

## 2. What is used today, what does it cost, and what are the documented failures or objections?

### Takeaway
Today's tools are human rounds recorded on paper or by badge scan (repeatedly falsified or gamed), in-room cameras with analytics (Oxevision, now LIO; under sustained legal and ethical challenge in England), in-room radar in cells, in-room motion/door sensors in bathrooms, bed/chair alarms (trial evidence of no benefit), acoustic monitoring in care homes, and pendant alarms that are frequently not used when needed. Cost data was almost entirely absent from the sources I reached.

### Cited Findings

Staff observation rounds and paper logs (psychiatric)
- Elise Sebastian: observation logs for 17:30-18:30 were falsified, recording her present in the communal area at 17:30, 17:40, 17:50, 18:00, 18:10 and 18:20 while she was in her bedroom from about 18:10. The jury found "falsified information on observation forms" a probable cause and that neglect contributed. — [Regulation 28 report 2026-0078](https://www.judiciary.uk/wp-content/uploads/2026/02/Elise-Sebastian-Prevention-of-future-deaths-report-2026-0078_Published.pdf)
- Same report: another St Aubyn's patient who died on 12 July 2022 also had falsified, erroneous observation logs, and falsification "was not further investigated or monitored" after Elise's death; evidence at the 2025 inquest was that observations in the Trust are still not being done as required. — [Regulation 28 report 2026-0078](https://www.judiciary.uk/wp-content/uploads/2026/02/Elise-Sebastian-Prevention-of-future-deaths-report-2026-0078_Published.pdf)
- Mahamoud Ali (death 2020, report July 2024): a nurse found the observation board blank for three 15-minute slots and filled it in as if checks had been done, recording him asleep; the Trust acknowledged deliberate falsification; later investigation found 11 further fatal incidents where records may have been fabricated. — [Mahamoud Ali PFD report 2024-0379](https://www.judiciary.uk/wp-content/uploads/2024/07/Mahamoud-Ali-Prevention-of-Future-Death-Report-2024-0379.pdf); [Patient Safety Learning hub summary](https://www.pslhub.org/learn/investigations-risk-management-and-legal-issues/investigations-and-complaints/coroners-reports/prevention-of-future-deaths-report-mahamoud-ali-31-july-2024-r11890/)
- Morgan-Rose Hart (report 2023): CCTV showed no observations for 2 hours 14 minutes; multiple recorded entries "could not be correct"; Trust scrutiny of CCTV was insufficient. — [Morgan-Rose Hart PFD report 2023-0540](https://www.judiciary.uk/wp-content/uploads/2023/12/Morgan-Rose-Hart-Prevention-of-future-deaths-report-2023-0540_Published.pdf)
- Anna Elliott: observations were not done between 9.03 pm and 10.58 pm but the record showed them as done. — [Anna Elliott PFD report](https://www.judiciary.uk/prevention-of-future-death-reports/anna-elliott-prevention-of-future-deaths-report/)
- Edgware Community Hospital inquest: an agency nurse said he was pressured to make observation entries for times when the patient was not observed; the coroner raised auditing of those carrying out 15-minute observations. — [Garden Court Chambers](https://gardencourtchambers.co.uk/coroner-orders-edgware-community-hospital-to-take-action-following-death-of-35-year-old-barnet-musician/)

Camera-based contactless monitoring (Oxevision / LIO)
- NHS England published "Principles for using digital technologies in mental health inpatient treatment and care" (2025): eight principles; use must comply with the Human Rights Act; consent should be sought from patients with capacity and regularly reviewed. An NHS England-commissioned systematic review concluded the evidence base does not support surveillance technologies as a means of improving safety, care quality or reducing costs. — [NHS England](https://www.england.nhs.uk/long-read/principles-for-using-digital-technologies-in-mental-health-inpatient-treatment-and-care/); [RCPsych response, 7 Feb 2025](https://www.rcpsych.ac.uk/members/devolved-nations/CBSeicCymru/newyddion-cymru/detail/2025/02/07/rcpsych-responds-to-nhs-principles-for-using-digital-technologies-in-mental-health-inpatient-treatment-and-care)
- Griffiths et al., BMC Medicine, November 2024 (32 studies, mostly UK; covers CCTV, body-worn cameras, remote monitoring): insufficient evidence that surveillance technologies achieve intended outcomes; studies generally low quality, lacking lived-experience involvement; 28.1% declared conflicts of interest. A correction was published in March 2025 (content not checked). — [BMC Medicine via PMC](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11605989/); [KCL news](https://www.kcl.ac.uk/news/little-evidence-to-support-increasing-use-of-surveillance-technology-on-mental-health-wards); [Correction](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11889922/)
- CQC brief guide on digital contactless patient monitoring technologies (August 2025, per search snippet; page itself returned 403): some people with lived experience regard these technologies as "an unauthorised and unjustifiable surveillance and restrictive practice". — [CQC brief guide](https://www.cqc.org.uk/guidance-providers/nhs-trusts/brief-guides-inspection-teams/digital-contactless-patient-monitoring-technologies)
- Parliamentary and Health Service Ombudsman partly upheld a complaint by "Miss B" (reported 2026): the Essex trust failed to seek consent, failed to explain the technology, failed to switch the camera off when asked and failed to keep sufficient records; award of £925; the system "exacerbated her feelings of anxiety, vulnerability and fear". — [Novara Media, 23 Jun 2026](https://novaramedia.com/2026/06/23/creepy-bedroom-surveillance-tech-a-clear-legal-risk-for-nhs-trusts/) (campaign-aligned outlet; ombudsman decision itself not read)
- Camden and Islington trust paused 24-hour bedroom cameras pending review after acknowledging it was not confident the video element was always made clear to patients. — [Camden New Journal](https://www.camdennewjournal.co.uk/article/health-chiefs-suspend-24-hour-cameras-in-mental-health-patient-bedrooms)
- CQC, in a report on Central and North West London NHS Foundation Trust, said staff had not sufficiently engaged with and monitored a patient and had relied on Oxevision, which was switched off at the time (over-reliance failure mode). — [Democracy for Sale](https://democracyforsale.substack.com/p/revealed-the-nhs-mental-health-technology-oxevision-deaths)
- Operational failures in the Elise Sebastian report: Oxevision did not operate correctly on the pilot ward "due to WiFi coverage"; the fallback of staff watching the office monitor did not happen; not all staff were trained; a doctor had turned the alert volume down on a separate occasion. — [Regulation 28 report 2026-0078](https://www.judiciary.uk/wp-content/uploads/2026/02/Elise-Sebastian-Prevention-of-future-deaths-report-2026-0078_Published.pdf)
- Health Technology Wales review: a non-randomised before-and-after study reported fewer bedroom self-harm incidents including ligatures with Oxevision and acceptability to patients and staff. — [Health Technology Wales TER564](https://healthtechnology.wales/wp-content/uploads/TER564-room-based-sensors.pdf)
- Vendor position: Oxehealth/LIO says Oxevision "is fully compliant with all the laws that apply to it" (vendor claim). — [Novara Media, 15 Jan 2026](https://novaramedia.com/2026/01/15/nhs-trust-spent-millions-on-controversial-spy-camera-tech-despite-damning-internal-report/)
- One trust reportedly spent millions on the system despite a critical internal report (exact figure not captured). — [Novara Media, 15 Jan 2026](https://novaramedia.com/2026/01/15/nhs-trust-spent-millions-on-controversial-spy-camera-tech-despite-damning-internal-report/)

Custody: logs, electronic round scanners, radar
- Federal lawsuit (reported 9 Sept 2026) over a Knox County, Tennessee jail death alleges officers scanned electronic check-ins outside the cell door without looking inside (allegation, not a finding). — [WVLT](https://www.wvlt.tv/2026/09/09/jailers-falsified-logs-former-knox-county-deputy-died-alcohol-withdrawal-drunk-tank-lawsuit-says/)
- Ohio: a state report concluded a guard falsified the electronic log book for rounds before a death-row suicide; video showed fewer and later rounds than logged. — [Corrections1](https://www.corrections1.com/staff-misconduct/articles/report-says-log-of-ohio-inmate-suicide-falsified-vncGyCEek4jkWs2n/)
- Sonoma County grand jury (2007-08): the automated cell-check tracking records for the night of a 2006 death could not be verified after a computer failure, and the officer who did the checks could not be identified. — [Sonoma County grand jury](https://sonoma.courts.ca.gov/system/files/2review.pdf)
- San Antonio: a deputy was arrested after written check entries were not matched by the electronic system following an inmate death. — [KENS5](https://kens5.com/article/news/court-documents-arrested-jail-deputy-falsified-log-entries-of-inmate-checkups/273-cbb274b8-2ad2-4a91-b092-3a63aa86822d)
- Indiana: supervisory staff falsified records of mandatory rounds; falsification remained hidden for almost three years. — [WTHR](https://wthr.com/article/news/investigations/13-investigates/jail-guards-charge-former-gymnastics-coach-falsified-records-death-investigation/531-18b9f817-fe8a-411d-a83f-6f5c16633714)
- DOJ Inspector General (2024): Bureau of Prisons employees falsified logs in a suicide case; lax rules on round-log forms and retention hinder accountability. — [GovExec, Feb 2024](https://govexec.com/oversight/2024/02/federal-prison-employees-falsified-logs-case-where-inmate-committed-suicide-ig-says/394345); [DOJ OIG report 24-047](https://oig.justice.gov:443/sites/default/files/reports/24-047.pdf)
- In-cell UWB radar (Xandar Kardian XK300, sold in US jails by Reassurance Solutions) tracks heart rate, respiratory rate, motion and presence; reported at about 80 facilities in 20 US states; one Kentucky jail attributes 30+ "overdose saves" to it; also deployed in Hong Kong, UK and Ireland (all trade-press or vendor claims; no independent evaluation found). — [Corrections1](https://www.corrections1.com/correctional-healthcare/inmate-health-monitoring-advance-helps-stop-emergencies-faster); [Correctional News, 13 Mar 2024](https://correctionalnews.com/2024/03/13/correctional-facilities-in-uk-and-ireland-deploying-new-radar-tech/)
- ACT Policing watch-house trial of vital-signs sensors is framed as additive: "This technology isn't replacing existing checks". — [ANZPAA](https://www.anzpaa.org.au/news-events/blog/watch-house-readiness-team-vital-signs-monitoring-technology)

Bathroom overdose sensors
- Brave Sensor: released 2018; company-reported 70+ sensors across 20 North American locations, 15,000+ restroom visits, 12 overdoses detected (self-reported, repeated in Health Affairs Forefront, 2025). — [Health Affairs Forefront](https://www.healthaffairs.org/content/forefront/prevent-drug-overdose-deaths-install-anti-motion-sensors-public-restrooms)
- Rhode Island pilot (conference abstract, HR25): Brave Sensors in 13 restrooms (research office, two drop-in centres, supportive housing); 10 still active, 5 uninstalled (figures as given in the abstract summary; they do not sum to 13); high acceptability reported; no overdose deaths; program, technology and policy issues flagged. — [HR25 abstract 959](https://hr25.hri.global/abstract/959)
- Cuyahoga County, Ohio: 17 devices across 5 sites, 2 overdoses reversed (developer presentation). — [Vermont Dept of Health / Brave presentation](https://www.healthvermont.gov/sites/default/files/document/dsu-osac-brave-presentation.pdf)
- Lifesaver Alert "reverse motion detector": press report of more than 3,500 potentially deadly overdoses prevented; no deaths in the Boston clinic's restrooms after installation (press, unaudited). Former BHCHP medical director Jessie Gaeta called it "a desperate, terrible solution", though better than nothing. — [Boston Globe, 23 Jan 2024](https://www.bostonglobe.com/2024/01/23/metro/electrician-develops-safe-bathroom-technology); [WBUR, 16 Jan 2024](https://www.wbur.org/hereandnow/2024/01/16/overdose-proof-bathrooms)
- Health Research BC funded a project on surveillance concerns with overdose-detection devices, noting they introduce privacy concerns for people using these spaces. — [Health Research BC](https://www.healthresearchbc.ca/award/surveillance-concerns-and-opportunities-using-technology-devices-overdose-detection/)

Hospital and care-home fall technology
- Bed alarms: a trial reported in Annals of Internal Medicine found alarms alone did not reduce falls; authors cited alarm fatigue (secondary report; exact figures not captured). — [Fierce Healthcare](https://www.fiercehealthcare.com/healthcare/preventing-patient-falls-more-valuable-than-bed-alarms)
- Acoustic monitoring pilot in six Dorset care homes reported a 58.2% drop in unwitnessed bedroom falls, with two thirds of homes cutting scheduled night checks (council-announced pilot with vendor involvement, not peer reviewed). — [Blackmore Vale](https://blackmorevale.net/?p=89596); [Ally Cares (vendor)](https://www.allycares.com/ally-reducing-falls-in-care-homes/)
- A 2025 falls-technology roundtable (Health Innovation Network) described the care-home evidence as mostly anecdotal because pilots are recent. — [Health Innovation Network roundtable report](https://healthinnovationnetwork.com/wp-content/uploads/2025/09/Exploring-the-use-of-falls-technology-roundtable-report.pdf)
- Video AI is being used to measure falls in an NIH-funded care-home lighting trial, described as privacy-preserving (protocol, no results). — [ClinicalTrials.gov NCT05973448](https://clinicaltrials.gov/study/NCT05973448)
- A UNSW thesis proposed PIR plus furniture load sensors for night falls specifically to avoid privacy concerns of video/acoustic systems; three subjects, no real falls recorded. — [UNSW thesis](https://unsworks.unsw.edu.au/fapi/datastream/unsworks:11795/SOURCE01?view=true)

Pendant/call alarms at home
- In the over-90 cohort, call alarms were widely available but were not used in most falls that led to a long lie. — [BMJ 2008 via PMC](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2590903/)

Shelters and refuges
- NNEDV (US, 2023) guidance argues against interior video in domestic-violence shelters: "no existing evidence" that interior video surveillance reduces safety incidents; exterior cameras also raise confidentiality concerns and may deter some survivors from seeking help. Reasons programs give for interior cameras are rule enforcement and dispute mediation, not medical safety. — [NNEDV, Video Cameras in Shelter, 2023](https://www.techsafety.org/s/NNEDV_Video-Cameras-in-Shelter_2023.pdf)
- Dubbo (Australia, c. 2014) refuge installed common-area cameras; a staff member objected that residents were "coming from being watched by their husbands all the time". — [Daily Liberal](https://www.dailyliberal.com.au/story/2966965/dubbo-womens-refuge-using-cameras-to-stream-live-footage-to-staff/)

Schools
- Vape detectors are being installed in school bathrooms, in some districts paid for from the $1.7 billion Juul settlement; NYCLU objects that students should not be continuously "spied on"; some models also listen for sounds of fights (NPR, 12 Sept 2024). — [NPR](https://www.npr.org/2024/09/12/nx-s1-5090006/vape-detectors-schools-ecigarettes-juul)

Walk-in freezers
- Reliance is on mechanical inside-release hardware, which failed in the Atlanta and Ontario cases; AP reported experts consider the deaths preventable but that a freezer-specific federal rule is unlikely. — [SCMP/AP](https://amp.scmp.com/news/world/united-states-canada/article/2041607/they-suffered-nightmarish-deaths-trapped-giant); [WorkSafeNB](https://worksafenb.ca/hazard-alerts/en/frozen-mushroom-cap-handle-traps-worker-inside-freezer.html)

### Inferences
- The same failure recurs across psychiatric wards and jails: the record of the check is produced by the person whose performance it measures, and second-generation electronic tools (badge scans, office monitors) move the weak point rather than remove it.
- Every incumbent sensing product found (Oxevision, XK300 radar, Brave, Lifesaver Alert, bed alarms, acoustic monitors) is installed inside the monitored room. None was described as operating from outside the room.
- Camera systems fail on three separate grounds in the record: consent/legality, weak evidence of benefit, and operational fragility (network dependence, muted alerts, substitution for human contact). A non-optical sensor addresses only part of the first.

### Gaps
- Costs: no unit or per-room prices were found for Oxevision, XK300, Brave Sensor, Lifesaver Alert, acoustic monitoring or electronic rounds systems. "Millions" for one NHS trust is the only cost indication.
- I did not confirm the sensing modality inside the Brave Sensor or its pricing from a primary source.
- No independent evaluation or civil-liberties critique of in-cell radar was found; absence may reflect search limits.
- No peer-reviewed evaluation of bathroom overdose sensors in shelters was found; evidence is pilots, press and developer data.
- No data on students avoiding restrooms, or on delayed discovery of medical emergencies in school restrooms.
- Pressure mats, PIR, door contacts and pull cords: no source with documented failure rates was reached.

## 3. Which needs can be met by motion, door-crossing direction, dwell time, small counts or coarse zone alone, without detecting a motionless person directly?

### Takeaway
Several of the best-evidenced needs reduce to "entered and has not exited" plus "no motion since", which is exactly the logic already used by the bathroom overdose detectors and is the datum that was missing in the Elise Sebastian case. Needs that depend on confirming life signs (in-cell medical collapse while lying on a bunk, sleeping patients) cannot be met this way.

### Cited Findings
- The Lifesaver Alert design uses only door-lock state and absence of motion for 2 min 45 s; it does not sense breathing. — [WBUR, 16 Jan 2024](https://www.wbur.org/hereandnow/2024/01/16/overdose-proof-bathrooms)
- In the Elise Sebastian case the operative facts were a timestamped entry into a bedroom alone (18:10) and continuous presence there for about 19 minutes, against a rule that she must be under constant eyesight observation when in her bedroom. — [Regulation 28 report 2026-0078](https://www.judiciary.uk/wp-content/uploads/2026/02/Elise-Sebastian-Prevention-of-future-deaths-report-2026-0078_Published.pdf)
- Paul Perrott: the failure was not noticing he was missing. — [Paul Perrott PFD report](https://www.judiciary.uk/wp-content/uploads/2023/12/Paul-Perrott-Prevention-of-future-deaths-report-2023-0522_Published.pdf)
- Atlanta freezer death: entry time was known only afterwards from video; nobody acted on 13 hours of non-exit. — [ISHN](https://www.ishn.com/articles/104992-worker-freezes-to-death-in-atlanta-hotel)
- Long lies: 30% of fallers aged over 90 lay on the floor for an hour or more, usually alone, usually without using the alarm. — [BMJ 2008 via PMC](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2590903/)
- In-cell products are sold on heart-rate and respiration sensing. — [Corrections1](https://www.corrections1.com/correctional-healthcare/inmate-health-monitoring-advance-helps-stop-emergencies-faster)
- WiFi sensing research claims over 90% accuracy for estimating participant number, density, walking speed and direction indoors (2017 SenSys paper, lab/controlled conditions). — [Rutgers WINLAB paper](https://www.winlab.rutgers.edu/~yychen/papers/WiFi-Enabled%20Smart%20Human%20Dynamics%20Monitoring.pdf)

### Inferences
Mapping of needs to the stated ESP32 capability (my analysis):

| Need | Achievable with crossings + motion + dwell? | Notes |
|---|---|---|
| Single-occupancy bathroom: occupied and no motion for N minutes | Yes | Occupancy state comes from the in/out crossing count, stillness from absence of motion. A person sitting quietly produces the same signal as an overdose, so false alarms are inherent; the Boston system accepts this at 2 min 45 s. |
| Psychiatric bedroom/bathroom: "patient X entered alone at T and has been inside N minutes" | Yes for the event; no for identity | Identity must come from room assignment. Does not tell staff what the patient is doing. |
| Psychiatric/custody: independent timestamp that somebody was at the door at check time | Partly | Corridor-side motion at the door at T is evidence consistent with a check; it cannot prove the person looked in, nor who it was. |
| "More than one person inside" (bathroom, bedroom) | Plausibly, for counts of 1 vs 2+ | Depends on crossing-count reliability; tailgating through a door is the hard case. |
| Walk-in freezer/cold store/plant room: one in, none out after N minutes | Yes | Door-crossing with direction is sufficient; no need to sense inside a metal box. |
| Home: no crossings/motion for many hours; night bathroom trip without return | Yes | Hour-scale thresholds tolerate noisy sensing. |
| Fall detection as such | Not claimed | Only the consequence (no motion after entry) is detectable. |
| Collapse of a person already lying still (sleeping patient, detainee on bunk) | No | Requires vital-sign sensing; this is the radar/camera niche. |

- The "occupied" state is derived from counting crossings, so a single missed exit produces a false "still inside" alarm and a single missed entry produces a miss. For life-safety use the miss case matters most; any proposal must report crossing miss rate, not just accuracy.
- Hour-scale needs (freezer, long lie, supportive housing welfare) are far more forgiving of sensing error than the 2-3 minute overdose and ligature windows.

### Gaps
- No published crossing-direction or small-count accuracy figures for ESP32-class CSI through a wall in a real ward, bathroom or cell were found in this pass; the 90% figure above is from a 2017 lab-style study on different hardware.
- No source quantifies how often a quiet but well person triggers a no-motion alarm in a bathroom.

## 4. Where would an outside-the-room, optics-free sensor with a tamper-evident event log be specifically valuable?

### Takeaway
The clearest fit is contested observation and welfare-check records: coroners and auditors repeatedly find that logs were falsified and that the only independent timing evidence came from cameras, which are themselves under challenge. An outside-room placement also sidesteps anti-ligature constraints on in-room hardware and survives without ward WiFi, which is what failed on the ward where Elise Sebastian died.

### Cited Findings
- The coroner found falsification "was not identified by the Trust post-death investigation despite the availability of timings from Oxevision imaging"; it emerged only under inquest scrutiny four years later. Independent timing data existed but was not used, and was derived from bedroom video. — [Regulation 28 report 2026-0078](https://www.judiciary.uk/wp-content/uploads/2026/02/Elise-Sebastian-Prevention-of-future-deaths-report-2026-0078_Published.pdf)
- The camera system on that ward was not working properly because of WiFi coverage problems, and incident forms about the faults were not filed. — [Regulation 28 report 2026-0078](https://www.judiciary.uk/wp-content/uploads/2026/02/Elise-Sebastian-Prevention-of-future-deaths-report-2026-0078_Published.pdf)
- Morgan-Rose Hart: it took CCTV review to show 2 h 14 min without observations; the Trust's own CCTV scrutiny was insufficient. — [PFD report 2023-0540](https://www.judiciary.uk/wp-content/uploads/2023/12/Morgan-Rose-Hart-Prevention-of-future-deaths-report-2023-0540_Published.pdf)
- Mahamoud Ali: 11 further fatal incidents with possibly fabricated records were found only on later investigation. — [PFD report 2024-0379](https://www.judiciary.uk/wp-content/uploads/2024/07/Mahamoud-Ali-Prevention-of-Future-Death-Report-2024-0379.pdf)
- Jails: electronic logs were falsified (Ohio), scanned without looking (Tennessee allegation, 2026), lost to computer failure with the officer unidentifiable (Sonoma), and hidden for nearly three years (Indiana); DOJ OIG criticised log-form and retention rules. — [Corrections1](https://www.corrections1.com/staff-misconduct/articles/report-says-log-of-ohio-inmate-suicide-falsified-vncGyCEek4jkWs2n/); [WVLT, 9 Sept 2026](https://www.wvlt.tv/2026/09/09/jailers-falsified-logs-former-knox-county-deputy-died-alcohol-withdrawal-drunk-tank-lawsuit-says/); [Sonoma grand jury](https://sonoma.courts.ca.gov/system/files/2review.pdf); [WTHR](https://wthr.com/article/news/investigations/13-investigates/jail-guards-charge-former-gymnastics-coach-falsified-records-death-investigation/531-18b9f817-fe8a-411d-a83f-6f5c16633714); [GovExec](https://govexec.com/oversight/2024/02/federal-prison-employees-falsified-logs-case-where-inmate-committed-suicide-ig-says/394345)
- Anti-ligature regulation: Joint Commission NPSG 15.01.01 requires an environmental risk assessment for features usable in a suicide attempt; in 2017 CMS directed surveyors to cite all potential ligature risks regardless of size, with correction required within 45 days in psychiatric areas (trade-press account; later re-evaluated). — [Health Facilities Management](https://hfmmagazine.com/node/698986); [Healthcare Facilities Today](https://healthcarefacilitiestoday.com/posts/Strategies-and-Tactics-to-Target-Ligature-Risks--29644)
- About half of inpatient suicides occur in bathrooms, where cameras are least acceptable. — [AHA reprint, Dec 2018](https://www.aha.org/system/files/2019-01/2018-dec-hfm-ligature-risk.pdf)
- PHSO criticised a trust for failing to keep sufficient records of how the monitoring system was used on a patient. — [Novara Media, 23 Jun 2026](https://novaramedia.com/2026/06/23/creepy-bedroom-surveillance-tech-a-clear-legal-risk-for-nhs-trusts/)

### Inferences
- A signed, append-only event log held on a local device answers three documented weaknesses at once: records authored by the person being audited (psychiatric and jail cases), records lost or unattributable after system failure (Sonoma), and weak retention rules (DOJ OIG). This is the part of the student's stack that no incumbent in my sources was described as offering.
- Outside-room placement means no new fixture inside a ligature-assessed room and no device a patient can reach, cover or damage; this is an engineering inference from the anti-ligature rules, not a claim made by any regulator.
- Local storage on a battery-capable device avoids the network dependency that disabled the camera system in the Elise Sebastian case.
- The log's evidential value is limited: it can show "motion at the doorway at 18:10 and none in the corridor at the door at 18:20", which would have contradicted the falsified sheet, but it cannot attribute events to named individuals. It corroborates or contradicts a record; it does not replace one.
- The same log can also protect the monitored person and staff: it gives a patient or family a verifiable record of when monitoring was active (the PHSO record-keeping failure), and can exonerate staff who did do their rounds.
- The freezer and lone-worker case gets less from tamper evidence but benefits from outside placement (the sensor stays at room temperature and outside the insulated enclosure).

### Gaps
- No regulator or coroner in my sources has called for non-optical or outside-room sensing by name; the fit is inferred.
- I found no legal analysis of whether a signed sensor log would be admissible or persuasive in an inquest or disciplinary process.
- I could not read the CQC brief guide to see whether it addresses non-camera sensors.
- The search snippet for a Freedom of Information request mentions NHS use of a "non-visual patient safety aid (NVPSA)"; I did not open it and do not know what the product is. — [WhatDoTheyKnow](https://www.whatdotheyknow.com/request/use_of_non_visual_patient_safety_44)

## 5. Has device-free WiFi or other RF sensing been proposed or trialled in each setting?

### Takeaway
RF sensing is already deployed as in-room radar in jails and as in-room sensors in overdose bathrooms, and WiFi CSI has been proposed and feasibility-tested for older adults at home. I found no WiFi-sensing study or product for psychiatric wards, custody, overdose bathrooms, refuges or lone-worker enclosures, and nothing placing the sensor outside the room as a design feature.

### Cited Findings
- Custody: UWB radar (Xandar Kardian XK300) in cells at a reported ~80 US facilities, plus Hong Kong, UK and Ireland, and a police watch-house trial in the ACT, Australia (trade press/vendor claims). — [Corrections1](https://www.corrections1.com/correctional-healthcare/inmate-health-monitoring-advance-helps-stop-emergencies-faster); [Correctional News, 2024](https://correctionalnews.com/2024/03/13/correctional-facilities-in-uk-and-ireland-deploying-new-radar-tech/); [ANZPAA](https://www.anzpaa.org.au/news-events/blog/watch-house-readiness-team-vital-signs-monitoring-technology)
- Overdose bathrooms: Brave Sensor and Lifesaver Alert are deployed in-room motion-based systems (see section 2). — [HR25 abstract](https://hr25.hri.global/abstract/959); [WBUR](https://www.wbur.org/hereandnow/2024/01/16/overdose-proof-bathrooms)
- Older adults at home: Emory/VCU feasibility protocol (JMIR Research Protocols, Nov 2024) for a device-free WiFi sensing system in low-income senior housing, with and without mild cognitive impairment; deployment began November 2022, recruitment July 2023; acceptability interviews planned; results expected summer 2025 (not found). Authors state the technology had been assessed mainly in controlled lab environments and that no prior study tested it for everyday functioning in a natural setting over time. — [JMIR Res Protoc 2024;13:e53447](https://pmc.ncbi.nlm.nih.gov/articles/PMC11599892)
- University of Twente PhD (Nikita Sharma, 2024) on unobtrusive sensing for people with cognitive impairment living alone: WiFi CSI is promising but its integration into older-adult care remains limited. — [University of Twente](https://www.utwente.nl/en/bms/events/2024/2/1345410/phd-defence-nikita-sharma-sensing-the-care-advancing-unobtrusive-sensing-solutions-to-support-informal-caregivers-of-older-adults-with-cognitive-impairment)
- A CSI-based elderly monitoring paper lists wandering, falls and sleep disturbance as target events. — [iJIM](https://online-journals.org/index.php/i-jim/article/view/36613)
- WiFi fall detection has a long lab literature (WiFall, 2017) and is still wrestling with cross-room generalisation in 2026. — [WiFall, arXiv 1712.03401](https://arxiv.org/pdf/1712.03401); [arXiv 2605.00869](https://arxiv.org/pdf/2605.00869)
- A 2026 James Dyson Award entry, "Wi-Fi Guardian", pitches WiFi sensing for bedrooms and bathrooms where cameras are prohibited (student project pitch, not evidence). — [James Dyson Award](https://authoring.jamesdysonaward.org/en-US/2026/project/wi-fi-guardian)
- A 2023 arXiv paper proposes WiFi CSI for device-free self-quarantine monitoring. — [arXiv 2306.01756](https://arxiv.org/abs/2306.01756v1)
- A targeted search for WiFi sensing in prisons, psychiatric wards or overdose monitoring returned only generic activity-recognition papers. — [IEEE 7875148](https://ieeexplore.ieee.org/document/7875148)

### Inferences
- Elder-care WiFi sensing is the crowded end of the field (lab literature since at least 2017, one real-world feasibility study, student competition entries). A student project there needs a narrower angle than "fall detection".
- Psychiatric observation audit, overdose bathrooms and lone-worker enclosures appear untouched by WiFi sensing in the literature I reached. "Appear" is the operative word: one negative search is weak evidence of absence.
- Where RF sensing is deployed (cells, bathrooms), it is in-room and sold on detecting stillness or vitals. Event logging with integrity guarantees is not a marketed feature in any source found.

### Gaps
- Commercial WiFi-sensing products for home/senior care (for example those built on router-chipset motion sensing) were not surfaced by my search, so I cannot characterise that market or its pricing from sources.
- Results of the Emory/VCU study were not found.
- No WiFi-sensing work was found for hospitals, schools, refuges, cold stores, data centres or religious spaces; these were not searched individually.
- 60 GHz/mmWave radar products for care homes and hospital rooms were not researched.

## 6. Which needs look both important and unserved? Ranked candidates and supporting evidence

### Takeaway
Ranked on evidence of harm, weakness of incumbents, fit to motion/crossing/dwell sensing, and ability to survive ethical objections, the two strongest candidates are (1) independent, optics-free corroboration of bedroom/bathroom entry and of observation rounds on mental health wards, and (2) "entered and not exited" lone-occupancy alarms for enclosed rooms such as single bathrooms and walk-in cold stores. The first has the strongest documentary evidence but the hardest ethics and access; the second is the most buildable and least contested.

### Cited Findings (evidence base per candidate; all sources as cited above)
- Candidate A, mental health ward entry events and observation audit: jury finding that falsified observations probably caused a 16-year-old's death, with entry-alone time known only from bedroom video — [Regulation 28 report 2026-0078](https://www.judiciary.uk/wp-content/uploads/2026/02/Elise-Sebastian-Prevention-of-future-deaths-report-2026-0078_Published.pdf); a pattern across at least five other coroner reports — [Mahamoud Ali](https://www.judiciary.uk/wp-content/uploads/2024/07/Mahamoud-Ali-Prevention-of-Future-Death-Report-2024-0379.pdf), [Morgan-Rose Hart](https://www.judiciary.uk/wp-content/uploads/2023/12/Morgan-Rose-Hart-Prevention-of-future-deaths-report-2023-0540_Published.pdf), [Paul Perrott](https://www.judiciary.uk/wp-content/uploads/2023/12/Paul-Perrott-Prevention-of-future-deaths-report-2023-0522_Published.pdf), [Anna Elliott](https://www.judiciary.uk/prevention-of-future-death-reports/anna-elliott-prevention-of-future-deaths-report/), [Edgware](https://gardencourtchambers.co.uk/coroner-orders-edgware-community-hospital-to-take-action-following-death-of-35-year-old-barnet-musician/); the camera alternative is contested by regulator guidance, an ombudsman decision and a systematic review — [NHS England](https://www.england.nhs.uk/long-read/principles-for-using-digital-technologies-in-mental-health-inpatient-treatment-and-care/), [CQC](https://www.cqc.org.uk/guidance-providers/nhs-trusts/brief-guides-inspection-teams/digital-contactless-patient-monitoring-technologies), [BMC Medicine](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11605989/).
- Candidate B, single-occupancy bathroom "occupied and still": a deployed precedent with a published threshold — [WBUR](https://www.wbur.org/hereandnow/2024/01/16/overdose-proof-bathrooms); concentration of deaths in SRO housing — [SF Standard](https://sfstandard.com/2022/04/20/overdose-deaths-at-sfs-city-funded-facilities-totalled-246-over-two-years/); only pilot-grade evaluation of incumbents — [HR25 abstract](https://hr25.hri.global/abstract/959); documented privacy concern — [Health Research BC](https://www.healthresearchbc.ca/award/surveillance-concerns-and-opportunities-using-technology-devices-overdose-detection/).
- Candidate C, lone worker in walk-in freezer/cold store: deaths and injuries with discovery after 3 to 13 hours; mechanical release hardware failed; no specific regulation expected — [ISHN](https://www.ishn.com/articles/104992-worker-freezes-to-death-in-atlanta-hotel), [WorkSafeNB](https://worksafenb.ca/hazard-alerts/en/frozen-mushroom-cap-handle-traps-worker-inside-freezer.html), [SCMP/AP](https://amp.scmp.com/news/world/united-states-canada/article/2041607/they-suffered-nightmarish-deaths-trapped-giant); general employer duty to monitor lone workers — [HSE INDG73](https://www.hse.gov.uk/PUBNS/indg73.htm).
- Candidate D, older adult alone at home (long lie, inactivity): strong epidemiology and documented non-use of alarms — [BMJ 2008](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2590903/); WiFi sensing already under study — [JMIR Res Protoc 2024](https://pmc.ncbi.nlm.nih.gov/articles/PMC11599892).
- Candidate E, custody cell-check integrity: extensive record of falsified and gamed logs — [GovExec/DOJ OIG](https://govexec.com/oversight/2024/02/federal-prison-employees-falsified-logs-case-where-inmate-committed-suicide-ig-says/394345), [WVLT 2026](https://www.wvlt.tv/2026/09/09/jailers-falsified-logs-former-knox-county-deputy-died-alcohol-withdrawal-drunk-tank-lawsuit-says/); incumbent radar sold on vitals — [Corrections1](https://www.corrections1.com/correctional-healthcare/inmate-health-monitoring-advance-helps-stop-emergencies-faster).
- Candidate F, care-home night toileting: anecdotal 50% night-toilet share at one home; incumbents (acoustic, video AI) have only pilot evidence — [SWNS](https://stories.swns.com/news/care-home-cuts-number-of-falls-with-luminous-loos-82969/), [HIN roundtable](https://healthinnovationnetwork.com/wp-content/uploads/2025/09/Exploring-the-use-of-falls-technology-roundtable-report.pdf).
- Candidate G, hospital bathroom/toileting falls: most falls unwitnessed and toileting-related; bed alarms ineffective — [REFINE](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC2753618/), [Fierce Healthcare](https://www.fiercehealthcare.com/healthcare/preventing-patient-falls-more-valuable-than-bed-alarms).
- Refuges: the leading US advocacy body says interior surveillance lacks evidence of benefit and that operators' reasons are rule enforcement — [NNEDV 2023](https://www.techsafety.org/s/NNEDV_Video-Cameras-in-Shelter_2023.pdf).

### Inferences

Ranking (my judgement; the ordering is an inference, the evidence is cited above):

1. Mental health inpatient wards: corridor-side, optics-free record of bedroom/bathroom entry and dwell, and of staff presence at the door at observation times.
   - For: strongest harm evidence in this review (multiple deaths, jury neglect finding, repeated falsification, current as of February 2026); the missing datum is an entry event the sensor can produce; cameras are the only current source of independent timing and are legally and ethically contested; outside-room placement fits anti-ligature rules; local signed log fits the audit gap and the network-failure history.
   - Against: Griffiths et al. and NHS England found no good evidence that any surveillance technology improves safety here, and that finding is not limited to cameras. Lived-experience objections are to being monitored and to technology displacing human contact, not only to optics; a through-wall sensor a patient cannot see could reasonably be judged more covert, not less. Consent must be sought and reviewed. The log audits staff, raising workforce-surveillance and blame-culture concerns when the root cause identified by the coroner was impossible workload (66 observations per hour). Access for a student is very hard; a simulated-ward or retrospective-design study is more realistic than deployment. Cannot identify who crossed.
   - Framing that might survive the objections: an accountability instrument about the service (were checks physically possible and done) rather than a behavioural monitor of the patient, with patient-visible status and patient/advocate access to the log. This framing is my suggestion and is untested.

2. Enclosed lone-occupancy rooms with "entered and not exited after N minutes" alarms: walk-in freezers and cold stores, plant rooms, and similar.
   - For: perfect fit to door-crossing with direction; hour-scale tolerance; mechanical safeguards demonstrably fail; consent is straightforward (workers and employer both benefit); no dignity conflict; no incumbent RF solution found; sensor sits outside the hostile environment. Easiest to prototype and evaluate honestly.
   - Against: evidence of need is case reports, not statistics; the population at risk may be small; cheap alternatives exist in principle (door contact plus timer), so the project must show what direction-aware counting adds (for example distinguishing "door opened" from "person went in and did not come out", and multi-person entries).

3. Single-occupancy bathrooms in shelters, drop-in centres and supportive housing: occupied-and-still alarm from outside the room.
   - For: documented deaths, a deployed precedent that validates the exact logic, pilot-level evidence of acceptability, incumbents require in-room installation and have no rigorous evaluation; outside-room, no-optics placement may reduce the privacy concern flagged by Health Research BC.
   - Against: not new in concept (Brave, Lifesaver Alert); 2-3 minute window with life-safety miss cost is demanding for hobby-grade sensing; false alarms from still but well occupants; needs a staffed response to be of any use; service-user consent and trust are essential; a clinician who uses the incumbent calls even that "a desperate, terrible solution".

4. Older adults living alone: inactivity and night bathroom non-return alerts.
   - For: best epidemiology; alarms demonstrably unused; ethical position is good when the resident chooses it.
   - Against: least novel; WiFi sensing already studied here; competing consumer products likely exist (not verified).

5. Custody cell-check integrity.
   - For: large documented problem; tamper-evident log directly relevant.
   - Against: the key failure (scanning without looking) is not something motion sensing can verify; incumbents offer vitals; heavy ethical load in a coercive setting; inaccessible to a student.

6. Care-home and hospital toileting trips.
   - For: plausible fit ("left bed zone, entered bathroom, not back in N minutes").
   - Against: evidence of need here is thin or anecdotal in what I found; alarm fatigue is the documented failure of the incumbent and a new alerting sensor risks adding to it.

Not supported as a need: interior monitoring of domestic-violence refuges. The advocacy evidence points against monitoring residents at all, so a "camera-free" sensor does not answer the objection.

Cross-cutting points for the report writer:
- The genuinely new element across candidates is the combination of outside-the-room placement and a signed local event log, not WiFi motion sensing itself.
- Any life-safety claim must be framed as supplementary. Both the CQC (reliance on a switched-off system) and the ACT police trial ("isn't replacing existing checks") show that substitution for human checks is the known failure mode.
- Through-wall capability is ethically double-edged: it is what makes outside placement possible and also what makes covert monitoring possible. A positive use case needs visible indication, consent and a log the monitored person can inspect.

### Gaps
- The ranking rests on uneven evidence: candidate A on primary coroner documents, candidates B-G largely on press, pilot abstracts and search-result summaries.
- No interviews, surveys or published statements were found in which clinicians, patients, shelter staff or safety officers ask for a non-optical, outside-room sensor; demand for that specific solution is inferred from documented problems, not evidenced directly.
- No cost comparison is possible because incumbent prices were not found.
- Settings not assessed for ranking due to lack of sources: schools, isolation rooms, clean rooms, data centres/two-person rule, confined spaces, epilepsy/diabetes at home, post-discharge monitoring, tenants and survivors at home, and religious or gender-segregated spaces.
- Stop Oxevision's own published position and any 2026 statements from Mind, Rethink or the Lampard Inquiry were not read directly; patient-advocate views are represented here through the CQC snippet, the PHSO case as reported, and the systematic review.
