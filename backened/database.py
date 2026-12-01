from sqlalchemy import create_engine  # Used to connect python with PostgreSQL db
#sessionmaker - create database sessions 
# declarative_base - creation of base class for db 
from sqlalchemy.orm import sessionmaker, declarative_base 

DATABASE_URL = 'postgresql://postgres:7027@localhost:5432/DB_Employee' # Database URL - username:password@host:port/db_name


#Creating the database engine - Engine is resposible for connecting Python to the database 
engine = create_engine(DATABASE_URL)

#This is used to perform db operations - Insert, select, update, delete 
SessionLocal = sessionmaker(
    autocommit = False, # Changes are not saved automatically
    autoflush = False, #SQLAlchemy will not automatically send changes to the db before every query
    bind = engine # Connect the esssion with db engine created
)  
# 
Base = declarative_base()

def get_db():
    db = SessionLocal()
    
    try:
        yield db
    finally:
        db.close()