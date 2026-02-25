from sqlalchemy import String, Float, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.database import Base

class LoanProduct(Base):
    __tablename__ = "loan_products"

    id: Mapped[int] = mapped_column(primary_key=True)
    product_name: Mapped[str] = mapped_column(String(200))
    interest_rate: Mapped[float] = mapped_column(Float)
    max_amount: Mapped[float] = mapped_column(Float)
    tenure_months: Mapped[int] = mapped_column(Integer)
    description: Mapped[str] = mapped_column(String(2000))

    applications = relationship("LoanApplication", back_populates="product", cascade="all, delete-orphan")