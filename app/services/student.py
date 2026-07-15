from sqlalchemy.orm import Session, joinedload
from fastapi import HTTPException, status

from ..models.student import Student

def create_student(db: Session, student_data: dict):
    try:
        student = Student(**student_data)
        
        db.add(student)
        db.flush()
        
    except Exception:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Lỗi tạo student")
    
    else:
        db.commit()
        db.refresh(student)
        
        return student
    
def get_students(db: Session):
    return db.query(Student).options(joinedload(Student.department)).all()    
