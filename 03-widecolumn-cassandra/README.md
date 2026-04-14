# Tutorial 3 — Wide-Column Stores with Apache Cassandra

**Time:** ~2–3 hours
**Prerequisites:** see [`../PREREQUISITES.md`](../PREREQUISITES.md).
This tutorial needs **~1 GB free RAM** for the JVM — close heavy apps first.

## Learning objectives

1. Explain the wide-column data model: tables made of rows addressed by a
   **partition key** plus zero-or-more **clustering keys**.
2. Use `cqlsh` to create keyspaces and tables, insert, and query.
3. Understand why Cassandra asks you to design a schema per **query**, not
   per **entity**.
4. Use Python's `cassandra-driver` to ingest and query time-series data.
5. Discuss the tradeoffs between Cassandra and SQL for IoT workloads.

## Domain

**IoT sensor readings.** We have ~50 sensors emitting temperature and humidity
measurements every few minutes. A typical query is
*"show me sensor 7's readings for today"*, which in wide-column terms means
*"read a slice of one wide row"*.

---

## 1. Install Apache Cassandra

Cassandra 4.x needs Java 11. We install both.

### macOS
```bash
brew install openjdk@11 cassandra
brew services start cassandra
```

### WSL Ubuntu
```bash
sudo apt install -y openjdk-11-jre-headless curl gnupg
# import GPG key using modern signed-by method (apt-key is deprecated)
curl -fsSL https://downloads.apache.org/cassandra/KEYS \
  | gpg --dearmor > /tmp/cassandra.gpg
sudo cp /tmp/cassandra.gpg /usr/share/keyrings/cassandra.gpg
echo "deb [signed-by=/usr/share/keyrings/cassandra.gpg] https://debian.cassandra.apache.org 41x main" \
  | sudo tee /etc/apt/sources.list.d/cassandra.list
sudo apt update
sudo apt install -y cassandra
sudo service cassandra start
```

Cassandra takes **30–60 seconds** to start.

### Verify
```bash
cqlsh -e "SELECT release_version FROM system.local;"
```

If you get a connection refused, wait 30 seconds and try again.

---

## 2. Core concept tour in `cqlsh`

```bash
cqlsh
```

```sql
-- 1. Create a keyspace (namespace for tables)
CREATE KEYSPACE IF NOT EXISTS iot
  WITH replication = {'class': 'SimpleStrategy', 'replication_factor': 1};

USE iot;

-- 2. Create a table tuned for "get all readings for a sensor in time order"
CREATE TABLE IF NOT EXISTS readings (
  sensor_id   int,
  ts          timestamp,
  temperature float,
  humidity    float,
  PRIMARY KEY (sensor_id, ts)
) WITH CLUSTERING ORDER BY (ts DESC);

-- PRIMARY KEY (sensor_id, ts) means:
--   sensor_id   = partition key   (determines the node / storage row)
--   ts          = clustering key  (determines order inside the row)

-- 3. Insert a few rows
INSERT INTO readings (sensor_id, ts, temperature, humidity)
  VALUES (1, '2026-04-14 10:00:00', 22.1, 55.0);
INSERT INTO readings (sensor_id, ts, temperature, humidity)
  VALUES (1, '2026-04-14 10:05:00', 22.3, 55.2);
INSERT INTO readings (sensor_id, ts, temperature, humidity)
  VALUES (2, '2026-04-14 10:00:00', 19.7, 60.1);

-- 4. Fast query — single partition, clustered range
SELECT * FROM readings WHERE sensor_id = 1;

-- 5. Slice by time inside one partition (efficient)
SELECT * FROM readings
  WHERE sensor_id = 1
    AND ts >= '2026-04-14 10:00:00'
    AND ts <  '2026-04-14 11:00:00';

-- 6. Try a cross-partition query (inefficient — Cassandra will warn you)
SELECT * FROM readings WHERE temperature > 22 ALLOW FILTERING;

-- "ALLOW FILTERING" means: I accept a full-table scan.
-- Production apps avoid this; instead they design a second table
-- whose partition key matches the query they want to serve.

-- 7. Exit
EXIT;
```

**Key idea (query-first design).** The table above is good at
*"readings for one sensor in time order"*. If you also need
*"readings above 22°C"*, you would create a second table, partitioned by a
temperature bucket, and write to both on insert. Denormalisation is normal
in Cassandra.

---

## 3. Set up Python

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 4. Load the dataset

```bash
python scripts/load_data.py
```

Creates the `iot` keyspace, the `readings` table, and inserts ~1000 synthetic
readings across 50 sensors over 24 hours.

## 5. Driver walkthrough

```bash
python scripts/queries.py
```

## 6. Analytical queries

```bash
python scripts/analytics.py
```

- Readings per sensor
- Per-sensor average temperature
- Demonstrates the efficient vs inefficient query patterns

---

## 7. Exercises

See [`exercises.md`](exercises.md). Instructor key in [`SOLUTIONS.md`](SOLUTIONS.md).

## 8. SQL comparison reflection (150–250 words)

In SQL you would have ONE `readings` table with an index on
`(sensor_id, ts)`. Why does Cassandra need you to think about the **partition
key** and sometimes duplicate data into multiple tables? What does Cassandra
give you in exchange?

## 9. Cleanup

See [`CLEANUP.md`](CLEANUP.md).
