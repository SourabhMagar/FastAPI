from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

db_url = "postgresql://postgres:Sourabh%4011@localhost:5432/Sourabh"
engine = create_engine(db_url)
session = sessionmaker(autocommit=False, autoflush=False, bind=engine)