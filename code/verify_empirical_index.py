"""Independent standard-library arithmetic audit of the aggregate reanalysis."""
import csv,json,math,hashlib
from pathlib import Path
from collections import defaultdict
root=Path(__file__).resolve().parents[1];d=root/'data/empirical/release_2025_03_27';r=root/'results/empirical';summary=json.loads((r/'summary.json').read_text());checks=[]
def rows(name):
 with (d/name).open(newline='') as f:return list(csv.DictReader(f))
def check(name,value,expected,tol=1e-9):
 assert math.isclose(value,expected,abs_tol=tol,rel_tol=tol),(name,value,expected)
 checks.append({'check':name,'value':value,'reference':expected,'absolute_error':abs(value-expected)})
for i in [1,2]:
 mode={x['interaction_type']:float(x['pct']) for x in rows(f'automation_vs_augmentation_v{i}.csv')}
 au=sum(mode[k] for k in ['learning','task iteration','validation']);at=sum(mode[k] for k in ['directive','feedback loop']);check(f'v{i} conditional augmentation',100*au/(au+at),summary['releases'][str(i)]['augmentation_conditional_pct'])
 task={x['task_name']:float(x['pct']) for x in rows(f'task_pct_v{i}.csv') if x['task_name']!='none'};tot=sum(task.values());top=sorted(task.values(),reverse=True);check(f'v{i} substantive top100',100*sum(top[:100])/tot,summary['releases'][str(i)]['substantive_top100_pct'])
# Independently assign each task to distinct occupation codes, then aggregate dictionary sums.
mapping=defaultdict(set)
for x in rows('onet_task_statements.csv'):mapping[x['Task'].strip().lower()].add(x['O*NET-SOC Code'])
classif={x['task_name']:x for x in rows('automation_vs_augmentation_by_task.csv')};weights={x['task_name']:float(x['pct']) for x in rows('task_pct_v2.csv')};groups=defaultdict(lambda:[0.,0.,0.,0.])
for t,w in weights.items():
 if t not in mapping:continue
 c=classif[t];a=sum(float(c[k]) for k in ['learning','task_iteration','validation']);b=sum(float(c[k]) for k in ['directive','feedback_loop']);f=float(c['filtered']);checkname=None
 assert abs(a+b+f-1)<1e-9
 for code in mapping[t]:
  z=groups[code[:2]];share=w/len(mapping[t]);z[0]+=share;z[1]+=share*a;z[2]+=share*b;z[3]+=share*f
with (r/'occupation_summary.csv').open() as f:out={x['major']:x for x in csv.DictReader(f)}
for code,(w,a,b,f) in groups.items():
 check(f'{code} classified augmentation',100*a/(a+b),float(out[code]['classified_aug_pct']))
 check(f'{code} allocation conservation',w,a+b+f)
check('mapped use weight',sum(z[0] for z in groups.values()),summary['occupation_analysis']['mapped_mass_pct'])
# Report explicit disagreement with the broad public narrative, rather than claiming a full replication.
contrasts=[{'major':code,'category':out[code]['category'],'classified_aug_pct':float(out[code]['classified_aug_pct'])} for code in groups if float(out[code]['use_share_pct'])>=.5 and float(out[code]['classified_aug_pct'])<50]
report={'passed':True,'checks':checks,'groups_with_conditional_augmentation_below_half':contrasts,'note':'Archived CSVs do not reproduce a universal augmentation-majority statement across major groups. Sampling uncertainty and the published-text discrepancy are unresolved; do not infer population significance.'}
(r/'independent_verification.json').write_text(json.dumps(report,indent=2));print('Passed',len(checks),'independent arithmetic/conservation checks');print(json.dumps(contrasts,indent=2))
