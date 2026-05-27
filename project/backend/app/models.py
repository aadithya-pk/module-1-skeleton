from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from .database import Base

class User(Base):

    __tablename__ = "users"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    email = Column(
        String,
        unique=True,
        index=True
    )

    full_name = Column(String)

    phone = Column(String)

    hashed_password = Column(String)