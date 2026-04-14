# Author: netlabcode
# License: MIT
"""Basic CRUD queries from Python — mirrors the mongosh tour."""
from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017")
posts = client["blog"]["posts"]

# 1. Count all posts
print("Total posts:", posts.count_documents({}))

# 2. Find one post by author
one = posts.find_one({"author": "alice"})
print("One alice post:", one["title"] if one else "none")

# 3. Projection: titles of top-5 most viewed
print("\nTop 5 by views:")
for p in posts.find({}, {"_id": 0, "title": 1, "views": 1}).sort("views", -1).limit(5):
    print(f"  {p['views']:>5}  {p['title']}")

# 4. Filter on array membership
intro_count = posts.count_documents({"tags": "intro"})
print(f"\nPosts tagged 'intro': {intro_count}")

# 5. Filter on nested field
posts_with_bob_comment = posts.count_documents({"comments.user": "bob"})
print(f"Posts with a comment by bob: {posts_with_bob_comment}")

# 6. Update: push a new comment onto one post
target = posts.find_one({})
posts.update_one({"_id": target["_id"]},
                 {"$push": {"comments": {"user": "instructor", "text": "Graded."}}})
print(f"\nAdded a comment to {target['title']!r}")

# 7. Increment views
posts.update_one({"_id": target["_id"]}, {"$inc": {"views": 1}})

# 8. Delete the added comment to keep the dataset clean
posts.update_one({"_id": target["_id"]},
                 {"$pull": {"comments": {"user": "instructor"}}})
