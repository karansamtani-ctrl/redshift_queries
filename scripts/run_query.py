"""Run a .sql file against Redshift and save the result as CSV.

Credentials come only from environment variables (set as GitHub Actions
secrets) -- never put them in this file or anywhere in the repo.
"""
import argparse
import csv
import os
import sys
from pathlib import Path

import redshift_connector


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("query_file")
    parser.add_argument("--out", default="results/output.csv")
    parser.add_argument("--limit", type=int, default=100_000)
    args = parser.parse_args()

    sql_path = Path(args.query_file)
    if not sql_path.is_file() or sql_path.suffix != ".sql":
        print(f"Not a .sql file: {sql_path}", file=sys.stderr)
        return 1
    sql = sql_path.read_text().strip().rstrip(";")

    missing = [v for v in ("REDSHIFT_HOST", "REDSHIFT_DB", "REDSHIFT_USER",
                           "REDSHIFT_PASSWORD") if not os.environ.get(v)]
    if missing:
        print(f"Missing secrets: {', '.join(missing)}", file=sys.stderr)
        return 1

    conn = redshift_connector.connect(
        host=os.environ["REDSHIFT_HOST"],
        port=int(os.environ.get("REDSHIFT_PORT") or 5439),
        database=os.environ["REDSHIFT_DB"],
        user=os.environ["REDSHIFT_USER"],
        password=os.environ["REDSHIFT_PASSWORD"],
        timeout=60,
    )
    try:
        conn.read_only = True  # guard against accidental writes
        cur = conn.cursor()
        cur.execute(sql)
        cols = [d[0] for d in cur.description] if cur.description else []
        rows = cur.fetchmany(args.limit) if cols else []
    finally:
        conn.close()

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(cols)
        w.writerows(rows)

    print(f"Saved {len(rows)} rows x {len(cols)} columns to {out}")
    for r in rows[:20]:  # preview in the job log
        print(r)
    return 0


if __name__ == "__main__":
    sys.exit(main())
