# Exercises — Cassandra

Use `cqlsh` or a Python script.

1. How many readings does **sensor 10** have?
2. What are the **latest 3 readings** of sensor 10?
3. Write a query that returns sensor 5's readings **between 08:00 and 12:00**.
4. Why does `SELECT * FROM readings WHERE ts > '2026-04-14 12:00:00';`
   require `ALLOW FILTERING`? What would a production-grade design do instead?
5. **Design task.** You also need to serve
   *"show me all high-temperature alerts on a given day"*. Propose a second
   table: pick its partition key and clustering key, and write the `CREATE TABLE`.
6. Short answer: what does "query-first schema design" mean, in your own words?
