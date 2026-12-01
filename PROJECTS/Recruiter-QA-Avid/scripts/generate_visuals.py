"""
Generate Publication-Quality Working Visuals & Previews for AVID AI Recruiter Analytics
Outputs to visualizations/:
1. 01_avid_system_architecture.png
2. 02_recruiter_query_analytics_dashboard.png
3. 03_excel_pivot_report_preview.png
"""

import os
import sys

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT_DIR)

mpl_dir = os.path.join(ROOT_DIR, ".mpl")
os.environ["MPLCONFIGDIR"] = mpl_dir
os.makedirs(mpl_dir, exist_ok=True)

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import FancyBboxPatch
import numpy as np
import pandas as pd

from backend.analytics_engine import fetch_logs_dataframe, generate_analytics_summary

VIZ_DIR = os.path.join(ROOT_DIR, "visualizations")
os.makedirs(VIZ_DIR, exist_ok=True)

print("[*] Loading live recruiter analytics data...")
df = fetch_logs_dataframe()
summary = generate_analytics_summary()


def draw_rounded_box(ax, x, y, w, h, facecolor="#FFFFFF", edgecolor="#CBD5E1", lw=1.2, radius=0.008):
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0,rounding_size={radius}",
        facecolor=facecolor, edgecolor=edgecolor, linewidth=lw,
        transform=ax.transAxes, zorder=2
    )
    ax.add_patch(box)
    return box


# =====================================================================
# 1. SYSTEM ARCHITECTURE & DATA PIPELINE DIAGRAM
# =====================================================================
print("[*] Rendering 01_avid_system_architecture.png...")
fig = plt.figure(figsize=(16, 9), dpi=220, facecolor="#F8FAFC")
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")

# Header
ax.add_patch(patches.Rectangle((0, 0.90), 1, 0.10, facecolor="#0F172A", transform=ax.transAxes, zorder=1))
ax.text(0.50, 0.962, "AVID AI: RECRUITER QUERY ANALYTICS & PORTFOLIO ARCHITECTURE",
        color="white", fontsize=15.5, fontweight="bold", ha="center", va="center", transform=ax.transAxes)
ax.text(0.50, 0.925, "React.js (Vite)  ->  FastAPI REST API  ->  Groq LLM / Contextual Engine  ->  MongoDB Logging  ->  Pandas & Excel Pivots",
        color="#93C5FD", fontsize=10, ha="center", va="center", transform=ax.transAxes)

# Layer 1: Frontend
draw_rounded_box(ax, 0.03, 0.48, 0.22, 0.36, facecolor="#EFF6FF", edgecolor="#2563EB", lw=1.8, radius=0.01)
ax.add_patch(patches.Rectangle((0.03, 0.79), 0.22, 0.05, facecolor="#2563EB", transform=ax.transAxes, zorder=3))
ax.text(0.14, 0.815, "1. FRONTEND (React + Vite)", color="white", fontsize=9.8, fontweight="bold", ha="center", va="center", transform=ax.transAxes, zorder=4)
fe_items = [
    "Interactive Portfolio UI",
    "AVID AI Floating Chat Widget",
    "Recruiter Mode (Name/Company)",
    "Live Analytics Dashboard Tab",
    "One-Click Excel Pivot Download",
    "SPA Served via FastAPI /dist",
]
for i, txt in enumerate(fe_items):
    draw_rounded_box(ax, 0.045, 0.725 - i * 0.045, 0.19, 0.035, facecolor="#FFFFFF", edgecolor="#BFDBFE", lw=0.9, radius=0.005)
    ax.text(0.14, 0.742 - i * 0.045, txt, fontsize=8.3, color="#1E3A8A", fontweight="bold", ha="center", va="center", transform=ax.transAxes, zorder=4)

