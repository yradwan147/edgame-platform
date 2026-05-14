"""
Architecture diagrams for the TIE 204 Implementation Details Document.

5 small figures, hand-drawn-feel via matplotlib (no graphviz dependency):

  A. System architecture: 3 tiers
  B. Telemetry event flow: client buffer → ingest → store → derive
  C. ECD model: Competency → Evidence → Task → Assembly
  D. BKT mastery trajectory diagram (3-zone bar)
  E. Implementation progress per game (5-game grid)

All figures rendered to reports/business-plan/figures-impl/ at 300 DPI to match the BP visuals.
"""

import math
from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, FancyArrow
import numpy as np

REPO = Path("/Users/yousefradwan/Library/CloudStorage/GoogleDrive-radwanf2025@gmail.com/My Drive/Yousef/KAUST/TIEVenture")
OUT = REPO / "reports" / "business-plan" / "figures-impl"
OUT.mkdir(parents=True, exist_ok=True)

PALETTE = {
    "navy":      "#1F4788",
    "sky":       "#5AC8FA",
    "gold":      "#FFD84D",
    "dark":      "#2C3E50",
    "light":     "#E8EEF9",
    "success":   "#3CB371",
    "warn":      "#FF9966",
    "danger":    "#E74C3C",
    "grey":      "#888888",
    "lightgrey": "#CFD6E2",
}

plt.rcParams.update({
    "font.family": ["Helvetica Neue", "Helvetica", "Arial", "sans-serif"],
    "font.size": 11,
    "axes.titlesize": 16,
    "axes.titleweight": "bold",
    "savefig.dpi": 300,
    "savefig.bbox": "tight",
    "figure.facecolor": "white",
    "text.parse_math": False,
})


def add_source(fig, text, y=0.02):
    fig.text(0.5, y, text, ha="center", fontsize=8, style="italic", color=PALETTE["grey"])


def make_box(ax, x, y, w, h, label, sublabel=None, color="navy", text_color="white", radius=0.15):
    box = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0.05,rounding_size={radius}",
                          facecolor=PALETTE[color], edgecolor="white", linewidth=2, zorder=3)
    ax.add_patch(box)
    ax.text(x + w/2, y + h/2 + (0.1 if sublabel else 0), label,
            ha="center", va="center", fontsize=11, fontweight="bold",
            color=text_color, zorder=4)
    if sublabel:
        ax.text(x + w/2, y + h/2 - 0.25, sublabel,
                ha="center", va="center", fontsize=9, color=text_color, zorder=4)


def make_arrow(ax, x1, y1, x2, y2, color="dark"):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color=PALETTE[color], lw=1.8))


