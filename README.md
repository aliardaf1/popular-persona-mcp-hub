# Popular Persona MCP Hub

Talk to your favorite characters inside your own AI chat.

Popular Persona MCP Hub is an [MCP](https://modelcontextprotocol.io) server with a library of
hand-written personality profiles of well-known fictional characters. Connect it to Claude
(or any MCP-capable assistant), pick a character, and your assistant starts talking, thinking
and behaving like them, while still helping you with whatever you need.

> Free for personal, non-commercial use. Want to use it commercially? See [Commercial use](#commercial-use).

## Characters

| Command | Character | From |
|---|---|---|
| `patrickjane` | Patrick Jane: charming former "psychic" who reads people like open books | The Mentalist |

More are coming. [Suggest one](../../issues) or [write one](CONTRIBUTING.md).

## Install

You need [uv](https://docs.astral.sh/uv/getting-started/installation/) (a Python tool runner).

### Claude Code

```bash
claude mcp add popular-persona -- uvx --from git+https://github.com/aliardaf1/popular-persona-mcp-hub popular-persona-mcp
```

### Claude Desktop

Add this to your `claude_desktop_config.json` (Settings → Developer → Edit Config) and restart:

```json
{
  "mcpServers": {
    "popular-persona": {
      "command": "uvx",
      "args": ["--from", "git+https://github.com/aliardaf1/popular-persona-mcp-hub", "popular-persona-mcp"]
    }
  }
}
```

### Other MCP clients

Run `popular-persona-mcp` as a stdio MCP server, the same way as above.

## Use

- **Slash command:** every character is an MCP prompt. In Claude Code type
  `/mcp__popular-persona__patrickjane`. In Claude Desktop pick it from the **+** menu.
- **Just ask:** "Talk to me like Patrick Jane." The assistant calls the `become_character` tool.
- **See who's available:** "Which characters do you have?" (`list_characters` tool)
- **Stop:** say "drop the character" or "/exit".

## Add your own characters (locally)

Point the `PERSONA_HUB_DIR` environment variable at a folder of character files. They are
loaded next to the built-in ones, and a file with the same `id` replaces the built-in version.
Copy [`_TEMPLATE.md`](src/popular_persona_mcp/data/_TEMPLATE.md) to start.

## Disclaimer

This is an unofficial fan project. It is not affiliated with, endorsed by, or sponsored by the
creators, studios, networks, publishers or actors associated with any character. All character
names and the works they come from belong to their respective owners. The profiles are original
descriptions written for this project; they contain no scripts or dialogue from the original
works. The AI plays a fictional character. It does not represent or speak for any real person.

## License

- **Code:** [PolyForm Noncommercial 1.0.0](LICENSE.md)
- **Character profiles** (`src/popular_persona_mcp/data/`):
  [CC BY-NC-SA 4.0](licenses/CC-BY-NC-SA-4.0.txt)

Personal use, hobby projects, study and non-profit use are free. This is a source-available
project, not "open source" in the OSI sense, because commercial use is not included.

## Commercial use

Using this project (or its character profiles) in a product, an app, a paid service, or any
other commercial setting needs a separate commercial license. Please
[open an issue](../../issues) titled "Commercial license" or contact
[@aliardaf1](https://github.com/aliardaf1), and let's talk.

## Contributing

Character profiles and code contributions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md)
first. Contributors agree that their contributions can be included under both the public
licenses and commercial licenses offered by the maintainer.
