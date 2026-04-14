# Author: netlabcode
# License: MIT
"""Driver walkthrough — mirrors the cqlsh tour."""
from cassandra.cluster import Cluster

session = Cluster(["127.0.0.1"]).connect("iot")

# 1. All readings for sensor 1 (single-partition scan, fast)
print("Sensor 1 readings (first 5):")
rows = session.execute("SELECT ts, temperature, humidity FROM readings "
                       "WHERE sensor_id=%s LIMIT 5", (1,))
for r in rows:
    print(f"  {r.ts}  temp={r.temperature}  hum={r.humidity}")

# 2. Time-slice on sensor 7
print("\nSensor 7, first 6 hours:")
rows = session.execute(
    "SELECT ts, temperature FROM readings "
    "WHERE sensor_id=%s AND ts >= %s AND ts < %s",
    (7, "2026-04-14 00:00:00", "2026-04-14 06:00:00"),
)
for r in rows:
    print(f"  {r.ts}  {r.temperature}")

# 3. Count readings for sensor 3
n = session.execute("SELECT count(*) FROM readings WHERE sensor_id=%s",
                    (3,)).one()[0]
print(f"\nSensor 3 has {n} readings")

# 4. Intentionally inefficient — full table scan (ALLOW FILTERING)
print("\nHigh-temperature readings (ALLOW FILTERING — for demo only):")
rows = session.execute(
    "SELECT sensor_id, ts, temperature FROM readings "
    "WHERE temperature > 28 ALLOW FILTERING"
)
for i, r in enumerate(rows):
    if i >= 5: break
    print(f"  sensor {r.sensor_id}  {r.ts}  {r.temperature}")
