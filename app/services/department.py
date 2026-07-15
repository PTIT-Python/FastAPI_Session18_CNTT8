from sqlalchemy.orm import Session
from fastapi import HTTPException, status

from ..models.student import Department

def create_department(db: Session, department_data: dict):
    try:
        department = Department(**department_data)
        
        db.add(department)
        db.flush()
        
    except Exception as e:
        db.rollback()
        print(e)
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Lỗi tạo department")
    
    else:
        db.commit()
        db.refresh(department)
        
        return department