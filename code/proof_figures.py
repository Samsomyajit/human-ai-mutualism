"""Reproducible proof illustrations and numerical checks (synthetic only)."""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Polygon
from matplotlib.colors import LinearSegmentedColormap
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
from scipy.stats import binom
P=Path(__file__).resolve().parents[1]; F=P/'figures'; R=P/'results'; F.mkdir(exist_ok=True); R.mkdir(exist_ok=True)
blue='#245780'; teal='#087D79'; orange='#BA632F'; red='#A53C47'; dark='#203447'; gray='#657383'; pale='#E8EFF3'; cmap=LinearSegmentedColormap.from_list('bluegray',['#ffffff','#dceaf0',blue]);
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.labelsize':10,'axes.titlesize':10.5,'axes.titleweight':'bold','axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#6b7785','xtick.color':dark,'ytick.color':dark,'text.color':dark,'axes.labelcolor':dark,'legend.fontsize':8.3,'legend.frameon':False,'pdf.fonttype':42,'savefig.facecolor':'white','axes.grid':False,'figure.dpi':160,'lines.linewidth':1.8})
checks={}
def save(fig,name):
    fig.savefig(F/(name+'.pdf'),bbox_inches='tight',pad_inches=.12);plt.close(fig)
def panels(n=2,w=10,h=3.65):
    fig,axs=plt.subplots(1,n,figsize=(w,h),layout='constrained');return fig,np.atleast_1d(axs)
def title(ax,tag,text): ax.set_title(f'({tag}) {text}',loc='left',pad=10)
def box(ax,x,y,w,h,text,fc=pale,ec=blue,fs=9):
    p=FancyBboxPatch((x-w/2,y-h/2),w,h,boxstyle='round,pad=0.025,rounding_size=0.06',fc=fc,ec=ec,lw=1.25,zorder=3);ax.add_patch(p);ax.text(x,y,text,ha='center',va='center',fontsize=fs,zorder=4);return p
def arrow(ax,p,q,c=gray,rad=0,lw=1.5,style='-|>',ls='-'):
    ax.add_patch(FancyArrowPatch(p,q,arrowstyle=style,mutation_scale=12,connectionstyle=f'arc3,rad={rad}',color=c,lw=lw,linestyle=ls,zorder=2))
def setup(ax,xlim=(0,10),ylim=(0,6)):
    ax.set(xlim=xlim,ylim=ylim);ax.set_aspect('auto');ax.axis('off')
# Framework: precisely labeled architecture, not data
fig,ax=plt.subplots(figsize=(10.5,6.2));setup(ax,(0,12),(0,8));
for y,lab,sub in [(7.1,'01  Task allocation',r'$m+h+a=1$   |   quality, cost, safety'),(5.8,'02  Human capability',r'$H$, independent practice, agency, originality'),(4.5,'03  Firms and investment',r'$P(z)$, $K^G,K^D,K^V$, financing, valuation'),(3.2,'04  Economy',r'output, labour demand, distribution, consumption'),(1.9,'05  Multiplex networks',r'production, finance, social influence, shared AI')]:
    box(ax,4.0,y,7.2,.93,lab+'\n'+sub,fs=10)
