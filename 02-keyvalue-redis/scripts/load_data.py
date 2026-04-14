# Author: netlabcode
# License: MIT
"""Load players into a sorted set and sessions into hashes with TTLs."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "dataset"))

import redis
from generate import generate


def main():
    r = redis.Redis(host="localhost", port=6379, decode_responses=True)
    # wipe just the tutorial keys
    for k in r.scan_iter("leaderboard"): r.delete(k)
    for k in r.scan_iter("session:*"):   r.delete(k)

    players, sessions = generate()

    # pipeline for speed
    with r.pipeline() as pipe:
        for name, score in players:
            pipe.zadd("leaderboard", {name: score})
        pipe.execute()

    for s in sessions:
        key = f"session:{s['token']}"
        r.hset(key, mapping={"user_id": s["user_id"]})
        r.expire(key, s["ttl"])

    print(f"Loaded {len(players)} players and {len(sessions)} sessions")
    print(f"Current leaderboard size: {r.zcard('leaderboard')}")


if __name__ == "__main__":
    main()
