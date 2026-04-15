from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class TopicRequest(BaseModel):
    topic: str

@app.get("/")
def root():
    return {"status": "ok"}

@app.post("/generate")
def generate(req: TopicRequest):
    return {"message": f"Received topic: {req.topic}"}
