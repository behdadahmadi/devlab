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
    assert r.json() == {"status": "ok"}


def test_word_count(api):
    r = api.post("/api/word-count/", {"text": "hello big world"}, format="json")
    assert r.status_code == 200
    assert r.json() == {"characters": 15, "words": 3}


def test_word_count_requires_text(api):
    r = api.post("/api/word-count/", {}, format="json")
    assert r.status_code == 400


def test_reverse(api):
    r = api.get("/api/reverse/?text=hello")
    assert r.status_code == 200
    assert r.json() == {"reversed_text": "olleh"}


def test_reverse_missing_text(api):
    r = api.get("/api/reverse/?text=")
    assert r.status_code == 400
