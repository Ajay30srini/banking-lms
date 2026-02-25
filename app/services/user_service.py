from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.user_schema import UserCreate, UserUpdate
from app.repositories.user_repository import UserRepository
from app.services.security import hash_password
from app.exceptions.custom_exceptions import BadRequestError, NotFoundError

class UserService:
    def __init__(self, db: Session):
        self.repo = UserRepository(db)

    def create_user(self, data: UserCreate) -> User:
        if self.repo.get_by_email(data.email):
            raise BadRequestError("Email already registered")
        user = User(
            name=data.name,
            email=data.email,
            role=data.role,
            hashed_password=hash_password(data.password),
        )
        return self.repo.create(user)

    def list_users(self, skip: int = 0, limit: int = 10) -> list[User]:
        return self.repo.list(skip, limit)

    def get_user(self, user_id: int) -> User:
        user = self.repo.get_by_id(user_id)
        if not user:
            raise NotFoundError("User not found")
        return user

    def update_user(self, user_id: int, data: UserUpdate) -> User:
        user = self.get_user(user_id)
        payload = data.model_dump(exclude_unset=True)
        for k, v in payload.items():
            setattr(user, k, v)
        return self.repo.update(user)

    def delete_user(self, user_id: int) -> None:
        user = self.get_user(user_id)
        self.repo.delete(user)