from fastapi import FastAPI
from app.core.config import settings
from app.middleware.cors import add_cors
from app.middleware.logging_middleware import LoggingMiddleware
from app.exceptions.exception_handlers import register_exception_handlers

from app.controllers.user_controller import router as user_router
from app.controllers.product_controller import router as product_router
from app.controllers.application_controller import router as application_router
from app.controllers.repayment_controller import router as repayment_router

app = FastAPI(title=settings.APP_TITLE)

add_cors(app)
app.add_middleware(LoggingMiddleware)
register_exception_handlers(app)

app.include_router(user_router)
app.include_router(product_router)
app.include_router(application_router)
app.include_router(repayment_router)

@app.get("/")
def health():
    return {"status": "ok", "app": settings.APP_TITLE}