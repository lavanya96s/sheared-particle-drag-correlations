from __future__ import annotations
import numpy as np,pandas as pd
from .model import PowerLawCorrelation

def bootstrap_coefficients(df:pd.DataFrame,target:str,features:list[str],group_col:str,n_boot:int=500,seed:int=42)->pd.DataFrame:
    rng=np.random.default_rng(seed); groups=np.array(df[group_col].unique()); rows=[]
    for b in range(n_boot):
        sampled=rng.choice(groups,size=len(groups),replace=True)
        chunks=[]
        for i,g in enumerate(sampled):
            c=df[df[group_col]==g].copy(); c['_bootstrap_group']=i; chunks.append(c)
        boot=pd.concat(chunks,ignore_index=True); m=PowerLawCorrelation(features).fit(boot,target)
        rows.append({"bootstrap":b,"intercept":m.intercept,**{f"beta_{f}":v for f,v in zip(features,m.coefficients)}})
    return pd.DataFrame(rows)
