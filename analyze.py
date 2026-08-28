"""Langtang Lirung ERA5 t2m analysis: monthly + JJA series since 1940.

Extracts the grid cell nearest the Langtang Lirung north-face source zone
(28.27N, 85.52E -> cell 28.25, 85.50), writes CSVs, and reports summary
stats. Figures are made separately in plot.py.
"""
import numpy as np
import pandas as pd
import xarray as xr

TARGET = (28.27, 85.52)          # collapse source zone (N face of Langtang Lirung)
BASE = ("1961-01-01", "1990-12-31")   # anomaly baseline: 1961-1990

def nearest_cell(ds):
    name_lat = "latitude" if "latitude" in ds.coords else "lat"
    name_lon = "longitude" if "longitude" in ds.coords else "lon"
    return ds.sel({name_lat: TARGET[0], name_lon: TARGET[1]}, method="nearest")

# --- orography ---
oro = xr.open_dataset("langtang_orography.nc")
zvar = "z" if "z" in oro else list(oro.data_vars)[0]
cell = nearest_cell(oro)
elev = float(cell[zvar].values.squeeze()) / 9.80665
lat_used = float(cell["latitude"].values) if "latitude" in cell.coords else float(cell["lat"].values)
lon_used = float(cell["longitude"].values) if "longitude" in cell.coords else float(cell["lon"].values)
print(f"cell: {lat_used:.2f}N {lon_used:.2f}E, ERA5 model elevation {elev:.0f} m")

# --- monthly series ---
ds = xr.open_dataset("langtang_t2m_monthly.nc")
tvar = "t2m" if "t2m" in ds else list(ds.data_vars)[0]
tcoord = "valid_time" if "valid_time" in ds.coords else "time"
m = nearest_cell(ds)[tvar].squeeze()
mser = m.to_series()
mser.index = pd.to_datetime(mser.index)
mser = (mser - 273.15).rename("t2m_C").sort_index()
# ERA5T months can arrive as a separate expver dimension already squeezed by
# the combined product; drop any NaT/NaN artifacts
mser = mser.dropna()
print(f"monthly: {mser.index[0]:%Y-%m} .. {mser.index[-1]:%Y-%m}, n={len(mser)}")

clim = mser[BASE[0]:BASE[1]].groupby(mser[BASE[0]:BASE[1]].index.month).mean()
anom = mser - mser.index.month.map(clim).values
out = pd.DataFrame({"t2m_C": mser.round(3), "anom_C_vs_1961_1990": anom.round(3)})
out.index.name = "date"
out.to_csv("langtang_t2m_monthly.csv")

# --- daily 2026 for partial JJA ---
try:
    dd = xr.open_dataset("langtang_t2m_daily_2026.nc")
    dvar = "t2m" if "t2m" in dd else list(dd.data_vars)[0]
    dser = nearest_cell(dd)[dvar].squeeze().to_series()
    dser.index = pd.to_datetime(dser.index)
    dser = (dser - 273.15).dropna().sort_index()
    dser.to_csv("langtang_t2m_daily_jja2026.csv", header=["t2m_C"])
    print(f"daily 2026: {dser.index[0]:%Y-%m-%d} .. {dser.index[-1]:%Y-%m-%d}, n={len(dser)}")
except FileNotFoundError:
    dser = None
    print("no daily 2026 file")

# --- JJA means ---
jja = mser[mser.index.month.isin([6, 7, 8])]
jja_by_year = jja.groupby(jja.index.year).agg(["mean", "count"])
jja_full = jja_by_year[jja_by_year["count"] == 3]["mean"].rename("jja_C")
rows = [(int(y), v, "complete") for y, v in jja_full.items()]
# 2026: build from monthly (Jun, Jul if present) + daily August
if 2026 not in jja_full.index and dser is not None:
    parts = [mser[f"2026-{mm:02d}"] for mm in (6, 7)]
    have = [p.iloc[0] for p in parts if len(p)]
    aug = dser["2026-08"]
    if len(have) == 2 and len(aug) > 20:
        # month-length-weighted mean of Jun, Jul monthly means + Aug-so-far daily mean
        w = np.array([30, 31, len(aug)])
        v = np.array([have[0], have[1], aug.mean()])
        rows.append((2026, float((w * v).sum() / w.sum()),
                     f"partial: Aug through {aug.index[-1]:%b %d} (ERA5T preliminary)"))
        print(f"JJA 2026 partial: Jun {have[0]:.2f}, Jul {have[1]:.2f}, "
              f"Aug1-{aug.index[-1].day} {aug.mean():.2f}")
jj = pd.DataFrame(rows, columns=["year", "jja_C", "status"]).set_index("year")
jj["jja_C"] = jj["jja_C"].round(3)
jj.to_csv("langtang_t2m_jja.csv")

# --- summary stats ---
print("\nannual mean (1991-2020):", round(mser["1991":"2020"].mean(), 2), "C")
print("JJA mean 1961-1990:", round(jj.loc[1961:1990, "jja_C"].mean(), 2), "C")
print("JJA mean 1996-2025:", round(jj.loc[1996:2025, "jja_C"].mean(), 2), "C")
y = jj.loc[:2025]
tr = np.polyfit(y.index, y["jja_C"], 1)[0] * 10
print(f"JJA trend 1940-2025: {tr:+.3f} C/decade")
tr2 = np.polyfit(y.loc[1980:].index, y.loc[1980:, 'jja_C'], 1)[0] * 10
print(f"JJA trend 1980-2025: {tr2:+.3f} C/decade")
top = jj.sort_values('jja_C', ascending=False).head(8)
print("\nwarmest JJAs:\n", top)
