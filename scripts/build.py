"""Render the paper to every format declared in _quarto.yml.

Invoked via the `build-paper` entry point (see pyproject.toml), so it
runs inside the project's uv-managed environment: `uv run build-paper`.
"""

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--name",
        default="output",
        help="Base output filename, without extension (default: output). "
        "Produces <name>.pdf and <name>.html.",
    )
    parser.add_argument(
        "--output-dir",
        default="_output",
        help="Directory to write rendered files into, relative to the "
        "project root (default: _output).",
    )
    args = parser.parse_args()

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
        [
            "quarto",
            "render",
            "index.qmd",
            "--output-dir",
            args.output_dir,
            "-M",
            f"output-file:{args.name}",
        ],
        cwd=PROJECT_ROOT,
        check=False,
    )
    if result.returncode != 0:
        raise SystemExit(result.returncode)

    print(
        f"Build complete: {args.output_dir}/{args.name}.pdf and "
        f"{args.output_dir}/{args.name}.html generated."
    )


if __name__ == "__main__":
    main()
