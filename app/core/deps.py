from fastapi import Header
from sqlalchemy.orm import Session
from app.repositories.user_repository import UserRepository
from app.exceptions.custom_exceptions import ForbiddenError, NotFoundError

def get_current_user_id(x_user_id: int | None = Header(default=None, alias="X-User-Id")) -> int:
    if x_user_id is None:
        raise ForbiddenError("X-User-Id header is required")
    return x_user_id

def require_role(db: Session, user_id: int, allowed: set[str]):
    user = UserRepository(db).get_by_id(user_id)
    if not user:
        raise NotFoundError("User not found")
    if user.role not in allowed:
        raise ForbiddenError(f"Action requires role in {sorted(list(allowed))}")
    return user