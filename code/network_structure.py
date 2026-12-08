"""Spectral mechanism study: six matched-density synthetic ensembles.
Figure contract: equal density does not determine stability; mode localization predicts
infinitesimal protection leverage. Atlas + quantitative grid, white background,
PDF/SVG editable vectors and PNG previews; all panels map to archived graph arrays.
"""
from pathlib import Path
import numpy as np,pandas as pd,networkx as nx,json
from scipy.linalg import expm
from scipy.stats import spearmanr
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap,Normalize
from matplotlib.lines import Line2D
p=Path(__file__).resolve().parents[1];rng=np.random.default_rng(20261209)
n=120;m=351;types=['Random','Small world','Preferential attachment','Modular','Core–periphery','Spatial'];rows=[];graphs=[];examples={};checks=[]
pairs=np.array([(i,j) for i in range(n) for j in range(i+1,n)])
for typ in types:
 for rep in range(40):
  seed=int(rng.integers(2**31));coords=rng.uniform(0,1,(n,2))
  if typ=='Random':g=nx.gnm_random_graph(n,m,seed=seed)
  elif typ=='Small world':
   g=nx.watts_strogatz_graph(n,6,.12,seed=seed)
   while g.number_of_edges()>m:g.remove_edge(*list(g.edges)[int(rng.integers(g.number_of_edges()))])
  elif typ=='Preferential attachment':g=nx.barabasi_albert_graph(n,3,seed=seed)
  else:
   i,j=pairs.T
   if typ=='Modular':weights=np.where(i//30==j//30,12.,1.)
   elif typ=='Core–periphery':weights=np.where((i<20)&(j<20),12.,np.where((i<20)|(j<20),4.,.35))
   else:weights=np.exp(-np.linalg.norm(coords[i]-coords[j],axis=1)/.12)
   chosen=rng.choice(len(pairs),m,replace=False,p=weights/weights.sum());g=nx.Graph();g.add_nodes_from(range(n));g.add_edges_from(pairs[chosen])
  A=nx.to_numpy_array(g);W=A/5.85;ev,U=np.linalg.eigh(W);lam=ev[-1];v=abs(U[:,-1]);degree=A.sum(1);ids=np.argsort(degree)[-12:];spectral=np.argsort(v*v)[-12:]
  # Compare all topologies at the same relative distance below their own threshold.
  gain=.8/lam;R=np.linalg.solve(np.eye(n)-gain*W,np.eye(n));hub=int(np.argmax(degree));integral=R[:,hub].sum()
  # derivative for one node: W(eps)=D W D, D_ii=1-eps.
  eps=1e-6;D=np.ones(n);D[hub]-=eps;changed=W*D[:,None]*D[None,:];fd=(np.linalg.eigvalsh(changed)[-1]-lam)/eps;analytic=-2*lam*v[hub]**2
  checks.append(abs(fd-analytic));assert abs(fd-analytic)<1e-4
  assert np.allclose((np.eye(n)-gain*W)@R,np.eye(n),atol=1e-10)
  policies={}
  for name,targets in [('Random',rng.choice(n,12,replace=False)),('Degree',ids),('Spectral',spectral)]:
   d=np.ones(n);d[targets]=.5;lp=np.linalg.eigvalsh(W*d[:,None]*d[None,:])[-1];policies[name]=lam/lp
  rows.append(dict(topology=typ,replicate=rep,critical_gain=1/lam,participation=1/sum(v**4),hub_mass=v[hub]**2,normalized_integral=integral,degree_cv=degree.std()/degree.mean(),components=nx.number_connected_components(g),**{k+'_gain_ratio':val for k,val in policies.items()}))
  graphs.append(A.astype(np.uint8))
  if rep==0:examples[typ]=(g,v,coords,1/lam,1/sum(v**4))
df=pd.DataFrame(rows);df.to_csv(p/'results/network_structure.csv',index=False);np.savez_compressed(p/'results/network_structure_graphs.npz',adjacency=np.stack(graphs))
summary=df.groupby('topology',sort=False).median(numeric_only=True);summary.to_csv(p/'results/network_structure_summary.csv')
(p/'results/network_structure_checks.json').write_text(json.dumps({'seed':20261209,'graphs':240,'nodes':n,'edges':m,'max_derivative_error':max(checks),'normalization':'mean degree 5.85; shock gain=0.8/lambda_max','all_resolvent_residuals_below_1e-10':True},indent=2));print(summary.to_string())
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'pdf.fonttype':42,'svg.fonttype':'none','axes.spines.top':False,'axes.spines.right':False,'axes.labelcolor':'#244456','text.color':'#17384b','xtick.color':'#385665','ytick.color':'#385665'})
cmap=LinearSegmentedColormap.from_list('signal',['#d8edf0','#67b8c3','#247b99','#243c72','#cc774d']);norm=Normalize(0,.15)
def save(fig,name):
 for ext in ['pdf','svg','png']:fig.savefig(p/'figures'/f'{name}.{ext}',bbox_inches='tight',dpi=220)
 plt.close(fig)
