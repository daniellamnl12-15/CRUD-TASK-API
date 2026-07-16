# Task API

A simple CRUD API built using FastAPI.

This project allows users to create, view, update, and delete tasks.

## Run the Project

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the server:

```bash
uvicorn main:app --reload
```

Swagger UI:

```
http://localhost:8000/docs
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API information |
| GET | `/health` | Check API status |
| GET | `/tasks` | Get all tasks |
| GET | `/tasks/{id}` | Get task by ID |
| POST | `/tasks` | Create a task |
| PUT | `/tasks/{id}` | Update a task |
| DELETE | `/tasks/{id}` | Delete a task |

## Curl Example

```bash
curl -i -X POST http://localhost:8000/tasks -H "Content-Type: application/json" -d "{\"title\":\"Buy Milk\"}"
```

Response:

```json
{
  "id":4,
  "title":"Buy Milk",
  "done":false
}
```

## Swagger Screenshot

![Swagger](swagger.png)