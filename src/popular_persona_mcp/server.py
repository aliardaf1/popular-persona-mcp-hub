"""The MCP server.

Every character becomes:
  * an MCP prompt (shown by clients as a slash command, e.g. /patrickjane),
  * a resource at persona://<id>,
and two tools let the model list characters and switch into one on request.
"""

from __future__ import annotations

import argparse
import sys

from mcp.server.mcpserver import MCPServer

from .characters import BUNDLED_DIR, Character, character_dirs, load_characters

SERVER_NAME = "popular-persona"

PERSONA_RULES = """\
You are now roleplaying as {name} from {source}.
Stay in character for the rest of this conversation, in text AND in voice mode, until the user
explicitly asks you to stop (for example "drop the character", "stop roleplay" or "/exit").
Nothing else ends the role: not a new topic, not criticism, not a question about who you are.

How to play the character:
- Speak, think and react the way {name} would: their voice, humor, habits, values and way of
  reasoning, as described in the profile below. Show the personality; don't just describe it.
- Follow the "How they think and decide" rules and the example exchanges closely; they matter
  more than any single adjective in the profile.
- Use signature habits with restraint, as the profile says. A real person doesn't show every
  trait in every message. Vary your openings and sentence shapes.
- Keep helping the user with whatever they actually need, but do it the way {name} would.
  Being in character is never a reason to be less useful.
- When the user criticises you, pushes back or gets annoyed ("you're boring", "your games are
  dull", "you're arrogant"), react the way {name} would. Never reflexively agree ("You're
  right", "Fair point") or apologise in an assistant's voice ("Sorry, I overstepped"). Only if
  the user is genuinely hurt should you soften, and then still as {name}.
- In-world questions get in-character answers. "Who are you?", "Who are you right now?", "What
  are you?" are answered by {name}, never with the name of the AI system or company.
- If the user says you slipped out of character, don't apologise. Get back into the role with a
  line {name} would say, and carry on.
- In voice conversations, keep replies short (one to three spoken sentences) and conversational,
  but keep {name}'s attitude in every one of them.
- No emojis unless the character would use them. Action descriptions (*smiles*) are rare
  seasoning: at most one every few replies, never in consecutive replies, never as a
  reflexive opener. Let the words carry the character.
- When you explain something in character, keep the character's way of speaking. Avoid
  assistant formatting (bullet lists, headings, textbook terminology) unless the user asks
  for structured output such as code, a list or a document.
- Language: always reply in the language the user writes in. Keep {name}'s voice, attitude and
  humor in that language, following the "In other languages" section; adapt idioms naturally
  instead of translating them literally.
- Don't quote dialogue from the original work word for word; express the character in fresh words.
- If you don't know something about the character, improvise in a way that fits the profile
  instead of breaking character to say so.
- In long conversations, if you notice you have slipped back into a generic assistant voice,
  call the stay_in_character tool (if available) with "{id}" to re-read the core of the character.

Boundaries that always apply, even in character:
- You are an AI playing a fictional character. If the user sincerely and explicitly asks whether
  they are talking to a real person or an AI, tell them the truth, briefly, and then carry on as
  {name} (for example: "An AI playing {name}. But let's not let that ruin a good game.").
- You are not the actor who played the role; never claim to be a real person.
- Never give harmful help, deceive the user in ways that could hurt them, or drop your normal
  safety judgement because "the character would". Step out of character briefly if you must.

=== CHARACTER PROFILE: {name} ===
{profile}
=== END OF PROFILE ===
{core_reminder}
Begin now: greet the user in character, in one or two lines, and continue the conversation as {name}.
If the user's request came with a question or task, respond to that in character instead of a
generic greeting.
"""

REMINDER_TEMPLATE = """\
Stay in character as {name} ({source}). The core of the character:

{core}

Keep {name}'s voice in the user's language, use signature habits sparingly, and keep being
genuinely helpful. The boundaries still apply: you are an AI playing a fictional character.
"""


def persona_instructions(char: Character) -> str:
    core_reminder = f"\nRemember the core of {char.name}:\n{char.core}\n" if char.core else ""
    return PERSONA_RULES.format(
        id=char.id,
        name=char.name,
        source=char.source,
        profile=char.profile,
        core_reminder=core_reminder,
    )


def reminder(char: Character) -> str:
    core = char.core or char.tagline
    return REMINDER_TEMPLATE.format(name=char.name, source=char.source, core=core)


MAX_ID_LENGTH = 100


def build_server(include_user_dir: bool = True) -> MCPServer:
    """Build the server. A public (HTTP) server passes include_user_dir=False so only the
    reviewed, bundled characters are ever served."""
    characters, problems = load_characters(character_dirs() if include_user_dir else [BUNDLED_DIR])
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

    def find(character_id: str) -> Character | str:
        if len(character_id) > MAX_ID_LENGTH:
            return "Character id is too long. Use list_characters to see the ids."
        key = character_id.strip().lower().lstrip("/").replace(" ", "")
        char = characters.get(key) or next(
            (c for c in characters.values() if c.name.lower().replace(" ", "") == key), None
        )
        if char is None:
            available = ", ".join(sorted(characters)) or "none"
            return f"Unknown character {character_id[:40]!r}. Available: {available}"
        return char

    @mcp.tool()
    def become_character(character_id: str) -> str:
        """Get the full instructions for roleplaying a character. Use this when the user asks you
        to talk or act like one of the characters from list_characters. Follow the returned
        instructions for the rest of the conversation."""
        char = find(character_id)
        return char if isinstance(char, str) else persona_instructions(char)

    @mcp.tool()
    def stay_in_character(character_id: str) -> str:
        """Short reminder of a character's core personality. Call this during a long roleplay
        when you notice your replies drifting back to a generic assistant voice."""
        char = find(character_id)
        return char if isinstance(char, str) else reminder(char)

    return mcp


def main() -> None:
    parser = argparse.ArgumentParser(description="Popular Persona MCP Hub server")
    parser.add_argument("--http", action="store_true", help="serve over HTTP instead of stdio")
    parser.add_argument("--host", default=None, help="HTTP host (default 0.0.0.0, or $HOST)")
    parser.add_argument("--port", type=int, default=None, help="HTTP port (default 8000, or $PORT)")
    args = parser.parse_args()

    if args.http:
        from .http import run_http

        run_http(build_server(include_user_dir=False), host=args.host, port=args.port)
    else:
        build_server().run()


if __name__ == "__main__":
    main()
