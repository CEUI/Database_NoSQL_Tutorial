# Author: netlabcode
# License: MIT
"""Generate a seeded social + movie-ratings graph."""
import random

FIRST = ["Alice", "Bob", "Carol", "Dan", "Eve", "Frank", "Grace", "Heidi",
         "Ivan", "Judy", "Ken", "Lia", "Mia", "Nate", "Omar", "Pat",
         "Quinn", "Ruth", "Sam", "Tara"]
MOVIES = [
    "The Matrix", "Inception", "Interstellar", "Arrival", "Ex Machina",
    "Blade Runner", "Her", "The Prestige", "Memento", "Gattaca",
    "2001: A Space Odyssey", "Alien", "Minority Report", "WALL-E", "Up",
    "Ratatouille", "Coco", "The Incredibles", "Spirited Away", "Your Name",
]


def generate(n_users: int = 100, n_movies: int = 100,
             n_follows: int = 500, n_ratings: int = 500, seed: int = 42):
    rng = random.Random(seed)
    users = [{"id": i, "name": f"{rng.choice(FIRST)}{i}"} for i in range(n_users)]
    movies = [{"id": i, "title": f"{rng.choice(MOVIES)} #{i}",
               "year": rng.randint(1980, 2025)} for i in range(n_movies)]
    follows, seen = [], set()
    while len(follows) < n_follows:
        a, b = rng.sample(range(n_users), 2)
        if (a, b) in seen: continue
        seen.add((a, b))
        follows.append((a, b))
    ratings = [(rng.randint(0, n_users - 1),
                rng.randint(0, n_movies - 1),
                rng.randint(1, 5)) for _ in range(n_ratings)]
    return users, movies, follows, ratings


if __name__ == "__main__":
    u, m, f, r = generate()
    print(f"users={len(u)} movies={len(m)} follows={len(f)} ratings={len(r)}")
