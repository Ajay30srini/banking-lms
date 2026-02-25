from sqlalchemy.orm import Session
from app.models.loan_application import LoanApplication
from app.repositories.application_repository import ApplicationRepository
from app.repositories.product_repository import ProductRepository
from app.repositories.user_repository import UserRepository
from app.repositories.repayment_repository import RepaymentRepository
from app.schemas.application_schema import ApplicationCreate, ApplicationStatusUpdate
from app.exceptions.custom_exceptions import BadRequestError, NotFoundError, ForbiddenError

ALLOWED_STATUSES = {"pending", "approved", "rejected", "disbursed", "closed"}

class ApplicationService:
    def __init__(self, db: Session):
        self.db = db
        self.apps = ApplicationRepository(db)
        self.users = UserRepository(db)
        self.products = ProductRepository(db)
        self.repayments = RepaymentRepository(db)

    def create(self, data: ApplicationCreate) -> LoanApplication:
        user = self.users.get_by_id(data.user_id)
        if not user:
            raise NotFoundError("User not found")
        if user.role != "customer":
            raise ForbiddenError("Only customers can apply for loans")

        product = self.products.get(data.product_id)
        if not product:
            raise NotFoundError("Loan product not found")

        if data.requested_amount <= 0:
            raise BadRequestError("requested_amount must be > 0")

        if data.requested_amount > product.max_amount:
            raise BadRequestError("Requested amount exceeds product max_amount")

        app = LoanApplication(
            user_id=data.user_id,
            product_id=data.product_id,
            requested_amount=data.requested_amount,
            status="pending",
        )
        return self.apps.create(app)

    def list_all(self, skip: int = 0, limit: int = 10) -> list[LoanApplication]:
        return self.apps.list(skip, limit)

    def list_for_user(self, user_id: int, skip: int = 0, limit: int = 10) -> list[LoanApplication]:
        return self.apps.list_by_user(user_id, skip, limit)

    def get(self, app_id: int) -> LoanApplication:
        app = self.apps.get(app_id)
        if not app:
            raise NotFoundError("Loan application not found")
        return app

    def outstanding(self, app_id: int) -> float:
        app = self.get(app_id)
        approved = float(app.approved_amount or 0.0)
        paid = float(self.repayments.total_paid(app_id))
        return max(0.0, approved - paid)

    def update_status(self, app_id: int, data: ApplicationStatusUpdate) -> LoanApplication:
        if data.status not in ALLOWED_STATUSES:
            raise BadRequestError(f"Invalid status. Allowed: {sorted(list(ALLOWED_STATUSES))}")

        app = self.get(app_id)

        officer = self.users.get_by_id(data.officer_id)
        if not officer:
            raise NotFoundError("Officer not found")
        if officer.role != "loan_officer":
            raise ForbiddenError("Only loan_officer can approve/reject/disburse/close")

        product = self.products.get(app.product_id)
        if not product:
            raise NotFoundError("Loan product not found")

        # rules
        if data.status in {"approved", "rejected"} and app.status != "pending":
            raise BadRequestError("Only pending applications can be approved/rejected")

        if data.status == "approved":
            if data.approved_amount is None:
                raise BadRequestError("approved_amount is required when approving")
            if data.approved_amount <= 0:
                raise BadRequestError("approved_amount must be > 0")
            if data.approved_amount > product.max_amount:
                raise BadRequestError("approved_amount exceeds product max_amount")

            app.approved_amount = data.approved_amount
            app.status = "approved"
            app.processed_by = officer.id

        elif data.status == "rejected":
            app.status = "rejected"
            app.processed_by = officer.id

        elif data.status == "disbursed":
            if app.status != "approved":
                raise BadRequestError("Only approved applications can be disbursed")
            app.status = "disbursed"
            app.processed_by = officer.id

        elif data.status == "closed":
            if app.status != "disbursed":
                raise BadRequestError("Only disbursed loans can be closed")
            if self.outstanding(app.id) > 0:
                raise BadRequestError("Cannot close loan until outstanding becomes 0")
            app.status = "closed"
            app.processed_by = officer.id

        else:
            # pending -> allowed only if you want reset; keeping strict:
            raise BadRequestError("Status transition not allowed")

        return self.apps.update(app)