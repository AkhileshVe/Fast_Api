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