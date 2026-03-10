from fastapi import FastAPI 
from pydantic import BaseModel 
from detection import analyze_claim

app=FastAPI()

class Message(BaseModel):
    text: str 


@app.post("/analyze")
def analyze(message: Message):
    result=analyze_claim(message.text)

    return result