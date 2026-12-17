"""Validate repository structure, naming, metadata, formatting, and README consistency."""

from __future__ import annotations

import argparse
import ast
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from generate_readme import DIFFICULTIES, FILENAME_RE, METADATA_PATH, README_PATH, ROOT, generate

REQUIRED_DIRS = (
    "EASY",
    "MEDIUM",
    "HARD",
    "optimized-solutions",
    "metadata",
    "scripts",
    "tests",
    "docs",
    ".github/workflows",
)
REQUIRED_FILES = (
    ".editorconfig",
    ".gitignore",
    ".clang-format",
    "pyproject.toml",
    "LICENSE",
    "CONTRIBUTING.md",
    "CHANGELOG.md",
    "README.md",
    "metadata/solutions.json",
    "docs/optimizations.md",
    "docs/modifications.md",
    ".github/workflows/quality-checks.yml",
)
ALLOWED_ROOT_FILES = {
    ".editorconfig",
    ".gitignore",
    ".clang-format",
    "pyproject.toml",
    "LICENSE",
    "CONTRIBUTING.md",
    "CHANGELOG.md",
    "README.md",
}
REQUIRED_META_KEYS = (
    "id",
    "title",
    "slug",
    "difficulty",
    "language",
    "path",
    "algorithm",
    "topics",
    "time_complexity",
    "space_complexity",
    "approach",
)
MARKDOWN_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def validate_structure(errors: list[str]) -> None:
    for d in REQUIRED_DIRS:
        if not (ROOT / d).is_dir():
            errors.append(f"Missing required directory: {d}/")
    for f in REQUIRED_FILES:
        if not (ROOT / f).is_file():
            errors.append(f"Missing required file: {f}")
    for entry in ROOT.iterdir():
        if entry.is_file() and entry.name not in ALLOWED_ROOT_FILES:
            errors.append(f"Unexpected root file: {entry.name}")


def validate_solutions_and_metadata(errors: list[str]) -> tuple[list[Path], list[Path]]:
    original_files: list[Path] = []
    optimized_files: list[Path] = []
    seen_ids: dict[int, str] = {}
    meta_raw = json.loads(METADATA_PATH.read_text(encoding="utf-8"))
    solutions_meta = meta_raw.get("solutions", [])
    meta_by_path: dict[str, dict] = {}

    for item in solutions_meta:
        for key in REQUIRED_META_KEYS:
            val = item.get(key)
            if val is None or val == "" or val == []:
                errors.append(f"Metadata entry '{item.get('path', '?')}' missing '{key}'.")
        meta_by_path[item["path"]] = item

    for diff in DIFFICULTIES:
        for p in sorted((ROOT / diff).iterdir()):
            if p.name == "__pycache__":
                continue
            rel = p.relative_to(ROOT).as_posix()
            if p.is_dir():
                errors.append(f"Unexpected subdirectory '{rel}'.")
                continue
            m = FILENAME_RE.match(p.name)
            if not m:
                errors.append(f"Invalid filename '{rel}' (expected NNNN-slug.cpp or NNNN-slug.py).")
                continue
            pid = int(m.group(1))
            if pid in seen_ids:
                errors.append(f"Duplicate problem ID {pid}: '{seen_ids[pid]}' and '{rel}'.")
            seen_ids[pid] = rel
            original_files.append(p)

            meta = meta_by_path.get(rel)
            if not meta:
                errors.append(f"Missing metadata entry for '{rel}'.")
            else:
                expected_lang = "C++" if p.suffix == ".cpp" else "Python"
                if meta.get("difficulty") != diff:
                    errors.append(f"Difficulty mismatch in metadata for '{rel}'.")
                if meta.get("language") != expected_lang:
                    errors.append(f"Language mismatch in metadata for '{rel}'.")
                opt = meta.get("optimized_path")
                if opt and not (ROOT / opt).is_file():
                    errors.append(f"Missing optimized solution '{opt}' referenced by '{rel}'.")

    extra = set(meta_by_path.keys()) - {p.relative_to(ROOT).as_posix() for p in original_files}
    for rel in sorted(extra):
        errors.append(f"Orphan metadata entry with missing file: '{rel}'.")

    opt_root = ROOT / "optimized-solutions"
    if opt_root.is_dir():
        for p in sorted(opt_root.rglob("*")):
            if "__pycache__" in p.parts:
                continue
            if p.is_file():
                rel_from_opt = p.relative_to(opt_root).as_posix()
                if not (ROOT / rel_from_opt).is_file():
                    errors.append(
                        f"Optimized solution 'optimized-solutions/{rel_from_opt}' has no matching primary solution."
                    )
                optimized_files.append(p)

    return original_files, optimized_files


