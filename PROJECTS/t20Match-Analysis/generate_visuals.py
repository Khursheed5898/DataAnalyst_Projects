"""
Generate Publication-Quality Visualizations for T20 World Cup Cricket Analysis
Outputs to visualizations/:
1. 01_t20_architecture_star_schema.png
2. 02_top_batters_performance.png
3. 03_top_bowlers_performance.png
4. 04_tournament_team_wins_and_roles.png
"""

import os

ROOT_DIR = os.path.abspath(os.path.dirname(__file__))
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

VIZ_DIR = os.path.join(ROOT_DIR, "visualizations")
CSV_DIR = os.path.join(ROOT_DIR, "t20_csv_files")
os.makedirs(VIZ_DIR, exist_ok=True)

print("[*] Loading T20 World Cup CSV datasets...")
df_matches = pd.read_csv(os.path.join(CSV_DIR, "dim_match_summary.csv"))
df_players = pd.read_csv(os.path.join(CSV_DIR, "dim_players.csv"))
df_bat = pd.read_csv(os.path.join(CSV_DIR, "fact_bating_summary.csv"))
df_bowl = pd.read_csv(os.path.join(CSV_DIR, "fact_bowling_summary.csv"))

# Clean numeric types safely
df_bat["runs"] = pd.to_numeric(df_bat["runs"], errors="coerce").fillna(0)
df_bat["balls"] = pd.to_numeric(df_bat["balls"], errors="coerce").fillna(0)
df_bat["4s"] = pd.to_numeric(df_bat["4s"], errors="coerce").fillna(0)
df_bat["6s"] = pd.to_numeric(df_bat["6s"], errors="coerce").fillna(0)
df_bat["is_out"] = df_bat["out/not_out"].astype(str).str.lower().str.strip() == "out"

df_bowl["wickets"] = pd.to_numeric(df_bowl["wickets"], errors="coerce").fillna(0)
df_bowl["runs"] = pd.to_numeric(df_bowl["runs"], errors="coerce").fillna(0)
df_bowl["overs"] = pd.to_numeric(df_bowl["overs"], errors="coerce").fillna(0)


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
# 1. END-TO-END ARCHITECTURE & STAR SCHEMA DIAGRAM
# =====================================================================
print("[*] Rendering 01_t20_architecture_star_schema.png...")
fig = plt.figure(figsize=(16, 9.2), dpi=220, facecolor="#F8FAFC")
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.axis("off")

ax.add_patch(patches.Rectangle((0, 0.91), 1, 0.09, facecolor="#0B1F3A", transform=ax.transAxes, zorder=1))
ax.text(0.50, 0.965, "T20 WORLD CUP ANALYTICS ARCHITECTURE & POWER BI STAR SCHEMA",
        color="white", fontsize=15.5, fontweight="bold", ha="center", va="center", transform=ax.transAxes)
ax.text(0.50, 0.928, "ESPNCricinfo Web Scraping  ->  Python Pandas ETL  ->  Star Schema CSVs  ->  Power Query & DAX  ->  Best 11 Dashboard",
        color="#93C5FD", fontsize=10, ha="center", va="center", transform=ax.transAxes)

# Pipeline Stages
ax.text(0.03, 0.875, "1. DATA PIPELINE WORKFLOW", fontsize=11.5, fontweight="bold", color="#0B1F3A", transform=ax.transAxes)
stages = [
    ("1. Web Scraping", "4 JS Collectors\nESPNCricinfo\nBrightData Export", "#DBEAFE", "#2563EB"),
    ("2. Raw JSON Data", "t20_Json_Files/\nMatches, Players,\nBatting & Bowling", "#E0E7FF", "#4F46E5"),
    ("3. Python Pandas ETL", "t20_data_preprocessing\nClean & Normalize\nMissing Values", "#EDE9FE", "#7C3AED"),
    ("4. Star Schema CSVs", f"t20_csv_files/\n{len(df_matches)} Matches\n{len(df_players)} Players", "#FEF3C7", "#D97706"),
    ("5. Power BI & DAX", "t20Match_Analysis.pbix\nRole-Based Filters\nFinal Best 11 View", "#DCFCE7", "#16A34A"),
]
sw = 0.168
sgap = 0.025
for i, (t, b, bg, ec) in enumerate(stages):
    sx = 0.03 + i * (sw + sgap)
    draw_rounded_box(ax, sx, 0.745, sw, 0.115, facecolor=bg, edgecolor=ec, lw=1.6, radius=0.008)
    ax.text(sx + sw / 2, 0.836, t, fontsize=9.5, fontweight="bold", color="#0F172A", ha="center", va="center", transform=ax.transAxes, zorder=3)
    ax.text(sx + sw / 2, 0.785, b, fontsize=8.2, color="#334155", ha="center", va="center", transform=ax.transAxes, zorder=3)
    if i < len(stages) - 1:
        ax.annotate("", xy=(sx + sw + sgap - 0.004, 0.802), xytext=(sx + sw + 0.004, 0.802),
                    xycoords="axes fraction", textcoords="axes fraction",
                    arrowprops=dict(arrowstyle="->", color="#475569", lw=2.0))

