# Author: netlabcode
# License: MIT
"""Graph analytics — popularity, ratings, recommendations, shortest path."""
from neo4j import GraphDatabase

driver = GraphDatabase.driver("bolt://localhost:7687",
                              auth=("neo4j", "tutorial123"))

with driver.session() as s:
    print("=== Top 5 most-followed users ===")
    for row in s.run("""
        MATCH (u:User)<-[:FOLLOWS]-(f)
        RETURN u.name AS name, count(f) AS followers
        ORDER BY followers DESC LIMIT 5
    """):
        print(f"  {row['name']:<12} followers={row['followers']}")

    print("\n=== Top 5 highest-rated movies (min 3 ratings) ===")
    for row in s.run("""
        MATCH (m:Movie)<-[r:RATED]-()
        WITH m, count(r) AS n, avg(r.stars) AS avg_stars
        WHERE n >= 3
        RETURN m.title AS title, round(avg_stars*100)/100 AS avg, n
        ORDER BY avg DESC, n DESC LIMIT 5
    """):
        print(f"  {row['title']:<35} avg={row['avg']}  n={row['n']}")

    print("\n=== Recommend movies to user 1 (rated by people user 1 follows) ===")
    for row in s.run("""
        MATCH (me:User {id:1})-[:FOLLOWS]->(friend)-[r:RATED]->(m:Movie)
        WHERE NOT (me)-[:RATED]->(m) AND r.stars >= 4
        RETURN m.title AS title, count(*) AS endorsements, avg(r.stars) AS avg_stars
        ORDER BY endorsements DESC, avg_stars DESC LIMIT 5
    """):
        print(f"  {row['title']:<35} endorsements={row['endorsements']}  "
              f"avg={row['avg_stars']:.2f}")

    print("\n=== Shortest path between user 1 and user 50 ===")
    row = s.run("""
        MATCH p = shortestPath(
          (a:User {id:1})-[:FOLLOWS*..6]-(b:User {id:50})
        )
        RETURN [n IN nodes(p) | n.name] AS names, length(p) AS hops
    """).single()
    if row:
        print(f"  {' -> '.join(row['names'])}  ({row['hops']} hops)")
    else:
        print("  no path within 6 hops")

driver.close()
