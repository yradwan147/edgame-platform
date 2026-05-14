"""
Generate the TIE 251 Specification & Requirements Document.

Output: final_deliverables/TIE251_Specification_and_Requirements.docx

The course asks for:
  - Project idea
  - Problem statement
  - Objectives
  - Target users
  - System scope
  - Functional requirements
  - Non-functional requirements
  - Assumptions
  - Constraints
  - Expected outcomes

Sources:
  - docs_markdown/spec-v1.0.md (original spec, dated Feb 2026 — needs
    updates to reflect actual Phase-1 implementation)
  - docs/adr/001-phase1-architecture.md (KAPLAY + SurrealDB + Next.js)
  - EdGame Analytics Blueprint.md (ECD framework, 6 dimensions, 50+ metrics)
  - README.md (final tech stack + game roster + traction)
  - worklog.md (implementation milestones)
"""

from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt

from docx_helpers import (
    NAVY, DARK, GREY, GOLD,
    H1, H2, H3, P, BULLET, CODE, TABLE, FIGURE, PAGE_BREAK,
    add_page_number_footer, write_cover,
)

REPO = Path("/Users/yousefradwan/Library/CloudStorage/GoogleDrive-radwanf2025@gmail.com/My Drive/Yousef/KAUST/TIEVenture")
OUT = REPO / "final_deliverables" / "TIE251_Specification_and_Requirements.docx"


