from typing import List
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.loan_application import LoanApplication


class ApplicationRepository:
    def __init__(self, db: Session):
        self.db = db

    def get(self, app_id: int) -> LoanApplication | None:
        return self.db.get(LoanApplication, app_id)

    def create(self, app: LoanApplication) -> LoanApplication:
        self.db.add(app)
        self.db.commit()
        self.db.refresh(app)
        return app

    def list(self, skip: int = 0, limit: int = 10) -> List[LoanApplication]:
        stmt = select(LoanApplication).offset(skip).limit(limit)
        return list(self.db.scalars(stmt).all())

    def list_by_user(self, user_id: int, skip: int = 0, limit: int = 10) -> List[LoanApplication]:
        stmt = (
            select(LoanApplication)
            .where(LoanApplication.user_id == user_id)
            .offset(skip)
            .limit(limit)
        )
        return list(self.db.scalars(stmt).all())

    def update(self, app: LoanApplication) -> LoanApplication:
        self.db.commit()
        self.db.refresh(app)
        return app