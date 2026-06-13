from fastapi import FastAPI,HTTPExceptions
from pydantic import BaseModel
from typing import Optional
from Employeemodels import Employee_Management
import uvicorn

App1 = FastAPI()

class Employee(BaseModel):
    EmployeeID : str
    Name : str
    Department : str
    Salary : int
    
class EmployeeUpdate(BaseModel):
    EmployeeID: Optional[str] 
    Name: Optional[str]
    Department: Optional[str] 
    Salary: Optional[int] 


@App1.get('/employee')
def getEmployeeFacts():
    return Employee_Management

@App1.get('/employee/{ID}')
def getEmployees(EmployeeID:str):
    if 'ID' == EmployeeID:
        return EmployeeID

@App1.post('/employee')
def postEmployees(Employee):
    data = Employee.dict()
    emp_post = Employee.create(data)
    if error:
        return('Details not added.')

@App1.put('/employee/{ID}')
def updateEmployees(EmployeeID:str, Employee :EmployeeUpdate):
    data = Employee.dict()
    emp_put = Employee.update(data)
    if error:
        return('Details not updated')

@App1.patch('/employee/{ID}')
def patchEmployees(EmployeeID:str, Employee :EmployeeUpdate):
    data = Employee.dict()
    emp_patch = Employee.patch(data)
    if error:
        return('Details not updated')

@App1.delete('/employee/{ID}')
def deleteEmployees(EmployeeID:str):
    emp_del = Employee.delete(EmployeeID)
    if error:
        return("Details not deleted")
