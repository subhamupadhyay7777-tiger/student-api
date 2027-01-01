from sqlalchemy import Column, Integer, String
from database import Base

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True, nullable=False)
    roll_no = Column(Integer, unique=True, index=True, nullable=False)
    branch = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)