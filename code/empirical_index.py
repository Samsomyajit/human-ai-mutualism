"""Secondary analysis of pinned official Anthropic Economic Index aggregates.
No raw conversation sampling errors are inferred from aggregate percentages.
Run offline: python code/empirical_index.py
"""
from pathlib import Path
import json,hashlib
import numpy as np,pandas as pd
from scipy.stats import spearmanr
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.path import Path as MPath
from matplotlib.patches import PathPatch,Rectangle
ROOT=Path(__file__).resolve().parents[1];DATA=ROOT/'data/empirical';R=ROOT/'results/empirical';F=ROOT/'figures';R.mkdir(exist_ok=True)
for row in json.loads((DATA/'manifest.json').read_text()):
 assert hashlib.sha256((DATA/row['path']).read_bytes()).hexdigest()==row['sha256'],row['path']
D=DATA/'release_2025_03_27'; modes=['directive','feedback_loop','learning','task_iteration','validation'];auto=['directive','feedback_loop'];aug=['learning','task_iteration','validation']
summ={'scope':'Historical Claude.ai aggregates, Feb and Mar 2025 releases. Provider-selected observations, not workforce estimates.','releases':{}}
v=[]
for i in [1,2]:
 t=pd.read_csv(D/f'task_pct_v{i}.csv').set_index('task_name')['pct'];assert t.index.is_unique and (t>=0).all();assert np.isclose(t.sum(),100);v.append(t/100)
 m=pd.read_csv(D/f'automation_vs_augmentation_v{i}.csv').set_index('interaction_type')['pct'];m.index=m.index.str.replace(' ','_');valid=m[modes].sum();a=m[aug].sum();b=m[auto].sum();s=np.sort(t.values/100)[::-1]
 summ['releases'][str(i)]={'tasks_in_table':len(t),'raw_interaction_table_sum':float(m.sum()),'unaccounted_to_100':float(100-m.sum()),'none':float(m['none']),'five_class_denominator':float(valid),'augmentation_conditional_pct':float(100*a/valid),'automation_conditional_pct':float(100*b/valid),'top10_pct':float(100*s[:10].sum()),'top100_pct':float(100*s[:100].sum()),'effective_tasks_inverse_hhi':float(1/(s@s))}
 pd.DataFrame({'interaction':m.index,'raw_pct':m.values}).to_csv(R/f'global_modes_v{i}.csv',index=False)
# Primary concentration/rank analysis excludes the non-task label 'none'.
substantive=[t.drop(index='none',errors='ignore') for t in v]
substantive=[t/t.sum() for t in substantive]
for i,t in enumerate(substantive,1):
 q=np.sort(t.values)[::-1]
 summ['releases'][str(i)]['substantive_tasks']=len(t)
 summ['releases'][str(i)]['substantive_top10_pct']=float(100*q[:10].sum())
 summ['releases'][str(i)]['substantive_top100_pct']=float(100*q[:100].sum())
 summ['releases'][str(i)]['substantive_effective_tasks']=float(1/(q@q))
