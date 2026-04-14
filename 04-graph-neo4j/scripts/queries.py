# Author: netlabcode
# License: MIT
"""Driver walkthrough — mirrors the cypher-shell tour."""
from neo4j import GraphDatabase

driver = GraphDatabase.driver("bolt://localhost:7687",
                              auth=("neo4j", "tutorial123"))

with driver.session() as s:
    # 1. How many of each label?
    for label in ("User", "Movie"):
        n = s.run(f"MATCH (n:{label}) RETURN count(n) AS n").single()["n"]
        print(f"{label}s: {n}")

    # 2. Show the first 5 rating edges
    print("\nFirst 5 ratings:")
    for row in s.run("MATCH (u:User)-[r:RATED]->(m:Movie) "
                     "RETURN u.name AS u, m.title AS m, r.stars AS s LIMIT 5"):
        print(f"  {row['u']:<10} rated {row['m']:<30} {row['s']}★")

    # 3. Who does user 1 follow?
    print("\nUser 1 follows:")
    for row in s.run("MATCH (:User {id:1})-[:FOLLOWS]->(f) RETURN f.name AS n LIMIT 10"):
        print(f"  {row['n']}")

    # 4. Friends-of-friends (distinct, not already followed)
    print("\nFriends-of-friends of user 1 (first 10):")
    q = """
    MATCH (me:User {id:1})-[:FOLLOWS]->()-[:FOLLOWS]->(fof:User)
    WHERE fof <> me
      AND NOT (me)-[:FOLLOWS]->(fof)
    RETURN DISTINCT fof.name AS n LIMIT 10
    """
    for row in s.run(q):
        print(f"  {row['n']}")

driver.close()
