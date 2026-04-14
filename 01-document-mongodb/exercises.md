# Exercises — MongoDB

Use `mongosh` or a Python script. Submit the query **and** the answer.

1. How many posts have **more than 3 comments**?
2. List the **5 most recently created** posts (title + date only).
3. Which **tag** appears on the most posts? How many?
4. For each author, what is their **average views per post**? Sort descending.
5. Find all posts where **at least one commenter is also the author** of the post.
   *(Hint: `$expr` with `$in` on `comments.user` and `$author`.)*
6. **Design question (no code):** you now want to support "readers can like a
   comment". Sketch two ways to model this: (a) embedded inside the comment,
   (b) a separate `likes` collection. Give one pro and one con of each.
