from sqlalchemy import Column,Integer,String
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class BookDB(Base):
    __tablename__ = 'book'
    id = Column(Integer,primary_key=True,index = True)
    title = Column(String)
    author = Column(String)
    description = Column(String)
    price = Column(String)
    