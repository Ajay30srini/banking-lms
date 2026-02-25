from sqlalchemy import ForeignKey, String, Float, Date
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import date
from app.core.database import Base

class Repayment(Base):
    __tablename__ = "repayments"

    id: Mapped[int] = mapped_column(primary_key=True)
    loan_application_id: Mapped[int] = mapped_column(ForeignKey("loan_applications.id", ondelete="CASCADE"), index=True)
    amount_paid: Mapped[float] = mapped_column(Float)
    payment_date: Mapped[date] = mapped_column(Date, default=date.today)
    payment_status: Mapped[str] = mapped_column(String(20), default="completed")  # completed, pending

    application = relationship("LoanApplication", back_populates="repayments")