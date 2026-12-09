# Verification and attestation needs: where a camera-free, signed presence log could serve

Notes compiled 13 October 2026. Scope: indoor situations where someone must show to someone else that a person was or was not present, that a visit or check happened, or that a space was occupied or empty.

Method caveat for the report writer: every finding below comes from web-search result extracts read on 13 October 2026. I did not open the primary documents in full, so wording given as a quotation is as relayed by the search tool and should be checked against the source before it is quoted in a final report. Vendor and advocacy sources are labelled. Where a search returned nothing, that is recorded as a gap, and the search terms are listed in the last section.

## 1. For each area: who must prove what to whom, how often, with what consequences, and what counts as acceptable evidence?

### Takeaway
The rules split into two kinds. Some require identity plus presence (US Electronic Visit Verification, exam proctoring, curfews, confined-space permits), and some require only that an event or state occurred (a welfare check was made at the stated interval, a home was not left empty beyond 30 or 60 days, a lab worker was not alone, a building was at typical occupancy). Only the second kind can be met by an anonymous record on its own.

### Cited Findings

Home and community care (United States, EVV)
- Section 12006 of the 21st Century Cures Act requires six data elements per visit: the service performed, the person receiving it, the date, the location, the person providing it, and the start and end times. Two of the six are identities. (State and HHS guidance, various dates 2020 to 2024.) — [HHS EVV certification guidance](https://www.hhs.gov/guidance/sites/default/files/hhs-guidance-documents/01%2520evv%2520certification%25201.0%2520guidance.pdf); [NJ Division of Developmental Disabilities](https://www.nj.gov/humanservices/ddd/providers/visit-verification/index.shtml); [Pennsylvania ODP EVV guidance v3.0](https://paproviders.org/wp-content/uploads/2024/08/ODP-EVV-Guidance_Version-3.0-Final.pdf)
- The statute ties a reduction in federal funding to implementation for personal care services by 1 January 2020 and home health services by 1 January 2023, subject to good-faith extensions. — [HHS EVV certification guidance](https://www.hhs.gov/guidance/sites/default/files/hhs-guidance-documents/01%2520evv%2520certification%25201.0%2520guidance.pdf)
- Three capture methods are described as federally acceptable in a 2021 California presentation: landline interactive voice response, a mobile app using GPS, and a fixed in-home device that generates unique codes at check-in and check-out. Location need only be captured at check-in and check-out, with no continuous tracking. — [California DDS stakeholder presentation, June 2021](https://www.dds.ca.gov/wp-content/uploads/2021/07/EVV_Stakeholder_Presentation_06222021.pdf)
- CMS stated in August 2019 that web-based timesheets alone do not give the state auditable confirmation of the data. The same bulletin says EVV does not apply when caregiver and beneficiary live together, and excludes congregate residential settings with 24-hour service. — [CMS informational bulletin, 8 August 2019](https://Medicaid.gov/federal-policy-guidance/downloads/cib080819-2.pdf); [NASDDDS summary](https://www.nasddds.org/?p=6534)
- Consequences of error: in 2026 the HHS Office of Inspector General recommended that Colorado refund USD 8.0 million and set aside an estimated USD 45.7 million for CMS review, after finding the state did not verify that all personal care visits were recorded in EVV (160 sampled claims). — [HHS OIG, Colorado report, 2026](https://oig.hhs.gov/reports/all/2026/colorado-could-improve-its-electronic-visit-verification-system-and-claimed-federal-medicaid-reimbursement-for-millions-of-dollars-in-personal-care-services-that-did-not-comply-with-federal-and-state-requirements/)
- A 2024 OIG report on Kansas found missing EVV data and manual entries, and restates the rationale that EVV addresses weaknesses contributing to improper payments, questionable care quality and fraud. — [HHS OIG, Kansas report, 2024](https://oig.hhs.gov/reports/all/2024/kansass-implemented-electronic-visit-verification-system-could-be-improved)

Home care (United Kingdom)
- Councils use electronic call monitoring, in which workers log arrival and departure (often by dialling a number from the client's phone), to check start time and duration. A Local Government Ombudsman decision on Warrington Council describes these records being used to judge whether calls started on time and lasted as planned. — [Corporate Watch](https://corporatewatch.org/?p=4606); [LGO decision 20 000 461](https://www.lgo.org.uk/decisions/adult-care-services/charging/20-000-461?chapter=2)
- NICE guidance (2015) says visits under 30 minutes should happen only where dignity and safety are not compromised. East Sussex decided in 2020 to commission a 30-minute minimum. — [Care Industry News, 2016](https://www.careindustrynews.co.uk/2016/01/15-minute-calls-is-a-result-of-underfunding-of-care-by-government-and-councils/); [East Sussex covering report](https://democracy.eastsussex.gov.uk/documents/s29730/Covering report.pdf)

Scheduled welfare and observation checks (custody, mental health wards, care homes)
- Staff must record that each person was checked at a fixed interval, commonly every 15 minutes, sometimes hourly. The record is later relied on by coroners, inspectors and prosecutors. Examples of consequence: a former HMP Lincoln officer was sentenced (suspended sentence, misconduct in public office) after CCTV showed 15 of 48 required checks were made while all were recorded. — [Security Matters](https://securitymattersmagazine.com/former-prison-officer-sentenced-for-falsifying-records-of-welfare-checks); [CPS](https://www.cps.gov.uk/node/22187)
- In care homes, a 2023 coroner's Prevention of Future Deaths report (Eileen Walsh) records an internal finding that a staff member edited and partly falsified records, and that care staff were able to edit entries. — [Judiciary UK, PFD report 2023-0278](https://www.judiciary.uk/prevention-of-future-death-reports/eileen-walsh-prevention-of-future-deaths-report/)

Remote examination proctoring
- The proving party is the student, to the institution, per exam. In Ogletree v. Cleveland State University (N.D. Ohio, August 2022) the student had to scan his bedroom by webcam before a remote test; the scan lasted under a minute and was retained by a vendor. — [Higher Ed Dive](https://www.highereddive.com/news/test-proctoring-room-scans-violated-college-students-privacy-judge-rules/630340/); [Reason, 26 August 2022](https://reason.com/2022/08/26/anti-cheating-room-scans-during-online-tests-are-unconstitutional-rules-ohio-district-court/)

Insurance: unoccupancy
- UK home policies typically treat a home as unoccupied after more than 30 consecutive days (some 60) without the insured or an authorised person living there. One wording requires overnight occupation; another requires that the home be lived in and contain essentials for normal living. The Financial Ombudsman Service decides on the balance of probabilities. — [FOS DRN-5174208](https://www.financial-ombudsman.org.uk/decision/DRN-5174208.pdf); [FOS DRN-4790362](https://financial-ombudsman.org.uk/decision/DRN-4790362.pdf); [FOS DRN-5681782](https://www.financial-ombudsman.org.uk/decision/DRN-5681782.pdf)
- Evidence actually used in those disputes: travel documents, utility usage, and accounts of visits. One insurer relied on low utility usage; one policyholder argued a single daytime visit broke the 30-day run. — [FOS DRN-4414237](https://financial-ombudsman.org.uk/decision/DRN-4414237.pdf); [FOS DRN-4177276](https://www.financial-ombudsman.org.uk/decision/DRN-4177276.pdf)

Landlord entry
- California requires written notice stating date, approximate time and purpose; 24 hours is presumed reasonable. Tenants are advised to gather dated photos or video, a written timeline and witness statements. (Law-firm and guide sources, not the statute itself.) — [iPropertyManagement](https://ipropertymanagement.com/laws/california-landlord-entry-rights); [Tobener Law](https://tobenerlaw.com/landlords-prohibited-from-entering-without-notice)

Building energy and certification
- LEED requires at least one annualised full-time-equivalent occupant to use the rating system in full, and "typical physical occupancy" over the performance period. ENERGY STAR minimum occupancy is given as 50% for offices, 55% for hotels and 75% for multifamily, with occupancy defined as the share of floor area occupied and operational. (LEEDuser summaries, version-specific.) — [LEEDuser MPR5](https://www.buildinggreen.com/credit/CI-2009/MPR5); [LEEDuser pilot credit EApc107](https://leeduser.buildinggreen.com/credit/Pilot-Credits/EApc107)
- Under IPMVP Option C, occupancy can be a term in the baseline model; practitioners test residuals against "relative occupancy" and add it if significant. — [EVO M&V Focus, October 2019](https://evo-world.org/en/news-media/m-v-focus/868-m-v-focus-issue-5/1167-modeling-relative-occupancy)
- A Portfolio Manager guide recommends documenting staff walkthroughs that confirm occupancy patterns, to support later data verification. — [AOBA return-to-office guidance, 2025](https://assets.noviams.com/novi-file-uploads/aoba/RTO_Assistance_-_25-05-26.pdf)

Regulated practice: lone working, confined spaces
- University policies make a buddy arrangement the main control for out-of-hours lab work. UCL requires a nearby buddy for higher-risk work (an adjacent room is acceptable). Manchester physics uses a remote buddy with contact every 30 to 60 minutes and escalation to security. Cambridge physics requires sign-in and sign-out on a building occupancy register. — [UCL EEE](https://intranet.ee.ucl.ac.uk/safety/building-access-and-out-of-hours-working/out-of-hours-lone-working); [Manchester physics risk assessment](https://www.staffnet.manchester.ac.uk/media/eps/chemistry-intranet/physics/Physics-Out-of-hours-and-lone-working.docx); [Cambridge physics](https://www.phy.cam.ac.uk/node/575); [Trinity College Dublin MMBE](https://tcd.ie/mecheng/safety/mmbe-lone-and-out-of-hours-working)
- OSHA 1910.146 defines an attendant as a person stationed outside a permit space who monitors authorised entrants. Entry logs record named entrants, times and atmospheric readings. — [APSU copy of the regulation](https://www.apsu.edu:443/physical-plant/confinedspace.pdf)

Justice
- Radio-frequency curfew tags pair a worn tag with a fixed home unit that alerts the contractor when the tag is out of range during curfew hours. — [The Register, 2013](https://www.theregister.com/2013/09/06/offender_tagging/)

### Inferences
- EVV's location element can already be met by a fixed in-home device, so GPS is a state design choice and not a federal requirement. That leaves room for a fixed, non-GPS device in the home, but any such device still has to be bound to the two named individuals and the service type.
- Welfare-check rules, unoccupancy clauses, lone-working rules and occupancy thresholds are state-of-the-world requirements. The identity of the person is either irrelevant or already known from a rota.
- Frequency differs by orders of magnitude: 96 checks per person per day for 15-minute observations, one to several visits per day in home care, one assertion per claim in insurance. High-frequency, low-content checks are where an automatic log saves most labour.

### Gaps
- I did not retrieve the statutory text of section 12006 or current (2025 to 2026) CMS guidance; the six elements are as paraphrased by state agencies.
- No utility demand-response tariff or programme manual stating what occupancy evidence an auditor accepts was found.
- No short-term-rental ordinance text on occupancy limits was retrieved.
- No clean-room (ISO 14644) occupancy-limit rule and no two-person-rule regulation text was retrieved.
- Nothing was found on supervised child contact verification.

## 2. What are the documented problems with current methods?

### Takeaway
The best-documented failures are falsified paper or self-reported logs of checks (several ending in deaths and criminal convictions), and the surveillance burden of GPS and webcam verification on disabled people, care workers and students. Token-based methods (NFC tags, codes) are cheap but prove only that a token was touched.

### Cited Findings

EVV: privacy, autonomy and burden
- Data & Society (Mateescu, November 2021), from interviews including twenty workers and service recipients, found that EVV apps track workers' location and activities, indirectly track clients, and create what the report calls ambient criminalization, and that states built in more invasive features than the law's "minimally burdensome" standard required. — [Data & Society](https://datasociety.net/library/electronic-visit-verification-the-weight-of-surveillance-and-the-fracturing-of-care/)
- The Disability Rights Education and Defense Fund names geo-tracking as an infringement of privacy and says home-based check-in conflicts with consumer-directed services delivered at school, work and in the community. (Advocacy statement.) — [DREDF](https://dredf.org/?p=17278)
- The National Council on Independent Living opposes EVV as discriminatory and as presuming disabled people stay at home. (Advocacy position.) — [NCIL](https://advocacymonitor.com/ncil-position-opposing-electronic-visit-verification/)
- The Consortium for Citizens with Disabilities asked CMS to direct states away from GPS and from devices with cameras or microphones. (As relayed in a 2018 advocacy resource.) — [GCDD 2018 EVV resource](https://Gcdd.org/images/Blogs/2018/2018_EVV_Resource.pdf)
- A bill by Rep. Diana DeGette to bar GPS and biometrics in EVV was opposed by Medicaid directors and industry groups, who argued removal would be costly. (Trade press, May 2022.) — [Home Health Care News](https://homehealthcarenews.com/2022/05/why-eliminating-gps-from-evv-could-cost-millions-force-massive-step-backward/)

EVV: fraud persists, and the scale of fraud is contested
- Texas OIG lists common EVV abuses: clocking in with no service delivered, overlapping shifts across agencies, and clock-ins after a client's death. — [Texas HHS OIG](https://oig.hhs.texas.gov/fraud-prevention-personal-care-attendants)
- A 2017 presentation hosted by ADvancing States reported about 19 in 10,000 personal care workers investigated for fraud, around USD 17.60 of fraud per worker, and characterised this as limited. (Old, low-end figure.) — [ADvancing States, 2017](https://advancingstates.org/sites/default/files/ESSEX%20430%20SESSION-Fraud%20in%20Self%20Direction_8.29.17.pdf)

UK home care: visit length
- Freedom of information data from 31 councils analysed by Corporate Watch found 7% of visits were shorter than 15 minutes, and that councils often use call monitoring to cut costs. UNISON reported in 2016 that 74% of English councils still commissioned visits of 15 minutes or less. (Campaigning sources; mostly 2012 to 2020.) — [Corporate Watch](https://corporatewatch.org/?p=4606); [Care Industry News, 2016](https://www.careindustrynews.co.uk/2016/01/15-minute-calls-is-a-result-of-underfunding-of-care-by-government-and-councils/)

Falsified welfare and observation checks
- Cork Prison: the Inspector of Prisons compared CCTV with records stating 15-minute checks and found six gaps longer than 15 minutes, one of one hour 42 minutes, and called the records misleading. — [Irish Examiner](https://www.irishexaminer.com/breakingnews/ireland/concernoverprison-death-records-860463.html)
- Metropolitan Correctional Center, New York, 2019: two officers were charged with failing to make mandated checks and falsifying forms on the night Jeffrey Epstein died (indictment allegations). — [DOJ OIG via oversight.gov, November 2019](https://www.oversight.gov/sites/default/files/documents/reports/2019-11/2019-11-19A.pdf)
- Bexar County Jail, Texas: after a death, an affidavit described false entries in hourly cell-check logs. — [KENS5](https://kens5.com/article/news/court-documents-arrested-jail-deputy-falsified-log-entries-of-inmate-checkups/273-cbb274b8-2ad2-4a91-b092-3a63aa86822d)
- A mental health ward inquest heard that police found 19 signed observation entries not supported by CCTV on the night a patient died. — [Patient Safety Learning hub](https://www.pslhub.org/news/staff-falsified-records-night-man-died-inquest-hears-r4090/)
- A California union said staff in a mental health crisis unit were instructed to certify 12 to 15-minute checks they had not made (union's account). — [KION](https://kion546.com/?p=39384)
- West Sussex care home: a resident with Alzheimer's left overnight while records showed her in bed; two people received police cautions. — [Sussex Express](https://www.sussexexpress.co.uk/news/people/the-fact-it-had-been-covered-up-overnight-is-inexcusable-3356335)
- In nearly all of these, the falsification was exposed by CCTV, which is itself the intrusive method.

Night checks disturb the people they protect
- A Dorset and BCP council pilot of acoustic monitoring in six care homes reported fewer falls; a later account says two thirds of homes reduced scheduled night checks and half reported better resident sleep. Provider-reported figures include 80% to 90% fewer room entries. (Pilot and vendor-supplied figures, no control group found.) — [Dorset Council](https://www.dorsetcouncil.gov.uk/news/acoustic-monitoring-in-care-homes-pilot-shows-reduction-in-number-of-resident-falls); [Care England](https://www.careengland.org.uk/modernising-night-time-care/)

Proctoring
- Ogletree: the court held the room scan an unreasonable search under the Fourth Amendment, noted the university had not shown room scans were effective, and pointed to alternatives. Commentary says the holding reaches public institutions only. — [Inside Higher Ed](https://www.insidehighered.com/node/19533); [Reason](https://reason.com/2022/08/26/anti-cheating-room-scans-during-online-tests-are-unconstitutional-rules-ohio-district-court/)
- Appeal status is unresolved in my sources: Sixth Circuit dockets 22-3795, 23-3043 and 23-3081 show briefing held in abeyance in February 2023 after a suggestion of death was filed. — [Justia docket 23-3081](https://dockets.justia.com/docket/circuit-courts/ca6/23-3081)
- Bias complaints: a student researcher reported Proctorio's face detection failing on Black faces more than half the time (Motherboard, as relayed); a bar candidate could not pass ExamSoft's face check; Robin Pocornie filed a discrimination complaint at VU Amsterdam; six US senators wrote to ExamSoft, ProctorU and Proctorio. — [AI Incident Database](https://incidentdatabase.ai/reports/1505); [Christian Science Monitor, November 2020](https://www.csmonitor.com/layout/set/amphtml/Technology/2020/1117/Online-exams-raise-concerns-of-racial-bias-in-facial-recognition); [Erasmus Magazine](https://www.erasmusmagazine.nl/en/?p=148073); [The EDU Ledger](https://www.theeduledger.com/covid-19/article/15108361/senators-scrutinize-virtual-proctoring-companies-after-students-report-equity-concerns)

Guard tours and tokens
- A guard-tour vendor reports a client whose guards removed checkpoint tags and scanned them all from the guardhouse. Tag cloning is listed as a known weakness; vendors answer with cryptographic tags or GPS cross-checks. (All vendor sources.) — [TimeTec](https://timeteccloud.com/news/?p=178); [Parim](https://parim.co/blog/what-guard-tour-systems-suit-your-security-company-the-best); [Trackforce](https://www.trackforce.com/resources/blog-articles/what-is-checkpoint-verification-nfc-vs-qr-vs-gps-compared/)

Remote work
- Wells Fargo dismissed more than a dozen staff in 2024 for simulated keyboard activity, per a FINRA filing. A Harvard Business Review study relayed by AFP found monitored employees more likely to take unapproved breaks and work slowly. — [AFP via Gulf News, June 2024](https://gulfnews.com/world/americas/mouse-shakers-power-naps-corporate-america-fights-keyboard-fraud-1.1718770492871)

Curfew tagging
- Ross Anderson's review of logs in a UK case described many false alarms, some unexplained, and over-reliance on contractors to investigate breaches. 2017 tests indicated more than 100 faulty straps that could trigger false tamper alerts. A 2013 AP investigation found US agencies overwhelmed by alerts. — [Light Blue Touchpaper](https://www.lightbluetouchpaper.org/?p=5570); [Telegraph via PressReader, March 2017](https://www.pressreader.com/uk/the-daily-telegraph/20170329/281569470563538); [AP via MPR News, July 2013](https://www.mprnews.org/story/2013/07/28/ap-impact-some-ankle-bracelet-alarms-go-unchecked)

Home rehabilitation adherence
- Self-report logbooks overstate adherence at the individual level: a 15-person Parkinson's study found a tendency to record prescribed and not actual exercise; an 11-person study found logs of 33.3 minutes against 29.5 recorded by the console (ICC 0.4). A scoping review found many cardiac rehabilitation studies rely on unvalidated self-report. — [University of Tasmania record](https://figshare.utas.edu.au/articles/journal_contribution/The_accuracy_of_self-report_logbooks_of_adherence_to_prescribed_home-based_exercise_in_Parkinson_s_disease/22994204); [PMC3722661](https://pmc.ncbi.nlm.nih.gov/articles/PMC3722661); [PubMed 40022234](https://pubmed.ncbi.nlm.nih.gov/40022234/)

Energy M&V
- An ACEEE paper describes using IPMVP non-routine event methods to detect and size COVID-era occupancy changes that distorted programme savings. EVO notes the hard case where occupancy was constant in the baseline, so not modelled, then changes sharply. — [ACEEE](https://www.aceee.org/wp-content/uploads/2026/10/help-covid-ate-my-program-savings.pdf); [EVO](https://evo-world.org/en/news-media/m-v-focus/868-m-v-focus-issue-5/1167-modeling-relative-occupancy)

### Inferences
- The common pattern in the check-falsification cases is a self-written record with no independent corroboration short of video. That is a gap an independent, non-imaging log of door or zone entries fits directly.
- EVV's documented harm comes mainly from tracking location outside the home and from tying payment to it. A fixed in-home record does not track anyone in the community, but it would reinforce the home-bound assumption that disability groups object to unless it is optional and one of several methods.
- Token methods fail because the token is separable from the place. A sensing-based record is harder to carry to the guardhouse, but it can be triggered by any moving body.

### Gaps
- No national improper-payment rate specific to personal care services was found, and no measured estimate of how much fraud EVV has prevented.
- No independent security research on cloning of guard-tour tags was found; only vendor statements.
- No peer-reviewed prevalence figure for falsified observation records was found. One newspaper column claimed records were misleading in over two thirds of Irish prison death investigations; treat as unverified. — [BreakingNews.ie](https://www.breakingnews.ie/views/intolerable-dishonesty-misleading-prison-records-860408.html)
- No source was found on nurses' or care workers' formal objections to badge tracking beyond a passing "Big Brother" remark in a vendor case study. — [RTInsights](https://www.rtinsights.com/locating_system_celebration_2871/)
- Litigation specifically about unoccupancy evidence beyond ombudsman decisions (court cases, US vacancy clauses) was not searched.

## 3. Would an anonymous, signed presence, occupancy or visit-duration record satisfy the requirement, or does the rule require identity?

### Takeaway
It satisfies the rule on its own only where the rule is about a state or an event (a check occurred, the home was lived in, the worker was not alone, the building was occupied). Where the rule names individuals (EVV, proctoring, curfew, confined-space permits), it can at most replace the location and duration part and must be paired with a separate identity step.

### Cited Findings
- EVV needs the identity of recipient and provider and the service type, so an anonymous record cannot be a complete EVV record. — [NJ DDD](https://www.nj.gov/humanservices/ddd/providers/visit-verification/index.shtml)
- A fixed in-home device is already an accepted way to evidence location and time at check-in and check-out. — [California DDS, June 2021](https://www.dds.ca.gov/wp-content/uploads/2021/07/EVV_Stakeholder_Presentation_06222021.pdf)
- EVV does not apply where caregiver and recipient live together, which is also the case where a two-person count would be meaningless. — [CMS bulletin, August 2019](https://Medicaid.gov/federal-policy-guidance/downloads/cib080819-2.pdf)
- Unoccupancy clauses turn on whether the home was lived in by the insured or an authorised person, in some wordings overnight. The ombudsman weighs indirect evidence such as utility usage on the balance of probabilities. — [FOS DRN-5174208](https://www.financial-ombudsman.org.uk/decision/DRN-5174208.pdf); [FOS DRN-4414237](https://financial-ombudsman.org.uk/decision/DRN-4414237.pdf)
- Observation-check rules concern whether the check was made at the interval; the cases above were decided on whether anyone approached the cell or room, established from CCTV. — [Security Matters](https://securitymattersmagazine.com/former-prison-officer-sentenced-for-falsifying-records-of-welfare-checks)
- Lone-working rules require that a second person be nearby or in contact, not a named person. — [UCL EEE](https://intranet.ee.ucl.ac.uk/safety/building-access-and-out-of-hours-working/out-of-hours-lone-working)
- Occupancy for LEED and ENERGY STAR is an aggregate (FTE count or share of floor area). — [LEEDuser](https://leeduser.buildinggreen.com/credit/Pilot-Credits/EApc107)
- Proctorio's stated position is that its software detects faces and does not recognise identities, which shows vendors already separate "a person is present" from "who". — [AI Incident Database](https://incidentdatabase.ai/reports/1505)
- Confined-space logs record named entrants and attendants. — [Oxmaint template, vendor](https://oxmaint.com/industries/steel-plant/steel-plant-confined-space-entry-log-attendant-checklist)

### Inferences
Assessment by area, applying the stated sensor limits (no detection of a motionless person, no identity, can be fooled by moving objects, key not in a secure element):

| Area | Does the rule need identity? | What an anonymous signed record can show | Verdict |
|---|---|---|---|
| EVV (US) | Yes, two identities plus service type | Location and duration; "a second person was in the home 10:02 to 10:47" | Partial. Needs a paired identity step such as a code or tap. Fails in multi-person households |
| UK home care visit length | Worker identity known from rota | Duration of a second person's presence | Good fit as a recipient-held corroborating record |
| Welfare and night checks | Staff identity known from rota | A doorway approach or entry at each interval | Good fit for "a check happened"; says nothing about quality |
| Unoccupancy (insurance) | Loosely ("you or an authorised person") | Daily pattern of entries and motion | Fits the standard of proof, but the prover owns the device |
| Landlord entry | No | An entry occurred at a time when the tenant was out | Fits, with the same prover-owns-device weakness |
| Lone working, buddy rule | No | Count of two or more in the lab zone | Good fit; motionless buddy is a risk |
| Proctoring "no second person" | Candidate identity needed separately | One mover only in the room | Weak: candidate controls the room; a still accomplice is invisible |
| Energy M&V, certification | No | Occupied hours, coarse counts | Fits, but small-count limit and many existing sensors |
| Confined space, two-person rule (security) | Yes, named and authorised | Count only | Does not satisfy |
| Curfew, supervised contact | Yes | Presence of someone | Does not satisfy, and should not be pursued |
| Rehabilitation adherence | Participant consented and known | Activity bouts in a zone | Research measure, not a proof to a third party |

- The evidential value depends on who holds the device. When the party with a motive to falsify also controls the device and its key (policyholder, exam candidate, tenant), a software-held key gives weak assurance. When the device is held by the party the record protects (the care recipient, the resident's family, the safety office), the key weakness matters much less.
- The motionless-person limit cuts both ways. It is harmless for visit and check events, which are movement by nature (arrival, doorway crossing, departure). It is damaging for "nobody else is here" claims and for proving overnight sleeping occupancy.
- A "check happened" record would miss a legitimate check done by looking through a hatch or from the doorway without crossing, and would count a walk-past as a check. It evidences approach, not observation.

### Gaps
- Whether any Medicaid agency would accept a fixed sensing device as the location and time source has not been tested; I found no state guidance on it.
- Whether an insurer or ombudsman has ever accepted smart-home sensor logs as occupancy evidence was not found.
- Evidence-law treatment of hash-chained device logs (admissibility, weight) was not researched.

## 4. What has been proposed or sold using non-camera sensors, and has device-free WiFi sensing been proposed for any of these verifications?

### Takeaway
Non-camera products exist in every area (code-generating devices, NFC tags, Bluetooth wristbands, badge location systems, phone-signal counting, acoustic and thermal sensors). WiFi sensing is sold for wellness monitoring of older people, but I found no proposal or product that uses device-free WiFi sensing to produce a verification record for any of these rules.

### Cited Findings
- EVV: fixed in-home code-generating devices and landline telephony are established alternatives to GPS. — [California DDS, June 2021](https://www.dds.ca.gov/wp-content/uploads/2021/07/EVV_Stakeholder_Presentation_06222021.pdf)
- Observation checks: ObservSMART pairs a tamper-resistant patient wristband with a staff tablet and validates a check only when staff are within proximity. The only outcome evidence found is a nursing doctoral project hosted by the vendor; one administrator cited high cost as a barrier. (Vendor claims.) — [Behavioral Health Business, June 2023](https://bhbusiness.com/2023/06/05/voices-mary-kay-shibley-vp-of-business-development-and-clinical-experience-observsmart/); [ObservSMART](https://www.observsmart.com/q15-compliance-behavioral-health-patients-qa/)
- Hospital rounding: badge-based location systems mark a round complete when a badge enters the room; one site self-reports 90% hourly rounding compliance. (Vendor claims.) — [Kontakt.io](https://kontakt.io/solutions/healthcare/patient-experience/patient-rounding-app/); [RTInsights](https://www.rtinsights.com/locating_system_celebration_2871/)
- Care home nights: acoustic monitoring is used to cut physical checks (see section 2). Imperial College's MinderCare Radar study (2026 to 2027) plans radar in 30 homes for health-change detection, not check verification. — [Imperial College](https://www.imperial.ac.uk/a-z-research/next-generation-neural-interfaces/research/projects/mindercareradar/)
- Guard tours: NFC, QR and GPS checkpoints; HID sells cryptographically authenticated "trusted tags". (Vendor claims.) — [SecurityInfoWatch, HID Trusted Tag](https://www.securityinfowatch.com/security-executives/protective-operations-guard-services/guard-tour-reporting-systems/product/12245599/hid-global-hid-trusted-tag-services)
- Short-term rentals: Minut's Crowd Detect counts wireless devices near the sensor, currently iOS devices only by its own account, against a threshold derived from guest capacity, combined with noise level without recording. Privacy experts have raised concerns. (Vendor documentation plus trade press.) — [Minut support](https://support.minut.com/en/articles/5020397-crowd-detect); [Rental Scale-Up](https://www.rentalscaleup.com/vacation-rental-party-prevention-airbnb-gives-discounts-on-monitoring-solutions-minut-roomonitor-and-noiseaware/)
- Buildings: Butlr markets anonymous thermal occupancy data as support for utility rebate documentation and M&V. (Vendor claim; no programme document found confirming acceptance.) — [Butlr](https://www.butlr.com/articles/utility-rebate-for-college-leverage-butlr-smart-building-data-a0ac2aac)
- Proctoring: a patent describes an infrared camera to detect a second person; academic work proposes image hashing so faces can be blurred. Both remain camera-based. — [US patent 12236803](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/12236803); [UTS record, 2022](https://opus.lib.uts.edu.au/handle/10453/170653)
- WiFi sensing for ageing in place is on sale: Electronic Caregiver's CareAware on Cognitive Systems' WiFi Motion (four smart plugs; 2022), and Threshold Care Motion plugs at USD 59.99 (2024). Both are family wellness products. — [HomeCare magazine](https://www.homecaremag.com/news/electronic-caregiver-inc-cognitive-systems-corp-partner-deliver-wifi-motion-solution); [Notebookcheck](https://www.notebookcheck.net/Threshold-Care-launches-Motion-AC-plugs-for-24-7-motion-detection-using-Wi-Fi-signals-for-caregiving-and-more.899983.0.html)
- WiFi sensing in home healthcare research: the NIH-funded AURA project passively tracks patient activity for clinicians. — [arXiv 2402.09452](https://arxiv.org/pdf/2402.09452)
- Nearest prior art on signed WiFi evidence: a channel-state-information proof-of-location scheme (Javali et al., as cited in a 2016 paper) proves that a user's own device was in an area. That is device-based, not device-free. WiFiProof turns venue WiFi connections into signed attendance proofs, again device-based. — [arXiv 1607.00174](https://arxiv.org/pdf/1607.00174); [WiFiProof project page](https://www.karmahq.xyz/project/wifi-proof/about)
- WiFi vacancy detection itself is well studied: a one-class model trained on empty rooms reports above 97% accuracy on commodity hardware, while a 2026 paper notes models do not transfer between rooms. — [VDE, European Wireless 2023](https://www.vde-verlag.de/proceedings-en/566225039.html); [arXiv 2601.02203](https://arxiv.org/pdf/2601.02203)

### Inferences
- Existing non-camera verification either tags the worker (badge, phone, wand) or tags the cared-for person (wristband). Device-free sensing tags neither, which is its distinguishing property for people who object to being tagged.
- The combination that appears to be unoccupied is device-free sensing plus a signed, hash-chained log produced for a third party. Wellness products report to family apps and make no evidential claim.
- This is an absence-of-evidence finding from a handful of searches, not a patent or literature clearance.

### Gaps
- Patent databases and IEEE or ACM libraries were not searched systematically.
- Origin Wireless products were not found by the search used.
- No cleaning or maintenance proof-of-service products were retrieved (the one search attempted returned nothing relevant).
- Independent accuracy data for Minut's device counting was not found.

## 5. Which areas combine strong need, a requirement anonymity can meet, no device-free solution found, and feasibility? Ranked candidates and search terms

### Takeaway
The strongest candidate is an independent record that scheduled welfare or night checks actually took place, piloted in consenting care or supported-living settings; the second is a recipient-held record of home care visit duration. Proctoring and insurance are novel but weak, because the person with a motive to cheat controls the sensor.

### Cited Findings
- Need for check verification: convictions, cautions and coroner findings over falsified check records, usually uncovered only by CCTV. — [CPS](https://www.cps.gov.uk/node/22187); [Judiciary UK](https://www.judiciary.uk/prevention-of-future-death-reports/eileen-walsh-prevention-of-future-deaths-report/); [Patient Safety Learning hub](https://www.pslhub.org/news/staff-falsified-records-night-man-died-inquest-hears-r4090/)
- Need for home care duration records: short and clipped visits in England; continuing EVV audit findings and disability-rights objections to GPS in the United States. — [Corporate Watch](https://corporatewatch.org/?p=4606); [HHS OIG Colorado, 2026](https://oig.hhs.gov/reports/all/2026/colorado-could-improve-its-electronic-visit-verification-system-and-claimed-federal-medicaid-reimbursement-for-millions-of-dollars-in-personal-care-services-that-did-not-comply-with-federal-and-state-requirements/); [Data & Society](https://datasociety.net/library/electronic-visit-verification-the-weight-of-surveillance-and-the-fracturing-of-care/)
- Need for lone-working evidence rests on policies, not on documented failures. — [Manchester physics](https://www.staffnet.manchester.ac.uk/media/eps/chemistry-intranet/physics/Physics-Out-of-hours-and-lone-working.docx)
- Searches for WiFi sensing applied to visit verification, proctoring, guard tours, rentals and insurance returned no matching work (results were general WiFi sensing surveys). — [Coventry University review record](https://pureportal.coventry.ac.uk/en/publications/contactless-wifi-sensing-and-monitoring-for-future-healthcare-eme/); [Deutsche Telekom explainer, February 2025](https://www.telekom.com/en/newsroom/latest-updates/erklaerstuecke/2025/02/wi-fi-sensing)

### Inferences

Ranking (my judgement, weighing the four criteria and ethics):

1. Night and welfare check corroboration in care homes and supported living
   - Need: strong (deaths, falsified records, criminal outcomes).
   - Anonymity: sufficient, since the rota names the staff member and the rule is about the check occurring.
   - Existing: wristbands, badges, NFC tags, acoustic monitoring, CCTV. No device-free WiFi found.
   - Feasibility: doorway crossing with direction and time is the sensor's strongest output. Offline, battery operation suits a per-room unit.
   - Positive framing: it replaces CCTV as the corroborating source and removes any tag from the resident. It could also evidence that a resident was not disturbed when checks are deliberately reduced.
   - Limits: shows approach, not observation; a look from the corridor may not register; it monitors staff, so workforce consent and union views matter. I would not start in prisons or locked wards, where the people sensed cannot refuse.
2. Recipient-held home care visit duration record
   - Need: strong in both the US and UK.
   - Anonymity: enough for a UK-style "the visit lasted 22 minutes" record that the client or family holds. Not enough for EVV, which needs identities; there it could only supply location and time alongside a code or tap.
   - Existing: phone GPS, telephony, fixed code devices. No device-free approach found.
   - Feasibility: one-versus-two occupancy and door crossings match the stated capability, but only in single-occupant homes with few visitors.
   - Positive framing: the record belongs to the disabled or older person, stays offline, tracks nobody outside the home, and uses no camera or microphone, which is what the disability coalition asked CMS for.
   - Limits: if adopted by payers it becomes one more monitor in a disabled person's home. It should be opt-in and never the sole basis for withholding pay.
3. Out-of-hours laboratory lone-working and buddy presence
   - Need: moderate (policy requirement, no documented failure cases found).
   - Anonymity: fully sufficient. No device-free solution found, though I searched this least.
   - Feasibility: high, and a student can pilot it in their own department. A seated, still buddy is the main failure mode.
4. Tenant or policyholder record of entries and occupation (landlord entry disputes, unoccupancy clauses)
   - Need: moderate, shown by ombudsman disputes over thin evidence.
   - Anonymity: sufficient for the balance-of-probabilities standard.
   - Limits: the prover holds the device and the key is not in a secure element; overnight sleeping is hard to show. Best presented as corroboration alongside utility data.
5. Proctoring "one person in the room" attestation
   - Need: strong, with a court ruling against room scans.
   - Limits: the candidate controls the room and the device, a motionless helper is undetectable, and identity still needs another method. Novel, but I would present it as a research question and not a product claim.
6. Occupancy evidence for energy M&V and certification
   - Anonymity is ideal, but thermal, PIR and CO2 products already occupy the space and small-count sensing does not scale to floors.

Not recommended on ethical grounds: curfew or home detention, supervised contact, and remote-work attendance. Each either requires identity or would extend monitoring of people who cannot freely refuse.

Search terms behind each gap claim (all run 13 October 2026, single general web search each, no academic database):
- EVV and WiFi sensing: `"WiFi sensing" OR "Wi-Fi sensing" "visit verification" OR "caregiver visit" home care proof of visit`; `WiFi sensing CSI electronic visit verification OR "exam proctoring" OR "guard tour" device-free`
- Proctoring without cameras: `online proctoring "second person" detection radar OR WiFi OR mmWave non-camera privacy-preserving research`
- Signed WiFi presence evidence: `"proof of presence" OR "proof of location" WiFi channel state information signed tamper-evident attestation occupancy`
- Rentals and insurance: `WiFi CSI occupancy counting short-term rental OR "vacant property" OR "unoccupied home" insurance device-free`
- Observation and night checks: `electronic monitoring of inpatient observation rounds proximity beacon psychiatric "observation" compliance system evaluation`; `radar OR "acoustic monitoring" care home night checks replace physical checks evaluation residents sleep disturbance`; `hospital hourly rounding compliance falsified logs RTLS badge verification nurses objections tracking`
- Ageing-in-place WiFi products: `WiFi motion sensing aging in place caregiver alerts Origin Wireless Cognitive Systems WiFi Motion wellness monitoring product`
- Energy: `occupancy sensor data demand response verification OR "occupancy-based" HVAC incentive utility program verification of savings occupancy counts privacy`

### Gaps
- The "no device-free solution found" claims rest on one or two web searches per area. A patent search and a search of IEEE Xplore, ACM DL and Google Scholar are needed before any novelty claim is made in writing.
- Lone working was not searched for WiFi sensing prior art at all; the gap there is assumed, not tested.
- No evidence was gathered on whether care regulators (CQC, state survey agencies) would accept a sensor log as corroboration of night checks.
- Care worker and resident attitudes to device-free sensing as a check record are unknown; no HCI or CSCW study on this was found.
- Areas in the brief with no usable findings: demand-response rules, clean-room occupancy limits, security two-person rule, cleaning and maintenance visit verification, short-term-rental occupancy law, sleep and activity studies, supervised contact.
