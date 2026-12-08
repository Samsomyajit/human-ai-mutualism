import numpy as np, matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
from pathlib import Path
out=Path(__file__).resolve().parents[1]/'figures'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(11,4.6),layout='constrained')
C=np.array([[0,.6,.4,0],[.4,0,.6,0],[0,.5,0,.5],[.4,0,.6,0]])
for ax,g,label in zip(axs,[.8,1.3],['Governed coupling  $g=0.8$','Amplified coupling  $g=1.3$']):
    xy=np.array([[np.cos(t),np.sin(t)] for t in np.linspace(0,2*np.pi,4,endpoint=False)])
    for i in range(4):
        for j in range(4):
            if C[i,j]:
                p,q=xy[j],xy[i]
                ax.add_patch(FancyArrowPatch(p*.82,q*.82,arrowstyle='-|>',mutation_scale=11,linewidth=1+2*C[i,j]*g,color='#7b8292',alpha=.65,connectionstyle='arc3,rad=.12'))
    ax.scatter(xy[:,0],xy[:,1],s=760,c=['#174d67']*4 if g<1 else ['#b14938']*4,edgecolors='white',linewidths=2,zorder=3)
    for i,(x,y) in enumerate(xy):ax.text(x,y,f'S{i+1}',ha='center',va='center',color='white',weight='bold',zorder=4)
    ax.set(xlim=(-1.45,1.45),ylim=(-1.35,1.35),aspect='equal',title=label);ax.axis('off')
    ax.text(0,-1.29, f'Loop radius ≈ {0.6699705725*g*g:.3f}  '+('(< 1: stable)' if g<1 else '(> 1: unstable)'),ha='center',color='#174d67' if g<1 else '#b14938',weight='bold')
fig.suptitle('Illustrative four-sector feedback geometry',fontsize=15,weight='bold')
fig.savefig(out/'network_geometry.pdf',bbox_inches='tight')
