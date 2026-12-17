"""Deterministically generate dynamic sections of README.md from repository data."""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
METADATA_PATH = ROOT / "metadata" / "solutions.json"
README_PATH = ROOT / "README.md"

DIFFICULTIES = ("EASY", "MEDIUM", "HARD")
FILENAME_RE = re.compile(r"^(\d{4})-([a-z0-9-]+)\.(cpp|py)$")
EXT_TO_LANG = {"cpp": "C++", "py": "Python"}

BEGIN_RE_FMT = r"<!-- BEGIN:{tag} -->.*?<!-- END:{tag} -->"


def progress_bar(count: int, total: int, width: int = 20) -> str:
    """Return a crisp text proportion bar."""
    if total == 0:
        return "░" * width
    filled = round((count / total) * width)
    return "█" * filled + "░" * (width - filled)


def scan_solutions() -> list[dict]:
    """Scan EASY/, MEDIUM/, HARD/ and reconcile against metadata/solutions.json."""
    if not METADATA_PATH.exists():
        raise FileNotFoundError(f"Missing metadata file: {METADATA_PATH}")

    raw_meta = json.loads(METADATA_PATH.read_text(encoding="utf-8"))
    meta_by_path = {item["path"]: item for item in raw_meta.get("solutions", [])}

    seen_ids: dict[int, str] = {}
    records: list[dict] = []

    for diff in DIFFICULTIES:
        diff_dir = ROOT / diff
        if not diff_dir.is_dir():
            raise FileNotFoundError(f"Missing difficulty directory: {diff_dir}")

        for path in sorted(diff_dir.iterdir()):
            if path.name == "__pycache__":
                continue
            if path.is_dir():
                raise ValueError(f"Unexpected subdirectory inside {diff}/: {path.name}")

            rel = path.relative_to(ROOT).as_posix()
            match = FILENAME_RE.match(path.name)
            if not match:
                raise ValueError(
                    f"Invalid solution filename '{rel}'. Expected NNNN-slug.cpp or NNNN-slug.py."
                )

            pid = int(match.group(1))
            slug = match.group(2)
            ext = match.group(3)
            lang = EXT_TO_LANG[ext]

            if pid in seen_ids:
                raise ValueError(f"Duplicate problem ID {pid}: '{seen_ids[pid]}' and '{rel}'.")
            seen_ids[pid] = rel

            if rel not in meta_by_path:
                raise ValueError(f"Missing metadata entry in metadata/solutions.json for '{rel}'.")

            meta = meta_by_path[rel]
            if meta.get("id") != pid or meta.get("slug") != slug:
                raise ValueError(
                    f"Metadata mismatch for '{rel}': id/slug in metadata ({meta.get('id')}/{meta.get('slug')}) != filename ({pid}/{slug})."
                )
            if meta.get("difficulty") != diff:
                raise ValueError(
                    f"Metadata difficulty mismatch for '{rel}': '{meta.get('difficulty')}' != '{diff}'."
                )
            if meta.get("language") != lang:
                raise ValueError(
                    f"Metadata language mismatch for '{rel}': '{meta.get('language')}' != '{lang}'."
                )

            opt_path = meta.get("optimized_path")
            if opt_path and not (ROOT / opt_path).is_file():
                raise FileNotFoundError(
                    f"Broken optimized_path '{opt_path}' referenced by '{rel}'."
                )

            records.append(meta)

    extra_meta = set(meta_by_path.keys()) - {r["path"] for r in records}
    if extra_meta:
        raise ValueError(
            f"Metadata contains entries whose solution files are missing: {sorted(extra_meta)}"
        )

    return records


def render_stats_section(records: list[dict]) -> str:
    """Render the Repository Statistics summary table."""
    total = len(records)
    diff_counts = Counter(r["difficulty"] for r in records)
    lang_counts = Counter(r["language"] for r in records)
    opt_count = sum(1 for r in records if r.get("optimized_path"))

    lines = [
        "| Metric | Count | Share |",
        "| --- | ---: | ---: |",
        f"| **Total Solved Problems** | **{total}** | **100.0%** |",
        f"| Easy | {diff_counts['EASY']} | {diff_counts['EASY'] / total * 100:.1f}% |",
        f"| Medium | {diff_counts['MEDIUM']} | {diff_counts['MEDIUM'] / total * 100:.1f}% |",
        f"| Hard | {diff_counts['HARD']} | {diff_counts['HARD'] / total * 100:.1f}% |",
        f"| C++17 Solutions | {lang_counts['C++']} | {lang_counts['C++'] / total * 100:.1f}% |",
        f"| Python 3 Solutions | {lang_counts['Python']} | {lang_counts['Python'] / total * 100:.1f}% |",
        f"| Separate Optimized Alternatives | {opt_count} | — |",
    ]
    return "\n".join(lines)


def render_difficulty_section(records: list[dict]) -> str:
    """Render the Difficulty Distribution table with visual bars."""
    total = len(records)
    diff_counts = Counter(r["difficulty"] for r in records)
    cpp_by_diff = Counter(r["difficulty"] for r in records if r["language"] == "C++")
    py_by_diff = Counter(r["difficulty"] for r in records if r["language"] == "Python")

    lines = [
        "| Difficulty | Problems | C++ | Python | Share | Distribution |",
        "| --- | ---: | ---: | ---: | ---: | --- |",
    ]
    for diff in DIFFICULTIES:
        cnt = diff_counts[diff]
        pct = (cnt / total * 100) if total else 0.0
        bar = progress_bar(cnt, total)
        lines.append(
            f"| **{diff}** | {cnt} | {cpp_by_diff[diff]} | {py_by_diff[diff]} | {pct:.1f}% | `{bar}` |"
        )
    return "\n".join(lines)


