from sqlalchemy.orm import Session
from sqlalchemy import select, func
from app.models.repayment import Repayment

class RepaymentRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, rep: Repayment) -> Repayment:
        self.db.add(rep)
        self.db.commit()
        self.db.refresh(rep)
        return rep

    def list_by_application(self, loan_application_id: int) -> list[Repayment]:
        stmt = select(Repayment).where(Repayment.loan_application_id == loan_application_id).order_by(Repayment.id.asc())
        return list(self.db.scalars(stmt).all())

    def total_paid(self, loan_application_id: int) -> float:
        stmt = select(func.coalesce(func.sum(Repayment.amount_paid), 0.0)).where(
            Repayment.loan_application_id == loan_application_id
        )
        return float(self.db.scalar(stmt) or 0.0)