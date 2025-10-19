from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from pymongo import MongoClient

app = FastAPI()

# MongoDB connection
client = MongoClient("mongodb://mongo:27017")
db = client["mydatabase"]
collection = db["formdata"]

class FormData(BaseModel):
    name: str
    email: str

@app.get("/")
def read_root():
    return {"message": "Welcome to the FastAPI backend!"}

@app.post("/data")
def create_data(item: FormData):
    if collection.find_one({"email": item.email}):
        raise HTTPException(status_code=400, detail="Email already exists")
    result = collection.insert_one(item.dict())
    return {"inserted_id": str(result.inserted_id)}

@app.get("/data")
def get_data():
    data = list(collection.find({}, {"_id": 0}))
    return {"data": data}