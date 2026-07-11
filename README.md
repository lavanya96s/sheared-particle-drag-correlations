# Sheared-Particle Drag Correlations

A reproducible scientific Python project for transforming validated CFD data into interpretable engineering correlations. It focuses on drag and settling of a spherical particle in sheared power-law fluids and demonstrates physics-based feature design, constrained regression, grouped cross-validation, uncertainty reporting, and applicability-domain checks.

## Portfolio value

This repository shows the complete bridge from CFD to engineering prediction:

1. ingest simulation metadata and quality metrics;
2. reject numerically unreliable cases;
3. calculate nondimensional variables consistently;
4. fit an interpretable baseline correlation;
5. compare against a flexible surrogate without replacing physics;
6. validate by grouped splits that prevent mesh/rerun leakage;
7. publish coefficients, uncertainty and limits of use.

## Data schema

Required columns are documented in `data/SCHEMA.md`. A synthetic example is included. Replace it only with data you are authorised to publish.

## Model form

The default multiplicative model is

\[
Y = \exp(eta_0) Re_p^{eta_1} n^{eta_2}(1+S)^{eta_3}(1+\delta)^{eta_4},
\]

where `Y` may be a drag correction or settling-velocity ratio, `S` is a nondimensional shear measure, and `delta` is a confinement measure. Log-linear fitting makes coefficients interpretable while retaining positivity.

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .[dev]
pytest -q
python scripts/train_correlation.py --data data/example_synthetic.csv --target drag_ratio --out results/model.json
python scripts/evaluate_model.py --data data/example_synthetic.csv --model results/model.json
```

## Scientific safeguards

- Group splits use `physical_case_id`, keeping mesh levels and reruns together.
- Quality filters are applied before fitting.
- Predictions outside the training envelope are flagged.
- Percentage errors are not used near zero targets.
- Coefficients are reported with bootstrap intervals.
- Correlation complexity is limited deliberately.

## Intended use

The package is an educational/research workflow, not a universal drag law. Any published coefficient set must be tied to the constitutive model, Reynolds-number definition, shear definition, confinement, numerical uncertainty and validation data.
