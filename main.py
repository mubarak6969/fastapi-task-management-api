
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

# Request data model
class TaskCreate(BaseModel):
    title: str
    completed: bool = False


# Temporary task storage
tasks = [
    {"id": 1, "title": "Learn Python", "completed": True},
    {"id": 2, "title": "Learn FastAPI", "completed": False},
    {"id": 3, "title": "Build REST API", "completed": False}
]


# Generate the next task ID
def get_next_id():
    return max((task["id"] for task in tasks), default=0) + 1


# GET: All tasks
@app.get("/tasks")
def get_tasks():
    return tasks


# GET: Specific task
@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task

    raise HTTPException(status_code=404, detail="Task not found")


# POST: Create task
@app.post("/tasks", status_code=201)
def create_task(task_data: TaskCreate):
    new_task = {
        "id": get_next_id(),
        "title": task_data.title,
        "completed": task_data.completed
    }

    tasks.append(new_task)
    return new_task


# PUT: Replace entire task
@app.put("/tasks/{task_id}")
def update_task(task_id: int, task_data: TaskCreate):
    for task in tasks:
        if task["id"] == task_id:
            task["title"] = task_data.title
            task["completed"] = task_data.completed
            return task

    raise HTTPException(status_code=404, detail="Task not found")


# PATCH: Update task completion
@app.patch("/tasks/{task_id}/complete")
def complete_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = True
            return task

    raise HTTPException(status_code=404, detail="Task not found")


# DELETE: Remove task
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)
            return {"message": "Task deleted successfully"}

    raise HTTPException(status_code=404, detail="Task not found")
