"""Specification for res_it_research_policy_2026.pdf (Residential Life, Library, IRB & IT Policy)."""

DOC_SPEC = {
    "filename": "res_it_research_policy_2026.pdf",
    "doc_code": "RES-IT-IRB-2026-V1",
    "header_title": "Northbridge University | Campus Living, Library, Research Ethics & IT Governance (2026-2027)",
    "footer_left": "Division of Campus Operations, Research Integrity & Enterprise IT — RES-IT-IRB-2026-V1",
    "title": "RESIDENTIAL LIFE, LIBRARY CIRCULATION, IRB ETHICS & HPCC COMPUTE POLICY",
    "subtitle": "Housing Conduct, Meal Plans, Library Privileges, Human Subjects (IRB) & GPU Cluster Quotas | AY 2026-2027",
    "sections": [
        {
            "heading": "SECTION RES-1: RESIDENTIAL HALL CONDUCT, QUIET HOURS & HOUSING RELEASES",
            "intro": (
                "Residential communities house 6,400 students across first-year traditional halls, upper-division suites, and "
                "graduate apartments under standards balancing safety, community quiet, and academic focus."
            ),
            "clauses": [
                {
                    "title": "Clause RES-1.1 - Quiet Hours, Courtesy Hours, and Overnight Guest Policy",
                    "body": (
                        "Standard Residence Hall Quiet Hours run from 10:00 PM to 8:00 AM Sunday through Thursday nights, and midnight "
                        "(12:00 AM) to 9:00 AM Friday and Saturday nights. During Reading Days and the seven-day Final Assessment Period, "
                        "all halls transition to strict 23-Hour Quiet Hours (preserving a single social hour 5:00 PM-6:00 PM). Students "
                        "hosting overnight guests must register visitors at the Hall Desk using photo ID and may host guests for at "
                        "most three (3) consecutive nights and no more than seven (7) total nights per calendar month with roommate approval."
                    ),
                    "details": [
                        "24-Hour Courtesy Hours remain active continuously so reasonable study-noise requests must be respected anytime.",
                        "Unauthorized hallway fire-door propping incurs an immediate $250 life-safety fine plus Housing Conduct Probation.",
                    ],
                },
                {
                    "title": "Clause RES-1.2 - Housing Contract Cancellation and Suspension/LOA Rules",
                    "body": (
                        "Signed academic-year residence contracts bind students for both Fall and Spring semesters. Approved contract "
                        "releases apply without penalty solely for spring graduation, approved Study Abroad, medical withdrawals (Clause "
                        "2.3), formal Leave of Absence (Clause 4.3), or Academic Suspension (Clause REG-7.3). Voluntary off-campus moves "
                        "after July 1 forfeit the $300 housing deposit and incur a 25% remaining semester contract buyout fee."
                    ),
                    "details": [
                        "Under Clause 4.3 and REG-7.3, students vacating due to LOA or Suspension must check out keys within 72 hours.",
                    ],
                    "scenario": "A student placed on Academic Suspension under REG-7.3 or approved LOA under 4.3 loses housing eligibility immediately without a 25% buyout penalty.",
                },
            ],
            "table": {
                "caption": "Table RES-1.1: Campus Housing Tiers, Semester Rates, and Common Conduct/Damage Fees",
                "headers": ["Housing Category", "Occupancy Type", "Semester Rate", "Included Meal Plan?", "Standard Lockout / Damage Fees"],
                "rows": [
                    ["First-Year Commons", "Double / Shared Bath", "$4,650 / term", "Mandatory (Tier A or B)", "$25 key lockout (after 2 free)"],
                    ["Sophomore Suites", "4-Bed Semi-Private Suite", "$5,400 / term", "Any Meal Plan or Flex", "$150 lost card/cylinder rekey"],
                    ["Upper-Div Apartments", "Single Studio / Kitchen", "$6,350 / term", "Optional", "$250 fire-door / tamper fine"],
                    ["Graduate Housing", "12-Month Studio Lease", "$1,280 / month", "Optional", "$150/day holdover beyond lease"],
                ],
            },
        },
        {
            "heading": "SECTION RES-2: CAMPUS DINING SERVICES & MEAL PLAN EXCHANGE RULES",
            "intro": (
                "Residential meal plans combine unlimited dining hall swipes with Dining Flex Dollars accepted at retail cafes "
                "and late-night markets across campus."
            ),
            "clauses": [
                {
                    "title": "Clause RES-2.1 - Meal Plan Selection Tiers, Guest Swipes, and Flex Rollover",
                    "body": (
                        "First-year students residing in traditional residence halls without kitchens must carry either the Unlimited "
                        "Platinum Plan ($3,150/term, 15 Guest Swipes, $350 Flex Dollars) or the Block 225 Plan ($2,850/term, 10 Guest "
                        "Swipes, $300 Flex). Unused weekly meal swipes expire Sundays at midnight (Block swipes expire term-end). "
                        "Unused Dining Flex Dollars roll over from Fall semester into Spring semester provided the student maintains "
                        "continuous Spring housing or meal enrollment; all remaining Flex balances expire strictly on May 31."
                    ),
                    "details": [
                        "Meal plan downgrades are permitted exclusively during the 12-calendar-day Add/Drop window (matching Clause 2.1).",
                    ],
                },
            ],
            "table": {
                "caption": "Table RES-2.1: Dining Meal Plan Comparison & Rollover Matrix",
                "headers": ["Plan Name", "Semester Cost", "Dining Hall Access", "Flex Dollars", "Guest Swipes & Rollover"],
                "rows": [
                    ["Unlimited Platinum", "$3,150 / term", "Unlimited entries", "$350 / term", "15 guest swipes; Flex Fall->Spring"],
                    ["Block 225 Plan", "$2,850 / term", "225 total meals/term", "$300 / term", "10 guest swipes; Flex Fall->Spring"],
                    ["Block 120 Commuter", "$1,680 / term", "120 total meals/term", "$225 / term", "5 guest swipes; expires May 31"],
                    ["Flex-Only 500", "$500 / term", "Pay-per-entry discounted", "$500 / term", "Expires May 31; tax-exempt on campus"],
                ],
            },
        },
        {
            "heading": "SECTION LIB-3: UNIVERSITY LIBRARY BORROWING & INTERLIBRARY LOAN",
            "intro": (
                "The Northbridge Main Library, Science Engineering Commons, and Digital Commons guarantee equitable circulation "
                "across undergraduate, graduate, faculty, and Leave-of-Absence patrons."
            ),
            "clauses": [
                {
                    "title": "Clause LIB-3.1 - Patron Borrowing Limits, Renewals, and Recall Policy",
                    "body": (
                        "General stack borrowing quotas scale by patron tier: Undergraduates (including students on approved Leave of "
                        "Absence under Clause 4.3) may hold up to fifty (50) circulating items simultaneously for a twenty-eight (28) "
                        "day initial loan period; Master's and PhD students may hold one hundred (100) items for sixty (60) days; and "
                        "Faculty/Postdocs may hold two hundred (200) items for one hundred twenty (120) days. Standard loans auto-renew "
                        "up to three times unless another patron places a Hold Recall, which shortens the return due date to seven (7) days."
                    ),
                    "details": [
                        "Course Reserve textbooks carry a strict 2-hour or 24-hour checkout limit with overdue fines of $2.00 per hour.",
                    ],
                },
                {
                    "title": "Clause LIB-3.2 - Overdue Fines, Recall Penalties, and Transcript/Registration Blocks",
                    "body": (
                        "General stack books carry zero daily fines for ordinary returns up to fourteen days past due; items overdue "
                        "beyond day 14 incur a $0.50/day fine capped at $15 per volume, or transition to Lost Replacement Billing ($95 "
                        "replacement + $25 processing fee) after day 45. Recall-flagged items incur an immediate $3.00/day penalty starting "
                        "the first overdue day. Unpaid library replacement fees exceeding $500 trigger an institutional transcript hold "
                        "consistent with Clause 6.3."
                    ),
                    "details": [
                        "Interlibrary Loan (ILL) physical requests deliver within 4-7 business days free of charge to enrolled students.",
                    ],
                },
            ],
            "table": {
                "caption": "Table LIB-3.1: Library Circulation Quotas, Loan Periods, and Fine Rates by Patron Role",
                "headers": ["Patron Category", "Max Checked-Out Items", "Standard Loan Window", "Auto-Renewals", "Recalled / Reserve Overdue Rate"],
                "rows": [
                    ["Undergraduate (incl. LOA 4.3)", "50 items", "28 days", "Up to 3 renewals", "$3.00/day recall | $2.00/hr reserve"],
                    ["Graduate Student (MS/PhD)", "100 items", "60 days", "Up to 4 renewals", "$3.00/day recall | $2.00/hr reserve"],
                    ["Faculty & Researchers", "200 items", "120 days", "Up to 5 renewals", "$3.00/day recall | $2.00/hr reserve"],
                    ["Alumni / Community Card", "10 items", "14 days", "1 renewal (no ILL)", "$0.50/day overdue | No Reserves"],
                ],
            },
        },
        {
            "heading": "SECTION IRB-4: INSTITUTIONAL REVIEW BOARD (IRB) HUMAN SUBJECTS ETHICS",
            "intro": (
                "All systematic investigations involving living human participants or identifiable private data—including AI "
                "crowdsourcing, classroom usability evaluations, and medical surveys—require prior IRB clearance."
            ),
            "clauses": [
                {
                    "title": "Clause IRB-4.1 - IRB Determination Before Recruitment or Data Collection",
                    "body": (
                        "Under Federal Common Rule 45 CFR 46, neither faculty nor students may recruit participants, distribute survey "
                        "links, or collect human physiological/interaction traces before receiving an official IRB Determination Letter. "
                        "Data collected prior to approval cannot be used retroactively in published papers, CS450 capstone evaluations, "
                        "or HON 499 honors theses (REG-11.2), and constitutes reportable research non-compliance."
                    ),
                    "details": [
                        "All project personnel must hold valid CITI Human Subjects Training certification renewed every three (3) years.",
                    ],
                },
                {
                    "title": "Clause IRB-4.2 - Exempt, Expedited, and Full-Board IRB Review Categories",
                    "body": (
                        "The IRB classifies protocols into three review tiers: (1) Exempt Review (turnaround 5-7 business days) applies to "
                        "anonymous educational surveys, benign behavioral UI/RAG usability tests without demographic identifiers (such as "
                        "approved CS450 evaluation runs under SYL-5.2), and secondary analysis of public de-identified datasets; "
                        "(2) Expedited Review (10-15 business days) applies to minimal-risk studies recording identifiable interviews, "
                        "wearable telemetry, or voice audio; and (3) Full-Board Review (monthly convened meeting, 30-45 calendar days) "
                        "applies to greater-than-minimal-risk clinical trials, vulnerable minors, or deceptive interventions."
                    ),
                    "details": [
                        "Exempt determinations require periodic status confirmation every three years unless modified.",
                        "Adverse participant events or data breaches must be reported to the IRB Chair within twenty-four (24) hours.",
                    ],
                },
            ],
            "table": {
                "caption": "Table IRB-4.1: IRB Human Subjects Review Categories, Eligibility & Turnaround SLAs",
                "headers": ["Review Tier", "Risk Level / Population", "Qualifying Study Examples", "Reviewer Quorum", "Target Review SLA"],
                "rows": [
                    ["Exempt (Cat 1-3)", "Minimal risk; anonymized", "Anonymous surveys, CS450 UI evals", "IRB Staff Specialist", "5 - 7 business days"],
                    ["Expedited", "Minimal risk; identifiable", "Audio interviews, wearable logs", "IRB Chair + 1 Member", "10 - 15 business days"],
                    ["Full Board", "Above minimal / minors / clinical", "Biomedical trials, minors, deception", "Full Convened Monthly Board", "30 - 45 calendar days"],
                ],
            },
        },
        {
            "heading": "SECTION IT-5: HIGH-PERFORMANCE GPU CLUSTER (HPCC) & ENTERPRISE SECURITY",
            "intro": (
                "The Northbridge High-Performance Compute Cluster (`apollo-hpcc`) provides shared GPU nodes alongside enterprise "
                "zero-trust identity and institutional data protection controls."
            ),
            "clauses": [
                {
                    "title": "Clause IT-5.1 - HPCC Account Provisioning and Eligible Sponsored Partitions",
                    "body": (
                        "Access to `apollo-hpcc` Slurm queues requires active institutional credentials, completed Research Data Security "
                        "training, and sponsorship by either a Principal Investigator or enrollment in an approved computational course "
                        "(specifically CS410, CS450, CS490, or HON 499). Accounts inactive for more than 180 consecutive days are "
                        "suspended automatically while preserving `/scratch` files for thirty (30) additional days prior to purge."
                    ),
                    "details": [
                        "All `/scratch` directories operate on an unbacked 45-day rolling purge policy; permanent code/models belong in `/projects`.",
                    ],
                },
                {
                    "title": "Clause IT-5.2 - GPU Compute Quotas, Wall-Time Limits, and Fair-Share Rules",
                    "body": (
                        "Slurm partitions enforce strict GPU-hour allocations and maximum concurrent job limits: Standard CPU jobs allow "
                        "up to 168-hour wall times and 32 concurrent jobs; the Coursework GPU Partition (automatically assigned to CS410 "
                        "120-hour individual quotas under SYL-4.1 and CS450 180-hour team quotas under SYL-5.1) limits single runs to "
                        "24 hours across up to 2 NVIDIA L40S/A100 GPUs per job; and Research PI Priority Queues support 8-GPU multi-node "
                        "training up to 72 hours with checkpointing every 2 hours. Interactive login nodes permit zero model training; "
                        "training scripts launched on login nodes are terminated immediately."
                    ),
                    "details": [
                        "Unauthorized commercial workloads, external SaaS hosting, or reselling compute cycles triggers immediate ban and Clause 1.2/1.3 review.",
                        "Mid-semester Coursework quota overruns require instructor + TA justification ticket via IT Research Computing Desk.",
                    ],
                    "scenario": "A CS410 student attempting a 48-hour 4-GPU training job on the Coursework partition will be rejected because jobs cap at 24 hours and 2 GPUs.",
                },
                {
                    "title": "Clause IT-5.3 - Campus Cybersecurity, MFA, and Four-Tier Data Classification",
                    "body": (
                        "All student, faculty, and research portals require hardware-key or authenticator-app Multi-Factor Authentication "
                        "(SMS-only MFA deprecated). Institutional datasets follow four mandatory handling levels: Level 1 Public (no "
                        "restrictions), Level 2 Internal (university login required), Level 3 Confidential (student grades, FERPA Clause "
                        "REG-13.1, IRB identifiable records — encrypted AES-256 at rest and TLS 1.3 in transit), and Level 4 Restricted "
                        "(SSN, HIPAA clinical records, cryptographic keys — prohibited on personal laptops and external third-party LLM APIs)."
                    ),
                    "details": [
                        "Submitting Level 3 FERPA student records or Level 4 Restricted data into unapproved external public LLMs violates IT-5.3.",
                        "Suspected credential phishing or stolen research laptops must be reported to SOC@northbridge.edu within two (2) hours.",
                    ],
                },
            ],
            "tables": [
                {
                    "caption": "Table IT-5.1: Apollo HPCC Slurm Partitions, GPU Quotas, and Job Limits",
                    "headers": ["Partition Queue", "Eligible Users", "Max GPUs / Job", "Max Wall Time", "Allocation Quota"],
                    "rows": [
                        ["cpu-standard", "All Matriculated / Researchers", "0 GPUs (64 CPUs)", "168 hours", "Unlimited Fair-Share"],
                        ["gpu-coursework", "CS410 / CS450 / CS490", "2 GPUs (L40S/A100)", "24 hours", "120 hrs (CS410) / 180 hrs (CS450)"],
                        ["gpu-research", "Sponsored PI Labs & HON 499", "8 GPUs (A100/H100)", "72 hours", "PI Grant Pool (Checkpoint >= 2h)"],
                        ["gpu-interactive", "Debugging / Notebook Eval", "1 GPU (4 hrs max)", "4 hours", "Max 1 concurrent job/user"],
                    ],
                },
                {
                    "caption": "Table IT-5.2: Institutional Data Classification & External Cloud/LLM Handling Matrix",
                    "headers": ["Data Tier", "Example Data Types", "At-Rest Encryption", "Campus VPN / MFA?", "External Public LLM Permitted?"],
                    "rows": [
                        ["Level 1: Public", "Course Catalog, Published Syllabi", "Recommended", "No", "Yes"],
                        ["Level 2: Internal", "Campus Maps, Committee Agendas", "Standard TLS/Drive", "Campus SSO", "With Non-Training API"],
                        ["Level 3: Confidential", "FERPA Grades (REG-13), IRB Coded", "Mandatory AES-256", "VPN + App MFA", "Prohibited (Enterprise BAA only)"],
                        ["Level 4: Restricted", "SSN, HIPAA PHI, Private API Keys", "AES-256 + HSM", "Hardware MFA + Airgap", "Strictly Prohibited"],
                    ],
                },
            ],
        },
        {
            "heading": "SECTION LAB-6: BIOLOGICAL, LASER & CHEMICAL LABORATORY SAFETY PROTOCOLS",
            "intro": (
                "University wet labs, fabrication spaces, and optical benches operate under Environmental Health & Safety (EHS) "
                "safety classifications governing protective gear, chemical hygiene, and unaccompanied after-hours access."
            ),
            "clauses": [
                {
                    "title": "Clause LAB-6.1 - Mandatory EHS Lab Training, PPE Standards & Buddy System",
                    "body": (
                        "No student or researcher may enter Biosafety Level 2 (BSL-2), Class 3B/4 Laser, or corrosive wet chemistry "
                        "facilities without annual EHS Laboratory Safety Certification, signed Chemical Hygiene acknowledgment, and "
                        "appropriate personal protective equipment (ANSI Z87.1 chemical-splash goggles, flame-resistant coat, closed-toe "
                        "shoes). High-hazard chemical synthesis or laser alignment procedures require a certified two-person Buddy System "
                        "after 7:00 PM or on weekends; solo after-hours wet-lab operations carry an automatic 30-day card access freeze."
                    ),
                    "details": [
                        "Open food, beverages, cosmetics application, and open sandals inside wet or fabrication labs violate LAB-6.1 unconditionally.",
                    ],
                },
                {
                    "title": "Clause LAB-6.2 - Health Immunization Compliance & Hazardous Waste Disposal",
                    "body": (
                        "All incoming campus residents and health-sciences practicum students must upload verified immunization records "
                        "(MMR, Tdap, Meningococcal ACWY, and Tuberculosis screening) to the Student Health Portal before Fall Week 2; "
                        "non-compliant students receive an immediate Spring registration block until clearance posts. Hazardous chemical "
                        "solvents must be segregated into secondary-containment EHS satellite containers labeled from minute one—sink "
                        "disposal triggers EPA reportable violation fines and lab closure."
                    ),
                    "details": [
                        "Sharps and biological waste autoclaves require weekly spore-strip biological verification logs retained 3 years.",
                    ],
                },
            ],
            "table": {
                "caption": "Table LAB-6.1: Laboratory Hazard Tiers, Required Training & After-Hours Rules",
                "headers": ["Lab Classification", "Required Annual Training", "Minimum PPE Mandate", "Solo After-Hours?", "Max Chemical Storage"],
                "rows": [
                    ["General Electronics / Maker", "EHS Shop & Soldering Safety", "Safety glasses, ESD strap", "Allowed w/ Badge", "Class 1 aerosols <= 1 L"],
                    ["Wet Chemistry / Organic", "Chemical Hygiene + HazMat", "Splash goggles, FR coat, nitrile", "Prohibited (2-Person)", "Flammable cabinet <= 10 gal"],
                    ["Biosafety Level 2 (BSL-2)", "BBP + Biosafety Cabinet", "Gown, double gloves, eye shield", "PI Written Waiver Only", "Locked biohazard freezer"],
                    ["Class 3B / 4 Laser Lab", "Optical Laser Safety Exam", "OD-rated wavelength eyewear", "Prohibited (Interlock)", "Interlocked beam enclosure"],
                ],
            },
        },
        {
            "heading": "SECTION IT-7: CAMPUS PARKING PERMITS, TRANSIT PASSES & DMCA COMPLIANCE",
            "intro": (
                "Sustainable commuter access and federal Digital Millennium Copyright Act (DMCA) network accountability complete "
                "campus operational rules."
            ),
            "clauses": [
                {
                    "title": "Clause IT-7.1 - Student Parking Permit Tiers, Lot Restrictions & Overnight Rules",
                    "body": (
                        "First-year students residing in First-Year Commons halls (RES-1.1) are prohibited from purchasing annual on-"
                        "campus vehicle storage permits without a documented medical or off-campus clinical employment waiver. Eligible "
                        "commuters and upper-division residents purchase digital license-plate permits: Commuter Perimeter ($280/year), "
                        "Central Garage Access ($540/year), or Overnight Resident Lot ($490/year). Campus transit shuttles run free "
                        "with University Photo ID from 6:30 AM to 12:30 AM Monday through Saturday."
                    ),
                    "details": [
                        "Three (3) unpaid campus parking citations within one semester trigger vehicle immobilization (boot) plus a $75 release fee.",
                    ],
                },
                {
                    "title": "Clause IT-7.2 - Copyright Infringement (DMCA) Three-Strike Network Policy",
                    "body": (
                        "All users connecting to `Northbridge-Secure` or residence-hall Ethernet are subject to federal copyright compliance. "
                        "Verified DMCA takedown notices escalate through a three-strike ladder: Strike 1 triggers a warning and mandatory "
                        "copyright quiz; Strike 2 suspends campus Wi-Fi/Ethernet access for seventy-two (72) hours; and Strike 3 freezes "
                        "network credentials for the remainder of the semester alongside referral to the Student Conduct Board."
                    ),
                    "details": [
                        "Setting up unauthorized personal Wi-Fi routers or open NAT bridges inside dorms interferes with campus spectrum and is prohibited.",
                    ],
                },
            ],
        },
        {
            "heading": "SECTION RES-8: CAMPUS EMERGENCY ALERTS, HEALTH CLINIC & EVENT PERMITS",
            "intro": (
                "Emergency notification standards, 24-hour medical triage, and student-organization facility permitting sustain "
                "safe campus life across residential and academic precincts."
            ),
            "clauses": [
                {
                    "title": "Clause RES-8.1 - Emergency Notification System & Student Health Center Coverage",
                    "body": (
                        "Every enrolled student and resident staff member is automatically enrolled in `Northbridge-Alert` SMS and siren "
                        "emergency dispatch (emergency opt-out disabled for safety-critical alerts). The Campus Health & Wellness Clinic "
                        "provides primary medical care and mental-health urgent triage weekdays 8:00 AM to 6:00 PM at zero copay for "
                        "enrolled full-time students, supplemented by a 24/7 Nurse Advice Line."
                    ),
                    "details": [
                        "After-hours acute psychiatric crises route directly through Campus Dispatch (ext. 9111) to the On-Call Clinician.",
                    ],
                },
                {
                    "title": "Clause RES-8.2 - Recognized Student Organization (RSO) Event Space Permitting",
                    "body": (
                        "Registered student clubs reserving auditorium halls or outdoor quads for events exceeding fifty (50) attendees "
                        "must submit Event Safety Form EV-20 at least fourteen (14) calendar days prior. Events serving non-university "
                        "external guests exceeding 150 attendees or featuring live amplified outdoor sound after 9:00 PM require joint "
                        "sign-off from Campus Safety and Student Involvement."
                    ),
                    "details": [
                        "Unpermitted amplified events in academic courtyards during instruction hours (8:00 AM - 5:00 PM) face immediate dispersal.",
                    ],
                },
            ],
        },
    ],
}
