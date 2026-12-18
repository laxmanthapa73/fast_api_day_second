from sqlalchemy import create_engine
import os
from sqlalchemy.orm import sessionmaker , DeclarativeBase
from dotenv import load_dotenv


load_dotenv()

url = os.getenv("DB_CONNECTION")

engine = create_engine(url,echo = True)
Sessionlocal = sessionmaker(bind=engine)
class Base(DeclarativeBase):
    pass 

# database dependency

def get_db():
    data = Sessionlocal()
    try:
        yield data
    finally:
        data.close()