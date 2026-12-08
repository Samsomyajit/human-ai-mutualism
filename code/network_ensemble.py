"""Reproducible synthetic sensitivity ensemble; no observed network data."""
import json
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parents[1]
A=np.diag([1,1.1,.9,1.2]); D=np.diag([1.1,.9,1.2,1]); B=.8*np.eye(4)
C=.9*np.array([[0,.6,.4,0],[.4,0,.6,0],[0,.5,0,.5],[.4,0,.6,0]])
rng=np.random.default_rng(20261207); n=20000
# Multiplicative 20% uncertainty in each positive nonzero coupling entry.
mask=C>0; radii=np.empty(n)
for k in range(n):
    Cp=C.copy(); Cp[mask]*=rng.uniform(.8,1.2,mask.sum())
    Bp=B*np.diag(rng.uniform(.8,1.2,4))
    radii[k]=max(abs(np.linalg.eigvals(np.linalg.solve(A,Bp)@np.linalg.solve(D,Cp))))
gc=1/np.sqrt(radii)
grid=np.linspace(.75,1.45,150)
prob=np.array([np.mean(g*g*radii>=1) for g in grid])
summary={'seed':20261207,'draws':n,'uncertainty':'independent uniform multipliers 0.8 to 1.2 on nonzero B and C entries','base_radius':float(max(abs(np.linalg.eigvals(np.linalg.solve(A,B)@np.linalg.solve(D,C))))),'critical_gain_quantiles_05_50_95':np.quantile(gc,[.05,.5,.95]).tolist(),'instability_probability_g_1_2':float(np.mean(1.2**2*radii>=1)),'instability_probability_g_1_3':float(np.mean(1.3**2*radii>=1))}
(root/'results/network_ensemble.json').write_text(json.dumps(summary,indent=2))
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42})
fig,ax=plt.subplots(1,2,figsize=(10,3.7),layout='constrained')
ax[0].hist(gc,bins=55,color='#18758b',alpha=.9,edgecolor='white',linewidth=.2,density=True)
ax[0].axvline(1.22172127,color='#ae4c39',lw=2,ls='--',label='Nominal threshold')
ax[0].set(xlabel='Critical gain $g_c$',ylabel='Density',title='A  Threshold uncertainty');ax[0].legend(frameon=False)
ax[1].plot(grid,prob,color='#ae4c39',lw=2.5)
ax[1].fill_between(grid,0,prob,color='#ae4c39',alpha=.1)
ax[1].axhline(.5,color='#78828a',lw=.8,ls=':')
ax[1].set(xlabel='Coupling gain $g$',ylabel='Fraction of unstable draws',ylim=(0,1.02),title='B  Robustness curve')
for a in ax:a.spines[['top','right']].set_visible(False)
fig.savefig(root/'figures/network_ensemble.pdf',bbox_inches='tight')
print(json.dumps(summary,indent=2))
