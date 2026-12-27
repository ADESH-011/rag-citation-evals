"""Specification for grad_studies_and_fellowships_2026.pdf (Graduate School, Thesis & Fellowship Policy)."""

DOC_SPEC = {
    "filename": "grad_studies_and_fellowships_2026.pdf",
    "doc_code": "GRAD-POL-2026-V2",
    "header_title": "Northbridge University | School of Graduate Studies — Academic & Fellowship Handbook (2026-2027)",
    "footer_left": "Office of the Dean of Graduate Studies — Official Handbook GRAD-POL-2026-V2",
    "title": "SCHOOL OF GRADUATE STUDIES ACADEMIC, DISSERTATION & FELLOWSHIP MANUAL",
    "subtitle": "Master's & PhD Milestones, Qualifying Exams, Stipends, Health Insurance & IP Royalties | AY 2026-2027",
    "sections": [
        {
            "heading": "SECTION GRAD-1: GRADUATE ADMISSION, REGISTRATION & ACADEMIC STANDING",
            "intro": (
                "The School of Graduate Studies administers Master of Science (M.S.), Master of Engineering (M.Eng.), and "
                "Doctor of Philosophy (Ph.D.) programs across twelve research departments. Graduate standing norms enforce "
                "higher GPA benchmarks than undergraduate regulations."
            ),
            "clauses": [
                {
                    "title": "Clause GRAD-1.1 - Full-Time Graduate Credit Load and Continuous Registration",
                    "body": (
                        "Full-time enrollment in a Master's or pre-candidacy Ph.D. program requires a minimum of nine (9) graduate-"
                        "level credit hours per regular semester (typically 500-level or 600-level seminars). Ph.D. candidates who "
                        "have passed their qualifying and proposal examinations maintain full-time degree status by registering for "
                        "DISS 700 (1 credit Doctoral Dissertation Continuation) each Fall and Spring until final deposit. Continuous "
                        "registration each regular term is compulsory unless a formal Graduate Leave of Absence is approved by the "
                        "Program Director and Graduate Dean prior to calendar day fifteen."
                    ),
                    "details": [
                        "Overloads exceeding fifteen (15) graduate credits per term require Graduate Dean signature.",
                        "Funded Graduate Research Assistants (GRAs) and Teaching Assistants (GTAs) must remain continuously enrolled full-time.",
                    ],
                },
                {
                    "title": "Clause GRAD-1.2 - Graduate 3.00 GPA Floor, Academic Probation, and Dismissal",
                    "body": (
                        "All graduate degree candidates must maintain a cumulative institutional GPA of at least 3.00 (B average) across "
                        "500+ level coursework; grades below C (2.00) earn zero graduate degree credit and cannot satisfy core or elective "
                        "graduation checks. Any graduate student whose cumulative GPA drops below 3.00, or who earns two grades of C+ or "
                        "lower within the same program, is placed on Graduate Academic Probation for one semester. Failing to restore "
                        "cumulative GPA to >= 3.00 at the end of the single probationary semester results in Academic Dismissal without a "
                        "second warning."
                    ),
                    "details": [
                        "Course repeat forgiveness under undergraduate Clause 3.3 does NOT apply to graduate degree courses; both grades remain in graduate GPA.",
                        "Graduate students placed on Probation lose eligibility for competitive Summer Graduate Fellowships.",
                    ],
                    "scenario": "An M.S. student earning a B- and C+ in Semester 1 drops to 2.50 GPA and enters Probation; they must reach >= 3.00 after Semester 2 or face dismissal.",
                },
                {
                    "title": "Clause GRAD-1.3 - Graduate Transfer Credits and Accelerated 4+1 Limits",
                    "body": (
                        "Master's degree students may transfer a maximum of nine (9) graduate credit hours earned at another accredited "
                        "university (minimum grade B, 3.00, completed within five years), excluding credits applied toward any prior "
                        "conferred diploma. Northbridge undergraduates accepted into an Accelerated 4+1 B.S./M.S. track under Clause "
                        "REG-10.3 may carry forward at most six (6) double-counted 500-level credits taken as seniors with grade B+ (3.30) "
                        "or higher."
                    ),
                    "details": [
                        "Doctoral candidates entering with a completed external M.S. may petition to waive up to 24 breadth course credits.",
                    ],
                },
            ],
            "table": {
                "caption": "Table GRAD-1.1: Graduate Degree Programs Credit, GPA & Transfer Benchmarks",
                "headers": ["Program Track", "Total Degree Credits", "Min Graduation GPA", "Max Transfer / 4+1 Credits", "Max Time to Degree"],
                "rows": [
                    ["M.S. (Thesis Option)", "30 cr (24 course + 6 MS thesis)", "3.00 (no C-)", "9 transfer cr (6 cr 4+1)", "5 calendar years"],
                    ["M.S. (Non-Thesis)", "33 graduate course credits", "3.00 (no C-)", "9 transfer cr (6 cr 4+1)", "5 calendar years"],
                    ["Ph.D. Program", "72 cr (incl. dissertation)", "3.00 + Candidacy", "Up to 24 M.S. waiver cr", "7 years (10 part-time)"],
                ],
            },
        },
        {
            "heading": "SECTION GRAD-2: PHD MILESTONES, QUALIFYING EXAMS & DISSERTATION DEFENSE",
            "intro": (
                "Doctoral progression proceeds through three evaluated milestones: Qualifying Examinations, Dissertation Proposal "
                "Admission to Candidacy, and Final Public Oral Dissertation Defense."
            ),
            "clauses": [
                {
                    "title": "Clause GRAD-2.1 - Doctoral Qualifying Examinations and Attempt Limits",
                    "body": (
                        "Full-time Ph.D. students must pass comprehensive Departmental Qualifying Examinations covering core theory and "
                        "systems breadth no later than the end of their fourth regular semester in residence. Students who do not pass on "
                        "the initial sitting are permitted one mandatory retake examination scheduled prior to the start of the fifth "
                        "semester. Failure on the second Qualifying Examination attempt results in mandatory exit from the doctoral program, "
                        "though students in good >= 3.00 standing may complete a terminal Non-Thesis Master's degree (33 credits)."
                    ),
                    "details": [
                        "Qualifying exam grading outcomes (Pass, Conditional Pass with remedial seminar, or Retake) issue within 15 business days.",
                    ],
                },
                {
                    "title": "Clause GRAD-2.2 - Dissertation Proposal, Committee Composition & Candidacy",
                    "body": (
                        "Within twelve (12) months of passing Qualifying Examinations, the student must constitute a Dissertation "
                        "Committee comprising at least four (4) doctoral faculty members: the primary Faculty Advisor (Chair), two "
                        "tenured/tenure-track department members, and one External Reader from outside the student's home department "
                        "(or outside the university with Graduate Dean approval). Passing the written Dissertation Proposal and closed "
                        "oral prospectus defense formally elevates the student to Ph.D. Candidate (ABD) status."
                    ),
                    "details": [
                        "Students must submit written Dissertation Proposal drafts to committee members >= fourteen (14) calendar days pre-defense.",
                    ],
                },
                {
                    "title": "Clause GRAD-2.3 - Final Oral Defense, Quorum, and Institutional Deposit",
                    "body": (
                        "Ph.D. candidates must distribute the completed dissertation draft at least twenty-one (21) calendar days prior "
                        "to the Public Oral Defense and post campus-wide notice seven (7) days in advance. All four Dissertation "
                        "Committee members must participate synchronously (at most one member may join via encrypted video link). Approval "
                        "requires unanimous affirmative sign-off—or at most one dissenting vote excluding the Chair—followed by ETD "
                        "electronic PDF deposit in the Digital Archive prior to the semester conferral deadline."
                    ),
                    "details": [
                        "Delayed public release embargoes (12 or 24 months) require joint advisor and Technology Transfer Office sign-off.",
                    ],
                },
            ],
            "table": {
                "caption": "Table GRAD-2.1: Ph.D. Progression Milestones, Committee Quorums & Deadlines",
                "headers": ["Doctoral Milestone", "Latest Deadline", "Committee Requirement", "Retake / Pass Rule", "Consequence of Non-Completion"],
                "rows": [
                    ["Qualifying Exam", "End of Semester 4", "3 Dept Exam Faculty", "Max 2 attempts", "Exit PhD / Optional Terminal M.S."],
                    ["Dissertation Proposal", "12 mos post-Quals", "4 Members (1 External)", "Oral prospectus pass", "Loss of Post-Quals Stipend Step"],
                    ["Annual Progress Audit", "Every May 15", "Advisor + Grad Chair", "Written Annual Review", "Hold on Fall Funding Renewal"],
                    ["Final Oral Defense", "21 days draft notice", "All 4 Members Present", "Unanimous or <= 1 dissent", "Revise & Re-defend within 6 mos"],
                ],
            },
        },
        {
            "heading": "SECTION GRAD-3: GRADUATE FELLOWSHIPS, ASSISTANTSHIPS & FAMILY LEAVE",
            "intro": (
                "Sponsored Graduate Research Assistantships (GRAs), Teaching Assistantships (GTAs), and Dean's Doctoral "
                "Fellowships provide tuition remission, monthly living stipends, and subsidized individual student health insurance."
            ),
            "clauses": [
                {
                    "title": "Clause GRAD-3.1 - Stipend Rates, Full Tuition Remission & Health Insurance",
                    "body": (
                        "Doctoral fellows and 20-hour-per-week GRAs/GTAs receive 100% graduate tuition remission alongside an academic "
                        "nine-month stipend of thirty-three thousand six hundred dollars ($33,600) pre-candidacy ($3,733/month) and "
                        "thirty-seven thousand two hundred dollars ($37,200) post-candidacy upon passing Proposal Defense (GRAD-2.2). "
                        "The University covers eighty-five percent (85%) of the single-student Comprehensive Health Insurance premium "
                        "($3,400 institutional subsidy; student pays remaining $600/year across Fall/Spring bursar bills)."
                    ),
                    "details": [
                        "Master's hourly graders and part-time 10-hour M.S. assistants qualify for pro-rated 50% tuition remission without stipend step-ups.",
                        "Funded assistants remain bound by the 20-hour term employment limit unless summer 40-hour full-time research support is contracted.",
                    ],
                },
                {
                    "title": "Clause GRAD-3.2 - Paid Doctoral Parental Accommodation & Medical Relief",
                    "body": (
                        "Full-time funded Ph.D. students experiencing childbirth, adoption placement, or acute personal hospitalization "
                        "receive up to eight (8) consecutive weeks of Paid Parental/Medical Accommodation at 100% continuation of GTA/GRA "
                        "stipend and health benefits with full relief from teaching and lab duties. Approved Parental Accommodation also "
                        "automatically grants a one-year extension on Qualifying Exam (GRAD-2.1) and maximum degree time clocks."
                    ),
                    "details": [
                        "Petitions should be submitted to the Graduate Dean at least thirty (30) days before anticipated leave when foreseeable.",
                    ],
                },
            ],
            "table": {
                "caption": "Table GRAD-3.1: Funded Graduate Appointment Packages (AY 2026-2027)",
                "headers": ["Appointment Tier", "Weekly Commitment", "Annual Base Stipend", "Tuition Remission", "Health Insurance Subsidy"],
                "rows": [
                    ["Ph.D. Pre-Candidacy (GTA/GRA)", "20 hrs / week avg", "$33,600 (9-mo) + Sum opt", "100% Tuition Waived", "85% Institutional Subsidy"],
                    ["Ph.D. Candidate (ABD Step-Up)", "20 hrs / week avg", "$37,200 (9-mo) + Sum opt", "100% Tuition Waived", "85% Institutional Subsidy"],
                    ["Dean's Doctoral Fellow", "Full Research Protected", "$42,000 (12-month)", "100% Tuition + Fees", "100% Premium Covered"],
                    ["M.S. Teaching Fellow (Part-Time)", "10 hrs / week", "$11,500 / academic yr", "50% Tuition Waived", "Access at Student Group Rate"],
                ],
            },
        },
        {
            "heading": "SECTION GRAD-4: RESEARCH DATA ARCHIVING, INVENTIONS & PATENT ROYALTIES",
            "intro": (
                "Clear Intellectual Property (IP) and reproducible software-retention policies promote open academic dissemination "
                "while protecting patentable laboratory discoveries generated using university resources."
            ),
            "clauses": [
                {
                    "title": "Clause GRAD-4.1 - Mandatory Disclosure and Patent Net Royalty Split",
                    "body": (
                        "Any invention, bio-assay, or hardware design conceived using substantial university grant funds, sponsored "
                        "HPCC resources (`IT-5.2`), or dedicated laboratory equipment must be disclosed in writing to the Office of "
                        "Technology Transfer prior to public conference talk or journal preprint upload. After recovering direct patent "
                        "prosecution expenses, Net Licensing Royalties are distributed dynamically: forty percent (40%) directly to the "
                        "named Inventors (including student co-inventors), thirty percent (30%) to the Inventors' Home Department/Lab, "
                        "and thirty percent (30%) to the University Innovation Endowment."
                    ),
                    "details": [
                        "Traditional scholarly books, lecture notes, and open-source capstone coursework without patentable sponsor claims remain author-owned (matching SYL-6.1).",
                    ],
                },
                {
                    "title": "Clause GRAD-4.2 - Minimum Five-Year Research Data Retention & IRB Destruction",
                    "body": (
                        "Principal Investigators must retain raw experimental logs, model training code, and de-identified statistical "
                        "reproducibility datasets in institutional `/projects` storage for at least five (5) years following final grant "
                        "closeout or publication. However, personally identifiable Level 3/4 human-subjects interview tapes regulated by "
                        "IRB-4.2 and IT-5.3 must be cryptographically wiped strictly on the IRB protocol's approved destruction date."
                    ),
                    "details": [
                        "Departing Ph.D. graduates must transfer primary custody of lab grant datasets to their PI via Exit Checklist GRAD-90.",
                    ],
                },
            ],
            "table": {
                "caption": "Table GRAD-4.1: University Patent Net Royalty Revenue Distribution",
                "headers": ["Stakeholder Group", "Net Royalty Share", "Prerequisite Condition", "Distribution Cadence", "Eligibility Notes"],
                "rows": [
                    ["Named Creators / Inventors", "40% of Net Proceeds", "Executed IP Assignment & Disclosure", "Annual (October 15)", "Student co-inventors keep share post-grad"],
                    ["Sponsoring Academic Lab & Dept", "30% of Net Proceeds", "Active Research Account", "Annual (October 15)", "15% Lab PI / 15% Dept Fund"],
                    ["University Research Endowment", "30% of Net Proceeds", "Post-prosecution cost recovery", "Annual (October 15)", "Funds Seed & Travel Grants (FIN-6.2)"],
                ],
            },
        },
        {
            "heading": "SECTION GRAD-5: GRADUATE MENTORING COMPACT & POSTDOCTORAL GUIDELINES",
            "intro": (
                "Written annual Individual Development Plans (IDPs) align faculty mentorship expectations, authorship credit, "
                "career preparation, and conference travel across all graduate programs."
            ),
            "clauses": [
                {
                    "title": "Clause GRAD-5.1 - Annual Individual Development Plan (IDP) and Authorship Standards",
                    "body": (
                        "Every doctoral and thesis Master's student must conduct an annual Individual Development Plan (IDP) review with "
                        "their faculty advisor by May 15. Manuscript authorship order must reflect substantive intellectual contribution "
                        "established transparently before manuscript drafting; administrative funding acquisition alone without writing or "
                        "technical analysis cannot supersede first-author claims of the lead graduate experimentalist."
                    ),
                    "details": [
                        "Advisor-advisee authorship or funding disputes escalate confidentially to the Graduate Dean and University Ombuds (REG-14.2).",
                    ],
                },
                {
                    "title": "Clause GRAD-5.2 - Postdoctoral Scholar Minimum Salary and Professional Protection",
                    "body": (
                        "Postdoctoral fellows appointed under external grants must receive a minimum annual salary aligned with the "
                        "NIH/NSF base floor of sixty-one thousand dollars ($61,000), twenty (20) percent protected independent career-"
                        "development time, and guaranteed 90-day written non-renewal notice when multi-year grants conclude."
                    ),
                    "details": [
                        "Maximum cumulative postdoctoral scholar appointment duration at Northbridge is capped at five (5) years.",
                    ],
                },
            ],
        },
        {
            "heading": "SECTION GRAD-6: EXTERNAL FELLOWSHIP TOP-UPS & ACADEMIC CALENDAR MILESTONES",
            "intro": (
                "Graduate recipients of competitive federal fellowships receive institutional stipend supplementation and health "
                "subsidy parity alongside fixed annual conferral cutoff dates."
            ),
            "clauses": [
                {
                    "title": "Clause GRAD-6.1 - NSF GRFP & External Fellowship Incentive Top-Up Bonus",
                    "body": (
                        "Doctoral students winning nationally competitive portable fellowships (including NSF GRFP, NDSEG, GEM, or "
                        "NIH F31 awards) receive an automatic institutional Supplemental Top-Up Bonus of four thousand dollars ($4,000) "
                        "per active fellowship tenure year above the base stipend or external award, whichever yields higher total "
                        "compensation, plus full waiver of mandatory graduate student activity and health fees. Fellows also receive a "
                        "$1,500 annual Research Equipment & Travel Allowance matching FIN-6.2."
                    ),
                    "details": [
                        "Awardees must provide fellowship activation letters to the Graduate Financial Office by August 1 for Fall payroll setup.",
                    ],
                },
                {
                    "title": "Clause GRAD-6.2 - Terminal Master's & Ph.D. Graduation Deposit Cutoffs",
                    "body": (
                        "Candidates targeting May Commencement must file Application for Graduate Degree Conferral by December 15, "
                        "complete Final Oral Defense (GRAD-2.3) no later than April 10, and obtain Digital Archive approval by April 24. "
                        "Missing archive deposit after April 24 shifts formal degree conferral automatically to August without extra "
                        "summer DISS 700 tuition if all revisions are submitted within thirty calendar days."
                    ),
                    "details": [
                        "August and December degree cycles observe parallel defense cutoffs of July 18 and November 25 respectively.",
                    ],
                },
            ],
        },
    ],
}
