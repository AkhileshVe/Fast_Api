from sqlalchemy import Column,Integer,String
from database import BASE

class Employee(BASE):
    __tablename__="employees"
    emp_id=Column(Integer,primary_key=True,index=False)
    name=Column(String(20),nullable=False)
    age=Column(Integer,nullable=False)
    salary=Column(Integer,nullable=False)
    city=Column(String(20),nullable=False)


class Student(BASE):
    __tablename__="student"
    roll_id=Column(Integer,primary_key=True,index=False)
    name=Column(String(20),nullable=False)
    age=Column(Integer,nullable=False)
    sub= Column(String(20),nullable=False)
    city=Column(String(20),nullable=False)