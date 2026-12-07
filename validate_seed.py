"""Standard-library validation of the synthetic demo fixture, not an app test."""
import json
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
from datetime import timezone, timedelta

p = Path(__file__).resolve().parents[1] / 'sample_data' / 'seed.json'
d = json.loads(p.read_text(encoding='utf-8'))
assert d['synthetic'] is True
try:
    tz = ZoneInfo('Europe/Istanbul')
except ZoneInfoNotFoundError:  # fixed offset valid for this specific 2026 fixture
    tz = timezone(timedelta(hours=3))
today = datetime.fromisoformat(d['as_of']).astimezone(tz).date()
collections = ['departments','people','work_items','stakeholders','actions','work_updates','meetings','decisions','dependencies','history_events']
for k in collections:
    ids = [x['id'] for x in d[k]]
    assert len(ids) == len(set(ids)), f'duplicate {k}'
D = {x['id'] for x in d['departments']}; P = {x['id'] for x in d['people']}
W = {x['id']: x for x in d['work_items']}; M = {x['id']: x for x in d['meetings']}
for x in d['people']: assert x['department_id'] in D
for x in W.values():
    assert x['owner_id'] is None or x['owner_id'] in P
    assert x['type'] in {'project','routine','request','other'}
    assert x['status'] in {'new','in_progress','waiting','blocked','completed','cancelled'}
    assert x['progress_pct'] is None or (x['type']=='project' and 0 <= x['progress_pct'] <= 100)
    assert bool(x['completed_at']) == (x['status']=='completed')
    assert not x['archived_at'] or x['status'] in {'completed','cancelled'}
    assert x['stakeholder_state'] in {'unknown','partial','reviewed'} and x['dependency_state'] in {'unknown','partial','reviewed'}
    assert not (x.get('started_on') and x['due_date']) or x['started_on'] <= x['due_date']
for k in ['stakeholders','actions','work_updates','meetings','decisions','history_events']:
    for x in d[k]: assert x['work_id'] in W, (k,x)
roles=set()
for x in d['stakeholders']:
    assert bool(x['person_id']) != bool(x['department_id'])
    assert x['person_id'] is None or x['person_id'] in P
    assert x['department_id'] is None or x['department_id'] in D
    assert x['role'] in {'responsible','contributor','decision_maker','impacted','informed'}
    key=(x['work_id'],x['person_id'],x['department_id'],x['role']); assert key not in roles; roles.add(key)
for x in d['actions']:
    assert x['owner_id'] is None or x['owner_id'] in P
    assert x['status'] in {'open','in_progress','completed','cancelled'}
    assert bool(x['completed_at']) == (x['status']=='completed')
    assert not (W[x['work_id']]['status'] in {'completed','cancelled'} and x['status'] in {'open','in_progress'})
for x in d['decisions']:
    assert x['owner_id'] is None or x['owner_id'] in P
    assert x['meeting_id'] is None or M[x['meeting_id']]['work_id']==x['work_id']
    assert x['status'] in {'pending','approved','rejected'}
    assert bool(x['decided_at']) == (x['status']!='pending')
    assert not (W[x['work_id']]['status'] in {'completed','cancelled'} and x['status']=='pending')
E={i:set() for i in W}
for x in d['dependencies']:
    a,b=x['predecessor_id'],x['successor_id']; assert a in W and b in W and a!=b and b not in E[a]; E[a].add(b)
def visit(n, path):
    assert n not in path, 'cycle'
    for m in E[n]: visit(m, path|{n})
for n in W: visit(n,set())
active={i for i,x in W.items() if not x['archived_at'] and x['status'] not in {'completed','cancelled'}}
def overdue(x): return bool(x['due_date'] and date.fromisoformat(x['due_date'])<today)
metrics={
 'active':len(active),
 'overdue_works':sum(overdue(W[i]) for i in active),
 'pending_decisions':sum(x['work_id'] in active and x['status']=='pending' for x in d['decisions']),
 'stale':sum(bool(W[i]['last_business_update_at']) and (today-datetime.fromisoformat(W[i]['last_business_update_at']).astimezone(tz).date()).days>7 for i in active),
 'unknown_update':sum(not W[i]['last_business_update_at'] for i in active),
 'overdue_actions':sum(x['work_id'] in active and x['status'] in {'open','in_progress'} and overdue(x) for x in d['actions'])
}
assert metrics=={'active':4,'overdue_works':1,'pending_decisions':1,'stale':1,'unknown_update':1,'overdue_actions':1}, metrics
assert E['W01']=={'W02'} and E['W02']=={'W03'}
print('PASS: synthetic fixture IDs, references, statuses, graph and AC21 metrics')
print(json.dumps(metrics,ensure_ascii=False))
