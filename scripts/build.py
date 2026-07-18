"""Render the paper to every format declared in _quarto.yml.

Invoked via the `build-paper` entry point (see pyproject.toml), so it
runs inside the project's uv-managed environment: `uv run build-paper`.
"""

import shutil
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    if shutil.which("quarto") is None:
        print(
            "error: `quarto` was not found on PATH.\n"
            "Quarto's CLI is a separate system install (not a Python package) - "
            "install it from https://quarto.org/docs/get-started/ "
            "(or run the `/bs-quarto` devbs command if you have it available), "
            "then re-run `uv run build-paper`.",
            file=sys.stderr,
        )
        raise SystemExit(1)

    result = subprocess.run(
        ["quarto", "render", "index.qmd"],
        cwd=PROJECT_ROOT,
        check=False,
    )
    if result.returncode != 0:
        raise SystemExit(result.returncode)

    print("Build complete: index.pdf and index.html generated in the project root.")


if __name__ == "__main__":
    main()
