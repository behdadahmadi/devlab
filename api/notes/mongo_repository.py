from __future__ import annotations

from datetime import datetime, timezone

from bson import ObjectId
from bson.errors import InvalidId
from pymongo import DESCENDING, ReturnDocument
from pymongo.collection import Collection


def _oid(note_id: str) -> ObjectId | None:
    try:
        return ObjectId(note_id)
    except (InvalidId, TypeError):
        return None


def _to_api(doc: dict) -> dict:
    doc = dict(doc)
    doc["id"] = str(doc.pop("_id"))
    if isinstance(doc.get("created_at"), datetime):
        doc["created_at"] = doc["created_at"].isoformat()
    return doc


class MongoNoteRepository:
    def __init__(self, collection: Collection) -> None:
        self._col = collection

    def ensure_indexes(self) -> None:
        self._col.create_index("tags")
        self._col.create_index([("created_at", DESCENDING)])

    def create(self, title, body, tags):
        doc = {"title": title, "body": body, "tags": tags,
               "created_at": datetime.now(timezone.utc)}
        self._col.insert_one(doc)          # pymongo adds the new "_id" into doc itself
        return _to_api(doc)

    def list_notes(self, tag=None):
        query = {"tags": tag} if tag else {}
        return [_to_api(d) for d in self._col.find(query).sort("created_at", DESCENDING)]

    def get(self, note_id):
        oid = _oid(note_id)
        if oid is None:
            return None
        doc = self._col.find_one({"_id": oid})
        return _to_api(doc) if doc else None

    def update(self, note_id, fields):
        oid = _oid(note_id)
        if oid is None:
            return None
        if not fields:                      # empty PATCH → {"$set": {}} would be an error in Mongo
            return self.get(note_id)
        doc = self._col.find_one_and_update(
            {"_id": oid}, {"$set": dict(fields)}, return_document=ReturnDocument.AFTER
        )
        return _to_api(doc) if doc else None

    def delete(self, note_id):
        oid = _oid(note_id)
        return oid is not None and self._col.delete_one({"_id": oid}).deleted_count == 1

    def tag_counts(self):
        pipeline = [{"$unwind": "$tags"}, {"$group": {"_id": "$tags", "count": {"$sum": 1}}}]
        return {row["_id"]: row["count"] for row in self._col.aggregate(pipeline)}