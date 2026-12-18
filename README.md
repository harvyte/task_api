# Task API

A simple to-do list API built with Python and FastAPI. It lets you create, read, update and delete tasks (CRUD). Tasks are stored in memory, so they reset every time the server restarts.

## Run it

```
pip install -r requirements.txt
fastapi dev main.py
```

Then open http://127.0.0.1:8000/docs to try every endpoint in Swagger UI.

## Endpoints

| Method | Path | What it does | Success code | Error codes |
|--------|------|--------------|--------------|-------------|
| GET | `/` | API name, version and endpoints | 200 | |
| GET | `/health` | Checks that the server is alive | 200 | |
| GET | `/tasks` | Lists all tasks | 200 | |
| GET | `/tasks/{id}` | Gets one task by id | 200 | 404 if not found |
| POST | `/tasks` | Creates a new task | 201 | 400 if title is missing or empty |
| PUT | `/tasks/{id}` | Updates a task's title and/or done | 200 | 400 if body is empty, 404 if not found |
| DELETE | `/tasks/{id}` | Deletes a task | 204 | 404 if not found |

## Example

```
$ curl.exe -i http://127.0.0.1:8000/tasks/2
HTTP/1.1 200 OK
date: Fri, 18 Dec 2026 11:50:40 GMT
server: uvicorn
content-length: 44
content-type: application/json

{"id":2,"title":"Walk the dog","done":false}

```

## Swagger UI
![Swagger UI](docs/swagger.png)