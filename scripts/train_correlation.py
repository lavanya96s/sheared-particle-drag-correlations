#!/usr/bin/env python3
import argparse,json
from pathlib import Path
import pandas as pd
from dragcorr.model import PowerLawCorrelation
from dragcorr.quality import filter_quality
from dragcorr.validation import grouped_cross_validate
p=argparse.ArgumentParser(); p.add_argument('--data',required=True); p.add_argument('--target',required=True); p.add_argument('--out',required=True); a=p.parse_args()
df=filter_quality(pd.read_csv(a.data)); features=['Re_p','n_index','shear_number','confinement']
cv=grouped_cross_validate(df,a.target,features,'physical_case_id'); model=PowerLawCorrelation(features).fit(df,a.target)
out=Path(a.out); out.parent.mkdir(parents=True,exist_ok=True); model.save(out); cv.to_csv(out.with_name(out.stem+'_cv.csv'),index=False)
print(json.dumps({'n_quality_cases':len(df),'cv_mean':cv.mean(numeric_only=True).to_dict()},indent=2))
