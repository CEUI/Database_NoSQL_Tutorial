# Tutorial 4 — Graph Databases with Neo4j

**Time:** ~2–3 hours
**Prerequisites:** see [`../PREREQUISITES.md`](../PREREQUISITES.md)

## Learning objectives

1. Explain the property-graph model: **nodes**, **relationships**, and
   **properties** on both.
2. Read and write Cypher queries using `MATCH`, `CREATE`, `MERGE`, and
   variable-length paths.
3. Load a small social + movie-ratings graph and explore it in the Neo4j
   Browser.
4. Use the `neo4j` Python driver to programmatically query the graph.
5. Write a basic **friends-of-friends recommendation** query.

## Domain

A miniature movie-streaming social graph:

- `(:User)` nodes (~100)
- `(:Movie)` nodes (~100)
- `(:User)-[:FOLLOWS]->(:User)` (~500)
- `(:User)-[:RATED {stars}]->(:Movie)` (~500)

---

## 1. Install Neo4j Community

### macOS
```bash
brew install neo4j
brew services start neo4j
```

### WSL Ubuntu
```bash
sudo apt install -y openjdk-17-jre-headless curl gnupg
curl -fsSL https://debian.neo4j.com/neotechnology.gpg.key | sudo gpg --dearmor -o /usr/share/keyrings/neo4j.gpg
echo "deb [signed-by=/usr/share/keyrings/neo4j.gpg] https://debian.neo4j.com stable 5" | sudo tee /etc/apt/sources.list.d/neo4j.list
sudo apt update
sudo apt install -y neo4j
sudo service neo4j start
```

### Set the initial password

The default `neo4j/neo4j` login is blocked until you change the password.
Pick **one** of the two methods below. The scripts assume `tutorial123` —
edit `PASSWORD` in the scripts if you choose a different one.

**Method A — set before first start (recommended).** Run this *before* the
`service neo4j start` step above; if you have already started the service,
stop it first with `sudo service neo4j stop`.

```bash
sudo neo4j-admin dbms set-initial-password tutorial123
sudo service neo4j start
```

**Method B — change after the service is running.** Log into the `system`
database and run `ALTER`:

```bash
cypher-shell -u neo4j -p neo4j -d system \
  'ALTER CURRENT USER SET PASSWORD FROM "neo4j" TO "tutorial123";'
```

Verify:
```bash
cypher-shell -u neo4j -p tutorial123 "RETURN 1;"
```

### Open the browser UI (optional but useful)

Point a web browser at http://localhost:7474 and log in. You will use this
to visualise query results.

---

## 2. Core concept tour in `cypher-shell`

```bash
cypher-shell -u neo4j -p tutorial123
```

```cypher
// 1. Create two user nodes
CREATE (:User {name: 'Alice', id: 1});
CREATE (:User {name: 'Bob',   id: 2});

// 2. Create a movie
CREATE (:Movie {title: 'The Matrix', year: 1999, id: 101});

// 3. Connect them (MATCH existing nodes, then CREATE a relationship)
MATCH (u:User {name:'Alice'}), (m:Movie {title:'The Matrix'})
CREATE (u)-[:RATED {stars: 5}]->(m);

// 4. MERGE = create if not exists (idempotent)
MATCH (a:User {name:'Alice'}), (b:User {name:'Bob'})
MERGE (a)-[:FOLLOWS]->(b);

// 5. Basic pattern match
MATCH (u:User)-[:RATED]->(m:Movie) RETURN u.name, m.title;

// 6. Variable-length path — friends of friends
MATCH (me:User {name:'Alice'})-[:FOLLOWS*2]->(fof:User)
RETURN DISTINCT fof.name;

// 7. Count all nodes
MATCH (n) RETURN count(n);

// 8. Delete all demo data (cleanup before bulk load)
MATCH (n) DETACH DELETE n;

:exit
```

**Key idea:** the **shape of the pattern** (nodes with labels, relationships
with types) is the query. Compared to SQL joins, Cypher patterns read like
pictures of what you want.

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

Creates ~100 users, ~100 movies, ~500 follow edges, ~500 rating edges (seeded).
Takes a few seconds.

## 5. Driver walkthrough

```bash
python scripts/queries.py
```

## 6. Analytical queries

```bash
python scripts/analytics.py
```

- Most-followed users
- Highest-rated movies (avg stars, min 3 ratings)
- Recommend movies to user 1 via friends-of-friends
- Shortest path between two users

---

## 7. Exercises

See [`exercises.md`](exercises.md). Instructor key in [`SOLUTIONS.md`](SOLUTIONS.md).

## 8. SQL comparison reflection (150–250 words)

Pick the friends-of-friends recommendation. In SQL you would `JOIN` the
`follows` table to itself, then `JOIN` to the `ratings` table. How does the
number of joins change if you ask for **friends of friends of friends**?
Why is a graph database a natural fit for this question?

## 9. Cleanup

See [`CLEANUP.md`](CLEANUP.md).
