You are an expert Quarto developer and Python software engineer. I need you to generate a complete, working repository structure and all necessary file contents for a multi-document Quarto project template.

**Project Goal:**
Create a structural template using a sample academic paper titled "Detecting DNS Tunneling Data Exfiltration." The output must be rendered as both a PDF (LaTeX-styled, standard academic paper format) and a self-contained HTML page. The primary goal of this repository is to serve as a reliable, reusable scaffolding for future projects.

**Technical Constraints:**
1. **Python & Tooling:** You MUST strictly use `uv` for environment and dependency management. Ensure there is always a virtualenv.
2. **Dependencies & Shortcuts:** Define necessary Python packages (e.g., jupyter, matplotlib, pandas, scikit-learn) in `pyproject.toml`. Configure a command shortcut within `pyproject.toml` (e.g., via `[project.scripts]`) pointing to a build script so a user can run `uv run build-paper` to execute the Quarto rendering process.
3. **Output Formats (in _quarto.yml):**
   - PDF: LaTeX style, numbered sections, academic styling.
   - HTML: A single, self-contained file (`embed-resources: true`).

**Required Repository Structure:**
Please generate the exact file contents for the following structure:
- `_quarto.yml`: The main configuration file.
- `pyproject.toml`: The `uv`-compatible dependency file including the build shortcut.
- `scripts/build.py`: A lightweight Python script that uses the `subprocess` module to invoke the system-level `quarto render` commands. 
- `index.qmd`: The root document that wires the project together.
- `sections/01-introduction.qmd`: Must contain an example of inserting a static image (assume an image exists at `assets/network-diagram.png`) with proper figure captioning.
- `sections/02-methodology.qmd`: Must contain LaTeX math equations (both inline and display) as placeholders for an algorithm definition.
- `sections/03-results.qmd`: Must contain a minimal working example of executable Python code. Generate a tiny synthetic dataset of network traffic features, train a basic Support Vector Classifier (instantiate the model variable exactly as `svc`), and output a simple plot (like an ROC curve) to verify that code execution and image generation work.
- `sections/99-appendix.qmd`: A sample appendix section.
- `references.bib`: A BibTeX file with at least two sample technical citations.
- `README.md`: Human-readable instructions explaining the project, how to set up the `uv` environment, and explicitly documenting the command shortcuts to generate the paper.
- `AGENT.md`: A markdown file meant for future LLMs, explaining the architecture of this repository, the strict usage of `uv`, and referencing the `README.md` for build instructions.
- `claude.md`: A simple file that imports or points to `AGENT.md` to establish context for the AI agent.

**Content & Formatting Requirements:**
- Demonstrate Quarto's cross-referencing capabilities (e.g., referencing a figure, an equation, and a section).
- Demonstrate citation syntax (e.g., `[@smith2024]`).
- At the end of your response, provide the exact sequence of terminal commands a user needs to run to set up the environment, sync dependencies, and use the new shortcut to render the paper.