# Star Schema ER Diagram
ax.text(0.03, 0.70, "2. POWER BI STAR SCHEMA DATA MODEL (t20_csv_files/)", fontsize=11.5, fontweight="bold", color="#0B1F3A", transform=ax.transAxes)


def draw_table(x, y, w, h, title, hcolor, rows):
    draw_rounded_box(ax, x, y, w, h, facecolor="#FFFFFF", edgecolor="#64748B", lw=1.4, radius=0.006)
    ax.add_patch(patches.Rectangle((x, y + h - 0.038), w, 0.038, facecolor=hcolor, transform=ax.transAxes, zorder=3))
    ax.text(x + w / 2, y + h - 0.019, title, color="white", fontsize=9.5, fontweight="bold", ha="center", va="center", transform=ax.transAxes, zorder=4)
    ly = y + h - 0.062
    step = (h - 0.052) / max(len(rows), 1)
    for r in rows:
        ax.text(x + 0.012, ly, r, color="#1E293B", fontsize=8.2, family="monospace", va="center", transform=ax.transAxes, zorder=4)
        ly -= step


draw_table(0.05, 0.41, 0.25, 0.25, f"DIM: dim_match_summary ({len(df_matches)} rows)", "#1E40AF", [
    "PK  match_id",
    "    team1, team2",
    "    winner, margin",
    "    ground, matchDate",
])

draw_table(0.05, 0.08, 0.25, 0.27, f"DIM: dim_players ({len(df_players)} rows)", "#1E40AF", [
    "PK  name (Player Name)",
    "    team (Country)",
    "    playingRole",
    "    battingStyle, bowlingStyle",
    "    image, description",
])

draw_table(0.38, 0.39, 0.27, 0.27, f"FACT: fact_bating_summary ({len(df_bat)} rows)", "#0B1F3A", [
    "FK  match_id     --> dim_match_summary",
    "FK  batsmanName  --> dim_players",
    "    teamInnings, battingPos",
    "    runs, balls, 4s, 6s, SR",
    "    out/not_out",
])

draw_table(0.38, 0.08, 0.27, 0.27, f"FACT: fact_bowling_summary ({len(df_bowl)} rows)", "#0B1F3A", [
    "FK  match_id    --> dim_match_summary",
    "FK  bowlerName  --> dim_players",
    "    bowlingTeam, overs, maiden",
    "    runs, wickets, economy",
    "    0s, 4s, 6s, wides, noBalls",
])

# Best 11 Criteria Card on Right
draw_rounded_box(ax, 0.70, 0.08, 0.26, 0.58, facecolor="#FFFFFF", edgecolor="#0F766E", lw=1.6, radius=0.008)
ax.add_patch(patches.Rectangle((0.70, 0.62), 0.26, 0.04, facecolor="#0F766E", transform=ax.transAxes, zorder=3))
ax.text(0.83, 0.64, "BEST 11 ROLE SELECTION RULES", color="white", fontsize=9.5, fontweight="bold", ha="center", va="center", transform=ax.transAxes, zorder=4)

