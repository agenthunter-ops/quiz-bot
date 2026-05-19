from collections import defaultdict, deque
from datetime import datetime, timedelta, timezone

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import JSONResponse


class SimpleRateLimitMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, max_requests_per_minute: int = 60) -> None:
        super().__init__(app)
        self.max_requests_per_minute = max_requests_per_minute
        self.requests: dict[str, deque[datetime]] = defaultdict(deque)

    async def dispatch(self, request: Request, call_next):
        if request.url.path.startswith("/api/highlights"):
            now = datetime.now(timezone.utc)
            key = request.client.host if request.client else "unknown"
            window_start = now - timedelta(minutes=1)
            queue = self.requests[key]
            while queue and queue[0] < window_start:
                queue.popleft()
            if len(queue) >= self.max_requests_per_minute:
                return JSONResponse(status_code=429, content={"detail": "Rate limit exceeded"})
            queue.append(now)
        return await call_next(request)
