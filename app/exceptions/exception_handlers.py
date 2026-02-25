from fastapi import Request
from fastapi.responses import JSONResponse
from app.exceptions.custom_exceptions import NotFoundError, BadRequestError, ForbiddenError

def register_exception_handlers(app):
    @app.exception_handler(NotFoundError)
    async def not_found_handler(_: Request, exc: NotFoundError):
        return JSONResponse(status_code=404, content={"detail": exc.message})

    @app.exception_handler(BadRequestError)
    async def bad_request_handler(_: Request, exc: BadRequestError):
        return JSONResponse(status_code=400, content={"detail": exc.message})

    @app.exception_handler(ForbiddenError)
    async def forbidden_handler(_: Request, exc: ForbiddenError):
        return JSONResponse(status_code=403, content={"detail": exc.message})