# =====================================================================
# A. System architecture: 3 tiers
# =====================================================================
def fig_a_system_arch():
    fig, ax = plt.subplots(figsize=(13, 8))
    ax.set_xlim(0, 14); ax.set_ylim(0, 9); ax.axis("off")
    fig.suptitle("EdGame — Phase 1 System Architecture",
                 fontsize=18, fontweight="bold", color=PALETTE["dark"], y=0.96)
    fig.text(0.5, 0.92, "Three tiers: game clients (KAPLAY.js) → Next.js API + SurrealDB → teacher / admin dashboards",
             ha="center", fontsize=11, color=PALETTE["grey"])

    # Tier 1 — Game clients
    ax.add_patch(Rectangle((0.5, 6.0), 13, 2.0, facecolor=PALETTE["light"], edgecolor=PALETTE["lightgrey"], linewidth=1.5, zorder=1))
    ax.text(0.7, 7.7, "Tier 1 — Game Clients (KAPLAY.js 3001 · browser)", fontsize=11, fontweight="bold", color=PALETTE["navy"], zorder=2)
    games = ["Pulse Realms\n(3v3 arena)", "Concept\nCascade\n(tower defense)",
             "Knowledge\nQuest\n(turn-based RPG)", "Lab\nExplorer\n(physics lab)",
             "Survival\nEquation\n(co-op puzzle)"]
    for i, g in enumerate(games):
        x = 1.0 + i * 2.5
        make_box(ax, x, 6.2, 2.2, 1.2, g, color="navy", radius=0.10)

    # Tier 2 — Server + DB
    ax.add_patch(Rectangle((0.5, 3.0), 13, 2.5, facecolor=PALETTE["light"], edgecolor=PALETTE["lightgrey"], linewidth=1.5, zorder=1))
    ax.text(0.7, 5.2, "Tier 2 — Application Server (Next.js 14 App Router)", fontsize=11, fontweight="bold", color=PALETTE["navy"], zorder=2)
    make_box(ax, 0.8,  3.3, 2.3, 1.5, "API Routes\n/api/sessions\n/api/events\n/api/auth", color="sky", text_color="white", radius=0.10)
    make_box(ax, 3.4,  3.3, 2.3, 1.5, "ECD Engine\nBKT models\nMetric rollups", color="success", text_color="white", radius=0.10)
    make_box(ax, 6.0,  3.3, 2.3, 1.5, "SurrealDB\nrecords + perms\nmulti-model", color="gold", text_color="#2C3E50", radius=0.10)
    make_box(ax, 8.6,  3.3, 2.3, 1.5, "xAPI LRS\nActor-Verb-Object\nimmutable log", color="warn", text_color="white", radius=0.10)
    make_box(ax, 11.2, 3.3, 2.0, 1.5, "Background\njobs (cron)\nmetric rollups", color="danger", text_color="white", radius=0.10)

    # Tier 3 — Dashboards
    ax.add_patch(Rectangle((0.5, 0.5), 13, 2.0, facecolor=PALETTE["light"], edgecolor=PALETTE["lightgrey"], linewidth=1.5, zorder=1))
    ax.text(0.7, 2.2, "Tier 3 — Dashboards (React + Next.js Server Components)", fontsize=11, fontweight="bold", color=PALETTE["navy"], zorder=2)
    make_box(ax, 0.8,  0.7, 3.0, 1.3, "Teacher Dashboard\nTop-3 insights / student\nmastery heatmap\nat-risk alerts", color="navy", radius=0.10)
    make_box(ax, 4.1,  0.7, 3.0, 1.3, "Admin Console\nroster import (Clever)\nlicense / billing\nGDPR exports", color="navy", radius=0.10)
    make_box(ax, 7.4,  0.7, 3.0, 1.3, "Live Debug Viewer\n?debug=1 BroadcastChannel\nreal-time ECD profile\n(presentations + research)", color="success", radius=0.10)
    make_box(ax, 10.7, 0.7, 2.6, 1.3, "Bot Drivers (Puppeteer)\n?bot=1\nsynthetic telemetry\nfor regression", color="warn", radius=0.10)

    # Connecting arrows
    for x_mid in (2.1, 4.6, 7.1, 9.6, 12.1):
        make_arrow(ax, x_mid, 6.2, x_mid, 5.0, color="dark")
    for x_mid in (2.3, 5.6, 8.9, 11.7):
        make_arrow(ax, x_mid, 3.3, x_mid, 2.0, color="dark")

    add_source(fig, "Source: docs/adr/001-phase1-architecture.md (Mar 2026); see also docs_markdown/spec-v1.0.md")
    fig.savefig(OUT / "fig_a_system_arch.png")
    plt.close(fig)
    print("✓ fig_a_system_arch.png")


