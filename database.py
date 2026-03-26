from sqlalchemy import create_engine 
from sqlalchemy.orm import Session,sessionmaker
from sqlalchemy.ext.declarative import declarative_base

# pip install pymysql (to install pymysql)
# pip install cryptography (also install cryptography for mysql error hasing issue it is convert the passord)

DATABASE_URL= "mysql+pymysql://root:Vermaji123@localhost:3306/fastApi_company"
engine=create_engine(DATABASE_URL)
Session_local=sessionmaker(autoflush=False,autocommit=False,bind=engine)
BASE=declarative_base()

def get_db():
    db=Session_local()
    try:
        yield db
    finally:
        db.close()
        



# pip install sqlalchemy (to install sqlalchemy)
# from sqlalchemy import create_engine 
# from sqlalchemy.orm import Session, sessionmaker
# from sqlalchemy.ext.declarative import declarative_base

# 👉 Ye SQLAlchemy ke main tools hain:
# create_engine → DB connection banata hai
# sessionmaker → DB session create karta hai
# declarative_base → models define karne ke liye base class

        
