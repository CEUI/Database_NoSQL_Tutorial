# Tutorial 1 — Document Databases with MongoDB

**Time:** ~2–3 hours
**Prerequisites:** see [`../PREREQUISITES.md`](../PREREQUISITES.md)

## Learning objectives

By the end of this tutorial you will be able to:

1. Explain what a **document** is and how it differs from a relational row.
2. Insert, query, update, and delete documents with nested fields using `mongosh`.
3. Write the same operations from Python using the `pymongo` driver.
4. Use MongoDB's **aggregation pipeline** (`$match`, `$group`, `$sort`) for analytics.
5. Articulate when a document model helps and when a relational model would fit better.

## Domain

A simple blog: **posts** with embedded **comments** and an array of **tags**.
Each post is one document. Comments live inside the post — a natural fit for
documents because they are always fetched with the post.

---

## 1. Install MongoDB Community

### macOS (Homebrew)

```bash
brew tap mongodb/brew
brew install mongodb-community@7.0
brew services start mongodb-community@7.0
```

### WSL Ubuntu

```bash
sudo apt install -y gnupg curl
# import GPG key (two steps — avoids sudo/tty interaction problems)
curl -fsSL https://www.mongodb.org/static/pgp/server-7.0.asc \
  | gpg --dearmor > /tmp/mongodb-server-7.0.gpg
sudo cp /tmp/mongodb-server-7.0.gpg /usr/share/keyrings/mongodb-server-7.0.gpg
echo "deb [ arch=amd64,arm64 signed-by=/usr/share/keyrings/mongodb-server-7.0.gpg ] https://repo.mongodb.org/apt/ubuntu jammy/mongodb-org/7.0 multiverse" \
  | sudo tee /etc/apt/sources.list.d/mongodb-org-7.0.list
sudo apt update
sudo apt install -y mongodb-org
sudo mkdir -p /data/db && sudo chown -R $USER /data/db
mongod --dbpath /data/db --fork --logpath ~/mongo.log
```

### Verify

```bash
mongosh --eval 'db.runCommand({ ping: 1 })'
```

You should see `{ ok: 1 }`.

---

## 2. Core concept tour in `mongosh`

Start the shell:

```bash
mongosh
```

Try these commands one at a time. Read each result before moving on.

```javascript
// 1. Pick a database (it's created lazily)
use blog

// 2. Insert one document
db.posts.insertOne({
  title: "Hello NoSQL",
  author: "alice",
  tags: ["intro", "nosql"],
  comments: [
    { user: "bob", text: "Nice post!" }
  ],
  views: 10
})

// 3. Find everything in the collection
db.posts.find()

// 4. Find by a nested field
db.posts.find({ "comments.user": "bob" })

// 5. Projection — only return title and views
db.posts.find({}, { title: 1, views: 1, _id: 0 })

// 6. Update — push a new comment onto the array
db.posts.updateOne(
  { title: "Hello NoSQL" },
  { $push: { comments: { user: "carol", text: "Welcome!" } } }
)

// 7. Increment views atomically
db.posts.updateOne({ title: "Hello NoSQL" }, { $inc: { views: 1 } })

// 8. Filter on array membership
db.posts.find({ tags: "intro" })

// 9. Aggregation pipeline — count posts per author
db.posts.aggregate([
  { $group: { _id: "$author", total: { $sum: 1 } } }
])

// 10. Create an index on author for faster queries
db.posts.createIndex({ author: 1 })
db.posts.getIndexes()

// 11. Delete (cleanup of the demo doc)
db.posts.deleteOne({ title: "Hello NoSQL" })

// 12. Exit
exit
```

**Stop and reflect:** notice that `comments` is an **array of sub-documents**
living inside the post. In SQL this would be a separate `comments` table with
a foreign key. Which is easier to read? Which is easier to query when you want
"all comments by user X across all posts"?

---

## 3. Set up Python

From this tutorial folder:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## 4. Load the dataset

```bash
python scripts/load_data.py
```

This generates ~1000 blog posts (seeded, reproducible) and inserts them into
the `blog.posts` collection. Expect < 5 seconds.

## 5. Query from Python

```bash
python scripts/queries.py
```

Read the script — every query is commented. Match each one to what you saw
in `mongosh`.

## 6. Analytical queries

```bash
python scripts/analytics.py
```

This script runs an aggregation pipeline that answers:

- Top 5 authors by total views
- Average comment count per post, grouped by tag
- Posts published per month

---

## 7. Exercises

Work through [`exercises.md`](exercises.md). Instructor key is in
[`SOLUTIONS.md`](SOLUTIONS.md).

## 8. SQL comparison reflection (write 150–250 words)

Pick **one** analytical query from section 6. Describe:

- How would you model the same data in SQL? How many tables? What keys?
- How would you write the same query in SQL?
- What is easier in the document model? What is harder?

## 9. Cleanup

See [`CLEANUP.md`](CLEANUP.md).