for y in [6.45,5.15,3.85,2.55]: arrow(ax,(4,y+.17),(4,y-.17),teal,style='<|-|>')
box(ax,9.7,6.35,3.4,1.05,'General foundations\nDomain intelligence\nVerification / fallback',fc='#edf4ef',ec=teal,fs=9.4)
box(ax,9.7,4.5,3.4,.95,'Governance & contracts\n$H_{min}$, risk bounds, sharing',fc='#fff2e6',ec=orange,fs=9.4)
box(ax,9.7,2.55,3.4,.95,'Observed indicators\nreturns, errors, exposure, skills',fc='#edf4ef',ec=teal,fs=9.4)
arrow(ax,(8,6.35),(7.65,6.8),teal);arrow(ax,(7.65,4.5),(8,4.5),orange,style='<|-|>');arrow(ax,(7.65,2.0),(8,2.55),teal);arrow(ax,(9.7,3.05),(9.7,4),teal);arrow(ax,(9.7,5),(9.7,5.82),orange)
arrow(ax,(11.45,4.5),(11.45,7.7),orange,rad=.18);arrow(ax,(11.45,7.7),(7.65,7.1),orange,rad=.08)
ax.text(6,.65,'Conditional theory  •  empirical identification  •  prospective validation',ha='center',fontsize=11,fontweight='bold');save(fig,'framework_vector')
# A: simplex, normal cone, contraction
fig,axs=panels(2,10,4.05);ax=axs[0];title(ax,'a','Feasible geometry and unique optimum')
M=np.array([[2.,.45],[.45,1.5]]);g=np.array([1.35,1.2]);u=np.linalg.solve(M,g); # unconstrained outside simplex
v=np.array([1.,-1.]);z0=np.array([0.,1.]);tt=v@(g-M@z0)/(v@M@v);zstar=z0+tt*v
xx,yy=np.meshgrid(np.linspace(-.1,1.15,160),np.linspace(-.1,1.15,160));zz=np.stack([xx,yy],axis=-1);W=zz@g-.5*np.einsum('...i,ij,...j->...',zz,M,zz)
ax.add_patch(Polygon([[0,0],[1,0],[0,1]],fc='#e2efeb',ec=teal,alpha=.9));ax.contour(xx,yy,W,levels=12,colors=gray,linewidths=.65,alpha=.7);ax.plot(*u,'o',color=orange,label='Unconstrained maximum');ax.plot(*zstar,'o',color=teal,label='Constrained maximum');normal=g-M@zstar;ax.quiver(*zstar,*normal,angles='xy',scale_units='xy',scale=1.0,color=red,width=.009);ax.text(.64,.55,r'$\nabla W(z^*)\in N_{\mathcal{X}}$',fontsize=9);ax.plot([0,1],[1,0],color=teal);ax.text(.13,.16,r'$h+a\leq1$',color=teal);ax.set(xlim=(-.03,1.09),ylim=(-.03,1.09),xlabel='Hybrid share $h$',ylabel='Autonomous share $a$',aspect='equal');ax.legend(loc='upper right',bbox_to_anchor=(1.02,-.16))
def proj(z):
    y=np.maximum(z,0);return y if y.sum()<=1 else np.array([np.clip((z[0]-z[1]+1)/2,0,1),np.clip((z[1]-z[0]+1)/2,0,1)])
