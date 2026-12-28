"""Project 7: Supply Chain & Delivery SLA Intelligence Pipeline.
NOTE: Uses a deterministic synthetic dataset (5,000 simulated orders, seed=20261228).
Clearly labeled as CONCEPTUAL / ILLUSTRATIVE — NOT a real client engagement.
"""
import csv, json, sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def parse_queries(path):
    blocks = {}
    name, buf = None, []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("-- @query:"):
            if name and buf:
                blocks[name] = "\n".join(buf).strip()
            name = line.split(":", 1)[1].strip()
            buf = []
        elif name:
            buf.append(line)
    if name and buf:
        blocks[name] = "\n".join(buf).strip()
    return blocks

def main():
    con = sqlite3.connect(":memory:")
    con.row_factory = sqlite3.Row
    con.execute("""
        CREATE TABLE shipments (
            order_id TEXT PRIMARY KEY,
            order_month TEXT,
            region TEXT,
            carrier TEXT,
            category TEXT,
            promised_days REAL,
            actual_days REAL,
            on_time INTEGER,
            delay_reason TEXT,
            order_value_usd REAL,
            shipping_cost_usd REAL,
            data_label TEXT
        )
    """)
    with (ROOT / "supply_chain_5000_synthetic.csv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    con.executemany(
        "INSERT INTO shipments VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
        [(r["order_id"], r["order_month"], r["region"], r["carrier"], r["category"],
          float(r["promised_days"]), float(r["actual_days"]), int(r["on_time"]),
          r["delay_reason"], float(r["order_value_usd"]), float(r["shipping_cost_usd"]),
          r["data_label"]) for r in rows]
    )
    qs = parse_queries(ROOT / "analytical_queries.sql")
    out = {k: [dict(r) for r in con.execute(sql).fetchall()] for k, sql in qs.items()}
    out["meta"] = {"dataset": "synthetic_5000_orders", "seed": 20261228, "is_real_client": False}
    return out

if __name__ == "__main__":
    print(json.dumps(main(), indent=2))
