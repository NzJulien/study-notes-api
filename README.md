# Study Notes API

A tiny, self-hosted REST API for storing and retrieving study notes. Built with FastAPI, packaged for Docker.

## Run with Docker

```bash
docker compose up --build
```

The API will be available at `http://localhost:8000`. Interactive docs at `http://localhost:8000/docs`.

## Endpoints

| Method | Path          | Description          |
|--------|---------------|-----------------------|
| GET    | `/health`     | Health check          |
| GET    | `/notes`      | List notes (optional `?tag=`, `?limit=`, `?offset=`) |
| POST   | `/notes`      | Create a note         |
| GET    | `/notes/{id}` | Get a single note     |
| PATCH  | `/notes/{id}` | Partially update a note |
| DELETE | `/notes/{id}` | Delete a note         |

## Run locally without Docker

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```
