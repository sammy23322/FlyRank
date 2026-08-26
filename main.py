from fastapi import FastAPI, HTTPException

app = FastAPI()

BOOKS = [
    {'id': 1, 'title': 'Title One','done':'true' },
    {'id': 2,'title': 'Title Two', 'done': 'true'},
    {'id': 3,'title': 'Title Three','done':'true'},
]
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
    return BOOKS

@app.get("/tasks/{id}")
async def tasks_by_id(id:int):
    for book in BOOKS:
        if book.get('id') == id:
            return book
    raise HTTPException(status_code=404 ,detail='item not found because id does not exist')
