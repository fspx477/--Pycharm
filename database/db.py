from sqlalchemy.orm import sessionmaker, declarative_base

from  sqlalchemy import create_engine

DATABASE_URL="postgresql://postgres:9182@localhost:5432/pycharm"

engine=create_engine(DATABASE_URL)
Sessionlocal=sessionmaker(bind=engine)




Base=declarative_base()