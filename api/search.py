from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

def match(txt, pat):
    for i in range(len(txt) - len(pat) + 1):
        if txt[i:i+len(pat)] == pat:
            return i
    return -1

class Data(BaseModel):
    text: str
    pattern: str

@app.post("/search")
def search(data: Data):
    return {"result": match(data.text, data.pattern)}