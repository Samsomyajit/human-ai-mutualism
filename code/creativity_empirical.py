"""Processed-data replication; crossed-cluster rating sensitivity and lexical randomization check."""
from pathlib import Path
import pandas as pd,numpy as np,json,hashlib
import statsmodels.api as sm
from statsmodels.stats.sandwich_covariance import cov_cluster_2groups
from statsmodels.stats.multitest import multipletests
from scipy import stats
from sklearn.feature_extraction.text import TfidfVectorizer
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parents[1];d=p/'data/creativity';out=p/'results/creativity';out.mkdir(exist_ok=True)
for m in json.loads((d/'manifest.json').read_text()):assert hashlib.sha256((d/m['file']).read_bytes()).hexdigest()==m['sha256']
f=d/'original/GenAI_creativity_scripts/already_processed_data';w=pd.read_stata(f/'creators.dta',convert_categoricals=False);w=w[w.human_admitted==0].copy();e0=pd.read_stata(f/'evaluators_stories.dta',convert_categoricals=False)
e=e0.merge(w[['story_id','condition','writer_topic']],on='story_id',validate='many_to_one',how='inner');assert len(w)==293 and len(e)==3519 and e.eval_id.nunique()==600 and e.story_id.nunique()==293
rows=[];verification=[]
for outcome in ['eval_novel_index','eval_useful_index']:
 X=np.column_stack([np.ones(len(e)),e.condition==2,e.condition==3]).astype(float);y=e[outcome].to_numpy();fit=sm.OLS(y,X).fit();b=np.linalg.lstsq(X,y,rcond=None)[0];assert np.allclose(b,fit.params,atol=1e-12)
 gc=pd.factorize(e.eval_id)[0];gs=pd.factorize(e.story_id)[0]
 Vsingle=fit.get_robustcov_results(cov_type='cluster',groups=gc,use_correction=True).cov_params();Vdouble,_,_=cov_cluster_2groups(fit,gc,gs)
 # Independent inclusion-exclusion sandwich for the crossed clusters.
 resid=y-X@b;bread=np.linalg.inv(X.T@X)
 def cov(groups):
  groups=pd.factorize(groups)[0];G=len(np.unique(groups));scores=np.array([X[groups==i].T@resid[groups==i] for i in range(G)]);return bread@(scores.T@scores)@bread*(G/(G-1))*((len(y)-1)/(len(y)-X.shape[1]))
 Vind=cov(gc)+cov(gs)-cov(pd.Series(list(zip(gc,gs))))
 assert np.allclose(Vind,Vdouble,atol=1e-11);verification.append(float(abs(Vind-Vdouble).max()))
 for method,V,df in [('Original evaluator cluster',Vsingle,599),('Crossed evaluator/story',Vdouble,292)]:
  for k in [1,2]:
   se=np.sqrt(V[k,k]);crit=stats.t.ppf(.975,df);rows.append(dict(outcome=outcome,method=method,contrast=f'{[1,5][k-1]} ideas vs control',estimate=b[k],se=se,lo=b[k]-crit*se,hi=b[k]+crit*se,p=2*stats.t.sf(abs(b[k]/se),df)))
res=pd.DataFrame(rows)
for method in res.method.unique():
 ix=res.method==method;res.loc[ix,'holm_p']=multipletests(res.loc[ix,'p'],method='holm')[1]
res.to_csv(out/'rating_contrasts.csv',index=False)
# Original HC1 specification reproduced on author-supplied semantic outcomes.
sim=[]
for outcome in ['sim_cstories','sim_idea']:
 X=np.column_stack([np.ones(len(w)),w.condition==2,w.condition==3]).astype(float);fit=sm.OLS(w[outcome],X).fit(cov_type='HC1')
 for k in [1,2]:sim.append(dict(outcome=outcome,contrast=f'{[1,5][k-1]} ideas vs control',estimate=fit.params.iloc[k],source_HC1_se=fit.bse.iloc[k]))
