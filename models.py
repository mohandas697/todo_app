from sqlalchemy import Column,Integer,String,Boolean,text
from database import Base

class Todo(Base):
    __tablename__ = "todo_tbl"

    id = Column(Integer, primary_key=True)
    title = Column(String(255), nullable=False)
    description = Column(String(1000))
    completed = Column(Boolean, nullable=False, server_default=text("false"))