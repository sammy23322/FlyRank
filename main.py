from fastapi import FastAPI, HTTPException, Body
from pydantic import BaseModel, Field
from typing import Optional
from starlette import status

app = FastAPI()


TASKS = []



class task:
    title: str
    id :int
    done : bool

    def __init__(self, id, title, done= False):
        self.id = id
        self.title = title
        self.done = done

class taskrequest(BaseModel):
    id: Optional[int]
    title: str
    done: Optional[bool] = Field(default=False)

@app.get("/")
async def root():
    return {"message": "HEllo WOlrd"}

@app.get("/description")
async def description():
    return {"name":" Task API", "version":"1.0","endpoints":["/tasks"]}

@app.get("/health")
async def health():
    return {"status":"ok"}

@app.get("/tasks")
async def get_all_tasks():
    return TASKS

@app.get("/tasks/{id}")
async def tasks_by_id(id:int):
    for task in TASKS:
        if task.get('id') == id:
            return task
    raise HTTPException(status_code=404 ,detail='item not found because id does not exist')


@app.post("/tasks/add",status_code= status.HTTP_201_CREATED)
async def create_tasks(task_request : taskrequest):
    if not task_request.title or not task_request.title.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "the title is empty"
            }
        )
    new_task = task(**task_request.model_dump())
    TASKS.append(task_id(new_task))






def task_id(task:task):
    if TASKS.len() == 0:
        task.id = 1
    else:
        task.id = TASKS[-1].id +1