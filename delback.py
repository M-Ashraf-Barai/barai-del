# backend.py
from fastapi import FastAPI

app = FastAPI()

@app.get("/get_name")
def get_name():
    return {"name": "Ashraf"}