ax=axs[1];title(ax,'b','Projected-gradient contraction');lam=np.linalg.eigvalsh(M);alpha=1/lam[-1];q=max(abs(1-alpha*lam));z=np.array([0.,0.]);err=[];pts=[z.copy()]
for k in range(15):err.append(np.linalg.norm(z-zstar));z=proj(z+alpha*(g-M@z));pts.append(z.copy())
err=np.array(err);bound=err[0]*q**np.arange(len(err));assert np.all(err<=bound+1e-12);ax.semilogy(range(len(err)),np.maximum(err,1e-15),'o-',color=teal,ms=4,label='Computed distance');ax.semilogy(range(len(err)),bound,'--',color=orange,label=r'$q^t\|z_0-z^*\|$');ax.set(xlabel='Iteration $t$',ylabel='Distance to optimum');ax.legend();checks['projection']={'q':float(q),'optimum':zstar.tolist(),'final_error':float(err[-1])};save(fig,'proof_geometry')
# B: scalar wedge and linear charge
fig,axs=panels();a=np.linspace(0,1,400);b,c,d,r=1.2,1.5,.2,.8;ap=b/c;aw=(b-d)/(c+r);tax=d+r*aw;ax=axs[0];title(ax,'a','Marginal external cost shifts optimum');ax.plot(a,b-c*a,color=blue,label=r'Private $P^\prime$');ax.plot(a,d+r*a,color=red,label=r'External cost $d+ra$');ax.plot(a,b-d-(c+r)*a,color=teal,label=r'Social $W^\prime$');ax.axhline(0,color=gray,lw=.7);ax.axvline(ap,color=blue,ls=':');ax.axvline(aw,color=teal,ls=':');ax.annotate('',(ap,-.43),(aw,-.43),arrowprops={'arrowstyle':'<->','color':red});ax.text((ap+aw)/2,-.54,r'$a^p-a^w$',ha='center');ax.set(xlabel='Autonomous share $a$',ylabel='Marginal surplus',ylim=(-1.4,1.35));ax.legend(loc='lower left');ax=axs[1];title(ax,'b','Implementation by a calibrated charge');Pfun=b*a-c*a*a/2;Wfun=(b-d)*a-(c+r)*a*a/2;ax.plot(a,Pfun,color=blue,label='$P(a)$');ax.plot(a,Wfun,color=teal,label='$W(a)$');ax.plot(a,Pfun-tax*a,color=orange,ls='--',label='$P(a)-t^*a$');ax.axvline(aw,color=teal,ls=':');ax.scatter([ap,aw,aw],[b*ap-c*ap**2/2,(b-d)*aw-(c+r)*aw**2/2,(b-tax)*aw-c*aw**2/2],c=[blue,teal,orange],zorder=5);ax.set(xlabel='Autonomous share $a$',ylabel='Normalized surplus');ax.legend();checks['charge']={'private':ap,'social':aw,'tstar':tax};save(fig,'proof_wedge')
# C: viability simplex and inward vector field
fig,axs=panels(2,10,4);eta,k,delta,mu,Hmin=.7,.65,.1,.4,.45;h=np.linspace(0,1,500);amax=((1-Hmin)*eta*(1-(1-k)*h)-Hmin*delta)/((1-Hmin)*eta+Hmin*mu);upper=np.minimum(1-h,amax);ax=axs[0];title(ax,'a','Capability-preserving feasible set');ax.fill_between(h,0,1-h,color='#f0d9d8',alpha=.8,label='Task simplex');ax.fill_between(h,0,np.maximum(upper,0),color='#cbe7df',label=r'$H^*\geq H_{min}$');ax.plot(h,1-h,color=gray);ax.plot(h,amax,color=teal,label='Viability boundary');ax.set(xlim=(0,1),ylim=(0,1),xlabel='Hybrid share $h$',ylabel='Autonomous share $a$',aspect='equal');ax.legend(loc='upper right');ax=axs[1];title(ax,'b','Boundary direction and recovery');times=np.linspace(0,20,400);h0=.35
for a0,col in [(.25,teal),(.55,red)]:
    l=eta*(1-h0-a0+k*h0);q0=delta+mu*a0;hs=l/(l+q0);ax.plot(times,hs+(.55-hs)*np.exp(-(l+q0)*times),color=col,label=f'$a={a0:.2f}$, $H^*={hs:.3f}$');ax.axhline(hs,color=col,ls=':',lw=.9)
ax.axhline(Hmin,color=gray,ls='--',label='Capability floor');ax.set(xlabel='Time',ylabel='Independent capability $H(t)$',ylim=(0,0.65));ax.legend();save(fig,'proof_skill')
# D: real network matrix example and path expansion
Wn=np.array([[0,.6,.4,0],[.4,0,.6,0],[0,.5,0,.5],[.4,0,.6,0]]);A=np.diag([1,1.1,.9,1.2]);D=np.diag([1.1,.9,1.2,1]);B=.8*np.eye(4);C=.9*Wn;L=np.linalg.solve(A,B)@np.linalg.solve(D,C);rho=max(abs(np.linalg.eigvals(L)));gc=1/np.sqrt(rho)
fig,axs=panels(2,10.5,4.6);ax=axs[0];setup(ax,(0,10),(0,6));title(ax,'a','Two-layer directed positive feedback');xs=np.linspace(1.5,8.5,4)
for i,x in enumerate(xs):
    box(ax,x,4.55,1.15,.65,fr'$e_{i+1}$',fc='#e3edf5',ec=blue,fs=11);box(ax,x,1.3,1.15,.65,fr'$f_{i+1}$',fc='#e0efe9',ec=teal,fs=11);arrow(ax,(x-.17,1.65),(x-.17,4.2),orange,lw=1.8)
