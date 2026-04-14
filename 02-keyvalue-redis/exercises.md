# Exercises — Redis

1. How many players are in the leaderboard?
2. What is the **median** score? *(Hint: `ZCARD` plus `ZRANGE` with an offset.)*
3. Give the **rank and score** of any three players of your choosing.
4. Add a new player `new_student` with score 9999. Verify their rank.
5. Design: a session key must expire **30 minutes** after the **last** request,
   not 30 minutes after login. Which Redis command keeps the timer sliding?
6. Design (no code): your app needs to track how many **unique** users visited
   today. Which Redis data structure fits best, and why?
