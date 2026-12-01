# WASP-2 b — Exoplanet Transit Analysis

An observational astronomy case study exploring the reduction of archival CCD telescope images into a transit light curve, and the estimation of planetary parameters using differential aperture photometry and Bayesian nested sampling.

[![Open notebook in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/rohansachinpatil/nasa-exoplanet/blob/main/EXOTIC_Standard.ipynb)

**78 science frames · 72 retained measurements · 1.21 ± 0.27% transit depth · AAVSO upload successful**

![WASP-2 b measured differential photometry](figures/wasp-2b-photometry.svg)

*Visualization regenerated from the exported photometry (baseline-corrected flux and reported uncertainties); the shaded band denotes the fitted duration, not a fitted model curve. The original EXOTIC fit is summarized below.*

## Research objective

Estimate the transit depth, mid-transit time, radius ratio and scaled orbital separation of the known hot Jupiter WASP-2 b from an archival observation, and assess the reliability of those estimates in the presence of observational noise.

The observation was acquired on **2018-06-23 local time** (2018-06-24 UTC) by the MicroObservatory robotic telescope network and analyzed on **2026-12-01**. The system has a published orbital period of 2.15222216 days and lies approximately 500 light-years away (Gaia distance 153.242 pc in the EXOTIC export).

## Results

| Quantity | EXOTIC estimate |
| :--- | :--- |
| Observable model transit depth | 1.21 ± 0.27% |
| Radius-ratio area depth (including red-noise uncertainty) | 1.17 ± 0.38% |
| Planet-to-star radius ratio (Rp/R★) | 0.108 ± 0.017 |
| Scaled semimajor axis (a/R★) | 7.87 ± 0.26 |
| Mid-transit time (BJD TDB) | 2458293.8016 ± 0.0054 |
| Duration | 107.3 ± 6.9 minutes |
| Residual scatter | 1.161% |
| EEBLS depth SNR | 4.10 |
| KTMF quality score | 3.67 / 5 — **MARGINAL** |

The EXOTIC fit favored the transit model over its null comparison (ΔBIC = 9.86; Δχ² = 18.41). However, the residual scatter is nearly as large as the fitted depth. Inclination was held at the published value of 84.81° and a duration prior was used, so the estimates are conditional on the adopted geometry and are not independent measurements of all planetary properties.

## Computational workflow

```mermaid
flowchart LR
    A["78 science frames + 2 darks"] --> B["Dark calibration / bad-pixel masking"]
    B --> C["Astrometric alignment"]
    C --> D["Target and comparison aperture photometry"]
    D --> E["Filtering / baseline correction"]
    E --> F["72-point light curve"]
    F --> G["EXOTIC / UltraNest transit fit"]
    G --> H["Quality diagnostics"]
    H --> I["AAVSO submission"]
```

- **Input:** FITS images, 650 × 500 pixels, 60-second exposures, CV filter.
- **Calibration:** master dark and detector mask; plate solution and frame registration.
- **Photometry:** target at (340, 165), selected comparison at (373, 230); aperture radius 4.64 px and annulus parameter 11.89 px.
- **Modeling:** out-of-transit detrending, least-squares initialization and UltraNest nested sampling through EXOTIC.
- **Quality control:** 2 raw-ratio outliers, 3 points outside the baseline window and 1 residual outlier excluded; 72 points retained.

## Repository layout

```text
.
├── EXOTIC_Standard.ipynb       # Existing upstream-based Colab workflow
├── figures/
│   └── wasp-2b-photometry.svg  # Measured-flux visualization
├── results/
│   └── wasp-2b.json            # Machine-readable result summary
├── docs/
│   ├── analysis.md            # Methodology, priors and limitations
│   ├── reproduction.md        # Instructions to reproduce the run
│   └── research-roadmap.md    # Proposed ML research, not implemented
├── scripts/
│   └── plot_report.py         # Plot a local EXOTIC export without uploading it
└── .gitignore
```

## Reproducibility

Open the notebook in Colab and follow [the reproduction guide](docs/reproduction.md). The raw checkout dataset and the original AAVSO export are not bundled; obtain observations through the official checkout system and keep your own files private. The existing notebook installs upstream development code, so identical results are not guaranteed without the original versions and input files.

See the [analysis notes](docs/analysis.md) and [machine-readable results](results/wasp-2b.json). The independent plotting utility can visualize a locally available report.

## Submission and scientific scope

On December 1, 2026 the 72 measurements were uploaded successfully to the [AAVSO Exoplanet Database](https://apps.aavso.org/exosite/submit) under observer code **RPGA**, with secondary observer code **MOBS**. Public database listing and inclusion in NASA's results page have not yet been independently verified. This is a marginal fit to a known planet, not a discovery claim, peer-reviewed publication or evidence of formal NASA employment or affiliation.

## Future research

Planned work explores signal extraction, uncertainty-aware time-series models and Transformer-based transit detection. No machine learning model has been trained or benchmarked in this repository yet. See the [research roadmap](docs/research-roadmap.md).

## Data and software attribution

The archival observations were acquired by MicroObservatory, managed by the Center for Astrophysics | Harvard & Smithsonian, and supplied through [NASA Exoplanet Watch](https://science.nasa.gov/citizen-science/exoplanet-watch/). This analysis uses [EXOTIC](https://github.com/rzellem/EXOTIC), its [Colab workflow](https://github.com/rzellem/exotic-colab), and published system parameters from the [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/).

See [Exoplanet Watch's citation and acknowledgment guidance](https://science.nasa.gov/citizen-science/exoplanet-watch/publications/) (including Zellem et al. 2020, *Utilizing Small Telescopes Operated by Citizen Scientists for Transiting Exoplanet Follow-up*) and the [AAVSO data usage guidelines](https://aavso.org/data-usage-guidelines). The project is supported by NASA award NNX16AC65A to the Space Telescope Science Institute, with Caltech/IPAC, CfA and NASA JPL as partners.

Upstream code retains its original attribution and applicable licenses. No blanket license over third-party observations, software, or the upstream notebook is asserted here. This repository documents an independent analysis of supplied archival observations.
