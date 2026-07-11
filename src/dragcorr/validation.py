from __future__ import annotations
import numpy as np, pandas as pd
from sklearn.model_selection import GroupKFold
from .model import PowerLawCorrelation
from .metrics import regression_metrics

def grouped_cross_validate(df:pd.DataFrame,target:str,features:list[str],group_col:str,n_splits:int=5)->pd.DataFrame:
    groups=df[group_col]
    unique=groups.nunique()
    if unique<2: raise ValueError("Need at least two groups")
    splitter=GroupKFold(n_splits=min(n_splits,unique)); rows=[]
    for fold,(tr,te) in enumerate(splitter.split(df,groups=groups),1):
        m=PowerLawCorrelation(features).fit(df.iloc[tr],target); pred=m.predict(df.iloc[te]); rows.append({"fold":fold,"n_train":len(tr),"n_test":len(te),**regression_metrics(df.iloc[te][target],pred)})
    return pd.DataFrame(rows)