joint=pd.concat(substantive,axis=1,keys=['v1','v2']).fillna(0);common=joint[(joint.v1>0)&(joint.v2>0)];common_norm=common/common.sum()
summ['comparison']={'union_tasks':len(joint),'common_tasks':len(common),'common_mass_v1_pct':float(common.v1.sum()*100),'common_mass_v2_pct':float(common.v2.sum()*100),'spearman_common':float(spearmanr(common.v1,common.v2).statistic),'total_variation_union':float(abs(joint.v1-joint.v2).sum()/2),'total_variation_common_renormalized':float(abs(common_norm.v1-common_norm.v2).sum()/2),'top100_overlap':len(set(substantive[0].nlargest(100).index)&set(substantive[1].nlargest(100).index))}
joint.to_csv(R/'task_release_comparison.csv')
# Occupation allocation: split a task's use weight equally across its unique SOC occupations.
mapdf=pd.read_csv(D/'onet_task_statements.csv');mapdf['task_name']=mapdf.Task.str.lower().str.strip();mapdf=mapdf[['task_name','O*NET-SOC Code','Title']].drop_duplicates();mapdf['n_occ']=mapdf.groupby('task_name')['O*NET-SOC Code'].transform('nunique');mapdf['major']=mapdf['O*NET-SOC Code'].str[:2]
soc=pd.read_csv(D/'SOC_Structure.csv').dropna(subset=['Major Group']);names=dict(zip(soc['Major Group'].str[:2],soc['SOC or O*NET-SOC 2019 Title']))
bytask=pd.read_csv(D/'automation_vs_augmentation_by_task.csv');assert bytask.task_name.is_unique;assert np.allclose(bytask[modes+['filtered']].sum(axis=1),1);assert bytask[modes+['filtered']].ge(0).all().all()
cat_releases=[]
for i,t in enumerate(v,1):
 frame=t.rename('weight').reset_index().merge(mapdf,on='task_name',how='left',validate='one_to_many');missing=frame.loc[frame.n_occ.isna(),'weight'].sum();frame=frame.dropna(subset=['n_occ']).copy();frame['weight']=frame.weight/frame.n_occ
 assert np.isclose(frame.weight.sum()+missing,1)
 cat=frame.groupby('major').weight.sum();cat_releases.append(cat)
 summ['releases'][str(i)]['unmapped_task_mass_pct']=float(missing*100)
 if i==2:joined=frame.merge(bytask,on='task_name',how='left',validate='many_to_one');assert joined[modes+['filtered']].notna().all().all()
# Do not force task-conditioned aggregates to match release-wide classification totals: their bases differ.
for m in modes+['filtered']:joined['w_'+m]=joined.weight*joined[m]
agg=joined.groupby('major')[['weight']+['w_'+m for m in modes+['filtered']]].sum();agg['category']=agg.index.map(names)
agg['auto']=agg[['w_'+x for x in auto]].sum(axis=1);agg['aug']=agg[['w_'+x for x in aug]].sum(axis=1);agg['unclassified']=agg.w_filtered
agg['classified_aug_pct']=100*agg.aug/(agg.aug+agg.auto)
agg['aug_lower_pct']=100*agg.aug/agg.weight;agg['aug_upper_pct']=100*(agg.aug+agg.unclassified)/agg.weight
agg['use_share_pct']=100*agg.weight/agg.weight.sum()
# Descriptive benchmark imported by provider from BLS; this is not independently acquired BLS microdata.
bls=pd.read_csv(DATA/'release_2025_02_10/bls_employment_may_2023.csv').set_index('SOC or O*NET-SOC 2019 Title').bls_distribution
agg['bls_employment']=agg.category.map(bls);assert agg.bls_employment.notna().all();agg['bls_share_pct']=100*agg.bls_employment/agg.bls_employment.sum();agg['representation_ratio']=agg.use_share_pct/agg.bls_share_pct
agg.sort_values('use_share_pct',ascending=False).to_csv(R/'occupation_summary.csv')
# Mapping sensitivity: split a task equally across major groups, rather than occupations.
mapgroup=mapdf[['task_name','major']].drop_duplicates();mapgroup['n_major']=mapgroup.groupby('task_name').major.transform('nunique')
alt=v[1].rename('weight').reset_index().merge(mapgroup,on='task_name',how='inner');alt['weight']=alt.weight/alt.n_major;alt=alt.merge(bytask,on='task_name',validate='many_to_one');alt['augw']=alt.weight*alt[aug].sum(axis=1);alt['autow']=alt.weight*alt[auto].sum(axis=1);alt=alt.groupby('major')[['weight','augw','autow']].sum();alt['alt_aug_pct']=100*alt.augw/(alt.augw+alt.autow);alt['alt_share_pct']=100*alt.weight/alt.weight.sum();sensitivity=agg[['category','use_share_pct','classified_aug_pct']].join(alt[['alt_aug_pct','alt_share_pct']]);sensitivity.to_csv(R/'mapping_sensitivity.csv')
major=agg[agg.use_share_pct>=.5].copy();summ['occupation_analysis']={'mapped_mass_pct':float(100*agg.weight.sum()),'major_groups':len(agg),'groups_at_least_half_percent':len(major),'min_conditional_augmentation_pct':float(major.classified_aug_pct.min()),'max_conditional_augmentation_pct':float(major.classified_aug_pct.max()),'min_group':major.classified_aug_pct.idxmin(),'max_group':major.classified_aug_pct.idxmax(),'robust_aug_majority_groups':major[major.aug_lower_pct>50].category.tolist(),'task_weighted_classification_filtered_pct':float(100*agg.unclassified.sum()/agg.weight.sum()),'max_mapping_aug_shift_pp':float(abs(sensitivity.classified_aug_pct-sensitivity.alt_aug_pct).max()),'max_mapping_share_shift_pp':float(abs(sensitivity.use_share_pct-sensitivity.alt_share_pct).max())}
# Independent matrix aggregation check for all category weights/modes.
codes=sorted(agg.index);weights=joined.weight.to_numpy();indicator=np.column_stack([(joined.major==c).to_numpy(float) for c in codes]);assert np.allclose(indicator.T@weights,agg.loc[codes,'weight']);assert np.allclose(indicator.T@(weights*joined[aug].sum(axis=1).to_numpy()),agg.loc[codes,'aug'])
# Global five-class normalization robustness to arbitrary relabeling, conditional on classified mass.
summ['classification_robustness']={str(i):{'max_adversarial_aug_to_auto_reclassification_pp_for_majority':summ['releases'][str(i)]['augmentation_conditional_pct']-50} for i in [1,2]}
(R/'summary.json').write_text(json.dumps(summ,indent=2));print(json.dumps(summ,indent=2))
# Publication figures: same palette as the paper, all geometry calculated from the data.
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.titlesize':11,'axes.labelsize':9,'pdf.fonttype':42,'axes.spines.top':False,'axes.spines.right':False})
teal='#147c80';orange='#d48745';navy='#234c69';gray='#cbd1d5'
fig,axs=plt.subplots(1,2,figsize=(10,3.4),layout='constrained')
for i in [1,2]:
 a=summ['releases'][str(i)]['augmentation_conditional_pct'];axs[0].barh(i,a,color=teal);axs[0].barh(i,100-a,left=a,color=orange);axs[0].text(a/2,i,f'{a:.1f}%',ha='center',va='center',color='white');axs[0].text(a+(100-a)/2,i,f'{100-a:.1f}%',ha='center',va='center',color='white')
