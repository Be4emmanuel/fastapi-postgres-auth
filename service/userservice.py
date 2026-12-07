from fastapi import HTTPException
from sqlalchemy.orm import session

from core.security.authHandler import Authhandler
from core.security.hashHelper import hashhelper
from db.repository.userRepo import userRepository
from db.schema.user import UserInCreate, UserInLogin, UserOutput, UserWithToken


class UserService:
    def __init__(self, session : session):
        self.__userRepository = userRepository(session=session)

    def signup(self, user_details : UserInCreate) -> UserOutput:
        if self.__userRepository.user_exist_by_email(email=user_details.email):
            raise HTTPException(status_code=400, detail="please login")
        
        hashed_password = hashhelper.get_password_hash(plain_password=user_details.password)
        user_details.password = hashed_password
        return self.__userRepository.create_user(user_data=user_details)

    def login(self, login_details : UserInLogin)-> UserWithToken:
        if not self.__userRepository.user_exist_by_email(email=login_details.email):
            raise HTTPException(status_code=400, details="Please ceate an Account")

        user = self.__userRepository.get_user_by_email(email=login_details.email)
        if hashhelper.verify_password(plain_password=login_details.password, hashed_password=user.password):
            token = Authhandler.sign_jwt(user_id = user-id)
            if token:
                return UserWithToken(token=token)
            raise HTTPException(status_code=500, detail = "unable to process request")
        raise HTTPException(status_code=400, details="please check your credentials")