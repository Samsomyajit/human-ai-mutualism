"""Synthetic mathematical checks only. No empirical observations or fitted parameters."""
from pathlib import Path
import numpy as np
from scipy.optimize import minimize, brentq
from scipy.integrate import solve_ivp
from scipy.stats import binom
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import csv, json
P=Path(__file__).resolve().parents[1]; F=P/'figures'; R=P/'results'
F.mkdir(exist_ok=True); R.mkdir(exist_ok=True)
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'figure.dpi':150,'pdf.fonttype':42,'axes.labelsize':10,'legend.fontsize':8})
def save(fig,name):
    fig.tight_layout(); fig.savefig(F/(name+'.pdf'),bbox_inches='tight'); plt.close(fig)
def csvout(name,header,rows):
    with open(R/(name+'.csv'),'w',newline='') as f:
        w=csv.writer(f); w.writerow(header); w.writerows(rows)
report={}
# E1: scalar private/social optimum
b,c,d,r=1.2,1.5,.2,.8
ap=np.clip(b/c,0,1); aw=np.clip((b-d)/(c+r),0,1)
w=lambda a:(b-d)*a-.5*(c+r)*a*a
assert abs((ap-aw)-(b*r+c*d)/(c*(c+r)))<1e-12
report['scalar']={'private':ap,'social':aw,'welfare_gain':w(aw)-w(ap)}
a=np.linspace(0,1,301); fig,ax=plt.subplots(figsize=(6.5,3.3)); ax.plot(a,b*a-c*a*a/2,label='Private surplus'); ax.plot(a,w(a),label='Social surplus'); ax.axvline(ap,ls='--',lw=1); ax.axvline(aw,ls=':',lw=1); ax.scatter([ap,aw],[b*ap-c*ap*ap/2,w(aw)],zorder=3); ax.set(xlabel='Autonomous task share',ylabel='Normalized surplus'); ax.legend(); save(fig,'scalar_optimum')
csvout('scalar',['a','private','social'],zip(a,b*a-c*a*a/2,w(a)))
# E2: four sectors, z=(h_1...h_4,a_1...a_4), all normalized.
n=4; names=['Manufacturing','Engineering','Clinical','Education']; beta=np.array([.65,.82,.72,.62,1.05,.92,.85,.68]); C=np.diag([1.05,1.15,1.1,1.0,1.2,1.2,1.25,1.05]); dvec=np.array([.02,.03,.04,.03,.12,.20,.32,.28]); D=np.vstack([.25*np.eye(n),np.eye(n)]); Sigma=.4*np.ones((n,n))+.6*np.eye(n); Rmat=.24*D@Sigma@D.T
H=C+Rmat
cons={'type':'ineq','fun':lambda z:1-z[:n]-z[n:],'jac':lambda z: -np.hstack([np.eye(n),np.eye(n)])}
def sol(beta,H):
    f=lambda z:.5*z@H@z-beta@z
    v=minimize(f,np.full(2*n,.3),jac=lambda z:H@z-beta,bounds=[(0,1)]*(2*n),constraints=cons,method='SLSQP',options={'ftol':1e-12,'maxiter':1000}); assert v.success; return v.x
zp=sol(beta,C); zs=sol(beta-dvec,H)
W=lambda z:(beta-dvec)@z-.5*z@H@z
# independently check first-order optimality with linear minimization over each simplex
for z,bb,HH in [(zp,beta,C),(zs,beta-dvec,H)]:
    g=HH@z-bb; gap=g@z-sum(min(0,g[i],g[i+n]) for i in range(n)); assert gap<1e-6 and np.min(1-z[:n]-z[n:])>-1e-8
report['allocation']={'private_welfare':W(zp),'social_welfare':W(zs),'min_eig':np.linalg.eigvalsh(H)[0]}
rows=[]
fig,axs=plt.subplots(1,2,figsize=(9,3.4),sharey=True)
for ax,z,title in zip(axs,[zp,zs],['Private allocation','Social allocation']):
    m=1-z[:n]-z[n:]; ax.bar(names,m,label='Human'); ax.bar(names,z[:n],bottom=m,label='Hybrid'); ax.bar(names,z[n:],bottom=m+z[:n],label='Autonomous'); ax.set_title(title); ax.tick_params(axis='x',rotation=27); ax.set_ylim(0,1.04)
    rows.extend([[title,names[i],m[i],z[i],z[i+n]] for i in range(n)])
