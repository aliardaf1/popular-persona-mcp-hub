# Security

## What the server can and cannot do

- **Read-only.** It only returns the character profiles bundled in this repository. It has no
  database, no user accounts, no secrets, and no tool that reads files, runs commands or
  reaches the internet.
- **No conversation data.** An assistant only sends the server which character it wants. Your
  chat messages never reach it, and nothing is stored.
- **The public HTTP server** is stateless and serves only the reviewed, bundled characters
  (`PERSONA_HUB_DIR` is ignored in HTTP mode). It limits request size (64 KB), requests per
  client IP (`RATE_LIMIT_PER_MINUTE`, default 120) and concurrent connections, runs as a
  non-root user in its container, and can restrict accepted Host headers (`ALLOWED_HOSTS`).

## The main risk: character text

Every assistant that loads a character follows its text. A malicious profile could try to
make assistants misbehave (prompt injection). Therefore:

- every new or changed character file is reviewed by the maintainer before merging;
- the persona rules wrapped around every profile keep the assistant's normal safety limits.

## Reporting a vulnerability

Please do not open a public issue. Use GitHub's private
[security advisory form](https://github.com/aliardaf1/popular-persona-mcp-hub/security/advisories/new).