# =====================================================================
# B. Telemetry event flow
# =====================================================================
def fig_b_telemetry_flow():
    fig, ax = plt.subplots(figsize=(13, 5.5))
    ax.set_xlim(0, 14); ax.set_ylim(0, 6); ax.axis("off")
    fig.suptitle("Telemetry Event Flow — Client Buffer → Ingest → Store → Derive",
                 fontsize=18, fontweight="bold", color=PALETTE["dark"], y=0.96)

    stages = [
        (0.3,  "Game event\n(click, answer)",                "navy"),
        (2.6,  "Client buffer\n(10 s batch)",                "sky"),
        (4.9,  "POST\n/api/sessions/:id/events",             "success"),
        (7.2,  "Validate +\nstore (SurrealDB)",              "gold"),
        (9.5,  "Cron rollup →\nstudent_metrics_daily",        "warn"),
        (11.8, "Dashboard +\nteacher email",                  "danger"),
    ]
    for i, (x, lbl, c) in enumerate(stages):
        make_box(ax, x, 2.5, 2.0, 1.5, lbl, color=c, text_color="white" if c != "gold" else "#2C3E50", radius=0.12)
        if i < len(stages) - 1:
            make_arrow(ax, x + 2.0 + 0.05, 3.25, x + 2.3, 3.25, color="dark")

    # Notes below
    ax.text(0.3, 1.6,  "Actor-Verb-Object\n(xAPI statements)", fontsize=8.5, color=PALETTE["grey"], style="italic")
    ax.text(2.6, 1.6,  "loss-resilient:\nlocalStorage backup", fontsize=8.5, color=PALETTE["grey"], style="italic")
    ax.text(4.9, 1.6,  "p95 ingest ≤ 200 ms\nat 1,000 events/s", fontsize=8.5, color=PALETTE["grey"], style="italic")
    ax.text(7.2, 1.6,  "schema-validated;\ninvalid → DLQ",      fontsize=8.5, color=PALETTE["grey"], style="italic")
    ax.text(9.5, 1.6,  "BKT + 6-dimension\nmetric aggregation",  fontsize=8.5, color=PALETTE["grey"], style="italic")
    ax.text(11.8, 1.6, "rendered as\n‘Monday-morning insights’", fontsize=8.5, color=PALETTE["grey"], style="italic")

    # Stat box
    ax.text(7, 0.5, "Verified at 90,593 events captured in development; production target ≥ 1,000 events/sec sustained.",
            ha="center", fontsize=10, color=PALETTE["dark"], style="italic",
            bbox=dict(boxstyle="round,pad=0.4", facecolor=PALETTE["light"], edgecolor=PALETTE["navy"], linewidth=1.2))

    add_source(fig, "Source: reports/sample-telemetry/*.csv (90,593 events captured by Puppeteer drivers)", y=0.02)
    fig.savefig(OUT / "fig_b_telemetry_flow.png")
    plt.close(fig)
    print("✓ fig_b_telemetry_flow.png")


# =====================================================================
# C. ECD model — 4 nested layers
# =====================================================================
def fig_c_ecd_model():
    fig, ax = plt.subplots(figsize=(13, 8))
    ax.set_xlim(0, 14); ax.set_ylim(0, 9); ax.axis("off")
    fig.suptitle("Evidence-Centered Design — 4 nested models",
                 fontsize=18, fontweight="bold", color=PALETTE["dark"], y=0.96)
    fig.text(0.5, 0.92, "Each EdGame analytics claim is grounded in this framework (Mislevy, Steinberg & Almond, ETS, 2003)",
             ha="center", fontsize=11, color=PALETTE["grey"])

    layers = [
        ("Competency Model",  "What we want to measure (latent attributes)",
         "Example: 'fluency with two-step fraction operations'",         "navy"),
        ("Evidence Model",    "How observations link to competencies",
         "Example: 'time-to-solve + hint dependence + retry count → partial mastery'", "sky"),
        ("Task Model",        "What the student does (gameplay context)",
         "Example: 'tower placement under wave-3 economic pressure'",      "success"),
        ("Assembly Model",    "How tasks combine to support inference",
         "Example: 'level 1-3 mastery → boss-level access; lock if frustration > threshold'", "gold"),
    ]
    for i, (title, sub, ex, color) in enumerate(layers):
        y = 6.5 - i * 1.6
        make_box(ax, 0.5, y, 3.5, 1.2, title, color=color,
                 text_color="white" if color != "gold" else "#2C3E50", radius=0.15)
        ax.text(4.3, y + 0.78, sub, fontsize=11, color=PALETTE["dark"], fontweight="bold")
        ax.text(4.3, y + 0.40, ex,  fontsize=9.5, color=PALETTE["grey"], style="italic")

    # Right-side: 6 dimensions
    ax.add_patch(Rectangle((11.2, 0.6), 2.6, 8.0, facecolor=PALETTE["light"], edgecolor=PALETTE["lightgrey"], linewidth=1.5, zorder=1))
    ax.text(12.5, 8.3, "6 ECD\nDimensions", ha="center", fontsize=11, fontweight="bold", color=PALETTE["navy"])
    dims_lbl = ["Cognitive", "Engagement", "Strategic", "Social", "Affective / SEL", "Temporal"]
    dims_clr = ["navy", "sky", "success", "gold", "warn", "danger"]
    for i, (d, c) in enumerate(zip(dims_lbl, dims_clr)):
        y = 7.4 - i * 1.0
        ax.add_patch(Circle((11.7, y + 0.3), 0.2, facecolor=PALETTE[c], edgecolor="white", linewidth=1.5))
        ax.text(12.1, y + 0.3, d, fontsize=10, color=PALETTE["dark"], va="center")
        ax.text(12.1, y - 0.1, "~8-10 metrics", fontsize=8, color=PALETTE["grey"], va="center", style="italic")

    add_source(fig, "Source: Mislevy, Steinberg & Almond (ETS, 2003); EdGame Analytics Blueprint Part 2", y=0.02)
    fig.savefig(OUT / "fig_c_ecd_model.png")
    plt.close(fig)
    print("✓ fig_c_ecd_model.png")