fig,axs=plt.subplots(2,3,figsize=(11,7.7));fig.subplots_adjust(left=.02,right=.88,top=.86,bottom=.09,hspace=.35,wspace=.08)
for k,(typ,(g,v,coords,gc,pr)) in enumerate(examples.items()):
 ax=axs.flat[k]
 if typ=='Spatial':pos={i:coords[i] for i in range(n)}
 elif typ=='Modular':
  pos={};centers=np.array([[-1,-1],[-1,1],[1,-1],[1,1]])
  for group in range(4):
   local=nx.spring_layout(g.subgraph(range(group*30,(group+1)*30)),seed=17,scale=.65)
   pos.update({i:xy+centers[group] for i,xy in local.items()})
 else:pos=nx.kamada_kawai_layout(g)
 sizes=17+430*v*v;nx.draw_networkx_edges(g,pos,ax=ax,edge_color='#6e98a8',width=.55,alpha=.22)
 nx.draw_networkx_nodes(g,pos,ax=ax,node_size=sizes*2.5,node_color=v*v,cmap=cmap,vmin=0,vmax=.15,alpha=.10,linewidths=0)
 nx.draw_networkx_nodes(g,pos,ax=ax,node_size=sizes,node_color=v*v,cmap=cmap,vmin=0,vmax=.15,edgecolors='white',linewidths=.45)
 ax.set_title(f'{chr(97+k)}  {typ}',loc='left',fontsize=11,fontweight='bold',pad=12);ax.text(.5,-.08,f'$g_c$ = {gc:.2f}    •    effective mode size = {pr:.0f}',ha='center',transform=ax.transAxes,fontsize=9);ax.axis('off');ax.margins(.12)
cax=fig.add_axes([.92,.29,.015,.42]);fig.colorbar(plt.cm.ScalarMappable(norm=norm,cmap=cmap),cax=cax,label='Dominant-mode mass  $v_i^2$',extend='max')
fig.text(.02,.975,'NETWORK ARCHITECTURE',fontsize=16,fontweight='bold');fig.text(.02,.94,'120 nodes · 351 edges · identical mean coupling · first seeded realization',fontsize=10,color='#57717e');fig.text(.02,.015,'Node area and colour encode spectral importance; spatial positions are synthetic. Other positions show layout only.',fontsize=9)
save(fig,'network_atlas')
colors=['#437d9e','#75a9ae','#bd7854','#8770a2','#344b77','#8e9f65'];fig,axs=plt.subplots(1,3,figsize=(12,4.2),layout='constrained')
for j,typ in enumerate(types):
 sub=df[df.topology==typ];y=5-j
 for ax,key in zip(axs[:2],['critical_gain','participation']):
  q=np.quantile(sub[key],[.05,.5,.95]);ax.plot([q[0],q[2]],[y,y],color=colors[j],lw=3,alpha=.55);ax.scatter(q[1],y,s=40,color=colors[j],edgecolor='white',zorder=3)
 for pol,marker,offset in [('Random','o',-.15),('Degree','s',0),('Spectral','D',.15)]:axs[2].scatter(sub[pol+'_gain_ratio'].median(),y+offset,marker=marker,s=32,color=colors[j])
for j,ax in enumerate(axs):ax.set(yticks=range(6),yticklabels=list(reversed(types)) if j==0 else [],ylim=(-.5,5.5));ax.grid(axis='x',alpha=.12);ax.set_axisbelow(True)
axs[0].set(xlabel='Critical gain',title='a  Stability margin');axs[1].set(xlabel='Effective mode size',title='b  Spectral localization');axs[2].set(xlabel='Protected / baseline critical gain',title='c  Equal node-budget protection');axs[2].axvline(1,color='#aebbc2',ls=':',lw=1)
axs[2].legend(handles=[Line2D([],[],marker=m,ls='',color='#365166',label=k) for k,m in [('Random','o'),('Degree','s'),('Spectral','D')]],loc='upper center',bbox_to_anchor=(.5,-.18),ncol=3,fontsize=8)
save(fig,'network_structure_comparison')
# Beautify the existing ECDF with common x limits and step interpolation.
old=pd.read_csv(p/'results/network_topology.csv');fig,axs=plt.subplots(1,3,figsize=(10.5,3.8),layout='constrained')
for ax,typ in zip(axs,types[:3]):
 for pol,col in zip(old.policy.unique(),['#c07850','#729bb4','#187b80']):
  values=np.sort(old.loc[(old.topology==typ)&(old.policy==pol),'critical_gain']);ax.step(values,np.arange(1,41)/40,where='post',label=pol,color=col,lw=2)
 ax.set(xlim=(.52,1.15),ylim=(0,1.02),title=typ,xlabel='Critical coupling gain');ax.grid(alpha=.12)
axs[0].set_ylabel('Fraction of realizations');axs[1].legend(loc='upper center',bbox_to_anchor=(.5,-.23),ncol=3,fontsize=9);save(fig,'network_topologies')
