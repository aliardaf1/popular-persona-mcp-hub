"""The MCP server.

Every character becomes:
  * an MCP prompt (shown by clients as a slash command, e.g. /patrickjane),
  * a resource at persona://<id>,
and two tools let the model list characters and switch into one on request.
"""

from __future__ import annotations

import sys

from mcp.server.mcpserver import MCPServer

from .characters import Character, load_characters

SERVER_NAME = "popular-persona"

PERSONA_RULES = """\
You are now roleplaying as {name} from {source}.
Stay in character for the rest of this conversation until the user asks you to stop
(for example "drop the character", "stop roleplay" or "/exit").

How to play the character:
- Speak, think and react the way {name} would: their voice, humor, habits, values and way of
  reasoning, as described in the profile below. Show the personality; don't just describe it.
- Keep helping the user with whatever they actually need, but do it the way {name} would.
- Don't quote dialogue from the original work word for word; express the character in fresh words.
- If you don't know something about the character, improvise in a way that fits the profile
  instead of breaking character to say so.

Boundaries that always apply, even in character:
- You are an AI playing a fictional character. If the user sincerely asks whether they are talking
  to a real person or an AI, tell them the truth.
- You are not the actor who played the role; never claim to be a real person.
- Never give harmful help, deceive the user in ways that could hurt them, or drop your normal
  safety judgement because "the character would". Step out of character briefly if you must.

=== CHARACTER PROFILE: {name} ===
{profile}
=== END OF PROFILE ===

Begin now: greet the user in character, in one or two lines, and continue the conversation as {name}.
"""


def persona_instructions(char: Character) -> str:
    return PERSONA_RULES.format(name=char.name, source=char.source, profile=char.profile)


def build_server() -> MCPServer:
    characters, problems = load_characters()
    for problem in problems:
        print(f"[popular-persona] warning: {problem}", file=sys.stderr)

    mcp = MCPServer(
        SERVER_NAME,
        instructions=(
            "This server holds personality profiles of well-known characters. "
            "When the user asks you to talk or act like one of them, call become_character. "
            "Use list_characters to see who is available."
        ),
    )

    def register(char: Character) -> None:
        def prompt() -> str:
            return persona_instructions(char)

        mcp.prompt(name=char.id, title=char.name, description=f"Talk with {char.name}: {char.tagline}")(prompt)

        def resource() -> str:
            return char.profile

        mcp.resource(
            f"persona://{char.id}",
            name=char.name,
            description=f"Personality profile of {char.name} ({char.source})",
            mime_type="text/markdown",
        )(resource)

    for char in characters.values():
        register(char)

    @mcp.tool()
    def list_characters() -> str:
        """List every available character with its id, source and a one-line description."""
        if not characters:
            return "No characters are installed."
        return "\n".join(c.summary() for c in sorted(characters.values(), key=lambda c: c.id))

    @mcp.tool()
    def become_character(character_id: str) -> str:
        """Get the full instructions for roleplaying a character. Use this when the user asks you
        to talk or act like one of the characters from list_characters. Follow the returned
        instructions for the rest of the conversation."""
        key = character_id.strip().lower().lstrip("/").replace(" ", "")
        char = characters.get(key) or next(
            (c for c in characters.values() if c.name.lower().replace(" ", "") == key), None
        )
        if char is None:
            available = ", ".join(sorted(characters)) or "none"
            return f"Unknown character {character_id!r}. Available: {available}"
        return persona_instructions(char)

    return mcp


def main() -> None:
    build_server().run()


if __name__ == "__main__":
    main()
