# Alpine Spring

Explore 581 station-years at 40 Swiss alpine stations (1998–2023). The app draws the interval between the recorded end of winter snow cover and the estimated start of grass growth. A station can have gaps in its record.

## Explore

Run `python -m pip install -r requirements.txt` and `jupyter lab notebooks/`. Run all cells in either notebook to see its controls. Station seasons compares the two dates within a site. Elevation and lag compares station medians within a selected time window.

Run `python -m http.server 8080 --directory web` to serve the app locally.

## Data and provenance

Zehnder, M., Pfund, B., Svoboda, J., Marty, C., Vitasse, Y., Alexander, J., Hille Ris Lambers, J., and Rixen, C. (2025). [IMIS Phenology Data Since 1998](https://doi.org/10.16904/envidat.635). EnviDat, CC BY 4.0. The derived JSON selects and renames columns from the authors’ filtered phenostations.csv. Recreate it with `python scripts/prepare.py`. The source URL and field mapping are in the script. No dates are imputed. Day of year counts January 1 as 1. Upturn day is the authors’ preferred growth-onset estimate. Intervals are growth onset minus melt-out in days.

Stations have different years of coverage. The elevation plot gives each station one point and reports its sample size. Differences between locations can reflect geography, plant communities and the years observed as well as elevation.
