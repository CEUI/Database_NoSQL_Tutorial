# Author: netlabcode
# License: MIT
"""Aggregation-pipeline analytics on the blog.posts collection."""
from pymongo import MongoClient

posts = MongoClient("mongodb://localhost:27017")["blog"]["posts"]

print("=== Top 5 authors by total views ===")
for row in posts.aggregate([
    {"$group": {"_id": "$author", "total_views": {"$sum": "$views"},
                "n_posts": {"$sum": 1}}},
    {"$sort": {"total_views": -1}},
    {"$limit": 5},
]):
    print(f"  {row['_id']:<8}  posts={row['n_posts']:<4}  views={row['total_views']}")

print("\n=== Average comment count per post, grouped by tag ===")
for row in posts.aggregate([
    {"$unwind": "$tags"},
    {"$group": {"_id": "$tags",
                "avg_comments": {"$avg": {"$size": "$comments"}},
                "n_posts": {"$sum": 1}}},
    {"$sort": {"avg_comments": -1}},
]):
    print(f"  {row['_id']:<12}  posts={row['n_posts']:<4}  avg_comments={row['avg_comments']:.2f}")

print("\n=== Posts per month ===")
for row in posts.aggregate([
    {"$group": {"_id": {"y": {"$year": "$created_at"},
                        "m": {"$month": "$created_at"}},
                "n": {"$sum": 1}}},
    {"$sort": {"_id.y": 1, "_id.m": 1}},
]):
    print(f"  {row['_id']['y']}-{row['_id']['m']:02d}  {row['n']} posts")
