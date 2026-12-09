from django.test import TestCase
import pytest
from notes import repository

@pytest.fixture(autouse=True)  #To run before every test funciton
def fresh_repo():
    repository.set_repository(repository.InMemoryNoteRepository())

def create(api, **data):
    r = api.post("/api/notes/",data , format="json")
    assert r.status_code == 201
    return r.json()


def test_create_and_get(api):
    note = create(api,title="Hello",tags=["a"])
    r = api.get(f"/api/notes/{note['id']}/")
    assert r.status_code == 200
    assert r.json()["title"] == "Hello"
    assert r.json()["body"] == ""


def test_create_requires_title(api):
    r = api.post("/api/notes/",{"body":"No title"}, format="json")
    assert r.status_code == 400
    assert "title" in r.json()



def test_delete_then_404(api):
    note = create(api,title="bye")
    assert api.delete(f"/api/notes/{note['id']}/").status_code==204
    assert api.get(f"/api/notes/{note['id']}/").status_code == 404


def test_unknown_id_is_404(api):
    assert api.get("/api/notes/nonexist/").status_code == 404