roles_info = [
    ("Openers / Power Hitters (2)", "High Strike Rate, Batting Avg,\nPowerplay Boundary %", "#EFF6FF"),
    ("Middle Order / Anchors (2)", "High Batting Average,\nAvg Balls Faced, Rotation", "#F0FDF4"),
    ("Finishers (2)", "Death-Overs Strike Rate,\nHigh Boundary %, Consistency", "#FEF3C7"),
    ("All-Rounders (2)", "Batting Impact + Wickets,\nBowling Economy < 7.5", "#FDF2F8"),
    ("Specialist Bowlers (3)", "Low Economy, High Dot Ball %,\nLow Bowling Strike Rate", "#F5F3FF"),
]
for idx, (rt, rd, rbg) in enumerate(roles_info):
    ry = 0.515 - idx * 0.104
    draw_rounded_box(ax, 0.715, ry, 0.23, 0.090, facecolor=rbg, edgecolor="#CBD5E1", lw=0.9, radius=0.006)
    ax.text(0.83, ry + 0.065, rt, fontsize=8.8, fontweight="bold", color="#0F172A", ha="center", va="center", transform=ax.transAxes, zorder=4)
    ax.text(0.83, ry + 0.028, rd, fontsize=7.8, color="#334155", ha="center", va="center", transform=ax.transAxes, zorder=4)

# Connectors
for y_conn in [(0.54, 0.54), (0.50, 0.24)]:
    ax.plot([0.30, 0.38], list(y_conn), color="#475569", lw=1.8, transform=ax.transAxes, zorder=1)
for y_conn in [(0.24, 0.48), (0.20, 0.20)]:
    ax.plot([0.30, 0.38], list(y_conn), color="#475569", lw=1.8, transform=ax.transAxes, zorder=1)
ax.text(0.34, 0.56, "1 : *", fontsize=8, fontweight="bold", bbox=dict(boxstyle="round,pad=0.2", facecolor="#FEF3C7", edgecolor="#D97706"), ha="center", va="center", transform=ax.transAxes, zorder=5)
ax.text(0.34, 0.21, "1 : *", fontsize=8, fontweight="bold", bbox=dict(boxstyle="round,pad=0.2", facecolor="#FEF3C7", edgecolor="#D97706"), ha="center", va="center", transform=ax.transAxes, zorder=5)

plt.savefig(os.path.join(VIZ_DIR, "01_t20_architecture_star_schema.png"), dpi=220)
plt.close()


# =====================================================================
# 2. TOP BATTERS PERFORMANCE (RUNS, STRIKE RATE & AVERAGE)
# =====================================================================
print("[*] Rendering 02_top_batters_performance.png...")
bat_agg = df_bat.groupby(["batsmanName", "teamInnings"], as_index=False).agg(
    runs=("runs", "sum"),
    balls=("balls", "sum"),
    outs=("is_out", "sum"),
    fours=("4s", "sum"),
    sixes=("6s", "sum"),
    innings=("match_id", "count"),
)
bat_agg["strike_rate"] = np.where(bat_agg["balls"] > 0, (bat_agg["runs"] / bat_agg["balls"]) * 100, 0)
bat_agg["batting_avg"] = np.where(bat_agg["outs"] > 0, bat_agg["runs"] / bat_agg["outs"], bat_agg["runs"])
bat_agg["boundary_pct"] = np.where(bat_agg["runs"] > 0, ((bat_agg["fours"] * 4 + bat_agg["sixes"] * 6) / bat_agg["runs"]) * 100, 0)

top_bat = bat_agg.sort_values("runs", ascending=False).head(12).copy()
top_bat_plot = top_bat.sort_values("runs", ascending=True)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6.5), dpi=220)
fig.patch.set_facecolor("#FFFFFF")

# Left: Top 12 Run Scorers
labels = [f"{r['batsmanName']} ({r['teamInnings'][:3].upper()})" for _, r in top_bat_plot.iterrows()]
bars = ax1.barh(labels, top_bat_plot["runs"], color="#1E40AF", height=0.62)
ax1.set_title("Top 12 Run Scorers — T20 World Cup", fontsize=12.5, fontweight="bold", color="#0F172A", pad=10)
ax1.set_xlabel("Total Runs", fontweight="bold")
ax1.set_xlim(0, top_bat_plot["runs"].max() * 1.25)
ax1.grid(axis="x", linestyle="--", alpha=0.4)
for b, (_, r) in zip(bars, top_bat_plot.iterrows()):
    w = b.get_width()
    ax1.text(w + 4, b.get_y() + b.get_height() / 2, f"{int(w)} runs (SR {r['strike_rate']:.1f})",
             va="center", fontsize=8.8, fontweight="bold", color="#1E293B")
ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)

