from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from ..database import get_db
from ..services import department as department_service
from ..schemas.department import DepartmentCreate

department = APIRouter(
    prefix="/departments",
    tags=["Department"]
)

@department.post("/", status_code=status.HTTP_201_CREATED) 
def create_department(request_body: DepartmentCreate, db: Session = Depends(get_db)):
    return department_service.create_department(db, request_body.model_dump())