def render_language_section(records: list[dict]) -> str:
    """Render the Language Distribution table."""
    total = len(records)
    lang_counts = Counter(r["language"] for r in records)
    lines = [
        "| Language | Solutions | Share | Distribution |",
        "| --- | ---: | ---: | --- |",
    ]
    for lang in ("Python", "C++"):
        cnt = lang_counts[lang]
        pct = (cnt / total * 100) if total else 0.0
        bar = progress_bar(cnt, total)
        lines.append(f"| **{lang}** | {cnt} | {pct:.1f}% | `{bar}` |")
    return "\n".join(lines)


def render_topics_section(records: list[dict]) -> str:
    """Render the Topic Coverage table from verified LeetCode metadata."""
    topic_counts: Counter[str] = Counter()
    topic_examples: dict[str, list[str]] = {}
    for r in records:
        for topic in r["topics"]:
            topic_counts[topic] += 1
            topic_examples.setdefault(topic, []).append(
                f"[{r['id']:04d}](./{r['path']})"
            )

    lines = [
        f"Verified LeetCode topic tags represented across the {len(records)} solutions ({len(topic_counts)} distinct tags):",
        "",
        "| Topic | Count | Sample Solutions |",
        "| --- | ---: | --- |",
    ]
    for topic, cnt in sorted(topic_counts.items(), key=lambda kv: (-kv[1], kv[0])):
        samples = ", ".join(topic_examples[topic][:4])
        if len(topic_examples[topic]) > 4:
            samples += f", +{len(topic_examples[topic]) - 4} more"
        lines.append(f"| {topic} | {cnt} | {samples} |")
    return "\n".join(lines)


def render_index_section(records: list[dict]) -> str:
    """Render per-difficulty solution index tables."""
    sections: list[str] = []
    for diff in DIFFICULTIES:
        subset = sorted((r for r in records if r["difficulty"] == diff), key=lambda r: r["id"])
        sections.append(f"### {diff} ({len(subset)})")
        sections.append("")
        sections.append("<details>")
        sections.append(f"<summary>View all {len(subset)} {diff.title()} solutions</summary>")
        sections.append("")
        sections.append(
            "| ID | Problem | Language | Algorithm / Topic | Solution | Time | Space |"
        )
        sections.append("| ---: | --- | --- | --- | --- | --- | --- |")
        for r in subset:
            sol_link = f"[`{Path(r['path']).name}`](./{r['path']})"
            if r.get("optimized_path"):
                sol_link += f" ([opt](./{r['optimized_path']}))"
            algo_display = r["algorithm"].replace("|", "\\|")
            title_display = r["title"].replace("|", "\\|")
            tc = r["time_complexity"].replace("|", "\\|")
            sc = r["space_complexity"].replace("|", "\\|")
            sections.append(
                f"| {r['id']} | {title_display} | {r['language']} | {algo_display} | {sol_link} | `{tc}` | `{sc}` |"
            )
        sections.append("")
        sections.append("</details>")
        sections.append("")
    return "\n".join(sections).rstrip()


def replace_section(content: str, tag: str, body: str) -> str:
    """Replace content inside <!-- BEGIN:TAG --> ... <!-- END:TAG --> deterministically."""
    pattern = re.compile(BEGIN_RE_FMT.format(tag=re.escape(tag)), re.DOTALL)
    replacement = f"<!-- BEGIN:{tag} -->\n{body}\n<!-- END:{tag} -->"
    if not pattern.search(content):
        raise ValueError(f"Missing marker block '<!-- BEGIN:{tag} -->' in README.md")
    return pattern.sub(replacement, content, count=1)


def generate(check_only: bool = False) -> int:
    """Update README.md or verify that it is already up to date."""
    records = scan_solutions()
    if not README_PATH.exists():
        raise FileNotFoundError(f"Missing {README_PATH}")

    original = README_PATH.read_text(encoding="utf-8")
    updated = original
    updated = replace_section(updated, "STATS", render_stats_section(records))
    updated = replace_section(updated, "DIFFICULTY", render_difficulty_section(records))
    updated = replace_section(updated, "LANGUAGES", render_language_section(records))
    updated = replace_section(updated, "TOPICS", render_topics_section(records))
    updated = replace_section(updated, "INDEX", render_index_section(records))

    if check_only:
        if updated != original:
            print(
                "README.md is out of date. Run 'python scripts/generate_readme.py' to regenerate.",
                file=sys.stderr,
            )
            return 1
        print(f"README.md is up to date ({len(records)} solutions verified).")
        return 0

    if updated != original:
        README_PATH.write_text(updated, encoding="utf-8", newline="\n")
        print(f"Updated README.md ({len(records)} solutions indexed).")
    else:
        print(f"README.md already up to date ({len(records)} solutions indexed).")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify README.md matches generated output without writing changes.",
    )
    args = parser.parse_args()
    return generate(check_only=args.check)


if __name__ == "__main__":
    sys.exit(main())
