import psycopg2
import time 
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from psycopg2.extras import RealDictCursor
from .config import settings


SQLALCHEMY_DATABASE_URL=f'postgresql+psycopg2://{settings.database_username}:{settings.database_password}@{settings.database_hostname}:{settings.database_port}/{settings.database_name}'

engine=create_engine(SQLALCHEMY_DATABASE_URL)
Sessionlocal=sessionmaker(autocommit=False,autoflush=False,bind=engine)
Base = declarative_base()

def get_db():
    db=Sessionlocal()
    try:
        yield db 
    finally:
        db.close()



# we are using sqlalcemy so we are not using this

# while True:
#     try:
#         conn=psycopg2.connect(
#             database='fastapi',
#             host='localhost',
#             user='postgres',
#             password='vansh7535',
#             cursor_factory=RealDictCursor
#         )
#         cur=conn.cursor()
#         print('Database connection was sucessfull')
#         break
#     except Exception as error:
#         print('Connection failed')
#         print('Error',error)
#         time.sleep(2)
