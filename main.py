from fastapi import FastAPI
from contextlib import asynccontextmanager
from util.init_db import create_tables
from router.auth import authRouter

@asynccontextmanager
async def lifespan(app: FastAPI):
    #Initailize Db at start
    create_tables()
    yield #separation point, after the yield is when the application closing and it is good to clean things up. 

app = FastAPI(lifespan=lifespan)
app.include_router(router=authRouter, tags=["auth"], prefix="/auth")

@app.get("/health")
def health_check():
    return {"status": "Running..."}


