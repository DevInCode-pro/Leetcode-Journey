# Contributing to LeetCode Journey

This repository tracks accepted LeetCode solutions in **C++17** and **Python 3.12+** alongside automated validation, metadata indexing, and CI checks.

## Adding a New Solution

1. **Choose the right directory:** Place the file in `EASY/`, `MEDIUM/`, or `HARD/`.
2. **Follow the filename convention:**
   ```text
   <4-digit-zero-padded-id>-<kebab-case-problem-slug>.<cpp|py>
   ```
   Example: `EASY/0001-two-sum.cpp`, `MEDIUM/2044-count-number-of-maximum-bitwise-or-subsets.py`
3. **Code standards:**
   - **C++:** C++17 compatible, 4-space indentation, no tabs, no trailing whitespace, clean of `-Wall -Wextra` warnings, no leftover debug prints (`cout`/`printf`).
   - **Python:** PEP 8 formatted, 4-space indentation, explicit standard-library/typing imports so the file parses and imports cleanly standalone.
   - **Copyright:** Never copy copyrighted LeetCode problem descriptions into source files or documentation.
4. **Add metadata:** Add an entry for the new solution in `metadata/solutions.json` with accurate `id`, `title`, `slug`, `difficulty`, `language`, `path`, `algorithm`, `topics`, `time_complexity`, `space_complexity`, and `approach`.
5. **Regenerate and validate locally:**
   ```bash
   python scripts/generate_readme.py
   python scripts/validate_repository.py
   python -m unittest discover -s tests -v
   ```
6. **Commit with Conventional Commits:**
   - `feat: add solution for <id> <problem-title>`
   - `docs: update README or optimization notes`
   - `fix: correct solution edge case or metadata`
   - `refactor: standardize solution formatting`
   - `ci: update quality-check workflow`