axs[0].set(yticks=[1,2],yticklabels=['Feb 2025 release','Mar 2025 release'],xlabel='Share of five classified interaction modes (%)',xlim=(0,100),title='a  Classified interaction mix');axs[0].legend(handles=[Rectangle((0,0),1,1,color=teal,label='Augmentation'),Rectangle((0,0),1,1,color=orange,label='Automation')],loc='upper center',bbox_to_anchor=(.5,-.24),ncol=2,frameon=False)
for i,col in zip([0,1],[navy,orange]):
 q=np.sort(substantive[i].values)[::-1];axs[1].plot(np.arange(1,len(q)+1),100*np.cumsum(q),color=col,label=['Feb release','Mar release'][i])
axs[1].set(xscale='log',xlabel='Number of most-used substantive tasks',ylabel='Cumulative task-use share (%)',title='b  Task-use concentration',ylim=(0,100));axs[1].legend(frameon=False)
fig.savefig(F/'empirical_task_patterns.pdf',bbox_inches='tight');plt.close(fig)
# Missing-classification sensitivity intervals, not sampling confidence intervals.
q=major.sort_values('classified_aug_pct');fig,ax=plt.subplots(figsize=(9,5.5),layout='constrained');y=np.arange(len(q));ax.hlines(y,q.aug_lower_pct,q.aug_upper_pct,color=gray,lw=6);ax.scatter(q.classified_aug_pct,y,color=teal,s=30,zorder=3);ax.axvline(50,color=orange,ls='--',lw=1);ax.set(yticks=y,yticklabels=q.category.str.replace(' Occupations','',regex=False),xlabel='Augmentation share (%)',xlim=(0,100),title='Classification sensitivity by occupational group');ax.text(.01,-.13,'Dots: classified share. Bars: all filtered cases assigned to automation or augmentation.\nBars are identification ranges, not sampling confidence intervals.',transform=ax.transAxes,fontsize=8);fig.savefig(F/'empirical_classification_bounds.pdf',bbox_inches='tight');plt.close(fig)
# Observed bipartite flow between occupational categories and interaction classes.
q=agg.sort_values('weight',ascending=False);big=q[q.use_share_pct>=3].copy();small=q[q.use_share_pct<3];flow=big[['aug','auto','unclassified']].copy();flow.loc['other']=small[['aug','auto','unclassified']].sum();labels={k:names[k].replace(' Occupations','') for k in big.index};labels['other']='Other occupational groups';flow=flow/flow.values.sum()
fig,ax=plt.subplots(figsize=(9,7.5));fig.subplots_adjust(left=.02,right=.98,top=.94,bottom=.06);ax.set(xlim=(-.64,1.43),ylim=(-.03,1.05));ax.axis('off');gap=.018;scale=1-gap*(len(flow)-1);src={};y=1
for k,row in flow.iterrows():
 h=row.sum()*scale;src[k]=[y-h,y];y-=h+gap
