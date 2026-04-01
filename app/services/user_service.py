from sqlalchemy.orm import Session

from app.models.user import User
from app.schemas.user import UserCreate, UserStatus, UserUpdate


def create_user(db: Session, user_in: UserCreate) -> User:
    user = User(
        username=user_in.username,
        email=user_in.email,
        role=user_in.role.value,
        status=user_in.status.value,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def list_users(db: Session) -> list[User]:
    return db.query(User).all()


def get_user(db: Session, user_id: int) -> User | None:
    return db.query(User).filter(User.id == user_id).first()


def update_user(db: Session, user_id: int, user_in: UserUpdate) -> User | None:
    user = get_user(db, user_id)
    if not user:
        return None

    payload = user_in.model_dump(exclude_none=True)
    for key, value in payload.items():
        if key in {"role", "status"}:
            value = value.value
        setattr(user, key, value)

    db.commit()
    db.refresh(user)
    return user


def update_user_status(db: Session, user_id: int, status: UserStatus) -> User | None:
    user = get_user(db, user_id)
    if not user:
        return None

    user.status = status.value
    db.commit()
    db.refresh(user)
    return user


def delete_user(db: Session, user_id: int) -> bool:
    user = get_user(db, user_id)
    if not user:
        return False

    db.delete(user)
    db.commit()
    return True
