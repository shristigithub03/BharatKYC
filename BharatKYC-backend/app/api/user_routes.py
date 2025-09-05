from app.schemas.user import UserCreate, UserResponse
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db import SessionLocal
from app.services import user_service

router = APIRouter(prefix="/users", tags=["Users"])

# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/")
def create_user(name: str, email: str, phone: str, document_type: str = None, document_number: str = None, db: Session = Depends(get_db)):
    return user_service.create_user(db, name, email, phone, document_type, document_number)

@router.get("/{user_id}")
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = user_service.get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.get("/")
def get_all_users(db: Session = Depends(get_db)):
    return user_service.get_all_users(db)

@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    success = user_service.delete_user(db, user_id)
    if not success:
        raise HTTPException(status_code=404, detail="User not found")
    return {"message": "User deleted successfully"}
@router.put("/{user_id}")
def update_user(
    user_id: int,
    name: str = None,
    email: str = None,
    phone: str = None,
    document_type: str = None,
    document_number: str = None,
    db: Session = Depends(get_db),
):
    user = user_service.get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    updated_user = user_service.update_user(
        db, user_id, name, email, phone, document_type, document_number
    )
    return updated_user
