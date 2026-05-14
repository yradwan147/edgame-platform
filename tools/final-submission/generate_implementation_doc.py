"""
Generate the TIE 204 Implementation Details Document.

Output: final_deliverables/TIE204_Implementation_Details.docx

Template TOC (from the user-supplied Implementation Details Document.docx):
  1. Project Overview
  2. System Architecture
  3. Tools and Technologies
  4. Hardware Implementation (adapted to Frontend / Game-Client Implementation)
  5. Software Implementation
  6. Data Design
  7. APIs and Interfaces
  8. Algorithms and Logic
  9. Implementation Progress
  10. Limitations and Future Improvements
  11. References
  12. Appendices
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
OUT  = REPO / "final_deliverables" / "TIE204_Implementation_Details.docx"
FIG  = REPO / "reports" / "business-plan" / "figures-impl"


def write_doc():
    doc = Document()
    for section in doc.sections:
        section.top_margin = Inches(0.85)
        section.bottom_margin = Inches(0.85)
        section.left_margin = Inches(0.85)
        section.right_margin = Inches(0.85)
    style = doc.styles["Normal"]
    style.font.name = "Calibri"
    style.font.size = Pt(11)

    add_page_number_footer(doc, "Implementation Details")

    write_cover(doc,
        title="Implementation Details",
        subtitle="Technical implementation of the EdGame stealth-assessment platform",
        course="TIE 204 — Embedded & Software Systems",
        version="Final · v1.0")

    # =========================================================
    # 1. Project Overview
    # =========================================================
    H1(doc, "1. Project Overview")

    P(doc, "EdGame is a game-based educational assessment platform. The implementation covers "
            "5 KAPLAY.js browser games (Pulse Realms, Concept Cascade, Knowledge Quest, Lab Explorer, "
            "Survival Equation), a shared telemetry pipeline, a 6-dimension analytics engine grounded "
            "in Evidence-Centered Design (ECD) and Bayesian Knowledge Tracing (BKT), a Next.js 14 "
            "web app for teacher dashboards and admin tooling, and a SurrealDB-backed data layer.",
            align="justify")
    P(doc, "This document is the engineering counterpart to the TIE 251 Specification & Requirements "
            "document. Where the spec answers “what should be built and why,” this implementation "
            "doc answers “what was actually built, with what tools, in what order, and what's left.”",
            align="justify")

    H3(doc, "Scope of this document")
    BULLET(doc, "What was implemented during the Spring 2026 capstone")
    BULLET(doc, "Technical stack and tooling choices (with rationale, citing ADR-001)")
    BULLET(doc, "Module-level walkthrough of the game framework, telemetry pipeline, and analytics engine")
    BULLET(doc, "Data model (event schemas, BKT-state shape, aggregate metric structures)")
    BULLET(doc, "API + interface contracts")
    BULLET(doc, "Algorithms (BKT, stealth assessment, adaptive difficulty)")
    BULLET(doc, "Implementation progress vs the spec (what's done, what's pending)")
    BULLET(doc, "Known limitations + planned improvements")

    P(doc, "Final status snapshot (May 2026): 5 games shipped, ~43,000 lines of code, 440 questions "
            "across 10 JSON banks, 90,593 telemetry events captured during pipeline validation, public "
            "GitHub repo with one-click Railway deploy.", align="justify")

    PAGE_BREAK(doc)

    # =========================================================
    # 2. System Architecture
    # =========================================================
    H1(doc, "2. System Architecture")

    P(doc, "EdGame is a three-tier web architecture. Tier 1 is the in-browser game client (KAPLAY.js). "
            "Tier 2 is a Next.js 14 application server (API routes + ECD analytics engine + SurrealDB). "
            "Tier 3 is the teacher / admin dashboards (also Next.js, sharing the same monorepo).",
            align="justify")

    FIGURE(doc, FIG / "fig_a_system_arch.png",
           "Figure A. EdGame Phase-1 system architecture across 3 tiers. Per ADR-001 (Mar 2026).")

    H2(doc, "2.1 Tier 1 — Game clients")
    P(doc, "Each of the 5 games is an independent KAPLAY.js application served as static HTML + ES "
            "modules. KAPLAY is loaded from a public CDN (unpkg @v3001.x) so there is no bundler step. "
            "Each game ships a `?debug=1` mode that opens a second window streaming live telemetry "
            "via `BroadcastChannel`, and a `?bot=1` mode that exposes `window.__edgameBot` for "
            "Puppeteer-driven regression bots. The same telemetry events that the bots produce are "
            "what real students will generate in production.", align="justify")

    H2(doc, "2.2 Tier 2 — Application server")
    P(doc, "Next.js 14 with the App Router. Server Components reduce client bundle size for "
            "schools on low-bandwidth networks. API Routes (Route Handlers) deliver REST-style "
            "JSON endpoints for session creation, event ingestion, and analytics aggregation. "
            "The ECD analytics engine runs as in-process Node modules invoked from the API routes "
            "or as scheduled cron jobs (daily metric rollups). SurrealDB stores users, classes, "
            "game sessions, raw telemetry events, and derived aggregate metrics.",
            align="justify")

    H2(doc, "2.3 Tier 3 — Dashboards")
    BULLET(doc, "Teacher dashboard: class roster + Top-3 weekly insights / student + mastery heatmap + at-risk alerts")
    BULLET(doc, "Admin console: school setup, license management, roster import (Clever or CSV), GDPR / FERPA data exports + deletions")
    BULLET(doc, "Live ECD-profile viewer (Concept Cascade onwards): a second-window debug viewer that streams real-time analytics during gameplay. Used in demos and research.")
    BULLET(doc, "Bot drivers: Puppeteer-based clients that drive each game programmatically for regression testing and dataset generation.")

    H2(doc, "2.4 Cross-cutting concerns")
    BULLET(doc, "Authentication via NextAuth.js (OAuth: Google + Microsoft; magic-link email).")
    BULLET(doc, "Authorization via SurrealDB native `PERMISSIONS` clauses on tables — no application-layer ACL plumbing.")
    BULLET(doc, "Telemetry conforms to the xAPI standard (Actor-Verb-Object), interoperable with any LRS.")
    BULLET(doc, "Static deploy: Dockerfile + serve.json + landing index.html enable one-click Railway deploy with the games working out of the box; telemetry POSTs fall back to localStorage if no server is reachable.")

    PAGE_BREAK(doc)

    # =========================================================
    # 3. Tools and Technologies
    # =========================================================
    H1(doc, "3. Tools and Technologies")

    H2(doc, "3.1 Phase-1 production stack")
    TABLE(doc,
        headers=["Layer", "Technology", "Version", "Rationale"],
        rows=[
            ["Game engine",           "KAPLAY.js",           "3001.x",   "Simpler API than Phaser; CDN-loadable; smaller bundle (~80 KB gzipped vs 700 KB). ADR-001 §2."],
            ["Web framework",         "Next.js (App Router)", "14.x",     "Server Components for low-bandwidth dashboards; native API routes; Vercel/Railway-friendly."],
            ["Frontend UI",           "React + Tailwind CSS + shadcn/ui", "React 18", "Rapid component development; design consistency."],
            ["Database",              "SurrealDB",            "1.0.x",    "Multi-model (doc + graph + relational); built-in permissions; KSA data residency. ADR-001 §3."],
            ["Auth",                  "NextAuth.js",          "5.x",      "OAuth providers + magic-link; integrates with SurrealDB user records."],
            ["Telemetry standard",    "xAPI",                 "1.0.3",    "Industry standard, vendor-neutral; LRS-compatible."],
            ["Monorepo",              "pnpm + Turborepo",     "pnpm 8 / turbo 2", "Incremental builds, shared packages, fast install. ADR-001 §5."],
            ["Hosting / CI",          "Railway",              "—",        "One-click deploy from GitHub; persistent containers; no edge cold-starts. ADR-001 §4."],
            ["Demo static deploy",    "serve@14",             "14.x",     "Tiny static server used for the public Railway demo (games-only mode)."],
            ["Game audio / sprites",  "PNG / OGG / MP3",      "—",        "Native browser support; no plugin runtime."],
        ],
        col_widths=[1.3, 1.5, 0.9, 3.3])

    H2(doc, "3.2 Development + automation tools")
    TABLE(doc,
        headers=["Tool", "Purpose"],
        rows=[
            ["Puppeteer (puppeteer-core)",     "Drives the 5 games headlessly for telemetry generation, regression testing, and promo-video recording."],
            ["Chrome DevTools Protocol (CDP)", "Used by `tools/record-promo-video.js` for screencast capture (Page.startScreencast → ffmpeg)."],
            ["ffmpeg",                         "Encodes screencast frames to h.264 MP4 for the 5 promo videos in reports/promo-videos/."],
            ["Anthropic Claude API",           "Content authoring assist (question banks, dashboard summaries). A tool, not a moat."],
            ["python-docx + openpyxl + matplotlib + Pillow", "Generation of the business plan, this implementation doc, and the financial model from versioned source data."],
            ["Pyright",                        "Static type-checking of the Python tooling."],
            ["GitHub Actions (planned)",       "Will run `pnpm typecheck`, `pnpm lint`, and a smoke run of the 5 games on every PR (Phase-1 backlog)."],
        ],
        col_widths=[2.3, 4.7])

    H2(doc, "3.3 What we explicitly do not use")
    BULLET(doc, "Phaser — superseded by KAPLAY before Phase 1 (ADR-001 §2).")
    BULLET(doc, "Supabase — superseded by SurrealDB to consolidate permissions and multi-model storage (ADR-001 §3).")
    BULLET(doc, "AWS / EKS / Kafka / Spark — premature for Phase 1 scale; deferred to Phase 3 when needed.")
    BULLET(doc, "Custom auth / RBAC plumbing — handled by NextAuth + SurrealDB native permissions.")
    BULLET(doc, "Heavy real-time multiplayer infrastructure (SpacetimeDB, etc.) — deferred to Phase 2.")

    PAGE_BREAK(doc)

    # =========================================================
    # 4. Frontend / Game-Client Implementation
    #    (template's "Hardware Implementation" — N/A; adapted)
    # =========================================================
    H1(doc, "4. Frontend / Game-Client Implementation")

    P(doc, "EdGame is software-only — no embedded hardware. This section adapts the template's "
            "“Hardware Implementation” to cover the game-client side of the system, where the "
            "browser is effectively our “runtime hardware.”", italic=True, color=GREY)

    H2(doc, "4.1 Common game architecture")
    P(doc, "All 5 games share the same code skeleton (~70% common, ~30% game-specific):", align="justify")
    BULLET(doc, "`apps/games/<game>/index.html` — KAPLAY canvas + `?debug=1` / `?bot=1` URL-param handling")
    BULLET(doc, "`apps/games/<game>/main.js` — KAPLAY init, scene registration, global event bus")
    BULLET(doc, "`apps/games/<game>/src/scenes/` — menu, game scenes, results, debug")
    BULLET(doc, "`apps/games/<game>/src/systems/telemetry.js` — local event buffer + xAPI emission")
    BULLET(doc, "`apps/games/<game>/src/systems/questionEngine.js` — MCQ overlay, Fisher-Yates shuffle, persona answering hooks")
    BULLET(doc, "`apps/games/<game>/src/systems/progression.js` — per-player BKT state, badges, XP")
    BULLET(doc, "`apps/games/<game>/src/components/questionOverlay.js` — shared question UI")
    BULLET(doc, "`apps/games/<game>/src/components/hudRenderer.js` — HUD layout per game")
    BULLET(doc, "`apps/games/<game>/data/questions/*.json` — curriculum-aligned question banks")

    H2(doc, "4.2 Per-game implementation")
    TABLE(doc,
        headers=["Game", "Genre", "Subject", "Distinct mechanic", "Telemetry signature"],
        rows=[
            ["Pulse Realms",       "3v3 Team Arena",      "Math + Science",      "Question-gated ability casts; team comms",   "Communication frequency + ability accuracy"],
            ["Concept Cascade",    "Tower Defense",       "Math",                "Tower placement under wave pressure",         "Strategy variation + resource allocation"],
            ["Knowledge Quest",    "Turn-Based RPG",      "Math + Science",      "Spell selection with timing-ring minigame",   "Timing precision + risk-taking"],
            ["Lab Explorer",       "Virtual Science Lab", "Chemistry / Physics", "Experiment design with safety guardrails",    "Experimental variation + measurement accuracy"],
            ["Survival Equation",  "Cooperative Puzzle",  "Applied STEM",        "Multi-step team puzzles, role specialization", "Collaboration index + role-adoption pattern"],
        ],
        col_widths=[1.4, 1.4, 1.4, 1.7, 2.0])

    H2(doc, "4.3 KAPLAY-specific pitfalls discovered + fixed")
    P(doc, "Twelve recurring KAPLAY bugs were discovered during playtest and have been documented "
            "in `~/.claude/projects/.../memory/feedback_kaplay_pitfalls.md`. Selected highlights:",
            align="justify")
    BULLET(doc, "`k.lifespan({fade: x})` requires `k.opacity()` on the same object or crashes the scene.")
    BULLET(doc, "`k.onClick(() => …)` is a GLOBAL click listener (not attached to any object); always y-range guard.")
    BULLET(doc, "AI-generated question JSONs default to `correctIndex: 0`; we added Fisher-Yates shuffling in the question engine to remap on every load.")
    BULLET(doc, "`k.timeScale` does not exist in KAPLAY 3001 — to speed up bot drivers we patch `window.requestAnimationFrame` to multiply the callback's `t` parameter.")
    BULLET(doc, "Bracketed strings like `[LR]` in text fields collide with KAPLAY's styled-text parser; switched to angle quotes `‹LR›`.")

    PAGE_BREAK(doc)

    # =========================================================
    # 5. Software Implementation
    # =========================================================
    H1(doc, "5. Software Implementation")

    H2(doc, "5.1 Monorepo layout")
    CODE(doc,
        "edgame-platform/\n"
        "├── apps/\n"
        "│   ├── games/{pulse-realms, concept-cascade, knowledge-quest, lab-explorer, survival-equation}/\n"
        "│   └── web/                  # Next.js 14 dashboard + API routes\n"
        "├── packages/\n"
        "│   ├── shared/               # types, validators, SurrealDB client\n"
        "│   └── ui/                   # shadcn/ui shared components\n"
        "├── db/\n"
        "│   ├── migrations/           # SurrealQL schema migrations\n"
        "│   └── seeds/                # seed data for dev / pilot\n"
        "├── docs/\n"
        "│   ├── adr/                  # architecture decision records\n"
        "│   ├── assessment/           # ECD docs + coverage matrix\n"
        "│   └── plans/                # execution plans\n"
        "├── reports/                  # sample telemetry CSVs + promo videos + business plan\n"
        "├── tools/                    # bot drivers + business-plan + final-submission generators\n"
        "└── (root) Dockerfile, serve.json, index.html (Railway one-click deploy)\n")

    H2(doc, "5.2 Main modules")
    TABLE(doc,
        headers=["Module", "Path", "Purpose"],
        rows=[
            ["Game runtime",              "apps/games/*/main.js + src/",        "Per-game KAPLAY init + scene graph"],
            ["Question engine",           "apps/games/*/src/systems/questionEngine.js", "MCQ overlay; Fisher-Yates shuffle; persona hooks for bots"],
            ["Telemetry client",          "apps/games/*/src/systems/telemetry.js",       "Local event buffer; 10-second batched POST; localStorage fallback"],
            ["Progression / BKT client",  "apps/games/*/src/systems/progression.js",     "Per-player BKT state; badge / XP; mastery thresholds"],
            ["Debug bridge",              "apps/games/*/src/systems/debugBridge.js",     "BroadcastChannel feed of telemetry to the debug viewer"],
            ["Bot driver (shared)",       "tools/lib/bot-common.js",                     "CSV writer + persona library + browser launcher + time-scale patch"],
            ["Bot drivers (per game)",    "tools/play-and-capture-<game>.js",            "5 game-specific session-play functions"],
            ["Promo video recorder",      "tools/record-promo-video.js",                 "Puppeteer + CDP screencast + ffmpeg pipe"],
            ["Business plan generator",   "tools/business-plan/generate_plan.py",        "DOCX builder from `web_research.json` and `financial_summary.json`"],
            ["Final-submission generators","tools/final-submission/generate_*_doc.py",   "This document + the TIE 251 spec DOCX"],
            ["Static site server",        "Dockerfile + serve.json + index.html",        "Railway one-click deploy of the games as a static site"],
        ],
        col_widths=[1.9, 2.6, 2.5])

    H2(doc, "5.3 Cross-game program flow")
    CODE(doc,
        "1. Student opens game URL → KAPLAY loads from CDN (~80 KB gzipped)\n"
        "2. Menu scene: bot/debug params parsed, telemetry session started\n"
        "3. Game scene: question engine + KAPLAY game loop tick at 30+ fps\n"
        "4. Per-event hooks: telemetry.event(type, payload) on every relevant action\n"
        "5. Every 10 s: batched POST /api/sessions/<id>/events (or localStorage if offline)\n"
        "6. Session end: telemetry.endSession() → final POST + redirect to result scene\n"
        "7. Server: validates → stores in SurrealDB → triggers metric rollup\n"
        "8. Teacher dashboard: queries derived metrics, renders Top-3 insights\n")

    H2(doc, "5.4 Configuration + logging + error handling")
    BULLET(doc, "Config: all per-environment vars in `.env` (read by Next.js); `apiBase` URL param overrides telemetry endpoint for local development.")
    BULLET(doc, "Logging: client uses `console.warn` for recoverable errors; server uses pino structured logging (planned).")
    BULLET(doc, "Error handling: `pageerror` events are swallowed silently in bot drivers; the games themselves run try/catch around all telemetry pushes so a failed POST never breaks gameplay.")
    BULLET(doc, "Offline mode: if telemetry POST returns 404 / network error, events are persisted to `localStorage` under `<game>_sessions` and flushed on next successful POST (currently a per-game key; Phase-1 pilot will add merge-on-reconnect logic).")

    PAGE_BREAK(doc)

    # =========================================================
    # 6. Data Design
    # =========================================================
    H1(doc, "6. Data Design")

    H2(doc, "6.1 What data we collect")
    BULLET(doc, "Identity: `user_id` (anonymized in research exports), `school_id`, `class_id`, `assignment_id`")
    BULLET(doc, "Session: `session_id`, `started_at`, `ended_at`, `duration_seconds`, `completed`")
    BULLET(doc, "Per-event: `event_id`, `event_type`, `timestamp_ms`, `payload` (free-form JSON shaped to event type)")
    BULLET(doc, "Derived per session: 6-dimension aggregate scores, BKT mastery delta, top-3 surfaced insights")
    BULLET(doc, "Derived per day per student: time-on-task, accuracy by concept, error pattern mode, improvement slope")

    H2(doc, "6.2 Event types in Phase 1")
    P(doc, "Across all 5 games we currently use 28 event types. Selected examples:")
    TABLE(doc,
        headers=["Event type", "Triggered by", "Payload fields"],
        rows=[
            ["session_start",         "Game-menu Play button",          "student_id, game_id, persona"],
            ["question_served",       "Question overlay opens",         "question_id, subject, difficulty, presented_options"],
            ["question_answered",     "Player selects an option",       "question_id, selected_index, correct, response_time_ms"],
            ["ability_cast",          "Pulse Realms / Knowledge Quest", "ability_id, target_id, mp_cost"],
            ["tower_placed",          "Concept Cascade",                "tower_type, tile_col, tile_row, gold_spent"],
            ["enemy_killed",          "Concept Cascade",                "enemy_type, reward, wave_number"],
            ["lab_experiment_run",    "Lab Explorer",                   "experiment_id, parameters, result_summary"],
            ["spell_choice",          "Knowledge Quest",                "spell_id, mp_remaining"],
            ["timing_cast",           "Knowledge Quest",                "spell_id, timing_quality (perfect|good|ok|miss)"],
            ["chat_message",          "Survival Equation",              "message_text, sender_role, recipient_role"],
            ["puzzle_step_complete",  "Survival Equation",              "puzzle_id, step_id, correct, score, response_time_ms"],
            ["session_end",           "Player exits or timer expires",  "duration_seconds, completed, score, summary"],
        ],
        col_widths=[2.3, 2.4, 2.3])

    H2(doc, "6.3 SurrealDB schema (excerpt)")
    CODE(doc,
        "-- SurrealQL schema for Phase 1 (db/migrations/0001_core.surql)\n\n"
        "DEFINE TABLE schools SCHEMAFULL;\n"
        "DEFINE FIELD name      ON schools TYPE string;\n"
        "DEFINE FIELD country   ON schools TYPE string;\n"
        "DEFINE FIELD license   ON schools TYPE record<licenses>;\n\n"
        "DEFINE TABLE users SCHEMAFULL\n"
        "  PERMISSIONS\n"
        "    FOR select WHERE id = $auth.id OR $auth.role = 'admin'\n"
        "    FOR update WHERE id = $auth.id;\n"
        "DEFINE FIELD email     ON users TYPE string;\n"
        "DEFINE FIELD role      ON users TYPE string ASSERT $value INSIDE ['teacher','student','admin'];\n"
        "DEFINE FIELD school    ON users TYPE record<schools>;\n\n"
        "DEFINE TABLE game_sessions SCHEMAFULL\n"
        "  PERMISSIONS\n"
        "    FOR select WHERE student = $auth.id OR\n"
        "                     $auth.role IN ['teacher', 'admin'];\n"
        "DEFINE FIELD student        ON game_sessions TYPE record<users>;\n"
        "DEFINE FIELD assignment     ON game_sessions TYPE option<record<assignments>>;\n"
        "DEFINE FIELD game           ON game_sessions TYPE string;\n"
        "DEFINE FIELD started_at     ON game_sessions TYPE datetime;\n"
        "DEFINE FIELD ended_at       ON game_sessions TYPE option<datetime>;\n"
        "DEFINE FIELD raw_events     ON game_sessions TYPE array DEFAULT [];\n"
        "DEFINE FIELD derived        ON game_sessions TYPE object DEFAULT {};\n\n"
        "DEFINE TABLE student_metrics_daily SCHEMAFULL;\n"
        "DEFINE FIELD student   ON student_metrics_daily TYPE record<users>;\n"
        "DEFINE FIELD date      ON student_metrics_daily TYPE datetime;\n"
        "DEFINE FIELD game      ON student_metrics_daily TYPE string;\n"
        "DEFINE FIELD cognitive ON student_metrics_daily TYPE object DEFAULT {};  -- accuracy, error type, BKT delta\n"
        "DEFINE FIELD engagement ON student_metrics_daily TYPE object DEFAULT {}; -- play time, session count\n"
        "DEFINE FIELD strategic ON student_metrics_daily TYPE object DEFAULT {};\n"
        "DEFINE FIELD social    ON student_metrics_daily TYPE object DEFAULT {};\n"
        "DEFINE FIELD affective ON student_metrics_daily TYPE object DEFAULT {};\n"
        "DEFINE FIELD temporal  ON student_metrics_daily TYPE object DEFAULT {};\n")

    H2(doc, "6.4 Example records")
    P(doc, "An anonymized `question_answered` event:")
    CODE(doc,
        '{\n'
        '  "event_id": "evt_2026_05_13_142010_q42_abc",\n'
        '  "event_type": "question_answered",\n'
        '  "timestamp_ms": 1747249210123,\n'
        '  "payload": {\n'
        '    "session_id": "session_2026_05_13_142000_abc",\n'
        '    "student_id": "student_4f3a",\n'
        '    "question_id": "math_fractions_007",\n'
        '    "subject": "mathematics",\n'
        '    "difficulty": 3,\n'
        '    "selected_index": 2,\n'
        '    "correct": false,\n'
        '    "response_time_ms": 8420,\n'
        '    "hints_used": 1,\n'
        '    "context": "tower_placement"\n'
        '  }\n'
        '}\n')

    H2(doc, "6.5 Telemetry corpus (sample dataset)")
    P(doc, "We have generated and shipped 5 CSV datasets in `reports/sample-telemetry/`, "
            "one per game, plus the original 50,432-row Concept Cascade dataset:", align="justify")
    TABLE(doc,
        headers=["File", "Rows", "Sessions", "Avg events / session"],
        rows=[
            ["telemetry_events.csv (Concept Cascade)",          "50,432",  "543",  "92.9"],
            ["pulse_realms_events.csv",                          "10,018",  "604",  "16.6"],
            ["knowledge_quest_events.csv",                       "10,044",  "287",  "35.0"],
            ["lab_explorer_events.csv",                          "10,019",  "490",  "20.4"],
            ["survival_equation_events.csv",                     "10,075",  "146",  "69.0"],
            ["Total",                                             "90,588", "2,070", ""],
        ],
        col_widths=[3.4, 1.0, 1.0, 1.7])

    PAGE_BREAK(doc)

    # =========================================================
    # 7. APIs and Interfaces
    # =========================================================
    H1(doc, "7. APIs and Interfaces")

    H2(doc, "7.1 Game-client → server (REST + JSON)")
    TABLE(doc,
        headers=["Method", "Endpoint", "Body", "Returns", "Auth"],
        rows=[
            ["POST",  "/api/sessions",                    "{ game_id, assignment_id? }",   "{ session_id }",                  "Student"],
            ["POST",  "/api/sessions/<id>/events",        "{ events: [xAPI statements] }", "{ accepted: N, rejected: M }",    "Student (token bound to session)"],
            ["PATCH", "/api/sessions/<id>",               "{ ended_at, score, completed }","{ ok: true }",                    "Student"],
            ["GET",   "/api/sessions/<id>/metrics",       "—",                              "{ cognitive, engagement, ... }",  "Teacher"],
            ["GET",   "/api/assignments",                 "—",                              "{ assignments: [...] }",          "Teacher"],
            ["POST",  "/api/assignments",                 "{ class_id, game_id, due_at }", "{ assignment_id }",                "Teacher"],
            ["GET",   "/api/analytics/class/<id>",        "?window=7d",                     "{ students: [{ insights: [...] }] }", "Teacher"],
            ["GET",   "/api/analytics/student/<id>",      "?window=30d",                    "{ trajectory, mastery, alerts }", "Teacher"],
            ["POST",  "/api/auth/...",                    "(NextAuth)",                     "session cookie",                  "Public"],
        ],
        col_widths=[0.7, 2.6, 2.0, 1.5, 1.3])

    H2(doc, "7.2 Telemetry event contract (xAPI subset)")
    P(doc, "All telemetry events follow the xAPI Actor-Verb-Object pattern. Each event includes:")
    BULLET(doc, "`actor` — anonymized student_id (hashed before leaving the device for research exports)")
    BULLET(doc, "`verb` — one of the 28 event types listed in §6.2 (e.g. `question_answered`)")
    BULLET(doc, "`object` — what was acted on (the question, the tower, the spell, the puzzle step)")
    BULLET(doc, "`result` (optional) — outcome data (correct/incorrect, score, response time)")
    BULLET(doc, "`context` — session_id + game_id + scene_id + extension fields")
    BULLET(doc, "`timestamp` — ISO-8601 with millisecond precision")

    H2(doc, "7.3 Internal interface contracts")
    BULLET(doc, "`Telemetry` ⇄ `QuestionEngine`: when a question is answered the question engine calls `telemetry.event('question_answered', payload)` with a stable schema.")
    BULLET(doc, "`Telemetry` ⇄ `DebugBridge`: every event is also published to `BroadcastChannel('edgame-debug')` when `?debug=1`. The debug viewer is a passive subscriber, never a writer.")
    BULLET(doc, "`ECD Engine` ⇄ `SurrealDB`: derived metrics are written to `student_metrics_daily` once per day per student per game.")
    BULLET(doc, "Bot drivers ⇄ `window.__edgameBot`: bot mode exposes `{ k, telemetry, gameStateStore, currentQuestion }` so Puppeteer can read internal state without OCR'ing the canvas.")

    H2(doc, "7.4 External integrations (Phase-1 P0)")
    BULLET(doc, "Google Classroom (LTI 1.3): roster import + assignment publish; uses Google OAuth for SSO")
    BULLET(doc, "Clever (US K-12): roster sync + magic-link SSO")
    BULLET(doc, "Anthropic Claude API: content-authoring assistance (server-side; never user-facing)")

    FIGURE(doc, FIG / "fig_b_telemetry_flow.png",
           "Figure B. Telemetry event flow from client buffer to dashboard, with target latencies.")

    PAGE_BREAK(doc)

    # =========================================================
    # 8. Algorithms and Logic
    # =========================================================
    H1(doc, "8. Algorithms and Logic")

    H2(doc, "8.1 The 6-dimension framework")
    P(doc, "Every analytics output rolls up into one of 6 dimensions, each grounded in published "
            "research:", align="justify")
    BULLET(doc, "Cognitive — correctness, response time, BKT mastery, error-type classification")
    BULLET(doc, "Engagement — play time, session frequency, voluntary replay rate, dropout heatmaps")
    BULLET(doc, "Strategic — action-variation index, problem-solving paths, productive persistence")
    BULLET(doc, "Social — communication quality, role adoption, team contribution equity (multi-player games)")
    BULLET(doc, "Affective / SEL — frustration indicators, persistence after failure, growth mindset (CASEL)")
    BULLET(doc, "Temporal — learning rate, knowledge decay, improvement trajectory")

    FIGURE(doc, FIG / "fig_c_ecd_model.png",
           "Figure C. ECD 4-model framework + the 6 dimensions it projects onto.")

    H2(doc, "8.2 Bayesian Knowledge Tracing")
    P(doc, "BKT (Corbett & Anderson, 1995) models per-skill mastery as a hidden Markov chain "
            "with four parameters per skill: p(L₀), p(T), p(S), p(G):", align="justify")
    BULLET(doc, "p(L₀) — prior probability the student already knows the skill")
    BULLET(doc, "p(T) — probability the student transitions from not-knowing to knowing on a successful practice")
    BULLET(doc, "p(S) — slip probability (knows the skill but answers wrong)")
    BULLET(doc, "p(G) — guess probability (doesn't know the skill but answers right)")
    P(doc, "After each observed answer, p(L) is updated via Bayes' rule. EdGame uses initial "
            "values p(L₀)=0.3, p(T)=0.2, p(S)=0.1, p(G)=0.25 per skill, tuned per-question as we "
            "accumulate real student data. Mastery is decided by thresholding p(L):", align="justify")
    FIGURE(doc, FIG / "fig_d_bkt_thresholds.png",
           "Figure D. BKT mastery thresholds + the pedagogical actions tied to each zone.")

    H2(doc, "8.3 Stealth-assessment evidence rules")
    P(doc, "For each game we maintain a per-skill evidence-rule table that maps observed event "
            "patterns to BKT updates. Example evidence rule from Concept Cascade (math.fractions):",
            align="justify")
    CODE(doc,
        "rule.id            = 'math.fractions.add_unlike.E07'\n"
        "rule.triggers_when = question.subject == 'fractions' AND question.difficulty >= 3\n"
        "rule.updates       = {\n"
        "    skill: 'fractions.add_unlike_denominators',\n"
        "    correct_evidence_strength: 1.0,\n"
        "    wrong_evidence_strength:   1.0 if hints_used == 0 else 0.5,\n"
        "}\n"
        "rule.also_emits    = [\n"
        "    'misconception_observed' IF wrong AND response_time_ms < 3000\n"
        "        AND answer_index in [common_misconception_indices],\n"
        "]\n")

    H2(doc, "8.4 Adaptive difficulty (Phase 1)")
    P(doc, "Each game uses a simple difficulty-adaptive question selector:", align="justify")
    CODE(doc,
        "def select_next_question(student, skill):\n"
        "    p_L = bkt.p_mastery(student, skill)\n"
        "    if p_L < 0.4:     pool = questions[skill][difficulty <= 2]   # scaffolded\n"
        "    elif p_L < 0.8:   pool = questions[skill][2 <= difficulty <= 4] # learning zone\n"
        "    else:             pool = questions[skill][difficulty >= 4]   # mastery / enrichment\n"
        "    return weighted_random(pool, by='last_seen_recency')\n")

    H2(doc, "8.5 At-risk detection (Phase 1)")
    P(doc, "Heuristic, not ML — defensible by month-12 evidence study:", align="justify")
    BULLET(doc, "Engagement decline: > 30% drop in weekly session count over a 3-week trailing window")
    BULLET(doc, "Performance trend: 7-day-average accuracy down > 15% with consistent topic exposure")
    BULLET(doc, "Frustration spike: time-to-answer doubled with 'hint requested' rate > 0.4")
    BULLET(doc, "If any 2 of 3 conditions fire, flag student as `at-risk` with an actionable note for the teacher.")

    PAGE_BREAK(doc)

    # =========================================================
    # 9. Implementation Progress
    # =========================================================
    H1(doc, "9. Implementation Progress")

    FIGURE(doc, FIG / "fig_e_impl_progress.png",
           "Figure E. Implementation progress per game (May 2026). Green = done; gold = scheduled for Phase-1 pilot.")

    H2(doc, "9.1 Completed")
    BULLET(doc, "5 KAPLAY.js games shipped (Pulse Realms, Concept Cascade, Knowledge Quest, Lab Explorer, Survival Equation)")
    BULLET(doc, "~43,000 lines of code across the monorepo")
    BULLET(doc, "Shared telemetry pipeline (xAPI events) implemented across all 5 games")
    BULLET(doc, "Debug-mode live ECD profile viewer in every game (`?debug=1`)")
    BULLET(doc, "Bot-mode (`?bot=1`) + 5 Puppeteer drivers + shared bot-common library")
    BULLET(doc, "90,593 telemetry events captured to validate the pipeline end-to-end")
    BULLET(doc, "5 promo MP4 videos (one per game, ~30-45 s each, 1280×720 h.264)")
    BULLET(doc, "440 questions across 10 JSON banks covering math, science, chemistry, physics, applied STEM, SEL")
    BULLET(doc, "ADR-001 documenting all Phase-1 binding tech decisions")
    BULLET(doc, "ECD docs for all 5 games (`docs/assessment/ecd/`)")
    BULLET(doc, "Live one-click Railway deploy (Dockerfile + serve.json + landing page)")
    BULLET(doc, "Business plan (38 pages, 14 figures, 30 cited sources) + 5-yr financial model")
    BULLET(doc, "Signed Team Charter v3 (March 2026)")

    H2(doc, "9.2 In progress (May → Sep 2026)")
    BULLET(doc, "Next.js teacher dashboard end-to-end implementation (mock data → real SurrealDB)")
    BULLET(doc, "Admin console: school setup, roster import, license tooling")
    BULLET(doc, "Production SurrealDB deployment on Railway (separate service from the Next.js app)")
    BULLET(doc, "KSA PDPL + COPPA gap analysis with named legal counsel")

    H2(doc, "9.3 Pending (post-seed)")
    BULLET(doc, "Clever + Google Classroom roster sync (Phase-1 pilot integration)")
    BULLET(doc, "Curriculum mapping to 3 GCC programs (Saudi national, IB, IGCSE)")
    BULLET(doc, "Audio + final-art polish (the games currently use procedural KAPLAY shapes for most entities; see `docs/ASSET-CHECKLIST.md`)")
    BULLET(doc, "IRB-approved efficacy study with 1 university research partner (target: Q4 2027)")
    BULLET(doc, "Phase-2: native mobile apps, multiplayer state sync, parent portal")

    H2(doc, "9.4 Team contributions (Spring 2026 capstone)")
    BULLET(doc, "Founder / CEO (placeholder name): product vision, business plan, fund-raising, GCC pilot outreach")
    BULLET(doc, "Co-founder / CTO (placeholder name): KAPLAY game framework + telemetry pipeline + Next.js / SurrealDB scaffolding")
    BULLET(doc, "Co-founder / Head of Pedagogy (placeholder name): ECD framework authoring, curriculum mapping, question-bank curation")
    BULLET(doc, "Co-founder / Head of GTM (placeholder name): KAUST + NEOM relationships, pricing analysis, founder-led BD")
    BULLET(doc, "AI tooling (Anthropic Claude API): content-authoring assistance, doc-generation pipelines, code-review pair")

    PAGE_BREAK(doc)

    # =========================================================
    # 10. Limitations and Future Improvements
    # =========================================================
    H1(doc, "10. Limitations and Future Improvements")

    H2(doc, "10.1 Current limitations (honest)")
    BULLET(doc, "Telemetry corpus is overwhelmingly bot-driven (Puppeteer playthroughs). Real human-played session count is small; we treat this as a pipeline-validation milestone, not as efficacy evidence.")
    BULLET(doc, "Unit-economics figures in the business plan are forecasts; zero paid schools as of May 2026.")
    BULLET(doc, "Most game entities are procedural KAPLAY shapes (e.g. `k.rect`, `k.circle`); only Pulse Realms uses real character sprites. Asset polish is itemised in `docs/ASSET-CHECKLIST.md`.")
    BULLET(doc, "No real multiplayer infrastructure yet — Pulse Realms uses bot allies, Survival Equation uses scripted AI partners. Real multiplayer is Phase 2 work.")
    BULLET(doc, "Heuristic at-risk detection only — no trained ML model in Phase 1.")
    BULLET(doc, "Arabic UI / RTL support is not in Phase 1 (only English).")
    BULLET(doc, "Compliance: KSA PDPL Article 29 (data residency) requires a Saudi datacenter we have not yet contracted.")

    H2(doc, "10.2 Future improvements (in priority order)")
    BULLET(doc, "Sign the first paid pilot with a GCC private K-12 operator — unblocks the first cohort of real student telemetry.")
    BULLET(doc, "Run the IRB-approved efficacy study with a university partner — produces the publishable evidence the BMC and business plan reference.")
    BULLET(doc, "Real-multiplayer infrastructure for Pulse Realms and Survival Equation (SpacetimeDB or Liveblocks).")
    BULLET(doc, "Trained at-risk ML model (CatBoost or XGBoost on real cohort data; expected F1 ≥ 0.77 per literature).")
    BULLET(doc, "Native mobile apps for student access on Chromebooks-free schools.")
    BULLET(doc, "Curriculum publisher OEM API + white-label embedding (Pearson, McGraw-Hill, Cambridge).")
    BULLET(doc, "Arabic UI + RTL layout for direct sale to Saudi public schools (~5 M students).")

    PAGE_BREAK(doc)

    # =========================================================
    # 11. References
    # =========================================================
    H1(doc, "11. References")

    H2(doc, "11.1 Internal repo documents")
    BULLET(doc, "docs/adr/001-phase1-architecture.md — binding Phase-1 tech decisions")
    BULLET(doc, "docs_markdown/spec-v1.0.md — original specification (Feb 2026)")
    BULLET(doc, "docs_markdown/bom-v1.0.md + bom-mvp.md — bill of materials")
    BULLET(doc, "docs_markdown/interface-table.md — interface contracts (full version)")
    BULLET(doc, "docs/assessment/ecd/{pulse-realms, concept-cascade, knowledge-quest, lab-explorer, survival-equation}.md — per-game competency/evidence/task/assembly models")
    BULLET(doc, "docs/assessment/coverage-matrix.json — 5-game × 6-dimension coverage matrix")
    BULLET(doc, "EdGame Analytics Blueprint.md (and .pdf) — research foundation (45 KB)")
    BULLET(doc, "worklog.md — session-by-session engineering journal (Feb-May 2026)")
    BULLET(doc, "reports/business-plan/EdGame_Business_Plan.docx — investor-ready business plan")
    BULLET(doc, "reports/business-plan/adversary-review-log.md — two-round Reach Capital + a16z reviews")

    H2(doc, "11.2 External standards + frameworks")
    BULLET(doc, "Mislevy, R., Steinberg, L., & Almond, R. (2003). Evidence-Centered Design (ETS Research Memorandum).")
    BULLET(doc, "Corbett, A., & Anderson, J. (1995). Knowledge Tracing: Modeling the acquisition of procedural knowledge.")
    BULLET(doc, "Shute, V., & Ventura, M. (2013). Stealth Assessment: Measuring and Supporting Learning in Video Games. MIT Press.")
    BULLET(doc, "Clark, D., Tanner-Smith, E., & Killingsworth, S. (2016). Digital games, design, and learning: A systematic review and meta-analysis. Review of Educational Research.")
    BULLET(doc, "Wouters, P., et al. (2013). A meta-analytic review of the role of instructional support in game-based learning. Journal of Educational Psychology.")
    BULLET(doc, "CASEL Framework (Collaborative for Academic, Social, and Emotional Learning) — https://casel.org/fundamentals-of-sel/")
    BULLET(doc, "xAPI Specification v1.0.3 — https://github.com/adlnet/xAPI-Spec")

    H2(doc, "11.3 Tools + libraries")
    BULLET(doc, "KAPLAY.js v3001 — https://kaplayjs.com/")
    BULLET(doc, "Next.js 14 App Router — https://nextjs.org/docs/app")
    BULLET(doc, "SurrealDB — https://surrealdb.com/docs")
    BULLET(doc, "NextAuth.js — https://authjs.dev/")
    BULLET(doc, "Puppeteer-core — https://pptr.dev/")
    BULLET(doc, "Railway hosting — https://railway.app/")
    BULLET(doc, "Tailwind CSS + shadcn/ui — https://ui.shadcn.com/")

    PAGE_BREAK(doc)

    # =========================================================
    # 12. Appendices
    # =========================================================
    H1(doc, "12. Appendices")

    H2(doc, "Appendix A — Build + deploy commands")
    CODE(doc,
        "# Local dev (full monorepo: dashboard + games)\n"
        "pnpm install\n"
        "pnpm dev                    # Next.js dashboard at :3000\n\n"
        "# Local dev (games only, static)\n"
        "python3 -m http.server 8899  # OR  npx serve -l 8899 .\n"
        "# → open http://localhost:8899/apps/games/<game>/index.html\n\n"
        "# Generate telemetry sample dataset (one per game)\n"
        "node tools/play-and-capture-pulse-realms.js 10000 2\n"
        "node tools/play-and-capture-concept-cascade.js 50000 4\n\n"
        "# Record a promo video\n"
        "node tools/record-promo-video.js --game pulse-realms --duration 45\n\n"
        "# Generate the business plan / spec / impl docs\n"
        ".venv/bin/python3.14 tools/business-plan/generate_plan.py\n"
        ".venv/bin/python3.14 tools/final-submission/generate_spec_doc.py\n"
        ".venv/bin/python3.14 tools/final-submission/generate_implementation_doc.py\n\n"
        "# Production Railway deploy\n"
        "git push origin master   # Railway auto-builds Dockerfile, serves on PORT\n")

    H2(doc, "Appendix B — Persona library (bot drivers)")
    P(doc, "Six personas in `tools/lib/bot-common.js` reproduce realistic student behavior for "
            "regression testing and dataset generation:", align="justify")
    TABLE(doc,
        headers=["Persona", "Accuracy", "Think-time (ms)"],
        rows=[
            ["strong_student",     "92%", "800 - 2000"],
            ["average_student",    "65%", "1500 - 4000"],
            ["struggling_student", "42%", "3000 - 7000"],
            ["risk_taker",         "70%", "600 - 1800"],
            ["methodical",         "85%", "2500 - 6000"],
            ["guesser",            "30%", "400 - 1200"],
        ],
        col_widths=[2.0, 1.4, 2.0])

    H2(doc, "Appendix C — File-count summary by directory (May 2026)")
    TABLE(doc,
        headers=["Directory", "Files", "Purpose"],
        rows=[
            ["apps/games/",          "~190",  "5 KAPLAY game environments + shared analytics framework"],
            ["apps/web/",            "~40",   "Next.js dashboard + API routes"],
            ["packages/shared/",     "~20",   "SurrealDB client + validators + types"],
            ["packages/ui/",         "~15",   "shadcn/ui shared components"],
            ["docs/",                "~25",   "ADRs, ECD docs, plans, deploy guides"],
            ["docs_markdown/",       "~10",   "Editable markdown source for the PDF technical docs"],
            ["reports/",             "~30",   "Business plan, financial model, telemetry CSVs, promo videos, progress report"],
            ["tools/",               "~25",   "Bot drivers, business-plan generators, final-submission generators, validators"],
            ["db/",                  "~10",   "SurrealQL migrations + seed data"],
            ["Total (tracked files)","~400",  "Everything not gitignored"],
        ],
        col_widths=[1.7, 1.0, 4.2])

    OUT.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(OUT))
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    write_doc()
