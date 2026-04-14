# Author: netlabcode
# License: MIT
"""Leaderboard + session analytics.

Compatible with Redis 6.0+ — we sample members with ZCARD + ZRANGE
rather than ZRANDMEMBER (which requires Redis 6.2+).
"""
import random, redis

r = redis.Redis(host="localhost", port=6379, decode_responses=True)


def random_members(key: str, n: int) -> list[str]:
    """Sample n distinct members of a sorted set (Redis 6.0 compatible)."""
    size = r.zcard(key)
    if size == 0:
        return []
    indices = random.sample(range(size), min(n, size))
    return [r.zrange(key, i, i)[0] for i in indices]

print("=== Top 10 leaderboard ===")
for i, (name, score) in enumerate(r.zrevrange("leaderboard", 0, 9, withscores=True), 1):
    print(f"  {i:>2}. {name:<12} {int(score)}")

print("\n=== Session analytics ===")
n, ttls = 0, []
for k in r.scan_iter("session:*"):
    n += 1
    t = r.ttl(k)
    if t > 0:
        ttls.append(t)
print(f"  active sessions: {n}")
if ttls:
    print(f"  min ttl: {min(ttls)}s    max ttl: {max(ttls)}s"
          f"    avg ttl: {sum(ttls)//len(ttls)}s")

print("\n=== Simulating 20 score updates ===")
rng = random.Random(0)
members = random_members("leaderboard", 20)
for m in members:
    delta = rng.randint(-100, 500)
    r.zincrby("leaderboard", delta, m)
    print(f"  {m:<12} += {delta}")

print("\n=== Top 10 after updates ===")
for i, (name, score) in enumerate(r.zrevrange("leaderboard", 0, 9, withscores=True), 1):
    print(f"  {i:>2}. {name:<12} {int(score)}")
