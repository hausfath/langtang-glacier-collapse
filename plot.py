"""Two-panel figure: monthly anomalies + JJA means at the Langtang Lirung
ERA5 cell, 1940-2026. Social-ready styling per dashboard conventions."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
import numpy as np
import pandas as pd

# IBM Plex fonts if available locally; falls back to matplotlib defaults otherwise
try:
    for f in ["IBMPlexSans-Variable.ttf", "IBMPlexMono-Regular.ttf", "IBMPlexMono-SemiBold.ttf"]:
        font_manager.fontManager.addfont(f"/Users/hausfath/Desktop/Climate Science/Climate Dashboard/assets/fonts/{f}")
    plt.rcParams["font.family"] = "IBM Plex Sans"
except FileNotFoundError:
    pass

INK, DIM, FAINT = "#1f2430", "#5a6172", "#9198a8"
EMBER, BLUE, GOLD = "#d94f2e", "#2a78d6", "#c08a1e"

m = pd.read_csv("langtang_t2m_monthly.csv", parse_dates=["date"], index_col="date")
jja = pd.read_csv("langtang_t2m_jja.csv", index_col="year")

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 8.6), dpi=200)
fig.patch.set_facecolor("#faf9f6")
for ax in (ax1, ax2):
    ax.set_facecolor("#faf9f6")
    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)
    for s in ["left", "bottom"]:
        ax.spines[s].set_color(FAINT)
    ax.tick_params(colors=DIM, labelsize=10.5)
    ax.grid(axis="y", color=INK, alpha=0.08, lw=0.8)

# --- panel 1: monthly anomalies + 12-mo mean ---
an = m["anom_C_vs_1961_1990"]
colors = np.where(an.values >= 0, EMBER, BLUE)
ax1.vlines(an.index, 0, an.values, color=colors, lw=0.55, alpha=0.55)
r12 = an.rolling(12, center=True).mean()
ax1.plot(r12.index, r12.values, color=INK, lw=2.2)
ax1.axhline(0, color=FAINT, lw=1)
ax1.set_ylabel("Anomaly vs 1961–1990 (°C)", color=DIM, fontsize=11)
ax1.set_title("Monthly temperature anomaly", loc="left", fontsize=13,
              color=INK, fontweight="bold", pad=10)
ax1.set_xlim(pd.Timestamp("1939-06-01"), pd.Timestamp("2027-06-01"))

# --- panel 2: JJA means ---
comp = jja[jja["status"] == "complete"]
part = jja[jja["status"] != "complete"]
ax2.plot(comp.index, comp["jja_C"], color=EMBER, lw=1.6, marker="o", ms=3.6,
         mfc=EMBER, mec="none", zorder=3)
z = np.polyfit(comp.index, comp["jja_C"], 1)
ax2.plot(comp.index, np.polyval(z, comp.index), color=INK, lw=1.4, ls="--", alpha=0.65)
if len(part):
    ax2.plot(part.index, part["jja_C"], "o", ms=7, mfc="none", mec=EMBER, mew=2, zorder=4)
    ax2.annotate(f"2026\n(through Aug 22)", (2026, part['jja_C'].iloc[0]),
                 textcoords="offset points", xytext=(0, -34), ha="center",
                 fontsize=10, color=EMBER)
ax2.annotate(f"trend {z[0]*10:+.2f} °C/decade", (0.02, 0.9),
             xycoords="axes fraction", fontsize=10.5, color=DIM, style="italic")
ax2.set_ylabel("JJA mean (°C)", color=DIM, fontsize=11)
ax2.set_title("Summer (June–August) mean temperature", loc="left", fontsize=13,
              color=INK, fontweight="bold", pad=10)
ax2.set_xlim(1938, 2028)

fig.suptitle("Warming at Langtang Lirung, Nepal", x=0.065, y=0.98,
             ha="left", fontsize=19, color=INK, fontweight="bold")
fig.text(0.065, 0.922,
         "ERA5 2 m temperature, grid cell 28.25°N 85.5°E (model elevation 4,322 m) — "
         "the source zone of the Aug 26, 2026 glacier collapse",
         fontsize=11, color=DIM)
fig.text(0.065, 0.015,
         "Data: ECMWF ERA5 (1940–2026); Aug 2026 preliminary (ERA5T, through Aug 22). "
         "Analysis: The Climate Brink",
         fontsize=9, color=FAINT)
fig.subplots_adjust(top=0.862, bottom=0.075, left=0.085, right=0.97, hspace=0.38)
fig.savefig("langtang_warming.png", facecolor=fig.get_facecolor())
print("saved langtang_warming.png")
