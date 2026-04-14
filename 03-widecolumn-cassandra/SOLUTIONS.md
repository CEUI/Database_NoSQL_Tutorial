# Solutions — Cassandra (instructor key)

1. ```sql
   SELECT count(*) FROM iot.readings WHERE sensor_id = 10;
   ```

2. ```sql
   SELECT * FROM iot.readings WHERE sensor_id = 10 LIMIT 3;
   ```
   (Table is already in DESC order by `ts`.)

3. ```sql
   SELECT ts, temperature FROM iot.readings
     WHERE sensor_id = 5
       AND ts >= '2026-04-14 08:00:00'
       AND ts <  '2026-04-14 12:00:00';
   ```

4. Because `ts` alone is not a partition key. Cassandra would have to visit
   *every* partition on *every* node to answer. A production design creates a
   second table partitioned by a time bucket (e.g. day) so the query hits
   exactly one partition.

5. ```sql
   CREATE TABLE iot.alerts_by_day (
     day         date,
     ts          timestamp,
     sensor_id   int,
     temperature float,
     PRIMARY KEY (day, ts, sensor_id)
   ) WITH CLUSTERING ORDER BY (ts DESC);
   ```
   Writes go to both `readings` and `alerts_by_day` when temperature exceeds
   the threshold.

6. Model tables around the **queries** the app will run. Denormalise and
   duplicate data so each query reads exactly one partition. Opposite of
   the relational "one entity = one table, joins glue them together".
