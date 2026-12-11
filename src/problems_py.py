PY = []

PY.append(dict(
 id="py-count-events", title="Count events per user and type in one pass", lang="python", difficulty="Easy",
 topics=["PY-AGG"],
 prompt="""<p><code>solve(events)</code> receives an <strong>iterator</strong> of event dicts like <code>{"user_id": 7, "event_type": "click", "ts": "..."}</code>. In production it streams from a file that doesn't fit in memory, so you can only loop over it once.</p>
<p>Return a dict of dicts: <code>{user_id: {event_type: count}}</code>.</p>""",
 setup="""events = [
  {"user_id": 1, "event_type": "view", "ts": "2026-09-01T10:00:00"},
  {"user_id": 1, "event_type": "click", "ts": "2026-09-01T10:00:05"},
  {"user_id": 2, "event_type": "view", "ts": "2026-09-01T10:01:00"},
  {"user_id": 1, "event_type": "view", "ts": "2026-09-01T10:02:00"},
  {"user_id": 3, "event_type": "purchase", "ts": "2026-09-01T10:03:00"},
  {"user_id": 2, "event_type": "view", "ts": "2026-09-01T10:04:00"},
  {"user_id": 2, "event_type": "click", "ts": "2026-09-01T10:04:10"},
  {"user_id": 1, "event_type": "purchase", "ts": "2026-09-01T10:05:00"},
]""",
 call="solve(iter(events))",
 starter="def solve(events):\n    counts = {}\n    for e in events:\n        pass\n    return counts\n",
 solution="""from collections import defaultdict

def solve(events):
    counts = defaultdict(lambda: defaultdict(int))
    for e in events:
        counts[e["user_id"]][e["event_type"]] += 1
    return {u: dict(c) for u, c in counts.items()}""",
 hints=["An iterator is used up after one loop. Calling len() or list() twice won't work.","collections.defaultdict or dict.get(key, 0) + 1 avoids checking for missing keys."],
 unordered=False))

PY.append(dict(
 id="py-flatten-orders", title="Flatten nested JSON orders into rows", lang="python", difficulty="Easy",
 topics=["PY-PARSE"],
 prompt="""<p><code>solve(raw)</code> receives a list of JSON strings, one order each, with a nested <code>customer</code> object and an <code>items</code> list. Return a list of flat dict rows, one per item:</p>
<p><code>{"order_id", "customer_id", "country", "sku", "qty", "line_total"}</code> where <code>line_total = qty * price</code> rounded to 2 decimals.</p>
<p><code>country</code> can be missing (use <code>None</code>). Orders with no items produce no rows. Row order doesn't matter.</p>""",
 setup="""raw = [
  '{"order_id": "A1", "customer": {"id": 7, "country": "US"}, "items": [{"sku": "K-1", "qty": 2, "price": 9.99}, {"sku": "M-4", "qty": 1, "price": 25.0}]}',
  '{"order_id": "A2", "customer": {"id": 8}, "items": [{"sku": "K-1", "qty": 1, "price": 9.99}]}',
  '{"order_id": "A3", "customer": {"id": 7, "country": "US"}, "items": []}',
  '{"order_id": "A4", "customer": {"id": 9, "country": "DE"}, "items": [{"sku": "Z-9", "qty": 3, "price": 1.1}]}'
]""",
 call="solve(raw)",
 starter="import json\n\ndef solve(raw):\n    rows = []\n    for line in raw:\n        order = json.loads(line)\n    return rows\n",
 solution="""import json

def solve(raw):
    rows = []
    for line in raw:
        o = json.loads(line)
        cust = o.get("customer") or {}
        for it in o.get("items", []):
            rows.append({
                "order_id": o["order_id"],
                "customer_id": cust.get("id"),
                "country": cust.get("country"),
                "sku": it["sku"],
                "qty": it["qty"],
                "line_total": round(it["qty"] * it["price"], 2),
            })
    return rows""",
 hints=["Loop over orders, then over each order's items, and copy the parent fields onto every item row.","dict.get('country') returns None when the key is missing instead of raising KeyError."],
 unordered=True))

PY.append(dict(
 id="py-validate-quarantine", title="Validate records and quarantine bad rows", lang="python", difficulty="Medium",
 topics=["PY-CLEAN"],
 prompt="""<p><code>solve(rows)</code> receives CSV rows as dicts of strings. Validate and convert each one:</p>
<ul><li><code>id</code>: required integer.</li><li><code>email</code>: required, must contain <code>@</code>; strip spaces and lowercase it.</li>
<li><code>amount</code>: optional float; an empty string becomes <code>None</code>.</li><li><code>created_at</code>: required date in <code>YYYY-MM-DD</code> form; keep it as a <code>datetime.date</code>.</li></ul>
<p>Return <code>{"valid": [converted rows], "rejected_ids": [raw id strings of bad rows]}</code>, both in input order. One bad row must not stop the batch.</p>""",
 setup="""rows = [
  {"id": "1", "email": " Ava@X.com ", "amount": "19.99", "created_at": "2026-10-01"},
  {"id": "2", "email": "ben@x.com", "amount": "", "created_at": "2026-10-02"},
  {"id": "x3", "email": "cy@x.com", "amount": "5", "created_at": "2026-10-03"},
  {"id": "4", "email": "no-at-sign", "amount": "7.5", "created_at": "2026-10-04"},
  {"id": "5", "email": "eli@x.com", "amount": "abc", "created_at": "2026-10-05"},
  {"id": "6", "email": "fay@x.com", "amount": "12", "created_at": "2026-13-01"},
  {"id": "7", "email": "gus@x.com", "amount": "0", "created_at": "2026-10-07"},
  {"id": "", "email": "hal@x.com", "amount": "1", "created_at": "2026-10-08"},
]""",
 call="solve(rows)",
 starter="from datetime import date\n\ndef solve(rows):\n    valid, rejected = [], []\n    for r in rows:\n        pass\n    return {\"valid\": valid, \"rejected_ids\": rejected}\n",
 solution="""from datetime import date

def solve(rows):
    valid, rejected = [], []
    for r in rows:
        try:
            email = r["email"].strip().lower()
            if "@" not in email:
                raise ValueError("bad email")
            valid.append({
                "id": int(r["id"]),
                "email": email,
                "amount": float(r["amount"]) if r["amount"].strip() else None,
                "created_at": date.fromisoformat(r["created_at"]),
            })
        except (ValueError, KeyError):
            rejected.append(r.get("id"))
    return {"valid": valid, "rejected_ids": rejected}""",
 hints=["Wrap each row's conversion in try/except so one failure only rejects that row.","date.fromisoformat() raises ValueError for impossible dates like month 13, and float('') raises too, so check for empty amount first."],
 unordered=False))

