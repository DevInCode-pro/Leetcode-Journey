# Changelog

All notable changes to this repository are documented in this file.

## [2.0.0] - 2026-12-17

### Added
- Structured solution metadata registry (`metadata/solutions.json`) covering all 166 solutions with verified LeetCode topics, algorithms, and complexities.
- Automated documentation and validation tooling (`scripts/generate_readme.py`, `scripts/validate_repository.py`).
- Unit test suite and C++17 syntax check harness (`tests/test_repository.py`, `tests/cpp_preamble.hpp`).
- GitHub Actions CI workflow (`.github/workflows/quality-checks.yml`).
- Repository standards and templates (`.editorconfig`, `.gitignore`, `.clang-format`, `pyproject.toml`, `LICENSE`, `CONTRIBUTING.md`, `.github/ISSUE_TEMPLATE/`, `.github/PULL_REQUEST_TEMPLATE.md`).
- Separate algorithmic optimization reference (`docs/optimizations.md`) preserving all original accepted implementations.

### Changed
- Redesigned `README.md` with dynamic statistics, difficulty and language breakdowns, topic index, and full per-difficulty solution tables with complexities.
- Standardized formatting across all 166 C++ and Python solutions (4-space indentation, LF line endings, trailing newlines, explicit Python imports).
- Fixed C++17 compatibility in `MEDIUM/2295-replace-elements-in-an-array.cpp` (replaced C++20 `views::reverse` and `final` identifier) and resolved compiler warnings and portability bugs (`EASY/0414`, `EASY/4074`, `MEDIUM/0921`, `MEDIUM/2396`, `MEDIUM/4084`, `MEDIUM/4118`, `MEDIUM/0047`, `MEDIUM/1190`).

## [1.2.0] - 2026-12-17
- Added 2 accepted Medium solutions (`1689`, `3872`), bringing the total to 166 solutions.

## [1.1.0] - 2026-12-16
- Added 2 accepted Medium solutions (`2044`, `3738`), bringing the total to 164 solutions.

## [1.0.0] - 2026-12-15
- Initial repository creation with 162 accepted LeetCode solutions (79 Easy, 66 Medium, 17 Hard).
