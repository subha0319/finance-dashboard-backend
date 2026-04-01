from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.user import UserCreate, UserResponse, UserRole, UserStatus
from app.services.rbac import require_role
from app.services.user_service import (
    create_user,
    delete_user,
    get_user,
    list_users,
    update_user,
    update_user_status,
)

router = APIRouter(prefix="/users", tags=["Users"])


@router.post("", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user_endpoint(
    payload: UserCreate,
    db: Session = Depends(get_db),
    _: str = Depends(require_role(UserRole.admin)),
):
    return create_user(db, payload)


@router.get("", response_model=list[UserResponse])
def list_users_endpoint(
    db: Session = Depends(get_db),
    _: str = Depends(require_role(UserRole.admin, UserRole.analyst)),
):
    return list_users(db)


@router.get("/{user_id}", response_model=UserResponse)
def get_user_endpoint(
    user_id: int,
    db: Session = Depends(get_db),
    _: str = Depends(require_role(UserRole.admin, UserRole.analyst)),
):
    user = get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.put("/{user_id}", response_model=UserResponse)
def put_user_endpoint(
    user_id: int,
    payload: UserCreate,
    db: Session = Depends(get_db),
    _: str = Depends(require_role(UserRole.admin)),
):
    user = update_user(db, user_id, payload)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.patch("/{user_id}/status", response_model=UserResponse)
def patch_user_status_endpoint(
    user_id: int,
    status_value: UserStatus,
    db: Session = Depends(get_db),
    _: str = Depends(require_role(UserRole.admin)),
):
    user = update_user_status(db, user_id, status_value)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user_endpoint(
    user_id: int,
    db: Session = Depends(get_db),
    _: str = Depends(require_role(UserRole.admin)),
):
    deleted = delete_user(db, user_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="User not found")
    return Response(status_code=status.HTTP_204_NO_CONTENT)
