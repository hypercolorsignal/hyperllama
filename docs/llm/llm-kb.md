# LLM knowledge base

Documents the script that bundles the repository documentation for language models.

**Who it is for:** Agents and maintainers who build or check the documentation bundles.

**Prerequisites:** Python 3 with no third-party packages.

## What the script produces

`python3 scripts/llm-kb.py` writes two files at the repository root:

- `llm-kb.md`: AGENTS.md plus every documentation page, excluding redirect stubs.
- `llm-kb.compact.md`: AGENTS.md, the docs index, `docs/llm/**`, `docs/guides/**` and `docs/adr/index.md`.

Pages are grouped by documentation section. Generated files are build output: they are not committed.

## Checks

`python3 scripts/llm-kb.py --check` verifies relative links and the required page fields and writes no files. `--help` prints usage. Exit codes are 0 for success, 1 for a failed check and 2 for a usage error.

## Related pages
- [Docs rules](docs-rules.md)
- [Documentation index](../../README.md)
- [Documentation index](../README.md)