PY.append(dict(
 id="py-dedup-tiebreak", title="Dedup events with tiebreak rules", lang="python", difficulty="Medium",
 topics=["PY-DEDUP"],
 prompt="""<p>An at-least-once queue delivered some events more than once. <code>solve(events)</code> must keep one event per <code>event_id</code>:</p>
<ol><li>The latest <code>ingested_at</code> wins (ISO timestamp strings).</li><li>On a tie, prefer the one where <code>updated_by</code> is not <code>None</code>.</li><li>Still tied: keep the one that appeared first.</li></ol>
<p>Return the kept events sorted by <code>event_id</code>.</p>""",
 setup="""events = [
  {"event_id": "e1", "payload": "a", "ingested_at": "2026-11-01T10:00:00", "updated_by": None},
  {"event_id": "e2", "payload": "b", "ingested_at": "2026-11-01T10:00:00", "updated_by": "svc"},
  {"event_id": "e1", "payload": "a2", "ingested_at": "2026-11-01T10:05:00", "updated_by": None},
  {"event_id": "e3", "payload": "c", "ingested_at": "2026-11-01T11:00:00", "updated_by": None},
  {"event_id": "e3", "payload": "c-fixed", "ingested_at": "2026-11-01T11:00:00", "updated_by": "ops"},
  {"event_id": "e2", "payload": "b-old", "ingested_at": "2026-11-01T09:00:00", "updated_by": "svc"},
  {"event_id": "e4", "payload": "d1", "ingested_at": "2026-11-01T12:00:00", "updated_by": "x"},
  {"event_id": "e4", "payload": "d2", "ingested_at": "2026-11-01T12:00:00", "updated_by": "y"},
]""",
 call="solve(events)",
 starter="def solve(events):\n    best = {}\n    for e in events:\n        pass\n    return sorted(best.values(), key=lambda e: e[\"event_id\"])\n",
 solution="""def solve(events):
    best = {}
    def rank(e):
        return (e["ingested_at"], e["updated_by"] is not None)
    for e in events:
        k = e["event_id"]
        if k not in best or rank(e) > rank(best[k]):
            best[k] = e
    return sorted(best.values(), key=lambda e: e["event_id"])""",
 hints=["Keep a dict of the best event seen so far per event_id, and replace it only when the new one is strictly better.","Build a comparable tuple: (ingested_at, updated_by is not None). Use > rather than >= so the first one wins a full tie."],
 unordered=False))

PY.append(dict(
 id="pd-segment-revenue", title="Revenue by customer segment in pandas", lang="python", difficulty="Easy",
 topics=["PD-CORE"], packages=["pandas"],
 prompt="""<p><code>solve(orders, customers)</code> receives two pandas DataFrames. Return a DataFrame with columns <code>segment</code>, <code>revenue</code>, <code>orders</code>:</p>
<ul><li>Exclude orders with <code>status == "refunded"</code>.</li><li>Orders from customers not in <code>customers</code>, or with a missing segment, go to segment <code>"Unknown"</code>.</li>
<li><code>orders</code> is the number of distinct <code>order_id</code>s. Sort by revenue, highest first.</li></ul>""",
 setup="""import pandas as pd
orders = pd.DataFrame({
  "order_id": [1, 2, 3, 4, 5, 6, 7, 8],
  "customer_id": [10, 11, 10, 12, 13, 99, 11, 12],
  "amount": [120.0, 80.0, 40.0, 300.0, 55.0, 20.0, 60.0, 15.0],
  "status": ["paid", "paid", "refunded", "paid", "paid", "paid", "paid", "paid"],
})
customers = pd.DataFrame({
  "customer_id": [10, 11, 12, 13],
  "segment": ["SMB", "SMB", "Enterprise", None],
})""",
 call="solve(orders, customers)",
 starter="import pandas as pd\n\ndef solve(orders, customers):\n    df = orders.merge(customers, on=\"customer_id\", how=\"left\")\n    return df\n",
 solution="""import pandas as pd

def solve(orders, customers):
    df = orders[orders["status"] != "refunded"].merge(customers, on="customer_id", how="left")
    df["segment"] = df["segment"].fillna("Unknown")
    out = (df.groupby("segment", as_index=False)
             .agg(revenue=("amount", "sum"), orders=("order_id", "nunique"))
             .sort_values("revenue", ascending=False)
             .reset_index(drop=True))
    return out""",
 hints=["A left merge keeps orders whose customer is missing; their segment comes back as NaN.","groupby(...).agg(revenue=('amount','sum'), orders=('order_id','nunique')) builds both columns at once."],
 unordered=False))
