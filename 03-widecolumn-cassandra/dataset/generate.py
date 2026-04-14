# Author: netlabcode
# License: MIT
"""Generate ~1000 sensor readings across 50 sensors over 24 hours."""
import random
from datetime import datetime, timedelta


def generate(n_sensors: int = 50, n_readings: int = 1000, seed: int = 42):
    rng = random.Random(seed)
    start = datetime(2026, 4, 14, 0, 0, 0)
    rows = []
    for _ in range(n_readings):
        sid = rng.randint(1, n_sensors)
        ts = start + timedelta(minutes=rng.randint(0, 24 * 60 - 1))
        rows.append({
            "sensor_id": sid,
            "ts": ts,
            "temperature": round(18 + rng.random() * 12, 2),   # 18-30 C
            "humidity":    round(40 + rng.random() * 40, 2),   # 40-80 %
        })
    return rows


if __name__ == "__main__":
    rows = generate()
    print(f"{len(rows)} rows, first three:")
    for r in rows[:3]:
        print(f"  {r}")
