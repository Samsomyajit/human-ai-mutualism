"""Archived SEC fundamentals and vendor-adjusted prices; descriptive, no causal bubble test."""
from pathlib import Path
import json,hashlib,datetime
import numpy as np,pandas as pd
from scipy.optimize import brentq
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parents[1];d=p/'data/market';out=p/'results/market';out.mkdir(exist_ok=True)
for m in json.loads((d/'manifest.json').read_text()):assert hashlib.sha256((d/m['file']).read_bytes()).hexdigest()==m['sha256']
metrics={'revenue':['RevenueFromContractWithCustomerExcludingAssessedTax','Revenues','SalesRevenueNet'],'cfo':['NetCashProvidedByUsedInOperatingActivities'],'capex':['PaymentsToAcquirePropertyPlantAndEquipment','PaymentsToAcquireProductiveAssets']}
rows=[];audit=[]
for f in sorted(d.glob('*_companyfacts.json')):
 ticker=f.name.split('_')[0];tags=json.loads(f.read_text())['facts']['us-gaap']
 for year in range(2019,2026):
  row={'ticker':ticker,'end_year':year};ends=[]
  for metric,keys in metrics.items():
   candidates=[]
   for priority,key in enumerate(keys):
    for x in tags.get(key,{}).get('units',{}).get('USD',[]):
     if x.get('form') not in ['10-K','10-K/A'] or x.get('filed','9999')>'2026-12-07' or not x.get('start'):continue
     duration=(datetime.date.fromisoformat(x['end'])-datetime.date.fromisoformat(x['start'])).days
     if 330<=duration<=400 and int(x['end'][:4])==year:candidates.append(dict(x,tag=key,priority=priority))
   if not candidates:
    row[metric]=np.nan;row[metric+'_tag']='MISSING';continue
   # Latest filing wins; standard narrower tag wins only at equal filing date.
   x=sorted(candidates,key=lambda x:(x['filed'],-x['priority'],x['end'],x.get('frame','')))[-1]
   row[metric]=x['val'];row[metric+'_tag']=x['tag'];ends.append((x['start'],x['end']))
   audit.append(dict(ticker=ticker,year=year,metric=metric,**{k:x[k] for k in ['start','end','filed','accn','tag','val']}))
  assert len(set(ends))==1,(ticker,year,ends)
  row['start'],row['end']=ends[0];row['cash_residual']=row['cfo']-row['capex'];row['capex_revenue']=row['capex']/row['revenue'];row['capex_cfo']=row['capex']/row['cfo'];rows.append(row)
df=pd.DataFrame(rows);df.to_csv(out/'fundamentals.csv',index=False);pd.DataFrame(audit).to_csv(out/'fact_provenance.csv',index=False)
prices={};price_audit=[]
for f in sorted(d.glob('*_prices.json')):
 ticker=f.name.split('_')[0];j=json.loads(f.read_text())['chart']['result'][0];dt=pd.to_datetime(j['timestamp'],unit='s',utc=True).tz_convert('America/New_York').date
 s=pd.Series(j['indicators']['adjclose'][0]['adjclose'],index=pd.to_datetime(dt),name=ticker).dropna();s=s.loc['2019-12-31':'2025-12-31'];assert s.index.is_unique and (s>0).all();prices[ticker]=s
 price_audit.append({'ticker':ticker,'first':str(s.index[0].date()),'last':str(s.index[-1].date()),'n':len(s),'currency':j['meta']['currency'],'split_events':j.get('events',{}).get('splits',{})})
px=pd.DataFrame(prices).dropna();assert len(px)>1400;px.to_csv(out/'adjusted_prices.csv');monthly=px.resample('ME').last();ret=monthly.pct_change().dropna();ret.to_csv(out/'monthly_returns.csv')
returns=[]
for t in px:
 cum=px[t]/px[t].iloc[0];returns.append(dict(ticker=t,start=str(px.index[0].date()),end=str(px.index[-1].date()),adjusted_return_pct=(cum.iloc[-1]-1)*100,annualized_monthly_volatility=ret[t].std(ddof=1)*np.sqrt(12),maximum_drawdown=(cum/cum.cummax()-1).min(),correlation_SPY=ret[t].corr(ret.SPY)))
pd.DataFrame(returns).to_csv(out/'return_summary.csv',index=False)
# Explicit normalized payout valuation, not CFO-capex fair value.
def value(g,r=.10,h=.03,T=10):
 t=np.arange(1,T+1);return np.sum((1+g)**t/(1+r)**t)+(1+g)**T*(1+h)/(r-h)/(1+r)**T
