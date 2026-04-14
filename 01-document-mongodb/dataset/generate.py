# Author: netlabcode
# License: MIT
"""Generate ~1000 seeded blog-post documents.

Run directly to print the first document, or import `generate()` to get the list.
"""
import random
from datetime import datetime, timedelta

AUTHORS = ["alice", "bob", "carol", "dan", "eve", "frank", "grace", "heidi"]
TAGS = ["intro", "nosql", "mongodb", "python", "tips", "tutorial",
        "advanced", "comparison", "sql", "indexing"]
TITLES = ["Getting started with", "Deep dive into", "Why I love",
          "Common mistakes in", "Five tips for", "Comparing SQL and",
          "An introduction to", "Performance notes on"]
TOPICS = ["MongoDB", "documents", "indexes", "aggregations", "Python drivers",
          "schema design", "data modelling", "queries"]
COMMENTS = ["Great post!", "Thanks, very helpful.", "I disagree with point 2.",
            "Could you expand on this?", "Bookmarked.", "Nice examples.",
            "This confused me.", "Exactly what I needed."]


def generate(n: int = 1000, seed: int = 42):
    rng = random.Random(seed)
    start = datetime(2024, 1, 1)
    posts = []
    for i in range(n):
        created = start + timedelta(days=rng.randint(0, 600),
                                    minutes=rng.randint(0, 1440))
        n_comments = rng.choices([0, 1, 2, 3, 5, 8], weights=[3, 4, 5, 3, 2, 1])[0]
        comments = [{
            "user": rng.choice(AUTHORS),
            "text": rng.choice(COMMENTS),
            "at": created + timedelta(hours=rng.randint(1, 72)),
        } for _ in range(n_comments)]
        posts.append({
            "title": f"{rng.choice(TITLES)} {rng.choice(TOPICS)} #{i}",
            "author": rng.choice(AUTHORS),
            "tags": rng.sample(TAGS, k=rng.randint(1, 4)),
            "comments": comments,
            "views": rng.randint(0, 5000),
            "created_at": created,
        })
    return posts


if __name__ == "__main__":
    import json
    sample = generate(3)
    print(json.dumps(sample, indent=2, default=str))