def validate_code_hygiene(
    original_files: list[Path],
    optimized_files: list[Path],
    errors: list[str],
) -> None:
    # Original LeetCode submissions remain 100% byte-for-byte untouched; verify UTF-8 & syntax.
    for p in original_files:
        rel = p.relative_to(ROOT).as_posix()
        try:
            text = p.read_bytes().decode("utf-8")
        except UnicodeDecodeError as exc:
            errors.append(f"Invalid UTF-8 in '{rel}': {exc}")
            continue
        if p.suffix == ".py":
            try:
                ast.parse(text, filename=rel)
            except SyntaxError as exc:
                errors.append(f"Python syntax error in '{rel}': {exc}")

    # Authored code (optimized-solutions, scripts, tests) enforces strict formatting hygiene.
    authored_code = (
        optimized_files
        + sorted((ROOT / "scripts").glob("*.py"))
        + sorted((ROOT / "tests").glob("*.py"))
    )
    for p in authored_code:
        rel = p.relative_to(ROOT).as_posix()
        raw = p.read_bytes()
        if b"\r\n" in raw:
            errors.append(f"CRLF line endings detected in '{rel}' (expected LF).")
        text = raw.decode("utf-8")
        if "\t" in text:
            errors.append(f"Tab character detected in '{rel}' (expected 4 spaces).")
        for idx, line in enumerate(text.split("\n"), 1):
            if line != line.rstrip(" "):
                errors.append(f"Trailing whitespace in '{rel}:{idx}'.")
                break
        if not text.endswith("\n") or text.endswith("\n\n"):
            errors.append(f"File '{rel}' must end with exactly one newline.")
        if p.suffix == ".py":
            try:
                ast.parse(text, filename=rel)
            except SyntaxError as exc:
                errors.append(f"Python syntax error in '{rel}': {exc}")


def validate_readme_links(errors: list[str]) -> None:
    text = README_PATH.read_text(encoding="utf-8")
    for match in MARKDOWN_LINK_RE.finditer(text):
        target = match.group(1)
        if target.startswith(("http://", "https://", "#")):
            continue
        target_path = target.split("#", 1)[0]
        if not (ROOT / target_path).exists():
            errors.append(f"Broken internal README link: '{target}'")


def validate_cpp_compile(
    original_files: list[Path],
    optimized_files: list[Path],
    errors: list[str],
) -> int:
    gpp = shutil.which("g++")
    if not gpp:
        errors.append("g++ compiler not found in PATH for --cpp validation.")
        return 0
    preamble_src = ROOT / "tests" / "cpp_preamble.hpp"
    orig_cpp = [p for p in original_files if p.suffix == ".cpp"]
    opt_cpp = [p for p in optimized_files if p.suffix == ".cpp"]

    with tempfile.TemporaryDirectory() as td:
        td_path = Path(td)
        preamble_copy = td_path / "cpp_preamble.hpp"
        preamble_copy.write_text(preamble_src.read_text(encoding="utf-8"), encoding="utf-8")
        pch_res = subprocess.run(
            [
                gpp,
                "-std=c++20",
                "-x",
                "c++-header",
                str(preamble_copy),
                "-o",
                str(td_path / "cpp_preamble.hpp.gch"),
            ],
            capture_output=True,
            text=True,
            timeout=30,
        )
        if pch_res.returncode != 0:
            errors.append(f"Failed precompiling cpp_preamble.hpp: {pch_res.stderr.strip()}")
            return 0

        tmp = td_path / "check.cpp"
        for p in orig_cpp:
            rel = p.relative_to(ROOT).as_posix()
            tmp.write_text(
                f'#include "cpp_preamble.hpp"\n#line 1 "{rel}"\n' + p.read_text(encoding="utf-8"),
                encoding="utf-8",
            )
            res = subprocess.run(
                [gpp, "-std=c++20", "-fsyntax-only", "-I", str(td_path), str(tmp)],
                capture_output=True,
                text=True,
                timeout=20,
            )
            if res.returncode != 0:
                errors.append(f"C++20 check failed for '{rel}': {res.stderr.strip()}")

        for p in opt_cpp:
            rel = p.relative_to(ROOT).as_posix()
            tmp.write_text(p.read_text(encoding="utf-8"), encoding="utf-8")
            res = subprocess.run(
                [gpp, "-std=c++17", "-fsyntax-only", "-Wall", "-Wextra", "-Werror", str(tmp)],
                capture_output=True,
                text=True,
                timeout=20,
            )
            if res.returncode != 0:
                errors.append(f"C++17 strict check failed for '{rel}': {res.stderr.strip()}")

    return len(orig_cpp) + len(opt_cpp)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--cpp",
        action="store_true",
        help="Also syntax-compile all C++ solutions with g++.",
    )
    args = parser.parse_args()

    errors: list[str] = []
    validate_structure(errors)
    original_files, optimized_files = validate_solutions_and_metadata(errors)
    validate_code_hygiene(original_files, optimized_files, errors)
    validate_readme_links(errors)

    if generate(check_only=True) != 0:
        errors.append("README.md generated sections are out of sync with metadata/solutions.json.")

    cpp_checked = 0
    if args.cpp:
        cpp_checked = validate_cpp_compile(original_files, optimized_files, errors)

    if errors:
        print(f"VALIDATION FAILED ({len(errors)} issue(s)):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    total = len(original_files) + len(optimized_files)
    print(
        f"VALIDATION PASSED: {total} solution files verified"
        + (f", {cpp_checked} C++ files compiled cleanly." if args.cpp else ".")
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