# Right: Strike Rate vs Batting Average (Min 100 Runs)
qual_bat = bat_agg[bat_agg["runs"] >= 120].copy()
sc = ax2.scatter(qual_bat["batting_avg"], qual_bat["strike_rate"], s=qual_bat["runs"] * 1.1,
                 c=qual_bat["boundary_pct"], cmap="YlOrRd", alpha=0.85, edgecolors="#0F172A", linewidth=0.8)
cbar = plt.colorbar(sc, ax=ax2)
cbar.set_label("Boundary %", fontweight="bold")

for _, r in qual_bat.sort_values("runs", ascending=False).head(10).iterrows():
    offset = (-28, 6) if r["batsmanName"] == "Virat Kohli" else (5, 4)
    ax2.annotate(r["batsmanName"].split()[-1], (r["batting_avg"], r["strike_rate"]),
                 xytext=offset, textcoords="offset points", fontsize=8.2, fontweight="bold", color="#0F172A")

ax2.set_title("Batting Average vs Strike Rate (Min. 120 Runs)", fontsize=12.5, fontweight="bold", color="#0F172A", pad=10)
ax2.set_xlabel("Batting Average", fontweight="bold")
ax2.set_ylabel("Strike Rate", fontweight="bold")
ax2.set_xlim(10, 108)
ax2.set_ylim(85, 198)
ax2.grid(True, linestyle="--", alpha=0.4)
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)

plt.tight_layout()
plt.savefig(os.path.join(VIZ_DIR, "02_top_batters_performance.png"), dpi=220)
plt.close()


# =====================================================================
# 3. TOP BOWLERS PERFORMANCE (WICKETS & ECONOMY)
# =====================================================================
print("[*] Rendering 03_top_bowlers_performance.png...")
def overs_to_balls(ov):
    whole = int(ov)
    frac = round((ov - whole) * 10)
    return whole * 6 + frac

df_bowl["balls_bowled"] = df_bowl["overs"].apply(overs_to_balls)
bowl_agg = df_bowl.groupby(["bowlerName", "bowlingTeam"], as_index=False).agg(
    wickets=("wickets", "sum"),
    runs=("runs", "sum"),
    balls=("balls_bowled", "sum"),
    dots=("0s", "sum"),
    matches=("match_id", "count"),
)
bowl_agg["economy"] = np.where(bowl_agg["balls"] > 0, (bowl_agg["runs"] / (bowl_agg["balls"] / 6.0)), 0)
bowl_agg["dot_pct"] = np.where(bowl_agg["balls"] > 0, (bowl_agg["dots"] / bowl_agg["balls"]) * 100, 0)

top_bowl = bowl_agg.sort_values(["wickets", "economy"], ascending=[False, True]).head(12)
top_bowl_plot = top_bowl.sort_values("wickets", ascending=True)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6.5), dpi=220)
fig.patch.set_facecolor("#FFFFFF")

blabels = [f"{r['bowlerName']} ({r['bowlingTeam'][:3].upper()})" for _, r in top_bowl_plot.iterrows()]
bars_b = ax1.barh(blabels, top_bowl_plot["wickets"], color="#0F766E", height=0.62)
ax1.set_title("Top 12 Wicket-Takers — T20 World Cup", fontsize=12.5, fontweight="bold", color="#0F172A", pad=10)
ax1.set_xlabel("Total Wickets", fontweight="bold")
ax1.set_xlim(0, top_bowl_plot["wickets"].max() * 1.32)
ax1.grid(axis="x", linestyle="--", alpha=0.4)
for b, (_, r) in zip(bars_b, top_bowl_plot.iterrows()):
    w = b.get_width()
    ax1.text(w + 0.25, b.get_y() + b.get_height() / 2, f"{int(w)} wkts (Econ {r['economy']:.2f})",
             va="center", fontsize=8.8, fontweight="bold", color="#1E293B")
ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)

