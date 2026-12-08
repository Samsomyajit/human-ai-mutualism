"""Fetch public aggregate productivity for descriptive verification only."""
from pathlib import Path
import io,json,requests
import pandas as pd,numpy as np,matplotlib.pyplot as plt
root=Path(__file__).resolve().parents[1]
url='https://fred.stlouisfed.org/graph/fredgraph.csv?id=OPHNFB'
r=requests.get(url,timeout=30);r.raise_for_status();(root/'results/OPHNFB_fred.csv').write_bytes(r.content)
d=pd.read_csv(io.BytesIO(r.content),parse_dates=['observation_date']).rename(columns={'observation_date':'date','OPHNFB':'index'}).dropna()
d['yoy_percent']=100*(d['index']/d['index'].shift(4)-1)
periods={'2017-2019':('2017-01-01','2019-12-31'),'2023-2025':('2023-01-01','2025-12-31')}
res={}
for name,(a,b) in periods.items():
 q=d[(d.date>=a)&(d.date<=b)];res[name]={'quarters':len(q),'mean_yoy_percent':float(q.yoy_percent.mean()),'median_yoy_percent':float(q.yoy_percent.median())}
res['source']=url;res['series']='OPHNFB';res['latest_observation']=str(d.date.max().date());res['interpretation']='descriptive national productivity; no AI causal identification'
(root/'results/empirical_fred_summary.json').write_text(json.dumps(res,indent=2))
fig,ax=plt.subplots(figsize=(8.5,3.5),layout='constrained');ax.plot(d.date,d.yoy_percent,color='#147b82',lw=1.5);ax.axhline(0,color='#677780',lw=.7);ax.axvspan(pd.Timestamp('2017-01-01'),pd.Timestamp('2019-12-31'),color='#216a80',alpha=.08);ax.axvspan(pd.Timestamp('2023-01-01'),pd.Timestamp('2025-12-31'),color='#dc8b49',alpha=.1);ax.set(xlim=(pd.Timestamp('2015-01-01'),d.date.max()),ylabel='Four-quarter change (%)',xlabel='Quarter',title='US nonfarm business labor productivity (FRED OPHNFB)');ax.spines[['top','right']].set_visible(False);fig.savefig(root/'figures/empirical_productivity.pdf',bbox_inches='tight')
print(json.dumps(res,indent=2))
