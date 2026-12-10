# devlab

![CI](https://github.com/behdadahmadi/devlab/actions/workflows/ci.yml/badge.svg)

A hands-on project for learning **Docker, Kubernetes and CI/CD**, built around a small
Django REST API backed by MongoDB. 

## Status

- [x] Django REST API (Django REST Framework) with a notes CRUD and utility endpoints
- [x] MongoDB storage behind a repository layer (in-memory backend for development)
- [x] Configuration through environment variables
- [x] CI with GitHub Actions: lint (ruff) and tests against a real MongoDB service container on every pull request
- [x] Docker image for the API (gunicorn, non-root user, `.dockerignore`)
- [x] Multi-stage build, healthcheck and `docker compose` for local development
- [x] Image build and push to GitHub Container Registry from CI (multi-arch)
- [ ] Kubernetes deployment on Minikube: API + MongoDB (StatefulSet, PVC, Secrets, probes)
- [ ] MCP server (RAG over ChromaDB) as a second containerized service
- [ ] Continuous delivery with GitOps (Argo CD)

## Tech stack

Python 3.13 · Django · Django REST Framework · MongoDB · pymongo · gunicorn · Docker ·
GitHub Actions · Kubernetes (Minikube)

## Project structure

```
devlab/
├── api/                    # Django REST API
│   ├── config/             # project settings and root URLs
│   ├── core/               # health and utility endpoints
│   ├── notes/              # notes CRUD: views, serializers, repositories (memory / MongoDB)
│   ├── Dockerfile
│   ├── requirements.txt    # runtime dependencies
│   └── requirements-dev.txt
├── .github/workflows/ci.yml
└── ruff.toml
```

## API endpoints

| Method | Path | Description |
|---|---|---|
| GET | `/api/health/` | liveness check |
| POST | `/api/word-count/` | count characters and words in a text |
| GET | `/api/reverse/?text=...` | reverse a string |
| GET, POST | `/api/notes/` | list notes (optional `?tag=`) / create a note |
| GET | `/api/notes/stats/` | number of notes per tag |
| GET, PATCH, DELETE | `/api/notes/<id>/` | read / update / delete a note |

## Run locally

```bash
cd api
python3.13 -m venv .venv && source .venv/bin/activate
pip install -r requirements-dev.txt
cp .env.example .env          # then edit the values
python manage.py runserver
```

Run the tests (MongoDB tests are skipped if no MongoDB is reachable):

```bash
python -m pytest -v
```

## Run with Docker

```bash
cd api
docker build -t devlab-api .
docker run --rm -p 8000:8000 devlab-api
curl localhost:8000/api/health/
```