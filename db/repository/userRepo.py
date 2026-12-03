from .base import baseRepository
from db.models.user import User
from db.schema.user import UserInCreate

class userRepository (baseRepository):
    def class_user(self, user_data: UserInCreate):
        newUser = User(user_data.model_dump(exclude_none=True))
        