colsum=flow.sum();target={};y=1
for k in ['aug','auto','unclassified']:
 h=colsum[k]*scale;target[k]=[y-h,y];y-=h+(1-scale)/2
colors={'aug':teal,'auto':orange,'unclassified':gray};cursor={k:v[1] for k,v in target.items()}
for k,row in flow.iterrows():
 top=src[k][1]
 for mode in ['aug','auto','unclassified']:
  h=row[mode]*scale;start_top=top;start_bottom=top-h;end_top=cursor[mode];end_bottom=end_top-h;top-=h;cursor[mode]-=h
  verts=[(.02,start_top),(.40,start_top),(.60,end_top),(.98,end_top),(.98,end_bottom),(.60,end_bottom),(.40,start_bottom),(.02,start_bottom),(.02,start_top)]
  path=MPath(verts,[MPath.MOVETO,MPath.CURVE4,MPath.CURVE4,MPath.CURVE4,MPath.LINETO,MPath.CURVE4,MPath.CURVE4,MPath.CURVE4,MPath.CLOSEPOLY]);ax.add_patch(PathPatch(path,facecolor=colors[mode],edgecolor='white',lw=.15,alpha=.52))
 lo,hi=src[k];ax.add_patch(Rectangle((0,lo),.02,hi-lo,facecolor=navy));label=labels[k].replace('Educational Instruction and Library','Education & library').replace('Arts, Design, Entertainment, Sports, and Media','Arts, media & design').replace('Business and Financial Operations','Business & finance').replace('Healthcare Practitioners and Technical','Healthcare practitioners').replace('Office and Administrative Support','Office & administration').replace('Life, Physical, and Social Science','Life, physical & social science').replace('Community and Social Service','Community & social service')
 label={'15':'Computer & mathematics','25':'Education & libraries','27':'Arts & media','43':'Office & administration','19':'Life, physical & social science','13':'Business & finance','17':'Architecture & engineering','29':'Healthcare practitioners','11':'Management','other':'Other groups'}.get(k,label)
 ax.text(-.025,(lo+hi)/2,f'{label}  {100*row.sum():.1f}%',ha='right',va='center',fontsize=10.5)
for mode,name in [('aug','Augmentation'),('auto','Automation'),('unclassified','Filtered')]:
 lo,hi=target[mode];ax.add_patch(Rectangle((.98,lo),.02,hi-lo,facecolor=colors[mode]));ax.text(1.025,(lo+hi)/2,f'{name}\n{100*colsum[mode]:.1f}%',va='center',fontsize=11,color=navy)
ax.text(0,1.025,'Occupational groups',weight='bold',ha='right',fontsize=10);ax.text(1,1.025,'Interaction mode',weight='bold',ha='left',fontsize=10);fig.text(.5,.025,'Observed aggregate flow · March 2025 release · Width ∝ mapped task-use weight · Not a production or provider-dependence network',ha='center',fontsize=8,color=navy);fig.savefig(F/'empirical_usage_network.pdf',bbox_inches='tight');plt.close(fig)
print('\nTOP OCCUPATIONAL GROUPS\n',agg.sort_values('use_share_pct',ascending=False)[['category','use_share_pct','classified_aug_pct','aug_lower_pct','aug_upper_pct','representation_ratio']].head(12).to_string())
