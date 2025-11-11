from sqlalchemy import create_engine, Column, Integer, String, Sequence, JSON
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

Base = declarative_base()

class Word(Base):
    __tablename__ = 'words'
    id = Column(Integer, Sequence('word_id_seq'), primary_key=True)
    name = Column(String(50))
    info = Column(JSON)

engine = create_engine('sqlite:///example.db')
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()
