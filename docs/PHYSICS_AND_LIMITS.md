# Physics and limitations

A regression coefficient is not a physical law. Exponents depend on the chosen nondimensionalisation and dataset envelope. The model should be checked for:

- positivity and finite limiting behaviour;
- Newtonian consistency near `n=1`;
- quiescent consistency as shear tends to zero;
- confinement sensitivity;
- regularisation sensitivity for strongly shear-thinning cases;
- extrapolation beyond sampled Reynolds number or rheology;
- dependence on the definition of apparent viscosity.

A flexible ML model may be used as a diagnostic benchmark. It should not replace the interpretable correlation unless its added accuracy is material, validated, and accompanied by uncertainty and extrapolation controls.
