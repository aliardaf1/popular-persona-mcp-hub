"""Loading character profiles from markdown files.

A character file is markdown with a small front-matter block:

    ---
    id: patrickjane
    name: Patrick Jane
    source: The Mentalist (TV series, 2008-2015)
    tagline: Charming ex-"psychic" who reads people like open books
    tags: detective, charming, observant
    ---
    # Patrick Jane
    ...the profile...

Only flat `key: value` lines are supported, so no YAML library is needed.
"""

from __future__ import annotations

import os
import re
from dataclasses import dataclass, field
from pathlib import Path

BUNDLED_DIR = Path(__file__).parent / "data"
USER_DIR_ENV = "PERSONA_HUB_DIR"

_COMMENT_RE = re.compile(r"<!--.*?-->", re.DOTALL)
_ID_RE = re.compile(r"^[a-z0-9][a-z0-9_-]{0,63}$")
REQUIRED_FIELDS = ("id", "name", "source")


class CharacterError(ValueError):
    """Raised when a character file is malformed."""


@dataclass(frozen=True)
class Character:
    id: str
    name: str
    source: str
    tagline: str
    tags: tuple[str, ...]
    profile: str
    path: Path = field(compare=False)
    core: str = ""

    def summary(self) -> str:
        return f"{self.id}: {self.name} ({self.source}) - {self.tagline}"


def parse_character(text: str, path: Path) -> Character:
    text = text.lstrip("﻿")
    if not text.startswith("---"):
        raise CharacterError(f"{path.name}: missing front matter (must start with '---')")
    parts = text.split("---", 2)
    if len(parts) < 3:
        raise CharacterError(f"{path.name}: front matter is not closed with '---'")
    _, header, body = parts

    meta: dict[str, str] = {}
    for line in header.strip().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        key, sep, value = line.partition(":")
        if not sep:
            raise CharacterError(f"{path.name}: bad front matter line: {line!r}")
        meta[key.strip().lower()] = value.strip()

    missing = [f for f in REQUIRED_FIELDS if not meta.get(f)]
    if missing:
        raise CharacterError(f"{path.name}: missing required field(s): {', '.join(missing)}")
    if not _ID_RE.match(meta["id"]):
        raise CharacterError(
            f"{path.name}: id {meta['id']!r} must be lowercase letters, digits, '-' or '_'"
        )
    profile = _COMMENT_RE.sub("", body).strip()
    profile = re.sub(r"\n{3,}", "\n\n", profile)
    if not profile:
        raise CharacterError(f"{path.name}: the profile body is empty")

    tags = tuple(t.strip() for t in meta.get("tags", "").split(",") if t.strip())
    return Character(
        id=meta["id"],
        name=meta["name"],
        source=meta["source"],
        tagline=meta.get("tagline", ""),
        tags=tags,
        profile=profile,
        path=path,
        core=section(profile, "Core"),
    )


def section(markdown: str, heading: str) -> str:
    """Text of a '## heading' section, up to the next '## ' heading."""
    match = re.search(
        rf"^##\s+{re.escape(heading)}\s*$(.*?)(?=^##\s|\Z)", markdown, re.MULTILINE | re.DOTALL
    )
    return match.group(1).strip() if match else ""


def character_dirs() -> list[Path]:
    """Bundled characters first; a user folder (PERSONA_HUB_DIR) can add or override."""
    dirs = [BUNDLED_DIR]
    extra = os.environ.get(USER_DIR_ENV)
    if extra:
        dirs.append(Path(extra).expanduser())
    return dirs


def load_characters(dirs: list[Path] | None = None) -> tuple[dict[str, Character], list[str]]:
    """Return (characters by id, list of problems). Bad files are skipped, not fatal."""
    characters: dict[str, Character] = {}
    problems: list[str] = []
    for directory in dirs if dirs is not None else character_dirs():
        if not directory.is_dir():
            problems.append(f"character folder not found: {directory}")
            continue
        for path in sorted(directory.glob("*.md")):
            if path.name.startswith("_"):  # templates and drafts
                continue
            try:
                char = parse_character(path.read_text(encoding="utf-8"), path)
            except (OSError, CharacterError) as exc:
                problems.append(str(exc))
                continue
            characters[char.id] = char
    return characters, problems
