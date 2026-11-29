
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

# ==========================================
# 1. APPLICATION SETUP
# ==========================================

app = FastAPI(
    title="Task Management API",
    description="A beginner-friendly REST API built using FastAPI",
    version="1.0.0"
)


# ==========================================
# 2. PYDANTIC MODEL / DATA VALIDATION
# ==========================================

class TaskCreate(BaseModel):
    title: str = Field(
        min_length=3,
        max_length=50
    )

    completed: bool = False

    priority: int = Field(
        default=1,
        ge=1,
        le=5
    )


# ==========================================
# 3. TEMPORARY TASK STORAGE
# ==========================================

tasks = [
    {
        "id": 1,
        "title": "Learn Python",
        "completed": True,
        "priority": 2
    },
    {
        "id": 2,
        "title": "Learn FastAPI",
        "completed": False,
        "priority": 3
    },
    {
        "id": 3,
        "title": "Build REST API",
        "completed": False,
        "priority": 5
    },
    {
        "id": 4,
        "title": "Practice SQL",
        "completed": True,
        "priority": 1
    },
    {
        "id": 5,
        "title": "Learn Machine Learning",
        "completed": False,
        "priority": 4
    }
]


# ==========================================
# 4. HELPER FUNCTION
# ==========================================

def get_next_id():
    return max(
        (task["id"] for task in tasks),
        default=0
    ) + 1


# ==========================================
# 5. HOME ENDPOINT
# ==========================================

@app.get("/")
def home():
    return {
        "message": "Task Management API is running"
    }


# ==========================================
# 6. STATIC GET ENDPOINTS
# IMPORTANT: KEEP THESE BEFORE DYNAMIC ROUTES
# ==========================================

# Get all tasks
@app.get("/tasks")
def get_tasks():
    return tasks


# Search tasks by title
@app.get("/tasks/search")
def search_tasks(keyword: str):
    results = [
        task for task in tasks
        if keyword.lower() in task["title"].lower()
    ]

    return results


# Filter tasks by completion status
@app.get("/tasks/filter/status")
def filter_by_status(completed: bool):
    results = [
        task for task in tasks
        if task["completed"] == completed
    ]

    return results


# Filter tasks by priority
@app.get("/tasks/filter/priority")
def filter_by_priority(priority: int):
    results = [
        task for task in tasks
        if task["priority"] == priority
    ]

    return results


# Combine multiple filters
@app.get("/tasks/filter")
def filter_tasks(
    completed: bool | None = None,
    priority: int | None = None
):
    results = tasks

    if completed is not None:
        results = [
            task for task in results
            if task["completed"] == completed
        ]

    if priority is not None:
        results = [
            task for task in results
            if task["priority"] == priority
        ]

    return results


# ==========================================
# 7. POST - CREATE TASK
# ==========================================

@app.post("/tasks", status_code=201)
def create_task(task_data: TaskCreate):

    new_task = {
        "id": get_next_id(),
        "title": task_data.title,
        "completed": task_data.completed,
        "priority": task_data.priority
    }

    tasks.append(new_task)

    return new_task


# ==========================================
# 8. PUT - UPDATE ENTIRE TASK
# ==========================================

@app.put("/tasks/{task_id}")
def update_task(
    task_id: int,
    task_data: TaskCreate
):

    for task in tasks:
        if task["id"] == task_id:

            task["title"] = task_data.title
            task["completed"] = task_data.completed
            task["priority"] = task_data.priority

            return task

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )


# ==========================================
# 9. PATCH - MARK TASK AS COMPLETED
# ==========================================

@app.patch("/tasks/{task_id}/complete")
def complete_task(task_id: int):

    for task in tasks:
        if task["id"] == task_id:

            task["completed"] = True

            return task

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )


# ==========================================
# 10. DELETE - REMOVE TASK
# ==========================================

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):

    for task in tasks:
        if task["id"] == task_id:

            tasks.remove(task)

            return {
                "message": "Task deleted successfully"
            }

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )


# ==========================================
# 11. DYNAMIC GET ENDPOINT
# KEEP THIS AFTER STATIC GET ENDPOINTS
# ==========================================

@app.get("/tasks/{task_id}")
def get_task(task_id: int):

    for task in tasks:
        if task["id"] == task_id:
            return task

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )
