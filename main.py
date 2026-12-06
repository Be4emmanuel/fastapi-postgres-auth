from contextlib import asynccontextmanager

from fastapi import FastAPI

from router.auth import authRouter
from util.init_db import create_tables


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