axs[0].set_ylabel('Task share'); axs[1].legend(loc='upper center',bbox_to_anchor=(.5,-.27),ncol=3); save(fig,'allocation'); csvout('allocation',['regime','sector','human','hybrid','autonomous'],rows)
# E3: exact human capital equilibrium, constrained autonomy along fixed hybrid fraction
eta,kappa,delta,mu=.7,.65,.1,.4
h=.35; aa=np.linspace(0,1-h,200); m=1-h-aa; L=eta*(m+kappa*h); K=L/(L+delta+mu*aa); amin=.45; limit=(eta*(1-(1-kappa)*h)*(1-amin)-amin*delta)/(eta*(1-amin)+amin*mu)
report['human_capital']={'max_a_for_floor':limit,'floor':amin}
fig,ax=plt.subplots(figsize=(6.5,3.3)); ax.plot(aa,K); ax.axhline(amin,ls='--',label='Illustrative skill floor'); ax.axvline(limit,ls=':',label='Binding autonomy limit'); ax.set(xlabel='Autonomous share (hybrid share = 0.35)',ylabel='Equilibrium independent capability'); ax.legend(); save(fig,'skill_floor'); csvout('skill_floor',['a','Kstar'],zip(aa,K))
# E4: network small gain and nonlinear pitchfork. W row stochastic, for g scaling both directions.
Wnet=np.array([[0,.6,.4,0],[.4,0,.6,0],[0,.5,0,.5],[.4,0,.6,0]])
A=np.diag([1.,1.1,.9,1.2]); Dm=np.diag([1.1,.9,1.2,1.]); B0=np.eye(n)*.8; C0=Wnet*.9
rho=lambda mat:max(abs(np.linalg.eigvals(mat)))
base=rho(np.linalg.solve(A,B0)@np.linalg.solve(Dm,C0)); gcrit=1/np.sqrt(base)
gs=np.linspace(.05,2,200); gain=[]; alpha=[]
for g in gs:
    gain.append(g*g*base); J=np.block([[-A,g*B0],[g*C0,-Dm]]); alpha.append(max(np.linalg.eigvals(J).real))
assert abs(max(np.linalg.eigvals(np.block([[-A,gcrit*B0],[gcrit*C0,-Dm]])).real))<1e-9
fig,axs=plt.subplots(1,2,figsize=(9,3.4)); axs[0].plot(gs,gain); axs[0].axhline(1,ls='--'); axs[0].axvline(gcrit,ls=':'); axs[0].set(xlabel='Coupling multiplier',ylabel='Loop spectral radius'); axs[1].plot(gs,alpha); axs[1].axhline(0,ls='--'); axs[1].axvline(gcrit,ls=':'); axs[1].set(xlabel='Coupling multiplier',ylabel='Spectral abscissa'); save(fig,'network_threshold'); csvout('network_threshold',['g','loop_gain','spectral_abscissa'],zip(gs,gain,alpha)); report['network']={'critical_g':gcrit,'base_loop_gain':base}
fig,axs=plt.subplots(1,2,figsize=(9,3.4)); gg=np.linspace(1.0001,2.2,220); roots=[brentq(lambda x:x-g*np.tanh(x),1e-8,g) for g in gg]; axs[0].plot([0,1],[0,0]); axs[0].plot([1,2.2],[0,0],ls='--'); axs[0].plot(gg,roots); axs[0].plot(gg,-np.array(roots)); axs[0].set(xlabel='Symmetric feedback gain',ylabel='Equilibrium signed distress'); rr=[]
for g in [.8,1.0,1.2,1.5]:
    t=np.linspace(0,35,351); f=lambda t,x: [-x[0]+g*np.tanh(x[1]),-x[1]+g*np.tanh(x[0])]; out=solve_ivp(f,[0,35],[.08,.04],t_eval=t,rtol=1e-10,atol=1e-12); axs[1].plot(t,out.y[0],label=f'g={g:g}'); rr.extend([[g,tt,e,ff] for tt,e,ff in zip(t,*out.y)])