# Layer 2: FastAPI Backend
draw_rounded_box(ax, 0.30, 0.48, 0.23, 0.36, facecolor="#F5F3FF", edgecolor="#7C3AED", lw=1.8, radius=0.01)
ax.add_patch(patches.Rectangle((0.30, 0.79), 0.23, 0.05, facecolor="#7C3AED", transform=ax.transAxes, zorder=3))
ax.text(0.415, 0.815, "2. FASTAPI REST BACKEND", color="white", fontsize=9.8, fontweight="bold", ha="center", va="center", transform=ax.transAxes, zorder=4)
api_items = [
    "POST /api/chat  (AI + Log)",
    "GET  /api/analytics/summary",
    "GET  /api/analytics/export-excel",
    "GET  /api/health  (DB Mode)",
    "POST /api/seed   (Demo Data)",
    "DELETE /api/logs (Reset Store)",
]
for i, txt in enumerate(api_items):
    draw_rounded_box(ax, 0.315, 0.725 - i * 0.045, 0.20, 0.035, facecolor="#FFFFFF", edgecolor="#DDD6FE", lw=0.9, radius=0.005)
    ax.text(0.415, 0.742 - i * 0.045, txt, fontsize=8.1, family="monospace", color="#4C1D95", fontweight="bold", ha="center", va="center", transform=ax.transAxes, zorder=4)

# Layer 3: AI & Intent Classification
draw_rounded_box(ax, 0.58, 0.65, 0.39, 0.19, facecolor="#ECFDF5", edgecolor="#10B981", lw=1.8, radius=0.01)
ax.add_patch(patches.Rectangle((0.58, 0.79), 0.39, 0.05, facecolor="#059669", transform=ax.transAxes, zorder=3))
ax.text(0.775, 0.815, "3. GROQ AI & INTENT ENGINE (groq_service.py)", color="white", fontsize=9.8, fontweight="bold", ha="center", va="center", transform=ax.transAxes, zorder=4)
ax.text(0.775, 0.745, "Primary: Groq API (llama-3.3-70b-versatile)  |  Fallback: Contextual Rule Engine",
        fontsize=8.8, fontweight="bold", color="#065F46", ha="center", va="center", transform=ax.transAxes, zorder=4)
ax.text(0.775, 0.695, "Classifies: Category (6 types) • Project Topic • Visitor Persona • Recruiter Flag • Latency",
        fontsize=8.4, color="#047857", ha="center", va="center", transform=ax.transAxes, zorder=4)

# Layer 4: MongoDB Event Logging
draw_rounded_box(ax, 0.58, 0.44, 0.39, 0.18, facecolor="#FFF7ED", edgecolor="#EA580C", lw=1.8, radius=0.01)
ax.add_patch(patches.Rectangle((0.58, 0.57), 0.39, 0.05, facecolor="#EA580C", transform=ax.transAxes, zorder=3))
ax.text(0.775, 0.595, "4. MONGODB EVENT LOGGER (database.py)", color="white", fontsize=9.8, fontweight="bold", ha="center", va="center", transform=ax.transAxes, zorder=4)
ax.text(0.775, 0.525, "Live MongoDB (PyMongo) + Persistent JSON Fallback (data/mongodb_events.json)",
        fontsize=8.8, fontweight="bold", color="#9A3412", ha="center", va="center", transform=ax.transAxes, zorder=4)
ax.text(0.775, 0.475, "Schema: event_id, session_id, timestamp, query, category, project_topic, is_recruiter, latency_ms",
        fontsize=8.0, color="#7C2D12", ha="center", va="center", transform=ax.transAxes, zorder=4)

# Bottom Layer: Pandas Analytics & Excel Pivot Engine
draw_rounded_box(ax, 0.03, 0.06, 0.94, 0.33, facecolor="#FFFFFF", edgecolor="#1E293B", lw=1.6, radius=0.01)
ax.add_patch(patches.Rectangle((0.03, 0.34), 0.94, 0.05, facecolor="#1E293B", transform=ax.transAxes, zorder=3))
ax.text(0.50, 0.365, "5. PYTHON PANDAS ANALYTICS ENGINE & MULTI-TAB EXCEL PIVOT REPORTING (analytics_engine.py)",
        color="white", fontsize=10.2, fontweight="bold", ha="center", va="center", transform=ax.transAxes, zorder=4)

