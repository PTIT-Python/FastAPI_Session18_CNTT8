from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..database import get_db
from ..services import database as database_service

database = APIRouter(
    prefix="/database",
    tags=["Database"]
)

@database.get("/")
def get_database_health(db: Session = Depends(get_db)):
    database_service.check_health(db)
