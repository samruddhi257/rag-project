from fastapi import FastAPI
from pydantic import BaseModel
from generation import generate_answer
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins =["http://localhost:3000"],
    allow_credentials = True,
    allow_methods = ["*"] ,
    allow_headers = ["*"]
)

class ChatRequest(BaseModel):
    question:str

@app.get("/")
def home():
    return {"message": "Backend Running"}

@app.post("/chat")
def chat(request: ChatRequest):
    answer = generate_answer(request.question)
    return {
        "question": request.question,
        "answer": answer
    }