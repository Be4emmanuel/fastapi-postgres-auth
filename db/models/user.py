from core.database import Base
from sqlalchemy import Column, Integer, String

class User(Base):
    __tablename__="users"

    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(50), nullable=False)
    last_name = Column(String(100), nullable=False)
    email = Column(String(50), unique=True,index=True, nullable=False)
    password = Column(String(250))

