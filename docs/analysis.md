# Analysis notes: WASP-2 b

## Data provenance and settings

The observation date in the export is 2018-06-23 (local date). The run was performed on 2026-12-01 using EXOTIC v4.3.2.dev224+gb24c14135.d20261201. Source: MicroObservatory archival observation distributed through NASA Exoplanet Watch. The 78 science frames and two dark frames are not redistributed here. The observer code in the report is RPGA; MOBS is the secondary observer.

The original FITS images are 650 × 500 pixels, with 60-second exposures, CV filter and 1 × 1 binning.

## Reduction and model selection

1. Construct a master dark and flag detector defects. The log reports 1,275 flagged pixels (483 hot and 792 low-response dark pixels). With only two darks, temporal dark variability could not be evaluated.
2. Obtain an astrometric plate solution because the original headers lack usable WCS; use pixel alignment for the subsequent frames.
3. Select the target at (340, 165) and candidate comparison stars. A known variable star was excluded. Comp 1 at (373, 230) was ultimately selected; the automated search stopped after finding a promising marginal partial-coverage candidate and then refit it at full resolution. This was not an exhaustive comparison-star optimization.
4. Perform aperture photometry with the configured aperture radius 4.64 px and annulus parameter 11.89 px.
5. Exclude two pre-fit raw-ratio outliers, three points beyond the one-hour baseline window, and one residual outlier; retain 72 measurements.
6. Detrend against the weighted out-of-transit linear baseline. The final model fixes the normalized baseline to unity and airmass coefficient to zero. Per-point fit uncertainties were inflated by a factor of 1.738.
7. Fit with EXOTIC's UltraNest nested sampler. The orbital period, eccentricity and inclination follow the published inputs; a duration prior is applied. The resulting constraints are conditional on those assumptions.

## Comparison with adopted expectations

| Parameter | Published/adopted input | Final estimate |
|---|---:|---:|
| Period (days) | 2.15222216 ± 0.00000013 | Fixed |
| Inclination (deg) | 84.81 ± 0.17 | Fixed at 84.81 |
| Eccentricity | 0 | Fixed |
| Rp/R★ | 0.12830 ± 0.00097 | 0.108 ± 0.017 |
| a/R★ | 8.08 ± 0.12 | 7.87 ± 0.26 |
| Observable model depth (%) | 1.662 ± 0.046 | 1.21 ± 0.27 |
| Transit duration (min) | 105.6 | 107.3 ± 6.9 |
| Mid-transit (BJD TDB) | 2458293.80743784 | 2458293.8016 ± 0.0054 |

The best-fit mid-transit time is roughly 8.4 minutes earlier than the propagated ephemeris prediction; the reported timing uncertainty is about 7.8 minutes. A single noisy transit at this precision does not establish a significant transit timing variation.

The triangle plot and original light curve display posterior quantiles (e.g. median Rp/R★ = 0.107 with asymmetric intervals). The table uses the final summary values, including the red-noise contribution to the radius-ratio uncertainty. These are different reported statistics, not interchangeable.

## Quality assessment

EXOTIC classified the result as MARGINAL. KTMF is 3.67/5, ΔBIC = 9.86, Δχ² = 18.41, EEBLS SNR = 4.10, and residual scatter = 1.161%. Final geometry sampling comprises 15 pre-transit, 35 in-transit and 22 post-transit points, including six ingress and seven egress points.

The depth is close to the residual scatter. The relatively poor constraints on ingress/egress, the fixed inclination, duration prior, detector limitations and adaptive comparison selection limit the interpretation. This run does not establish a new detection or independent orbital solution. A fit to a known planet is not evidence that the dataset alone can discover one.

## Figure provenance

The repository SVG shows the measured points from the AAVSO export. For each retained row, the plotted values are time relative to the final reported mid-transit time, DIFF / DETREND_2 and ERR / DETREND_2, rounded for display. Error bars are the exported uncertainties transformed by the same baseline factor, not an independent uncertainty estimate or a reconstruction of the internal sampler likelihood. The shaded interval is the fitted duration centered on the final mid-transit time, not a transit-model curve. The original EXOTIC light curve and posterior plots are separate generated artifacts.

## Submission

The portal displayed "Upload Successful" on 2026-12-01. This is evidence of successful upload as reported by the analyst, not independent verification of inclusion in a scientific publication, NASA's public results page or database quality approval.
