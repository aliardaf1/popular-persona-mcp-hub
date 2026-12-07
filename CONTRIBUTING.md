# Contributing

Thanks for helping! The most valuable contributions are great character profiles.

## Rules for character profiles

1. **Fictional characters only.** No real living people (actors, politicians, influencers...).
   Historical figures may be discussed in an issue first.
2. **Your own words only.** Do not copy dialogue, quotes, scripts, lyrics or text from the
   original work, wikis or fan sites. Describe the character; don't transcribe them.
3. **Original examples.** The "Example exchanges" must be written by you for this project.
4. **No images, logos or audio** of the original works.
5. **Spoilers:** say in the `era` field which part of the story the profile is based on, and keep
   major twists out unless they are central to who the character is.
6. Start from [`_TEMPLATE.md`](src/popular_persona_mcp/data/_TEMPLATE.md), save as
   `src/popular_persona_mcp/data/<name>.md`, and use a short lowercase `id` (it becomes the command).

## Testing your character

```bash
uv sync
uv run pytest
```

`uv run pytest` also checks that your profile has every section of the template.

Then connect your local copy to your assistant (`uvx --from . popular-persona-mcp`) and run
the scenarios in [evals/scenarios.md](evals/scenarios.md). A character is ready when every
criterion of the rubric scores at least 4. Include your scores in the pull request.

## License of contributions (please read)

This project is offered under noncommercial licenses (PolyForm Noncommercial 1.0.0 for code,
CC BY-NC-SA 4.0 for character profiles), and the maintainer also offers separate commercial
licenses.

By submitting a contribution (pull request, patch, character profile or other material), you
confirm that:

- you wrote it yourself, or otherwise have the right to submit it, and it does not copy
  protected text from the original works; and
- you grant the maintainer a perpetual, worldwide, non-exclusive, royalty-free, irrevocable
  license to use, modify, distribute and sublicense your contribution under the project's public
  licenses **and under any other license terms, including commercial licenses**.

You keep the copyright to your contribution. If you don't agree, please don't submit.