for i in range(4):
    for j in range(4):
        if C[i,j]>0:arrow(ax,(xs[j]+.17,4.2),(xs[i]+.17,1.65),teal,rad=.10 if i>j else -.10,lw=1.0+1.3*C[i,j])
ax.text(5,5.45,'Economic distress  •  recovery $A$',ha='center',color=blue,fontweight='bold');ax.text(5,.45,'Perceived insecurity  •  recovery $D_f$',ha='center',color=teal,fontweight='bold');ax.text(5,3.03,r'$B_f$ upward (orange); $C_f$ downward (teal)',ha='center',fontsize=8,bbox={'fc':'white','ec':'none','alpha':.92});ax=axs[1];title(ax,'b','Perron loop and repeated rounds');ks=np.arange(13)
for q0,col in [(.65,teal),(.95,orange),(1.1,red)]:
    Mq=L*(q0/rho);v=np.ones(4);cum=[];s=np.zeros(4)
    for j in ks:s+=v;cum.append(np.linalg.norm(s,1));v=Mq@v
    ax.plot(ks,cum,'o-',color=col,ms=3,label=fr'$\rho(L_f)={q0}$')
ax.set(xlabel='Feedback rounds $k$',ylabel=r'$\|\sum_{j=0}^k L_f^j\mathbf{1}\|_1$');ax.legend();checks['network']={'base_radius':float(rho),'critical_gain':float(gc)};save(fig,'proof_feedback')
# E: pitchfork vector fields
fig,axs=panels(2,10,4.3)
for ax,gain,tag in zip(axs,[.8,1.4],['a','b']):
    title(ax,tag,fr'Feedback $g={gain}$');X,Y=np.meshgrid(np.linspace(-1.55,1.55,31),np.linspace(-1.55,1.55,31));U=-X+gain*np.tanh(Y);V=-Y+gain*np.tanh(X);ax.streamplot(X,Y,U,V,color=np.hypot(U,V),cmap=cmap,density=1.05,linewidth=.8,arrowsize=.7);t=np.linspace(-1.6,1.6,400);ax.plot(gain*np.tanh(t),t,color=blue,ls='--',lw=1.3,label=r'$\dot e=0$');ax.plot(t,gain*np.tanh(t),color=orange,ls=':',lw=1.6,label=r'$\dot f=0$');ax.plot(t,t,color=gray,lw=.6,alpha=.6);ax.scatter([0],[0],s=40,facecolor=teal if gain<1 else 'white',edgecolor=red if gain>1 else teal,zorder=5)
    if gain>1:rt=brentq(lambda x:gain*np.tanh(x)-x,.01,gain);ax.scatter([rt,-rt],[rt,-rt],s=40,color=teal,zorder=5);ax.plot(t,-t,color=red,ls='-.',lw=.9,label='Stable manifold of saddle')
    ax.set(xlabel='Signed distress $e$',ylabel='Signed insecurity $f$',xlim=(-1.55,1.55),ylim=(-1.55,1.55),aspect='equal')
handles, labels = axs[1].get_legend_handles_labels()
fig.set_layout_engine(None)
fig.subplots_adjust(bottom=.24,wspace=.25)
fig.legend(handles,labels,loc='lower center',bbox_to_anchor=(.5,.015),ncol=3,fontsize=8,frameon=False)
save(fig,'proof_phaseplane')
# F: modular provider graph and exact grouped loss
fig,axs=panels(2,10.5,4.5);ax=axs[0];setup(ax,(0,10),(0,6));title(ax,'a','Identical firm marginals, different topology')
for center,sizes,lab,col in [(2.45,[4],'Concentrated',red),(7.55,[2,2],'Partitioned',teal)]:
    firmx=np.linspace(center-1.65,center+1.65,4);idx=0
    for j,m in enumerate(sizes):
        px=np.mean(firmx[idx:idx+m]);box(ax,px,4.6,1.25,.65,f'P{j+1}',fc='#fff0e5',ec=orange)
        for f in firmx[idx:idx+m]:arrow(ax,(px,4.24),(f,2.45),col);box(ax,f,2,1.0,.65,'Firm',fs=8.2)
        idx+=m
    ax.text(center,1.15,lab,ha='center',fontweight='bold',color=col)
