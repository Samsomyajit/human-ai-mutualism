"""Illustrative joint deployment decision. All coefficients are hypothetical.
Figure contract: conditional decisions connect budget, allocation and sharing.
Quantitative grid, Python, 7.2 x 5.4 inches, vector PDF/SVG plus PNG.
No sampling uncertainty: curves are deterministic scenario sensitivity.
"""
from pathlib import Path
import json,itertools,math
import numpy as np
from scipy.optimize import minimize,linprog
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parents[1];out=root/'results/worked_decision';out.mkdir(parents=True,exist_ok=True)
(root/'figures').mkdir(exist_ok=True)
r=np.array([.6,1.,.4,1.2,1.8,-.1]);C=np.diag([2.,2.,1.,2.,2.,1.]);C[1,3]=C[3,1]=-.3
# x=(foundation, domain, verification, hybrid, autonomous, fallback task capacity)
u=np.array([0,0,0,0,1,-1.]);Q=C+np.outer(u,u)
assert np.linalg.eigvalsh(Q).min()>0
Aeq=np.array([[1,1,1,0,0,0.]])
def solve(floor=.6):
 ratio=floor/(1-floor)
 A=np.array([[0,0,0,1,1,0],[0,0,-2,0,0,1],[0,0,0,0,-1,1],[0,0,0,.5,1,1],[0,0,0,.5,1+.4*ratio,0.]])
 b=np.array([1,0,0,1,1-.1*ratio])
 f=lambda x: .5*x@Q@x-r@x
 jac=lambda x:Q@x-r
 opt=minimize(f,[.3,.4,.3,.3,.2,.1],jac=jac,bounds=[(0,1)]*6,constraints=[{'type':'eq','fun':lambda x:Aeq@x-1,'jac':lambda x:Aeq},{'type':'ineq','fun':lambda x:b-A@x,'jac':lambda x:-A}],method='SLSQP',options={'ftol':1e-13,'maxiter':2000})
 assert opt.success,opt.message
 x=opt.x;grad=r-Q@x
 lp=linprog(-grad,A_ub=A,b_ub=b,A_eq=Aeq,b_eq=[1],bounds=[(0,1)]*6,method='highs');assert lp.success
 gap=float(grad@(lp.x-x));assert gap<1e-6
 assert (A@x-b).max()<1e-8
 # Independent active-set KKT linear solve with constraints fixed at the optimum.
 active=np.where(abs(A@x-b)<1e-7)[0];Z=np.vstack([Aeq,A[active]]);rhs=np.r_[1,b[active]]
 kkt=np.block([[Q,Z.T],[Z,np.zeros((len(Z),len(Z)))]])
 exact=np.linalg.solve(kkt,np.r_[r,rhs])[:6];assert np.max(abs(exact-x))<1e-6
 h,a,f=x[3:];L=1-.5*h-a;H=L/(L+.1+.4*a)
 return dict(floor=floor,x=x.tolist(),surplus=float(r@x-.5*x@Q@x),Hstar=float(H),gap=gap,kkt_error=float(max(abs(exact-x))),residual_outage=float(a-f))
base=solve();stress=solve(.75);sweep=[solve(t) for t in np.linspace(.5,.8,31)]
S=base['surplus'];singles=np.array([.1,.15,.05])
def v(coal):return S*(sum(singles[list(coal)])+.1*math.comb(len(coal),2)+(.4 if len(coal)==3 else 0))
phi=np.zeros(3)
for perm in itertools.permutations(range(3)):
 prev=set()
 for i in perm:phi[i]+=(v(prev|{i})-v(prev))/6;prev.add(i)
slacks={','.join(map(str,c)):float(sum(phi[list(c)])-v(set(c))) for k in [1,2,3] for c in itertools.combinations(range(3),k)}
assert min(slacks.values())>-1e-10;assert abs(sum(phi)-S)<1e-10
result={'description':'hypothetical engineering-services team, budget 100000 currency units, annual incremental surplus units 100000','r':r.tolist(),'C':C.tolist(),'min_eigenvalue':float(np.linalg.eigvalsh(Q).min()),'base':base,'higher_capability_floor':stress,'sweep':sweep,'shapley':phi.tolist(),'core_slacks':slacks,'repeated_game':{'T':5,'R':3,'P':1,'S':0,'beta_min':.5,'beta_assumed':.8}}
(out/'results.json').write_text(json.dumps(result,indent=2));print(json.dumps({k:v for k,v in result.items() if k!='sweep'},indent=2))
plt.rcParams.update({'font.size':9,'pdf.fonttype':42,'svg.fonttype':'none','axes.spines.top':False,'axes.spines.right':False})
fig,ax=plt.subplots(2,2,figsize=(7.2,5.4),layout='constrained');col=['#587b99','#168982','#d58b45'];x=np.array(base['x'])
for axis,vals,labels,title in [(ax[0,0],100*x[:3],['Foundations','Domain tools','Verification'],'a  Investment budget'),(ax[0,1],100*np.array([1-x[3]-x[4],x[3],x[4]]),['Human-only','Hybrid','Autonomous'],'b  Task allocation'),(ax[1,0],100*phi,['Workers','Firm','Provider'],'c  Shared annual surplus')]:
 axis.barh(labels,vals,color=col);axis.invert_yaxis();axis.set_title(title,loc='left',fontweight='bold');axis.set_xlim(0,max(vals)*1.3)
 for i,val in enumerate(vals):axis.text(val+.4,i,f'{val:.1f}',va='center')
 axis.set_xlabel('Budget (%)' if axis==ax[0,0] else 'Tasks (%)' if axis==ax[0,1] else 'Thousand currency units')
a=ax[1,1]
for j,label,c in [(4,'Autonomous',col[2]),(5,'Fallback capacity',col[0])]:a.plot([q['floor'] for q in sweep],[100*q['x'][j] for q in sweep],label=label,color=c,lw=2)
a.set(xlabel='Required independent capability',ylabel='Tasks (%)',title='d  Tighter capability requirement');a.legend(fontsize=8)
for ext in ['pdf','svg','png']:fig.savefig(root/f'figures/worked_decision.{ext}',dpi=220,bbox_inches='tight')
