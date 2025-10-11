from sqlalchemy import create_engine, Column, Integer, String, DateTime, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from config import DATABASE_URL

Base = declarative_base()
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)

class Article(Base):
    __tablename__ = 'articles'
    id = Column(Integer, primary_key=True)
    title = Column(String)
    summary = Column(Text)
    source = Column(String)
    category = Column(String)
    date = Column(DateTime)
    url = Column(String)
    image_url = Column(String)

def init_db():
    Base.metadata.create_all(engine)
