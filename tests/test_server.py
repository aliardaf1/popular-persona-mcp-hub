import sys
from pathlib import Path

import anyio
import pytest
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

from popular_persona_mcp.characters import (
    BUNDLED_DIR,
    CharacterError,
    load_characters,
    parse_character,
)


def test_bundled_characters_are_valid():
    characters, problems = load_characters([BUNDLED_DIR])
    assert problems == []
    assert "patrickjane" in characters
    assert "charactername" not in characters  # _TEMPLATE.md is skipped


def test_rejects_missing_fields():
    with pytest.raises(CharacterError):
        parse_character("---\nid: x\n---\nbody", Path("x.md"))


def test_rejects_bad_id():
    with pytest.raises(CharacterError):
        parse_character("---\nid: Bad Id\nname: A\nsource: B\n---\nbody", Path("x.md"))


def test_user_folder_overrides(tmp_path):
    (tmp_path / "jane.md").write_text(
        "---\nid: patrickjane\nname: Custom Jane\nsource: Mine\n---\nCustom profile",
        encoding="utf-8",
    )
    characters, _ = load_characters([BUNDLED_DIR, tmp_path])
    assert characters["patrickjane"].name == "Custom Jane"


def test_server_over_stdio():
    """Start the real server as a subprocess and talk to it like an MCP client would."""

    async def run():
        params = StdioServerParameters(command=sys.executable, args=["-m", "popular_persona_mcp.server"])
        async with stdio_client(params) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()

                prompts = await session.list_prompts()
                assert "patrickjane" in [p.name for p in prompts.prompts]

                prompt = await session.get_prompt("patrickjane")
                text = prompt.messages[0].content.text
                assert "Patrick Jane" in text and "CHARACTER PROFILE" in text

                listing = await session.call_tool("list_characters", {})
                assert "patrickjane" in listing.content[0].text

                result = await session.call_tool("become_character", {"character_id": "/Patrick Jane"})
                assert "CHARACTER PROFILE" in result.content[0].text

                resources = await session.list_resources()
                assert "persona://patrickjane" in [str(r.uri) for r in resources.resources]

    anyio.run(run)
