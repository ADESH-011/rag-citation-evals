"""Specification for syl_cs_curriculum_2026.pdf (CS & AI Department Course Syllabi Manual)."""

DOC_SPEC = {
    "filename": "syl_cs_curriculum_2026.pdf",
    "doc_code": "CS-SYL-2026-V3",
    "header_title": "Northbridge University | Department of Computer Science & AI — Syllabi & Curricula (2026-2027)",
    "footer_left": "Department of Computer Science & Engineering — Official Syllabus Handbook CS-SYL-2026-V3",
    "title": "DEPARTMENT OF COMPUTER SCIENCE & ARTIFICIAL INTELLIGENCE SYLLABI MANUAL",
    "subtitle": "Course Prerequisites, Grading Rubrics, Lab Policies & Compute Allocations | Academic Year 2026-2027",
    "sections": [
        {
            "heading": "SECTION SYL-1: CURRICULUM PROGRESSION, PREREQUISITES, AND MAJOR BENCHMARKS",
            "intro": (
                "The Bachelor of Science in Computer Science and Artificial Intelligence comprises 120 credits in alignment "
                "with Clause 5.1, requiring 54 technical core credits, 12 mathematics core credits, and a two-semester capstone "
                "sequence. Prerequisite enforcement checks are executed automatically 48 hours after final grades post."
            ),
            "clauses": [
                {
                    "title": "Clause SYL-1.1 - Technical Prerequisite Grade Floor and Enforcement Window",
                    "body": (
                        "Admission into any 300-level or 400-level Computer Science core course requires earning a minimum letter "
                        "grade of C (2.00) or higher in every listed prerequisite course. A grade of C- (1.70) satisfies general "
                        "university elective totals under Clause 3.1 but does NOT unlock subsequent CS major core sequences. Students "
                        "concurrently pre-enrolled for a follow-on course who earn below C in the prerequisite are administratively "
                        "unenrolled five calendar days before classes begin."
                    ),
                    "details": [
                        "Prerequisite overrides require signed consent from both the target instructor and Undergraduate Program Director.",
                        "Repeating a C- prerequisite follows the three-attempt maximum defined in Clause 3.3.",
                    ],
                    "scenario": "A student earning C- in CS204 must repeat CS204 and earn at least C before enrolling in CS310 or CS340.",
                },
                {
                    "title": "Clause SYL-1.2 - Major Continuation GPA and Technical Lab Enrollment Cap",
                    "body": (
                        "To retain formal Computer Science major standing after completing 45 credits, students must maintain a cumulative "
                        "GPA of 2.25 across all CS and MATH core courses as required by Clause REG-7.1 and Clause 5.2. Undergraduates "
                        "may enroll in at most two heavy systems/AI laboratory courses simultaneously during any regular Fall or Spring "
                        "semester (defined as courses carrying >= 40% implementation project weighting)."
                    ),
                    "details": [
                        "Courses classified as heavy project labs include CS204, CS340, CS410, CS450, and CS490.",
                        "Overload exceptions above 18 credits still demand a 3.50 cumulative GPA under Clause 2.4.",
                    ],
                },
            ],
            "table": {
                "caption": "Table SYL-1.1: Core CS & AI Course Catalogue, Credits, Prerequisites, and Lab Load",
                "headers": ["Course Code", "Course Title", "Credits", "Strict Prerequisites (Min C)", "Heavy Lab?"],
                "rows": [
                    ["CS101", "Foundations of Computing & Python", "4", "MATH110 placement or AP CS A >= 4", "No"],
                    ["CS204", "Data Structures & Algorithms", "4", "CS101 and MATH120 Discrete Math", "Yes"],
                    ["CS310", "Database & Storage Systems", "3", "CS204", "No"],
                    ["CS340", "Operating Systems & Concurrency", "4", "CS204 and CS220 Computer Arch", "Yes"],
                    ["CS410", "Applied Machine Learning", "4", "CS204, MATH210 Linear Algebra, STAT240", "Yes"],
                    ["CS450", "NLP, Embeddings & Information Retrieval", "4", "CS410 and CS310", "Yes"],
                    ["CS490", "Senior Capstone Design Project", "3", "CS340 or CS410 + Senior >= 90 cr", "Yes"],
                    ["CS520", "Distributed Consensus & Cloud Systems", "3", "CS340 (Grad or Clause REG-10.3)", "No"],
                ],
            },
        },
        {
            "heading": "SECTION SYL-2: CS101 FOUNDATIONS & CS204 DATA STRUCTURES SYLLABI",
            "intro": (
                "Foundational sequence courses establish algorithmic problem solving, unit verification, memory complexity "
                "analysis, and Git-based software engineering hygiene."
            ),
            "clauses": [
                {
                    "title": "Clause SYL-2.1 - CS101 Syllabus Structure, Weights, and Lab Attendance",
                    "body": (
                        "CS101 meets for three 50-minute lectures and one mandatory two-hour guided laboratory recitation per week. "
                        "In accordance with Clause 4.1, students missing more than fifteen percent (15%) of weekly laboratory sessions "
                        "(three or more unexcused labs in a 14-week term) face administrative 'FA' failure. Final course grades allocate "
                        "35% to weekly Python programming labs, 15% to biweekly quizzes, 20% to the Midterm Examination, and 30% to "
                        "the Comprehensive Final Examination."
                    ),
                    "details": [
                        "Passing CS101 additionally requires achieving a weighted exam average (Midterm + Final) of at least 55%.",
                        "Instructor office hours run Monday, Wednesday, and Friday from 2:00 PM to 4:00 PM in Turing Hall Room 214.",
                    ],
                },
                {
                    "title": "Clause SYL-2.2 - CS204 Data Structures Rubric, Grace Days, and Code Reuse",
                    "body": (
                        "CS204 (Data Structures & Algorithms) shifts from scripted Python to C++17 and memory-safe systems design, "
                        "graded 45% on six programming projects, 25% on Midterm Examination, 25% on Final Examination, and 5% on "
                        "peer code-review exercises. Each student receives exactly four (4) automatic no-penalty Late Grace Days across "
                        "the entire semester for programming assignments, capped at two grace days per individual assignment. Once grace "
                        "days are exhausted, late submissions incur a flat penalty of twenty-five percent (25%) per 24-hour period."
                    ),
                    "details": [
                        "Copying starter benchmarks or sharing private Git repositories violates Clause 1.1 unauthorized collaboration.",
                        "Assignments submitted more than 72 hours after the deadline receive zero points regardless of remaining grace days.",
                    ],
                },
            ],
            "table": {
                "caption": "Table SYL-2.1: Foundational Sequence Assessment Weights & Late Policy Summary",
                "headers": ["Course", "Labs/Projects Weight", "Midterm Weight", "Final Exam Weight", "Grace Days / Late Rule"],
                "rows": [
                    ["CS101", "35% labs + 15% quizzes", "20%", "30% (55% exam floor)", "2 grace days total; 20%/day after"],
                    ["CS204", "45% projects + 5% review", "25%", "25%", "4 grace days (max 2/proj); 25%/day"],
                ],
            },
        },
        {
            "heading": "SECTION SYL-3: CS310 DATABASES & CS340 OPERATING SYSTEMS SYLLABI",
            "intro": (
                "Junior systems courses train students on B+-tree indexing, ACID transactions, SQL query optimization, kernel "
                "scheduling, virtual memory paging, and multi-threaded synchronization primitives."
            ),
            "clauses": [
                {
                    "title": "Clause SYL-3.1 - CS310 Database Systems Assessments and Benchmark Targets",
                    "body": (
                        "CS310 covers relational algebra, query planning, buffer pool replacement, crash recovery (ARIES), and vector-"
                        "hybrid indexing. Assessment breaks down into 40% four storage-engine labs, 25% Midterm Exam, 25% Final Exam, "
                        "and 10% technical design memos. Storage-engine submissions are graded deterministically using throughput and "
                        "ACID durability test suites executing inside isolated Linux containers with 4 GB RAM limits."
                    ),
                    "details": [
                        "Students may form verified pairs (2 students max) exclusively on Lab 3 and Lab 4 with joint commit logs.",
                    ],
                },
                {
                    "title": "Clause SYL-3.2 - CS340 Operating Systems Kernel Projects and Partner Policy",
                    "body": (
                        "CS340 builds a preemptive multi-core microkernel across four cumulative milestones: Thread Scheduler (10%), "
                        "System Calls & Process Forking (15%), Virtual Memory & Copy-on-Write (15%), and Crash-Consistent File System "
                        "(15%), totaling 55% of course points, paired with a 20% Midterm and 25% Final Examination. Partner pairs must "
                        "register via Canvas prior to Lab 1 release and cannot dissolve mid-lab without written TA arbitration."
                    ),
                    "details": [
                        "Every kernel lab requires an oral 15-minute architecture defense with a Teaching Assistant to earn points.",
                        "Zero points on oral code walkthroughs caps assignment credit at 30% even if autograder suites pass.",
                    ],
                    "scenario": "A student scoring 100% on the Virtual Memory autograder who skips the mandatory TA walkthrough is capped at 30%.",
                },
            ],
            "table": {
                "caption": "Table SYL-3.1: Systems Core Grading Components and Partner Rules",
                "headers": ["Course", "Project Weight", "Exam Split", "Pair Programming Rule", "Special Gate Condition"],
                "rows": [
                    ["CS310", "40% labs + 10% memos", "25% Mid / 25% Final", "Pairs allowed on Labs 3-4", "4 GB RAM deterministic container"],
                    ["CS340", "55% (4 kernel labs)", "20% Mid / 25% Final", "Locked pairs registered Day 1", "Mandatory 15-min TA code walkthrough"],
                ],
            },
        },
        {
            "heading": "SECTION SYL-4: CS410 APPLIED MACHINE LEARNING SYLLABUS",
            "intro": (
                "CS410 bridges statistical learning theory, regularized generalized models, gradient boosting, deep neural "
                "architectures, cross-validation hygiene, and experiment reproducibility across real tabular and vision datasets."
            ),
            "clauses": [
                {
                    "title": "Clause SYL-4.1 - CS410 Course Deliverables, Exams, and Compute Allocations",
                    "body": (
                        "Final evaluation in CS410 consists of 40% four empirical modeling assignments, 20% Midterm Examination covering "
                        "bias-variance decomposition and optimization, 15% In-Class Kaggle Calibration Challenge, and 25% Final Group "
                        "Research Project (no written final exam during finals week). Each enrolled CS410 student automatically receives "
                        "one hundred twenty (120) NVIDIA A100/L40S GPU compute hours per semester under the Coursework Tier defined in "
                        "Campus IT Policy Clause IT-5.2."
                    ),
                    "details": [
                        "Using test-set features during hyperparameter scaling or feature normalization incurs an automatic 0 on the lab.",
                        "Group projects permit two to three students and require an open ablation log detailing random seeds.",
                    ],
                    "scenario": "If a CS410 student exhausts their 120 GPU hours before Week 12, additional hours require TA sign-off under IT-5.2.",
                },
                {
                    "title": "Clause SYL-4.2 - CS410 Late Submission Window and Compute Quota Overrun Rules",
                    "body": (
                        "CS410 modeling homework grants a cumulative three (3) Late Days across the semester, deducted in whole 24-hour "
                        "increments. Because the final project presentation replaces the registrar-scheduled exam, missing the final "
                        "poster defense without an approved OAS accommodation (Clause REG-9.4) or emergency deferral (Clause REG-9.2) "
                        "results in automatic project failure."
                    ),
                    "details": [
                        "Running unauthorized commercial batch jobs or external SaaS workloads on allocated CS410 GPUs triggers IT-5.2 revocation and Clause 1.2 charges.",
                    ],
                },
            ],
            "table": {
                "caption": "Table SYL-4.1: CS410 Semester Schedule, Weights, and GPU Tier Mapping",
                "headers": ["Weeks", "Topic Module", "Deliverable", "Grade Weight", "Hardware Allocation"],
                "rows": [
                    ["Weeks 1-3", "Linear Models & Cross-Validation", "HW1 Housing Regression", "10%", "CPU Standard Queue"],
                    ["Weeks 4-6", "Trees, Ensembles & Calibration", "HW2 Credit Scoring + Midterm", "10% + 20%", "CPU High-Mem Queue"],
                    ["Weeks 7-10", "PyTorch, CNNs & Optimization", "HW3 Vision Classifier + Challenge", "10% + 15%", "CS410 Coursework (120 GPU hrs)"],
                    ["Weeks 11-14", "Self-Supervised & Fine-Tuning", "HW4 + Final Team Research Project", "10% + 25%", "Shared Team GPU Allocation"],
                ],
            },
        },
        {
            "heading": "SECTION SYL-5: CS450 NLP, EMBEDDINGS & INFORMATION RETRIEVAL SYLLABUS",
            "intro": (
                "CS450 investigates sparse BM25 inverted indexes, dense neural bi-encoders, cross-encoder reranking, Reciprocal "
                "Rank Fusion (RRF), Retrieval-Augmented Generation (RAG), faithfulness evaluation, and citation grounding."
            ),
            "clauses": [
                {
                    "title": "Clause SYL-5.1 - CS450 Information Retrieval & Citation-Grounding Curriculum",
                    "body": (
                        "Grading in CS450 balances implementation rigor and quantitative evaluation engineering: 45% three progressive "
                        "lab systems (BM25+FAISS Hybrid Indexer, Cross-Encoder Reranker, and Citation-Verified RAG Evaluator), 20% "
                        "Midterm Exam, 10% weekly paper critiques, and 25% Final Retrieval Benchmark Bake-Off. Students are graded "
                        "directly on reproducible Hit@5, MRR, Citation Precision, and unanswerable Refusal Accuracy metrics measured "
                        "over held-out institutional corpora."
                    ),
                    "details": [
                        "CS450 teams share a 180-hour GPU burst quota mapped under IT-5.2 for bi-encoder and reranker fine-tuning.",
                        "Zero points are awarded to RAG pipelines that fabricate non-existent chunk citations during held-out runs.",
                    ],
                },
                {
                    "title": "Clause SYL-5.2 - Reproducibility Mandate and API Rate Budget Compliance",
                    "body": (
                        "All CS450 evaluation pipelines submitted for final grading must support deterministic offline smoke execution "
                        "without leaking plaintext API credentials in version control. Any team querying commercial LLM endpoints must "
                        "cache embedding outputs locally via SQLite/disk caches and enforce hard per-run request caps of 1,500 calls. "
                        "Human-subject evaluations involving peer annotation in CS450 require IRB Exempt verification under Clause IRB-4.2."
                    ),
                    "details": [
                        "Cross-reference Clause IRB-4.2: classroom usability tests remain Exempt only if no identifiable demographics are stored.",
                    ],
                },
            ],
            "table": {
                "caption": "Table SYL-5.1: CS450 Evaluation Thresholds for Full Project Credit",
                "headers": ["Project Milestone", "Required Index / Model", "Target Metric Floor", "Weight", "IRB / IT Dependency"],
                "rows": [
                    ["Lab 1: Hybrid Retriever", "BM25 + FAISS L2-Normalized IP", "Hit@5 >= 0.85; MRR >= 0.72", "15%", "Local / Cache Required"],
                    ["Lab 2: Neural Reranker", "Cross-Encoder Top-10 -> Top-5", "Hit@1 >= +8% lift vs RRF", "15%", "IT-5.2 GPU Quota (180 hrs)"],
                    ["Lab 3: Citation RAG", "Grounded Verifier + Refusal Gate", "Citation Prec >= 0.95; Refusal >= 0.85", "15%", "Zero Fake Chunk IDs"],
                    ["Final Bake-Off", "Full Ablation & Failure Report", "3 Controlled Ablations Logged", "25%", "IRB-4.2 if user study"],
                ],
            },
        },
        {
            "heading": "SECTION SYL-6: CS490 SENIOR CAPSTONE & GRADUATE COURSES",
            "intro": (
                "The Senior Capstone Design sequence integrates systems engineering, multi-disciplinary teamwork, security threat "
                "modeling, external sponsor communication, and live production deployment."
            ),
            "clauses": [
                {
                    "title": "Clause SYL-6.1 - CS490 Team Formation, IP Ownership, and Capstone Defense",
                    "body": (
                        "CS490 Capstone teams consist of three to five senior undergraduates assigned during Week 1 to a faculty advisor "
                        "or industry sponsor. Grading emphasizes lifecycle delivery: 15% Design Architecture Spec, 25% Mid-Semester Alpha "
                        "Demo, 20% Test Coverage & Security Audit, and 40% Final Public Expo Defense and Production Handoff. Unless an "
                        "external industry sponsor executes a pre-approved Funded IP Addendum, undergraduate students retain copyright to "
                        "capstone software under open-source MIT or Apache-2.0 licensing."
                    ),
                    "details": [
                        "Capstone defense dates are fixed by the Dean and require unanimous completion of >= 80% automated integration tests.",
                    ],
                },
                {
                    "title": "Clause SYL-6.2 - CS520 Distributed Systems & Graduate Course Standards",
                    "body": (
                        "Graduate course CS520 (Distributed Consensus & Cloud Systems) examines Raft, Paxos, Byzantine fault tolerance, "
                        "LSM storage engines, and CRDT replication. Undergraduates admitted via Clause REG-10.3 must achieve at least a "
                        "B+ (3.30) to transfer CS520 toward the 4+1 Accelerated M.S. track. Grading allocates 50% to four fault-tolerant "
                        "Go/Rust consensus labs, 25% Midterm, and 25% Final Examination."
                    ),
                    "details": [
                        "Graduate students falling below 3.00 cumulative GPA face Graduate Academic Probation after one semester.",
                    ],
                },
            ],
            "table": {
                "caption": "Table SYL-6.1: Senior Capstone Milestone Gates and Passing Requirements",
                "headers": ["Gate Milestone", "Target Week", "Weight", "Mandatory Artifact", "Pass Condition"],
                "rows": [
                    ["M1: Architecture Spec", "Week 3", "15%", "RFC + Threat Model + Schema", "Advisor + Reviewer Sign-off"],
                    ["M2: Alpha Prototype", "Week 7", "25%", "Deployed End-to-End Demo", "Core Happy Path Working"],
                    ["M3: QA & Security Audit", "Week 11", "20%", "CI Pipeline + Load/Unit Tests", ">= 80% Automated Coverage"],
                    ["M4: Final Public Expo", "Week 14", "40%", "Live Defense + Handoff Repo", "External Panel Quorum Pass"],
                ],
            },
        },
        {
            "heading": "SECTION SYL-7: LAB SAFETY, REGRADES, AND TEACHING ASSISTANTSHIPS",
            "intro": (
                "Clear regrade windows and instructional support rules keep technical grading transparent across large enrollment courses."
            ),
            "clauses": [
                {
                    "title": "Clause SYL-7.1 - Autograder and Exam Regrade Request Protocol",
                    "body": (
                        "Students contesting points deducted on an exam or programming lab must file a written Regrade Ticket via Gradescope "
                        "within seven (7) calendar days of score publication. Regrade requests must cite the exact rubric line misapplied; "
                        "submission of altered code or requests arguing point severity rather than rubric correctness are rejected automatically. "
                        "Consistent with Clause REG-14.1, instructors retain authority to re-evaluate the entire problem upon review."
                    ),
                    "details": [
                        "Final exam regrades during May or December follow the 15-business-day next-term timeline under REG-14.1.",
                    ],
                },
                {
                    "title": "Clause SYL-7.2 - Undergraduate Teaching Assistant (UTA) Eligibility and Work Limits",
                    "body": (
                        "Undergraduates invited to serve as paid Undergraduate Teaching Assistants must have earned an A- (3.70) or higher "
                        "in the supported course, maintain a cumulative GPA of at least 3.20, and never hold an open Integrity Violation "
                        "record under Clause 1.2. UTA weekly work hours are capped at ten (10) hours per week during academic sessions "
                        "(twenty hours total across all campus jobs combined under Financial Aid Clause FIN-4.2)."
                    ),
                    "details": [
                        "UTAs must sign FERPA non-disclosure agreements before gaining grading portal access (Clause REG-13.1).",
                    ],
                },
            ],
        },
        {
            "heading": "SECTION SYL-8: CS220 ARCHITECTURE, CS380 CYBERSECURITY & CS560 AI SAFETY",
            "intro": (
                "Specialized hardware, defensive security, and trustworthy AI courses round out technical electives with "
                "reproducible threat modeling and red-teaming deliverables."
            ),
            "clauses": [
                {
                    "title": "Clause SYL-8.1 - CS220 Computer Architecture & CS380 Cybersecurity Lab Ethics",
                    "body": (
                        "CS220 (Computer Organization & Pipelined Architecture, 4 credits) requires SystemVerilog RTL simulation labs "
                        "(45%), Midterm (25%), and Final Exam (30%). CS380 (Systems & Network Security, 3 credits) runs isolated "
                        "capture-the-flag labs strictly inside sandboxed campus VLAN ranges; attempting packet sniffing, vulnerability "
                        "scanning, or exploit payloads against live university subnets outside authorized lab sandboxes is treated as "
                        "a severe violation of both IT-5.3 and Clause 1.3 warranting immediate suspension referral."
                    ),
                    "details": [
                        "Students in CS380 execute a signed Rules of Engagement Security Pledge prior to receiving VPN lab credentials.",
                    ],
                },
                {
                    "title": "Clause SYL-8.2 - CS560 Trustworthy AI, Red-Teaming & Citation Alignment",
                    "body": (
                        "Graduate seminar CS560 evaluates prompt-injection defenses, PII redaction pipelines, calibration metrics (ECE), "
                        "and counterfactual faithfulness testing. Grading weighs 50% reproducibility audit & adversarial stress-test "
                        "report (evaluated on >= 100 edge cases), 25% literature synthesis seminar lead, and 25% final defense. Models "
                        "handling sensitive institutional benchmarks must obey Data Classification Level 2+ storage rules in Clause IT-5.3."
                    ),
                    "details": [
                        "Open-weights artifact submissions must attach deterministic SHA-256 dataset manifests matching best reproducibility practices.",
                    ],
                },
            ],
            "table": {
                "caption": "Table SYL-8.1: Specialized Elective Courses Grading & Ethical Compliance Gates",
                "headers": ["Course", "Credits", "Assessment Breakdown", "Mandatory Lab Environment", "Safety / Compliance Gate"],
                "rows": [
                    ["CS220", "4 cr", "45% Verilog Labs / 25% Mid / 30% Fin", "Docker Verilator Simulator", "Strict Individual RTL Submission"],
                    ["CS380", "3 cr", "50% Sandboxed CTF / 20% Mid / 30% Fin", "Isolated Range 10.99.0.0/16", "Signed Cybersecurity Pledge (IT-5.3)"],
                    ["CS560", "3 cr", "50% Audit Report / 25% Lead / 25% Def", "Apollo HPCC Grad Queue", "SHA-256 Manifest + Level 2 Data"],
                ],
            },
        },
        {
            "heading": "SECTION SYL-9: DEPARTMENTAL HARDWARE LENDING, HACKATHONS & COMPUTE FAIR-USE",
            "intro": (
                "Equitable access to embedded hardware kits, VR/robotics rigs, and department workstations supports undergraduate "
                "experimentation alongside Capstone and club initiatives."
            ),
            "clauses": [
                {
                    "title": "Clause SYL-9.1 - CS Maker-Lab Hardware Kits, Checkouts, and Loss Liabilities",
                    "body": (
                        "Students enrolled in CS220, CS340, or CS490 may borrow Raspberry Pi 5 clusters, FPGA boards, Jetson Orin kits, "
                        "and LiDAR depth sensors free of charge for up to one full semester through the Turing Hall Equipment Cage. "
                        "All loaned hardware must be returned undamaged prior to the final day of finals week; unreturned or burnt-out "
                        "boards due to unauthorized over-volting incur full replacement billing through the Student Bursar (Clause 6.3 "
                        "hold rules apply above $500)."
                    ),
                    "details": [
                        "Late kit returns beyond 48 hours after finals incur $10/day handling penalties capped at component retail cost.",
                    ],
                },
                {
                    "title": "Clause SYL-9.2 - Departmental Computing Cluster Fair-Share & Storage Quotas",
                    "body": (
                        "Every declared CS major receives a 50 GB backed NFS home quota and shared Git enterprise namespace for course "
                        "repositories (strictly private during active graded terms). Publicly posting solution repositories for CS101, "
                        "CS204, CS310, or CS340 programming labs—even after course completion—violates Departmental Collaboration Policy "
                        "under Clause 1.1 and triggers retroactive Integrity Board referral."
                    ),
                    "details": [
                        "Only CS490 Capstone projects under approved MIT/Apache licensing (Clause SYL-6.1) may be published in public repos.",
                    ],
                },
            ],
            "table": {
                "caption": "Table SYL-9.1: Department Lab Space Operating Hours, Hardware Lending & Storage Quotas",
                "headers": ["Resource Type", "Access Eligibility", "Quota / Loan Limit", "Late / Overage Policy", "Governing Clause"],
                "rows": [
                    ["Turing Hall GPU Lab", "CS Enrolled Majors", "100 GB scratch / 50 GB NFS", "Auto-cleanup > 45 days", "Clause SYL-9.2 / IT-5.1"],
                    ["Maker-Lab Hardware Kit", "CS220 / CS340 / CS490", "1 kit/team per term", "$10/day late fee (>48h)", "Clause SYL-9.1"],
                    ["Systems Linux Cluster", "CS310 / CS340 / CS520", "4 GB container RAM cap", "SIGKILL on OOM limit", "Clause SYL-3.1"],
                    ["CS Department Git", "All CS Course Enrolled", "Private repo mandatory", "No public code posting", "Clause SYL-9.2 / 1.1"],
                ],
            },
        },
        {
            "heading": "SECTION SYL-10: HONORS TRACK CONCENTRATIONS & COMPETITIVE TEAMS",
            "intro": (
                "Special departmental distinction tracks combine advanced 400/500-level AI and systems seminars with mentored "
                "thesis research culminating under Clause REG-11.2."
            ),
            "clauses": [
                {
                    "title": "Clause SYL-10.1 - Honors Distinction in Computer Science & AI Concentrations",
                    "body": (
                        "Undergraduates pursuing Honors Distinction in Computer Science must satisfy Latin Honors major GPA "
                        "minimums (3.60 major GPA under Clause REG-11.1/11.2), complete BOTH CS410 and CS450 (or CS340 and CS520) "
                        "with grades of A- or higher, and defend an approved empirical systems or ML thesis under HON 498/499. "
                        "Eligible ICPC regional programming competitors travel with faculty coaching under FIN-6.2 travel allowances."
                    ),
                    "details": [
                        "Up to two HON 498/499 credits may substitute for free CS technical electives with Program Director endorsement.",
                    ],
                },
            ],
        },
    ],
}
