# Solutions — Neo4j (instructor key)

1. ```cypher
   MATCH (u:User)  RETURN count(u);
   MATCH (m:Movie) RETURN count(m);
   ```

2. ```cypher
   MATCH (u:User)-[:RATED]->(m)
   RETURN u.name, count(m) AS n ORDER BY n DESC LIMIT 1;
   ```

3. ```cypher
   MATCH (m:Movie)<-[r:RATED]-()
   WITH m, count(r) AS n, avg(r.stars) AS s
   WHERE n >= 2
   RETURN m.title, s ORDER BY s DESC LIMIT 3;
   ```

4. ```cypher
   MATCH (me:User {id:5})-[:FOLLOWS*1..3]->(x:User)
   WHERE x <> me
   RETURN DISTINCT x.name;
   ```

5. ```cypher
   MATCH (me:User {id:10})-[:FOLLOWS]->(f)-[r:RATED]->(m:Movie)
   WHERE r.stars = 5
     AND NOT (me)-[:RATED]->(m)
   WITH m, count(DISTINCT f) AS endorsers
   WHERE endorsers >= 2
   RETURN m.title, endorsers ORDER BY endorsers DESC;
   ```

6. Graphs traverse relationships in O(1) per hop using pointers between
   stored nodes. SQL has to re-join the same edge table once per hop;
   cost grows multiplicatively with path length.