cards_b = [
    ("Executive_Summary", "KPI Snapshot & Strategy", f"{summary['total_queries']} Queries | {summary['recruiter_percentage']}% Recruiter\nAvg Relevance: {summary['avg_relevance_score']}%", "#DBEAFE", "#1D4ED8"),
    ("Category_Pivot", "Category Aggregation", "Counts, Share %, Avg Relevance %\nand Avg Latency (ms) per Category", "#EDE9FE", "#6D28D9"),
    ("Project_Interest_Pivot", "Cross-Tab Matrix", "Project Topics x Visitor Personas\n(Recruiter vs Hiring Manager vs Visitor)", "#DCFCE7", "#15803D"),
    ("Raw_Interaction_Logs", "Full Audit Table", "Formatted MongoDB Event Records\nReady for Filtering & Ad-Hoc Pivots", "#FEF3C7", "#B45309"),
]
bw = 0.21
bgap = 0.025
for i, (t, sub, desc, bg, ec) in enumerate(cards_b):
    bx = 0.052 + i * (bw + bgap)
    draw_rounded_box(ax, bx, 0.10, bw, 0.21, facecolor=bg, edgecolor=ec, lw=1.4, radius=0.008)
    ax.text(bx + bw / 2, 0.275, t, fontsize=9.5, fontweight="bold", color="#0F172A", ha="center", va="center", transform=ax.transAxes, zorder=4)
    ax.text(bx + bw / 2, 0.235, sub, fontsize=8.3, fontweight="bold", color=ec, ha="center", va="center", transform=ax.transAxes, zorder=4)
    ax.text(bx + bw / 2, 0.165, desc, fontsize=8.0, color="#334155", ha="center", va="center", transform=ax.transAxes, zorder=4)

# Arrows
arrow_kw = dict(arrowstyle="<->", color="#334155", lw=2.0)
ax.annotate("", xy=(0.298, 0.66), xytext=(0.252, 0.66), xycoords="axes fraction", textcoords="axes fraction", arrowprops=arrow_kw)
ax.annotate("", xy=(0.578, 0.74), xytext=(0.532, 0.70), xycoords="axes fraction", textcoords="axes fraction", arrowprops=dict(arrowstyle="->", color="#059669", lw=2.0))
ax.annotate("", xy=(0.578, 0.53), xytext=(0.532, 0.58), xycoords="axes fraction", textcoords="axes fraction", arrowprops=dict(arrowstyle="<->", color="#EA580C", lw=2.0))
ax.annotate("", xy=(0.775, 0.395), xytext=(0.775, 0.438), xycoords="axes fraction", textcoords="axes fraction", arrowprops=dict(arrowstyle="->", color="#1E293B", lw=2.2))

plt.savefig(os.path.join(VIZ_DIR, "01_avid_system_architecture.png"), dpi=220)
plt.close()


# =====================================================================
# 2. RECRUITER QUERY ANALYTICS DASHBOARD
# =====================================================================
print("[*] Rendering 02_recruiter_query_analytics_dashboard.png...")
fig = plt.figure(figsize=(16, 9.2), dpi=220, facecolor="#F1F5F9")
ax_bg = fig.add_axes([0, 0, 1, 1])
ax_bg.set_xlim(0, 1)
ax_bg.set_ylim(0, 1)
ax_bg.axis("off")

ax_bg.add_patch(patches.Rectangle((0, 0.91), 1, 0.09, facecolor="#0F172A", transform=ax_bg.transAxes, zorder=1))
ax_bg.text(0.025, 0.963, "AVID AI  |  RECRUITER & VISITOR QUERY ANALYTICS DASHBOARD",
           color="white", fontsize=14.5, fontweight="bold", va="center", transform=ax_bg.transAxes)
