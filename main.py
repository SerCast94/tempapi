from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
last_temp = 0.0

class Temp(BaseModel):
    temperature: float

@app.post("/temperature")
def post_temp(data: Temp):
    global last_temp
    last_temp = data.temperature
    return {"status": "ok"}

@app.get("/temperature")
def get_temp():
    return {"temperature": last_temp}
