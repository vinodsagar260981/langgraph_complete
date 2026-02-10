from fastapi import FastAPI # type: ignore
from dotenv import load_dotenv
from pydantic import BaseModel
from typing import TypedDict

load_dotenv()

app = FastAPI()



@app.get("/")
def read_root():
    return {"Hello": "World"}

