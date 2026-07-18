# Quarto Paper Template

A reusable scaffold for multi-file Quarto academic papers.
The sample content is "Detecting DNS Tunneling Data Exfiltration," a short paper split across per-section files, that renders to a numbered LaTeX-styled PDF and a single self-contained HTML file from the same source.

## Why this structure

`index.qmd` is the root document.
It pulls in each section from `sections/` with `{{< include ... >}}` shortcodes, so the paper reads as one logical document for cross-references, citations, and section numbering, while staying easy to edit as separate files.
Swap the content in `sections/`, `references.bib`, and `assets/` to start a new paper without touching the build plumbing.

## Prerequisites

1. **[uv](https://docs.astral.sh/uv/)** - manages the Python environment and dependencies for this project. Nothing else Python-related should be installed globally; always go through `uv`.
2. **[Quarto CLI](https://quarto.org/docs/get-started/)** - the `quarto` command itself. This is a system-level binary, not a Python package, so `uv` cannot install it. If you use Claude Code with the [`devbs`](https://github.com/1xyz/devbs) bootstrap commands available, run `/bs-quarto` to install or update it (and TinyTeX) on Windows, macOS, or Linux. Otherwise install it manually from quarto.org.
3. **TinyTeX** (for PDF output) - once Quarto is installed, run `quarto install tinytex` once. `/bs-quarto` does this automatically.

## Setup

```sh
uv sync
```

This creates `.venv/` and installs `jupyter`, `matplotlib`, `pandas`, and `scikit-learn` - everything the executable code chunk in `sections/03-results.qmd` needs.

## Building the paper

```sh
uv run build-paper
```

This is a shortcut (defined in `pyproject.toml` under `[project.scripts]`) for `scripts/build.py`, which shells out to `quarto render`. It renders both formats declared in `_quarto.yml` into `_output/` (gitignored):

- `_output/output.pdf` - numbered-section academic PDF (LaTeX, tightened `0.85in` margins to fit more content per page).
- `_output/output.html` - a single self-contained HTML file (`embed-resources: true`; no external assets to host separately).

The output name and directory are configurable per run, without editing `_quarto.yml`:

```sh
uv run build-paper --name my-paper --output-dir dist
# -> dist/my-paper.pdf, dist/my-paper.html
```

Equivalently, you can call Quarto directly without the shortcut:

```sh
quarto render index.qmd --output-dir _output -M output-file:output
```

## Repository structure

```
_quarto.yml              # project + PDF/HTML format configuration
pyproject.toml            # uv dependencies + `build-paper` script entry point
scripts/build.py          # invokes `quarto render` via subprocess
index.qmd                 # root document; includes each section
sections/
  01-introduction.qmd      # prose + static figure with caption/cross-ref
  02-methodology.qmd       # inline + display math, equation cross-ref
  03-results.qmd           # executable Python: synthetic data, SVC, ROC plot
  99-appendix.qmd          # supplementary table
references.bib            # sample citations
assets/network-diagram.jpg
_output/                  # rendered output.pdf / output.html (gitignored)
```

## Troubleshooting

- `uv run build-paper` reports `quarto` not found on PATH: install Quarto (see Prerequisites) and open a new terminal so the PATH update takes effect.
- PDF rendering fails with a LaTeX error: run `quarto install tinytex`.
