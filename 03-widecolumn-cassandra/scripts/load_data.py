# Author: netlabcode
# License: MIT
"""Create keyspace + table and insert ~1000 sensor readings."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "dataset"))

from cassandra.cluster import Cluster
from generate import generate

CREATE_KS = """
CREATE KEYSPACE IF NOT EXISTS iot
  WITH replication = {'class': 'SimpleStrategy', 'replication_factor': 1};
"""
CREATE_TBL = """
CREATE TABLE IF NOT EXISTS iot.readings (
  sensor_id   int,
  ts          timestamp,
  temperature float,
  humidity    float,
  PRIMARY KEY (sensor_id, ts)
) WITH CLUSTERING ORDER BY (ts DESC);
"""
INSERT = """INSERT INTO iot.readings (sensor_id, ts, temperature, humidity)
            VALUES (?, ?, ?, ?)"""


def main():
    cluster = Cluster(["127.0.0.1"])
    session = cluster.connect()
    session.execute(CREATE_KS)
    session.execute(CREATE_TBL)
    session.execute("TRUNCATE iot.readings")

    insert = session.prepare(INSERT)
    rows = generate()
    for r in rows:
        session.execute(insert, (r["sensor_id"], r["ts"],
                                 r["temperature"], r["humidity"]))
    print(f"Inserted {len(rows)} readings into iot.readings")
    cluster.shutdown()


if __name__ == "__main__":
    main()