def write_spec():
    doc = Document()
    for section in doc.sections:
        section.top_margin = Inches(0.85)
        section.bottom_margin = Inches(0.85)
        section.left_margin = Inches(0.85)
        section.right_margin = Inches(0.85)
    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(11)

    add_page_number_footer(doc, "Specification & Requirements")

    write_cover(doc,
        title="Specification & Requirements",
        subtitle="Stealth-assessment learning games for K-12",
        course="TIE 251 — Project Management for Engineers",
        version="Final · v2.1")

    # ---------------- 1. Project Idea ----------------
    H1(doc, "1. Project Idea")

    P(doc, "EdGame is a game-based educational assessment platform that captures cognitive, "
            "behavioral, and social-emotional signals during normal gameplay and translates "
            "them into actionable insights for K-12 teachers. Where a traditional worksheet "
            "records only whether a student got an answer right or wrong, EdGame records why "
            "the student answered the way they did — the strategies tried, the time spent, "
            "the hints requested, the frustration moments, the role taken in collaborative tasks. "
            "These behavioural signals turn 15 minutes of fun into a richer diagnostic than an "
            "hour of testing.", align="justify")

    P(doc, "The system spans five live KAPLAY.js browser games (math, science, applied STEM, "
            "and SEL) connected to a shared analytics pipeline. Teachers see a weekly “Monday-"
            "morning insights” dashboard surfacing the top three actions per student — not raw "
            "telemetry. The product is designed for the GCC private K-12 market in Phase 1 "
            "(KAUST School, NEOM, GCC private chains) and expands to US/UK markets in Phase 2-3.",
            align="justify")

    H3(doc, "Project Origins")
    P(doc, "EdGame was conceived as a KAUST TIE Venture capstone in early 2026. Its design "
            "is grounded in three peer-reviewed research traditions: Evidence-Centered Design "
            "(Mislevy, Steinberg & Almond, ETS), stealth assessment (Shute & Ventura, FSU), "
            "and Bayesian Knowledge Tracing (Corbett & Anderson). The product builds on these "
            "with a 6-dimension analytics framework that no current EdTech platform fully implements.",
            align="justify")

    # ---------------- 2. Problem Statement ----------------
    H1(doc, "2. Problem Statement")

    H2(doc, "2.1 The teacher's information problem")
    P(doc, "K-12 teachers make instructional decisions every day with insufficient evidence. "
            "Traditional formative assessments — worksheets, exit tickets, quizzes — capture "
            "the answer but not the process behind the answer. When a student writes “3/4” for "
            "1/2 + 1/4, the teacher cannot tell whether the student:", align="justify")
    BULLET(doc, "Holds a common misconception about adding numerators and denominators directly")
    BULLET(doc, "Knew the correct method but made an arithmetic slip")
    BULLET(doc, "Guessed because they ran out of time")
    BULLET(doc, "Has fluency with similar problems but freezes under test pressure")
    P(doc, "The reteaching decision that follows is therefore made blind — wasting class time "
            "on students who didn't need the reteach, and missing the students who needed "
            "different sub-skill help.", align="justify")

    H2(doc, "2.2 The market gap")
    P(doc, "The K-12 EdTech market is saturated with platforms that measure outputs (Kahoot!, "
            "Quizlet, IXL) or deliver content (Khan Academy, Prodigy). None capture process-"
            "level diagnostic signal at scale during normal play. The behavioral-analytics-"
            "for-individual-teachers category lost its leading platform when HMH shut down "
            "the original Classcraft on June 30, 2024 and rebuilt it as a district-only "
            "product. EdGame addresses both the diagnostic gap and the displaced-teacher demand.",
            align="justify")

    H2(doc, "2.3 The opportunity now")
    BULLET(doc, "Saudi Arabia's 2025 education budget commits $53.5B (16% of national spend), "
                "with NEOM allocating $10B for education infrastructure and a national AI "
                "curriculum reaching 6M+ students starting 2025-26")
    BULLET(doc, "GEMS Education raised $2B from Brookfield in June 2024 at a $4B valuation — "
                "concrete proof that GCC private K-12 is venture-investable")
    BULLET(doc, "KAUST origin gives EdGame structural access to KAUST School and NEOM Schools "
                "as Phase-1 pilot anchors — a moat no US-based EdTech entrant can match in <2 years")
    BULLET(doc, "Game-based learning has two peer-reviewed meta-analyses showing meaningful "
                "effect sizes (Clark et al. 2016: g = 0.33; Wouters et al. 2013: d = 0.29 on "
                "learning, d = 0.36 on retention)")

    # ---------------- 3. Objectives ----------------
    H1(doc, "3. Objectives")

    H2(doc, "3.1 Product objectives (Phase 1, Year 1)")
    BULLET(doc, "Ship 5 game environments by end of Year 1 (achieved: all 5 live as of May 2026)")
    BULLET(doc, "Capture ≥15 validated behavioral metrics per session across 6 ECD dimensions")
    BULLET(doc, "Deliver a teacher dashboard that surfaces a top-3 insights view per student with "
                "actionable recommendations")
    BULLET(doc, "Pass an IRB-approved efficacy study at one Phase-1 partner school by Q4 2027")

    H2(doc, "3.2 Commercial objectives (Phase 1, Year 1)")
    BULLET(doc, "Land 10-15 pilots across KAUST School + NEOM + GCC private chains")
    BULLET(doc, "Convert ≥30% of Phase-1 pilots to paid school licenses by Year 1 end (target: 15 paid schools)")
    BULLET(doc, "Launch teacher-Pro PLG channel with 500 paid Pro teachers by Year 1 end")
    BULLET(doc, "Hit $200-300K ARR run-rate by end of Year 1")

    H2(doc, "3.3 Engineering objectives (Phase 1)")
    BULLET(doc, "Single tech stack across all 5 games (KAPLAY 3001.x + Next.js 14 + SurrealDB)")
    BULLET(doc, "≥99.5% uptime on the Railway-hosted demo")
    BULLET(doc, "<200 ms p95 telemetry ingest latency at 1k events/sec")
    BULLET(doc, "Pass KSA PDPL + COPPA + GDPR-K compliance gap analysis before first paid school close")

    # ---------------- 4. Target Users ----------------
    H1(doc, "4. Target Users")

    TABLE(doc,
        headers=["Persona", "Role", "Primary need", "Phase"],
        rows=[
            ["Teacher (Math/Science, Grade 4-12)", "Primary user",
             "Diagnostic insight on student understanding without grading 30 papers per night",
             "1"],
            ["Student (Grade 4-12)",                "Daily player",
             "Engaging game that doesn't feel like a worksheet; sense of progression",
             "1"],
            ["School / IT administrator",            "Buyer + integrator",
             "School-wide STEM analytics, FERPA/PDPL-compliant data handling, SSO integration",
             "1"],
            ["Parent",                                "Read-only stakeholder",
             "Honest progress signals beyond report cards; opt-in via school approval",
             "2"],
            ["District / Multi-school admin",         "Enterprise buyer",
             "Cross-classroom comparison, longitudinal trends, district-wide reporting",
             "3"],
            ["Curriculum publisher / OEM partner",    "Channel partner",
             "Embed EdGame analytics inside their own assessment products via white-label API",
             "3"],
        ],
        col_widths=[2.0, 1.4, 2.6, 0.6])

    H2(doc, "4.1 Phase 1 beachhead segments")
    BULLET(doc, "Saudi flagship schools: KAUST School + NEOM Schools (target: 10-15 pilots)")
    BULLET(doc, "GCC private + international schools: K-12 across KSA, UAE, Qatar (IB/IGCSE/American programs; target: 25-40 pilots)")
    BULLET(doc, "Individual teachers (self-serve PLG): teacher communities and Math/Science Facebook + LinkedIn groups")

    # ---------------- 5. System Scope ----------------
    H1(doc, "5. System Scope")

    H2(doc, "5.1 In scope (Phase 1)")
    BULLET(doc, "5 single-player + light-multiplayer KAPLAY.js browser games (math, science, applied STEM, SEL)")
    BULLET(doc, "Shared telemetry pipeline + 6-dimension analytics engine")
    BULLET(doc, "Teacher dashboard (web app on Next.js): assignments, class roster, top-3 insights, mastery heatmap, at-risk alerts")
    BULLET(doc, "Admin console: school setup, license management, data export, audit logs")
    BULLET(doc, "Authentication via OAuth (Google + Microsoft) + magic-link email")
    BULLET(doc, "xAPI-compliant event streaming + LRS integration")
    BULLET(doc, "Google Classroom + Clever roster sync integration")
    BULLET(doc, "Data residency and compliance for KSA PDPL, COPPA, GDPR-K, FERPA")

    H2(doc, "5.2 Out of scope (Phase 1)")
    BULLET(doc, "Native mobile apps (iOS/Android) — deferred to Phase 2")
    BULLET(doc, "Heavy real-time multiplayer (e.g. 4v4 PvP, real-time leaderboards) — deferred to Phase 2")
    BULLET(doc, "Custom game-authoring tools for non-developers — deferred to Phase 3")
    BULLET(doc, "ML-based at-risk prediction beyond simple thresholding — deferred to Phase 2")
    BULLET(doc, "Curriculum publisher OEM API + white-label embedding — deferred to Phase 3")
    BULLET(doc, "Arabic-language UI + RTL support — deferred to Phase 2")

    # ---------------- 6. Functional Requirements ----------------
    H1(doc, "6. Functional Requirements")

    H2(doc, "6.1 Game-client functional requirements")
    BULLET(doc, "FR-G-01: Each game must load in ≤ 5 seconds on a 25 Mbps connection")
    BULLET(doc, "FR-G-02: Each game must function offline after first load (no telemetry until reconnect)")
    BULLET(doc, "FR-G-03: Each game must record events conforming to the xAPI Actor-Verb-Object format")
    BULLET(doc, "FR-G-04: Each game must support keyboard-only operation for accessibility (no mouse-only paths)")
    BULLET(doc, "FR-G-05: Each game must include a debug mode (`?debug=1`) exposing a live ECD profile viewer")
    BULLET(doc, "FR-G-06: Each game must include a bot-driver mode (`?bot=1`) for automated regression testing")
    BULLET(doc, "FR-G-07: Each game must save progress locally (localStorage) and resume from the same point on next session")

    H2(doc, "6.2 Telemetry-pipeline functional requirements")
    BULLET(doc, "FR-T-01: The client must batch events and POST every 10 seconds (or on session end)")
    BULLET(doc, "FR-T-02: The server must accept events at ≥ 1,000 events/sec sustained")
    BULLET(doc, "FR-T-03: Events must be validated against schemas at ingest; invalid events stored in a dead-letter queue")
    BULLET(doc, "FR-T-04: All events must be timestamped with both client-emit time and server-receive time")
    BULLET(doc, "FR-T-05: Telemetry must support replay (re-deriving aggregate metrics from raw events)")

    H2(doc, "6.3 Analytics-engine functional requirements")
    BULLET(doc, "FR-A-01: The engine must compute mastery probabilities via Bayesian Knowledge Tracing with the thresholds < 0.4 (support), 0.4-0.8 (learning zone), > 0.8 (mastery)")
    BULLET(doc, "FR-A-02: The engine must produce per-student aggregate metrics across all 6 ECD dimensions (cognitive, engagement, strategic, social, affective, temporal)")
    BULLET(doc, "FR-A-03: The engine must surface top-3 insights per student per week in plain English, with a recommended action")
    BULLET(doc, "FR-A-04: The engine must flag at-risk students based on engagement decline + performance trend")
    BULLET(doc, "FR-A-05: The engine must support cohort comparisons (this class vs the school vs all schools)")

    H2(doc, "6.4 Teacher-dashboard functional requirements")
    BULLET(doc, "FR-D-01: The dashboard must render the class roster with a status badge per student (mastery, engagement, at-risk)")
    BULLET(doc, "FR-D-02: The dashboard must let the teacher assign one of the 5 games as homework with a custom difficulty target")
    BULLET(doc, "FR-D-03: The dashboard must show a weekly digest email with top insights")
    BULLET(doc, "FR-D-04: The dashboard must export per-student reports as PDF for parent meetings")
    BULLET(doc, "FR-D-05: The dashboard must enforce role-based access control (teacher sees own class only; admin sees school-wide)")

    H2(doc, "6.5 Administrative functional requirements")
    BULLET(doc, "FR-X-01: Admins must be able to invite teachers via email")
    BULLET(doc, "FR-X-02: Admins must be able to bulk-import student rosters via CSV or Clever sync")
    BULLET(doc, "FR-X-03: The system must support school-level license management (seat counts, renewal dates)")
    BULLET(doc, "FR-X-04: The system must produce GDPR/FERPA data-export and data-deletion reports on request")

    # ---------------- 7. Non-Functional Requirements ----------------
    H1(doc, "7. Non-Functional Requirements")

    TABLE(doc,
        headers=["Category", "Requirement", "Target"],
        rows=[
            ["Performance",   "Game initial load time",          "≤ 5 s on 25 Mbps"],
            ["Performance",   "Game frame rate (steady state)",  "≥ 30 fps on mid-range Chromebook"],
            ["Performance",   "Telemetry ingest p95 latency",    "≤ 200 ms at 1k events/sec"],
            ["Performance",   "Dashboard p95 page-load",          "≤ 1.5 s on 25 Mbps"],
            ["Scalability",   "Concurrent users (Phase 1)",       "0-5,000"],
            ["Scalability",   "Storage growth headroom (Phase 1)","100 GB events / 50 GB derived"],
            ["Availability",  "Uptime SLO",                       "≥ 99.5% (Phase 1)"],
            ["Availability",  "Mean time to recovery (MTTR)",     "≤ 30 min for P1 incidents"],
            ["Security",      "Transport encryption",             "TLS 1.3 enforced; HSTS preload"],
            ["Security",      "Data at rest",                     "AES-256 via SurrealDB volume encryption"],
            ["Security",      "Authentication",                   "OAuth 2.0 + magic-link; MFA optional"],
            ["Privacy",       "Minor-data consent",               "Verifiable parental or school-issued consent"],
            ["Privacy",       "Data retention",                   "12 months default; deletable on request"],
            ["Compliance",    "KSA PDPL Article 29 (data residency)", "Saudi datacenter by Year 2"],
            ["Compliance",    "COPPA + FERPA (US)",                "School-as-agent safe harbor"],
            ["Accessibility", "WCAG conformance",                  "WCAG 2.1 AA (dashboard); AAA where feasible"],
            ["Internationalization", "Initial languages",          "English Phase 1; Arabic Phase 2"],
            ["Maintainability","Test coverage (analytics engine)", "≥ 80% line coverage"],
            ["Maintainability","Build time (cold)",                "≤ 5 min for full monorepo"],
            ["Observability", "Log retention",                     "30 days hot, 1 year cold"],
            ["Observability", "Audit trail",                       "Immutable, append-only access log per teacher action"],
        ],
        col_widths=[1.4, 2.9, 2.5])

    # ---------------- 8. Assumptions ----------------
    H1(doc, "8. Assumptions")
    P(doc, "All assumptions below are bets the Phase-1 plan rests on. They are listed here for "
            "explicit validation during pilots; any that fail trigger a corresponding mitigation "
            "from §11 of the business plan.", align="justify")
    BULLET(doc, "A1. Schools will allow data collection during gameplay with explicit consent and reasonable safeguards (data minimization, role-based access, retention limits).")
    BULLET(doc, "A2. Teachers can adopt EdGame as a homework / extension assignment with ≤ 30 minutes of onboarding.")
    BULLET(doc, "A3. Students in the target grades (4-12) have device access at least 2x per week (school-issued Chromebook, tablet, or home device).")
    BULLET(doc, "A4. Engagement loop (fun mechanics + progression) generates enough repeat usage that 8-12 weeks of pilot data produce statistically meaningful telemetry.")
    BULLET(doc, "A5. KSA PDPL, COPPA, GDPR-K, and FERPA can be complied with at reasonable cost (~10% of Phase-1 budget).")
    BULLET(doc, "A6. Game-based learning effect sizes from the literature (Clark 2016 g = 0.33; Wouters 2013 d = 0.29) generalize to EdGame's specific instrument.")
    BULLET(doc, "A7. Teacher PLG (~$42 CAC per Proven SaaS edu benchmark) is achievable through targeted Facebook/LinkedIn community marketing.")
    BULLET(doc, "A8. Pilot-to-paid conversion of 30%+ is achievable with structured 6-10 week pilots and weekly cadence.")
    BULLET(doc, "A9. KAUST + NEOM access compounds into 3-5 named pilots within 6 months of seed close.")

    # ---------------- 9. Constraints ----------------
    H1(doc, "9. Constraints")
    BULLET(doc, "C1. Team size: 4 founders (capstone status through Sep 2026; 100% full-time post-Sep 2026 per signed Team Charter).")
    BULLET(doc, "C2. Funding runway: $500K seed (raising at $4M pre-money), 18-month runway through Series A inflection.")
    BULLET(doc, "C3. Tech stack constraints: web-first browser delivery (no native apps in Phase 1); CDN-loaded game engine (KAPLAY 3001.x) to avoid bundler complexity.")
    BULLET(doc, "C4. Compliance constraints: must support KSA PDPL Article 29 (data residency) by Year 2 for KSA paid schools; COPPA verifiable parental consent throughout.")
    BULLET(doc, "C5. Schedule constraints: efficacy study (IRB-approved) by Q4 2027; Series A close by Q2 2028.")
    BULLET(doc, "C6. Pricing constraints: penetration pricing at $6-14/student/year (vs IXL $12-20) for the first 2-3 years to build switching costs; modest 3-7%/yr price escalation thereafter.")
    BULLET(doc, "C7. Curriculum constraints: Phase 1 questions aligned to Saudi national curriculum, IB Primary, IGCSE, and US Common Core / NGSS only. Other programs deferred to Phase 2.")
    BULLET(doc, "C8. Accessibility constraints: must support keyboard-only operation and color-blind-friendly palettes (no information conveyed by color alone).")

    # ---------------- 10. Expected Outcomes ----------------
    H1(doc, "10. Expected Outcomes")

    H2(doc, "10.1 By end of Year 1 (May 2027)")
    BULLET(doc, "5 games shipped (✓ done as of May 2026, ahead of schedule)")
    BULLET(doc, "10-15 active GCC pilots, with ≥ 5 paid school licenses signed")
    BULLET(doc, "500+ teachers on the Pro freemium tier; 50+ on paid Pro")
    BULLET(doc, "$200-300K ARR run-rate")
    BULLET(doc, "Initial efficacy study designed with one university research partner (IRB submission filed)")

    H2(doc, "10.2 By end of Year 3 (May 2029)")
    BULLET(doc, "230 paid schools across GCC + selected US districts via Clever partnership")
    BULLET(doc, "4,000+ teachers on paid Pro")
    BULLET(doc, "$2.5-3M ARR; Series A closed at $1M+ ARR run-rate")
    BULLET(doc, "Published efficacy results from at least one peer-reviewed study")

    H2(doc, "10.3 By end of Year 5 (May 2031)")
    BULLET(doc, "600+ paid schools globally")
    BULLET(doc, "10,000+ teachers on paid Pro")
    BULLET(doc, "~$5M ARR, approaching breakeven (4-stream model after R1 investor revisions)")
    BULLET(doc, "OEM API + curriculum-publisher partnerships in pilot")

    H2(doc, "10.4 Measurable success criteria (per the McKinsey playbook adapted from TIE 251 slides)")
    TABLE(doc,
        headers=["Criterion", "Year 1 target", "Year 3 target", "Year 5 target"],
        rows=[
            ["Number of shipped games",              "5",            "8",         "12"],
            ["Number of paid schools",               "5-15",         "230",       "600+"],
            ["Number of paid Pro teachers",          "50-100",       "4,000",     "10,000+"],
            ["Number of analytics dimensions live",  "2 (cognitive + engagement)", "4", "6 (all)"],
            ["Number of integration partners",       "1 (Google Classroom)",       "3 (+ Clever, Canvas)", "5+ (+ Schoology, LTI)"],
            ["Annual recurring revenue (ARR)",       "$0.2M",        "$2.7M",     "~$5M"],
            ["Pilots converted to paid (%)",         "≥ 30%",        "≥ 40%",     "≥ 50%"],
            ["Teacher Net Promoter Score (NPS)",     "≥ 40",         "≥ 50",      "≥ 60"],
            ["Annual fairness audit on BKT models",  "1",            "1",         "1"],
        ],
        col_widths=[2.5, 1.3, 1.3, 1.3])

    # ---------------- Appendix A ----------------
    PAGE_BREAK(doc)
    H1(doc, "Appendix A — Glossary")

    TABLE(doc,
        headers=["Term", "Definition"],
        rows=[
            ["ECD", "Evidence-Centered Design — assessment-design methodology by Mislevy/Steinberg/Almond (ETS, 2003). Four nested models: Competency, Evidence, Task, Assembly."],
            ["BKT", "Bayesian Knowledge Tracing — probabilistic student model by Corbett & Anderson (1995) used to estimate per-concept mastery."],
            ["Stealth assessment", "Embedded measurement during normal gameplay (Shute & Ventura, 2013, MIT Press) — no separate test session, no test anxiety."],
            ["xAPI", "Experience API — standard for tracking learning experiences. Events recorded as Actor-Verb-Object statements in a Learning Record Store (LRS)."],
            ["LRS", "Learning Record Store — datastore for xAPI statements."],
            ["KAPLAY.js", "HTML5 game-engine library (CDN-loaded, no bundler required). Used for all 5 EdGame game environments at v3001.x."],
            ["SurrealDB", "Multi-model database (document + graph + relational) with built-in permissions. Phase-1 data store for EdGame."],
            ["PDPL", "Saudi Personal Data Protection Law — Article 29 requires data residency for sensitive personal data."],
            ["COPPA", "US Children's Online Privacy Protection Act — verifiable parental consent for under-13 personal data."],
            ["FERPA", "US Family Educational Rights and Privacy Act — school-record handling, parent inspection rights."],
            ["LTI", "Learning Tools Interoperability — open standard for embedding learning tools (e.g. EdGame) inside LMSes (Google Classroom, Canvas, Schoology)."],
            ["CASEL", "Collaborative for Academic, Social, and Emotional Learning — framework for SEL competencies (self-awareness, self-management, social awareness, relationship skills, responsible decision-making)."],
        ],
        col_widths=[1.5, 5.5])

    # ---------------- Appendix B ----------------
    PAGE_BREAK(doc)
    H1(doc, "Appendix B — Document History")
    TABLE(doc,
        headers=["Version", "Date", "Changes"],
        rows=[
            ["v1.0",   "Feb 2026", "Initial Phaser + Supabase architecture spec"],
            ["v1.1",   "Mar 2026", "ADR-001 superseded Phaser → KAPLAY.js and Supabase → SurrealDB"],
            ["v2.0",   "Mar 2026", "Refined three-phase architecture, 15 → 50+ metrics, 6 ECD dimensions"],
            ["v2.1",   f"{Path(__file__).stat().st_mtime}", "Final-submission polish: updated to reflect 5 shipped games, 90,593 events captured, Railway one-click deploy, business plan complete"],
        ],
        col_widths=[1.0, 1.3, 5.0])

    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(OUT))
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    write_spec()
