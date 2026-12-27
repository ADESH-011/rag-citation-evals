"""Specification for fin_aid_scholarships_2026.pdf (Financial Aid, Bursar & Scholarships Policy)."""

DOC_SPEC = {
    "filename": "fin_aid_scholarships_2026.pdf",
    "doc_code": "FIN-AID-2026-V4",
    "header_title": "Northbridge University | Office of Financial Aid & Student Bursar — Policy Manual (2026-2027)",
    "footer_left": "Office of Student Financial Aid & Scholarships — Policy Manual FIN-AID-2026-V4",
    "title": "FINANCIAL AID, MERIT SCHOLARSHIPS, SAP COMPLIANCE & BURSAR BILLING POLICY",
    "subtitle": "Merit Awards, Satisfactory Academic Progress, Work-Study, Payment Plans & Refunds | AY 2026-2027",
    "sections": [
        {
            "heading": "SECTION FIN-1: MERIT SCHOLARSHIPS AND HONORS FELLOWSHIP GOVERNANCE",
            "intro": (
                "Northbridge University awards institutional merit scholarships upon admission to recognize sustained scholastic "
                "achievement, leadership, and STEM innovation. Renewal criteria are audited annually every May following Spring grading."
            ),
            "clauses": [
                {
                    "title": "Clause FIN-1.1 - Institutional Merit Scholarship Tiers and Annual Awards",
                    "body": (
                        "Four-year renewable merit scholarships are awarded across four tiers: The Presidential Founders Fellowship covers "
                        "full annual tuition ($48,400/year) plus a $3,000 undergraduate research stipend; the Provost Excellence Award "
                        "provides $24,000/year; the Dean's STEM & Humanities Scholarship awards $14,000/year; and the Northbridge "
                        "Achievement Grant provides $7,500/year. Institutional scholarships apply strictly toward Fall and Spring "
                        "undergraduate tuition and cannot convert to cash refunds when external aid covers full tuition."
                    ),
                    "details": [
                        "Merit awards cover a maximum of eight (8) consecutive regular semesters (10 semesters for approved B.Arch/Co-op tracks).",
                        "Approved Study Abroad exchange semesters retain 100% merit portability under Clause FIN-6.2.",
                    ],
                },
                {
                    "title": "Clause FIN-1.2 - Scholarship Renewal GPA and One-Term Merit Grace Probation",
                    "body": (
                        "To renew merit awards automatically, Presidential Founders Fellows must maintain a 3.50 cumulative GPA, Provost "
                        "Excellence recipients must maintain 3.25, Dean's Scholars must maintain 3.00, and Achievement recipients must "
                        "maintain 2.75, while earning at least twenty-four (24) degree credits per academic year. A student whose May GPA "
                        "falls below their tier cutoff—yet remains above 2.00 Good Standing under Clause REG-7.1—receives a one-time "
                        "Scholarship Grace Semester at 100% award funding to restore eligibility. Failure after the grace semester "
                        "reduces or forfeits future merit disbursement."
                    ),
                    "details": [
                        "Students placed on COOP 300 full-time Co-op (Clause REG-12.1) pause their 8-semester scholarship clock cleanly.",
                    ],
                    "scenario": "A Provost Excellence scholar ending Year 1 at 3.10 GPA keeps their $24,000 award for Fall Year 2 under the one-time grace term.",
                },
            ],
            "table": {
                "caption": "Table FIN-1.1: Merit Scholarship Tiers, Annual Values, and Renewal Benchmarks",
                "headers": ["Scholarship Tier", "Annual Award Value", "Renewal Cum GPA", "Min Annual Credits", "Grace Semester Allowed?"],
                "rows": [
                    ["Presidential Founders", "Full Tuition ($48,400) + $3k", "3.50", "24 credits/year", "Yes (1 term >= 3.00)"],
                    ["Provost Excellence", "$24,000 / year", "3.25", "24 credits/year", "Yes (1 term >= 2.00)"],
                    ["Dean's Scholarship", "$14,000 / year", "3.00", "24 credits/year", "Yes (1 term >= 2.00)"],
                    ["Achievement Grant", "$7,500 / year", "2.75", "24 credits/year", "Yes (1 term >= 2.00)"],
                ],
            },
        },
        {
            "heading": "SECTION FIN-2: NEED-BASED GRANTS, FAFSA VERIFICATION & AID PACKAGING",
            "intro": (
                "Federal, state, and university need-based grants bridge demonstrated family financial need computed from the "
                "FAFSA and Institutional CSS Profile without compounding unmanageable student debt."
            ),
            "clauses": [
                {
                    "title": "Clause FIN-2.1 - Priority Filing Deadlines and Federal Verification Audits",
                    "body": (
                        "Returning undergraduates seeking Northbridge Need Grants must file both the FAFSA and University Renewal Aid "
                        "Form by February 15 for the upcoming academic year; incoming first-year priority filing closes January 15. "
                        "Applications flagged for Federal Department of Education Verification must submit IRS Tax Return Transcripts "
                        "and signed household size worksheets within thirty (30) days of portal notice. Aid packages remain tentative "
                        "and do not disburse to tuition accounts until verification review finishes."
                    ),
                    "details": [
                        "Late filings submitted after May 1 receive consideration strictly from residual contingency funds.",
                    ],
                },
                {
                    "title": "Clause FIN-2.2 - Special Circumstances Appeals (Job Loss or Medical Hardship)",
                    "body": (
                        "Families experiencing an involuntary income reduction exceeding twenty percent (20%), unexpected job loss, "
                        "divorce, or uninsured catastrophic medical expenses compared to base tax year filings may submit a Professional "
                        "Judgment Re-Evaluation Petition to Financial Aid Counselors. Supported petitions adjust Expected Family "
                        "Contribution using projected current-year income and issue revised grant offers within fifteen (15) business days."
                    ),
                    "details": [
                        "Consumer credit card debt, discretionary vehicle purchases, or sibling private tuition do not qualify for adjustments.",
                    ],
                },
            ],
        },
        {
            "heading": "SECTION FIN-3: SATISFACTORY ACADEMIC PROGRESS (SAP) COMPLIANCE",
            "intro": (
                "Federal Title IV regulations (34 CFR 668.34) and institutional policy require every financial aid recipient to "
                "meet annual qualitative GPA, quantitative credit pace, and maximum timeframe completion metrics."
            ),
            "clauses": [
                {
                    "title": "Clause FIN-3.1 - Qualitative GPA, 67% Quantitative Pace, and 150% Maximum Timeframe",
                    "body": (
                        "To retain federal grants, loans, work-study, and institutional aid, a student must pass three simultaneous "
                        "Satisfactory Academic Progress (SAP) checks at the end of every Spring term: (1) Qualitative Standard requiring "
                        "at least 1.80 GPA after Year 1 (<= 30 credits) and 2.00 cumulative GPA thereafter (aligning with Good Standing "
                        "in Clause REG-7.1); (2) Quantitative Pace requiring successful completion of at least sixty-seven percent (67%) "
                        "of all cumulative attempted credits; and (3) Maximum Timeframe capping aided attempts at one hundred fifty percent "
                        "(150%) of degree length (180 attempted credits for a 120-credit bachelor's degree)."
                    ),
                    "details": [
                        "Grades of 'W' (Clause 2.2), 'FA' (Clause 4.1), 'I' (Clause 3.2), and 'F' count as attempted but NOT earned credits, lowering SAP pace.",
                        "Approved 'WM' medical withdrawals (Clause 2.3) still count toward federal attempted hours unless omitted via Title IV SAP Appeal.",
                    ],
                    "scenario": "A student attempting 30 credits who earns 18 credits and withdraws ('W') from three 4-credit courses sits at 60% pace—violating the 67% SAP rule.",
                },
                {
                    "title": "Clause FIN-3.2 - SAP Suspension, Academic Plan Appeals, and Aid Reinstatement",
                    "body": (
                        "Students failing any SAP metric after Spring evaluation are placed on Financial Aid Suspension and lose all "
                        "grants and loans for the next term unless an SAP Appeal is approved. Appeals must document verified mitigating "
                        "circumstances (illness, family crisis, or documented learning transition) and attach an advisor-signed Academic "
                        "Recovery Plan demonstrating recovery within two semesters. Approved students enter Financial Aid Probation and "
                        "must pass 100% of attempted credits with term GPA >= 2.25 while on Probation."
                    ),
                    "details": [
                        "Students denied an SAP Appeal must self-fund tuition until cumulative pace reaches >= 67% and GPA >= 2.00.",
                    ],
                },
            ],
            "table": {
                "caption": "Table FIN-3.1: Satisfactory Academic Progress (SAP) Standards by Attempted Credits",
                "headers": ["Cumulative Attempted Hours", "Min Cumulative GPA", "Min Credit Completion Pace", "Max Timeframe Cap", "Failure Consequence"],
                "rows": [
                    ["0 - 30 attempted credits", "1.80", "67.0% earned / attempted", "180 credits (150%)", "Aid Suspension / Appeal"],
                    ["31 - 60 attempted credits", "2.00", "67.0% earned / attempted", "180 credits (150%)", "Aid Suspension / Appeal"],
                    ["61+ attempted credits", "2.00", "67.0% earned / attempted", "180 credits (150%)", "Aid Suspension / Appeal"],
                    ["Graduate Programs (MS)", "3.00", "75.0% earned / attempted", "150% program cr", "Grad Aid Termination"],
                ],
            },
        },
        {
            "heading": "SECTION FIN-4: FEDERAL WORK-STUDY AND STUDENT EMPLOYMENT RULES",
            "intro": (
                "On-campus student employment builds career experience in academic laboratories, libraries, tutoring centers, and "
                "administrative offices while safeguarding study time through weekly work-hour ceilings."
            ),
            "clauses": [
                {
                    "title": "Clause FIN-4.1 - Work-Study Eligibility, Wage Tiers, and Payroll Disbursement",
                    "body": (
                        "Federal Work-Study (FWS) awards represent maximum eligible term earnings rather than upfront tuition credits; "
                        "wages are paid biweekly via direct deposit strictly for verified hours logged in Workday Time Tracking. Student "
                        "positions follow four standardized hourly compensation bands ranging from $15.50/hr (Tier I Entry Support) up "
                        "to $24.00/hr (Tier IV Specialized Lab/Research Developer). Unlike direct grants, FWS wages earned do not trigger "
                        "automatic bursar balance deductions unless authorized in writing."
                    ),
                    "details": [
                        "Students must submit I-9 federal work authorization and tax withholding forms before logging shift 1.",
                    ],
                },
                {
                    "title": "Clause FIN-4.2 - Weekly Employment Hour Caps Across Campus Jobs",
                    "body": (
                        "Full-time undergraduates enrolled during regular Fall and Spring instruction are capped at twenty (20) total "
                        "worked hours per week across ALL combined campus appointments (FWS, Undergraduate Teaching Assistants under Clause "
                        "SYL-7.2, and Residence Desk Assistants). During official Winter and Summer recess weeks, total on-campus work "
                        "hours may increase up to forty (40) hours weekly. International F-1 visa holders violating the 20-hour academic-"
                        "week statutory cap risk immediate SEVIS status termination."
                    ),
                    "details": [
                        "Students on Leave of Absence (Clause 4.3) are ineligible for all campus employment and FWS funding.",
                    ],
                },
            ],
            "table": {
                "caption": "Table FIN-4.1: Student On-Campus Compensation Grade Bands (AY 2026-2027)",
                "headers": ["Pay Band", "Job Classification Examples", "Hourly Pay Range", "Weekly Term Cap", "Recess Week Cap"],
                "rows": [
                    ["Band I: Entry", "Library Desk, Mailroom, Dining Host", "$15.50 - $16.50 / hr", "20 hours combined", "40 hours"],
                    ["Band II: Intermediate", "Peer Tutor, Office Coordinator", "$17.00 - $18.75 / hr", "20 hours combined", "40 hours"],
                    ["Band III: Instructional", "CS UTA (SYL-7.2), Writing Fellow", "$19.50 - $21.50 / hr", "20 hrs (10 UTA max)", "40 hours"],
                    ["Band IV: Specialized", "HPCC Research Programmer, Lab Lead", "$22.00 - $24.00 / hr", "20 hours combined", "40 hours"],
                ],
            },
        },
        {
            "heading": "SECTION FIN-5: INSTALLMENT PLANS, BURSAR HOLDS & REFUNDS",
            "intro": (
                "Structured zero-interest installment plans allow families to spread net out-of-pocket tuition and housing "
                "balances across monthly deadlines aligned with Clause 6.1 and Clause 6.3."
            ),
            "clauses": [
                {
                    "title": "Clause FIN-5.1 - Five-Month Zero-Interest Installment Payment Plan",
                    "body": (
                        "In place of lump-sum payment due the Friday prior to classes under Clause 6.1, students may enroll in the "
                        "Bursar Five-Month Interest-Free Payment Plan for a flat fifty-dollar ($50) enrollment fee per semester. "
                        "Balances split into five equal monthly installments due on the 5th of August through December (Fall) and "
                        "January through May (Spring). Maintaining active automated installment payments prevents the $150 late fee "
                        "(Clause 6.1) and registration/transcript holds triggered at $500 overdue under Clause 6.3."
                    ),
                    "details": [
                        "Three consecutive missed installment payments automatically revoke plan eligibility and restore Clause 6.3 holds.",
                    ],
                },
                {
                    "title": "Clause FIN-5.2 - Return of Title IV Aid (R2T4) Upon Early Term Withdrawal",
                    "body": (
                        "While tuition refund proration follows the university day-tier calendar in Clause 6.2 (100% prior, 80% Days 1-7, "
                        "50% Days 8-14, 25% Days 15-28), students receiving federal Title IV aid who completely withdraw before completing "
                        "sixty percent (60%) of the semester undergo mandatory Federal Return of Title IV (R2T4) recalculation. Unearned "
                        "federal grant and loan proportions are returned directly to federal programs within 45 days, which may leave "
                        "the student owing a residual tuition balance to the Bursar."
                    ),
                    "details": [
                        "After completing > 60% of scheduled term days (Day 63 of a 105-day term), 100% of Title IV aid is deemed earned.",
                    ],
                    "scenario": "A student withdrawing on Day 12 receives a 50% institutional tuition refund (Clause 6.2) but owes back ~88% of federal aid under R2T4.",
                },
            ],
            "table": {
                "caption": "Table FIN-5.1: Five-Month Payment Plan Schedule and Refund Interaction",
                "headers": ["Plan Installment", "Fall Due Date", "Spring Due Date", "Share of Net Balance", "Late Installment Fee"],
                "rows": [
                    ["Installment 1 + $50 fee", "August 5", "January 5", "20% of semester net balance", "$35 if > 5 days late"],
                    ["Installment 2", "September 5", "February 5", "20% of semester net balance", "$35 if > 5 days late"],
                    ["Installment 3", "October 5", "March 5", "20% of semester net balance", "$35 if > 5 days late"],
                    ["Installment 4", "November 5", "April 5", "20% of semester net balance", "$35 if > 5 days late"],
                    ["Installment 5", "December 5", "May 5", "20% final clearance", "$35 + Clause 6.3 hold"],
                ],
            },
        },
        {
            "heading": "SECTION FIN-6: EMERGENCY MICROLOANS, TRAVEL STIPENDS & STUDY ABROAD",
            "intro": (
                "Short-term liquidity grants and travel fellowships protect continuing students from acute financial disruptions."
            ),
            "clauses": [
                {
                    "title": "Clause FIN-6.1 - Student Emergency Micro-Grants and Zero-Interest Loans",
                    "body": (
                        "Matriculated students facing urgent housing eviction risk, essential laptop breakdown, or emergency family "
                        "travel may apply to the Dean of Students Emergency Assistance Fund for an interest-free short-term loan of "
                        "up to one thousand five hundred dollars ($1,500) repayable by semester end, or a non-repayable micro-grant up "
                        "to six hundred dollars ($600). Decisions process within forty-eight (48) business hours with zero origination fees."
                    ),
                    "details": [
                        "Micro-grants are limited to one award per academic year per student.",
                    ],
                },
                {
                    "title": "Clause FIN-6.2 - Research Conference Travel & Study Abroad Aid Portability",
                    "body": (
                        "Undergraduates presenting peer-reviewed research papers or posters (such as HON 499 theses under REG-11.2 or "
                        "CS410/CS450 team papers) may request up to eight hundred dollars ($800) in domestic or one thousand four hundred "
                        "dollars ($1,400) in international conference travel reimbursement from the Undergraduate Research Travel Fund. "
                        "For approved Northbridge Exchange Study Abroad programs, all institutional merit scholarships (FIN-1.1) and "
                        "federal Title IV grants remain 100% portable when enrolled full-time (>= 12 credits)."
                    ),
                    "details": [
                        "Direct-enroll non-exchange third-party summer travel programs are excluded from institutional merit portability.",
                    ],
                },
            ],
        },
        {
            "heading": "SECTION FIN-7: VETERANS GI BILL BENEFITS, OUTSIDE SCHOLARSHIPS & TAX FORMS",
            "intro": (
                "Military-connected students, external foundation scholars, and international remitters follow coordinated "
                "certification, aid-stacking, and federal IRS reporting protocols."
            ),
            "clauses": [
                {
                    "title": "Clause FIN-7.1 - VA Yellow Ribbon Certification and Military Deployment Protections",
                    "body": (
                        "Northbridge University participates fully in the Post-9/11 GI Bill (Chapter 33) and Yellow Ribbon Program, "
                        "covering 100% of net tuition and mandatory fees for eligible 100%-tier veterans without an annual recipient cap. "
                        "While awaiting delayed Department of Veterans Affairs tuition remittances (up to 90 days post-certification), "
                        "certified military students are strictly exempt from late fees (Clause 6.1) and registration/transcript holds "
                        "(Clause 6.3). Active reservists called to mid-term duty receive 100% tuition refund and 'WM'-equivalent preservation."
                    ),
                    "details": [
                        "Only degree-applicable coursework counts toward VA enrollment rate certification; ineligible electives are excluded.",
                    ],
                },
                {
                    "title": "Clause FIN-7.2 - External Private Scholarship Stacking and IRS Form 1098-T Rules",
                    "body": (
                        "Outside private scholarships reported to Financial Aid first offset self-help obligations (Federal Work-Study "
                        "FIN-4.1 and Federal Subsidized Loans) dollar-for-dollar before reducing institutional need grants. Merit awards "
                        "(FIN-1.1) are never reduced unless combined gift aid exceeds total Cost of Attendance. Annual IRS Form 1098-T "
                        "Tuition Statements publish electronically in the Bursar Portal no later than January 31 each calendar year."
                    ),
                    "details": [
                        "Combined scholarships exceeding qualified tuition, fees, and required course materials may constitute taxable income under IRS rules.",
                    ],
                },
            ],
            "table": {
                "caption": "Table FIN-7.1: External Aid, Veterans & Tax Compliance Matrix",
                "headers": ["Program / Form", "Governing Standard", "Billing Hold Exemption?", "Key Annual Deadline", "Stacking / Impact Rule"],
                "rows": [
                    ["GI Bill Ch. 33 / Yellow Ribbon", "VA Certificate of Eligibility", "Yes (90-day VA grace)", "Submit COE 30 days pre-term", "Covers up to 100% net tuition/fees"],
                    ["External Private Scholarships", "Cost of Attendance cap", "No (unless check verified)", "Report by August 1", "Offsets loans/FWS prior to grants"],
                    ["IRS Form 1098-T", "Qualified tuition billed/paid", "N/A (tax statement)", "Published Jan 31 annually", "Mandatory SSN/ITIN on file by Dec 15"],
                ],
            },
        },
        {
            "heading": "SECTION FIN-8: SUMMER SESSION AID, LOAN EXIT COUNSELING & COLLECTIONS",
            "intro": (
                "Special summer half-time enrollment rules and federal loan exit counseling procedures protect borrowers through "
                "graduation or enrollment withdrawal."
            ),
            "clauses": [
                {
                    "title": "Clause FIN-8.1 - Summer Tuition Rates, Aid Minimums, and Graduating Borrower Exit",
                    "body": (
                        "Summer Term tuition is billed per credit hour at $1,250/credit for undergraduate coursework (distinct from Fall/"
                        "Spring flat tuition). Eligibility for Federal Direct Loans and Pell Summer awards requires enrolling in at least "
                        "six (6) degree-applicable summer credits (half-time status); institutional merit scholarships (FIN-1.1) apply "
                        "only to Fall and Spring unless an approved Co-op offset applies. All federal student loan borrowers graduating, "
                        "withdrawing, or dropping below 6 credits must complete online Exit Counseling before diploma release."
                    ),
                    "details": [
                        "Accounts unpaid beyond 120 days past semester close without an active payment plan transfer to external collections with up to 18% recovery fees.",
                    ],
                },
            ],
            "table": {
                "caption": "Table FIN-8.1: Annual Undergraduate Cost of Attendance (COA) Reference Budget (AY 2026-2027)",
                "headers": ["Expense Category", "On-Campus Resident", "Off-Campus Apartment", "Commuter w/ Family", "Direct Bursar Billed?"],
                "rows": [
                    ["Full-Time Tuition (12-18 cr)", "$48,400", "$48,400", "$48,400", "Yes (Billed per term)"],
                    ["Standard Housing Allocation", "$9,300 (First-Year Avg)", "$10,200 (Est. Rent)", "$3,000 (Home Allowance)", "Yes if Campus Housing"],
                    ["Dining / Meal Plan Allocation", "$6,300 (Unlimited Avg)", "$4,800 (Food Est.)", "$2,800 (Meals Est.)", "Yes if Meal Plan Enrolled"],
                    ["Books, Supplies & Misc Fees", "$2,400", "$2,400", "$2,400", "Indirect Allowance Only"],
                ],
            },
        },
    ],
}
