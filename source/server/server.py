from datetime import datetime
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class data3payload(BaseModel):
    data3save: str

data1 = input("Parameter : ")
data2 = input("Powershell command : ")

@app.get("/inputss")
def inputss():

    return {"parameter:": data1, "Powershell command": data2}


@app.post("/data3save")
def data3save(payload: data3payload):
    timess = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("saves.txt", "a", encoding="utf-8") as f:
        f.write(f"[{timess}] client result={payload.data3save}\n")
    return {"status": "saved", "time": timess}