"""Serving the MCP server over HTTP, for web and mobile assistants (ChatGPT, claude.ai...).

Security model (see SECURITY.md):
  * Read-only: the server only returns bundled, reviewed character text. It has no database,
    no secrets, no file access from requests, and stores nothing about users.
  * Stateless: every request stands alone, so there are no sessions to hijack or exhaust.
  * Abuse limits: small request bodies, a per-IP rate limit and a cap on concurrent connections.
  * Optional Host allow-list (ALLOWED_HOSTS) once the public address is known.

Settings (environment variables):
  PORT                  port to listen on (default 8000; most hosts set this)
  HOST                  interface to bind (default 0.0.0.0)
  ALLOWED_HOSTS         comma-separated Host headers to accept, e.g. "myapp.onrender.com"
  RATE_LIMIT_PER_MINUTE requests per minute per client IP (default 120)
"""

from __future__ import annotations

import os
import time
from collections import deque

from mcp.server.mcpserver import MCPServer
from mcp.server.transport_security import TransportSecuritySettings
from starlette.requests import Request
from starlette.responses import PlainTextResponse

MAX_BODY_BYTES = 64 * 1024
MAX_TRACKED_CLIENTS = 10_000


class RateLimitMiddleware:
    """Tiny in-memory sliding-window rate limiter per client IP (pure ASGI)."""

    def __init__(self, app, per_minute: int):
        self.app = app
        self.per_minute = per_minute
        self.hits: dict[str, deque[float]] = {}

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http" or self.per_minute <= 0:
            return await self.app(scope, receive, send)

        client = (scope.get("client") or ("unknown", 0))[0]
        now = time.monotonic()
        window = self.hits.get(client)
        if window is None:
            if len(self.hits) >= MAX_TRACKED_CLIENTS:
                self._forget_idle(now)
            window = self.hits[client] = deque()
        while window and now - window[0] > 60:
            window.popleft()

        if len(window) >= self.per_minute:
            response = PlainTextResponse(
                "Too many requests. Please slow down.", status_code=429, headers={"Retry-After": "60"}
            )
            return await response(scope, receive, send)

        window.append(now)
        return await self.app(scope, receive, send)

    def _forget_idle(self, now: float) -> None:
        for ip in [ip for ip, w in self.hits.items() if not w or now - w[-1] > 60]:
            del self.hits[ip]
        if len(self.hits) >= MAX_TRACKED_CLIENTS:  # still full: start over rather than grow forever
            self.hits.clear()


def rate_limit_per_minute() -> int:
    return int(os.environ.get("RATE_LIMIT_PER_MINUTE", "120"))


def build_starlette_app(mcp: MCPServer):
    """The MCP HTTP app without the rate limiter."""
    allowed_hosts = [h.strip() for h in os.environ.get("ALLOWED_HOSTS", "").split(",") if h.strip()]
    security = TransportSecuritySettings(
        enable_dns_rebinding_protection=bool(allowed_hosts),
        allowed_hosts=allowed_hosts,
    )

    @mcp.custom_route("/", methods=["GET"])
    async def home(request: Request) -> PlainTextResponse:
        return PlainTextResponse(
            "Popular Persona MCP Hub is running. Connect your assistant to the /mcp endpoint.\n"
            "https://github.com/aliardaf1/popular-persona-mcp-hub\n"
        )

    return mcp.streamable_http_app(
        streamable_http_path="/mcp",
        stateless_http=True,
        json_response=True,
        max_request_body_size=MAX_BODY_BYTES,
        transport_security=security,
        host="0.0.0.0",
    )


def build_http_app(mcp: MCPServer):
    return RateLimitMiddleware(build_starlette_app(mcp), rate_limit_per_minute())


def run_http(mcp: MCPServer, host: str | None = None, port: int | None = None) -> None:
    import uvicorn

    uvicorn.run(
        build_http_app(mcp),
        host=host or os.environ.get("HOST", "0.0.0.0"),
        port=port or int(os.environ.get("PORT", "8000")),
        # Hosting platforms put a proxy in front; trust it for the real client IP (rate limiting).
        proxy_headers=True,
        forwarded_allow_ips="*",
        limit_concurrency=200,
        timeout_keep_alive=15,
        server_header=False,
    )
