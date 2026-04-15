from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from motor.motor_asyncio import AsyncIOMotorClient
from bson import ObjectId
import os
from dotenv import load_dotenv

load_dotenv( )

MONGO_URI = os.getenv("MONGO_URI")

Client = AsyncIOMotorClient(MONGO_URI)
db = Client["Euron"]  ## getting my DB from Mongo
euron_data = db["Eurolcol"] ## My collection or table from Database

app = FastAPI()

class eurondata(BaseModel):
    name:str
    phone:int
    city:str
    course:str
@app.post("/euronmongo")
async def data_enter(data:eurondata):
   result = await euron_data.insert_one(data.dict()) ## euron_data is table from DB where we are inserting record
   return str(result.inserted_id)

@app.get("/euronmongo_get")
async def euron_getdata():
    items =[]
    cursor = euron_data.find({}) ## euron_data is table from DB where we records. exits and we are fetching it 
    async for document in cursor:
        document["_id"] = str(document["_id"]) ## “MongoDB returns ObjectId which is a BSON type and not JSON serializable. FastAPI requires JS
                                               ## ON-compatible types, so converting ObjectId to string makes it serializable and resolves the error.”
        items.append(document)
    return items