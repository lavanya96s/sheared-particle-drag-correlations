#!/usr/bin/env python3
import argparse,json,pandas as pd
from dragcorr.model import PowerLawCorrelation
from dragcorr.metrics import regression_metrics
p=argparse.ArgumentParser(); p.add_argument('--data',required=True); p.add_argument('--model',required=True); p.add_argument('--target',default='drag_ratio'); a=p.parse_args()
df=pd.read_csv(a.data); m=PowerLawCorrelation.load(a.model); pred=m.predict(df); print(json.dumps(regression_metrics(df[a.target],pred),indent=2)); print(m.applicability_flags(df)['all_in_range'].value_counts())
