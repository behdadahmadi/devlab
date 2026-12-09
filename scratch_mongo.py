from datetime import datetime, timezone
from pymongo import MongoClient

client = MongoClient("mongodb://devlab:devlab-pass@localhost:27017/?authSource=admin")
print(client.admin.command("ping"))                 # {'ok': 1.0} means connected

notes = client["devlab"]["notes"]

res = notes.insert_one({
    "title": "From Python", "body": "", "tags": ["python"],
    "created_at": datetime.now(timezone.utc),
})
print("inserted:", res.inserted_id, type(res.inserted_id))

doc = notes.find_one({"_id": res.inserted_id})
print(doc)

for d in notes.find({"tags": "devops"}).sort("created_at", -1):
    print("devops note:", d["title"])

notes.update_one({"_id": res.inserted_id}, {"$set": {"body": "updated"}})

pipeline = [{"$unwind": "$tags"}, {"$group": {"_id": "$tags", "count": {"$sum": 1}}}]
print({row["_id"]: row["count"] for row in notes.aggregate(pipeline)})