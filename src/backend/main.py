from fastapi import FastAPI
from models.models import *
from database.connection import create_db_and_tables
from api.DonasiUangRoute import router as DonasiUangRouter

app = FastAPI()

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

app.include_router(DonasiUangRouter)

@app.get("/")
async def root():
    return {"message": "Hello World"}