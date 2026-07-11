import pandas as pd, numpy as np
from dragcorr.model import PowerLawCorrelation

def test_exact_recovery():
 df=pd.DataFrame({'Re_p':[0.1,0.2,0.4,0.8],'n_index':[0.5,0.6,0.8,1.0],'shear_number':[0,1,2,3],'confinement':[0.05]*4})
 df['y']=2*df.Re_p**0.3*df.n_index**-0.2*(1+df.shear_number)**0.1*(1+df.confinement)**0.4
 m=PowerLawCorrelation(['Re_p','n_index','shear_number','confinement']).fit(df,'y')
 assert np.allclose(m.predict(df),df.y)
