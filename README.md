# Alpine Spring

Explore 581 station-years at 40 Swiss alpine stations (1998–2023). The app draws the interval between the recorded end of winter snow cover and the estimated start of grass growth. A station can have gaps in its record.

## Explore

In Renku, launch **Explore in JupyterLab** and open either notebook. For local use, mount the DOI dataset and set `ENVIDAT_MOUNT` to the folder containing `phenostations.csv`.

Run `python -m pip install -r requirements.txt` and `jupyter lab notebooks/`. Run all cells in either notebook to see its controls. Station seasons compares the two dates within a site. Elevation and lag compares station medians within a selected time window.

Run `python app.py` to serve the app locally.

## Data and provenance

Zehnder, M., Pfund, B., Svoboda, J., Marty, C., Vitasse, Y., Alexander, J., Hille Ris Lambers, J., and Rixen, C. (2025). [IMIS Phenology Data Since 1998](https://doi.org/10.16904/envidat.635). EnviDat, CC BY 4.0. Both the public app and the notebooks use `observations.py` to read the authors’ filtered `phenostations.csv` directly from the read-only DOI connector. The app projects the required fields in memory for the browser. Renku builds the app image from this repository and starts the web process defined in `Procfile`. No dates are imputed. Day of year counts January 1 as 1. Upturn day is the authors’ preferred growth-onset estimate. Intervals are growth onset minus melt-out in days.

Stations have different years of coverage. The elevation plot gives each station one point and reports its sample size. Differences between locations can reflect geography, plant communities and the years observed as well as elevation.
