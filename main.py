from fastapi import FastAPI, Response
from fastapi.responses import JSONResponse

app = FastAPI(title="Task API", version="1.0")

tasks = [
    {"id": 1, "title": "Buy milk", "done": False}, 
    {"id": 2, "title": "Walk the dog", "done": False},
    {"id": 3, "title": "Write code", "done": True}
    ]

@app.get("/")
def root():
    """Describe the API."""
    return {"name": "Task API", "version": "1.0", "endpoints": ["/tasks"]}

@app.get("/health")
def health():
    """Check that the server is alive."""
    return {"status": "ok"}

@app.get("/tasks")
def get_tasks():
    """List all tasks.""" 
    return tasks

@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    """Get one task by its id.""" 
    for task in tasks:
        if task["id"] == task_id:
            return task
    return JSONResponse(status_code=404, content={"error": f"Task {task_id} not found"})

@app.post("/tasks", status_code=201)
def create_task(body: dict):
    """Create a new task.""" 
    title = body.get("title")
    if not title:
        return JSONResponse(status_code=400, content={"error": "Title is required"})
    
    new_id = 1
    for task in tasks:
        if task["id"] >= new_id:
            new_id = task["id"] + 1

    new_task = {
        "id": new_id, "title": title, "done": False
    }

    tasks.append(new_task)
    return(new_task)

@app.put("/tasks/{task_id}")
def update_task(task_id: int, body: dict):
    """Update a task's title or done."""
    if not body:
        return JSONResponse(status_code=400, content={"error": "Request body is required"})

    if "title" in body and not body["title"]:
        return JSONResponse(status_code=400, content={"error": "Title cannot be empty"})
    
    for task in tasks:
        if task["id"] == task_id:
            if "title" in body:
                task["title"] = body["title"]
            if "done" in body:
                task["done"] = body["done"]
            return task
    return JSONResponse(status_code=404, content={"error": f"Task {task_id} not found"})

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    """Delete a task by its id."""
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return Response(status_code=204)
    return JSONResponse(status_code=404, content={"error": f"Task {task_id} not found"})