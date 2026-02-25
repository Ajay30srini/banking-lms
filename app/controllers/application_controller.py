from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.schemas.application_schema import ApplicationCreate, ApplicationOut, ApplicationStatusUpdate
from app.services.application_service import ApplicationService
from app.core.deps import get_current_user_id, require_role

router = APIRouter(prefix="/applications", tags=["Loan Applications"])

@router.post("", response_model=ApplicationOut, status_code=201)
def create_application(payload: ApplicationCreate, db: Session = Depends(get_db)):
    return ApplicationService(db).create(payload)

@router.get("", response_model=list[ApplicationOut])
def list_applications(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db),
    user_id: int = Depends(get_current_user_id),
):
    # admin/officer sees all, customer sees only own
    user = require_role(db, user_id, {"admin", "loan_officer", "customer"})
    svc = ApplicationService(db)
    if user.role == "customer":
        return svc.list_for_user(user.id, skip, limit)
    return svc.list_all(skip, limit)

@router.get("/{app_id}", response_model=ApplicationOut)
def get_application(app_id: int, db: Session = Depends(get_db)):
    return ApplicationService(db).get(app_id)

@router.get("/{app_id}/outstanding")
def outstanding(app_id: int, db: Session = Depends(get_db)):
    return {"loan_application_id": app_id, "outstanding": ApplicationService(db).outstanding(app_id)}

@router.put("/{app_id}/status", response_model=ApplicationOut)
def update_status(app_id: int, payload: ApplicationStatusUpdate, db: Session = Depends(get_db)):
    return ApplicationService(db).update_status(app_id, payload)