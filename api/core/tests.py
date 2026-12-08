# from django.test import TestCase

# # Create your tests here.
import pytest
from rest_framework.test import APIClient

@pytest.fixture
def api():
    return APIClient()


def test_health(api):
    r = api.get("/api/health/")
    assert r.status_code == 200
    assert r.json() == {"status":"ok"}

def test_word_count(api):
    r = api.post("/api/word-count/", {"text":"hello big world"},format="json")
    assert r.status_code == 200
    assert r.json() == {"characters": 15, "words":3}

def test_word_count_requires_text(api):
    r = api.post("/api/word-count/",{},format="json")
    assert r.status_code == 400
