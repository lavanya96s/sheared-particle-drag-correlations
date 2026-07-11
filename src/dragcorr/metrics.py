from __future__ import annotations
import numpy as np

def regression_metrics(y_true,y_pred)->dict[str,float]:
    y=np.asarray(y_true,float); p=np.asarray(y_pred,float); e=p-y
    ss_res=float(np.sum(e**2)); ss_tot=float(np.sum((y-y.mean())**2))
    return {"rmse":float(np.sqrt(np.mean(e**2))),"mae":float(np.mean(np.abs(e))),"r2":float(1-ss_res/ss_tot) if ss_tot>0 else float('nan'),"max_abs_relative_error":float(np.max(np.abs(e)/np.maximum(np.abs(y),1e-12)))}
