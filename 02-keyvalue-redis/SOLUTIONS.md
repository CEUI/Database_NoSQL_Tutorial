# Solutions — Redis (instructor key)

1. ```
   ZCARD leaderboard         # expect: 1000
   ```

2. ```
   ZCARD leaderboard         # N
   ZRANGE leaderboard <N/2> <N/2> WITHSCORES
   ```

3. ```
   ZSCORE leaderboard alice5
   ZREVRANK leaderboard alice5
   ```
   (Repeat for two other names.)

4. ```
   ZADD leaderboard 9999 new_student
   ZREVRANK leaderboard new_student
   ```

5. `EXPIRE session:<token> 1800` on every request — this resets the TTL
   (Redis has no "last access" concept built in).

6. A **set** (`SADD visitors:2026-04-14 user_id`) gives exact unique counts.
   For millions of users, a **HyperLogLog** (`PFADD` / `PFCOUNT`) trades a
   tiny error (~0.8%) for 12 KB memory regardless of cardinality.