pd.DataFrame(sim).to_csv(out/'source_similarity_reanalysis.csv',index=False)
# A different, explicitly lexical metric; no calls to embedding services.
vec=TfidfVectorizer(stop_words='english',ngram_range=(1,2),min_df=2,norm='l2');F=vec.fit_transform(w.writer_story);K=(F@F.T).toarray();labels=w.condition.to_numpy();topics=w.writer_topic.to_numpy();idx=[np.where(topics==x)[0] for x in np.unique(topics)];weights=np.array([len(i)/len(w) for i in idx])
def score(lab):
 ans=[]
 for cond in [1,2,3]:
  vals=[]
  for ids in idx:
   use=ids[lab[ids]==cond];mat=K[np.ix_(use,use)];vals.append((mat.sum()-np.trace(mat))/(len(use)*(len(use)-1)))
  ans.append(np.dot(weights,vals))
 return np.array(ans)
obs=score(labels);rng=np.random.default_rng(20261208);diffs=[]
for rep in range(4999):
 lab=labels.copy()
 for ids in idx:lab[ids]=rng.permutation(lab[ids])
 q=score(lab);diffs.append(q[1:]-q[0])
diffs=np.array(diffs);contrast=obs[1:]-obs[0];pval=(1+(abs(diffs)>=abs(contrast)).sum(0))/(len(diffs)+1);padj=multipletests(pval,method='holm')[1]
lex={'metric':'TF-IDF unigram/bigram cosine; topic-weighted mean within-condition distinct-story pair similarity','seed':20261208,'permutations':4999,'vocabulary_size':len(vec.vocabulary_),'condition_means':obs.tolist(),'contrasts':contrast.tolist(),'two_sided_permutation_p':pval.tolist(),'holm_p':padj.tolist()};(out/'lexical_sensitivity.json').write_text(json.dumps(lex,indent=2))
# Descriptive beliefs, de-duplicated evaluator unit.
cols=['eval_val_eth_idea','eval_val_eth_story','eval_val_paycontent'];assert e0.groupby('eval_id')[cols].nunique().eq(1).all().all();a=e0.drop_duplicates('eval_id');diff=a.eval_val_eth_idea-a.eval_val_eth_story;se=diff.std(ddof=1)/np.sqrt(len(diff));per={'n':len(a),'idea_mean':a.eval_val_eth_idea.mean(),'undisclosed_entire_story_mean':a.eval_val_eth_story.mean(),'compensation_mean':a.eval_val_paycontent.mean(),'paired_difference':diff.mean(),'paired_95_interval':[diff.mean()-stats.t.ppf(.975,599)*se,diff.mean()+stats.t.ppf(.975,599)*se],'observed_scale':[1,9]};(out/'perceptions.json').write_text(json.dumps(per,indent=2))
(out/'checks.json').write_text(json.dumps({'writers':len(w),'evaluations':len(e),'evaluators':e.eval_id.nunique(),'condition_counts':w.condition.value_counts().sort_index().to_dict(),'max_crossed_covariance_difference':max(verification),'mirror_matches_dryad_sha256':True},indent=2))
print(res.round(5).to_string(index=False));print(pd.DataFrame(sim).round(5).to_string(index=False));print(json.dumps(lex,indent=2));print(json.dumps(per,indent=2))
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42,'axes.spines.top':False,'axes.spines.right':False})
fig,ax=plt.subplots(1,2,figsize=(10,4),layout='constrained')
for a,outcome,title in zip(ax,['eval_novel_index','eval_useful_index'],['a  Rated novelty','b  Rated usefulness']):
 ss=res[(res.method=='Crossed evaluator/story')&(res.outcome==outcome)]
 for i,(_,r) in enumerate(ss.iterrows()):a.errorbar(r.estimate,i,xerr=[[r.estimate-r.lo],[r.hi-r.estimate]],fmt='o',color=['#3a8098','#ba8254'][i],capsize=4,ms=7)
 a.axvline(0,color='#adb9be',ls='--');a.set(yticks=[0,1],yticklabels=['One AI idea','Five AI ideas'],ylim=(-.6,1.6),xlabel='Rating difference from human-only control',title=title)
fig.savefig(p/'figures/creativity_evidence.pdf',bbox_inches='tight');fig.savefig(p/'figures/creativity_evidence.png',dpi=180,bbox_inches='tight');plt.close(fig)
