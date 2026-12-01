from sqlalchemy import Column, String, Integer , Date , ForeignKey

from database import Base
from sqlalchemy.orm import relationship


class Department(Base):
    __tablename__ = "Department"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String(50), nullable=False)

    manager_name = Column(String(50), nullable=False)

    # One Department → Many Employees
    employees = relationship("emp_Model", back_populates="department")

class emp_Model(Base):
    __tablename__ = 'Employee'
    
    id = Column(Integer, primary_key=True,index=True)
    
    name = Column(String(50), nullable=False)
    
    salary = Column(Integer, nullable=False)
    
    designation = Column(String(20), nullable=False)
    
    joining_date = Column(String(30), nullable =False)
    
    email =Column(String(30), nullable = False)
    
  
    department_id = Column(
        Integer,    
        ForeignKey("Department.id"),
        nullable=False
    )
    
 # Many Employees → One Department
    department = relationship("Department", back_populates="employees")