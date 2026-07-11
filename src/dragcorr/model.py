from __future__ import annotations
from dataclasses import dataclass,asdict
import json
from pathlib import Path
import numpy as np
import pandas as pd

@dataclass
class PowerLawCorrelation:
    features:list[str]
    intercept:float|None=None
    coefficients:list[float]|None=None
    bounds:dict[str,tuple[float,float]]|None=None

    def _design(self,df:pd.DataFrame)->np.ndarray:
        cols=[]
        for f in self.features:
            x=df[f].to_numpy(float)
            if f in {"shear_number","confinement"}: x=1.0+x
            if np.any(x<=0): raise ValueError(f"Feature {f} must be positive after transform")
            cols.append(np.log(x))
        return np.column_stack(cols)

    def fit(self,df:pd.DataFrame,target:str)->"PowerLawCorrelation":
        y=df[target].to_numpy(float)
        if np.any(y<=0): raise ValueError("Target must be positive for log-linear correlation")
        X=np.column_stack([np.ones(len(df)),self._design(df)])
        beta,*_=np.linalg.lstsq(X,np.log(y),rcond=None)
        self.intercept=float(beta[0]); self.coefficients=[float(v) for v in beta[1:]]
        self.bounds={f:(float(df[f].min()),float(df[f].max())) for f in self.features}
        return self

    def predict(self,df:pd.DataFrame)->np.ndarray:
        if self.intercept is None or self.coefficients is None: raise RuntimeError("Model is not fitted")
        return np.exp(self.intercept+self._design(df)@np.asarray(self.coefficients))

    def applicability_flags(self,df:pd.DataFrame)->pd.DataFrame:
        if self.bounds is None: raise RuntimeError("Model is not fitted")
        out=pd.DataFrame(index=df.index)
        for f,(lo,hi) in self.bounds.items(): out[f"{f}_in_range"]=(df[f]>=lo)&(df[f]<=hi)
        out['all_in_range']=out.all(axis=1); return out

    def save(self,path:str|Path)->None: Path(path).write_text(json.dumps(asdict(self),indent=2))
    @classmethod
    def load(cls,path:str|Path)->"PowerLawCorrelation": return cls(**json.loads(Path(path).read_text()))
