from sqlalchemy import ForeignKey, String, Float
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.database import Base

class LoanApplication(Base):
    __tablename__ = "loan_applications"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    product_id: Mapped[int] = mapped_column(ForeignKey("loan_products.id", ondelete="RESTRICT"), index=True)

    requested_amount: Mapped[float] = mapped_column(Float)
    approved_amount: Mapped[float | None] = mapped_column(Float, nullable=True)

    status: Mapped[str] = mapped_column(String(30), default="pending")
    processed_by: Mapped[int | None] = mapped_column(ForeignKey("users.id", ondelete="SET NULL"), nullable=True)

    customer = relationship("User", back_populates="applications", foreign_keys=[user_id])
    officer = relationship("User", back_populates="processed_applications", foreign_keys=[processed_by])
    product = relationship("LoanProduct", back_populates="applications")

    repayments = relationship("Repayment", back_populates="application", cascade="all, delete-orphan")