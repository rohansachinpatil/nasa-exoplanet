# Reproducing the analysis

## Prerequisites

- Google Colab and access to your own Google Drive folder
- AAVSO observer registration if you intend to submit measurements
- An authorized copy of the observation from [Exoplanet Watch Data Checkout](https://science.nasa.gov/citizen-science/exoplanet-watch/how-to-contribute/data-checkout/)

## Run the existing EXOTIC workflow

1. Open [EXOTIC_Standard.ipynb in Colab](https://colab.research.google.com/github/rohansachinpatil/nasa-exoplanet/blob/main/EXOTIC_Standard.ipynb) and save a private working copy.
2. Inspect the dependency installation cells before executing; they install upstream development branches. Mount Google Drive and install EXOTIC.
3. Extract the observation into a local Drive folder, e.g. EXOTIC/WASP-2b. Set the folder path, your own observer code, and object name WASP-2 b. Do not reuse another person's observer code.
4. Choose MicroObservatory. For the original frame orientation, the target coordinate was [340, 165]. The manually entered candidates were [373, 230], [385, 280], [415, 208], [283, 146], and [401, 80]. Confirm positions against the actual image and plate solution rather than blindly reusing them.
5. Generate the initialization file and run the reduction. The selected comparison in the recorded run was [373, 230]. Inspect the final light curve, posterior plots and quality diagnostics.
6. If preparing a submission, review the original AAVSO export and FOV plot, use your own observer details, and follow the [official submission guide](https://science.nasa.gov/citizen-science/exoplanet-watch/how-to-contribute/how-to-submit-your-data/). Avoid duplicate submissions of this observation unless instructed by the project.

Recorded EXOTIC build: v4.3.2.dev224+gb24c14135.d20261201. The notebook is an upstream-based workflow, not a fully pinned environment. Exact reproduction also depends on the original dataset, software revisions, sampling randomness and settings.

## Plot a local report

The standalone plotting helper does not perform a transit fit. It reads a standard EXOTIC CSV-style AAVSO report, validates its column names and plots the retained measurements.

```sh
python -m pip install matplotlib
python scripts/plot_report.py /path/to/AAVSO_WASP-2b_2018-06-23.txt --midtime 2458293.8016 --duration-days 0.0745 --output lightcurve.png
```

The report is intentionally not included. Read the upstream licenses and [AAVSO data guidelines](https://aavso.org/data-usage-guidelines) before redistribution.
