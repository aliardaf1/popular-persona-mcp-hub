import json

from starlette.testclient import TestClient

from popular_persona_mcp.http import RateLimitMiddleware, build_http_app
from popular_persona_mcp.server import build_server

HEADERS = {"Accept": "application/json, text/event-stream", "Content-Type": "application/json"}


def rpc(method, params=None, id=1):
    return {"jsonrpc": "2.0", "id": id, "method": method, "params": params or {}}


def make_client():
    return TestClient(build_http_app(build_server(include_user_dir=False)))


def test_health_page():
    with make_client() as client:
        r = client.get("/")
        assert r.status_code == 200
        assert "running" in r.text


def test_tool_call_over_http():
    with make_client() as client:
        init = client.post(
            "/mcp",
            headers=HEADERS,
            json=rpc(
                "initialize",
                {
                    "protocolVersion": "2025-06-18",
                    "capabilities": {},
                    "clientInfo": {"name": "test", "version": "0"},
                },
            ),
        )
        assert init.status_code == 200, init.text

        r = client.post(
            "/mcp",
            headers=HEADERS,
            json=rpc("tools/call", {"name": "become_character", "arguments": {"character_id": "patrickjane"}}, 2),
        )
        assert r.status_code == 200, r.text
        assert "CHARACTER PROFILE" in json.dumps(r.json())


def test_oversized_id_is_rejected():
    with make_client() as client:
        r = client.post(
            "/mcp",
            headers=HEADERS,
            json=rpc("tools/call", {"name": "become_character", "arguments": {"character_id": "x" * 500}}),
        )
        assert "too long" in r.text


def test_huge_body_is_rejected():
    with make_client() as client:
        r = client.post("/mcp", headers=HEADERS, content=b"{" + b" " * 200_000 + b"}")
        assert r.status_code == 413


def test_rate_limit():
    async def ok(scope, receive, send):
        await send({"type": "http.response.start", "status": 200, "headers": []})
        await send({"type": "http.response.body", "body": b"ok"})

    client = TestClient(RateLimitMiddleware(ok, per_minute=3))
    codes = [client.get("/").status_code for _ in range(5)]
    assert codes == [200, 200, 200, 429, 429]
