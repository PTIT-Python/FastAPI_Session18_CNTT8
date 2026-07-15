from fastapi import HTTPException, status
from sqlalchemy import text
from sqlalchemy.orm import Session

def check_health(db: Session):
    try:
        db.execute(text("SELECT 1"))
        
    except Exception:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Lỗi kết nối database")
    
    else:
        return {
            "message": "Kết nối database thành công"
        }