# Climate context for the August 2026 Langtang Lirung glacier collapse

Analysis behind The Climate Brink post on the August 26, 2026 ice-rock avalanche
and debris flow from the north face of Langtang Lirung (~7,200 m), Langtang
National Park, Nepal ([USGS event page](https://www.usgs.gov/programs/landslide-hazards/science/2026-nepal-debris-avalanche-and-flash-flood)).

Two products:

1. **Local temperature history** — ERA5 2 m temperature for the 0.25° grid cell
   containing the collapse source zone (28.25°N, 85.5°E; model elevation 4,322 m),
   monthly 1940–2026 plus daily summer 2026 (`langtang_warming.png`)
2. **Regional glacier mass balance** — WGMS annual mass-change estimates for the
   RGI South Asia East region (1957–2025) plus in-situ series for Yala and Mera
   glaciers (`langtang_glacier_mass.png`)

This analysis provides *context*, not attribution: it documents warming and ice
loss at and around the site. It does not (and cannot, by itself) establish that
climate change caused the collapse. See the post and `METHODS.md` for caveats.

## Pipeline

```
fetch_era5.py    # downloads ERA5 monthly means (1940–present), daily means for
                 # JJA 2026 (ERA5T), and surface geopotential via the CDS API
                 # (requires a free CDS account; credentials in ~/.cdsapirc)
analyze.py       # extracts the nearest grid cell, computes monthly anomalies
                 # (vs 1961–1990), JJA means, and the partial JJA 2026 value;
                 # writes the langtang_t2m_*.csv files
plot.py          # renders langtang_warming.png from the CSVs
plot_mb.py       # renders langtang_glacier_mass.png from amce_data/ASE.csv and
                 # the insitu_*.csv files
```

The derived CSVs and small source NetCDFs are committed, so `plot.py` and
`plot_mb.py` run without a CDS account. Requirements: Python 3 with `numpy`,
`pandas`, `xarray`, `netcdf4`, `matplotlib` (and `cdsapi` only for re-fetching).

## Key results (as of the 2026-08-28 data fetch)

- Summer (JJA) warming at the cell: **+0.29 C/decade since 1940**; the 1996–2025
  mean is ~1.0 C above the 1961–1990 baseline
- The four most recent complete summers (2022–2025) all rank **among the five
  warmest** in the 86-year record (2024 warmest; 1994 sits fourth, 0.02 C above 2023)
- **July 2026 was the 2nd-warmest July** on record (9.44 C; record: 2024, 9.84 C)
- **Aug 1–22, 2026 averaged 9.25 C**, above the warmest complete August in the
  record (2022, 9.12 C). The collapse occurred August 26; the complete August
  2026 monthly mean was not yet published at the time of analysis
- Regional (South Asia East) glaciers: **−26.3 m w.e. cumulative since 1957**,
  −13.9 m w.e. of it since 2000; 2024 (−1.30 m w.e.) and 1997 (−1.36) are the two
  largest annual losses and are statistically indistinguishable from each other
- **Yala Glacier** (Langtang valley, ~10 km from the collapse site): mean
  −0.92 m w.e./yr over 2012–2025; worst year 2024 (−1.90 m w.e.)

Full parameter choices, sensitivity notes, and caveats (single-cell
representativeness, ERA5T preliminary data, pre-satellite-era ERA5 uncertainty
in High Mountain Asia, Yala's non-representativeness of hanging glaciers) are
in [`METHODS.md`](METHODS.md).

## Data sources and licenses

- **ERA5 / ERA5T** (Hersbach et al.), via the [Copernicus Climate Data Store](https://cds.climate.copernicus.eu/).
  Generated using Copernicus Climate Change Service information (2026). Neither
  the European Commission nor ECMWF is responsible for any use of this
  information. [Licence to use Copernicus products](https://cds.climate.copernicus.eu/datasets/reanalysis-era5-single-levels?tab=documentation).
- **WGMS Annual Mass Change Estimates** v2026-02-10,
  [DOI 10.5904/wgms-amce-2026-02-10](https://doi.org/10.5904/wgms-amce-2026-02-10)
  (method: Dussaillant et al. 2025, ESSD). CC BY 4.0. The WGMS-provided README
  is included at `amce_data/AMCE_README.md`.
- **WGMS Fluctuations of Glaciers** database v2026-02-10 (Yala, Mera in-situ
  annual balances), via [wgms.ch/downloads](https://wgms.ch/data_databaseversions/). CC BY 4.0.

Code is MIT licensed (see `LICENSE`). Figures may be reused with credit to
The Climate Brink.
