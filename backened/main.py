from fastapi import FastAPI,HTTPException, status, Depends
from database import Base, engine, get_db
from sqlalchemy.orm import Session
from models import emp_Model , Department
from schemas import EmployeeCreate, EmployeeResponse , DepartmentCreate,DepartmentResponse


app = FastAPI()


Base.metadata.create_all(bind= engine)

# =====================================================
#                  DEPARTMENT APIs
# =====================================================


# CREATE DEPARTMENT
@app.post(
    "/departments",response_model=DepartmentResponse,status_code=status.HTTP_201_CREATED)
def create_department(department: DepartmentCreate, db: Session = Depends(get_db)):
    new_department = Department( **department.model_dump())

    db.add(new_department)
    db.commit()
    db.refresh(new_department)

    return new_department


# GET ALL DEPARTMENTS
@app.get(
    "/departments",response_model=list[DepartmentResponse])
def get_departments(db: Session = Depends(get_db)):

    departments = db.query(Department).all()

    return departments


# GET SINGLE DEPARTMENT
@app.get("/departments/{department_id}",response_model=DepartmentResponse)
def get_department(department_id: int,db: Session = Depends(get_db)):

    department = (db.query(Department).filter(Department.id == department_id).first())

    if not department:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Department not found")

    return department




# =====================================================
#                    EMPLOYEE APIs
# =====================================================


# CREATE EMPLOYEE
@app.post("/Employee/", response_model=EmployeeResponse, status_code=status.HTTP_201_CREATED)
def create_employee(employee: EmployeeCreate, db: Session = Depends(get_db)):
     # Check department exists
    department = (
        db.query(Department).filter(Department.id == employee.department_id).first()
    )
    if not department:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Department not found")
    new_employee = emp_Model(**employee.model_dump())
    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)
    return new_employee


## READ single students
@app.get('/Employee/{employee_id}', response_model = EmployeeResponse)
def get_employee(employee_id: int, db: Session = Depends(get_db)):
    employee = db.query(emp_Model).filter(emp_Model.id == employee_id).first()
    if not employee:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND)
    return employee


## READ/VIEW
@app.get('/Employee/',response_model=list[EmployeeResponse]
)
def read_employee(db: Session = Depends(get_db)):
    return db.query(emp_Model).all()

## UPDATE
@app.put('/Employee/{employee_id}', response_model = EmployeeResponse)
def update_employee(employee_id: int, employee: EmployeeCreate, db: Session = Depends(get_db)):
    db_employee = db.query(emp_Model).filter(emp_Model.id == employee_id).first()
    if not db_employee:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Employee not found")
      # Check department exists
    department = (db.query(Department).filter(Department.id == employee.department_id ).first())
    if not department:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Department not found")
    for key, value in employee.model_dump().items():
        setattr(db_employee, key, value)
    db.commit()
    db.refresh(db_employee)
    return db_employee


## delete 
@app.delete("/Employee/{employee_id}", status_code=status.HTTP_200_OK)
def delete_student(employee_id: int, db: Session = Depends(get_db)):
    db_employee = (
        db.query(emp_Model)
        .filter(emp_Model.id == employee_id)
        .first()
    ) 

    db.delete(db_employee)
    db.commit()

    return {
        "message": "Employee deleted successfully",
        "deleted_id": employee_id
    }
    