axs[1].set(xlabel='Normalized time',ylabel='Distress deviation'); axs[1].legend(); save(fig,'bifurcation'); csvout('bifurcation',['g','t','e','f'],rr)
# E5: matched marginal outage probabilities, independent vs common provider
N=20; p=.05; kk=np.arange(N+1); independent=binom.pmf(kk,N,p); common=np.zeros(N+1); common[0]=1-p;common[-1]=p; tail1=binom.sf(9,N,p);tail2=p; assert abs(kk@independent-kk@common)<1e-10
report['outage']={'mean':N*p,'variance_independent':N*p*(1-p),'variance_common':N*N*p*(1-p),'P_ge_10_independent':tail1,'P_ge_10_common':tail2}
fig,ax=plt.subplots(figsize=(6.5,3.3)); ax.semilogy(kk,binom.sf(kk-1,N,p),marker='o',ms=3,label='Independent'); ax.semilogy(kk,np.where(kk==0,1,p),marker='s',ms=3,label='Common provider'); ax.set(xlabel='At least k simultaneous outages',ylabel='Tail probability'); ax.legend(); save(fig,'outage'); csvout('outage',['k','independent_pmf','common_pmf'],zip(kk,independent,common))
# E6: portfolio risk, same marginal variance and explicitly assumed return difference
x=np.linspace(0,1,301); vG,vS,cov=1,.6,.15; q=.8; rr=[]; fig,ax=plt.subplots(figsize=(6.5,3.4))
for diff in [-.9,-.2,.35]:
    opt=np.clip((diff+q*(vG-cov))/(q*(vS+vG-2*cov)),0,1); util=diff*x-q/2*(vG*(1-x)**2+vS*x*x+2*cov*x*(1-x)); ax.plot(x,util,label=f'Return difference {diff:+.2f}'); ax.axvline(opt,ls=':',lw=.8); rr.append([diff,opt]);
ax.set(xlabel='Domain-specialized investment share',ylabel='Risk-adjusted value (relative units)');ax.legend();save(fig,'portfolio'); csvout('portfolio_optima',['return_difference','xstar'],rr); report['portfolio']=rr
# E7: nonlinear diagnostic (logistic benchmark, not fitted economic data)
rs=np.linspace(2.5,4,700); state=np.full(rs.shape,.34719); burn=2000; count=1000
for _ in range(burn): state=rs*state*(1-state)
ly=np.zeros_like(rs); cloud=[]
for j in range(count):
    ly+=np.log(np.maximum(np.abs(rs*(1-2*state)),1e-300)); state=rs*state*(1-state)
    if j>=count-100: cloud.append(state.copy())
ly/=count
fig,axs=plt.subplots(1,2,figsize=(9,3.4)); axs[0].plot(np.tile(rs,100),np.array(cloud).ravel(),',',alpha=.35); axs[0].set(xlabel='Reinvestment feedback r',ylabel='Normalized activity'); axs[1].plot(rs,ly,lw=.8); axs[1].axhline(0,ls='--'); axs[1].set(xlabel='Reinvestment feedback r',ylabel='Finite-time Lyapunov exponent'); save(fig,'chaos');csvout('chaos',['r','lyapunov'],zip(rs,ly))
for r0 in [2.8,3.2,3.9,4.0]:
    u=.34719
    for _ in range(5000): u=r0*u*(1-u)
    vals=[]
    for _ in range(30000): vals.append(np.log(max(abs(r0*(1-2*u)),1e-300))); u=r0*u*(1-u)
    report.setdefault('lyapunov',{})[str(r0)]=float(np.mean(vals))
# E8: positive sum cooperative allocation with actual coalition enumeration
import itertools, math
v={():0,(0,):2,(1,):2,(2,):1,(0,1):6,(0,2):5,(1,2):4,(0,1,2):10}
phi=np.zeros(3)
for perm in itertools.permutations(range(3)):
    s=()
    for i in perm:
        u=tuple(sorted(s+(i,))); phi[i]+=(v[u]-v[s])/6;s=u
