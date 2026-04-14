# Author: netlabcode
# License: MIT
"""Load generated blog posts into MongoDB blog.posts collection."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "dataset"))

from pymongo import MongoClient
from generate import generate


def main():
    client = MongoClient("mongodb://localhost:27017")
    db = client["blog"]
    db.posts.drop()
    posts = generate(1000)
    result = db.posts.insert_many(posts)
    print(f"Inserted {len(result.inserted_ids)} posts into blog.posts")
    print(f"One example: {db.posts.find_one({}, {'_id': 0, 'title': 1, 'author': 1, 'views': 1})}")


if __name__ == "__main__":
    main()
