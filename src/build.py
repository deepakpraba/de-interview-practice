import json, sys
sys.path.insert(0, '.')
from problems_sql import SQL
from problems_py import PY
from problems_design import DESIGN
TOPICS = {
 "SQL-JOIN":"Joins","SQL-AGG":"Aggregation","SQL-WIN":"Window functions","SQL-CTE":"CTEs and subqueries","SQL-DEDUP":"Deduplication",
 "SQL-NULL":"NULLs and cleaning","SQL-DATE":"Dates and time","SQL-GAPS":"Gaps and islands","SQL-PIVOT":"Pivoting","SQL-FUNNEL":"Retention and funnels",
 "SQL-PERF":"Query performance","SQL-TEXT":"String functions","SQL-SET":"Set operations","SQL-RECUR":"Recursive CTEs","SQL-JSON":"JSON in SQL","SQL-READ":"Predict the output",
 "PY-AGG":"Grouping in Python","PY-PARSE":"Parsing JSON, CSV, logs","PY-CLEAN":"Validation and quarantine","PY-DEDUP":"Dedup with tiebreaks","PD-CORE":"pandas core",
 "PY-SESS":"Sessionization in Python","PY-ETL":"Small ETL functions","PY-INCR":"Backfill-safe increments","PY-MEM":"Memory-aware processing","DSA-HASH":"Hash maps and sorting","DSA-MISC":"Other DSA",
 "PIPE-UPSERT":"Incremental loads and upserts","PIPE-SCD":"Slowly changing dimensions","PIPE-IDEM":"Idempotency","PIPE-DQ":"Data quality checks","PIPE-LATE":"Late data","PIPE-CDC":"Change data capture","PIPE-SCHEMA":"Schema evolution",
 "MOD-STAR":"Star schema","MOD-NORM":"Normalization","MOD-SCD":"Modeling history","MOD-EVENT":"Event modeling","MOD-KEYS":"Keys and relationships",
 "DBG-SQL":"Debug SQL","DBG-PY":"Debug Python","DBG-PIPE":"Debug pipelines",
 "Q-WH":"Warehousing concepts","Q-ETL":"ETL, ELT and pipeline patterns","Q-ORCH":"Orchestration (Airflow)","Q-STREAM":"Streaming and Kafka","Q-FMT":"File and table formats",
 "Q-DQ":"Data quality and observability","Q-CLOUD":"Cloud data services","Q-DBT":"dbt","Q-DIST":"Distributed systems basics","Q-GOV":"Security and governance",
 "SPK-DF":"Spark DataFrame API","SPK-EXEC":"Spark execution model","SPK-JOIN":"Spark joins","SPK-SKEW":"Data skew","SPK-PART":"Spark partitioning","SPK-MR":"Spark vs MapReduce",
 "DES-BATCH":"Batch pipeline design","DES-STREAM":"Streaming design","DES-LAKE":"Data lake design","DES-DQ":"Monitoring design","DES-SCALE":"Scaling a job",
}
order = ["sql-never-ordered","sql-duplicate-ids","sql-confirm-rate","sql-missing-fields","sql-top3-category","sql-mom-revenue","sql-latest-record","sql-login-streak",
 "sql-mgmt-chain","sql-upsert-batch","sql-scd2","sql-star-schema","sql-debug-fanout",
 "py-count-events","py-flatten-orders","py-validate-quarantine","py-dedup-tiebreak","pd-segment-revenue","des-batch-warehouse"]
allp = {p["id"]: p for p in SQL + PY + DESIGN}
assert set(order) == set(allp), set(allp) ^ set(order)
for p in allp.values():
    for t in p["topics"]: assert t in TOPICS, t
import duckdb, datetime, math
from sqlsplit import split_sql
def cell(v):
    if isinstance(v, datetime.datetime): return v.strftime("%Y-%m-%d %H:%M:%S")
    if isinstance(v, datetime.date): return v.isoformat()
    if isinstance(v, float) and math.isnan(v): return None
    return v
for p in allp.values():
    if p["lang"] != "sql": continue
    con = duckdb.connect()
    for st in split_sql(p["setup"]): con.execute(st)
    prev = []
    for t in p["tables"]:
        desc = con.execute(f"DESCRIBE {t}").fetchall()
        rows = con.execute(f"SELECT * FROM {t}").fetchall()
        prev.append({"name": t, "schema": [[d[0], d[1].lower()] for d in desc], "cols": [d[0] for d in desc], "rows": [[cell(v) for v in r] for r in rows]})
    p["preview"] = prev
probs = json.dumps([allp[i] for i in order]).replace("<", "\\u003c")
from quiz import Q
quiz, seen = [], {}
for t, q, opts, ans, why in Q:
    assert t in TOPICS, t
    seen[t] = seen.get(t, 0) + 1
    quiz.append({"id": f"{t}-{seen[t]}", "topic": t, "q": q, "opts": opts, "ans": ans, "why": why})
out = open("template_gh.html").read().replace("__PROBLEMS__", probs).replace("__QUIZ__", json.dumps(quiz).replace("<", "\\u003c")).replace("__TOPICS__", json.dumps(TOPICS).replace("<", "\\u003c"))
open("../index.html", "w").write(out)
print(len(out), "bytes written to ../index.html")
