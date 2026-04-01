from collections.abc import Callable

from fastapi import Header, HTTPException, status

from app.schemas.user import UserRole


def require_role(*allowed_roles: UserRole) -> Callable:
    def dependency(x_role: str = Header(default=UserRole.viewer.value)) -> str:
        if x_role not in {role.value for role in allowed_roles}:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Insufficient role permissions",
            )
        return x_role

    return dependency
