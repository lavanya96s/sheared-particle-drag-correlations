# Correlation-development protocol

1. Freeze the CFD dataset and provenance.
2. Remove cases that fail numerical-quality gates; never remove cases merely because they disagree with the desired trend.
3. Define nondimensional variables before inspecting model performance.
4. Plot marginal and interaction trends.
5. Fit the simplest physically plausible baseline.
6. Use grouped cross-validation to prevent leakage among mesh levels and reruns.
7. Inspect residuals versus every input and solver-quality metric.
8. Bootstrap physical groups, not individual rows.
9. Compare against established limiting behaviour.
10. Publish coefficients together with training envelope, uncertainty and failure modes.
