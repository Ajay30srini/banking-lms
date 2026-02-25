from sqlalchemy.orm import Session
from datetime import date
from app.models.repayment import Repayment
from app.repositories.application_repository import ApplicationRepository
from app.repositories.repayment_repository import RepaymentRepository
from app.schemas.repayment_schema import RepaymentCreate
from app.exceptions.custom_exceptions import BadRequestError, NotFoundError

class RepaymentService:
    def __init__(self, db: Session):
        self.db = db
        self.apps = ApplicationRepository(db)
        self.reps = RepaymentRepository(db)

    def create(self, data: RepaymentCreate) -> Repayment:
        app = self.apps.get(data.loan_application_id)
        if not app:
            raise NotFoundError("Loan application not found")

        if app.status not in {"disbursed", "approved"}:
            raise BadRequestError("Repayments allowed only after approval/disbursement")

        if app.approved_amount is None:
            raise BadRequestError("Loan must be approved before repayment")

        if data.amount_paid <= 0:
            raise BadRequestError("amount_paid must be > 0")

        # transactional insert
        rep = Repayment(
            loan_application_id=data.loan_application_id,
            amount_paid=data.amount_paid,
            payment_date=data.payment_date or date.today(),
            payment_status=data.payment_status,
        )
        return self.reps.create(rep)

    def list_by_application(self, loan_application_id: int):
        return self.reps.list_by_application(loan_application_id)