import pandas as pd
from dragcorr.quality import filter_quality

def test_filter():
 df=pd.DataFrame({'force_drift_fraction':[.001,.1],'gci_fraction':[.01,.01],'torque_residual':[1e-5,1e-5]})
 assert len(filter_quality(df))==1
