"""Synthetic matched-density topology experiment; fixed seed, no empirical calibration."""
from pathlib import Path
import numpy as np,networkx as nx,pandas as pd,json
from scipy.linalg import expm
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parents[1];rng=np.random.default_rng(20261208);N=120;rows=[];examples={}
for typ in ['Random','Small world','Preferential attachment']:
 for rep in range(40):
  seed=int(rng.integers(2**31));g=nx.gnm_random_graph(N,351,seed=seed) if typ=='Random' else nx.watts_strogatz_graph(N,6,.12,seed=seed) if typ=='Small world' else nx.barabasi_albert_graph(N,3,seed=seed)
  # Exactly 351 undirected edges for all three ensembles.
  while g.number_of_edges()>351:g.remove_edge(*list(g.edges)[int(rng.integers(g.number_of_edges()))])
  A=nx.to_numpy_array(g);A/=351*2/N;lam=np.linalg.eigvalsh(A)[-1];hub=np.argmax(A.sum(0));shocks=np.zeros(N);shocks[hub]=1
  for policy in ['Baseline','Random protection','Hub protection']:
   W=A.copy()
   if policy!='Baseline':
    ids=rng.choice(N,12,replace=False) if policy=='Random protection' else np.argsort(A.sum(0))[-12:]
    W[ids,:]*=.5;W[:,ids]*=.5
   ev,U=np.linalg.eigh(W);gc=1/ev[-1];J=.65*W-np.eye(N);vals=.65*ev-1
   ts=np.linspace(0,20,101);states=(U@(np.exp(vals[:,None]*ts)*(U.T@shocks)[:,None])).T
   assert np.all(states>=-1e-10)
   assert np.allclose(states[-1],expm(J*20)@shocks,atol=1e-9)
   rows.append(dict(topology=typ,replicate=rep,policy=policy,critical_gain=gc,load_auc=np.trapezoid(states.sum(1),ts),terminal_load=states[-1].sum(),edges=g.number_of_edges()))
   if rep==0 and policy=='Baseline':examples[typ]=(g,states,ts)
df=pd.DataFrame(rows);df.to_csv(p/'results/network_topology.csv',index=False)
summary=df.groupby(['topology','policy']).agg(median_critical_gain=('critical_gain','median'),median_auc=('load_auc','median')).round(5);summary.to_csv(p/'results/network_topology_summary.csv');print(summary)
plt.rcParams.update({'font.size':10,'pdf.fonttype':42})
fig,axs=plt.subplots(2,3,figsize=(13,8),layout='constrained')
for j,(typ,(g,st,ts)) in enumerate(examples.items()):
 pos=nx.spring_layout(g,seed=17);deg=np.array([g.degree(i) for i in g]);nx.draw_networkx_edges(g,pos,ax=axs[0,j],alpha=.15,width=.65,edge_color='#547a8b');nx.draw_networkx_nodes(g,pos,ax=axs[0,j],node_size=12+4*deg,node_color=st[10],cmap='magma',vmin=0,vmax=max(x[1][10].max() for x in examples.values()),linewidths=.2,edgecolors='white');axs[0,j].set_title(typ);axs[0,j].axis('off')
 for pol,c in zip(df.policy.unique(),['#b45636','#6b91a6','#12867e']):
  v=df[(df.topology==typ)&(df.policy==pol)].critical_gain.sort_values();axs[1,j].plot(v,np.arange(1,41)/40,label=pol,color=c,lw=2)
 axs[1,j].set(xlabel='Critical coupling gain',ylabel='Empirical cumulative fraction',ylim=(0,1));axs[1,j].spines[['top','right']].set_visible(False)
fig.colorbar(plt.cm.ScalarMappable(norm=plt.Normalize(0,max(x[1][10].max() for x in examples.values())),cmap='magma'),ax=axs[0,:].tolist(),shrink=.65,label='Node distress at time 2')
axs[1,1].legend(loc='upper center',bbox_to_anchor=(.5,-.2),ncol=3,frameon=False)
fig.savefig(p/'figures/network_topologies.pdf',bbox_inches='tight');plt.close(fig)
fig,ax=plt.subplots(figsize=(8,4),layout='constrained')
for typ,(g,st,ts) in examples.items():ax.semilogy(ts,st.sum(1),label=typ,lw=2)
ax.set(xlabel='Dimensionless time',ylabel='Total distress (unit initial shock)',title='Matched-density networks under identical coupling (g = 0.65)');ax.legend(frameon=False);fig.savefig(p/'figures/network_transients.pdf');plt.close(fig)