ax_bg.text(0.025, 0.928, "Live Pandas Analytics Summary from MongoDB / Persistent Event Store",
           color="#93C5FD", fontsize=9.5, va="center", transform=ax_bg.transAxes)

# KPI Row
kpis = [
    ("TOTAL LOGGED QUERIES", f"{summary['total_queries']}", f"{summary['total_sessions']} Unique Sessions", "#2563EB"),
    ("RECRUITER TRAFFIC", f"{summary['recruiter_percentage']}%", "High-Intent Hiring Visitors", "#7C3AED"),
    ("TOP INQUIRY CATEGORY", summary["top_category"], "Most Probed Area", "#0F766E"),
    ("AVG RESPONSE LATENCY", f"{summary['avg_latency_ms']} ms", "Groq + Contextual Engine", "#D97706"),
    ("AVG RELEVANCE SCORE", f"{summary['avg_relevance_score']}%", "Quality Benchmark (>90%)", "#16A34A"),
]
kw = 0.180
kgap = 0.015
for i, (kt, kv, ks, accent) in enumerate(kpis):
    kx = 0.02 + i * (kw + kgap)
    draw_rounded_box(ax_bg, kx, 0.78, kw, 0.11, facecolor="#FFFFFF", edgecolor="#CBD5E1", lw=1.0, radius=0.008)
    ax_bg.add_patch(patches.Rectangle((kx, 0.883), kw, 0.007, facecolor=accent, transform=ax_bg.transAxes, zorder=3))
    ax_bg.text(kx + 0.012, 0.860, kt, fontsize=8.2, fontweight="bold", color="#64748B", va="center", transform=ax_bg.transAxes)
    kv_size = 12.5 if len(str(kv)) > 14 else 16.5
    ax_bg.text(kx + 0.012, 0.824, str(kv), fontsize=kv_size, fontweight="bold", color="#0F172A", va="center", transform=ax_bg.transAxes)
    ax_bg.text(kx + 0.012, 0.796, ks, fontsize=8.0, fontweight="bold", color=accent, va="center", transform=ax_bg.transAxes)

# Chart containers
draw_rounded_box(ax_bg, 0.02, 0.41, 0.47, 0.345, facecolor="#FFFFFF", edgecolor="#CBD5E1", lw=1.0, radius=0.008)
draw_rounded_box(ax_bg, 0.51, 0.41, 0.47, 0.345, facecolor="#FFFFFF", edgecolor="#CBD5E1", lw=1.0, radius=0.008)
draw_rounded_box(ax_bg, 0.02, 0.03, 0.47, 0.355, facecolor="#FFFFFF", edgecolor="#CBD5E1", lw=1.0, radius=0.008)
draw_rounded_box(ax_bg, 0.51, 0.03, 0.47, 0.355, facecolor="#FFFFFF", edgecolor="#CBD5E1", lw=1.0, radius=0.008)

# 1. Category Distribution
cat_df = pd.DataFrame(summary["category_distribution"]).sort_values("count", ascending=True)
ax1 = fig.add_axes([0.165, 0.46, 0.30, 0.25])
bars1 = ax1.barh(cat_df["category"], cat_df["count"], color="#3B82F6", height=0.58)
ax1.set_title("Query Volume by Category", fontsize=10.8, fontweight="bold", color="#0F172A", loc="left", pad=8)
ax1.set_xlabel("Logged Queries", fontsize=8.5, fontweight="bold")
ax1.set_xlim(0, cat_df["count"].max() * 1.28)
for b, pct in zip(bars1, cat_df["percentage"]):
    w = b.get_width()
    ax1.text(w + 0.3, b.get_y() + b.get_height() / 2, f"{int(w)} ({pct}%)", va="center", fontsize=8.2, fontweight="bold", color="#1E293B")
ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)

