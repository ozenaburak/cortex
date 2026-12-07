"""Fixture-only checks, not a production importer."""
import csv, json, math
from datetime import date, datetime
from pathlib import Path
root=Path(__file__).resolve().parents[1]/"sample_data"
doc=json.loads((root/"metric_definitions.json").read_text(encoding="utf-8"))
assert doc["synthetic"] is True
metrics={x["id"]:x for x in doc["definitions"]}
assert len(metrics)==len(doc["definitions"])
seen=set()
with (root/"metrics.csv").open(encoding="utf-8",newline="") as f:
 for r in csv.DictReader(f):
  m=metrics[r["metric_id"]]; start=date.fromisoformat(r["period_start"]); end=date.fromisoformat(r["period_end"])
  assert start<=end
  key=(m["id"],start,end); assert key not in seen; seen.add(key)
  values=[float(r[k]) for k in ("target","actual") if r[k]]
  assert values and all(math.isfinite(v) and v>=0 for v in values)
  if m["unit"]=="percent": assert all(v<=100 for v in values)
  if r["observed_at"]: assert datetime.fromisoformat(r["observed_at"]).tzinfo
assert len(seen)==7
print(f"OK: {len(metrics)} synthetic definitions, {len(seen)} unique observations")