scenarios=[]
for r in [.08,.10,.12]:
 for multiple in [25,50,100]:scenarios.append(dict(discount=r,terminal_growth=.03,horizon=10,payout_multiple=multiple,required_growth=brentq(lambda g:value(g,r)-multiple,-.5,1)))
pd.DataFrame(scenarios).to_csv(out/'valuation_scenarios.csv',index=False)
# Independent arithmetic, source benchmark and deterministic transformations.
assert len(df)==56 and not df.duplicated(['ticker','end_year']).any()
ms=df[(df.ticker=='MSFT')&(df.end_year==2025)].iloc[0];assert ms.capex==64551000000 and ms.cfo==136162000000
assert np.allclose((1+ret).prod(),monthly.iloc[-1]/monthly.iloc[0])
checks={'annual_records':len(df),'price_observations':len(px),'monthly_returns':len(ret),'fact_records':len(audit),'microsoft_2025_cashflow_benchmark_passed':True,'compound_return_identity_passed':True,'asof':'2026-12-07','observed_period_ends':'2019–2025','price_audit':price_audit};(out/'checks.json').write_text(json.dumps(checks,indent=2))
base=df.pivot(index='ticker',columns='end_year',values='capex_cfo');print('CAPEX / CFO\n',base[[2019,2022,2025]].round(4));print('RETURNS\n',pd.DataFrame(returns).round(3).to_string(index=False));print('SCENARIOS\n',pd.DataFrame(scenarios).round(4).to_string(index=False))
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'pdf.fonttype':42,'svg.fonttype':'none','axes.spines.top':False,'axes.spines.right':False})
colors={'MSFT':'#246b8e','AMZN':'#c88c48','GOOGL':'#559c91','META':'#7772a6','NVDA':'#8f994f','ISRG':'#b77089','ROK':'#657582','BSX':'#b66047','SPY':'#111111'}
fig,axs=plt.subplots(1,2,figsize=(10.5,4.5),layout='constrained')
for i,t in enumerate(['MSFT','AMZN','GOOGL','META','NVDA','ISRG','ROK','BSX']):
 vals=base.loc[t];axs[0].plot([vals[2022]*100,vals[2025]*100],[7-i]*2,color=colors[t],lw=2);axs[0].scatter(vals[2022]*100,7-i,color='white',edgecolor=colors[t],s=36,zorder=3);axs[0].scatter(vals[2025]*100,7-i,color=colors[t],s=36,zorder=4)
 axs[1].plot(px.index,px[t]/px[t].iloc[0],color=colors[t],lw=1.2,label=t)
axs[0].axvline(100,color='#b3bfc4',ls=':',lw=1);axs[0].set(yticks=range(8),yticklabels=list(reversed(['MSFT','AMZN','GOOGL','META','NVDA','ISRG','ROK','BSX'])),xlabel='Cash investment / operating cash flow (%)',title='a  Reinvestment pressure: 2022 → 2025');axs[0].text(.01,-.20,'Open: 2022 year-end   Filled: 2025 year-end',transform=axs[0].transAxes,fontsize=8)
axs[1].plot(px.index,px.SPY/px.SPY.iloc[0],color='black',ls='--',lw=1.5,label='SPY');axs[1].set(yscale='log',ylabel='Vendor-adjusted price index (31 Dec 2019 = 1)',title='b  Observed equity-price paths');axs[1].legend(ncol=3,fontsize=8,frameon=False,loc='upper left');axs[1].grid(axis='y',alpha=.15)
fig.savefig(p/'figures/market_evidence.pdf',bbox_inches='tight');fig.savefig(p/'figures/market_evidence.png',dpi=180,bbox_inches='tight');plt.close(fig)
fig,ax=plt.subplots(figsize=(6.5,3.5),layout='constrained')
for r,c in zip([.08,.10,.12],['#599c99','#265f86','#b98155']):
 gs=np.linspace(0,.4,120);ax.plot(gs*100,[value(g,r) for g in gs],label=f'Discount rate {r:.0%}',color=c,lw=2)
ax.set(xlabel='First-ten-year annual payout growth (%)',ylabel='Value / current distributable payout',ylim=(0,180));ax.legend(frameon=False);ax.grid(alpha=.15);fig.savefig(p/'figures/valuation_scenarios.pdf');plt.close(fig)
