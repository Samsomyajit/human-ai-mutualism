"""Minimal computational replication of Bastani et al. (2025) Table 1.
Uses anonymized public score records, not student conversation text.
"""
from pathlib import Path
import json,hashlib
import numpy as np,pandas as pd
from scipy import linalg,stats
import statsmodels.api as sm
from statsmodels.stats.multitest import multipletests
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parents[1];data=root/'data/learning_replication';out=root/'results/learning_replication';out.mkdir(exist_ok=True,parents=True)
for x in json.loads((data/'manifest.json').read_text()):assert hashlib.sha256((data/x['path']).read_bytes()).hexdigest()==x['sha256']
raw=pd.read_csv(data/'main_regressions/final_data.csv');df=raw.loc[raw.Honors==0].copy();required=['Part2Tot','Part3Tot','GPTBase','GPTTutor','gpa_prev','teacher','Session','Grader','Year','Class'];df=df.dropna(subset=required).reset_index(drop=True)
assert not df.duplicated(['Student ID','Session']).any()
assert df.groupby('Class')[['GPTBase','GPTTutor']].nunique().le(1).all().all()
assert df[['Part2Tot','Part3Tot']].ge(0).all().all() and df[['Part2Tot','Part3Tot']].le(1).all().all()
rows=[];audit=[]
def fit(d,outcome,spec):
 x=pd.concat([pd.Series(1.,index=d.index,name='Intercept'),d[['GPTBase','GPTTutor','gpa_prev']].astype(float),pd.get_dummies(d[['teacher','Session','Grader','Year']].astype(str),drop_first=True,dtype=float)],axis=1)
 # QR-select a full-rank basis; retain original treatment columns for contrasts.
 q,r,piv=linalg.qr(x.to_numpy(),mode='economic',pivoting=True);rank=np.linalg.matrix_rank(x);keep=sorted(piv[:rank]);x=x.iloc[:,keep];assert 'GPTBase' in x and 'GPTTutor' in x
 y=d[outcome].to_numpy();g=d.Class.to_numpy();G=len(np.unique(g));n=len(y);k=x.shape[1]
 model=sm.OLS(y,x).fit(cov_type='cluster',cov_kwds={'groups':g,'use_correction':True},use_t=True)
 # Independent scipy least-squares plus explicit cluster score sandwich.
 X=x.to_numpy();b=linalg.lstsq(X,y,lapack_driver='gelsy')[0];e=y-X@b;bread=linalg.inv(X.T@X);scores=np.stack([X[g==a].T@e[g==a] for a in np.unique(g)]);V=bread@(scores.T@scores)@bread*(G/(G-1))*((n-1)/(n-k))
 assert np.allclose(b,model.params,atol=1e-10);assert np.allclose(V,model.cov_params(),atol=1e-10)
 audit.append({'spec':spec,'outcome':outcome,'n':n,'clusters':G,'rank':k,'coef_max_abs_difference':float(abs(b-model.params).max()),'covariance_max_abs_difference':float(abs(V-model.cov_params().to_numpy()).max())})
 for name,values in [('Base - control',{'GPTBase':1}),('Tutor - control',{'GPTTutor':1}),('Tutor - Base',{'GPTTutor':1,'GPTBase':-1})]:
  c=np.array([values.get(z,0) for z in x.columns]);est=float(c@b);se=float(np.sqrt(c@V@c));crit=stats.t.ppf(.975,G-1);p=2*stats.t.sf(abs(est/se),G-1)
  rows.append({'spec':spec,'outcome':outcome,'contrast':name,'estimate':est,'se':se,'ci_low':est-crit*se,'ci_high':est+crit*se,'p_t':p,'n':n,'clusters':G,'control_mean':float(d.loc[(d.GPTBase==0)&(d.GPTTutor==0),outcome].mean())})
for outcome in ['Part2Tot','Part3Tot']:fit(df,outcome,'ITT')
noncompliance=[('11S',2),('11S',4),('10A',2),('9J',1),('10B',3)];mask=np.array([(a,b) in noncompliance for a,b in zip(df.Class,df.Session)])
for outcome in ['Part2Tot','Part3Tot']:fit(df.loc[~mask].copy(),outcome,'Drop reported noncompliance')
res=pd.DataFrame(rows);res['p_holm_exam']=np.nan
for spec in res.spec.unique():
 ix=(res.spec==spec)&(res.outcome=='Part3Tot');res.loc[ix,'p_holm_exam']=multipletests(res.loc[ix,'p_t'],method='holm')[1]
res.to_csv(out/'contrasts.csv',index=False);(out/'independent_checks.json').write_text(json.dumps(audit,indent=2))
counts={'source_rows':len(raw),'nonhonors_rows_before_complete_cases':int((raw.Honors==0).sum()),'analysis_rows':len(df),'students':df['Student ID'].nunique(),'classes':df.Class.nunique(),'missing_exclusions':int((raw.Honors==0).sum()-len(df)),'noncompliant_rows_removed':int(mask.sum()),'class_counts_by_arm':df.drop_duplicates('Class').groupby('Treatment arm').size().to_dict()};(out/'sample.json').write_text(json.dumps(counts,indent=2))
# Published table is rounded to 3 decimals. All four treatment point estimates and SEs must match that precision.
published={('Part2Tot','Base - control'):(.137,.031),('Part2Tot','Tutor - control'):(.361,.032),('Part3Tot','Base - control'):(-.054,.022),('Part3Tot','Tutor - control'):(-.004,.013)}
for (outcome,contrast),(est,se) in published.items():
 row=res[(res.spec=='ITT')&(res.outcome==outcome)&(res.contrast==contrast)].iloc[0];assert abs(row.estimate-est)<.00051,(outcome,contrast,row.estimate);assert abs(row.se-se)<.00051,(outcome,contrast,row.se)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42,'axes.spines.top':False,'axes.spines.right':False})
fig,axes=plt.subplots(1,2,figsize=(9,3.8),layout='constrained',sharey=True)
colors=['#d48745','#147c80','#234c69'];names=['Base − control','Tutor − control','Tutor − Base']
for ax,outcome,title in zip(axes,['Part2Tot','Part3Tot'],['a  Assisted practice','b  Subsequent unaided exam']):
 sub=res[(res.spec=='ITT')&(res.outcome==outcome)]
 for i,(_,row) in enumerate(sub.iterrows()):
  ax.errorbar(row.estimate*100,2-i,xerr=[[100*(row.estimate-row.ci_low)],[100*(row.ci_high-row.estimate)]],fmt='o',color=colors[i],capsize=4,ms=6)
 ax.axvline(0,color='#89949b',lw=.9,ls='--');ax.set(title=title,xlabel='Score difference (percentage points)',yticks=[2,1,0],yticklabels=names,ylim=(-.6,2.6))
fig.savefig(root/'figures/learning_replication.pdf',bbox_inches='tight');plt.close(fig)
print(json.dumps(counts,indent=2));print(res.to_string(index=False));print('Published Table 1 rounding reproduced; independent OLS and cluster covariance agree.')
