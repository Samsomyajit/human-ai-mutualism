"""Independent file/arithmetic audit of the newly added empirical evidence."""
from pathlib import Path
import csv,json,hashlib,math
p=Path(__file__).resolve().parents[1];n=0
for folder in ['market','creativity','industry_network']:
 d=p/'data'/folder
 for m in json.loads((d/'manifest.json').read_text()):
  assert hashlib.sha256((d/m['file']).read_bytes()).hexdigest()==m['sha256'];n+=1
for row in csv.DictReader((p/'results/market/fact_provenance.csv').open()):
 j=json.loads((p/'data/market'/f"{row['ticker']}_companyfacts.json").read_text());facts=j['facts']['us-gaap'][row['tag']]['units']['USD'];assert any(str(x.get('accn'))==row['accn'] and x.get('start')==row['start'] and x.get('end')==row['end'] and float(x['val'])==float(row['val']) for x in facts);n+=1
for r in csv.DictReader((p/'results/market/fundamentals.csv').open()):
 if r['capex']:
  a,b,c=map(float,[r['revenue'],r['cfo'],r['capex']]);assert math.isclose(float(r['cash_residual']),b-c,abs_tol=.01);assert math.isclose(float(r['capex_cfo']),c/b,rel_tol=1e-10);n+=2
for r in csv.DictReader((p/'results/market/valuation_scenarios.csv').open()):
 g=float(r['required_growth']);rate=float(r['discount']);h=float(r['terminal_growth']);T=int(r['horizon']);v=sum((1+g)**t/(1+rate)**t for t in range(1,T+1))+(1+g)**T*(1+h)/(rate-h)/(1+rate)**T;assert math.isclose(v,float(r['payout_multiple']),rel_tol=1e-9);n+=1
meta=json.loads((p/'data/creativity/dryad_files_metadata.json').read_text());digest=next(x['digest'] for x in meta['_embedded']['stash:files'] if x['path'].endswith('.zip'));assert hashlib.sha256((p/'data/creativity/GenAI_creativity_scripts.zip').read_bytes()).hexdigest()==digest;n+=1
# Use a separate Excel reader path for the signed use-table arithmetic.
import openpyxl
w=openpyxl.load_workbook(p/'data/industry_network/Use_SUT_Framework_2017_DET.xlsx',data_only=True,read_only=True)['2017'];rows=list(w.values);errors=[]
for col in range(2,404):
 value=sum(float(rows[i][col] or 0) for i in range(6,408));total=float(rows[408][col] or 0);errors.append(abs(value-total));assert abs(value-total)<=13;n+=1
out={'independent_checks_passed':n,'bea_max_rounding_residual_million':max(errors),'financial_provenance_matches_archived_facts':True,'creativity_mirror_matches_dryad_digest':True,'valuation_formula_matches_scenarios':True}
(p/'results/added_evidence_verification.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
