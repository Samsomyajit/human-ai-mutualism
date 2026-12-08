"""Restore pinned public aggregate inputs and verify hashes. Does not fetch private records."""
from pathlib import Path
import requests,json,hashlib
root=Path(__file__).resolve().parents[1]/'data/empirical'
for row in json.loads((root/'manifest.json').read_text()):
 p=root/row['path']
 if p.exists() and hashlib.sha256(p.read_bytes()).hexdigest()==row['sha256']:continue
 response=requests.get(row['url'],timeout=60);response.raise_for_status()
 assert hashlib.sha256(response.content).hexdigest()==row['sha256'],f"Hash mismatch: {row['path']}"
 p.parent.mkdir(exist_ok=True,parents=True);p.write_bytes(response.content)
print('All pinned empirical inputs present and hash-verified.')