# 2. High-Interest Project Topics
proj_df = pd.DataFrame(summary["project_topic_ranking"]).sort_values("count", ascending=True)
ax2 = fig.add_axes([0.68, 0.46, 0.27, 0.25])
bars2 = ax2.barh(proj_df["topic"], proj_df["count"], color="#7C3AED", height=0.52)
ax2.set_title("High-Interest Project Topics Probed", fontsize=10.8, fontweight="bold", color="#0F172A", loc="left", pad=8)
ax2.set_xlabel("Mentions", fontsize=8.5, fontweight="bold")
ax2.set_xlim(0, proj_df["count"].max() * 1.32)
for b, pct in zip(bars2, proj_df["percentage"]):
    w = b.get_width()
    ax2.text(w + 0.2, b.get_y() + b.get_height() / 2, f"{int(w)} ({pct}%)", va="center", fontsize=8.2, fontweight="bold", color="#1E293B")
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)

# 3. Visitor Persona Segmentation
vis_df = pd.DataFrame(summary["visitor_distribution"])
ax3 = fig.add_axes([0.06, 0.075, 0.39, 0.26])
vis_colors = ["#1D4ED8", "#7C3AED", "#10B981", "#F59E0B"]
bars3 = ax3.bar(vis_df["visitor_type"], vis_df["count"], color=vis_colors[:len(vis_df)], width=0.50)
ax3.set_title("Visitor Persona Segmentation", fontsize=10.8, fontweight="bold", color="#0F172A", loc="left", pad=8)
ax3.set_ylabel("Query Count", fontsize=8.5, fontweight="bold")
ax3.set_ylim(0, vis_df["count"].max() * 1.25)
for b, pct in zip(bars3, vis_df["percentage"]):
    h = b.get_height()
    ax3.text(b.get_x() + b.get_width() / 2, h + 0.5, f"{int(h)} ({pct}%)", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#0F172A")
ax3.spines["top"].set_visible(False)
ax3.spines["right"].set_visible(False)

# 4. Category Avg Relevance Score (%)
cat_rel = df.groupby("category", as_index=False)["relevance_score"].mean()
cat_rel["relevance_pct"] = (cat_rel["relevance_score"] * 100).round(1)
cat_rel = cat_rel.sort_values("relevance_pct", ascending=True)

ax4 = fig.add_axes([0.655, 0.08, 0.30, 0.255])
bars4 = ax4.barh(cat_rel["category"], cat_rel["relevance_pct"], color="#10B981", height=0.58)
ax4.set_title("Avg AI Relevance Score by Category (%)", fontsize=10.8, fontweight="bold", color="#0F172A", loc="left", pad=8)
ax4.set_xlabel("Relevance Score (%)", fontsize=8.5, fontweight="bold")
ax4.set_xlim(0, 112)
for b in bars4:
    w = b.get_width()
    ax4.text(w + 1.0, b.get_y() + b.get_height() / 2, f"{w:.1f}%", va="center", fontsize=8.2, fontweight="bold", color="#065F46")
ax4.spines["top"].set_visible(False)
ax4.spines["right"].set_visible(False)

plt.savefig(os.path.join(VIZ_DIR, "02_recruiter_query_analytics_dashboard.png"), dpi=220)
plt.close()


# =====================================================================
# 3. EXCEL PIVOT REPORT PREVIEW
# =====================================================================
print("[*] Rendering 03_excel_pivot_report_preview.png...")
fig = plt.figure(figsize=(16, 9), dpi=220, facecolor="#EEF2F6")
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")

ax.add_patch(patches.Rectangle((0, 0.94), 1, 0.06, facecolor="#1B5E20", transform=ax.transAxes, zorder=1))
ax.text(0.02, 0.97, "Microsoft Excel  |  reports/recruiter_analytics_report.xlsx", color="white",
        fontsize=12.5, fontweight="bold", va="center", transform=ax.transAxes)
ax.text(0.98, 0.97, "4 Automated Pivot & Summary Sheets", color="#D1FAE5",
        fontsize=10, va="center", ha="right", transform=ax.transAxes)

# Banner
ax.add_patch(patches.Rectangle((0.02, 0.865), 0.96, 0.055, facecolor="#1F4E79", transform=ax.transAxes, zorder=2))
ax.text(0.50, 0.892, "AVID AI: RECRUITER & VISITOR QUERY ANALYTICS PIVOT WORKBOOK",
        color="white", fontsize=13.5, fontweight="bold", ha="center", va="center", transform=ax.transAxes, zorder=3)

# Left Card: Executive Summary KPIs
draw_rounded_box(ax, 0.02, 0.46, 0.42, 0.385, facecolor="#FFFFFF", edgecolor="#CBD5E1", lw=1.1, radius=0.006)
ax.text(0.032, 0.822, "SHEET 1: Executive_Summary (KPIs)", fontsize=10.5, fontweight="bold", color="#1F4E79", va="center", transform=ax.transAxes)
ax.add_patch(patches.Rectangle((0.03, 0.772), 0.40, 0.032, facecolor="#1F4E79", transform=ax.transAxes, zorder=3))
ax.text(0.04, 0.788, "Core Metric", color="white", fontsize=8.5, fontweight="bold", va="center", transform=ax.transAxes, zorder=4)
ax.text(0.25, 0.788, "Observed Value", color="white", fontsize=8.5, fontweight="bold", va="center", transform=ax.transAxes, zorder=4)

exec_rows = [
    ("Total Queries Logged", str(summary["total_queries"])),
    ("Total Visitor Sessions", str(summary["total_sessions"])),
    ("Recruiter Traffic Share", f"{summary['recruiter_percentage']}%"),
    ("Top Inquiry Category", summary["top_category"]),
    ("Top Project Topic", summary["top_project_topic"]),
    ("Avg Response Relevance", f"{summary['avg_relevance_score']}%"),
    ("Avg Response Latency", f"{summary['avg_latency_ms']} ms"),
]
for idx, (m, v) in enumerate(exec_rows):
    ry = 0.742 - idx * 0.038
    ax.add_patch(patches.Rectangle((0.03, ry - 0.016), 0.40, 0.035, facecolor="#F8FAFC" if idx % 2 else "#FFFFFF", edgecolor="#E2E8F0", lw=0.5, transform=ax.transAxes, zorder=2))
    ax.text(0.04, ry, m, fontsize=8.5, fontweight="bold", color="#1E293B", va="center", transform=ax.transAxes, zorder=4)
    ax.text(0.25, ry, v, fontsize=8.5, color="#0F172A", va="center", transform=ax.transAxes, zorder=4)

# Right Card: Category_Pivot
draw_rounded_box(ax, 0.46, 0.46, 0.52, 0.385, facecolor="#FFFFFF", edgecolor="#CBD5E1", lw=1.1, radius=0.006)
ax.text(0.472, 0.822, "SHEET 2: Category_Pivot (Question Categories vs Metrics)", fontsize=10.5, fontweight="bold", color="#1F4E79", va="center", transform=ax.transAxes)
ax.add_patch(patches.Rectangle((0.47, 0.772), 0.50, 0.032, facecolor="#1F4E79", transform=ax.transAxes, zorder=3))
c_headers = ["Question Category", "Inquiries", "Avg Relevance", "Avg Latency"]
c_xs = [0.48, 0.69, 0.785, 0.89]
for xp, h in zip(c_xs, c_headers):
    ax.text(xp, 0.788, h, color="white", fontsize=8.5, fontweight="bold", va="center", transform=ax.transAxes, zorder=4)

cat_piv = df.groupby("category", as_index=False).agg(
    inquiries=("query", "count"),
    rel=("relevance_score", lambda x: round(x.mean() * 100, 1)),
    lat=("latency_ms", lambda x: round(x.mean(), 1))
).sort_values("inquiries", ascending=False).reset_index(drop=True)

for idx, r in cat_piv.iterrows():
    ry = 0.742 - idx * 0.042
    ax.add_patch(patches.Rectangle((0.47, ry - 0.017), 0.50, 0.038, facecolor="#F8FAFC" if idx % 2 else "#FFFFFF", edgecolor="#E2E8F0", lw=0.5, transform=ax.transAxes, zorder=2))
    vals = [r["category"], str(int(r["inquiries"])), f"{r['rel']}%", f"{r['lat']} ms"]
    for xp, v in zip(c_xs, vals):
        ax.text(xp, ry, v, fontsize=8.5, color="#1E293B", va="center", transform=ax.transAxes, zorder=4)

# Bottom Full Card: Project_Interest_Pivot
draw_rounded_box(ax, 0.02, 0.065, 0.96, 0.37, facecolor="#FFFFFF", edgecolor="#CBD5E1", lw=1.1, radius=0.006)
ax.text(0.032, 0.412, "SHEET 3: Project_Interest_Pivot (Project Topics x Visitor Personas)", fontsize=10.5, fontweight="bold", color="#1F4E79", va="center", transform=ax.transAxes)

proj_piv = pd.crosstab(df["project_topic"], df["visitor_type"], margins=True, margins_name="Total").reset_index()
p_cols = list(proj_piv.columns)
p_xs = np.linspace(0.035, 0.85, len(p_cols))
ax.add_patch(patches.Rectangle((0.03, 0.362), 0.94, 0.032, facecolor="#2F5597", transform=ax.transAxes, zorder=3))
for xp, h in zip(p_xs, p_cols):
    ax.text(xp, 0.378, str(h)[:28], color="white", fontsize=8.3, fontweight="bold", va="center", transform=ax.transAxes, zorder=4)

for idx, r in proj_piv.head(6).iterrows():
    ry = 0.330 - idx * 0.042
    is_tot = r["project_topic"] == "Total"
    bg = "#E2E8F0" if is_tot else ("#F8FAFC" if idx % 2 else "#FFFFFF")
    ax.add_patch(patches.Rectangle((0.03, ry - 0.016), 0.94, 0.038, facecolor=bg, edgecolor="#CBD5E1", lw=0.5, transform=ax.transAxes, zorder=2))
    for ci, (xp, col) in enumerate(zip(p_xs, p_cols)):
        ax.text(xp, ry, str(r[col]), fontsize=8.5, fontweight=("bold" if (is_tot or ci == 0) else "normal"),
                color="#0F172A", va="center", transform=ax.transAxes, zorder=4)

# Excel Sheet Tabs
ax.add_patch(patches.Rectangle((0, 0), 1, 0.045, facecolor="#E2E8F0", transform=ax.transAxes, zorder=1))
tabs = [("Executive_Summary", True, 0.03, 0.145), ("Category_Pivot", False, 0.185, 0.125), ("Project_Interest_Pivot", False, 0.320, 0.165), ("Raw_Interaction_Logs", False, 0.495, 0.155)]
for tname, active, tx, tw in tabs:
    fc = "#FFFFFF" if active else "#CBD5E1"
    tc = "#1B5E20" if active else "#334155"
    ax.add_patch(patches.Rectangle((tx, 0.006), tw, 0.034, facecolor=fc, edgecolor="#94A3B8", lw=0.8, transform=ax.transAxes, zorder=3))
    ax.text(tx + tw / 2, 0.023, tname, color=tc, fontsize=8.2, fontweight=("bold" if active else "normal"), ha="center", va="center", transform=ax.transAxes, zorder=4)

plt.savefig(os.path.join(VIZ_DIR, "03_excel_pivot_report_preview.png"), dpi=220)
plt.close()

print("[+] Successfully generated all 3 AVID AI visualizations in visualizations/!")
