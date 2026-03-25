from fastapi import FastAPI
from app.llm import get_response
from app.logger import log_interaction
from app.evaluator import evaluate_response
from app.database import save_to_db

app = FastAPI()

@app.get("/")
def home():
    return {"message": "LLMOps running"}

from fastapi import FastAPI, Body

@app.post("/chat")
def chat(messages: list = Body(...)):
    user_input = messages[-1]["content"]
    response = get_response(messages)
    score = evaluate_response(response)

    log_interaction(user_input, response)
    save_to_db(user_input, response, score)

    return {
        "response": response,
        "quality": score
    }