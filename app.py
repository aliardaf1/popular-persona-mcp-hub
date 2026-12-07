"""Entry point for serverless hosting (Vercel): exposes the public HTTP server as `app`.

The MCP library needs the ASGI "lifespan" startup event. Some serverless platforms never
send it, so if no lifespan has been seen, each request is served by a fresh app wrapped in
its own lifespan. The server is stateless, so this costs only a few milliseconds.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from popular_persona_mcp.http import (  # noqa: E402
    RateLimitMiddleware,
    build_starlette_app,
    rate_limit_per_minute,
)
from popular_persona_mcp.server import build_server  # noqa: E402


def _fresh_app():
    return build_starlette_app(build_server(include_user_dir=False))


class ServerlessApp:
    def __init__(self):
        self.main = _fresh_app()
        self.lifespan_seen = False

    async def __call__(self, scope, receive, send):
        if scope["type"] == "lifespan":
            self.lifespan_seen = True
            return await self.main(scope, receive, send)
        if self.lifespan_seen:
            return await self.main(scope, receive, send)
        fresh = _fresh_app()
        async with fresh.router.lifespan_context(fresh):
            await fresh(scope, receive, send)


app = RateLimitMiddleware(ServerlessApp(), rate_limit_per_minute())
