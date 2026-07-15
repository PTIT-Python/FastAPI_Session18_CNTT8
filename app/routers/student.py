from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from ..database import get_db
from ..services import student as student_service
from ..schemas.student import StudentCreate

student = APIRouter(
    prefix="/students",
    tags=["Student"]
)

@student.get("/")
def get_students(db: Session = Depends(get_db)):
    return student_service.get_students(db)

@student.post("/", status_code=status.HTTP_201_CREATED) 
def create_student(request_body: StudentCreate, db: Session = Depends(get_db)):
    return student_service.create_student(db, request_body.model_dump())
