import os

import pytest
from django.conf import settings
from pymongo import MongoClient

from notes.mongo_repository import MongoNoteRepository
from notes.repository import InMemoryNoteRepository

# Test DB as devlab_test to not modify any data on the main database for our test
TEST_DB = "devlab_test"


@pytest.fixture(params=["memory", "mongo"])
def repo(request):
    if request.param == "memory":
        yield InMemoryNoteRepository()
        return

    client = MongoClient(settings.MONGO_URI, tz_aware=True, serverSelectionTimeoutMS=2000)
    try:
        client.admin.command("ping")
    except Exception:
        if os.environ.get("REQUIRE_MONGO") == "1":
            raise
        pytest.skip("MongoDB not reachable")
    client.drop_database(TEST_DB)
    yield MongoNoteRepository(client[TEST_DB]["notes"])
    client.drop_database(TEST_DB)
    client.close()


def test_create_returns_string_id(repo):
    note = repo.create("t", "b", ["x"])
    assert isinstance(note["id"], str)
    assert repo.get(note["id"])["title"] == "t"


def test_get_unknown_or_invalid_id_returns_none(repo):
    assert repo.get("doesnotexist") is None
    assert repo.get("6757aaaaaaaaaaaaaaaaaaaa") is None  # valid ObjectId format, no such note


def test_list_filters_by_tag(repo):
    repo.create("one", "", ["x"])
    repo.create("two", "", ["y"])
    assert [n["title"] for n in repo.list_notes(tag="x")] == ["one"]


def test_update_partial_and_empty(repo):
    note = repo.create("old", "", ["keep"])
    updated = repo.update(note["id"], {"title": "new"})
    assert updated["title"] == "new" and updated["tags"] == ["keep"]
    assert repo.update(note["id"], {})["title"] == "new"


def test_delete(repo):
    note = repo.create("bye", "", [])
    assert repo.delete(note["id"]) is True
    assert repo.delete(note["id"]) is False
    assert repo.get(note["id"]) is None


def test_tag_counts(repo):
    repo.create("a", "", ["x", "y"])
    repo.create("b", "", ["x"])
    assert repo.tag_counts() == {"x": 2, "y": 1}
