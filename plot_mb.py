"""Glacier mass change: South Asia East regional (WGMS AMCE 1957-2025) +
in-situ Yala/Mera annual balances. Styling matches langtang_warming.png."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
import numpy as np
import pandas as pd

# IBM Plex fonts if available locally; falls back to matplotlib defaults otherwise
try:
    for f in ["IBMPlexSans-Variable.ttf", "IBMPlexMono-Regular.ttf"]:
        font_manager.fontManager.addfont(f"/Users/hausfath/Desktop/Climate Science/Climate Dashboard/assets/fonts/{f}")
    plt.rcParams["font.family"] = "IBM Plex Sans"
except FileNotFoundError:
    pass

INK, DIM, FAINT = "#1f2430", "#5a6172", "#9198a8"
EMBER, BLUE, TEAL = "#d94f2e", "#2a78d6", "#0f9d94"

a = pd.read_csv("amce_data/ASE.csv")
yala = pd.read_csv("insitu_yala_mb.csv")
mera = pd.read_csv("insitu_mera_mb.csv")

fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(11, 11.5), dpi=200)
fig.patch.set_facecolor("#faf9f6")
for ax in (ax1, ax2, ax3):
    ax.set_facecolor("#faf9f6")
    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)
    for s in ["left", "bottom"]:
        ax.spines[s].set_color(FAINT)
    ax.tick_params(colors=DIM, labelsize=10.5)
    ax.grid(axis="y", color=INK, alpha=0.08, lw=0.8)
    ax.set_xlim(1955, 2027)

# --- panel 1: regional annual balance ---
colors = np.where(a["mwe"] >= 0, BLUE, EMBER)
ax1.bar(a["year"], a["mwe"], color=colors, width=0.8)
ax1.fill_between(a["year"], a["mwe"] - a["mwe_sigma"], a["mwe"] + a["mwe_sigma"],
                 color=INK, alpha=0.10, lw=0)
ax1.axhline(0, color=FAINT, lw=1)
w24 = a.loc[a["year"] == 2024, "mwe"].iloc[0]
ax1.annotate(f"2024: {w24:.2f} m w.e. — with 1997,\nthe two largest annual losses on record",
             (2024, w24), textcoords="offset points",
             xytext=(-115, -14), fontsize=9.5, color=EMBER, ha="center")
ax1.set_ylabel("m w.e. per year", color=DIM, fontsize=11)
ax1.set_title("South Asia East: regional glacier mass balance (WGMS AMCE)",
              loc="left", fontsize=13, color=INK, fontweight="bold", pad=8)

# --- panel 2: regional cumulative ---
cum = a["mwe"].cumsum()
ax2.plot(a["year"], cum, color=EMBER, lw=2.2)
ax2.fill_between(a["year"], cum - np.sqrt((a["mwe_sigma"]**2).cumsum()),
                 cum + np.sqrt((a["mwe_sigma"]**2).cumsum()), color=EMBER, alpha=0.12, lw=0)
ax2.axhline(0, color=FAINT, lw=1)
half = a[a.year >= 2000]["mwe"].sum()
ax2.annotate(f"{cum.iloc[-1]:.1f} m w.e. since 1957\n({half:.1f} of it since 2000)",
             (2019.5, cum.iloc[-1]), textcoords="offset points", xytext=(-10, 26),
             ha="right", fontsize=10.5, color=INK)
ax2.set_ylabel("Cumulative m w.e.", color=DIM, fontsize=11)
ax2.set_title("Cumulative regional mass change", loc="left", fontsize=13,
              color=INK, fontweight="bold", pad=8)

# --- panel 3: in-situ ---
ax3.bar(yala["year"] - 0.21, yala["annual_balance"], width=0.42, color=EMBER,
        label="Yala (Langtang valley, 10 km from collapse site)")
ax3.bar(mera["year"] + 0.21, mera["annual_balance"], width=0.42, color=TEAL,
        label="Mera (Everest region)")
ax3.axhline(0, color=FAINT, lw=1)
ax3.set_xlim(2006, 2027)
ax3.set_ylabel("m w.e. per year", color=DIM, fontsize=11)
ax3.set_title("In-situ measured glaciers (WGMS FoG)", loc="left", fontsize=13,
              color=INK, fontweight="bold", pad=8)
ax3.legend(frameon=False, fontsize=10, loc="lower left", labelcolor=DIM)
ax3.xaxis.set_major_locator(plt.MaxNLocator(integer=True))
ym = yala["annual_balance"].mean()
ax3.annotate(f"Yala mean {ym:.2f} m w.e./yr:\n{abs(ym)*14:.0f} m of ice (w.e.) lost in 14 years",
             (0.02, 0.96), xycoords="axes fraction", va="top",
             ha="left", fontsize=10, color=EMBER)

fig.suptitle("Glacier mass loss around the Langtang region", x=0.065, y=0.982,
             ha="left", fontsize=19, color=INK, fontweight="bold")
fig.text(0.065, 0.943,
         "Region: RGI South Asia East (Himalaya east of ~81°E incl. Nepal). "
         "Annual values are hydrological years; shading/whiskers = ±1σ.",
         fontsize=11, color=DIM)
fig.text(0.065, 0.012,
         "Data: WGMS annual mass-change estimates (10.5904/wgms-amce-2026-02-10) and "
         "Fluctuations of Glaciers database (in-situ). Analysis: The Climate Brink",
         fontsize=9, color=FAINT)
fig.subplots_adjust(top=0.892, bottom=0.055, left=0.085, right=0.97, hspace=0.42)
fig.savefig("langtang_glacier_mass.png", facecolor=fig.get_facecolor())
print("saved langtang_glacier_mass.png")
# sanity prints
print("regional 2024:", a.loc[a.year == 2024, "mwe"].iloc[0])
print("cumulative since 1957:", round(cum.iloc[-1], 1), "| since 2000:", round(half, 1))
print("Yala cumulative 2012-2025:", round(yala['annual_balance'].sum(), 1))
