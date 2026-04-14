# Exercises — Neo4j

Use `cypher-shell` or a Python script.

1. How many `:User` nodes are in the graph? How many `:Movie` nodes?
2. Which user has rated **the most** movies?
3. List the 3 movies with the **highest average rating** (min 2 raters).
4. For user 5, list users they follow **transitively within 3 hops** (distinct).
5. Write a Cypher query that recommends to user 10 any movie that has been
   rated **5 stars by at least two of the people they follow**, excluding
   movies user 10 has already rated.
6. Short answer: in one or two sentences, why is a graph DB a better fit than
   SQL for "shortest path between two users"?
