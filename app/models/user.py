from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.database import Base

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(100), unique=True, index=True)
    role: Mapped[str] = mapped_column(String(30))  # admin, loan_officer, customer
    hashed_password: Mapped[str] = mapped_column(String(255))

    # customer -> many applications
    applications = relationship(
        "LoanApplication",
        back_populates="customer",
        foreign_keys="LoanApplication.user_id",
        cascade="all, delete-orphan",
    )

    # loan officer -> many processed applications
    processed_applications = relationship(
        "LoanApplication",
        back_populates="officer",
        foreign_keys="LoanApplication.processed_by",
    )