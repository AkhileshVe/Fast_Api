from pydantic import BaseModel

class Employee_PD(BaseModel):
    emp_id : int
    name : str
    age : int
    salary: int
    city: str

class Employee_Show(Employee_PD):
    pass
    class config:
        orm_mode = True

class Employee_Create(Employee_PD):
    pass
    class config:
        orm_mode = True


# student
class Student_PD(BaseModel):
    roll_id : int
    name : str
    age : int
    sub: str
    city: str


class Student_Show(Student_PD):
    pass
    class config:
        orm_mode = True

class Student_Create(Student_PD):
    pass
    class config:
        orm_mode = True