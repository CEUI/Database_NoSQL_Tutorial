# Tutorial 2 — Key-Value Stores with Redis

**Time:** ~2–3 hours
**Prerequisites:** see [`../PREREQUISITES.md`](../PREREQUISITES.md)

## Learning objectives

1. Explain the key-value model and why it is fast.
2. Use Redis strings, hashes, lists, sets, and sorted sets from `redis-cli`.
3. Set and observe **TTL** (time to live) on keys.
4. Build two classic Redis applications: a **session store** and a **leaderboard**.
5. Explain in which situations a key-value store is the right tool.

## Domain

**User sessions** (short-lived tokens mapped to user IDs) and a
**game leaderboard** (users ranked by score, updated in real time).

---

## 1. Install Redis

### macOS
```bash
brew install redis
brew services start redis
```

### WSL Ubuntu
```bash
sudo apt install -y redis-server
sudo service redis-server start
```

> **Note on Redis version.** Ubuntu 22.04 ships Redis **6.0**, which is fine
> for this tutorial. The `ZRANDMEMBER` command shown in some Redis docs was
> added in Redis 6.2 — our scripts avoid it and use `ZCARD` + `ZRANGE`
> instead, so everything works on 6.0. If you want the newest Redis, use the
> official repo at `https://packages.redis.io/deb`.

### Verify
```bash
redis-cli ping    # expect: PONG
```

---

## 2. Core concept tour in `redis-cli`

Start the CLI:

```bash
redis-cli
```

Work through each command:

```
# Strings
SET greeting "hello"
GET greeting
INCR counter        # create or +1 atomically
INCR counter
GET counter

# Expiration (TTL)
SET tempkey "bye" EX 10
TTL tempkey
GET tempkey
# wait 10 seconds, then:
GET tempkey         # (nil)

# Hashes — a small record stored under one key
HSET user:1 name "Alice" email "alice@example.com" age 22
HGETALL user:1
HGET user:1 email

# Lists — ordered queue
LPUSH notifications:1 "you have mail" "friend request"
LRANGE notifications:1 0 -1

# Sets — unique membership
SADD tags:post:1 "nosql" "redis" "intro"
SMEMBERS tags:post:1
SISMEMBER tags:post:1 "redis"

# Sorted sets — scored ordering (this is what leaderboards use)
ZADD leaderboard 120 "alice" 340 "bob" 210 "carol"
ZREVRANGE leaderboard 0 -1 WITHSCORES
ZINCRBY leaderboard 50 alice
ZRANK leaderboard alice           # 0-indexed from lowest
ZREVRANK leaderboard alice        # 0-indexed from highest

# Delete keys
DEL greeting counter tempkey user:1 notifications:1 tags:post:1 leaderboard

EXIT
```

**Key idea:** every piece of data has a **key** you choose. Organising those
keys with consistent naming (`user:1`, `session:abc123`, `leaderboard`) is the
core of Redis schema design.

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

Creates ~1000 game players with scores (sorted set) and ~200 active session
tokens (hashes with a 30-min TTL).

## 5. Driver walkthrough

```bash
python scripts/queries.py
```

Demonstrates the same data-structure operations from Python.

## 6. Analytical queries

```bash
python scripts/analytics.py
```

- Top 10 leaderboard positions
- Count of active sessions and time-to-expiry distribution
- Simulate 20 score updates and re-query the leaderboard

---

## 7. Exercises

See [`exercises.md`](exercises.md). Instructor key in [`SOLUTIONS.md`](SOLUTIONS.md).

## 8. SQL comparison reflection (150–250 words)

Pick leaderboards. In SQL you would have a `players(id, name, score)` table
and `SELECT name FROM players ORDER BY score DESC LIMIT 10`. In Redis you use
`ZREVRANGE`. For a leaderboard updated thousands of times per second, which
is likely to be faster, and why? What does SQL give you that Redis does not?

## 9. Cleanup

See [`CLEANUP.md`](CLEANUP.md).