ax.plot([5,5],[.9,5.2],color='#dce2e8');ax.text(5,.4,'Different providers may still share upstream risks.',ha='center',fontsize=8.5)
ax=axs[1];title(ax,'b','Exact distribution under independent groups');N=20;p=.05;kk=np.arange(1,N+1)
for G,col in [(1,red),(2,orange),(4,blue),(20,teal)]:
    s=N//G;tail=binom.sf(np.ceil(kk/s).astype(int)-1,G,p);ax.step(kk,tail,where='mid',color=col,label=f'{G} provider group'+('s' if G>1 else ''));checks.setdefault('provider_groups',[]).append({'groups':G,'variance':N*N/G*p*(1-p),'tail_ge_10':float(binom.sf(int(np.ceil(10/s))-1,G,p))})
ax.set(yscale='log',xlabel='At least $k$ failed firms',ylabel='Probability',ylim=(1e-27,1.2));ax.legend(loc='lower left');save(fig,'proof_providers')
# G: investment decision regions and exact overinvestment model
fig,axs=panels(2,10,4.0);ax=axs[0];title(ax,'a','Portfolio regime diagram');diff=np.linspace(-1.2,1.2,250);cov=np.linspace(-.65,.75,230);DIF,COV=np.meshgrid(diff,cov);q=.8;vG,vD=1,.6;X=np.clip((DIF+q*(vG-COV))/(q*(vD+vG-2*COV)),0,1);im=ax.pcolormesh(diff,cov,X,cmap='viridis',vmin=0,vmax=1,shading='auto');ax.plot(-q*(vG-cov),cov,color='white',lw=1.6);ax.plot(q*(vD-cov),cov,color='white',lw=1.6);ax.text(-1.12,.46,'General',color='white',fontsize=9,fontweight='bold');ax.text(.04,-.46,'Mixed',color='white',fontsize=9,fontweight='bold');ax.text(.66,.46,'Domain',color=dark,fontsize=9,fontweight='bold');ax.set(xlabel=r'Net-return difference $r_D-r_G$',ylabel=r'Covariance $c_{DG}$');fig.colorbar(im,ax=ax,label='Optimal domain share $x^*$',shrink=.88)
ax=axs[1];title(ax,'b','Capital investment: expected vs realized');K=np.linspace(0,4,300);v=2.;q0=1.;hype=1.;external=.5;Kp=(v+hype)/q0;Kw=v/(q0+external);ax.plot(K,v+hype-q0*K,color=orange,label='Private expected marginal value');ax.plot(K,v-(q0+external)*K,color=teal,label='Realized social marginal value');ax.axhline(0,color=gray,lw=.8);ax.axvline(Kp,color=orange,ls=':');ax.axvline(Kw,color=teal,ls=':');ax.fill_between(K,0,v-(q0+external)*K,where=(K>=Kw)&(K<=Kp),color=red,alpha=.15);ax.set(xlabel='Investment scale $K$',ylabel='Marginal net return');ax.legend();checks['investment']={'private':Kp,'social':Kw,'overshoot':Kp-Kw,'loss':.5*(q0+external)*(Kp-Kw)**2};save(fig,'proof_investment')
# H: repeated game and core geometry
fig,axs=panels(2,10,4.4);ax=axs[0];title(ax,'a','Repeated-game incentive constraint');beta=np.linspace(0,.95,400);T,R0,P0,S=10,8,4,2;delta=R0/(1-beta)-(T+beta*P0/(1-beta));ax.plot(beta,delta,color=teal);ax.axhline(0,color=gray,lw=.8);ax.axvline(1/3,color=orange,ls='--');ax.fill_between(beta,0,delta,where=delta>=0,color=teal,alpha=.15);ax.fill_between(beta,0,delta,where=delta<0,color=red,alpha=.15);ax.set(xlabel=r'Discount factor $\beta$',ylabel='Cooperate value minus deviation value',ylim=(-3,35));ax.text(.39,4,'Cooperation\nincentive-compatible',color=teal,fontsize=9);ax=axs[1];title(ax,'b','Core polytope and Shapley allocation');xx,yy=np.meshgrid(np.linspace(0,10,400),np.linspace(0,10,400));zz=10-xx-yy;valid=(xx>=2)&(yy>=2)&(zz>=1)&(xx+yy>=6)&(xx+zz>=5)&(yy+zz>=4);ax.contourf(xx,yy,valid.astype(int),levels=[.5,1.5],colors=['#cce7de']);ax.plot([0,10],[10,0],color=gray);ax.axvline(2,ls=':',color=gray);ax.axhline(2,ls=':',color=gray);ax.plot([0,6],[6,0],ls='--',color=orange,label='$x_W+x_F=6$');ax.plot([0,9],[9,0],ls=':',color=blue,label='$x_A=1$');ax.scatter([4],[3.5],color=teal,s=65,edgecolor='white',zorder=4,label='Shapley allocation');ax.text(4.2,3.7,'(4, 3.5, 2.5)',fontsize=8.5);ax.set(xlim=(0,10),ylim=(0,10),xlabel='$x_W$ (workers)',ylabel='$x_F$ (firm)',aspect='equal');ax.legend(loc='upper right');save(fig,'proof_games')
# I: coupled maps, exactly tractable transverse stability, complete graph vs cycle
fig,axs=panels(3,12,3.8);N=6;Ccycle=np.zeros((N,N));
for i in range(N):Ccycle[i,(i-1)%N]=Ccycle[i,(i+1)%N]=.5
Ccomplete=(np.ones((N,N))-np.eye(N))/(N-1)
for ax,W,tag,lab in [(axs[0],Ccycle,'a','Ring'),(axs[1],Ccomplete,'b','Complete network')]:
    setup(ax,(-1.35,1.35),(-1.35,1.35));title(ax,tag,lab);pos=np.c_[np.cos(np.arange(N)*2*np.pi/N+np.pi/2),np.sin(np.arange(N)*2*np.pi/N+np.pi/2)];
    for i in range(N):
        for j in range(i+1,N):
            if W[i,j]>0:ax.plot(*np.array([pos[i],pos[j]]).T,color=gray,lw=.8+1.6*W[i,j],alpha=.65,zorder=1)
    for i,(x,y) in enumerate(pos):ax.add_patch(Circle((x,y),.14,fc='#e0efe9',ec=teal,lw=1.2,zorder=2));ax.text(x,y,str(i+1),ha='center',va='center',zorder=3,fontsize=9)
    ax.set_aspect('equal');eig=np.linalg.eigvalsh(W);ax.text(0,-1.29,r'$\nu_2='+f'{eig[-2]:.2f}'+r',\;\nu_{min}='+f'{eig[0]:.2f}$',ha='center',fontsize=9)
