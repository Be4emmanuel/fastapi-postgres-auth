from fastapi import APIRouter
from db.schema.user import UserInCreate, UserInLogin

authRouter = APIRouter()

@authRouter.post("/login")
def login(loginDatails : UserInLogin):
    return {"data": loginDatails}

@authRouter.post("/signup")
def signup(signupDetails : UserInCreate):
    return {"data": signupDetails}