from sqlalchemy.orm import Session
from app.models.user import User

# Create a new user
def create_user(
    db: Session,
    name: str,
    email: str,
    phone: str,
    document_type: str | None = None,
    document_number: str | None = None
) -> User:
    user = User(
        name=name,
        email=email,
        phone=phone,
        document_type=document_type,
        document_number=document_number,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


# Get user by ID
def get_user(db: Session, user_id: int) -> User | None:
    return db.query(User).filter(User.id == user_id).first()


# Get all users
def get_all_users(db: Session) -> list[User]:
    return db.query(User).all()


# Update user
def update_user(
    db: Session,
    user_id: int,
    name: str | None = None,
    email: str | None = None,
    phone: str | None = None,
    document_type: str | None = None,
    document_number: str | None = None
) -> User | None:
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        return None

    if name:
        user.name = name
    if email:
        user.email = email
    if phone:
        user.phone = phone
    if document_type:
        user.document_type = document_type
    if document_number:
        user.document_number = document_number

    db.commit()
    db.refresh(user)
    return user


# Delete a user
def delete_user(db: Session, user_id: int) -> bool:
    user = db.query(User).filter(User.id == user_id).first()
    if user:
        db.delete(user)
        db.commit()
        return True
    return False
