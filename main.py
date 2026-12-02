from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI(
     title="My API",
    description="API documentation powered by Swagger UI",
    version="1.0.0"
)


@app.get('/')
async def home():
    return {
        "message": "Task Manager API",
        "status": "running"
    }

@app.get("/tasks/{task_id}")
async def get_task(task_id :int):
    return{
        "task id": task_id
    }

@app.get("/tasks")
async def get_com_pri(completed:bool = False , priority :str = "medium"):
    return{
        "completed" : completed,
        "priority" : priority
    }

class TaskCreate(BaseModel):
    title:str
    description:str
    completed:bool = False
    priority:str = "medium"


class TaskResponse(BaseModel):
    id:int
    title:str
    description:str
    completed:bool
    priority:str

    


@app.post("/tasks" , status_code=201 , response_model=TaskResponse)
async def create_task(task: TaskCreate):
    return {
        "id":1,
        **task.model_dump(),
        "INternal_note" : "This should not appear"
    }