ax=axs[2];title(ax,'c','Transverse Lyapunov exponent');eps=np.linspace(0,1,601)
for W,col,lab in [(Ccycle,blue,'Ring'),(Ccomplete,teal,'Complete')]:
    eig=np.linalg.eigvalsh(W)[:-1];mult=np.max(np.abs((1-eps[:,None])+eps[:,None]*eig),axis=1);lt=np.log(2)+np.log(np.maximum(mult,1e-15));ax.plot(eps,lt,color=col,label=lab);checks.setdefault('synchronization',{})[lab]={'eigenvalues':np.linalg.eigvalsh(W).tolist(),'lambda_perp_at_half':float(np.log(2)+np.log(max(abs(.5+.5*eig))))}
ax.axhline(0,color=gray,ls='--');ax.set(xlabel=r'Coupling $\epsilon$',ylabel=r'$\lambda_\perp$',ylim=(-3,1));ax.legend();save(fig,'proof_sync')
# numerical coupled map demonstration, finite-time tangent from same synchronous orbit
fig,axs=panels(2,10,3.7);eps=.5;steps=60;s=.34719;logd=[];states=[]
for _ in range(steps):logd.append(np.log(abs(4*(1-2*s))));states.append(s);s=4*s*(1-s)
for ax,W,tag,lab,col in [(axs[0],Ccycle,'a','Ring',blue),(axs[1],Ccomplete,'b','Complete',teal)]:
    title(ax,tag,lab+' at '+r'$\epsilon=0.5$');ev,U=np.linalg.eigh(W);mode=U[:,-2];tangent=np.array(logd)+np.log(abs(.5+.5*ev[-2]));ax.plot(np.arange(1,steps+1),np.cumsum(tangent),color=col,label='Transverse tangent log growth');ax.plot(np.arange(1,steps+1),np.cumsum(logd),color=orange,ls='--',label='Longitudinal tangent log growth');ax.axhline(0,color=gray,lw=.7);ax.set(xlabel='Iteration',ylabel='Log amplification');ax.legend(fontsize=7.5)
save(fig,'proof_sync_tangent')
# J: finite withdrawal with exact quadratic along direction, and admissible geometry
fig,axs=panels(2,10,3.8);ax=axs[0];title(ax,'a','Feasible withdrawal direction');ax.add_patch(Polygon([[0,0],[1,0],[0,1]],fc='#e2efeb',ec=teal));z=np.array([.2,.65]);pvec=np.array([1.,-1.]);ebar=.4;end=z+ebar*pvec;ax.plot([z[0],end[0]],[z[1],end[1]],color=orange,lw=2);ax.annotate('',end,z,arrowprops={'arrowstyle':'-|>','color':orange,'lw':2});ax.scatter(*z,c=blue,s=40);ax.scatter(*end,c=orange,s=40);ax.text(.13,.71,'Start');ax.text(.58,.18,'Feasible limit');ax.set(xlim=(0,1.03),ylim=(0,1.03),aspect='equal',xlabel='Hybrid share $h$',ylabel='Autonomous share $a$');ax=axs[1];title(ax,'b','Net gain with switching costs');es=np.linspace(0,ebar,200);marg=.8;curv=2.5;s=.2;k=.5;opt=np.clip((marg-s)/(curv+k),0,ebar);ax.plot(es,marg*es-.5*curv*es**2,color=blue,label='Gross welfare change');ax.plot(es,(marg-s)*es-.5*(curv+k)*es**2,color=teal,label='Net intervention gain');ax.axvline(opt,color=orange,ls='--');ax.scatter([opt],[(marg-s)*opt-.5*(curv+k)*opt**2],c=teal);ax.set(xlabel=r'Withdrawal magnitude $\varepsilon$',ylabel='Change in surplus');ax.legend();checks['withdrawal']={'optimum':float(opt),'net_gain':float((marg-s)*opt-.5*(curv+k)*opt**2)};save(fig,'proof_withdrawal')
# K: time-switched network, common comparison certificate
from scipy.linalg import expm
Jbar=np.array([[-1.,.62],[.66,-1.1]]);Jlo=np.array([[-1.25,.3],[.25,-1.35]]);vv=np.linalg.solve(-Jbar,np.ones(2));xi=min(1/vv);dt=.05;t=np.arange(0,15+dt/2,dt);states=[np.array([1.,.2])];switch=[]
for ti in t[:-1]:
    J=Jbar if int(ti//1.0)%2==0 else Jlo;switch.append(J[0,1]);states.append(expm(J*dt)@states[-1])
norm=np.max(np.abs(np.array(states))/vv,axis=1);env=norm[0]*np.exp(-xi*t);assert np.all(norm<=env+1e-12)
fig,axs=panels();ax=axs[0];title(ax,'a','Switching within entrywise bounds');ax.step(t[:-1],switch,where='post',color=blue,label=r'Actual $J_{12}(t)$');ax.axhline(Jbar[0,1],color=orange,ls='--',label=r'Adverse $\bar J_{12}$');ax.set(xlabel='Time',ylabel='Cross-layer coupling',ylim=(0,.8));ax.legend();ax=axs[1];title(ax,'b','Certified decay under switching');ax.semilogy(t,norm,color=teal,label='Computed weighted maximum norm');ax.semilogy(t,env,color=orange,ls='--',label=r'$e^{-\xi t}\|x_0\|_{v,\infty}$');ax.set(xlabel='Time',ylabel='Weighted norm');ax.legend();checks['robust']={'xi':float(xi),'v':vv.tolist(),'max_bound_violation':float(max(norm-env))};save(fig,'proof_robust')
# L: polytope and parametric frontier for the original 4-sector example
from scipy.optimize import minimize
fig,axs=panels(2,10,4.0);ax=axs[0];title(ax,'a','Intersect capability and spectral constraints');h=np.linspace(0,1,501);cap=((1-.45)*.7*(1-(1-.65)*h)-.45*.1)/((1-.45)*.7+.45*.4);spect=(np.sqrt(.9/rho)-.8)/1.3; # rho is base loop radius above
ax.fill_between(h,0,1-h,color='#f3e7da');ax.fill_between(h,0,np.maximum(np.minimum(1-h,cap),0),color='#e2e9f4');ax.fill_between(h,0,np.maximum(np.minimum(np.minimum(1-h,cap),spect),0),color='#b9ded5',label='Joint feasible set');ax.plot(h,1-h,color=gray,label='Simplex');ax.plot(h,cap,color=blue,ls='--',label='Capability floor');ax.axhline(spect,color=orange,ls=':',label='Spectral bound');ax.set(xlim=(0,1),ylim=(0,1),xlabel='Hybrid share $h$',ylabel='Autonomous share $a$',aspect='equal');ax.legend(fontsize=7.5,loc='upper right')
n=4;beta=np.array([.65,.82,.72,.62,1.05,.92,.85,.68]);C=np.diag([1.05,1.15,1.1,1.0,1.2,1.2,1.25,1.05]);dvec=np.array([.02,.03,.04,.03,.12,.20,.32,.28]);EE=np.vstack([.25*np.eye(n),np.eye(n)]);Sigma=.4*np.ones((n,n))+.6*np.eye(n);M=C+.24*EE@Sigma@EE.T;gg=beta-dvec
obj=lambda z:.5*z@M@z-gg@z
radii=np.linspace(.44,.99,45);front=[]
for rr in radii:
    lim=(np.sqrt(rr/rho)-.8)/1.3
    cons=[{'type':'ineq','fun':lambda z:1-z[:n]-z[n:]},{'type':'ineq','fun':lambda z:.55*.7*(1-z[n:]-.35*z[:n])-.45*(.1+.4*z[n:])},{'type':'ineq','fun':lambda z:lim-z[n:].mean()}]
    out=minimize(obj,np.zeros(2*n),jac=lambda z:M@z-gg,bounds=[(0,1)]*(2*n),constraints=cons,method='SLSQP',options={'ftol':1e-11,'maxiter':500});assert out.success;front.append(-out.fun)
assert np.min(np.diff(front))>-1e-8;ax=axs[1];title(ax,'b','Conditional four-sector welfare frontier');ax.plot(radii,front,color=teal);ax.axvline(.9,color=orange,ls='--',label='Reference bound 0.90');ax.set(xlabel='Allowed maximum loop radius',ylabel='Maximum social surplus');ax.legend();checks['joint_frontier']={'radius':radii.tolist(),'welfare':front};save(fig,'proof_joint')
with open(R/'proof_checks.json','w') as f:json.dump(checks,f,indent=2)
