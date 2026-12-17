# Contributing to LeetCode Journey

This repository stores my exact accepted LeetCode submissions in **C++** and **Python** alongside automated metadata indexing, validation, and CI checks.

## Adding a New Solution

1. **Choose the right directory:** Place the exact accepted file in `EASY/`, `MEDIUM/`, or `HARD/`.
2. **Follow the filename convention:**
   ```text
   <4-digit-zero-padded-id>-<kebab-case-problem-slug>.<cpp|py>
   ```
   Example: `EASY/0001-two-sum.cpp`, `MEDIUM/2044-count-number-of-maximum-bitwise-or-subsets.py`
3. **Preservation & copyright:**
   - Keep only exact accepted LeetCode submissions under `EASY/`, `MEDIUM/`, and `HARD/`.
   - Never copy copyrighted LeetCode problem descriptions into source files or documentation.
4. **Add metadata:** Add an entry in `metadata/solutions.json` with accurate `id`, `title`, `slug`, `difficulty`, `language`, `path`, `algorithm`, `topics`, `time_complexity`, `space_complexity`, and `approach`.
5. **Regenerate and validate locally:**
   ```bash
   python scripts/generate_readme.py
   python scripts/validate_repository.py --cpp
   python -m unittest discover -s tests -v
   ```
6. **Commit with Conventional Commits:**
   - `feat: add solution for <id> <problem-title>`
   - `docs: update README or optimization notes`
   - `fix: correct solution metadata`
   - `ci: update quality-check workflow`
