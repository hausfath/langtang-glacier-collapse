"""ERA5 2m temperature for the Langtang Lirung grid cell (28.25N, 85.50E).

1. Monthly means 1940 - latest complete month (reanalysis-era5-single-levels-monthly-means)
2. Daily means Jun 1 - Aug 27 2026 (derived-era5-single-levels-daily-statistics, ERA5T)
3. Surface geopotential (invariant) for cell elevation
Area: small box around the cell; nearest-cell extraction happens in analysis.
"""
import cdsapi

c = cdsapi.Client()
AREA = [28.6, 85.2, 28.0, 85.8]   # N, W, S, E — a few cells around target

c.retrieve(
    "reanalysis-era5-single-levels-monthly-means",
    {
        "product_type": "monthly_averaged_reanalysis",
        "variable": "2m_temperature",
        "year": [str(y) for y in range(1940, 2027)],
        "month": [f"{m:02d}" for m in range(1, 13)],
        "time": "00:00",
        "area": AREA,
        "format": "netcdf",
    },
    "langtang_t2m_monthly.nc",
)
print("monthly done")

c.retrieve(
    "derived-era5-single-levels-daily-statistics",
    {
        "product_type": "reanalysis",
        "variable": "2m_temperature",
        "year": "2026",
        "month": ["06", "07", "08"],
        "day": [f"{d:02d}" for d in range(1, 32)],
        "daily_statistic": "daily_mean",
        "time_zone": "utc+00:00",
        "frequency": "1_hourly",
        "area": AREA,
    },
    "langtang_t2m_daily_2026.nc",
)
print("daily 2026 done")

c.retrieve(
    "reanalysis-era5-single-levels-monthly-means",
    {
        "product_type": "monthly_averaged_reanalysis",
        "variable": "geopotential",
        "year": "2000",
        "month": "01",
        "time": "00:00",
        "area": AREA,
        "format": "netcdf",
    },
    "langtang_orography.nc",
)
print("orography done")
