import os
from dotenv import load_dotenv
from fastapi import FastAPI
from supabase import create_client

load_dotenv()

supabase = create_client(os.getenv("SUPABASE_URL"), os.getenv("SUPABASE_KEY"))

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Hello from my Study Tracker backend"}


@app.get("/topics")
def get_topics():
    response = supabase.table("topics").select("*").execute()
    return response.data