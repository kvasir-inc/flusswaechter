#!/usr/bin/env python3
"""Fail CI when deprecated phrases remain in active repository Markdown."""

from __future__ import annotations

import argparse
import sys
import tempfile
from pathlib import Path

BANNED_PHRASES = (
    "5/5 unanimous",
    "multimodal AI",
    "white-label",
    "120k–125k",
    "camt.053 by default",
    "peer benchmark",
)


def is_excluded(rel: Path) -> bool:
    return rel.as_posix() == "VALIDATION_REPORT.md" or rel.parts[:2] == (
        "docs",
        "archive",
    )


def scan_root(root: Path) -> tuple[list[tuple[str, int, str]], int]:
    findings: list[tuple[str, int, str]] = []
    scanned = 0
    for doc in sorted(root.rglob("*.md")):
        rel = doc.relative_to(root)
        if ".git" in rel.parts or is_excluded(rel):
            continue
        scanned += 1
        lines = doc.read_text(encoding="utf-8").splitlines()
        for lineno, line in enumerate(lines, 1):
            folded = line.casefold()
            for phrase in BANNED_PHRASES:
                if phrase.casefold() in folded:
                    findings.append((rel.as_posix(), lineno, phrase))
    return findings, scanned


def print_findings(findings: list[tuple[str, int, str]]) -> None:
    for path, line, phrase in findings:
        print(f"{path}:{line}: banned phrase '{phrase}'")


def run_self_test() -> int:
    with tempfile.TemporaryDirectory(prefix="docs-hygiene-selftest-") as tmp:
        root = Path(tmp)
        fixture_lines = [
            "# Banned terms self-test fixture",
            "Deprecated phrases appear below in mixed case.",
        ]
        for phrase in BANNED_PHRASES:
            fixture_lines.append(f"Case variant: {phrase.swapcase()}")
        (root / "README.md").write_text(
            "\n".join(fixture_lines) + "\n", encoding="utf-8"
        )
        (root / "clean.md").write_text(
            "# Clean control\nNo deprecated claims here.\n", encoding="utf-8"
        )
        archive = root / "docs" / "archive"
        archive.mkdir(parents=True)
        (archive / "legacy.md").write_text(
            "peer benchmark and white-label\n", encoding="utf-8"
        )
        (root / "VALIDATION_REPORT.md").write_text(
            "camt.053 by default and 5/5 unanimous\n", encoding="utf-8"
        )

        findings, scanned = scan_root(root)
        expected = [
            ("README.md", 3 + index, phrase)
            for index, phrase in enumerate(BANNED_PHRASES)
        ]
        if scanned != 2:
            raise AssertionError(f"expected 2 active files, scanned {scanned}")
        if findings != expected:
            print_findings(findings)
            raise AssertionError("self-test findings differ from expected fixtures")
        print_findings(findings)
        print(
            "Self-test detected all 6 banned phrases case-insensitively "
            "with file/line/phrase output."
        )

        excluded_paths = {"docs/archive/legacy.md", "VALIDATION_REPORT.md"}
        if any(path in excluded_paths for path, _, _ in findings):
            raise AssertionError("excluded Markdown produced a finding")
        print(
            "Self-test exclusions passed: docs/archive/** and "
            "VALIDATION_REPORT.md ignored."
        )

        clean_root = root / "clean-tree"
        clean_root.mkdir()
        (clean_root / "README.md").write_text(
            "# Clean control\nAll active claims are current.\n", encoding="utf-8"
        )
        clean_findings, clean_scanned = scan_root(clean_root)
        if clean_findings or clean_scanned != 1:
            raise AssertionError("clean control failed")
        print("Self-test clean control passed: 0 findings across 1 file.")

    print("Self-test passed.")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root", default=".", help="repository root to scan (default: .)"
    )
    parser.add_argument(
        "--self-test", action="store_true", help="run the negative self-test"
    )
    args = parser.parse_args(argv)

    if args.self_test:
        return run_self_test()

    findings, scanned = scan_root(Path(args.root))
    if findings:
        print_findings(findings)
        print(
            f"Active Markdown banned-terms scan failed: {len(findings)} "
            f"finding(s) across {scanned} file(s)."
        )
        return 1
    print(
        f"Active Markdown banned-terms scan passed: 0 findings across "
        f"{scanned} file(s)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
