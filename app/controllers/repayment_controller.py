from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.repayment_schema import RepaymentCreate, RepaymentOut
from app.services.repayment_service import RepaymentService

router = APIRouter(prefix="/repayments", tags=["Repayments"])

@router.post("", response_model=RepaymentOut, status_code=201)
def create_repayment(payload: RepaymentCreate, db: Session = Depends(get_db)):
    return RepaymentService(db).create(payload)

@router.get("/application/{loan_application_id}", response_model=list[RepaymentOut])
def list_repayments(loan_application_id: int, db: Session = Depends(get_db)):
    return RepaymentService(db).list_by_application(loan_application_id)