# Banking Loan Management System (BLMS)

## 🚀 Tech Stack
- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- Pydantic
- Uvicorn

## 📌 Features
- User Management (Admin / Loan Officer / Customer)
- Loan Product Management
- Loan Applications
- Approval / Rejection workflow
- Repayments
- Business Rule validations
- Pagination

## 🛠 Setup

```bash
git clone <repo-url>
cd banking-lms
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
