# Author: netlabcode
# License: MIT
"""Load generated users, movies, follows and ratings into Neo4j."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "dataset"))

from neo4j import GraphDatabase
from generate import generate

URI = "bolt://localhost:7687"
USER = "neo4j"
PASSWORD = "tutorial123"   # edit if you set a different password


def main():
    users, movies, follows, ratings = generate()
    driver = GraphDatabase.driver(URI, auth=(USER, PASSWORD))
    with driver.session() as s:
        s.run("MATCH (n) DETACH DELETE n")
        s.run("CREATE CONSTRAINT user_id  IF NOT EXISTS FOR (u:User)  REQUIRE u.id IS UNIQUE")
        s.run("CREATE CONSTRAINT movie_id IF NOT EXISTS FOR (m:Movie) REQUIRE m.id IS UNIQUE")
        s.run("UNWIND $rows AS r CREATE (:User  {id: r.id, name: r.name})", rows=users)
        s.run("UNWIND $rows AS r CREATE (:Movie {id: r.id, title: r.title, year: r.year})",
              rows=movies)
        s.run("""UNWIND $rows AS r
                 MATCH (a:User {id: r[0]}), (b:User {id: r[1]})
                 MERGE (a)-[:FOLLOWS]->(b)""", rows=follows)
        s.run("""UNWIND $rows AS r
                 MATCH (u:User {id: r[0]}), (m:Movie {id: r[1]})
                 MERGE (u)-[x:RATED]->(m) SET x.stars = r[2]""", rows=ratings)
        n = s.run("MATCH (n) RETURN count(n) AS n").single()["n"]
    print(f"Loaded: {len(users)} users, {len(movies)} movies, "
          f"{len(follows)} follows, {len(ratings)} ratings. "
          f"Total nodes in DB: {n}.")
    driver.close()


if __name__ == "__main__":
    main()