# =====================================================================
# D. BKT mastery thresholds
# =====================================================================
def fig_d_bkt_thresholds():
    fig, ax = plt.subplots(figsize=(13, 5))
    fig.suptitle("Bayesian Knowledge Tracing — Mastery Zones",
                 fontsize=18, fontweight="bold", color=PALETTE["dark"], y=0.96)

    ax.set_xlim(0, 1); ax.set_ylim(-0.5, 2); ax.axis("off")

    # 3 colored bands on a 0-1 scale
    ax.add_patch(Rectangle((0,   0), 0.40, 1.0, facecolor=PALETTE["danger"],  alpha=0.7, edgecolor="white", linewidth=2))
    ax.add_patch(Rectangle((0.40,0), 0.40, 1.0, facecolor=PALETTE["gold"],    alpha=0.7, edgecolor="white", linewidth=2))
    ax.add_patch(Rectangle((0.80,0), 0.20, 1.0, facecolor=PALETTE["success"], alpha=0.7, edgecolor="white", linewidth=2))

    ax.text(0.20, 0.5, "Support zone\n(P < 0.4)",         ha="center", va="center", fontsize=13, fontweight="bold", color="white")
    ax.text(0.60, 0.5, "Optimal learning\n(0.4 ≤ P ≤ 0.8)", ha="center", va="center", fontsize=13, fontweight="bold", color=PALETTE["dark"])
    ax.text(0.90, 0.5, "Mastery\n(P > 0.8)",              ha="center", va="center", fontsize=13, fontweight="bold", color="white")

    # Ticks
    for x in (0.0, 0.4, 0.8, 1.0):
        ax.plot([x, x], [-0.05, 0.0], color=PALETTE["dark"], lw=1.5)
        ax.text(x, -0.15, f"{x:.1f}", ha="center", fontsize=10, color=PALETTE["dark"])
    ax.text(0.5, -0.35, "P(mastery) — Bayesian Knowledge Tracing estimate per concept (Corbett & Anderson, 1995)",
            ha="center", fontsize=10, color=PALETTE["grey"], style="italic")

    # Pedagogical actions below each zone
    ax.text(0.20, 1.50, "Action: scaffolded hint,\nmini-lesson, redirect to prereq", ha="center", fontsize=9, color=PALETTE["danger"], fontweight="bold")
    ax.text(0.60, 1.50, "Action: present targeted practice\nat current difficulty",     ha="center", fontsize=9, color="#b59700",     fontweight="bold")
    ax.text(0.90, 1.50, "Action: advance to next concept;\nunlock enrichment",          ha="center", fontsize=9, color=PALETTE["success"], fontweight="bold")

    add_source(fig, "Source: Corbett & Anderson (1995) — Knowledge Tracing; EdGame Analytics Blueprint §3.1", y=0.02)
    fig.savefig(OUT / "fig_d_bkt_thresholds.png")
    plt.close(fig)
    print("✓ fig_d_bkt_thresholds.png")