qual_bowl = bowl_agg[bowl_agg["balls"] >= 60].copy()
sc2 = ax2.scatter(qual_bowl["economy"], qual_bowl["wickets"], s=qual_bowl["dot_pct"] * 5.5,
                  c=qual_bowl["dot_pct"], cmap="viridis", alpha=0.85, edgecolors="#0F172A", linewidth=0.8)
cbar2 = plt.colorbar(sc2, ax=ax2)
cbar2.set_label("Dot Ball %", fontweight="bold")

label_offsets = {
    "Afridi": (-36, 9),
    "Khan": (-10, -14),
    "Meekeren": (6, 9),
    "Little": (8, -12),
    "Nortje": (-12, 10),
    "Silva": (7, 4),
    "Curran": (7, 5),
    "Leede": (7, 5),
    "Muzarabani": (7, 4),
    "Singh": (7, 4),
}
for _, r in qual_bowl.sort_values(["wickets", "economy"], ascending=[False, True]).head(10).iterrows():
    lname = r["bowlerName"].split()[-1]
    off = label_offsets.get(lname, (6, 4))
    ax2.annotate(lname, (r["economy"], r["wickets"]),
                 xytext=off, textcoords="offset points", fontsize=8.2, fontweight="bold", color="#0F172A")

ax2.set_title("Economy Rate vs Wickets Taken (Min. 10 Overs)", fontsize=12.5, fontweight="bold", color="#0F172A", pad=10)
ax2.set_xlabel("Economy Rate (Runs / Over)", fontweight="bold")
ax2.set_ylabel("Total Wickets", fontweight="bold")
ax2.set_ylim(1, 16.2)
ax2.grid(True, linestyle="--", alpha=0.4)
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)

plt.tight_layout()
plt.savefig(os.path.join(VIZ_DIR, "03_top_bowlers_performance.png"), dpi=220)
plt.close()


# =====================================================================
# 4. TOURNAMENT TEAM WINS & PLAYER ROLE DISTRIBUTION
# =====================================================================
print("[*] Rendering 04_tournament_team_wins_and_roles.png...")
wins = df_matches[~df_matches["winner"].isin(["no result", "abandoned", "tied"])]["winner"].value_counts().head(10).sort_values(ascending=True)
roles = df_players["playingRole"].fillna("Unknown").value_counts().head(8).sort_values(ascending=True)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6.2), dpi=220)
fig.patch.set_facecolor("#FFFFFF")

bars_w = ax1.barh(wins.index, wins.values, color="#2563EB", height=0.6)
ax1.set_title("Match Wins by Team (Top 10 Teams)", fontsize=12.5, fontweight="bold", color="#0F172A", pad=10)
ax1.set_xlabel("Matches Won", fontweight="bold")
ax1.set_xlim(0, wins.max() * 1.22)
ax1.grid(axis="x", linestyle="--", alpha=0.4)
for b in bars_w:
    w = b.get_width()
    ax1.text(w + 0.15, b.get_y() + b.get_height() / 2, f"{int(w)} wins", va="center", fontsize=9, fontweight="bold", color="#1E293B")
ax1.spines["top"].set_visible(False)
ax1.spines["right"].set_visible(False)

bars_r = ax2.barh(roles.index, roles.values, color="#D97706", height=0.6)
ax2.set_title("Player Pool by Playing Role", fontsize=12.5, fontweight="bold", color="#0F172A", pad=10)
ax2.set_xlabel("Number of Players", fontweight="bold")
ax2.set_xlim(0, roles.max() * 1.22)
ax2.grid(axis="x", linestyle="--", alpha=0.4)
for b in bars_r:
    w = b.get_width()
    ax2.text(w + 0.8, b.get_y() + b.get_height() / 2, f"{int(w)}", va="center", fontsize=9, fontweight="bold", color="#1E293B")
ax2.spines["top"].set_visible(False)
ax2.spines["right"].set_visible(False)

plt.tight_layout()
plt.savefig(os.path.join(VIZ_DIR, "04_tournament_team_wins_and_roles.png"), dpi=220)
plt.close()

print("[+] Successfully generated all 4 T20 World Cup visualizations in visualizations/!")
