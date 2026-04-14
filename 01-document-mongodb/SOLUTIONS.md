# Solutions — MongoDB (instructor key)

1. **Posts with > 3 comments**
   ```javascript
   db.posts.countDocuments({ $expr: { $gt: [{ $size: "$comments" }, 3] } })
   ```

2. **5 most recent posts**
   ```javascript
   db.posts.find({}, { _id: 0, title: 1, created_at: 1 })
           .sort({ created_at: -1 }).limit(5)
   ```

3. **Most common tag**
   ```javascript
   db.posts.aggregate([
     { $unwind: "$tags" },
     { $group: { _id: "$tags", n: { $sum: 1 } } },
     { $sort: { n: -1 } }, { $limit: 1 }
   ])
   ```

4. **Average views per post per author**
   ```javascript
   db.posts.aggregate([
     { $group: { _id: "$author", avg_views: { $avg: "$views" } } },
     { $sort: { avg_views: -1 } }
   ])
   ```

5. **Posts where a commenter equals the author**
   ```javascript
   db.posts.find({ $expr: { $in: ["$author", "$comments.user"] } })
   ```

6. **Design discussion (sample answer).**
   - *Embedded likes inside each comment.* Pro: single-document read returns
     the post, all comments, and all likes together — fast and simple.
     Con: if a single comment becomes extremely popular (thousands of likes)
     the document grows unboundedly and updates get costly.
   - *Separate `likes` collection.* Pro: unbounded scale per comment; easy to
     query "which comments did user X like?" across all posts. Con: needs a
     second round-trip and aggregation to render a post page; loses the
     locality advantage that motivated documents in the first place.
