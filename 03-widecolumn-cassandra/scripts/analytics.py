# Author: netlabcode
# License: MIT
"""Per-sensor analytics done client-side (Cassandra does not aggregate across partitions cheaply)."""
from collections import defaultdict
from cassandra.cluster import Cluster

session = Cluster(["127.0.0.1"]).connect("iot")

totals = defaultdict(lambda: {"n": 0, "sum_t": 0.0, "max_t": -1e9, "min_t": 1e9})

for row in session.execute("SELECT sensor_id, temperature FROM readings"):
    s = totals[row.sensor_id]
    s["n"] += 1
    s["sum_t"] += row.temperature
    s["max_t"] = max(s["max_t"], row.temperature)
    s["min_t"] = min(s["min_t"], row.temperature)

print(f"{'sensor':>6}  {'n':>4}  {'avg':>6}  {'min':>6}  {'max':>6}")
for sid in sorted(totals)[:10]:
    s = totals[sid]
    print(f"  {sid:>4}  {s['n']:>4}  {s['sum_t']/s['n']:>6.2f}  "
          f"{s['min_t']:>6.2f}  {s['max_t']:>6.2f}")

print(f"\n...and so on for all {len(totals)} sensors.")
print("\nNote: we aggregated *in Python* by reading all rows. "
      "Cassandra is optimised for ingestion + partition reads, "
      "not cross-partition analytics.")