assert np.isclose(phi.sum(),10); assert all(sum(phi[i] for i in s)>=val-1e-12 for s,val in v.items());report['coalition']={'shapley':phi.tolist(),'grim_discount_threshold':1/3}
# E9: linked allocation, capability and local stability (hypothetical coupling rule)
# Gradient solver independently verifies the unconstrained-by-policy welfare solution.
def project_simplex_pairs(z):
    out=z.copy()
    for i in range(n):
        p0=np.maximum([z[i],z[i+n]],0)
        if p0.sum()>1:
            u=np.clip((z[i]-z[i+n]+1)/2,0,1);p0=np.array([u,1-u])
        out[i],out[i+n]=p0
    return out
step=1/np.linalg.eigvalsh(H)[-1]; zg=np.zeros(2*n); err=[]
for it in range(100):
    zg=project_simplex_pairs(zg+step*(beta-dvec-H@zg));err.append(np.linalg.norm(zg-zs))
assert np.linalg.norm(zg-zs)<1e-5
# Exact policy inequalities from H floor and rho(loop) <= .9, conditional on linear g(a).
g0=.8; zeta=1.3; target_rho=.9; floor=.45
limit_mean=(np.sqrt(target_rho/base)-g0)/zeta
skill_margin=lambda z:(1-floor)*eta*(1-z[n:]-(1-kappa)*z[:n])-floor*(delta+mu*z[n:])
constraints=[cons,{'type':'ineq','fun':skill_margin}, {'type':'ineq','fun':lambda z:limit_mean-z[n:].mean()}]
obj=lambda z:.5*z@H@z-(beta-dvec)@z
vcon=minimize(obj,np.full(2*n,.2),jac=lambda z:H@z-(beta-dvec),bounds=[(0,1)]*(2*n),constraints=constraints,method='SLSQP',options={'ftol':1e-12,'maxiter':1000})
assert vcon.success and min(skill_margin(vcon.x))>=-1e-8 and vcon.x[n:].mean()<=limit_mean+1e-8
zc=vcon.x
# Independent linear programming oracle for constrained first-order optimality.
from scipy.optimize import linprog
Aub=np.vstack([np.hstack([np.eye(n),np.eye(n)]),np.hstack([(1-floor)*eta*(1-kappa)*np.eye(n),((1-floor)*eta+floor*mu)*np.eye(n)]),np.r_[np.zeros(n),np.ones(n)/n]])
bub=np.r_[np.ones(n),np.full(n,(1-floor)*eta-floor*delta),limit_mean]
grad=H@zc-(beta-dvec); oracle=linprog(grad,A_ub=Aub,b_ub=bub,bounds=[(0,None)]*(2*n),method='highs'); assert oracle.success and grad@zc-oracle.fun<1e-6
labels=['Private','Social','Constrained']; rows=[]
for label,z in zip(labels,[zp,zs,zc]):
    la=eta*(1-z[n:]-(1-kappa)*z[:n]); cap=la/(la+delta+mu*z[n:]); loop=base*(g0+zeta*z[n:].mean())**2
    rows.append([label,W(z),z[n:].mean(),cap.min(),loop])
csvout('linked',['regime','social_surplus','mean_autonomy','min_capability','loop_radius'],rows);report['linked']={'max_mean_autonomy':limit_mean,'regimes':rows,'projected_gradient_error':err[-1],'constrained_dual_gap':grad@zc-oracle.fun}
fig,axs=plt.subplots(1,3,figsize=(9.2,3.3));
for ax,j,y,threshold in zip(axs,[1,3,4],['Social surplus','Minimum skill','Loop spectral radius'],[None,floor,target_rho]):
    ax.bar(labels,[r[j] for r in rows]);ax.set_ylabel(y);ax.tick_params(axis='x',rotation=22)
    if threshold is not None:ax.axhline(threshold,ls='--',lw=1)
save(fig,'linked_constraints')
with open(R/'summary.json','w') as f:json.dump(report,f,indent=2)
print(json.dumps(report,indent=2))
