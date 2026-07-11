from __future__ import annotations
import pandas as pd

def filter_quality(df:pd.DataFrame,*,max_force_drift:float=0.002,max_gci:float=0.03,max_torque_residual:float=1e-4)->pd.DataFrame:
    needed=['force_drift_fraction','gci_fraction','torque_residual']
    missing=[c for c in needed if c not in df]
    if missing: raise KeyError(f"Missing quality columns: {missing}")
    mask=(df.force_drift_fraction<=max_force_drift)&(df.gci_fraction<=max_gci)&(df.torque_residual<=max_torque_residual)
    return df.loc[mask].copy()