# =====================================================================
# E. Implementation progress per game (5-game grid)
# =====================================================================
def fig_e_impl_progress():
    fig, ax = plt.subplots(figsize=(13, 7))
    fig.suptitle("Implementation Progress — Status per Game (May 2026)",
                 fontsize=18, fontweight="bold", color=PALETTE["dark"], y=0.96)

    games = ["Pulse Realms", "Concept Cascade", "Knowledge Quest", "Lab Explorer", "Survival Equation"]
    features = [
        "Game shipped",
        "Telemetry (xAPI)",
        "Debug viewer (?debug=1)",
        "Bot driver (?bot=1)",
        "Sample dataset (≥10K events)",
        "Promo video",
        "Curriculum mapping (P1)",
        "ECD doc",
    ]
    # Status matrix: 1 = done, 0.5 = partial, 0 = not started
    status = np.array([
        [1, 1, 1, 1, 1],   # game shipped
        [1, 1, 1, 1, 1],   # telemetry
        [1, 1, 1, 1, 1],   # debug viewer
        [1, 1, 1, 1, 1],   # bot driver
        [1, 1, 1, 1, 1],   # sample dataset
        [1, 1, 1, 1, 1],   # promo video
        [0.5, 0.5, 0.5, 0.5, 0.5], # curriculum mapping — pilot deliverable
        [1, 1, 1, 1, 1],   # ECD doc
    ])

    ax.set_xlim(-0.5, len(games) - 0.5)
    ax.set_ylim(-0.5, len(features) - 0.5)
    ax.invert_yaxis()
    ax.set_xticks(range(len(games)))
    ax.set_xticklabels(games, rotation=18, ha="right", fontsize=10, fontweight="bold")
    ax.set_yticks(range(len(features)))
    ax.set_yticklabels(features, fontsize=10)

    for i, row in enumerate(status):
        for j, v in enumerate(row):
            if v == 1:
                ax.add_patch(Rectangle((j-0.42, i-0.42), 0.84, 0.84, facecolor=PALETTE["success"], edgecolor="white", linewidth=2))
                ax.text(j, i, "✓", ha="center", va="center", fontsize=18, fontweight="bold", color="white")
            elif v == 0.5:
                ax.add_patch(Rectangle((j-0.42, i-0.42), 0.84, 0.84, facecolor=PALETTE["gold"], edgecolor="white", linewidth=2))
                ax.text(j, i, "◑", ha="center", va="center", fontsize=18, fontweight="bold", color=PALETTE["dark"])
            else:
                ax.add_patch(Rectangle((j-0.42, i-0.42), 0.84, 0.84, facecolor=PALETTE["lightgrey"], edgecolor="white", linewidth=2))

    # Spines off
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.tick_params(length=0)

    # Legend
    leg = [
        mpatches.Patch(facecolor=PALETTE["success"],   label="Done (May 2026)"),
        mpatches.Patch(facecolor=PALETTE["gold"],      label="Partial / scheduled for Phase-1 pilot"),
        mpatches.Patch(facecolor=PALETTE["lightgrey"], label="Not started"),
    ]
    ax.legend(handles=leg, loc="lower center", bbox_to_anchor=(0.5, -0.30), ncol=3, frameon=False, fontsize=10)

    add_source(fig, "Source: EdGame internal status, May 2026 (cf. worklog.md and reports/sample-telemetry/)", y=0.005)
    fig.tight_layout(rect=(0, 0.05, 1, 0.93))
    fig.savefig(OUT / "fig_e_impl_progress.png")
    plt.close(fig)
    print("✓ fig_e_impl_progress.png")


if __name__ == "__main__":
    fig_a_system_arch()
    fig_b_telemetry_flow()
    fig_c_ecd_model()
    fig_d_bkt_thresholds()
    fig_e_impl_progress()
    print(f"\nAll 5 figures in {OUT}")
