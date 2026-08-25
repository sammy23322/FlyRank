from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "HEllo WOlrd"}

@app.get("/description")
async def description():
    return {"name":" Task API", "version":"1.0","endpoints":["/tasks"]}

@app.get("/health")
async def health():
    return {"status":"ok"}
