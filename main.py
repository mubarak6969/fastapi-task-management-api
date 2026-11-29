from fastapi import FastAPI

app = FastAPI()

# Temporary task data
tasks = [
    {"id": 1, "title": "Learn Python", "completed": True},
    {"id": 2, "title": "Learn FastAPI", "completed": False},
    {"id": 3, "title": "Build REST API", "completed": False}
]


# Endpoint 1: Welcome message
@app.get("/")
def home():
    return {"message": "Welcome to Task Management API"}


# Endpoint 2: Get all tasks
@app.get("/tasks")
def get_tasks():
    return tasks


# Endpoint 3: Get a specific task
@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    for task in tasks:
        if task["id"] == task_id:
            return task

    return {"message": "Task not found"}
