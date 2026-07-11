# Dataset schema

| Column | Meaning |
|---|---|
| `physical_case_id` | Groups reruns/mesh levels of one physical condition |
| `Re_p` | Declared particle Reynolds number |
| `n_index` | Power-law flow-behaviour index |
| `shear_number` | Declared nondimensional shear measure |
| `confinement` | Particle-to-domain measure, consistently defined |
| `drag_ratio` | Positive target relative to a stated reference |
| `force_drift_fraction` | Final-window force drift |
| `gci_fraction` | Numerical discretisation uncertainty estimate |
| `torque_residual` | Nondimensional torque-free residual |

Every publication must define the exact Reynolds-number and shear-number conventions. Do not merge data generated with incompatible constitutive regularisations without an explicit study.
