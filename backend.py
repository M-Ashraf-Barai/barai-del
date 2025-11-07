from fastapi import FastAPI
import uvicorn
app = FastAPI()

@app.get("/get_name")
def get_name():
    return {"name": "Ashraf"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)