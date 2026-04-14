# Author: netlabcode
# License: MIT
"""Driver walkthrough — mirrors the redis-cli tour.

Compatible with Redis 6.0+ (default on Ubuntu 22.04). We implement random
sampling manually with ZCARD + ZRANGE rather than calling ZRANDMEMBER,
which was only added in Redis 6.2.
"""
import random
import redis

r = redis.Redis(host="localhost", port=6379, decode_responses=True)


def random_member(key: str) -> str:
    """Pick one random member of a sorted set (Redis 6.0 compatible)."""
    n = r.zcard(key)
    if n == 0:
        return None
    i = random.randint(0, n - 1)
    return r.zrange(key, i, i)[0]

# 1. Simple counter
r.set("visits", 0)
for _ in range(5):
    r.incr("visits")
print("visits:", r.get("visits"))

# 2. Hash as a record
r.hset("user:demo", mapping={"name": "Alice", "email": "a@x.y", "age": 22})
print("user:demo hash:", r.hgetall("user:demo"))

# 3. Sorted set: top 5 leaderboard
print("\nTop 5 leaderboard:")
for name, score in r.zrevrange("leaderboard", 0, 4, withscores=True):
    print(f"  {name:<12} {int(score)}")

# 4. Pick a random player and check their rank
one = random_member("leaderboard")
rank = r.zrevrank("leaderboard", one)
score = r.zscore("leaderboard", one)
print(f"\n{one} is rank {rank+1} with score {int(score)}")

# 5. Active sessions
n_sessions = len(list(r.scan_iter("session:*")))
print(f"\nActive sessions: {n_sessions}")

# 6. Inspect one session and its TTL
for k in r.scan_iter("session:*"):
    print(f"  {k}  ttl={r.ttl(k)}s  user_id={r.hget(k, 'user_id')}")
    break

# 7. Cleanup demo keys
r.delete("visits", "user:demo")
