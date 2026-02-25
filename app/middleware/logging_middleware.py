import time
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request

class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start = time.time()
        resp = await call_next(request)
        ms = int((time.time() - start) * 1000)
        print(f"{request.method} {request.url.path} -> {resp.status_code} ({ms}ms)")
        return resp