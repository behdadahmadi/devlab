from __future__ import annotations

import uuid
from collections import Counter
from datetime import UTC, datetime
from typing import Protocol


# Note storage interface
class NoteRepository(Protocol):
    """Our app Interface"""

    def create(self, title: str, body: str, tags: list[str]) -> dict: ...
    def list_notes(self, tag: str | None = None) -> list[dict]: ...
    def get(self, note_id: str) -> dict | None: ...
    def update(self, note_id: str, fields: dict) -> dict: ...
    def delete(self, note_id: str) -> bool: ...


# Storage in memory
class InMemoryNoteRepository:
    def __init__(self) -> None:
        self._notes: dict[str, dict] = {}

    # Note creation
    def create(self, title, body, tags):
        note = {
            "id": uuid.uuid4().hex,
            "title": title,
            "body": body,
            "tags": tags,
            "created_at": datetime.now(UTC).isoformat(),
        }

        self._notes[note["id"]] = note
        return dict(note)

    # Return sorted notes based on their creation date and if tag is set, return tagged notes
    def list_notes(self, tag=None):
        notes = self._notes.values()
        if tag:
            notes = [n for n in notes if tag in n["tags"]]

        return sorted((dict(n) for n in notes), key=lambda n: n["created_at"], reverse=True)

    # Return specific note with it's id
    def get(self, note_id):
        note = self._notes.get(note_id)
        return dict(note) if note else None

    # Update a note with it  fields
    def update(self, note_id, fields):
        if note_id not in self._notes:
            return None
        self._notes[note_id].update(fields)
        return dict(self._notes[note_id])

    # Delete note by id
    def delete(self, note_id):
        return self._notes.pop(note_id, None) is not None

    def tag_counts(self) -> dict[str, int]:
        return dict(Counter(tag for n in self._notes.values() for tag in n["tags"]))


_repo: NoteRepository | None = None


def _build_repository() -> NoteRepository:
    from django.conf import settings

    if settings.NOTES_BACKEND == "mongo":
        from pymongo import MongoClient

        from .mongo_repository import MongoNoteRepository

        client = MongoClient(
            settings.MONGO_URI,
            tz_aware=True,
            serverSelectionTimeoutMS=3000,
        )
        repo = MongoNoteRepository(client[settings.MONGO_DB]["notes"])
        repo.ensure_indexes()
        return repo

    return InMemoryNoteRepository()


def get_repository() -> NoteRepository:
    global _repo
    if _repo is None:
        _repo = _build_repository()
    return _repo


def set_repository(repo: NoteRepository) -> None:
    global _repo
    _repo = repo
