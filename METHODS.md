# Langtang Lirung ERA5 temperature analysis

**Event context**: Aug 26, 2026 glacier collapse / debris avalanche from the north
face of Langtang Lirung (~7,200 m), Langtang National Park, Nepal, per USGS.

**Data**: ECMWF ERA5 2 m temperature.
- Monthly means: `reanalysis-era5-single-levels-monthly-means`, Jan 1940 - Jul 2026.
- Aug 2026: `derived-era5-single-levels-daily-statistics` daily means (ERA5T,
  preliminary), Jun 1 - Aug 22 2026 (latest available at fetch on Aug 28).
- Cell: nearest to source zone (28.27N, 85.52E) -> grid point 28.25N, 85.50E.
- Model orography at cell: 4,322 m (from surface geopotential / 9.80665).

**Processing** (`fetch_era5.py`, `analyze.py`, `plot.py`):
- Monthly anomalies vs 1961-1990 monthly climatology.
- JJA mean per year from monthly means (complete Jun/Jul/Aug only). JJA 2026 is
  PARTIAL: month-length-weighted mean of Jun + Jul monthly means and the Aug 1-22
  daily-mean average; flagged in `langtang_t2m_jja.csv` status column.
- Trend: OLS on complete JJA years 1940-2025.

**Key results** (as of 2026-08-28 fetch):
- JJA trend 1940-2025: +0.29 C/decade; JJA mean 1961-1990: 6.6 C vs 1996-2025: 7.6 C.
- Warmest complete JJAs: 2024 (8.78), 2025 (8.46), 2022 (8.33), 1994 (8.08), 2023 (8.06).
- July 2026: 9.44 C, 2nd-warmest July on record (record 2024, 9.84).
- Aug 1-22 2026 daily mean 9.25 C, above the warmest complete August monthly mean
  (2022, 9.12) — on pace to rival/exceed the August record at the time of collapse.
- Annual mean 1991-2020: -0.8 C (sanity: lapse-rate consistent with Kathmandu).

**Caveats**:
- One 0.25 deg cell (~25 km) averaging valley floors (~1,400 m in SW corner) to
  7,200 m peaks; model elevation 4,322 m. The collapse initiation zone (~5,000-6,000 m)
  is substantially COLDER in absolute terms; anomalies and trends transfer better
  than absolute values (elevation-dependent warming means even that is imperfect).
- Aug 2026 values are ERA5T preliminary and the JJA 2026 point misses Aug 23-31,
  including the event days; recompute when the Aug monthly mean publishes (~Sep 5).
- ERA5 pre-satellite-era (especially pre-1979, and 1940s-50s) is less constrained
  in High Mountain Asia; treat early-record monthly extremes with caution.
- 1961-1990 baseline chosen for anomaly panel; labeled on the figure.

## Glacier mass change (added 2026-08-28)

**Data**:
- Regional: WGMS Annual Mass Change Estimates (AMCE), v2026-02-10,
  DOI 10.5904/wgms-amce-2026-02-10 (Dussaillant et al. 2025 ESSD method:
  geodetic elevation change temporally downscaled with in-situ series).
  Region ASE = RGI South Asia East (Himalaya east of ~81E incl. Nepal;
  contains Langtang). Series 1957-2025, hydrological years. Kept:
  `amce_data/ASE.csv` (year, area_km2, mwe, mwe_sigma, gt, gt_sigma).
- In-situ: WGMS Fluctuations of Glaciers, v2026-02-10 (raw zip deleted after
  extraction). Yala (WGMS id 912, 28.236N 85.618E — Langtang valley, ~10 km
  from the collapse source), 2012-2025; Mera (id 3996, Everest region),
  2008-2024. Kept: `insitu_yala_mb.csv`, `insitu_mera_mb.csv`.

**Key results**:
- ASE regional: cumulative -26.3 m w.e. 1957-2025; -13.9 m w.e. since 2000.
  2024 (-1.30 m w.e.) and 1997 (-1.36) are the two most negative years;
  statistically indistinguishable (sigma 0.25 / 0.38), so neither is called
  "the" record. Mean 2010-2024 loss: -7.5 Gt/yr.
- Yala: mean -0.92 m w.e./yr over 2012-2025, cumulative -12.9 m w.e.;
  worst year 2024 (-1.90). Mera: mean -0.48 m w.e./yr 2008-2024, worst 2024.

**Caveats**: pre-~2000 regional values rely on very sparse in-situ anchors +
geodetic constraints (sigma ~0.37 vs ~0.28 post-2000); mass balance is not
observable to 1940 anywhere in the region. Yala is small, debris-free, and
low-lying — known to lose mass faster than the regional mean; it is not a
proxy for Langtang Lirung's hanging glaciers specifically. In-situ 2018+
Yala values lack published uncertainties in FoG. Figure:
`langtang_glacier_mass.png` (plot_mb.py).
