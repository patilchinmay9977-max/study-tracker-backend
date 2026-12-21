from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello from my Study Tracker backend"}

@app.get("/topics")
def get_topics():
    return [
        {"id": 1, "title": "Stack", "status": "Done"},
        {"id": 2, "title": "Queue", "status": "In progress"},
    ]