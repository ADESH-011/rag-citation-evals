"""Specification for reg_academic_code_2026.pdf (Academic Regulations & Governance Code Addendum)."""

DOC_SPEC = {
    "filename": "reg_academic_code_2026.pdf",
    "doc_code": "REG-ADD-2026-V2",
    "header_title": "Northbridge University | Academic Regulations & Governance Code (2026-2027)",
    "footer_left": "Office of the University Registrar — Official Policy Document REG-ADD-2026-V2",
    "title": "NORTHBRIDGE UNIVERSITY ACADEMIC REGULATIONS & GOVERNANCE ADDENDUM",
    "subtitle": "Sections 7-14: Academic Standing, Transfer Credits, Examinations, Honors & Appeals | Effective AY 2026-2027",
    "sections": [
        {
            "heading": "SECTION 7: ACADEMIC STANDING, PROBATION, SUSPENSION, AND READMISSION",
            "intro": (
                "Northbridge University monitors cumulative and term grade point averages at the conclusion of every Fall, "
                "Spring, and Summer grading cycle. Academic standing determinations govern continued enrollment eligibility, "
                "semester credit caps, co-curricular participation, and scholarship continuation across all degree programs."
            ),
            "clauses": [
                {
                    "title": "Clause REG-7.1 - Academic Standing Classifications and Warning Thresholds",
                    "body": (
                        "Good Academic Standing requires maintaining a cumulative institutional GPA of at least 2.00 across all "
                        "attempted graded coursework, with undergraduate engineering and computer science majors additionally "
                        "subject to a 2.25 technical core benchmark for upper-division progression. When a student's cumulative GPA "
                        "falls into the range of 1.75 to 1.99 for the first time, the Registrar places the student on Academic "
                        "Warning. Academic Warning is an internal advising status that does not appear on external official "
                        "transcripts, provided the student completes two mandatory progress check-ins with their faculty advisor "
                        "before midterms. Academic Probation is formally imposed whenever a student's cumulative GPA drops below "
                        "1.75, or whenever a student remains below 2.00 for two consecutive regular academic semesters."
                    ),
                    "details": [
                        "Term-end standing reviews finalize five (5) business days after final grade submission closes.",
                        "Approved grade forgiveness retakes under Clause 3.3 trigger an automatic standing recalculation.",
                        "Academic Probation notations appear internally on degree audits and financial aid SAP clearance forms.",
                    ],
                },
                {
                    "title": "Clause REG-7.2 - Probation Credit Cap, Co-Curricular Limits, and Recovery Milestones",
                    "body": (
                        "Students placed on Academic Probation are restricted to a maximum course load of fourteen (14) credit hours "
                        "per semester, overriding the standard twelve-to-eighteen credit range and overload exceptions defined in "
                        "Clause 2.4. During any probationary term, a student may not hold elected executive office in Student "
                        "Government, serve as an editor-in-chief of university media, or serve as varsity team captain, though regular "
                        "club membership remains permitted. To regain Good Academic Standing, a probationary student must earn a "
                        "minimum semester GPA of 2.10 in the next regular term while passing at least seventy-five percent (75%) of "
                        "attempted credit hours, eliminating all unapproved incomplete grades before week six."
                    ),
                    "details": [
                        "Students violating the 14-credit probation cap have highest-numbered elective courses administratively dropped.",
                        "Probationary students must attend four hours of peer-assisted academic tutoring monthly at the Learning Commons.",
                        "Financial aid eligibility during probation is separately evaluated against Satisfactory Academic Progress (Clause FIN-3.1).",
                    ],
                },
                {
                    "title": "Clause REG-7.3 - Academic Suspension and Permanent Academic Dismissal",
                    "body": (
                        "If a student on Academic Probation fails to raise their cumulative GPA to at least 1.85 after two consecutive "
                        "probationary terms, or earns a single-semester GPA strictly below 1.00 during any probationary term, the "
                        "University places the student on Mandatory Academic Suspension. A first Academic Suspension lasts one full "
                        "academic year (two regular semesters, Fall and Spring, excluding optional Summer sessions). Any student "
                        "readmitted following a first suspension who subsequently meets suspension criteria a second time receives "
                        "Permanent Academic Dismissal. Dismissed students may not re-enroll in any degree or certificate track at the "
                        "university for a minimum of five years."
                    ),
                    "details": [
                        "On-campus housing contracts and campus meal plans terminate within 72 hours of final suspension confirmation.",
                        "Students suspended solely for a fall-term medical crisis may petition retroactively via Clause 2.3 within 30 days.",
                        "Permanent dismissal appeals are heard solely by the Provost's Executive Appeals Board within ten business days.",
                    ],
                },
                {
                    "title": "Clause REG-7.4 - Readmission Petition Procedures After Academic Suspension",
                    "body": (
                        "Former students seeking readmission after completing a mandatory one-year Academic Suspension must submit a "
                        "formal Readmission Packet to the Committee on Academic Standing at least sixty (60) calendar days before the "
                        "first day of instruction of the target term. Applicants must demonstrate renewed academic readiness by "
                        "completing at least twelve (12) transferable semester credit hours at an accredited external college or "
                        "university with a minimum letter grade of B (3.00) in every course attempted during the separation period. The "
                        "packet must include certified external transcripts, a two-page analytical statement diagnosing prior academic "
                        "barriers, and a structured four-semester graduation plan countersigned by the major department chair."
                    ),
                    "details": [
                        "Approved readmitted students re-enter on Final Probation Status with a 13-credit cap for their return semester.",
                        "Non-degree summer evening enrollment at Northbridge does not waive the external 12-credit validation rule.",
                        "Readmission application fee is sixty-five dollars ($65), waived for Pell-eligible returning veterans.",
                    ],
                },
            ],
            "table": {
                "caption": "Table 7.1: Academic Standing GPA Thresholds, Credit Caps, and Required Recovery Targets",
                "headers": ["Standing Tier", "Cumulative GPA Rule", "Max Term Credits", "Recovery Target", "Transcript Notation"],
                "rows": [
                    ["Good Standing", "2.00 or higher", "18 (21 w/ 3.50 GPA)", "Maintain >= 2.00", "None (Good Standing)"],
                    ["Academic Warning", "1.75 - 1.99 (1st term)", "16 credits max", "Term GPA >= 2.00", "Internal Advising Only"],
                    ["Academic Probation", "< 1.75 or 2 terms < 2.00", "14 credits max", "Term GPA >= 2.10", "Academic Probation"],
                    ["Academic Suspension", "2 prob. terms < 1.85 / < 1.00 term", "0 (1-Year Separation)", "12 external cr >= B", "Academic Suspension"],
                    ["Permanent Dismissal", "Post-suspension probation failure", "0 (Permanent Bar)", "5-Year Moratorium", "Academic Dismissal"],
                ],
            },
        },
        {
            "heading": "SECTION 8: TRANSFER CREDIT, AP/IB EQUIVALENCY, AND CREDIT BY EXAM",
            "intro": (
                "Students matriculating with prior university coursework or recognized national secondary examinations may apply "
                "evaluated transfer credits toward undergraduate degree totals subject to residency, recency, and minimum grade "
                "standards enforced by the Office of Admissions and Academic Senate Curriculum Committee."
            ),
            "clauses": [
                {
                    "title": "Clause REG-8.1 - Institutional Transfer Credit Maximums by Source Type",
                    "body": (
                        "Northbridge University accepts a maximum of sixty (60) semester credit hours from regionally accredited "
                        "two-year community or junior colleges toward any bachelor's degree. Students transferring from accredited "
                        "four-year universities may apply up to seventy-five (75) cumulative transfer credits, provided all upper-"
                        "division major capstone credits and final senior residency requirements under Clause 5.3 (30 of final 36 credits) "
                        "are still fulfilled in direct residence at the home campus. Technical vocational certificates and non-credit "
                        "continuing education units (CEUs) are ineligible for academic degree equivalency."
                    ),
                    "details": [
                        "Courses completed more than ten (10) years prior require department chair currency review for STEM sequences.",
                        "Quarter-system transfer credits convert to semester credits by multiplying quarter hours by two-thirds (0.667).",
                        "Currently enrolled undergraduates wishing to take summer transient courses elsewhere must file Form TR-22 prior to enrollment.",
                    ],
                },
                {
                    "title": "Clause REG-8.2 - Minimum Transferable Grade and Institutional GPA Exclusion",
                    "body": (
                        "Transfer credit is granted exclusively for courses in which the student earned a final grade of C (2.00 on a "
                        "4.00 scale) or higher. Grades of C-minus (1.70), D, or Pass/Satisfactory where the sending institution defines "
                        "Pass as below C quality do not transfer for degree or prerequisite credit. Although accepted transfer credits "
                        "count toward the 120-credit graduation threshold, numeric grades earned at external institutions never enter "
                        "Northbridge's cumulative or major GPA calculations, appearing solely with a 'T' designation on official records."
                    ),
                    "details": [
                        "Foreign university transcripts require a course-by-course NACES-member credential evaluation report.",
                        "Duplicate course retakes at an external school cannot overwrite an existing failing grade recorded at Northbridge.",
                    ],
                },
                {
                    "title": "Clause REG-8.3 - Advanced Placement (AP), IB, and Cambridge A-Level Credit",
                    "body": (
                        "Incoming first-year students may receive degree credit for College Board Advanced Placement (AP) scores of "
                        "4 or 5 across approved STEM, humanities, and social science exams; a score of 3 on AP Calculus BC qualifies "
                        "solely for Calculus I credit if the AB subscore equals 4 or higher. International Baccalaureate (IB) students "
                        "qualify for course credit exclusively with Higher Level (HL) examination scores of 5, 6, or 7; IB Standard Level "
                        "(SL) exams never carry credit regardless of score. Total combined credit granted from AP, IB, Cambridge "
                        "A-Level, and CLEP examinations may not exceed thirty (30) semester credit hours."
                    ),
                    "details": [
                        "Official score reports must reach the Registrar prior to the end of the student's second enrolled semester.",
                        "Students who enroll in and pass an equivalent college course forfeit duplicative AP/IB credit automatically.",
                    ],
                },
                {
                    "title": "Clause REG-8.4 - Departmental Credit by Examination (Challenge Exams)",
                    "body": (
                        "Matriculated students demonstrating prior mastery of introductory 100-level or 200-level subject matter may "
                        "petition the relevant department to sit for a comprehensive Challenge Examination during the first three weeks "
                        "of any semester. Each challenge attempt carries a non-refundable administrative examination fee of one hundred "
                        "twenty-five dollars ($125). A passing score of seventy-five percent (75%) or higher awards full course credit "
                        "annotated as 'CR' without GPA weight, whereas an unsuccessful score leaves no failing entry on the transcript. A "
                        "student may challenge any specific course at most once and may never challenge a course previously audited or failed."
                    ),
                    "details": [
                        "Laboratory courses, senior seminars, and writing-intensive studio courses are excluded from challenge testing.",
                        "Credits earned via Departmental Challenge Examination do not satisfy senior residency under Clause 5.3.",
                    ],
                },
            ],
            "table": {
                "caption": "Table 8.1: Transfer, AP, IB, and Exam Credit Caps and Minimum Thresholds",
                "headers": ["Credit Source", "Minimum Qualifying Score/Grade", "Maximum Allowed Credits", "Counts Toward GPA?", "Counts in Residency?"],
                "rows": [
                    ["2-Year Community College", "Letter Grade C (2.00) or higher", "60 semester credits", "No ('T' marker)", "No"],
                    ["4-Year Accredited College", "Letter Grade C (2.00) or higher", "75 semester credits", "No ('T' marker)", "No"],
                    ["AP Examinations", "Score 4 or 5 (Calc BC subscore rule)", "30 combined exam cr", "No ('AP' marker)", "No"],
                    ["IB Higher Level (HL)", "Score 5, 6, or 7 (HL only; no SL)", "30 combined exam cr", "No ('IB' marker)", "No"],
                    ["Challenge Exam", "75% or higher ($125 exam fee)", "12 credits (1 try/course)", "No ('CR' marker)", "No"],
                ],
            },
        },
        {
            "heading": "SECTION 9: EXAMINATION CONDUCT, DEFERRED FINALS, AND ACCOMMODATIONS",
            "intro": (
                "Summative final examinations occur during the official seven-day Final Assessment Period designated in the "
                "University Academic Calendar. Strict proctoring, conflict resolution, and accessibility scheduling rules safeguard "
                "examination equity across departments."
            ),
            "clauses": [
                {
                    "title": "Clause REG-9.1 - Final Examination Scheduling Conflict Resolution",
                    "body": (
                        "No student is required to write three (3) or more scheduled final examinations within any rolling twenty-four "
                        "(24) hour period, nor two examinations scheduled at the identical clock hour. When such an exam cluster or "
                        "simultaneous overlap occurs, the student is entitled to reschedule the middle examination or the examination in "
                        "the highest-enrollment multi-section course. Students must submit Final Exam Conflict Form EX-104 to the "
                        "Office of Scheduling and Testing at least ten (10) business days prior to the published start of finals week."
                    ),
                    "details": [
                        "Take-home exams with a >= 48-hour completion window do not trigger the 24-hour three-exam conflict rule.",
                        "Instructors may not unilaterally move an official registrar-scheduled final exam without written Dean consent.",
                    ],
                },
                {
                    "title": "Clause REG-9.2 - Deferred Final Examinations and Bereavement Leave",
                    "body": (
                        "Students prevented from attending a scheduled final examination due to verified acute illness, court subpoena, "
                        "military deployment, or bereavement of an immediate family member may request a Deferred Examination ('DEF') by "
                        "submitting documentation to Academic Advising within seventy-two (72) hours of the missed examination. "
                        "Deferred examinations must be completed during the official Makeup Examination Window spanning the first ten (10) "
                        "instructional days of the immediately following regular semester. Unresolved 'DEF' marks automatically convert to "
                        "a failing grade of 'F' after the tenth instructional day unless an extended medical incomplete is granted."
                    ),
                    "details": [
                        "Travel itineraries, oversleeping, or non-academic employment shifts do not qualify for deferred examination status.",
                        "Bereavement leave guarantees up to five (5) consecutive excused instructional days plus automatic deferral rights.",
                    ],
                },
                {
                    "title": "Clause REG-9.3 - Examination Room Identity and Prohibited Devices",
                    "body": (
                        "Every examinee must present a physical government photo ID or official University ID card upon entering an "
                        "examination venue and sign the proctor attendance roster. Smartwatches, fitness bands with displays, mobile "
                        "telephones, wireless earbuds, and programmable Wi-Fi calculators must be powered completely off and stowed inside "
                        "sealed personal bags beneath the desk before test booklets are distributed. Possession of an active wearable or "
                        "concealed electronic note device during an exam constitutes a major academic integrity violation under Clause 1.2."
                    ),
                    "details": [
                        "Instructors permitting open-note or scientific non-graphing calculators must state exact model rules on the syllabus.",
                        "Examinees arriving more than thirty (30) minutes after exam start are barred from seating once the first test leaves the room.",
                    ],
                },
                {
                    "title": "Clause REG-9.4 - Accessibility Accommodations and Extended Testing Windows",
                    "body": (
                        "Students approved by the Office of Accessibility Services (OAS) for extended examination time (typically 1.5x or "
                        "2.0x standard duration), screen-reader software, enlarged print, or reduced-distraction private proctoring must "
                        "transmit their current-term Accommodation Letter to each instructor and reserve Testing Center seating at least "
                        "seven (7) business days before each quiz or final exam. Accommodations operate prospectively upon formal notice "
                        "and cannot retroactively void previously graded assessments completed without notice."
                    ),
                    "details": [
                        "OAS Testing Center hours extend from 7:30 AM to 9:00 PM during midterms and final assessment week.",
                        "Disputes regarding feasibility of hands-on laboratory accommodations are mediated by the ADA Compliance Officer within 3 days.",
                    ],
                },
            ],
        },
        {
            "heading": "SECTION 10: DUAL MAJORS, MINORS, AND UNDERGRADUATE GRADUATE ENROLLMENT",
            "intro": (
                "Interdisciplinary academic combinations allow qualified undergraduates to pair foundational majors with complementary "
                "majors, specialized minors, or early graduate-level coursework under structured credit non-overlap safeguards."
            ),
            "clauses": [
                {
                    "title": "Clause REG-10.1 - Dual Majors Versus Dual Bachelor's Degrees",
                    "body": (
                        "A student completing two majors within a single bachelor's credential earns one diploma with both majors "
                        "inscribed on the transcript (a Dual Major), requiring at least 120 total credits and a minimum 2.75 cumulative "
                        "GPA at declaration. No more than two upper-division courses (up to 6 credit hours) may overlap or double-count "
                        "between major core requirements of a Dual Major. By contrast, earning two distinct baccalaureate diplomas "
                        "simultaneously (a Dual Degree, such as a B.S. and a B.A.) requires completing a minimum of one hundred fifty "
                        "(150) total credit hours including thirty (30) unique credits beyond the first degree."
                    ),
                    "details": [
                        "Dual Major applications must be filed prior to completing 90 cumulative earned credits.",
                        "Students dropping one major of a Dual Major automatically clear graduation for the remaining single major if requirements match.",
                    ],
                },
                {
                    "title": "Clause REG-10.2 - Academic Minor Structure and Non-Overlap Rule",
                    "body": (
                        "An official Academic Minor comprises eighteen (18) to twenty-four (24) credit hours defined by the sponsoring "
                        "department, requiring a minimum cumulative GPA of 2.00 specifically across minor coursework for conferral. At "
                        "least nine (9) upper-division credit hours applied toward a minor must remain wholly distinct and may not count "
                        "simultaneously toward the student's primary major core requirements. Minors cannot be awarded retroactively after "
                        "a bachelor's degree has already been conferred by the Registrar."
                    ),
                    "details": [
                        "Introductory prerequisite courses shared across General Education may satisfy minor prerequisites without breaking the 9-credit rule.",
                        "Students may declare a maximum of two official academic minors alongside any primary major.",
                    ],
                },
                {
                    "title": "Clause REG-10.3 - Accelerated Enrollment in 500-Level Graduate Courses",
                    "body": (
                        "Undergraduate seniors who have completed at least ninety (90) semester credits with a cumulative GPA of 3.30 or "
                        "higher may petition to register for up to six (6) credit hours of 500-level graduate coursework during their "
                        "senior year. Tuition remains billed at standard undergraduate rates unless enrolled in a post-baccalaureate "
                        "certificate. Up to six (6) graduate credits completed with a grade of B+ (3.30) or higher may double-count "
                        "toward an approved Northbridge Accelerated Master's (4+1) degree program upon formal graduate admission."
                    ),
                    "details": [
                        "Enrollment requires written endorsement from both the course instructor and the Graduate Program Director.",
                        "Undergraduate students earning below B+ in a 500-level course retain undergraduate elective credit only; it cannot transfer to MS degree audits.",
                    ],
                },
            ],
        },
        {
            "heading": "SECTION 11: UNDERGRADUATE HONORS THESIS AND COMMENCEMENT HONORS",
            "intro": (
                "Northbridge University confers institutional Latin Honors and Departmental Distinction to recognize sustained "
                "scholarly excellence, independent empirical research, and integrity across a student's undergraduate career."
            ),
            "clauses": [
                {
                    "title": "Clause REG-11.1 - Institutional Latin Honors GPA Cutoffs and Eligibility",
                    "body": (
                        "Institutional Latin Honors appear on both the commencement diploma and official transcript according to strict "
                        "cumulative Northbridge GPA thresholds calculated exclusively over institutional graded coursework: Summa Cum "
                        "Laude requires a cumulative GPA of 3.90 or higher; Magna Cum Laude requires 3.75 to 3.89; and Cum Laude "
                        "requires 3.55 to 3.74. Eligibility additionally demands at least sixty (60) graded residential credits earned at "
                        "Northbridge, zero unresolved Incomplete ('I') marks, and no record of an academic integrity suspension or "
                        "disciplinary probation sanction under Clause 1.3."
                    ),
                    "details": [
                        "GPA thresholds are evaluated without rounding (e.g., 3.749 receives Cum Laude rather than Magna Cum Laude).",
                        "Transfer GPA marks under Clause REG-8.2 are excluded when verifying institutional Latin Honors eligibility.",
                    ],
                },
                {
                    "title": "Clause REG-11.2 - Senior Honors Thesis Sequence and Public Oral Defense",
                    "body": (
                        "Candidates pursuing Highest Departmental Honors must maintain a major GPA of at least 3.60 and complete the "
                        "two-semester Senior Honors Thesis sequence (HON 498 Proposal & Literature Review followed by HON 499 Thesis "
                        "Research & Writing, totaling 6 credits). Each thesis is evaluated by a three-member Faculty Thesis Committee "
                        "including one external reader from outside the student's primary lab. The public oral thesis defense and final "
                        "bound PDF deposit in the University Digital Archive must occur at least twenty-one (21) calendar days before "
                        "scheduled commencement ceremonies."
                    ),
                    "details": [
                        "The Digital Archive automatically receives an embargo option of up to 24 months for patent-pending theses.",
                        "Summer graduates complete oral defenses no later than July 15 for August conferral.",
                    ],
                },
            ],
            "table": {
                "caption": "Table 11.1: Institutional Latin Honors & Departmental Honors Requirements",
                "headers": ["Honor Designation", "Required Institutional GPA", "Min Residential Graded Credits", "Additional Eligibility Rule", "Transcript Label"],
                "rows": [
                    ["Summa Cum Laude", "3.90 or higher (unrounded)", "60 institutional credits", "Clean Honor Record; no 'I'", "Summa Cum Laude"],
                    ["Magna Cum Laude", "3.75 - 3.89 (unrounded)", "60 institutional credits", "Clean Honor Record; no 'I'", "Magna Cum Laude"],
                    ["Cum Laude", "3.55 - 3.74 (unrounded)", "60 institutional credits", "Clean Honor Record; no 'I'", "Cum Laude"],
                    ["Departmental Honors", "Major GPA >= 3.60", "HON 498 + HON 499 (6 cr)", "Public defense >= 21 days pre-grad", "Honors in Major"],
                ],
            },
        },
        {
            "heading": "SECTION 12: CO-OP, PRACTICUM, AND EXTERNAL INTERNSHIP GOVERNANCE",
            "intro": (
                "Experiential work terms integrate supervised industry or clinical training into degree pathways while preserving "
                "continuous student enrollment, visa compliance, and student loan grace protections."
            ),
            "clauses": [
                {
                    "title": "Clause REG-12.1 - Full-Time Co-op Registration and Continuous Enrollment Protection",
                    "body": (
                        "Students participating in an approved full-time Cooperative Education placement working at least thirty-five "
                        "(35) hours per week for a minimum of fourteen (14) consecutive weeks register for COOP 300 (zero degree credits). "
                        "Registration in COOP 300 certifies full-time student status to financial loan servicers, health insurers, and "
                        "international visa officers without triggering the two-semester Leave of Absence timer in Clause 4.3. Students "
                        "enrolled in COOP 300 pay a flat administrative coordination fee of three hundred fifty dollars ($350) per term "
                        "in lieu of full-time per-credit tuition."
                    ),
                    "details": [
                        "International F-1 students must secure Curricular Practical Training (CPT) I-20 authorization before start day 1.",
                        "Employers must execute the University Co-op Supervision Agreement before week 2 of the work term.",
                    ],
                },
                {
                    "title": "Clause REG-12.2 - Credit-Bearing Internship Caps and Academic Rigor",
                    "body": (
                        "Academic departments may award up to three (3) free-elective credit hours per semester for structured "
                        "internships requiring at least one hundred thirty-five (135) verified work hours alongside a graded reflective "
                        "portfolio and faculty mentor evaluations. Across an entire bachelor's degree, students may apply a maximum of "
                        "six (6) internship credit hours toward the 120-credit requirement. Paid internships qualify for academic credit "
                        "only when tasks demonstrate new technical skill progression rather than routine clerical duties."
                    ),
                    "details": [
                        "Retroactive credit is never granted for past internships completed without prior learning contract approval.",
                        "Supervised clinical nursing and student-teaching practicums follow specialized accreditation hour rules.",
                    ],
                },
            ],
        },
        {
            "heading": "SECTION 13: FERPA PRIVACY, RECORDS ACCESS, AND DIRECTORY OPT-OUT",
            "intro": (
                "Under the Family Educational Rights and Privacy Act (FERPA), Northbridge University protects personally identifiable "
                "educational records from unauthorized third-party disclosure upon enrollment."
            ),
            "clauses": [
                {
                    "title": "Clause REG-13.1 - Directory Information Confidentiality Hold",
                    "body": (
                        "While the university defines student name, major, dates of attendance, institutional email, and earned degrees "
                        "as releasable Directory Information, any student may impose a Confidentiality Hold by submitting Form REG-88 "
                        "to the Registrar prior to calendar day fifteen (15) of any term. Once active, the university withholds all "
                        "enrollment confirmation, Dean's List mentions, and printed commencement listing unless a statutory exception or "
                        "signed student release applies. Confidentiality holds remain in effect continuously until revoked in writing."
                    ),
                    "details": [
                        "Students opting out of Directory Information must execute manual consent forms for employer background checks.",
                    ],
                },
                {
                    "title": "Clause REG-13.2 - Student Record Inspection and Correction Petitions",
                    "body": (
                        "Enrolled and former students have the right to inspect and review their official educational records within "
                        "forty-five (45) calendar days of submitting a written request to the Office of the Registrar. Students who "
                        "believe recorded information is factually inaccurate or misleading may petition for record amendment; if denied, "
                        "the student holds the right to request a formal administrative hearing and append a permanent explanatory "
                        "statement to the disputed file."
                    ),
                    "details": [
                        "Confidential recommendation letters for which a student formally signed a waiver remain exempt from inspection.",
                    ],
                },
            ],
        },
        {
            "heading": "SECTION 14: GRADE APPEALS, GRIEVANCE BOARDS, AND ESCALATION SLAS",
            "intro": (
                "Transparent multi-tier academic grievance procedures protect both instructional judgment and student due process "
                "within clear documentary filing windows."
            ),
            "clauses": [
                {
                    "title": "Clause REG-14.1 - Final Course Grade Appeal Grounds and Timelines",
                    "body": (
                        "Final course grades assigned by an instructor are presumed valid unless challenged on one of three permitted "
                        "grounds: (a) demonstrable mathematical or clerical recording error, (b) arbitrary deviation from grading "
                        "weights stated in the distributed course syllabus, or (c) documented discriminatory or retaliatory bias. "
                        "In Step 1, the student must confer in writing with the course instructor within fifteen (15) business days "
                        "from the first instructional day of the following regular semester. If unresolved, Step 2 requires filing a "
                        "formal Grade Appeal Brief with the Department Chair within ten (10) business days of the instructor's reply."
                    ),
                    "details": [
                        "Retroactive requests to submit late extra credit not offered to the entire class do not constitute valid grounds.",
                        "Instructor failure to reply within 10 business days escalates the case directly to Step 2 Department Chair review.",
                    ],
                },
                {
                    "title": "Clause REG-14.2 - Departmental Review Panel and University Ombudsman Mediation",
                    "body": (
                        "When a Department Chair cannot broker informal resolution within ten (10) business days, the appeal convenes a "
                        "three-member Departmental Grade Review Panel consisting of two tenured or teaching-track faculty members outside "
                        "the contested course and one non-voting student observer nominated by the Student Senate. The panel reviews raw "
                        "grading rubrics and issues a written binding determination within twenty (20) business days. Additionally, the "
                        "Office of the University Ombuds offers confidential non-binding conflict mediation prior to formal filing."
                    ),
                    "details": [
                        "Appeals claiming unlawful harassment or discrimination route concurrently to the Office of Equity Compliance.",
                    ],
                },
            ],
            "table": {
                "caption": "Table 14.1: Student Appeal and Grievance Escalation Timelines",
                "headers": ["Grievance Stage", "Filing Deadline", "Adjudicating Authority", "Response SLA", "Permitted Grounds / Outcome"],
                "rows": [
                    ["Step 1: Instructor Review", "15 business days (next term)", "Course Instructor of Record", "10 business days", "Clerical / rubric error check"],
                    ["Step 2: Chair Petition", "10 business days post-Step 1", "Department Chair", "10 business days", "Informal conciliation or escalate"],
                    ["Step 3: Review Panel", "Upon Chair referral", "2 Faculty + 1 Student Observer", "20 business days", "Binding syllabus equity audit"],
                    ["Integrity Appeal (1.4)", "7 business days post-notice", "Vice Provost Academic Affairs", "15 business days", "Procedural flaw / new evidence"],
                ],
            },
        },
        {
            "heading": "SECTION 15: INDEPENDENT STUDY, CROSS-REGISTRATION & AUDIT POLICIES",
            "intro": (
                "Directed readings, consortium cross-registration, and audited listener enrollments broaden interdisciplinary "
                "curriculum pathways under clear credit and grading boundaries."
            ),
            "clauses": [
                {
                    "title": "Clause REG-15.1 - Directed Reading and Independent Study Contract Limits",
                    "body": (
                        "Undergraduates in good standing (GPA >= 2.50) may complete faculty-supervised Independent Study courses (numbered "
                        "399 or 495, carrying 1 to 4 credits per semester) by submitting an Independent Study Syllabus Contract signed by "
                        "both the supervising faculty sponsor and Department Chair prior to the end of regular Add/Drop (Clause 2.1). "
                        "No more than eight (8) total credit hours of graded Independent Study may count toward major core electives, and "
                        "no single faculty member may supervise more than five independent-study students per semester."
                    ),
                    "details": [
                        "Contracts must detail weekly contact hours (min 3 hrs work/week per credit) and explicit deliverable rubrics.",
                    ],
                },
                {
                    "title": "Clause REG-15.2 - Course Auditing ('AU') and Pass/No-Credit Options",
                    "body": (
                        "Full-time students paying flat tuition may register to Audit ('AU') one non-laboratory lecture course per term "
                        "with instructor permission, incurring zero additional tuition and earning zero academic credit. Independently, "
                        "juniors and seniors (>= 60 earned credits) may elect Pass/Fail ('P'/'NC') grading in at most one free elective "
                        "per semester—capped at twelve (12) lifetime Pass/Fail credits—provided the course is NOT part of General "
                        "Education or any major/minor requirement. Pass ('P') requires earning at least a C- (70%) equivalent under Clause 3.1."
                    ),
                    "details": [
                        "Changes between standard letter grading and Pass/Fail become irrevocable after the 4th academic week.",
                    ],
                },
            ],
        },
        {
            "heading": "SECTION 16: ACADEMIC RENEWAL, RETROACTIVE WITHDRAWALS & STUDY ABROAD",
            "intro": (
                "Special equity provisions govern returning students rebuilding after historical hardship as well as semester-long "
                "international exchanges with partner institutions."
            ),
            "clauses": [
                {
                    "title": "Clause REG-16.1 - Fresh-Start Academic Renewal for Returning Adult Learners",
                    "body": (
                        "Former Northbridge undergraduates returning after a minimum five-year continuous absence may submit a one-time "
                        "Academic Renewal Petition after completing twenty-four (24) consecutive post-return institutional credits with a "
                        "minimum 2.75 GPA. Approved petitions exclude prior failing grades ('D' and 'F') earned during up to two early "
                        "semesters from cumulative GPA calculations while retaining those courses transparently on the official transcript "
                        "with an Academic Renewal annotation."
                    ),
                    "details": [
                        "Coursework excluded under Academic Renewal loses degree credit and cannot satisfy any graduation prerequisite.",
                        "Academic Renewal does NOT erase academic integrity sanctions nor restore federal SAP history under Clause FIN-3.1.",
                    ],
                },
                {
                    "title": "Clause REG-16.2 - Approved Exchange Study Abroad Residency Credit Treatment",
                    "body": (
                        "Credits earned through Northbridge Exchange Partner Universities are pre-evaluated via Course Equivalency Form "
                        "SA-40 before departure and transfer at full semester hour value upon earning grade C equivalent or higher. "
                        "Unlike standard external transfers (Clause REG-8.1/5.3), approved Northbridge-sponsored Exchange Abroad credits "
                        "count toward total degree residency without interrupting institutional honors progression under Clause REG-11.1, "
                        "except that the final semester prior to graduation should ordinarily be spent on the home campus."
                    ),
                    "details": [
                        "Mandatory emergency evacuation insurance of $150/term is billed automatically to all outbound exchange cohorts.",
                    ],
                },
            ],
            "table": {
                "caption": "Table 16.1: Special Transcript Designations & Cumulative GPA Impact Key",
                "headers": ["Transcript Code", "Designation Meaning", "Credits Earned?", "Affects Cum GPA?", "Primary Governing Clause"],
                "rows": [
                    ["W / WM", "Standard / Medical Withdrawal", "No", "No GPA weight", "Clauses 2.2 & 2.3 (SAP FIN-3.1)"],
                    ["FA", "Failure due to Absences (>15%)", "No", "Yes (0.00 like F)", "Clause 4.1"],
                    ["I -> F", "Unresolved Incomplete (>6 wks)", "No until resolved", "Yes if converted F", "Clause 3.2"],
                    ["DEF", "Approved Deferred Final Exam", "Pending (10 days)", "Excluded until sat", "Clause REG-9.2"],
                    ["AU / CR", "Audit / Challenge Exam Credit", "AU: No / CR: Yes", "No GPA weight", "Clauses REG-8.4 & REG-15.2"],
                    ["P / NC", "Elective Pass (C-+) / No Credit", "P: Yes / NC: No", "No GPA weight", "Clause REG-15.2 (max 12 cr)"],
                ],
            },
        },
        {
            "heading": "SECTION 17: ACADEMIC CALENDAR MILESTONES & TRANSCRIPT SERVICES",
            "intro": (
                "Standardized semester deadlines, rush transcript issuance fees, and degree audit verification checkpoints "
                "govern academic transitions across Fall, Spring, and Summer sessions."
            ),
            "clauses": [
                {
                    "title": "Clause REG-17.1 - Official Academic Calendar Deadlines & Add/Drop Synchronization",
                    "body": (
                        "Across each regular fourteen-week semester, instruction begins on Monday of Week 1, regular penalty-free "
                        "Add/Drop (Clause 2.1) closes on Day 12, Pass/Fail switches (Clause REG-15.2) lock at Week 4, midterm progress "
                        "grades post at Week 7, and voluntary course withdrawal with 'W' (Clause 2.2) closes on Friday of Week 8. "
                        "Students failing to clear registration holds exceeding $500 (Clause 6.3) by Day 10 lose active enrollment in "
                        "waitlisted courses automatically."
                    ),
                    "details": [
                        "Reading Period comprises two uninterrupted weekday study days immediately preceding Final Assessment Week.",
                    ],
                },
                {
                    "title": "Clause REG-17.2 - Official Transcript Ordering, Apostilles & Diploma Reprints",
                    "body": (
                        "Certified electronic PDF transcripts issue within two (2) business hours at $8 per request; overnight paper "
                        "courier transcripts carry a $28 express fee, and notarized international Hague Apostille packages cost $45 "
                        "(5-7 business days processing). Consistent with Clause 6.3, transcript requests cannot be fulfilled while an "
                        "unpaid Bursar or Library balance above $500 remains outstanding."
                    ),
                    "details": [
                        "Replacement physical diplomas due to damage or legal name change require notarized affidavit plus a $60 reprinting fee.",
                    ],
                },
            ],
            "table": {
                "caption": "Table 17.1: Standardized 14-Week Semester Regulatory Deadlines Summary",
                "headers": ["Calendar Milestone", "Deadline Timing", "Governing Clause", "Portal / Form", "Post-Deadline Rule"],
                "rows": [
                    ["Tuition Due in Full", "Friday 5 PM pre-Week 1", "Clause 6.1 / FIN-5.1", "Bursar Portal", "$150 late fee; $500 hold"],
                    ["Regular Add/Drop", "Day 12 of Term", "Clause 2.1", "Student Portal", "Course drops as 'W' after Day 12"],
                    ["FERPA Directory Opt-Out", "Day 15 of Term", "Clause REG-13.1", "Form REG-88", "Deferred to subsequent term"],
                    ["Course Withdraw ('W')", "End of Week 8", "Clause 2.2", "Student Portal", "Emergency Med Petition only (2.3)"],
                    ["Graduation Application", ">= 5 mos pre-ceremony", "Clause 5.4 / GRAD-6.2", "Grad Portal", "Deferred to next degree cycle"],
                ],
            },
        },
    ],
}
