# Proposed research roadmap

This is a plan, not a claim of completed AI research. The current repository is an EXOTIC-based single-observation case study.

## Phase 1: Transparent baseline

- Implement and validate dark calibration and aperture photometry on authorized FITS data.
- Compare fixed and adaptive apertures and alternative comparison-star selection without tuning on the expected transit depth.
- Reproduce classical transit fitting and quantify timing and depth uncertainty.

## Phase 2: Signal and noise

- Compare linear detrending, robust regression and correlated-noise models.
- Use injection-recovery experiments to measure sensitivity at varying depth, cadence, gaps and noise.
- Establish BLS and physically motivated transit fitting as baselines.

## Phase 3: Machine learning

- Assemble an appropriately licensed multi-target dataset; one marginal observation cannot train or evaluate a robust detector.
- Compare a 1D CNN and lightweight Transformer with classical baselines.
- Split by host star/target (and observing campaign when appropriate) to prevent leakage. Use separate validation and test targets.
- Evaluate precision-recall, false positive rate, injection recovery, depth/timing errors and uncertainty calibration.
- Report compute, ablations and failures; avoid claiming superiority without held-out tests.

## Research question

Can an uncertainty-aware time-series model improve transit recovery on noisy ground-based photometry while maintaining calibrated uncertainties and preserving the astrophysical signal?
