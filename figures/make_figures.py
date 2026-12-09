"""Build Figures 2 and 3 for the research paper.

Figure 2: price-to-income ratio, Oahu, 2016-2024 (data from data/research-paper-data.md).
Figure 3: conceptual supply-and-demand diagram (no data), as described in
capabilities/economic-research/spec.md.

Run from the repo root:  python3 figures/make_figures.py
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent
TEXT = "#191919"
MUTED = "#666666"
GRID = "#d9d9d9"
BLUE = "#257de0"    # supply
ORANGE = "#f47230"  # demand

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Liberation Serif", "Times New Roman", "TeX Gyre Termes", "DejaVu Serif"],
    "font.size": 11,
    "axes.edgecolor": MUTED,
    "axes.labelcolor": TEXT,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "text.color": TEXT,
})

# ---------------------------------------------------------------- Figure 2
years = list(range(2016, 2025))
# Honolulu Board of REALTORS annual median single-family resale price (hicentral.com/pdf/annsales.pdf)
price = [735_000, 755_000, 790_000, 789_000, 830_000, 990_000, 1_105_000, 1_050_000, 1_100_000]
# Census SAIPE median household income, Honolulu County (FRED MHIHI15003A052NCEN)
income = [80_012, 80_947, 83_695, 86_946, 89_584, 90_176, 96_304, 102_382, 104_305]
ratio = [p / i for p, i in zip(price, income)]

fig, ax = plt.subplots(figsize=(6.5, 3.8))
ax.plot(years, ratio, color=BLUE, linewidth=2, marker="o", markersize=6,
        markeredgecolor="white", markeredgewidth=1.5, zorder=3)
ax.set_ylim(0, 12.5)
ax.set_xlim(2015.6, 2024.4)
ax.set_xticks(years)
ax.set_ylabel("Median home price ÷ median household income")
ax.grid(axis="y", color=GRID, linewidth=0.8)
ax.set_axisbelow(True)
for side in ("top", "right"):
    ax.spines[side].set_visible(False)

# Direct labels on first, peak, and last points only
peak = ratio.index(max(ratio))
for idx in (0, peak, len(ratio) - 1):
    ax.annotate(f"{ratio[idx]:.1f}×", (years[idx], ratio[idx]),
                textcoords="offset points", xytext=(0, 9), ha="center",
                fontsize=10, color=TEXT)

ax.set_title("Figure 2. Oʻahu median single-family home price as a multiple of\n"
             "Honolulu County median household income, 2016–2024",
             loc="left", fontsize=11.5, color=TEXT)
fig.text(0.01, 0.01,
         "Sources: Honolulu Board of REALTORS®, Annual Residential Resales Data for Oʻahu; "
         "U.S. Census Bureau,\nSmall Area Income and Poverty Estimates (via FRED, series MHIHI15003A052NCEN). "
         "Ratio = price ÷ income.",
         fontsize=8.5, color=MUTED, ha="left", va="bottom")
fig.tight_layout(rect=(0, 0.07, 1, 1))
fig.savefig(OUT / "figure2-price-to-income.png", dpi=300)
plt.close(fig)

# ---------------------------------------------------------------- Figure 3
# Illustrative lines only (no data). S1 steep; D shifts out to D2;
# upzoning makes supply flatter and shifts it right (S2).
def line(a, b, q0, q1):
    return [q0, q1], [a + b * q0, a + b * q1]

S1 = (2.0, 3.0)    # P = 2 + 3Q
S2 = (3.0, 1.2)    # P = 3 + 1.2Q  (flatter, to the right over the relevant range)
D1 = (9.0, -1.0)   # P = 9 - Q
D2 = (13.0, -1.0)  # P = 13 - Q

def meet(s, d):
    q = (d[0] - s[0]) / (s[1] - d[1])
    return q, s[0] + s[1] * q

E1, E2, E3 = meet(S1, D1), meet(S1, D2), meet(S2, D2)

fig, ax = plt.subplots(figsize=(6.5, 4.6))
ax.plot(*line(*S1, 0.6, 3.4), color=BLUE, linewidth=2)
ax.plot(*line(*S2, 1.0, 7.2), color=BLUE, linewidth=2, linestyle="--")
ax.plot(*line(*D1, 0.5, 7.0), color=ORANGE, linewidth=2)
ax.plot(*line(*D2, 1.5, 9.0), color=ORANGE, linewidth=2, linestyle="--")

ax.text(3.45, S1[0] + S1[1] * 3.4, "S₁ (inelastic)", va="center", fontsize=10.5)
ax.text(7.3, S2[0] + S2[1] * 7.2, "S₂ (after upzoning)", va="center", fontsize=10.5)
ax.text(7.1, D1[0] + D1[1] * 7.0, "D₁", va="center", fontsize=10.5)
ax.text(9.1, D2[0] + D2[1] * 9.0, "D₂", va="center", fontsize=10.5)

for (q, p), name, sub in ((E1, "E₁", "₁"), (E2, "E₂", "₂"), (E3, "E₃", "₃")):
    ax.plot([0, q], [p, p], color=MUTED, linewidth=0.8, linestyle=":")
    ax.plot([q, q], [0, p], color=MUTED, linewidth=0.8, linestyle=":")
    ax.plot(q, p, "o", color=TEXT, markersize=6, markeredgecolor="white", markeredgewidth=1.5, zorder=4)
    offset = (8, -16) if name == "E₃" else (7, 4)
    ax.annotate(name, (q, p), textcoords="offset points", xytext=offset, fontsize=10.5)
    ax.text(-0.15, p, f"P{sub}", ha="right", va="center", fontsize=10.5)
    ax.text(q, -0.35, f"Q{sub}", ha="center", va="top", fontsize=10.5)

ax.set_xlim(0, 10.6)
ax.set_ylim(0, 13)
ax.set_xticks([])
ax.set_yticks([])
for side in ("top", "right"):
    ax.spines[side].set_visible(False)
ax.set_xlabel("Quantity of housing (Q)", labelpad=18)
ax.set_ylabel("Price of housing (P)", labelpad=22)
ax.set_title("Figure 3. Inelastic supply, a demand increase, and the effect of upzoning",
             loc="left", fontsize=11.5)
fig.text(0.01, 0.01,
         "Conceptual diagram, not drawn from data. E₁ → E₂: outside demand shifts D₁ to D₂ and, with steep S₁, "
         "price rises\nsharply (P₁ → P₂). E₂ → E₃: upzoning makes supply flatter and shifts it right (S₂), "
         "so quantity rises and price eases (P₂ → P₃).",
         fontsize=8.5, color=MUTED, ha="left", va="bottom")
fig.tight_layout(rect=(0, 0.08, 1, 1))
fig.savefig(OUT / "figure3-supply-demand.png", dpi=300)
plt.close(fig)

for y, r in zip(years, ratio):
    print(y, round(r, 2))
print("E1", [round(v, 2) for v in E1], "E2", [round(v, 2) for v in E2], "E3", [round(v, 2) for v in E3])
