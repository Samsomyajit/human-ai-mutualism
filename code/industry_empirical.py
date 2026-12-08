"""BEA purchaser-price commodity-use network; no false industry adjacency or supply multiplier."""
from pathlib import Path
import pandas as pd,numpy as np,json,hashlib
import matplotlib.pyplot as plt
import networkx as nx
p=Path(__file__).resolve().parents[1];d=p/'data/industry_network';d.mkdir(exist_ok=True);out=p/'results/industry_network';out.mkdir(exist_ok=True)
f=d/'Use_SUT_Framework_2017_DET.xlsx';raw=pd.read_excel(f,sheet_name='2017',header=None)
assert raw.iloc[5,404]=='T001' and raw.iloc[408,0]=='T005'
industries=raw.iloc[5,2:404].astype(str).to_numpy();names=raw.iloc[4,2:404].astype(str).to_numpy();commodities=raw.iloc[6:408,0].astype(str).to_numpy();cnames=raw.iloc[6:408,1].astype(str).to_numpy()
U=raw.iloc[6:408,2:404].apply(pd.to_numeric,errors='coerce').fillna(0).to_numpy(float);inputs=pd.to_numeric(raw.iloc[408,2:404]).to_numpy(float);output=pd.to_numeric(raw.loc[raw[0]=='T018'].iloc[0,2:404]).to_numpy(float);va=pd.to_numeric(raw.loc[raw[0]=='VABAS'].iloc[0,2:404]).to_numpy(float)
assert (output>=0).all();column_residual=U.sum(0)-inputs;accounting=inputs+va-output
assert abs(column_residual).max()<=35 and abs(accounting).max()<=2
# Preserve signed raw table; positive-use projection explicitly excludes seven negative adjustments.
Up=np.maximum(U,0);total=Up.sum(0);valid=total>0;P=np.divide(Up,total[None,:],out=np.zeros_like(Up),where=total[None,:]>0);E=np.divide(Up,output[None,:],out=np.zeros_like(Up),where=output[None,:]>0)
digital=np.array([c.startswith(('3341','3344','5112','5182','5415')) for c in commodities]);dig=E[digital].sum(0);eff=np.divide(1,(P*P).sum(0),out=np.zeros(len(total)),where=total>0)
rows=[]
for j,c in enumerate(industries):
 top=np.argmax(P[:,j]);rows.append(dict(code=c,industry=names[j],gross_output_million=output[j],positive_inputs_million=total[j],intermediate_inputs_million=inputs[j],digital_input_per_output=dig[j],effective_commodity_count=eff[j],largest_commodity=cnames[top],largest_input_share=P[top,j],signed_adjustment_million=U[:,j][U[:,j]<0].sum()))
