import duckdb, json, sys, datetime, math
sys.path.insert(0,'.')
from problems_sql import SQL
from problems_py import PY

def norm(v):
    if isinstance(v,float): return None if math.isnan(v) else round(v,4)
    if isinstance(v,(datetime.date,datetime.datetime)): return v.isoformat()
    if isinstance(v,dict): return {str(k):norm(x) for k,x in v.items()}
    if isinstance(v,(list,tuple)): return [norm(x) for x in v]
    try:
        import pandas as pd, numpy as np
        if isinstance(v,pd.DataFrame):
            return {"cols":list(map(str,v.columns)),"rows":[[norm(x.item() if hasattr(x,'item') else x) for x in r] for r in v.astype(object).where(v.notna(),None).values.tolist()]}
    except ImportError: pass
    return v

from sqlsplit import split_sql

def run_sql(p, code, times=1):
    con = duckdb.connect()
    for st in split_sql(p['setup']): con.execute(st)
    for _ in range(times):
        for st in split_sql(code): res = con.execute(st).fetchall()
    if p.get('check'):
        return [norm(con.execute(q).fetchall()) for q in p['check']]
    return norm(res)

ok=True
for p in SQL:
    try:
        ref = run_sql(p, p['solution'], 2 if p.get('run_twice') else 1)
        once = run_sql(p, p['solution'], 1)
        if p.get('run_twice') and ref!=once: print("NOT IDEMPOTENT", p['id']); ok=False
        print(p['id'], json.dumps(ref)[:300])
        if p.get('kind')=='debug':
            bad = run_sql(p, p['starter'])
            print('   buggy starter:', json.dumps(bad)[:200], 'DIFFERENT' if bad!=ref else 'SAME!!')
    except Exception as e:
        print("FAIL", p['id'], e); ok=False

for p in PY:
    ns={}; exec(p['setup'],ns); exec(p['solution'],ns); r=eval(p['call'],ns)
    print(p['id'], json.dumps(norm(r), default=str)[:300])
    ns={}; exec(p['setup'],ns); exec(p['starter'],ns); r2=eval(p['call'],ns)
    print('   starter same as ref?', norm(r2)==norm(r))
print("ALL OK" if ok else "PROBLEMS")
