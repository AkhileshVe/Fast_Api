#main.py
from database import BASE,engine,Session,get_db
from fastapi import FastAPI,Depends, HTTPException
from schemas import Employee_Create,Employee_Show,Student_Create,Student_Show
from typing import List
from model import Employee,Student

app=FastAPI()


# This line is for create table automecticlly 
BASE.metadata.create_all(bind=engine)

@app.get("/")
def hello():
    return {"msg":"database connection success"}


@app.get("/emp_show",response_model=List[Employee_Show])
def employees_show(db:Session=Depends(get_db)):
    
    rec = db.query(Employee).all()
    print(rec)
    return rec
    
@app.post("/emp_create",response_model=Employee_Show)
def employee_create(emp_data : Employee_Create, db:Session=Depends(get_db)):
    emp_rec = Employee(**emp_data.dict())
    db.add(emp_rec)
    db.commit()
    db.refresh(emp_rec)
    return emp_rec

# @app.get("/emp_single_rec/{emp_id}")
# def employee_single_rec(emp_id:int, db:Session=Depends(get_db)):
#     emp_rc = db.query(Employee).filter(Employee.emp_id == emp_id).first()
#     if emp_rc is None:
#         raise HTTPException(status_code=404, detail="Employee Not Found")

@app.put("/emp_update/{emp_id}",response_model=Employee_Show)
def employee_single_rec(emp_id:int,emp_upd:Employee_Create, db:Session=Depends(get_db)):
    emp_rc = db.query(Employee).filter(Employee.emp_id == emp_id).first()
    if emp_rc is None:
        raise HTTPException(status_code=404, detail="Employee Not Found")
    emp_rc.name = emp_upd.name
    emp_rc.age = emp_upd.age
    emp_rc.salary = emp_upd.salary
    emp_rc.city = emp_upd.city
    db.commit()
    db.refresh(emp_rc)
    return emp_rc



@app.delete("/emp_delete/{emp_id}")
def employee_delete(emp_id:int, db:Session=Depends(get_db)):
    emp_rc = db.query(Employee).filter(Employee.emp_id == emp_id).first()
    if emp_rc is None:
        raise HTTPException(status_code=404, detail="Employee Not Found")
    db.delete(emp_rc)
    db.commit()
    return {"message": "employee delete successfully"}




#  student

@app.get("/stu_show",response_model=List[Student_Show])
def student_show(db:Session=Depends(get_db)):
    rec = db.query(Student).all()
    return rec

@app.post("/stud_create",response_model=Student_Show)
def student_create(stu_data:Student_Create,db:Session=Depends(get_db)):
    stu_rec = Student(**stu_data.dict())
    db.add(stu_rec)
    db.commit()
    db.refresh(stu_rec)
    return stu_rec