res=pd.DataFrame(rows);res.to_csv(out/'industry_profiles.csv',index=False);pd.DataFrame(U,index=commodities,columns=industries).to_csv(out/'signed_commodity_use.csv');np.savez_compressed(out/'input_exposures.npz',intensity=E,shares=P,industry_codes=industries,commodity_codes=commodities)
# E.T E is direct cost covariance under unit independent commodity-price disturbances.
C=E.T@E;assert np.linalg.eigvalsh(C).min()>-1e-12;assert np.allclose(np.diag(C),(E*E).sum(0))
selected=['334111','334413','511200','518200','541511','541512','541300','339112','334510','621500','622000','333242'];sel=res.set_index('code').loc[selected];sel.to_csv(out/'selected_industries.csv');print(sel[['industry','digital_input_per_output','effective_commodity_count']].round(5).to_string())
check={'year':2017,'industries':len(industries),'commodity_rows':len(commodities),'max_column_rounding_residual_million':float(abs(column_residual).max()),'max_accounting_residual_million':float(abs(accounting).max()),'negative_cells':int((U<0).sum()),'negative_mass_million':float(U[U<0].sum()),'positive_mass_million':float(Up.sum()),'zero_input_profiles':int((~valid).sum()),'digital_commodity_codes':commodities[digital].tolist(),'digital_bundle_definition':'3341*,3344*,5112*,5182*,5415*: broad ICT input purchases, not AI usage','covariance_identity_passed':True};(out/'checks.json').write_text(json.dumps(check,indent=2));print(json.dumps(check,indent=2))
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'pdf.fonttype':42,'axes.spines.top':False,'axes.spines.right':False})
short={'334111':'Electronic computers','334413':'Semiconductors','511200':'Software publishing','518200':'Data hosting','541511':'Custom programming','541512':'Systems design','541300':'Architecture & engineering','339112':'Surgical instruments','334510':'Electromedical equipment','621500':'Diagnostic laboratories','622000':'Hospitals','333242':'Semiconductor machinery'}
fig,axs=plt.subplots(1,2,figsize=(10,4.8),layout='constrained');ys=np.arange(len(sel))
axs[0].barh(ys,sel.digital_input_per_output*100,color='#328797');axs[0].set(yticks=ys,yticklabels=[short[c] for c in selected],xlabel='Broad ICT purchases / gross output (%)',title='a  Direct measured input exposure');axs[0].invert_yaxis()
axs[1].scatter(sel.effective_commodity_count,ys,color='#b77a4e',s=35);axs[1].set(yticks=ys,yticklabels=[],xlabel='Effective number of input commodity categories',title='b  Input-profile concentration');axs[1].invert_yaxis();axs[1].grid(axis='x',alpha=.15)
fig.savefig(p/'figures/industry_exposure.pdf',bbox_inches='tight');fig.savefig(p/'figures/industry_exposure.png',dpi=180,bbox_inches='tight');plt.close(fig)
# Symmetric visualization projection, not an observed interindustry transaction graph.
Q=P[:,valid];Q/=np.linalg.norm(Q,axis=0)[None,:];S=Q.T@Q;np.fill_diagonal(S,0);keep=np.where(valid)[0];G=nx.Graph();G.add_nodes_from(range(len(keep)))
for j in range(len(keep)):
 for i in np.argsort(S[j])[-3:]:
  if S[j,i]>0:G.add_edge(j,int(i),weight=float(S[j,i]))
components=sorted(nx.connected_components(G),key=len,reverse=True);pos=nx.spring_layout(G.subgraph(components[0]),seed=20261208,k=.16,iterations=300,weight='weight',scale=1)
for ci,nodes in enumerate(components[1:]):
 local=nx.circular_layout(G.subgraph(nodes),scale=.11);pos.update({n:xy+np.array([1.65, .85-ci*.33]) for n,xy in local.items()})
palette=['#669da9','#bd8f61','#8584aa','#76a083','#bc818b','#687d9b'];groups=[]
for j in keep:
 code=industries[j];groups.append(0 if code.startswith(('31','32','33')) else 1 if code.startswith(('11','21','22','23')) else 2 if code.startswith(('51','54')) else 3 if code.startswith(('61','62')) else 4 if code.startswith(('48','49','42','44','45')) else 5)
fig,ax=plt.subplots(figsize=(10,7.5));nx.draw_networkx_edges(G,pos,ax=ax,edge_color='#73909d',alpha=.15,width=.45);nx.draw_networkx_nodes(G,pos,ax=ax,node_color=[palette[g] for g in groups],node_size=15+95*dig[keep]/max(dig[keep]),edgecolors='white',linewidths=.3)
labels={int(np.where(keep==np.where(industries==c)[0][0])[0][0]):short[c] for c in ['334111','511200','518200','541300','339112','622000']}
for li,(j,label) in enumerate(labels.items()):
 x,y=pos[j];tx=-1.28 if li<3 else 1.05;ty=.98-(li%3)*.40;ax.annotate(label,(x,y),xytext=(tx,ty),textcoords='data',ha='right' if li<3 else 'left',fontsize=8,bbox=dict(boxstyle='round,pad=.2',fc='white',ec='none',alpha=.9),arrowprops=dict(arrowstyle='-',color='#54717d',lw=.6))
from matplotlib.lines import Line2D
ax.legend(handles=[Line2D([],[],marker='o',ls='',color=palette[k],label=name) for k,name in enumerate(['Manufacturing','Resources & construction','Information & professional','Education & health','Trade & transport','Other services & government'])],loc='lower center',bbox_to_anchor=(.5,-.06),ncol=3,frameon=False,fontsize=8);ax.set_title('Observed input-profile network · United States, 2017',loc='left',fontsize=14,fontweight='bold');ax.set_xlim(-2.0,2.0);ax.set_ylim(-1.2,1.3);ax.axis('off');fig.savefig(p/'figures/industry_profile_network.pdf',bbox_inches='tight');fig.savefig(p/'figures/industry_profile_network.png',dpi=180,bbox_inches='tight');plt.close(fig)
