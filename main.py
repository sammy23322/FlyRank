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
    id: Optional[int] = Field(description= "ID  is not needed on create", default=None)  
    title: str
    done: Optional[bool] = Field(default=False)

    class Config:
        
        json_schema_extra  = {
        "examples" :[ {
            "title":"a new todo"}]
        }
        



def task_id(task:task):
    """generates task id for new task"""
    if not TASKS:
        task.id = 1
    else:
        task.id = TASKS[-1].id +1 

    return task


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
    """Get entire lists of tasks"""
    return TASKS

@app.get("/tasks/{id}")
async def tasks_by_id(id:int):
    """Get the task by Id"""
    for task in TASKS:
        if task.id== id:
            return task
    raise HTTPException(status_code=404 ,detail='item not found because id does not exist')


@app.post("/tasks/add",status_code= status.HTTP_201_CREATED)
async def create_tasks(task_create : taskrequest):
    """Create a new task"""
    if not task_create.title or not task_create.title.strip():
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail={
                "the title is empty"
            }
        )
    new_task = task(**task_create.model_dump())
    TASKS.append(task_id(new_task))


@app.put("/tasks/{id}",status_code=status.HTTP_200_OK)
async def update_tasks(id:int,task_request : taskrequest):
    """Updating tasks by their ID"""

    task = next(
        (task for task in TASKS if task.id==id),
        None
    )


    if task is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND ,detail='item not found because id does not exist')

    if not task_request.title or not task_request.title.strip():
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,detail="the title should not be empty")

    task.title = task_request.title
    task.done = task_request.done

    return task    
        
    
@app.delete("/tasks/{id}",status_code= status.HTTP_204_NO_CONTENT)
def delete_task_by_id(id:int):
    """ Delete tha tasks by id """

    for task in TASKS:
        if task.id == id:
            TASKS.remove(task)
            return

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="ID {id}not found")