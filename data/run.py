"""Loads the CSVs, runs sql/ in DuckDB, checks the results and writes data/results.json.
Run: pip install duckdb && python data/run.py
"""
import json, pathlib, duckdb
ROOT = pathlib.Path(__file__).parent.parent
db = duckdb.connect()
MONEY = ["Work Done", "Billed", "Unbilled"]
for f in sorted((ROOT / "data").glob("*.csv")):
    head = f.open().readline().strip().split(",")
    fix = ", ".join(f'"{c}"::DECIMAL(14,2) AS "{c}"' for c in head if c in MONEY)
    db.execute(f"CREATE TABLE {f.stem.lower().replace(' ', '_')} AS SELECT * {f'REPLACE ({fix})' if fix else ''} FROM read_csv('{f}', sample_size=-1)")
sql = lambda n: (ROOT / "sql" / n).read_text()
db.execute(sql("01_model.sql"))
one = lambda s: float(db.execute(s).fetchone()[0] or 0)
def rows(name):
    c = db.execute(sql(name)); cols = [d[0] for d in c.description]
    return [{k: v if isinstance(v, (str, int)) or v is None else round(float(v), 4) for k, v in zip(cols, r)} for r in c.fetchall()]
branches, stages, money = rows("02_on_time_by_branch.sql"), rows("03_late_orders_by_stage.sql"), rows("04_unbilled_work.sql")[0]
late = sum(b["past_due"] for b in branches)
checks = [
  ["Late orders by branch equal late orders by stage", late, sum(s["late_orders"] for s in stages)],
  ["Late orders from the due dates equal the report's stored aging", late, one("""SELECT COUNT(*) FROM orders JOIN aging USING ("AgingKey") WHERE "Aging Status" = 'Past Due'""")],
  ["Unbilled equals work done minus work billed, on matched jobs", money["unbilled"], one("""SELECT SUM("Work Done" - "Billed") FROM billing JOIN billing_match USING ("ResultKey") WHERE "Billing Match" = 'Matched'""")],
  ["Matched rows plus rows left out equal every billing row", one("SELECT COUNT(*) FROM billing"), one("SELECT COUNT(*) FROM matched_billing") + one("SELECT COUNT(*) FROM billing WHERE \"ResultKey\" > 1")],
  ["Order count before and after joining every dimension", one("SELECT COUNT(*) FROM orders"), one("""SELECT COUNT(*) FROM orders JOIN branch USING ("BranchKey") JOIN order_type USING ("TypeKey") JOIN stage USING ("StageKey")
     JOIN team USING ("TeamKey") JOIN aging USING ("AgingKey") JOIN log_match USING ("MatchKey") JOIN job USING ("JobKey")""")],
]
for n, a, b in checks: assert abs(a - b) < .005, (n, a, b)
res = {"by_branch": branches, "late_by_stage": stages, "billing": money, "checks": checks}
(ROOT / "data/results.json").write_text(json.dumps(res, indent=1)); print(json.dumps(res, indent=1))
