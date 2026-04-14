# Author: netlabcode
# License: MIT
"""Generate seeded players (~1000) and active sessions (~200)."""
import random, string

FIRST = ["alice", "bob", "carol", "dan", "eve", "frank", "grace", "heidi",
         "ivan", "judy", "ken", "lia", "mia", "nate", "omar", "pat"]


def _token(rng):
    return "".join(rng.choices(string.ascii_lowercase + string.digits, k=16))


def generate(n_players: int = 1000, n_sessions: int = 200, seed: int = 42):
    rng = random.Random(seed)
    players = [(f"{rng.choice(FIRST)}{i}", rng.randint(0, 10_000))
               for i in range(n_players)]
    sessions = [{
        "token": _token(rng),
        "user_id": rng.randint(1, n_players),
        "ttl": rng.randint(60, 1800),   # 1-30 minutes
    } for _ in range(n_sessions)]
    return players, sessions


if __name__ == "__main__":
    p, s = generate()
    print(f"{len(p)} players, first three: {p[:3]}")
    print(f"{len(s)} sessions, first one: {s[0]}")
