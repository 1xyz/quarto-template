# AGENT.md

Guidance for an LLM agent working in this repository.

## Architecture

This is a single logical paper assembled from multiple files:

- `index.qmd` is the only file passed to `quarto render`. It has no prose of its own beyond the abstract - it pulls in each file under `sections/` via `{{< include sections/NN-name.qmd >}}` shortcodes, in numeric order.
- Because includes are resolved before Pandoc's cross-reference and citation filters run, labels defined in one section file (`#fig-...`, `#eq-...`, `#sec-...`, `#tbl-...`) can be referenced from any other section file with `@label` exactly as if everything were one file. Do not try to render a `sections/*.qmd` file directly - it is not a standalone document and cross-references will not resolve.
- `_quarto.yml` owns all format configuration (PDF: LaTeX, numbered sections, tightened margins via `geometry`; HTML: `embed-resources: true` for a single self-contained file). Section files should not repeat format settings in their own frontmatter.
- `references.bib` holds citation keys used via `[@key]`; add new sources there, not inline.
- Rendered output goes to `_output/` (set via `project.output-dir` in `_quarto.yml`, gitignored) as `output.pdf` / `output.html` (the base name comes from the top-level `output-file` key in `_quarto.yml`). `scripts/build.py` overrides both per-run via `--name`/`--output-dir` using `quarto render`'s `-M output-file:<name>` and `--output-dir <dir>` flags - do not add per-format `output-file` entries under `format.pdf`/`format.html`, the shared top-level key already applies to every format with the correct extension.

## Adding a new section

Create `sections/NN-name.qmd` with a top-level heading and an anchor (e.g. `# Discussion {#sec-discussion}`), then add an `{{< include >}}` line for it in `index.qmd` in the position you want it to appear.

## Strict `uv` usage

This project's Python tooling goes through `uv` exclusively - never call `pip`, `python`, or `jupyter` directly, and never assume a global Python environment.

- Add or change Python dependencies with `uv add <package>` / `uv remove <package>` (which edit `pyproject.toml` and the lockfile), not by hand-editing dependency lists loosely.
- Run any Python-based command through `uv run ...` so it executes inside `.venv/`.
- The `uv run build-paper` shortcut is wired via `[project.scripts]` in `pyproject.toml`, pointing at `scripts.build:main`. That entry point only resolves because `scripts/` is a real Python package (`scripts/__init__.py` exists) and `[tool.hatch.build.targets.wheel] packages = ["scripts"]` tells the build backend to include it. If you rename or move `scripts/build.py`, update both the entry point string and that packages list together.

## Quarto CLI is not a Python dependency

`scripts/build.py` shells out to the system `quarto` binary via `subprocess`. Quarto is a separate, non-Python install (see README.md Prerequisites) - `uv sync` will never install it, and its absence is the most common first-run failure for this template.

## Build instructions

Do not duplicate build/setup commands here - see `README.md`, which is the source of truth for exact setup and render commands.
